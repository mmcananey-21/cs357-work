"""Assemble the Skill Design Study into one printable HTML document.

    .venv\\Scripts\\python.exe skillstudy\\assemble_pdf.py

Reads the graded artifacts from the repository and emits submission.html, which
Edge or Chrome then prints to PDF with --headless --print-to-pdf.

The markdown subset handled here is the subset these documents actually use:
ATX headings, fenced code, blockquotes, unordered and ordered lists, pipe
tables, horizontal rules, and inline bold/italic/code/links. Anything else is
emitted as paragraph text, which is correct for prose and harmless elsewhere.
"""

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "submission.html"

SECTIONS = [
    ("Skill Design Study — CS357", ["README.md"]),
    ("Appendix A: Final SKILL.md", [".agents/skills/kickoff-interview/SKILL.md"]),
    ("Appendix B: Trigger Tests", ["skillstudy/kickoff-trigger-tests.md"]),
    ("Appendix C: Refinement Log", ["skillstudy/kickoff-refinement-log.md"]),
    (
        "Appendix D: Transcript of a full run of the final version",
        ["pattern-runs/kickoff-interview-final-a/session-20261202-182611.txt"],
    ),
    (
        "Appendix E: Second run of the same version",
        ["pattern-runs/kickoff-interview-final-b/session-20261202-182648.txt"],
    ),
    ("Appendix F: Code design document", ["skillstudy/CODE_DESIGN.md"]),
    ("Appendix G: AI assistance log", ["PROMPT_LOG.md"]),
]


def inline(text):
    """Convert inline markdown to HTML, escaping first so nothing leaks through."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", out)
    out = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', out)
    return out


def table_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def render(md):
    """Convert one markdown document to an HTML fragment."""
    lines = md.splitlines()
    html_out = []
    i = 0

    # A leading front-matter block is shown as code, so the name: and
    # description: lines do not collapse into one paragraph in the PDF.
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                body = html.escape("\n".join(lines[:j + 1]), quote=False)
                html_out.append(f"<pre><code>{body}</code></pre>")
                i = j + 1
                break

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # fenced code
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            block = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            cls = f' class="lang-{html.escape(lang)}"' if lang else ""
            body = html.escape("\n".join(block), quote=False)
            html_out.append(f"<pre><code{cls}>{body}</code></pre>")
            continue

        # heading
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            html_out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue

        # horizontal rule
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            html_out.append("<hr>")
            i += 1
            continue

        # table
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(
            r"^\|[\s:|-]+\|$", lines[i + 1].strip()
        ):
            head = table_row(stripped)
            i += 2
            body_rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                body_rows.append(table_row(lines[i].strip()))
                i += 1
            out = ["<table><thead><tr>"]
            out += [f"<th>{inline(c)}</th>" for c in head]
            out.append("</tr></thead><tbody>")
            for row in body_rows:
                out.append("<tr>")
                out += [f"<td>{inline(c)}</td>" for c in row]
                out.append("</tr>")
            out.append("</tbody></table>")
            html_out.append("".join(out))
            continue

        # blockquote
        if stripped.startswith(">"):
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                block.append(lines[i].strip().lstrip(">").strip())
                i += 1
            html_out.append(f"<blockquote><p>{inline(' '.join(block))}</p></blockquote>")
            continue

        # unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            html_out.append("<ul>")
            html_out += [f"<li>{inline(it)}</li>" for it in items]
            html_out.append("</ul>")
            continue

        # ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            html_out.append("<ol>")
            html_out += [f"<li>{inline(it)}</li>" for it in items]
            html_out.append("</ol>")
            continue

        # blank
        if not stripped:
            i += 1
            continue

        # paragraph: consume until a blank line or a block starter
        block = []
        while i < len(lines):
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("#", "```", ">", "|", "- ", "* "))
                or re.match(r"^\d+\.\s+", nxt)
                or re.match(r"^(-{3,}|\*{3,}|_{3,})$", nxt)
            ):
                break
            block.append(nxt)
            i += 1
        html_out.append(f"<p>{inline(' '.join(block))}</p>")

    return "\n".join(html_out)


CSS = """
@page { size: Letter; margin: 0.75in; }
body { font-family: "Georgia", "Times New Roman", serif; font-size: 10.5pt;
       line-height: 1.45; color: #111; max-width: 7in; margin: 0 auto;
       padding: 0.5in 0; }
h1 { font-size: 20pt; border-bottom: 2px solid #111; padding-bottom: 6px;
     margin-top: 0; page-break-after: avoid; }
h2 { font-size: 14pt; margin-top: 22px; page-break-after: avoid; }
h3 { font-size: 11.5pt; margin-top: 16px; page-break-after: avoid; }
p { margin: 0 0 9px; text-align: justify; }
code { font-family: "Consolas", "Courier New", monospace; font-size: 9pt;
       background: #f2f2f2; padding: 0 2px; }
pre { background: #f7f7f7; border-left: 3px solid #ccc; padding: 8px 10px;
      overflow-wrap: break-word; white-space: pre-wrap; font-size: 8.5pt;
      page-break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 8.5pt; }
blockquote { border-left: 3px solid #999; margin: 10px 0; padding: 2px 0 2px 12px;
             font-style: italic; page-break-inside: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 9pt;
        margin: 10px 0; page-break-inside: avoid; }
th, td { border: 1px solid #bbb; padding: 5px 7px; text-align: left;
         vertical-align: top; }
th { background: #ececec; }
hr { border: none; border-top: 1px solid #ccc; margin: 18px 0; }
a { color: #0645ad; }
.cover { text-align: center; padding-top: 1.2in; page-break-after: always; }
.cover h1 { border: none; font-size: 24pt; }
.appendix { page-break-before: always; }
"""


def main():
    parts = [
        "<!DOCTYPE html><html><head><meta charset='utf-8'>",
        "<title>CS357 Skill Design Study</title>",
        f"<style>{CSS}</style></head><body>",
    ]

    missing = []
    for title, paths in SECTIONS[1:]:
        body = []
        for rel in paths:
            p = ROOT / rel
            if not p.exists():
                missing.append(rel)
                continue
            body.append(render(p.read_text(encoding="utf-8-sig")))
        parts.append(f"<h1 class='appendix'>{html.escape(title)}</h1>")
        parts.extend(body)

    readme = ROOT / "README.md"
    if readme.exists():
        frag = render(readme.read_text(encoding="utf-8-sig"))
        # the README's own h1 becomes the cover title
        frag = re.sub(r"<h1>.*?</h1>", "", frag, count=1, flags=re.S)
        parts.insert(3, "<h1>" + html.escape(SECTIONS[0][0]) + "</h1>" + frag)
    else:
        missing.append("README.md")

    parts.append("</body></html>")
    OUT.write_text("\n".join(parts), encoding="utf-8")

    print(f"[assemble] wrote {OUT} ({OUT.stat().st_size} bytes)")
    if missing:
        print("[assemble] MISSING: " + ", ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())