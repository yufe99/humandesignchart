#!/usr/bin/env python3
"""Deploy humandesignchart site/
Creates the Pages project if missing. Never binds a custom domain, never touches DNS.
Credential: custom.cloudflare surrogate only, never printed."""
import json, os, subprocess, sys, urllib.error, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, dynamic_credential_entry, read_json_response

ACCOUNT_ID = "c36fad76879a30493dbdc77c12c7428c"
PROJECT = "humandesignchart"
SITE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
API = "https://api.cloudflare.com/client/v4"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")

def call(method, url, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/json")
    if data: req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.cloudflare", allowed_hosts=["api.cloudflare.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=120) as r:
            return r.status, read_json_response(r)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8", "replace") or "{}")

# verify + ensure project
status, out = call("GET", f"{API}/accounts/{ACCOUNT_ID}/pages/projects/{PROJECT}")
projects = {PROJECT: out["result"]} if out.get("success") else {}
print("project lookup HTTP", status)
if PROJECT not in projects:
    status, out = call("POST", f"{API}/accounts/{ACCOUNT_ID}/pages/projects",
                       {"name": PROJECT, "production_branch": "main"})
    assert out.get("success"), f"create project failed HTTP {status}: {str(out)[:300]}"
    print("created Pages project", PROJECT, "subdomain:", out["result"].get("subdomain"))
else:
    print("project exists, subdomain:", projects[PROJECT].get("subdomain"))

entry = dynamic_credential_entry("custom.cloudflare")
surrogate = str(entry["surrogate"]).strip()
assert surrogate.startswith("hsurr:"), "credential surrogate missing"
env = dict(os.environ, CLOUDFLARE_API_TOKEN=surrogate, CLOUDFLARE_ACCOUNT_ID=ACCOUNT_ID)
proc = subprocess.run(["npx", "-y", "wrangler@4", "pages", "deploy", ".",
                       "--project-name", PROJECT, "--commit-dirty=true"],
                      capture_output=True, text=True, timeout=600, env=env, cwd=SITE_DIR)
print(proc.stdout[-2500:])
if proc.stderr: print("STDERR (tail):", proc.stderr[-1200:])
assert proc.returncode == 0, "wrangler deploy failed"
print("DEPLOY OK")
