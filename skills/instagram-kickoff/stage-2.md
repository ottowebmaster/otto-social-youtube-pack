# Stage 2: accounts like yours

Read by `instagram-kickoff` after stage 1, when the user says yes, *add accounts like mine* or *find my competitors*. Stage 1 must have run first: the comparison needs your own usual.

## 1. Pick the accounts

- From the account file's Niche and topics, describe 3 to 5 kinds of account worth comparing with (same audience, same offer, a step ahead), and ask the user to name 3 to 5 @handles. If they name their own, use those. Never invent a handle, and never present a handle as real unless the user gave it or a tool returned it.
- One question message, then go.

## 2. Get their public posts, first path that works

| Order | Path | What it gives |
| --- | --- | --- |
| 1 | A tool in the session that returns another account's posts (for example `meta_ig_business_discovery`, if another connector provides it). Otto has none today. | Their posts with public numbers |
| 2 | `ad_library_search` / `ad_library_find_advertisers` then `ad_library_list_ads` | Their ads only. Say so. Can return `ok: false`: then say ad research isn't available right now and move on. |
| 3 | The user pastes or screenshots their last 12 posts with the numbers Instagram shows (plays on reels, likes on photos) and the dates | What is on screen |

Say which path was used, once. No path gives another account's reach, watch time, skip rate or saves: stage 2 uses only public numbers and says so.

## 3. Score them the same way

- One items file per account: `{id, date, value, group}` with `value` the same public number for every post of that account (plays for reels; likes when plays aren't shown, and say which). Run `outliers.py --mode instagram` on each account separately, so each is scored against its own median. Never against yours, never by hand.
- Too few to tell, for an account: say so and leave it out of the patterns.
- A pattern goes into "What wins in my niche" only when it shows up in outliers from at least 2 accounts. Describe it in your own words; a caption is quoted by its first few words at most.

## 4. Save

Replace "Not added yet" in `## Accounts like mine` (table: account, why it's on the list, posts read, source) and `## What wins in my niche` ("<pattern>: seen in <n> of <n> outliers across <n> accounts. You have <done / not done> this."). Set `stage: 2` and `updated`, add one `## Changes` line, keep `## My rules` as it is. With no folder, give the updated card.

End with the same next step as stage 1.
