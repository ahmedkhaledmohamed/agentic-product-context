# Agentic Product Context

A product manager and an engineer can agree that offline edits must survive a conflict and still disagree about whose edit should appear first. A coding agent needs to know which part is settled before it writes a conflict resolver.

This project gives teams a way to record that distinction in version control. Start with one consequential question, link the decision and evidence, and leave enough information for the next person to challenge the answer.

## Try the first case

Open [Two edits to one deadline](example/README.md) and give a repository-aware agent this task.

> A colleague wants the newest edit to win automatically. Find the rule that applies to this request. What could we safely design today? What needs another decision? Cite the relevant records and give one example that would disprove your recommendation.

Check the answer yourself. Can you trace each claim to a specific record? Would the recommendation still hold if one device had the wrong time? Try changing only the delivery date. An answer about which edit wins should stay the same.

## Find the rule in the example

With Python 3.9 or later, try these commands from the project root.

```sh
python3 scripts/lookup.py REQ-7
python3 scripts/lookup.py --topic "offline editing"
python3 scripts/validate.py
```

The first lookup connects the guest access rule to its decision, scenarios and open question about local drafts. See [the tooling guide](docs/tooling.md) for JSON output, separate collections and optional schema checks.

## Choose a starting point

| Your task | Read |
|---|---|
| Adopt this for a team | [Minimum context and ownership](framework/README.md) |
| Start a record in your project | [Copyable templates](templates/README.md) |
| Work with a product or engineering agent | [Six workflows](framework/workflows/README.md) · [Worked review](framework/workflows/review-example.md) |
| Design a record or build an index | [Record types and relationships](framework/model.md) |
| Challenge a claim or handle conflicting sources | [Evidence and decisions](framework/review.md) |
| Understand the design choices | [Public research and alternatives](docs/references.md) |
| Compare answers across four reading conditions | [Evaluation guide](docs/evaluation.md) · [Pilot results](docs/pilot.md) |
| Connect a coding agent | [Setup and discovery checks](docs/agent-integration.md) · [Agent instructions](AGENTS.md) |
| Contribute or report a concern | [Contribution guide](CONTRIBUTING.md) · [Governance](GOVERNANCE.md) · [Security](SECURITY.md) |

This draft contains a manual walkthrough using a fictional application named Harbour. The application, customer accounts and evidence are invented. The checks cover documentation structure. The pilot compares answers on synthetic material. Application behaviour and native client integrations remain unverified. The method remains a proposal to test.
