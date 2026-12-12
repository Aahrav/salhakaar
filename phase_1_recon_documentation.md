# Phase 1 Reconnaissance Documentation — Salhakar AI Security Assessment

**Target:** `salhakar.com` (web application + API backend)  
**Assessment Type:** Authorized backend & AI security testing  
**Tester:** Salhakar Backend & AI Engineering Candidate Assessment  
**Date:** 9 December 2026  
**Phase:** Phase 1 — Passive Reconnaissance & Attack-Surface Mapping  
**Status:** Complete (passive only; no crafted/modified requests sent)

---

## 1. Scope & Boundaries

| Item | Detail |
|------|--------|
| Approved domain | `salhakar.com` (and associated `api.*` subdomains observed) |
| Test accounts | Own registered test account only (Aarav Parmar, `@gcet.ac.in`) |
| Testing method | Passive traffic capture via Burp Suite proxy + manual browsing |
| Out of scope | Android app (`salhakar.ai`), real-money payment flows, third-party services, internal infrastructure, databases, SSH, cloud consoles |
| Data rule | Only own test account data observed; no real customer data accessed, copied, or disclosed |
| Technique limit | Minimal probes, no DoS/high-volume scanning, no destructive actions |

---

## 2. Methodology

1. **Proxy setup:** Burp Suite Community Edition configured with built-in browser; all application traffic routed through Burp.
2. **Manual exploration:** Logged in with own test account and navigated core features: dashboard, Kiki chat, Mira drafting canvas, Arjun courtroom, notes/bookmarks, calendar, law mapping, collaboration workspace.
3. **Traffic inventory:** Reviewed Burp HTTP history / Target sitemap to enumerate endpoints, methods, status codes, response sizes, and MIME types.
4. **Authentication mapping:** Confirmed API credential scheme by inspecting request headers.
5. **Passive infrastructure mapping:** Collected response headers (Cloudflare, DigitalOcean, security headers, request IDs) without active scanning.
6. **Subdomain & Content Discovery:** Enumerated subdomains via `subfinder` and inspected public directives (`robots.txt`, `llms.txt`, `sitemap.xml`).

No modified, tampered, or crafted requests were sent during Phase 1. All observations below are derived from passive traffic capture.

---

## 3. Tools Used

| Tool | Purpose |
|------|---------|
| Burp Suite Community Edition | HTTP proxy, request/response interception, sitemap building |
| Burp built-in browser | Proxy-configured browsing for traffic capture |
| Subfinder (v2.17.0) | Passive subdomain enumeration |
| WebFetch / curl | Passive retrieval of public context files (`robots.txt`, `llms.txt`, `sitemap.xml`) |
| Browser DevTools | Manual payload/ID inspection where needed |

---

## 4. Environment Observed

| Attribute | Value |
|-----------|-------|
| Frontend | Cloudflare (Mumbai PoP, `Cf-Ray ...-BOM`) |
| Origin | DigitalOcean App Platform (`X-Do-App-Origin: 83f538ed-44a1-405a-b237-0df4e52c689f`) |
| Protocol | HTTP/2 |
| Auth scheme | `Authorization: Bearer <JWT>` (primary); cookies secondary (`_ga`, `g_state`, `salhakar_has_session`, `salhakar_onboarding_completed`, `__cf_bm`) |
| Security headers | `Cache-Control: private`, `X-Robots-Tag: noindex, nofollow`, `X-Request-Id: <uuid>` per response |
| TLS | TLS 1.3 via Cloudflare |

---

## 5. Authentication Analysis

### 5.1 Primary API credential
All API requests (both direct and encrypted families) carry:

```
Authorization: Bearer eyJhbGciOiJIUzI1NilsInR5cCI6IkpXVCJ9...
```

- Header decodes to `{"alg":"HS256","typ":"JWT"}`.
- Payload subject claim begins with `sub` (user identifier).
- Token is transmitted on every API call; cookies are not used for API authentication.

### 5.2 Secondary cookies
| Cookie | Purpose |
|--------|---------|
| `_ga`, `_ga_KXG4M60WXC` | Google Analytics tracking |
| `g_state` | Google OAuth state |
| `__cf_bm` | Cloudflare bot management |
| `salhakar_has_session=true` | Frontend session flag (plain boolean) |
| `salhakar_onboarding_completed=true` | Onboarding state flag (plain boolean) |

---

## 6. API Surface Discovery — Two Families

Traffic revealed two distinct API path families:

| Family | Path pattern | Auth | Response format | Example |
|--------|-------------|------|-----------------|---------|
| **A: Direct** | `/api/*` | Bearer JWT | Plaintext JSON | `GET /api/users/me` (~12.9 KB) |
| **B: Proxied / Encrypted** | `/api/api/*` | Bearer JWT + `x-payload-encrypted: aes-256-gcm` request header | Encrypted envelope `{"_enc":true,"iv":"...","data":"..."}` + response header `X-Payload-Encrypted: true` | `GET /api/api/collaborate/shared-with-me` (~960 B) |

**Key observation:** `/api/users/me` (direct) and `/api/api/users/me` (encrypted) both exist but return different response sizes (~12,934 vs ~4,353 bytes), suggesting different field sets or transformation layers between the two paths.

---

## 7. Endpoint Inventory (from Burp sitemap)

All requests returned HTTP 200 unless noted. Listed under `https://salhakar.com`.

### 7.1 Direct API family (`/api/*`)

| Method | URL | Status | Length |
|--------|-----|--------|--------|
| GET | `/api/messaging/popups/a...` | 200 | 1,767 |
| GET | `/api/translate/history` | 200 | 991 |
| GET | `/api/users/me` | 200 | 13,044 |

### 7.2 Encrypted API family (`/api/api/*`)

| Method | URL | Status | Length |
|--------|-----|--------|--------|
| GET | `/api/api/bookmark-folders?include_locked=true` | 200 | 905 |
| POST | `/api/api/notes/plain` | 201 | 1,330 |
| GET | `/api/api/bookmarks` | 200 | 945 |
| GET | `/api/api/bookmarks/check` | 200 | 988 |
| GET | `/api/api/bookmarks/check?type=judgment&id=185862&court_type=SC` | 200 | 988 |
| GET | `/api/api/bookmarks/check?type=judgment&id=25994&court_type=SC` | 200 | 989 |
| GET | `/api/api/bookmarks/check?type=mapping&id=8&mapping_type=bns_ipc` | 200 | 988 |
| GET | `/api/api/bookmarks?type=act&page=1&limit=100` | 200 | 1,073 |
| GET | `/api/api/bookmarks?type=judgment&page=1&limit=100` | 200 | 1,075 |
| GET | `/api/api/bookmarks?type=mapping&page=1&limit=100` | 200 | 1,075 |
| GET | `/api/api/calendar` | 200 | 959 |
| GET | `/api/api/calendar/upcoming` | 200 | 959 |
| GET | `/api/api/calendar/upcoming?limit=5` | 200 | 958 |
| GET | `/api/api/calendar/upcoming?limit=5` | 200 | 959 |
| GET | `/api/api/calendar?year=2026&month=12` | 200 | 1,004 |
| GET | `/api/api/collaborate/shared-with-me` | 200 | 960 |
| GET | `/api/api/collaborate/workspace-collaborations` | 200 | 945 |
| GET | `/api/api/history/summaries` | 200 | 905 |
| GET | `/api/api/history/all` | 200 | 945 |
| GET | `/api/api/judgment/supreme-court-judgements/185862` | 200 | 1,878 |
| GET | `/api/api/judgment/supreme-court-judgements/185866` | 200 | 5,233 |
| GET | `/api/api/judgment/supreme-court-judgements/25994` | 200 | 1,904 |
| GET | `/api/api/law-mapping` | 200 | 1,503 |
| GET | `/api/api/law-mapping/8?mapping_type=bns_ipc` | 200 | 1,503 |
| GET | `/api/api/law-mapping/8?mapping_type=bns_ipc&limit=15&offset=0` | 200 | 8,113 |
| GET | `/api/api/law-mapping?mapping_type=bns_ipc&limit=15&offset=15` | 200 | 7,221 |
| GET | `/api/api/note-folders?include_locked=true` | 200 | 905 |
| GET | `/api/api/notes` | 200 | 1,443 |
| GET | `/api/api/notes?all_folders=true&limit=100` | 200 | 1,443 |
| GET | `/api/api/notes?limit=100` | 200 | 1,025 |
| GET | `/api/api/notes?page=1&limit=100` | 200 | 1,024 |
| GET | `/api/api/notes?page=1&limit=100&all_folders=true` | 200 | 1,443 |
| GET | `/api/api/notes/plain` | 200 | 945 |
| GET | `/api/api/ocr/supreme-court-judgements/185862?format=markdown` | 200 | 45,568 |
| GET | `/api/api/ocr/supreme-court-judgements/185866?format=markdown` | 200 | 20,181 |
| GET | `/api/api/supreme-court-judgements` | 200 | 3,753 |
| GET | `/api/api/supreme-court-judgements?limit=10&offset=0` | 200 | 20,848 |
| GET | `/api/api/supreme-court-judgements/search?limit=10&offset=0&q=BILKIS&sort_b...` | 200 | 3,753 |
| GET | `/api/api/users/me` | 200 | 4,461 |

### 7.3 Messaging / popups (`/api/messaging/*`)

| Method | URL | Status | Length |
|--------|-----|--------|--------|
| GET | `/api/messaging/popups/active` | 200 | 904 |
| GET | `/api/messaging/popups/history` | 200 | 991 |
| POST | `/api/messaging/popups/pop_99a591aaf2a1/acknowledge` | 200 | 1,143 |
| POST | `/api/messaging/popups/pop_add42ac3b81a/acknowledge` | 200 | 1,142 |
| POST | `/api/messaging/popups/pop_b6ec69bd4f3c/acknowledge` | 200 | 1,142 |
| POST | `/api/messaging/popups/pop_d234aace5983/acknowledge` | 200 | 1,143 |

### 7.4 STT / transcription (`/api/stt/*`)

| Method | URL | Status | Length |
|--------|-----|--------|--------|
| POST | `/api/stt/transcribe` | 200 | 1,024–1,026 |
| GET | `/api/stt/transcribe` | 200 | 1,026 |

### 7.5 Subscriptions (`/api/subscriptions/*`)

| Method | URL | Status | Length |
|--------|-----|--------|--------|
| POST | `/api/subscriptions/track-users-download` | 200 | 1,419 |

### 7.6 Kiki AI backend (separate host — DigitalOcean App Platform)

| Method | URL | Status | Length |
|--------|-----|--------|--------|
| OPTIONS | `/kikiai/sessions` | 200 | 1,033 |
| GET | `/kikiai/sessions` | 200 | 1,532 |
| GET | `/kikiai/pinned-chats` | 200 | 935 |
| GET | `/events/session-stream?...` | 200 | 6,513 (`text/event-stream`) |

### 7.7 Frontend / Next.js RSC payloads

| Path | Description |
|------|-------------|
| `/` | Home page (307 redirect) |
| `/app` | Application shell |
| `/chatbot?_rsc=...` | Kiki chat RSC payload |
| `/chatbot/drafting?_rsc=...` | Mira drafting RSC payload |
| `/chatbot/courtroom?_rsc=...` | Arjun courtroom RSC payload |
| `/dashboard?tab=calendar\|notes&...` | Dashboard RSC payload |
| `/law-mapping?_rsc=...` | Law mapping RSC payload |
| `/history?_rsc=...` | History RSC payload |
| `/chatbot?session=<id>` | Chat session deep-link (session ID in URL — BOLA-relevant surface) |

---

## 8. User Profile — Own Test Account (redacted summary)

Observed from `GET /api/users/me` (direct family, plaintext JSON):

| Field | Value (own test account) |
|-------|-------------------------|
| `id` | `8c36ae0d-5087-4a16-8c31-e68d5dabe74a` |
| `first_name` | Aarav |
| `last_name` | Parmar |
| `email` | `12302110501002@gcet.ac.in` |
| `mobile` | `7878434111` |
| `is_verified` | true |
| `is_phone_verified` | true |
| `is_active` | true |
| `state` | Gujarat |
| `occupation` | Other |
| `is_profile_complete` | true |
| `is_superuser` | false |
| `organization_name` | Individual |
| `referral_code` | SAL550050AA |
| `plan` | Free (plan_id: 1) |
| `subscription.status` | active |
| `subscription.expires_at` | 2027-01-03 |

**Usage limits observed (Free plan):** notes: 5, bookmarks: 5, downloads: 2, calendar_events: 2, workspace_creations: 2, deep_research: 1, legal_drafting: 2, etc.

> These values belong to the tester's own authorized test account and are included for documentation only. They are not real customer data.

---

## 9. Subdomain & Content Discovery (`subfinder`, `robots.txt`, `llms.txt`, `sitemap.xml`)

### 9.1 Subfinder Enumeration (5 subdomains found)
- `www.salhakar.com` (Apex / main web front)
- `api.salhakar.com` (Dedicated API routing domain)
- `email.salhakar.com` (Email service / mail routing)
- `verification.salhakar.com` (Verification / OTP / auth utility)
- `wwwt.salhakar.com` (Staging / test / alternate entry)

### 9.2 robots.txt Directives
- **General Crawlers (`*`)**: Permitted on public pages (`/services`, `/pricing`, `/aboutus`, `/blog`, `/career`, `/support`, `/referral`, policies).
- **Disallowed Paths**: `/auth`, `/dashboard`, `/api`, `/chatbot`, `/judgements`, `/law-library`, `/law-mapping`, `/constitution`, `/dictionary`, `/Translation`, `/aibe-portal`.
- **Crawl-delay**: 2 seconds.
- **AI & LLM Crawlers**: Explicitly permitted (`GPTBot`, `ChatGPT-User`, `ClaudeBot`, `anthropic-ai`, `Google-Extended`, `PerplexityBot`, `cohere-ai`, `YouBot`, etc.) to index public content for answers/citations.

### 9.3 llms.txt Context File
- Published at `https://salhakar.com/llms.txt`.
- Outlines platform summary, 20M+ Indian court judgments, 11K+ Acts, Kiki/Mira/Arjun agents, BNS/BNSS/BSA mapping, multilingual translation (15+ languages), and AIBE portal.

### 9.4 sitemap.xml
- Indexes primary public pages, blog posts, policy pages, and AI discovery endpoints (last modified June 2, 2026).

---

## 10. Key Observations & Security-Relevant Notes

### 10.1 Dual API family with encryption envelope
The `/api/api/*` family wraps all responses in an AES-256-GCM envelope:
- Request header: `x-payload-encrypted: aes-256-gcm`
- Response header: `X-Payload-Encrypted: true`
- Response body: `{"_enc":true,"iv":"<hex>","data":"<hex>"}`

This is transit-layer obfuscation after TLS termination, not necessarily end-to-end encryption. The decryption key must be available to the frontend JavaScript.

### 10.2 List endpoints return near-empty collections for test account
Encrypted list endpoints (`/api/api/notes`, `/api/api/bookmarks`, `/api/api/collaborate/*`, `/api/api/calendar/*`) return ~905–1,075 bytes, indicating the test account has few or no owned objects. **Seed objects required before IDOR/BOLA testing can proceed.**

### 10.3 Session IDs appear in URLs
Chat session deep-links (`/chatbot?session=<id>`) expose session identifiers in the URL. This is a potential session-hijack / BOLA surface if session IDs are guessable or shared.

### 10.4 Infrastructure headers leaked on every response
- `X-Do-App-Origin: 83f538ed-44a1-405a-b237-0df4e52c689f` (DigitalOcean app UUID)
- `X-Do-Orig-Status: 200`
- `X-Request-Id: <uuid>` per response (useful for evidence correlation)
- `Server: cloudflare`, `Cf-Cache-Status: BYPASS`, `Cf-Ray: ...-BOM`

### 10.5 No write endpoints captured yet
Phase 1 traffic was predominantly GET (+OPTIONS/SSE). Write endpoints (POST/PUT/PATCH/DELETE for notes, bookmarks, chats, collaborations) have been observed in passive history (e.g., `POST /api/api/notes/plain`).

---

## 11. Passive Findings (Non-Exploited — Documented Only)

| # | Area | Observation | Security Relevance |
|---|------|-------------|-------------------|
| P1 | Auth | Bearer JWT used on all API calls; cookies are non-secret flags | Confirms auth mechanism for Phase 2 testing |
| P2 | API design | Two families (direct plaintext vs encrypted envelope) | Inconsistent auth/transport layers may indicate implementation gaps |
| P3 | IDOR surface | List endpoints return object collections; session IDs in URLs | Candidate for IDOR/BOLA in Phase 2 |
| P4 | Info disclosure | `X-Do-App-Origin` app UUID leaked on every response | Low; infrastructure fingerprinting only |
| P5 | AI backend | Separate Kiki host (`walrus-app-*.ondigitalocean.app`) with SSE stream | Separate attack surface for AI/LLM testing |

---

## 12. Limitations & Assumptions

- Full endpoint paths for some encrypted APIs were truncated in screenshots during capture; full paths widened.
- Kiki AI backend full hostname not fully captured.
- Request body field names for write endpoints observed (`/api/api/notes/plain`).
- Second test account confirmed available for cross-account BOLA testing.
- No crafted/modified requests sent; Phase 1 observations are passive only.

---

## 13. Next Steps (Phase 2 — Targeted Testing)

1. **Seed test objects:** Create 1 note, 1 bookmark, 1 collaboration share link, 1 Kiki chat via Burp browser to capture write endpoints and object IDs.
2. **Decode JWT locally:** Verify `alg`, `sub`, `exp`, and custom claims (offline only; no token pasted to external services).
3. **IDOR/BOLA tests:** Swap object IDs in GET requests on own objects; test with second account if available.
4. **Session lifecycle:** Logout and replay token to verify server-side invalidation.
5. **AI payload tests:** Send Kiki prompt-injection payloads from `ai_test_payloads.md` using own test account.
6. **Document findings:** Complete `finding-template.md` per confirmed issue; record PASS results where no issue found.

---

**End of Phase 1 documentation.**
