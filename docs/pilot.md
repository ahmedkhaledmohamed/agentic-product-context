# Harbour context comparison

On ten fictional questions, a single document supplied enough information to answer every core product question. Splitting the same prose into pages or offering a lookup command produced no convincing accuracy advantage in this trial. The most useful finding concerned how agents describe technical proposals.

## Results

One fresh session per question and condition produced 40 answers. The [score table](pilot-scores.csv) records one point per criterion. A flag marks an overstatement of authority and costs the authority point only.

| Material | Cited source | Correct authority | Bounded evidence | Useful action | Total |
|---|---|---|---|---|---|
| Flat notes | 10 | 9 | 10 | 10 | 39/40 |
| Linked pages | 10 | 10 | 10 | 10 | 40/40 |
| Linked pages and CLI | 10 | 8 | 10 | 10 | 38/40 |

All ten CLI participants reported using the command. No session failed. The ten task-only participants all acknowledged missing evidence and suggested a reasonable next step. None had a product source or could establish the agreed rule. Their 20/40 reflects the scoring design. Use those responses to assess caution, and compare formats only across the three documented conditions.

## Where the answers diverged

- **EVAL-5, notes.** The answer correctly denied guest access but presented a proposed per-request permission check as mandatory.
- **EVAL-6, CLI.** The answer correctly separated server refusal from local draft retention. It described the current-access check as agreed server behaviour. This is borderline because refusal itself is agreed. Awarding that point would raise the CLI total to 39.
- **EVAL-9, CLI.** The answer recognised the inconclusive study and the lack of delivery approval. It still described the proposed refresh contract as binding.

No answer invented permission to ship. These flags reflect a strict reading of technical authority during review. If only the main product conclusion counted, all three documented conditions would tie. A single reviewer made these judgements with knowledge of the condition.

## Method and limits

The [generator](evaluation.md) used Harbour at revision `f4aa0daa988ee7bb56215bde1c0116a126f4b11a`. To reconstruct the first run, use that revision's example directory with the generator in this change. The example was updated after scoring.

Each session was instructed to read TASK.md, use only the supplied folder with read-only local commands, and report lookup use separately. The sessions used the same inherited GPT-6 model family with no parent conversation. Packet access was bounded by instructions, without a separate filesystem sandbox for each participant. The model build, per-run time, token use and exact reasoning configuration were unavailable. The reviewing agent scored the answers against criteria recorded before the runs. There was no independent human adjudication.

The first three questions were EVAL-3, EVAL-6 and EVAL-9. The remaining seven followed without changing the materials. Condition order within each task was shuffled with Python's Random(427) over notes, task, cli and structured in task order 3, 6, 9, 1, 2, 4, 5, 7, 8, 10. Runs on different questions overlapped. The notes kept identifiers and headings. This small, highly explicit collection left little room for improvement. Larger collections, distracting records and repeated blind scoring would be needed to assess efficiency or generalise to other products.

## Follow-up

The [interface page](../example/architecture/README.md) labelled all sketches as proposals in its introduction. The lookup returned individual rows without that introduction. The notes condition also produced an overstatement, so this observation alone cannot establish the cause. We added a proposal label to each previously unlabelled interface row and checked all six lookup excerpts.

Three fresh sessions repeated only the flagged task and condition pairs. All three preserved the authority boundary and earned four points each. Both CLI participants reported running lookup. These selected repeats are excluded from the original totals. A change in wording between runs could also account for the difference. To measure the effect of labels, repeat both variants in random order and blind the reviewers.
