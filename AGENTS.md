# cs357-work

My CS357 lab workspace.

- The model server is on the host at http://host.docker.internal:11434 (llama3.2).
- Python 3, standard library plus `requests`. Ask before adding a dependency.
- Every script must handle network errors and print a located message, e.g. [lab1:chat].
- Small, readable functions with docstrings. No cleverness I would not want to grade.

## Skill Design Study (due 2026-10-01)

- Work lives in `skillstudy/`. Captured replies go in `pattern-runs/`, one folder per
  prompt condition. Keep both; they are the evidence for the writeup.
- The two skills, `kickoff-interview` and `session-wrapup`, are mine to write, not the
  agent's. Mine the behavior out of `opencode-studio/AGENTS.md`; do not draft them
  for me. `python skillstudy/check_skills.py` checks what I have written.
- `skillstudy/run_patterns.py` drives the model. The `pattern-runner` agent has every
  tool denied so a run produces text and nothing else. Do not add tools to it.
- `skillstudy/score_json.py` reports each reply twice, `raw` and `cleaned`. The gap is
  harness scaffolding, not model behavior. Report both rates; never quote only the
  flattering one.
- `pattern-runs/` is evidence. Never edit or delete a captured reply. Append only.
