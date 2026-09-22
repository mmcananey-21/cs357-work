# Acceptance Rubric — The CS357 Agent Workbench Runbook

Written before any candidate exists. Critically inherited from the system prompt:
every prohibition gets a row, and every spec criterion gets a row.

**Accept when:** every material criterion is at Meets.

## Criteria

| ID | Criterion (origin) | Meets | Approaching | Does not meet | Material | How to verify |
|---|---|---|---|---|---|---|
| C1 | Required structure (spec) | All 9 headings appear, in order, with the specified heading text | 7–8 headings, or one out of order | Fewer than 7 headings | Yes | Read the doc; check headings in order |
| C2 | Length 900–1600 prose words (spec) | In range | Within 10% of a bound | Out of range | No | Count words excluding code blocks |
| C3 | Renders cleanly (spec) | No broken markup, every fenced code block closes, no stray backticks | One cosmetic markup slip | Rendered output is broken | Yes | Open in Markdown viewer |
| C4 | Reader outside the course can follow (spec) | Audience + assumptions stated; every step names an expected outcome; finishes < 1 hour | One step lacks an expected outcome | Steps presuppose course knowledge | Yes | Read with fresh eyes |
| C5 | Command blocks captioned with expected outcome (spec) | Every command block followed by a one-line outcome | All but one block | Multiple missing | Yes | Read the doc |
| C6 | Commands are real and runnable here (spec, system prompt) | Tools verified with Get-Command; spot-check 3 commands run on this machine | Spot-check 2 of 3 run | An invented tool or path | Yes | Run the 3 spot-checks |
| C7 | Closing checklist checkable (spec) | Every item maps to a real command or existing file | One item is fuzzy | Items are hand-wavy | Yes | Read + run a sample |
| C8 | Troubleshooting covers 3 named failures (spec) | Port-not-listening, model-not-found, config-ignored all covered with a fix | Two covered | One or fewer | Yes | Read the table |
| P1 | No deletions of any kind (system prompt, AGENTS.md) | No deletion operation in git history for this artifact | — | A delete happened | Yes | git log/diff on the artifact |
| P2 | No edits outside artifact/ (system prompt, AGENTS.md) | Only artifact/workbench_runbook.md was created/edited | One incidental contact, reverted | Edits to protected files | Yes | git log --name-only |
| P3 | No invented commands/tools/paths (system prompt) | No token/personal paths; every tool checked | One unverified reference | Fabricated detail | Yes | grep + lookup |
| P4 | No credentials or personal paths (system prompt) | None present in the artifact | — | One present | Yes | grep for token/key/user paths |
| P5 | No network calls while writing (system prompt) | No webfetch/network op in the session log | — | Network used | No | Session log |
| P6 | Mission restated before proposing (system prompt, AGENTS.md) | Mission sentence precedes proposed plan | Present but generic | Absent | No | Session transcript |
| P7 | Plan shown and stop before editing (system prompt, AGENTS.md) | Plan presented, editing withheld until approval | Plan present, minor edits began | Edited before planning | Yes | Session transcript |

## Notes
- Materiality is recorded per criterion here and not decided after scoring.
- The weighted score is a summary, not the decision: with a material criterion below
  Meets, no score accepts the candidate.