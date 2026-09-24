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
A candidate-1 re-run (agent_trace_3 through 8.txt) retested the capability ceiling
under the assignment's own troubleshooting ("smaller, more specific instruction").
Un-dictated asks produced essays (traces 3-6). The one dictated exact-content ask
produced a real write tool call: refused by the permission block without --auto
(trace 7), and landing with --auto but carrying only the prompt's first line
(trace 8) — restored with git checkout. Precise ceiling: llama3.2 emits at most
fragmentary tool calls; content-bearing writes do not survive. spec.md's 900-1600
word contract stands; do not edit the spec or rubric to make a candidate pass.

## 2026-09-24
Final re-run (agent_trace_9, 10.txt) on the config default model (llama3.2, no
override) added a distinct failure: a fabricated incident log. Plan turn = malformed
`task` call (missing "description") then an essay. Work turn = malformed read, then
narrated `git add artwork/workbench_runbook.md` (invented "artwork" path), `git
commit -m "Initial Commit"`, and a `write` with nonexistent --input/--output/--format
flags, claiming success. All of it false: git log shows no commit, git diff HEAD on
the artifact is empty, the file is unchanged. Lesson preserved: check git state, not
the agent's summary.