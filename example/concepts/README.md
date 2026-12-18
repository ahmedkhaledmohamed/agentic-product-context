# Harbour behaviour index

These synthetic desktop records share a review date of 2026-10-06. The product lead owns intent. The [interface reviewers](../architecture/README.md) assess feasibility. Across these records, implementation and availability are unknown, verification is pending and actual outcomes are unmeasured. Each scenario describes an expectation. For proposals, the expectation remains open to revision.

Start with the [offline conflict](../README.md) for REQ-1, REQ-2 and SCN-1 through SCN-2. Use the [jobs](../product/README.md), [decisions](../decisions/README.md), [investigations](../investigations/README.md) and [delivery plan](../roadmap/README.md) to trace the remaining cases.

## REQ-3 · Handoff acceptance

The current assignee keeps responsibility until the intended recipient accepts the pending transfer.

Assignment · JOB-2 · accepted · DEC-2 · CON-2

| ID | Given | When | Then |
|---|---|---|---|
| SCN-3 | Jo owns the lighting check | Jo offers it to Kit | Jo remains the owner and Kit sees a pending offer |
| SCN-4 | Kit has a current offer | Kit accepts | Kit becomes the sole owner and the offer closes |
| SCN-5 | Jo withdrew the offer | Kit accepts from an old screen | The app reports expiry and keeps Jo as owner |

## REQ-4 · Blocked work

Show incomplete prerequisites on the run sheet and prevent completion while any remain.

Project planning · JOB-4 · accepted · DEC-3 · CON-3

| ID | Given | When | Then |
|---|---|---|---|
| SCN-6 | Rigging blocks focusing | A lead opens the sheet | Focusing names rigging as its blocker |
| SCN-7 | One of two prerequisites remains open | A lead tries to finish the task | Completion is refused and the remaining blocker is named |
| SCN-8 | Both prerequisites are done | A lead completes the task | The task can close |

## REQ-5 · Independent occurrences

Each performance has its own completion state for each recurring check.

Recurring tasks · JOB-5 · accepted · DEC-4 · CON-3

| ID | Given | When | Then |
|---|---|---|---|
| SCN-9 | The matinee check is done | The evening call opens | Its check starts incomplete |
| SCN-10 | Two calls share a calendar date | One check closes | Only the selected occurrence changes |
| SCN-11 | A duplicate schedule event arrives | The sheet reloads | There is still one check for that performance and template |

## REQ-6 · Guest view

A task invitation exposes the task title, agreed due date and shared comments within that task only.

Access management · JOB-7, JOB-9 · accepted · DEC-5 · CON-4

| ID | Given | When | Then |
|---|---|---|---|
| SCN-12 | A guest has an invitation | They open its link | They see the allowed fields |
| SCN-13 | The task includes crew notes | The guest loads the task | The response omits crew notes |
| SCN-14 | A second task is unshared | The guest follows its direct URL | Access is refused without revealing its title |

## REQ-7 · Revocation

After revocation, deny subsequent server reads and writes by that guest. Cached data retention is unresolved.

Access management · JOB-8 · accepted · DEC-6 · CON-4

| ID | Given | When | Then |
|---|---|---|---|
| SCN-15 | The invitation has been revoked | The guest refreshes | The server returns no task content |
| SCN-16 | A guest drafted a correction offline | It reaches the server after revocation | The write is refused |
| SCN-17 | A previously issued link is bookmarked | The former guest opens it online | The link grants no new access |

## REQ-8 · Comment audience

Crew comments start private. A guest can contribute only to an explicitly shared thread.

Collaboration · JOB-3, JOB-10 · accepted · DEC-7 · CON-4

| ID | Given | When | Then |
|---|---|---|---|
| SCN-18 | A crew member types a new comment | They post with defaults | Only the crew can read it |
| SCN-19 | A guest opens a shared thread | They submit a correction with valid access | The shared thread contains their correction |
| SCN-20 | Access changes during composition | The guest submits | No comment is published and the app reports the refusal |

## REQ-9 · Replay after timeout

Replaying an identical import with the same workspace and request key returns the original result within one day.

Integrations · JOB-11 · accepted · DEC-8 · CON-5

| ID | Given | When | Then |
|---|---|---|---|
| SCN-21 | A successful response is lost | The connector retries after five minutes | The connector receives the existing task ID |
| SCN-22 | A key is reused with a changed date within one day | The connector submits again | It receives a conflict and the task stays unchanged |
| SCN-23 | Two workspaces use the same key | Each imports a task | Each receives a result scoped to its own workspace |

## REQ-10 · Report freshness

Show when the server last confirmed the report and flag offline copies.

Reporting · JOB-6 · proposed · INV-4 · CON-6

| ID | Given | When | Then |
|---|---|---|---|
| SCN-24 | A lead opens a cached sheet offline | The report appears | The last confirmed time and offline label are visible |
| SCN-25 | The cache has no reliable timestamp | The report appears | Freshness is described as unknown |
| SCN-26 | A refresh fails | The lead retries | The prior confirmed time is preserved |

## REQ-11 · Calendar conflict

Pause calendar export of an unresolved date and tell the connector why.

Integrations · JOB-12 · proposed · INV-5 · CON-5

| ID | Given | When | Then |
|---|---|---|---|
| SCN-27 | Two conflicting dates exist | An export starts | The connector receives an unresolved-date result |
| SCN-28 | Only one task has a conflict | The batch runs | Other eligible tasks can export |
| SCN-29 | The crew agrees on a date | A new export starts | Only the resolved date is sent |
| SCN-30 | An earlier export already created a calendar entry | A new conflict appears | The existing entry stays unchanged pending resolution |
