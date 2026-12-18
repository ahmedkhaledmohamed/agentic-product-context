# Harbour decisions

Fictional desktop review, 2026-10-06. The product lead made the following choices with the affected interface maintainers unless a different reviewer is named. The reasons are design judgements. No customer research or release is implied.

[DEC-1](../README.md) governs date recovery. It leaves the ordering proposal REQ-2 open. The [behaviour index](../concepts/README.md) holds the scenarios for the other decisions.

| ID and date | Outcome | Reason and condition for another review |
|---|---|---|
| DEC-2 · 2026-09-09 | Accepted REQ-3, replacing DEC-9 | An offer may sit unread during rehearsal. Keep one accountable owner. Revisit if a delegated shift leader can accept for another person. |
| DEC-3 · 2026-09-10 | Accepted REQ-4 | A warning alone can leave the run sheet inconsistent. Revisit if a production needs documented overrides. |
| DEC-4 · 2026-09-11 | Accepted REQ-5 | Matinee and evening checks must remain distinct. Revisit the occurrence key if a performance can be split. |
| DEC-5 · 2026-09-14 | Accepted REQ-6 with the access reviewer | Task-level access avoids exposing the wider production. A proposed project-wide guest view needs its own review. |
| DEC-6 · 2026-09-15 | Accepted REQ-7 with the access reviewer | Server checks can stop future reads and writes. Revisit local retention separately under INV-3. |
| DEC-7 · 2026-09-16 | Accepted REQ-8 with the access reviewer | A private default reduces mistaken sharing. Review again if crews need a production-wide public thread. |
| DEC-8 · 2026-09-17 | Accepted REQ-9 with the connector maintainer | A bounded replay interval keeps duplicate prevention testable. Revisit if outages routinely exceed one day. |
| DEC-9 · 2026-08-20 | Superseded by DEC-2 | Originally transferred ownership when an offer was sent. Historical clients can still show this behaviour. |
| DEC-10 · 2026-10-04 | Rejected automatic replacement by device timestamp | An offline device can have an inaccurate clock. A new proposal must still preserve both choices under DEC-1. |

DEC-10 concerns discarding a value. It leaves the separate question of ordering two preserved values unresolved. The [investigations](../investigations/README.md) identify who can decide.
