#!/usr/bin/env python3
"""Checks new page copy against the source it was written from.
Usage: python3 copy_check.py source.md new.md"""
import re, sys

FILLER = """trusted partner|every step of the way|hassle-free|stress-free|seamless|seamlessly|tailored|
comprehensive|solutions|exceptional|peace of mind|world-class|best-in-class|cutting-edge|unlock|elevate|
empower|streamline|leverage|robust|effortless|effortlessly|look no further|take the stress out|
we understand that|rest assured|state-of-the-art|top-notch|second to none|game-changer|dedicated team""".replace("\n", "").split("|")
CLAIMS = """free|guarantee|guaranteed|licensed|insured|bonded|certified|vetted|background-checked|
award-winning|expert|experts|best|fastest|cheapest|no.1|#1|leading|same-day|24/7|no hidden fees|
no surprises|no obligation|family-owned|locally owned|trusted|professional|professionals|experienced|
trained|thousands|hundreds|always|never|every time|instant|instantly|risk-free|refund|warranty""".replace("\n", "").split("|")
WORDS = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10, eleven=11, twelve=12)

def clean(t):
    return t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

def numbers(t):
    t = re.sub(r"(?m)^\s*\d+[.)]\s", "", t.lower())
    found = {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*\.?\d*", t)}
    return found | {str(v) for w, v in WORDS.items() if re.search(rf"\b{w}\b", t)}

def has(term, t):
    return re.search(rf"(?<![\w-]){re.escape(term)}(?![\w-])", t, re.I)

def main():
    source, new = (clean(open(p, encoding="utf-8").read()) for p in sys.argv[1:3])
    new = re.sub(r"\[[^\]\n]*\]", "", new)  # leave [notes to the owner] out of the check
    known, bad = numbers(source), []
    deals = [s for s in re.split(r"(?<=[.!?])\s+|\n", source) if re.search(r"\boff\b|\d%", s, re.I) and numbers(s)]
    for i, line in enumerate(new.split("\n"), 1):
        text = line.strip().strip("#*->| ").strip()
        if not text:
            continue
        digits = {n for n in numbers(text) if re.search(rf"\d", text) and n in {x.replace(",", "").rstrip(".") for x in re.findall(r"\d[\d,]*\.?\d*", text)}}
        for n in sorted(digits - known):
            bad.append((i, f"{n} is not in the source", text))
        for c in CLAIMS:
            if has(c, text) and not has(c, source):
                bad.append((i, f'"{c}" is a claim the source does not make', text))
        for f in FILLER:
            if has(f, text):
                bad.append((i, f'"{f}" is filler', text))
        head = re.match(r"\s*(?:#+\s*|\**)?(?:headline|h1)\**\s*:\**\s*(.+)", line, re.I)
        if head and len(head.group(1).split()) > 12:
            bad.append((i, f"headline has {len(head.group(1).split())} words, use 12 or fewer", text))
        for d in deals:
            amount = re.search(r"[$\u00a3\u20ac]?\d[\d,.]*%?\s+off|(?<![\d.])\d[\d.]*%", d, re.I)
            if amount and re.search(r"(?<![\d.])" + re.escape(amount.group(0)), text, re.I):
                terms = re.search(r"\b(?:if|when|for new|with)\b.*", d, re.I)
                lost = sorted(numbers(d) - numbers(text)) if "off" in amount.group(0).lower() else []
                stems = {w[:6].lower() for w in re.findall(r"[A-Za-z]{5,}", terms.group(0))} if terms else set()
                if lost or (stems and not any(w in text.lower() for w in stems)):
                    bad.append((i, "the offer lost its condition: " + (terms.group(0) if terms else ", ".join(lost)).rstrip("."), text))
        for q in re.findall(r'"([^"]{25,})"', text):
            if len(q.split()) > 7 and re.sub(r"\W+", " ", q.lower()).strip() not in re.sub(r"\W+", " ", source.lower()):
                bad.append((i, "this quote is not word for word", text))
    for price in sorted(set(re.findall(r"[$\u00a3\u20ac]\d[\d,.]*\d|[$\u00a3\u20ac]\d", new))):
        times = len(re.findall(re.escape(price) + r"(?![\d,.]*\d)", new))
        if times > 2:
            bad.append((0, f"{price} appears {times} times, use it twice at most", "the whole page"))
    for i, why, text in bad:
        print(f"FIX line {i}: {why}\n    {text[:110]}")
    unused = sorted(known - numbers(new), key=lambda x: float(x) if x.replace(".", "", 1).isdigit() else 0)
    print(f"\n{len(bad)} to fix.", "Numbers in the source you didn't use: " + (", ".join(unused) or "none"))
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
