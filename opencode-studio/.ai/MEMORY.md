# Project Memory

Append-only. Newest entries at the bottom. Each entry is dated and names what
a session that has never seen this project would need to know.

## 2026-09-22
The deliverable is `artifact/workbench_runbook.md` per `spec.md` (nine headings, in
order; 900-1600 prose words; audience = the user in one month; reader criteria 1-5).
`candidate-0` (git tag) holds the first write: a generic outline without the spec
headings. The builder agent under llama3.2 announced planning but could not call
plan-interview or memory-append instructions; it only fabricated JSON text. It owns
one real write (the artifact's first outline) and one echo-write (.ai/SESSION.md that
had to be corrected). The opencode gates that work: `rm *` denied (Part 3); permission
asks before every non-git command.

## 2026-09-24
A candidate-1 re-run (agent_trace_3/4/5.txt) retested the capability ceiling under
the assignment's own troubleshooting ("smaller, more specific instruction"). Three
plan attempts and two work turns all failed the same way: the model essayed about
the task instead of calling a tool, so artifact/workbench_runbook.md is still the
candidate-0 outline. The finding is unchanged: under llama3.2 this harness gets
essays, not implementations. Keep spec.md's 900-1600 word contract; do not edit the
spec or rubric to make a candidate pass.