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

## 2026-09-22
- Scope: verification pass against the full assignment page (checklist run).
- Completed: diffed every deliverable (config, charter, contract, system prompt,
  rubric, transcripts, artifact, critique, traceability, kickoff, cold handoff)
  against the assignment text; re-ran the live checks (ollama.exe, models list,
  git status); fixed `docs/traceability.md` -> `traceability.md` in KICKOFF_PROMPT.txt;
  rewrote the broken-link note into "the link that broke, and the sentence that fixed
  it"; added the deferrable charter template sections to the readme's deletion list;
  pasted the genuine definition-of-success output; added Checkpoint 0-6 answers and
  the Submission-section answers; captured a real harness-side refusal in a live
  wiring probe (00) so the ask path is shown, not just described.
- Did not do: trigger the gate inside a Part 3 candidate run (the model never
  attempted a tool there; the live probe is the honest substitute); verify a CLI
  version by rerun (CLI not on PATH; temp-path copy 1.18.32 used for the probe).
- Validation: `git status`/`git diff` instead of summaries; each new readme answer
  cites its transcript line.
- Next Safe Action: commit this pass; student still fills the learning-log prompts
  and the hours row, packs the submission ZIP, and pushes to origin/main.

## 2026-09-22
- Scope: carry the template's Long-Term Architecture and Autonomous Operation Rules
  into the charter after re-reading the assignment page (Step 5 allows keeping any
  optional section that is honestly enforced).
- Completed: added both sections to CHARTER.md with the enforcement points named
  (opencode.json gates, append-only memory, escalation), updated readme's deleted/
  carried lists and self-check, and recorded the choice as D3 in DECISION_LOG.md
  with the rejected alternative (delete all three).
- Did not do: carry Testing Charter (still deleted, reason stands); touch any
  transcript or the artifact.
- Validation: re-read the assignment page's Step 5 wording and the rubric row that
  scores "every deleted template section listed with a one-line reason"; verified
  each rule carried into the charter is one AGENTS.md or opencode.json already
  enforces.
- Next Safe Action: student fills the readme learning log and hours, then packages
  and pushes; the charter amendment is deliberate, so no further charter edits this
  session.

## 2026-09-24
- Scope: candidate-1 re-run, an honest retest of the Part 4/5 capability finding.
- Completed: plan turn (agent_trace_3.txt: three attempts — malformed tool-call JSON,
  an announced subagent that never launched, hallucinated generic headings), a
  spec-grounded work turn (agent_trace_4.txt), an un-dictated work turn
  (agent_trace_5.txt), a no-`--auto` work turn that would have surfaced a real
  permission check (agent_trace_6.txt), and the one proven mechanism retried: the
  exact-content dictation (agent_trace_7.txt no-`--auto` — the model emitted a real
  edit tool call and the harness refused it on the permission block; agent_trace_8.txt
  with `--auto` — the write landed but carried only the prompt's first line);
  readme and traces record each attempt and the git status verifying artifact/
  recovered to candidate-0.
- Did not do: write the runbook content for the agent (the assignment gives the
  artifact to the agent, not the student); edit rubric.md or spec.md to make the
  candidate pass (goalpost-moving); tag a candidate-1 that never landed.
- Validation: git status --short after each run; artifact/workbench_runbook.md
  restored with git checkout after trace 8.
- Next Safe Action: student answers the learning-log, hours, impression, and
  certification prompts with their own words; I paste them verbatim, then commit,
  package the ZIP, and push.

## 2026-09-24
- Scope: final candidate re-run (traces 9-10), testing the one untried variable —
  the config default model (llama3.2) with no override.
- Completed: plan turn (agent_trace_9.txt: malformed `task` call — missing
  "description", SchemaError — then a 3-step essay); work turn (agent_trace_10.txt:
  a fabricated incident log — malformed read, invented `git add artwork/...` and
  `git commit -m "Initial Commit"`, a `write` with nonexistent --input/--output/
  --format flags, claimed success); state read from git disproved the account
  (no new commit, `git diff HEAD` empty, artifact unchanged). Recorded the new
  failure mode as readme Finding 6.
- Did not do: run qwen2.5:7b (the user directed llama3.2); tag a candidate that
  never landed; write the runbook content for the agent.
- Validation: `git log --oneline -3` (no new commit), `git diff HEAD -- artifact/`
  (empty), file Length/LastWriteTime (unchanged) — not the model's summary.
- Next Safe Action: commit traces 9/10 and the readme/SESSION/MEMORY updates, then
  decide with the user whether to try qwen2.5:7b as a legitimately different model
  or submit the documented-failure path.