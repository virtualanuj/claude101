# Showcase talking points (5 minutes)

The company and data are fictional. Say that the result was prepared in advance with Claude.

## 1. The problem (1 min)

Open the `input` folder. Point out:

- North lists one row per product and month. South writes dates as 30/04/2026 and prices with dollar signs. West puts months across the top.
- The same product appears as "Chairs", "Chair" and "CHAIRS".
- The CEO has a theory: chair prices.

Ask: **"How long would this take you?"**

## 2. The power (2 min)

Show `prompt.md`, then `finished-result/dashboard.html`, then `board-brief.docx`.

| Finding | Number |
|---|---|
| Profit, April to June | $278,680 |
| Profit, July to September | $248,442 |
| Change | −$30,238 (−10.9%) |
| Late-delivery refunds in West | −$29,238 |
| Higher rug costs | −$13,584 |
| Other refunds | −$204 |
| Other sales volume | +$4,840 |
| Chair price rise, after lost sales | +$7,948 |

Three things worth saying:

- It combined three layouts and removed a row that West had entered twice. Leaving it in would have overstated last quarter's profit by $27,240.
- It noticed that South had already subtracted refunds, and avoided subtracting them again.
- It disagreed with the CEO, and showed why.

## 3. The limits (1.5 min)

**Read this aloud:** "Claude says West's deliveries were late but can't say why. Here is what everyone at Juniper Home knew, and nobody wrote down. West's warehouse was closed from 10 August to 13 September for roof repairs."

Pause. Then:

1. **The missing fact.** The numbers were right, and the most important reason was still missing. It changes the advice, because the problem may already be over.
2. **The right definition.** "Revenue" means two things in these files. Only the company can decide which is official.
3. **Cause or coincidence.** Chair sales fell about 13% when the price rose. Other things may have played a part.
4. **Who is responsible.** The brief looks finished. Would you present it without checking it?

## 4. The promise (30 sec)

"By the end of this hour, you'll know how to do this, and how to check it."

## If you run it live

Claude's answer may be better or worse than the saved one, and it may guess at a cause. Both are useful. If it guesses, ask the room: "Where in the files does it say that?"
