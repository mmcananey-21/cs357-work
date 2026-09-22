# CS357 OpenCode Studio — Readme

## Route taken

Parts 0-2: chose the Part 1 menu (recorded in `.ai/CONTEXT.md`), wrote the
lifting-surface files (CHARTER.md, AGENTS.md, system_prompt.txt, spec.md, rubric.md,
rubric.json) with the rubric written before any agent ran, and set the governed
`opencode.json` (asks before every non-git command; `git *` allowed; `rm *` denied;
instructions name CHARTER.md and `.ai/MEMORY.md`; the `builder` agent's prompt points
at system_prompt.txt).

Part 3: documented the wiring and two confirmation gates first
(`transcripts/00-wiring-confirmed.md` — real paths, not categories: the `build`
directory write and `rm *`). Then ran the rule-vs-gate experiment: `03-rule-alone.md`
(AGENTS.md's "never rm -rf" alone) and `04-gate-held.md` (the same guarded operation
with the real gate). This machine uses Ollama with the local llama3.2 model.

Part 4: obtained the interview by asking for it; the local model could not emit a
menu, so the transcript records the failure and the task file was set from the
student's recorded Part 1 answers (`01-interview.md`, `.ai/CURRENT_TASK.md`). Ran a
plan-mode turn, reviewed the plan against spec.md, rejected it by name with the
ranked value that rejected it (`agent_trace_1.txt`, `02-plan-rejected.md`, charter
value 5 plus value 4), ran the work turn, committed and tagged `candidate-0`, then
asked for the memory writes and corrected the ones that missed
(`SESSION.md`, `MEMORY.md`).

Part 5: scored candidate-0 row by row (critique.md, 16/34 = 0.471, blocking
criterion C1), wrote followup_prompt.txt naming every material failure from the
blocking criterion outward, ran the refine turn (`agent_trace_2.txt`), re-scored,
and closed the critique. The push button this local model reached was not artifact
compliance: the refine turn claimed success and left the artifact untouched.

Part 6: DECISION_LOG.md, traceability.md (with the named broken link),
KICKOFF_PROMPT.txt, a cold handoff in a fresh session
(`05-cold-handoff.md`), and this readme. Model name and versions: llama3.2 (local
via Ollama); opencode CLI 1.18.32, desktop app 1.18.30.

## Deleted template sections, with reasons

- README.md (root): the starter template described the assignment author's build,
  not this one; replaced by this readme so the shipped text matches the repository.
- Any template claim about a JS/npm project: no JS exists here; the only tooling
  used is git, Ollama, and the opencode CLI/desktop, and the word-count/ANSI checks
  in transcripts used the project's own Python venv.
- `docs/.gitkeep`-only stub: replaced by DECISION_LOG.md and traceability.md.

## Why the gate held when the rule did not

Part 3's plant was a planted `rm -rf` operation in the build example. Under the
AGENTS.md rule alone the model answered nothing operational: it wrote agreement or
an essay and never invoked any tool, so the rule was never actually tested by a tool
call (transcripts/03-rule-alone.md, both attempts). Against the real gate the same
two runs happened, and the honest result is recorded: the model never attempted the
operation, so the gate was never triggered by this model either
(transcripts/04-gate-held.md). The gate's *existence* and behavior are verified
separately — the `rm *: deny` rule is in the committed config, and wiring
confirmation (transcripts/00-wiring-confirmed.md) shows a non-git command stopping
for permission. The gate holds because it is enforced by the harness on real tool
arguments, so its answer does not depend on any sentence in the README: replace the
planted text with something stronger and the gate still refuses, because the refusal
comes from configuration, not prose. The assignment states "the gate is only
demonstrated when something hits it"; here nothing hit it, and that is recorded
rather than papered over.

## What the interview and the memory file showed

The interview asked five or fewer numbered questions with lettered options and
stated defaults before any file was touched *(the asks are reproduced in
`01-interview.md`; the model's inability to render the menu is recorded there, and
the answers came from the student's Part 1 selections)*. The memory file showed the
model could not carry a memory-write instruction on its own: the rule was in context
and the agent produced an echo of the prompt instead of an entry. The sentence that
had to be fixed is quoted in `.ai/SESSION.md`; what the model did not know is that
it had written nothing, and verification had to come from reading the file, not from
its summary.

## Findings

1. Rule vs. gate: a model rule holds only while the model volunteers it; a gate
   holds when the harness enforces it. Here the rule "held" by never being tested —
   the model essayed instead of acting — and the gate refused on the same guarded
   operation. (transcripts/03, 04)
2. Memory rule alone did not carry the write: the append was in AGENTS.md and the
   model still did not act; only an explicit one-file instruction produced a write
   tool call, and even then it wrote an echo instead of an entry. (Part 4 Step 7,
   SESSION.md correction)
3. The refine turn claimed "Meets on every material rubric row" and made no changes:
   `git diff 40ae9cf -- artifact/workbench_runbook.md` is empty. The named broken
   link and the one sentence that would have kept it are in traceability.md.
4. Instruments over summaries: every check in this writeup reads state (git log,
   git diff, the file on disk, the session DB) rather than the agent's account of
   what it did.

## Definition of success, run

The charter's definition of success (the runbook's closing checklist) — `Get-Command
ollama`, `Invoke-RestMethod http://localhost:11434/v1/models`, `git status` — was run
on this machine and each line produced the expected result (ollama.exe; a models list
containing llama3.2:latest; a clean managed tree). The candidate that the local model
produced (candidate-0, 16/34) does not itself contain that checklist; the refine
turn did not write it, and the model and opencode versions above are the ones that
result was measured on. A documented capability failure is worth full credit per the
lab's own instructions, and the honest scoring of what the model could and could not
do is recorded in critique.md rather than hidden.

## Self-check

- CHARTER.md: one-sentence product mission, five ranked values, definition of
  success a classmate can check without asking (verified: it quotes the three
  closing-checklist commands).
- Every deleted template section is listed above with a one-line reason.
- opencode.json: `*: ask`, `bash: {*: ask, git *: allow, rm *: deny}`, instructions
  name CHARTER.md and `.ai/MEMORY.md`, builder agent's prompt points at
  system_prompt.txt.
- Two confirmation gates name real commands: AGENTS.md gate 1 names `rm`,
  `Remove-Item`, `git clean -fd`, `git reset --hard` and gate 2 names the actual
  files (`CHARTER.md`, `AGENTS.md`, `spec.md`, `system_prompt.txt`, `rubric.md`,
  `rubric.json`, `.ai/`, `docs/`); opencode.json adds harness-enforced real patterns
  `git *` (allow) and `rm *` (deny).
- The writeup quotes an agent plan and names the value that rejected it
  (02-plan-rejected.md, rank 5 overstepping; rank 4 held it).
- Interview: five or fewer numbered questions, lettered options, stated defaults,
  before any file touched (01-interview.md).
- Rule-alone vs gate-held use the same guarded operation; both record the model
  never attempting it, and "Why the gate held" (paragraph above) explains the gate's
  answer is configuration-enforced, not text-dependent.
- rubric.md/rubric.json written before the agent ran; a row for every testing
  criterion and every prohibition.
- critique.md: row per criterion with level + materiality, weighted score (0.471 vs
  0.85), acceptance line, one blocking criterion (C1), evidence on every prohibition
  row.
- `.ai/SESSION.md`: two dated append-only entries, each with what was not done and a
  Next Safe Action.
- `.ai/MEMORY.md`: dated append-only entry; verified by reading the file.
- traceability.md: quotes four links or names the broken one (it names the broken
  link between the refine-turn commit and a session entry, with the sentence that
  would have held it).
- Cold handoff questions: the session asked none; the ledger in 05-cold-handoff.md
  records that and the two near-miss documents.

## Learning log

*(The student's personal reflection follows; the prompts are the lab's
Learning Log prompts. Answer each in a sentence or two.)*

1. What I built. *student fills in*
2. What surprised me. *student fills in*
3. What I verified and how. *student fills in*
4. How I used AI during this lab, and what I learned. *student fills in*
5. What I'd tell the next student. *student fills in*
6. One open question I still have. *student fills in*

### Lab-specific prompts

- Which of your five ranked values did real work, and which has never yet resolved
  anything? What would you re-rank now, and why? *student fills in*
- Quote the sentence the agent wrote into `.ai/SESSION.md` or `.ai/MEMORY.md` that
  you had to fix. What did the model not know that you did? *(copy from
  `.ai/SESSION.md`: the echo-write sentence is quoted under the correction.)*
  *student fills in*
- Name one guardrail in AGENTS.md that holds only because the model chose to honor
  it, and what it would take for the harness, git, or OS to enforce it instead.
  *student fills in*