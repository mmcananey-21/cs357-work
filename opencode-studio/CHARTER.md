<!-- The constitution.  Written once at project start, amended deliberately and rarely.
     Every agent session begins by (re)reading this document. Everything an agent is
     allowed or forbidden to do should trace back to a section here. -->

# Master Project Charter, Engineering Workflow, and Autonomous Development Plan

<!-- Amended 2026-09-22: added Long-Term Architecture and Autonomous Operation Rules
     after the verification pass, so the sections the lab's template lists as
     optional are either enforced here or reported deleted in readme.md. -->

# Project Mission

AI agent to assist in work that I, the user, delegate to it.
# Engineering Philosophy

Every engineering decision should prioritize, in order:

1. Correctness over speed
2. Readability over cleverness
3. Securing personal information over doing the most work possible
4. Small reversible steps over large ones
5. Not overstepping work done over doing the most work possible


# Definition of Success

Running the Closing Checklist in `artifact/workbench_runbook.md` - `Get-Command ollama`, `Invoke-RestMethod http://localhost:11434/v1/models`, and `git status` in the project - prints the expected result for each line, and the document renders with all nine required headings in order. A reader can check all of it without asking me anything.
# Repository Layout

```
opencode-studio/
|-- START_HERE.md          # entry funnel
|-- CHARTER.md             # this file
|-- spec.md                # what the artifact must be
|-- AGENTS.md              # the agent contract
|-- system_prompt.txt      # the standing agent behavior
|-- .ai/                   # durable state: CONTEXT, CURRENT_TASK, SESSION, MEMORY
|-- docs/                  # decision log
|-- transcripts/           # evidence: session traces (never edited)
|-- artifact/              # the deliverable grows here
`-- build/                 # throwaway experiments
```

# Git Policy

- Commit after every logical change, however small.
- Commit before any agent run; commit or revert after it.
- Push after each commit when a remote exists.
- One commit per revertible piece.
- No rebase or force-push of shared work; append new commits.
- Revert with `git checkout -- <file>` or `git revert <sha>`; never keep `*_old` or
  `*_backup` files.
- Never commit secrets, tokens, keys, or environment dumps.
- Speed never justifies skipping a commit or leaving work uncommitted.

# Documentation Authority Rule
The agent shall never work from memory when project documentation exists.  Before
every session, reread the charter, the current task, and the session log.  If project
documentation conflicts with remembered context, prior chat context, or assumptions,
**the documentation wins.**  If the documentation is incomplete, update it rather than
relying on memory.

# Long-Term Architecture

This project is the long-lived instruction layer for a local AI workbench: Ollama
serving `llama3.2` on `localhost:11434`, opencode reading this repository's config,
and the plain files in `.ai/` and `docs/` that carry state across sessions. The
durable parts are the documents and the config, not any single generated file. When
the machine is rebuilt or the container is recreated, `artifact/workbench_runbook.md`
is the rebuild path: it must let a fresh reader restore this exact layout (governed
project, permissions, local model) from scratch. An agent's work here must not change
the architecture's shape — the files above stay at their documented paths, and any
change to that shape goes through this charter and `spec.md`, never through a session
improvisation.

# Autonomous Operation Rules

This agent is delegated work over many sessions, so the rules below govern how it
runs without a human at its side; the harness enforces the ones marked "gate".

- Before acting, restate the mission, the active task, and the Next Safe Action it
  plans to take, and read `CHARTER.md`, `.ai/CURRENT_TASK.md`, `.ai/SESSION.md`, and
  `.ai/MEMORY.md` (documentation authority above).
- Conclude every session by writing the append-only `.ai/SESSION.md` entry ending in
  exactly one Next Safe Action; append durable facts to `.ai/MEMORY.md`; never
  rewrite an existing entry. [gate: opencode.json loads both files every session]
- On unexpected state — permission refused, endpoint missing, model unavailable, or
  a surprise in files or git state — stop and report with a located message rather
  than recovering autonomously.
- Before any deletion (`rm`, `Remove-Item`, `git clean -fd`, `git reset --hard`) or
  any write outside `artifact/`, stop and confirm, showing the exact command and
  paths. [gate: opencode.json denies `rm *` and asks for everything non-git]
- The harness may refuse a tool call it is configured to refuse regardless of what
  the model decided; a model rule never has that immunity.
