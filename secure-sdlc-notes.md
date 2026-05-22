# Secure SDLC Notes

## Pull Request / CI Controls

- SAST with Semgrep
- SCA with npm audit
- Secrets scanning with detect-secrets
- Python formatting with black
- Security regression testing with pytest
- Manual review for sensitive flows

## Manual Review Required For

- Authentication
- Authorization
- Admin functionality
- Payment, withdrawal, balance, bonus, or wallet logic
- KYC or personal data processing
- Third-party integrations
- Cloud/IaC changes affecting public exposure or sensitive data

## Release-Blocking Issues

- Authentication bypass
- Broken access control exposing sensitive data
- RCE
- SQL injection
- Active hardcoded secrets
- Public exposure of sensitive data
- Critical cloud misconfiguration
- High-risk payment or withdrawal logic issue

## Prioritisation

Do not use CVSS alone. Combine CVSS with EPSS, exploit availability, exposure, asset criticality, business impact, compensating controls, known exploitation, and regulatory impact.
