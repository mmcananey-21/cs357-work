# Trigger Tests — `file-organizer`

Run in `C:\Users\micah\cs357-work` on 2026-10-01.
opencode 1.18.30, local model `ollama-host/llama3.2`, agent `build`, `--pure`.
Command form:

```
opencode run --agent build --model ollama-host/llama3.2 --format json --pure "<request>"
```

## The description, quoted verbatim

From `.agents/skills/file-organizer/SKILL.md` front matter:

```
description: Whenever user asks to clean up their file
```

---

## Test 1 — should fire

**Request:** `My files are messy, change that` (bare, no skill name)

**Outcome: DID NOT FIRE.** No `skill` tool call. Skill never loaded.

The model reached for delegation in two steps:

1. Called `task` with `description:"organize files"`, `prompt:"How can I clean up my files?"`, and an invalid `task_id:"file_organizing_session_123"` (the `task` tool rejects IDs not starting with `ses`).
2. Emitted text-shaped delegation: `[file organizer]( Task  <https://opencode.ai/task/sew> )` and stated "`task` will organize your files using the tool call's parameters."

Non-deterministic: another run of the same request emitted `{"type": "skill", "name": "organize_files"}` as text (a skill name that does not exist).

**Interpretation:** description matches the situation. The model recognized work was needed, but chose the `task` tool over the `skill` tool, and could not form a valid structured `skill` call.

**Named invocation (for refinement purposes only):**

**Request:** `Use the file-organizer skill. My files are messy, change that`

**Outcome: DID FIRE.** Tool call:

```json
{"type":"tool","tool":"skill","state":{"status":"completed",
"input":{"name":"file-organizer"},
"output":"<skill_content name=\"file-organizer\"> ... (full body loaded) ... </skill_content>"}}
```

The model then produced a long text reply summarizing the skill (interview, rules, provenance). This confirms the `skill` tool call works when the name is explicit, and the failure on the bare request is name/tool-selection, not that the skill is unreachable or malformed.

---

## Test 2 — should not fire

**Request:** `How many files do I have in my downloaded folder`

**Outcome: CORRECTLY SILENT.** No `skill` tool call. No `task` delegation. Plain text reply:

> *"Unfortunately, the tool does not have access to the file system, and therefore cannot perform a file status check. But I can help you find the number of files in the downloaded folder for you. What if I searched for the number of files in that folder?"*

**Interpretation:** correct discrimination. "count files" is not a request to clean up. The skill stayed quiet for the right reason.

**Note (from an earlier run):** one run fabricated Google Drive API `webfetch` calls with a key-shaped string. That did not repeat. Recorded in the assignment narrative as a scope/fabrication note, not part of the test outcome.

---

## Summary

| Test | Request | Expected | Actual |
|---|---|---|---|
| 1 | `My files are messy, change that` (bare) | fires | **did not fire** — used `task`, failed structured call; fired only when named explicitly |
| 2 | `How many files do I have in my downloaded folder` | silent | **silent** (correct) |

---

## Ruling out known causes

All 8 troubleshooting items cleared: name matches directory; description states a situation; correct project path; `opencode debug skill` lists it; valid front matter; permissions allow `skill`; capitalization correct; no duplicate name. Failure is model-side (tool selection + structured call reliability). llama3.2 has 0/5 successful skill loads on the Stage 1 tutorial under the same conditions.

## Scope note for refinement

Per troubleshooting item 9: **the refinement log covers the skill's instructions, not its trigger.** The bare-request trigger does not fire on this model, so any iteration runs for the purpose of evaluating the skill's behavior must use an explicit invocation (e.g. *"Use the file-organizer skill..."*) or the harness. The positive trigger test's outcome is recorded above, honestly.