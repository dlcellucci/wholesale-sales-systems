# Monthly sales

Shows sales month by month, adding platform orders (Apex, in my case) and cash wholesale that never goes through the platform. Most dashboards only show the last 30 days, and the platform only knows its own orders. That hides the real number.

```
python3 tools/monthly-sales/monthly_sales.py sample-data/orders_sample.csv sample-data/cash_sales_sample.csv --target 250000
```

The target is the monthly number that gets you to your yearly goal ($250K a month = $3M a year).

## How it checks itself
- The monthly rows have to add up to the totals read straight from each file. If they don't, it prints nothing.
- It tells you how many rows it skipped (cancelled, samples, test buyers, missing dates) so you can see what's left out.

## Where it can break
- Cash sales only count if someone logs them. If the cash sheet stops getting updated, the total looks lower than it really is. The live version flags it when the last cash entry is more than 10 days old.
- It uses the order date, not the delivery or payment date. A big order on the 31st lands in that month even if it ships later.
- Trim or other sales logged somewhere else won't show up.
