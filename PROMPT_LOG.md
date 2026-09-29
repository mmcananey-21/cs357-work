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

## Open

Nothing yet. Add rows as you go.
