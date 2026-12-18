# Product records and relationships

A record answers one question at a defined scope. The minimum useful set is a requirement, a source for its authority and a concrete scenario. Add evidence when describing current behaviour. A proposal can begin with a question alone.

## Record conventions

Use a stable identifier such as REQ-12. Keep the ID when the title changes. Give a materially different obligation a new ID and link its predecessor. IDs are unique within a product. Qualify them with the product name across repositories.

Each record carries an ID, title, scope, responsible role, reviewed date and source or reason. A page may declare shared values once. Use ISO dates. Mark unknowns explicitly and identify a way to resolve them. Never manufacture a date or owner. A source may be a local decision or reproducible observation. An unresolved proposal may cite its initiating question.

### Record dictionary

| Record | What to record | Direct links |
|---|---|---|
| Product | Purpose and exclusions | Customers served |
| Customer | Role and relevant constraints | Jobs the role encounters |
| Job | Situation and desired progress | Outcome that would demonstrate progress |
| Outcome | Measure, population, window and direction | Supporting evidence when available |
| Capability | What a user can accomplish | Jobs served |
| Concept | Term, meaning and boundary | Capabilities and requirements using that meaning |
| Requirement | Observable obligation, exceptions and authority state | Job, governing decision if accepted |
| Scenario | Starting conditions, user action and observable result | Requirement exercised |
| Contract | Participants, inputs, outputs and failure handling | Requirement or scenario supported |
| Evidence | Origin, method, date, scope, finding and limit | Specific claim supported or challenged |
| Hypothesis | Prediction and a result that could weaken it | Outcome or requirement under study |
| Investigation | Question, evidence, alternatives and next check | Hypothesis if present, resulting decision if made |
| Decision | Who chose what, when, why and within which scope | Affected records and any replaced decision |
| Initiative | Intended improvement and time horizon | Outcome |
| Epic | Bounded work, exclusions and delivery state | Initiative if applicable, selected requirements |
| Definition of done | Completion conditions and acceptable proof | Work item and applicable scenarios |
| Evaluation | Task, allowed context, rubric and run conditions | Records needed to judge the answer |

A link has a verb. For example, evidence can challenge a requirement's feasibility, a decision can accept it, and an epic can schedule it. None of these links imply the other two. Derive reverse links from explicit references when building an index. Do not infer a relationship between records solely from their common parent.

## Independent states

| Question | States | Evidence needed for a positive claim |
|---|---|---|
| Was behaviour agreed? | proposed, accepted, rejected, superseded | Dated decision by the accountable role |
| Does the implementation exist? | unknown, absent, partial, implemented | Inspection at a revision and stated scope |
| Was it checked? | unverified, partial, verified, failed | Named check, result, environment and version |
| Who can use it? | unknown, experimental, limited, general | Release or exposure evidence for the population |
| Did it help? | unmeasured, inconclusive, supported, contradicted | Defined comparison, limitations and observed result |
| Is delivery committed? | unknown, unplanned, candidate, planned, in progress, completed | A maintained delivery decision or tracker entry |

Record each judgement at the narrowest supported scope. A test can pass on one client and fail on another. Keep separate entries where versions or populations differ. If an implementation is absent, cite the search boundary. A failed search alone leaves it unknown.

## Consistency rules

- Require unique IDs and resolvable direct references. Flag missing targets without inferring what they meant.
- Require a decision reference for acceptance or rejection. An accepted decision must cover the stated scope. A human checks the substance.
- Follow replacement links in one direction. Reject self-references and cycles. Keep the original decision available for older versions.
- Require a named check and result for verified behaviour. A scenario alone describes the expected result.
- Preserve disagreement between intent and evidence until review. A difference is useful information.
- Reject automation that changes a delivery state solely because an investigation closed.

See [the case](../example/README.md) for an intentionally partial set of records. The [local validator](../docs/tooling.md) checks a subset of these rules. Reviewers assess the meaning and scope of references.
