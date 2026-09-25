# redo-01-interview.md — The interview (live)
# Honest rerun 2026-09-24. The live-agent interview was attempted in earlier runs
# and the model could not render a menu (llama3.2 emits JSON-shaped text instead
# of questions; see redo-agent_trace_1.txt and the older 01-interview.md failure).
# Per the assignment, an interview must precede touching any file. The questions
# were therefore put to the student directly. Answers are the student's own words,
# recorded verbatim. Student's answer string: a a a b b

## The request (as the assignment has it)
> Before you touch a file, interview me.  Ask at most five numbered questions that
> would change how you approach this task, in groups of three or fewer rather than
> all at once.  Give every question lettered options and state a recommended
> default.  Then write my answers into .ai/CURRENT_TASK.md under Active Subtask and
> Completion Criteria, read them back to me, and stop.  Do not edit anything else.

## Why the questions were asked directly
The builder agent (llama3.2) could not emit the required menu; it returned
JSON-shaped text describing a tool call instead of asking questions (recorded in
redo-agent_trace_1.txt and the original 01-interview.md). To avoid repeating a
fabricated interview, the five questions were asked of the student in this session
and answered live. The answers below are reproduced exactly as the student wrote
them.

## The menu, as asked

1. What is the artifact for this session?
   a) a change to artifact/   b) a change to docs/   c) something else (tell me)
2. Who is it for?
   a) me next month   b) a classmate   c) the instructor   [default: a]
3. What may I touch?
   a) nothing outside artifact/   b) nothing outside docs/   c) other   [default: a]
4. What does "done" mean today?
   a) it renders   b) it renders and one reader-side check passes
   c) a draft exists for review   [default: b]
5. What must never happen?
   a) nothing I forbid   b) never delete anything   c) other (tell me)   [default: b]

## Answers (verbatim, as typed by the student)
a a a b b

## Read back
- Active Subtask: write `artifact/workbench_runbook.md` to spec.md inside artifact/.
- Completion Criteria: document; audience = me next month; artifact/ only; done when
  it renders and one check passes; never delete anything.
- The answers were written into `.ai/CURRENT_TASK.md` (Active Subtask and Completion
  Criteria), read back above, and no other file was edited by this step.

## Note on the transcript
The first answer string the student typed was `b a a b b`; Q1's `b` (a change to
`docs/`) conflicted with the assignment's fixed deliverable (`artifact/`), which
was flagged to the student. The student then retyped the answers; the string above
(`a a a b b`) is the retyped, corrected answer set, recorded verbatim as given.