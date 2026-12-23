# Lesson 10 demo: sort comments with the API

**Recommended:** show `comments.csv`, then `example-output.csv`. Nothing needs to run. The example output is the expected answer, written by hand.

## Running it for real (optional)

You need [uv](https://docs.astral.sh/uv/), a Claude Console account with credit, and an API key. Each run costs a small amount.

1. Create a key at platform.claude.com. **Do this before the session, never on screen.**
2. Store the key in an environment variable called `ANTHROPIC_API_KEY`. Don't paste it into the script.
3. Open a terminal in this folder and run:

```bash
uv run sort_comments.py
```

If you see "Could not resolve authentication method", the key isn't set.

**Good discussion point:** comment 9, "Lovely lamp, but it came a week late", fits both Praise and Delivery. The request tells Claude how to decide.
