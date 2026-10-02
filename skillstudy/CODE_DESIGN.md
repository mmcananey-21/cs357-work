# Code Design Document — `run_skill_dialog.py`

CS357 Skill Design Study. This document covers the only program written for the
assignment.

## Why the program exists

The assignment's Stage 3 loop says to restart opencode and run the same request
again after each change. On this machine that loop cannot produce evidence.
llama3.2, configured locally as required by the course, will name the correct
skill but does not emit a well-formed call to opencode's `skill` tool. Measured
on the Stage 1 tutorial skill, **0 of 5 attempts loaded the skill.** What comes
back instead is prose describing the intent to invoke a skill, or a call to a
hallucinated skill name.

The assignment's own optional section names the alternative: *"opencode is not
the only way to use a skill. Because a skill is just text, you can load it
yourself and hand it to a model directly... the body of `SKILL.md` becomes the
system message."* This program is that approach, extended so that the
conversation is preserved across turns and written to a file.

## Approach

Three decisions shape the implementation.

**The skill body is the system message, verbatim.** `load_skill` strips the YAML
front matter and sends everything else unmodified. No rewriting, no prompt
engineering, no wrapper text. The thing being measured is the thing that would
be graded.

**No tools are declared.** The script does not tell the model it can run
commands, read files, or move anything. This is deliberate and it is the
harness's most important property. Several failures in the refinement log are
cases of the model claiming to have performed file operations it had no means to
perform. Declaring no tools makes those failures observable as text instead of
as damage to a real filesystem, and it makes transcripts reproducible.

**The full message list is resent each turn.** Ollama's chat endpoint is
stateless. `messages` accumulates every user and assistant turn and is posted
whole on the next request, which is the only mechanism by which the model can
remember answers it has already given. This is what makes the interview
iterative rather than a sequence of independent prompts.

## How to build and run

No build step. Python 3 with `requests`, and Ollama running with the model
pulled.

```
ollama pull llama3.2
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install requests
```

Invoke with a skill path and an output folder:

```
.\.venv\Scripts\python.exe skillstudy\run_skill_dialog.py ^
    --skill .agents\skills\file-organizer\SKILL.md ^
    --out pattern-runs\file-organizer-iter5
```

Then type requests at the `>` prompt as a user would. `quit` ends the session.

| Argument | Required | Meaning |
|---|---|---|
| `--skill` | yes | path to the `SKILL.md` to send as the system message |
| `--out` | yes | folder the timestamped transcript is written to |
| `--model` | no | Ollama model name, defaults to `llama3.2` |

Ollama must be listening on `http://localhost:11434`. If it is not, the script
says so and names the command that would confirm it (`ollama list`) rather than
raising a stack trace at the reader.

## Modules and functions

The program is one file. Every function is listed.

### `load_skill(path)`

Reads `SKILL.md` and returns its body with the front matter removed. The front
matter is the text between the first two `---` lines, so the function splits on
the second `---` and returns everything after it. If the file does not begin
with `---`, the whole file is treated as body. Reads with `encoding="utf-8-sig"`
so that a byte-order mark saved by a Windows editor does not defeat the
front-matter check. This is the function that decides what the model is
actually being asked to follow.

### `front_matter_name(path)`

Returns the value of the `name:` field, or `None` if it is absent or malformed.
Used only to warn. A mismatch here is a real defect — opencode would refuse to
load the skill — but it does not stop this harness, because the harness never
invokes the skill tool and so never depends on the directory name matching. The
warning exists to keep that distinction from being forgotten: a skill that
passes here can still be broken in opencode.

### `chat(messages, model)`

Posts the conversation to `/v1/chat/completions` and returns the reply text.
`stream` is `False`, so the whole reply arrives before it is printed. The
timeout is 300 seconds, which is generous for a local 2B model on a long skill
body. Timeouts and connection failures are caught separately and reported in
the program's own voice, because the two mean different things to whoever is
reading the transcript: a timeout means the model was still working, a
connection error means Ollama is not running.

### `save_turn(out_dir, session, turn, speaker, text)`

Appends one turn to the session transcript, creating the file if it does not
exist. The run stamp and skill label are written on first use only.

The append mode is a hard requirement, not a convenience. `pattern-runs/` is the
assignment's evidence directory. A later run in the same folder adds to the
record and never rewrites it, so an earlier session cannot be silently replaced
by a better one. The transcript is also written after every turn rather than at
the end, so a run that dies mid-conversation still leaves everything up to that
point on disk.

### `main()`

Parses arguments, loads the skill, warns on a name mismatch, derives the
session stamp, and runs the loop. Each iteration reads one line, ignores empty
input, exits on `quit`, appends the user turn, calls `chat`, appends the
assistant turn, and saves both. On a failed call the partial transcript is saved
before exiting non-zero, so a crash leaves evidence rather than a gap.

## Reuse

The script is not specific to this skill. Any `SKILL.md` can be driven with it,
which is how all five iterations and both final runs were produced from one
program. A colleague reproducing this work would need to change nothing but the
two required arguments.

Two limits are worth stating. The script does not decide whether a skill should
fire — that trigger decision belongs to opencode, and it is the part this
harness deliberately bypasses. And because no tools are declared, it cannot
measure whether a skill's claims about file operations are true; it can only
measure whether the model claims them, which is what the refinement log needed.