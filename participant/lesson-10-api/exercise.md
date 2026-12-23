# Exercise 10: think like the API

**Way 8, API.** About 5 minutes. The first part needs no programming, and the Free plan is enough.

**Situation:** your help desk gets thousands of messages. Software should send each one to the right team, using Claude. Software can't handle a friendly paragraph. It needs exactly the same format every time.

## Part 1: be the software

Open `messages.csv`, copy everything and paste it into a new chat on the web. Then add:

```
Sort each message into exactly one of these categories:
Billing, Delivery, Account, Other.
If a message fits two, choose the one about money.

Reply with one line per message in this format and nothing else:
ID,Category
```

**Check yourself**
- Could a program read this answer without help?
- How many messages are in each category?
- What did Claude do with message 10? Which part of the request decided it?

Now remove the line about money, start a new chat and try again. This is what developers do: they test and improve the request, then let software send it thousands of times.

## Part 2: use the real API (optional)

For people who are comfortable with a terminal. You need [uv](https://docs.astral.sh/uv/), a Claude Console account with credit, and an API key. Each run costs a small amount.

1. Create a key at platform.claude.com and store it in an environment variable called `ANTHROPIC_API_KEY`. Never paste it into a file, a chat or a screenshot.
2. In this folder, run:

```bash
uv run sort_messages.py
```
