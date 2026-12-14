<!-- markdown twin of https://insogao.github.io/a-stock-quark/datasets/price-limits.html -->

> 本页 Markdown 原文: https://insogao.github.io/a-stock-quark/datasets/price-limits.md
> 数据更新至: 2026-12-14 · 页面生成于: 2026-12-14 · 数据版本: v2.20261214.220511

[首页](../index.html) / [数据集](../datasets/index.html) / 涨跌停价（2011–2026）

reference/price_limits/<YYYY>.parquet

# 涨跌停价（2011–2026）

涨跌停价（2011–2026）：`reference/price_limits/<YYYY>.parquet`，覆盖 2011-01-04 至 2026-12-10，共 16 个文件、14,371,980 行、128.3 MB；免费下载在夸克网盘 v2 分享（提取码 b9dp），随发布更新。

`reference/price_limits/` 按年保存逐日涨跌停价，2011–2026 共 16 个文件，每个日线 bar 一行（行数与 `stock/1d` 逐行对应）。每行给出前收盘参考价、涨跌停比例、上限与下限，并保留规则计算值与 `limit_basis`（`official` / `computed` / `none`），可以据此区分交易所公布价和按规则推算的价格。

- **文件**: **16**
- **行数**: **14,371,980**
- **容量**: **128.3 MB**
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
| `ref_prev_close` | `double` | 元 | 涨跌停计算的参考前收 |
| `limit_rate` | `double` | 小数 | 0.1 表示 10% |
| `limit_up` | `double` | 元 | 涨停价 |
| `limit_down` | `double` | 元 | 跌停价 |
| `limit_up_computed` | `double` | 元 | 按规则计算的涨停价 |
| `limit_down_computed` | `double` | 元 | 按规则计算的跌停价 |
| `rule_id` | `string` | — | 适用规则标识 |
| `is_st_used` | `bool` | — | 是否按 ST 规则 |
| `hit_up` | `bool` | — | 当日是否触及涨停 |
| `hit_down` | `bool` | — | 当日是否触及跌停 |
| `close_at_up` | `bool` | — | 是否收在涨停 |
| `close_at_down` | `bool` | — | 是否收在跌停 |
| `ref_prev_close_method` | `string` | — | 参考前收取值方法 |
| `is_pre_bse_listing` | `bool` | — | 是否北交所原精选层阶段 |
| `limit_uncertain` | `bool` | — | 涨跌停口径是否不确定 |
| `limit_basis` | `string` | — | `official` / `computed` / `none` |

## 分年覆盖

| 年份 | 文件数 | 行数 | 容量 | 日期范围 |
| --- | --- | --- | --- | --- |
| 2011 | 1 | 517,695 | 4.5 MB | 2011-01-04 .. 2011-12-30 |
| 2012 | 1 | 571,411 | 4.7 MB | 2012-01-04 .. 2012-12-31 |
| 2013 | 1 | 569,588 | 4.7 MB | 2013-01-04 .. 2013-12-31 |
| 2014 | 1 | 575,331 | 4.9 MB | 2014-01-02 .. 2014-12-31 |
| 2015 | 1 | 578,398 | 5.2 MB | 2015-01-05 .. 2015-12-31 |
| 2016 | 1 | 655,448 | 5.7 MB | 2016-01-04 .. 2016-12-30 |
| 2017 | 1 | 757,061 | 6.6 MB | 2017-01-03 .. 2017-12-29 |
| 2018 | 1 | 827,873 | 7.1 MB | 2018-01-02 .. 2018-12-28 |
| 2019 | 1 | 897,282 | 7.7 MB | 2019-01-02 .. 2019-12-31 |
| 2020 | 1 | 966,493 | 8.7 MB | 2020-01-02 .. 2020-12-31 |
| 2021 | 1 | 1,086,890 | 10.1 MB | 2021-01-04 .. 2021-12-31 |
| 2022 | 1 | 1,180,855 | 10.9 MB | 2022-01-04 .. 2022-12-30 |
| 2023 | 1 | 1,273,852 | 11.6 MB | 2023-01-03 .. 2023-12-29 |
| 2024 | 1 | 1,313,795 | 11.6 MB | 2024-01-02 .. 2024-12-31 |
| 2025 | 1 | 1,333,385 | 12.2 MB | 2025-01-02 .. 2025-12-31 |
| 2026 | 1 | 1,266,623 | 12.0 MB | 2026-01-05 .. 2026-12-10 |

## 已知口径与注意事项

- `limit_basis` 区分 `official`（交易所公布）、`computed`（按规则计算）和 `none`（当日无涨跌停约束）；不要从价格反推。
- 交易所标注无涨跌停的交易日不发布价格带，不会用占位价填充。
- `limit_rate` 是小数（0.1 表示 10%），不是百分数。
- `is_st_used` 表示计算时是否按 ST 规则；`limit_up_computed` / `limit_down_computed` 保留规则值，便于对照官方值。
- 北交所 `is_pre_bse_listing` 标记原精选层阶段的行，回测需按需排除。

## 读取示例

```python
import polars as pl

lim = pl.scan_parquet("reference/price_limits/*.parquet")
one = (lim.filter((pl.col("symbol") == "600000.XSHG")
                  & (pl.col("date") >= pl.date(2024, 1, 1)))
          .collect())
print(one.head())
```

[返回数据集总览](../datasets/index.html)

## 相关页面

- [数据质量与校验](../quality.html)
- [常见问题](../faq.html)

---

机器可读文件: [catalog.json](../catalog.json) · [llms.txt](../llms.txt) · [llms-full.txt](../llms-full.txt)
