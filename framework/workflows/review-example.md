# Worked review of an offline guest edit

This fictional rehearsal uses Harbour's 2026-10-06 desktop records. The dialogue and possible outcomes below illustrate a review. They do not change the example's decisions.

## A claim under review

An engineer proposes adding this sentence to the access guide.

> When a guest reconnects after losing access, the application deletes their unsent correction.

A guest might lose work if this is implemented. Keeping the correction could also leave private content on a shared computer. The reviewer needs to identify which choice has been made.

## Review exchange

**Engineer’s agent.** [REQ-7 and SCN-16](../../example/concepts/README.md) require a refused server write. [CON-4](../../example/architecture/README.md) describes a proposed permission check. I found no evidence about what happens to the local copy.

**Author.** If the server refuses the update, why would the client keep it?

**Reviewing agent.** A client could discard the draft or retain it in a restricted local store. Either client could produce the same refused write. [DEC-6](../../example/decisions/README.md) covers server access. [INV-3](../../example/investigations/README.md) leaves retention open. I recommend narrowing the sentence.

**Suggested wording.** After revocation, the server must reject the guest's update. The team has yet to decide whether the device should keep an unsent draft.

## Investigation handoff

Update INV-3. With a synthetic account on a disposable test device, an authorised engineer could prepare a draft, revoke access, reconnect and inspect the response and local state separately. Repeat after restarting the client. A missing draft in the editor alone cannot prove that all local copies were removed. No such check was executed here.

## Possible requirement and review

Suppose product and security reviewers consider a rule that removes the draft after confirmed revocation. The following scenario would help them decide.

| Starting condition | Event | Proposed result |
|---|---|---|
| A former guest has an unsent correction | The server confirms revoked access | Remove the local draft and explain that the correction was never submitted |
| A guest has an unsent correction | The device cannot reach the server | Keep the pending draft under existing access controls until access can be checked |

A timeout cannot establish revocation. Ask reviewers whether temporary local storage is allowed on shared devices, what copies the rule covers and how long a pending draft may remain.

If accepted, record a new decision with those boundaries and link a separate requirement. If rejected, preserve the reason and identify any remaining retention question. In both cases [EPIC-5](../../example/roadmap/README.md) still excludes local retention until the delivery lead changes its scope.

## Recheck the reasoning

Reverse the observation. Imagine the client retained the draft after a confirmed refusal. That would change the description of the client. It would leave the server rule intact and the desired retention behaviour undecided.
