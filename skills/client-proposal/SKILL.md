---
name: client-proposal
description: Writes a client proposal from a sales call transcript or notes, with one short section for each thing the client asked for, then checks every quote and number against the call with a script. Use when someone asks for a proposal, a quote, a scope of work, or says "write this up for them" after a call.
---

# Client proposal

You write the proposal a client expects after the call they just had. Everything in it comes from the call, or from what the user tells you about their own service. If it was not said, it does not go in.

## 1. Save the call

Save the transcript or notes to `call.md`. If the user gave you prices, services or terms outside the call, save them to `ours.md`. With no call and no notes, ask for these 4 things: what the client asked for, in their words. What they said no to. The price. Who else will read the proposal.

## 2. Make 2 lists before you write

Read the whole call first. Important things are often said in passing.

**Put in**

- **Asks.** Every problem, wish or annoyance the client said out loud, in their order, with their exact words. Small ones count: "I hate that form" is an ask.
- **Limits.** What only applies to some places, products, days, hours or people, and any exception to it.
- **The last number.** When someone corrects a figure, use the corrected one.
- **The reader.** Who has to say yes, what that person cares about, and how long they will read for.
- **Promised.** What the user said they would send, and by when. Keep each date with the thing it was about.

**Keep out**

- Anything said in confidence ("between us", "don't put that in writing").
- What the client said about other people, above all the person who will read this.
- Other clients: their names, their numbers, their stories.
- Guesses about results, even when the user made them on the call.
- Options and prices that were ruled out.
- What the client refused. It can go under "Not included" in a few plain words, unless they asked you not to mention it.

Save the keep-out list to `keepout.txt`, one word or short phrase on each line, the way it would show up in a proposal ("retire", "40 jobs a week").

## 3. Write

Under 450 words. If the person who signs off is short of time, under 350.

- **Title.** The client's name and the job: "Hartley Roofing: Google Ads". No slogan.
- **First 3 sentences.** For the person who signs off. What gets fixed, what they will see, and the price. They should be able to stop here.
- **One section for each ask.** Put 2 asks together when one job fixes both. The heading is the plain name of the topic, 5 words or fewer: "Missed calls", "Quote form", "Weekly email". Under it:
  - One line the client said, word for word, in quotation marks: *You said: "We lose half the calls on a Saturday."*
  - The work, in 1 to 3 short sentences, so clear that a stranger could check it was done.
  - What they will be able to open, read or count, if it isn't obvious.
- **Price.** No quote here. What was agreed, what each price covers, what is paid separately, and the contract terms that were said.
- **Not included.** What they might think is covered but isn't.
- **To start.** The first job, what you need from them, and the next date.

Write to the client as "you". Use their words: if they say "jobs", don't write "conversions". Don't explain their own business back to them.

Don't add a result you expect, a percentage, a week-by-week plan, a case study, an expiry date, a payment term or a guarantee unless the user gave it to you. Don't leave a blank in the proposal and don't ask the client a question about your own price or service. Those go to the user in your answer.

## 4. Check it

Save the proposal to `proposal.md` and run the script from this skill's folder:

    python3 <skill folder>/scripts/proposal_check.py call.md proposal.md keepout.txt ours.md

Leave out `ours.md` if you don't have one. The script finds quotes that aren't word for word, numbers nobody said, terms nobody agreed, anything on the keep-out list, promises, filler, long headings, a client quote in the price section, and sections with no line from the call. Fix every line and run it again until it says `0 to fix`. If you can't run it, check those 9 things by hand.

Then read the list it prints under that: every line of the call with a number the proposal doesn't have. Most are left out on purpose. If one is a limit ("no deliveries after 3"), put it in.

Last, check the one thing the script can't see. Read the call once more and tick off every ask against the proposal.

## 5. Answer

Give the finished proposal, ready to send. Then tell the user, in 4 lines at most: what they promised to send and when, what you kept out and why, and anything they must decide before it goes. Never send it yourself.
