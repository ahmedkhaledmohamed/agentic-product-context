# Contributing

Start with the smallest claim you want to change. Search existing issues and [decisions](example/decisions/README.md) first. Use a challenge issue for conflicting evidence or a proposal for a new outcome. A small correction can go straight to a pull request. Follow the [security policy](SECURITY.md) for sensitive findings.

1. Branch from current `main`. Select one [workflow](framework/workflows/README.md) and the relevant [template](templates/README.md). Preserve existing IDs and link back to the source of the claim.
2. Describe the affected person, the evidence and its limits. For example, two edits surviving one reconnect leaves the ordering rule unresolved. Record the competing explanation and the next observation that could distinguish them.
3. From a trusted checkout run `python3 scripts/validate.py` and `python3 scripts/lookup.py REQ-1` for the bundled example. Substitute the changed ID as appropriate. Follow changed links and try a case that should fail. See [tooling](docs/tooling.md) for the limits of these checks.
4. Inspect the full patch and commit history before sharing. Use synthetic examples and public references you have permission to share. Exclude transcripts, local paths, private data and credentials.
5. Open a focused PR. Include the checks you ran and any missing evidence. If an agent helped, verify its citations and conclusions yourself. Answer challenges by updating the evidence, narrowing the claim or explaining why it stands.

For unfamiliar changes, inspect the diff before running anything. To reproduce the PR check, use a disposable trusted base checkout, replace only its `example/` and `framework/` with the proposed regular files after excluding links and submodules, then run the base validator. Review script changes separately in isolation.

See [governance](GOVERNANCE.md) for who resolves disagreements and how changes reach the default branch.

Before submitting, check the [license for each affected path](LICENSE.md). Contribute only material you have the right to share under those terms. Flag third-party material and its permissions for review before including it.
