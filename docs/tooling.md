# Look up and validate product records

Run the commands below from a trusted checkout with Python 3.9 or later. The default commands use the standard library and read local files. No credentials or network connection are needed.

## Answer a question

```sh
python3 scripts/lookup.py REQ-7
python3 scripts/lookup.py INV-3 --format json
python3 scripts/validate.py
```

An exact ID returns the source excerpt, relative filename and line, then records that directly refer to it or that it references. IDs are case insensitive on input. Read the surrounding document for scope, review dates and shared assumptions. Each related excerpt has its own authority. A reference alone grants no approval.

In the bundled case, text output points to files from the project root, such as `example/README.md:13`. With a separate `--context`, read paths from that collection’s root. The JSON `file` field is always relative to the collection root.

For example, REQ-7 requires refusal of a revoked guest's write. The linked investigation INV-3 leaves local retention open. Follow EPIC-5 separately if you need its initiative. Expanding every parent automatically would pull unrelated work into this question.

Topic search matches all whitespace-separated words as case-insensitive substrings of a single excerpt or its aliases. It returns direct matches only. Use an exact ID next. Unknown IDs, empty or unmatched queries and invalid records produce a nonzero exit code. JSON output has two arrays, `matches` and `related`. Each follows the [records schema](../schemas/records.schema.json).

## Use a separate collection

Point either command at a directory with `--context PATH`. Use a dedicated folder containing only Markdown and one [index.json](../example/index.json). Keep scripts, binaries, symlinks, private notes and credentials outside it. Start with this index.

```json
{"aliases": {}, "links": {}}
```

Create a README.md that links to each page directly or through another page. Copy a [template](../templates/README.md) into the folder. Replace every placeholder. This minimal file can be saved as edit.md and reached with a relative link from the README.

```markdown
# REQ-42 · Offline edit

- Authority — proposed

A writer can recover an unsent correction after a restart.

| Scenario ID | Given | When | Then |
|---|---|---|---|
| SCN-91 | A correction is pending | The editor restarts | The pending text is available |
```

Add synonyms to `aliases` and missing relationships to `links`. Both map existing IDs to lists of unique strings. Link values must be existing IDs. These are search aids. The Markdown remains the source for claims. See the [index schema](../schemas/index.schema.json).

## Writing conventions

- Use uppercase IDs with a positive number and a unique definition. The [record model](../framework/model.md) explains what each represents. Supported prefixes are JOB, OUT, REQ, SCN, CON, DEC, INV, OBS, HYP, INIT, EPIC, DONE and EVAL.
- A single-record file begins with a level-one heading starting with the ID. Use the template's exact field spelling. For a requirement use `- Authority — proposed`, for an epic use `- Delivery state — candidate`, and for a decision or investigation use `- State — proposed` or `- State — open` respectively. A superseded decision must include “Superseded by” and its replacement ID.
- The bundled case also uses table rows starting with a plain ID, customer rows with the Job in the second column, bold lead-ins, inline hypothesis IDs and level-two requirement or investigation sections. Follow the existing examples for these compact layouts. A requirement section ends its description with capability, jobs, state, decision or investigation, and contract separated by centred dots.
- Each reference is literal. Spell out individual IDs when every member of a range must be searchable. Add links in the index if the relationship is implicit. Numbers mentioned in examples count as references too.
- This lightweight reader handles a limited Markdown format. Use one line per table row, ordinary inline links and simple heading anchors. Avoid embedded pipes, fenced example records and arbitrary Markdown extensions inside the collection.

## Validation boundaries

The default check covers duplicate definitions, unresolved IDs, selected state and relationship rules, local link targets and reachability. It flags some common credentials and local account paths. The bundled case can also link out to framework guides. External URLs are skipped. Only the context directory is checked. The lookup command skips the navigation pass.

For an additional check, install `jsonschema>=4.18,<5` in a separate Python environment and run `python3 scripts/validate.py --schemas` there. This verifies the two schema documents against Draft 2020-12 and checks the navigation data and extracted records. The default pass does not execute JSON Schema.

A matching decision state cannot prove the decision actually covers a requirement. A reviewer still needs to check the source, scope, evidence quality, ownership and any confidential material. When reviewing an untrusted contribution, run the tools from a separate trusted checkout against an exported collection. Never execute proposed scripts to approve their own changes.
