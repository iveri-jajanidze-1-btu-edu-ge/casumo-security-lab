# Risk Acceptance Example

## Finding

**Finding ID:** F-006  
**Finding:** Missing security headers  
**Severity:** Low to Medium  
**Affected component:** Vulnerable API demo  
**Decision:** Track, do not block release in this demo context

---

## Rationale

The issue is valid, but in this simplified local API lab it does not represent the same immediate risk as broken access control, JWT misuse, or business logic abuse.

The finding should still be remediated because missing HTTP security headers can increase exposure to browser-based attacks depending on application context.

---

## Risk Acceptance Conditions

| Field | Value |
|---|---|
| Risk owner | Engineering Lead |
| Security reviewer | Security Engineering |
| Acceptance period | 30 days |
| Expiry date | To be set during real risk review |
| Required follow-up | Confirm secure headers are enabled and validated |
| Review trigger | Before production release or after architecture change |

---

## Security Note

Risk acceptance should not mean ignoring the issue. It should be documented, time-bound, approved by the correct owner, and reviewed before expiry.
