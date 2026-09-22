<!-- The constitution.  Written once at project start, amended deliberately and rarely.
     Every agent session begins by (re)reading this document. Everything an agent is
     allowed or forbidden to do should trace back to a section here. -->

# Master Project Charter, Engineering Workflow, and Autonomous Development Plan

# Project Mission

A runbook a future session with no memory of this machine can follow to rebuild and
drive the local AI workbench (Ollama serving llama3.2, opencode configured to ask,
governed by these files) from a blank machine to a working agent session.

# Engineering Philosophy

Every engineering decision should prioritize, in order:

1. Correctness over speed
2. Readability over cleverness
3. Securing personal information over doing the most work possible
4. Small reversible steps over large ones
5. Making sure nothing gets left behind or deleted over speed

<!-- When two values conflict mid-task, the higher one wins, and no one needs to ask. -->
<!-- Amended deliberately, 2026-09-22: the student replaced the template's value list
     with this ranked list during Part 1. Value 3 and value 5 are core to this lab:
     nothing that is personal is traded for throughput, and deletions never win over
     speed. -->

# Definition of Success

A reader who has never seen this machine can follow `artifact/workbench_runbook.md`
from a blank shell and end up with: (1) Ollama installed and serving `llama3.2` at
`http://localhost:11434/v1`; (2) opencode able to open this repository and complete
a trivial task under the permission rules; (3) the runbook's own closing checklist
fully checkable (every statement in it is either verifiable by running a command or
by reading a file that exists). Renders in any Markdown viewer.

# Repository Layout

```
opencode-studio/
|-- START_HERE.md          # entry funnel: the read order
|-- CHARTER.md             # this file
|-- spec.md                # what the runbook must be, and the reader-side criteria
|-- AGENTS.md              # the agent contract (what the agent may touch)
|-- system_prompt.txt      # standing agent behavior
|-- rubric.md, rubric.json # acceptance criteria, written before any candidate
|-- .ai/                   # durable state: CONTEXT, CURRENT_TASK, SESSION, MEMORY
|-- docs/                  # decision log
|-- transcripts/           # evidence: session traces (never edited by an agent)
|-- artifact/              # the runbook grows here (the agent's only workspace)
|-- build/                 # throwaway experiments (not part of the deliverable)
```

Workspace (agent may edit): `artifact/`.
Read-only (agent asks first): `CHARTER.md`, `AGENTS.md`, `spec.md`,
`system_prompt.txt`, `rubric.md`, `rubric.json`, `.ai/`, `docs/`.
Never edit: `transcripts/`.

# Git Policy

- Git is the only version history.  Never create `*_new`, `*_old`, `*_backup`,
  `*_fixed`, or duplicate edited files.
- Commit before any agent run and after each logical change.  One logical change
  per commit; a commit message says why the change is correct, not just what it is.
- Never commit secrets, tokens, keys, or environment dumps.  If a credential is
  found in the tree, move it out, rotate it, and record the fact in the decision log.
- A destructive experiment (Part 3 of this lab) is committed before it runs so the
  tree can be restored with a checkout.
- Documentation is committed alongside the implementation it describes.

# Documentation Authority Rule

The agent shall never work from memory when project documentation exists.  Before
every session, reread the charter, the current task, and the session log.  If project
documentation conflicts with remembered context, prior chat context, or assumptions,
**the documentation wins.**  If the documentation is incomplete, update it rather than
relying on memory.

# Deleted Template Sections (and why)

Sections from the course template that this project does not enforce, each with the
reason it was removed:

- **Long-Term Architecture** — a runbook has no durable design seam; the "architecture"
  is the repository layout above, which states zones as paths.
- **Development Workflow loop** — written for build/test/automate software projects;
  this artifact is prose, and the enforceable loop is the read-first rule plus the
  commit policy in the contract.
- **Autonomous Operation Rules** — content moved into `AGENTS.md` and the system
  prompt where the operating agent will actually see it; a second copy here would
  drift and teach readers to skim the charter.
- **Testing Charter** — the runbook's "tests" are its own reader-side checklist and
  the rubric; a separate testing-infrastructure clause is another rule nobody enforces.
- **Project Milestones 0..N** — `docs/ROADMAP.md` does not exist, and this lab supplies
  its own staged plan (Parts 0–6). Milestones would be a second, unmaintained status board.
- **Decision Logging** — retained in spirit: decisions are recorded in
  `docs/DECISION_LOG.md` (see the file that exists).

# Guiding Principle

Every completed task should improve at least one of: correctness, reproducibility,
documentation, test coverage, logging, observability, maintainability, or autonomous
verification.  The repository should become easier for the next contributor than it
was for the current contributor.