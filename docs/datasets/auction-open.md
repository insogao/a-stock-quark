<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/auction-open.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/auction-open.md
> 数据更新至: 2026-12-31 · 页面生成于: 2026-12-31 · 数据版本: v2.20261231.180040

[首页](../index.html) / [数据集](index.html) / 开盘集合竞价（2025–2026）

stock/auction_open/<YYYY>.parquet

# 开盘集合竞价（2025–2026）

开盘集合竞价（2025–2026）：覆盖 2025-01-16 至 2026-12-31，共 2 个文件、2,595,503 行、22.3 MB，每交易日更新，免费下载，无需注册。

沪深北每只股票每天的开盘竞价结果：成交价、成交量、成交额。2025 年 1 月 16 日起，每个交易日更新，一年一个文件。2025 年的 `09:30` 分钟线混有开盘后的成交，做竞价研究请用这张表。

- **文件**: 2
- **行数**: 2,595,503
- **容量**: 22.3 MB
- **时间范围**: 2025-01-16 .. 2026-12-31
- **更新频率**: 每交易日更新
- **文件状态**: 1 已归档 / 1 更新中

全天停牌的股票当天没有记录。北交所缺 2025 年 9 月 8 日和 10 月 31 日两天。

**免费下载**

全部数据在夸克网盘公开分享，免费、无需注册。文件按年、按月拆分，想要哪部分就下哪部分。

[免费下载 · 一键保存到网盘](https://pan.quark.cn/s/363de4ac7e04?pwd=D7f8)

链接已含提取码 D7f8，点开自动填入

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `date` | `date32` | 日期 | 交易日 |
| `symbol` | `string` | — | 6 位代码 + `.XSHG` / `.XSHE` / `.XBSE` |
| `price` | `double` | 元 | 竞价成交价；竞价没有成交时为空 |
| `volume` | `int64` | 股 | 竞价成交量；竞价没有成交时为 0 |
| `amount` | `double` | 元 | 竞价成交额 |
| `at_open_price` | `bool` | — | 成交额是否等于开盘价 × 成交量，绝大多数为“是” |

## 读取示例

```python
import polars as pl

auc = pl.read_parquet("stock/auction_open/2025.parquet")
day = (auc.filter(pl.col("date") == pl.date(2025, 5, 30))
          .sort("amount", descending=True))
print(day.head())
```

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
| --- | --- | --- | --- | --- |
| 2025 | 1 | 1,259,593 | 10.8 MB | 2025-01-16 .. 2025-12-31 |
| 2026 | 1 | 1,335,910 | 11.5 MB | 2026-01-05 .. 2026-12-31 |

[返回数据集总览](index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)
- [Level-2 逐笔](../level2.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
