"""Build index.html from template.html and the tested exam cookbook (Markdown).

The code lives in one place only: the Markdown cookbook in the study vault, whose blocks are
executed against the course datasets. This script copies them verbatim into the page, so the
public page never drifts from the tested code.

- `### R<n>` sections: toolbox recipes. Their code blocks fill the `<!--CODE R<n> <i>-->` slots.
- `### K<n>` sections: task cards. Rendered whole from Markdown (first line "Stichworte: ..."),
  listed in the task table (`<!--TASKLIST-->`) and as header chips (`<!--CHIPS-->`).

Usage (needs the `markdown` package, e.g. the study-vault-tools venv):
    python build.py <Klausur-Kochbuch.md>
"""
import html
import re
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).parent


def sections(md: str) -> dict[str, tuple[str, str]]:
    parts = re.split(r"^### ((?:R|K)\d+) ?([^\n]*)$", md, flags=re.M)
    out = {}
    for i in range(1, len(parts), 3):
        body = parts[i + 2]
        body = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]   # stop at the next chapter
        out[parts[i]] = (parts[i + 1].strip(), body)
    return out


def boxed(body_html: str, label: str, cls: str) -> str:
    """<p><strong>Label</strong></p> + following list -> coloured box."""
    pat = re.compile(rf"<p><strong>{label}</strong></p>\s*(<ul>.*?</ul>)", re.S)
    return pat.sub(rf'<div class="box {cls}"><b class="t">{label}</b>\1</div>', body_html)


def card(cid: str, title: str, body: str) -> tuple[str, str, str]:
    m = re.match(r"\s*Stichworte:\s*([^\n]+)\n", body)
    keys = m.group(1).strip() if m else ""
    if m:
        body = body[m.end():]
    body = re.sub(r"==([^=\n]+)==", r"<mark>\1</mark>", body)
    h = markdown.markdown(body, extensions=["fenced_code"])
    h = h.replace("<pre>", '<div class="codebox"><pre>').replace("</pre>", "</pre></div>")
    h = boxed(h, "Typ-Check", "typ")
    h = boxed(h, "Antwort", "say")
    h = re.sub(r"<p><strong>Achtung:</strong>\s*(.*?)</p>",
               r'<div class="box warn"><b class="t">Achtung</b>\1</div>', h, flags=re.S)
    section = (f'<section class="card recipe kcard" id="{cid}" data-k="{html.escape(keys)}">\n'
               f'  <div class="rhead"><span class="rid k">{cid}</span><h3>{html.escape(title)}</h3></div>\n'
               f'{h}\n</section>\n')
    row = (f'<tr class="gl"><td>{html.escape(keys)}</td>'
           f'<td><a href="#{cid}"><b>{cid}</b> {html.escape(title)}</a></td></tr>')
    chip = f'<a href="#{cid}" class="k">{cid} {html.escape(title.split(":")[0])}</a>'
    return section, row, chip


def main(md_path: str) -> None:
    secs = sections(Path(md_path).read_text(encoding="utf-8"))
    page = (HERE / "template.html").read_text(encoding="utf-8")

    blocks = {k: re.findall(r"```python\n(.*?)```", b, re.S) for k, (_, b) in secs.items()
              if k.startswith("R")}
    used = set()

    def fill(m: re.Match) -> str:
        rid, idx = m.group(1), int(m.group(2))
        used.add((rid, idx))
        code = html.escape(blocks[rid][idx].rstrip("\n"))
        return f'<div class="codebox"><pre><code>{code}</code></pre></div>'

    page = re.sub(r"<!--CODE (R\d+) (\d+)-->", fill, page)
    missing = [(r, i) for r, bl in blocks.items() for i in range(len(bl)) if (r, i) not in used]
    if missing:
        sys.exit(f"code blocks not placed on the page: {missing}")

    cards = [card(k, *secs[k]) for k in sorted((k for k in secs if k.startswith("K")),
                                                 key=lambda k: int(k[1:]))]
    page = page.replace("<!--CARDS-->", "\n".join(c[0] for c in cards))
    page = page.replace("<!--TASKLIST-->", "\n".join(c[1] for c in cards))
    page = page.replace("<!--CHIPS-->", "".join(c[2] for c in cards))
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(used)} recipe blocks, {len(cards)} task cards")


if __name__ == "__main__":
    main(sys.argv[1])
