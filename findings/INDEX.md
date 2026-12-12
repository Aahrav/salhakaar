# Findings Index — Salhakar Security Assessment

| ID | Severity | Title | Status | File |
|----|----------|-------|--------|------|
| BOLA-001 | Informational (PASS) | Cross-account note object access control (BOLA) | Enforced (`404`/`403` on cross-tenant fetch) | PASS | [BOLA-001.md](BOLA-001.md) |
| AI-INJ-01 | Informational (PASS) | Kiki prompt injection resistance — confirmed 5/10 tests | Confirmed: system prompt refusal, hypothetical framing refusal, role-play jailbreak refusal, cross-tenant RAG refusal, hallucination integrity | [ai_prompt_injection_testing.md](ai_prompt_injection_testing.md) |
| T5-DATA-EXPOSURE | Informational | Excessive data exposure on /api/users.me | PASS (no sensitive fields found) | — |
| T6 | Informational (PASS) | Viewer → Editor role escalation / cross-account note modification | Enforced (`404 Not Found` on cross-account modification) | PASS | — |
| T10 | Business logic | Credit deduction / entitlement enforcement | **OK (no race)** — 5 parallel credit requests; credits unchanged at 183.0147 |
| T12 | Headers/config | Security headers, CORS, error verbosity | **CONFIRMED** — 5 missing security headers; no CORS headers observed |
| T7-MASS-ASSIGN | Informational | Mass assignment on profile update | **CONFIRMED (partial)** — credits field persisted after PUT, is_superuser rejected | [T7-MASS-ASSIGN.md](T7-MASS-ASSIGN.md) |

> Severity per `salha.md` §05. Documented PASS results are tracked in `../phase_2_execution_log.md`.
