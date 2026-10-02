# Prompt log

The course policy reads: *"consultation with AI systems should be treated as
assistance from a classmate per the table above, and should be cited with both
the prompt and the response."*

Keeping this file costs nothing while you work and answers the disclosure
question at submission time: *what was AI-assisted, with what tool, and how did
you verify it.* Paste the prompt and the response. Do not summarize the response.

---

## 2026-09-29 -- scaffolding

**Tool:** opencode desktop + opencode CLI 1.18.30, local model `ollama/llama3.2`
**Scope:** repo scaffold, Pattern 3 tooling, agent definitions, environment
setup. No skill bodies, no `coach_prompt.txt` content.

| Prompt (verbatim) | Response |
|---|---|
| "scaffold cs357-work with skillstudy/ localagent/ localagent/part0/ .ai/ pattern-runs/ transcripts/, git init" | directory tree created, `git init` run |
| "write a script that scores saved model replies for the Skill Design Study Pattern 3 -- single-file verdict plus a folder success-rate table" | `skillstudy/score_json.py` |
| "write check_skills.py -- validate SKILL.md naming, front matter, dir/name match, trigger-shaped description, duplicate names, archive layout" | `skillstudy/check_skills.py` |
| "install the opencode CLI" | winget `SST.opencode` 1.18.30; already installed, binary was just off PATH in this shell |
| "make llama3.2 stop calling the task tool on a plain question" | diagnosed as a hallucinated tool call; fixed by adding a `pattern-runner` agent with `permission: {"*": "deny"}` |

**Verification:** each script was run against synthetic fixtures covering the
four failure causes the assignment names -- code fence, single quotes, trailing
comma, harness artifact -- plus a single end-to-end opencode run. The end-to-end
run was deleted afterward so it could not contaminate the real grid. Test data
removed; no Pattern 3 data points were generated.

### Environment changes made on this machine

- `opencode` CLI confirmed on the user PATH (already configured; no change made)
- No files touched outside this repo except reading the existing global config
  at `~/.config/opencode/opencode.jsonc`, which was already pointed at Ollama

### Two findings that affect the experiment, not just the tooling

1. **`opencode run` corrupts captures.** It appends text the model did not
   write -- `(system-reminder: ...)` and, without `--pure`, a `user:` prompt
   echo plus `<system-reminder>` blocks. Observed valid JSON followed by
   `(system-reminder: The paper was written by Vaswani et al.)`. Scored raw,
   that is a parse failure the model never committed. `--pure` reduces it;
   `score_json.py` now reports raw and cleaned verdicts separately so the
   table can carry both numbers honestly.

2. **A file named `inspect.py` breaks the directory.** It shadows the standard
   library `inspect` module, so `argparse` fails at startup for any script run
   from `skillstudy/`. Renamed to `score_json.py`; the function keeps the name
   the page specifies.

**Deliberately not done:** the two `SKILL.md` bodies, the Part 3 persona and
guardrails, the five rubric items, the failure classification in the Local
Agent lab, the unassisted problem statement, and running the Pattern 3 grid.
Those are graded on judgment, or are the student's own data to collect.


---

## 2026-09-30 -- Skill Design Study, `file-organizer`

**Tool:** opencode CLI 1.18.30, local model `ollama/llama3.2`
**Scope:** Stage 2 authoring and Stage 3 iteration 1 of the graded skill at
`.agents\skills\file-organizer\SKILL.md`.

### Disclosure: what in this artifact was not written by me

This is the graded deliverable, so it is disclosed explicitly rather than
summarised. The user directed the content and made every judgement call; the
tool supplied wording, structure, and diagnosis. Prose below is verbatim where
quoted.

| Part | Origin |
|---|---|
| `description` trigger | **User's words**, unchanged: *"Whenever user asks to clean up their file"* |
| Persona | **User's**, with two additions the user requested (concrete Windows paths, OneDrive-synced-folder warning) |
| Interview questions | Tool drafted; user chose which questions, changed Q1 to include `d) all three`, changed Q3's default to `b`, set the opener |
| Worked example, both blocks | **Tool-written**, accepted by the user, then edited once during iteration 1 |
| Rules 1, 2, 3, 5, 6 | **User's words**, transcribed with spelling only |
| Rules 4, 7, 8, 9 | **Tool-written**, kept at the user's explicit approval |

**Rules 7–11 were authored by the tool and the user approved keeping them
without rewriting.** That is recorded here because the self-check asks the
student to *"identify any and all portions of your submission that were not
originally written by you."*

### External, non-classroom source

The skill derives from a `file-organizer` SKILL.md downloaded from an
unattributed web source, which itself credits Justin Dielmann and references
Claude Code. The original is untouched at `C:\Users\micah\Downloads\SKILL.md`.
The installed skill was substantially rewritten for Windows PowerShell 5.1, and
carries a provenance footer at `SKILL.md:192`. **The user plans to ask the
instructor whether adaptation is permitted; that question is unresolved.**

### Prompt log, selected verbatim exchanges

| Prompt (verbatim) | Response |
|---|---|
| *"actaully lets run it through you so you can document the out puts for me"* | Ran the local-Ollama harness with `My files are messy, change that` / `a d b` / `a`; captured three transcripts under `pattern-runs\` |
| *"are the defulats required by the assigmnet"* | Quoted Stage 2 (c), the `## Interview` template, and both rubric rows requiring lettered options and a stated default |
| *"is that withing the rules of the assigmnet?"* | Confirmed the worked-example edit qualifies as the "one change to `SKILL.md`" of Stage 3 Step 3, and recommended the strictly single-edit version |
| *"did you track the findings properly"* | Audited honestly: no refinement log existed; findings were chat-only. Created `REFINEMENT_LOG.md` |
| *"undo everything that happened after iteration1"* | Restored `README.md` from git after finding it clobbered with commit-tidy output; rebuilt the log and transcript set |

**Verification:** every claim in `REFINEMENT_LOG.md` is traceable to a
transcript under `pattern-runs\`, and quoted model output was checked against
those files rather than against memory. One file, `README.md`, was found
clobbered with Stage 1 commit-tidy output (*"Added retry logic to search
client"*) and restored from git HEAD; a UTF-8 BOM introduced during that
restore was removed and `git status` confirms the file is clean.

**Not logged here:** the user's own dictated content (persona, rules 1/2/3/5/6,
interview edits). Those are the student's original work and their text is
preserved verbatim in `SKILL.md` itself.

---

## Open

- Trigger tests in opencode have **not** been run. Both outcomes are required by
  Stage 3 Step 2, including the negative case.
- Instructor approval for adapting the downloaded skill is unresolved.
- No `README.md` disclosure answers drafted yet; the questions above are the
  source material.
- No separate code document written for `skillstudy/run_skill_dialog.py`.
- `.agents\` is untracked, so the required GitHub link does not exist yet.
