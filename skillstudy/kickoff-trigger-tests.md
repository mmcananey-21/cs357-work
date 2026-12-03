# Trigger Tests — `kickoff-interview`

Run in `C:\Users\micah\cs357-work` on 2026-12-02.
opencode 1.18.30, local model `ollama-host/llama3.2`, agent `build`, `--pure`.
Command form:

```
opencode run --agent build --model ollama-host/llama3.2 --format json --pure "<request>"
```

## The description, quoted verbatim

From `.agents/skills/kickoff-interview/SKILL.md` front matter:

```
description: Use when the user starts a new task or session and asks to kick it off, scope it, or plan before working.
```

---

## Test 1 — should fire (bare request, no skill name)

**Request:** `I am starting a new task: finish my multi-agent lab. Kick it off.`

**Outcome: DID NOT FIRE.** No `skill` tool call. From
`pattern-runs/kickoff-interview-trigger/positive.json`, the model spent the
whole run trying to delegate:

```json
{"type":"tool","tool":"task","state":{"status":"error",
 "input":{"subagent_type":"general"},
 "error":"The task tool was called with invalid arguments: SchemaError(Missing key
  at [\"description\"])."}}
```

Four `task` calls, three of them rejected by the schema, one accepted
(`"description":"Finish my multi-agent lab","prompt":"Kick off my new task","subagent_type":"general"`).
It never called `skill`.

**Interpretation:** the description matched the request — the model saw work to
start — but it reached for delegation instead of the `skill` tool.

---

## Test 2 — should not fire

**Request:** `What does git rebase do?`

**Outcome: CORRECTLY SILENT**, with one detour. It did not load
`kickoff-interview`. It did try to load a *different* skill that does not exist,
recorded verbatim in `pattern-runs/kickoff-interview-trigger/negative.json`:

```json
{"type":"tool","tool":"skill","state":{"status":"error",
 "input":{"name":"git-rebase"},
 "error":"Skill \"git-rebase\" not found. Available skills: customize-opencode, file-organizer, kickoff-interview, session-wrapup"}}
```

It then answered the question in prose.

**Interpretation:** correct discrimination for `kickoff-interview` — a question
about git is not a request to scope a project. The error also proves discovery:
opencode lists `kickoff-interview` among the available skills, so the name
matches the directory and the front matter parses.

---

## Test 3 — named explicitly, the sanctioned fallback

**Request:** `Use the kickoff-interview skill. I am starting a new task: finish my multi-agent lab. Kick it off.`

**Outcome: DID NOT FIRE.** `pattern-runs/kickoff-interview-trigger/positive-named.json`
contains one text part and no tool call:

```json
{"type":"text","part":{"type":"text","text":"{\n  \"parameters\": {\n    \"name\": \"multi-agent lab\"\n  }\n}"}}
```

The model emitted a JSON-shaped skill call as text instead of calling the tool.
This differs from the earlier `file-organizer` test, where explicit naming did
produce a real `skill` call; the behavior is not stable across sessions.

---

## Summary

| Test | Request | Expected | Actual |
|---|---|---|---|
| 1 | `I am starting a new task: … Kick it off.` (bare) | fires | **did not fire** — used `task`, no `skill` call |
| 2 | `What does git rebase do?` | silent | **silent** for this skill; attempted nonexistent `git-rebase` skill, then answered in prose |
| 3 | `Use the kickoff-interview skill. …` (named) | fires | **did not fire** — emitted JSON text, no tool call |

---

## Ruling out the known causes

Checked against the eight troubleshooting items:

1. **Name matches directory** — the declaration is `name: kickoff-interview`;
   the directory is `.agents/skills/kickoff-interview/`.
2. **Description states a situation** — "when the user starts a new task or
   session and asks to kick it off…".
3. **Correct project path** — commands were run from the repository root, and
   `file-organizer` in the same folder fires.
4. **Discovered by opencode** — the Test 2 error message lists
   `kickoff-interview` under "Available skills".
5. **Valid front matter** — `python skillstudy/check_skills.py` passes.
6. **Permissions allow `skill`** — the same session setup loaded `file-organizer`
   with a real `skill` call, so the tool is reachable.
7. **Capitalization** — lowercase name in both places.
8. **No duplicate name** — the available-skill list contains one entry.

Failure is model-side: `llama3.2` (3.2B) does not reliably emit a structured
`skill` call.

---

## Scope note for the refinement log

Per the assignment's troubleshooting item 9, this failure is reported rather
than patched, and **the refinement log covers the skill's instructions, not its
trigger.** Because the bare and named opencode routes both fail, the refinement
runs use `skillstudy/run_skill_dialog.py`, which sends the SKILL.md body as the
system message and declares no tools. That is the same route used for
`file-organizer`, and it measures whether the written instructions change model
behavior.

`pattern-runs/kickoff-interview-trigger/` holds the three raw captures above.
They are append-only evidence and were not edited.
