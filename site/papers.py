"""Paper library page (Chinese only). Data: papers.json, written by the library builder; never edited by hand.

A paper row is [arxiv_id, zh_title, title, note, year, topic_index, flags]; flags: 1 A-share data, 2 testable on
daily or minute bars, 4 needs order-book data, 8 PDF included on the drive.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

SHARE_URL = "https://pan.quark.cn/s/3b972942aeda"
SHARE_CODE = "NuRa"
SHARE_FULL = f"{SHARE_URL}?pwd={SHARE_CODE}"
_F = Path(__file__).resolve().parent / "papers.json"
DATA = json.loads(_F.read_text(encoding="utf-8"))
S, TOPICS, PAPERS = DATA["stats"], DATA["topics"], DATA["papers"]
CHINA = [p for p in PAPERS if p[6] & 1]

TITLE = f"量化策略论文库：{S['n']:,} 篇量化论文，中文目录免费下载"
DESC = (f"{S['n']:,} 篇量化金融论文，配中文标题和一句话内容，按因子、动量、盘口、机器学习、组合等 {len(TOPICS)} 类分好。"
        f"{S['china']} 篇用 A 股数据，{S['pdf']} 篇附 PDF，夸克网盘免费下载。")
KW = ["量化论文", "量化策略 论文 下载", "A股 量化 论文", "因子选股 论文", "量化交易 论文 中文", "机器学习 选股 论文", "高频交易 论文", "arXiv 量化金融"]


def _row(p: list) -> str:
    e = html.escape
    tags = f"{TOPICS[p[5]]} · {p[4]}" + (" · 附 PDF" if p[6] & 8 else "")
    return (f'<li><a href="https://arxiv.org/abs/{e(p[0])}" target="_blank" rel="noopener">{e(p[1])}</a>'
            f'<span>{e(p[3])}</span><small>{tags}</small></li>')


def body(share_button: str) -> str:
    opts = "".join(f'<option value="{i}">{t}（{sum(p[5] == i for p in PAPERS)}）</option>' for i, t in enumerate(TOPICS))
    return f"""<main id="main" class="wrap">
<h1>量化策略论文库</h1>
<p class="answer">{S['n']:,} 篇量化论文，每篇都有中文标题和一句话内容，先看讲了什么再决定读不读。其中 {S['china']} 篇直接用了 A 股数据，{S['pdf']} 篇的 PDF 已经打包到网盘。</p>
<aside class="download-box">
<p><strong>打包下载</strong></p>
<p>分类文件夹、{S['pdf']} 篇 PDF（{S['bytes'] / 1e9:.1f} GB）和一份 Excel 能直接打开的目录。</p>
{share_button}
</aside>
<div class="paper-tools" data-src="papers.json" hidden>
<input class="filter" id="pq" type="search" placeholder="搜标题或内容，比如：动量、换手率、沪深300" aria-label="搜索论文">
<select class="filter" id="pt" aria-label="分类"><option value="">全部分类</option>{opts}</select>
<label><input type="checkbox" id="pa" checked> 用 A 股数据</label>
<label><input type="checkbox" id="pd"> 只用日线或分钟线就能试</label>
<label><input type="checkbox" id="pp"> 附 PDF</label>
</div>
<p id="pc" class="small">用 A 股数据的 {len(CHINA)} 篇</p>
<ul class="papers" id="pl">
{"".join(_row(p) for p in CHINA)}
</ul>
<p><button class="btn ghost" id="pm" type="button" hidden>再看 50 篇</button></p>
<h2>几点说明</h2>
<ul class="notes">
<li>论文来自 arXiv，截至 2026 年 12 月。标题点开就是原文页，都能免费看。</li>
<li>网盘里只放了作者允许转载的（CC BY、CC BY-SA、CC0），其余的目录里有链接。</li>
<li>中文标题、一句话内容和分类由模型根据英文摘要整理，难免有不准的地方，引用前请看原文。发现错的欢迎<a href="https://github.com/insogao/a-stock-quark/issues">告诉我们</a>。</li>
<li>想拿论文里的方法在 A 股上试：<a href="datasets/index.html">免费的日线、分钟线和财报数据</a>可以直接用。</li>
</ul>
</main>"""


def markdown() -> str:
    out = [f"# {TITLE}\n\n{DESC}\n\n网盘下载：{SHARE_FULL}\n\n全部论文（JSON）：papers.json\n\n## 用 A 股数据的论文\n"]
    out += [f"- [{p[1]}](https://arxiv.org/abs/{p[0]})（{TOPICS[p[5]]}，{p[4]}）：{p[3]}" for p in CHINA]
    return "\n".join(out) + "\n"


def write_json(dst: Path) -> None:
    dst.write_bytes(_F.read_bytes())
