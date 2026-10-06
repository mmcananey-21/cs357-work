---
name: session-wrapup
description: TODO -- replace this. See "Piece (a)" below.
---

TODO -- Piece (b), the persona. Name three things: who the skill is, what it
knows, and who it serves. It must change WHAT the reply says, not only how it
sounds.

TODO -- Piece (a), the trigger. Write this description FIRST, in the words a
user would actually type, as a situation and not a topic. A topic never fires.
Then write down one request that SHOULD fire this skill and one that should NOT.
You will test both.

  topic, never fires:  "Session notes writer."
  trigger, fires:      "Use at the end of any session, or whenever the user
                        asks to wrap up, summarize, hand off, or record what
                        happened before moving on."

## Interview

TODO -- Piece (c). This skill is the weaker fit for a long interview, so keep
the interview short and pointed at the one thing only the user knows: what
actually got done. Be explicit with yourself about which fields you could
infer from git and which you must ask about. At most three numbered questions
per round, lettered options, a stated default, and one follow-up on any answer
that came back vague. Read the collected fields back for confirmation before
writing the entry.

## Example of an interview round

TODO -- Piece (d1). One round, written exactly as it should look, obeying
every rule below.

## Example of the final output

TODO -- Piece (d2). This is the one that matters most for this skill, and the
one you already have: the real entry format lives in
opencode-studio/.ai/SESSION.md. Copy that shape exactly.

## Rules

TODO -- Piece (e). Numbered, and each one checkable by reading a reply.

--------------------------------------------------------------------------
Behavior to mine. The format and the discipline both come from
opencode-studio/.ai/SESSION.md, which is an append-only log whose entries
already have a fixed shape:

  ## YYYY-MM-DD
  - Scope: <what this session was for, one line>
  - Completed: <what actually landed>
  - Did not do: <what was deliberately not done, and why>
  - Validation: <the command that was run and what it showed>
  - Next Safe Action: <exactly one>

  * Append-only, one dated heading per entry, newest at the bottom.
    SESSION.md:1 and MEMORY.md:1-4.

  * Entries end with EXACTLY ONE Next Safe Action. AGENTS.md:63 states this
    explicitly. It is checkable by reading a reply: count the occurrences.

  * The "Did not do" field is not optional and not padding. SESSION.md:9-10
    and :83-84 record refusals -- not approving a rejected plan, not tagging a
    candidate that never landed, not editing the rubric to make a candidate
    pass. Those lines are the evidence the session is trustworthy, and a rule
    that requires the field is checkable in a way "be honest" is not.

  * Validation must name the command and its observed result, never the
    model's own account of what it did. MEMORY.md:32-34 is the lesson in one
    line: the agent narrated `git add`, `git commit`, and a write with flags
    that do not exist, claimed success, and `git log` showed no commit and
    `git diff HEAD` was empty. SESSION.md:103 records the same lesson as
    "not the model's summary." This is the single highest-value rule you can
    put in this skill, because it is the failure this model actually makes
    rather than the one it is supposed to make.

  * There is a correction precedent worth mining for the guardrail.
    SESSION.md:14-17 records that the agent's own attempt to write the file
    produced an echo of the prompt instead of an entry, and that the human
    replaced it with the real content, noting "what the agent believed it
    wrote did not match what landed." A skill can state the guardrail for
    this directly: if the entry would be an echo or a restatement of the
    prompt rather than a report of what happened, do not write it.