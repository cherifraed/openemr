# MediTrack Incident Response Plan

## 1. Detection

Review Docker application logs for security-relevant Apache events.
The current demonstration rule identifies directory-listing denials.

## 2. Triage

For each event:
- Record the timestamp.
- Identify the source address and requested path.
- Determine whether the request was expected.
- Check for repeated events or related application errors.
- Avoid treating an isolated denial as proof of compromise.

## 3. Containment

If additional evidence indicates a genuine incident:
- Restrict affected access through approved configuration.
- Preserve relevant logs and timestamps.
- Avoid deleting or restarting affected containers before evidence
  has been collected, unless required to protect the environment.
- Escalate to the project security owner.

## 4. Recovery

- Verify application and database availability.
- Confirm that the relevant security controls remain enabled.
- Review configuration changes.
- Record the recovery outcome.

## 5. Lessons learned

Document the event, investigation, decision, and any corrective
actions. Improve detection coverage where justified.

## Current capability limitation

The lab currently supports manual Docker log retrieval and
post-collection rule execution. Continuous monitoring, centralized
alerting, and automated response have not been implemented.
