# Runtime Security Detection

## Objective

Demonstrate how a security-relevant application event can be
collected, identified, classified, and investigated in MediTrack.

## Monitoring approach

The current lab uses Docker's `json-file` logging driver.
Apache application logs are retrieved from the OpenEMR container.

A lightweight Python rule identifies Apache directory-listing
denials using the `autoindex:error` and `directory index forbidden`
indicators.

Rule identifier: `APACHE-DIRECTORY-LISTING-DENIED`

## Validation

A controlled request to the local `/interface/` directory returned
HTTP 403. Apache recorded an AH01276 autoindex error.

The custom detection script identified one matching event.

Classification:
- Category: Web server security-control event
- Severity: Informational
- Outcome: Request denied
- Confirmed compromise: No

## Investigation and response

1. Preserve the timestamped Apache log entry.
2. Identify the requested path and source address.
3. Determine whether the request was expected or unusual.
4. Verify that Apache continues to deny directory listing.
5. Review related application logs if repeated or unexpected events occur.
6. Escalate only when additional evidence supports suspicious activity.

## Limitations and future improvements

This implementation provides manual, post-collection log analysis.
It does not provide continuous event streaming, centralized
correlation, automated alerting, or automated containment.

A future production deployment should integrate centralized log
collection, a runtime monitoring solution, alert thresholds,
retention controls, and a tested incident-response workflow.
