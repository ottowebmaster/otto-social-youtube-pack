"""Turn a week of Otto numbers into the Monday report's lines: one per platform, the best post
anywhere and the fastest-growing platform.

Run it:
    py week_lines.py --in numbers.json [--out lines.json]
Or import it:
    from week_lines import build
    result = build(numbers)

Input (JSON):
{
  "window_end": "2026-12-14",          # last full day of the report week (yesterday)
  "platforms": [
    {"platform": "instagram",
     "weeks": [w1, w2, w3, w4, this_week],      # five 7-day totals, oldest first, no shared day
     "window_start": "2026-12-08"},             # optional when "weeks" is given; shown as is
    {"platform": "facebook",
     "daily": [{"date": "2026-11-11", "views": 39}, ...],
     "date_is_next_day": true},                 # meta_page_insights labels a day with the next date
    {"platform": "youtube",
     "youtube_rows": [ <rows of youtube_channel_analytics, dimensions day + insightTrafficSourceType> ],
     "start_date": "2026-11-07"}                # first day asked for; a week starting earlier is flagged
  ]
}
Every platform may also carry:
    followers            total now (a number) or null
    followers_before     total from the last saved report, or null
    followers_change     a measured change for the week (YouTube: subscribersGained - subscribersLost)
    posts_this_week      count of posts published in the platform's window
    last_post_date       ISO date of the newest post
    scored               the output of outliers.py for this platform's posts
    posts                {id: {"title": "...", "url": "..."}} to name the best post

"daily" rows: one per day; a day with no row counts as 0 views, but days after the last row
are "not in yet", and the platform's week then ends on its last day with data (YouTube lags
1 to 3 days). "youtube_rows" are summed per day; ADVERTISING views are kept apart as paid,
and the week lines for that platform use organic views (total minus ADVERTISING).

The rules (the same for every platform):
    usual week   median of the four weeks before this one
    range        the biggest of those four is more than 5 times the smallest (or the smallest
                 is 0 and the biggest isn't): no usual week, no ratio; the line gives the range
                 and says when the weeks fell, or rose, one after another
    counts       the usual week or this week is under 50: counts, no ratio
    ratio        "1,240 views, 1.6x your usual week of 780"; under 0.5x the line says
                 "well under half your usual week"
    fastest      the highest ratio among platforms with a ratio or counts form and a usual week
                 of 50 or more. Views are counted differently on each platform, so platforms are
                 compared by ratio to their own usual, never by raw views.
    best post    among each platform's scored posts dated in its week: label first (standout,
                 outlier, usual, weak), then score; within a label, a post under 100 views on a
                 platform too quiet to judge single posts comes last. A post with no label (too
                 new, too few to tell, usual of zero) can't be best. Nothing qualifies: the same pick over the
                 last 28 days, marked "from the last 28 days".
Nothing is estimated: every number comes from the input.
"""
# License: MIT

import argparse, json, math, statistics, sys
from datetime import date, timedelta

SPREAD, SMALL = 5, 50
LABEL_RANK = {"standout": 0, "outlier": 1, "usual": 2, "weak": 3}
NAMES = {"instagram": "Instagram", "facebook": "Facebook", "youtube": "YouTube"}


def r1(x):
    """Round to one decimal, halves up (1.25 -> 1.3)."""
    return math.floor(x * 10 + 0.5) / 10


def n(x):
    """Whole number with separators, halves up (32.5 -> 33)."""
    return f"{math.floor(x + 0.5):,}"


def d(s):
    return date.fromisoformat(s[:10])


def mon(day):
    return f"{day:%b} {day.day}"


def weeks_from_daily(days, end):
    """Five 7-day totals ending on `end`, oldest first."""
    out = []
    for k in range(4, -1, -1):
        last = end - timedelta(days=7 * k)
        out.append(sum(days.get(last - timedelta(days=i), 0) for i in range(7)))
    return out


def daily_series(p, window_end):
    """Return ({date: organic views}, {date: paid views}, end date used, lag days)."""
    views, paid = {}, {}
    if "youtube_rows" in p:
        for row in p["youtube_rows"]:
            dim, met = row.get("dimensions", {}), row.get("metrics", {})
            if "day" not in dim or met.get("views") is None:
                continue
            day = d(dim["day"])
            v = met["views"]
            views[day] = views.get(day, 0) + v
            if dim.get("insightTrafficSourceType") == "ADVERTISING":
                paid[day] = paid.get(day, 0) + v
    else:
        shift = 1 if p.get("date_is_next_day") else 0
        for row in p.get("daily", []):
            if row.get("views") is None:
                continue
            day = d(row["date"]) - timedelta(days=shift)
            views[day] = views.get(day, 0) + row["views"]
    if not views:
        return {}, {}, None, None
    end = min(window_end, max(views))
    organic = {k: views[k] - paid.get(k, 0) for k in views}
    return organic, paid, end, (window_end - end).days


def week_line(weeks, label="views"):
    """Return (form, line, usual, ratio) for five weekly totals, oldest first."""
    before, this = weeks[:4], weeks[4]
    lo, hi = min(before), max(before)
    if hi > 0 and (lo == 0 or hi > SPREAD * lo):
        if all(b > a for a, b in zip(before, before[1:])):
            how = f"rose each week, from {n(before[0])} to {n(before[3])}"
        elif all(b < a for a, b in zip(before, before[1:])):
            how = f"fell each week, from {n(before[0])} to {n(before[3])}"
        else:
            how = f"ranged from {n(lo)} to {n(hi)}"
        return "range", f"{n(this)} {label} this week; the four weeks before {how}, too uneven for a usual week", None, None
    usual = statistics.median(before)
    if usual == 0:
        return "counts", f"{n(this)} {label} this week; the four weeks before had none", 0, None
    ratio = r1(this / usual)
    if usual < SMALL or this < SMALL:
        return "counts", f"{n(this)} {label} this week; a usual week is about {n(usual)}", usual, ratio
    if ratio < 0.5:
        return "ratio", f"{n(this)} {label}, well under half your usual week of {n(usual)}", usual, ratio
    return "ratio", f"{n(this)} {label}, {ratio:g}x your usual week of {n(usual)}", usual, ratio


def platform_block(p, window_end):
    name = p["platform"]
    out = {"platform": name, "name": NAMES.get(name, name)}
    paid_week = None
    if "weeks" in p:
        weeks = [float(w) for w in p["weeks"]]
        if len(weeks) != 5:
            raise ValueError(f"{name}: 'weeks' needs five totals, oldest first")
        end, lag = window_end, 0
    else:
        organic, paid, end, lag = daily_series(p, window_end)
        if end is None:
            out.update(form="no_data", line=f"No {out['name']} numbers came back for these weeks")
            return out
        weeks = weeks_from_daily(organic, end)
        if paid:
            paid_week = weeks_from_daily(paid, end)[4]
    start = end - timedelta(days=6)
    if p.get("start_date") and d(p["start_date"]) > end - timedelta(days=34):
        out["warning"] = (f"the oldest week starts {mon(end - timedelta(days=34))} but the pull starts "
                          f"{mon(d(p['start_date']))}: pull from 38 days ago so missing days aren't read as zero")
    form, line, usual, ratio = week_line(weeks, "organic views" if paid_week else "views")
    if paid_week:
        line += f" (plus {n(paid_week)} views from ads, left out)"
    if lag:
        line += f". Through {mon(end)}: {out['name']} numbers run {lag} day{'s' if lag > 1 else ''} behind"
    out.update(window={"start": start.isoformat(), "end": end.isoformat()}, lag_days=lag, weeks=weeks,
               this_week=weeks[4], usual_week=usual, ratio=ratio, form=form, line=line, paid_this_week=paid_week)
    f, fb, fc = p.get("followers"), p.get("followers_before"), p.get("followers_change")
    if f is not None:
        change = fc if fc is not None else (f - fb if fb is not None else None)
        out["followers"] = f
        out["followers_change"] = change
        out["followers_line"] = f"{n(f)}" + (f" ({'+' if change >= 0 else ''}{n(change)})" if change is not None else "")
    for k in ("posts_this_week", "last_post_date"):
        if p.get(k) is not None:
            out[k] = p[k]
    return out


def best_post(platforms, blocks, window_end):
    def candidates(days_back):
        found = []
        for p, b in zip(platforms, blocks):
            if not p.get("scored") or "window" not in b:
                continue
            w_end = d(b["window"]["end"])
            w_start = w_end - timedelta(days=days_back - 1)
            meta = p.get("posts", {})
            quiet = {g["group"] for g in p["scored"].get("groups", []) if g.get("note") == "too quiet to judge single posts"}
            for it in p["scored"].get("items", []):
                if it.get("label") not in LABEL_RANK or it.get("score") is None or not it.get("date"):
                    continue
                if w_start <= d(it["date"]) <= w_end:
                    small = it["group"] in quiet and it.get("organic_value", it["value"]) < 100
                    found.append((LABEL_RANK[it["label"]], small, -it["score"], b["name"], it, meta.get(str(it["id"]), {})))
        return sorted(found, key=lambda t: t[:3])
    picked, scope = candidates(7), "this week"
    if not picked:
        picked, scope = candidates(28), "from the last 28 days"
    if not picked:
        return {"line": "No post this week or in the last 28 days is old enough, or has enough posts around it, to judge"}
    _, _, _, pname, it, meta = picked[0]
    value = it.get("organic_value", it["value"])
    title = meta.get("title") or it.get("title") or str(it["id"])
    line = (f"{pname}: \"{title}\" ({mon(d(it['date']))}), {n(value)} views so far"
            f"{' without ad views' if 'organic_value' in it else ''}, {it['score']:g}x your usual {pname} post of {n(it['usual'])}"
            f" ({it['label']}; {scope})")
    return {"platform": pname, "id": it["id"], "title": title, "url": meta.get("url"), "date": it["date"],
            "views": value, "score": it["score"], "usual": it["usual"], "label": it["label"], "scope": scope, "line": line}


def fastest(blocks):
    ok = [b for b in blocks if b.get("form") in ("ratio", "counts") and b.get("ratio") is not None
          and (b.get("usual_week") or 0) >= SMALL]
    if not ok:
        return {"line": "No platform had a steady enough usual week to call one the fastest-growing"}
    top = max(ok, key=lambda b: b["ratio"])
    if len(ok) == 1:
        line = f"Only {top['name']} has a steady usual week to compare: {top['ratio']:g}x"
    elif top["ratio"] < 1:
        line = f"None grew this week; {top['name']} held up best at {top['ratio']:g}x its usual week"
    else:
        others = ", ".join(f"{b['name']} {b['ratio']:g}x" for b in ok if b is not top)
        line = f"{top['name']}, at {top['ratio']:g}x its usual week ({others})"
    return {"platform": top["name"], "ratio": top["ratio"], "line": line}


def build(numbers):
    window_end = d(numbers["window_end"])
    platforms = numbers.get("platforms", [])
    blocks = [platform_block(p, window_end) for p in platforms]
    return {"window_end": window_end.isoformat(), "platforms": blocks,
            "best_post": best_post(platforms, blocks, window_end), "fastest": fastest(blocks)}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Monday report lines from Otto numbers.")
    ap.add_argument("--in", dest="src", default="-")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    with (open(a.src, encoding="utf8") if a.src != "-" else open(sys.stdin.fileno(), encoding="utf8", closefd=False)) as f:
        numbers = json.load(f)
    try:
        result = build(numbers)
    except (ValueError, KeyError) as err:
        print(f"week_lines.py: {err}", file=sys.stderr)
        return 1
    body = json.dumps(result, indent=2, ensure_ascii=False)
    if a.out:
        with open(a.out, "w", encoding="utf8", newline="\n") as f:
            f.write(body + "\n")
        print(a.out)
    else:
        sys.stdout.buffer.write((body + "\n").encode("utf8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
