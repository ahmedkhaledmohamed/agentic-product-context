# Harbour delivery plan

The fictional delivery lead recorded this six-week planning exercise on 2026-10-06. Planned means selected for this exercise. No dates or statuses establish actual implementation. Consult the [product outcomes](../product/README.md), [requirements](../concepts/README.md) and [open questions](../investigations/README.md) before changing scope.

| Initiative | Intended improvement | Horizon |
|---|---|---|
| INIT-1 | OUT-1, fewer handoff disagreements | Weeks 1–6 |
| INIT-2 | OUT-2, fewer corrections on the run sheet | Weeks 1–6 |
| INIT-3 | OUT-3, predictable guest access | Weeks 1–6 |

## Work and dependencies

| Work | Parent | State | Scope and exclusion | Completion |
|---|---|---|---|---|
| [EPIC-1](../README.md) | INIT-1 | Candidate | Explore REQ-1. Leave REQ-2 ordering open. | DONE-1 |
| EPIC-2 | INIT-1 | Planned, weeks 1–2 | REQ-3 transfer for crew members. Exclude delegated acceptance. | DONE-1 |
| EPIC-3 | INIT-2 | Planned, weeks 1–2 | REQ-4 blocker checks. Exclude override roles. | DONE-2 |
| EPIC-4 | INIT-2 | Planned, weeks 3–4 | REQ-5 after EPIC-3 defines task completion. Exclude split performances. | DONE-2 |
| EPIC-5 | INIT-3 | Planned, weeks 1–3 | REQ-6 and REQ-7 online access. Exclude local retention. | DONE-3 |
| EPIC-6 | INIT-3 | Planned, weeks 4–5 | REQ-8 after EPIC-5. Exclude production-wide guest threads. | DONE-3 |
| EPIC-7 | INIT-2 | Candidate | REQ-9 replay within one day. Exclude long outages. | DONE-4 |
| EPIC-8 | INIT-2 | Candidate | Investigate REQ-10 through INV-4. Exclude feature delivery. | DONE-5 |
| EPIC-9 | INIT-1 | Candidate | Explore REQ-11 through INV-5. Exclude live calendar writes. | DONE-5 |

The plan assumes separate assignment, scheduling and access owners. Week 6 is available for joint review. If one person covers scheduling and access, the overlapping windows require replanning before commitment.

## Definitions of done

For each work item apply only the scenarios in its scope. Record the reviewer, version, evidence and any exception. These are future checks.

| ID | Proof the delivery lead should request |
|---|---|
| DONE-1 | For EPIC-1, a recovery feasibility report covering SCN-1 and SCN-2 with unresolved gaps. For EPIC-2, a versioned transfer test including withdrawn offers under SCN-3 through SCN-5. |
| DONE-2 | Run the relevant scheduling scenarios from SCN-6 through SCN-11. Show occurrence identity and blocker state before and after the action. |
| DONE-3 | Exercise each relevant guest and crew scenario from SCN-12 through SCN-20. Inspect returned fields as well as visible controls. Obtain access review. |
| DONE-4 | Replay SCN-21 through SCN-23, preserving workspace, key and resulting task ID in a synthetic trace. Include a check at the interval boundary. |
| DONE-5 | Record the study design, contrary evidence, limitations and dated recommendation. Identify the product decision still needed. A study can finish with no feature accepted. |
