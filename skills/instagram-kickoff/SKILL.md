---
name: instagram-kickoff
description: Studies one Instagram account through the Otto MCP: pulls its recent posts and their numbers, works out the account's usual, names the posts well above and below it and what the winners share (format, caption, topic, opening line, posting time), and saves it all as an account file every other Instagram skill reads. Accounts like yours can be added after. Read-only. Use when someone says "study my Instagram", "kickoff", "what works on my Instagram", "find my competitors", "what works in my niche on Instagram", "refresh my account card" or "add accounts like mine".
license: MIT
---

# Instagram kickoff

Runs once per Instagram account and gives the first win: your own posts scored against your own usual, the ones that beat it and the ones that fell short, and what the winners have in common. It saves the result as `brand/instagram-account.md` (or, with no folder, an account card to keep), which the hook, script, caption, carousel and cover skills read before they ask you anything. Stage 1 uses only your account. Stage 2, accounts like yours, is offered at the end and never holds up stage 1. It reads only.

## Setup

Follow "How every skill talks to the user" in this folder's `otto-rules.md`. In this skill:

1. **Files first.** Read `brand/settings.md` and `brand/instagram-account.md` if they exist (or a card or settings the user pasted). An account file for this account means this run is a **refresh** (Output, "Refresh").
2. **Workspace.** `otto_list_workspaces`, when that tool is in the session. One: use it. Several: ask which business, once, and pass its id as `workspace` on every later call. If the tool isn't there, the session is already one workspace: carry on, and don't pass `workspace`.
3. **Account.** `otto_list_connections` and `meta_page_list`. An Instagram account is usable only when its id is in `meta_ig.resource.selectedIgAccountIds`; its name is the `instagramUsername` of the Page that carries that id. One usable: use it, no question. Several: ask which, naming each (Page name and @username), unless settings or the account file name one. A Page showing an Instagram account that isn't selected gets one line: "There is also @<name>, linked to your Page but not selected in Otto."
4. **Nothing usable:** don't call a data tool. Go to Do step 1.

Those are the only questions before the result. Settings answer them when they can. Timezone comes from settings; without one, use UTC, say so in the basis line, and don't ask. Pass `igAccountId` on every Instagram call.

## Pull

Today is the date the client gives. Keep every result as a file (see "Files" below): the scripts read the results as Otto returns them.

1. **Posts.** `meta_ig_list_media` (`igAccountId`, `rowLimit` 30). Posts from the last 90 days are scored, so if the page is full and the oldest post is under 90 days old, call again with `rowLimit` 500 (the tool's maximum) and use that instead. The result is large (the `mediaUrl` links); if the client saves it to a file, use that file. Never read `mediaUrl` by eye.
2. **Post numbers.** Split the ids by `mediaType` first, then call `meta_ig_media_insights` in batches of at most 25 ids (26 are refused):
   - `VIDEO`: `views, reach, likes, comments, shares, saved, ig_reels_avg_watch_time, reels_skip_rate`
   - `IMAGE` and `CAROUSEL_ALBUM`: `views, reach, likes, comments, shares, saved`
   Never `impressions`, `crossposted_views` or `facebook_views`. If a batch fails with `(#100)` naming a metric, drop that metric, retry the batch once, and say in one line which number isn't available.
3. **Account.** One `meta_ig_account_insights` call: `metricType: "total_value"`, metrics `views, reach, accounts_engaged`, `startDate` 28 days before today, `endDate` yesterday (both dates count; 30 days at most per call). Followers are `profile.followersCount`. A metric missing from `rows[]` was dropped without an error: leave it out. If the call fails, carry on without account totals.

**Files.** Save each result into `social-data/instagram-kickoff/<today>/`: `media.json`, `ins-1.json`, `ins-2.json`, ... (a result the client already saved can be passed by its own path). With no folder (claude.ai, ChatGPT), use the code tool's working folder. With no way to run code, say so in one line, show the posts with their views and no labels, and stop before any usual or outlier: those are never worked out by hand.

**When a tool fails:** `meta_ig_list_media` says "No Instagram account is selected for this org." for an account that isn't picked (Do step 1). Any other `ok: false`: say in one line what didn't load and carry on with the rest. Never fill a gap with a guess.

## Do

**1. Nothing usable.** No data calls; give one fix and its link (`otto_connect_link`, source `instagram`):
- **Missing** (no `meta_ig` entry, or `connected: false` with no `connectionId`): "Instagram isn't connected to Otto yet." Link, then "Open it, sign in with the Facebook login that manages your Page, tick your Instagram account, then come back and say done."
- **Sign-in started, nothing picked** (a `connectionId`, empty `selectedIgAccountIds`): "Someone started the Instagram sign-in, but no account is selected (or the sign-in expired)." Link, then "Tick your Instagram account before you save."
- **Not a business account, or no Page** (no Page, or a Page with no `instagramBusinessAccountId`): Otto reads Instagram only when it's a Business or Creator account linked to a Facebook Page. Steps in the Instagram app: menu, "Account type and tools", "Switch to professional account"; then Edit profile, Page, choose the Page; then the link.
When the user says done, call `otto_list_connections` and `meta_page_list` again and carry on from Setup step 3. No account file and no empty table on this path.

**2. Score.** In the folder from Pull:
```
py kickoff.py items --media media.json --insights ins-1.json ins-2.json --out items.json
py outliers.py --mode instagram --in items.json --today <today> --window-days 90 --out scores.json
py kickoff.py traits --scores scores.json --media media.json --tags tags.json --utc-offset <hours> --out traits.json
```
(`python3` where `py` isn't there.) `items` joins the posts with their `views` (a post with no views row is left out and named) and writes `items-posts.json`, one row per post with its numbers. `outliers.py` is the one definition of the usual: per group (reels; images and carousels), the median views of posts at least 3 days old from the last 28 days, widened to all your other posts when under 5 qualify. Posts from the last 90 days are scored. Before `traits`, write `tags.json`: for each scored post, `{"<id>": {"topic": "<one of 3 to 6 topics you see in the captions>", "opening": "<how the caption opens: how-to, question, list, story, behind the scenes, announcement, offer, other>"}}`.

**3. Read the results.** From `scores.json`, per group: `usual`, `baseline_count`, `usual_from`, `widened`, `note`.
- `widened: true`: say "compared with your other posts", never "your usual for the last 28 days".
- `note` "too few to tell": no labels and no ratios for that group. Show its posts with their views only.
- `note` "too quiet to judge single posts": say it once; show counts, not ratios; only posts the script labels `outlier` or `standout` are called winners.
- **Best posts:** the labels `standout` and `outlier`, highest score first, at most 5. None: say "no post is 2x your usual yet" and show the top 3 by score as "your strongest", not as winners.
- **Weakest:** the `weakest` list (it exists with 10 or more scored posts in a group). Under 10: say there are too few to name the weakest.
- **What wins / Formats to stop:** the rows of `traits.json` with `call` "wins" or "stop", each with its `n`, `median_views`, `median_score` and dates. "one stretch" and "too few" are never claims. When more than half the scored posts are `standout` or `outlier`, the recent usual sits below the rest of the window: say that, and keep only the two `wins` rows with the highest `median_score`, plus any `stop` rows. Traits often travel together (one topic, always posted at the same hour); when two winning traits cover mostly the same posts, say so and don't claim either caused it.
- Reel length and covers are not in Otto's data: say once they weren't judged.

**4. Small accounts get a real answer.** Too few or too quiet: the result is the posts with their counts and the one thing worth doing now (post 5 more of the strongest kind over the next 2 weeks, then refresh), never an empty table.

## Output

Order: verdict, evidence, the account file, one next step, what was saved. Visual by default: fill this folder's `dashboard.html` (`dashboard-data.md` says how; use `blocks`: stats for the usual, posts read, best posts and followers; tables for best and weakest; bars for traits, with `dim` on "too few"; a list of what wasn't judged) and save it to `social-data/reports/instagram-kickoff-<today>.html`, or show it as an artifact. Chat mode, or after the visual, one screen:

```markdown
**<Verdict, written last: one or two sentences; every claim matches a number below.>**

**@<username>**, <n> posts read (<Mon D> to <Mon D>). Usual: <n> views per reel (<basis>)<; <n> per image or carousel (<basis>)>. <n> followers.
| Post | Date | Format | Views | vs usual |
|---|---|---|---|---|
<best posts, then a blank row, then weakest; at most 7 rows>

**What wins:** <trait>: median <n> views, <x>x your usual, n = <n>, <Mon D> to <Mon D>. <or "too few to tell yet">
**Formats to stop:** <same form, or "nothing clear yet">
**Not judged:** reel length and covers (not in Otto's data)<; any number that didn't load>.

Want accounts like yours added? Say *add accounts like mine*.
Next: say *write me a hook* and I'll use this account file.
Saved: <brand/instagram-account.md | the account card above>.
```

**The account file.** Fill `instagram-account.template.md` (this folder) and write `brand/instagram-account.md`: frontmatter from the run (`posts_read` = posts scored, `window` = first to last of their dates), headings unchanged, every finding with its number, count and dates, stage 2 sections "Not added yet", under 120 lines. "Why it likely worked" is marked as a guess. Never a full caption: the first 8 words at most.

**No folder:** give the **account card**: the same headings in one fenced block under 2,500 characters, then "Save this: paste it into a Claude Project's knowledge, or paste it back at the start of a chat."

**Refresh.** Pull first; write only after the pull worked. Keep `## My rules` word for word, keep the stage 2 sections, set `updated`, and add one line to `## Changes`: "<Mon D>: usual from <old> to <new>; <what joined or left What wins>". A file older than 30 days: say so in one line and refresh it.

**Stage 2** (the user says yes, *add accounts like mine*, or *find my competitors* after stage 1): follow `stage-2.md` in this folder.

## Never

- Call a tool that posts, replies, hides, deletes, uploads, schedules, changes ads or changes a connection, or log in to Instagram for the user. Connecting happens only through the link the user opens.
- Show a number that didn't come from a tool result or the user, or work out a usual or an outlier by hand.
- Answer for one account when several are selected, or call a data tool before the account is known.
- Copy a rival's caption, or save more of one than its first few words.
- Rewrite `## My rules`, or delete the account file before a new pull has worked.
