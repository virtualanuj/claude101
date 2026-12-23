# Exercise 9: build a tool you can use again

**Way 7, Claude Code.** About 10 minutes. You don't need to know how to program.

**You need:** a paid Claude plan. The **Code** tab in the [desktop app](https://claude.com/download) is the easiest place to start. No paid plan? See the end.

**Situation:** you rent out meeting rooms. Every month you get a bookings file and need the same summary.

1. Make a new folder. Copy only `bookings-may.csv` into it.
2. Open the folder in Claude Code and ask:

```
bookings-may.csv is the kind of file I get every month.
Build a small tool that reads a bookings file and shows hours and
income for each room, plus the total income. Income is hours times
hourly rate. If a value is missing, leave that row out of the totals
and tell me which row it was. Run it on the May file.
```

3. Now copy `bookings-june.csv` into the folder and ask:

```
Run the same tool on the June file. Don't change the tool.
```

**Check yourself**
- Did June work without changes, although it has a room that May didn't have?
- Did the tool tell you about the missing value?
- Read each request for approval before you accept it. What was Claude asking to do?

**On the Free plan:** attach the May file to a chat on the web and ask for the same summary. Then start a new chat for June. Notice that you have to explain everything again. That is the difference a tool makes.
