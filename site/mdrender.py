"""Minimal, dependency-free HTML -> Markdown renderer for the generated pages.

The site builders emit a small, known subset of HTML (headings, paragraphs, lists,
tables, pre blocks, details, inline emphasis and links). This module turns that
subset into readable GFM so every page gets a `page.md` twin that an agent can
fetch and quote without parsing markup.
"""

from __future__ import annotations

import re
from html.parser import HTMLParser

VOID = {"br", "img", "hr", "input", "meta", "link", "source"}
SKIP = {"script", "style"}
# Screen-only helpers that make no sense in a Markdown twin.
SKIP_CLASSES = {"scroll-hint", "filter-label"}
BLOCK = {
    "main", "section", "article", "div", "aside", "nav", "header", "footer",
    "p", "ul", "ol", "li", "table", "thead", "tbody", "tr", "th", "td",
    "pre", "details", "summary", "blockquote", "figure", "h1", "h2", "h3",
    "h4", "h5", "h6",
}


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag: str, attrs: dict[str, str]):
        self.tag = tag
        self.attrs = attrs
        self.children: list = []


class _Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {})
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, dict(attrs)))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def _text(node) -> str:
    if isinstance(node, str):
        return node
    if node.tag in SKIP:
        return ""
    if node.tag == "br":
        return "\n"
    return "".join(_text(c) for c in node.children)


def _inline(node) -> str:
    if isinstance(node, str):
        return re.sub(r"\s+", " ", node)
    if node.tag in SKIP:
        return ""
    if node.tag == "br":
        return "\n"
    if node.tag == "code":
        raw = _text(node).strip()
        if not raw:
            return ""
        fence = "`"
        if "`" in raw:
            fence = "``"
        return f"{fence}{raw}{fence}"
    if node.tag == "strong" or node.tag == "b":
        inner = _inline_children(node).strip()
        return f"**{inner}**" if inner else ""
    if node.tag == "em" or node.tag == "i":
        inner = _inline_children(node).strip()
        return f"*{inner}*" if inner else ""
    if node.tag == "a":
        href = node.attrs.get("href", "")
        label = _inline_children(node).strip()
        if not label:
            return ""
        if not href:
            return label
        return f"[{label}]({href})"
    if node.tag == "img":
        return f"![{node.attrs.get('alt', '')}]({node.attrs.get('src', '')})"
    return _inline_children(node)


def _inline_children(node) -> str:
    return "".join(_inline(c) for c in node.children)


def _cell(node) -> str:
    txt = _inline(node).replace("\n", " ").strip()
    return txt.replace("|", "\\|")


def _table(node) -> str:
    rows: list[list[str]] = []
    header: list[str] | None = None

    def walk(n):
        nonlocal header
        if isinstance(n, str):
            return
        if n.tag == "tr":
            cells = []
            is_head = False
            for c in n.children:
                if isinstance(c, str):
                    continue
                if c.tag == "th":
                    is_head = True
                    cells.append(_cell(c))
                elif c.tag == "td":
                    cells.append(_cell(c))
            if cells:
                if header is None and (is_head or not rows):
                    header = cells
                else:
                    rows.append(cells)
            return
        for c in n.children:
            walk(c)

    walk(node)
    if header is None:
        return ""
    width = max([len(header)] + [len(r) for r in rows]) if rows else len(header)
    header = header + [""] * (width - len(header))
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join(["---"] * width) + " |"]
    for r in rows:
        r = r + [""] * (width - len(r))
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines) + "\n\n"


def _pre(node) -> str:
    raw = _text(node)
    raw = raw.replace("\r\n", "\n").strip("\n")
    first = raw.lstrip().splitlines()[0] if raw.strip() else ""
    lang = ""
    if first.startswith(("import ", "from ", "def ", "print(")):
        lang = "python"
    elif first.startswith(("pip ", "$ ", "python ", "git ", "curl ", "sha256sum")):
        lang = "bash"
    elif "quant_data_v2/" in raw or first.startswith(("stock/", "reference/")):
        lang = "text"
    return f"```{lang}\n{raw}\n```\n\n"


def _facts(node) -> str:
    lines = []
    for c in node.children:
        if isinstance(c, str) or c.tag != "div":
            continue
        label = value = ""
        for g in c.children:
            if isinstance(g, str):
                continue
            if g.tag == "span":
                label = _inline_children(g).strip()
            else:
                value = _inline_children(g).strip()
        if label:
            lines.append(f"- **{label}**: {value}")
    return "\n".join(lines) + "\n\n" if lines else ""


def _stats(node) -> str:
    lines = []
    for c in node.children:
        if isinstance(c, str) or c.tag != "div":
            continue
        label = value = note = ""
        for g in c.children:
            if isinstance(g, str):
                continue
            text = _inline_children(g).strip()
            if g.tag == "span":
                label = text
            elif g.tag == "b":
                value = text
            elif g.tag == "small":
                note = text
        if label or value:
            item = f"**{label}**: {value}" if label else f"**{value}**"
            if note:
                item += f" — {note}"
            lines.append(f"- {item}")
    return "\n".join(lines) + "\n\n" if lines else ""


def _chips(node) -> str:
    lines = []
    for c in node.children:
        if isinstance(c, str) or c.tag != "div":
            continue
        parts = []
        for g in c.children:
            if isinstance(g, str):
                continue
            text = _inline_children(g).strip()
            if text:
                parts.append(f"**{text}**" if g.tag == "b" else text)
        if parts:
            lines.append("- " + " — ".join(parts))
    return "\n".join(lines) + "\n\n" if lines else ""


def _render(node, out: list[str]) -> None:
    if isinstance(node, str):
        return
    tag = node.tag
    if tag in SKIP or tag in ("input", "label", "button"):
        return
    if (node.attrs.get("id") == "ds-count"
            or set((node.attrs.get("class") or "").split()) & SKIP_CLASSES):
        return
    if tag == "#root":
        for c in node.children:
            _render(c, out)
        return
    cls = (node.attrs.get("class") or "").split()
    if tag == "div" and "facts" in cls:
        out.append(_facts(node))
        return
    if tag == "div" and "chips" in cls:
        out.append(_chips(node))
        return
    if tag == "div" and "stats" in cls:
        out.append(_stats(node))
        return
    if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
        level = int(tag[1])
        text = _inline_children(node).strip()
        if text:
            out.append(f"\n{'#' * level} {text}\n\n")
        return
    if tag == "p":
        text = _inline_children(node).strip()
        if text:
            out.append(f"{text}\n\n")
        return
    if tag in ("ul", "ol"):
        items = []
        for c in node.children:
            if isinstance(c, str) or c.tag != "li":
                continue
            items.append(_inline_children(c).strip())
        if items:
            out.append("\n".join(f"- {i}" for i in items) + "\n\n")
        return
    if tag == "table":
        out.append(_table(node))
        return
    if tag == "pre":
        out.append(_pre(node))
        return
    if tag == "details":
        summary = ""
        inner: list[str] = []
        for c in node.children:
            if isinstance(c, str):
                continue
            if c.tag == "summary":
                summary = _inline_children(c).strip()
            else:
                _render(c, inner)
        if summary:
            out.append(f"### {summary}\n\n")
        out.append("".join(inner))
        return
    if tag == "nav":
        text = _inline_children(node).strip()
        if text:
            out.append(f"{text}\n\n")
        return
    if tag in BLOCK:
        # Container blocks may mix text/inline spans with nested blocks (for example a FAQ
        # <details> answer is a plain <div> full of text and <code> spans). Recurse into nested
        # blocks but render each run of inline content as one paragraph, so plain text is kept.
        buf: list = []

        def flush() -> None:
            if not buf:
                return
            text = "".join(_inline(c) for c in buf).strip()
            buf.clear()
            if text:
                out.append(f"{text}\n\n")

        for c in node.children:
            if isinstance(c, Node) and c.tag in BLOCK:
                flush()
                _render(c, out)
            else:
                buf.append(c)
        flush()
        return
    text = _inline(node).strip()
    if text:
        out.append(text + "\n\n")


def html_to_md(fragment: str) -> str:
    parser = _Parser()
    parser.feed(fragment)
    out: list[str] = []
    _render(parser.root, out)
    md = "".join(out)
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"
