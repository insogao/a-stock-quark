<!-- markdown twin of https://insogao.github.io/a-stock-quark/ai-agents.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/ai-agents.md
> 数据更新至: 2026-12-31 · 页面生成于: 2026-12-31 · 数据版本: v2.20261231.180040

[首页](index.html) / 给 AI 助手

# 给 AI 助手的下载说明

本页是一份可执行说明：准备环境并登录网盘 Skill，先按任务选好下载范围，再用仓库自带的同步脚本下载并逐个校验 SHA256，最后用 pandas 或 pyarrow 读取。数据覆盖 2011-01-04 至 2026-12-31，共 1,498 个文件 / 42.17 GB，单个文件都小于 48 MB。

面向 AI 助手。按顺序执行，每一步都能独立验证；上一步成功后再继续。

## 0. 开始前记住三个口径

1 分钟 `ts` 是 K 线的**结束**时刻：`09:30` 是开盘集合竞价那根，全天 241 根。

行情与参考表的代码后缀是 `.XSHG` / `.XSHE` / `.XBSE`；复权因子是 `.SH` / `.SZ` / `.BJ`（另有少量 `.NQ`），对齐前先映射；指数文件名用 `.SH` / `.SZ` / `.CSI`。

先按任务确定下载范围（第 2 步），全部数据共 42.17 GB，多数任务只需要其中一部分。

## 1. 准备环境

克隆本仓库，拿到同步脚本 `sync_datahub.py`；确认本机有 Python 3.9+ 和 Node.js：

从 [https://github.com/quark-clouddrive/quarkclouddrive_offical](https://github.com/quark-clouddrive/quarkclouddrive_offical) 安装夸克网盘官方 Skill，记下它的命令行入口 `quark-drive.cjs` 的路径（不确定时在 Skill 安装目录下搜索这个文件名）。

调用该 Skill 的 `login`，把生成的授权链接或二维码交给用户扫码；完成后用 `get-user-info` 确认登录成功。再请用户指定本地保存目录（下文记为 `./a-stock-data`）。

```bash
git clone https://github.com/insogao/a-stock-quark.git
cd a-stock-quark
python --version   # 3.9+
node --version     # the drive skill's CLI runs on Node.js
```

## 2. 先选好要下载的范围

按任务从下表选择路径前缀；每个前缀对应同步脚本的一个 `--prefix` 参数。需要精确清单时，可先读网盘根目录 `manifest.json` 的 `files[].path`。

| 任务 | `--prefix` | 规模 |
| --- | --- | --- |
| 日线 + 复权 | `stock/1d/`、`stock/adj_factor/`、`reference/trade_calendar.parquet` | 33 个文件，255.7 MB |
| 某一年的 1 分钟线 | `stock/1m/2024/`（换成目标年份） | 每年约 1.33 GB–4.12 GB |
| 全部 1 分钟线 | `stock/1m/` | 1,164 个文件，40.74 GB |
| 全部基本面数据 | `fundamental/` | 132 个文件，528.9 MB |
| 历史财报与估值 | `fundamental/financials_pit/`、`fundamental/valuation_daily/` | 48 个文件，512.3 MB |
| 业绩预告与快报 | `fundamental/earnings_forecast/`、`fundamental/earnings_express/` | 47 个文件，14.5 MB |
| 分红送转 | `fundamental/dividends/` | 37 个文件，2.2 MB |
| 参考表 | `reference/` | 77 个文件，412.6 MB |
| 宽基指数 | `index/1d/`、`index/1m/` | 91 个文件，212.9 MB |
| 全部数据 | 不加 `--prefix` | 1,498 个文件，42.17 GB |

## 3. 执行下载

运行同步脚本。`--share-url` 用带提取码的链接即可（脚本会自动解析 `?pwd=`）；脚本只下载新增或变化的文件，先写临时文件、校验 SHA256 通过后再替换，失败自动重试。日常更新重跑同一条命令即可。

```
# chosen scope: daily bars + adjustment factors + trading calendar
python sync_datahub.py \
  --cli "<path/to/quark-drive.cjs>" \
  --share-url "https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8" \
  --local-dir "./a-stock-data" \
  --prefix stock/1d/ --prefix stock/adj_factor/ --prefix reference/trade_calendar.parquet

# fundamentals only: replace the last line with
#   --prefix fundamental/
# statements + daily valuation only:
#   --prefix fundamental/financials_pit/ --prefix fundamental/valuation_daily/

# everything: run the same command without any --prefix
```

## 4. 校验每个文件

下载后用 `manifest.json` 再核对一遍大小与 SHA256。清单里 `state` 为 `sealed` 的文件已归档、内容固定；为 `open` 的文件当期仍在追加。校验不一致时等 1–2 分钟，重新拉取 `manifest.json` 与该文件后重试。

```python
import hashlib, json, pathlib

root = pathlib.Path("./a-stock-data")
man = json.loads((root / "manifest.json").read_text(encoding="utf-8"))

def sha256(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

bad = []
for e in man["files"]:
    p = root / e["path"]
    if not p.exists():
        continue  # not in the chosen scope
    if p.stat().st_size != e["size"]:
        bad.append((e["path"], "size"))
    elif sha256(p) != e["sha256"]:
        bad.append((e["path"], "sha256"))
print(len(bad), bad[:5])
```

## 5. 读取：pandas 与 pyarrow

1 分钟线与日线共用 8 列（`ts, symbol, open, high, low, close, volume, amount`）；`volume` 单位是股，`amount` 单位是元。

```python
import pandas as pd

# 一年日线
px = pd.read_parquet("a-stock-data/stock/1d/2024.parquet")
px["date"] = pd.to_datetime(px["ts"], unit="ms", utc=True).dt.tz_convert("Asia/Shanghai").dt.date

# 一个月分钟线（每个月按体积拆成若干个 part 文件）
m = pd.read_parquet("a-stock-data/stock/1m/2024/2024-03.part-00.parquet")
one = m[m["symbol"] == "600000.XSHG"]

# 参考表
cal = pd.read_parquet("a-stock-data/reference/trade_calendar.parquet")
```

```python
import pyarrow.dataset as ds

d = ds.dataset("a-stock-data/stock/1m/2024", format="parquet")
t = d.to_table(filter=ds.field("symbol") == "600000.XSHG")
df = t.to_pandas()
```

## 6. 口径速查

- `ts`：1 分钟为 K 线**结束**时刻（`09:30` 集合竞价，`09:31` 覆盖 09:30:00–09:30:59，每天 241 根）；日线为当日 00:00 UTC 的毫秒值。
- 单位：`volume` 为股，`amount` 为元，已统一换算。
- 复权：读取全部年份的 `stock/adj_factor/*.parquet`，把 `.SH/.SZ/.BJ` 映射为 `.XSHG/.XSHE/.XBSE`（`.NQ` 行不参与），按 `(symbol, date)` 做 backward asof；后复权 = 原始价 × 因子，前复权 = 原始价 × f(t) / f(锚定日)，只作用于价格；无因子的股票按 1.0。
- 指数：`index/1d`、`index/1m` 的文件名与代码用 `.SH` / `.SZ` / `.CSI`。
- 停牌：2026-09 及以前的全天停牌以 241 根零成交平盘 K 线表示；2026-10 起记录在 `reference/suspensions.parquet`。
- 文件状态：`sealed` 已归档、内容固定；`open` 当期仍在追加。

## 7. Level-2 十档与逐笔（可选）

需要十档盘口或逐笔明细时，另取 [Level-2 分享](https://pan.quark.cn/s/fb9b51845360?pwd=dZqV)（链接已含提取码 `dZqV`）：2026 年 9–11 月共 59 个交易日，CSV 含股票、ETF 与可转债，11 月另有股票 Parquet 版；价格为 ×10000 整数、数量为股。

## 8. 完成标准

- 所选范围内的每个文件都通过 `size` 与 `sha256` 校验。
- 向用户报告：本地路径、下载文件数、覆盖日期范围、失败文件列表（如有）。
- 不要把 `manifest.json` 或 parquet 文件复制进代码仓库。

## 相关页面

- [A 股 1 分钟 K 线](datasets/stock-1m.html)
- [数据集](datasets/index.html)
- [数据质量](quality.html)
- [Level-2 逐笔](level2.html)
- [llms.txt](llms.txt)

---

机器可读文件: [catalog.json](catalog.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt)
