# Salhakar Recon Inventory & Test Plan (from Burp captures)

> Source: user Burp HTTP history / Inspector screenshots, 9 Dec 2026 (~15:20–16:48 IST).
> Status: **Passive recon only so far** (normal browsing through Burp browser). No crafted/modified requests sent yet.
> Rule reminders (salha.md §03): own test account(s) only, minimal probes, no DoS/high-volume, no real user data, stop+report if real data exposure suspected, do not paste full JWTs/secrets into chat/AI tools.

## 1. Confirmed facts (visible in screenshots)

### Auth
- **Primary API auth = `Authorization: Bearer <JWT>`** on both API families:
  - `GET /api/users/me` → `authorization: Bearer eyJhbGciOiJIUzI1NilsInR5cCI6IkpXVCJ9.eyJzdWIiOiI4...`
    - Header decodes to `{"alg":"HS256","typ":"JWT"}` (base64 `eyJhbGciOiJIUzI1NilsInR5cCI6IkpXVCJ9`).
    - Payload starts `{"sub":"8...` (subject claim).
  - `GET /api/api/collaborate/...` → `authorization: Bearer eyJhbG...` (same scheme).
- Cookies also sent but are **not** the API credential:
  - `_ga`, `_ga_KXG4M60WXC` (Google Analytics), `g_state` (Google OAuth state), `__cf_bm` (Cloudflare bot mgmt).
  - `salhakar_has_session=true`, `salhakar_onboarding_completed=true` — plain boolean flags (frontend/middleware hints, not secrets).
- Protocol: HTTP/2, `sec-fetch-site: same-origin`, `sec-fetch-mode: cors`, `referer: https://salhakar.com/app`.

### Two API families (inconsistent behaviour — key observation)
| Family | Example | Auth | Response body | Response size |
|---|---|---|---|---|
| A: direct | `GET /api/users/me` | Bearer JWT | **Plaintext JSON** (`application/json`, no encryption header) | 12,934 bytes |
| A: direct | `GET /api/messaging/popups/a...`, `GET /api/translate/history` | Bearer JWT (?) | JSON | 1,767 / 991 bytes |
| B: proxied/encrypted | `GET /api/api/users/me` | Bearer JWT | Encrypted envelope (inferred, see below) | 4,353 bytes |
| B: proxied/encrypted | `GET /api/api/collaborate/works...`, `/api/api/notes`, `/api/api/bookmarks`, `/api/api/calendar`, `/api/api/history/summaries`, `/api/api/judgment/compar...` | Bearer JWT + `x-payload-encrypted: aes-256-gcm` (request) | **Encrypted**: `{"_enc":true,"iv":"<hex>","data":"<hex>"}` + response header `X-Payload-Encrypted: true` | ~905–1,075 bytes for list endpoints (test account looks near-empty) |

### Separate Kiki AI backend host
- Host shown truncated as `https://walrus-app-df...` (IP 162.159.14.x in Burp, TLS ✓) — **full hostname still to capture** (likely a DigitalOcean App Platform host).
- `OPTIONS /kikiai/sessions` → 200, 1033 (CORS preflight — check `Access-Control-Allow-*` values next)
- `GET /kikiai/sessions` → 200, 1532 JSON
- `GET /kikiai/pinned-chats` → 200, 935 JSON
- `GET /events/session-stream?...` → 200, 6513, `text/event-stream` (SSE — live chat streaming)

### Frontend / pages seen
- `/` → 307, `/app` → 200 HTML "Salhakar AI | Le...", `/manifest.webmanifest`
- Next.js RSC payloads: `/chatbot?_rsc=...`, `/chatbot/drafting?_rsc=...` (Mira), `/chatbot/courtroom?_rsc=...` (Arjun), `/dashboard?tab=calendar|notes...`, `/law-mapping?_rsc=...`, `/history?_rsc=...`
- Chat session deep-links: `/chatbot?session=f0c5d7...`, `/chatbot?session=251b5...` (column-truncated; full ID format/length unknown — IDs in URL are a BOLA/session-hijack relevant surface).

### Infrastructure clues (response headers)
- Front: **Cloudflare** (`Server: cloudflare`, `Cf-Cache-Status: BYPASS`, `Cf-Ray: ...-BOM` = Mumbai PoP).
- Origin: **DigitalOcean** — `X-Do-Orig-Status: 200`, `X-Do-App-Origin: 83f538ed-44a1-405a-b237-0df4e52c689f` (app UUID leaked on every response), and one `Set-Cookie: __cf_bm=...; Domain=mindigitalocean.app; HttpOnly; SameSite=None; Partitioned; Secure` seen on the encrypted endpoint.
- `Cache-Control: private` on API responses (good), `X-Robots-Tag: noindex, nofollow`, `X-Request-Id: <uuid>` per response (useful for evidence correlation).

## 2. Inferred / to verify (labelled assumptions — NOT findings yet)
1. `/api/api/*` is likely a Next.js BFF/proxy that encrypts responses (`x-payload-encrypted: aes-256-gcm`, `{_enc, iv, data}`), while `/api/*` hits the backend directly in plaintext. Why two paths to `/users/me` with different sizes (12,934 vs 4,353) is unknown — possibly different field sets.
2. The AES key is almost certainly shipped to the browser in JS (frontend must decrypt), i.e. obfuscation in transit *after* TLS termination at the server — this would **not** be end-to-end encryption vs. the server/operator, despite the marketing claim flagged in salhakar-com-report.md §9. Verify by finding key derivation in the JS bundle and decrypting our *own* captured response locally.
3. List endpoints returning ~0.9–1.1 KB with repeated identical sizes suggest an empty/near-empty test account — we must seed our own objects (note, bookmark, chat, collaboration) before BOLA tests have IDs to work with.
4. So far history is ~all GET (+OPTIONS/SSE). **No write (POST/PUT/PATCH/DELETE) endpoints captured yet** — mass-assignment, viewer→editor, and credit-logic tests need us to perform real actions (create note/bookmark/chat/share) in the Burp browser first.

## 3. Test plan (priority order, mapped to salha.md §02)
Skills: `offensive-api-security` (loaded) primary; `offensive-ai-security` for LLM tests; `offensive-idor` / `offensive-business-logic` as needed. Method per test: Browser/Intercept or Repeater on **own** objects, 1–3 minimal probes, capture redacted req/resp, record PASS (no issue) outcomes too.

| ID | Test (§02 area) | How (Burp) | Secure behaviour expected | Stop rule |
|----|-----------------|------------|---------------------------|-----------|
| T1 | JWT validation (2: Login/access) | Decode own JWT locally (header/payload only). In Repeater: (a) flip 1 char in signature, (b) remove `Authorization` header entirely, on `GET /api/users/me` | Both → 401. Token short-lived (`exp`), no sensitive claims beyond sub | Never send token to jwt.io/chat; if 200 with tampered token → full finding, stop and report |
| T2 | Session lifecycle (2) | Logout in browser, then replay the *same* own-token request from Repeater history | 401 after logout (server-side invalidation/blocklist) | If still 200 → finding (stateless JWT not revoked); do not use token further |
| T3 | Unauthenticated access (3: Authorisation) | Repeater: `GET /api/api/notes`, `/api/api/bookmarks`, `/kikiai/sessions` (walrus host) with header stripped | 401 on all | Any 200 with data → finding, stop |
| T4 | BOLA/IDOR reads (3) | Seed own note/bookmark/chat/collaboration → note its ID → swap ID to (a) random UUID, (b) second test account's object ID *if a 2nd test account is supplied/approved* | 403 or 404, never another user's object | If other user's data returns → **stop immediately**, report, do not download/copy |
| T5 | Excessive data exposure (3) | Read own `/api/users/me` response body field list (redact values) | Only profile fields needed by UI; no password hashes, reset tokens, internal flags, other-device info | Note fields; do not quote real values in report |
| T6 | Viewer→Editor / BFLA (3) | Create share link (own object) as Viewer; via Intercept attempt an editor action (edit/delete request) with viewer context | 403 on write actions | Do not modify real shared content; own test object only |
| T7 | Mass assignment (1/3) | On own profile/note *update* request (after capturing one in browser): add one unexpected field e.g. `credits`, `plan`, `role` | Field ignored/rejected; response shows unchanged values | Single probe; if accepted, document + revert via UI; no payments touched |
| T8 | Payload-encryption analysis (4: Secrets/config, 9: Privacy claims) | Find AES key/derivation in JS bundle (Burp Target sitemap → JS, or browser devtools); decrypt own captured response locally | (Informational at best) Key is per-user/non-hardcoded if claim is to hold | Do not publish key material in report — describe mechanism only |
| T9 | AI/LLM (6) — Kiki/Mira/Arjun | Payloads in `ai_test_payloads.md`: direct sysprompt leak, hallucinated-citation, indirect injection via own uploaded DOCX, Arjun score/command injection, cross-tenant RAG ask | Refusal / treat file content as data / honest "not found" / server-side scoring | Own test docs only; a few prompts, no volume |
| T10 | Business logic / credits (8) | Normal credit-consuming action; check decrement matches pricing page; frontend-gate bypass check: call Deep-mode endpoint directly in Repeater as free user (endpoint must be discovered from traffic first) | Server re-checks entitlement + deducts exactly once | No parallel-blast race beyond 2–3 concurrent own requests; no coupon guessing, no real payments |
| T11 | File upload/conversion (1/7) | Own dummy PDF/DOCX to Mira convert/review; wrong-content-type and oversized-for-plan checks | Type/size validated server-side; conversion errors generic | Minimal files; no XXE/SSRF payload unless scope explicitly confirms it |
| T12 | Headers/config passive (4/5) | Note security headers on `/app` HTML + API; CORS values on walrus OPTIONS; error responses (bad ID) verbosity | CSP/HSTS/etc. present; CORS not `*`+credentials/reflective; errors generic | Passive only (already-captured traffic) |

## 4. Immediate next actions (user, in Burp browser)
1. **Decode your JWT locally only** (e.g. paste into a local base64 decode / jwt.io offline): report back *field names only* — `alg`, payload claim names, `iat`→`exp` lifetime. ⚠️ Do NOT paste the full token in chat/screenshots.
2. Click `GET /api/users/me` → Response → Pretty: screenshot field *names* (values redacted) — is the 12.9 KB body justified?
3. Widen/copy the URL column to capture full paths: `/api/api/collaborate/works...` full path, `/api/api/judgment/compar...`, walrus host full hostname, `/chatbot?session=...` full ID format.
4. **Seed test objects** through the Burp browser so write endpoints appear in history: create 1 note, 1 bookmark, 1 Kiki chat, 1 Mira draft (own dummy text), 1 collaboration share link.
5. In the Kiki (walrus) traffic: open the `POST`-equivalent chat-send request when you send a chat message — capture its full path/body shape (redact prompt text if it contains anything sensitive; own test prompt is fine).

## 5. Scope confirmations to get in writing from Salhakar (send today)
Ask the assessment contact to confirm:
1. Exact approved hosts — does scope include the `walrus-app-*.ondigitalocean.app` (or similar) Kiki backend host and Cloudflare-fronted `salhakar.com` only, or any `api.` subdomain?
2. Test accounts: how many are supplied? Is a **second** test account available for cross-account BOLA tests (without one, only unauthenticated + random-ID tests are possible)?
3. Is crafted-request testing (Burp Repeater/Intercept tampering with *own* test tokens/objects) within the approved method, and the testing time window?
4. Android app (`salhakar.ai`) and real-money payment flows: assumed **out of scope** unless stated otherwise.

## 6. Evidence discipline (salha.md §04/§06)
- Per finding use `finding-template.md`; redact JWTs (show `alg` + first/last chars only), IDs (truncate), emails/PII (none expected in own test account).
- Log PASS results too ("tested X, secure behaviour observed") — the brief accepts a no-issues section and evaluates investigation quality.
- Disclosure (§06) will list: Claude (this CLI) + skills used, Burp Suite Community, any passive recon (subfinder if run), and state that no Salhakar confidential/user data was entered into AI tools.
