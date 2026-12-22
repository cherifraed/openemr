# MediTrack — Application Architecture

## 1. Overview

MediTrack is based on OpenEMR 8.0.0 and MariaDB.
The project evaluates application security and introduces DevSecOps
controls across source code, dependencies, containers and CI/CD.

Docker Compose and Kubernetes are documented as separate environments.

## 2. Main Components

| Component | Responsibility |
|---|---|
| OpenEMR 8.0.0 | Healthcare application |
| MariaDB | Relational database |
| Docker | Container runtime |
| Docker Compose | Local orchestration |
| Kubernetes | Container orchestration |
| Security pipeline | Automated security checks |

## 3. Verified Docker Deployment

The recorded deployment contains an OpenEMR application container
and a MariaDB database container.

Two Docker bridge networks are configured:
- Frontend: application-facing network.
- Backend: internal network used for database communication.

OpenEMR is attached to both networks.
MariaDB is attached only to the backend network.

Published ports:
- 127.0.0.1:8080
- 127.0.0.1:8443

Database health and application-to-database connectivity were verified.

## 4. Docker Architecture Diagram

```mermaid
flowchart TB
    User["Local user / browser"]
    Host["Docker host"]
    Frontend["Frontend bridge network"]
    App["OpenEMR application"]
    Backend["Internal backend network"]
    DB["MariaDB database"]

    User --> Host
    Host -->|"127.0.0.1:8080 / 8443"| Frontend
    Frontend --> App
    App --> Backend
    Backend --> DB
5. Security Boundaries
Network boundary
The frontend network provides application-facing connectivity.
The internal backend network separates database communication.
MariaDB is not directly attached to the frontend network.

Application ports are bound to the host loopback interface.
Application boundary
OpenEMR handles application authentication and authorization.

Source-level changes were made to:
- Add an ACL check to XML export functionality.
- Bind portal signature requests to the portal session identity.
Dynamic validation of these changes remains outstanding.
Data boundary
MariaDB stores application data and is reachable through the backend network.

Local deployment credentials are supplied through an environment file
excluded from Git. This is not encrypted or centralized secret storage.


**Part 3 — Security controls and limitations**

```bash
cat >> docs/architecture/application-architecture.md <<'EOF'
## 6. Verified Security Controls

| Control | Evidence |
|---|---|
| Network segmentation | Separate frontend and internal backend networks |
| Database isolation | MariaDB attached only to backend |
| Local port binding | Ports bound to 127.0.0.1 |
| Privileged mode | Disabled |
| Privilege escalation | no-new-privileges enabled |
| Resource limits | CPU, memory and process limits configured |
| Secret file protection | .env excluded from Git, mode 600 |
| Static analysis | Semgrep assessment |
| Secret detection | Gitleaks assessment |
| Container scanning | Trivy assessment |
| Web assessment | Unauthenticated passive ZAP baseline |

## 7. Limitations

The OpenEMR container does not use a read-only root filesystem.
The recorded runtime evidence does not establish non-root execution.

The ZAP assessment was unauthenticated and passive.
It does not validate authenticated application workflows.

The source-level authorization changes have not been dynamically tested.

The runtime detection demonstration processes collected Docker logs.
It is not continuous SIEM monitoring or real-time alerting.

## 8. Kubernetes Boundary

Kubernetes was evaluated separately from the Docker Compose deployment.

Isolated tests covered default-deny network policies,
restricted OpenEMR-to-MariaDB communication, DNS connectivity
and Kyverno admission-policy enforcement.

The isolated OpenEMR workload did not fully initialize because
sites/default/sqlconf.php was missing.

These tests demonstrate selected infrastructure controls,
not a fully operational production deployment.

## 9. Conclusion

The architecture introduces network segmentation, local-only port exposure,
container resource limits, privilege-escalation protection and
multiple DevSecOps security checks.

Container execution hardening, authenticated web testing,
dynamic authorization verification and full Kubernetes application
initialization remain areas requiring further validation.
