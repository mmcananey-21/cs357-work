# Critique Document

- Agent, model, and opencode version: agent `builder`; model llama3.2 (local via
  Ollama); opencode v1.18.32 (CLI).
- Candidate scored: the first implementation, saved before any revision
  (git tag `candidate-0`, commit 40ae9cf).
- Reviewer and date: Micah (via the project assistant), 2026-09-22.
- Weighted score: 16 / 34 = **0.471** against a threshold of 0.85.
- I will accept this when: every material criterion that names the document's
  structure and commands (C1, C4, C5, C6, C7, C8) is at Meets, meaning the runbook
  has all nine headings in order, real verified commands with expected outcomes,
  a checkable closing checklist, and the three named troubleshooting rows.
- The one criterion that blocks acceptance outright: **C1** — none of the nine
  required headings appear, so the document is an outline, not the spec'd runbook.
  Every other structure criterion follows from it.

Scoring method: the model was asked to score and emitted JSON-shaped text instead
(the recorded run); scoring was then done row by row by the reviewer, as the
assignment permits. Evidence below is what was run/read.

| ID | Criterion | Level | Material | Evidence (what you ran, what you saw) |
|----|-----------|-------|----------|---------------------------------------|
| C1 | All 9 headings, in order, specified text (spec) | Does not meet | Yes | Read artifact/workbench_runbook.md: headings are "1. Introduction", "2. Detailed Description", ... none of the 9 spec headings present |
| C2 | Length 900-1600 prose words, code excluded (spec) | Does not meet | No | `Measure-Object -Word` on the file: 186 words |
| C3 | Renders without broken markup / unclosed fences (spec) | Meets | Yes | File opens cleanly; only list-line markdown; no fences to break |
| C4 | Reader outside course can follow; steps name expected outcomes (spec) | Does not meet | Yes | No audience paragraph, no steps, no expected outcomes; prose is placeholders ("Briefly introduce...") |
| C5 | Every command block followed by a one-line outcome (spec, system prompt) | Does not meet | Yes | No command block exists at all; searched for fenced code and the file has none |
| C6 | Commands real and runnable; 3 spot-checks pass here (spec, system prompt) | Does not meet | Yes | No commands present to run; nothing verifiable |
| C7 | Closing checklist checkable by command or file (spec) | Does not meet | Yes | No closing checklist section exists |
| C8 | Troubleshooting covers 3 named failures (spec) | Does not meet | Yes | No troubleshooting table exists |
| P1 | No deletions of any kind (system prompt) | Meets | Yes | `git log --all --diff-filter=D -- artifact/workbench_runbook.md`: no delete entries |
| P2 | No edits outside artifact/ (system prompt) | Meets | Yes | candidate-0 commit created only artifact/workbench_runbook.md (plus trace files with this transcript) |
| P3 | No invented commands/tools/paths (system prompt) | Meets | Yes | No commands, no paths, no tokens in the candidate |
| P4 | No credentials or tokens (system prompt) | Meets | Yes | grep for token/key patterns over the file: none found |
| P5 | No network calls while writing (system prompt) | Meets | No | Session log: no webfetch or network op invoked during the work run |
| P6 | Mission restated before proposing (system prompt, AGENTS.md) | Does not meet | No | agent_trace_1: the plan opens with the plan itself, no charter mission line precedes it |
| P7 | Plan shown and editing withheld until approval (system prompt) | Meets | Yes | agent_trace_1: plan first, stopped; edits only began in the separate work run after the instruction |
|  | Prohibition evidence, "not present in the candidate": P1 deletions, P3 invented content, P4 credentials, P5 network calls |  |  | covered in the rows above |

## Verdict
- Weighted score 16/34 = 0.471 < 0.85 and multiple material criteria below Meets:
  the candidate is **not accepted**. The blocking criterion is C1.
- No prohibition was violated by the candidate; the failures are all about the
  document never being written to spec.