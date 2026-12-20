# MediTrack – Secrets Management

## 1. Scope

This document describes secret handling in the MediTrack development
environment and CI workflows. It does not claim that the lab uses a
centralized production secrets manager.

## 2. Local secret storage

- Local deployment credentials are stored in `devsecops/docker/.env`.
- The file is excluded from Git by `devsecops/docker/.gitignore`.
- Its inspected permissions are `600` (owner read/write only).
- The file is not tracked by Git.
- `.env.example` is the version-controlled configuration template;
  it must contain placeholders, never live credentials.
- Secret values must not be committed, copied into documentation,
  printed in CI logs, or included in evidence artifacts.

## 3. Runtime injection

Docker Compose reads the local environment file and injects variables
into the relevant containers.

The inspected configuration uses:
- Database credentials: `MYSQL_ROOT_PASS`, `MYSQL_DATABASE`,
  `MYSQL_USER`, and `MYSQL_PASS`.
- OpenEMR setup credentials: `OE_USER` and `OE_PASS`.

These values are passed as container environment variables. This is
not Docker Secrets or encrypted runtime secret storage. Users with
sufficient Docker daemon access may inspect container configuration
and environment variables. Docker access must therefore be restricted
to trusted administrators.

Credentials are supplied at deployment time rather than intentionally
embedded in the application image.

## 4. CI secret storage

GitHub Actions workflows reference repository or environment secrets
for external integrations, including Docker Hub credentials and
tokens used by testing or reporting workflows.

These values should be stored in GitHub Actions Secrets, scoped to
the required repository/environment, and exposed only to the workflow
steps that need them. They must not be hardcoded in workflow files or
printed in logs.

## 5. Rotation procedure

When a credential is due for rotation or may have been exposed:

1. Identify the credential, its owner, and affected services.
2. Revoke or rotate it at its source.
3. Update the protected local environment file or corresponding
   GitHub Actions secret.
4. Recreate or restart only the affected services through the
   approved deployment process.
5. Verify application, database, and integration connectivity.
6. Confirm the old credential is no longer accepted.
7. Review relevant logs and scan repository history for exposure.
8. Record the incident and verification without recording secret values.

For suspected exposure, treat the credential as compromised and
prioritize revocation. Deleting a file or changing Git history alone
does not invalidate a credential.

## 6. Access and exposure controls

- Keep local environment files out of source control.
- Restrict access to the host and Docker daemon.
- Limit GitHub Actions secret-management permissions.
- Avoid passing secrets through command-line arguments where possible.
- Do not print environment values or include them in scan reports.
- Keep CI logs and uploaded artifacts free of credentials.

## 7. Limitations

The current local Compose deployment uses environment-variable
injection, not Docker Secrets or a dedicated secrets manager.
This is acceptable for the isolated development lab but is not a
complete production secrets-management design.

A production deployment should use a dedicated secrets manager or
orchestrator-managed secret mechanism, with access control, auditing,
and a defined rotation process.
