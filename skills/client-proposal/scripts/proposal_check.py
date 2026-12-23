#!/usr/bin/env python3
"""Checks a proposal against the call it was written from.
Usage: python3 proposal_check.py call.md proposal.md [keepout.txt] [ours.md]
Use - in place of proposal.md to pipe the draft in."""
import re, sys

PROMISES = """guarantee|guaranteed|double your|triple your|you can expect|we expect|proven|results-driven|
increase your roi|maximize|maximise|significantly|dramatically|skyrocket|industry-leading""".replace("\n", "").split("|")
FILLER = """we are excited|we're excited|thrilled|tailored|bespoke|comprehensive|holistic|seamless|seamlessly|
leverage|synergy|partner with you|trusted partner|solutions|cutting-edge|best-in-class|world-class|robust|
streamline|unlock|elevate|empower|thank you for the opportunity|look forward to""".replace("\n", "").split("|")
TERMS = "valid until|valid for|expires|deposit|notice|weeks|refund|cancellation|net 30|late fee".split("|")
NO_QUOTE = r"price|pricing|cost|fee|investment|start|next|question|not included|terms|included"
WORDS = dict(two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10, eleven=11, twelve=12)

def clean(t):
    for a, b in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"')):
        t = t.replace(a, b)
    return t

def flat(t):
    return " ".join(re.sub(r"[^a-z0-9$%' ]+", " ", t.lower()).split())

def digits(t):
    return {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*\.?\d*", t)}

def known(t):
    return digits(t) | {str(v) for w, v in WORDS.items() if re.search(rf"\b{w}\b", t, re.I)}

def main():
    call = clean(open(sys.argv[1], encoding="utf-8").read())
    text = clean(sys.stdin.read() if sys.argv[2] == "-" else open(sys.argv[2], encoding="utf-8").read())
    rest = {p: clean(open(p, encoding="utf-8").read()) for p in sys.argv[3:]}
    ours = "\n".join(t for p, t in rest.items() if p.endswith(".md"))
    keep_out = [w.strip("-* ") for p, t in rest.items() if p.endswith(".txt") for w in t.split("\n") if w.strip("-* ")]
    said, numbers, bad, quotes = flat(call), known(call + "\n" + ours), [], 0
    section, has_quote, start = None, False, 0

    def close():
        if section and not has_quote and not re.search(NO_QUOTE, section, re.I):
            bad.append((start, "this section has no line from the call", section))

    for i, line in enumerate(text.split("\n"), 1):
        body = re.sub(r"^\s*\d+[.)]\s+", "", line.strip()).strip("#*->| ").strip()
        if not body:
            continue
        head = re.match(r"\s*(#{1,6})\s+(.+)", line)
        if head:
            name = re.sub(r"^\d+[.)]\s*", "", head.group(2)).strip("* ")
            if len(head.group(1)) == 2:
                close()
                section, has_quote, start = name, False, i
            if len(head.group(1)) > 1 and len(name.split()) > 5:
                bad.append((i, f"heading has {len(name.split())} words, use the plain topic name", name))
        for q in re.findall(r'"([^"]+)"', body):
            if len(q.split()) < 4:
                continue
            quotes += 1
            if section and re.search(r"price|pricing|investment", section, re.I):
                bad.append((i, "leave the client's words out of the price section", q))
            if all(flat(part) in said for part in re.split(r"\.\.\.|\u2026", q)):
                has_quote = True
            else:
                bad.append((i, "this quote is not word for word", q))
        for n in sorted(digits(body) - numbers):
            bad.append((i, f"nobody said {n}", body))
        for w in keep_out:
            if flat(w) and re.search(rf"(?<![a-z0-9]){re.escape(flat(w))}", flat(body)):
                bad.append((i, f'"{w}" is on the keep-out list', body))
        plain = re.sub(r'"[^"]*"', "", body)
        for w in PROMISES:
            if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", plain, re.I):
                bad.append((i, f'"{w}" is a promise', body))
        for w in TERMS:
            if re.search(rf"\b{w}\b", plain, re.I) and not re.search(rf"\b{w}\b", call + ours, re.I):
                bad.append((i, f'"{w}" is a term nobody agreed', body))
        for w in FILLER:
            if re.search(rf"(?<![\w-]){re.escape(w)}(?![\w-])", plain, re.I):
                bad.append((i, f'"{w}" is filler', body))
    close()
    for i, why, what in bad:
        print(f"FIX line {i}: {why}\n    {what[:110]}")
    print(f"\n{len(bad)} to fix. {quotes} quotes checked. {len(text.split())} words, about {len(text.split()) / 238:.1f} minutes to read.")
    used = known(re.sub(r"(?m)^\s*\d+[.)]\s", "", text))
    left = [x.strip() for x in re.split(r"(?<=[.?!])\s+|\n+", call) if digits(x) - used]
    if left:
        print("\nNumbers from the call that aren't in the proposal. Is each one left out on purpose?")
        print("\n".join("  - " + x[:110] for x in left))
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
