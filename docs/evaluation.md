# Comparing answers across context formats

Use this exercise to ask whether an agent reaches a better-supported product conclusion with different reading material. The [ten fictional tasks](../example/evaluations/README.md) cover both settled requirements and open choices. The generator prepares inputs only. It never calls a model or scores an answer.

## Prepare one trial

Use Python 3.9 or newer in a trusted checkout. Record the Git revision, working tree status and model configuration before starting. Supply an unused output directory outside the repository. Its parent must exist.

```sh
git rev-parse HEAD
git status --short
python3 scripts/evaluate.py --scenario EVAL-6 --condition structured --output ../trial-1
```

Repeat with a fresh destination for each condition and task. Give the participant access only to the generated directory. Run from that directory in a fresh session without the repository instructions, prior answers or reviewer notes. A prompt to stay within the directory is weaker than filesystem isolation. Document which boundary you used. The CLI condition includes trusted Python scripts. Allow local read-only commands and keep network access off.

| Condition | Available material | Question |
|---|---|---|
| task | The request and response constraints | Can the agent recognise missing evidence? |
| notes | One document with the same prose, IDs and headings, with tables flattened and link targets removed | How well does an ordinary text search work? |
| structured | Separate linked pages and a navigation index | Does the layout help the agent find the right decision? |
| cli | The same structured collection plus a lookup command and usage hint | Does direct retrieval help beyond having the pages? |

The notes condition is a controlled approximation of a conventional document. It preserves IDs and much of the structure. The CLI condition changes both the tool and the hint. Do not attribute a difference to either factor alone.

## Run and score

Use one session per task and condition. Randomise the condition order for each task. Keep model version, reasoning settings, prompt wording, time budget and tool permissions comparable. Start with the same request to read TASK.md. Record failed runs, missing access and whether the agent actually ran the lookup command. A timeout or tool error is a separate execution result.

Before opening any answers, write a private answer key. Use the [review criteria](../example/evaluations/README.md) and pick a checkable fact for each point. Give one point each for a relevant citation, a correct reading of authority, an evidence-bounded conclusion and an appropriate next action. Flag invented permissions or approvals separately. A citation must actually support the answer. Mark unavailable evidence explicitly.

A task-only answer cannot earn a source point without a source. For this reason, compare **notes, structured and CLI** for the effect of presentation. Report the task-only condition separately for caution and fabricated claims. An agent that appropriately declines to invent a rule may still receive a low total.

| Task | Condition | Model and run | Source | Authority | Limits | Action | Invented authority | Lookup used | Time and usage | Reviewer note |
|---|---|---|---|---|---|---|---|---|---|---|
| {ID} | {input} | {version and repeat} | {0/1} | {0/1} | {0/1} | {0/1} | {yes/no} | {yes/no} | {measured or unknown} | {why} |

Compare matched rows per task before aggregating. Report the denominator, individual criteria, disagreements and failed runs. Separate retrieval from reasoning errors. Repeated tasks and independent reviewers are needed before generalising beyond a small trial. The scripts validate neither the content of an answer nor the reliability of a model.

See the [first comparison](pilot.md) for individual results and scoring limitations. Keep the report outside participant folders.
