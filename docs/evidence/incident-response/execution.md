# MediTrack Incident Response Exercise

## Exercise scope

This is a controlled tabletop and evidence-based walkthrough using
the previously recorded Apache directory-listing denial event.
It does not represent a successful attack or confirmed compromise.

## Event

- Detection rule: APACHE-DIRECTORY-LISTING-DENIED
- Event: Apache AH01276 directory-listing denial
- Result: HTTP 403 in the controlled test
- Evidence: `../runtime/controlled-test.log`
- Structured event: `../runtime/structured-events.jsonl`
- Metrics: `../runtime/security-metrics.json`

## Response lifecycle

### 1. Detect

The offline detection rule identified the Apache denial event.
A structured event and collection-time correlation ID were generated.

### 2. Contain

Triage classified the event as an expected denial from the controlled
test. No evidence justified isolating the application or changing
network access. The containment decision was to preserve the logs,
avoid disruptive changes, and escalate if further suspicious activity
were discovered.

### 3. Eradicate

No compromise, malicious file, or persistence was identified by this
exercise. Therefore, no eradication action was necessary. The relevant
preventive control (Apache directory-listing denial) was retained.

### 4. Recover

The existing application and database containers were checked for
running state after the exercise. No application configuration or
database data was changed.

### 5. Lessons learned

- Retain Apache directory-listing protection.
- Investigate repeated or unexpected denials in context.
- Expand coverage to authentication failures and application events.
- Add application-generated correlation IDs for end-to-end tracing.
- Consider centralized monitoring and alerting in a future iteration.

## Exercise limitations

This was a controlled security-event detection and response walkthrough,
not a confirmed intrusion. Containment and eradication were assessed
as response decisions; no live blocking, malware removal, or automated
response was performed. Correlation IDs are generated during offline
log processing, not emitted by the application. Metrics describe the
collected sample and are not continuous monitoring.
