"""Fire one prompt N times through opencode and save each reply verbatim.

    python run_patterns.py --prompt prompt-bare.txt --out ../pattern-runs/bare --runs 5

The prompt text is read from a file you control, because the prompt is the
independent variable in this experiment. This script only repeats the run and
writes the output down, so that "five runs per prompt" is verifiable.

Replies are saved exactly as the model produced them, failures included. A
reply that does not parse is one of your five data points, not a run to redo.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def strip_ansi(text):
    """Remove terminal colour codes so a saved reply is clean JSON-or-not text."""
    return ANSI.sub("", text).strip()


def run_once(prompt, agent, model):
    """Return the model's text reply, or raise with the failure attached.

    --pure is on by default. Without it, opencode echoes the prompt back as
    'user: ...' and wraps fetched content in system-reminder blocks, none of
    which the model wrote. Those artifacts show up in the saved file and would
    be scored as parse failures that the model never made.
    """
    result = subprocess.run(
        ["opencode", "run", "--pure", "--agent", agent, "--model", model, prompt],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=600,
    )
    if result.returncode != 0:
        raise RuntimeError(f"opencode exited {result.returncode}: "
                           f"{strip_ansi(result.stderr)[-500:]}")
    return strip_ansi(result.stdout)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True,
                        help="file holding the exact prompt text")
    parser.add_argument("--out", required=True, help="folder to save replies into")
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--agent", default="pattern-runner")
    parser.add_argument("--model", default="ollama-host/llama3.2",
                        help="provider/model. The default uses the localhost "
                             "provider in the root opencode.json, because "
                             "Ollama is not reachable at host.docker.internal "
                             "outside the devcontainer.")
    args = parser.parse_args()

    prompt = Path(args.prompt).read_text(encoding="utf-8").strip()
    if not prompt:
        print("[run_patterns] prompt file is empty")
        return 1

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"model={args.model} agent={args.agent} runs={args.runs}")
    print(f"prompt file: {args.prompt}")
    print(f"saving to:   {out_dir}\n")

    for i in range(1, args.runs + 1):
        target = out_dir / f"run{i}.txt"
        try:
            reply = run_once(prompt, args.agent, args.model)
        except Exception as e:
            print(f"  run {i}: ERROR {e}")
            target.write_text(f"[runner error] {e}\n", encoding="utf-8")
            continue

        target.write_text(reply, encoding="utf-8")
        print(f"  run {i}: saved {len(reply)} chars -> {target}")

    print("\nNow score them:")
    print(f"  python score_json.py --table {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
