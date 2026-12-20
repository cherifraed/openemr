# MediTrack – Secrets Management

## 1. Secret storage
- Database credentials are stored in the local deployment .env file.
- The .env file is excluded from Git using .gitignore.
- File permissions are restricted to the owner (chmod 600).
- Secret values must never be committed to source control.

## 2. Runtime injection
- Docker Compose injects database credentials through environment variables.
- Credentials are not intentionally embedded in the application image.
- The deployment uses the official OpenEMR image.

## 3. Secret rotation procedure
1. Identify the potentially exposed credential and affected services.
2. Revoke or rotate the credential at its source.
3. Update the protected deployment environment file.
4. Restart or recreate the affected service using the approved deployment process.
5. Verify application and database connectivity.
6. Review logs and scan repository history for further exposure.
7. Record the incident, actions, and verification evidence.

## 4. Incident handling
If a real credential is exposed:
- Treat it as compromised.
- Revoke or rotate it before attempting repository cleanup.
- Review access logs for suspicious use.
- Remove exposed material from repository history where appropriate.
- Preserve incident evidence without recording secret values.

## 5. Limitations
Local .env storage is suitable for this development lab but is not a centralized
production secrets-management solution. A dedicated secrets manager should be
used for production deployments.
