# Prioritised Security Findings Report

Generated at: 2026-05-22 00:45:42

## Prioritisation approach

This report uses CVSS as a technical severity baseline, but does not rely on CVSS alone.

Additional prioritisation factors:

- EPSS as an exploitation-likelihood signal
- Internet exposure
- Asset criticality
- Business impact
- Known exploit availability
- Practical remediation urgency

EPSS is useful, but it is not treated as a complete risk score because it does not know local architecture, compensating controls, asset criticality, or business context.

## Summary table

| Rank | ID | Finding | Severity | CVSS | EPSS | Internet-facing | Critical asset | Business impact | Priority score |
|---:|---|---|---|---:|---:|---|---|---|---:|
| 1 | F-001 | JWT decoded but not verified | Critical | 9.8 | 0.12 | Yes | Yes | high | 16.8 |
| 2 | F-002 | IDOR on user profile and balance endpoint | High | 8.1 | 0.0 | Yes | Yes | high | 14.1 |
| 3 | F-003 | Business logic abuse in withdrawal endpoint | High | 8.0 | 0.0 | Yes | Yes | high | 14.0 |
| 4 | F-004 | Excessive data exposure | Medium | 6.5 | 0.0 | Yes | Yes | medium | 11.5 |
| 5 | F-005 | Missing audit logging for admin action | Medium | 5.5 | 0.0 | No | Yes | medium | 8.5 |
| 6 | F-006 | Missing security headers | Low to Medium | 4.0 | 0.0 | Yes | No | low | 6.0 |

## Detailed findings

### 1. F-001 — JWT decoded but not verified

**Severity:** Critical
**Priority score:** 16.8
**CVSS:** 9.8
**EPSS:** 0.12
**Internet-facing:** Yes
**Critical asset:** Yes
**Business impact:** high

**Summary**

Authorization decisions are made after decoding a JWT without verifying its signature.

**Recommended remediation**

Use jwt.verify(), validate expiry and issuer/audience where applicable, and enforce server-side role checks.

### 2. F-002 — IDOR on user profile and balance endpoint

**Severity:** High
**Priority score:** 14.1
**CVSS:** 8.1
**EPSS:** 0.0
**Internet-facing:** Yes
**Critical asset:** Yes
**Business impact:** high

**Summary**

The API accepts a user-controlled ID and returns another user's profile and balance data.

**Recommended remediation**

Derive user identity from the verified token/session and enforce object-level authorization.

### 3. F-003 — Business logic abuse in withdrawal endpoint

**Severity:** High
**Priority score:** 14.0
**CVSS:** 8.0
**EPSS:** 0.0
**Internet-facing:** Yes
**Critical asset:** Yes
**Business impact:** high

**Summary**

The withdrawal endpoint trusts user-controlled userId and amount values.

**Recommended remediation**

Use authenticated identity from the server side, validate amounts and limits, enforce balance checks, use idempotency, and log sensitive actions.

### 4. F-004 — Excessive data exposure

**Severity:** Medium
**Priority score:** 11.5
**CVSS:** 6.5
**EPSS:** 0.0
**Internet-facing:** Yes
**Critical asset:** Yes
**Business impact:** medium

**Summary**

The API returns internal fields such as KYC status and internal risk score.

**Recommended remediation**

Use response DTOs/serializers and return only fields needed by the client.

### 5. F-005 — Missing audit logging for admin action

**Severity:** Medium
**Priority score:** 8.5
**CVSS:** 5.5
**EPSS:** 0.0
**Internet-facing:** No
**Critical asset:** Yes
**Business impact:** medium

**Summary**

Sensitive admin balance changes are not logged in the vulnerable API.

**Recommended remediation**

Log actor, target, action, timestamp, result, source context, and correlation ID.

### 6. F-006 — Missing security headers

**Severity:** Low to Medium
**Priority score:** 6.0
**CVSS:** 4.0
**EPSS:** 0.0
**Internet-facing:** Yes
**Critical asset:** No
**Business impact:** low

**Summary**

The vulnerable API does not set common HTTP security headers.

**Recommended remediation**

Use secure headers through middleware such as Helmet and validate settings based on application needs.

## Release decision guidance

Recommended release-blocking issues in this lab:

- JWT decoded but not verified
- Broken object-level authorization / IDOR
- Business logic abuse in withdrawal flow

Recommended tracked-but-not-immediate-blocker issues:

- Missing security headers, depending on application context
- Missing audit logging, if compensating monitoring exists temporarily
