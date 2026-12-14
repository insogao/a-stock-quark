<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/share-capital-daily.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/share-capital-daily.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](../index.html) / [数据集](../datasets/index.html) / 每日股本与市值

reference/share_capital_daily/<YYYY>.parquet

# 每日股本与市值

每日股本与市值：`reference/share_capital_daily/<YYYY>.parquet`，覆盖 2011-01-04 至 2026-12-10，共 16 个文件、14,173,764 行、179.9 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/share_capital_daily/` 按年给出每日股本与市值：2011–2026 共 16 个文件、14,173,764 行。一行是一只股票一个交易日，包含总股本、流通股本、自由流通股本、总市值、流通市值和自由流通换手率，适合做市值分组、加权与流动性过滤。

- **文件**: **16**
- **行数**: **14,173,764**
- **容量**: **179.9 MB**
- **时间范围**: **2011-01-04 .. 2026-12-10**
- **文件状态**: **15 sealed / 1 open**

**下载数据**

夸克网盘公开分享，无需注册。下载后先读根目录的 `manifest.json`，再按 `size` 与 `sha256` 校验。

[打开分享链接](https://pan.quark.cn/s/751796d2385a) 提取码 **b9dp**

`manifest.json` · `stock/` · `index/` · `reference/`

## 字段与单位

| 列 | 类型 | 单位 | 说明 |
| --- | --- | --- | --- |
| `symbol` | `string` | — | 6 位代码 + 交易所后缀 |
| `date` | `date32` | 日期 | 交易日 |
| `total_shares` | `double` | 股 | 总股本 |
| `float_shares` | `double` | 股 | 流通股本 |
| `free_float_shares` | `double` | 股 | 自由流通股本 |
| `total_mv` | `double` | 元 | 总市值 |
| `circ_mv` | `double` | 元 | 流通市值 |
| `turnover_rate_f` | `double` | % | 自由流通换手率 |
| `basis` | `string` | — | 行来源，固定 `daily` |

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 512,176 | 6.2 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 1 | 566,389 | 6.5 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 564,815 | 6.6 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 570,677 | 7.0 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 570,310 | 8.2 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 642,209 | 8.1 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 743,941 | 9.0 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 817,638 | 9.8 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 885,332 | 10.7 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 946,540 | 11.9 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,062,121 | 13.3 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,171,418 | 15.2 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,258,734 | 15.7 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,293,893 | 17.1 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,313,898 | 17.3 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,253,673 | 17.2 MB | 2026-01-05 .. 2026-12-10 |

## 已知口径与注意事项

- `total_shares` / `float_shares` 单位为股，`total_mv` / `circ_mv` 单位为元。
- `turnover_rate_f` 是自由流通换手率，单位为百分数（1.42 表示 1.42%）。
- `basis` 固定为 `daily`；B 股与部分无行情证券可能缺席。
- 市值由当日股本与价格计算，除权日附近可能出现口径跳变，做因子时建议先对齐复权因子。

## 读取示例

```python
import polars as pl

cap = pl.scan_parquet("reference/share_capital_daily/*.parquet")
one = (cap.filter((pl.col("symbol") == "000001.XSHE")
                  & (pl.col("date") == pl.date(2024, 6, 28)))
          .collect())
print(one)
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
