"""Print skillstudy/CODE_DESIGN.md as its own PDF, per the assignment's
separate-document requirement.

    .venv\\Scripts\\python.exe skillstudy\\print_code_doc.py

Reuses the markdown converter in assemble_pdf.py and prints with Edge headless,
because no pandoc or PDF library is installed on this machine.
"""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from assemble_pdf import CSS, render  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "skillstudy" / "CODE_DESIGN.md"
OUT_HTML = ROOT / "skillstudy" / "CODE_DESIGN.html"
OUT_PDF = ROOT / "skillstudy" / "CODE_DESIGN.pdf"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def main():
    if not SRC.exists():
        print(f"[print_code_doc] missing {SRC}")
        return 1

    body = render(SRC.read_text(encoding="utf-8-sig"))
    OUT_HTML.write_text(
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<title>Code Design Document</title><style>{CSS}</style></head>"
        f"<body>{body}</body></html>",
        encoding="utf-8",
    )
    print(f"[print_code_doc] wrote {OUT_HTML}")

    if not Path(EDGE).exists():
        print(f"[print_code_doc] Edge not found at {EDGE}; HTML is ready to open.")
        return 1

    result = subprocess.run(
        [
            EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri(),
        ],
        capture_output=True,
        text=True,
        timeout=180,
    )
    if not OUT_PDF.exists():
        print(f"[print_code_doc] PDF not created. Edge said: {result.stderr[:400]}")
        return 1

    print(f"[print_code_doc] wrote {OUT_PDF} ({OUT_PDF.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())