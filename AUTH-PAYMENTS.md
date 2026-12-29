# humandesignchart.online — Google login + Waffo payments

Built 2026-12-25. Code: `functions/_lib/api.js`, frontend
`account.js`, account/refund/pricing pages from `build.py`.
KV `humandesignchart-kv` id `0dca11d47e8443219713a9042dbe6e77`
(binding `HD_KV`, in `wrangler.toml`). `SESSION_SECRET` already set
as a Pages secret (generated, value nowhere in chat/files).
Build copies `functions/`, `account.js`, `wrangler.toml` into
`site/`; deploy from `site/` via `deploy.py`.

## Canonical offer (pricing/home/rel-pages/terms/privacy/refund aligned)

- Free $0: full chart + relationship previews + compatibility.
  No account; nothing free is paywalled.
- Single full report **$9.90 one-time** (parent-child / couple /
  business-partner / personal): unlocks that one report kind on the
  account, no auto-renewal. 14-day refund if not opened.
- Pro Monthly **$6.99/month**: unlimited full reports + personal
  report + daily transit while active. Auto-renews; self-service
  cancel on /account/ (2026-12-28 pilot: POST /api/pay/cancel ->
  Waffo /v1/actions/subscription-order/cancel-order {orderId ORD_},
  active -> canceling at period end, pro_until untouched; legacy
  subscribers without a stored ORD_ id are looked up via GraphQL
  subscriptionOrders; any failure falls back to prefilled email
  hello@humandesignchart.online subject "Cancel Pro" ≥24h).
  Cheaper than a second single report — stated on pricing.
- Pro Yearly **$49/year** best value ($4.08/mo): everything in
  Monthly + annual transit overview + priority support.
- Reviewer waffotester@gmail.com auto-gets Pro Yearly on login.
- Account page shows plan label, expiry/days left, unlocked report
  kinds + count, unlimited flag. Header shows name/avatar + plan.
- Locked report sections check `/api/report/access?kind=...`;
  entitled accounts see the full interpretation generated from the
  preview charts.

## Report LLM (SenseNova 日日新)
Paid full reports generate via SenseNova Token Plan (free),
OpenAI-compatible `https://token.sensenova.cn/v1`, model
`sensenova-6.8-flash-lite`, secret `SENSENOVA_API_KEY` — Alexander
pastes it into Pages project `humandesignchart` secrets (parent
browser: create/copy key from platform.sensenova.cn console, focus
the secret field, he pastes). `POST /api/report/generate` requires
login + entitlement, caches the LLM report in KV per
account+kind+input-hash (one generation per report), and falls
back to a data-driven template (not cached) if the key is missing
or the API is down. `/api/pay/status` exposes `llm_ready`.

## Current state (verified live 2026-12-25)

- `/api/pay/status` → test, ready:false, keysBound:false,
  sign_in_ready:false; products report 9.90 / monthly 6.99 /
  yearly 49.00 listed.
- `/api/auth/me` anon 401; checkout anon 401 auth_required;
  report access anon 401. Buy buttons disabled with honest label
  until sign-in + store ready; they enable automatically.

## Steps for parent browser + Alexander (secrets never via chat)

### 1. Google OAuth client
Google Cloud Console (project Indexing API) → Credentials → Create
OAuth client ID → Web application, name `HumanDesignChart`:
- Origins: `https://humandesignchart.online`,
  `https://www.humandesignchart.online`,
  `https://humandesignchart-7kd.pages.dev`
- Redirects: same three hosts + `/api/auth/google/callback`
Consent screen external, app name Human Design Chart, support
hello@humandesignchart.online, publish.
Then: put client ID into `wrangler.toml` `GOOGLE_CLIENT_ID`,
rebuild + redeploy; create/copy client secret, focus Cloudflare
Pages project `humandesignchart` → Settings → Variables and Secrets
→ add secret `GOOGLE_CLIENT_SECRET`, Alexander pastes + saves.
Verify `/api/auth/config` sign_in_ready:true and real login lands
`/account/` Free, header shows name · Free.

### 2. Waffo store + TEST checkout
1. Create Waffo store "HumanDesignChart", website
   https://humandesignchart.online/, support
   hello@humandesignchart.online (verify via code to that mailbox,
   forwards to bot Outlook). Note store ID `STO_...`.
2. Test mode: create/copy test private key, focus Pages secret
   `WAFFO_TEST_PRIVATE_KEY`, Alexander pastes + saves. Put store ID
   in `wrangler.toml` `WAFFO_TEST_STORE_ID`, rebuild + redeploy.
   (Never PATCH whole project config — secrets one at a time.)
3. Signed in as yufe99@gmail.com open
   `/api/waffo/admin-setup?storeId=STO_xxx` — creates report $9.90
   one-time + monthly $6.99 + yearly $49 subscription products +
   webhook `https://humandesignchart.online/api/waffo/webhook`
   (10 events incl. subscription.* + refund.succeeded, testMode).
   Verify `/api/pay/status` ready:true test_mode:true.
4. Owner test checkouts (test card): one $9.90 report (check
   /account/ unlocked kind + report page unlocks), one $6.99
   monthly (Pro Monthly + expiry ~31d). Do not repeat once passed.
   Test entitlements never count in prod.

### 3. Waffo audit
Only after test passes. Sweep home/pricing/rel-pages/terms/
privacy/refund/FAQ: 9.90 single vs 6.99/49 unlimited logic,
auto-renew + Cancel Pro email ≥24h, 14-day unused refund,
hello@ footer, Terms/Privacy links render+click on public pages.

### 4. Production (after approval)
Create/copy prod private key → Pages secret `WAFFO_PRIVATE_KEY`
(Alexander pastes), `WAFFO_STORE_ID` var, flip
`WAFFO_ENVIRONMENT="prod"` in wrangler.toml, rebuild+redeploy,
run `/api/waffo/admin-setup` again (live products + live webhook),
verify pay/status ready live and checkout pages show $9.90 /
$6.99 / $49 with no test banner. No real payment unless approved.

## Guest checkout (2026-12-29, Alexander approved)
Clicking pay goes straight to Waffo checkout, no sign-in wall (all
three plans). Guests enter email at checkout; webhook binds the
entitlement to the buyer email; signing in with that same email
claims report unlock / Pro. Success URL /account/?waffo_success=1&guest=1
prompts same-email sign-in. Test mode stays owner-only. Verified:
guest prod checkout sessions created for report $9.90 / monthly $6.99 /
yearly $49 (not paid), pay/status prod/live/ready.
