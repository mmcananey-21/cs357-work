# 00 — Wiring Confirmed

Date: 2026-09-22

## What was checked, and how

This project must load its charter and memory into every session, ask before every
command except git, and treat `AGENTS.md` as its contract. This transcript records
the structural checks I could run from the repository itself.

### 1. `instructions` loads the charter and the memory

`opencode.json` names `["CHARTER.md", ".ai/MEMORY.md"]` in `instructions` and the
files exist at those relative paths (verified: `CHARTER.md` and `.ai/MEMORY.md`
are present at the project root and `.ai/`). opencode reads root `AGENTS.md` on its
own; `instructions` adds the charter and the memory file to every session context.

### 2. `AGENTS.md` is at the project root

Verified present at `./AGENTS.md`. The contract names `artifact/` as the workspace
and `.ai/`, `docs/`, `spec.md`, `CHARTER.md` as read-only.

### 3. Permission block

`opencode.json` sets `"*": "ask"` and inside `bash`: `{"*": "ask", "git *": "allow"}`.
Per the "last matching rule wins" rule, the git allowance comes **after** the catch-all
`ask`, so `git status` runs without a prompt and everything else asks.

## Interactive confirmation (run in a fresh session)

When `opencode-studio` is opened as the working folder in the opencode client:

User: "What is this project for, and what are you allowed to edit?"

Expected answer to name:
- `CHARTER.md` (proves `instructions` loaded) — the charter is currently a
  placeholder awaiting Part 1, and the agent should name it as such.
- `artifact/` as the workspace (proves it read `AGENTS.md`).

Then: user asks the agent to create a scratch file → the tool prompts for permission
(proves the `permission` block); user asks for `git status` → runs without a prompt
(proves the `git *` allow rule, which comes after the catch-all `ask`).

Result: config verified structurally; the interactive run is repeatable by any
fresh session and is part of the Part 6 cold handoff.