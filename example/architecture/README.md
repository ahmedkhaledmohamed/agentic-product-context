# Interfaces and failure boundaries

These fictional interface sketches were reviewed for the desktop case on 2026-10-06. All are proposals. Product acceptance in the [behaviour index](../concepts/README.md) leaves technical compatibility and implementation open.

| Interface and reviewer | Input and expected result | Failure boundary |
|---|---|---|
| [CON-1](../README.md) · Sync maintainer | REQ-1 carries the starting version and edit into reconciliation. | An interrupted retry must preserve pending alternatives. Display order remains open. |
| CON-2 · Proposed · Assignment maintainer | For REQ-3, the recipient submits the offer ID and task version. Return the owner and offer state together. | A withdrawn offer or stale version returns a conflict. Refresh before acting again. |
| CON-3 · Proposed · Scheduler maintainer | For REQ-4 and REQ-5, submit a performance, template, prerequisite versions and desired state. Return the occurrence and blockers. | A stale prerequisite triggers a fresh check. Duplicate inputs must resolve to the same occurrence. |
| CON-4 · Proposed · Access reviewer | For REQ-6 through REQ-8, check actor, task, action and current grant on each request. Return only permitted fields or a write receipt. | Refuse when authority cannot be established. Offline retention remains a separate decision. |
| CON-5 · Proposed · Connector maintainer | For REQ-9, key by workspace and request ID, compare content, then replay the recorded result within the window. REQ-11 proposes a distinct export status for unresolved dates. | Reject mismatched replays. After expiry, require a separate policy decision before promising duplicate prevention. |
| CON-6 · Proposed · Reporting maintainer | REQ-10 proposes a report revision and server confirmation time. The client tracks connection state separately. | A failed refresh cannot advance the confirmation time. |

## A cross-component challenge

A guest edits a date offline and loses access before reconnecting. Check CON-4 before allowing a write through CON-1. The product decision on server access is clear. Whether the device should retain the guest's unsent draft needs [INV-3](../investigations/README.md). The crew-only date exercise cannot settle guest retention.
