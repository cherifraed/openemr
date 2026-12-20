# MediTrack Kubernetes Network Policy Evidence

## Objective

Validate default-deny network segmentation and least-privilege communication
between MediTrack application components using Calico.

## Test environment

- Kubernetes: Kind test cluster
- CNI: Calico v3.33.1
- Namespace: meditrack
- Test workloads: BusyBox pods labelled app=openemr and app=mariadb
- MariaDB test service: TCP/3306
- Kubernetes DNS: kube-dns, UDP/TCP 53

## Implemented policies

- default-deny: denies ingress and egress by default.
- openemr-restricted: allows DNS, MariaDB TCP/3306, and test HTTP/HTTPS ingress.
- mariadb-restricted: permits ingress on TCP/3306 only from OpenEMR pods.
- unauthorized-dns-only: permits DNS for the unauthorized test pod without granting database access.

## Verification results

| Test | Expected | Observed |
|---|---|---|
| OpenEMR DNS resolution | Allowed | Passed |
| OpenEMR to MariaDB TCP/3306 | Allowed | Passed |
| Unauthorized pod DNS | Allowed by explicit exception | Passed |
| Unauthorized pod to MariaDB TCP/3306 | Blocked | Passed |
| OpenEMR external egress | Blocked | Connection failed; policy enforcement not independently confirmed |

## Limitations

These tests used lightweight BusyBox workloads, not the actual OpenEMR
application or MariaDB database.

The original MediTrack cluster uses kindnet. These Calico policy results
must not be interpreted as proof that policies are enforced in the original
cluster.

Actual application compatibility and required external communication must
be validated in a Calico-enabled deployment before production use.

## Evidence files

- default-deny.yaml
- openemr-restricted.yaml
- mariadb-restricted.yaml
- unauthorized-dns-only.yaml
- applied-policies.yaml
- test-workloads.txt
- policy-description.txt
