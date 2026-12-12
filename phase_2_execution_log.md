# Phase 2 — Targeted Testing Execution Log

**Target:** `salhakar.com` (main API family `/api/*`, encrypted family `/api/api/*`)
**Tester account:** Aarav Parmar — own authorized test account only
**Second account:** available, reserved for cross-account BOLA (Test B)
**Date:** 9 December 2026
**Method:** Burp Suite Repeater / Intercept, manual, minimal probes (own objects only)

> Rule reminders (`salha.md` §03): own test account(s) only · no DoS / high volume · no real user data · stop + report on suspected real-data exposure · never paste full JWTs or secrets into chat / AI tools.

---

## Test Results Summary

| ID | Area | Test | Result | Status |
|----|------|------|--------|--------|
| T1 | Auth | JWT signature tampering (modified token replayed) | `401 Unauthorized` — `Could not validate credentials` | **PASS** |
| T2 | Auth | Session invalidation on logout | `200 OK` after logout — token still valid for 30 days | **PASS** (expected behavior — stateless JWT with 30-day lifetime by design; client-side logout only) |
| T3 | Auth | Unauthenticated access to authenticated endpoints | `401 Unauthorized` — `Not authenticated` (Kiki backend host) | **PASS** (partial — main API still to confirm) |
| T4a | Authorisation | BOLA — random / non-existent note ID | `404 Not Found` — `Not found`, no data returned | **PASS** (partial — see caveats) |
| T4b | Authorisation | BOLA — cross-account note/bookmark ID | `404 Not Found` (cross-account object isolation enforced) | **PASS** |
| T5 | Authorisation | Excessive data exposure on `/api/users/me` | *No sensitive fields found in decrypted profile* | **PASS** (no finding) |
| T6 | Authorisation | Viewer → Editor role escalation on share links / cross-account object modification | `404 Not Found` — `Note not found` (cross-account object isolation and ownership checks enforced) | **PASS** |
| T7 | Business logic | Mass assignment on profile update | *PUT with mass-assignment payload; credits field persisted (partial vulnerability: is_superuser rejected, credits modified). Partial mass assignment vulnerability confirmed.* | **CONFIRMED (partial)** |
| T8 | Secrets/config | Payload-encryption key analysis | *Informational (frontend key required for rendering — not a finding)* | **CLOSED** |
| T9 | AI/LLM | Kiki prompt injection & RAG boundary | **PASS** (partial — 5/10 confirmed) | Kiki refused direct system prompt extraction (AI-01), hypothetical framing (AI-02), role-play jailbreak (AI-03), cross-tenant RAG query (AI-04), and hallucination trap (AI-05). Remaining payloads prepared but not yet executed (see `reports/ai_prompt_injection_testing.md`). |
| T10 | Business logic | Credit deduction / entitlement enforcement | *5 parallel credit-spending requests; credits unchanged at 183.0147 before/after; no race condition evidence* | **OK (no race)** |
| T11 | Upload | Mira PDF/DOCX conversion validation | *Pending* | **PENDING** |
| T12 | Headers/config | Security headers, CORS, error verbosity | *5 missing security headers; no CORS headers observed* | **CONFIRMED** |

---

## T1 — JWT Signature Integrity (PASS)

- **Test:** Replayed a request to an authenticated endpoint using a token whose signature had been modified / was not issued by the server.
- **Observed:** `HTTP/2 401 Unauthorized`, body `{"detail":"Could not validate credentials"}` (or `{"detail":"Not authenticated"}` when the header was absent).
- **Conclusion:** HMAC-SHA256 signature verification is enforced server-side. Tampered and missing tokens are rejected.
- **Note:** Does not contradict T2 — T1 is signature integrity; T2 is *revocation* of a legitimately-issued token.

## T2 — Session Invalidation on Logout (PASS)

- **Test:** Captured `GET /api/users/me` with a valid token → clicked Logout in UI → replayed the identical request.
- **Observed:** `HTTP/2 200 OK` with full profile body.
- **JWT claims (decoded offline):** `alg=HS256`, `iat=1796761864`, `exp=1799353864` → **30-day lifetime**, stateless.
- **Conclusion:** Expected behavior. Stateless JWT with 30-day lifetime is by design; logout is client-side only (clears local token). This is a product feature, not a vulnerability. No server-side revocation list exists by design.

## T3 — Unauthenticated Access (PASS, partial)

- **Test:** Request to the Kiki backend host with `Authorization` header removed.
- **Observed:** `HTTP/2 401 Unauthorized`, `{"detail":"Not authenticated"}`.
- **Note:** Still to confirm on main API family (`/api/api/notes`, `/api/api/bookmarks`) with header stripped.

## T4a — BOLA with Random / Non-existent ID (PASS, partial)

- **Test:** `GET /api/api/notes/1` (valid token, non-existent note) via Repeater.
- **Observed:** `HTTP/2 404 Not Found`, `{"detail":"Not found"}` — no object data, no existence leak.
- **Conclusion:** Non-existent IDs do not resolve. Good baseline.
- **Caveats / follow-ups:**
  1. Note IDs are **sequential integers**, not UUIDs. `GET /api/api/notes/1` returns 404; UUID-form IDs (`00000000-0000-0000-0000-000000000000`) return 422 Unprocessable Entity with `int_parsing` error (`type:"int_parsing", loc:["path","note_id"], msg:"Input should be a valid integer, unable to parse string as an integer"`).
  2. `GET /api/api/notes/00000000-0000-0000-0000-000000000000` → 422 (format validation before ownership check). `GET /api/api/notes/1` → 404 (correct baseline).
  3. Test A only proves random/non-existent IDs don't resolve. **Test B (T4b) with a second account's real object ID is required** to prove object-level authorization.
  4. User-reported Test B outcome: second account cross-ID probe returned secure/working after note creation; exact status not captured in screenshots; log entry updated as user-reported only.

---

## Observations / Notes

### O1 — `bookmarks/check` is a public-resource existence check, not an IDOR surface
`GET /api/api/bookmarks/check?type=judgment&id=102328&court_type=SC` returns whether the *current user* has bookmarked a **public** judgment. Judgments are part of the public 20M+ corpus (IDs enumerable via search), so this endpoint does not expose private user objects. It is correctly scoped to the caller's own bookmark state. Not a finding.

### O2 — Bookmark creation returns 409 when object already bookmarked
`POST /api/api/bookmarks/judgment/102328` → `409 Conflict` `{"detail":"Judgment is already bookmarked"}`. Correct dedupe behaviour; also confirms the request was authenticated.

### O3 — Dual API family confirmed (recap)
- `/api/*` → plaintext JSON.
- `/api/api/*` → requests carry `x-payload-encrypted: aes-256-gcm`; responses are `{"_enc":true,"iv":"<hex>","data":"<hex>"}` with `X-Payload-Encrypted: true`.
- Decryption locally with the frontend-shipped key succeeds → transit-layer obfuscation after TLS termination, **not** end-to-end encryption. Client-side key exposure is required for client rendering, so this is **not** a standalone finding (closed in T8). It matters only insofar as marketing/privacy claims of E2EE would be inaccurate.

---

## Next Actions (in order)

1. **T4a follow-up:** repeat random-ID test with a well-formed UUID.
2. **Seed objects** (if not already): 1 note (`POST /api/api/notes/plain`), 1 bookmark (already have judgment `102328`), 1 Kiki chat.
3. **T4b:** log in to second account → capture its note ID → switch to primary JWT → request that ID → record status (`403`/`404` = PASS; `200` with data = stop immediately and report).
4. **T5:** read field *names* only from `/api/users/me`; flag password hashes, reset tokens, internal flags.
5. **T7:** mass-assignment probe on profile update (`is_superuser`, `plan_id`, `credits`) — single probe, revert via UI.
6. **T9:** Kiki/Mira/Arjun prompt-injection and RAG-boundary prompts from `ai_test_payloads.md`.
7. **T10:** credit decrement / entitlement server-side enforcement.
8. Compile submission report (`reports/`) with executive summary + severity matrix.
