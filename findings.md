# Security Findings Report

## Context

This is a local lab demonstrating product security review, remediation, regression testing, and vulnerability prioritisation.

## Key findings

| ID | Finding | Severity |
|---|---|---|
| F-001 | JWT decoded but not verified | Critical |
| F-002 | IDOR / broken object-level authorization | High |
| F-003 | Business logic abuse in withdrawal endpoint | High |
| F-004 | Excessive data exposure | Medium |
| F-005 | Missing audit logging for admin action | Medium |
| F-006 | Missing security headers | Low to Medium |

## Notes

The findings are manual AppSec review findings stored in `data/findings-data.json`. Dependency findings come separately from `npm audit` JSON outputs under `scans/`.
