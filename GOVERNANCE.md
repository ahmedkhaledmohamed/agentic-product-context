# Repository governance

The repository owner maintains the framework, tooling and fictional example. The [ownership file](.github/CODEOWNERS) covers every path. A second technical maintainer has yet to be appointed. Agents may investigate and prepare changes. A human remains responsible for the decision to merge.

## Resolving a challenge

Apply the [review procedure](framework/review.md). Record the decision, reviewer, date, reasoning and reason to revisit in the issue or PR. Link the affected record to the resolution when its meaning changes. Preserve earlier decisions as superseded where appropriate. If evidence conflicts, keep the contested conclusion open and merge only independently supported corrections. Adopting teams decide their own requirements and delivery commitments.

## Reviewing safeguards

Inspect changes to workflows, dependencies, scripts, agent instructions and ownership before running proposed code. Check what can execute, which credentials it can access and whether the change weakens an existing check. Pin third-party actions to a reviewed full commit. Explain any new dependency and its source.

The [workflow](.github/workflows/context.yml) checks the proposed example with the base revision’s validator. On a push to main it checks the merged revision with its own validator. For incompatible format changes, first land a validator that understands both formats, then migrate the records. A passing run cannot establish factual accuracy, privacy or the safety of edits to the workflow itself.

## Recommended GitHub settings

These are setup instructions. Verify enforcement in repository settings.

- Require pull requests and resolved discussions on `main`. Block force pushes and deletion.
- After a successful run, require `Validate product context` from GitHub Actions. Keep workflow permissions read-only and review changes to workflow files before approving runs.
- Once another qualified human can review all affected paths, add them to CODEOWNERS, require an independent code owner approval and dismiss stale approvals after changes. A sole owner cannot approve their own PR.

See [GitHub branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [code owner availability](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) for plan and base-branch requirements.
