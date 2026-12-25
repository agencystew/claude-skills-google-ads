---
name: seo-loop
description: SEO from your own Search Console data and what people type into Google. Finds the next page to write, writes the brief, logs every change with a prediction and grades it 4 weeks later against the rest of the site. No paid SEO tool. Use for "what should I write next", "SEO plan", "why did traffic drop", "did my change work", "grade my SEO changes", "write a page that ranks", or before any title or page change.
---

# The SEO loop

Most SEO advice is never checked. This skill checks it. Every change gets a written prediction, and 4 weeks later you compare the page with the rest of its section in Search Console. Over time your own results replace the advice.

Keep 2 files in the project root. Create them the first time:
- `seo-ledger.csv`: one row per change. Columns: `id,date_shipped,pages,change,prediction,check_date,outcome,note`.
- `seo-learnings.md`: rules that 2 or more graded rows support, each with the row ids.

Read both before you plan, write or change any page.

## Get the data

Use the best source you have, in this order:
1. A Search Console MCP or API that is already connected.
2. CSV exports: Search Console > Performance > Export > CSV. The "Queries" and "Pages" tabs, last 3 months.

Ask for the exports once if you have neither. Never guess traffic. Never use a keyword tool's monthly volume as a reason to skip a phrase. Those tools show new searches as 0 or 10.

## Job 1: what to write next

1. Take the user's topic or product. Write 5 to 15 phrases a buyer would type, such as "[tool] + [job]" or "[service] + [city]".
2. Run `python3 seo.py suggest "<phrase>" "<phrase>" ...`. Keep the phrases Google or YouTube autocomplete has. If Google suggests a phrase, enough people typed it.
3. From the Queries export, add queries at position 5 to 20 with 50+ impressions that no page has in its title.
4. For the top 5 phrases, search the exact phrase and read the top 5 results. Write one line each: who ranks and what they lack. A phrase is open when the top 5 have no first-hand proof.
5. Remove a phrase when an existing page already ranks top 10 for it. Improve that page instead. 2 pages on one phrase split the clicks.

Output a table: phrase, autocomplete (Google, YouTube), who ranks, what they lack, new page or existing page.

## Job 2: the page brief

1. The title, the H1 and the URL start with the exact phrase. The title is 60 characters or fewer. It has one concrete hook: a real number or a result.
2. List 5 to 10 questions from autocomplete ("how to ...", "... vs ...", "can ...") as H2s or an FAQ.
3. List the proof the page will show: your own numbers, tests, screenshots and dates. The top results rarely have proof. That is how a small site wins.
4. Every outside fact gets a source link and a "checked on" date.
5. Link to the new page from 3 or more related pages on the site. A page with no links in does not get indexed.

## Job 3: log the change

Before a change ships, add a row to `seo-ledger.csv`:
- `pages`: the URL paths, separated by a space.
- `prediction`: clicks, never impressions. Example: "10+ clicks in the 28 days to the check date". Base it on what pages at that position earn on this site today.
- `check_date`: 28 days after the ship date.
- `outcome`: `pending`.

## Job 4: grade the changes

For each row past its check date:
1. Get 2 Pages exports of the same length: the 28 days before the ship date and the 28 days to the check date.
2. Run `python3 seo.py grade before.csv after.csv <pages>`.
3. Compare the clicks with the prediction and with the control (the rest of the same section). If the whole blog fell 30% and the page fell 10%, the page did better than its section.
4. Set `outcome` to hit, miss or inconclusive. Put the numbers in `note`.
5. If 2 or more graded rows show the same pattern, add a rule to `seo-learnings.md` with the row ids.

## Job 5: why did traffic drop

1. Compare the page with its section in the same 2 windows. A drop across the whole section is not a page fault.
2. If one page went to about 0 impressions and the rest held, look the page up in URL Inspection in Search Console. Write down if it is indexed and the last crawl date. If it is indexed with an old crawl date, don't change the title. Make a real improvement to the page, update its date, link to it from related pages, and check again after the next crawl.
3. Check Google's status page for a core update in those dates: https://status.search.google.com/summary
4. Read the live page and the query rows before you blame a change. The cause is often not in the code.
5. Wait 7 days of data before you revert anything.

## Rules

- Count clicks. Impressions at a good position with 0 clicks are often bots or AI tools.
- One phrase, one page.
- Never invent a number, a result or a source. Every number in a page or a grade comes from data you pulled.
- Say the date of every pull.

## seo.py

`seo.py` is in the same folder as this file. Run it with its full path. `suggest` checks autocomplete. `grade` reads 2 Pages exports and prints the pages next to their section.
