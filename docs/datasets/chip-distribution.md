<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/chip-distribution.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/chip-distribution.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.200844

[首页](../index.html) / [数据集](../datasets/index.html) / 筹码分布（2018–2026）

reference/chip_distribution_daily/<YYYY>.parquet

# 筹码分布（2018–2026）

筹码分布（2018–2026）：`reference/chip_distribution_daily/<YYYY>.parquet`，覆盖 2018-01-02 至 2026-12-11，共 18 个文件、19,433,382 行、116.7 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/chip_distribution_daily/` 按年保存每日筹码分布，2018–2026 共 9 个文件、9,716,691 行。一行是一只股票一个交易日，包含历史成本区间、5 / 15 / 50 / 85 / 95 分位成本、加权平均成本和获利比例，适合做持仓成本与套牢盘相关的横截面研究。

- **文件**: **18**
- **行数**: **19,433,382**
- **容量**: **116.7 MB**
- **时间范围**: **2018-01-02 .. 2026-12-11**
- **文件状态**: **18 sealed / 0 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `date` | `date32` | 日期 | 交易日 |
| `his_low` | `double` | 元 | 历史成本区间下限 |
| `his_high` | `double` | 元 | 历史成本区间上限 |
| `cost_5pct` | `double` | 元 | 5% 分位成本 |
| `cost_15pct` | `double` | 元 | 15% 分位成本 |
| `cost_50pct` | `double` | 元 | 50% 分位成本 |
| `cost_85pct` | `double` | 元 | 85% 分位成本 |
| `cost_95pct` | `double` | 元 | 95% 分位成本 |
| `weight_avg` | `double` | 元 | 加权平均成本 |
| `winner_rate` | `double` | % | 获利比例 |

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
| --- | --- | --- | --- | --- |
| 2018 | 2 | 1,530,338 | 8.1 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 2 | 1,656,444 | 8.6 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 2 | 1,786,114 | 10.5 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 2 | 2,023,380 | 12.2 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 2 | 2,258,728 | 13.8 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 2 | 2,464,732 | 13.8 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 2 | 2,571,426 | 15.4 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 2 | 2,626,512 | 16.5 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 2 | 2,515,708 | 17.9 MB | 2026-01-05 .. 2026-12-11 |

## 已知口径与注意事项

- **321 只代码没有对应的分布行**，即整只股票在该表中没有任何记录，不是空值行；做全市场对齐时需要 inner join 或自行标注缺失。
- `winner_rate` 是百分数；成本价与加权平均成本单位为元。
- 数据从 2018 年开始，更早年份不可用。
- 一行对应一只股票一个交易日，停牌或无分布的日期可能整行缺席。

## 读取示例

```python
import polars as pl

chip = pl.scan_parquet("reference/chip_distribution_daily/*.parquet")
one = (chip.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 12, 1)))
          .collect())
print(one.head())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
