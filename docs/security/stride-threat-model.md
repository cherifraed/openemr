# MediTrack — STRIDE Threat Model

## 1. Purpose

This document applies the STRIDE threat-modelling methodology to
the MediTrack project, based on OpenEMR 8.0.0.

The objective is to identify security threats affecting application
components, data, identities, container infrastructure and deployment
processes.

The assessment considers the recorded Docker deployment,
Kubernetes security experiments and CI/CD workflow.

## 2. Scope

The assessment covers:

- OpenEMR application.
- MariaDB database.
- Docker containers and networks.
- Kubernetes workloads and network policies.
- Application authentication and authorization.
- Deployment credentials and secrets.
- Source code and dependencies.
- CI/CD workflow and security scanning.

## 3. Critical Assets

| Asset | Security requirement |
|---|---|
| Patient information | Confidentiality and integrity |
| Application accounts | Authentication and access control |
| Database | Confidentiality, integrity and availability |
| Deployment credentials | Confidentiality |
| Source code | Integrity |
| Container images | Integrity and vulnerability management |
| CI/CD workflow | Integrity and controlled execution |
| Security reports | Confidentiality and integrity |

## 4. Trust Boundaries

The main trust boundaries are:

1. Browser-to-application communication.
2. Application-to-database communication.
3. Docker frontend-to-backend network separation.
4. Kubernetes namespace and workload communication.
5. Developer workstation-to-source repository.
6. Source repository-to-CI/CD execution environment.
7. CI/CD environment-to-generated security artifacts.

These boundaries determine where authentication, authorization,
network restrictions and integrity controls are required.

## 5. STRIDE Methodology

STRIDE classifies threats into six categories:

| Category | Meaning |
|---|---|
| Spoofing | Impersonating a user, service or identity |
| Tampering | Unauthorized modification of data or configuration |
| Repudiation | Denying an action without sufficient traceability |
| Information Disclosure | Unauthorized exposure of information |
| Denial of Service | Making a service unavailable |
| Elevation of Privilege | Obtaining permissions beyond those authorized |

## 6. STRIDE Threat Analysis

### 6.1 Spoofing

**Threat:** An attacker attempts to impersonate an application user
or obtain access through compromised credentials.

**Affected assets:**
- Application accounts.
- Patient information.
- Administrative functions.

**Existing controls and evidence:**
- OpenEMR application authentication.
- Source-level portal signature identity-binding changes.
- Application access-control mechanisms.

**Residual risk:**
Authentication configuration and session-management behaviour
require further testing. The source-level changes have not yet
been dynamically validated.

### 6.2 Tampering

**Threat:** Unauthorized modification of patient data,
application files, database records or deployment configuration.

**Affected assets:**
- Patient records.
- Database contents.
- Source code.
- Deployment manifests.

**Existing controls and evidence:**
- Application authorization mechanisms.
- Source-level ACL change for XML export.
- Git-based source management.
- CI/CD static analysis.
- Kubernetes network restrictions tested in an isolated environment.

**Residual risk:**
Database authorization, application write permissions and
configuration integrity require additional validation.

### 6.3 Repudiation

**Threat:** A user or administrator denies performing an action,
and available records are insufficient to establish what occurred.

**Affected assets:**
- Patient records.
- Administrative operations.
- Application security events.

**Existing controls and evidence:**
- Application and container logs.
- Docker log collection.
- Runtime event detection demonstration.
- Structured security event output.

**Residual risk:**
The runtime detection demonstration processes collected logs.
It is not a complete centralized audit or continuous monitoring system.
End-to-end application correlation is not established.

### 6.4 Information Disclosure

**Threat:** Unauthorized access to patient information,
credentials, application configuration or internal services.

**Affected assets:**
- Patient information.
- Database credentials.
- Application configuration.
- Security reports.

**Existing controls and evidence:**
- MariaDB attached only to the internal Docker backend network.
- Application ports bound to localhost.
- `.env` excluded from Git and protected with file permissions.
- Gitleaks secret detection.
- ZAP passive baseline assessment.

**Residual risk:**
Environment-variable injection is not encrypted centralized
secret management. Gitleaks findings require individual review.
Authenticated web security testing remains outstanding.

### 6.5 Denial of Service

**Threat:** An attacker or malfunctioning process exhausts
application, database or infrastructure resources.

**Affected assets:**
- OpenEMR availability.
- MariaDB availability.
- Host and container resources.

**Existing controls and evidence:**
- Docker memory limits.
- Docker CPU limits.
- Container process limits.
- Kubernetes workload health checks.
- Network policies tested in the isolated environment.

**Residual risk:**
Resource limits reduce some resource-exhaustion risks but do not
guarantee availability. Application-level rate limiting,
load testing and recovery validation require further assessment.

### 6.6 Elevation of Privilege

**Threat:** A user, process or compromised container obtains
permissions beyond its intended security context.

**Affected assets:**
- Application administration.
- Database administration.
- Container host.
- Kubernetes workloads.

**Existing controls and evidence:**
- Application ACL mechanisms.
- Docker privileged mode disabled.
- `no-new-privileges:true`.
- Kubernetes default-deny network policies.
- Kyverno admission-policy tests.

**Residual risk:**
Trivy identified five HIGH Kubernetes findings:
three KSV-0014 findings relating to read-only root filesystem
configuration and two KSV-0118 findings relating to security context.

Non-root execution and read-only filesystem compatibility
remain open hardening tasks.

## 7. Risk Summary

| STRIDE category | Main concern | Assessment |
|---|---|---|
| Spoofing | Account and session impersonation | Further validation required |
| Tampering | Unauthorized data or configuration changes | Further validation required |
| Repudiation | Incomplete audit correlation | Partial controls |
| Information Disclosure | Patient data and credential exposure | Partial controls |
| Denial of Service | Resource exhaustion | Partial controls |
| Elevation of Privilege | Container and application permissions | Open hardening findings |

## 8. Recommended Security Improvements

1. Perform authenticated application security testing.
2. Dynamically validate the XML export and portal signature access controls.
3. Review and classify all outstanding Gitleaks detections.
4. Assess and remediate Kubernetes security-context findings.
5. Improve centralized audit collection and event correlation.
6. Review secret-management options beyond environment-variable injection.
7. Validate resource protection and recovery under controlled testing.
8. Reassess the threat model after significant architecture changes.

## 9. Conclusion

The STRIDE assessment identifies risks across application identities,
data integrity, auditability, information exposure, availability
and privilege boundaries.

MediTrack includes several defensive controls, including network
segmentation, access-control changes, security scanning and
Kubernetes admission-policy testing.

However, the existence of a control does not establish complete
protection. Outstanding findings and validation limitations must
remain visible in the final security assessment.
