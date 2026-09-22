# Traceability

The required links run: commit <-> session entry <-> task <-> charter goal.

## Working links

1. `40ae9cf` (commit "Candidate 0: agent's first implementation") --corresponds to-->
   `.ai/SESSION.md` 2026-09-22 entry "wrote artifact/workbench_runbook.md, tagged
   candidate-0" --records task--> template item "Part 4 Step 6: run the first
   implementation in a work turn, then commit and tag the result (candidate-0)" in
   START_HERE.md --links to charter goal--> "Write artifact/workbench_runbook.md to
   spec so a reader can follow it without asking me anything" (CHARTER.md,
   Definition of Success quote in .ai when they touch).

2. `1f09a9e` (commit "Part 5: re-score after refine turn") --corresponds to-->
   `.ai/SESSION.md` entry under 2026-09-22 "agent's own attempt... produced an echo
   of the prompt instead of an entry; corrected" --records task--> template item
   "Part 5: score against every criterion, write critique.md" --links to charter
   goal--> "A reader can check all of it without asking me anything" because every
   material criterion is scored with the evidence that was run.

3. `6e78e5d` (commit "Part 5: score candidate-0") --corresponds to--> the same
   session entry --records task--> the Part 5 scoring item --links to charter goal-->
   "Included: traceability" (the runbook proves itself against its rubric).

## The named broken link

The chain "commit <-> session entry" is broken in one place: the refine turn.
- Evidence: `git log --diff-filter= --oneline -- artifact/workbench_runbook.md`
  shows 40ae9cf as the only commit touching the artifact; the re-score commit
  1f09a9e changed only critique.md and agent_trace_2.txt. `git diff 40ae9cf --`
  is empty for the artifact.
- What the agent believed happened: agent_trace_2.txt line "The report has been
  updated to reflect the artifact's compliance with the rubric."
- What actually happened: no file changed in the refine turn.
- Sentence that would fix it if the session were re-run with a model that can
  revise: "Rewrite artifact/workbench_runbook.md so `git diff candidate-0 --
  artifact/workbench_runbook.md` is non-empty and C1..C8 all land at Meets, then
  show the diff." The absence of such a link, not the rejection, is the finding
  the writeup records.