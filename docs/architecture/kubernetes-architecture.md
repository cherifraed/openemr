# MediTrack — Kubernetes Security Architecture

## 1. Purpose

This document describes the Kubernetes security architecture evaluated
during the MediTrack DevSecOps project.

The Kubernetes environment is assessed separately from the Docker Compose
deployment. Tests were performed in isolated environments to avoid
changing the original development cluster.

## 2. Test Environments

Two Kubernetes environments were used:

| Environment | Purpose |
|---|---|
| kind-meditrack | Original development cluster |
| meditrack-calico-test | Isolated security testing cluster |

The isolated cluster was used for network-policy and admission-control
experiments. The original development cluster was not modified by these tests.

## 3. Network Security Architecture

Calico v3.33.1 was used to enforce Kubernetes network policies.

The isolated real-workload test used the namespace:

`meditrack-realtest`

The security model applied default-deny ingress and egress policies,
then introduced narrowly scoped communication permissions.

## 4. Network Policy Model

The intended communication model was:

| Source | Destination | Protocol / Port | Purpose |
|---|---|---|---|
| OpenEMR | MariaDB | TCP 3306 | Database access |
| OpenEMR | CoreDNS | UDP/TCP 53 | DNS resolution |
| Unauthorized test pod | MariaDB | TCP 3306 | Expected denial |
| Unauthorized test pod | OpenEMR | Application port | Expected denial |

## 5. Verified Network Tests

The isolated real-workload tests recorded:

- OpenEMR DNS resolution for MariaDB.
- Successful TCP database connectivity.
- MariaDB health-check success.
- Denial of unauthorized test-pod connections to MariaDB.
- Denial of unauthorized test-pod connections to OpenEMR.
- Both deployments available.
- Persistent volume claims bound.

The application was reachable through a port-forward test.

However, the OpenEMR application did not fully initialize because
`sites/default/sqlconf.php` was missing.

These results validate selected network controls and service connectivity.
They do not demonstrate a fully operational application deployment.

## 6. Kyverno Admission Control

Kyverno v1.20.0 was evaluated in the isolated test environment.

The policy `meditrack-pod-security` was tested in namespace
`meditrack-kyverno-test`.

Recorded results:

| Test | Result |
|---|---|
| Pod missing required security settings | Rejected |
| Pod with compliant security settings | Accepted |
| Policy readiness | READY |
| Temporary test pod | Deleted after testing |

This demonstrates admission-policy enforcement in the test environment.
It does not establish that every application deployment manifest
already satisfies the policy.

## 7. Container Security Findings

Trivy identified five HIGH Kubernetes security findings:

| Finding | Occurrences | Description |
|---|---:|---|
| KSV-0014 | 3 | Read-only root filesystem not enabled |
| KSV-0118 | 2 | Security-context / root execution hardening |

The findings affected the MariaDB and OpenEMR deployment configurations.

They remain open hardening items. Applying non-root execution or
read-only filesystem settings requires application compatibility testing,
especially for writable application and database paths.

