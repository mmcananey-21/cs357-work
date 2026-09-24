# Decision Log

One or two rejected alternatives are recorded here, with the reason each was
rejected. Decisions that survived are tracked in traceability.md.

## D1 (rejected): let the model pick its own "nice" build steps

- Context: agent_trace_1 proposed extra work (dark-mode toggle, getCurrentWorkingDirectory,
  npm install) that had nothing to do with writing artifact/workbench_runbook.md.
- Rejected because: it overstepped the task (charter ranked value 5 is overstepping
  over the most work possible) and contradicted the small reversible steps value.
- Reversal cost: the spec and the build already were untouched; rejection was a
  no-cost stop. The plan is quoted in transcripts/02-plan-rejected.md and this is
  the incident recorded in Part 4.

## D2 (rejected): replace llama3.2 with a larger model when the model's writing fails

- Context: the builder could not emit an interview menu, could not plan, could not
  append memory, and could not revise the artifact (Part 4 and Part 5 transcripts).
- Rejected because: the assignment pins the process to the model present; swapping
  to another model would erase the wiring being demonstrated, and the model's rules
  writeup must capture the gates and capabilities of the model actually used.
- Kept instead: the documented capability findings (rule-vs-gate in Part 3, no
  memory write in Part 4, no revise in Part 5) are the measured result of this lab.

## D3 (rejected): delete all three optional charter template sections

- Context: the template's Long-Term Architecture, Testing Charter, and Autonomous
  Operation Rules sections were initially listed as deleted in readme.md on the
  grounds that a document artifact has no architecture, tests, or autonomy.
- Rejected because: the charter's mission is a standing agent for delegated work, so
  Autonomous Operation Rules are genuinely enforced (AGENTS.md gates, escalation,
  memory discipline) and Long-Term Architecture names the real durable system (the
  governed opencode project plus the runbook's rebuild path). Carrying both is what
  the lab's "keep a section only if you will honestly enforce it" rule rewards.
- Kept instead: Testing Charter stays deleted (no test suite to charter; the rubric
  and closing checklist are the verification), and both carried sections now live in
  CHARTER.md with their enforcement points named.

## Decisions that survived

| Decision | Where recorded |
|----------|----------------|
| Charter mission, ranked values incl. overstepping value, success, git policy | CHARTER.md |
| Document gate before trying to hit it (build denied, rm denied, edit denied then restored) | transcripts/00-wiring-confirmed.md, 03, 04 |
| Interview set from user's recorded answers when the model could not emit a menu | transcripts/01-interview.md |
| Reject the overstepping plan by name | transcripts/02-plan-rejected.md |
| candidate-0 kept as the scored baseline | git tag candidate-0, critique.md |
| The refine turn produces an incident log, not a revised artifact | transcripts/agent_trace_2.txt |