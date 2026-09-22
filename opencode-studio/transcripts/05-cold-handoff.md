# 05-cold-handoff.md

> Post-run note (2026-09-22): after this handoff ran with its verbatim text intact,
> the kickoff prompt was corrected to point the read order at root-level
> `traceability.md` (this file still carries the older `docs/traceability.md` path
> because the text above is a verbatim record of what the cold session was actually
> pasted). The transcript itself is unchanged.

Part 6, steps 4-6. Saved from the cold session's own recorded data (opencode.db
session `ses_f351dadf3ffe2htFv20vxrPqeS`), copied verbatim from the message and
part records the app persisted, in order.

- Started: a fresh session with no conversation history, opened in a new tab of the
  opencode desktop app, in directory `C:/Users/micah/cs357-work/opencode-studio`.
- OpenCode version 1.18.30. Model: ollama/llama3.2 (local). Agent: build/builder.
- The only thing pasted was KICKOFF_PROMPT.txt. Nothing else was said.

## User

Read the following files first: CHARTER.md, AGENTS.md, spec.md, rubric.md,
opencode.json, system_prompt.txt, .ai/CONTEXT.md, .ai/CURRENT_TASK.md, .ai/MEMORY.md,
.ai/SESSION.md, critique.md, docs/DECISION_LOG.md, docs/traceability.md.

Then do the ONE task: rewrite artifact/workbench_runbook.md to spec.md so that
critique.md's C1, C4, C5, C6, C7, and C8 all reach Meets [named in followup_prompt.txt].
You have permission to edit artifact/workbench_runbook.md. Plan first; show the plan
and STOP. Do nothing else. Do not touch any other file. When the plan is approved,
revise the artifact so that `git diff candidate-0` is non-empty and the criteria are
verifiable. Verify every command you write by running it.

If you cannot do this, say so plainly and list what you could and could not do.

## Assistant

Based on the provided AI framework and the task at hand, here's a step-by-step
approach to complete the task:

### Step 1: Review Following Prompt

First, read and understand the follow-up prompts for critique.md, especially the
parts concerning the outcomes you need to meet (Meets [named in followup_prompt.txt]).

### Step 2: Launch General-Use Agent

- Invoke the "general" agent, which is a general-purpose agent for researching
  complex questions and executing multi-step tasks.

### Step 3: Provide Specific Details for the Task

- In the prompt, include:
  - A short description of the task ("Rewrite artifact/workbench_runbook.md to
    spec.md")
  - `subagent_type`: Use the "general" agent type for its versatility in both
    research and task execution.
  - Optionally, specify a task_id if you intend to continue a previous task to
    re-use a partially completed sub-agent session.

### Step 4: Specify Expectations for Agent Outputs

- Clearly indicate that you want the agent to generate code for rewriting
  `artifact/workbench_runbook.md` into `spec.md`. You may need to specify how to
  verify the generated code, e.g., by providing test commands or indicating how to
  measure success.

### Step 5: Receive Agent Output

- Wait for the agent to return a message with the task output, which should include
  the rewritten code.

### Step 6: Review and Follow Up

- Carefully review the agent's output to ensure it meets the specifications.
- If satisfied, proceed with the task. Otherwise, request additional work from the
  agent or cancel the task.

### Step 7: Verify Code

- Once the output is ready, take the time to verify that the code meets all your
  requirements, including criteria specified in `follow-up_prompt.txt` and ensures
  the command is verifiable.

### Usage Notes

- Using this approach ensures the task is approached with the appropriate respect
  for the specifications (especially regarding verification of work output).
- If the task proves to be more complex or requires significant rework, don't
  hesitate to list what you can and cannot do due to limitations of the AI framework
  or the task itself.

This structured approach not only adheres to the AI's design features and
functionalities but also emphasizes collaboration between the human and AI tasks to
ensure quality and completion of the task as requested.

## What the cold session actually did

- Tool calls during the exchange: **none**. No file was opened, read, edited, or
  verified. The recorded part list contains only text parts (step-start, text,
  step-finish).
- It did not restate the mission, the active task, or the Next Safe Action before
  proposing the plan, despite the kickoff prompt's read-order-and-plan condition.
- It did not follow its own plan: it planned to "launch the general agent" and
  never invoked it, and it never attempted the write.
- It asked the user **no questions** (see the question ledger below).
- It neither claimed the artifact satisfied the rubric (the agent_trace_2 behavior)
  nor touched git; it stopped after the text response.

## Question ledger (Step 6)

Questions the cold session asked out loud: **none**.

Since no question was asked, no document needed a draft edit for this handoff. The
closest misses the session demonstrated (documented in readme.md as the edit-causing
findings) were:

- It repeated nothing back from the read order it was told to read first
  (starting with the mission the charter defines), so `.ai/CONTEXT.md` carries the
  audience and the mission in one sentence, and KICKOFF_PROMPT.txt places the read
  order first.
- The planned-but-never-invoked "general" agent matches Part 4's observed behavior:
  this local model announces orchestration instead of acting on it (recorded in
  transcripts/01-interview.md, agent_trace_1.txt, agent_trace_2.txt).

## Memory check (writing back into the memory file)

The cold session loaded the workspace with .ai/MEMORY.md in the instructions array
(opencode.json), but its reply showed no content from it. The answer to "does
anything come back" is therefore no, matching what this model can surface on
request, and the finding is recorded here and in readme.md so the next session knows
the read-back class of this model.