---
name: kickoff-interview
description: TODO -- replace this. See "Piece (a)" below.
---

TODO -- Piece (b), the persona. Name three things: who the skill is, what it
knows, and who it serves. It must change WHAT the reply says, not only how it
sounds.

TODO -- Piece (a), the trigger. Write this description FIRST, in the words a
user would actually type, as a situation and not a topic. A topic never fires.
Then write down one request that SHOULD fire this skill and one that should NOT.
You will test both.

  topic, never fires:  "Kickoff interview helper."
  trigger, fires:      "Use at the start of any session, or whenever the user
                        asks to start, resume, or scope work on this project."

## Interview

TODO -- Piece (c). At most three numbered questions per round. Every question
gets lettered options and a stated default. After each round, ask one follow-up
on any answer that came back vague or surprising. Stop when you can state the
goal, the constraints, and what "done" means, then read those three back and ask
for confirmation before producing anything.

## Example of an interview round

TODO -- Piece (d1). One round, written exactly as it should look. The model
imitates examples closely, so this example becomes the format. It must obey
every rule below, because mistakes get copied too.

## Example of the final output

TODO -- Piece (d2). The shape of the product of the interview.

## Rules

TODO -- Piece (e). Numbered, and each one checkable by reading a reply. "Be
helpful" is not a rule. "Never produce the plan before the user has confirmed
the read-back" is.

--------------------------------------------------------------------------
Behavior to mine. Both halves of this skill come from
opencode-studio/AGENTS.md, which is the hand-typed kickoff this assignment
asks you to package:

  * "Read first, every session" -- AGENTS.md:10-12. Before proposing any
    action, read START_HERE.md, CHARTER.md, and .ai/MEMORY.md, and state the
    project mission in one sentence. That read-and-state is a rule, and it is
    checkable: the reply either contains the mission sentence or it does not.

  * "Clarification protocol" -- AGENTS.md:41-44. If the goal, audience,
    length, structure, or scope is ambiguous in a way that would change the
    artifact, do not begin execution. Ask a bounded, numbered menu of
    questions with lettered options and a stated default, then stop.
    Interview before you touch any file. This is already the menued shape the
    assignment asks for in piece (c), so the interview section can be a
    near-quote of it.

  * The read-and-state order matters: read before asking, so the questions
    are about what is genuinely unknown rather than what could have been read.
    Rules that preserve that order are checkable ("Rule 2 is never broken in a
    reply that read the three files first").

Note what the rule "ask, then stop" does to a weak model. .ai/MEMORY.md:10-14
records that under llama3.2 the builder agent could not call its instructions
at all, and the cold session in transcripts/05-cold-handoff.md "made no tool
calls, asked no questions, and did not restate the mission." A rule that says
"stop and wait for the answer" is therefore doing real work: it is the rule
this model most reliably breaks, which makes it worth stating as a rule rather
than leaving to good manners.