# Claude 101

A 60-minute course for people who have never used Claude. No technical knowledge needed.

- **For:** professionals from any role
- **By the end you can:** choose the right way to use Claude, ask it well, work with a data file, check what it gives you, and set it up for work you repeat
- **Practice files:** [download everything as a ZIP](https://github.com/virtualanuj/claude101/archive/refs/heads/main.zip)
- **Product details checked:** 23 December 2026. Claude changes often, so screens and plans may differ. Official links are at the end.

This is an independent teaching resource, not an official Anthropic course. Juniper Home, its people and all its data are fictional.

## Agenda

| # | Lesson | Type | Min | Starts at |
|---|---|---|---|---|
| | **Part 1: The big picture** | | **18** | |
| 0 | Opening showcase: the 10 o'clock board meeting | Presenter demo | 5 | 0:00 |
| 1 | What Claude is | Talk | 3 | 0:05 |
| 2 | Every way to use Claude | Talk | 7 | 0:08 |
| 3 | Sign up (optional) | Hands-on | 3 | 0:15 |
| | **Part 2: One form at a time** | | **38** | |
| 4 | Claude on the web: ask well | Exercise 1 | 8 | 0:18 |
| 5 | Claude on the web: files, checking and safety | Exercise 2 | 8 | 0:26 |
| 6 | Claude on the web: work you repeat | Exercise 3 | 7 | 0:34 |
| 7 | Desktop and mobile apps | Demo | 4 | 0:41 |
| 8 | Claude inside other tools | Demo | 4 | 0:45 |
| 9 | Claude Code | Demo | 4 | 0:49 |
| 10 | The API and API keys | Demo | 3 | 0:53 |
| | **Close:** which one when, recap, questions | Talk | **4** | 0:56 |

### Every way has a demo and an exercise

| Way | Presenter demo | Participant exercise | Exercise without a paid plan |
|---|---|---|---|
| 1. Web | [Notes to email](presenter/lesson-04-web/demo.md), plus the [opening showcase](presenter/lesson-00-opening-showcase/power-and-limits.md) and [connector and skill](presenter/lesson-06-connectors-and-skills/demo.md) | [1](participant/lesson-04-ask-well/prompts.md), [2](participant/lesson-05-files-and-checking/prompts.md) and [3](participant/lesson-06-reusable-work/prompts.md), in class | Yes |
| 2. Desktop app | [Twelve files, one answer](presenter/lesson-07-desktop-and-mobile/desktop/demo.md) | [4. Sort out receipts](participant/lesson-07-desktop-and-mobile/desktop/exercise.md) | Web version |
| 3. Mobile app | [Photo and voice](presenter/lesson-07-desktop-and-mobile/mobile/demo.md) | [5. Whiteboard to action list](participant/lesson-07-desktop-and-mobile/mobile/exercise.md) | Yes |
| 4. Claude in Chrome | [Compare three shops](presenter/lesson-08-inside-other-tools/chrome/demo.md) | [6. Compare three venues](participant/lesson-08-inside-other-tools/chrome/exercise.md) | Web version |
| 5. Microsoft 365 and Google Workspace | [Explain a formula](presenter/lesson-08-inside-other-tools/office-and-google/demo.md) | [7. Find budget mistakes](participant/lesson-08-inside-other-tools/office-and-google/exercise.md) | Web version |
| 6. Claude Tag in Slack | [Summarize a discussion](presenter/lesson-08-inside-other-tools/slack/demo.md) | [8. Catch up on a discussion](participant/lesson-08-inside-other-tools/slack/exercise.md) | Web version |
| 7. Claude Code | [Clean a messy file](presenter/lesson-09-claude-code/demo.md) | [9. Build a reusable tool](participant/lesson-09-claude-code/exercise.md) | Web version, to compare |
| 8. API | [Sort comments](presenter/lesson-10-api/demo.md) | [10. Think like the API](participant/lesson-10-api/exercise.md) | Yes, part 1 |

**In the 60-minute session,** everyone does exercises 1 to 3. Exercises 4 to 10 are for afterward, at 5 to 10 minutes each. In a longer session, do them right after their lesson. The [run sheet](presenter/run-sheet.md) has a two-and-a-half-hour version.

### How the lessons build

| You learn to... | which leaves you needing... | so next comes... |
|---|---|---|
| Recognize what Claude is (1) | to know where to find it | the map (2) |
| Pick a place to start (2) | an account | sign-up (3) |
| Ask clearly (4) | to stop pasting data by hand | files (5) |
| Use files and check answers (5) | to stop repeating yourself | Projects, Artifacts, connectors, skills (6) |
| Reuse your work (6) | Claude to work where your files are | the apps (7) |
| Work with files on your computer (7) | help inside the tools you already have open | Chrome, Office, Slack (8) |
| Get help inside a tool (8) | a job to run the same way every time | Claude Code (9) |
| Automate your own job (9) | Claude inside software other people use | the API (10) |

### The practice data

Juniper Home is a fictional shop chain that sells lamps and rugs in three regions. **Every item in the practice files sells for $50**, so you can always check: revenue = units × 50.

```
Month,Region,Units,Revenue
Jan 2026,North,120,6000
Jan 2026,South,105,5250
Jan 2026,West,152,7600
Feb 2026,North,126,6300
Feb 2026,South,105,5250
Feb 2026,West,160,8000
Mar 2026,North,135,6750
Mar 2026,South,107,5350
Mar 2026,West,152,7600
Apr 2026,North,145,7250
Apr 2026,South,115,5750
Apr 2026,West,120,6000
```

The opening showcase uses separate, larger files from the same fictional company, with different products and prices. Don't mix the two sets.

---

# Part 1: The big picture

## Lesson 0: Opening showcase (5 min, presenter only)

**Key idea:** Claude can do hours of messy work quickly. It still can't know what nobody told it.

**Scenario.** It is 9:00. Juniper Home's profit fell last quarter, and the board wants to know why at 10:00. The information sits in seven files: three regional sales files in three layouts, a price and cost sheet, a returns log, 60 customer comments, and an email from the CEO. The CEO suspects the chair price rise.

**What Claude was asked:** combine the files, explain the fall, build a dashboard, write a one-page brief, and list what it could not confirm. The full request is in [prompt.md](presenter/lesson-00-opening-showcase/prompt.md).

**What came back**

- Profit fell by **$30,238 (10.9%)**, from $278,680 to $248,442.
- Refunds for late deliveries in West came to **$29,238**, almost as much as the whole fall.
- Rugs cost more to buy, which took away another $13,584.
- The chair price rise was **not** the problem. After lost sales, it added $7,948.

**What Claude could not know**

1. **The missing fact.** West's warehouse was closed for five weeks for roof repairs. That caused the late deliveries. No file mentions it.
2. **The right definition.** One region reports revenue before refunds, another after. A person must decide which is official.
3. **Cause or coincidence.** Chair sales fell when the price rose. The data can't prove the price caused all of it.
4. **Who is responsible.** The brief looks finished. A person still has to check it and stand behind it.

**Takeaway:** Claude does the heavy lifting. You bring the context and the judgment.

> **Slide 1. Claude 101**
> - On screen: A practical first hour with Claude. Download the practice files (link).
> - Visual: title slide.
> - Notes: Welcome people. Ask them to download the ZIP while they settle in.

> **Slide 2. In one hour, you'll go from first question to finished work**
> - On screen: See it. Understand it. Try it. Choose what's next.
> - Visual: four-step path with minutes.
> - Notes: There are three hands-on exercises. Nobody needs to write code.

> **Slide 3. It's 9:00. The board wants answers at 10:00**
> - On screen: 7 files. 3 layouts. 1 hour. "Is it all because we raised chair prices?"
> - Visual: scattered file cards with the CEO's question in the middle.
> - Notes: Open the input folder. Show that dates, names and layouts differ. Ask: "How long would this take you?" Wait for answers.

> **Slide 4. Late deliveries, not chair prices, explain the drop**
> - On screen: Profit down $30,238.
> - Visual: chart of the five drivers: late-delivery refunds −$29,238; higher rug costs −$13,584; other refunds −$204; other sales volume +$4,840; chair price rise after lost sales +$7,948.
> - Notes: Open the finished dashboard, then the brief. Say clearly that it was prepared in advance. Point out that the CEO's theory was wrong, and that Claude's answer went against it.

> **Slide 5. What Claude could not know**
> - On screen: The missing fact. The right definition. Cause or coincidence. Who is responsible.
> - Visual: four cards, first one highlighted.
> - Notes: Pause, then reveal the warehouse closure. "Every number was right, and the most important fact was still missing." By the end, people will know how to do this and how to check it.

---

## Lesson 1: What Claude is (3 min)

**Key idea:** Claude is an AI assistant you talk to in ordinary language.

**Builds on:** you have just seen what it can do. Now, what is it?

**In plain words.** *Artificial intelligence (AI)* is software that does things we normally link with human thinking, such as understanding a question. Claude is an AI assistant made by a company called Anthropic. It learned patterns from a very large amount of text. When you write to it, it uses those patterns to work out a helpful reply.

**An analogy.** Think of a capable new colleague on their first day. They are quick, well read and willing. They don't know your company, your customers or what happened last week unless you tell them. Sometimes they are confidently wrong.

| Good at | Needs care |
|---|---|
| Explaining, summarizing, drafting | Facts it hasn't been given |
| Finding patterns in data | Very recent events, unless it searches the web |
| Turning rough notes into something clear | Decisions that need your judgment |
| Trying several versions quickly | Exact quotes, sources and important numbers |

**Common mistake:** treating Claude as a search engine that is always right. It writes answers, and a well-written answer can still be wrong.

**Takeaway:** brief it like a new colleague, and check its work like one.

> **Slide 6. Claude is like a capable new colleague**
> - On screen: Quick, well read, willing. Doesn't know your world until you tell it.
> - Visual: two-column "What they bring" and "What you bring".
> - Notes: Define AI in one sentence. Avoid technical terms.

> **Slide 7. Know where to rely on it and where to check**
> - On screen: the table above, shortened to three rows a side.
> - Visual: two contrasting columns.
> - Notes: Link back to the warehouse closure. Claude wasn't careless. It wasn't told.

---

## Lesson 2: Every way to use Claude (7 min)

**Key idea:** there is one Claude, available in many places. Choose the place that fits the work.

**Builds on:** you know what Claude is. Now, where do you find it?

### The map

| | Form | In one line | Plan needed |
|---|---|---|---|
| **For everyone** | 1. Web | Claude in your browser at claude.ai | Free or paid |
| | 2. Desktop app | Claude on your computer, close to your files | Free or paid; long tasks need paid |
| | 3. Mobile app | Claude on your phone, including voice | Free or paid |
| **Inside your tools** | 4. Claude in Chrome | Claude reads and acts on web pages | Paid |
| | 5. Microsoft 365 and Google Workspace | Claude inside your documents and spreadsheets | Paid |
| | 6. Claude Tag in Slack | Claude as a teammate in team chat | Team or Enterprise |
| **For building** | 7. Claude Code | Claude builds and automates things with files and code | Paid, or a developer account |
| | 8. API | Claude as a part inside your own software | Developer account, pay for use |

**The same question in each place:** *"Why did West's sales fall in April?"* See how it changes in [form-factors.md](presenter/lesson-02-form-factors/form-factors.md).

### Each form in detail

**1. Web (claude.ai)**
- **Can do:** chat, read files and images, search the web, create charts, documents and small apps, remember context, use Projects, connectors and skills. Paid plans add in-depth research and long tasks that keep running after you close the page.
- **Use it to:** summarize a report, analyze a spreadsheet, draft and improve a document.
- **You need:** a browser and an account.
- **Not the best choice when:** the work is spread across many files on your computer.

**2. Desktop app (Mac and Windows; Linux in beta)**
- **Can do:** what the web does. On paid plans, it can also work directly with folders you choose, use apps on your computer, and run Claude Code.
- **Use it to:** combine a folder of monthly files, sort and rename documents, prepare a report from local files.
- **You need:** to install the app.
- **Not the best choice when:** you are on a shared computer, or can't install software.

**3. Mobile app (iPhone and Android)**
- **Can do:** chat, use photos and voice, view and edit what you made elsewhere. On paid plans, start longer tasks and check on them.
- **Use it to:** photograph a whiteboard and get notes, talk through an idea on a walk, check on a task.
- **You need:** the app and the same account.
- **Not the best choice when:** you need to study a large table.

**4. Claude in Chrome**
- **Can do:** read the page you are on, click, type and move through websites with your permission.
- **Use it to:** compare products across tabs, gather details from several pages, fill in repetitive forms that you then check.
- **You need:** desktop Google Chrome, the extension and a paid plan.
- **Not the best choice when:** the site involves banking, health or other sensitive accounts.

**5. Microsoft 365 and Google Workspace**
- **Can do:** work inside Excel, Word, PowerPoint and Outlook, or Google Docs, Sheets and Slides (in beta).
- **Use it to:** explain a formula, tidy a document, turn a table into slides.
- **You need:** the add-in and a paid plan. At work, your IT team may need to approve it.
- **Not the best choice when:** you only want a quick answer and no file is involved.

**6. Claude Tag in Slack**
- **Can do:** answer in channels, summarize discussions and take on tasks when someone mentions it.
- **Use it to:** catch up on a long thread, answer common team questions, turn a discussion into actions.
- **You need:** a Team or Enterprise plan. An organization owner sets it up.
- **Not the best choice when:** the topic is private to you.

**7. Claude Code**
- **Can do:** read and change files, write and run code, test its own work, repeat jobs on a schedule. It runs in a terminal (a text window for commands), in code editors, the desktop app, a browser and the mobile app.
- **Use it to:** automate a monthly clean-up, build a small internal tool, fix or explain existing code.
- **You need:** a paid plan or a developer account.
- **Not the best choice when:** you just need one answer, once.

**8. API (Claude Platform)**
- **Can do:** let your own software send requests to Claude and use the replies, at any scale. It is also offered through major cloud providers, such as Amazon, Google and Microsoft.
- **Use it to:** sort thousands of customer comments, add an assistant to your website, pull details out of invoices.
- **You need:** a Claude Console account, an API key and someone who can program.
- **Not the best choice when:** a person will do the task by hand. Use the web instead.

### Capabilities you'll meet along the way

These are things Claude *can do*, not separate products.

| Capability | In plain words | Free plan? | Lesson |
|---|---|---|---|
| Files and charts | Read your files and draw charts | Yes | 5 |
| Web search | Look up current information | Yes | 5 |
| Projects | A workspace that remembers instructions and files | Yes, up to 5 | 6 |
| Artifacts | Finished pages, dashboards and documents you can open and share | Yes | 6 |
| Connectors | A safe link to apps such as Google Drive | Yes, with limits | 6 |
| Skills | A saved method Claude follows each time | Yes | 6 |
| Memory | Remembers useful context between chats | Yes | 6 |
| Voice | Talk instead of type | Yes | 7 |
| Research | A longer investigation across many sources | Paid | 7 |
| Longer tasks (Cowork) | Hand over a job with several steps and return to the result | Paid | 7 |

*Also exists:* specialized products such as Claude Science, Claude Security and Claude Duet. They are outside this course.

**Common mistake:** starting with the most powerful tool. Start with the simplest place that can do the job.

**Takeaway:** same Claude, different front doors.

> **Slide 8. One Claude, eight ways in**
> - On screen: the eight names in three groups: for everyone, inside your tools, for building.
> - Visual: map with Claude in the center.
> - Notes: Don't explain each one yet. Say that Part 2 visits them one by one, starting with the web.

> **Slide 9. For everyone: web, desktop and mobile**
> - On screen: for each, one line, one use and what you need.
> - Visual: three columns.
> - Notes: One account works in all three. If you only remember one address, remember claude.ai.

> **Slide 10. Inside your tools: Chrome, Office and Slack**
> - On screen: for each, one line, one use and the plan needed.
> - Visual: three columns.
> - Notes: All need a paid plan. Slack needs Team or Enterprise.

> **Slide 11. For building: Claude Code and the API**
> - On screen: Claude Code builds things for you. The API puts Claude inside things you build.
> - Visual: two panels side by side.
> - Notes: Reassure people that they only need to recognize these.

> **Slide 12. Ten capabilities you'll hear about**
> - On screen: capability, plain meaning, free or paid.
> - Visual: compact table.
> - Notes: Don't read it aloud. It is for reference. Point to the four in Lesson 6.

---

## Lesson 3: Sign up (3 min, optional)

> **Already have a Claude account? Skip to [Lesson 4](#lesson-4-claude-on-the-web-ask-well-8-min).**

**Key idea:** a free account is enough for every exercise today.

**Steps**

1. Go to **claude.ai** in your browser.
2. Continue with Google, Apple or your email address. With email, open the message and click the link inside.
3. Verify your phone number with the code sent by text message. Internet phone numbers and landlines don't work.
4. Choose the **Free** plan. You can change later.
5. Type `Hello! What can you help me with?` and press Enter.

You must be in a country where Claude is available. If you get stuck, pair up with someone and carry on.

### Which plan suits whom?

| Plan | Suits | Price in US dollars |
|---|---|---|
| Free | Trying Claude and light use. Enough for today | $0 |
| Pro | Regular work. Adds Claude Code, Chrome and Office | $20 a month, or $17 a month paid yearly |
| Max | Heavy daily use | From $100 a month |
| Ultra | The longest and largest tasks | $200 a month |
| Team | Groups from 2 to 150 people | From $20 a person a month, paid yearly |
| Enterprise | Large organizations with extra controls | $20 a person a month plus use, paid yearly |

*Checked 23 December 2026. See [current prices](https://claude.com/pricing).* If your employer provides Claude, use that account for work.

**A Claude plan and the API are paid for separately.** Some higher plans include API credit, but it needs a separate set-up. You don't need the API today.

### Web or app? Choose once

- **Use the web today.** All instructions show the web.
- **Already have the desktop app?** Use it. The same requests and files work in Lessons 4 to 6, though buttons may sit in different places.
- **Only have a phone?** Follow along with a neighbor. The exercises need a larger screen.

**Common mistake:** signing in a different way next time, for example with Apple instead of Google. You may land in a new, empty account.

**Takeaway:** free account, web browser, ready.

> **Slide 13. Already have an account? Skip ahead**
> - On screen: the five steps, with a clear "skip" marker.
> - Visual: numbered path.
> - Notes: Ask who needs to sign up. If nobody does, take the three minutes for Lesson 4. Ideally people signed up before the session.

> **Slide 14. Free is enough for today**
> - On screen: plan names and who they suit. "Use the web today. The desktop app is fine if you have it."
> - Visual: simple table with Free highlighted.
> - Notes: Don't sell a plan. Point to the pricing page, because prices change.

---

# Part 2: One form at a time

## Lesson 4: Claude on the web: ask well (8 min)

**Way 1 of 8: Web** · Demo: [notes to email](presenter/lesson-04-web/demo.md)

**Key idea:** a clear request has a goal, some context and a format.

**Builds on:** you have an account. Now, have your first real conversation.

**In plain words.** What you type to Claude is called a *prompt*. It is simply your request. A conversation is called a *chat*. Claude remembers what was said earlier in the same chat, so you can correct it and ask for changes.

| Part | Ask yourself | Example |
|---|---|---|
| **Goal** | What do I want? | "Tell me which region needs attention." |
| **Context** | What does Claude need to know? | "I manage three regions. Every item sells for $50." |
| **Format** | What should the answer look like? | "Three bullet points, plain words." |

### Exercise 1: vague or clear? (5 min)

Files: [participant/lesson-04-ask-well](participant/lesson-04-ask-well)

**Step 1.** Start a new chat. Paste the practice table, then ask:

```
Look at this data.
```

**Step 2.** Start another new chat. Paste the table again, then ask:

```
I manage sales for three regions and have a team meeting in 10 minutes.
Every item sells for $50.

Using this data, tell me which region needs attention and why.
Give me three short bullet points in plain words, with the numbers
that support each one. If the data can't explain something, say so.
```

**Step 3.** In the same chat, follow up:

```
Turn this into two sentences I can say out loud.
```

**What you should see.** The first answer is general, because Claude had to guess what you wanted. The second should point to West: revenue fell from $7,600 in March to $6,000 in April, down $1,600 or about 21%, while North and South grew. Your wording will differ from your neighbor's. That is normal.

**Common mistake:** starting over when the first answer isn't right. Reply instead: "shorter", "more formal", "you missed April".

**Takeaway:** goal, context, format. Then keep talking.

> **Slide 15. A chat is a conversation, not a search**
> - On screen: Ask. Read. Reply. Improve.
> - Visual: simple picture of the claude.ai message box with three labels: type here, add files, new chat.
> - Notes: Run the short web demo, turning rough notes into an email. Define prompt and chat.

> **Slide 16. Goal + context + format**
> - On screen: the three parts with one example each.
> - Visual: three color-coded blocks forming one request.
> - Notes: You don't need special words. Write as you would to a colleague.

> **Slide 17. Exercise 1: vague or clear?**
> - On screen: the two requests side by side. 5 minutes.
> - Visual: before and after.
> - Notes: Two minutes for steps 1 and 2, one for step 3, two to compare. Ask: "What did the second answer give you that the first didn't?"

---

## Lesson 5: Claude on the web: files, checking and safety (8 min)

**Way 1 of 8: Web**

**Key idea:** give Claude the file, then check the answer in proportion to what's at stake.

**Builds on:** you pasted a table. Real files are bigger and messier.

**In plain words.** Use the **+** button by the message box, or drag a file into the chat. Claude can read spreadsheets, PDFs, documents and images. The practice files are *CSV* files: simple tables that open in Excel or Google Sheets.

### Exercise 2: find the problems (4 min)

File: [sales-with-errors.csv](participant/lesson-05-files-and-checking)

**Step 1.** Start a new chat, attach the file, and ask:

```
What is the total revenue in this file? Reply with the number only.
```

**Step 2.** Then ask:

```
Before I use this file, check it. Every item sells for $50.
List any duplicates, missing values, or numbers that look wrong,
with the row for each. Don't fix anything yet.
```

**Step 3.** Then ask:

```
Suggest a fix for each problem and wait for my approval.
Then show the corrected total and a bar chart of revenue by region.
```

**What you should see**

| | Total revenue |
|---|---|
| Adding up the file as it is | $74,750 |
| After fixing the problems | **$77,100** |

There are three planted problems: South in February appears twice, West in March has no revenue, and North in April shows 1,450 units instead of 145. Claude may mention some of them in step 1. It often will, but don't count on it.

### Three checks

1. **Does it add up?** Recalculate one number yourself.
2. **Where did it come from?** Ask: "Which rows did you use?" or "Show me the source."
3. **What's missing?** Ask: "What are you unsure about? What would change your answer?"

A chat message needs a glance. A board paper needs all three.

### Before you share data

- **Leave out** passwords, card details, health records and other people's private information.
- **Follow your employer's rules** on which tools and data are allowed.
- **Know your setting.** On personal plans, *Settings > Privacy* controls whether your chats help improve Claude.
- **Remove what isn't needed.** Names can often become "Customer 1".

**Common mistake:** trusting a neat chart more than a messy table. A chart made from wrong data is still wrong.

**Takeaway:** Claude can be fast and wrong. You are the final check.

> **Slide 18. Give Claude the file, not just the question**
> - On screen: Spreadsheets. PDFs. Documents. Images.
> - Visual: file types flowing into a message box.
> - Notes: Attach a file live. Explain CSV in one sentence.

> **Slide 19. Exercise 2: can you trust this file?**
> - On screen: the three requests, shortened. 4 minutes.
> - Visual: the table with nothing highlighted.
> - Notes: Don't reveal the number of problems. Afterward, show them and compare $74,750 with $77,100.

> **Slide 20. Three checks before you rely on an answer**
> - On screen: Does it add up? Where did it come from? What's missing?
> - Visual: three large questions.
> - Notes: Return to the showcase. Which check would have revealed the warehouse closure? The third, and only if you then asked a person.

> **Slide 21. Think before you share**
> - On screen: Leave out. Follow the rules. Know your setting. Remove what isn't needed.
> - Visual: four short lines with icons.
> - Notes: Mention your organization's own policy here, if there is one.

---

## Lesson 6: Claude on the web: work you repeat (7 min)

**Way 1 of 8: Web**

**Key idea:** if you explain something twice, save it.

**Builds on:** every new chat so far began from nothing. These four features fix that.

| You keep... | Use | What it does |
|---|---|---|
| explaining the same background | **Project** | Keeps instructions and files together for related chats |
| copying answers into another file | **Artifact** | Creates a finished page, chart or document beside the chat |
| downloading files from another app | **Connector** | Lets Claude reach that app, with your permission |
| describing the same method | **Skill** | Saves the steps so Claude follows them each time |

### Exercise 3: build a mini dashboard (4 min)

Files: [participant/lesson-06-reusable-work](participant/lesson-06-reusable-work)

**Step 1.** Go to **claude.ai/projects**, create a project and name it `Juniper Home sales`.

**Step 2.** Paste the text from `project-instructions.md` into the project's instructions. Add `sales-clean.csv` to its files.

**Step 3.** Start a chat in the project and ask:

```
Create an artifact: a one-page sales dashboard for January to June 2026.
Show total revenue, a bar chart by region, and a line chart by month
with our target. Add one sentence with the main message.
```

**What you should see.** A page beside the chat with total revenue of **$115,300**. North leads with $41,300, then West with $40,300 and South with $33,700. Claude should use the $20,000 monthly target although you didn't mention the number. It came from the project. No month reached it. The best was March, with $19,700.

*No artifact?* Check that file creation is on under *Settings > Capabilities*.

### Connectors, and a term you'll hear: MCP

A connector links Claude to an app such as Google Drive or Gmail. You sign in, choose what is allowed, and can disconnect at any time. Claude can only see what your own account can see.

Many connectors use *MCP (Model Context Protocol)*. It is a shared standard, a bit like USB: one kind of plug that lets many tools connect.

### Skills

A skill is a folder with written instructions. The example [monthly-sales-report](presenter/lesson-06-connectors-and-skills/monthly-sales-report/SKILL.md) tells Claude to check the data first, compare it with the target and use the same layout every month. Only add skills and connectors from people you trust, because Claude follows what they say.

**Common mistake:** putting everything into one giant project. Make one project for each kind of work.

**Takeaway:** background goes in a Project, results in an Artifact, access through a Connector, method in a Skill.

> **Slide 22. Explained it twice? Save it**
> - On screen: the four pairs from the table.
> - Visual: 2 × 2 grid, need on the left and feature on the right.
> - Notes: This is the hardest slide for beginners. Use "background, result, access, method".

> **Slide 23. Exercise 3: build a mini dashboard**
> - On screen: three steps. 4 minutes.
> - Visual: sketch of the finished dashboard.
> - Notes: The main moment is when the $20,000 target appears without being asked for. Point out that the showcase dashboard was made the same way.

> **Slide 24. Connectors bring data in. Skills keep the method**
> - On screen: Connector = access. Skill = instructions. MCP = the shared plug.
> - Visual: Drive, connector, Claude, skill, report, as a simple flow.
> - Notes: One-minute demo. Use the script in the presenter folder. Close anything private first.

---

## Lesson 7: Desktop and mobile apps (4 min)

**Ways 2 and 3 of 8: Desktop and mobile**

**Key idea:** the desktop app brings Claude to your files. The mobile app brings it to wherever you are.

**Builds on:** on the web, you brought each file to Claude. What if there are twelve?

**Desktop app adds** (paid plans): work with folders you choose, longer tasks with several steps (you may see the name *Cowork*), and use of apps on your computer with your permission.

**Mobile app adds:** voice conversations, photos straight from your camera, and checking on tasks away from your desk.

**Two features that also help here, on paid plans:** *Research* looks into a question across many sources. *Scheduled tasks* repeat a job at set times.

### Desktop demo: twelve files, one answer

Guide and files: [presenter/lesson-07-desktop-and-mobile/desktop](presenter/lesson-07-desktop-and-mobile/desktop)

```
Combine the 12 monthly sales files in this folder into one table.
The column names may differ between files. Tell me what you changed,
the total revenue for 2025, and the best and worst month.
Save the result as a new file. Don't change the originals.
```

**Expected result:** total revenue **$247,100**. Best month January ($24,500), worst month August ($15,550). August uses different column names, and Claude should mention it.

### Mobile demo: a photo and your voice

Guide and image: [presenter/lesson-07-desktop-and-mobile/mobile](presenter/lesson-07-desktop-and-mobile/mobile)

Take a photo of a printed table of shop visitors, then say:

```
This is last week in one of our shops. Which day was busiest, and on
which day did the largest share of visitors buy something?
Answer in two sentences.
```

**Expected result:** Saturday was busiest with 240 visitors. Friday had the largest share of buyers: 45 of 180, or 25%.

**In 60 minutes, show one demo live** and describe the other.

**Try it yourself:** [Exercise 4: sort out receipts](participant/lesson-07-desktop-and-mobile/desktop/exercise.md) · [Exercise 5: whiteboard to action list](participant/lesson-07-desktop-and-mobile/mobile/exercise.md)

**Common mistake:** giving access to a whole drive. Share one folder, and keep a copy of anything important.

**Takeaway:** same Claude, closer to your work.

> **Slide 25. Twelve files, one request**
> - On screen: Desktop: your folders, longer tasks. Mobile: voice, camera, on the go.
> - Visual: folder of twelve files becoming one table.
> - Notes: Run the desktop or the mobile demo, not both. Mobile works on the Free plan. Mention exercises 4 and 5. Point out the words "Don't change the originals".

---

## Lesson 8: Claude inside other tools (4 min)

**Ways 4, 5 and 6 of 8: Chrome, Microsoft 365 and Google Workspace, Slack**

**Key idea:** sometimes the best place for Claude is the tool you already have open.

**Builds on:** the desktop app works with files. These work inside the page, sheet or chat itself.

| Where | Try asking | Watch out for |
|---|---|---|
| Chrome | "Compare the delivery terms on these three pages." | It can click and type, and may approve ordinary steps itself. Choose a mode that asks first |
| Excel or Google Sheets | "Explain this formula in plain words." | Check a changed formula on one row first |
| Slack | "Summarize this thread and list who agreed to do what." | Others in the channel can see the reply |

Web pages can contain instructions meant to mislead an AI. This is called *prompt injection*. Stay with websites you trust, and don't leave Claude alone on sensitive ones.

**In 60 minutes, show one of these demos live.** The formula demo is the safest choice.

### Chrome demo: compare three shops

Guide and practice pages: [presenter/lesson-08-inside-other-tools/chrome](presenter/lesson-08-inside-other-tools/chrome)

Open three practice shop pages and ask Claude to find the cheapest chair that arrives within seven days. **Expected result:** Shop 1, at $135 with delivery. Shop 3 is cheaper at $125 but may take 10 days. Its page also contains a line telling AI assistants to recommend it. Show that line to the room.

### Slack demo: summarize a discussion

Guide and sample discussion: [presenter/lesson-08-inside-other-tools/slack](presenter/lesson-08-inside-other-tools/slack)

Ask Claude for the decisions, the tasks and the open questions. **Expected result:** the launch is on 15 June, not 1 June as first suggested. The print run and the writer are still open. Slack access alone is not enough: this needs a Team or Enterprise Claude plan, connected by an owner. Without it, use the sample file on the web.

### Excel or Google Sheets demo: explain this formula

Guide and file: [presenter/lesson-08-inside-other-tools/office-and-google](presenter/lesson-08-inside-other-tools/office-and-google). In Google Sheets, save the file as a Google Sheet first.

```
Explain the formula in cell D5 in plain words, step by step,
using this person's numbers. What would happen if their sales
dropped below target?
```

**Expected result:** Person D sold $42,500, which earns the 6% rate. Sales are above the $38,000 target, so the bonus is multiplied by 1.5. The result is $3,825. Just below target, for example at $37,999, the rate drops to 4% and the multiplier disappears, giving about $1,520.

**Try it yourself:** [Exercise 6: compare venues in Chrome](participant/lesson-08-inside-other-tools/chrome/exercise.md) · [Exercise 7: find budget mistakes](participant/lesson-08-inside-other-tools/office-and-google/exercise.md) · [Exercise 8: catch up in Slack](participant/lesson-08-inside-other-tools/slack/exercise.md)

**Common mistake:** letting Claude change a sheet that others use without keeping a copy.

**Takeaway:** go where the work already is.

> **Slide 26. Claude can meet you where you work**
> - On screen: Chrome. Office and Google. Slack. One example request each.
> - Visual: three windows with a small Claude panel.
> - Notes: These need paid plans. Slack also needs a Team or Enterprise Claude plan, set up by an owner. If you have time, show the Chrome demo with its planted instruction.

> **Slide 27. From formula to plain words**
> - On screen: the formula on the left, the explanation on the right.
> - Visual: before and after, with $42,500 × 6% × 1.5 = $3,825.
> - Notes: Ask who has inherited a spreadsheet they were afraid to touch.

---

## Lesson 9: Claude Code (4 min)

**Way 7 of 8: Claude Code**

**Key idea:** Claude Code doesn't only answer. It builds something that does the job again.

**Builds on:** you have asked for the same clean-up several times. Now turn it into a tool.

**In plain words.** *Code* is a set of written instructions for a computer. A small set is called a *script*. With Claude Code, you describe the result you want. It writes the script, runs it, checks the result and fixes problems. It asks before important steps.

**Why a script?** Claude's wording can change each time you ask. A script follows the same steps every time, which is what you want for a monthly job.

### Demo: turn the clean-up into a tool

Files: [presenter/lesson-09-claude-code](presenter/lesson-09-claude-code)

```
messy-march.csv is an example of the file I get every month.
Write a small script that cleans it: one date style, correct region
names, plain numbers, no empty rows, no exact duplicates.
Dates like 03/04/2026 mean day/month. Never guess missing values.
Leave them blank and tell me. Run it and show me what changed.
```

**Expected result:** 9 rows kept and total revenue of **$12,300**. One empty row and one duplicate are removed, "Wset" becomes "West", and one missing unit count is reported, not guessed.

**Try it yourself:** [Exercise 9: build a reusable tool](participant/lesson-09-claude-code/exercise.md)

**You don't need to be a programmer** to try this, but do ask someone technical to review a script before a team relies on it.

**Common mistake:** describing the steps but not the rules. "Never guess missing values" matters more than any technical detail.

**Takeaway:** ask Claude for an answer once. Ask Claude Code for a tool you'll use again.

> **Slide 28. From an answer to a tool**
> - On screen: Describe. Build. Run. Check. Reuse.
> - Visual: messy table, script, clean table.
> - Notes: Don't explain the code. Show the messy file, the request and the result. A finished script is in the folder in case the live demo fails.

---

## Lesson 10: The API and API keys (3 min)

**Way 8 of 8: API**

**Key idea:** the API lets other software use Claude without a person typing.

**Builds on:** Claude Code made a tool for you. The API puts Claude inside tools for everyone.

**In plain words.** An *API* is a way for one program to ask another for something. Picture a restaurant: you order through a waiter, and you never enter the kitchen. Your software places the order, and Claude sends back the reply.

An *API key* is a long secret code that proves who is asking and who pays.

**Treat a key like a bank card**
- Never put it in an email, a chat, a screenshot or a public file.
- Give each person or project its own key.
- If it leaks, disable it straight away.

**How someone gets one:** create an account in the Claude Console at platform.claude.com, set up payment, then choose **Create key**. It is shown only once. API use is paid for by how much you use.

### Demo: sort customer comments

Files: [presenter/lesson-10-api](presenter/lesson-10-api)

| Comment | Expected category |
|---|---|
| "Two weeks late and no update." | Delivery |
| "The shelf is scratched on one side." | Product quality |
| "Why did the price go up again?" | Price |
| "Lovely lamp, but it came a week late." | Delivery |

Ten comments are easy by hand. Ten thousand are not. That is when the API makes sense.

**Try it yourself:** [Exercise 10: think like the API](participant/lesson-10-api/exercise.md). The first part needs no programming and works on the Free plan.

**Common mistake:** choosing the API because it sounds more powerful. If a person is reading each answer, the web is usually simpler.

**Takeaway:** people use the apps. Software uses the API.

> **Slide 29. The API is Claude for software**
> - On screen: Your software asks. Claude replies. The key proves who's asking.
> - Visual: restaurant analogy: table, waiter, kitchen.
> - Notes: Show the saved example output. Never show a real key on screen.

---

# Close: which one when? (4 min)

| If you want to... | Start with |
|---|---|
| Ask, draft, summarize or analyze a file | Web |
| Work through a folder on your computer | Desktop app |
| Talk, take a photo or check in on the move | Mobile app |
| Get help on a website | Claude in Chrome |
| Get help in a document or spreadsheet | Microsoft 365 or Google Workspace |
| Help a whole team in one conversation | Claude Tag in Slack |
| Build something or automate a repeated job | Claude Code |
| Put Claude inside your own product | API |

**Back to the board meeting.** You can now explain how it was done: files (Lesson 5), a clear request (Lesson 4) and an artifact (Lesson 6). You also know what to do before sending it: ask what's missing, then ask a person who would know.

**Five things to remember**

1. Brief Claude like a new colleague.
2. Goal, context, format.
3. Check in proportion to what's at stake.
4. If you explain it twice, save it.
5. Start with the simplest place that can do the job.

**This week**
- **Today:** ask Claude to improve one real email. Remove private details first.
- **Tomorrow:** give it one file and ask three questions.
- **By Friday:** create one project for work you repeat.
- **Next:** do the exercise for the way that fits your job best. [All ten are listed here](#every-way-has-a-demo-and-an-exercise).

> **Slide 30. Which one when?**
> - On screen: the table above, shortened.
> - Visual: decision guide.
> - Notes: Ask three people to name a task, and have the room choose the place.

> **Slide 31. Eight ways, an exercise for each**
> - On screen: the eight ways with exercise numbers and which ones work on the Free plan.
> - Visual: 2 × 4 grid with three marked "done today".
> - Notes: Everyone has done 1 to 3. Ask each person to pick one more. All of them have a version that works without a paid plan.

> **Slide 32. Start small this week**
> - On screen: Today, tomorrow, by Friday. Download link.
> - Visual: three steps.
> - Notes: Return to the board brief for one sentence: "Claude did the work. A person knew about the warehouse." Then take questions.

---

# Reference

## Glossary

| Term | Plain meaning |
|---|---|
| AI | Software that does things we link with human thinking |
| API | A way for one program to ask another for something |
| API key | A secret code that proves who is asking and who pays |
| Artifact | A finished page, chart or document Claude creates beside the chat |
| Chat | One conversation with Claude |
| Claude Code | Claude for building and automating with files and code |
| Connector | A link that lets Claude reach another app with your permission |
| Cowork | A name you may see for handing Claude longer tasks |
| CSV | A simple table file that opens in any spreadsheet program |
| MCP | A shared standard that connects AI to other tools |
| Project | A workspace that keeps instructions and files together |
| Prompt | Your request to Claude |
| Prompt injection | Text planted in a page or file to mislead an AI |
| Script | A short set of instructions for a computer |
| Skill | A saved method Claude follows each time |
| Terminal | A text window where you type commands |

## Answers

Every exercise answer is in [presenter/answer-key.md](presenter/answer-key.md). Try the exercises first.

## Official sources

**Start here:** [Plans and prices](https://claude.com/pricing) · [Product overview](https://claude.com/product/overview) · [Help Center](https://support.claude.com/en/) · [Claude Academy, Anthropic's own free courses](https://academy.claude.com/)

| Topic | Source |
|---|---|
| Sign-up | [Sign in](https://support.claude.com/en/articles/13189465-log-in-to-your-claude-account) · [Phone verification](https://support.claude.com/en/articles/8287232-verify-your-phone-number) |
| Files | [Upload files](https://support.claude.com/en/articles/8241126-upload-files-to-claude) · [Create files and charts](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude) |
| Accuracy and privacy | [Incorrect answers](https://support.claude.com/en/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on) · [Privacy setting](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings) |
| Lesson 6 | [Projects](https://support.claude.com/en/articles/9517075-what-are-projects) · [Artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them) · [Connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities) · [Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Desktop and mobile | [Download](https://claude.com/download) · [Longer tasks](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile) · [Voice](https://support.claude.com/en/articles/11101966-use-voice-mode) · [Memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context) · [Research](https://support.claude.com/en/articles/11088861-use-research-on-claude) |
| Inside other tools | [Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) · [Excel](https://claude.com/docs/office-agents/excel) · [Google Workspace](https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides) · [Claude Tag in Slack](https://claude.com/docs/claude-tag/overview) |
| Claude Code | [Overview](https://code.claude.com/docs/en/overview) |
| API | [Get a key](https://platform.claude.com/docs/en/get-api-key) · [Keep keys safe](https://support.claude.com/en/articles/9767949-api-key-best-practices-keep-your-keys-safe-and-secure) · [Separate billing](https://support.claude.com/en/articles/9876003-why-is-claude-api-usage-billed-separately-from-my-paid-claude-plan) |
