# Wholesale Sales Systems

AI sales tools for founder-led producers who sell wholesale: farms, food, cannabis, makers.

I run sales for a craft cannabis brand in Maine. Every tool here started as something I needed on a real sales day. What's shared here uses sample data only. No real stores, no customer info, no API keys.

## What's in here

- **Daily inventory and order pull.** An n8n workflow that pulls orders, buyers and inventory from our wholesale platform into a Google Sheet four times a day. Read only.
- **Sales Desk.** A one-page tool for sales calls. It shows who's due to reorder, what's on hand, and builds a menu to text a buyer.
- **Retailer newsletter.** Sends to buyer emails, skips anyone who opted out, and only shows potency from a passing lab test.
- **Cultivation Desk.** A shared grow calendar for every room, with a locked cycle plan, label rates for IPM, planned vs. actual labor, and a morning Slack bot that sends each person their tasks and logs their replies. See `cultivation-desk/`.
- **Trim run log.** A shift form for the trim machine that logs pounds per hour against a target and flags bad entries and skipped cleanings. See `workflows/trim-run-log.json`.
- **A/R check.** Turns the weekly accounts receivable report into a call list of who owes money and who to hold.

## Build log

One working tool a week, built for my own wholesale brand first, then shared here with sample data.

| Date | Shipped | Where |
|---|---|---|
| Nov 3 | Reorder Radar: who's due, overdue or going cold, ranked by order size | [reorder-radar](https://github.com/dlcellucci/reorder-radar) |
| Nov 14 | Reorder Cart: a suggested order per store, with an alarm if the data looks wrong | [reorder-radar](https://github.com/dlcellucci/reorder-radar) |
| Nov 19 | Daily order, buyer and inventory pull into a shared sheet (n8n) | `workflows/` |
| Nov 20 | A/R check: weekly receivables report to a call list | `tools/ar-aging/` |
| Nov 21 | CSV import for producers not on a wholesale platform | `tools/csv-import/` |
| Nov 21 | Cultivation Desk: grow calendar, task engine, morning Slack bot | `cultivation-desk/` |
| Nov–Dec | Sales Desk call kit and pitch, retailer newsletter, team task desk | private (runs the business) |
| Dec 13 | Monthly sales: platform + cash wholesale, month by month, against the yearly goal | `tools/monthly-sales/` |

## How I check the output

Every tool has a check built in: totals that have to match the source, blanks instead of guesses, and a log of what ran.

## Folder layout

- `sample-data/` has fake inventory, orders, buyers and A/R data that matches the real sheet layout.
- `workflows/` has n8n exports with every credential and sheet ID removed. Each one has notes on how it checks itself and where it breaks.
- `tools/ar-aging/` turns the weekly QuickBooks A/R report into a call list, and refuses to output anything if the numbers don't add up. Includes made-up sample reports to test with.
- `tools/monthly-sales/` adds platform orders and cash wholesale month by month against a monthly target, and prints nothing if the months don't add up to the file totals.
- `tools/csv-import/` turns any producer's CSV order export (QuickBooks, Shopify, Faire, a spreadsheet) into the standard Orders and Buyers sheets, and writes nothing unless the total matches their own sales report.
- `scripts/check.sh` scans the repo for keys, emails, phone numbers, sheet IDs and real names before every commit.
- `SAFETY.md` lists what never goes in here.

Built while working through a 24-week AI build program.
