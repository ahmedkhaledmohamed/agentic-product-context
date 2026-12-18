# Public research and design choices

Reviewed 18 December 2026. These sources describe their own methods or products. The recommendations in the last column are choices for this project. The review compares documentation. It does not establish interoperability, performance or exclusive novelty.

## Agent context and portability

| Public source | Relevant idea | Choice and limit |
|---|---|---|
| [Anthropic on context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Retrieve detail when a task needs it. | Start with an exact reference and expand deliberately. Test whether this misses cross-cutting decisions. |
| [AGENTS.md](https://agents.md/) and [Codex instructions](https://developers.openai.com/codex/guides/agents-md/) | A repository can carry instructions. Codex discovers them along a directory path. | Keep a short root guide with links. A sibling repository needs explicit discovery. |
| [Claude Code memory](https://code.claude.com/docs/en/memory) | CLAUDE.md can import other files. | Consider an import after testing its scope. Avoid a second maintained product policy. |
| [Cursor rules](https://cursor.com/docs/context/rules) | Project rules can be scoped. | Consider scoped routing for large projects. Keep the reference case readable with plain files. |
| [Copilot repository instructions](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot) | Repository guidance can live in a dedicated instructions file. | Test a small adapter per supported surface before claiming compatibility. |

## Product and engineering methods

| Public source | Relevant idea | Choice and limit |
|---|---|---|
| [Jobs to Be Done](https://www.christenseninstitute.org/theory/jobs-to-be-done/) | Circumstances shape the progress a person seeks. | Explain the handoff problem before naming a feature. An invented case cannot validate demand. |
| [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html) | A term can have different meanings across boundaries. | Define recovery from the crew's perspective separately from storage. Avoid imposing one vocabulary on every system. |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | A specification can inform planning, task breakdown and implementation. | Carry intent into engineering work. Keep delivery approval explicit and leave task generation to the adopting team. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | A proposed change can group a rationale and specification changes. | Review a focused change alongside its evidence. Retain the reason when a proposal is rejected. |
| [NASA requirements management](https://www.nasa.gov/reference/6-2-requirements-management/) | Trace requirements and assess effects of changes. | Link a decision to affected obligations and scenarios. Begin with a small set of references. |
| [Cucumber Gherkin reference](https://cucumber.io/docs/gherkin/reference/) | Preconditions, action and outcome make examples concrete. | Use readable scenarios. Record test execution independently. |
| [Michael Nygard on decision records](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) | Preserve the context and consequences of a decision over time. | Keep replaced choices discoverable and record the scope of each replacement. |
| [Diátaxis](https://diataxis.fr/) | Readers learning a topic and readers looking up facts have different needs. | Separate the walkthrough from the record dictionary. |

## Checks and evaluation

| Public source | Relevant idea | Choice and limit |
|---|---|---|
| [JSON Schema object reference](https://json-schema.org/understanding-json-schema/reference/object) | Declare required properties and constrain extra fields. | Evaluate schemas for individual records. Validate cross-file relationships separately. |
| [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) | File paths can route reviews. | Route changes to maintainers. Product authority must still be established for the specific decision. |
| [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use) | Workflow inputs can be untrusted and token privileges matter. | Design future CI to inspect proposed data with trusted tooling and minimal permissions. |
| [OWASP prompt injection guidance](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | External material may contain instructions aimed at the model. | Treat records as evidence and limit action permissions. Written instructions alone cannot enforce isolation. |
| [OpenAI evaluation practices](https://platform.openai.com/docs/guides/evaluation-best-practices) | Use task-specific cases and defined scoring criteria. | Include counterexamples and preserve failed runs. No comparative result is claimed. |

## What this project proposes

The [model](../framework/model.md) connects the authority for a product choice to independently supported claims about implementation, verification, availability, outcome and scheduling. The [walkthrough](../example/README.md) changes one fact at a time so reviewers can test whether unrelated conclusions stay stable. This combination is the project's design hypothesis.

This draft links to public material and summarises it in original prose. It includes no third-party code, diagrams, templates or bundled dependencies. Before importing any such asset, record its exact revision, applicable terms, attribution and redistribution conditions. See [license scope and attribution](../LICENSE.md) for the project’s own material.
