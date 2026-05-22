# Semgrep SAST Summary

Generated at: 2026-05-21 23:51:22

## Purpose

This report summarises Semgrep SAST output for both API components.

| Component | Scan file | ERROR | WARNING | INFO | Total |
|---|---|---:|---:|---:|---:|
| vulnerable-api | semgrep-vulnerable-api.json | 0 | 2 | 0 | 2 |
| fixed-api | semgrep-fixed-api.json | 0 | 0 | 0 | 0 |

## Detailed findings

### vulnerable-api

- **WARNING** `javascript.express.security.audit.xss.direct-response-write.direct-response-write`
  - File: `vulnerable-api/app.js` line 94
  - Detected directly writing to a Response object from user-defined input. This bypasses any HTML escaping and may expose your application to a Cross-Site-scripting (XSS) vulnerability. Instead, use 'resp.render()' to render safely escaped HTML.

- **WARNING** `javascript.express.security.injection.raw-html-format.raw-html-format`
  - File: `vulnerable-api/app.js` line 94
  - User data flows into the host portion of this manually-constructed HTML. This can introduce a Cross-Site-Scripting (XSS) vulnerability if this comes from user-provided input. Consider using a sanitization library such as DOMPurify to sanitize the HTML within.

### fixed-api

No findings reported.

## Interview note

SAST findings require manual triage. The goal is to use Semgrep as one signal, not as a replacement for secure design, code review, threat modelling, or business logic testing.
