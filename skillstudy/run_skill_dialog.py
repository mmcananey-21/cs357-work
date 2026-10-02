"""Drive a SKILL.md against local Ollama as an interactive conversation.

    .venv\\Scripts\\python.exe skillstudy\\run_skill_dialog.py ^
        --skill .agents\\skills\\kickoff-interview\\SKILL.md ^
        --out pattern-runs\\kickoff-interview-v1

This is the reworked harness for the Skill Design Study. It bypasses opencode
on purpose. llama3.2 can name the right skill but cannot emit a well-formed
tool call, so routing through opencode's `skill` tool produces prose where a
call should be and no run is ever evidence of anything. This script sends the
body of SKILL.md as the system message and declares NO tools at all, which
keeps the model in text mode and makes the run reproducible enough to compare
two versions of a skill.

The transcript is written after every turn to a new timestamped file. Existing
files are never rewritten, because pattern-runs/ is evidence.

Temperature is left at the server default on purpose. The assignment asks
whether two runs of the same request differ, so runs should not be pinned to
one sample.
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path

import requests

BASE_URL = "http://localhost:11434/v1/chat/completions"
DEFAULT_MODEL = "llama3.2"
TIMEOUT = 300


def load_skill(path):
    """Return the body of a SKILL.md, without the front matter.

    The front matter sits between the first two --- lines. If the file does not
    start with ---, the whole file is the body.
    """
    text = Path(path).read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return text.strip()
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[i + 1:]).strip()
    return text.strip()


def front_matter_name(path):
    """Return the declared name: field, or None if it is missing or multiline.

    Used only to warn that the skill would not load in opencode. A missing name
    does not stop this harness, because this harness never invokes the skill
    tool and so never depends on the name matching.
    """
    text = Path(path).read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for line in lines[1:]:
        if line.strip() == "---":
            return None
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip() or None
    return None


def chat(messages, model):
    """Send the conversation so far to Ollama and return the reply text.

    `messages` is the whole conversation and is resent every turn, which is how
    the model remembers the answers already given to its interview.
    """
    body = {"model": model, "messages": messages, "stream": False}
    try:
        response = requests.post(BASE_URL, json=body, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print("[skillstudy:chat] the model did not answer within "
              f"{TIMEOUT}s. The conversation so far is saved.")
        raise
    except requests.exceptions.RequestException as e:
        print(f"[skillstudy:chat] cannot reach Ollama at {BASE_URL}: {e}")
        print("[skillstudy:chat] is it running? `ollama list` should answer.")
        raise

    return response.json()["choices"][0]["message"]["content"]


def save_turn(out_dir, session, turn, speaker, text):
    """Append one turn to this session's transcript file, creating it if new.

    Returns the path written. The file is opened in append mode and the run
    stamp is written on first use, so a later run in the same folder adds to the
    record instead of replacing it.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"session-{session}.txt"
    is_new = not path.exists()
    with path.open("a", encoding="utf-8") as handle:
        if is_new:
            handle.write(f"# session {session}\n# skill: {skill_label}\n")
        handle.write(f"\n===== turn {turn} :: {speaker} =====\n{text}\n")
    return path


skill_label = ""


def main():
    parser = argparse.ArgumentParser(
        description="Drive a SKILL.md against local Ollama, interactively.")
    parser.add_argument("--skill", required=True, help="path to a SKILL.md")
    parser.add_argument("--out", required=True, help="folder for the transcript")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    args = parser.parse_args()

    global skill_label
    skill_label = args.skill

    try:
        system_prompt = load_skill(args.skill)
    except OSError as e:
        print(f"[skillstudy:load_skill] cannot read {args.skill}: {e}")
        return 1

    if not system_prompt:
        print(f"[skillstudy:load_skill] {args.skill} has an empty body after "
              "the front matter, so there is nothing to send.")
        return 1

    declared = front_matter_name(args.skill)
    if declared is None:
        print("[skillstudy:load_skill] warning: no single-line 'name:' field. "
              "opencode would not load this skill, though this harness will.")
    elif declared != Path(args.skill).parent.name:
        print(f"[skillstudy:load_skill] warning: name is {declared!r} but the "
              f"directory is {Path(args.skill).parent.name!r}. opencode would "
              "not load this skill, though this harness will.")

    session = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir = Path(args.out)
    messages = [{"role": "system", "content": system_prompt}]

    print(f"model={args.model}  no tools declared")
    print(f"skill body: {len(system_prompt.splitlines())} lines")
    print(f"transcript: {out_dir / f'session-{session}.txt'}")
    print("Type your request as the user. Type 'quit' to stop.\n")

    turn = 0
    while True:
        try:
            user = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user:
            continue
        if user.lower() == "quit":
            break

        turn += 1
        messages.append({"role": "user", "content": user})
        try:
            reply = chat(messages, args.model)
        except Exception:
            path = save_turn(out_dir, session, turn, "user", user)
            print(f"[skillstudy:chat] partial transcript kept at {path}")
            return 1

        messages.append({"role": "assistant", "content": reply})
        print(f"\n{reply}\n")
        save_turn(out_dir, session, turn, "user", user)
        save_turn(out_dir, session, turn, "assistant", reply)

    print(f"\n[skillstudy:done] {turn} turn(s) saved to "
          f"{out_dir / f'session-{session}.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())