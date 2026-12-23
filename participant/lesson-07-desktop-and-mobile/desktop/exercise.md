# Exercise 4: sort out a folder of receipts

**Way 2, desktop app.** About 10 minutes.

**You need:** the [Claude desktop app](https://claude.com/download) and a paid plan. No paid plan? See the end.

**Situation:** you have ten receipts called `scan_001` to `scan_010`, and an expense claim due today.

1. Copy the `receipts` folder to your desktop. Work on the copy.
2. In the app, give Claude access to that copy only.
3. Ask:

```
Read the 10 receipts in this folder. Make one table with date, shop,
amount and category: Travel, Meals or Office.
Point out duplicates and anything you can't read. Don't guess.
Give me the total for each category, without duplicates.
```

4. Then ask:

```
Suggest clearer file names, such as 2026-09-03_Corner-Cafe_18.50.
Show me the list and wait for my OK before you rename anything.
```

**Check yourself**
- How many real receipts are there?
- Two receipts are from Blue Line Rail for the same amount. Are they duplicates?
- What did Claude do about the receipt it couldn't fully read?

**On the Free plan:** attach the ten files to a chat on the web and do step 3. Claude can't rename the files on your computer, but it can suggest the names.
