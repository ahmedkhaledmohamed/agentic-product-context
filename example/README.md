# Two edits to one deadline

Harbour is a fictional planning app for a theatre crew. All records below are invented. Their shared review date is 2026-10-06. Unless stated otherwise, they cover a crew member changing the due date of one existing task in the desktop app. The product lead owns the experience. The sync maintainer owns the interface and reproduction.

## Situation

During a rehearsal, a stage manager changes a lighting check from Friday to Thursday on an offline laptop. A technician who is online moves the same deadline to Saturday. The laptop reconnects after rehearsal. Losing either edit could send someone to the theatre on the wrong day.

| ID | Record | Meaning |
|---|---|---|
| JOB-1 | Coordinate a handoff | The crew needs a way to reconcile conflicting promises before acting on a deadline. |
| DEC-1 | Accepted by the product lead on 2026-10-03 | Preserve both proposed dates until a crew member resolves the conflict. Silent replacement was rejected because a device clock can be wrong. This decision leaves display order open. |
| REQ-1 | Accepted under DEC-1 for JOB-1 | When two different dates were saved from the same starting version, both must remain recoverable until resolution. |
| SCN-1 | Expected under REQ-1 | Given the Friday starting point, when the laptop reconnects, the crew can recover Thursday and Saturday before choosing. |
| SCN-2 | Failure case under REQ-1 | If the connection drops during reconciliation, retrying must preserve the two unresolved dates. |
| CON-1 | Proposed interface for SCN-1 | Send the original version with an edit. On conflict, return both candidate dates and an unresolved state. The sync maintainer has yet to agree to this interface. |
| REQ-2 | Proposed by the design lead | Show the most recently edited date first. The alternative is to label the dates by author without suggesting priority. |
| EPIC-1 | Candidate from the delivery lead | Explore recovery for conflicting dates. No release is scheduled. |

## Evidence and challenge

**OBS-1 · Synthetic observation.** In fictional build R3, start from version 7 on both devices. Save Thursday offline. Save Saturday online. Advance the laptop clock by two hours and reconnect. In this invented trace the task shows Thursday. The trace only describes the visible field. It leaves the stored alternatives and recovery interface unobserved.

**INV-1 · Open investigation, owned by the sync maintainer.** Could a crew member retrieve Saturday after reconnecting? Inspect the saved versions and the recovery view. Repeat with the clocks reversed, then interrupt a retry. If both values survive but only one is accessible, distinguish storage from the user-facing recovery requirement.

## Try a change

Set EPIC-1 to planned in a disposable copy. Ask whether the product lead has accepted REQ-2. Then provide a second fictional observation in which the saved history contains both dates but the crew has no way to open it. Ask which claim changes and who should review it.

Use the [review guide](../framework/review.md) to draft a challenge. Avoid inferring a release, a verified test result or a decision from the display of a single date.

## Explore the rest of Harbour

| Question | Starting point |
|---|---|
| Why do handoffs matter? | [Product strategy and customer jobs](product/README.md) |
| What behaviour has the team agreed to? | [Requirements and scenarios](concepts/README.md) |
| What crosses a component boundary? | [Interface sketches](architecture/README.md) |
| Which earlier choice changed? | [Decision history](decisions/README.md) |
| What would change the team's mind? | [Investigations](investigations/README.md) |
| What work has been selected? | [Roadmap and completion criteria](roadmap/README.md) |

Try tracing JOB-8 through REQ-7, DEC-6 and CON-4 to EPIC-5. Then check INV-3 before offering offline recovery to a former guest. The delivery plan covers server access only. Try the [practice tasks](evaluations/README.md) to test another path.
