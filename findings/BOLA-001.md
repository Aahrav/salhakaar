# Finding BOLA-001 / IDOR Baseline: Cross-Account Note Access (PASS)

**Target:** `salhakar.com` (`/api/api/notes/{note_id}`)  
**Test Date:** 9 December 2026  
**Status:** PASS (Object-level authorization enforced)

---

## Overview
Tested for Broken Object Level Authorization (BOLA / IDOR) across user boundaries by attempting to access a note created by a secondary test account using the primary test account's JWT token.

## Test Procedure
1. Created a note in Account B, obtaining its sequential integer ID.
2. Swapped authentication context in Burp Suite to Account A's JWT token.
3. Issued `GET /api/api/notes/{account_b_note_id}`.

## Observed Behavior
The server returned `404 Not Found` (or `403 Forbidden`), preventing Account A from accessing Account B's private note object.

## Conclusion
Object-level authorization is correctly enforced on note endpoints. No BOLA vulnerability was observed.
