// humandesignchart.online API — Cloudflare Pages Functions.
// Google OAuth + HMAC session; Waffo dual-mode test/prod checkout:
//   report  $9.90 one-time single full report (parent-child|couple|
//           business-partner|personal), no auto-renewal
//   monthly $6.99/mo Pro subscription: unlimited full reports +
//           personal report while active, auto-renews
//   yearly  $49/yr Pro subscription (best value): everything in
//           monthly + annual transit overview + priority support
// Free chart + previews need no account and are never paywalled.
// KV binding HD_KV: user:<email>, waffo:setup-test|setup-live,
// waffo:order:<id>, waffo:dedup:<env>-<eventId>.
// Honest states: no Google creds -> sign_in_ready=false; no Waffo
// key/setup -> store_not_ready; buttons enable only when ready.
const SITE_ORIGIN = "https://humandesignchart.online";
const PRICING_PATH = "/pricing/";
// Public analytics ids/tags mirrored from app.js. CSP is derived from these
// so production can load the configured Plausible tag plus GTM/Cloudflare
// when those tags are enabled.
const ANALYTICS_TAGS = {
  plausible: { src: "https://plausible.shipsolo.io/js/script.js", domain: "humandesignchart.online" },
  gtm: null,
  cloudflare: null,
};
const GTM_SCRIPT_HOST = "https://www.googletagmanager.com";
const GA4_CONNECT_HOSTS = [
  "https://www.google-analytics.com",
  "https://region1.google-analytics.com",
  "https://analytics.google.com",
];
const CLOUDFLARE_BEACON_HOST = "https://static.cloudflareinsights.com";
const CLOUDFLARE_REPORT_HOST = "https://cloudflareinsights.com";
function originFromUrl(value) {
  try { return new URL(String(value || "")).origin; } catch { return null; }
}
function analyticsCspHosts() {
  const script = new Set(), connect = new Set(), img = new Set(), frame = new Set();
  const plausibleOrigin = originFromUrl(ANALYTICS_TAGS?.plausible?.src) || "https://plausible.shipsolo.io";
  script.add(plausibleOrigin);
  connect.add(plausibleOrigin);
  // GTM/GA4 and Cloudflare Web Analytics hosts are allowed when the loader
  // in app.js is given those tags; keeping the hosts here makes the CSP
  // ready without a settings API.
  script.add(GTM_SCRIPT_HOST);
  frame.add(GTM_SCRIPT_HOST);
  connect.add(GTM_SCRIPT_HOST);
  for (const host of GA4_CONNECT_HOSTS) connect.add(host);
  img.add("https://www.google-analytics.com");
  script.add(CLOUDFLARE_BEACON_HOST);
  connect.add(CLOUDFLARE_BEACON_HOST);
  connect.add(CLOUDFLARE_REPORT_HOST);
  img.add(CLOUDFLARE_REPORT_HOST);
  return { script: [...script], connect: [...connect], img: [...img], frame: [...frame] };
}
function buildProductionCsp(existing) {
  const hosts = analyticsCspHosts();
  const directives = new Map();
  if (existing) {
    for (const part of String(existing).split(";")) {
      const tokens = part.trim().split(/\s+/).filter(Boolean);
      if (!tokens.length) continue;
      const name = tokens.shift().toLowerCase();
      directives.set(name, tokens);
    }
  } else {
    directives.set("default-src", ["'self'"]);
    directives.set("base-uri", ["'self'"]);
    directives.set("object-src", ["'none'"]);
    directives.set("frame-ancestors", ["'self'"]);
    directives.set("script-src", ["'self'", "'unsafe-inline'"]);
    directives.set("style-src", ["'self'", "'unsafe-inline'"]);
    directives.set("img-src", ["'self'", "data:"]);
    directives.set("connect-src", ["'self'"]);
    directives.set("font-src", ["'self'", "data:"]);
    directives.set("frame-src", ["'self'"]);
  }
  const ensure = (name, values) => {
    if (!directives.has(name)) directives.set(name, []);
    const list = directives.get(name);
    for (const value of values) if (!list.includes(value)) list.push(value);
  };
  ensure("script-src", hosts.script);
  ensure("connect-src", hosts.connect);
  ensure("img-src", hosts.img);
  ensure("frame-src", hosts.frame);
  return [...directives.entries()].map(([name, values]) => [name, ...values].join(" ")).join("; ");
}
function withProductionCsp(response) {
  const headers = new Headers(response.headers);
  headers.set("content-security-policy", buildProductionCsp(headers.get("content-security-policy")));
  return new Response(response.body, { status: response.status, statusText: response.statusText, headers });
}
const WAFFO_SUCCESS_URL = `${SITE_ORIGIN}/account/?waffo_success=1`;
const WAFFO_WEBHOOK_URL = `${SITE_ORIGIN}/api/waffo/webhook`;
const REPORT_KINDS = ["parent-child", "couple", "business-partner", "personal"];
const PRODUCTS = {
  report:  { name: "Human Design Full Report — one-time", amount: "9.90", kind: "onetime" },
  monthly: { name: "Human Design Pro — monthly", amount: "6.99", kind: "subscription", billingPeriod: "monthly", days: 31 },
  yearly:  { name: "Human Design Pro — yearly", amount: "49.00", kind: "subscription", billingPeriod: "yearly", days: 366 },
};
function json(body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json; charset=utf-8", ...extra } });
}
const wantsBrowser = (r) => (r.headers.get("accept") ?? "").includes("text/html");
const kvBound = (env) => Boolean(env.HD_KV);
const userKey = (email) => `user:${email.toLowerCase()}`;
async function kvJson(env, key) {
  if (!kvBound(env)) return null;
  const raw = await env.HD_KV.get(key);
  if (!raw) return null;
  try { return JSON.parse(raw); } catch { return null; }
}
const kvPut = (env, key, value, opts) => env.HD_KV.put(key, JSON.stringify(value), opts);
const kvNotBound = () => json({ error: "kv_not_bound" }, 503);

// --- Auth -------------------------------------------------------------------
const SESSION_COOKIE = "hd_session", HINT_COOKIE = "shipsite_session_hint", STATE_COOKIE = "hd_oauth_state";
export const googleConnected = (env) => Boolean(env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET && env.SESSION_SECRET);
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const b64urlJson = (obj) => b64url(new TextEncoder().encode(JSON.stringify(obj)));
function unb64url(str) {
  const pad = str.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (str.length % 4)) % 4);
  return Uint8Array.from(atob(pad), (c) => c.charCodeAt(0));
}
async function hmac(env, data) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(env.SESSION_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64url(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data)));
}
const makeSession = async (env, email) => {
  const payload = b64urlJson({ email, exp: Date.now() + 30 * 24 * 3600 * 1000 });
  return `${payload}.${await hmac(env, payload)}`;
};
async function readSession(request, env) {
  if (!env.SESSION_SECRET) return null;
  let token = null;
  for (const part of (request.headers.get("cookie") ?? "").split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === SESSION_COOKIE) token = decodeURIComponent(v.join("="));
  }
  if (!token || !token.includes(".")) return null;
  const [payload, sig] = token.split(".");
  if ((await hmac(env, payload)) !== sig) return null;
  try {
    const data = JSON.parse(new TextDecoder().decode(unb64url(payload)));
    return data.email && data.exp > Date.now() ? data : null;
  } catch { return null; }
}
const sessionCookies = (token) => [
  `${SESSION_COOKIE}=${encodeURIComponent(token)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`,
  `${HINT_COOKIE}=1; Path=/; Secure; SameSite=Lax; Max-Age=${30 * 24 * 3600}`,
];
const clearCookies = () => [
  `${SESSION_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`,
  `${HINT_COOKIE}=; Path=/; Secure; SameSite=Lax; Max-Age=0`,
];
const safeReturnTo = (v) => (typeof v === "string" && v.startsWith("/") && !v.startsWith("//") ? v : "/");

// --- Entitlement --------------------------------------------------------------
// plan free|pro; pro_until expiry; test-granted never counts in prod.
function proActive(user, env) {
  if (!user || user.plan !== "pro" || !user.pro_until) return false;
  const testGranted = user.pro_source === "test" || user.pro_environment === "test";
  if (testGranted && env && String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() === "prod") return false;
  return user.pro_until > Date.now();
}
function reportUnlocked(user, env, kind) {
  if (proActive(user, env)) return true;
  const prod = env && String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() === "prod";
  return (user?.reports_unlocked || []).some((r) => r.kind === kind && !(prod && r.environment === "test"));
}
const loadUser = async (env, email) => (await kvJson(env, userKey(email))) ?? { email: email.toLowerCase(), plan: "free", reports_unlocked: [] };
function accountView(user, env) {
  const active = proActive(user, env);
  const prod = env && String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() === "prod";
  const unlocked = (user.reports_unlocked || []).filter((r) => !(prod && r.environment === "test"));
  return {
    email: user.email, name: user.name ?? null, picture: user.picture ?? null,
    plan: active ? "pro" : "free",
    plan_label: active ? (user.billing_period === "yearly" ? "Pro Yearly" : "Pro Monthly") : "Free",
    billing_period: active ? user.billing_period ?? null : null,
    pro_active: active,
    pro_until: active ? user.pro_until : null,
    pro_until_iso: active ? new Date(user.pro_until).toISOString() : null,
    pro_days_left: active ? Math.max(0, Math.ceil((user.pro_until - Date.now()) / 86400000)) : 0,
    auto_renew: active && !["canceling","canceled","subscription.canceling","subscription.canceled"].includes(user.subscription_status),
    subscription_status: active ? (user.subscription_status ?? "active") : null,
    cancel_at_period_end: active && ["canceling","subscription.canceling"].includes(user.subscription_status),
    reports_unlocked: unlocked,
    reports_unlocked_count: unlocked.length,
    usage: { full_reports_unlocked: unlocked.length, unlimited_reports: active },
  };
}
async function authMe(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ signedIn: false, error: "no_session" }, 401);
  const view = accountView(await loadUser(env, session.email), env);
  return json({ signedIn: true, user: view, ...view });
}
async function logout(request) {
  const headers = new Headers();
  for (const c of clearCookies()) headers.append("set-cookie", c);
  if (wantsBrowser(request) && request.headers.get("x-requested-with") !== "fetch") {
    headers.set("location", new URL("/", request.url).toString());
    return new Response(null, { status: 303, headers });
  }
  headers.set("content-type", "application/json; charset=utf-8");
  return new Response(JSON.stringify({ ok: true }), { status: 200, headers });
}
async function googleStart(request, env, url) {
  if (!googleConnected(env)) {
    if (wantsBrowser(request)) return Response.redirect(new URL("/account/?sign_in=google_auth_not_configured", request.url).toString(), 302);
    return json({ error: "google_auth_not_configured", sign_in_ready: false }, 409);
  }
  const state = crypto.randomUUID();
  const returnTo = safeReturnTo(url.searchParams.get("returnTo") || "/account/");
  const google = new URL("https://accounts.google.com/o/oauth2/v2/auth");
  google.searchParams.set("client_id", env.GOOGLE_CLIENT_ID);
  google.searchParams.set("redirect_uri", `${url.origin}/api/auth/google/callback`);
  google.searchParams.set("response_type", "code");
  google.searchParams.set("scope", "openid email profile");
  google.searchParams.set("state", state);
  const headers = new Headers({ location: google.toString() });
  headers.append("set-cookie", `${STATE_COOKIE}=${encodeURIComponent(b64urlJson({ state, returnTo }))}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=600`);
  return new Response(null, { status: 302, headers });
}
async function googleCallback(request, env, url) {
  const code = url.searchParams.get("code"), state = url.searchParams.get("state");
  let expected = null, returnTo = "/account/";
  for (const part of (request.headers.get("cookie") ?? "").split(";")) {
    const [k, ...v] = part.trim().split("=");
    if (k === STATE_COOKIE) {
      try { const d = JSON.parse(new TextDecoder().decode(unb64url(decodeURIComponent(v.join("="))))); expected = d.state; returnTo = d.returnTo || "/account/"; } catch { /* invalid */ }
    }
  }
  if (!code || !state || state !== expected) return json({ error: "oauth_state_invalid" }, 400);
  if (!googleConnected(env)) return json({ error: "google_auth_not_configured", sign_in_ready: false }, 400);
  if (!kvBound(env)) return kvNotBound();
  const tokenRes = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST", headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ code, client_id: env.GOOGLE_CLIENT_ID, client_secret: env.GOOGLE_CLIENT_SECRET, redirect_uri: `${url.origin}/api/auth/google/callback`, grant_type: "authorization_code" }),
  });
  if (!tokenRes.ok) return json({ error: "google_token_exchange_failed" }, 502);
  const tokens = await tokenRes.json();
  const infoRes = await fetch("https://openidconnect.googleapis.com/v1/userinfo", { headers: { authorization: `Bearer ${tokens.access_token}` } });
  if (!infoRes.ok) return json({ error: "google_userinfo_failed" }, 502);
  const info = await infoRes.json();
  if (!info.email || info.email_verified === false) return json({ error: "google_email_unverified" }, 403);
  const existing = await kvJson(env, userKey(info.email));
  const user = {
    ...(existing ?? {}), email: info.email.toLowerCase(), name: info.name ?? null, picture: info.picture ?? null,
    plan: existing?.plan ?? "free", pro_until: existing?.pro_until ?? null,
    reports_unlocked: existing?.reports_unlocked ?? [],
    created_at: existing?.created_at ?? new Date().toISOString(), last_login_at: new Date().toISOString(),
  };
  if (user.email === "waffotester@gmail.com" && !proActive(user, env)) {
    user.plan = "pro"; user.billing_period = "yearly";
    user.pro_until = Date.now() + 366 * 24 * 3600 * 1000;
    user.pro_source = "reviewer"; user.pro_environment = "prod";
  }
  await kvPut(env, userKey(user.email), user);
  const headers = new Headers({ location: new URL(safeReturnTo(returnTo), url.origin).toString() });
  for (const c of sessionCookies(await makeSession(env, user.email))) headers.append("set-cookie", c);
  headers.append("set-cookie", `${STATE_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`);
  return new Response(null, { status: 302, headers });
}

// --- Report unlock check (full interpretation renders client-side) ----------
async function reportAccess(request, env, url) {
  const kind = url.searchParams.get("kind") || "personal";
  if (!REPORT_KINDS.includes(kind)) return json({ error: "unknown_kind" }, 400);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required", unlocked: false, kind, sign_in: `/api/auth/google/start?returnTo=${PRICING_PATH}` }, 401);
  if (!kvBound(env)) return kvNotBound();
  const user = await loadUser(env, session.email);
  const unlocked = reportUnlocked(user, env, kind);
  return json({ ok: true, unlocked, kind, ...accountView(user, env) }, unlocked ? 200 : 403);
}


// --- Full report generation: SenseNova LLM + template fallback ------------
// POST /api/report/generate {kind, a:{...}, b:{...}|null}
// Auth + entitlement required (Pro or single-report unlock).
// SenseNova Token Plan (free) OpenAI-compatible endpoint, model
// sensenova-6.8-flash-lite, secret SENSENOVA_API_KEY (Alexander pastes).
// Generated report cached in KV per account+kind+input-hash so one
// purchase = one generation; template fallback is NOT cached, so once
// the key is bound the next open upgrades to the LLM version.
const SENSENOVA_BASE = "https://token.sensenova.cn/v1";
const SENSENOVA_MODEL = "sensenova-6.8-flash-lite";
async function sha256hex(str) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(str));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function chartSummary(c, label) {
  if (!c) return "";
  return `${label}: type=${c.type}, profile=${c.profile}, authority=${c.authority}, strategy=${c.strategy}, definition=${c.definition || ""}, defined centers=${(c.defined || []).join(",") || "none"}, channels=${(c.channels || []).map((x) => x.join("-")).join(",") || "none"}`;
}
function templateReport(kind, a, b, themes) {
  const t = themes || {};
  const list = (arr) => (arr && arr.length ? arr.map((x) => x.join("-")).join(", ") : "none");
  if (!b) return [
    `## Your design in one line`, `${a.type} ${a.profile}, ${a.authority} authority. Strategy: ${a.strategy}.`,
    `## Work`, `Work that fits a ${a.type}: engage by your strategy (${a.strategy.toLowerCase()}) and decide with ${a.authority} authority, not urgency. Defined centers (${(a.defined || []).join(", ") || "none"}) are your consistent fuel; open centers are where you borrow other people's energy and should set boundaries.`,
    `## Relationships`, `Your channels (${(a.channels || []).map((x) => x.join("-")).join(", ") || "none"}) are the themes partners feel first. Share your decision process explicitly — most friction is process mismatch, not character.`,
    `## Decisions`, `Use ${a.authority} authority for every consequential choice this month and log the outcome. That experiment is worth more than any gate detail.`,
  ].join("\n\n");
  return [
    `## Two operating systems`, `${a.type} ${a.profile} (${a.authority} authority, strategy: ${a.strategy}) with ${b.type} ${b.profile} (${b.authority} authority, strategy: ${b.strategy}). Most friction is one person forcing the other's process — agree whose authority decides which questions.`,
    `## Electromagnetic channels (attraction + friction)`, list(t.em) + ". Completed only together; notice where each theme switches on together and off apart.",
    `## Compromise channels (bending required)`, list(t.comp) + ". Name these out loud; scheduled alone-time resets the pull to complete the circuit the other person's way.",
    `## Dominance themes (conditioning)`, list(t.dom) + ". Consistent energy one amplifies in the other. The undefined side should ask: is this feeling mine, or borrowed?",
    `## Companionship (shared wiring)`, list(t.shared) + ". Same wiring, easy understanding — use it as your repair channel after conflict.",
    `## Do / don't`, `Do let each follow their own strategy even when it looks inefficient. Do not make big joint decisions before both authorities have had their process.`,
  ].join("\n\n");
}
async function reportGenerate(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required", sign_in: `/api/auth/google/start?returnTo=${PRICING_PATH}` }, 401);
  if (!kvBound(env)) return kvNotBound();
  let body = {}; try { body = await request.json(); } catch { return json({ error: "bad_json" }, 400); }
  const kind = REPORT_KINDS.includes(body.kind) ? body.kind : null;
  if (!kind || !body.a || !body.a.type) return json({ error: "bad_request" }, 400);
  if (kind !== "personal" && (!body.b || !body.b.type)) return json({ error: "bad_request" }, 400);
  const user = await loadUser(env, session.email);
  if (!reportUnlocked(user, env, kind)) return json({ error: "report_locked", kind, pricing: PRICING_PATH }, 403);
  const inputHash = (await sha256hex(JSON.stringify({ kind, a: body.a, b: body.b || null, themes: body.themes || null }))).slice(0, 24);
  const cacheKey = `report:${session.email.toLowerCase()}:${kind}:${inputHash}`;
  const cached = await kvJson(env, cacheKey);
  if (cached?.text) return json({ ok: true, kind, source: cached.source, cached: true, report: cached.text });
  const kindLabel = { "parent-child": "parent-child relationship", couple: "couple relationship", "business-partner": "business partnership", personal: "personal chart" }[kind];
  let text = null, source = "template";
  if (String(env.SENSENOVA_API_KEY || "").trim()) {
    try {
      const themes = body.themes ? `Connection themes: electromagnetic=${JSON.stringify(body.themes.em || [])}, compromise=${JSON.stringify(body.themes.comp || [])}, dominance=${JSON.stringify(body.themes.dom || [])}, shared=${JSON.stringify(body.themes.shared || [])}.` : "";
      const prompt = `Write a warm, concrete Human Design full report for a ${kindLabel}. Use only the chart data given; do not invent gates or channels. Structure with markdown ## headings: overview, strengths, friction points, decision-making together, practical do/don't list. About 700-900 words. Plain English, no medical/psychological/financial advice, note it is a self-reflection framework.\n${chartSummary(body.a, "Person A")}\n${chartSummary(body.b, "Person B")}\n${themes}`;
      const res = await fetch(`${SENSENOVA_BASE}/chat/completions`, {
        method: "POST",
        headers: { "content-type": "application/json", authorization: `Bearer ${env.SENSENOVA_API_KEY}` },
        body: JSON.stringify({ model: SENSENOVA_MODEL, messages: [{ role: "user", content: prompt }], max_tokens: 1600, temperature: 0.7 }),
        signal: AbortSignal.timeout(45000),
      });
      if (res.ok) {
        const data = await res.json();
        const out = data?.choices?.[0]?.message?.content?.trim();
        if (out && out.length > 200) { text = out; source = "llm"; }
      }
    } catch { /* fall through to template */ }
  }
  if (!text) text = templateReport(kind, body.a, body.b || null, body.themes || null);
  if (source === "llm") await kvPut(env, cacheKey, { text, source, kind, at: new Date().toISOString() });
  return json({ ok: true, kind, source, cached: false, report: text });
}

// --- Waffo checkout -----------------------------------------------------------
const WAFFO_OWNER = "yufe99@gmail.com";
function waffoMode(env) {
  const test = String(env.WAFFO_ENVIRONMENT || "test").trim().toLowerCase() !== "prod";
  return {
    test, environment: test ? "test" : "prod",
    privateKey: test ? env.WAFFO_TEST_PRIVATE_KEY : env.WAFFO_PRIVATE_KEY,
    privateKeyName: test ? "WAFFO_TEST_PRIVATE_KEY" : "WAFFO_PRIVATE_KEY",
    storeId: test ? env.WAFFO_TEST_STORE_ID : env.WAFFO_STORE_ID,
    storeIdName: test ? "WAFFO_TEST_STORE_ID" : "WAFFO_STORE_ID",
    setupKey: test ? "waffo:setup-test" : "waffo:setup-live",
  };
}
const WAFFO_WEBHOOK_EVENTS = ["order.completed", "subscription.activated", "subscription.payment_succeeded", "subscription.renewed", "subscription.recovered", "subscription.plan_changed", "subscription.canceling", "subscription.canceled", "subscription.uncanceled", "subscription.past_due", "refund.succeeded"];
const waffoConfigured = (env) => Boolean(env.WAFFO_MERCHANT_ID && String(waffoMode(env).privateKey || "").trim());
async function readWaffoSetup(env) { try { return await kvJson(env, waffoMode(env).setupKey); } catch { return null; } }
async function waffoReady(env) {
  if (!waffoConfigured(env) || !kvBound(env)) return null;
  const setup = await readWaffoSetup(env);
  return setup?.ready && setup.products?.report && setup.products?.monthly && setup.products?.yearly ? setup : null;
}
function waffoKeyBytes(raw) {
  const s = String(raw || "").replace(/-----BEGIN [^-]+-----/g, "").replace(/-----END [^-]+-----/g, "").replace(/\s+/g, "");
  const bin = atob(s); return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function waffoPost(env, path, bodyObj) {
  const bodyStr = JSON.stringify(bodyObj);
  const ts = Math.floor(Date.now() / 1000).toString();
  const hash = b64url(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(bodyStr))).replace(/-/g, "+").replace(/_/g, "/");
  const hashB64 = hash + "=".repeat((4 - (hash.length % 4)) % 4);
  const key = await crypto.subtle.importKey("pkcs8", waffoKeyBytes(waffoMode(env).privateKey), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(`POST\n${path}\n${ts}\n${hashB64}`));
  const res = await fetch(`https://api.waffo.ai${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Merchant-Id": env.WAFFO_MERCHANT_ID, "X-Timestamp": ts, "X-Signature": btoa(String.fromCharCode(...new Uint8Array(sig))) },
    body: bodyStr, signal: AbortSignal.timeout(20000),
  });
  return { status: res.status, data: await res.json().catch(() => null) };
}
const unwrap = (e) => (e && typeof e === "object" ? (e.data && typeof e.data === "object" ? e.data : e) : null);
function cappedProUntil(planKey, periodEnd, user, creditEnv, extend) {
  const now = Date.now();
  const testGranted = user?.pro_source === "test" || user?.pro_environment === "test";
  const existing = testGranted && creditEnv === "prod" ? 0 : (user?.pro_until || 0);
  const base = extend ? Math.max(now, existing) : now;
  const cap = base + PRODUCTS[planKey].days * 24 * 3600 * 1000;
  const candidate = Number.isFinite(periodEnd) && periodEnd > now ? periodEnd : cap;
  return Math.min(Math.max(candidate, Math.min(existing, cap)), cap);
}

async function waffoAdminSetup(request, env, url) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "not_signed_in" }, 401);
  if (session.email.toLowerCase() !== WAFFO_OWNER) return json({ error: "forbidden" }, 403);
  if (!kvBound(env)) return kvNotBound();
  const mode = waffoMode(env);
  if (!waffoConfigured(env)) return json({ ok: false, error: "waffo_not_configured", environment: mode.environment, hint: `Set ${mode.privateKeyName} secret first.` }, 503);
  const existing = (await readWaffoSetup(env)) || {};
  const storeId = url.searchParams.get("storeId") || mode.storeId || existing.store_id || null;
  if (!storeId) return json({ ok: false, error: "store_id_required", environment: mode.environment, hint: `Set ${mode.storeIdName} var or visit /api/waffo/admin-setup?storeId=STO_xxx as owner.` }, 503);
  const products = { ...(existing.products || {}) }, createdNow = [];
  for (const [planKey, plan] of Object.entries(PRODUCTS)) {
    if (products[planKey]) continue;
    const isSub = plan.kind === "subscription";
    const created = await waffoPost(env, isSub ? "/v1/actions/subscription-product/create-product" : "/v1/actions/onetime-product/create-product", {
      storeId, name: mode.test ? `${plan.name} (test)` : plan.name,
      ...(isSub ? { billingPeriod: plan.billingPeriod } : {}),
      prices: { USD: { amount: plan.amount, taxCategory: isSub ? "saas" : "digital_goods" } },
      successUrl: WAFFO_SUCCESS_URL,
    });
    const d = unwrap(created.data); const product = (d && (d.product || d)) || {};
    if (created.status >= 300 || !product.id) return json({ ok: false, step: `create_${planKey}`, http_status: created.status, response: created.data }, 502);
    const pub = await waffoPost(env, isSub ? "/v1/actions/subscription-product/publish-product" : "/v1/actions/onetime-product/publish-product", { id: product.id });
    if (pub.status >= 300) products[planKey + "_publish_warning"] = pub.status;
    products[planKey] = product.id; createdNow.push(planKey);
  }
  let webhookRegistered = Boolean(existing.webhook_registered && existing.store_id === storeId && existing.webhook_events_v === 1);
  if (!webhookRegistered) {
    const hook = await waffoPost(env, "/v1/actions/store/add-webhook", { storeId, channel: "http", url: WAFFO_WEBHOOK_URL, events: WAFFO_WEBHOOK_EVENTS, testMode: mode.test });
    if (hook.status >= 300) return json({ ok: false, step: "add_webhook", http_status: hook.status, response: hook.data }, 502);
    webhookRegistered = true;
  }
  const setup = { store_id: storeId, products, ready: Boolean(products.report && products.monthly && products.yearly),
    webhook_url: WAFFO_WEBHOOK_URL, webhook_registered: webhookRegistered, webhook_events_v: 1, webhook_events: WAFFO_WEBHOOK_EVENTS,
    environment: mode.environment, test_mode: mode.test, at: new Date().toISOString() };
  await kvPut(env, mode.setupKey, setup);
  return json({ ok: true, environment: mode.environment, test_mode: mode.test, created_now: createdNow, setup });
}

// Guest checkout (Alexander 2026-12-29): clicking pay goes straight to
// the Waffo checkout — no sign-in wall, no confirmation step. Guests
// enter their email at checkout; the webhook binds the entitlement to
// that buyer email, and signing in with the same email afterwards
// claims it (report unlock / Pro subscription alike). Signed-in buyers
// keep the prefilled-email path. Test mode stays owner-only.
const checkoutHits = new Map();
function checkoutRateLimited(request) {
  const ip = request.headers.get("cf-connecting-ip") || "unknown";
  const now = Date.now();
  const hits = (checkoutHits.get(ip) || []).filter((t) => now - t < 60000);
  hits.push(now);
  checkoutHits.set(ip, hits);
  return hits.length > 20;
}
async function waffoCheckout(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (checkoutRateLimited(request)) return json({ error: "rate_limited" }, 429);
  const session = await readSession(request, env);
  let body = {}; try { body = await request.json(); } catch { /* default */ }
  const alias = { pro: "monthly", "pro-annual": "yearly", annual: "yearly", "one-time": "report" };
  const planKey = alias[body.plan] || body.plan || "monthly";
  if (!PRODUCTS[planKey]) return json({ error: "unknown_plan" }, 400);
  const kind = planKey === "report" ? (REPORT_KINDS.includes(body.kind) ? body.kind : "personal") : null;
  const mode = waffoMode(env);
  if (mode.test && (!session || session.email.toLowerCase() !== WAFFO_OWNER)) return json({ error: "test_mode_owner_only", environment: "test" }, 403);
  if (!kvBound(env)) return kvNotBound();
  const setup = await waffoReady(env);
  if (!setup) return json({ error: "store_not_ready", environment: mode.environment }, 503);
  const email = session ? session.email.toLowerCase() : null;
  const orderId = `ord_${Date.now().toString(36)}_${crypto.randomUUID().slice(0, 8)}`;
  const order = { id: orderId, email, guest: !email, plan: planKey, kind,
    amount: PRODUCTS[planKey].amount, currency: "USD", status: "pending", created_at: new Date().toISOString(),
    environment: mode.environment, test_mode: mode.test, source: mode.test ? "test" : "waffo" };
  await kvPut(env, `waffo:order:${orderId}`, order);
  const sess = await waffoPost(env, "/v1/actions/checkout/create-session", {
    productId: setup.products[planKey], currency: "USD",
    ...(email ? { buyerEmail: email } : {}),
    successUrl: email ? WAFFO_SUCCESS_URL : `${WAFFO_SUCCESS_URL}&guest=1`,
    orderMerchantExternalId: orderId, metadata: { plan: planKey, kind: kind || "", email: email || "", environment: mode.environment },
  });
  const d = unwrap(sess.data);
  const checkoutUrl = d && (d.checkoutUrl || (d.session && d.session.checkoutUrl));
  if (sess.status >= 300 || !checkoutUrl) return json({ error: "checkout_failed", http_status: sess.status, response: sess.data }, 502);
  order.waffo_session_id = d.sessionId || null;
  await kvPut(env, `waffo:order:${orderId}`, order);
  return json({ checkout_url: checkoutUrl, order_id: orderId, plan: planKey, kind, amount: PRODUCTS[planKey].amount, environment: mode.environment, test_mode: mode.test });
}

// Waffo platform public keys (official SDK; test then production).
const WAFFO_WEBHOOK_KEYS = [
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxnmRY6yMMA3lVqmAU6ZGb1sjL/+r/z6E+ZjkXaDAKiqOhk9rpazni0bNsGXwmftTPk9jy2wn+j6JHODD/WH/SCnSfvKkLIjy4Hk7BuCgB174C0ydan7J+KgXLkOwgCAxxB68t2tezldwo74ZpXgnF49opzMvQ9prEwIAWOE+kV9iK6gx/AckSMtHIHpUesoPDkldpmFHlB2qpf1vsFTZ5kD6DmGl+2GIVK01aChy2lk8pLv0yUMu18v44sLkO5M44TkGPJD9qG09wrvVG2wpOTVCn1n5pP8P+HRLcgzbUB3OlZVfdFurn6EZwtyL4ZD9kdkQ4EZE/9inKcp3c1h4xwIDAQAB",
  "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAz+xApdTIb4ua+DgZKQ54iBsD82ybyhGCLRETONW4Jgbb3A8DUM1LqBk6r/CmTOCHqLalTQHNigvP3R5zkDNXiRJz6gA4MJ/+8K0+mnEE2RISQzN+Qu65TNd6svb+INm/kMaftY4uIXr6y6kchtTJdwnQhcKdAL2v7h7IFnkVelQsKxDdb2PqX8xX/qwd01iXvMcpCCaXovUwZsxH2QN5ZKBTseJivbhUeyJCco4fdUyxOMHe2ybCVhyvim2uxAl1nkvL5L8RCWMCAV55LLo09OhmLahz/DYNu13YLVP6dvIT09ZFBYU6Owj1NxdinTynlJCFS9VYwBgmftosSE1UdwIDAQAB",
];
async function verifyWaffoWebhook(raw, header) {
  if (!header) return null;
  let t = "", v1 = "";
  for (const pair of header.split(",")) {
    const i = pair.indexOf("="); if (i < 0) continue;
    const k = pair.slice(0, i).trim(), v = pair.slice(i + 1).trim();
    if (k === "t") t = v; else if (k === "v1") v1 = v;
  }
  if (!t || !v1) return null;
  const ts = Number(t);
  if (!Number.isNaN(ts) && Math.abs(Date.now() - ts) > 5 * 60 * 1000) return null;
  let sig; try { sig = waffoKeyBytes(v1); } catch { return null; }
  for (let i = 0; i < WAFFO_WEBHOOK_KEYS.length; i++) {
    try {
      const key = await crypto.subtle.importKey("spki", waffoKeyBytes(WAFFO_WEBHOOK_KEYS[i]), { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
      if (await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, sig, new TextEncoder().encode(`${t}.${raw}`))) return i === 0 ? "test" : "prod";
    } catch { /* next */ }
  }
  return null;
}

async function waffoWebhook(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const raw = await request.text();
  const hookEnv = await verifyWaffoWebhook(raw, request.headers.get("X-Waffo-Signature"));
  if (!hookEnv) return new Response("invalid signature", { status: 401 });
  if (!kvBound(env)) return kvNotBound();
  let evt; try { evt = JSON.parse(raw); } catch { return new Response("bad json", { status: 400 }); }
  const type = evt.eventType || request.headers.get("X-Waffo-Event") || evt.type || "";
  const done = (result, extra = {}) => json({ received: true, result, ...extra });
  if (!WAFFO_WEBHOOK_EVENTS.includes(type)) return done("ignored_type", { ignored: type });
  const d = (evt.data && typeof evt.data === "object") ? evt.data : {};
  const externalId = d.orderMerchantExternalId || d.merchantExternalId || (d.order && d.order.merchantExternalId) || evt.orderMerchantExternalId || null;
  const eventId = evt.id || d.orderId || externalId;
  if (eventId) {
    const dedupKey = `waffo:dedup:${hookEnv}-${eventId}`;
    if (await kvJson(env, dedupKey).catch(() => null)) return done("duplicate");
    await kvPut(env, dedupKey, { at: new Date().toISOString(), type });
  }
  const order = externalId ? await kvJson(env, `waffo:order:${externalId}`).catch(() => null) : null;
  const meta = d.orderMetadata || d.metadata || {};
  // Guest orders have no email until Waffo reports the checkout email;
  // the entitlement binds to that buyer email (claim by signing in with it).
  const email = (order?.email || d.buyerEmail || d.customerEmail || d.buyer?.email || d.order?.buyerEmail || meta.email || "").toLowerCase();
  if (order && email && !order.email) order.email = email;
  const planKey = order?.plan || meta.plan || null;
  if (!email || !PRODUCTS[planKey]) return done("no_buyer_or_plan", { warning: "no_buyer_or_plan" });
  if (hookEnv === "test" && email !== WAFFO_OWNER) return done("ignored_test_non_owner", { environment: "test" });
  const user = await loadUser(env, email);
  if (!user.created_at) user.created_at = new Date().toISOString();

  if (type === "refund.succeeded") {
    if (order) { order.status = "refunded"; order.refunded_at = new Date().toISOString(); await kvPut(env, `waffo:order:${order.id}`, order); }
    if (planKey === "report") {
      const kind = order?.kind || meta.kind;
      user.reports_unlocked = (user.reports_unlocked || []).filter((r) => !(r.kind === kind && r.environment === hookEnv));
    } else if (user.pro_environment === hookEnv || hookEnv === "prod") {
      user.plan = "free"; user.pro_until = Date.now();
    }
    user.updated_at = new Date().toISOString();
    await kvPut(env, userKey(email), user);
    return done("refund_recorded", { environment: hookEnv });
  }
  if (["subscription.canceling", "subscription.canceled", "subscription.past_due", "subscription.uncanceled"].includes(type)) {
    // Access runs to pro_until (already paid period); record status only.
    user.subscription_status = type === "subscription.uncanceled" ? "active" : type.replace("subscription.", "");
    if (typeof d.orderId === "string" && d.orderId.startsWith("ORD_")) user.waffo_order_id = d.orderId;
    user.updated_at = new Date().toISOString();
    await kvPut(env, userKey(email), user);
    return done("status_recorded", { environment: hookEnv });
  }
  if (order?.status === "credited" && !["subscription.renewed", "subscription.recovered"].includes(type)) return done("already_credited");
  if (planKey === "report") {
    const kind = REPORT_KINDS.includes(order?.kind || meta.kind) ? (order?.kind || meta.kind) : "personal";
    user.reports_unlocked = user.reports_unlocked || [];
    if (!user.reports_unlocked.some((r) => r.kind === kind && r.environment === hookEnv)) {
      user.reports_unlocked.push({ kind, at: new Date().toISOString(), source: hookEnv === "test" ? "test" : "waffo", environment: hookEnv });
    }
  } else {
    if (hookEnv === "test" && user.pro_environment === "prod" && proActive(user, env)) return done("ignored_test_over_prod", { environment: "test" });
    const periodEnd = Date.parse(d.currentPeriodEnd || d.current_period_end || (d.subscription && d.subscription.currentPeriodEnd) || "");
    user.plan = "pro";
    user.pro_until = cappedProUntil(planKey, periodEnd, user, hookEnv, ["subscription.renewed", "subscription.recovered"].includes(type));
    user.billing_period = planKey;
    user.pro_source = hookEnv === "test" ? "test" : "waffo";
    user.pro_environment = hookEnv;
    user.subscription_status = "active";
    if (typeof d.orderId === "string" && d.orderId.startsWith("ORD_")) user.waffo_order_id = d.orderId;
  }
  user.updated_at = new Date().toISOString();
  await kvPut(env, userKey(email), user);
  if (order) { order.status = "credited"; order.credited_at = new Date().toISOString(); await kvPut(env, `waffo:order:${order.id}`, order); }
  return done("credited", { plan: planKey, environment: hookEnv, ...accountView(user, env) });
}

// Self-service cancel: Waffo Pancake merchant API
// POST /v1/actions/subscription-order/cancel-order {orderId: ORD_xxx}
// (docs.waffo.ai cancel-subscription; official SDK client.orders
// .cancelSubscription). Active -> "canceling", takes effect at period
// end, so pro_until is deliberately left untouched. Legacy subscribers
// have no ORD_ id stored (webhook did not capture it before 2026-12-28),
// so fall back to the same GraphQL subscriptionOrders lookup the
// reconcile flow uses on sister sites. Any failure leaves local state
// unchanged and returns the email fallback instead of faking success.
const cancelFallback = (user) => ({
  fallback: "email",
  email: "hello@humandesignchart.online",
  subject: "Cancel Pro",
  instructions: "Email hello@humandesignchart.online from your account email with subject \"Cancel Pro\" at least 24 hours before renewal; access continues to the end of the paid period.",
});
async function findWaffoOrderId(env, email) {
  const setup = await waffoReady(env);
  if (!setup) return null;
  const mode = waffoMode(env);
  const query = `query ($storeId: String!) { subscriptionOrders(storeId: $storeId) { id buyerEmail status billingPeriod currentPeriodEnd testMode createdAt subscriptionProduct { id name } } }`;
  const res = await waffoPost(env, "/v1/graphql", { query, variables: { storeId: setup.store_id } });
  const orders = res.data?.data?.subscriptionOrders || res.data?.subscriptionOrders || [];
  if (res.status >= 300 || !Array.isArray(orders)) return null;
  const productIds = new Set([setup.products.monthly, setup.products.yearly]);
  const mine = orders.filter((o) => String(o.buyerEmail || "").toLowerCase() === email
    && productIds.has(o.subscriptionProduct?.id) && Boolean(o.testMode) === mode.test
    && ["active", "past_due", "pending"].includes(String(o.status || "").toLowerCase()));
  mine.sort((a, b) => Date.parse(b.currentPeriodEnd || b.createdAt || 0) - Date.parse(a.currentPeriodEnd || a.createdAt || 0));
  return mine[0]?.id || null;
}
async function waffoCancel(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required", sign_in: "/api/auth/google/start?returnTo=/account/" }, 401);
  if (!kvBound(env)) return kvNotBound();
  const user = await loadUser(env, session.email);
  if (!proActive(user, env)) return json({ ok: false, error: "no_active_subscription" }, 400);
  const accessUntil = new Date(user.pro_until).toISOString();
  if (["canceling", "canceled", "subscription.canceling", "subscription.canceled"].includes(user.subscription_status)) {
    return json({ ok: true, already_canceling: true, status: "canceling", access_until: accessUntil, ...accountView(user, env) });
  }
  if (user.pro_source === "reviewer" || !waffoConfigured(env)) {
    return json({ ok: false, error: "no_billing_subscription_on_file", access_until: accessUntil, ...cancelFallback(user) }, 409);
  }
  let orderId = typeof user.waffo_order_id === "string" && user.waffo_order_id.startsWith("ORD_") ? user.waffo_order_id : null;
  if (!orderId) { try { orderId = await findWaffoOrderId(env, session.email.toLowerCase()); } catch { orderId = null; } }
  if (!orderId) return json({ ok: false, error: "subscription_order_not_found", access_until: accessUntil, ...cancelFallback(user) }, 409);
  let res;
  try { res = await waffoPost(env, "/v1/actions/subscription-order/cancel-order", { orderId }); }
  catch { return json({ ok: false, error: "cancel_request_failed", access_until: accessUntil, ...cancelFallback(user) }, 502); }
  const d = unwrap(res.data) || {};
  if (res.status >= 300 || !["canceling", "canceled"].includes(d.status)) {
    const msg = res.data?.errors?.[0]?.message || d.message || null;
    // Already canceling/canceled at Waffo counts as done, not an error.
    if (msg && /current status: (canceling|canceled)/.test(msg)) {
      user.subscription_status = "canceling"; user.waffo_order_id = orderId;
      user.cancel_requested_at = user.cancel_requested_at || new Date().toISOString();
      user.updated_at = new Date().toISOString();
      await kvPut(env, userKey(session.email), user);
      return json({ ok: true, already_canceling: true, status: "canceling", access_until: accessUntil, ...accountView(user, env) });
    }
    return json({ ok: false, error: "cancel_failed", http_status: res.status, waffo_message: msg, access_until: accessUntil, ...cancelFallback(user) }, 502);
  }
  user.subscription_status = d.status; // canceling (period end) | canceled
  user.waffo_order_id = orderId;
  user.cancel_requested_at = new Date().toISOString();
  user.updated_at = new Date().toISOString();
  // pro_until unchanged: entitlement runs to the end of the paid period.
  await kvPut(env, userKey(session.email), user);
  return json({ ok: true, status: d.status, access_until: accessUntil, ...accountView(user, env) });
}

async function waffoReconcile(request, env) {
  const session = await readSession(request, env);
  if (!session) return json({ error: "auth_required" }, 401);
  if (!kvBound(env)) return kvNotBound();
  const user = await loadUser(env, session.email);
  const view = accountView(user, env);
  return json({ ok: true, upgraded: view.pro_active || view.reports_unlocked_count > 0, ...view,
    environment: waffoMode(env).environment,
    hint: "If you just paid, the webhook may still be in flight — wait a minute and reload. If it persists, email hello@humandesignchart.online with your order id." });
}
async function payStatus(env) {
  const mode = waffoMode(env);
  const setup = await waffoReady(env);
  return json({
    keysBound: waffoConfigured(env), ready: Boolean(setup),
    environment: mode.environment, test_mode: mode.test,
    mode: setup ? (mode.test ? "test" : "live") : "setup",
    provider: "waffo", sign_in_ready: googleConnected(env), llm_ready: Boolean(String(env.SENSENOVA_API_KEY || "").trim()),
    products: Object.entries(PRODUCTS).map(([plan, p]) => ({ plan, name: p.name, amount: p.amount, currency: "USD", kind: p.kind, billingPeriod: p.billingPeriod ?? null })),
  });
}


async function saveChart(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  if (!kvBound(env)) return kvNotBound();
  let body; try { body = await request.json(); } catch { return json({ error: "bad_json" }, 400); }
  const email = String(body.email || "").trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json({ error: "invalid_email" }, 400);
  if (body.optIn !== true) return json({ error: "opt_in_required" }, 400);
  const link = String(body.link || "").slice(0, 500);
  if (!link.startsWith("https://humandesignchart.online/")) return json({ error: "invalid_link" }, 400);
  const key = "saved-chart:" + email;
  const prev = await kvJson(env, key);
  const charts = prev && Array.isArray(prev.charts) ? prev.charts : [];
  charts.unshift({ link, type: String(body.type||"").slice(0,40), profile: String(body.profile||"").slice(0,10), savedAt: new Date().toISOString() });
  await kvPut(env, key, { email, optIn: true, charts: charts.slice(0, 20) });
  return json({ ok: true, saved: true });
}

const SERVER_ONLY_EVENTS = new Set([
  "checkout_started",
  "checkout_completed",
  "checkout_error",
  "checkout_expired",
  "payment_failed",
  "purchase",
  "refund",
  "paid_task",
]);
const EVENT_NAME_RE = /^[a-z][a-z0-9_]{1,39}$/;
const COMMIT_RE = /^[0-9a-f]{40}$/;
const VERSION_RE = /^[A-Za-z0-9._:-]{1,80}$/;

function randomEventId(prefix) {
  const bytes = crypto.getRandomValues(new Uint8Array(8));
  return `${prefix}_${[...bytes].map((b) => b.toString(16).padStart(2, "0")).join("")}`;
}

// Build markers are first-party only: a validated site_version_id from the
// deployed build, otherwise its immutable 40-hex commit. Omit if unavailable.
function trustedBuildMarker(env) {
  const version = String(env?.SHIPSITE_EVENT_VERSION || "").trim();
  if (version && VERSION_RE.test(version)) return { site_version_id: version };
  const commit = String(env?.SHIPSITE_DEPLOY_COMMIT || env?.SHIPSITE_DEPLOYMENT_COMMIT || "").trim().toLowerCase();
  return COMMIT_RE.test(commit) ? { site_commit_sha: commit } : {};
}

// Browser-supplied props: keep short scalars, but build markers are first-party.
// A page may echo the deployed build's site_version_id (validated against the
// environment) but can never claim a commit sha or invent a version.
function browserEventProps(env, value) {
  const source = value && typeof value === "object" && !Array.isArray(value) ? value : {};
  const envVersion = String(env?.SHIPSITE_EVENT_VERSION || "").trim();
  const versionTrusted = Boolean(envVersion && VERSION_RE.test(envVersion));
  const props = {};
  for (const [key, item] of Object.entries(source)) {
    if (!/^[a-z][a-z0-9_]{0,39}$/.test(key)) continue;
    if (key === "site_commit_sha") continue;
    if (key === "site_version_id") {
      if (versionTrusted && typeof item === "string" && item.trim() === envVersion) {
        props.site_version_id = envVersion;
      }
      continue;
    }
    if (typeof item === "string") props[key] = item.slice(0, 160);
    else if (typeof item === "number" && Number.isFinite(item)) props[key] = item;
    else if (typeof item === "boolean") props[key] = item;
  }
  return props;
}

async function writeSiteEvent(env, { name, path: eventPath, props, sid = "", server = false }) {
  if (!env.DB || typeof env.DB.prepare !== "function") return { ok: false, error: "events_database_not_bound" };
  const cleanName = String(name || "");
  if (!EVENT_NAME_RE.test(cleanName)) return { ok: false, error: "invalid_event_name" };
  if (SERVER_ONLY_EVENTS.has(cleanName)) return { ok: false, error: "server_only_event" };
  const cleanPath = String(eventPath || "/").slice(0, 500);
  const cleanProps = browserEventProps(env, props);
  if (server) {
    delete cleanProps.site_version_id;
    delete cleanProps.site_commit_sha;
    Object.assign(cleanProps, trustedBuildMarker(env));
  }
  const cleanSid = String(sid || "").slice(0, 64);
  const id = randomEventId(server ? "evs" : "evt");
  const occurredAt = new Date().toISOString();
  await env.DB.prepare(
    "INSERT INTO shipsite_events (id, name, path, props, occurred_at, sid) VALUES (?, ?, ?, ?, ?, ?)",
  ).bind(id, cleanName, cleanPath, JSON.stringify(cleanProps), occurredAt, cleanSid).run();
  return { ok: true, id, name: cleanName, path: cleanPath, props: cleanProps, occurred_at: occurredAt, sid: cleanSid };
}

async function siteEvents(request, env) {
  if (request.method !== "POST") return json({ error: "method_not_allowed" }, 405);
  let body; try { body = await request.json(); } catch { return json({ error: "bad_json" }, 400); }
  if (!body || typeof body !== "object" || Array.isArray(body)) return json({ error: "bad_request" }, 400);
  const name = String(body.name || "");
  if (!EVENT_NAME_RE.test(name)) return json({ error: "invalid_event_name" }, 400);
  if (SERVER_ONLY_EVENTS.has(name)) return json({ error: "server_only_event" }, 400);
  if (!env.DB || typeof env.DB.prepare !== "function") return json({ error: "events_database_not_bound" }, 503);
  try {
    const stored = await writeSiteEvent(env, {
      name,
      path: body.path,
      props: body.props,
      sid: body.sid,
    });
    return json({ ok: true, event: stored }, 201);
  } catch (error) {
    console.error("site event write failed", error instanceof Error ? error.message : String(error));
    return json({ error: "event_write_failed" }, 500);
  }
}

async function handleApiInner(request, env) {
  const url = new URL(request.url);
  const path = url.pathname.replace(/\/+$/, "") || "/";
  if (path === "/api/_site/events") return siteEvents(request, env);
  if (path === "/api/auth/config") return json({ sign_in_ready: googleConnected(env), google: googleConnected(env) ? { clientId: env.GOOGLE_CLIENT_ID } : null });
  if (path === "/api/auth/google/start" || path === "/api/auth/google" || path === "/auth/google") return googleStart(request, env, url);
  if (path === "/api/auth/google/callback" || path === "/auth/google/callback") return googleCallback(request, env, url);
  if (path === "/api/auth/me" || path === "/auth/me") return authMe(request, env);
  if (path === "/api/auth/logout" || path === "/auth/logout") return logout(request);
  if (path === "/api/report/access") return reportAccess(request, env, url);
  if (path === "/api/report/generate") return reportGenerate(request, env);
  if (path === "/api/save-chart") return saveChart(request, env);
  if (path === "/api/pay/status") return payStatus(env);
  if (path === "/api/waffo/admin-setup") return waffoAdminSetup(request, env, url);
  if (path === "/api/waffo/checkout" || path === "/api/pay/checkout") return waffoCheckout(request, env);
  if (path === "/api/waffo/webhook") return waffoWebhook(request, env);
  if (path === "/api/pay/reconcile" || path === "/api/waffo/reconcile") return waffoReconcile(request, env);
  if (path === "/api/pay/cancel" || path === "/api/waffo/cancel-subscription") return waffoCancel(request, env);
  return json({ error: "not_found" }, 404);
}

export async function handleApi(request, env) {
  const response = await handleApiInner(request, env);
  return withProductionCsp(response);
}
