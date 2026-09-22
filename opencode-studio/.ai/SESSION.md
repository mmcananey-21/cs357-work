# Session Log (append-only)

## 2026-09-22
- Scope: Part 4 first agent run, candidate-0.
- Completed: scoped from .ai/CONTEXT.md (interview), planned, rejected the
  overstepping plan (ranked values 5 and 4), wrote artifact/workbench_runbook.md,
  tagged candidate-0.
- Did not do: approve the rejected plan; any edit outside artifact/ (verified by
  git status after the run).
- Validation: git status clean before the run; the write landed at
  artifact/workbench_runbook.md and was read back.
- Next Safe Action: write followup_prompt.txt and run the Part 5 refine turn.

> Correction (2026-09-22): the agent's own attempt to write this file produced an
> echo of the prompt instead of an entry. The content above replaces that echo.
> What the agent believed it wrote did not match what landed (gap recorded as a
> finding in the readme).

## 2026-09-22
- Scope: Part 5 scoring + refine turn, Part 6 traceability and cold handoff.
- Completed: scored candidate-0 (critique.md, 16/34 = 0.471, blocked by C1), ran
  the refine turn (agent_trace_2.txt), wrote DECISION_LOG.md, traceability.md,
  KICKOFF_PROMPT.txt, and 05-cold-handoff.md, and pinned ollama/llama3.2 as the
  project default model.
- Did not do: reach 0.85; the refine turn claimed success but changed nothing
  (`git diff 40ae9cf -- artifact/` is empty); the cold session made no tool calls,
  asked no questions, and did not restate the mission.
- Validation: re-read the artifact and git diff instead of the model's summary.
- Next Safe Action: independent reviewer (student) verifies the readme's self-check
  rows and packs the submission ZIP per the deliverable layout before turning in.