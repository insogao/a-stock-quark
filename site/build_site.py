#!/usr/bin/env python3
"""Build the static a-stock-quark website into docs/ for GitHub Pages.

Inputs : a manifest.json from the v2 publisher, which owns every count, size and
         date range shown on the site.
Outputs: plain HTML + CSS + a tiny vanilla JS table filter, sitemap.xml and
         robots.txt. Chinese pages live at the site root, English under /en/.

Usage:
    python site/build_site.py <path/to/manifest.json>
    python site/build_site.py <path/to/manifest.json> --base-url https://example.com/
    python site/build_site.py <path/to/manifest.json> --out-dir docs

Re-runnable: the daily publish can call it with the newest manifest after the
tree is updated. It never reads the data tree and never writes parquet or
manifest files into the repository.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

# Keep the repository tree free of compiled bytecode caches (they embed local
# absolute paths and would show up in the public scan).
sys.dont_write_bytecode = True

from content_market import MARKET_DATASETS
from content_pages import (AI_AGENTS, FAQ, HOME, L2, QUALITY, UI)
from content_reference import REFERENCE_DATASETS
from mdrender import html_to_md

# ---------------------------------------------------------------------------
# The only place the public root is configured. Pass --base-url to override.
# ---------------------------------------------------------------------------
SITE_URL = "https://insogao.github.io/a-stock-quark"

SHARE_URL = "https://pan.quark.cn/s/751796d2385a"
SHARE_CODE = "b9dp"
L2_SHARE_URL = "https://pan.quark.cn/s/fb9b51845360"
L2_SHARE_CODE = "dZqV"
REPO_URL = "https://github.com/insogao/a-stock-quark"
TITLE_SUFFIX = "a-stock-quark"
TODAY = date.today().isoformat()

DATASETS = MARKET_DATASETS + REFERENCE_DATASETS

UPDATE_SHORT = {
    "stock-1m": ("每交易日", "Daily"),
    "stock-1d": ("每交易日", "Daily"),
    "adj-factor": ("除权日", "Ex-dates"),
    "index-1d": ("随发布", "Per release"),
    "index-1m": ("随发布", "Per release"),
    "trade-calendar": ("随发布", "Per release"),
    "securities-master": ("随发布", "Per release"),
    "name-history": ("随发布", "Per release"),
    "st-history": ("随发布", "Per release"),
    "price-limits": ("随发布", "Per release"),
    "share-capital": ("随发布", "Per release"),
    "share-capital-daily": ("随发布", "Per release"),
    "bse-code-map": ("随发布", "Per release"),
    "suspensions": ("随发布", "Per release"),
    "stock-1m-gaps": ("随发布", "Per release"),
    "sw-member-2014": ("已冻结", "Frozen"),
    "sw-member-2021": ("随发布", "Per release"),
    "chip-distribution": ("随发布", "Per release"),
    "share-unlock": ("随发布", "Per release"),
    "shareholder-trades": ("随发布", "Per release"),
}

INDEX_INFO = [
    ("000001.SH", ("上证指数", "SSE Composite"), ("2005-01-04", "2026-12-11")),
    ("000300.SH", ("沪深 300", "CSI 300"), ("2005-01-04", "2026-12-11")),
    ("000688.SH", ("科创 50", "STAR 50"), ("2020-01-02", "2026-12-11")),
    ("000852.SH", ("中证 1000", "CSI 1000"), ("2005-01-04", "2026-12-11")),
    ("000905.SH", ("中证 500", "CSI 500"), ("2005-01-04", "2026-12-11")),
    ("399001.SZ", ("深证成指", "SZSE Component"), ("2005-01-04", "2026-12-11")),
    ("399006.SZ", ("创业板指", "ChiNext"), ("2010-06-01", "2026-12-11")),
    ("399303.SZ", ("国证 2000", "CNI 2000"), ("2010-01-04", "2026-12-11")),
    ("932000.CSI", ("中证 2000", "CSI 2000"), ("2015-01-05", "2026-12-11")),
]


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------
def md_inline(text: str) -> str:
    """Escape and render the tiny markdown subset used in the copy."""
    out = html.escape(str(text), quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    return out


def plain(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[`*]", "", str(text))).strip()


def fmt_int(n: int | float | None) -> str:
    return f"{int(n or 0):,}"


def fmt_size(num_bytes: int | float | None) -> str:
    b = float(num_bytes or 0)
    if b >= 1e9:
        return f"{b / 1e9:.2f} GB"
    if b >= 1e6:
        return f"{b / 1e6:.1f} MB"
    if b >= 1e3:
        return f"{b / 1e3:.1f} KB"
    return f"{int(b)} B"


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def page_url(rel: str) -> str:
    if rel.endswith("index.html"):
        rel = rel[: -len("index.html")]
    return f"{_BASE}/{rel}"


def rel_prefix(zh_rel: str, lang: str) -> str:
    full = ("en/" if lang == "en" else "") + zh_rel
    return "../" * full.count("/")


def table(headers: list[str], rows: list[list[str]], cls: str = "") -> str:
    head = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows
    )
    return (
        f'<div class="table-wrap"><table class="{cls}">'
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


# ---------------------------------------------------------------------------
# manifest aggregation
# ---------------------------------------------------------------------------
def matches(ds: dict, path: str) -> bool:
    if ds.get("exact"):
        return path == ds["exact"]
    return path.startswith(ds["prefix"])


def aggregate(ds: dict, files: list[dict]) -> dict:
    rows = [f for f in files if matches(ds, f["path"])]
    total_rows = sum(int(f.get("rows") or 0) for f in rows)
    total_bytes = sum(int(f.get("size") or 0) for f in rows)
    mins = [f["min_date"] for f in rows if f.get("min_date")]
    maxs = [f["max_date"] for f in rows if f.get("max_date")]
    if mins and maxs:
        start, end = min(mins), max(maxs)
    elif ds.get("range_hint"):
        start, end = ds["range_hint"]
    else:
        start, end = None, None
    sealed = sum(1 for f in rows if f.get("state") == "sealed")
    opened = sum(1 for f in rows if f.get("state") == "open")
    years = defaultdict(lambda: {"files": 0, "rows": 0, "bytes": 0,
                                 "min": None, "max": None})
    by_name = {}
    for f in rows:
        by_name[Path(f["path"]).name] = f
        m = re.search(r"/(\d{4})(?=/|\.)", f["path"])
        if m:
            g = years[m.group(1)]
            g["files"] += 1
            g["rows"] += int(f.get("rows") or 0)
            g["bytes"] += int(f.get("size") or 0)
            if f.get("min_date"):
                g["min"] = min(g["min"], f["min_date"]) if g["min"] else f["min_date"]
            if f.get("max_date"):
                g["max"] = max(g["max"], f["max_date"]) if g["max"] else f["max_date"]
    return {
        "files": len(rows), "rows": total_rows, "bytes": total_bytes,
        "start": start, "end": end, "sealed": sealed, "open": opened,
        "years": dict(years), "by_name": by_name, "items": rows,
    }


# ---------------------------------------------------------------------------
# page shell
# ---------------------------------------------------------------------------
def page_shell(*, lang: str, zh_rel: str, title: str, desc: str, body: str,
               jsonld: dict | None = None, keywords: list[str] | None = None,
               current: str = "") -> str:
    u = UI[lang]
    prefix = rel_prefix(zh_rel, lang)
    root = "en/" if lang == "en" else ""
    md_name = re.sub(r"\.html$", ".md", zh_rel.rsplit("/", 1)[-1])
    zh_url = page_url(zh_rel)
    en_url = page_url("en/" + zh_rel)
    canonical = page_url(root + zh_rel)
    nav = [
        ("home", u["nav_home"], "index.html"),
        ("datasets", u["nav_datasets"], "datasets/index.html"),
        ("l2", u["nav_l2"], "l2-trial.html"),
        ("quality", u["nav_quality"], "quality.html"),
        ("faq", u["nav_faq"], "faq.html"),
        ("agents", u["nav_agents"], "ai-agents.html"),
    ]
    nav_html = "".join(
        f'<a href="{prefix}{root}{href}"'
        + (' aria-current="page"' if key == current else "")
        + f">{label}</a>"
        for key, label, href in nav
    )
    full_title = title if title.endswith(TITLE_SUFFIX) else f"{title} | {TITLE_SUFFIX}"
    kw = ""
    if keywords:
        kw = f'<meta name="keywords" content="{html.escape(", ".join(keywords), quote=True)}">\n'
    ld = ""
    if jsonld is not None:
        ld = ('<script type="application/ld+json">'
              + json.dumps(jsonld, ensure_ascii=False, separators=(",", ":"))
              + "</script>\n")
    return f"""<!doctype html>
<html lang="{'zh-CN' if lang == 'zh' else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(plain(desc), quote=True)}">
{kw}<link rel="canonical" href="{canonical}">
<link rel="alternate" type="text/markdown" href="{md_name}">
<link rel="alternate" hreflang="zh-CN" href="{zh_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{zh_url}">
<meta property="og:site_name" content="a-stock-quark">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(full_title, quote=True)}">
<meta property="og:description" content="{html.escape(plain(desc), quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{'zh_CN' if lang == 'zh' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'zh' else 'zh_CN'}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0b4f5c">
<link rel="stylesheet" href="{prefix}assets/site.css">
{ld}</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{prefix}{root}index.html">a-stock-quark<span>.</span></a>
<nav class="nav" aria-label="primary">{nav_html}<a class="lang" href="{prefix}{'en/' if lang == 'zh' else ''}{zh_rel}">{u['lang_switch']}</a></nav>
</div></header>
{body}
<footer class="site-foot"><div class="wrap">
<p><strong>a-stock-quark</strong> — {md_inline(u['footer_note'])}</p>
<p class="meta">{u['data_through']}: {_SPAN[1]} · {u['built']}: {_BUILT} · {u['manifest']}: <code>{html.escape(_VERSION)}</code> ·
<a href="{prefix}{root}ai-agents.html">{u['nav_agents']}</a> ·
<a href="{REPO_URL}" rel="noopener">{u['footer_links']}</a> ·
<a href="{prefix}{root}quality.html">{u['nav_quality']}</a> ·
<a href="{prefix}{root}faq.html">{u['nav_faq']}</a> ·
<a href="{prefix}llms.txt">llms.txt</a></p>
</div></footer>
</body>
</html>
"""


def download_box(lang: str) -> str:
    u = UI[lang]
    return f"""<aside class="download-box">
<p><strong>{u['download_title']}</strong></p>
<p>{md_inline(u['download_body'])}</p>
<p class="dl-row"><a class="btn" href="{SHARE_URL}" target="_blank" rel="noopener noreferrer">{u['download_link']}</a>
<span class="code-pill">{u['download_code']} <b>{SHARE_CODE}</b></span></p>
<p class="small"><code>manifest.json</code> · <code>stock/</code> · <code>index/</code> · <code>reference/</code></p>
</aside>"""


def code_block(code: str) -> str:
    return f'<pre><code>{html.escape(code)}</code></pre>'


def answer_html(lang: str, text: str) -> str:
    return f'<p class="answer">{md_inline(text)}</p>'


# ---------------------------------------------------------------------------
# home
# ---------------------------------------------------------------------------
def build_home(stats: dict, lang: str) -> str:
    u, h = UI[lang], HOME[lang]
    tpl = {"files": fmt_int(stats["files"]), "gb": fmt_size(stats["bytes"])[: -3],
           "rows": fmt_int(stats["rows"]), "start": stats["start"],
           "end": stats["end"]}
    cards = "".join(
        f'<div class="stat"><span>{md_inline(label)}</span>'
        f'<b>{md_inline(value.format(**tpl))}</b>'
        f'<small>{md_inline(note.format(**tpl))}</small></div>'
        for label, value, note in h["stats"]
    )
    trust = "".join(f"<li>{md_inline(item.format(**tpl))}</li>" for item in h["trust"])
    chips = "".join(
        f'<div class="chip"><b>{md_inline(a)}</b><span>{md_inline(b)}</span><small>{md_inline(c)}</small></div>'
        for a, b, c in h["chips"]
    )
    notes = "".join(f"<li>{md_inline(n.format(**tpl))}</li>" for n in h["notes"])
    prefix = rel_prefix("index.html", lang)
    root = "en/" if lang == "en" else ""
    body = f"""<main id="main">
<section class="wrap hero">
<p class="kicker">{tpl['start']} → {tpl['end']} · {tpl['files']} {'个文件' if lang == 'zh' else 'files'} · {tpl['gb']} GB</p>
<h1>{md_inline(h['h1'])}</h1>
{answer_html(lang, h['answer'].format(**tpl))}
<p class="lede">{md_inline(h['lede'].format(**tpl))}</p>
<p class="actions"><a class="btn" href="{SHARE_URL}" target="_blank" rel="noopener noreferrer">{UI[lang]['download_link']}</a>
<a class="btn ghost" href="{prefix}{root}datasets/index.html">{u['datasets_link']}</a></p>
</section>
<section class="wrap"><div class="stats">{cards}</div></section>
<section class="wrap cols">
<div class="panel">
<h2>{u['quickstart_title']}</h2>
<p>{md_inline(u['quickstart_note'])}</p>
{code_block(h['quickstart'])}
</div>
{download_box(lang)}
</section>
<section class="wrap panel">
<h2>{u['trust_title']}</h2>
<ul class="checklist">{trust}</ul>
<p class="small">{md_inline(u['seo_note'])}</p>
</section>
<section class="wrap">
<h2>{md_inline(h['chips_title'])}</h2>
<div class="chips">{chips}</div>
</section>
<section class="wrap panel">
<h2>{md_inline(h['notes_title'])}</h2>
<ul class="notes">{notes}</ul>
</section>
<section class="wrap cta">
<a class="btn" href="{prefix}{root}l2-trial.html">{md_inline(h['cta_l2'])}</a>
<a class="btn ghost" href="{prefix}{root}quality.html">{md_inline(h['cta_quality'])}</a>
<a class="btn ghost" href="{prefix}{root}faq.html">{md_inline(h['cta_faq'])}</a>
</section>
</main>"""
    return body


# ---------------------------------------------------------------------------
# dataset index
# ---------------------------------------------------------------------------
def build_dataset_index(aggs: dict, lang: str, stats: dict) -> str:
    u = UI[lang]
    prefix = rel_prefix("datasets/index.html", lang)
    root = "en/" if lang == "en" else ""
    tpl = {"n": len(DATASETS), "files": fmt_int(stats["files"]),
           "gb": fmt_size(stats["bytes"])[: -3], "start": stats["start"],
           "end": stats["end"]}
    trs = []
    for ds in DATASETS:
        a = aggs[ds["id"]]
        meta = ds[lang]
        short = UPDATE_SHORT.get(ds["id"], ("随发布", "Per release"))[0 if lang == "zh" else 1]
        rng = f"{a['start']} .. {a['end']}" if a["start"] and a["end"] else u["no_range"]
        search = " ".join([meta["name"], ds["path"], " ".join(meta["kw"]), ds["id"]]).lower()
        cells = [
            f'<a href="{ds["id"]}.html">{md_inline(meta["name"])}</a>',
            f"<code>{html.escape(ds['path'])}</code>",
            html.escape(rng),
            f'<span class="num">{fmt_int(a["rows"])}</span>',
            f'<span class="num">{fmt_int(a["files"])}</span>',
            html.escape(short),
            f'<a href="{ds["id"]}.html">{u["table_detail"]}</a>',
        ]
        trs.append(f'<tr data-search="{html.escape(search, quote=True)}">' +
                   "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="{prefix}{root}index.html">{u['home']}</a> / <span>{u['nav_datasets']}</span></nav>
<h1>{u['datasets_title']}</h1>
{answer_html(lang, u['datasets_answer'].format(**tpl))}
<p class="lede">{md_inline(u['datasets_body'])}</p>
<label class="filter-label" for="ds-filter">{u['filters']}</label>
<input id="ds-filter" class="filter" type="search" autocomplete="off" placeholder="{u['filters']}">
<p id="ds-count" class="small" data-template="{html.escape(u['filter_count'], quote=True)}" data-total="{len(DATASETS)}">{u['filter_count'].format(n=len(DATASETS), total=len(DATASETS))}</p>
<div class="table-wrap"><table id="ds-table" class="ds-table">
<thead><tr><th>{u['table_dataset']}</th><th>{u['table_path']}</th><th>{u['table_range']}</th><th class="num">{u['table_rows']}</th><th class="num">{u['table_files']}</th><th>{u['table_update']}</th><th>{u['table_detail']}</th></tr></thead>
<tbody>{''.join(trs)}</tbody>
</table></div>
</main>"""


# ---------------------------------------------------------------------------
# dataset page
# ---------------------------------------------------------------------------
def coverage_table(ds: dict, a: dict, lang: str) -> str:
    u = UI[lang]
    if ds["coverage"] == "index":
        rows = []
        for code, names, rng in INDEX_INFO:
            f = a["by_name"].get(f"{code}.parquet")
            if not f:
                continue
            rows.append([f"<code>{code}</code>", md_inline(names[0 if lang == "zh" else 1]),
                         fmt_int(f.get("rows")), f"{rng[0]} .. {rng[1]}",
                         html.escape(f.get("state", ""))])
        return table([u["table_dataset"], u["index_name"], u["table_rows_n"],
                      u["table_dates"], u["state"]], rows, "coverage")
    if ds["coverage"] == "years":
        rows = []
        for year in sorted(a["years"]):
            g = a["years"][year]
            dates = f"{g['min']} .. {g['max']}" if g["min"] and g["max"] else "—"
            rows.append([year, fmt_int(g["files"]), fmt_int(g["rows"]),
                         fmt_size(g["bytes"]), dates])
        return table([u["table_year"], u["table_files_n"], u["table_rows_n"],
                      u["table_size"], u["table_dates"]], rows, "coverage")
    rows = [[f"<code>{html.escape(f['path'])}</code>", fmt_int(f.get("rows")),
             fmt_size(f.get("size")), html.escape(f.get("state", ""))]
            for f in a["items"]]
    return table([u["table_path"], u["table_rows_n"], u["table_size"], u["state"]], rows, "coverage")


def build_dataset_page(ds: dict, a: dict, lang: str) -> tuple[str, dict]:
    u = UI[lang]
    meta = ds[lang]
    rng = f"{a['start']} .. {a['end']}" if a["start"] and a["end"] else u["no_range"]
    note = ds.get("range_note")
    facts = [
        (u["files"], fmt_int(a["files"])),
        (u["rows"], fmt_int(a["rows"])),
        (u["size"], fmt_size(a["bytes"])),
        (u["range"], rng),
        (u["state"], f"{fmt_int(a['sealed'])} sealed / {fmt_int(a['open'])} open"),
    ]
    fact_html = "".join(f'<div><span>{k}</span><b>{md_inline(v)}</b></div>' for k, v in facts)
    notes = ""
    if note:
        notes = f'<p class="small">{md_inline(note[lang])}</p>'
    caveats = "".join(f"<li>{md_inline(c)}</li>" for c in ds["caveats"][lang])
    schema_rows = []
    for col in ds["schema"]:
        schema_rows.append([
            f"<code>{html.escape(col['n'])}</code>",
            f"<code>{html.escape(col['t'])}</code>",
            md_inline(col["uz"] if lang == "zh" else col["ue"]),
            md_inline(col["nz"] if lang == "zh" else col["ne"]),
        ])
    schema_html = table([u["table_col"], u["table_type"], u["table_unit"], u["table_note"]],
                        schema_rows, "schema")
    prefix = rel_prefix(f"datasets/{ds['id']}.html", lang)
    root = "en/" if lang == "en" else ""
    upd = UPDATE_SHORT.get(ds["id"], ("随发布", "Per release"))[0 if lang == "zh" else 1]
    if a["start"] and a["end"]:
        if lang == "zh":
            ans = (f"{meta['name']}：`{ds['path']}`，覆盖 {a['start']} 至 {a['end']}，"
                   f"共 {fmt_int(a['files'])} 个文件、{fmt_int(a['rows'])} 行、{fmt_size(a['bytes'])}；"
                   f"免费下载在夸克网盘 v2 分享（提取码 {SHARE_CODE}），{upd}更新。")
        else:
            ans = (f"{meta['name']} at `{ds['path']}` covers {a['start']} to {a['end']}: "
                   f"{fmt_int(a['files'])} files, {fmt_int(a['rows'])} rows, {fmt_size(a['bytes'])}. "
                   f"Free download from the v2 public share on Quark Drive (passcode {SHARE_CODE}); "
                   f"updated {upd.lower()}.")
    else:
        if lang == "zh":
            ans = (f"{meta['name']}：`{ds['path']}`，共 {fmt_int(a['files'])} 个文件、"
                   f"{fmt_int(a['rows'])} 行、{fmt_size(a['bytes'])}；免费下载在夸克网盘 v2 分享"
                   f"（提取码 {SHARE_CODE}），{upd}更新。")
        else:
            ans = (f"{meta['name']} at `{ds['path']}`: {fmt_int(a['files'])} files, "
                   f"{fmt_int(a['rows'])} rows, {fmt_size(a['bytes'])}. Free download from the v2 "
                   f"public share on Quark Drive (passcode {SHARE_CODE}); updated {upd.lower()}.")
    cov_title = {
        "years": u["coverage_title"],
        "index": u["coverage_index"],
        "file": u["coverage_file"],
    }.get(ds["coverage"], u["coverage_title"])
    body = f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="{prefix}{root}index.html">{u['home']}</a> /
<a href="{prefix}{root}datasets/index.html">{u['nav_datasets']}</a> / <span>{md_inline(meta['name'])}</span></nav>
<p class="kicker">{html.escape(ds['path'])}</p>
<h1>{md_inline(meta['name'])}</h1>
{answer_html(lang, ans)}
<p class="lede">{md_inline(meta['intro'])}</p>
<div class="facts">{fact_html}</div>
{notes}
{download_box(lang)}
<h2>{u['schema_title']}</h2>
{schema_html}
<h2>{cov_title}</h2>
{coverage_table(ds, a, lang)}
<h2>{u['caveats_title']}</h2>
<ul class="notes">{caveats}</ul>
<h2>{u['example_title']}</h2>
{code_block(ds['example'])}
<p class="small"><a href="{prefix}{root}datasets/index.html">{u['back_index']}</a></p>
<h2>{u['related']}</h2>
<ul class="links">
<li><a href="{prefix}{root}quality.html">{u['related_quality']}</a></li>
<li><a href="{prefix}{root}faq.html">{u['related_faq']}</a></li>
</ul>
</main>"""
    start = a["start"]
    end = a["end"]
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": meta["name"],
        "description": plain(meta["desc"]),
        "url": page_url(("en/" if lang == "en" else "") + f"datasets/{ds['id']}.html"),
        "isAccessibleForFree": True,
        "license": "Free for research and education; no warranty. " + REPO_URL,
        "creator": {"@type": "Organization", "name": "a-stock-quark", "url": REPO_URL},
        "keywords": meta["kw"],
        "spatialCoverage": {"@type": "Place", "name": "China A-share market"},
        "distribution": [{
            "@type": "DataDownload",
            "name": ds["path"],
            "contentUrl": SHARE_URL,
            "encodingFormat": "application/vnd.apache.parquet",
            "contentSize": f"{a['bytes']} bytes",
        }],
    }
    if start and end:
        jsonld["temporalCoverage"] = f"{start}/{end}"
    else:
        jsonld["temporalCoverage"] = f"{_SPAN[0]}/{_SPAN[1]}"
    return body, jsonld


# ---------------------------------------------------------------------------
# quality + faq
# ---------------------------------------------------------------------------
def build_quality(lang: str, stats: dict) -> str:
    q = QUALITY[lang]
    u = UI[lang]
    prefix = rel_prefix("quality.html", lang)
    root = "en/" if lang == "en" else ""
    s = q["sections"]
    qa_html = table(q["qa_table_head"], [[md_inline(c) for c in row] for row in q["qa_rows"]], "qa")
    internal_rows = [[md_inline(c) for c in row] for row in q["internal_rows"]]
    internal_html = table([q["qa_table_head"][0], q["qa_table_head"][2]], internal_rows, "qa")
    changelog = "".join(
        f'<li><b>{html.escape(d)}</b> — {md_inline(text)}</li>' for d, text in q["changelog_items"]
    )
    body = f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="{prefix}{root}index.html">{u['home']}</a> / <span>{u['nav_quality']}</span></nav>
<h1>{q['h1']}</h1>
{answer_html(lang, q['answer'])}
<p class="lede">{md_inline(q['lede'])}</p>
<div class="facts">
<div><span>{q['state_note']}</span><b><code>{html.escape(_VERSION)}</code></b></div>
<div><span>{u['files']}</span><b>{fmt_int(stats['files'])}</b></div>
<div><span>{u['rows']}</span><b>{fmt_int(stats['rows'])}</b></div>
<div><span>{u['size']}</span><b>{fmt_size(stats['bytes'])}</b></div>
<div><span>{u['range']}</span><b>{stats['start']} .. {stats['end']}</b></div>
</div>
<h2>{s['hash']}</h2>
<p>{md_inline(s['hash_body'])}</p>
<h2>{s['qa']}</h2>
<p>{md_inline(s['qa_body'])}</p>
{qa_html}
<h2>{s['internal']}</h2>
<p>{md_inline(s['internal_body'])}</p>
{internal_html}
<h2>{s['ts']}</h2>
<p>{md_inline(s['ts_body'])}</p>
<h2>{s['holdout']}</h2>
<p>{md_inline(s['holdout_body'])}</p>
<h2>{s['limits']}</h2>
<p>{md_inline(s['limits_body'])}</p>
<h2>{s['changelog']}</h2>
<ul class="notes">{changelog}</ul>
</main>"""
    return body


def build_faq(lang: str) -> str:
    f = FAQ[lang]
    u = UI[lang]
    prefix = rel_prefix("faq.html", lang)
    root = "en/" if lang == "en" else ""
    items = "".join(
        f"<details><summary>{md_inline(q)}</summary><div>{md_inline(a)}</div></details>"
        for q, a in f["items"]
    )
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="{prefix}{root}index.html">{u['home']}</a> / <span>{u['nav_faq']}</span></nav>
<h1>{f['h1']}</h1>
{answer_html(lang, f['answer'])}
<p class="lede">{md_inline(f['lede'])}</p>
<div class="faq">{items}</div>
</main>"""


# ---------------------------------------------------------------------------
# Level-2 trial
# ---------------------------------------------------------------------------
def l2_download_box(lang: str) -> str:
    u = UI[lang]
    return f"""<aside class="download-box">
<p><strong>{u['l2_download_title']}</strong></p>
<p>{md_inline(u['l2_download_body'])}</p>
<p class="dl-row"><a class="btn" href="{L2_SHARE_URL}" target="_blank" rel="noopener noreferrer">{u['l2_download_link']}</a>
<span class="code-pill">{u['l2_passcode']} <b>{L2_SHARE_CODE}</b></span></p>
<p class="small"><code>202609/</code> · <code>202610/</code> · <code>202611/</code> · CSV + Parquet</p>
</aside>"""


def build_l2(lang: str) -> str:
    p = L2[lang]
    u = UI[lang]
    prefix = rel_prefix("l2-trial.html", lang)
    root = "en/" if lang == "en" else ""
    facts = "".join(
        f'<div><span>{md_inline(k)}</span><b>{md_inline(v)}</b></div>' for k, v in p["facts"]
    )
    formats = table(
        [u["l2_table_format"], u["l2_table_months"], u["l2_table_universe"], u["l2_table_layout"]],
        [[md_inline(c) for c in row] for row in p["formats"]], "l2-formats")
    contents = table(
        [u["l2_table_kind"], u["l2_table_desc"]],
        [[md_inline(c) for c in row] for row in p["contents"]], "l2-contents")
    units = "".join(f"<li>{md_inline(item)}</li>" for item in p["units"])
    months_rows = [
        [f"<code>{html.escape(m)}</code>", d, s] for m, d, s in p["months"]
    ]
    months_rows.append([
        f"<strong>{md_inline(p['months_total'][0])}</strong>",
        f"<strong>{md_inline(p['months_total'][1])}</strong>",
        md_inline(p["months_total"][2]),
    ])
    months = table([u["l2_table_month"], u["l2_table_days"], u["l2_table_status"]],
                   months_rows, "l2-months")
    check_full = table([md_inline(h) for h in u["l2_check_head"]],
                       [[md_inline(c) for c in row] for row in p["check_rows"]], "l2-check")
    caveats = "".join(f"<li>{md_inline(c)}</li>" for c in p["caveats"])
    body = f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="{prefix}{root}index.html">{u['home']}</a> / <span>{u['nav_l2']}</span></nav>
<p class="kicker">{md_inline(p['badge'])}</p>
<h1>{md_inline(p['h1'])}</h1>
{answer_html(lang, p['answer'])}
<p class="lede">{md_inline(p['lede'])}</p>
<div class="facts">{facts}</div>
{l2_download_box(lang)}
<h2>{u['l2_formats']}</h2>
<p>{md_inline(p['formats_intro'])}</p>
{formats}
<h2>{u['l2_months']}</h2>
{months}
<h2>{u['l2_contents']}</h2>
<p>{md_inline(p['contents_intro'])}</p>
{contents}
<h2>{u['l2_units']}</h2>
<ul class="notes">{units}</ul>
<h2>{u['l2_check']}</h2>
<p>{md_inline(p['check_intro'])}</p>
{check_full}
<p class="small">{md_inline(p['check_note'])}</p>
<h2>{u['l2_caveats']}</h2>
<ul class="notes">{caveats}</ul>
<p>{md_inline(p['closing'])}</p>
<h2>{u['related']}</h2>
<ul class="links">
<li><a href="{prefix}{root}quality.html">{u['related_quality']}</a></li>
<li><a href="{prefix}{root}datasets/stock-1m.html">{md_inline('1m' if lang == 'zh' else '1-minute bars')}</a></li>
<li><a href="{prefix}{root}faq.html">{u['related_faq']}</a></li>
</ul>
</main>"""
    return body


def l2_jsonld(lang: str) -> dict:
    p = L2[lang]
    return {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": p["h1"],
        "description": plain(p["desc"]),
        "url": page_url(("en/" if lang == "en" else "") + "l2-trial.html"),
        "isAccessibleForFree": True,
        "license": "Trial release, free for research and education; no warranty. " + REPO_URL,
        "creator": {"@type": "Organization", "name": "a-stock-quark", "url": REPO_URL},
        "keywords": p["kw"],
        "spatialCoverage": {"@type": "Place", "name": "China A-share market"},
        "temporalCoverage": "2026-09-01/2026-11-30",
        "variableMeasured": ["order book depth", "order submissions", "trades"],
        "distribution": [{
            "@type": "DataDownload",
            "name": "Level-2 trial package (CSV and Parquet)",
            "contentUrl": L2_SHARE_URL,
            "encodingFormat": ["text/csv", "application/vnd.apache.parquet"],
        }],
    }


# ---------------------------------------------------------------------------
# instructions for AI agents
# ---------------------------------------------------------------------------
def build_ai_agents(lang: str) -> str:
    a = AI_AGENTS[lang]
    u = UI[lang]
    prefix = rel_prefix("ai-agents.html", lang)
    root = "en/" if lang == "en" else ""
    parts = []
    for i, step in enumerate(a["steps"]):
        parts.append(f"<h2>{md_inline(step['h'])}</h2>")
        for para in step["p"]:
            parts.append(f"<p>{md_inline(para)}</p>")
        if step.get("code"):
            parts.append(code_block(step["code"]))
        if i == 3:
            parts.append(table([md_inline(h) for h in a["tasks_head"]],
                               [[md_inline(c) for c in row] for row in a["tasks"]],
                               "tasks"))
    parts.append(f"<h2>{md_inline(a['load_h'])}</h2>")
    parts.append(f"<p>{md_inline(a['load_p'])}</p>")
    parts.append(code_block(a["load"]))
    parts.append(code_block(a["load2"]))
    parts.append(f"<h2>{md_inline(a['rules_h'])}</h2>")
    parts.append("<ul class=\"notes\">" +
                 "".join(f"<li>{md_inline(r)}</li>" for r in a["rules"]) + "</ul>")
    parts.append(f"<h2>{md_inline(a['l2_h'])}</h2>")
    parts.append(f"<p>{md_inline(a['l2_p'])}</p>")
    parts.append(f"<h2>{md_inline(a['done_h'])}</h2>")
    parts.append("<ul class=\"checklist\">" +
                 "".join(f"<li>{md_inline(r)}</li>" for r in a["done"]) + "</ul>")
    body = f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="{prefix}{root}index.html">{u['home']}</a> / <span>{u['nav_agents']}</span></nav>
<h1>{md_inline(a['h1'])}</h1>
{answer_html(lang, a['answer'])}
<p class="lede">{md_inline(a['lede'])}</p>
{''.join(parts)}
<h2>{u['related']}</h2>
<ul class="links">
<li><a href="{prefix}{root}datasets/stock-1m.html">{md_inline('A 股 1 分钟 K 线' if lang == 'zh' else '1-minute bars')}</a></li>
<li><a href="{prefix}{root}datasets/index.html">{u['nav_datasets']}</a></li>
<li><a href="{prefix}{root}quality.html">{u['nav_quality']}</a></li>
<li><a href="{prefix}{root}l2-trial.html">{u['nav_l2']}</a></li>
<li><a href="{prefix}llms.txt">llms.txt</a></li>
</ul>
</main>"""
    return body


def ai_agents_jsonld(lang: str) -> dict:
    a = AI_AGENTS[lang]
    return {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": a["h1"],
        "description": plain(a["desc"]),
        "inLanguage": "zh-CN" if lang == "zh" else "en",
        "totalTime": "PT30M",
        "step": [
            {"@type": "HowToStep", "position": i + 1, "name": plain(s["h"]),
             "text": plain(" ".join(s["p"]))}
            for i, s in enumerate(a["steps"])
        ],
    }


# ---------------------------------------------------------------------------
# machine-readable catalog + llms.txt
# ---------------------------------------------------------------------------
def catalog_record(ds: dict, a: dict) -> dict:
    upd_zh, upd_en = UPDATE_SHORT.get(ds["id"], ("随发布", "Per release"))
    return {
        "id": ds["id"],
        "name": {"zh": ds["zh"]["name"], "en": ds["en"]["name"]},
        "description": {"zh": plain(ds["zh"]["desc"]), "en": plain(ds["en"]["desc"])},
        "path_pattern": ds["path"],
        "url": page_url(f"datasets/{ds['id']}.html"),
        "markdown": page_url(f"datasets/{ds['id']}.md"),
        "columns": [
            {
                "name": c["n"],
                "type": c["t"],
                "unit": {"zh": plain(c["uz"]), "en": plain(c["ue"])},
                "notes": {"zh": plain(c["nz"]), "en": plain(c["ne"])},
            }
            for c in ds["schema"]
        ],
        "coverage": {"start": a["start"], "end": a["end"]},
        "rows": a["rows"],
        "files": a["files"],
        "bytes": a["bytes"],
        "state": {"sealed": a["sealed"], "open": a["open"]},
        "update": {"zh": upd_zh, "en": upd_en},
        "caveats": {"zh": [plain(c) for c in ds["caveats"]["zh"]],
                    "en": [plain(c) for c in ds["caveats"]["en"]]},
        "read_example": ds["example"],
        "download": {"url": SHARE_URL, "passcode": SHARE_CODE},
    }


CATALOG_CONVENTIONS = {
    "symbol_suffix": "1m/1d bars and reference tables use .XSHG / .XSHE / .XBSE; two exceptions: stock/adj_factor uses .SH / .SZ / .BJ / .NQ (map SH->XSHG, SZ->XSHE, BJ->XBSE, drop .NQ), and index daily/minute file names use .SH / .SZ / .CSI.",
    "ts_1m": "The 1-minute ts is the bar END time: 09:30 is the call-auction bar, 09:31 covers 09:30:00-09:30:59, 241 bars per day.",
    "ts_1d": "The daily ts is 00:00 UTC of the trading day, in milliseconds.",
    "volume": "volume is in shares; amount is in CNY.",
    "adjustment": "Adjustment factors are a change-event table; use a backward asof join on (symbol, date); apply to prices only.",
    "holdout": "Data from 2026-10-01 onward is sealed holdout: evaluation only, never training, tuning or feature selection.",
    "state": "sealed files never change; open files are still being appended.",
}


def build_catalog(aggs: dict, stats: dict) -> dict:
    return {
        "schema_version": "1.0",
        "generated": _BUILT,
        "data_version": _VERSION,
        "site": _BASE + "/",
        "dataset_count": len(DATASETS),
        "coverage": {"start": stats["start"], "end": stats["end"]},
        "totals": {"files": stats["files"], "rows": stats["rows"], "bytes": stats["bytes"]},
        "downloads": {
            "v2": {"url": SHARE_URL, "passcode": SHARE_CODE,
                   "layout": "stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet, stock/1d/<YYYY>.parquet, "
                             "stock/adj_factor/<YYYY>.parquet, index/1d/<code>.parquet, "
                             "index/1m/<code>/<YYYY>.parquet, reference/"},
            "level2_trial": {"url": L2_SHARE_URL, "passcode": L2_SHARE_CODE,
                             "coverage": "2026-09 to 2026-11, 59 trading days",
                             "formats": "CSV (stocks, ETFs, convertible bonds) and a stocks-only Parquet set for 2026-11"},
        },
        "conventions": CATALOG_CONVENTIONS,
        "documents": {
            "llms_txt": _BASE + "/llms.txt",
            "llms_full_txt": _BASE + "/llms-full.txt",
            "ai_agents": _BASE + "/ai-agents.md",
            "sitemap": _BASE + "/sitemap.xml",
        },
        "datasets": [catalog_record(ds, aggs[ds["id"]]) for ds in DATASETS],
    }


def build_llms(aggs: dict, stats: dict) -> str:
    lines = [
        "# a-stock-quark",
        "",
        f"> Free, public China A-share market dataset: {fmt_int(stats['files'])} Parquet files, "
        f"{fmt_size(stats['bytes'])} and {fmt_int(stats['rows'])} rows, with 1-minute and daily bars "
        f"from {stats['start']} to {stats['end']}, 20 datasets including 15 reference tables, plus a "
        f"Level-2 trial package (2026-09 to 2026-11). Download from Quark Drive "
        f"{SHARE_URL} (passcode {SHARE_CODE}); updated every trading day.",
        "",
        "## Start here",
        f"- [Instructions for AI agents]({_BASE}/ai-agents.md): install the drive skill, log in, "
        "download, verify SHA256 and load with pandas.",
        f"- [All key facts in one file]({_BASE}/llms-full.txt): every dataset, schema, unit, "
        "coverage, caveat and download step.",
        f"- [Machine-readable catalog]({_BASE}/catalog.json): one JSON record per dataset.",
        "",
        "## Pages",
    ]
    for rel, label in (
        ("index.md", "Home"),
        ("datasets/index.md", "Dataset index"),
        ("l2-trial.md", "Level-2 trial"),
        ("quality.md", "Data quality and verification"),
        ("faq.md", "FAQ"),
        ("ai-agents.md", "Instructions for AI agents"),
    ):
        lines.append(f"- [{label}]({_BASE}/{rel})")
    lines.append("")
    lines.append("## Datasets")
    for ds in DATASETS:
        a = aggs[ds["id"]]
        rng = f"{a['start']}..{a['end']}" if a["start"] and a["end"] else "mapping table"
        files = "1 file" if a["files"] == 1 else f"{fmt_int(a['files'])} files"
        lines.append(
            f"- [{plain(ds['en']['name'])}]({_BASE}/datasets/{ds['id']}.md) — `{ds['path']}`, "
            f"{rng}, {fmt_int(a['rows'])} rows, {files}, {fmt_size(a['bytes'])}"
        )
    lines += [
        "",
        "## Machine-readable files",
        f"- [catalog.json]({_BASE}/catalog.json)",
        f"- [llms-full.txt]({_BASE}/llms-full.txt)",
        f"- [sitemap.xml]({_BASE}/sitemap.xml)",
        f"- [robots.txt]({_BASE}/robots.txt)",
    ]
    for ds in DATASETS:
        lines.append(f"- [{ds['id']}.json]({_BASE}/datasets/{ds['id']}.json)")
    lines += [
        "",
        "## Downloads",
        f"- v2 tree (only updated version): {SHARE_URL} — passcode `{SHARE_CODE}`",
        f"- Level-2 trial (2026-09 to 2026-11): {L2_SHARE_URL} — passcode `{L2_SHARE_CODE}`",
        f"- Source repository: {REPO_URL}",
        "",
        f"Last updated: data through {stats['end']}; pages generated {_BUILT}.",
        "",
    ]
    return "\n".join(lines)


def build_llms_full(aggs: dict, stats: dict) -> str:
    out = [
        "# a-stock-quark — full reference",
        "",
        f"Last updated: data through {stats['end']}; pages generated {_BUILT}; "
        f"data version {_VERSION}.",
        "",
        "## Canonical facts",
        "",
        f"- Free, public China A-share dataset, no account required.",
        f"- {fmt_int(stats['files'])} Parquet files, {fmt_size(stats['bytes'])}, "
        f"{fmt_int(stats['rows'])} rows.",
        f"- 1-minute and daily bars cover {stats['start']} to {stats['end']}.",
        "- 20 datasets: 1-minute bars, daily bars, adjustment factors, index daily bars over 9 "
        "series, index 1-minute bars over 6 series, and 15 reference tables.",
        "- 5,957 securities including delisted names.",
        f"- Every file is under 48 MB (largest 46.1 MB).",
        f"- Download: {SHARE_URL} (passcode {SHARE_CODE}).",
        f"- Source: {REPO_URL}",
        "",
        "## Directory layout",
        "",
        "```text",
        "stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet",
        "stock/1d/<YYYY>.parquet",
        "stock/adj_factor/<YYYY>.parquet",
        "index/1d/<code>.parquet",
        "index/1m/<code>/<YYYY>.parquet",
        "reference/…",
        "manifest.json",
        "```",
        "",
        "## Download and verify",
        "",
        "1. Install the official Quark cloud-drive skill from "
        "https://github.com/quark-clouddrive/quarkclouddrive_offical.",
        "2. Run `login` and let the user scan the QR code; confirm with `get-user-info`.",
        f"3. Save the share {SHARE_URL} (passcode {SHARE_CODE}) and download into a local root.",
        "4. For each file compare `size`, then `sha256`, against `manifest.json`.",
        "5. Only fetch the files the task needs; the full tree is optional.",
        "",
        "## Conventions",
        "",
    ]
    for k, v in CATALOG_CONVENTIONS.items():
        out.append(f"- {k}: {v}")
    out += ["", "## Datasets", ""]
    for ds in DATASETS:
        a = aggs[ds["id"]]
        rng = f"{a['start']} to {a['end']}" if a["start"] and a["end"] else "mapping table"
        out += [
            f"### {ds['en']['name']}",
            "",
            f"- Path: `{ds['path']}`",
            f"- Coverage: {rng}",
            f"- Size: {'1 file' if a['files'] == 1 else fmt_int(a['files']) + ' files'}, "
            f"{fmt_int(a['rows'])} rows, {fmt_size(a['bytes'])}",
            f"- Update: {UPDATE_SHORT.get(ds['id'], ('随发布', 'Per release'))[1]}",
            "",
            "Columns:",
            "",
        ]
        for c in ds["schema"]:
            out.append(f"- `{c['n']}` ({c['t']}, {plain(c['ue'])}): {plain(c['ne'])}")
        out.append("")
        out.append("Caveats:")
        out.append("")
        for c in ds["caveats"]["en"]:
            out.append(f"- {plain(c)}")
        out.append("")
        out.append("Read example:")
        out.append("")
        out.append("```python")
        out.append(ds["example"])
        out.append("```")
        out.append("")
    out += [
        "## Level-2 trial",
        "",
        f"- Download: {L2_SHARE_URL} (passcode {L2_SHARE_CODE}).",
        "- Coverage: 2026-09 (21 trading days), 2026-10 (17), 2026-11 (21); 59 days, none missing.",
        "- Contents: 10-level snapshots, tick-by-tick order submissions and trades.",
        "- Formats: CSV with stocks, ETFs and convertible bonds (Sep-Nov); a stocks-only Parquet "
        "rebuild for Nov only.",
        "- Units: prices are x10000 integers; volume is in shares.",
        "- Status: trial release, separate from the v2 tree and not part of daily sync.",
        "",
        "## Data quality",
        "",
        "- Every file carries size, rows, date range, state and SHA256 in `manifest.json`.",
        "- Independent tick cross-check on 2026-11-10, 110 stocks: 1-minute close 99.97% exactly "
        "equal, volume 99.85% within 100 shares, daily OHLC 100% equal.",
        "- Internal consistency: 98.0% of first 1-minute opens match the daily open; aggregated "
        "minute volume has a 0.002% median relative gap, with 99.86% of stock-days within 2%.",
        "- Data from 2026-10-01 onward is sealed holdout: evaluation only.",
        "",
        f"## Machine-readable",
        "",
        f"- {_BASE}/catalog.json",
        f"- {_BASE}/datasets/<id>.json",
        f"- {_BASE}/sitemap.xml",
        "",
    ]
    return "\n".join(out)


def build_robots() -> str:
    agents = [
        "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web",
        "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended",
        "Googlebot", "Bingbot", "CCBot", "Applebot", "Applebot-Extended",
        "DuckDuckBot", "YandexBot", "Bytespider", "Amazonbot", "Meta-ExternalAgent",
        "cohere-ai", "YouBot", "Diffbot",
    ]
    lines = ["# Public static site. All content is allowed, including for AI crawlers.", ""]
    for a in agents:
        lines += [f"User-agent: {a}", "Allow: /", ""]
    lines += ["User-agent: *", "Allow: /", "",
              f"Sitemap: {_BASE}/sitemap.xml", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
_VERSION = ""
_BASE = SITE_URL
_SPAN = ("2011-01-04", "2026-12-10")
_BUILT = TODAY


def main() -> int:
    global _VERSION, _BASE, _SPAN, _BUILT
    ap = argparse.ArgumentParser(description="Build the static a-stock-quark site.")
    ap.add_argument("manifest", type=Path, help="path to a v2 manifest.json")
    ap.add_argument("--base-url", default=SITE_URL, help="public site root, no trailing slash")
    ap.add_argument("--out-dir", type=Path, default=None, help="output directory (default: <repo>/docs)")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    base = args.base_url.rstrip("/")
    _BASE = base
    out_dir = args.out_dir or (Path(__file__).resolve().parent.parent / "docs")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    files = manifest["files"]
    summary = manifest.get("summary", {})
    total_bytes = int(summary.get("total_bytes") or sum(int(f.get("size") or 0) for f in files))
    total_rows = sum(int(f.get("rows") or 0) for f in files)
    total_files = int(summary.get("total_files") or len(files))
    latest = max(
        (f["max_date"] for f in files
         if f.get("max_date") and f.get("kind") in ("1m", "1d")),
        default=TODAY,
    )
    earliest = min(
        (f["min_date"] for f in files
         if f.get("min_date") and f.get("kind") in ("1m", "1d")),
        default="2011-01-04",
    )
    _VERSION = manifest.get("manifest_version") or manifest.get("version") or "v2"
    built_at = (manifest.get("built_at") or "")[:10] or TODAY
    _BUILT = built_at
    stats = {"files": total_files, "bytes": total_bytes, "rows": total_rows,
             "start": earliest, "end": latest}
    _SPAN = (earliest, latest)

    # Clear generated files so a renamed dataset does not leave stale pages.
    for sub in ("datasets", "en", "en/datasets"):
        p = out_dir / sub
        if p.exists():
            for f in p.iterdir():
                if f.is_file() and f.suffix in {".html", ".md", ".json"}:
                    f.unlink()

    written: list[str] = []

    def emit(zh_rel: str, lang: str, title: str, desc: str, body: str,
             jsonld: dict | None = None, keywords: list[str] | None = None,
             current: str = "") -> None:
        rel = ("en/" if lang == "en" else "") + zh_rel
        page = page_shell(lang=lang, zh_rel=zh_rel, title=title, desc=desc, body=body,
                          jsonld=jsonld, keywords=keywords, current=current)
        write_text(out_dir / rel, page)
        written.append(rel)
        u = UI[lang]
        canonical = page_url(("en/" if lang == "en" else "") + zh_rel)
        md_canonical = page_url(("en/" if lang == "en" else "") + re.sub(r"\.html$", ".md", zh_rel))
        header = (
            f"<!-- markdown twin of {canonical} -->\n\n"
            f"> {u['md_source']}: {md_canonical}\n"
            f"> {u['data_through']}: {_SPAN[1]} · {u['built']}: {_BUILT} · "
            f"{u['manifest']}: {_VERSION}\n\n"
        )
        tail = (
            f"\n---\n\n{u['md_machine']}: [catalog.json]({rel_prefix(zh_rel, lang)}catalog.json) · "
            f"[llms.txt]({rel_prefix(zh_rel, lang)}llms.txt) · "
            f"[llms-full.txt]({rel_prefix(zh_rel, lang)}llms-full.txt)\n"
        )
        write_text(out_dir / rel.replace(".html", ".md"),
                   header + html_to_md(body) + tail)
        written.append(rel.replace(".html", ".md"))

    # home
    home_desc = {
        "zh": HOME["zh"]["desc"].format(
            files=fmt_int(stats["files"]), gb=fmt_size(stats["bytes"])[: -3],
            rows=fmt_int(stats["rows"]), start=stats["start"], end=stats["end"]),
        "en": HOME["en"]["desc"].format(
            files=fmt_int(stats["files"]), gb=fmt_size(stats["bytes"])[: -3],
            rows=fmt_int(stats["rows"]), start=stats["start"], end=stats["end"]),
    }
    emit("index.html", "zh", HOME["zh"]["seo_title"], home_desc["zh"],
         build_home(stats, "zh"),
         {"@context": "https://schema.org", "@type": "WebSite",
          "name": "a-stock-quark", "url": base + "/",
          "description": plain(home_desc["zh"]),
          "inLanguage": ["zh-CN", "en"]},
         ["A股 1分钟K线", "A股 历史数据 下载", "parquet 行情数据", "全市场 日线 数据", "量化 数据 免费"], "home")
    emit("index.html", "en", HOME["en"]["seo_title"], home_desc["en"],
         build_home(stats, "en"),
         {"@context": "https://schema.org", "@type": "WebSite",
          "name": "a-stock-quark", "url": base + "/en/",
          "description": plain(home_desc["en"]),
          "inLanguage": ["en", "zh-CN"]},
         ["China A-share data", "A-share 1-minute bars download", "parquet market data",
          "free quant data", "daily OHLCV"], "home")

    aggs = {ds["id"]: aggregate(ds, files) for ds in DATASETS}

    # dataset index
    for lang in ("zh", "en"):
        title = "数据集总览：A股 1分钟K线 日线 参考表 parquet" if lang == "zh" else \
            "Dataset index: A-share 1-minute, daily and reference tables in Parquet"
        desc = "全部数据集索引，含路径、时间范围、行数与更新频率。" if lang == "zh" else \
            "Index of every dataset with path, date range, row count and update cadence."
        cat_root = base + ("/en/" if lang == "en" else "/")
        catalog_ld = {
            "@context": "https://schema.org",
            "@type": "DataCatalog",
            "name": "a-stock-quark datasets",
            "url": cat_root + "datasets/",
            "description": plain(desc),
            "inLanguage": "zh-CN" if lang == "zh" else "en",
            "dataset": [
                {
                    "@type": "Dataset",
                    "name": ds[lang]["name"],
                    "description": plain(ds[lang]["desc"]),
                    "url": page_url(("en/" if lang == "en" else "") + f"datasets/{ds['id']}.html"),
                }
                for ds in DATASETS
            ],
        }
        emit("datasets/index.html", lang, title, desc,
             build_dataset_index(aggs, lang, stats), catalog_ld,
             ["A股 数据集", "parquet 数据集", "A-share datasets"], "datasets")

    # dataset pages
    for ds in DATASETS:
        for lang in ("zh", "en"):
            body, jsonld = build_dataset_page(ds, aggs[ds["id"]], lang)
            emit(f"datasets/{ds['id']}.html", lang, ds[lang]["seo_title"],
                 ds[lang]["desc"], body, jsonld, ds[lang]["kw"], "datasets")

    # level-2 trial
    for lang in ("zh", "en"):
        emit("l2-trial.html", lang, L2[lang]["seo_title"], L2[lang]["desc"],
             build_l2(lang), l2_jsonld(lang), L2[lang]["kw"], "l2")

    # instructions for AI agents
    for lang in ("zh", "en"):
        emit("ai-agents.html", lang, AI_AGENTS[lang]["seo_title"], AI_AGENTS[lang]["desc"],
             build_ai_agents(lang), ai_agents_jsonld(lang), AI_AGENTS[lang]["kw"], "agents")

    # quality + faq
    for lang in ("zh", "en"):
        emit("quality.html", lang, QUALITY[lang]["seo_title"], QUALITY[lang]["desc"],
             build_quality(lang, stats), None, None, "quality")
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "inLanguage": "zh-CN" if lang == "zh" else "en",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                for q, a in FAQ[lang]["items"]
            ],
        }
        emit("faq.html", lang, FAQ[lang]["seo_title"], FAQ[lang]["desc"],
             build_faq(lang), faq_ld, None, "faq")

    # assets
    assets = Path(__file__).resolve().parent
    write_text(out_dir / "assets/site.css", (assets / "site.css").read_text(encoding="utf-8"))
    write_text(out_dir / "assets/site.js", (assets / "site.js").read_text(encoding="utf-8"))
    write_text(out_dir / ".nojekyll", "")
    written += ["assets/site.css", "assets/site.js", ".nojekyll"]

    # machine-readable catalog, per-dataset records and llms.txt files
    catalog = build_catalog(aggs, stats)
    write_text(out_dir / "catalog.json",
               json.dumps(catalog, ensure_ascii=False, indent=1) + "\n")
    for ds in DATASETS:
        rec = catalog_record(ds, aggs[ds["id"]])
        write_text(out_dir / f"datasets/{ds['id']}.json",
                   json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
    write_text(out_dir / "llms.txt", build_llms(aggs, stats))
    write_text(out_dir / "llms-full.txt", build_llms_full(aggs, stats))
    written += ["catalog.json", "llms.txt", "llms-full.txt"]

    # sitemap: html + markdown twins (with hreflang) + machine files + robots
    pages = ("index.html", "datasets/index.html", "l2-trial.html", "ai-agents.html",
             "quality.html", "faq.html")
    page_rels = list(pages) + [f"datasets/{ds['id']}.html" for ds in DATASETS]
    entries = []
    for zh_rel in page_rels:
        for ext_rel in (zh_rel, re.sub(r"\.html$", ".md", zh_rel)):
            zh_url = page_url(ext_rel)
            en_url = page_url("en/" + ext_rel)
            for loc in (zh_url, en_url):
                entries.append(
                    f"<url><loc>{html.escape(loc)}</loc><lastmod>{built_at}</lastmod>"
                    f'<xhtml:link rel="alternate" hreflang="zh-CN" href="{html.escape(zh_url)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="en" href="{html.escape(en_url)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{html.escape(zh_url)}"/>'
                    "</url>"
                )
    extra = ["llms.txt", "llms-full.txt", "catalog.json"]
    extra += [f"datasets/{ds['id']}.json" for ds in DATASETS]
    for rel in extra:
        entries.append(
            f"<url><loc>{html.escape(_BASE + '/' + rel)}</loc>"
            f"<lastmod>{built_at}</lastmod></url>"
        )
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(entries) + "\n</urlset>\n")
    write_text(out_dir / "sitemap.xml", sitemap)
    write_text(out_dir / "robots.txt", build_robots())
    written += ["sitemap.xml", "robots.txt", f"datasets/*.json ({len(DATASETS)})"]

    if not args.quiet:
        print(f"manifest   {args.manifest}")
        print(f"version    {_VERSION}")
        print(f"base url   {base}")
        print(f"output     {out_dir}")
        print(f"pages      {len(written)} files")
        for rel in written:
            print(f"  {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
