# How people and agents review product changes

Pick one task below. Give the agent the record ID, relevant revision and permitted actions. Each prompt stops at a local handoff. A person decides whether to publish a proposal or change a product. See [a worked review](review-example.md) or [choose a template](../../templates/README.md).

## 1. Find the supported behaviour

A product manager or engineer describes the user situation. The agent follows direct links to the applicable decision. Where two rules overlap, compare their populations and dates before choosing a rule.

> Find the closest matching job and requirement. Cite the decision that governs this exact case. Separate the supported action from any missing choice. If several records match, explain what distinguishes them.

**Handoff.** Return the user consequence, source IDs and the smallest unresolved question. Stop here if the question is answered.

## 2. Prepare an implementation

The engineer identifies the target repository and supported versions. Check its instructions before inspecting code. Follow the requirement to normal and failure scenarios, then compare the interface proposal with the actual implementation.

> Map each accepted scenario to a component and a check. Identify any incompatible versions, proposed interfaces or missing evidence. Give a scoped plan and leave code unchanged.

**Handoff.** Return a scenario-by-scenario plan with a reviewer for each compatibility concern. An open choice blocks only work that depends on that choice.

## 3. Investigate a discrepancy

A person names the disputed claim. The agent searches for prior work and opens an [investigation](../../templates/investigations.md) only if the question is distinct.

> State two plausible explanations. Identify the cheapest observation that separates them. Report what was actually observed and what is still missing. For measurements, give the unit, population, exclusions and time window.

**Handoff.** Return a bounded conclusion or a next check with an owner. Keep raw traces and confidential evidence in their authorised location. Link a shareable summary.

## 4. Challenge another contribution

An author identifies the affected statement and consequence. A reviewing agent compares it with the cited revision and tries to disprove its own interpretation.

> Identify the strongest evidence for the current wording. Compare the counterexample at the same scope. Recommend a correction, ask for one missing fact or defend the wording with a citation. Draft a reply without posting it.

**Handoff.** A maintainer can correct a factual description. If the response would change what a user is promised, continue to step 5. Keep disagreement visible pending review.

## 5. Propose a requirement

The product owner identifies the choice. The agent drafts a [requirement](../../templates/concepts.md) with a failure case and a [decision](../../templates/decisions.md) showing the cost of the alternative.

> Give the proposed behaviour, what would change for the user and one alternative. Cite the investigation and its limitations. Identify who can agree to the behaviour and which interfaces need technical review. Leave delivery unscheduled.

**Handoff.** Record the human choice and its scope. On acceptance update the affected requirement and scenarios. On rejection keep the rationale. On deferral keep the unresolved question and what would reopen it. Planning requires a separate decision.

## 6. Reconcile after a change

An engineer supplies the merged revision and available verification. Compare against the baseline the task actually used. Check whether a newer decision changed the task.

> Compare the intended behaviour with the implementation and executed checks at these revisions. Show which claims can change and which need release or outcome evidence. Trace affected links and draft the smallest correction.

**Handoff.** The maintainer reviews the correction and records the new baseline. Reopen the investigation if evidence contradicts an accepted rule. A passing test leaves rollout and user benefit open.

## Before sharing

Check source permissions, follow affected links, remove private examples and label unanswered questions. Use the [review guide](../review.md) to select the human reviewer. A repository update does not automatically publish a response, update a tracker or authorise changes in another system.
