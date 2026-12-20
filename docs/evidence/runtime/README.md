# Runtime Security Evidence

## Environment

- Application: OpenEMR 8.0.0
- Runtime: Docker
- Log driver: json-file
- Application container: meditrack-app
- Database container: meditrack-db

## Controlled test

A controlled HTTP request was sent to the local OpenEMR
`/interface/` directory.

Observed result:

- HTTP response: 403 Forbidden
- Apache event: AH01276 (`autoindex:error`)
- Security behavior: directory listing denied
- Detection rule: APACHE-DIRECTORY-LISTING-DENIED
- Detection result: 1 event identified
- Classification: informational security-control denial

The test confirms that Apache denied directory listing and
that the custom parser identified the corresponding log event.

## Evidence files

- `baseline.log`: initial container state and existing security events.
- `controlled-test.log`: event generated during the controlled test.
- `detect-apache-denial.py`: reproducible log detection rule.

## Limitations

The detector processes collected Docker logs when executed.
It is not a continuously running monitoring agent, SIEM, or
automated alerting service.

The test demonstrates a preventive Apache control and
post-collection log detection. It does not demonstrate a
successful attack, exploitation, or automated incident response.
  docs/evidence/runtime/controlled-test.log \
  docs/evidence/runtime

Outputs:
- `structured-events.jsonl`
- `security-metrics.json`

The normalizer emits structured records with a collection-time
correlation ID and masked source network. It excludes the raw log line.
These are offline sample metrics, not continuous application telemetry.
The application does not currently emit end-to-end correlation IDs.
