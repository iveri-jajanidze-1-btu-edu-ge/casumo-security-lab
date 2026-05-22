# Security Engineering Mini Lab

This is a local-only security engineering lab for interview demonstration.

## What it demonstrates

- Vulnerable and fixed API comparison
- Broken access control / IDOR
- JWT verification
- Business logic validation
- Password hashing
- Rate limiting
- Correlation IDs
- Structured audit logging
- pytest security regression tests
- black formatting
- Semgrep SAST
- detect-secrets scanning
- npm audit SCA
- OWASP mapping
- Risk acceptance example
- Release security checklist
- CI/CD example

## Run APIs

Terminal 1:

```bash
cd vulnerable-api
node app.js
```

Terminal 2:

```bash
cd fixed-api
node app.js
```

## Run all checks

Terminal 3:

```bash
./scripts/run_all.sh
```

## Generated reports

```text
reports/prioritised-findings.md
reports/owasp-top10-coverage.md
reports/semgrep-summary.md
reports/sca-summary.md
reports/pytest-results.xml
reports/risk-acceptance-example.md
reports/release-security-checklist.md
```

## Notes

This lab is intentionally simplified. It does not represent any real company system.
```

