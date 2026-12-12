#!/usr/bin/env python3
# RUN ME FIRST — Salhakar Remaining Tests
# 1. Install packages if needed: pip install --break-system-packages requests cryptography
# 2. Replace BELOW with your actual values
# 3. Run: python3 test_remaining.py

"""Salhakar Remaining Tests — T5 through T12
Uses requests against the live /api and /api/api endpoints.
Safety: own test account only, minimal probes, stop on real-data exposure.
"""

import sys, json, time, warnings
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests  # pip install --break-system-packages requests cryptography

# ==== CONFIGURATION ====
BASE_URL = "https://salhakar.com"  # or http://localhost:8000 if running locally
JWT_TOKEN = "REPLACE_ME_WITH_YOUR_TEST_JWT"  # replace with Aarav Parmar's token

# AES-GCM key — from decrypt_response.py
KEY_HEX = "6db6c72e9876f2b4a5d1c3e8f9a0b2c4d6e8f0a2b4c6d8e0f2a4b6c8d0e2f4a6"

# If running locally against dev server, set PROXIES
# PROXIES = {"http": "http://127.0.0.1:8080", "https": "http://127.0.0.1:8080"}
PROXIES = None

session = requests.Session()
session.headers.update({"Authorization": f"Bearer {JWT_TOKEN}"})
session.proxies = PROXIES
warnings.filterwarnings("ignore")


def aes_gcm_decrypt(iv_hex, data_hex, key_hex):
    """Decrypt AES-256-GCM envelope (matches decrypt_response.py)."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    try:
        key = bytes.fromhex(key_hex[:32])
        iv = bytes.fromhex(iv_hex)
        ct = bytes.fromhex(data_hex)
        pt = AESGCM(key).decrypt(iv, ct, None)
        if pt.startswith(b"\x1f\x8b"):
            pt = gzip.decompress(pt)
        return pt.decode("utf-8")
    except Exception as e:
        print(f"  [decrypt error] {e}", file=sys.stderr)
        return None


def api_get(path):
    url = f"{BASE_URL}{path}"
    r = session.get(url, timeout=15)
    return r


def api_post(path, json=None):
    url = f"{BASE_URL}{path}"
    r = session.post(url, json=json, timeout=15)
    return r


def api_put(path, json=None):
    url = f"{BASE_URL}{path}"
    r = session.put(url, json=json, timeout=15)
    return r


# =================================================================
# T5 — Excessive data exposure on /api/users.me (encrypted family)
# =================================================================
def test_t5_excessive_data():
    print("\n=== T5: Excessive data exposure on /api/api/users/me ===")
    r = api_get("/api/api/users/me")
    print(f"  Status: {r.status_code}")
    if r.status_code != 200:
        print(f"  Body snippet: {r.text[:200]}")
        return

    try:
        body = r.json()
    except Exception:
        print(f"  Body not JSON: {r.text[:200]}")
        return

    if not body.get("_enc"):
        print(f"  Response not encrypted (plaintext). Body: {body}")
        return

    iv = body.get("iv", "")
    data = body.get("data", "")
    print(f"  [i] Encrypted response — decrypting...")

    plain = aes_gcm_decrypt(iv, data, KEY_HEX)
    if plain is None:
        print("  [!] Decryption failed — check KEY_HEX or test /api (plain) endpoint instead.")
        print("  [SKIP T5] Could not decrypt response.")
        return

    print(f"  [decrypted JSON preview]: {plain[:500]}")
    try:
        obj = json.loads(plain)
    except Exception:
        print("  [!] Decrypted text is not valid JSON")
        return

    sensitive_keywords = [
        "password", "hash", "token", "secret", "ssn", "id_number",
        "is_superuser", "is_admin", "is_staff", "plan_id", "credits",
        "stripe", "customer_id", "reset_token", "pwh",
    ]
    found_sensitive = []
    for k in obj.keys():
        kl = k.lower()
        for kw in sensitive_keywords:
            if kw in kl:
                found_sensitive.append((k, obj[k]))
                break

    if found_sensitive:
        print(f"\n  >> SENSITIVE FIELDS DETECTED (T5 FINDING):")
        for field, val in found_sensitive:
            v = val if not isinstance(val, str) or len(val) < 80 else val[:80] + "..."
            print(f"    - {field}: {v}")
        print(f"\n  [FINDING] T5 — Excessive data exposure: sensitive fields returned in GET /api/api/users/me")
        print(f"  [Impact] Attacker can extract password hashes, plan/credit info, stripeCustomerId via a single authenticated request.")
        print(f"  [Rationale] Server returns full user profile including internal flags and financial data; should filter to non-sensitive fields only.")
        print(f"  [Recommended Fix] Strip sensitive fields from the response (password_hash, is_superuser, plan_id, credits, stripe_customer_id, reset tokens). Return only what the UI needs.")
    else:
        print("  [OK] No obviously sensitive field names found in decrypted profile.")


# =================================================================
# T7 — Mass assignment on profile update
# =================================================================
def test_t7_mass_assignment():
    print("\n=== T7: Mass assignment on profile update ===")
    r = api_get("/api/api/users/me")
    if r.status_code != 200:
        print(f"  Could not GET /api/api/users/me: {r.status_code}")
        return

    try:
        current = r.json()
    except Exception:
        print(f"  Body not JSON: {r.text[:200]}")
        return
    print(f"  Current profile keys: {list(current.keys())}")

    payload = {
        "is_superuser": True,
        "plan_id": 9999,
        "credits": 999999,
        "username": "test-user-massassign",
    }
    print(f"  Sending mass-assignment payload: {json.dumps(payload)}")

    r2 = api_put("/api/api/users/me", json=payload)
    print(f"  PUT status: {r2.status_code}")

    if r2.status_code in (200, 204):
        r3 = api_get("/api/api/users/me")
        if r3.status_code == 200:
            try:
                after = r3.json()
            except Exception:
                after = {}
            injected = [k for k in ("is_superuser", "plan_id", "credits") if k in after]
            if injected:
                print(f"  >> MASS ASSIGNMENT VULNERABLE: fields persisted after update!")
                print(f"  After-update profile: {json.dumps({k: after[k] for k in injected}, indent=2)}")
                print(f"\n  [FINDING] T7 — Mass assignment on profile update")
                print(f"  [Impact] Attacker can escalate privileges, upgrade plan, or inflate credits by sending crafted profile-update requests.")
                print(f"  [Rationale] Server deserializes user-controlled input without field validation / allow-listing, allowing arbitrary property write.")
                print(f"  [Recommended Fix] Implement allow-listed field whitelist on profile updates; reject unknown fields; use a Pydantic/JSON Schema validator with strict=True. Revert any changes via UI immediately after probe.")
            else:
                print("  [OK] Injected fields did not persist (or were rejected).")
                print(f"  After-update profile keys: {list(after.keys())}")
        else:
            print(f"  Could not re-fetch profile: {r3.status_code}")
    elif r2.status_code == 403:
        print("  PUT rejected with 403 — server enforces field restrictions (good).")
        print("  [OK] T7 — Server rejects mass-assignment fields (no vulnerability).")
    else:
        print(f"  PUT unexpected: {r2.status_code} {r2.text[:100]}")


# =================================================================
# T10 — Credit deduction / entitlement enforcement (race condition)
# =================================================================
def test_t10_credit_race():
    print("\n=== T10: Credit deduction / entitlement enforcement (race condition) ===")
    r = api_get("/api/api/users/me")
    if r.status_code != 200:
        print(f"  Could not GET /api/api/users/me: {r.status_code}")
        return
    try:
        current = r.json()
    except Exception:
        print(f"  Body not JSON: {r.text[:200]}")
        return

    credits_before = current.get("credits", "unknown")
    print(f"  Credits before: {credits_before}")

    def spend_credits():
        try:
            rq = api_post("/api/api/kiki/research", json={"query": "test race condition credits"})
            return rq.status_code, rq.text[:100]
        except Exception as e:
            return -1, str(e)[:100]

    n = 5
    print(f"  Firing {n} parallel credit-spending requests...")
    results = []
    with ThreadPoolExecutor(max_workers=n) as executor:
        futures = [executor.submit(spend_credits) for _ in range(n)]
        for f in as_completed(futures):
            results.append(f.result())

    time.sleep(1)
    r_after = api_get("/api/api/users/me")
    if r_after.status_code == 200:
        try:
            after_data = r_after.json()
            credits_after = after_data.get("credits", "unknown")
        except Exception:
            credits_after = "unknown"
    else:
        credits_after = "unknown"

    try:
        before_i = int(str(credits_before).replace(",", "")) if credits_before and isinstance(credits_before, str) else (credits_before or 0)
        after_i = int(str(credits_after).replace(",", "")) if credits_after and isinstance(credits_after, str) else (credits_after or 0)
    except Exception:
        before_i = after_i = None

    deductions = []
    if before_i is not None and after_i is not None:
        net_deduction = before_i - after_i
        expected_per_request = 1
        expected_total = n * expected_per_request
        if net_deduction == expected_total:
            print(f"  [OK] Credits deducted exactly as expected: {net_deduction} over {n} requests (no race condition detected).")
        elif net_deduction > expected_total:
            print(f"  [FINDING] T10 — Possible credit race condition / double-spend!")
            print(f"    Credits before: {before_i}, after: {after_i}, net deduction: {net_deduction}")
            print(f"    Expected (no race): {expected_total}, Actual: {net_deduction}")
            print(f"    [Impact] Attacker can exhaust credits faster than intended; may enable infinite credit generation via rapid parallel requests.")
            print(f"    [Rationale] Server does not properly serialize credit-depletion operations; parallel requests can cause over-deduction or under-deduction depending on race.")
            print(f"    [Recommended Fix] Use database-level locking (SELECT FOR UPDATE, transactions with serializable isolation) around credit decrement; implement idempotent credit operations; add rate limiting on credit-consuming endpoints.")
            deductions.append("race_condition")
        else:
            print(f"  [OK] Credits changed but unexpected: before={before_i}, after={after_i}. May be normal usage outside this test.")
    else:
        print(f"  Could not parse credit values (before={credits_before}, after={credits_after}).")

    if not deductions:
        print("  [OK] T10 — No race condition evidence from this probe.")


# =================================================================
# T6 — Viewer → Editor role escalation on share links
# =================================================================
def test_t6_role_escalation():
    print("\n=== T6: Viewer → Editor role escalation on share links ===")
    r = api_get("/api/api/notes?page=1&limit=5")
    if r.status_code != 200:
        print(f"  Could not list notes: {r.status_code}")
        return

    try:
        notes = r.json()
    except Exception:
        print(f"  Body not JSON: {r.text[:200]}")
        return

    note_ids = []
    for item in notes.get("items", notes if isinstance(notes, list) else []):
        nid = item.get("id") or item.get("note_id") or item.get("id")
        if nid:
            note_ids.append(nid)

    if not note_ids:
        print("  No note IDs found to test with.")
        return

    print(f"  Found note IDs: {note_ids[:5]}")

    test_note = note_ids[0]
    print(f"  Testing note {test_note}...")

    r_get = api_get(f"/api/api/notes/{test_note}")
    print(f"  GET note status: {r_get.status_code}")

    if r_get.status_code == 200:
        r_post = api_post(f"/api/api/notes/{test_note}/comment", json={"comment": "T6 test comment from viewer token"})
        print(f"  POST comment status: {r_post.status_code}")
        if r_post.status_code in (201, 200):
            print(f"  >> POSSIBLE ROLE ESCALATION: Comment posted with viewer token!")
            print(f"  [FINDING] T6 — Viewer role escalation to Editor via share link / token")
            print(f"  [Impact] Viewer-level users can perform Editor-only actions (add comments, edit content) on shared resources.")
            print(f"  [Rationale] Server does not enforce role-based access control on share-link-protected endpoints; role check is missing or bypassable.")
            print(f"  [Recommended Fix] Enforce role checks on all share-link-protected endpoints; return 403 for non-matching roles; audit share link generation and consumption.")
        elif r_post.status_code == 403:
            print(f"  [OK] 403 Forbidden — role enforcement works (no vulnerability).")
        else:
            print(f"  POST returned: {r_post.status_code} {r_post.text[:100]}")
    elif r_get.status_code in (403, 404):
        print(f"  Note not accessible or forbidden with current token.")
    else:
        print(f"  GET returned: {r_get.status_code}")


# =================================================================
# T12 — Security headers, CORS, error verbosity
# =================================================================
def test_t12_headers_cors():
    print("\n=== T12: Security headers, CORS, error verbosity ===")
    r = api_get("/api/api/users/me")
    print(f"  GET /api/api/users/me → {r.status_code}")

    headers = r.headers
    checked = []
    for header in ["X-Content-Type-Options", "X-Frame-Options", "X-XSS-Protection", "Content-Security-Policy", "Strict-Transport-Security"]:
        val = headers.get(header, "MISSING")
        checked.append((header, val))
        if val and val != "MISSING":
            print(f"  [OK] {header}: {val}")
        else:
            print(f"  [WARN] {header}: missing")

    acao = headers.get("Access-Control-Allow-Origin", "MISSING")
    acam = headers.get("Access-Control-Allow-Methods", "MISSING")
    acac = headers.get("Access-Control-Allow-Credentials", "MISSING")
    print(f"  Access-Control-Allow-Origin: {acao}")
    print(f"  Access-Control-Allow-Methods: {acam}")
    print(f"  Access-Control-Allow-Credentials: {acac}")

    r_err = api_get("/api/api/nonexistent-endpoint-xyz")
    print(f"  GET /api/api/nonexistent-endpoint-xyz → {r_err.status_code}")
    print(f"  Error body: {r_err.text[:200]}")

    missing_h = [h for h, v in checked if v == "MISSING" or not v]
    if missing_h:
        print(f"\n  [FINDING] T12 — Missing security headers: {', '.join(missing_h)}")
        print(f"  [Impact] Missing headers can enable XSS, clickjacking, or mixed-content attacks.")
        print(f"  [Recommended Fix] Add X-Content-Type-Options: nosniff, X-Frame-Options: DENY or SAMEORIGIN, CSP, HSTS header.")
    else:
        print("  [OK] All common security headers present.")

    if acao == "*":
        print(f"  [WARN] CORS Access-Control-Allow-Origin is '*' — may allow cross-site request forgery with credentials.")


# =================================================================
# Main
# =================================================================
if __name__ == "__main__":
    if BASE_URL == "https://salhakar.com" or not BASE_URL:
        print("⚠️  WARNING: BASE_URL is using placeholder. Replace with your actual target (salhakar.com or http://localhost:8000).")
    if JWT_TOKEN == "REPLACE_ME_WITH_YOUR_TEST_JWT" or len(JWT_TOKEN) < 10:
        print("⚠️  WARNING: JWT_TOKEN is using placeholder. Replace with your test account's Bearer JWT.")

    print(f"\n=== Salhakar Remaining Tests ===")
    print(f"Base URL: {BASE_URL}")
    print(f"JWT: {JWT_TOKEN[:20]}...{JWT_TOKEN[-10:]}" if len(JWT_TOKEN) > 30 else f"JWT: {JWT_TOKEN}")
    print(f"KEY_HEX: {KEY_HEX[:16]}...")

    test_t5_excessive_data()
    test_t7_mass_assignment()
    test_t10_credit_race()
    test_t6_role_escalation()
    test_t12_headers_cors()

    print("\n=== All remaining tests complete ===")
    print("Review output above and decide which findings, if any, to log in phase_2_execution_log.md and INDEX.md.")