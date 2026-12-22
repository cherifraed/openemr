# MediTrack — Security Evidence Index

## 1. Purpose

This index identifies the technical evidence collected during
the MediTrack security assessment.

Evidence is organized by assessment domain and supports the
architecture documentation, vulnerability register, STRIDE
threat model, OWASP mapping and final security report.

The presence of an evidence file does not automatically mean
that every associated security control passed.

## 2. Evidence Classification

| Classification | Description |
|---|---|
| Baseline | Initial configuration or assessment |
| Test result | Output from a controlled test |
| Scan report | Automated security scanner output |
| Remediation | Evidence of a code or configuration change |
| Documentation | Technical interpretation or assessment notes |

## 3. Environment and Baseline Evidence

| Evidence file | Purpose |
|---|---|
| `baseline/environment.txt` | Assessment environment |
| `baseline/git-status.txt` | Git working-tree state captured during assessment |
| `baseline/tool-versions.txt` | Installed tool versions |
| `baseline/deployed-version.txt` | Deployed application version |
| `baseline/docker-inventory.txt` | Container inventory |
| `baseline/network-inventory.txt` | Docker network inventory |
| `baseline/database-health.txt` | Database health |
| `baseline/database-verification.txt` | Database verification |
| `baseline/container-security.txt` | Container security assessment |
| `baseline/container-security-details.txt` | Detailed container configuration |
| `baseline/http-headers.txt` | HTTP response headers |
| `baseline/https-headers.txt` | HTTPS response headers |

## 4. Source Code and Dependency Evidence

| Evidence file | Purpose |
|---|---|
| `baseline/semgrep.json` | Static analysis results |
| `baseline/trivy-fs.json` | Filesystem vulnerability scan |
| `baseline/trivy-image.json` | Container image vulnerability scan |
| `dependencies/composer-audit.json` | Composer audit results |
| `dependencies/README.md` | Dependency assessment and remediation |
| `secrets/gitleaks-assessment.md` | Secret detection assessment |
| `secrets/secret-management.md` | Local secret-management approach |
| `baseline/gitleaks.json` | Gitleaks scan output |

## 5. Container Security and Runtime Evidence

| Evidence file | Purpose |
|---|---|
| `container-hardening/before/network-baseline.txt` | Initial network configuration |
| `container-hardening/after/network-segmentation.txt` | Implemented Docker network segmentation |
| `container-hardening/after/runtime-security.txt` | Runtime container security settings |
| `container-hardening/experiments/mariadb-cap-drop-failure.log` | Capability-removal compatibility experiment |
| `container-hardening/experiments/mariadb-rollback-inspect.json` | MariaDB rollback inspection |
| `runtime/baseline.log` | Runtime baseline log sample |
| `runtime/controlled-test.log` | Controlled runtime test |
| `runtime/detect-apache-denial.py` | Apache denial detection script |
| `runtime/normalize-events.py` | Security event normalization script |
| `runtime/structured-events.jsonl` | Normalized event samples |
| `runtime/security-metrics.json` | Runtime detection metrics |
| `runtime/README.md` | Runtime detection methodology |

## 6. Dynamic Application Security Testing

| Evidence file | Purpose |
|---|---|
| `dast/README.md` | DAST methodology and limitations |
| `dast/zap-baseline.html` | OWASP ZAP baseline report |
| `dast/zap-baseline.json` | Machine-readable ZAP results |
| `dast/zap.yaml` | ZAP configuration |

## 7. Kubernetes Security Evidence

| Evidence file | Purpose |
|---|---|
| `kubernetes/network-policy/README.md` | Network policy test methodology |
| `kubernetes/network-policy/applied-policies.yaml` | Applied network policies |
| `kubernetes/network-policy/calico-installation.yaml` | Calico installation configuration |
| `kubernetes/network-policy/default-deny.yaml` | Default-deny policy |
| `kubernetes/network-policy/mariadb-restricted.yaml` | MariaDB ingress restrictions |
| `kubernetes/network-policy/openemr-restricted.yaml` | OpenEMR network restrictions |
| `kubernetes/network-policy/policy-description.txt` | Policy description |
| `kubernetes/network-policy/test-pods.txt` | Network test pod information |
| `kubernetes/network-policy/test-policies.yaml` | Test policies |
| `kubernetes/network-policy/unauthorized-dns-only.yaml` | Restricted DNS-only test workload policy |
| `kubernetes/network-policy/test-workloads.txt` | Test workload results |
| `kubernetes/real-cluster-hardening/README.md` | Real-workload test methodology |
| `kubernetes/real-cluster-hardening/applied-networkpolicies.yaml` | Applied workload policies |
| `kubernetes/real-cluster-hardening/database-communication.yaml` | Database communication policy |
| `kubernetes/real-cluster-hardening/default-deny.yaml` | Default-deny configuration |
| `kubernetes/real-cluster-hardening/openemr-allow-dns.yaml` | OpenEMR DNS allowance |
| `kubernetes/real-cluster-hardening/test-results.txt` | Controlled network test results |
| `kubernetes/real-cluster-hardening/workload-status.txt` | Workload and storage status |
| `kubernetes/backups/mariadb-deployment-before-hardening.yaml` | MariaDB deployment backup |
| `kubernetes/backups/openemr-deployment-before-hardening.yaml` | OpenEMR deployment backup |
| `kubernetes/kyverno/admission-tests.md` | Kyverno admission test results |
| `kubernetes/kyverno/validating-policy.yaml` | Kyverno validation policy |

## 8. Vulnerability Remediation Evidence

| Evidence file | Purpose |
|---|---|
| `vulnerabilities/before/export_xml.php.txt` | XML export source before remediation |
| `vulnerabilities/before/show-signature.php.txt` | Portal signature source before remediation |
| `vulnerabilities/after/official-fixes.diff` | Source changes addressing authorization and identity binding |

## 9. Incident Response Evidence

| Evidence file | Purpose |
|---|---|
| `incident-response/execution.md` | Incident response execution notes |

## 10. Evidence Interpretation and Limitations

The evidence in this directory represents different assessment
stages and levels of verification.

- Baseline scan findings are not automatically confirmed vulnerabilities.
- Gitleaks detections require validation before being classified as exposed credentials.
- Static analysis findings require manual triage.
- Source-code changes do not establish successful runtime authorization testing.
- The ZAP report represents an unauthenticated passive baseline scan.
- Kubernetes policy tests were conducted in isolated test environments.
- Runtime detection scripts process collected logs and do not provide continuous SIEM monitoring.
- Evidence should be interpreted alongside the relevant assessment methodology and vulnerability register.

## 11. Evidence Handling

Evidence should be retained with its original filename and context.
Sensitive values, credentials and private keys must not be copied into
the final report.

Where screenshots or terminal outputs are used in the report, they
should be traceable to the corresponding evidence file and assessment
activity.
