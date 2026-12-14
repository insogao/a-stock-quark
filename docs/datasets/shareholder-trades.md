<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/shareholder-trades.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/shareholder-trades.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / [数据集](../datasets/index.html) / 股东增减持

reference/shareholder_trades.parquet

# 股东增减持

股东增减持：`reference/shareholder_trades.parquet`，覆盖 2010-01-04 至 2026-12-10，共 2 个文件、710,516 行、12.6 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/shareholder_trades.parquet` 收录 355,258 条股东增减持公告明细，覆盖 2010-01-04 至 2026-12-10。一行是一条公告明细，包含持有人名称与类型、增持或减持方向、变动股数、变动比例、变动后持股与持股比例、均价和总股本。

- **文件**: **2**
- **行数**: **710,516**
- **容量**: **12.6 MB**
- **时间范围**: **2010-01-04 .. 2026-12-10**
- **文件状态**: **2 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `ann_date` | `date32` | 日期 | 公告日 |
| `holder_name` | `string` | — | 持有人名称 |
| `holder_type` | `string` | — | 持有人类型 |
| `direction` | `string` | — | `increase` / `decrease` |
| `change_shares` | `double` | 股 | 变动股数 |
| `change_ratio` | `double` | % | 变动比例 |
| `after_shares` | `double` | 股 | 变动后持股 |
| `after_ratio` | `double` | % | 变动后持股比例 |
| `avg_price` | `double` | 元 | 成交均价，可为 null |
| `total_shares` | `double` | 股 | 总股本 |

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/shareholder_trades.parquet` | 355,258 | 6.3 MB | sealed |
| `reference/shareholder_trades.parquet` | 355,258 | 6.3 MB | sealed |

## 已知口径与注意事项

- `change_ratio` / `after_ratio` 为百分数，`change_shares` / `after_shares` / `total_shares` 单位为股。
- `avg_price` 可为 null（公告未披露均价）；不要用 0 填补。
- 一行是一条公告明细，不是一天一只股票一行；聚合时注意同一公告可能包含多条持有人记录。
- 按公告日做 PIT 时应使用 `ann_date <= t`，公告日之后的实际成交信息不在本表。

## 读取示例

```python
import polars as pl

tr = pl.read_parquet("reference/shareholder_trades.parquet")
one = tr.filter(pl.col("symbol") == "600000.XSHG").sort("ann_date")
print(one.tail())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
