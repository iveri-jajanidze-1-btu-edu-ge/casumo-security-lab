# Release Security Checklist

## Purpose

This checklist defines lightweight security gates for product releases.

---

## Mandatory checks before release

| Area | Check | Blocking if failed? |
|---|---|---|
| Authentication | Sensitive endpoints require authentication | Yes |
| Authorization | Object-level authorization is enforced server-side | Yes |
| Admin actions | Admin functions require role/permission checks | Yes |
| Tokens | JWTs are verified, not only decoded | Yes |
| Secrets | No active secrets are committed to source code | Yes |
| Input validation | Business-critical values are validated server-side | Yes |
| Sensitive data | API responses expose only required fields | Yes |
| Logging | Sensitive actions are audit logged | Conditional |
| Dependencies | Critical reachable dependency vulnerabilities reviewed | Yes |
| Rate limiting | Login and sensitive actions have abuse controls | Conditional |

---

## Manual security review required for

- Authentication changes
- Authorization changes
- Admin functionality
- Payment, withdrawal, balance, bonus, or wallet logic
- KYC or personal data processing
- Third-party integrations
- Cloud/IaC changes affecting public exposure or sensitive data

---

## Risk acceptance requirements

Accepted risks must include risk owner, business justification, compensating controls, expiry date, remediation plan, security approval, and review trigger.
