"""上个月单日涨得最猛的股票，下个月还能买吗？

复现 Bali, Cakici, Whitelaw (2011)《Maxing Out: Stocks as Lotteries》在 A 股的结果。

    pip install polars
    python research/max_lottery.py --data ./a-stock-data

用到的数据：stock/1d/、stock/adj_factor/、reference/price_limits/
口径：沪深 A 股含退市股；上市满 120 个交易日、当月至少交易 15 天；每月按"当月最大单日涨幅"分 10 组，
下月第一个交易日开盘买（开盘涨停买不进的剔除）、月末收盘卖，组内等权，每月扣 0.2% 成本。
"""
import argparse
import datetime as dt

import polars as pl

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="./a-stock-data")
ap.add_argument("--end", default="2026-09-30")
ap.add_argument("--cost", type=float, default=0.002, help="每月换股成本")
a = ap.parse_args()
root, end = a.data.rstrip("/\\"), dt.date.fromisoformat(a.end)

# 日线（去掉北交所）
px = (pl.scan_parquet(f"{root}/stock/1d/*.parquet")
      .with_columns(date=pl.from_epoch("ts", time_unit="ms").dt.offset_by("8h").dt.date())
      .filter((pl.col("date") <= end) & ~pl.col("symbol").str.ends_with("XBSE"))
      .select("symbol", "date", "open", "close", "volume").collect().sort("symbol", "date"))

# 复权因子：代码后缀统一后，取当天或之前最近一次
fac = (pl.read_parquet(f"{root}/stock/adj_factor/*.parquet")
       .filter(~pl.col("symbol").str.ends_with(".NQ"))
       .with_columns(pl.col("symbol").str.replace(r"\.SH$", ".XSHG").str.replace(r"\.SZ$", ".XSHE"),
                     pl.col("date").cast(pl.Date))
       .sort("symbol", "date"))
limit = (pl.scan_parquet(f"{root}/reference/price_limits/*.parquet")
         .select("symbol", pl.col("date").cast(pl.Date), "limit_up").filter(pl.col("date") <= end).collect())

px = (px.join_asof(fac, on="date", by="symbol", strategy="backward", check_sortedness=False)
      .with_columns(f=pl.col("adj_factor").fill_null(1.0))
      .with_columns(c=pl.col("close") * pl.col("f"), o=pl.col("open") * pl.col("f"),
                    n=pl.int_range(pl.len()).over("symbol"), month=pl.col("date").dt.strftime("%Y-%m"))
      .with_columns(ret=pl.col("c") / pl.col("c").shift(1).over("symbol") - 1)
      .join(limit, on=["symbol", "date"], how="left"))
px = px.join(px.group_by("month").agg(first=pl.col("date").min()), on="month")

is_first, traded = pl.col("date") == pl.col("first"), pl.col("volume") > 0
mon = px.group_by("symbol", "month").agg(
    max_ret=pl.col("ret").filter(traded).max(), days=traded.sum(), n=pl.col("n").max(),
    sell=pl.col("c").sort_by("date").last(), buy=pl.col("o").filter(is_first & traded).first(),
    locked=(is_first & (pl.col("open") >= pl.col("limit_up") - 0.0051)).any())
idx = {m: i for i, m in enumerate(sorted(mon["month"].unique()))}
mon = mon.with_columns(i=pl.col("month").replace_strict(idx, return_dtype=pl.Int64))

nxt = (mon.filter(pl.col("buy").is_not_null() & ~pl.col("locked").fill_null(False))
       .select("symbol", i=pl.col("i") - 1, hold="month", r=pl.col("sell") / pl.col("buy") - 1))
d = (mon.filter((pl.col("n") >= 120) & (pl.col("days") >= 15) & pl.col("max_ret").is_not_null())
     .join(nxt, on=["symbol", "i"])
     .with_columns(group=(pl.struct("max_ret", "symbol").rank("ordinal").over("month") - 1) * 10 // pl.len().over("month") + 1))
g = d.group_by("hold", "group").agg(r=pl.col("r").mean() - a.cost).sort("hold", "group")

print("每组 10 万，最后变成多少万（1 = 上月最平淡，10 = 上月最猛）")
for k, v in g.group_by("group").agg(w=10 * (1 + pl.col("r")).product()).sort("group").iter_rows():
    print(f"  第 {k:>2} 组  {v:6.1f}")
w = g.pivot(on="group", index="hold", values="r").sort("hold")
print("\n年份   最平淡   最猛")
for y, lo, hi in (w.group_by(y=pl.col("hold").str.slice(0, 4))
                  .agg(lo=(1 + pl.col("1")).product() - 1, hi=(1 + pl.col("10")).product() - 1).sort("y").iter_rows()):
    print(f"{y}  {lo:>7.1%}  {hi:>7.1%}")
print(f"\n{w['hold'].min()} 至 {w['hold'].max()}，共 {w.height} 个月；最平淡组跑赢的月份占 {(w['1'] > w['10']).mean():.0%}")
