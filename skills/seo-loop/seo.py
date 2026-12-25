"""The SEO loop helper. Free, no API key, Python 3 standard library only.

  python3 seo.py suggest "claude seo skill" "claude seo audit"
      Is each phrase in Google and YouTube autocomplete? Prints what Google suggests.
  python3 seo.py grade before.csv after.csv /blog/my-post /pricing
      Clicks, impressions and position for those pages in 2 Search Console exports,
      next to the rest of the same section (the control).

Export each CSV from Search Console > Performance > Pages > Export > CSV, one per
date range. Use 2 ranges of the same length: before the change and after it."""
import csv, io, json, re, sys, time, urllib.parse, urllib.request, zipfile

BASE = "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us"


def suggest(q, yt=False):
    url = BASE + ("&ds=yt" if yt else "") + "&q=" + urllib.parse.quote(q)
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            return [s.lower() for s in json.loads(r.read().decode("utf-8", "ignore"))[1]]
    except Exception:
        return []


def cmd_suggest(phrases):
    print("phrase | google | youtube | google suggests")
    for p in phrases:
        p = p.lower().strip()
        g = suggest(p[:-1]) + suggest(p)  # type it, then type all but the last letter
        y = suggest(p[:-1], yt=True) + suggest(p, yt=True)
        time.sleep(0.3)
        more = sorted({s for s in g if s != p and s.startswith(p)})[:5]
        print(f"{p} | {'yes' if p in g else 'no'} | {'yes' if p in y else 'no'} | {'; '.join(more) or '-'}")


def path(u):
    u = re.sub(r"^https?://[^/]+", "", u.strip()).split("#")[0].split("?")[0]
    return u.rstrip("/") or "/"


def load(f):
    """Read a Search Console Pages export: the CSV, or the zip it comes in."""
    if f.endswith(".zip"):
        z = zipfile.ZipFile(f)
        name = [n for n in z.namelist() if "page" in n.lower()][0]
        text = z.read(name).decode("utf-8-sig")
    else:
        text = open(f, encoding="utf-8-sig").read()
    rows = list(csv.reader(io.StringIO(text)))
    head = [h.lower() for h in rows[0]]
    ci = next(i for i, h in enumerate(head) if "click" in h)
    ii = next(i for i, h in enumerate(head) if "impression" in h)
    pi = next(i for i, h in enumerate(head) if "position" in h)
    num = lambda s: float(str(s).replace(",", "").replace("%", "") or 0)  # noqa: E731
    out = {}
    for r in rows[1:]:
        if r and r[0]:
            a = out.setdefault(path(r[0]), [0, 0, 0.0])
            a[0] += num(r[ci]); a[1] += num(r[ii]); a[2] += num(r[pi]) * num(r[ii])
    return out


def total(d, keep):
    c = i = w = 0
    for p, (cl, im, wp) in d.items():
        if keep(p):
            c += cl; i += im; w += wp
    return int(c), int(i), (round(w / i, 1) if i else None)


def pct(a, b):
    return "n/a" if not a else f"{round(100 * (b - a) / a):+d}%"


def cmd_grade(before, after, pages):
    b, a = load(before), load(after)
    pages = [path(p) for p in pages]
    mine = lambda p: p in pages  # noqa: E731
    sections = {"/" + p.strip("/").split("/")[0] for p in pages if p != "/"} or {"/"}
    ctrl = lambda p: not mine(p) and any(p.startswith(s + "/") or p == s for s in sections)  # noqa: E731
    if sections == {"/"}:
        ctrl = lambda p: not mine(p)  # noqa: E731
    print("what | clicks before | clicks after | change | impressions before -> after | position before -> after")
    for p in pages:
        x, y = total(b, lambda q: q == p), total(a, lambda q: q == p)
        print(f"{p} | {x[0]} | {y[0]} | {pct(x[0], y[0])} | {x[1]} -> {y[1]} | {x[2]} -> {y[2]}")
    x, y = total(b, ctrl), total(a, ctrl)
    print(f"control: rest of {', '.join(sorted(sections))} | {x[0]} | {y[0]} | {pct(x[0], y[0])} | {x[1]} -> {y[1]} | -")
    print("Judge clicks. A page that fell less than its control did better than the section.")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "suggest":
        cmd_suggest(sys.argv[2:])
    elif len(sys.argv) > 4 and sys.argv[1] == "grade":
        cmd_grade(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        print(__doc__)
