<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/shareholder-trades.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/shareholder-trades.md
> 数据更新至: 2026-12-23 · 页面生成于: 2026-12-24 · 数据版本: v2.20261224.103225

[首页](../index.html) / [数据集](index.html) / 股东增减持

reference/shareholder_trades.parquet

# 股东增减持

股东增减持：覆盖 2010-01-04 至 2026-12-23，共 1 个文件、356,014 行、6.3 MB，批量更新，免费下载，无需注册。

`reference/shareholder_trades.parquet` 收录 356,014 条股东增减持公告明细：持有人名称与类型、增持或减持方向、变动股数与比例、变动后持股与比例、均价和总股本，研究大股东与高管动向一表即得。

- **文件**: 1
- **行数**: 356,014
- **容量**: 6.3 MB
- **时间范围**: 2010-01-04 .. 2026-12-23
- **更新频率**: 批量更新
- **文件状态**: 1 已归档

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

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

## 读取示例

```python
import polars as pl

tr = pl.read_parquet("reference/shareholder_trades.parquet")
one = tr.filter(pl.col("symbol") == "600000.XSHG").sort("ann_date")
print(one.tail())
```

## 文件与覆盖

| 路径 | 行数 | 容量 | 文件状态 |
| --- | --- | --- | --- |
| `reference/shareholder_trades.parquet` | 356,014 | 6.3 MB | 已归档 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
