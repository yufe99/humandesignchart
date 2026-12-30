import { handleApi, eventMarker } from "../_lib/api.js";

const EVENT_NAME_RE = /^[a-z][a-z0-9_]{1,39}$/;
const SID_RE = /^[a-f0-9]{16}$/;
const SERVER_ONLY_EVENTS = new Set([
  "checkout_started",
  "checkout_completed",
  "purchase",
  "refund",
  "paid_task",
  "checkout_expired",
  "payment_failed",
  "checkout_error",
]);
const MAX_PROPS_BYTES = 2048;

function randomHex16() {
  const bytes = new Uint8Array(8);
  crypto.getRandomValues(bytes);
  return Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
}

function jsonResponse(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

const eventHits = new Map();
function eventRateLimited(request) {
  const key =
    request.headers.get("x-shipsite-qa-visit") ||
    request.headers.get("cf-connecting-ip") ||
    "unknown";
  const now = Date.now();
  const hits = (eventHits.get(key) || []).filter((t) => now - t < 60000);
  hits.push(now);
  eventHits.set(key, hits);
  return hits.length > 120;
}

async function handleSiteEvents(request, env) {
  if (request.method !== "POST") {
    return jsonResponse({ error: "method_not_allowed" }, 405);
  }
  if (eventRateLimited(request)) {
    return jsonResponse({ error: "rate_limited" }, 429);
  }
  if (!env.DB) {
    return jsonResponse({ error: "event_store_unavailable" }, 503);
  }

  let body;
  try {
    const contentType = (request.headers.get("content-type") || "").toLowerCase();
    if (contentType.includes("application/json")) {
      body = await request.json();
    } else {
      body = JSON.parse(await request.text());
    }
  } catch {
    return jsonResponse({ error: "bad_json" }, 400);
  }

  if (!body || typeof body !== "object" || Array.isArray(body)) {
    return jsonResponse({ error: "bad_json" }, 400);
  }

  const name = typeof body.name === "string" ? body.name : "";
  if (!EVENT_NAME_RE.test(name) || SERVER_ONLY_EVENTS.has(name)) {
    return jsonResponse({ error: "invalid_event_name" }, 400);
  }

  const path = typeof body.path === "string" ? body.path.slice(0, 500) : "";
  const sid = typeof body.sid === "string" && SID_RE.test(body.sid) ? body.sid : "";

  let props = {};
  if (body.props && typeof body.props === "object" && !Array.isArray(body.props)) {
    const propsJson = JSON.stringify(body.props);
    if (propsJson.length <= MAX_PROPS_BYTES) {
      props = body.props;
    }
  }

  const marker = eventMarker(env);
  if (marker.site_version_id && !props.site_version_id) {
    props = { ...props, site_version_id: marker.site_version_id };
  } else if (marker.site_commit_sha && !props.site_version_id && !props.site_commit_sha) {
    props = { ...props, site_commit_sha: marker.site_commit_sha };
  }

  const id = "evt_" + randomHex16();
  const occurredAt = new Date().toISOString();

  try {
    await env.DB.prepare(
      "INSERT INTO shipsite_events (id, name, path, props, occurred_at, sid) VALUES (?1, ?2, ?3, ?4, ?5, ?6)"
    ).bind(id, name, path, JSON.stringify(props), occurredAt, sid).run();
  } catch {
    return jsonResponse({ error: "event_store_failed" }, 500);
  }

  return jsonResponse({ ok: true, id });
}

export const onRequest = async (context) => {
  const url = new URL(context.request.url);
  const path = url.pathname.replace(/\/+$/, "") || "/";
  if (path === "/api/_site/events") {
    return handleSiteEvents(context.request, context.env);
  }
  return handleApi(context.request, context.env);
};
