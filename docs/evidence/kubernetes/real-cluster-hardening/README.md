# MediTrack Kubernetes hardening - real workload test

## Environment

- Isolated Kind cluster: `meditrack-calico-test`
- CNI/network policy engine: Calico v3.33.1
- Namespace: `meditrack-realtest`
- Workloads: OpenEMR and MariaDB
- Storage: separate test PVCs

The original `kind-meditrack` cluster was not modified.

## Network segmentation

The namespace has a default-deny ingress and egress policy.

Additional policies permit only:

| Source | Destination | Protocol/port | Purpose |
|---|---|---|---|
| OpenEMR | CoreDNS pods in kube-system | UDP/TCP 53 | DNS |
| OpenEMR | MariaDB pods | TCP 3306 | Database access |
| OpenEMR | MariaDB pods | TCP 3306 ingress | Database accepts application traffic |

MariaDB has no general ingress allowance. Its only explicit ingress
allowance is from pods labelled `app=openemr` on TCP/3306.

OpenEMR has no general ingress allowance. Ordinary pod-to-pod ingress
to OpenEMR remains denied by default.

## OpenEMR access path

The OpenEMR Service remains ClusterIP. For local administrative testing,
use:

    kubectl --context kind-meditrack-calico-test \
      -n meditrack-realtest port-forward svc/openemr 18080:80

Then browse to `http://127.0.0.1:18080/`.

Port-forward is not a public exposure mechanism and does not demonstrate
that ordinary pod ingress to OpenEMR is permitted.

## Validation

See [test-results.txt](test-results.txt) for observed results.

Verified:
- OpenEMR DNS resolution for MariaDB.
- OpenEMR TCP connectivity to MariaDB.
- MariaDB local health check.
- Unauthorized pod connections to MariaDB and OpenEMR denied.
- Both deployments available and both PVCs Bound.
- Local port-forward reaches the HTTP service.

## Known application limitation

The OpenEMR browser request reaches Apache/PHP but returns a fatal error
because `sites/default/sqlconf.php` is missing.

The application has not completed initialization. This hardening exercise
therefore validates Kubernetes workload health, network segmentation,
and service connectivity, not full OpenEMR application functionality.

## Scope and caveats

- Tests were run in the isolated Calico cluster and namespace only.
- External egress denial was not independently verified here.
- The unauthorized-client tests are targeted checks, not an exhaustive
  security assessment.
- The original kindnet cluster and its application data were left untouched.

## Evidence files

- `default-deny.yaml`
- `openemr-allow-dns.yaml`
- `database-communication.yaml`
- `applied-networkpolicies.yaml`
- `workload-status.txt`
- `test-results.txt`
