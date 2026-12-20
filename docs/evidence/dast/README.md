# OWASP ZAP Baseline Scan

- Target: Local OpenEMR login page (`https://127.0.0.1:8443`)
- Tool: OWASP ZAP stable Docker image
- Scan type: Unauthenticated passive baseline scan
- URLs scanned: 40
- PASS: 50
- WARN: 18
- FAIL: 0

## Findings

The scan reported passive warnings involving security headers,
cookie attributes, cache directives, CSP configuration,
anti-CSRF indicators, and other informational checks.

Review `zap-baseline.html` and `zap-baseline.json` for details.

## Limitations

This was an unauthenticated passive scan. It does not demonstrate
authenticated application coverage or confirm exploitable
vulnerabilities. Authenticated DAST and validation of findings
remain outstanding.
