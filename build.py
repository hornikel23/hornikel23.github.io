"""Build index.html from template.html and the tested code blocks of the exam cookbook.

The code lives in one place only: the Markdown cookbook in the study vault, whose blocks are
executed against the course datasets. This script copies them verbatim into the page, so the
public page never drifts from the tested code.

Usage: python3 build.py <Klausur-Kochbuch.md>
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent


def main(md_path: str) -> None:
    md = Path(md_path).read_text(encoding="utf-8")
    parts = re.split(r"^### ((?:R|B)\d+)[^\n]*$", md, flags=re.M)
    blocks = {parts[i]: re.findall(r"```python\n(.*?)```", parts[i + 1], re.S)
              for i in range(1, len(parts), 2)}

    page = (HERE / "template.html").read_text(encoding="utf-8")
    used = set()

    def fill(m: re.Match) -> str:
        rid, idx = m.group(1), int(m.group(2))
        used.add((rid, idx))
        code = html.escape(blocks[rid][idx].rstrip("\n"))
        return f'<div class="codebox"><pre><code>{code}</code></pre></div>'

    page = re.sub(r"<!--CODE ((?:R|B)\d+) (\d+)-->", fill, page)
    missing = [(r, i) for r, bl in blocks.items() for i in range(len(bl)) if (r, i) not in used]
    if missing:
        sys.exit(f"code blocks not placed on the page: {missing}")
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(used)} code blocks")


if __name__ == "__main__":
    main(sys.argv[1])
