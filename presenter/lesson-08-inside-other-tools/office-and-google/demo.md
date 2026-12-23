# Way 5, Microsoft 365 and Google Workspace: demo (3 minutes)

**Shows:** Claude explains a spreadsheet you are afraid to touch.

**You need:** a paid Claude plan, and Excel or Google Sheets. Choose one for the live session.

## Option A: Excel

**Before the session:** install [Claude for Microsoft 365](https://marketplace.microsoft.com/en-us/product/office/WA200010725?tab=Overview) and sign in. At work, your IT team may need to approve it. Older versions such as Excel 2016 and 2019 don't work. Excel on the web does.

1. Open `sales-bonus.xlsx` and click cell **D5**.
2. Open Claude: **Home > Add-ins** on Windows, or **Tools > Add-ins** on a Mac.
3. Paste the request below.

## Option B: Google Sheets

**Before the session:** install Claude from the Google Workspace Marketplace. It is in beta. Your Workspace administrator may need to allow it.

1. Upload `sales-bonus.xlsx` to Google Drive and open it.
2. Choose **File > Save as Google Sheets**. Claude doesn't work in Excel files, even inside Google Sheets.
3. In the new copy, choose **Extensions > Claude > Open Claude**.
4. Click cell **D5** and paste the request below.

## The request

```
Explain the formula in cell D5 in plain words, step by step,
using this person's numbers. What would happen if their sales
dropped below target?
```

**Expected result:** sales of $42,500 earn the 6% rate. They are above the $38,000 target, so the bonus is multiplied by 1.5, giving $3,825. Just below target the rate is 4% with no multiplier, giving about $1,520.

**Point out:** by default, Claude in Google Sheets asks before each change. In both tools, work on a copy.

**No add-in?** Attach the workbook to a chat on the web and ask the same question.
