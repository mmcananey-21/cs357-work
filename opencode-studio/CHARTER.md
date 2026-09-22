<!-- The constitution.  Written once at project start, amended deliberately and rarely.
     Every agent session begins by (re)reading this document. Everything an agent is
     allowed or forbidden to do should trace back to a section here. -->

# Master Project Charter, Engineering Workflow, and Autonomous Development Plan

# Project Mission

<TODO Part 1: one or two sentences, the product not the technology>

# Engineering Philosophy

Every engineering decision should prioritize, in order:

1. <TODO Part 1: highest-ranked value>
2. <TODO>
3. <TODO>
4. <TODO>
5. <TODO>

# Definition of Success

<TODO Part 1: a concrete, observable test for "done">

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

<TODO Part 1>

# Documentation Authority Rule

The agent shall never work from memory when project documentation exists.  Before
every session, reread the charter, the current task, and the session log.  If project
documentation conflicts with remembered context, prior chat context, or assumptions,
**the documentation wins.**  If the documentation is incomplete, update it rather than
relying on memory.