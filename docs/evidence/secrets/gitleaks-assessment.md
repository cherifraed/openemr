# MediTrack – Gitleaks Secret Scanning Assessment

## 1. Objective and scope

Gitleaks was used to establish a repository secret-detection baseline
and to provide a CI gate against newly introduced detections.

The baseline contains historical scanner findings. A detection is
not, by itself, proof that a live credential was exposed.

## 2. Baseline results

The initial scan reported 298 findings.

| Detection rule | Findings |
|---|---:|
| JWT | 220 |
| Generic API key | 31 |
| Curl authentication header | 22 |
| Private key | 21 |
| GitHub PAT | 4 |
| **Total** | **298** |

## 3. Triage

The following classification is based on the detected file locations
and rule types. It is a preliminary triage, not a claim that every
finding has been individually validated.

| Finding group | Count | Preliminary assessment |
|---|---:|---|
| JWT in `tests/Tests/data/single_patient_api_test_run.json` | 219 | Test-data concentration; inspect provenance and ensure tokens are synthetic or expired. |
| JWT in `tests/Tests/Api/ApiTestClient.php` | 1 | Test client; verify that the value is not a live token. |
| API keys and authentication examples in documentation | Majority of documentation detections | Likely examples/placeholders; review for real credentials before allowlisting. |
| Generic API key detections in JavaScript source maps | 7 | Bundled source-map detections; inspect context and provenance. |
| Generic API key detections in development Compose files | 4 | Development configuration; verify values are placeholders or non-live test credentials. |
| GitHub PAT detections in development Compose files | 4 | Requires explicit credential-validity review. Revoke immediately if any value is valid. |
| Private-key detections in Docker test certificate directories | 18 | Test certificate/key fixtures; verify they are not used as production credentials. |
| Private-key detections in dummy-key files | 2 | Dummy Nginx key fixtures; verify their use is limited to test/development. |
| Private-key detection in OpenEMR authentication test fixture | 1 | Known test fixture; currently covered by a narrowly scoped Gitleaks allowlist. |

## 4. Interpretation and remaining work

- The 219 JWT findings are concentrated in a single test-data file.
- Documentation and bundled source maps account for several
  authentication-related detections.
- Development Compose files contain generic-key and GitHub PAT
  detections that must not be assumed harmless without validation.
- Tracked private-key files are concentrated in test certificate
  directories and dummy/test fixtures.
- No secret values are reproduced in this report.

The baseline findings have not all been individually validated.
In particular, the four GitHub PAT detections remain a priority
for validity review. Any confirmed live credential must be revoked
or rotated; deleting the detected text is not sufficient.

## 5. Existing controls

- Local `.env` files are excluded through Git ignore rules.
- The inspected local deployment `.env` has owner-only permissions.
- The known OpenEMR authentication test fixture has a narrowly
  scoped Gitleaks allowlist entry.
- The CI workflow runs Gitleaks against repository history, uses
  a baseline, redacts report output, and fails on new detections.
- The baseline itself remains a triage backlog; it is not proof
  that the repository history is free of secrets.

## 6. CI gate behavior and limitations

The baseline allows existing detections to be tracked without
failing every run. New detections outside the baseline are intended
to fail the security workflow.

A successful baseline comparison therefore means no new findings
were detected relative to the configured baseline. It does not
mean that all historical findings are false positives or that
all credentials have been validated.

## 7. Conclusion

Gitleaks is integrated into the MediTrack security workflow and
provides a control against introducing additional detected secrets.
The 298 baseline findings remain documented triage items, with
GitHub PAT detections and any potentially live credentials requiring
validation and rotation where applicable.
