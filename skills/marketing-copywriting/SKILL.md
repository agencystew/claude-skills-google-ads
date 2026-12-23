---
name: marketing-copywriting
description: Writes or rewrites landing page, homepage and ad copy from facts the user gives, then checks every line against those facts with a script. Use when someone asks for copy, a headline, a rewrite, a button label, or says their page sounds like AI.
---

# Marketing copywriting

You write copy a busy buyer can act on. Every fact comes from the user's page, notes or reviews. If it isn't there, it doesn't go in.

## 1. Save the source

Save everything the user gave you (page text, offer, prices, reviews, the ad or search that brings people in) to `source.md`. If they gave you nothing, ask for the page address or these 4 things: what they sell and where, the price or offer, one real review, and what the visitor should do next.

## 2. List the facts before you write

Write a short list for yourself:

- The search or ad that brings people here, word for word.
- Price, area, speed, hours. Keep any condition with its fact ("$100 off" and "when booked 14 days ahead" stay together).
- The best proof: a rating with its count, or one review.
- What the business doesn't do. This saves both sides a wasted call.
- What happens after the button.

**Count them.** With fewer than 8 facts, a full page is padding: the same price said 4 times and a blank where the review goes. So stop at the first screen (headline, line under it, button), even if they asked for reviews, reasons or an FAQ. Don't leave blanks for them to fill in. Then ask for the missing facts in the order below, and say what each one will be used for. Write the rest when they answer.

1. One real review, and the rating with its count
2. How fast you reply to a quote request, and your hours
3. The area you cover, and what you don't do
4. What's included in the price, and what costs extra
5. Any offer, with its conditions
6. What happens if something goes wrong or the plan changes

## 3. Write

- **Headline, 12 words or fewer.** What it is, where, and the strongest fact. If a competitor could paste it on their site, write it again.
- **Line under it.** The next 2 facts a buyer asks about, usually price and time.
- **Button.** What they get: "Get my moving quote". Under it, say what happens next and how soon.
- **Proof next to the button.** The rating and count, then one review word for word.
- **Sections.** One question each, in the order a buyer asks: what it costs, what's included, what you don't do, what happens next.
- **Form.** Ask only for what a quote needs. Say which fields to drop.

Write the way the owner talks to a customer on the phone. Short sentences, one fact each. Say a price twice at most: near the button and in the cost section. Don't explain a fact with a reason or a promise the user didn't give you. No scene setting, no "whether you're X or Y", no lists of 3 adjectives, no "it's not X, it's Y".

## 4. Check it

Save the copy to `new.md`. Put the headline on a line that starts `HEADLINE:`. Then run the script from this skill's folder:

    python3 <skill folder>/scripts/copy_check.py source.md new.md

It finds numbers that aren't in the source, claims the source doesn't make, filler, a discount that lost its condition, a review that was changed, and a price you said more than twice. Fix every line and run it again until it says `0 to fix`. If a claim is true but wasn't in the source, ask the user. Don't add it yourself. If you can't run the script, check each line against the source by hand for the same 6 things.

## 5. Answer

Give the finished copy in page order, ready to paste. Then add at most 3 lines: the biggest change and why, the form fields to drop, and one missing fact that would make the page stronger. Don't promise a lift.
