# Exercise 7: find the mistakes in a budget

**Way 5, Microsoft 365 or Google Workspace.** About 10 minutes.

**You need:** a paid Claude plan, and Excel or Google Sheets with Claude installed. No paid plan? See the end.

**Situation:** a colleague made `event-budget.xlsx`. It says there is $30 left. Can you trust it?

## Open it

- **Excel:** open the file, then open Claude from **Home > Add-ins** on Windows or **Tools > Add-ins** on a Mac.
- **Google Sheets:** upload the file to Google Drive and open it. Choose **File > Save as Google Sheets**. In the new copy, choose **Extensions > Claude > Open Claude**.

## Ask

```
Check every formula in this sheet. Is anything left out, or typed in
by hand when it should follow another cell? Explain each problem in
plain words. Don't change anything yet.
```

Then:

```
Fix the problems you found. Show me the old and new formula for each,
and tell me what is really left in the budget.
```

**Check yourself**
- How many mistakes are there?
- Are we under or over budget?
- Change the number of people from 45 to 40. Does everything update?

**On the Free plan:** attach the workbook to a chat on the web and ask the same questions.
