# 网站生成器 / Site generator

这个目录生成公开静态站点，输出到仓库的 `docs/`，由 GitHub Pages 从 `docs/` 发布。
每页同时输出 HTML 与 Markdown 副本，另有 `llms.txt` 等面向 AI 助手与爬虫的机器可读文件。

The generator writes plain static HTML + CSS + a tiny vanilla JS (table filter, copy buttons) into
`docs/`, which GitHub Pages serves. Every page also gets a Markdown twin, and the build
emits `llms.txt`, `llms-full.txt` and a JSON catalog for AI agents and crawlers. There is
no framework, no build step at runtime and no external script, font or tracker.

## 重建 / Rebuild

```bash
python site/build_site.py <path-to-manifest.json>
```

- `<path-to-manifest.json>` 是网盘根目录的文件清单，页面上的文件数、行数、容量、日期范围与文件状态全部来自它；脚本不读取行情文件，也不会把 `manifest.json` 或任何 parquet 写进仓库。
- 默认输出到仓库根目录的 `docs/`；可用 `--out-dir` 改到别处做本地预览。
- 默认站点根是 `https://insogao.github.io/a-stock-quark`。换自定义域名时只改一个值：`site/build_site.py` 顶部的 `SITE_URL`，或构建时传 `--base-url`：

```bash
python site/build_site.py <path-to-manifest.json> --base-url https://data.example.com
```

- 可重复运行：每次都会重建全部页面，并清理 `docs/datasets/`、`docs/en/` 下已不存在的旧 `.html` / `.md` / `.json` 文件。

## 输出 / Output

```text
docs/
  index.html                  中文首页（同名 .md 为 Markdown 副本）
  datasets/index.html         数据集总览（可筛选）
  datasets/<id>.html          20 个数据集页 + datasets/<id>.json 单条记录
  level2.html                 Level-2 十档与逐笔（2026 年 9–11 月）；旧地址自动跳转到这里
  quality.html                数据质量与校验
  faq.html                    常见问题
  ai-agents.html              给 AI 助手的下载说明
  en/...                      以上页面的英文版（共 26 页 × 2 种语言）
  assets/site.css, site.js    样式与表格筛选
  llms.txt                    简短索引，给 AI 助手的第一入口
  llms-full.txt               全量事实、schema、口径与下载步骤
  catalog.json                全部数据集的机器可读目录
  sitemap.xml, robots.txt     SEO / GEO
  .nojekyll                   关闭 Jekyll 处理
```

每页都有唯一的 `<title>` 与 meta description、canonical、hreflang（zh-CN / en /
x-default）、`<link rel="alternate" type="text/markdown">` 和 Open Graph 标签；每个数据集页
与 Level-2 页另有 schema.org `Dataset` JSON-LD，数据集总览有 `DataCatalog`，FAQ 页有
`FAQPage`，AI 助手页有 `HowTo` JSON-LD。

`robots.txt` 对主流搜索与 AI 爬虫（GPTBot、ClaudeBot、PerplexityBot、Google-Extended、
CCBot、Bingbot 等）显式 `Allow: /`，`sitemap.xml` 只列正式 HTML 页面（中英两版）；Markdown 副本、
`catalog.json` 与每个数据集的 `.json` 由 `llms.txt` 和页面的 alternate 链接提供。

Markdown 副本由 `mdrender.py` 从生成的 HTML 正文转换而来，不单独维护，改文案只需要改
`content_*.py`。

## 接进每日发布 / Pipeline hook

在清单更新（或发布完成）之后调用一次即可：

```bash
python site/build_site.py <path-to-manifest.json> --quiet
```

页面上所有文件数、行数、容量和日期都由清单生成：文案里写 `{files}`、`{gb}`、`{start}`、
`{ds_rows}` 等占位符，由 `build_site.py` 的 `global_tokens` / `dataset_tokens` 填入。
字段说明与介绍是静态文案，位于：

- `content_market.py`：1 分钟线、日线、复权因子、指数
- `content_reference.py`：15 张参考表
- `content_pages.py`：首页、Level-2 页、数据质量页、FAQ、AI 助手页与界面文案
- `model.py`：字段 schema 的小工具
- `mdrender.py`：HTML → Markdown 副本转换

## 公开扫描 / Public scan

提交前请确认 `docs/` 与 `site/` 不含本地路径、邮箱、凭据、数据供应商名称或任何
parquet / `manifest.json` 副本。仓库的每日发布脚本自带同类检查；本地可用同样的
规则做一次 grep，命中即修。

## 口径提醒 / Conventions

- 1 分钟 `ts` 是 K 线的**结束**时刻：`09:30` 为开盘集合竞价，`09:31` 覆盖
  09:30:00–09:30:59，全天 241 根。
- 股票代码后缀 `.XSHG` / `.XSHE` / `.XBSE`；`stock/adj_factor/` 用
  `.SH` / `.SZ` / `.BJ` / `.NQ`（映射 `.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，`.NQ` 行不参与映射），
  `index/1d/`、`index/1m/` 用 `.SH` / `.SZ` / `.CSI`。
- 所有展示数字必须来自清单（用占位符），不要在文案里手写统计值。
- 分享链接一律带 `?pwd=` 提取码（`SHARE_FULL` / `L2_SHARE_FULL`）；文案里用 `[文字](链接)` 或裸链接，`md_inline` 会渲染成可点击链接。
- Level-2 页的覆盖天数与核对结果来自 2026-11-10 的独立交叉核对报告，不受清单驱动。
- `llms.txt` / `llms-full.txt` / `catalog.json` 与页面同源，均来自清单。
