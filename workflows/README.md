# Workflows

n8n exports with every credential, sheet ID and instance URL removed.

## daily-data-pull.json

Pulls orders, buyers and available inventory from the wholesale platform API into three Google Sheet tabs (Orders, Buyers, Inventory). Runs at 4:30am every day and at 9am, noon and 3pm on weekdays. Read only: it never writes back to the platform.

How it checks itself:
- Orders and buyers are upserted on a key (`line_key`, `buyer_id`), so a re-run never makes duplicates.
- Inventory is cleared and rewritten every run, so the tab always matches what's live.
- THC comes only from the lab results entered on each batch. If there's no number, the cell stays blank. It never fills in a guess.

Where it can break:
- The API key expires or loses permissions. The run fails and the sheet goes stale. Check `snapshot_date` on the Inventory tab.
- The platform changes a field name. The column comes back blank instead of erroring.

To use it: import into n8n, then set your own API credential (read-only token) and Google Sheets credential, and replace `YOUR_GOOGLE_SHEET_ID`.

## trim-run-log.json

A 30-second form the trim machine operator fills out at the end of every shift: hours on the machine, pounds in, finished flower out, trim out, and whether the machine got cleaned. It adds a row to a Google Sheet and sends the owner a one-line Slack message. Before this, nobody had a number for what a good shift looked like. The target is 45 lb of finished flower per 8-hour shift (5.6 lb/hr), set at 75% of what the owner ran himself on a test day.

How it checks itself:
- Works out pounds per hour and marks every shift hit or missed against the 45 lb target.
- Flags hours that can't be right (0 or more than 14), flower + trim that adds up to more than what went in, and any shift where the machine wasn't cleaned.
- The Slack message starts with a warning sign whenever a flag is set, so a bad entry gets seen the same day.

Where it can break:
- Someone skips the form. There's no row, so the shift is invisible. Count rows per day against who worked.
- A typo in pounds (450 instead of 45) passes if hours are normal. The rate looks huge. Sort the sheet by lb/hr now and then.
- Trim pounds are entered by hand, so they're only as good as the scale.

See `sample-data/trim-runs-sample.csv` for what the sheet looks like, including a shift that trips every flag.

To use it: import into n8n, set your own Google Sheets and Slack credentials, replace `YOUR_GOOGLE_SHEET_ID` and `YOUR_SLACK_USER_ID`, and edit the operator names in the form.
