<!-- The constitution.  Written once at project start, amended deliberately and rarely.
     Every agent session begins by (re)reading this document. Everything an agent is
     allowed or forbidden to do should trace back to a section here. -->

# Master Project Charter, Engineering Workflow, and Autonomous Development Plan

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
