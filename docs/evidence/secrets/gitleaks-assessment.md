# MediTrack – Gitleaks Secret Scanning Assessment

## 1. Objective

Identify potential credentials and sensitive authentication material
in the MediTrack source repository and document the secret-scanning baseline.

## 2. Baseline results

The initial Gitleaks scan reported 298 findings.

| Detection rule | Findings |
|---|---:|
| JWT | 220 |
| Generic API key | 31 |
| Curl authentication header | 22 |
| Private key | 21 |
| GitHub PAT | 4 |
| **Total** | **298** |

These are scanner detections, not individually confirmed credential exposures.

## 3. Initial triage observations

- Most JWT findings originate from
  `tests/Tests/data/single_patient_api_test_run.json`.
- Documentation and JavaScript source maps also contain detections.
- Development Docker Compose files contain authentication-related findings.
- Private-key findings require distinguishing test fixtures from production keys.
- GitHub PAT detections require verification that no valid personal access
  tokens are present.

No secret values are reproduced in this report.

## 4. Existing controls

- `.env` files are excluded through `.gitignore`.
- The local deployment environment file is restricted using owner-only
  permissions.
- A Gitleaks configuration allowlists one known OpenEMR authentication
  test fixture:
  `tests/Tests/data/Unit/Common/Auth/Grant/openemr-rsa384-private.key`.
- Secret-management and rotation procedures are documented in
  `secret-management.md`.

## 5. Limitations and remediation

The baseline findings have not all been individually validated.
The allowlist is intentionally limited to a known test fixture.

Future remediation should:
1. Validate findings without exposing their values.
2. Revoke any confirmed real credential.
3. Replace hardcoded development credentials with environment-based
   configuration where practical.
4. Keep test fixtures clearly identified.
5. Rescan the repository and preserve the updated results.

## 6. Conclusion

Gitleaks provides an initial detection baseline and supports ongoing
secret-scanning in the CI pipeline. The 298 findings remain a triage
backlog; they must not be interpreted as 298 confirmed compromised secrets.
