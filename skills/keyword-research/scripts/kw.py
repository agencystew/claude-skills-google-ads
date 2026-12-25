"""Keyword research from Google and YouTube autocomplete. Free, no API key.
Usage: python3 kw.py "<seed>" [country]   e.g. python3 kw.py "tankless water heater" us
Saves raw.json next to where you run it and prints a short table. Read the table, not raw.json."""
import json, string, sys, time, urllib.parse, urllib.request
from collections import defaultdict

seed = sys.argv[1].strip().lower()
gl = sys.argv[2] if len(sys.argv) > 2 else "us"
BASE = "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=" + gl
MAX_CALLS = 150
calls, raw = 0, []
hits = defaultdict(lambda: {"google": 0, "youtube": 0})


def suggest(q, yt):
    global calls
    if calls >= MAX_CALLS:
        return []
    calls += 1
    url = BASE + ("&ds=yt" if yt else "") + "&q=" + urllib.parse.quote(q)
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            out = json.loads(r.read().decode("utf-8", "ignore"))[1]
    except Exception:
        out = []
    raw.append({"query": q, "source": "youtube" if yt else "google", "suggestions": out})
    for s in out:
        if s.lower() != q.lower():  # a query always returns itself; don't count that
            hits[s.lower()]["youtube" if yt else "google"] += 1
    time.sleep(0.3)
    return out


queries = [seed] + [f"{seed} {c}" for c in string.ascii_lowercase]
queries += [f"how to {seed}", f"best {seed}", f"{seed} cost", f"{seed} near me", f"{seed} vs"]
for q in queries:
    suggest(q, yt=False)
for q in [seed, f"{seed} vs", f"how to {seed}"] + [f"{seed} {c}" for c in "abcdefghilmprst"]:
    suggest(q, yt=True)
seen = set(seed.split())  # re-pull suggestions that add a new word
for s, h in sorted(hits.items(), key=lambda x: -(x[1]["google"] + x[1]["youtube"])):
    new = [w for w in s.split() if w not in seen]
    if new and calls < MAX_CALLS:
        seen.update(new)
        suggest(s, yt=False)

json.dump(raw, open("raw.json", "w"), indent=1)


def group(h):
    if (h["google"] and h["youtube"]) or h["google"] + h["youtube"] >= 3:
        return "strong"
    return "real"


def on_topic(s):
    words = s.split()
    return all(any(w.startswith(sw) for w in words) for sw in seed.split())


rows = sorted(hits.items(), key=lambda x: (-(x[1]["google"] + x[1]["youtube"]), x[0]))
on = [r for r in rows if on_topic(r[0])]
off = [r for r in rows if not on_topic(r[0])]
if not any(r["suggestions"] for r in raw):
    sys.exit("No suggestions came back. The network is blocked or Google refused the calls. Run this on your own computer.")
print(f"seed: {seed} | country: {gl} | calls: {calls} | phrases: {len(on)} on topic, {len(off)} drifted | date: {time.strftime('%Y-%m-%d')}")
print("phrase | google | youtube | group")
for s, h in on[:70]:
    print(f"{s} | {h['google']} | {h['youtube']} | {group(h)}")
if len(on) > 70:
    print(f"... {len(on) - 70} more on-topic phrases in raw.json")
print("drifted (missing a seed word, often junk): " + "; ".join(s for s, h in off[:12]))
