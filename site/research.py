"""Research articles: research/*.md -> docs/research/*.html (Chinese only).

Front matter is `key: value` lines between two `---` lines: title, desc, date, cover, script, paper, paper_url, data
(data = comma-separated path prefixes). Body supports ## headings, paragraphs, - lists, | tables |, ![alt](img), ``` code.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "research"


def load() -> list[dict]:
    out = []
    for p in sorted(ROOT.glob("*.md")):
        _, head, body = p.read_text("utf-8").replace("\r\n", "\n").split("---\n", 2)
        a = dict(re.split(r":\s*", ln, maxsplit=1) for ln in head.strip().split("\n"))
        missing = {"title", "desc", "date", "cover", "script", "paper", "paper_url", "data"} - a.keys()
        if missing:
            raise SystemExit(f"{p.name}: missing {sorted(missing)}")
        for f in (a["cover"], a["script"]):
            if not (ROOT / f).exists():
                raise SystemExit(f"{p.name}: {f} not found")
        out.append(a | {"slug": p.stem, "body": body.strip()})
    return sorted(out, key=lambda a: a["date"], reverse=True)


def render(body: str, inline) -> str:
    out = []
    for block in re.split(r"\n\s*\n(?=(?:[^`]*```[^`]*```)*[^`]*$)", body):
        b = block.strip("\n")
        lines = b.split("\n")
        if b.startswith("```"):
            out.append(f"<pre><code>{html.escape(chr(10).join(lines[1:-1]))}</code></pre>")
        elif b.startswith("## "):
            out.append(f"<h2>{inline(lines[0][3:])}</h2>")
            if lines[1:]:
                out.append(render("\n".join(lines[1:]), inline))
        elif m := re.fullmatch(r"!\[(.*?)\]\(([\w.-]+)\)", b):
            out.append(f'<img class="fig" src="{m[2]}" alt="{html.escape(m[1], quote=True)}">')
        elif all(x.startswith("- ") for x in lines):
            out.append("<ul>" + "".join(f"<li>{inline(x[2:])}</li>" for x in lines) + "</ul>")
        elif all(x.startswith("|") for x in lines):
            rows = [[c.strip() for c in x.strip("|").split("|")] for x in lines if not re.fullmatch(r"[|\s:-]+", x)]
            tr = lambda r, t: "<tr>" + "".join(f"<{t}>{inline(c)}</{t}>" for c in r) + "</tr>"
            out.append('<div class="table-wrap"><table><thead>' + tr(rows[0], "th") + "</thead><tbody>"
                       + "".join(tr(r, "td") for r in rows[1:]) + "</tbody></table></div>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)


def article(a: dict, inline, share: str, repo: str, icon: str) -> str:
    code = f"{repo}/blob/main/research/{a['script']}"
    data = "、".join(f"<code>{html.escape(x.strip())}</code>" for x in a["data"].split(","))
    return f"""<main id="main"><article class="wrap post">
<p class="kicker"><a href="index.html">A 股实测</a> · {a['date']}</p>
<h1>{inline(a['title'])}</h1>
{render(a['body'], inline)}
<aside class="post-end">
<h2>自己跑一遍</h2>
<p>代码：<a href="{code}" target="_blank" rel="noopener">{a['script']}</a>。要下的数据：{data}。</p>
<p>论文：<a href="{a['paper_url']}" target="_blank" rel="noopener">{inline(a['paper'])}</a></p>
<p class="actions"><a class="btn btn-big" href="{share}" target="_blank" rel="noopener noreferrer">免费下载数据</a>
<a class="btn ghost" href="{repo}" target="_blank" rel="noopener">{icon} 去 GitHub 点个 Star</a></p>
<p class="small">历史结果，不代表以后也这样。</p>
</aside>
</article></main>"""


def index(arts: list[dict], inline) -> str:
    cards = "".join(f'<a class="post-card" href="{a["slug"]}.html"><img src="{a["cover"]}" alt="" loading="lazy">'
                    f'<div><small>{a["date"]}</small><b>{inline(a["title"])}</b><span>{inline(a["desc"])}</span></div></a>' for a in arts)
    return f"""<main id="main"><section class="wrap">
<h1>A 股实测</h1>
<p class="answer">股民常说的话，论文里的结论，拿 A 股数据跑一遍。代码和数据都公开，不信可以自己跑。</p>
<div class="post-list">{cards}</div>
</section></main>"""
