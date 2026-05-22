# OWASP Mapping Report

Generated at: 2026-05-21 23:51:23

## Purpose

This report maps lab findings to OWASP Web Top 10 2021 and OWASP API Security Top 10 2023 categories.

Important note: not every real-world API issue maps cleanly to the Web Top 10. Excessive data exposure is better represented in the OWASP API Security taxonomy.

## Finding mapping

| ID | Finding | OWASP Web Top 10 2021 | OWASP API Security Top 10 2023 |
|---|---|---|---|
| F-001 | JWT decoded but not verified | A07:2021 - Identification and Authentication Failures / A01:2021 - Broken Access Control | API2:2023 - Broken Authentication / API5:2023 - Broken Function Level Authorization |
| F-002 | IDOR on user profile and balance endpoint | A01:2021 - Broken Access Control | API1:2023 - Broken Object Level Authorization |
| F-003 | Business logic abuse in withdrawal endpoint | A04:2021 - Insecure Design / A01:2021 - Broken Access Control | API6:2023 - Unrestricted Access to Sensitive Business Flows |
| F-004 | Excessive data exposure | No clean OWASP Web Top 10 2021 mapping; closest contextual mapping may be A01 Broken Access Control or A05 Security Misconfiguration | API3:2023 - Broken Object Property Level Authorization; this combines API3:2019 Excessive Data Exposure and API6:2019 Mass Assignment |
| F-005 | Missing audit logging for admin action | A09:2021 - Security Logging and Monitoring Failures | Related to API monitoring and incident detection; closest legacy category is API10:2019 Insufficient Logging and Monitoring |
| F-006 | Missing security headers | A05:2021 - Security Misconfiguration | API8:2023 - Security Misconfiguration |

## Web Top 10 grouping

### A07:2021 - Identification and Authentication Failures / A01:2021 - Broken Access Control
- F-001 — JWT decoded but not verified

### A01:2021 - Broken Access Control
- F-002 — IDOR on user profile and balance endpoint

### A04:2021 - Insecure Design / A01:2021 - Broken Access Control
- F-003 — Business logic abuse in withdrawal endpoint

### No clean OWASP Web Top 10 2021 mapping; closest contextual mapping may be A01 Broken Access Control or A05 Security Misconfiguration
- F-004 — Excessive data exposure

### A09:2021 - Security Logging and Monitoring Failures
- F-005 — Missing audit logging for admin action

### A05:2021 - Security Misconfiguration
- F-006 — Missing security headers

## API Security Top 10 grouping

### API2:2023 - Broken Authentication / API5:2023 - Broken Function Level Authorization
- F-001 — JWT decoded but not verified

### API1:2023 - Broken Object Level Authorization
- F-002 — IDOR on user profile and balance endpoint

### API6:2023 - Unrestricted Access to Sensitive Business Flows
- F-003 — Business logic abuse in withdrawal endpoint

### API3:2023 - Broken Object Property Level Authorization; this combines API3:2019 Excessive Data Exposure and API6:2019 Mass Assignment
- F-004 — Excessive data exposure

### Related to API monitoring and incident detection; closest legacy category is API10:2019 Insufficient Logging and Monitoring
- F-005 — Missing audit logging for admin action

### API8:2023 - Security Misconfiguration
- F-006 — Missing security headers

## Interview note

OWASP Top 10 is a useful communication and awareness framework, but it should not be treated as a complete vulnerability taxonomy.
For API findings, OWASP API Security Top 10 is often more precise than the general Web Top 10.
