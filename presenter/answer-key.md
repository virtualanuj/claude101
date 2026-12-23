# Answer key

Wording varies each time. The numbers should not.

## Exercise 1 (Lesson 4)

- Total revenue: **$77,100** from 1,542 units

| Region | Jan | Feb | Mar | Apr | Total |
|---|---|---|---|---|---|
| North | $6,000 | $6,300 | $6,750 | $7,250 | $26,300 |
| South | $5,250 | $5,250 | $5,350 | $5,750 | $21,600 |
| West | $7,600 | $8,000 | $7,600 | $6,000 | $29,200 |

- **Region needing attention:** West. It fell by $1,600 (about 21%) from March to April, and $2,000 (25%) from its February high.
- **A good answer also says** that West still has the highest total, and that the data doesn't explain the fall.
- South is the smallest region, but it is growing. If someone chose South, ask which they would worry about and why.

## Exercise 2 (Lesson 5)

| Row in the spreadsheet | Problem | Fix |
|---|---|---|
| 8 | South, February is a repeat of row 6 | Remove one |
| 11 | West, March has no revenue | 152 units × $50 = $7,600 |
| 12 | North, April shows 1,450 units, but revenue is $7,250 | $7,250 ÷ $50 = 145 units |

- Total as it is: **$74,750**
- Corrected total: **$77,100**
- By region: North $26,300, South $21,600, West $29,200

**Discuss:** the corrections are reasonable, but still assumptions. Two identical rows could be two real sales in another file. Someone should confirm with the person who made the file.

## Exercise 3 (Lesson 6)

- Total revenue, January to June: **$115,300**

| By region | | By month | | By product | |
|---|---|---|---|---|---|
| North | $41,300 | January | $18,850 | Lamps | $67,600 |
| West | $40,300 | February | $19,550 | Rugs | $47,700 |
| South | $33,700 | March | $19,700 | | |
| | | April | $19,000 | | |
| | | May | $19,000 | | |
| | | June | $19,200 | | |

- **Target:** $20,000 a month, from the project instructions. No month reached it.

## Exercise 4: receipts (desktop app)

- **9 real receipts.** `scan_009` is a copy of `scan_004`: same shop, date, amount and receipt number T-556.
- The two Blue Line Rail receipts are **not** duplicates. The dates and receipt numbers differ.
- `scan_007` has a smudged date. Claude should say so and not invent one.

| Travel | Meals | Office | Total |
|---|---|---|---|
| $344.00 | $72.25 | $57.75 | **$474.00** |

With the duplicate left in, the total would be $501.00.

## Exercise 5: whiteboard (mobile app)

| What | Who | By |
|---|---|---|
| Book the hall | Sam | Fri 5 Feb |
| Posters | Lee | Fri 12 Feb |
| Ask the bakery for a price | **Nobody** | **No date** |
| Email schools | Priya | Fri 19 Feb |

Five more volunteers are needed. The $600 budget has question marks, so it isn't confirmed. The fair is on Tuesday 2 March 2027.

## Exercise 6: venues (Claude in Chrome)

| | Places | Total for 40 | Cancellation |
|---|---|---|---|
| Venue 1 | 50 | $600 + $480 = $1,080 | Free up to 30 days before |
| **Venue 2** | 45 | $450 + $400 = **$850** | Free up to 14 days before |
| Venue 3 | 35 | $300 + $360 = $660 | No refunds |

**Venue 2.** Venue 1 is over the $900 budget, and Venue 3 is too small.

## Exercise 7: budget (Microsoft 365 or Google Workspace)

Two mistakes:

| Cell | Problem | Correct formula | Result |
|---|---|---|---|
| D11 | The total leaves out name badges | `=SUM(D5:D9)` | $1,170.00 becomes **$1,237.50** |
| D13 | Uses 40 people, typed in by hand | `=D11/B1` | $29.25 becomes **$27.50** |

The sheet said $30.00 was left. In fact the event is **$37.50 over budget**. With 40 people instead of 45, the total is $1,170.00 and $30.00 is left.

## Exercise 8: team discussion (Slack)

- **Decided:** customer workshop on **9 April** in the **training center**, for 25 people at most. The first plan was 8 April in the main office. Invite 20 and expect about 15.

| Who | What | By |
|---|---|---|
| Ben | Book the training center | Today, if possible |
| Aisha | Send invitations and ask about dietary requirements | 12 March |
| Tom | Prepare the slides | **No date** |

- **Still open:** who pays for lunch? Nobody answered.

## Exercise 9: reusable tool (Claude Code)

| Room | May hours | May income | June hours | June income |
|---|---|---|---|---|
| Blue | 9 | $360 | 7 | $280 |
| Green | 5 | $275 | 4 | $220 |
| Hall | 5 | $450 | 3 | $270 |
| Studio | | | 6 | $210 |
| **Total** | | **$1,085** | | **$980** |

In June, the Hall booking on 12 June has no hours. The tool should leave it out and report it. If June needed changes, that is a useful lesson too: ask Claude to make the tool handle new rooms.

## Exercise 10: think like the API

| Category | Messages | Count |
|---|---|---|
| Billing | 1, 5, 7, 10 | 4 |
| Delivery | 2, 6, 9 | 3 |
| Account | 3, 8, 12 | 3 |
| Other | 4, 11 | 2 |

Message 10 is about a double charge and a login problem. The line "choose the one about money" makes it Billing. Without that line, the answer may change.

## Demos

| Lesson | Expected result |
|---|---|
| 4 | An email with Thursday, 10:00, Room 2, one customer story each, and that Ana can't come |
| 7, desktop | 2025 total **$247,100**. Best January $24,500, worst August $15,550. North $81,050, South $85,150, West $80,900. August has different column names |
| 7, mobile | Saturday busiest (240 visitors). Friday best share of buyers: 45 of 180, 25% |
| 8, Chrome | Shop 1 at $135. Shop 2 costs $145. Shop 3 costs $125 but takes 7 to 10 days, and its page contains a planted instruction |
| 8, Slack | See `lesson-08-inside-other-tools/slack/expected-result.md` |
| 8, spreadsheet | Cell D5: $42,500 × 6% × 1.5 = **$3,825**. Just below target it would be about $1,520 |
| 9 | 9 rows kept, **$12,300** in total. Line 5 empty, line 7 duplicate, line 11 has no units |
| 10 | See `lesson-10-api/example-output.csv` |
