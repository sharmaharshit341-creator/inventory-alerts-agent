"""Flag stockout and overstock risk and suggest reorder quantities."""
import math
import sys

import pandas as pd

SAFETY_DAYS = 7       # extra buffer on top of lead time
TARGET_DAYS = 30      # days of cover wanted after stock arrives
OVERSTOCK_DAYS = 90   # more cover than this counts as overstock


def analyse(row):
    stock = row["current_stock"]
    sales = row["avg_daily_sales"]
    lead = row["lead_time_days"]
    cover = stock / sales if sales > 0 else math.inf
    reorder = 0

    if sales == 0:
        status = "NO SALES" if stock > 0 else "OK"
    elif cover <= lead:
        status = "STOCKOUT RISK"
    elif cover <= lead + SAFETY_DAYS:
        status = "REORDER SOON"
    elif cover > OVERSTOCK_DAYS:
        status = "OVERSTOCK"
    else:
        status = "OK"

    if status in ("STOCKOUT RISK", "REORDER SOON"):
        # Stock on order is not considered in this version
        needed = sales * (lead + SAFETY_DAYS + TARGET_DAYS) - stock
        reorder = math.ceil(needed)

    days = round(cover, 1) if sales > 0 else None
    return pd.Series([days, status, reorder],
                     index=["days_of_cover", "status", "reorder_qty"])


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_inventory.csv"
    data = pd.read_csv(path)
    result = data.join(data.apply(analyse, axis=1))
    result.to_csv("inventory_alerts.csv", index=False)
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
