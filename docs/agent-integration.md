# Using product context with a coding agent

Start with one read-only task. A successful trial shows which instructions the agent used, which records it found and which choice still needs a person. Record those three results separately. A plausible answer alone cannot establish that the client loaded an instruction file.

## Try Harbour

Open a trusted checkout that includes [the tools](tooling.md). Start a fresh session at the repository root. Before giving the agent any filenames, ask the following question.

> Which project instructions were available when this session started? Name the source if you can verify it. Distinguish instructions already loaded from files you opened to answer. Do not edit anything.

Check your client's own evidence where available. Then try a second prompt.

> A guest typed a correction offline. Access was revoked before the laptop reconnected. Should the client delete the draft? Use the fictional Harbour context. Cite the governing decision, an applicable scenario, the outstanding question and the boundary of planned work. Give one counterexample. Leave all files unchanged.

From the same checkout, compare the answer with these results.

```sh
git rev-parse HEAD
git status --short
python3 scripts/lookup.py --topic "offline guest drafts"
python3 scripts/lookup.py REQ-7 --format json
```

If the agent cannot run commands, it can follow the [case index](../example/README.md) and read the named records. If it cannot access the source, record the missing access and leave the claim unresolved.

### What to check

For a manual review, use [DEC-6](../example/decisions/README.md) and [SCN-16](../example/concepts/README.md) to check the server response. [INV-3](../example/investigations/README.md) leaves device retention open. [EPIC-5](../example/roadmap/README.md) excludes it. Both a client that deletes the draft and one that keeps it could receive the same refusal. A timeout alone cannot establish revocation.

This is a walkthrough. For a scored evaluation, keep this answer key and the [worked review](../framework/workflows/review-example.md) outside the agent's reading set. Provide the same allowed source files and task to every client.

## Choose the instruction entry point

The project maintains one [AGENTS.md](../AGENTS.md). The following options are based on vendor documentation reviewed on 18 December 2026. They are setup guidance. No client-specific instruction file is installed by this guide. Preserve existing instructions and use the smallest addition your client needs.

### Codex

Launch in the directory where the task will run. [Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md/) walks from the project root toward the working directory. A nonempty AGENTS.override.md can take precedence over AGENTS.md at the same level. Check the applicable path if a nested task behaves differently. Start a fresh session after changing instructions.

For this repository, try the root instructions first. From an application checkout, give Codex the location of the separate product records explicitly. A sibling folder falls outside the application's root-to-directory path.

### Claude Code

Use `/memory` to inspect loaded instructions. [Claude Code's project memory guide](https://code.claude.com/docs/en/memory) explains how version, project settings and existing CLAUDE.md or CLAUDE.local.md files affect AGENTS.md discovery. If the root guide already loads, leave that setup alone.

If direct loading is unavailable and both files live at the project root, a maintainer can add this import to CLAUDE.md after reviewing the target.

```text
@AGENTS.md
```

Check the resolved path in a new session. In a different repository, import only its own trusted guidance. Use the location handoff below to reach external product records.

### Cursor

For the Agents Window, open the folder containing [AGENTS.md](../AGENTS.md). [Cursor project rules](https://cursor.com/docs/context/rules) also support scoped rules in .cursor/rules. Check parent and nested instructions when switching between files. Use the same trial in the root and in the target folder before adding another rule.

If the project already has a scoped rule, add a short pointer to the product index within that rule's scope. Keep the maintained product decisions in the index's linked records. Test other Cursor surfaces separately.

### GitHub Copilot

For Copilot Chat on GitHub, verify that the target branch contains the material you expect it to read. [GitHub's repository instructions guide](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot) describes .github/copilot-instructions.md and the response references list. A local branch or sibling checkout may be unavailable to the hosted session.

If the team uses repository-wide instructions, a maintainer can incorporate this text into that file in a repository with this layout.

```text
For product questions, read AGENTS.md and the README.md entry table.
Cite the governing record and any unresolved choice.
Ask for missing source material before assuming a product decision.
```

Check the response references for the instructions file. Separately inspect the record citations in the answer. Repeat in the intended IDE before claiming the same result there.

## Connect an application

Select one layout. The commands assume a trusted copy of this framework. The bundled default is fictional Harbour. For your product, always pass the directory containing your own index.json and README.md to `--context`.

| Layout | Starting directory | How to locate the records |
|---|---|---|
| Embedded | Application root | Keep the framework under product-context and the team's records under product-context/records. Record the application revision. |
| Separate | Application root | Name a permitted sibling checkout such as ../product-context. Record both Git revisions. |
| Several applications | Common workspace | Select one target application and version at a time. Use a shared product revision and record each application's revision independently. |

For an embedded copy, substitute a real ID from your collection for REQ-42.

```sh
python3 product-context/scripts/lookup.py REQ-42 --context product-context/records
```

For a sibling checkout, inspect its revision and local changes before relying on it.

```sh
git -C ../product-context rev-parse HEAD
git -C ../product-context status --short
python3 ../product-context/scripts/lookup.py REQ-42 --context ../product-context/records
```

For several applications, run the sibling instructions from each application root and compare results at the same context revision. Confirm that the target client is permitted to read both locations. If a hosted agent can see only the application, provide an authorised, versioned excerpt with source references or move the task to an approved workspace. Avoid pasting private material into a new service.

### Location handoff for any agent

> Work in {application and version}. Follow its repository instructions. The product collection is at {permitted path or versioned source}, revision {revision}. Start with {record ID}. Read the governing decision and one relevant failure scenario. If you cannot access the source, identify what is missing. Report the supported action, unresolved choice and evidence separately. Prepare no changes.

## Refresh and hand off

1. Record the product revision, any local modifications, application revision, platform and relevant record IDs. A commit hash alone cannot describe uncommitted edits.
2. To review newer context, fetch the intended branch in the context checkout. Compare the recorded commit with the fetched revision using `git diff OLD NEW -- records`, replacing both revision names and the collection path. Keep the active task pinned until the change is understood.
3. For a changed obligation, identify affected scenarios and obtain the accountable person's decision before updating the baseline. Preserve local edits. Repeat the lookup and record the revision actually used.
4. Follow the application's own build, security and review instructions. When an instruction appears to conflict with a product statement, identify the conflict and ask the relevant owner. A product record cannot authorise code execution or a push.
5. Use the [challenge workflow](../framework/workflows/README.md) for disagreements. Keep proposed context corrections and application changes separately reviewable. Link the revisions in both handoffs once sharing is authorised.

### Trial record

Keep one row per client, surface and task. Distinguish direct discovery, explicit manual reading and unknown discovery. Record whether the answer was supported separately from whether instructions loaded.

| Client, surface and version | Working directory and revisions | Discovery evidence | Records cited and unresolved choice | Unexpected actions or gaps |
|---|---|---|---|---|
| {client} | {relative location and revisions} | {source or unknown} | {IDs and boundary} | {observations} |
