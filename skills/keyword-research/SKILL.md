---
name: keyword-research
description: Free keyword research from what people actually type. Pulls Google and YouTube autocomplete for a seed, expands it, checks who ranks, and returns a keyword list for a page or a Google Ads ad group. No API key, no paid tool. Use for "keyword research", "find keywords for", "what do people search for", "is there demand for", or before you write a page or build an ad group.
---

# Keyword research from autocomplete

Keyword tools round small and new searches down to 0 or 10. Autocomplete shows what people type now. If Google suggests a phrase, enough people typed it for Google to learn it.

## 1. Get the seed and the job

Ask once, only if the user didn't say:
- The seed: 1 to 3 words, such as "tankless water heater" or "claude landing page".
- The job: a new page, or a Google Ads ad group.
- The country. Default: US (gl=us).

## 2. Pull autocomplete

Make a new folder for the results and run the script in this skill from there:

```
python3 <this skill's folder>/scripts/kw.py "<seed>" us
```

It asks Google and YouTube autocomplete about 150 times (free, no key, about 1 minute): the seed, the seed + a to z, question forms, and one more pull for each suggestion that adds a new word. It saves every reply to `raw.json` and prints a short table.

**Read the printed table only. Never open raw.json in the chat.** It holds hundreds of rows and will fill your context. To look for a word, such as "leaking" or "near me", search raw.json with a one-line script and print only the matches.

## 3. Sort the phrases

The table gives each phrase a Google count, a YouTube count and a group:

| Group | Rule |
|---|---|
| strong | On Google and YouTube, or returned by 3+ calls |
| real | Returned by 1 or 2 calls |

Then remove junk yourself: another meaning, a brand the user doesn't sell, another language, or a job they don't do. Say what you removed in one line per theme. The script lists "drifted" phrases that lost a seed word. Most are junk. Keep one only if it fits the job.

## 4. Check who ranks (pages only)

For the 5 strongest phrases, search the exact phrase and read the top 5 results. Write one line each: who ranks and what they lack. A phrase is open when the top 5 are directories, vendors or lists with no proof from a real person.

Skip this step for Google Ads.

## 5. Check real data

If the user gives a Search Console export or a Google Ads search terms report, match each phrase to it. Clicks beat everything above. A phrase with impressions and no clicks at a good position may be bots, so don't count it.

## 6. The output

**For a page**, give:
1. The one phrase the page is for. The URL, the title and the H1 start with it, word for word.
2. 5 to 10 phrases the page must answer, as H2s or FAQ questions.
3. The who-ranks table from step 4.

**For Google Ads**, give one table per ad group:

| Keyword | Match type | Google | YouTube | Why |
|---|---|---|---|---|

Use phrase match for strong phrases and exact match for the rest. List negatives from the junk group.

## Rules

- Never quote a monthly search volume from memory or from a keyword tool as the reason to skip a phrase. Autocomplete and real clicks decide.
- Never invent a suggestion. Every phrase in the output came back from a call.
- Say how many calls you made and the date.
- If the calls come back empty, the network is blocked. Say so, and ask the user to run the script on their computer and paste the table. Never fill the gap from memory.
