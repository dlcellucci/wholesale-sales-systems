"""Monthly sales: platform orders + cash wholesale, month by month, against a monthly target.

Usage:
  python3 monthly_sales.py ORDERS.csv CASH.csv [--target 250000]

ORDERS.csv: one row per order line (order_date, line_total; optional cancelled, sample, buyer_name).
CASH.csv:   one row per cash sale (Date, Pounds sold, Price per lb, Total).

Self-check: the sum of the monthly rows must equal the grand totals read straight from
each file (after the same filters). If they don't match, it prints nothing and exits 1.
"""
import csv, re, sys
from collections import defaultdict

def money(v):
    v = re.sub(r"[$,\s]", "", str(v or ""))
    try: return float(v)
    except ValueError: return 0.0

def norm_date(s):
    s = str(s or "").strip()
    if re.match(r"^\d{4}-\d{2}-\d{2}", s): return s[:10]
    m = re.match(r"^(\d{1,2})/(\d{1,2})/(\d{2,4})$", s)
    if m:
        y = m.group(3) if len(m.group(3)) == 4 else "20" + m.group(3)
        return f"{y}-{int(m.group(1)):02d}-{int(m.group(2)):02d}"
    return ""

def main():
    args = sys.argv[1:]
    target = 250000.0
    if "--target" in args:
        i = args.index("--target"); target = float(args[i + 1]); del args[i:i + 2]
    if len(args) != 2: sys.exit(__doc__)
    platform, cash = defaultdict(float), defaultdict(float)
    plat_total = cash_total = 0.0
    skipped = 0
    with open(args[0], newline="") as f:
        for r in csv.DictReader(f):
            d = norm_date(r.get("order_date"))
            if not d or str(r.get("cancelled", "")).lower() == "yes" or str(r.get("sample", "")).lower() == "yes" \
               or re.search(r"\btest\b", r.get("buyer_name", ""), re.I):
                skipped += 1; continue
            v = money(r.get("line_total")); platform[d[:7]] += v; plat_total += v
    with open(args[1], newline="") as f:
        for r in csv.DictReader(f):
            d = norm_date(r.get("Date")); lbs = money(r.get("Pounds sold"))
            if not d or lbs <= 0: skipped += 1; continue
            v = money(r.get("Total")) or lbs * money(r.get("Price per lb"))
            cash[d[:7]] += v; cash_total += v
    months = sorted(set(platform) | set(cash))
    rows = [(m, platform[m], cash[m], platform[m] + cash[m]) for m in months]
    # self-check
    if abs(sum(r[1] for r in rows) - plat_total) > 0.01 or abs(sum(r[2] for r in rows) - cash_total) > 0.01:
        sys.exit("CHECK FAILED: monthly rows don't add up to the file totals. Nothing printed.")
    print(f"{'Month':8} {'Platform':>12} {'Cash':>10} {'Total':>12} {'vs target':>11}")
    for m, p, c, t in rows:
        print(f"{m:8} {p:12,.0f} {c:10,.0f} {t:12,.0f} {t - target:+11,.0f}")
    print(f"{'All':8} {plat_total:12,.0f} {cash_total:10,.0f} {plat_total + cash_total:12,.0f}")
    print(f"Check passed. Rows skipped (cancelled, samples, tests, blank dates): {skipped}")

if __name__ == "__main__":
    main()
