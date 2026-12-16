<p align="center">
  <img src="assets/banner.png" alt="Otto Social and YouTube pack: one weekly report and one video turned into posts" width="100%">
</p>

<h3 align="center">One report across Instagram, Facebook and YouTube, and one video turned into posts.<br><sub>Free: the prompts and skills are MIT licensed, and connecting Otto costs nothing.<br>Built and tested on Claude. The prompts also work in ChatGPT with Otto connected.</sub></h3>

<p align="center">
  <a href="https://ottowebmaster.com/mcp"><img src="https://img.shields.io/badge/Connect%20Otto%20to%20Claude-1E9CF3?style=for-the-badge" alt="Connect Otto to Claude"></a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0b0b0b" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/skills-39-0b0b0b" alt="39 skills">
  <img src="https://img.shields.io/badge/prompts-6-0b0b0b" alt="6 prompts">
  <img src="https://img.shields.io/badge/version-0.1.11-0b0b0b" alt="version 0.1.11">
</p>

---

**TL;DR**

- **What:** 6 prompts, plus the Instagram and YouTube packs, so one video becomes posts and Monday is one screen.
- **Why it's different:** Each platform is compared with its own usual week, the median of the four weeks before. A platform that isn't connected is left out, not guessed.
- **What you get:** A 7-day order for one video, a two-week plan, and the topics that work in more than one place.
- **Start:** Connect the accounts you actually post on, then paste prompt 1 or 2 in [PROMPTS.md](PROMPTS.md).
- **Cost:** free. The prompts and skills are MIT licensed, and connecting Otto to Claude or ChatGPT costs nothing. The few steps that need Otto Pro are named under [Good to know](#good-to-know).

## See it

Ask for one weekly report across every channel.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/result-dark.webp">
  <img src="assets/result-light.webp" alt="Demo Monday report for Neha's yoga: YouTube 91,400 views at 1.4 times its usual week, Instagram 42,300, Facebook 16,100">
</picture>

One video becomes a Short, a reel and a Page post, on different days.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/next-dark.webp">
  <img src="assets/next-light.webp" alt="Demo release order for Neha's yoga: a Short on Tuesday, a reel on Thursday, a Facebook post on Saturday, nothing scheduled">
</picture>

The business in these pictures is invented. The numbers are demo data, not a customer.

## Quick start

1. [Connect Otto](https://ottowebmaster.com/mcp). It takes about a minute.
2. Paste the first prompt. You don't need the skills installed for that.
3. Say the next thing when you want it:

1. *"one video, five posts"*
2. *"one weekly report for every channel"*
3. *"plan two weeks across platforms"*

## Install the skills

**Claude Code**

```
/plugin marketplace add ottowebmaster/otto-social-youtube-pack
/plugin install otto-social-youtube-pack@otto-social-youtube-pack
```

**Claude.ai or the Claude desktop app:** download the skill zips from the [latest release](https://github.com/ottowebmaster/otto-social-youtube-pack/releases/latest), then go to Settings → Capabilities → Skills → Upload, one zip per skill.

## The skills

| Skill | What it does | Ask Claude |
| --- | --- | --- |
| `monday-report` | One weekly page across Instagram, Facebook and YouTube for someone who posts on more than one of them. Pulls last week from the Otto MCP and gives one line per platform against its own usual week, the best post anywhere, the platform growing fastest, and one decision for the week plus two more things to do. Read-only. | *"Monday report"* |
| `instagram-kickoff` | Studies one Instagram account through the Otto MCP: pulls its recent posts and their numbers, works out the account's usual, names the posts well above and below it and what the winners share (format, caption, topic, opening line, posting time), and saves it all as an account file every other Instagram skill reads. Accounts like yours can be added after. Read-only. | *"study my Instagram"* |
| `youtube-kickoff` | Learns a YouTube channel once and saves what works. Pulls your last 50 uploads, search terms, traffic sources and watch percentage through the Otto MCP, takes ad views out, scores every video against your own usual (Shorts and long-form apart), names your outliers and what they share, and saves it all to brand/youtube-channel.md for the other YouTube skills. Then, if you want, studies channels like yours. Read-only. | *"set up my YouTube"* |
| `repurpose` | Takes one proven piece (your top YouTube video, a breakout reel, or a blog post that ranks, chosen from your Otto data) and turns it into reels, a carousel, a LinkedIn post, a Facebook post and a blog outline, each fitted to its platform, plus the order to release them. | *"repurpose this"* |

## Also in the box

| Skill | What it does | Ask Claude |
| --- | --- | --- |
| `brand-brain` | Build and keep a plain `brand/` folder (settings, voice, audience, offer, facts, winners) that every Otto content skill reads, seeded from your real Instagram numbers, comments and website copy pulled through the Otto MCP, and updated when you wrap up a session. Works with a folder (Claude Code, Cowork, desktop) or without one (claude.ai, ChatGPT) via downloadable files and a short brand card. | *"set up my brand"* |
| `competitor-watch` | Break down 3-5 rival accounts to find the pattern behind their best posts, what they say in their ads, and the gaps you can own, then compare it all with your own numbers pulled through the Otto MCP. | *"break down this competitor"* |
| `hook-patterns` | Mine the hooks from your own posts (first caption line or first spoken line), rank them on the numbers Otto pulls from Instagram, Facebook and YouTube (skip rate, watch time, shares per 1,000 reach, views), sort them into patterns, and remix the winners into new hooks that keep the structure and change the words. Optionally takes a CSV of other hooks. | *"mine my hooks"* |
| `hook-writer` | Write 10 short-video hooks (spoken line, first frame and on-screen text for each) across different patterns, ranked against the hooks that actually worked on your account, pulled through the Otto MCP or read from brand/winners.md. | *"write me a hook"* |
| `reel-script` | Write a full short-video script beat by beat (spoken line, on-screen text for sound-off viewers, visual and timing for each beat, plus the caption handoff), sized to how long your viewers actually watch, using average watch time pulled through the Otto MCP. | *"script this reel"* |
| `reel-diagnosis` | Diagnose why an Instagram Reel over- or under-performed, using your own account's numbers pulled through the Otto MCP. | *"why did this reel flop"* |
| `reel-breakdown` | Watch a reel frame by frame and read its words, then break down the hook (first 3 seconds), structure, pacing in cuts per 10 seconds, on-screen text, payoff and CTA, with what to steal and what not to. For your own reels it gets the video through the Otto MCP (or from the user) and pairs the breakdown with real skip rate and watch time. | *"break down this reel"* |
| `caption-writer` | Writes the caption, an optional call to action matched to the post's goal, alt text and 3-5 hashtags, learning from which of your own past captions performed (views, reach, search clicks) and using keywords from your real search data in Otto, in your own caption template if you have one. | *"write a caption"* |
| `carousel-designer` | Builds a 7-10 slide Instagram carousel from a single idea, designed to be saved and shared, modelled on the structure of your own best carousels (ranked by saves and shares per 1,000 reach from Otto), with slides designed in code from named style presets in your brand colours and rendered to PNG. | *"make this a carousel"* |
| `cover-designer` | Design covers for Instagram Reels and YouTube Shorts in code, over a clean frame of your real footage, matched to your brand colours and fonts and checked for the 4:5, 3:4 and 1:1 crops, using your own reels pulled through the Otto MCP. | *"make a cover for this reel"* |
| `story-sequence` | Lay out a run of 6-9 Instagram Stories, choosing where each poll, question box, quiz and link sticker goes to earn tap-through and DMs, built from your audience's own words and your recent reels pulled through the Otto MCP. | *"what should my stories be today"* |
| `viral-reel-planner` | Plan a short-form video (Instagram Reel, YouTube Short; TikTok from what you paste) backwards from the one result you want, building the hook checklist from your own winners and losers pulled through the Otto MCP (skip rate, watch time, shares, saves). | *"help me go viral"* |
| `sound-human` | Edit a script, caption or post so it sounds like the business owner wrote it, by comparing it with brand/voice.md and the owner's real captions pulled through the Otto MCP, removing machine-sounding habits and running a read-aloud test, while keeping every fact and claim exactly as it was. | *"this sounds like AI"* |
| `content-scorecard` | Audit your recent posts (by default the last 30 days, or a longer range or post count you choose) on the Otto-connected platforms in scope (Instagram, Facebook, LinkedIn, YouTube), judged against your own median, to find which traits earn their keep and which are dead weight, ending in stop/keep/test lists, the next five posts, and an updated brand/winners.md. | *"audit my content"* |
| `weekly-social-review` | Weekly social media performance review across the platforms you choose (Instagram, Facebook, LinkedIn, YouTube), measured against your own baseline, ending in a short keep/change/test/stop plan for next week. | *"the weekly review"* |
| `daily-pulse` | A quick daily check of yesterday's posts through the Otto MCP, shown as a small dashboard: which posts are taking off, which stalled, what to remix today, and anything broken. Same look as the weekly review, scaled down to one day. | *"how did yesterday's posts do"* |
| `best-time-to-post` | Work out when to post from your own history, comparing your posting times (converted to your timezone) with reach and views on the posts Otto pulls from Instagram, Facebook and YouTube, plus website visits by hour from GA4, and give an honest hypothesis to hold for 4 weeks. | *"what time do my posts do best"* |
| `audience-map` | Describe who your audience really is, as personas backed line by line by your real data through the Otto MCP (comments, Google reviews, YouTube age/gender and country, GA4 location and device, Search Console queries), where every claim cites its source and nothing is made up. | *"who is my audience"* |
| `profile-check` | Check the social profiles your content sends people to (Instagram first, then TikTok, YouTube, Facebook, LinkedIn, X; TikTok and X from screenshots) and propose the smallest changes so a visitor arriving from one post understands who you are, what you offer, and the one thing to do next. | *"check my profile"* |
| `content-pillars` | Builds 3-5 content pillars from evidence in your Otto data (Search Console queries, Business Profile searches, comments, your best posts per platform) and your offer, each with its share of output, the formats that work for it, and 10 seed ideas. | *"what topics should I stick to"* |
| `posting-plan` | Builds a 2-4 week posting plan from your content pillars, your own winning posts and your best posting times, checks what's already scheduled in Otto, includes recurring series, and after you approve hands posts to Otto scheduling (if your connection has it), to `post-queue`, or to you to post by hand. | *"plan my content"* |
| `topic-finder` | Research what to make next by combining four kinds of evidence through the Otto MCP (what people search for in Google, what gets watched on YouTube (yours through Otto; other channels from what you paste), what people complain about online, and your own breakout posts) into a ranked topic list where every topic shows its proof. | *"research my niche"* |
| `trend-radar` | Find rising topics for your business from real signals Otto can pull (Search Console queries compared across two windows, YouTube traffic and top videos, your own breakout posts, recent comments, Reddit when reachable) plus peer accounts you name, and give each trend a take / adapt / skip verdict with the reason it fits or doesn't. | *"what's trending for businesses like mine"* |
| `comment-to-lead` | Read the comments on your recent Instagram, Facebook and LinkedIn posts through the Otto MCP, sort them (keyword requests, questions, support, spam), draft public replies, send approved replies through Otto when your connection has reply tools, and write a DM flow (keyword triggers, first DM, replies once they answer) ready to load into an official Meta-approved DM tool such as ManyChat, since Otto doesn't send DMs. | *"check my comments"* |
| `comment-insights` | Pull the comments from the sources you choose (Instagram, Facebook, LinkedIn, Google reviews, Reddit; only connected ones) through the Otto MCP, cluster them into questions, objections and requests in your audience's own words, and turn the clusters into content ideas and FAQ answers. | *"what are people asking in my comments"* |
| `content-engine` | One command that runs the whole content pipeline in order, from your real Otto data to a planned and approved reel that gets posted (through Otto scheduling, a posting queue or by hand, depending on your connection), with a comment-to-lead loop and a measurement date, by calling the other skills in this pack. Stops for your approval at each decision. | *"run the content engine"* |
| `post-queue` | Posts content you already made and approved at set times, for Otto connections that can publish but can't schedule. Builds a queue file, gets your approval on every item once, and sets up your assistant's scheduled tasks to publish each approved item through Otto when it's due. | *"post this at 9am tomorrow"* |
| `animated-short` | Makes a narrated 2.5D cartoon video in code, flat characters on 3D sets, with captions, transitions and sound, after an interview that locks the look. No image or video generation. Reads the account file and brand/video-style.md when they exist. | *"set up my video studio"* |
| `search-and-social` | Connect what people search with what you post. Uses Search Console queries and pages, Google Business Profile search keywords, YouTube search terms and GA4 social traffic through Otto to find topics people search that your social content hasn't covered, the exact words to put in captions, titles and alt text, and which platforms and pages actually send visitors to your site. | *"what are people searching for"* |
| `utm-builder` | Build tracked links for your posts and campaigns with one lowercase naming scheme, one link per platform and post, a running log file, and a check in GA4 through Otto (sessionSource / sessionCampaignName) that the tags actually arrive. | *"make UTM links"* |
| `youtube-titles` | Writes 10 YouTube titles for a video you are about to publish, each modelled on one of your own outlier videos found through the Otto MCP (your usual, scored with the bundled outliers.py), with its pattern, the model's score, character count and a mobile-cut warning, then ranks the top 3 against your channel's winners and says what the thumbnail should show so it doesn't repeat the title. | *"title ideas for my next video"* |
| `youtube-thumbnail` | Makes 3 YouTube thumbnail options in code from your own photos and the video's title, as 1280x720 PNGs checked at phone size, laid out from the thumbnail patterns in your channel file and your YouTube data through the Otto MCP. Never generates a face or any image with AI. | *"make a thumbnail"* |
| `youtube-metadata` | Writes the YouTube upload details for one video from its title and script. The description's first two lines carry the promise and the keyword, then chapters from the script's timestamps, 10 to 15 tags drawn from the channel's own search terms, the 3 hashtags YouTube shows, a pinned-comment draft and a tracked link. | *"write my YouTube description"* |
| `youtube-deep-dive` | Explains why one YouTube video did well or badly from the channel's own Otto data. Compares its views (ad views taken out) and how much of it people watched with the channel's usual, shows where viewers came from and which searches found it, says whether it was a packaging or a content problem, and names one fix. Also gives the same view of the whole channel for the last 28 days, long-form and Shorts apart. Read-only. | *"why did my best video work"* |
| `youtube-script` | Writes one long-form YouTube script in the channel's voice, sized to how long people actually keep watching. The hook is under 15 seconds, the promise comes next, the pace changes every 60 to 90 seconds, and the payoff lands before the call to action. | *"script my next video"* |



## The prompts

6 prompts. The full text is in [PROMPTS.md](PROMPTS.md). Paste the first one before the rest.

| Prompt | What you get |
| --- | --- |
| 1. One video, five posts | Shorts, reels, a carousel and a Page post from one video. |
| 2. One weekly report for every channel | one screen across Instagram, Facebook and YouTube. |
| 3. Which topics work everywhere? | 3 to 5 pillars, and where each one works. |
| 4. Plan two weeks across platforms | a two-week table you can approve. Nothing is scheduled. |
| 5. My best reel as a Short (and back) | how to adapt your best reel and your best Short for the other platform. |
| 6. Where do my followers overlap? | where the audiences match, and where they don't. |

## Good to know

- **Read-only by default.** A post, a reply, a schedule or an ad change is shown first and waits for a yes.
- **What needs Otto Pro:** Run the Monday report from a scheduled task in Claude. Otto Pro can schedule the two-week plan after you approve it.
- **Your numbers.** Comparisons use your own posts and your own recent weeks. A thin account is described as thin.
- **Visuals are made in code** from your photos and posts. No generated faces.

## FAQ

<details>
<summary><b>Do I need an Otto account?</b></summary>

Yes. The report reads the Instagram, Page and channel you connected. A missing platform is named and skipped. Connecting Otto and reading your accounts is free on every plan.
</details>

<details>
<summary><b>Will it schedule the two weeks?</b></summary>

No. The plan is a table. Otto Pro can schedule the rows you approve. The Monday report itself can run from a scheduled task in Claude: Scheduled, then Create with Claude, using this report with Otto connected.
</details>

<details>
<summary><b>Do I need both creator packs first?</b></summary>

The prompts stand on their own. The kickoffs in those packs make the later prompts more specific to you.
</details>

<details>
<summary><b>I have two accounts on one platform.</b></summary>

The prompt asks which one before any numbers.
</details>

<details>
<summary><b>What's in this pack?</b></summary>

Its own six prompts and the `monday-report` skill, plus every skill from the Instagram creator and YouTube creator packs. Install this one and you have all three.
</details>

<details>
<summary><b>Which platforms does the weekly report cover?</b></summary>

Instagram, Facebook and YouTube, each against its own usual week: the median of the four weeks before. If those weeks are empty or very uneven, it gives this week and the range instead of a median.
</details>

<details>
<summary><b>Can one video really become five posts?</b></summary>

Prompt 1 turns your latest YouTube video into 2 Shorts, 2 reels, a carousel and a Facebook post, fitted to what has worked on each account, with a 7-day order. They are drafts; nothing is posted.
</details>

<details>
<summary><b>What can Otto see across my accounts?</b></summary>

Only the Instagram account, Facebook Page and YouTube channel you connected and picked. It reads views, comments and audience breakdowns where each platform returns them. The prompts only read.
</details>

<details>
<summary><b>Is the Social + YouTube pack free?</b></summary>

Yes. The prompts and skills are free and MIT licensed, and connecting Otto and reading your accounts is free on every plan. Posting, scheduling, comment auto-replies, the Otto app, and changing an ad, a budget or an audience through Otto are Otto Pro.
</details>

<details>
<summary><b>Does it work with a personal Instagram account or Facebook profile?</b></summary>

No. Otto reads Instagram through a Business or Creator account linked to a Facebook Page, and it reads Facebook Pages, not personal profiles. The [Start Here pack's FAQ](https://github.com/ottowebmaster/otto-start-here-pack#faq) has the three-step Instagram fix.
</details>

<details>
<summary><b>Is there a limit on Otto's free plan?</b></summary>

Yes. Without a paid Otto plan, Otto answers up to 25 data reads per workspace in any 24 hours. Checking what's connected doesn't count, and one prompt can use several reads. When they're used up, Otto says so, and reads come back as the 24 hours pass. Paid Otto plans raise or remove the limit.
</details>

<details>
<summary><b>Which Claude plan do I need?</b></summary>

Any plan, including Free. Claude lets Free, Pro, Max, Team and Enterprise accounts upload skills and add a custom connector such as Otto. Skills need code execution switched on in Claude's settings. The Free plan allows one custom connector, and Otto can be that one. On Team and Enterprise, an owner adds the connector for the organization first.
</details>

<details>
<summary><b>Does it work in ChatGPT, and do I need Claude Code?</b></summary>

The prompts work in Claude or ChatGPT with Otto connected, with nothing to install. The skills are for Claude, and you don't need Claude Code: in claude.ai or the desktop app, download the skill zips from the latest release and upload each one in Settings, Capabilities, Skills. In Claude Code, the two install commands above add the whole pack.
</details>

## License

MIT. Made by [Otto Webmaster](https://ottowebmaster.com). More packs and skills: every public Otto repo is at [github.com/ottowebmaster](https://github.com/ottowebmaster).
