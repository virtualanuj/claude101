# Way 6, Claude Tag in Slack: demo (2 minutes)

**Shows:** Claude catches up on a discussion where the whole team can see it.

**You need:** Slack access is not enough. Claude Tag needs a **Team or Enterprise Claude plan**, and an owner of that Claude organization must connect your Slack workspace once. It isn't available on Free, Pro, Max or Ultra. Work in channels is charged by use, so the owner sets a spending limit. See [setting up Claude Tag](https://claude.com/docs/claude-tag/admins/setup-overview).

**Not sure if it is set up?** In a channel, type `@Claude what can you access from this channel?`

## Option A: live in Slack

**Before the session**

1. Create a new channel, for example `#claude-practice`. Don't use a real project channel.
2. Post the first line of `sample-thread.txt` as a message, then add the other lines as replies. Keep the names in the text, because every message will come from you.

**Live:** reply in the same thread:

```
@Claude summarize this thread for someone who missed it. List what was
decided, who does what by when, and what is still open.
If something changed during the discussion, give the latest version.
```

## Option B: no Claude Tag

Attach `sample-thread.txt` to a chat on the web and use the same request without `@Claude`. Or show `expected-result.md`.

**Point out:** the date changed halfway through. A good summary gives the final date, not the first one.
