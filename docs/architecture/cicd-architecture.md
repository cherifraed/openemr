# MediTrack — CI/CD Security Architecture

## 1. Purpose

This document describes the CI/CD security controls implemented for
the MediTrack DevSecOps project.

The pipeline integrates automated security checks into the development
workflow to identify source-code weaknesses, exposed secrets,
vulnerable dependencies, container risks and infrastructure
configuration issues.

The workflow is defined in:

`.github/workflows/meditrack-security.yml`

## 2. Workflow Triggers

The workflow is configured to run on:

- Push events to `feature/meditrack-devsecops`.
- Push events to `feature/meditrack-kubernetes`.
- Pull requests targeting these branches.
- Manual execution through `workflow_dispatch`.

The execution environment uses Ubuntu 24.04.

The workflow declares read-only repository content permissions
and uses concurrency controls to cancel superseded runs
for the same reference.

## 3. Pipeline Architecture

The workflow separates security checks into three main jobs:

| Job | Main responsibility |
|---|---|
| Security | Secret detection, static analysis, filesystem and image scanning, validation and reporting |
| Dependencies | PHP Composer and npm dependency assessments |
| IaC | Infrastructure-as-code security assessment |

The pipeline combines source-code analysis, dependency assessment,
container security and deployment configuration checks.

## 4. Security Job

The Security job includes the following checks:

| Tool / Check | Purpose |
|---|---|
| Gitleaks | Detect potentially exposed secrets |
| Semgrep | Identify source-code security patterns |
| Trivy filesystem | Scan filesystem dependencies and vulnerabilities |
| Trivy image | Assess container image vulnerabilities |
| Docker Compose config | Validate Compose configuration |
| PHP syntax | Check PHP syntax |
| Composer validation | Validate Composer configuration |

## 5. Dependency Assessment Job

The dependency job evaluates PHP and JavaScript dependencies.

### 5.1 Composer audit

Composer audit checks PHP dependencies against known security advisories.

The configured custom gate blocks the pipeline when critical
Composer advisories are identified.

High, medium and low advisories are reported but are not all
configured as automatic failure conditions.

### 5.2 npm audit

The workflow assesses the root and CCD npm dependency contexts.

The configured npm audit threshold is HIGH.

This provides an additional dependency security check
for JavaScript components.

## 6. Infrastructure-as-Code Assessment

The IaC job uses Trivy configuration scanning.

The recorded workflow targets:

`/src/devsecops`

This checks the selected DevSecOps infrastructure configuration.
It should not be interpreted as a scan of every deployment
manifest in the repository.

## 7. Security Gate Behaviour

### 7.1 Gitleaks

Gitleaks detects potential secrets and compares findings
against the configured baseline.

A baseline comparison does not prove that the repository
contains no credentials.

The workflow sanitizes generated reports to remove sensitive
fields such as detected secret values and matching content.

### 7.2 Semgrep

Semgrep performs static analysis of the application source code.

The pipeline compares ERROR findings against the base commit
and is configured to block newly introduced ERROR findings.

Existing baseline findings are not automatically resolved
by this comparison.

### 7.3 Trivy

The configured Trivy vulnerability scans ignore unfixed findings
and use HIGH and CRITICAL severity thresholds for failure.

Consequently, findings below the configured threshold or findings
without an available fix may remain reported without blocking
the pipeline.

## 8. Reporting and Artifacts

The workflow uploads security reports as CI artifacts.

The configured artifact retention period is 30 days.

These reports support:
- Review of detected security findings.
- Comparison with previous assessments.
- Identification of newly introduced issues.
- Evidence collection for project documentation.

Sensitive fields are removed from Gitleaks reports before
they are uploaded.

## 9. Known Limitations

The pipeline uses baseline comparisons for selected tools.
A successful baseline comparison does not mean that all existing
findings have been fixed.

The Composer audit gate focuses on critical advisories.
Other severity levels require separate review and prioritization.

Trivy vulnerability scans ignore unfixed findings.
The IaC scan targets `/src/devsecops`, rather than necessarily
covering every Kubernetes and deployment configuration.

The latest complete workflow execution has not been confirmed
as successful in the available project evidence.

Therefore, this document describes the configured pipeline
and its intended behaviour, not a claim that every job
has passed successfully.

## 10. Conclusion

The MediTrack CI/CD workflow integrates multiple security
assessment tools into the development process.

It provides automated checks for secrets, source code,
dependencies, container images and infrastructure configuration.

Baseline-aware gates help identify newly introduced findings,
while uploaded reports provide evidence for subsequent review.

The pipeline should be considered one layer of the security
assessment. It does not replace manual review, remediation,
runtime testing or validation of application behaviour.
