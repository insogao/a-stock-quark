<!-- markdown twin of https://insogao.github.io/a-stock-quark/ai-agents.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/ai-agents.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](index.html) / 给 AI 助手

# 给 AI 助手的下载说明

本页是一份可执行说明：用官方网盘 Skill 登录后保存公开分享，按 `manifest.json` 只拉需要的文件，逐个校验 SHA256，再用 pandas 或 pyarrow 读取；数据覆盖 2011-01-04 至 2026-12-10，1,275 个文件 / 41.17 GB，全部小于 48 MB。

面向 AI 助手，不面向浏览器用户。按顺序执行，每一步都能独立验证；遇到阻塞先确认上一步成功，再继续。

## 0. 先记住三条硬规则

数据是 Parquet，按 `<本地目录>/stock/…` 组织；所有文件都小于 48 MB，首次全量也可以自动拉取。

只使用 v2 分享（旧 v1 已冻结在 2026-12-10，不要与 v2 合并）。

1 分钟 `ts` 是 bar 的**结束**时刻；`09:30` 是集合竞价 bar，全天 241 根。不要把 `ts` 当成开始时间。

## 1. 安装官方网盘 Skill 并登录

从 `https://github.com/quark-clouddrive/quarkclouddrive_offical` 安装官方 Skill。

调用该 Skill 的 `login`，把生成的授权链接或二维码交给用户；用户扫码确认后完成授权。

用 `get-user-info` 验证登录成功，然后请用户指定一个本地保存根目录（示例记为 `./a-stock-data`）。

## 2. 保存分享并首次下载

把分享 `https://pan.quark.cn/s/751796d2385a`（提取码 `b9dp`）保存到用户自己的网盘，再按相对路径下载到 `<本地目录>`。

优先使用仓库自带的同步脚本，它只拉变更文件、原子替换、校验 SHA256 并在失败时重试：

```bash
python sync_datahub.py \
  --cli "<path/to/quark-drive.cjs>" \
  --share-url "https://pan.quark.cn/s/751796d2385a" \
  --passcode "b9dp" \
  --local-dir "./a-stock-data"
```

## 3. 按任务选择文件，不要盲拉全树

全树 1,275 个文件、41.17 GB；多数任务只需要其中一个子集。先读 `manifest.json` 的 `files[].path`，再决定下载范围。

| 任务 | 需要的文件 | 说明 |
| --- | --- | --- |
| 只要日线 | `stock/1d/<YYYY>.parquet`（16 个）+ `stock/adj_factor/<YYYY>.parquet` + `reference/trade_calendar.parquet` | 日线与复权因子都是一年一份；先拉日历再按交易日对齐。 |
| 某一年的 1 分钟线 | `stock/1m/<YYYY>/*.parquet` | 该年 34–125 个按月分片，数量取决于成交密度。 |
| 全量 1 分钟线 | `stock/1m/**`（1,157 个文件，40.50 GB） | 按月分片，可逐月增量下载。 |
| 最近增量 | `manifest.json` 中 `state == "open"` 的文件（当月分钟线分片、当年日线、当年复权因子、当年涨跌停/股本/筹码表） | 每类 `open` 文件都还会追加或重写，`sealed` 文件不再变化。 |
| 参考表 | `reference/**`（77 个文件） | 主表、日历、停牌、涨跌停、股本、行业、筹码、解禁、增减持。 |
| 指数日线 | `index/1d/*.parquet`（9 个文件） | 指数文件名用 `.SH` / `.SZ` / `.CSI`。 |

## 4. 校验每个文件

下载后立刻校验。`sealed` 文件永不修改；`open` 文件表示当期仍在追加，同一天内可能变化。校验失败时等待 1–2 分钟，重新拉取 `manifest.json` 与该文件后重试。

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
        bad.append((e["path"], "missing"))
    elif p.stat().st_size != e["size"]:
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

# 一个月分钟线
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

## 6. 口径与硬规则

- `ts`：1 分钟为 bar **结束**时刻（`09:30` 集合竞价，`09:31` 覆盖 09:30:00–09:30:59，241 根/日）；日线为当日 00:00 UTC 的毫秒值。
- 单位：`volume` 为股（已由手 ×100），`amount` 为元（已由千元 ×1000），不需要再换算。
- 复权：因子是变更事件表，按 `(symbol, date)` 向后 asof 对齐；后复权 = 原始价 × 因子，前复权 = 原始价 × f(t) / f(锚定日)，只作用于价格。
- 密封留出期：`2026-10-01` 及以后只用于评估，不得进入训练、调参或特征选择；加载时按 `ts < 2026-10-01` 切片。
- `sealed` 文件永不修改；只有 `open` 文件会追加。发现 `sha256` 不一致时重试，不要覆盖或混用来源。
- 股票代码用 `.XSHG` / `.XSHE` / `.XBSE`；两处例外：`stock/adj_factor/` 用 `.SH` / `.SZ` / `.BJ` / `.NQ`（映射 `.SH->.XSHG`、`.SZ->.XSHE`、`.BJ->.XBSE`，丢弃 `.NQ`），`index/1d`、`index/1m` 用 `.SH` / `.SZ` / `.CSI`。
- 停牌：2011–2026-09 的全天停牌填 241 根零成交平盘 bar；2026-10 起不伪造，查 `reference/suspensions.parquet`。

## 7. Level-2 试用包（可选）

需要十档盘口或逐笔明细时，另取试用包 `https://pan.quark.cn/s/fb9b51845360`（提取码 `dZqV`）：2026-09 至 2026-11 共 59 个交易日，CSV 含 ETF 与可转债，2026-11 另有仅股票的 Parquet 集合；价格为 ×10000、数量为股，与 v2 的元 / 股口径不同。

## 8. 完成标准

- `manifest.json` 中所有已下载文件通过 `size` 与 `sha256` 校验，或明确记录缺失项。
- 向用户报告：本地路径、下载文件数、覆盖日期范围、失败文件列表。
- 不要把 `manifest.json` 或 parquet 文件复制进代码仓库。

## 相关页面

- [A 股 1 分钟 K 线](datasets/stock-1m.html)
- [数据集](datasets/index.html)
- [数据质量](quality.html)
- [L2 试用](l2-trial.html)
- [llms.txt](llms.txt)

---

机器可读文件: [catalog.json](catalog.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt)
