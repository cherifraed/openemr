# Kyverno Admission Control Evidence

## Environment
- Cluster: kind-meditrack-calico-test
- Kyverno: v1.20.0
- Policy: meditrack-pod-security
- Scope: meditrack-kyverno-test namespace only

## Tests

| Test | Expected result | Actual result |
|---|---|---|
| Pod without required security settings | Rejected | Rejected |
| Pod with runAsNonRoot and restricted security settings | Accepted | Accepted |

## Verification
- ValidatingPolicy READY: true
- Temporary compliant test pod deleted.
- Test namespace left empty.
- Original kind-meditrack cluster was not modified.
