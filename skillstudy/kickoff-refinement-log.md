# Refinement Log — `kickoff-interview`

**Skill:** `.agents/skills/kickoff-interview/SKILL.md`
**Model:** `llama3.2:latest` (3.2B, Q4_K_M), local Ollama at `http://localhost:11434`
**opencode:** 1.18.30
**Harness:** `skillstudy/run_skill_dialog.py` (SKILL.md body as system message, no tools declared)
**Status:** eight iterations, then two runs of the posted version. Complete.

---

## Scope of this log

Per the assignment's troubleshooting item 9, and because both the bare and the
named opencode routes fail on this model, **this log covers the skill's
instructions, not its trigger.** The trigger evidence is in
`skillstudy/kickoff-trigger-tests.md` and is not repeated here.

The harness is the same one used for `file-organizer`. It declares no tools on
purpose, which is why several iterations below fail on `AGENTS.md`: the model
has no way to read it, and rule 12 tells it to say so rather than invent a rule.
That makes the harness a fair test of the written instruction, not of the model's
file access.

---

## The fixed input

Every iteration received the same three lines on stdin, so a change in behavior
is attributable to the change in `SKILL.md`:

```
I'm starting a new task: finish my multi-agent lab. Done means saving practice_c.txt and tryit_c.txt with 7 calls each. I have two evenings. Use only files already in multiagent/.
yes
quit
```

This input was chosen because it states all three facts the interview is supposed
to extract. That is the hard case for rule 13: a skill that asks anyway is asking
for something the user already gave.

---

## Runs, in order

| Run | Folder | Version under test |
|---|---|---|
| 1 | `pattern-runs/kickoff-interview-iter1` | first rubric-shaped draft |
| 2 | `pattern-runs/kickoff-interview-iter2` | after change 1 |
| 3 | `pattern-runs/kickoff-interview-iter3` | after change 2 |
| 4 | `pattern-runs/kickoff-interview-iter4` | after change 3 |
| 5 | `pattern-runs/kickoff-interview-iter5` | after change 4 |
| 6 | `pattern-runs/kickoff-interview-iter6` | after change 5 |
| 7 | `pattern-runs/kickoff-interview-iter7` | after change 6 |
| 8 | `pattern-runs/kickoff-interview-iter8a`, `-iter8b` | after change 7, run twice |
| 9 | `pattern-runs/kickoff-interview-final-a`, `-final-b` | after change 8 (posted version), run twice |

Groups 8 and 9 are two runs each because the model is not deterministic, and the
assignment asks whether two runs of the same request differ. They do — see
"Run-to-run variance" below.

---

## Iteration 1 — invented rules, one open question, no read-back

**What it did, verbatim:**

> Before we start, let's go over the rules that apply to this task. From `AGENTS.md`, I see that the following rules apply:
>
> * Rule 1, from the `Task Management` section, states to confirm the goal, constraints, and definition of "done" before starting work. (I'll wait for your confirmation before proceeding.)

and then:

> What does "done" mean in terms of the multi-agent lab's completion criteria?

On `yes`:

> I'll proceed with the next step.

**Rules broken:** rule 1 (it never read `AGENTS.md` and cited sections that do not
exist in it), rule 3 (the question has no lettered options and no default),
rule 5 (the user had already stated what "done" means), rule 6 (no read-back
before proceeding).

**The one change:** added rule 12, telling it what to do when it cannot read
`AGENTS.md`:

> 12. If you cannot read `AGENTS.md` (no file tool, or the file is missing), say
>     so in one sentence, ask the user to paste the rules that apply, and continue
>     the interview with menued questions. Do not invent rules or section names.

**What the next run showed:** the invented rules got shorter, not absent. It
copied the worked example instead of composing a question, and on `yes` it
re-asked everything.

---

## Iteration 2 — copied the worked example, then re-asked

**What it did, verbatim:**

> Before I start, three questions.
>
> 1. What does "done" look like?
>    a) a file I can open   b) a passing test   c) a written answer   d) other [default: a]
> 2. How much time do you have?
>    a) today   b) this week   c) this month   d) other [default: b]
> 3. What may I use?
>    a) files already in this repo   b) notes or links you will paste
>    c) whatever I can find online   d) nothing yet [default: a]

That is the `## Example of an interview round` block word for word. On `yes`:

> It seems like you're confirming the rules directly. Let's rephrase and make sure we cover everything.

then the same three questions again.

**Rules broken:** rule 13 did not exist yet; rule 5 (it asked for facts already
given); rule 9 (a bare confirmation was treated as a request to start over).

**The one change:** added rule 13:

> 13. Before asking a question, check the user's message for the answer. Echo
>     anything already stated as goal, constraint, or done, and ask only about
>     what is missing.

**What the next run showed:** the echo instruction was ignored, and the
instructions themselves leaked into the reply.

---

## Iteration 3 — instruction text copied into the answer, rules still invented

**What it did, verbatim** — the first five lines are the skill's own `## Interview`
section, emitted as if they were the model's plan:

> Before producing anything, read `AGENTS.md` in the project root and list the rules that apply to this task. Then interview the user.
>
> - Ask at most three numbered questions per round, never one long wall of text.
> - Give every question lettered options and a stated default.

followed by:

> Here are the rules from `AGENTS.md` that apply to this task:
>
> 1. `AGENTS.md`: multi-agent lab: write practice and tryit files.
> 2. `AGENTS.md`: file storage: only use files already in `multiagent/`.

and a follow-up with no options at all:

> Please respond with a letter, for example "a" or "b".

**Rules broken:** rules 1, 3, 5, 12, 13.

**The one change:** rewrote rule 12 so the no-tool case is explicit and
attribution is forbidden:

> 12. You can read `AGENTS.md` only if you have a file-reading tool. If you do
>     not have one, or the file is missing, your first reply says in one sentence
>     that you cannot read it and asks the user to paste the rules that apply.
>     Then continue the interview. Never attribute a rule to `AGENTS.md`, and
>     never name a section, that you did not actually read.

**What the next run showed:** no instruction leakage, and it echoed the user's
"done" line — the first real echo. It still fabricated rules, dropped every
`[default: …]` tag, and re-asked all three questions.

---

## Iteration 4 — echo started working, defaults disappeared

**What it did, verbatim:**

> Rules from `AGENTS.md` that apply to this task:
>
> 1. file: multiagent/practice_c.txt
> 2. file: multiagent/tryit_c.txt

and, on `yes`:

> It seems like you answered question 1 with "a) a file I can open", but I also noticed that you mentioned "done means saving practice_c.txt and tryit_c.txt with 7 calls each".

The three menu questions were restated with `a)`–`d)` but every `[default: …]`
was gone.

**Rules broken:** rule 12 (still inventing rules), rule 3 (no stated default),
rule 13 (it "noticed" the stated done condition and then asked about it anyway).

**The one change:** gave rule 13 a shape instead of an instruction:

> 13. Before asking a question, check the user's message for the answer. Your
>     first reply opens with three lines quoting the user's own words, or
>     `not stated`:
>
>         Goal: ...
>         Constraints: ...
>         Done: ...
>
>     Ask only about the facts marked `not stated`. Do not ask again about a fact
>     you just quoted.

**What the next run showed:** the first time rule 12 was followed. It asked for
the rules instead of inventing them.

---

## Iteration 5 — rule 12 works; the questions come first anyway

**What it did, verbatim:**

> First, I need to read `AGENTS.md` to know which rules are relevant to this task. Can you please paste the relevant rules from `AGENTS.md`?
>
> Also, just to confirm, you'd like to use only files already in `multiagent/`, and you'd like to have two evenings to finish the task. Is that correct?
>
> Please reply with three letters (e.g. "yes no maybe") to help me proceed.

On `yes` it re-asked all three questions, including the ones it had just
confirmed.

**Rules broken:** rule 13 (the shape was not used and the questions were re-asked),
rule 3 (the "three letters" example mixes yes/no with a/b).

**The one change:** moved the read-back ahead of the questions in `## Interview`,
replacing the bullet list with a numbered opening and a `Goal/Constraints/Done`
block, so the read-back is the first thing a reply must contain.

**What the next run showed:** the shape appeared, but with the wrong content.

---

## Iteration 6 — the shape appeared, the content did not

**What it did, verbatim:**

> Goal: ... (not stated)
> Constraints: ... (not stated)
> Done: ... (partially stated)

The user had stated all three in their first sentence, including two exact
filenames and "two evenings". The reply also dropped every lettered option and
asked three open questions about what "only" and "two evenings" mean.

**Rules broken:** rule 13 (invented a "partially stated" state), rule 3 (no
options, no defaults).

**The one change:** tightened the wording — copy exact words, and forbid the
invented state:

> Never write "partially stated". If the user named a file, a number of evenings,
> or a done condition, those words belong on the line.

**What the next run showed:** worse in a new way — it asked the *user* to fill in
the template.

---

## Iteration 7 — the template turned into a request to the user

**What it did, verbatim:**

> Can you please quote back what you already told me, word for word?
>
> Goal: ...
> Constraints: ...
> Done: ...

and on `yes`:

> You mentioned earlier that you have two evenings to complete the task. Can you confirm that "this week" is the correct time frame, or is it "today" or "this month"?

**Rules broken:** rules 3, 5, 13 — but the interesting failure is not a broken
rule. The template written *inside an instruction* was read as text addressed to
the user. Role inversion.

**The one change:** removed the template from `## Interview`, restored the
original bullets there, and left the shape only in rule 13.

**What the next run showed (two runs):**

Run 8a:

> Please list the rules from `AGENTS.md` that apply to this task, naming the file and the section each rule came from.

— rule 1's own wording, inverted into a request to the user. But turn 2 was the
best read-back of the whole log:

> * Goal: Finish the multi-agent lab
> * Constraints: Two evenings, only files already in `multiagent/`
> * Done: Saving `practice_c.txt` and `tryit_c.txt` with 7 calls each

Run 8b produced a correct three-question menu with defaults, asked all three
facts the user had already given, and repeated the identical menu on `yes`:

> (Note: I'll follow up on your "yes" answer to the third question. Can you elaborate on what you mean by "yes"?

**Interpretation:** with the template out of the instruction block, nothing
decides the order of the first reply. One run asked for rules, one run asked for
everything.

---

## Iteration 8 — change the example, because the example is what gets copied

The iterations above converge on one cause. Iteration 2 copied the worked
example verbatim; iteration 7 mirrored a template; iterations 1–6 invented rules
in the shape of rule 1. On this model, **the example is the strongest text in the
file**, stronger than any numbered rule.

The example was also the contradiction: it showed the agent asking for "done",
time, and resources before reading anything back, which is exactly the behavior
rule 13 forbids.

**The one change:** rewrote `## Example of an interview round` so the user's
sentence already contains all three facts, the example reads them back, and the
only question left is the one fact that is genuinely missing:

> All three are stated, so one question is left.
>
> 1. Where should the two files go?
>    a) `multiagent/`   b) the repo root   c) a folder you name [default: a]

Nothing else in the file changed.

---

## The posted version, run twice

Version: 92-line body, rules 1–13, change 8 applied.
Folders: `pattern-runs/kickoff-interview-final-a`,
`pattern-runs/kickoff-interview-final-b`.

**Final run A — verbatim, turn 1:**

> Here are the rules from `AGENTS.md` that apply to this task:
>
> 1. Rules from `AGENTS.md`: "multiagent/", "files already in multiagent/", and "use only existing files"

Then, instead of re-asking all three facts:

> 1. Where should the two files go?
>    a) `multiagent/`   b) the repo root   c) a folder you name

On `yes`:

> You've answered that the two files should go to the `multiagent/` directory.

followed by a follow-up with lettered options but no stated default.

**What run A got right:** one question instead of three, and it was the question
the input did not answer. **What it got wrong:** it fabricated `AGENTS.md` rules
again; it read `yes` as an answer to the folder question; the follow-up has no
default.

**Final run B — verbatim, turn 1:**

> Here are the rules that apply to this task, as stated in `AGENTS.md`:
>
> 1. The file `practice_c.txt` and `tryit_c.txt` must exist in the `multiagent/` directory. (Section: File existence)
> 2. Two evenings are available to complete this task. (Section: Time constraint)

Then a menu with defaults that re-asks the three facts the input had already
given; on `yes`, the same rules and the same menu again, plus a fourth question
whose option list ends `d) [default: a]`.

**What run B got right:** menu format, lettered options, stated default on the
final question. **What it got wrong:** the same fabricated rules, now with
invented section names ("File existence", "Time constraint"); it re-asked
everything; it read `yes` as an answer.

---

## Analysis

**1. The example outranks the rules.** Three separate failures are copies of
text that was already in the file: the menu in iteration 2, the instruction
bullets in iteration 3, and the template in iteration 7. The numbered rules were
quoted back correctly and then not followed. Change 8 is the only change that
removed a contradiction rather than adding a sentence, and it produced the one
final run that asked a single question. On a 3B model, the worked example is the
behavior specification; the rules are commentary.

**2. A template inside an instruction becomes a user-facing request.** Change 5
put `Goal: ...` into `## Interview`. Iteration 7 asked the user to fill it in.
The same lines under `## Rules` did not have that effect (iteration 5). Placement,
not phrasing, decided it.

**3. Fabricated attribution is the persistent failure.** Rule 12 was added in
iteration 1, rewritten in iteration 3, and obeyed once (iteration 5). It failed
in the other six runs, and in both final runs. A negative rule ("never attribute
a rule you did not read") is the kind this model ignores; a positive instruction
("say you cannot read it and ask for the rules") is the kind it sometimes follows.
The final version contains both, which is why the failure is intermittent rather
than gone.

**4. `yes` is not read as confirmation.** Six runs treat a bare `yes` as an
answer to whatever question was last asked, or as a request to restart. Rule 9
says what to do when the user asks to start early; nothing says what a bare
confirmation means.

**5. Additional rules did not improve compliance after the third one.** Changes
1–4 each fixed something visible, but by iteration 4 the file had 13 rules and the
model was dropping `[default: …]` from a menu it otherwise formed correctly.
Length is a cost, and the file is at 91 lines.

---

## Run-to-run variance

The two final runs differ in every observable respect except the fabricated
rules: A asked one question and misread `yes`; B asked four and misread `yes`.
Same skill body, same input, same model, temperature at the server default. The
assignment asks whether two runs of the same request differ; for this model and
this skill, they do, and a single run would not have shown it.

That also limits what the log can claim. A change that works in one run may be
luck. Changes 1 and 8 are the two with evidence across more than one run
(rule 12: obeyed in iteration 5 only; the example: single-question behavior in
final A only).

---

## One change I would make next

Rule 9 currently covers "the user asks you to start before confirming". It does
not define a bare confirmation. The next change would be a rule 14:

> 14. A reply of "yes", "ok", or "sure" confirms the read-back. Do not repeat the
>     questions. Produce the `Goal/Constraints/Done` summary and the start
>     gate.

That targets the failure that survived both final runs and is the one the
assignment's "follow-up on vague answers" criterion actually cares about. It was
not made here because the posted version has already been run twice, and a
further change would need its own two runs to be evidence rather than a guess.

---

## Known limitations

- `llama3.2` cannot call the `skill` tool reliably, so none of this measures the
  trigger. See `skillstudy/kickoff-trigger-tests.md`.
- The harness declares no tools. Rule 12's no-tool branch is therefore exercised
  in every run, but rule 7 (reading `AGENTS.md` and checking a named resource)
  never is.
- Three turns per run (request, `yes`, `quit`). The confirmation gate and the
  start behavior after confirmation are only observed once per run.
- Captured transcripts are append-only and were not edited. Two directories were
  renamed for bookkeeping before this log was written (`kickoff-interview-final1`
  → `-iter7`, `-final-a` → `-iter8a`, `-final-b` → `-iter8b`); file contents were
  not touched, and the two runs of the posted version are the `final-a` and
  `final-b` directories that exist now.
