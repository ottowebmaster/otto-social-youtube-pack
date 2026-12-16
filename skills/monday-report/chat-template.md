# Monday report: chat template

Fill this when the user wants the report in chat. Leave out a row or line you have no number for; never write a zero you didn't get from a tool. Keep it to one screen.

```markdown
**<Verdict: one or two sentences, written last, every claim matching a number below.>**

**Week of <Mon D> to <Mon D>** (usual week: the median of the 4 weeks before; usual post: last 28 days)
| Platform | This week | Posts | Followers |
|---|---|---|---|
| <Platform> | <week line from week_lines.py> | <n, or "none (last post <Mon D>)"> | <total (+change)> |
<One line per platform in scope that couldn't be read: what is missing and its connect link.>
<Once, if Meta ads are connected: "Instagram and Facebook views may include ads; Otto can't split them out.">

**Best post anywhere:** <best post line>
**Fastest-growing:** <fastest line>

**This week's decision:** <one thing, its platform, the number behind it>
**Two more:** 1. <...> 2. <...>

Next: say *<phrase>* <what it does>.
Saved: <file(s) written, or "Paste this report next Monday to see follower changes.">
<First run only: the scope line, and "On Otto Pro, Otto can run this report for you every Monday.">
```

## Example (invented: Neha's yoga studio)

```markdown
**Instagram carried the week at 1.6x its usual, and a Facebook post was the best post anywhere at 3.1x. YouTube had nothing new this week.**

**Week of Dec 8 to Dec 14** (usual week: the median of the 4 weeks before; usual post: last 28 days)
| Platform | This week | Posts | Followers |
|---|---|---|---|
| Instagram | 4,210 views, 1.6x your usual week of 2,630 | 4 | 1,382 (+19) |
| Facebook | 1,140 views, 1.2x your usual week of 950 | 2 | 610 |
| YouTube | 690 organic views, 0.8x your usual week of 860 (plus 1,200 views from ads, left out). Through Dec 12: YouTube numbers run 2 days behind | none (last post Nov 29) | 245 (+3) |
Instagram and Facebook views may include ads; Otto can't split them out.

**Best post anywhere:** Facebook: "Five-minute desk stretch" (Dec 9), 620 views so far, 3.1x your usual Facebook post of 200 (outlier; this week)
**Fastest-growing:** Instagram, at 1.6x its usual week (Facebook 1.2x, YouTube 0.8x)

**This week's decision:** Post a YouTube Short again: nothing for 16 days. Model it on your most-viewed Short of the last 28 days.
**Two more:** 1. Make one more desk-stretch post on Facebook, and cut it as an Instagram reel (that post was 3.1x). 2. Judge YouTube on organic views next week too: 1,200 of its 1,890 views were ads.

Next: say *set up my YouTube* to learn what works on your channel and save it.
Saved: social-data/reports/monday-report-2026-12-15.html and .json.
Covering Instagram, Facebook and YouTube; say *only Instagram and YouTube* to change it. On Otto Pro, Otto can run this report for you every Monday.
```
