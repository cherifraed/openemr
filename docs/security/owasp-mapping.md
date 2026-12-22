# MediTrack — OWASP Top 10 Security Mapping

## 1. Purpose

This document maps the MediTrack security assessment to the
OWASP Top 10:2021 web application security risks.

The mapping uses available source-code findings, dependency scans,
secret detection, static analysis, container assessments,
web security testing and documented remediation work.

A mapping does not mean that every category was fully tested.

## 2. Assessment Scope

The assessment considers:
- OpenEMR 8.0.0 application source code.
- PHP and JavaScript dependencies.
- Application authentication and authorization.
- Docker and Kubernetes configurations.
- CI/CD security controls.
- Unauthenticated passive OWASP ZAP assessment.

## 3. OWASP Top 10 Mapping

### A01 — Broken Access Control

**Relevance:** High.

**Project evidence:**
- XML export authorization change in `custom/export_xml.php`.
- Portal signature identity-binding change in `portal/sign/lib/show-signature.php`.
- Existing Gitleaks, Semgrep and dependency assessments.

**Implemented improvement:**
- Added an ACL check to XML export functionality.
- Added portal identity checks to signature handling.

**Validation status:**
Source-level changes are documented, but dynamic authorization
testing remains outstanding.

**Residual risk:** Unauthorized access may remain possible
in workflows not covered by the reviewed changes.

### A02 — Cryptographic Failures

**Relevance:** Requires further assessment.

**Project evidence:**
- HTTPS endpoint assessed through the ZAP baseline.
- Security-header evidence collected.
- Test certificate and private-key fixtures detected by Gitleaks.

**Implemented controls:**
- HTTPS endpoint available in the local deployment.
- Local test environment uses protected deployment configuration.

**Validation status:**
The available evidence does not establish complete encryption
coverage, cryptographic configuration quality or production TLS security.

**Residual risk:** Cryptographic configuration and sensitive-data
protection require a broader review.

### A03 — Injection

**Relevance:** High.

**Project evidence:**
- Semgrep baseline includes tainted SQL string findings.
- Semgrep also identified tainted filename and echoed-request patterns.
- OWASP ZAP passive baseline performed against the login interface.

**Implemented controls:**
- Semgrep static analysis integrated into CI/CD.
- New ERROR findings are compared against the baseline.
- ZAP provides unauthenticated passive web assessment.

**Validation status:**
The Semgrep baseline contains findings requiring individual triage.
The passive ZAP assessment does not establish the absence of injection
vulnerabilities.

**Residual risk:** Existing source-code findings require manual review
and targeted validation.

### A04 — Insecure Design

**Relevance:** Relevant.

**Project evidence:**
- STRIDE threat model covering application, database, container
  and deployment trust boundaries.
- Docker network segmentation.
- Kubernetes default-deny network-policy tests.
- Kyverno admission-policy tests.

**Implemented controls:**
- Threat modelling documented.
- Application and database network separation.
- Kubernetes policy enforcement evaluated in an isolated environment.

**Validation status:**
The architecture controls were tested in selected environments.
A complete application-level abuse-case assessment was not performed.

**Residual risk:** Additional design review is needed for sensitive
workflows, authorization boundaries and failure scenarios.

### A05 — Security Misconfiguration

**Relevance:** High.

**Project evidence:**
- Trivy identified five HIGH Kubernetes security findings.
- Container runtime security evidence documents privilege settings
  and resource limits.
- ZAP passive baseline identified security-header and cookie warnings.

**Implemented controls:**
- Docker privileged mode disabled.
- `no-new-privileges:true` configured.
- Container CPU, memory and process limits configured.
- Docker frontend/backend network segmentation.
- Kubernetes network policies and Kyverno admission controls tested.

**Validation status:**
The five HIGH Kubernetes findings remain open.
The ZAP warnings require individual review.

**Residual risk:** Container security contexts, writable filesystem
requirements, HTTP security headers and cookie configuration
require additional hardening and verification.

### A06 — Vulnerable and Outdated Components

**Relevance:** High.

**Project evidence:**
- Initial Composer assessment identified 144 advisories
  across 28 affected packages, including three critical advisories.
- Subsequent assessment recorded 94 advisories across 24 packages.
- The later assessment reported zero critical advisories.

**Implemented improvements:**
- Updated selected PHP dependencies, including:
  - `phpoffice/phpspreadsheet` to 5.13.0.
  - `symfony/psr-http-message-bridge` to 6.4.53.
  - `twig/twig` to 3.32.0.
- Supporting dependencies were also updated.
- Composer audit integrated into CI/CD.

**Validation status:**
The later audit still reported 29 HIGH and 43 MEDIUM advisories,
along with 19 LOW and 3 unspecified advisories.

**Residual risk:** Remaining dependency advisories require
prioritization, compatibility review and remediation.
### A07 — Identification and Authentication Failures

**Relevance:** Relevant.

**Project evidence:**
- Application authentication and portal identity handling reviewed.
- Portal signature identity-binding source change documented.
- Entra ID is not part of the local OpenEMR authentication architecture
  assessed in this document.

**Implemented improvement:**
- Portal signature handling was updated to bind the requested patient
  identity to the portal session.
- Administrative portal signature access is explicitly restricted
  by the source-level change.

**Validation status:**
Dynamic authentication and session-management tests remain outstanding.

**Residual risk:** Session lifecycle, password policy, account protection
and authentication abuse scenarios require additional testing.

### A08 — Software and Data Integrity Failures

**Relevance:** Relevant.

**Project evidence:**
- Git-based source management.
- CI/CD workflow with security checks.
- Gitleaks, Semgrep and Trivy assessments.
- Dependency audit integration.

**Implemented controls:**
- Static analysis and secret detection in CI.
- Container image vulnerability assessment.
- Dependency security assessment.
- Security reports uploaded as CI artifacts.

**Validation status:**
The latest complete pipeline execution has not been confirmed.
The available evidence does not establish comprehensive software
supply-chain integrity or signed artifact verification.

**Residual risk:** Build provenance, dependency integrity and
artifact verification require further assessment.

### A09 — Security Logging and Monitoring Failures

**Relevance:** Relevant.

**Project evidence:**
- Docker application logs collected.
- Controlled Apache directory-listing denial recorded.
- Detection script identified the corresponding Apache event.
- Structured event normalization and security metrics generated.

**Implemented controls:**
- Runtime log collection and event detection demonstration.
- Structured security event output.
- Collection-time correlation identifiers.

**Validation status:**
The detector processes collected logs and is not continuous monitoring.
End-to-end application correlation is not established.

**Residual risk:** Centralized logging, retention, alerting, audit coverage
and monitoring reliability require further improvement.

### A10 — Server-Side Request Forgery (SSRF)

**Relevance:** Not conclusively assessed.

**Project evidence:**
- Static analysis and unauthenticated passive ZAP assessment performed.
- No specific confirmed SSRF finding is established by the available evidence.

**Implemented controls:**
- General source-code security scanning.
- Web security baseline assessment.

**Validation status:**
No dedicated SSRF test is documented.

**Residual risk:** Features that retrieve remote resources or accept
user-controlled URLs require targeted security review.

## 4. Overall Assessment

The assessment identified concrete work relating to access control,
dependency vulnerabilities, container configuration, secret detection,
static-analysis findings and runtime logging.

The strongest directly evidenced improvements include:
- Source-level authorization changes.
- Dependency remediation.
- Docker network segmentation.
- Container resource and privilege-escalation controls.
- CI/CD security scanning.
- Isolated Kubernetes network-policy and admission-policy tests.

Important limitations remain:
- Five HIGH Kubernetes security findings are unresolved.
- Composer audit still reports non-critical advisories.
- Gitleaks and Semgrep baseline findings require continued triage.
- Authenticated DAST was not performed.
- Source-level access-control changes require dynamic validation.
- The latest complete CI/CD pipeline success is not confirmed.

## 5. References

- OWASP Top 10:2021 — https://owasp.org/Top10/
- OWASP ZAP — https://www.zaproxy.org/
- Semgrep — https://semgrep.dev/
- Trivy — https://trivy.dev/
- Gitleaks — https://github.com/gitleaks/gitleaks

