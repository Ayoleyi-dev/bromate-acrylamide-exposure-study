"""
Render the repository's markdown documents to PDF.

Same approach as the portfolio's cv/build.mjs: convert to styled HTML, then
print with headless Edge or Chrome. Output goes to docs/.

Usage:  python src/make_pdfs.py
        BROWSER=/path/to/chrome python src/make_pdfs.py
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"

DOCS = {
    "README.md": ("Bread_and_Noodles_Exposure_Study.pdf",
                  "What's actually in Nigerian bread and instant noodles?"),
    "LIMITATIONS.md": ("Bread_and_Noodles_Limitations.pdf",
                       "Limitations register"),
    "CORRESPONDENCE.md": ("Bread_and_Noodles_Correspondence.pdf",
                          "Data request log"),
}

BROWSERS = [
    os.environ.get("BROWSER"),
    r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
    r"C:/Program Files/Microsoft/Edge/Application/msedge.exe",
    r"C:/Program Files/Google/Chrome/Application/chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
]

CSS = """
@page { size: A4; margin: 18mm 16mm 16mm; }
:root {
  --ink: #1d262f; --soft: #4a5865; --rule: #c3ccd3;
  --cloud: #edf0f2; --brass: #a0682c; --brass-text: #7f4f1b;
}
* { box-sizing: border-box; }
body {
  font-family: "Segoe UI", system-ui, sans-serif;
  color: var(--ink); font-size: 10pt; line-height: 1.52;
  margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.dochead { border-bottom: 2px solid var(--brass); padding-bottom: 8pt; margin-bottom: 18pt; }
.dochead .t { font-size: 17pt; font-weight: 650; letter-spacing: -0.01em; }
.dochead .s { font-size: 8.5pt; color: var(--soft); margin-top: 4pt; }
h1 { font-size: 15pt; margin: 0 0 10pt; letter-spacing: -0.01em; }
h2 { font-size: 12pt; margin: 20pt 0 7pt; padding-bottom: 3pt;
     border-bottom: 1px solid var(--rule); page-break-after: avoid; }
h3 { font-size: 10.5pt; margin: 14pt 0 5pt; page-break-after: avoid; }
p, li { orphans: 3; widows: 3; }
p { margin: 0 0 8pt; }
ul, ol { margin: 0 0 8pt; padding-left: 16pt; }
li { margin-bottom: 3pt; }
a { color: var(--brass-text); text-decoration: none; word-break: break-word; }
code { font-family: Consolas, "Courier New", monospace; font-size: 8.8pt;
       background: var(--cloud); padding: 1pt 3pt; }
pre { background: var(--cloud); padding: 8pt 10pt; font-size: 8.2pt;
      overflow-wrap: break-word; white-space: pre-wrap; page-break-inside: avoid; }
pre code { background: none; padding: 0; }
blockquote { margin: 0 0 8pt; padding: 7pt 11pt; background: var(--cloud);
             border-left: 3px solid var(--brass); }
blockquote p:last-child { margin-bottom: 0; }
table { border-collapse: collapse; width: 100%; font-size: 8.8pt;
        margin: 0 0 10pt; page-break-inside: avoid; }
th, td { text-align: left; vertical-align: top; padding: 5pt 8pt 5pt 0;
         border-bottom: 1px solid var(--rule); }
th { font-weight: 650; color: var(--soft); font-size: 8pt;
     text-transform: uppercase; letter-spacing: 0.04em; }
hr { border: 0; border-top: 1px solid var(--rule); margin: 16pt 0; }
strong { font-weight: 650; }
img { max-width: 100%; }
"""

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{title}</title><style>{css}</style></head><body>
<div class="dochead"><div class="t">{title}</div>
<div class="s">{sub}</div></div>
{body}
</body></html>"""

SUB = ("Ayoleyi Gbenga-Ayodeji Marvelous &middot; Department of Biochemistry, "
       "University of Lagos &middot; "
       "github.com/Ayoleyi-dev/bromate-acrylamide-exposure-study")


def main() -> None:
    browser = next((b for b in BROWSERS if b and Path(b).exists()), None)
    if not browser:
        sys.exit("No Edge/Chrome found. Set BROWSER to its path.")

    OUT.mkdir(exist_ok=True)
    tmp = OUT / "_tmp"
    tmp.mkdir(exist_ok=True)

    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])

    for src, (pdf_name, title) in DOCS.items():
        path = ROOT / src
        if not path.exists():
            print(f"skip {src} (not found)")
            continue
        md.reset()
        body = md.convert(path.read_text(encoding="utf-8"))
        # Relative image paths are written against the repo root, but the
        # temp HTML lives in docs/_tmp, so point them at absolute file URIs.
        body = re.sub(
            r'src="(?!https?:|file:|data:)([^"]+)"',
            lambda m: f'src="{(ROOT / m.group(1)).resolve().as_uri()}"',
            body,
        )
        html_path = tmp / (src + ".html")
        html_path.write_text(
            PAGE.format(title=title, css=CSS, sub=SUB, body=body),
            encoding="utf-8",
        )
        subprocess.run(
            [browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={OUT / pdf_name}", html_path.as_uri()],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        kb = (OUT / pdf_name).stat().st_size // 1024
        print(f"{src} -> docs/{pdf_name}  ({kb} KB)")

    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
