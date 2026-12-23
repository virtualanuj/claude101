# Lesson 9 demo: turn a clean-up into a tool

You need Claude Code and a paid plan.

1. Copy `messy-march.csv` into a new, empty folder. Leave `clean_sales.py` behind, so Claude writes its own.
2. Open that folder in Claude Code. The **Code** tab in the desktop app is easiest to show.
3. Ask:

```
messy-march.csv is an example of the file I get every month.
Write a small script that cleans it: one date style, correct region
names, plain numbers, no empty rows, no exact duplicates.
Dates like 03/04/2026 mean day/month. Never guess missing values.
Leave them blank and tell me. Run it and show me what changed.
```

**Expected result:** 9 rows kept, $12,300 in total. One empty row and one duplicate removed, "Wset" corrected to "West", one missing unit count reported.

## Backup: the finished script

With [uv](https://docs.astral.sh/uv/) installed, open a terminal in this folder and run:

```bash
uv run clean_sales.py messy-march.csv clean-march.csv
```
