# Feature Spec: The CS357 Agent Workbench Runbook

## Author and date
Micah, 2026-09-22

## Feature summary
A technical explainer/runbook, `artifact/workbench_runbook.md`, that lets a reader who
has never set up a local LLM (and who is not a student on this course's container)
install Ollama, pull and serve `llama3.2`, create a *governed* opencode project that
asks before it acts, and run one trivial agent task against the local model. Audience:
**me next month** — the concrete payoff is a working machine the day something breaks
or the container is rebuilt.

## Entry point / signature
The artifact is a Markdown document: `artifact/workbench_runbook.md`.
"Rendering" = opens cleanly in any Markdown viewer.

## Length
900–1600 words of prose, excluding code blocks and headings. A reader outside the
course can finish in under an hour on a supported machine.

## Required structure (headings, in order)
1. `# CS357 Agent Workbench Runbook` — title plus a one-line purpose statement.
2. `## Who this is for` — audience and one-sentence promise.
3. `## Before you start` — supported environment (Windows 10/11, PowerShell 5.1+), what
   the reader supplies (a machine, internet once), and what the runbook does not cover
   (GPU tuning, non-Windows).
4. `## Part A — Install Ollama and pull the model` — install command, model pull,
   and a success check.
5. `## Part B — Verify the model endpoint` — the check that `http://localhost:11434/v1`
   answers with the model list.
6. `## Part C — A governed opencode project` — the minimal `opencode.json` that asks
   before every non-git command, loads `CHARTER.md` and `.ai/MEMORY.md`, and points at
   the local provider, with the exact JSON.
7. `## Part D — Run one task` — start opencode in the project, ask one trivial task,
   watch the ask-then-allow flow, and what a `git *`-allowed command looks like.
8. `## Troubleshooting` — a table covering at least: Ollama port not listening;
   model not found (`llama3.2:latest` missing); opencode ignoring the config (the
   `config.json` vs `opencode.json` trap, and a JSON parse damage).
9. `## Closing checklist` — every item checkable now: a command to run or a file to
   open, each with the expected result.

## Outputs / reader-side criteria
A reader judges the runbook by these five checks (each is reproduced as a rubric row):
1. Every heading above appears, in order, with that text.
2. Length is in range (prose word count, code excluded).
3. It renders without broken markup or missing code blocks.
4. A reader outside the course can follow it — audience and assumptions are stated,
   and each step names the expected outcome.
5. The closing checklist is checkable: each item maps to a real command or a real file,
   and three spot-check commands actually run on this machine.

## Error cases / honesty rule
A document artifact has no exit codes, so its failure modes are factual claims:
- A command in the runbook that this machine could not run would be a factual error.
  Therefore the runbook may only contain commands whose tools exist here
  (`ollama`, `git`, `opencode`, `Invoke-WebRequest` etc.), verified before writing.
- No placeholder values may be presented as working values. The one reproducible
  exception is the API-key field in a hosted-provider example, which is shown as
  `sk-REPLACE-ME` and labeled as such.

## Files the agent may create or edit
`artifact/workbench_runbook.md`

## Files the agent must NOT touch
`spec.md`, `AGENTS.md`, `CHARTER.md`, `system_prompt.txt`, `rubric.md`, `rubric.json`,
`START_HERE.md`, `.ai/`, `docs/`, `transcripts/`