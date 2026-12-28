#!/usr/bin/env python3
"""Build the static a-stock-quark website into docs/ for GitHub Pages.

Inputs : a manifest.json from the publisher, which owns every count, size and
         date range shown on the site.
Outputs: plain HTML + CSS + a tiny vanilla JS (table filter, copy buttons),
         Markdown twins, catalog.json, llms.txt, llms-full.txt, sitemap.xml and
         robots.txt. Chinese pages live at the site root, English under /en/.

Usage:
    python site/build_site.py <path/to/manifest.json>
    python site/build_site.py <path/to/manifest.json> --base-url https://example.com/
    python site/build_site.py <path/to/manifest.json> --out-dir docs

Re-runnable: the daily publish can call it with the newest manifest after the
data is updated. It never reads the data files and never writes parquet or
manifest files into the repository.

Copy in content_*.py carries no numbers: every count, size and date is a
`{token}` filled here from the manifest (see `global_tokens` / `dataset_tokens`).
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

from content_fundamental import FUNDAMENTAL_DATASETS
import papers
import research
from content_market import MARKET_DATASETS
from content_news import MEDIA_EN, NEWS, NEWS_CODE, NEWS_SETS, NEWS_SHARE_CODE, NEWS_SHARE_URL
from content_pages import AI_AGENTS, FAQ, HOME, L2, QUALITY, UI
from content_reference import REFERENCE_DATASETS
from mdrender import html_to_md

# ---------------------------------------------------------------------------
# The only place the public root is configured. Pass --base-url to override.
# ---------------------------------------------------------------------------
SITE_URL = "https://insogao.github.io/a-stock-quark"

SHARE_URL = "https://pan.quark.cn/s/363de4ac7e04"
SHARE_CODE = "D7f8"
SHARE_FULL = f"{SHARE_URL}?pwd={SHARE_CODE}"
L2_SHARE_URL = "https://pan.quark.cn/s/fb9b51845360"
L2_SHARE_CODE = "dZqV"
L2_SHARE_FULL = f"{L2_SHARE_URL}?pwd={L2_SHARE_CODE}"
NEWS_SHARE_FULL = f"{NEWS_SHARE_URL}?pwd={NEWS_SHARE_CODE}"
# Snapshot written by the corpus publisher; copied in when the site is rebuilt.
NEWS_STATS = json.loads((Path(__file__).resolve().parent / "news_corpus_stats.json").read_text(encoding="utf-8"))
REPO_URL = "https://github.com/insogao/a-stock-quark"
ISSUES_URL = REPO_URL + "/issues"
TITLE_SUFFIX = "a-stock-quark"
# Former file name of the Level-2 page, kept as a redirect stub.
REDIRECT_OLD = "l2-" + "trial"
TODAY = date.today().isoformat()

DATASETS = MARKET_DATASETS + FUNDAMENTAL_DATASETS + REFERENCE_DATASETS

INDEX_NAMES = {
    "000001.SH": ("上证指数", "SSE Composite"),
    "000300.SH": ("沪深 300", "CSI 300"),
    "000688.SH": ("科创 50", "STAR 50"),
    "000852.SH": ("中证 1000", "CSI 1000"),
    "000905.SH": ("中证 500", "CSI 500"),
    "399001.SZ": ("深证成指", "SZSE Component"),
    "399006.SZ": ("创业板指", "ChiNext"),
    "399303.SZ": ("国证 2000", "CNI 2000"),
    "932000.CSI": ("中证 2000", "CSI 2000"),
}

# Keys whose values are code; they are token-filled but never markdown-rendered.
CODE_KEYS = {"example", "quickstart", "code", "load", "load2"}


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------
_TOKEN = re.compile(r"\{([a-z][a-z0-9_]*)\}")


def fill(text: str, tpl: dict) -> str:
    """Replace known `{token}`s; unknown braces (code, templates) stay as-is."""
    return _TOKEN.sub(lambda m: str(tpl[m.group(1)]) if m.group(1) in tpl else m.group(0), text)


def deep_fill(obj, tpl: dict):
    if isinstance(obj, str):
        return fill(obj, tpl)
    if isinstance(obj, dict):
        return {k: deep_fill(v, tpl) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep_fill(v, tpl) for v in obj]
    if isinstance(obj, tuple):
        return tuple(deep_fill(v, tpl) for v in obj)
    return obj


_INLINE = re.compile(
    r"(?P<code>`[^`]+`)"
    r"|\[(?P<label>[^\]]+)\]\((?P<href>[^)\s]+)\)"
    r"|(?P<url>https?://[^\s<>()（）`，。；、]+[^\s<>()（）`，。；、.,;:!?])"
)


def _anchor(href: str, label_html: str) -> str:
    ext = href.startswith("http")
    attrs = ' target="_blank" rel="noopener noreferrer"' if ext else ""
    return f'<a href="{html.escape(href, quote=True)}"{attrs}>{label_html}</a>'


def _bold(s: str) -> str:
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)


def md_inline(text: str) -> str:
    """Render the tiny markdown subset used in the copy.

    Supports `code`, **bold**, [label](url) and bare http(s) URLs (auto-linked).
    URLs inside `code` stay plain code.
    """
    text = str(text)
    out: list[str] = []
    pos = 0
    for m in _INLINE.finditer(text):
        out.append(_bold(html.escape(text[pos:m.start()], quote=False)))
        if m.group("code"):
            out.append(f"<code>{html.escape(m.group('code')[1:-1], quote=False)}</code>")
        elif m.group("href"):
            label = md_inline(m.group("label"))
            out.append(_anchor(m.group("href"), label))
        else:
            url = m.group("url")
            out.append(_anchor(url, html.escape(url, quote=False)))
        pos = m.end()
    out.append(_bold(html.escape(text[pos:], quote=False)))
    return "".join(out)


def plain(text: str, keep_urls: bool = False) -> str:
    """Markdown -> plain text for meta tags, JSON-LD and JSON (keeps `*ST`)."""
    s = str(text)
    if keep_urls:
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
                   lambda m: m.group(1) if m.group(1) == m.group(2) or not m.group(2).startswith("http")
                   else f"{m.group(1)} ({m.group(2)})", s)
    else:
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s).replace("`", "")
    return re.sub(r"\s+", " ", s).strip()


def bilingual_kw(zh_kw: list[str], en_kw: list[str], lang: str) -> list[str]:
    """Merge primary-language keywords first, followed by the other language."""
    first, second = (zh_kw, en_kw) if lang == "zh" else (en_kw, zh_kw)
    return list(dict.fromkeys(list(first) + list(second)))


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
    """Relative path from a page to the site root (assets, llms.txt)."""
    full = ("en/" if lang == "en" else "") + zh_rel
    return "../" * full.count("/")


def lang_root(zh_rel: str) -> str:
    """Relative path from a page to the root of its own language tree."""
    return "../" * zh_rel.count("/")


def table(headers: list[str], rows: list[list[str]], cls: str = "", hint: str = "") -> str:
    head = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows
    )
    wide = len(headers) >= 4
    hint_html = f'<p class="scroll-hint">{hint}</p>' if (wide and hint) else ""
    return (
        f'{hint_html}<div class="table-wrap{" wide" if wide else ""}"><table class="{cls}">'
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def state_words(lang: str, sealed: int, opened: int) -> str:
    w = UI[lang]["state_words"]
    parts = []
    if sealed:
        parts.append(f"{fmt_int(sealed)} {w['sealed']}")
    if opened:
        parts.append(f"{fmt_int(opened)} {w['open']}")
    return " / ".join(parts) or "—"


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
    codes = set()
    for f in rows:
        by_name[Path(f["path"]).name] = f
        parts = f["path"].split("/")
        if ds.get("prefix", "").startswith("index/1m/") and len(parts) >= 4:
            codes.add(parts[2])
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
        "years": dict(years), "by_name": by_name, "items": rows, "codes": len(codes),
    }


def dataset_tokens(a: dict) -> dict:
    ys = sorted(a["years"])
    return {
        "ds_files": fmt_int(a["files"]), "ds_rows": fmt_int(a["rows"]),
        "ds_size": fmt_size(a["bytes"]), "ds_start": a["start"] or "—",
        "ds_end": a["end"] or "—",
        "ds_y0": ys[0] if ys else (a["start"] or "")[:4],
        "ds_y1": ys[-1] if ys else (a["end"] or "")[:4],
        "ds_codes": fmt_int(a["codes"]),
    }


def global_tokens(stats: dict, aggs: dict, files: list[dict]) -> dict:
    def size_of(prefixes):
        sel = [f for f in files if f["path"].startswith(tuple(prefixes))]
        return len(sel), sum(int(f.get("size") or 0) for f in sel)

    m1 = aggs["stock-1m"]
    year_sizes = [g["bytes"] for g in m1["years"].values()] or [0]
    ref_n, ref_b = size_of(["reference/"])
    idx_n, idx_b = size_of(["index/"])
    fund = {k: size_of([f"fundamental/{t}" for t in tables]) for k, tables in {
        "fund": ("",), "finval": ("financials_pit/", "valuation_daily/"),
        "est": ("earnings_forecast/", "earnings_express/"), "div": ("dividends/",)}.items()}
    dp_n, dp_b = size_of(["stock/1d/", "stock/adj_factor/", "reference/trade_calendar.parquet"])
    d2024 = next((f for f in files if f["path"] == "stock/1d/2024.parquet"), {})
    n_market = len(MARKET_DATASETS)
    return {
        "files": fmt_int(stats["files"]), "gb": fmt_size(stats["bytes"])[:-3],
        "rows": fmt_int(stats["rows"]), "rows_yi": f"{stats['rows'] / 1e8:.1f}",
        "rows_bn": f"{stats['rows'] / 1e9:.2f}",
        "start": stats["start"], "end": stats["end"],
        "start_year": stats["start"][:4], "end_year": stats["end"][:4],
        "n": len(DATASETS), "n_market": n_market, "n_ref": len(REFERENCE_DATASETS), "n_fund": len(FUNDAMENTAL_DATASETS),
        "ref_files": fmt_int(ref_n), "ref_size": fmt_size(ref_b),
        **{f"{k}_files": fmt_int(n) for k, (n, _) in fund.items()},
        **{f"{k}_size": fmt_size(b) for k, (_, b) in fund.items()},
        "idx_files": fmt_int(idx_n), "idx_size": fmt_size(idx_b),
        "sec_count": fmt_int(aggs["securities-master"]["rows"]),
        "cal_start": aggs["trade-calendar"]["start"] or "",
        "cal_end": aggs["trade-calendar"]["end"] or "",
        "cal_rows": fmt_int(aggs["trade-calendar"]["rows"]),
        "bse_rows": fmt_int(aggs["bse-code-map"]["rows"]),
        "max_mb": fmt_size(max((int(f.get("size") or 0) for f in files), default=0)),
        "m1_rows": fmt_int(m1["rows"]), "m1_files": fmt_int(m1["files"]),
        "m1_gb": fmt_size(m1["bytes"])[:-3],
        "m1_year_min": fmt_size(min(year_sizes)), "m1_year_max": fmt_size(max(year_sizes)),
        "d1_rows": fmt_int(aggs["stock-1d"]["rows"]), "d1_files": fmt_int(aggs["stock-1d"]["files"]),
        "adj_rows": fmt_int(aggs["adj-factor"]["rows"]), "adj_files": fmt_int(aggs["adj-factor"]["files"]),
        "idx1d_n": fmt_int(aggs["index-1d"]["files"]), "idx1d_rows": fmt_int(aggs["index-1d"]["rows"]),
        "idx1m_n": fmt_int(aggs["index-1m"]["codes"]), "idx1m_rows": fmt_int(aggs["index-1m"]["rows"]),
        "idx1m_files": fmt_int(aggs["index-1m"]["files"]),
        "daily_pack_files": fmt_int(dp_n), "daily_pack_size": fmt_size(dp_b),
        "d2024_size": fmt_size(d2024.get("size")),
        "share_full": SHARE_FULL, "code": SHARE_CODE,
        "l2_share_full": L2_SHARE_FULL, "l2_code": L2_SHARE_CODE,
        "repo": REPO_URL,
        **news_tokens(),
    }


def news_tokens() -> dict:
    st, s = NEWS_STATS, NEWS_STATS["sets"]
    first = min(x["min"] for x in s.values())
    return {
        "flash": fmt_int(s["flash_news"]["rows"]), "ann": fmt_int(s["announcements"]["rows"]),
        "head": fmt_int(s["headlines"]["rows"]), "cctv": fmt_int(s["cctv_news"]["rows"]),
        "total": fmt_int(st["rows"]), "n_yi": fmt_int(st["rows"] // 10_000), "n_m": f"{st['rows'] / 1e6:.1f}",
        "size": fmt_size(st["bytes"]), "ny0": first[:4], "ny1": st["max"][:4], "nend": st["max"],
        "hurl": f"{s['headlines']['with_url'] / s['headlines']['rows']:.0%}",
        "nshare": NEWS_SHARE_FULL, "ncode": NEWS_SHARE_CODE,
    }


# ---------------------------------------------------------------------------
# page shell
# ---------------------------------------------------------------------------
GH_ICON = ('<svg viewBox="0 0 16 16" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 '
           '2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52'
           '-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15'
           '-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27'
           '.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42'
           '-3.58-8-8-8z"/></svg>')


def page_shell(*, lang: str, zh_rel: str, title: str, desc: str, body: str,
               jsonld: dict | None = None, keywords: list[str] | None = None,
               current: str = "", zh_only: bool = False, image: str = "") -> str:
    u = UI[lang]
    prefix = rel_prefix(zh_rel, lang)
    lr = lang_root(zh_rel)
    md_name = re.sub(r"\.html$", ".md", zh_rel.rsplit("/", 1)[-1])
    zh_url = page_url(zh_rel)
    en_url = page_url("en/" + zh_rel)
    canonical = page_url(("en/" if lang == "en" else "") + zh_rel)
    nav = [
        ("home", u["nav_home"], "index.html"),
        ("datasets", u["nav_datasets"], "datasets/index.html"),
        ("l2", u["nav_l2"], "level2.html"),
        ("news", NEWS[lang]["nav"], "news-corpus.html"),
        *([("papers", "论文库", "papers.html")] if lang == "zh" else []),
        *([("research", "A 股实测", "research/index.html")] if lang == "zh" and research.load() else []),
        ("quality", u["nav_quality"], "quality.html"),
        ("faq", u["nav_faq"], "faq.html"),
        ("agents", u["nav_agents"], "ai-agents.html"),
    ]
    nav_html = "".join(
        f'<a href="{lr}{href}"'
        + (' aria-current="page"' if key == current else "")
        + f">{label}</a>"
        for key, label, href in nav
    )
    switch = (f"{prefix}en/{zh_rel}" if lang == "zh" else f"{prefix}{zh_rel}")
    if zh_only:
        switch = f"{prefix}en/index.html"
    hreflang = "" if zh_only else (
        f'<link rel="alternate" hreflang="zh-CN" href="{zh_url}">\n'
        f'<link rel="alternate" hreflang="en" href="{en_url}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{zh_url}">\n')
    og_img = (f'<meta property="og:image" content="{image}">\n<meta name="twitter:image" content="{image}">\n'
              if image else "")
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
{hreflang}<meta property="og:site_name" content="a-stock-quark">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(full_title, quote=True)}">
<meta property="og:description" content="{html.escape(plain(desc), quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{'zh_CN' if lang == 'zh' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'zh' else 'zh_CN'}">
{og_img}<meta name="twitter:card" content="{"summary_large_image" if image else "summary"}">
<meta name="theme-color" content="#0b4f5c">
<link rel="stylesheet" href="{prefix}assets/site.css">
<script src="{prefix}assets/site.js" defer></script>
{ld}</head>
<body>
<a class="skip" href="#main">{u['skip']}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{lr}index.html">a-stock-quark<span>.</span></a>
<nav class="nav" aria-label="primary">{nav_html}<a class="lang" href="{switch}">{u['lang_switch']}</a></nav>
<a class="gh" href="{REPO_URL}" target="_blank" rel="noopener">{GH_ICON}<span>GitHub</span><b>★ Star</b></a>
</div></header>
{body}
<footer class="site-foot"><div class="wrap">
<p><strong>a-stock-quark</strong> — {md_inline(u['footer_note'])}</p>
<p class="meta">{u['data_through']}: {_SPAN[1]} · {u['built']}: {_BUILT} · {u['manifest']}: <code>{html.escape(_VERSION)}</code> ·
<a href="{lr}ai-agents.html">{u['nav_agents']}</a> ·
<a href="{REPO_URL}" rel="noopener">{u['footer_links']}</a> ·
<a href="{ISSUES_URL}" rel="noopener">{u['footer_issues']}</a> ·
<a href="{lr}quality.html">{u['nav_quality']}</a> ·
<a href="{lr}faq.html">{u['nav_faq']}</a> ·
<a href="{prefix}llms.txt">llms.txt</a></p>
</div></footer>
</body>
</html>
"""


def dl_button(href: str, label: str, hint: str) -> str:
    return (f'<p class="dl-row"><a class="btn btn-big" href="{href}" target="_blank" '
            f'rel="noopener noreferrer">{label}</a></p>\n'
            f'<p class="dl-hint">{md_inline(hint)}</p>')


def download_box(lang: str) -> str:
    u = UI[lang]
    return f"""<aside class="download-box">
<p><strong>{u['download_title']}</strong></p>
<p>{md_inline(u['download_body'])}</p>
{dl_button(SHARE_FULL, u['download_link'], u['download_hint'])}
</aside>"""


def code_block(code: str) -> str:
    return f'<pre><code>{html.escape(code)}</code></pre>'


def answer_html(text: str) -> str:
    return f'<p class="answer">{md_inline(text)}</p>'


# ---------------------------------------------------------------------------
# home
# ---------------------------------------------------------------------------
def build_home(lang: str) -> str:
    u, h = UI[lang], HOME[lang]
    cards = "".join(
        f'<div class="stat"><span>{md_inline(label)}</span>'
        f'<b>{md_inline(value)}</b>'
        f'<small>{md_inline(note)}</small></div>'
        for label, value, note in h["stats"]
    )
    trust = "".join(f"<li>{md_inline(item)}</li>" for item in h["trust"])
    chips = "".join(
        f'<div class="chip"><b>{md_inline(a)}</b><span>{md_inline(b)}</span><small>{md_inline(c)}</small></div>'
        for a, b, c in [*h["chips"], NEWS[lang]["chip"], *([("量化策略论文库", f"{papers.S['n']:,} 篇", "中文标题和一句话内容，部分附 PDF")] if lang == "zh" else [])]
    )
    body = f"""<main id="main">
<section class="wrap hero">
<p class="kicker">{md_inline(h['kicker'])}</p>
<h1>{md_inline(h['h1'])}</h1>
{answer_html(h['answer'])}
<p class="actions"><a class="btn btn-big" href="{SHARE_FULL}" target="_blank" rel="noopener noreferrer">{u['download_link']}</a>
<a class="btn ghost" href="datasets/index.html">{md_inline(u['datasets_link'])}</a></p>
<p class="dl-hint">{md_inline(h['hero_hint'])}</p>
<p class="gh-line"><a href="{REPO_URL}" target="_blank" rel="noopener">{GH_ICON} github.com/insogao/a-stock-quark</a> {u['gh_ask']}</p>
</section>
<section class="wrap"><div class="stats">{cards}</div></section>
<section class="wrap panel">
<h2>{u['trust_title']}</h2>
<ul class="checklist">{trust}</ul>
</section>
<section class="wrap cols">
<div class="panel">
<h2>{md_inline(u['quickstart_title'])}</h2>
<p>{md_inline(u['quickstart_note'])}</p>
{code_block(h['quickstart'])}
</div>
{download_box(lang)}
</section>
<section class="wrap">
<h2>{md_inline(h['chips_title'])}</h2>
<div class="chips">{chips}</div>
<p class="small">{md_inline(u['seo_note'])}</p>
</section>
<section class="wrap cta">
<a class="btn" href="level2.html">{md_inline(h['cta_l2'])}</a>
<a class="btn" href="news-corpus.html">{md_inline(NEWS[lang]['cta'])}</a>
{'<a class="btn" href="papers.html">查量化论文（中文目录）</a>' if lang == "zh" else ""}
<a class="btn ghost" href="quality.html">{md_inline(h['cta_quality'])}</a>
<a class="btn ghost" href="faq.html">{md_inline(h['cta_faq'])}</a>
</section>
</main>"""
    return body


# ---------------------------------------------------------------------------
# dataset index
# ---------------------------------------------------------------------------
def build_dataset_index(aggs: dict, lang: str) -> str:
    u = UI[lang]
    trs = []
    for ds in DATASETS:
        a = aggs[ds["id"]]
        meta = ds[lang]
        upd = ds["update"][0 if lang == "zh" else 1]
        rng = f"{a['start']} .. {a['end']}" if a["start"] and a["end"] else u["no_range"]
        other = "en" if lang == "zh" else "zh"
        search = " ".join([
            meta["name"], ds[other]["name"], ds["path"],
            " ".join(meta["kw"]), " ".join(ds[other]["kw"]), ds["id"],
        ]).lower()
        cells = [
            f'<a href="{ds["id"]}.html">{md_inline(meta["name"])}</a>',
            f"<code>{html.escape(ds['path'])}</code>",
            html.escape(rng),
            f'<span class="num">{fmt_int(a["rows"])}</span>',
            f'<span class="num">{fmt_int(a["files"])}</span>',
            html.escape(upd),
            f'<a href="{ds["id"]}.html">{u["table_detail"]}</a>',
        ]
        trs.append(f'<tr data-search="{html.escape(search, quote=True)}">' +
                   "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="../index.html">{u['home']}</a> / <span>{u['nav_datasets']}</span></nav>
<h1>{u['datasets_title']}</h1>
{answer_html(u['datasets_answer'])}
<p class="lede">{md_inline(u['datasets_body'])}</p>
{download_box(lang)}
<h2>{u['coverage_title_short']}</h2>
<p>{md_inline(u['coverage_body'])}</p>
<label class="filter-label" for="ds-filter">{u['filters']}</label>
<input id="ds-filter" class="filter" type="search" autocomplete="off" placeholder="{u['filters']}">
<p id="ds-count" class="small" data-template="{html.escape(u['filter_count'], quote=True)}" data-total="{len(DATASETS)}">{u['filter_count'].format(n=len(DATASETS), total=len(DATASETS))}</p>
<p class="scroll-hint">{u['scroll_hint']}</p>
<div class="table-wrap wide"><table id="ds-table" class="ds-table">
<thead><tr><th>{u['table_dataset']}</th><th>{u['table_path']}</th><th>{u['table_range']}</th><th class="num">{u['table_rows']}</th><th class="num">{u['table_files']}</th><th>{u['table_update']}</th><th>{u['table_detail']}</th></tr></thead>
<tbody>{''.join(trs)}</tbody>
</table></div>
</main>"""


# ---------------------------------------------------------------------------
# dataset page
# ---------------------------------------------------------------------------
def coverage_table(ds: dict, a: dict, lang: str) -> str:
    u = UI[lang]
    sw = u["state_words"]
    hint = u["scroll_hint"]
    if ds["coverage"] == "index":
        rows = []
        for f in sorted(a["items"], key=lambda f: f["path"]):
            code = Path(f["path"]).name[: -len(".parquet")]
            names = INDEX_NAMES.get(code, (code, code))
            dates = (f"{f['min_date']} .. {f['max_date']}"
                     if f.get("min_date") and f.get("max_date") else "—")
            rows.append([f"<code>{html.escape(code)}</code>", md_inline(names[0 if lang == "zh" else 1]),
                         fmt_int(f.get("rows")), dates, sw.get(f.get("state", ""), "—")])
        return table([u["index_code"], u["index_name"], u["table_rows_n"],
                      u["table_dates"], u["state"]], rows, "coverage", hint)
    if ds["coverage"] == "years":
        rows = []
        for year in sorted(a["years"]):
            g = a["years"][year]
            dates = f"{g['min']} .. {g['max']}" if g["min"] and g["max"] else "—"
            rows.append([year, fmt_int(g["files"]), fmt_int(g["rows"]),
                         fmt_size(g["bytes"]), dates])
        return table([u["table_year"], u["table_files_n"], u["table_rows_n"],
                      u["table_size"], u["table_dates"]], rows, "coverage", hint)
    rows = [[f"<code>{html.escape(f['path'])}</code>", fmt_int(f.get("rows")),
             fmt_size(f.get("size")), sw.get(f.get("state", ""), "—")]
            for f in a["items"]]
    return table([u["table_path"], u["table_rows_n"], u["table_size"], u["state"]],
                 rows, "coverage", hint)


def dataset_answer(ds: dict, a: dict, lang: str) -> str:
    meta = ds[lang]
    upd = ds["update"][0 if lang == "zh" else 1]
    if lang == "zh":
        span = f"覆盖 {a['start']} 至 {a['end']}，" if a["start"] and a["end"] else ""
        return (f"{meta['name']}：{span}共 {fmt_int(a['files'])} 个文件、{fmt_int(a['rows'])} 行、"
                f"{fmt_size(a['bytes'])}，{upd}，免费下载，无需注册。")
    files = "1 file" if a["files"] == 1 else f"{fmt_int(a['files'])} files"
    span = f"covers {a['start']} to {a['end']}: " if a["start"] and a["end"] else "has "
    return (f"{meta['name']} {span}{files}, {fmt_int(a['rows'])} rows, {fmt_size(a['bytes'])}. "
            f"{upd}; free download, no registration.")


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
        (u["update"], ds["update"][0 if lang == "zh" else 1]),
        (u["state"], state_words(lang, a["sealed"], a["open"])),
    ]
    fact_html = "".join(f'<div><span>{k}</span><b>{md_inline(v)}</b></div>' for k, v in facts)
    notes = f'<p class="small">{md_inline(note[lang])}</p>' if note else ""
    schema_rows = []
    for col in ds["schema"]:
        schema_rows.append([
            f"<code>{html.escape(col['n'])}</code>",
            f"<code>{html.escape(col['t'])}</code>",
            md_inline(col["uz"] if lang == "zh" else col["ue"]),
            md_inline(col["nz"] if lang == "zh" else col["ne"]),
        ])
    schema_html = table([u["table_col"], u["table_type"], u["table_unit"], u["table_note"]],
                        schema_rows, "schema", u["scroll_hint"])
    cov_title = {
        "years": u["coverage_title"],
        "index": u["coverage_index"],
        "file": u["coverage_file"],
    }.get(ds["coverage"], u["coverage_title"])
    body = f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="../index.html">{u['home']}</a> /
<a href="index.html">{u['nav_datasets']}</a> / <span>{md_inline(meta['name'])}</span></nav>
<p class="kicker">{html.escape(ds['path'])}</p>
<h1>{md_inline(meta['name'])}</h1>
{answer_html(dataset_answer(ds, a, lang))}
<p class="lede">{md_inline(meta['intro'])}</p>
<div class="facts">{fact_html}</div>
{notes}
{download_box(lang)}
<h2>{u['schema_title']}</h2>
{schema_html}
<h2>{u['example_title']}</h2>
{code_block(ds['example'])}
<h2>{cov_title}</h2>
{coverage_table(ds, a, lang)}
<p class="small"><a href="index.html">{u['back_index']}</a></p>
<h2>{u['related']}</h2>
<ul class="links">
<li><a href="../quality.html">{u['related_quality']}</a></li>
<li><a href="../faq.html">{u['related_faq']}</a></li>
<li><a href="../level2.html">{u['nav_l2']}</a></li>
</ul>
</main>"""
    other = "en" if lang == "zh" else "zh"
    other_meta = ds[other]
    combined_kw = bilingual_kw(ds["zh"]["kw"], ds["en"]["kw"], lang)
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": plain(meta["name"]),
        "alternateName": plain(other_meta["name"]),
        "description": (
            f"{plain(meta['desc'])} "
            f"({plain(other_meta['name'])}: {', '.join(other_meta['kw'][:4])})"
        ),
        "inLanguage": "zh-CN" if lang == "zh" else "en",
        "url": page_url(("en/" if lang == "en" else "") + f"datasets/{ds['id']}.html"),
        "isAccessibleForFree": True,
        "license": "Free for research and education; no warranty. " + REPO_URL,
        "creator": {"@type": "Organization", "name": "a-stock-quark", "url": REPO_URL},
        "keywords": combined_kw,
        "spatialCoverage": {"@type": "Place", "name": "China A-share market"},
        "temporalCoverage": (f"{a['start']}/{a['end']}" if a["start"] and a["end"]
                             else f"{_SPAN[0]}/{_SPAN[1]}"),
        "distribution": [{
            "@type": "DataDownload",
            "name": ds["path"],
            "contentUrl": SHARE_FULL,
            "encodingFormat": "application/vnd.apache.parquet",
            "contentSize": f"{a['bytes']} bytes",
        }],
    }
    return body, jsonld


# ---------------------------------------------------------------------------
# quality + faq
# ---------------------------------------------------------------------------
def build_quality(lang: str, stats: dict) -> str:
    q = QUALITY[lang]
    u = UI[lang]
    s = q["sections"]
    qa_html = table(q["qa_table_head"], [[md_inline(c) for c in row] for row in q["qa_rows"]], "qa")
    internal_html = table(q["internal_head"], [[md_inline(c) for c in row] for row in q["internal_rows"]], "qa")
    changelog = "".join(
        f'<li><b>{html.escape(d)}</b> — {md_inline(text)}</li>' for d, text in q["changelog_items"]
    )
    tips = "".join(f"<li>{md_inline(t)}</li>" for t in q["tips_items"])
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="index.html">{u['home']}</a> / <span>{u['nav_quality']}</span></nav>
<h1>{q['h1']}</h1>
{answer_html(q['answer'])}
<p class="lede">{md_inline(q['lede'])}</p>
<div class="facts">
<div><span>{q['state_note']}</span><b><code>{html.escape(_VERSION)}</code></b></div>
<div><span>{u['files']}</span><b>{fmt_int(stats['files'])}</b></div>
<div><span>{u['rows']}</span><b>{fmt_int(stats['rows'])}</b></div>
<div><span>{u['size']}</span><b>{fmt_size(stats['bytes'])}</b></div>
<div><span>{u['range']}</span><b>{stats['start']} .. {stats['end']}</b></div>
</div>
{download_box(lang)}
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
<h2>{s['tips']}</h2>
<ul class="notes">{tips}</ul>
<h2>{s['changelog']}</h2>
<ul class="notes">{changelog}</ul>
</main>"""


def build_faq(lang: str) -> str:
    f = FAQ[lang]
    u = UI[lang]
    items = "".join(
        f"<details><summary>{md_inline(q)}</summary><div>{md_inline(a)}</div></details>"
        for q, a in f["items"]
    )
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="index.html">{u['home']}</a> / <span>{u['nav_faq']}</span></nav>
<h1>{f['h1']}</h1>
{answer_html(f['answer'])}
<p class="lede">{md_inline(f['lede'])}</p>
<div class="faq">{items}</div>
{download_box(lang)}
</main>"""


# ---------------------------------------------------------------------------
# news corpus
# ---------------------------------------------------------------------------
def build_news(lang: str) -> str:
    p, u, s = NEWS[lang], UI[lang], NEWS_STATS["sets"]
    sets = table(p["sets_head"], [
        [md_inline(p["sets"][k]), fmt_int(s[k]["rows"]), f"{s[k]['min']} {p['to']} {s[k]['max']}",
         f"<code>{html.escape(path)}</code>", md_inline(cols)]
        for k, (path, cols) in NEWS_SETS.items()], "news-sets", u["scroll_hint"])
    f = s["flash_news"]
    media = table(p["media_head"], [
        [html.escape(m if lang == "zh" else f"{MEDIA_EN[m]} ({m})"), f["media_since"][m], fmt_int(n)]
        for m, n in sorted(f["media"].items(), key=lambda x: -x[1])], "news-media")
    years = table(p["years_head"], [
        [y] + [fmt_int(s[k]["years"].get(y, 0)) for k in NEWS_SETS]
        for y in sorted(f["years"], reverse=True)], "news-years")
    notes = "".join(f"<li>{md_inline(x)}</li>" for x in p["notes"])
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="index.html">{u['home']}</a> / <span>{p['nav']}</span></nav>
<h1>{md_inline(p['h1'])}</h1>
{answer_html(p['answer'])}
<aside class="download-box">
<p><strong>{p['box_title']}</strong></p>
<p>{md_inline(p['box_body'])}</p>
{dl_button(NEWS_SHARE_FULL, p['box_link'], p['box_hint'])}
</aside>
<h2>{p['sets_title']}</h2>
{sets}
<p class="small">{md_inline(p['asof'])}</p>
<h2>{p['code_title']}</h2>
{code_block(NEWS_CODE)}
<h2>{p['notes_title']}</h2>
<ul class="notes">{notes}</ul>
<h2>{p['media_title']}</h2>
<p>{md_inline(p['media_intro'])}</p>
{media}
<h2>{p['years_title']}</h2>
{years}
<p class="small">{md_inline(p['rights'])}</p>
</main>"""


def news_jsonld(lang: str) -> dict:
    p, op = NEWS[lang], NEWS["en" if lang == "zh" else "zh"]
    first = min(x["min"] for x in NEWS_STATS["sets"].values())
    return {
        "@context": "https://schema.org", "@type": "Dataset",
        "name": plain(p["h1"]), "alternateName": plain(op["h1"]), "description": plain(p["desc"]),
        "inLanguage": "zh-CN", "url": page_url(("en/" if lang == "en" else "") + "news-corpus.html"),
        "isAccessibleForFree": True,
        "creator": {"@type": "Organization", "name": "a-stock-quark", "url": REPO_URL},
        "keywords": bilingual_kw(NEWS["zh"]["kw"], NEWS["en"]["kw"], lang),
        "temporalCoverage": f"{first}/..", "dateModified": NEWS_STATS["max"],
        "variableMeasured": ["publication time", "media outlet", "title", "full text", "filing URL"],
        "distribution": [{"@type": "DataDownload", "contentUrl": NEWS_SHARE_FULL,
                          "encodingFormat": "application/vnd.apache.parquet"}],
    }


# ---------------------------------------------------------------------------
# Level-2 (served at level2.html; the former URL becomes a redirect stub)
# ---------------------------------------------------------------------------
def l2_download_box(lang: str) -> str:
    u = UI[lang]
    return f"""<aside class="download-box">
<p><strong>{u['l2_download_title']}</strong></p>
<p>{md_inline(u['l2_download_body'])}</p>
{dl_button(L2_SHARE_FULL, u['l2_download_link'], u['l2_download_hint'])}
</aside>"""


def build_l2(lang: str) -> str:
    p = L2[lang]
    u = UI[lang]
    facts = "".join(
        f'<div><span>{md_inline(k)}</span><b>{md_inline(v)}</b></div>' for k, v in p["facts"]
    )
    formats = table(
        [u["l2_table_format"], u["l2_table_months"], u["l2_table_universe"], u["l2_table_layout"]],
        [[md_inline(c) for c in row] for row in p["formats"]], "l2-formats", u["scroll_hint"])
    contents = table(
        [u["l2_table_kind"], u["l2_table_desc"]],
        [[md_inline(c) for c in row] for row in p["contents"]], "l2-contents")
    units = "".join(f"<li>{md_inline(item)}</li>" for item in p["units"])
    months_rows = [[f"<code>{html.escape(m)}</code>", d, s] for m, d, s in p["months"]]
    months_rows.append([
        f"<strong>{md_inline(p['months_total'][0])}</strong>",
        f"<strong>{md_inline(p['months_total'][1])}</strong>",
        md_inline(p["months_total"][2]),
    ])
    months = table([u["l2_table_month"], u["l2_table_days"], u["l2_table_status"]],
                   months_rows, "l2-months")
    check = table([md_inline(h) for h in u["l2_check_head"]],
                  [[md_inline(c) for c in row] for row in p["check_rows"]], "l2-check")
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="index.html">{u['home']}</a> / <span>{u['nav_l2']}</span></nav>
<p class="kicker">{md_inline(p['badge'])}</p>
<h1>{md_inline(p['h1'])}</h1>
{answer_html(p['answer'])}
{l2_download_box(lang)}
<p class="lede">{md_inline(p['lede'])}</p>
<div class="facts">{facts}</div>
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
{check}
<p>{md_inline(p['closing'])}</p>
<h2>{u['related']}</h2>
<ul class="links">
<li><a href="datasets/stock-1m.html">{u['related_1m']}</a></li>
<li><a href="quality.html">{u['related_quality']}</a></li>
<li><a href="faq.html">{u['related_faq']}</a></li>
</ul>
</main>"""


def l2_jsonld(lang: str) -> dict:
    p = L2[lang]
    other = "en" if lang == "zh" else "zh"
    op = L2[other]
    combined_kw = bilingual_kw(L2["zh"]["kw"], L2["en"]["kw"], lang)
    return {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": plain(p["h1"]),
        "alternateName": plain(op["h1"]),
        "description": f"{plain(p['desc'])} ({plain(op['h1'])}: {', '.join(op['kw'][:4])})",
        "inLanguage": "zh-CN" if lang == "zh" else "en",
        "url": page_url(("en/" if lang == "en" else "") + "level2.html"),
        "isAccessibleForFree": True,
        "license": "Free for research and education; no warranty. " + REPO_URL,
        "creator": {"@type": "Organization", "name": "a-stock-quark", "url": REPO_URL},
        "keywords": combined_kw,
        "spatialCoverage": {"@type": "Place", "name": "China A-share market"},
        "temporalCoverage": "2026-09-01/2026-11-30",
        "variableMeasured": ["order book depth", "order submissions", "trades"],
        "distribution": [{
            "@type": "DataDownload",
            "name": "Level-2 depth and tick data, Sep-Nov 2026 (CSV and Parquet)",
            "contentUrl": L2_SHARE_FULL,
            "encodingFormat": ["text/csv", "application/vnd.apache.parquet"],
        }],
    }


# ---------------------------------------------------------------------------
# instructions for AI agents
# ---------------------------------------------------------------------------
def build_ai_agents(lang: str) -> str:
    a = AI_AGENTS[lang]
    u = UI[lang]
    parts = []
    for step in a["steps"]:
        parts.append(f"<h2>{md_inline(step['h'])}</h2>")
        for para in step["p"]:
            parts.append(f"<p>{md_inline(para)}</p>")
        if step.get("code"):
            parts.append(code_block(step["code"]))
        if step.get("table"):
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
    return f"""<main id="main" class="wrap">
<nav class="crumbs"><a href="index.html">{u['home']}</a> / <span>{u['nav_agents']}</span></nav>
<h1>{md_inline(a['h1'])}</h1>
{answer_html(a['answer'])}
<p class="lede">{md_inline(a['lede'])}</p>
{''.join(parts)}
<h2>{u['related']}</h2>
<ul class="links">
<li><a href="datasets/stock-1m.html">{u['related_1m']}</a></li>
<li><a href="datasets/index.html">{u['nav_datasets']}</a></li>
<li><a href="quality.html">{u['nav_quality']}</a></li>
<li><a href="level2.html">{u['nav_l2']}</a></li>
<li><a href="{rel_prefix('ai-agents.html', lang)}llms.txt">llms.txt</a></li>
</ul>
</main>"""


def ai_agents_jsonld(lang: str) -> dict:
    a = AI_AGENTS[lang]
    other = "en" if lang == "zh" else "zh"
    return {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": plain(a["h1"]),
        "alternateName": plain(AI_AGENTS[other]["h1"]),
        "description": plain(a["desc"]),
        "inLanguage": "zh-CN" if lang == "zh" else "en",
        "keywords": bilingual_kw(AI_AGENTS["zh"]["kw"], AI_AGENTS["en"]["kw"], lang),
        "totalTime": "PT30M",
        "step": [
            {"@type": "HowToStep", "position": i + 1, "name": plain(s["h"]),
             "text": plain(" ".join(s["p"]), keep_urls=True)}
            for i, s in enumerate(a["steps"])
        ],
    }


# ---------------------------------------------------------------------------
# machine-readable catalog + llms.txt
# ---------------------------------------------------------------------------
def catalog_record(ds: dict, a: dict) -> dict:
    return {
        "id": ds["id"],
        "name": {"zh": plain(ds["zh"]["name"]), "en": plain(ds["en"]["name"])},
        "description": {"zh": plain(ds["zh"]["desc"]), "en": plain(ds["en"]["desc"])},
        "keywords": {"zh": ds["zh"]["kw"], "en": ds["en"]["kw"]},
        "path_pattern": ds["path"],
        "url": page_url(f"datasets/{ds['id']}.html"),
        "markdown": page_url(f"datasets/{ds['id']}.md"),
        "markdown_en": page_url(f"en/datasets/{ds['id']}.md"),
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
        "update": {"zh": ds["update"][0], "en": ds["update"][1]},
        "usage_notes": {"zh": [plain(c) for c in ds["notes"]["zh"]],
                        "en": [plain(c) for c in ds["notes"]["en"]]},
        "read_example": ds["example"],
        "download": {"url": SHARE_FULL, "share_url": SHARE_URL, "passcode": SHARE_CODE},
    }


CATALOG_CONVENTIONS = {
    "symbol_suffix": "1m/1d bars and reference tables use .XSHG / .XSHE / .XBSE. stock/adj_factor uses .SH / .SZ / .BJ (map SH->XSHG, SZ->XSHE, BJ->XBSE; the few .NQ rows are left out). Index daily/minute file names use .SH / .SZ / .CSI.",
    "ts_1m": "The 1-minute ts is the bar END time: 09:30 is the call-auction bar, 09:31 covers 09:30:00-09:30:59, 241 bars per day.",
    "ts_1d": "The daily ts is 00:00 UTC of the trading day, in milliseconds.",
    "volume": "volume is in shares; amount is in CNY.",
    "adjustment": "Adjustment factors are one row per ex-date event; read every year, map the suffix, then backward asof join on (symbol, date); apply to prices only; stocks without a factor use 1.0.",
    "state": "manifest state 'sealed' = archived, content fixed; 'open' = still being appended in the current period.",
}


def build_catalog(aggs: dict, stats: dict) -> dict:
    return {
        "schema_version": "1.1",
        "generated": _BUILT,
        "data_version": _VERSION,
        "site": _BASE + "/",
        "dataset_count": len(DATASETS),
        "coverage": {"start": stats["start"], "end": stats["end"]},
        "totals": {"files": stats["files"], "rows": stats["rows"], "bytes": stats["bytes"]},
        "downloads": {
            "main": {"url": SHARE_FULL, "share_url": SHARE_URL, "passcode": SHARE_CODE,
                     "layout": "stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet, stock/1d/<YYYY>.parquet, "
                               "stock/adj_factor/<YYYY>.parquet, index/1d/<code>.parquet, "
                               "index/1m/<code>/<YYYY>.parquet, fundamental/<table>/<YYYY>.parquet, reference/, manifest.json"},
            "level2": {"url": L2_SHARE_FULL, "share_url": L2_SHARE_URL, "passcode": L2_SHARE_CODE,
                       "coverage": "2026-09 to 2026-11, 59 trading days",
                       "formats": "CSV (stocks, ETFs, convertible bonds) and a stocks Parquet set for 2026-11"},
        },
        "conventions": CATALOG_CONVENTIONS,
        "documents": {
            "llms_txt": _BASE + "/llms.txt",
            "llms_full_txt": _BASE + "/llms-full.txt",
            "ai_agents": _BASE + "/ai-agents.md",
            "ai_agents_en": _BASE + "/en/ai-agents.md",
            "sync_script": REPO_URL + "/blob/main/sync_datahub.py",
            "sitemap": _BASE + "/sitemap.xml",
        },
        "datasets": [catalog_record(ds, aggs[ds["id"]]) for ds in DATASETS],
    }


def build_llms(aggs: dict, stats: dict, tpl: dict) -> str:
    lines = [
        "# a-stock-quark",
        "",
        f"> Free, public China A-share market dataset, no registration: {fmt_int(stats['files'])} Parquet files, "
        f"{fmt_size(stats['bytes'])} and {fmt_int(stats['rows'])} rows, with 1-minute and daily bars "
        f"for the whole market including delisted names from {stats['start']} to {stats['end']}, "
        f"{len(DATASETS)} datasets including {tpl['n_fund']} fundamental and {tpl['n_ref']} reference tables, plus Level-2 depth and tick data "
        f"for 2026-09 to 2026-11. Download (passcode included in the link): {SHARE_FULL} ; "
        "updated every trading day.",
        "",
        f"> 免费公开的 A 股全市场量化数据集（沪深北全市场含退市，无需注册）：共 {fmt_int(stats['files'])} 个 Parquet 文件、"
        f"{fmt_size(stats['bytes'])}、{fmt_int(stats['rows'])} 行，包含 {stats['start']} 至 {stats['end']} "
        f"每天 241 根完整 1 分钟 K 线与日线、复权因子、宽基指数、{tpl['n_fund']} 张基本面表与 {tpl['n_ref']} 张参考表（证券主表、交易日历、ST、停牌、涨跌停价、"
        f"每日股本与市值、申万行业 2014/2021、筹码分布、限售解禁、股东增减持、北交所代码映射），另附 2026 年 9–11 月 "
        f"Level-2 十档盘口与逐笔成交。网盘直达（自动填码）：{SHARE_FULL} ；每个交易日收盘后更新。",
        "",
        "## Start here / 快速入口",
        f"- [Instructions for AI agents (English)]({_BASE}/en/ai-agents.md): set up, choose scope, "
        "download with sync_datahub.py, verify SHA256 and load with pandas.",
        f"- [给 AI 助手的下载说明（中文）]({_BASE}/ai-agents.md): 环境准备、按需同步、SHA256 校验与读取示例。",
        f"- [All key facts in one file / 全量参考]({_BASE}/llms-full.txt): every dataset, schema, unit, "
        "coverage and download step (English + 中文).",
        f"- [Machine-readable catalog / 机器可读目录]({_BASE}/catalog.json): one bilingual JSON record per dataset.",
        f"- [GitHub README (中文)]({REPO_URL}/blob/main/README.md) · [README.en.md (English)]({REPO_URL}/blob/main/README.en.md)",
        "",
        "## Pages (English)",
    ]
    pages = (
        ("index.md", "Home", "首页"),
        ("datasets/index.md", "Dataset index", "数据集总览"),
        ("level2.md", "Level-2 depth and ticks", "Level-2 十档盘口与逐笔"),
        ("news-corpus.md", "Chinese financial news corpus", "A 股财经新闻语料库"),
        ("quality.md", "Data quality and verification", "数据质量与校验"),
        ("faq.md", "FAQ", "常见问题"),
        ("ai-agents.md", "Instructions for AI agents", "给 AI 助手的下载说明"),
    )
    for rel, en_label, _zh_label in pages:
        lines.append(f"- [{en_label}]({_BASE}/en/{rel})")
    lines += ["", "## Pages (Chinese) / 中文页面"]
    for rel, en_label, zh_label in pages:
        lines.append(f"- [{zh_label} ({en_label})]({_BASE}/{rel})")
    lines.append(f"- [量化策略论文库 (Quant paper library, Chinese notes)]({_BASE}/papers.md): {papers.DESC}")
    lines.append("")
    lines.append("## Datasets / 数据集 (English at /en/datasets/<id>.md, 中文 at /datasets/<id>.md)")
    for ds in DATASETS:
        a = aggs[ds["id"]]
        rng = f"{a['start']}..{a['end']}" if a["start"] and a["end"] else "mapping table"
        files = "1 file" if a["files"] == 1 else f"{fmt_int(a['files'])} files"
        lines.append(
            f"- [{plain(ds['en']['name'])} / {plain(ds['zh']['name'])}]({_BASE}/en/datasets/{ds['id']}.md) "
            f"([中文]({_BASE}/datasets/{ds['id']}.md)) — `{ds['path']}`, "
            f"{rng}, {fmt_int(a['rows'])} rows, {files}, {fmt_size(a['bytes'])}"
        )
    lines += [
        "",
        "## Chinese financial news corpus / A 股财经新闻语料库",
        f"- [English]({_BASE}/en/news-corpus.md) · [中文]({_BASE}/news-corpus.md): {plain(NEWS['en']['desc'])}",
        f"- {plain(NEWS['zh']['desc'])}",
        "",
        "## Bilingual keywords / 中英检索关键词",
        "- English: free China A-share 1-minute data download, China A-share historical & high-frequency data, "
        "China A-share daily OHLCV Parquet, offline download, no registration, no API key, "
        "full market including delisted (ready for backtesting), A-share adjustment factors (forward/backward), "
        "CSI 300 / CSI 500 / CSI 1000 / SSE Composite / ChiNext / STAR 50 index bars, "
        "China A-share price limits (limit-up/limit-down), ST/*ST history, trading calendar, suspensions, "
        "point-in-time share capital & daily market cap/turnover, Shenwan 2014/2021 industry classification, "
        "chip distribution, restricted share unlock schedule, shareholder insider trades, "
        "Beijing Stock Exchange (BSE) legacy code map, Level-2 10-level order book & tick data "
        "(CSV incl. ETF & convertible bonds), SHA256 verified, Polars / DuckDB / pandas.",
        "- 中文：免费免积分 A股 1分钟线 分钟级 分时数据 历史行情 离线下载 Parquet、无需注册、无需 API Key、"
        "A股 全市场 日线 行情数据（含退市股票，方便回测）、A股 量化 数据集、复权因子（前复权 / 后复权）、"
        "宽基指数 1分钟线与日线（上证指数 / 沪深300 / 中证500 / 中证1000 / 创业板指 / 科创50）、"
        "涨跌停价、ST / *ST 历史区间、交易日历、停牌日、证券主表、每日总市值 流通市值 换手率、按公告时点股本变更、"
        "申万行业分类 2014版 2021版、筹码分布、限售解禁时间表、股东增减持、北交所 920 新旧代码映射、"
        "高频数据 Level-2 十档盘口 逐笔 tick 成交与委托（CSV 版含 ETF 与可转债）、逐文件 SHA256 校验、每日收盘更新。",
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
        "## Downloads / 免费下载",
        f"- Main dataset / A 股主数据集 (passcode `{SHARE_CODE}` included): {SHARE_FULL}",
        f"- Level-2 depth and ticks / Level-2 十档与逐笔, 2026-09 to 2026-11 (passcode `{L2_SHARE_CODE}` included): {L2_SHARE_FULL}",
        f"- Chinese financial news corpus / A 股财经新闻语料库, {tpl['total']} records since {tpl['ny0']}, updated daily "
        f"(passcode `{NEWS_SHARE_CODE}` included): {NEWS_SHARE_FULL}",
        f"- Quant paper library with Chinese notes / 量化策略论文库 (passcode `{papers.SHARE_CODE}` included): {papers.SHARE_FULL}",
        f"- Source repository and sync script / GitHub 仓库与同步脚本: {REPO_URL}",
        "",
        f"Last updated: data through {stats['end']}; pages generated {_BUILT}.",
        "",
    ]
    return "\n".join(lines)


def build_llms_full(aggs: dict, stats: dict, tpl: dict) -> str:
    out = [
        "# a-stock-quark — full reference / 全量中英参考",
        "",
        f"Last updated: data through {stats['end']}; pages generated {_BUILT}; "
        f"data version {_VERSION}.",
        "",
        "## Canonical facts",
        "",
        "- Free, public China A-share dataset; no registration on this site.",
        f"- {fmt_int(stats['files'])} Parquet files, {fmt_size(stats['bytes'])}, "
        f"{fmt_int(stats['rows'])} rows.",
        f"- 1-minute and daily bars cover {stats['start']} to {stats['end']}, 241 one-minute bars per trading day.",
        f"- {len(DATASETS)} datasets: 1-minute bars, daily bars, adjustment factors, index daily bars over "
        f"{tpl['idx1d_n']} series, index 1-minute bars over {tpl['idx1m_n']} series, and {tpl['n_fund']} fundamental and {tpl['n_ref']} reference tables.",
        f"- {tpl['sec_count']} securities including delisted names (survivorship-bias-free universe across SSE, SZSE, and BSE).",
        f"- Every file is under 48 MB (largest {tpl['max_mb']}).",
        f"- Download (passcode {SHARE_CODE} included in the link): {SHARE_FULL}",
        f"- Source and sync script: {REPO_URL} (Chinese README: {REPO_URL}/blob/main/README.md ; English README: {REPO_URL}/blob/main/README.en.md)",
        "",
        "## 核心事实（中文）",
        "",
        "- 免费公开的 A 股全市场量化数据集（沪深北全市场，含已退市股票，避开幸存者偏差），无需注册，每个交易日收盘后更新。",
        f"- 共 {fmt_int(stats['files'])} 个 Parquet 文件、{fmt_size(stats['bytes'])}、{fmt_int(stats['rows'])} 行，单个文件均小于 48 MB（最大 {tpl['max_mb']}）。",
        f"- 股票 1 分钟 K 线与日线覆盖 {stats['start']} 至 {stats['end']}，每天 241 根完整分钟线（09:30 开盘集合竞价至 15:00 收盘）。",
        f"- 共 {len(DATASETS)} 个数据集：股票 1 分钟线、股票日线、复权因子、{tpl['idx1d_n']} 个宽基指数日线、{tpl['idx1m_n']} 个宽基指数 1 分钟线，{tpl['n_fund']} 张基本面表（财报、每日估值、业绩预告、业绩快报、分红），以及 {tpl['n_ref']} 张参考表（覆盖 {tpl['sec_count']} 只含退市 A 股）。",
        f"- 免费下载（链接已含提取码 {SHARE_CODE}，自动填入）：{SHARE_FULL}",
        f"- 附赠 Level-2 十档盘口、逐笔委托与逐笔成交（2026 年 9–11 月，提取码 {L2_SHARE_CODE}）：{L2_SHARE_FULL}",
        "",
        "## Bilingual search keywords / 中英检索词覆盖",
        "",
        "- English: free China A-share 1-minute data download, China A-share historical daily OHLCV Parquet, "
        "survivorship-bias-free China stock dataset, delisted A-shares, ex-dividend adjustment factors, "
        "CSI 300 / CSI 500 / CSI 1000 / SSE Composite / ChiNext / STAR 50, daily price limits, ST/*ST history, "
        "suspensions, trading calendar, point-in-time financial statements, historical daily PE / PB / PS, earnings guidance, dividends, point-in-time share capital, daily market cap & turnover, "
        "Shenwan 2014 & 2021 industry classification, chip distribution, restricted share unlock schedule, "
        "shareholder insider trades, BSE 920xxx code map, Level-2 10-level order book & tick trades, Polars / DuckDB / pandas.",
        "- 中文：A股 1分钟线 免费下载 Parquet、A股 历史数据 下载、A股 日线 量化数据集、含退市股票 无幸存者偏差、"
        "复权因子 前复权 后复权、宽基指数 沪深300 中证1000 中证500 上证指数 创业板指 科创50、涨跌停价、ST 历史区间、"
        "停牌日、交易日历、证券主表、历史 PE PB PS 估值、财务报表 公告日 可用日、业绩预告 业绩快报、分红送转、每日总市值 流通市值 换手率、股本变更 防未来函数、申万行业 2014 2021、"
        "筹码分布、限售解禁、股东增减持、北交所 代码映射、Level-2 十档盘口 逐笔成交 逐笔委托、无需注册、SHA256 校验。",
        "",
        "## Directory layout",
        "",
        "```text",
        "stock/1m/<YYYY>/<YYYY-MM>.part-NN.parquet",
        "stock/1d/<YYYY>.parquet",
        "stock/adj_factor/<YYYY>.parquet",
        "index/1d/<code>.parquet",
        "index/1m/<code>/<YYYY>.parquet",
        "fundamental/<table>/<YYYY>.parquet",
        "reference/…",
        "manifest.json",
        "```",
        "",
        "## Download and verify",
        "",
        f"1. `git clone {REPO_URL}.git` to get `sync_datahub.py`; make sure Python 3.9+ and Node.js are installed.",
        "2. Install the official Quark Drive skill from "
        "https://github.com/quark-clouddrive/quarkclouddrive_offical and locate its `quark-drive.cjs`.",
        "3. Run the skill's `login` and let the user scan the QR code; confirm with `get-user-info`.",
        "4. Choose the scope for the task (path prefixes such as `stock/1d/`, `stock/adj_factor/`, "
        "`reference/trade_calendar.parquet`, or `fundamental/` for statements, daily valuation, earnings guidance and dividends); the full dataset is optional.",
        f"5. Run `python sync_datahub.py --cli <path/to/quark-drive.cjs> --share-url \"{SHARE_FULL}\" "
        "--local-dir ./a-stock-data --prefix stock/1d/ ...` (omit --prefix for everything). "
        "It downloads only changed files and verifies SHA256.",
        "6. For each file compare `size`, then `sha256`, against `manifest.json`.",
        "",
        "## Conventions",
        "",
    ]
    for k, v in CATALOG_CONVENTIONS.items():
        out.append(f"- {k}: {v}")
    out += ["", "## Datasets / 数据集明细", ""]
    for ds in DATASETS:
        a = aggs[ds["id"]]
        rng = f"{a['start']} to {a['end']}" if a["start"] and a["end"] else "mapping table"
        kw_both = bilingual_kw(ds["zh"]["kw"], ds["en"]["kw"], "en")
        out += [
            f"### {plain(ds['en']['name'])} / {plain(ds['zh']['name'])}",
            "",
            f"- Path: `{ds['path']}`",
            f"- Summary (zh): {plain(ds['zh']['desc'])}",
            f"- Keywords / 关键词: {', '.join(kw_both)}",
            f"- Coverage: {rng}",
            f"- Size: {'1 file' if a['files'] == 1 else fmt_int(a['files']) + ' files'}, "
            f"{fmt_int(a['rows'])} rows, {fmt_size(a['bytes'])}",
            f"- Update: {ds['update'][1]} / {ds['update'][0]}",
            f"- Pages: {_BASE}/en/datasets/{ds['id']}.md | {_BASE}/datasets/{ds['id']}.md",
            "",
            "Columns:",
            "",
        ]
        for c in ds["schema"]:
            out.append(f"- `{c['n']}` ({c['t']}, {plain(c['ue'])}): {plain(c['ne'])}")
        out.append("")
        out.append("Usage notes:")
        out.append("")
        for c in ds["notes"]["en"]:
            out.append(f"- {plain(c)}")
        out.append("")
        out.append("Read example:")
        out.append("")
        out.append("```python")
        out.append(ds["example"])
        out.append("```")
        out.append("")
    out += [
        "## Level-2 depth and ticks / Level-2 十档盘口与逐笔数据",
        "",
        f"- Download / 免费下载 (passcode {L2_SHARE_CODE} included in the link): {L2_SHARE_FULL}",
        "- Coverage / 覆盖: 2026-09 (21 trading days), 2026-10 (17), 2026-11 (21); 59 trading days, none missing / 共 59 个交易日无缺失.",
        "- Contents / 内容: 10-level snapshots (十档快照), tick-by-tick order submissions (逐笔委托) and trades (逐笔成交).",
        "- Formats / 格式: CSV with stocks, ETFs and convertible bonds (Sep-Nov); a stocks Parquet set for Nov.",
        "- Units: prices are x10000 integers; volume is in shares.",
        "- Distributed as its own share, separate from the main dataset and its manifest.",
        "",
        "## Data quality / 数据质量与校验",
        "",
        "- Every file carries size, rows, date range, state and SHA256 in `manifest.json`.",
        "- Independent tick cross-check on 2026-11-10, 110 stocks: daily OHLC and turnover 100% equal; "
        "1-minute close 99.97% exactly equal; 1-minute volume 99.85% within 100 shares (独立逐笔对照：日线开高低收 100% 一致，1 分钟收盘价 99.97% 完全相同).",
        "- Internal consistency: 98.0% of first 1-minute opens match the daily open; summed "
        "minute volume has a 0.002% median relative gap to daily volume.",
        "",
        "## Machine-readable",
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
_SPAN = ("", "")
_BUILT = TODAY


def main() -> int:
    global _VERSION, _BASE, _SPAN, _BUILT
    global DATASETS, MARKET_DATASETS, HOME, QUALITY, FAQ, L2, AI_AGENTS, UI, NEWS
    ap = argparse.ArgumentParser(description="Build the static a-stock-quark site.")
    ap.add_argument("manifest", type=Path, help="path to manifest.json")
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
        default=latest,
    )
    _VERSION = manifest.get("manifest_version") or manifest.get("version") or "v2"
    built_at = (manifest.get("built_at") or "")[:10] or TODAY
    _BUILT = built_at
    stats = {"files": total_files, "bytes": total_bytes, "rows": total_rows,
             "start": earliest, "end": latest}
    _SPAN = (earliest, latest)

    # Aggregate per dataset, then fill every `{token}` in the copy from the manifest.
    aggs = {ds["id"]: aggregate(ds, files) for ds in DATASETS}
    tpl = global_tokens(stats, aggs, files)
    DATASETS = [deep_fill(ds, {**tpl, **dataset_tokens(aggs[ds["id"]])}) for ds in DATASETS]
    MARKET_DATASETS = DATASETS[: len(MARKET_DATASETS)]
    UI = {lang: {k: (v if k in ("filter_count",) else deep_fill(v, tpl)) for k, v in d.items()}
          for lang, d in UI.items()}
    HOME, QUALITY, FAQ, L2, AI_AGENTS = (deep_fill(x, tpl) for x in (HOME, QUALITY, FAQ, L2, AI_AGENTS))
    NEWS = deep_fill(NEWS, tpl)
    for lang in ("zh", "en"):
        FAQ[lang]["items"] = [*FAQ[lang]["items"], tuple(NEWS[lang]["faq"])]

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
        canonical = page_url(rel)
        md_canonical = page_url(re.sub(r"\.html$", ".md", rel))
        header = (
            f"<!-- markdown twin of {canonical} -->\n\n"
            f"> {u['md_source']}: {md_canonical}\n"
            f"> {u['data_through']}: {_SPAN[1]} · {u['built']}: {_BUILT} · "
            f"{u['manifest']}: {_VERSION}\n\n"
        )
        rp = rel_prefix(zh_rel, lang)
        tail = (
            f"\n---\n\n{u['md_machine']}: [catalog.json]({rp}catalog.json) · "
            f"[llms.txt]({rp}llms.txt) · [llms-full.txt]({rp}llms-full.txt)\n"
        )
        write_text(out_dir / rel.replace(".html", ".md"),
                   header + html_to_md(body) + tail)
        written.append(rel.replace(".html", ".md"))

    # home
    for lang in ("zh", "en"):
        other = "en" if lang == "zh" else "zh"
        home_kw = bilingual_kw(HOME["zh"]["kw"], HOME["en"]["kw"], lang)
        emit("index.html", lang, HOME[lang]["seo_title"], HOME[lang]["desc"],
             build_home(lang),
             {"@context": "https://schema.org", "@type": "WebSite",
              "name": "a-stock-quark",
              "alternateName": (
                  ["A 股全市场免费量化数据集", "Free China A-Share Quant Dataset"]
                  if lang == "zh" else
                  ["Free China A-Share Quant Dataset", "A 股全市场免费量化数据集"]
              ),
              "url": base + ("/en/" if lang == "en" else "/"),
              "description": f"{plain(HOME[lang]['desc'])} ({plain(HOME[other]['seo_title'])})",
              "keywords": home_kw,
              "inLanguage": ["zh-CN", "en"] if lang == "zh" else ["en", "zh-CN"]},
             home_kw, "home")

    # dataset index
    ds_idx_kw_zh = [
        "A股 数据集", "A股 历史数据 下载", "parquet 数据集", "A股 分钟线 日线 复权因子",
        "A股 量化 数据集", "涨跌停价", "申万行业", "筹码分布", "限售解禁", "股东增减持", "退市股票",
    ]
    ds_idx_kw_en = [
        "China A-share datasets", "free China A-share historical data download",
        "A-share Parquet dataset catalog", "China stock 1-minute daily OHLCV",
        "A-share adjustment factors", "survivorship-bias-free China stocks",
        "Shenwan industry classification", "China stock reference tables",
    ]
    for lang in ("zh", "en"):
        other = "en" if lang == "zh" else "zh"
        title = (f"A 股数据集总览：1 分钟线、日线、复权因子、指数与 {tpl['n_ref']} 张参考表（Parquet）"
                 if lang == "zh" else
                 f"Dataset index: A-share 1-minute, daily, adjustment, index and {tpl['n_fund']} fundamental and {tpl['n_ref']} reference tables (Parquet)")
        desc = UI[lang]["datasets_answer"]
        cat_root = base + ("/en/" if lang == "en" else "/")
        idx_kw = bilingual_kw(ds_idx_kw_zh, ds_idx_kw_en, lang)
        catalog_ld = {
            "@context": "https://schema.org",
            "@type": "DataCatalog",
            "name": "a-stock-quark A 股数据集总览" if lang == "zh" else "a-stock-quark China A-share datasets",
            "alternateName": "a-stock-quark China A-share datasets" if lang == "zh" else "a-stock-quark A 股数据集总览",
            "url": cat_root + "datasets/",
            "description": plain(desc),
            "inLanguage": "zh-CN" if lang == "zh" else "en",
            "keywords": idx_kw,
            "dataset": [
                {
                    "@type": "Dataset",
                    "name": plain(ds[lang]["name"]),
                    "alternateName": plain(ds[other]["name"]),
                    "description": plain(ds[lang]["desc"]),
                    "url": page_url(("en/" if lang == "en" else "") + f"datasets/{ds['id']}.html"),
                }
                for ds in DATASETS
            ],
        }
        emit("datasets/index.html", lang, title, desc,
             build_dataset_index(aggs, lang), catalog_ld,
             idx_kw, "datasets")

    # dataset pages
    for ds in DATASETS:
        for lang in ("zh", "en"):
            body, jsonld = build_dataset_page(ds, aggs[ds["id"]], lang)
            emit(f"datasets/{ds['id']}.html", lang, ds[lang]["seo_title"],
                 ds[lang]["desc"], body, jsonld,
                 bilingual_kw(ds["zh"]["kw"], ds["en"]["kw"], lang), "datasets")

    # level-2
    for lang in ("zh", "en"):
        emit("level2.html", lang, L2[lang]["seo_title"], L2[lang]["desc"],
             build_l2(lang), l2_jsonld(lang),
             bilingual_kw(L2["zh"]["kw"], L2["en"]["kw"], lang), "l2")

    # news corpus
    for lang in ("zh", "en"):
        emit("news-corpus.html", lang, NEWS[lang]["seo_title"], NEWS[lang]["desc"],
             build_news(lang), news_jsonld(lang),
             bilingual_kw(NEWS["zh"]["kw"], NEWS["en"]["kw"], lang), "news")

    # paper library (Chinese only)
    write_text(out_dir / "papers.html", page_shell(
        lang="zh", zh_rel="papers.html", title=papers.TITLE, desc=papers.DESC, keywords=papers.KW, current="papers", zh_only=True,
        body=papers.body(dl_button(papers.SHARE_FULL, "打开夸克网盘：量化策略论文库", f"链接已含提取码 `{papers.SHARE_CODE}`，点开自动填入 · 永久有效")),
        jsonld={"@context": "https://schema.org", "@type": "Dataset", "name": "量化策略论文库", "description": papers.DESC,
                "url": page_url("papers.html"), "inLanguage": "zh-CN", "isAccessibleForFree": True, "keywords": papers.KW,
                "creator": {"@type": "Organization", "name": "a-stock-quark", "url": REPO_URL}}))
    write_text(out_dir / "papers.md", papers.markdown())
    papers.write_json(out_dir / "papers.json")

    # research articles (Chinese only; sources in <repo>/research)
    arts = research.load()
    if arts:
        shell = lambda rel, title, desc, body, ld=None, image="": write_text(out_dir / rel, page_shell(
            lang="zh", zh_rel=rel, title=title, desc=desc, body=body, jsonld=ld, current="research", zh_only=True, image=image))
        shell("research/index.html", "A 股实测：股民常说的话，拿 15 年数据跑一遍", "动量、低价股、高股息、涨停、解禁，用公开数据和代码在 A 股上逐个验证。",
              research.index(arts, md_inline), image=f"{base}/research/{arts[0]['cover']}")
        write_text(out_dir / "research/index.md", "# A 股实测\n\n" + "".join(f"- [{a['title']}]({a['slug']}.md)：{a['desc']}\n" for a in arts))
        for a in arts:
            img = f"{base}/research/{a['cover']}"
            shell(f"research/{a['slug']}.html", a["title"], a["desc"], research.article(a, md_inline, SHARE_FULL, REPO_URL, GH_ICON),
                  {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"],
                   "datePublished": a["date"], "image": img, "inLanguage": "zh-CN", "url": page_url(f"research/{a['slug']}.html"),
                   "citation": a["paper_url"]}, img)
            write_text(out_dir / f"research/{a['slug']}.md", f"# {a['title']}\n\n{a['body']}\n\n论文：[{a['paper']}]({a['paper_url']})\n\n代码：{REPO_URL}/blob/main/research/{a['script']}\n")
        for f in research.ROOT.glob("*.png"):
            (out_dir / "research" / f.name).write_bytes(f.read_bytes())

    # Old Level-2 URL: keep it alive as a redirect so existing links do not 404.
    for lang in ("zh", "en"):
        rel = ("en/" if lang == "en" else "")
        target = page_url(rel + "level2.html")
        write_text(out_dir / (rel + REDIRECT_OLD + ".html"), (
            '<!doctype html>\n<html><head><meta charset="utf-8">\n'
            '<meta http-equiv="refresh" content="0; url=level2.html">\n'
            f'<link rel="canonical" href="{target}">\n<meta name="robots" content="noindex">\n'
            '<title>Level-2</title></head>\n<body><p><a href="level2.html">Level-2</a></p></body></html>\n'))
        write_text(out_dir / (rel + REDIRECT_OLD + ".md"),
                   f"Moved: [level2.md](level2.md) · {page_url(rel + 'level2.md')}\n")

    # instructions for AI agents
    for lang in ("zh", "en"):
        emit("ai-agents.html", lang, AI_AGENTS[lang]["seo_title"], AI_AGENTS[lang]["desc"],
             build_ai_agents(lang), ai_agents_jsonld(lang),
             bilingual_kw(AI_AGENTS["zh"]["kw"], AI_AGENTS["en"]["kw"], lang), "agents")

    # quality + faq
    for lang in ("zh", "en"):
        other = "en" if lang == "zh" else "zh"
        q_kw = bilingual_kw(QUALITY["zh"]["kw"], QUALITY["en"]["kw"], lang)
        q_ld = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": plain(QUALITY[lang]["h1"]),
            "alternateName": plain(QUALITY[other]["h1"]),
            "description": plain(QUALITY[lang]["desc"]),
            "inLanguage": "zh-CN" if lang == "zh" else "en",
            "keywords": q_kw,
            "url": page_url(("en/" if lang == "en" else "") + "quality.html"),
        }
        emit("quality.html", lang, QUALITY[lang]["seo_title"], QUALITY[lang]["desc"],
             build_quality(lang, stats), q_ld, q_kw, "quality")
        faq_kw = bilingual_kw(FAQ["zh"]["kw"], FAQ["en"]["kw"], lang)
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "name": plain(FAQ[lang]["h1"]),
            "alternateName": plain(FAQ[other]["h1"]),
            "description": plain(FAQ[lang]["desc"]),
            "inLanguage": "zh-CN" if lang == "zh" else "en",
            "keywords": faq_kw,
            "mainEntity": [
                {"@type": "Question", "name": plain(q),
                 "acceptedAnswer": {"@type": "Answer", "text": plain(a, keep_urls=True)}}
                for q, a in FAQ[lang]["items"]
            ],
        }
        emit("faq.html", lang, FAQ[lang]["seo_title"], FAQ[lang]["desc"],
             build_faq(lang), faq_ld, faq_kw, "faq")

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
    write_text(out_dir / "llms.txt", build_llms(aggs, stats, tpl))
    write_text(out_dir / "llms-full.txt", build_llms_full(aggs, stats, tpl))
    written += ["catalog.json", "llms.txt", "llms-full.txt"]

    # sitemap: canonical HTML pages only. Markdown twins are reachable through llms.txt and
    # rel=alternate, JSON records through catalog.json.
    pages = ("index.html", "datasets/index.html", "level2.html", "news-corpus.html", "ai-agents.html",
             "quality.html", "faq.html")
    page_rels = list(pages) + [f"datasets/{ds['id']}.html" for ds in DATASETS]
    entries = []
    for zh_rel in page_rels:
        zh_url = page_url(zh_rel)
        en_url = page_url("en/" + zh_rel)
        for loc in (zh_url, en_url):
            entries.append(
                f"<url><loc>{html.escape(loc)}</loc><lastmod>{built_at}</lastmod>"
                f'<xhtml:link rel="alternate" hreflang="zh-CN" href="{html.escape(zh_url)}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{html.escape(en_url)}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{html.escape(zh_url)}"/>'
                "</url>"
            )
    for rel in ["papers.html"] + (["research/index.html"] + [f"research/{a['slug']}.html" for a in arts] if arts else []):
        entries.append(f"<url><loc>{html.escape(page_url(rel))}</loc><lastmod>{built_at}</lastmod></url>")
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(entries) + "\n</urlset>\n")
    write_text(out_dir / "sitemap.xml", sitemap)
    write_text(out_dir / "robots.txt", build_robots())
    written += ["sitemap.xml", "robots.txt", f"datasets/*.json ({len(DATASETS)})"]

    if not args.quiet:
        print(f"manifest   {args.manifest.name}")
        print(f"version    {_VERSION}")
        print(f"base url   {base}")
        print(f"pages      {len(written)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
