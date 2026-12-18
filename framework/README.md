# A small starting point for a product team

Consider the last time two engineers read the same ticket and proposed incompatible behaviour. Write down the user situation that makes the difference matter. If a reviewer can resolve it from one dated decision, link that decision and stop there.

## Project charter

Help teams answer three questions before making a change. What should the user experience? What evidence describes the current system? Who can resolve a disagreement? The intended benefit is fewer unsupported implementation choices and less time spent rediscovering prior decisions. We have yet to measure either outcome.

A useful first trial covers one product boundary, one open choice and one existing decision. Use [the worked case](../example/README.md) to see how little information that can take.

## Where information belongs

| Home | Maintained here | Read when |
|---|---|---|
| Product | Audience, circumstances, desired progress and outcome | The value of a request is unclear |
| Concepts | Vocabulary, requirements and examples of visible behaviour | Someone is changing what a user can do |
| Architecture | Interfaces, failure conditions and compatibility boundaries | A change crosses a component boundary |
| Sources and investigations | Observations, limits, competing explanations and next checks | A claim is disputed |
| Decisions | Dated choices, scope, alternatives and reasons | A team needs authority to select one behaviour |
| Roadmap | Explicit commitments and completion criteria | A delivery question arises |
| Evaluations | Tasks and scoring rules for assessing agent answers | A team wants to measure retrieval or reasoning |

These are logical homes. A single file can contain several records. Split it when different people need to review them or a task regularly requires only one part. Keep each maintained assertion in one home. When a team already maintains a decision elsewhere, store its reference, revision and relevant scope.

## How an agent should retrieve context

1. Resolve an exact record ID first. For a topic, list plausible matches and disambiguate by user, action and surface. If two meanings remain plausible, state both.
2. Read the matching requirement and the decision that governs it. Follow replacements to the current decision. Check that the replacement covers the same population.
3. Read observed evidence only for the claim at hand. For a change, also inspect scenarios and contracts that directly depend on the requirement.
4. Stop when the answer names a supported action, a boundary and any missing decision. Report inaccessible or conflicting evidence. Avoid loading unrelated records through a shared parent.

For a long task, record the revision used. Compare new revisions before applying them. If an accepted rule changed mid-task, show the affected work and get a human decision before continuing under the new rule.

Use the [task workflows](workflows/README.md) to prepare a handoff or [copy a record](../templates/README.md) into your project.

## What to measure

Compare the same tasks with and without linked records. Keep the model, tools and available time constant. Score correctness, unsupported claims, source accuracy and whether the agent asks for a decision only where needed. Include an easy case that should proceed without escalation. Keep scoring notes outside the agent's reading set and report failures alongside successes.

The [record model](model.md) defines the links. The [review guide](review.md) explains who may change their meaning.
