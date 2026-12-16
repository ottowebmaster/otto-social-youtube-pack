"""Join Otto's Instagram results into the input outliers.py wants, then find what the winners share.

Two steps, standard library only, no network:

    py kickoff.py items  --media media.json --insights ins1.json [ins2.json ...] --out items.json
    py outliers.py --mode instagram --in items.json --today 2026-12-15 --window-days 90 --out scores.json
    py kickoff.py traits --scores scores.json --media media.json [--tags tags.json] [--utc-offset -6] --out traits.json

items
    --media     the meta_ig_list_media result(s): {"media": [...]} or a plain list. Several files are merged.
    --insights  meta_ig_media_insights results: {"rows": [{mediaId, name, values: [{value}]}]}.
    Writes outliers.py items ({id, date, value, group}) with value = views, and next to them
    posts.json: one row per post with every metric that came back (watch time in seconds).
    A post with no views row is left out and listed, never set to 0.

traits
    Reads the outliers.py result and the media list, works out each post's traits
    (format, caption length, question in caption, time of day, weekday, plus "topic" and
    "opening" from --tags if given: {"<id>": {"topic": "...", "opening": "..."}}), and gives,
    per trait value: posts, median views, median score (x the usual), outliers, dates, and a call:
        wins      median score 1.5 or more (on a quiet account, also median views of 100 or more)
        stop      median score 0.7 or less
        neutral   in between
        too few   under 5 posts with this value, or under 5 without it
        one stretch  all its posts within 7 days while the posts read span over 14 days:
                     time may explain it, so it is not called
    No calls at all when every group is "too few to tell" or has a usual of zero.

Files may also be a client's saved tool result ([{"type": "text", "text": "<json>"}]).
"""
# License: MIT

import argparse, json, statistics, sys
from datetime import datetime, timedelta

FORMAT = {"VIDEO": "reel", "IMAGE": "image", "CAROUSEL_ALBUM": "carousel"}
WINS, STOP, MIN_SIDE, QUIET_USUAL, QUIET_FLOOR = 1.5, 0.7, 5, 50, 100
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def load(path):
    """Read a JSON file, unwrapping a saved tool result if needed."""
    with open(path, encoding="utf8") as f:
        data = json.load(f)
    if isinstance(data, list) and data and isinstance(data[0], dict) and data[0].get("type") == "text":
        data = json.loads("".join(b.get("text", "") for b in data if isinstance(b, dict)))
    if isinstance(data, dict) and isinstance(data.get("result"), (dict, list)):
        data = data["result"]
    return data


def media_rows(paths):
    seen, out = set(), []
    for p in paths:
        d = load(p)
        rows = d.get("media", []) if isinstance(d, dict) else d
        for m in rows or []:
            if isinstance(m, dict) and m.get("id") and m["id"] not in seen:
                seen.add(m["id"])
                out.append({k: m.get(k) for k in ("id", "mediaType", "timestamp", "caption", "permalink", "commentsCount")})
    return out


def parse_ts(raw):
    s = (raw or "").strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    if len(s) > 10 and s[-5] in "+-" and s[-4:].isdigit():
        s = s[:-2] + ":" + s[-2:]
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def cmd_items(a):
    media = media_rows(a.media)
    metrics = {}
    for p in a.insights:
        d = load(p)
        for r in (d.get("rows", []) if isinstance(d, dict) else d) or []:
            vals = r.get("values") or []
            v = vals[0].get("value") if vals and isinstance(vals[0], dict) else r.get("totalValue")
            if r.get("mediaId") and r.get("name") and isinstance(v, (int, float)) and not isinstance(v, bool):
                metrics.setdefault(r["mediaId"], {})[r["name"]] = v
    items, posts, missing = [], [], []
    for m in media:
        got = metrics.get(m["id"], {})
        if "views" not in got:
            missing.append(m["id"])
            continue
        items.append({"id": m["id"], "date": m["timestamp"], "value": got["views"],
                      "group": (m.get("mediaType") or "").lower() or None})
        row = {"id": m["id"], "date": (m.get("timestamp") or "")[:10], "format": FORMAT.get(m.get("mediaType"), m.get("mediaType")),
               "first_words": " ".join((m.get("caption") or "").split()[:8]), "permalink": m.get("permalink")}
        row.update({k: got[k] for k in ("views", "reach", "likes", "comments", "shares", "saved") if k in got})
        if "ig_reels_avg_watch_time" in got:
            row["avg_watch_s"] = round(got["ig_reels_avg_watch_time"] / 1000, 1)
        if "reels_skip_rate" in got:
            row["skip_rate"] = got["reels_skip_rate"]
        posts.append(row)
    with open(a.out, "w", encoding="utf8", newline="\n") as f:
        json.dump(items, f, indent=1, ensure_ascii=False)
    side = a.out.rsplit(".", 1)[0] + "-posts.json" if a.posts is None else a.posts
    with open(side, "w", encoding="utf8", newline="\n") as f:
        json.dump(posts, f, indent=1, ensure_ascii=False)
    print(json.dumps({"posts_listed": len(media), "with_views": len(items), "no_views": missing,
                      "items": a.out, "posts": side}, ensure_ascii=False))
    return 0


def caption_len(c):
    n = len((c or "").strip())
    return "none" if n == 0 else "short (under 100 characters)" if n < 100 else \
        "medium (100 to 399 characters)" if n < 400 else "long (400+ characters)"


def time_band(h):
    return "morning (5 to 11)" if 5 <= h < 12 else "afternoon (12 to 16)" if h < 17 else \
        "evening (17 to 21)" if h < 22 else "night (22 to 4)" if h >= 22 or h < 5 else "?"


def cmd_traits(a):
    res = load(a.scores)
    media = {m["id"]: m for m in media_rows(a.media)}
    tags = load(a.tags) if a.tags else {}
    groups = {g["group"]: g for g in res.get("groups", [])}
    usable = {n for n, g in groups.items() if g.get("note") not in ("too few to tell", "usual is zero")}
    quiet = {n for n, g in groups.items() if g.get("note") == "too quiet to judge single posts"}
    scored = [e for e in res.get("items", []) if e.get("score") is not None and e.get("group") in usable]
    out = {"posts_scored": len(scored), "traits": [], "notes": []}
    if not scored:
        out["notes"].append("too few to tell: no group has 5 or more posts behind its usual")
        return finish(out, a)
    off = timedelta(hours=a.utc_offset)
    per = {}
    for e in scored:
        m = media.get(e["id"], {})
        cap = m.get("caption") or ""
        t = parse_ts(m.get("timestamp"))
        local = (t + off) if t else None
        tr = {"format": FORMAT.get(m.get("mediaType"), "unknown"), "caption length": caption_len(cap),
              "question in caption": "yes" if "?" in cap else "no"}
        if local:
            tr["time of day"] = time_band(local.hour)
            tr["weekday"] = DAYS[local.weekday()]
        for k in ("topic", "opening"):
            v = (tags.get(e["id"]) or {}).get(k)
            if v:
                tr[k] = str(v).strip().lower()
        per[e["id"]] = tr
    dates = sorted(e["date"] for e in scored)
    span_all = (datetime.fromisoformat(dates[-1]) - datetime.fromisoformat(dates[0])).days
    by = {}
    for e in scored:
        for k, v in per[e["id"]].items():
            by.setdefault((k, v), []).append(e)
    total = len(scored)
    for (k, v), es in sorted(by.items()):
        n = len(es)
        d = sorted(x["date"] for x in es)
        row = {"trait": k, "value": v, "n": n, "without": total - n,
               "median_views": round(statistics.median(x["value"] for x in es)),
               "median_score": round(statistics.median(x["score"] for x in es), 1),
               "outliers": sum(x.get("label") in ("outlier", "standout") for x in es),
               "from": d[0], "to": d[-1]}
        span = (datetime.fromisoformat(d[-1]) - datetime.fromisoformat(d[0])).days
        is_quiet = any(x["group"] in quiet for x in es)
        if n < MIN_SIDE or total - n < MIN_SIDE:
            row["call"] = "too few"
        elif span < 7 and span_all > 14:
            row["call"] = "one stretch"
        elif row["median_score"] >= WINS and not (is_quiet and row["median_views"] < QUIET_FLOOR):
            row["call"] = "wins"
        elif row["median_score"] <= STOP:
            row["call"] = "stop"
        else:
            row["call"] = "neutral"
        out["traits"].append(row)
    if quiet:
        out["notes"].append("quiet account: a trait needs a median of 100+ views to be called a win")
    out["traits"].sort(key=lambda r: (["wins", "stop", "neutral", "one stretch", "too few"].index(r["call"]), -r["median_score"]))
    return finish(out, a)


def finish(out, a):
    body = json.dumps(out, indent=1, ensure_ascii=False)
    if a.out:
        with open(a.out, "w", encoding="utf8", newline="\n") as f:
            f.write(body + "\n")
    sys.stdout.buffer.write((body + "\n").encode("utf8"))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("items")
    i.add_argument("--media", nargs="+", required=True)
    i.add_argument("--insights", nargs="+", required=True)
    i.add_argument("--out", required=True)
    i.add_argument("--posts", help="where to write the per-post table (default: <out>-posts.json)")
    t = sub.add_parser("traits")
    t.add_argument("--scores", required=True)
    t.add_argument("--media", nargs="+", required=True)
    t.add_argument("--tags")
    t.add_argument("--utc-offset", type=float, default=0.0, help="hours to add to UTC for local time (default 0)")
    t.add_argument("--out")
    a = p.parse_args(argv)
    return cmd_items(a) if a.cmd == "items" else cmd_traits(a)


if __name__ == "__main__":
    sys.exit(main())
