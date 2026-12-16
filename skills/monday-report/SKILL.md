---
name: monday-report
description: One weekly page across Instagram, Facebook and YouTube for someone who posts on more than one of them. Pulls last week from the Otto MCP and gives one line per platform against its own usual week, the best post anywhere, the platform growing fastest, and one decision for the week plus two more things to do. Read-only. Use when someone says "Monday report", "my week across all my platforms", "one report for Instagram, Facebook and YouTube", "how did everything do last week", "which platform is growing fastest", or "what should I focus on this week across my channels".
license: MIT
---

# Monday report

One screen for the week, across every platform the user posts on: how each one did against its own usual week, the best post anywhere, which platform grew fastest, and what to do this week, with one decision first. It reads only. It is the short cross-platform page; for a post-by-post review of one or more platforms (every post, formats, reel diagnosis, a keep/change/test/stop plan), use `weekly-social-review` instead. Say so in one line if the user asks for that depth here.

## Setup

Follow "How every skill talks to the user" in this folder's `otto-rules.md`. In this skill:

1. **Settings and account files.** Read `brand/settings.md`, `brand/instagram-account.md` and `brand/youtube-channel.md` if they exist (or what the user pasted). An account file whose `account` names a connected account answers "which account" for that platform. If its `updated` date is over 30 days old, say so in one line and carry on. Read its "Formats to copy", "Formats to stop" and "My rules" for step 5 of Do; never take its usual numbers, which are pulled fresh.
2. **Workspace.** `otto_list_workspaces` if available. Several: ask which business, once, and pass it to every call.
3. **Scope.** Platforms the user names are the scope. Nothing named: the default platforms in settings. No default: Instagram, Facebook and YouTube, with no question (this report exists to cover them); one not connected gets its one line and link. The first report's last line says how to change the scope; an answer is saved as the default.
4. **Accounts.** `otto_list_connections`, `meta_page_list`, `youtube_list_channels`. Usable: an Instagram id in `meta_ig.resource.selectedIgAccountIds`, a Page id in `meta_pages.resource.selectedPageIds`, a channel in `youtube.resource.selectedChannelIds`. With more than one usable account on a platform in scope, ask which, naming each (Page name with its Instagram username, channel title), in **one** message with every other open question. Don't pick by name. Then pass `igAccountId`, `pageId` or `channelId` on **every** call: with several accounts and no id, Otto answers for one of them without saying which.

Only these tools run before the answers.

## Pull

**Dates.** The report week is the 7 full days ending yesterday (run on a Monday, that is Monday to Sunday). The four weeks before it are the four 7-day blocks that end the day before it starts, with no shared day. Days 1 to 35 means those five weeks. Today = the date the client gives; use the timezone in settings, without one don't ask.

**Instagram** (`igAccountId`):
- `meta_ig_account_insights`, `metricType: "total_value"`, metric `views`, once per week (five calls). Both dates count: for a week ending Dec 14, pass Dec 8 and Dec 14. The number is `rows[].totalValue`. Keep `profile.followersCount`.
- `meta_ig_list_media`, rowLimit 30 (large: if the client saves it to a file, read it with code and drop `mediaUrl`). If 30 came back and the oldest is under 28 days old, call once more with rowLimit 60 and say how many days the usual post covers.
- `meta_ig_media_insights`, metric `views`, batches of at most 25 ids. One row per post per metric; the number is at `values[0].value` and is the post's total so far. A post with no `views` row is left out, never set to 0.

**Facebook** (`pageId`):
- `meta_page_insights` for days 1 to 35, default metrics. Use daily `page_media_view`; each value is labelled with the **next** day's date (the value labelled Dec 9 is Dec 8's). Keep `kpis.followers`.
- `meta_page_posts`, rowLimit 30, then `meta_page_post_insights` (batches of 25); `post_media_view` is the post's views so far.

**YouTube** (`channelId`; both dates count):
- `youtube_channel_analytics`, dimensions `["day","insightTrafficSourceType"]`, metric `views`, from 38 days ago to yesterday (three spare days, because the newest days arrive late), rowLimit 500. `ADVERTISING` rows are paid views.
- `youtube_channel_analytics`, dimension `day`, metrics `subscribersGained`, `subscribersLost`, for the report week. Subscribers now: `subscriberCount` from `youtube_list_channels`.
- `youtube_list_recent_videos`, maxResults 15 (`viewCount` is lifetime; `duration` is ISO 8601). Raise to 30 if the oldest of 15 is under 28 days old.
- **Paid views per video**, only when `ADVERTISING` is 10% or more of the 35 days' views: for the five most-viewed videos of the last 28 days, `youtube_channel_analytics`, dimension `insightTrafficSourceType`, metric `views`, `filters: "video==<id>"`, from its publish date to yesterday. Its `ADVERTISING` views are that video's `paid_value`. One video per call (a list of ids sums them). Say "ad views checked for the five most-viewed videos".

**When a call fails** (`ok: false`, an error, or empty where data should be): say which number didn't load in one line and carry on with the rest. Instagram account insights fail: the platform line uses post views only ("3 posts this week; the best has 410 views so far, 1.3x your usual post"). YouTube analytics fail: use `youtube_list_recent_videos` only, and call a video "this week's" only by `publishedAt`, with "views so far". A platform in scope that isn't connected, or has nothing selected: one line with the `otto_connect_link` link (sources `instagram`, `facebook_pages`, `youtube`), never the tool's error text. Never fill a gap with a guess.

## Do

1. **Score the posts** with `outliers.py` (in this folder), one run per platform, `--mode instagram --today <today>` for all three, so "your usual post" means the same thing everywhere: the median views of posts at least 3 days old from the last 28 days, widened to the other posts in the data when under 5 qualify. Items: `{id, date, value, group}`; Instagram `group` from `mediaType`; Facebook no group; YouTube `group` `short` (duration 180 s or less) or `long`, and `paid_value` where step "Paid views per video" found one. When `widened` is true, say "compared with your other posts".
2. **Build the lines** with `week_lines.py` (in this folder; its docstring is the input format). Give Instagram its five weekly totals as `weeks`, Facebook its daily rows with `date_is_next_day: true`, YouTube its raw rows as `youtube_rows` with the pull's `start_date`, plus followers, posts this week, the last post date, and each platform's `outliers.py` result. It applies these rules, the same on every platform; with no way to run Python, apply them by hand:
   - **Usual week** = median of the four weeks before. If the biggest of those four is over 5 times the smallest, there is no usual week: give this week and the range, and say when they fell or rose one after another.
   - **Small numbers.** A usual week or this week under 50: counts, no ratio. A post needs 100+ views to be called an outlier on a quiet platform.
   - **YouTube ads.** The week line uses views minus `ADVERTISING`, and says how many ad views were left out. Instagram and Facebook can't split ads out: when Meta ads are connected, say once that their numbers may include ads.
   - **Late data.** YouTube runs 1 to 3 days behind: its week ends on its last day with data, and the line says so. Missing days are never read as zero.
   - **Best post anywhere** = the post dated in its platform's week with the best label (standout, outlier, usual, weak), then the highest score against its own platform's usual post. None this week: the same pick over 28 days, marked so.
   - **Fastest-growing** = the highest ratio to its own usual week, among platforms with a usual week of 50 or more. Views are counted differently on each platform, so never compare raw views across platforms.
3. **Followers.** Instagram and Facebook: the total now; the change only against the last saved report (`social-data/reports/monday-report-*.json`). YouTube: `subscribersGained` minus `subscribersLost` for the week.
4. **Posts this week**, per platform, by publish date. None: "Nothing posted this week (last post Nov 26)".
5. **This week's decision, then two more things.** Go down the table; the first match is the decision and the next two matches are the two more. A row can match more than one platform: take the one with the longest gap or the lowest ratio first. Each names its platform and the number behind it:

| When | Do this week |
|---|---|
| A platform in scope has had no post for 14 days or more | Post there again, modelled on its most-viewed post of the last 28 days (or "Formats to copy") |
| The best post anywhere is an outlier or standout | Make one more like it on its own platform, and adapt it for the platform with the lowest ratio |
| A platform is well under half its usual week and posted less than in a usual week | Get back to its usual number of posts before changing anything else |
| A platform is under its usual week with a normal number of posts | Change one thing on its next post (the opening, from its best post) and keep everything else |
| A platform's views this week are mostly ads | Judge it on organic views next week too; don't read the ad lift as growth |
| Nothing above applies | Keep the week's mix; repeat the format of the best post anywhere |

Follow "My rules" from the account files in every suggestion. A platform with a range line or counts gets no "growing" or "falling" claim.

## Output

Visual by default: fill `dashboard.html` in this folder (format in `dashboard-data.md`, a worked example in `dashboard-sample.json`): one hero KPI per platform (`label` "Views this week", `baseline` = usual week only when the line has a ratio, `vsLabel` "usual week", the line in `sub`), and `blocks` for the best post, the fastest-growing platform and the three things. As an artifact in claude.ai or Claude desktop; in Claude Code or Cowork, saved as `social-data/reports/monday-report-<YYYY-MM-DD>.html` and opened. Chat if settings say `output: chat` or the user asks, filling `chat-template.md`. In chat it fits one screen:

```markdown
**<Verdict: one or two sentences, written last, every claim matching a number below.>**

**Week of <Mon D> to <Mon D>** (usual week: the median of the 4 weeks before; usual post: last 28 days)
| Platform | This week | Posts | Followers |
|---|---|---|---|
| <Platform> | <week line> | <n, or "none (last post <Mon D>)"> | <total (+change)> |
<One line per platform in scope that couldn't be read, with its link.>

**Best post anywhere:** <best post line>
**Fastest-growing:** <fastest line>

**This week's decision:** <one thing, its number>
**Two more:** 1. <...> 2. <...>

Next: say *<phrase>* <what it does>.
Saved: <file(s) written, or "keep this report to compare next week">. <Scope line, first run only: "Covering Instagram, Facebook and YouTube; say *only Instagram and YouTube* to change it.">
```

**Next** (one only): the kickoff for the best post's platform if its account file is missing ("study my Instagram" or "set up my YouTube"); else the other platform's missing kickoff; with both files, "turn my best post into posts for my other platforms" (`repurpose`). Only one platform connected: its connect link for the next platform instead.

**Saved.** In a working folder, write `social-data/reports/monday-report-<date>.html` and `monday-report-<date>.json` (the `week_lines.py` output plus followers per platform), so next week's report can show the follower change. No folder: say "Paste this report next Monday to see follower changes."

**Every Monday on its own.** On the first run (no earlier `monday-report-*.json`), or when the user asks to get it weekly, add one line: "To get this every Monday, set it up as a scheduled task in Claude: Scheduled, then Create with Claude, using this report with Otto connected." Don't set up a schedule or reminder yourself, and don't repeat it on later runs.

## Never

- Call a tool that posts, replies, schedules, deletes, hides, uploads, changes ads or changes a connection.
- Show a number that didn't come from a tool result, call a lifetime count "this week's", or call ad views growth.
- Compare raw views across platforms, or answer for one account when there are several.
- Claim the report is scheduled, or that Otto will send it, because of anything this skill did.
