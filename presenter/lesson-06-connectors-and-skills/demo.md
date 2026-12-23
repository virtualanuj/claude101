# Way 1, web: connector and skill demo (1 minute)

Choose one. Both are optional.

## Skill

**Before the session**

1. In Claude, open **Plugins** in the sidebar and choose **Add > Upload plugin**. If you see **Customize** instead, go to **Skills**, select **+**, then **Create skill > Upload a skill**.
2. Upload `monthly-sales-report.zip`.
3. Make sure the skill is turned on. File creation must also be on, under **Settings > Capabilities**.

**Live:** open a new chat, attach `sales-clean.csv` from the participant folder for Lesson 6, and ask:

```
Prepare the monthly sales report for June 2026.
```

**Point out:** you never described the layout, the checks or the target. They came from the skill. Open `monthly-sales-report/SKILL.md` to show that a skill is just written instructions.

**Expected numbers:** June revenue $19,200, which is $200 more than May and $800 below target. North $7,750, South $6,000, West $5,450.

## Connector

**Before the session:** put `sales-clean.csv` in a Google Drive that holds nothing private. In Claude, go to **claude.ai/customize/connectors**, find Google Drive and connect it.

**Live:**

```
Find the file sales-clean in my Google Drive and tell me the total revenue.
```

**Expected number:** $115,300.

**Point out:** you signed in yourself, you can disconnect at any time, and Claude can only reach what your account can reach.
