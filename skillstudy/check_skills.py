"""Pre-flight checks for the two Skill Design Study skills.

    python check_skills.py

Verifies only what can be verified mechanically, against the eight failure
modes on the assignment page. It cannot tell you whether a rubric item is
decidable or whether your analysis is your own; those are yours.

Exit code 0 if every check passes, 1 otherwise, so it can gate a commit.
"""

import sys
import zipfile
from pathlib import Path

SKILLS = ("kickoff-interview", "session-wrapup")
PROJECT_SKILLS = Path(".agents/skills")
GLOBAL_DIRS = (
    Path.home() / ".agents/skills",
    Path.home() / ".config/opencode/skills",
    Path.home() / ".opencode/skills",
    Path.home() / ".claude/skills",
)
ARCHIVES = ("kickoff-interview.skill", "kickoff-interview.zip")

TRIGGER_WORDS = (
    "use when", "use whenever", "use at the start", "use before", "use after",
    "when the user", "whenever the user", "at the start of", "at the end of",
    "before touching", "before you stop",
)


def front_matter(text):
    """Return the front matter block and the body, or (None, text)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:])
    return None, text


def field(block, key):
    """Return the single-line value for key, or None if absent or multi-line."""
    for line in block.splitlines():
        if line.startswith(f"{key}:"):
            value = line.split(":", 1)[1].strip()
            return value or None
    return None


def check_skill(name, problems, notes):
    path = PROJECT_SKILLS / name / "SKILL.md"

    if not path.exists():
        mis_cased = False
        if PROJECT_SKILLS.exists():
            for sibling in PROJECT_SKILLS.glob("*"):
                if not sibling.is_dir():
                    continue
                for candidate in sibling.iterdir():
                    if (candidate.is_file()
                            and candidate.name.lower() == "skill.md"
                            and candidate.name != "SKILL.md"):
                        mis_cased = True
                        problems.append(
                            f"{sibling.name}: file is named {candidate.name!r}, "
                            "not SKILL.md (case matters; it will not be loaded)")
        if not mis_cased:
            problems.append(f"{name}: not found at {path}")
        return

    text = path.read_text(encoding="utf-8-sig")
    if not text.strip():
        problems.append(f"{name}: SKILL.md is empty")
        return

    block, body = front_matter(text)
    if block is None:
        problems.append(f"{name}: no front matter (first line must be exactly ---)")
        return

    declared = field(block, "name")
    description = field(block, "description")

    if declared is None:
        problems.append(f"{name}: front matter has no single-line 'name:' field")
    elif declared != name:
        problems.append(
            f"{name}: name field is {declared!r} but the directory is {name!r} "
            "-- they must match exactly, or the skill never loads")

    if description is None:
        problems.append(
            f"{name}: front matter has no single-line 'description:' field "
            "(use the > block form for a long description)")
    else:
        lowered = description.lower()
        if not any(word in lowered for word in TRIGGER_WORDS):
            problems.append(
                f"{name}: description reads like a topic, not a trigger. "
                "The model reads it to decide WHEN to invoke the skill. "
                "Put the words a user would actually type into it.")
        else:
            notes.append(f"{name}: description looks trigger-shaped")

    if body.strip():
        notes.append(f"{name}: body present ({len(body.splitlines())} lines)")
    else:
        problems.append(f"{name}: front matter present but the body is empty")

    return declared


def check_duplicates(problems):
    declared_names = {}
    for skill_dir in [PROJECT_SKILLS, *GLOBAL_DIRS]:
        if not skill_dir.exists():
            continue
        for entry in sorted(skill_dir.iterdir()):
            if not entry.is_dir():
                continue
            for candidate in entry.iterdir():
                if not candidate.is_file() or candidate.name != "SKILL.md":
                    continue
                block, _ = front_matter(candidate.read_text(encoding="utf-8-sig"))
                if block is None:
                    continue
                declared = field(block, "name")
                if declared:
                    declared_names.setdefault(declared, []).append(str(candidate))
    for name, paths in sorted(declared_names.items()):
        if len(paths) > 1:
            problems.append(
                f"{name}: declared in more than one place, and you cannot tell "
                "which wins: " + "; ".join(paths))
    return declared_names


def check_archive(problems, notes):
    for filename in ARCHIVES:
        path = Path(filename)
        if not path.exists():
            continue
        try:
            with zipfile.ZipFile(path) as zf:
                names = zf.namelist()
        except zipfile.BadZipFile as e:
            problems.append(f"{filename}: not a readable archive ({e})")
            continue
        tops = {n.split("/")[0] for n in names if n and not n.startswith("__MACOSX")}
        if "SKILL.md" in tops:
            notes.append(f"{filename}: SKILL.md is at the top level")
        else:
            problems.append(
                f"{filename}: SKILL.md is nested inside {sorted(tops)}, not at the "
                "top level. Repackage from inside the skill directory.")


def main():
    problems = []
    notes = []

    for name in SKILLS:
        check_skill(name, problems, notes)
    check_duplicates(problems)
    check_archive(problems, notes)

    for note in notes:
        print(f"  ok   {note}")
    for problem in problems:
        print(f"  FAIL {problem}")

    if problems:
        print(f"\n{len(problems)} problem(s). See the assignment page's "
              "troubleshooting list for the mechanism behind each.")
        return 1
    print("\nAll mechanical checks passed. Whether each skill actually fires on "
          "its trigger is a separate, manual test.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
