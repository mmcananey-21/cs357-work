# Traceability

The required links run: commit <-> session entry <-> task <-> charter goal.

## Working links

1. `40ae9cf` (commit "Candidate 0: agent's first implementation") --corresponds to-->
   `.ai/SESSION.md` 2026-09-22 entry "wrote artifact/workbench_runbook.md, tagged
   candidate-0" --records task--> `.ai/CURRENT_TASK.md` Active Subtask "write
   `artifact/workbench_runbook.md` to satisfy every criterion in `spec.md` (all nine
   headings, in order...)" --links to charter goal--> "Write artifact/workbench_runbook.md
   to spec, and verify it with the closing checklist" (CHARTER.md, Definition of
   Success).

2. `1f09a9e` (commit "Part 5: re-score after refine turn") --corresponds to-->
   `.ai/SESSION.md` 2026-09-22 entry "scored candidate-0 (critique.md...), ran the
   refine turn (agent_trace_2.txt)" --records task--> `.ai/CURRENT_TASK.md`
   Completion Criteria items 2 and 4 (audience me next month; done when it renders
   and one reader-side check passes) --links to charter goal--> "A reader can check
   all of it without asking me anything."

3. `6e78e5d` (commit "Part 5: score candidate-0") --corresponds to--> the same
   2026-09-22 `.ai/SESSION.md` entry --records task--> `.ai/CURRENT_TASK.md`
   Completion Criteria item 4 --links to charter goal--> the charter's "check a
   classmate could run" definition of success.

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