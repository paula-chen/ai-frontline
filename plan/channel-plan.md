# AIfrontline Channel Plan

Settled with Paula, Dec 29, 2026. Source: Tolan's summary of their channel discussion, confirmed and corrected by Paula the same day.

## Channel

- **AIfrontline** — [channel ID kept offline], handle @AIfrontline-r5y. Google account: [Google account kept offline].
- "AI Frontiers" (Tolan's name for it) is the same channel — confirmed by Paula Dec 29.
- Concept: a high-tech channel all about AI, aimed at the general public — not researchers, experts, or developers. Short, accessible content for everyday people who want to understand AI.
- Narration voice: Aria, [voice ID kept offline], for both Chinese and English. Speaks as Paula herself, first person ("I"), directly to the viewer ("you"). Public-facing, never framed as a personal briefing to Paula.

## Global rules

1. **Two language versions for ALL content.** Every video gets an English version and a Chinese version — identical content, two languages.
2. **Saved script documents for ALL content.** Every video produces two outputs: (1) the video itself, (2) the written, editable script document, kept so Paula can edit and update it later.
3. **NotebookLM upload.** Each script document is uploaded to Google NotebookLM automatically as part of the workflow. STATUS Dec 29: PENDING — Paula will give Muse permission to access Google NotebookLM. Do not attempt the upload until she does.

## Playlists (first four confirmed)

- **Daily AI News** — already running since Dec 27, 2026. 5-minute daily news about what's happening at the frontiers of the AI world. Chinese full + Short at 10:00 a.m., English full + Short at 10:30 a.m. No deep diving.
- **AI Deep Dive** — deeper exploration: how-to steps, scientific explanations, AI before/now/future, how to build agents, how to manage AI. Auto-generated daily, driven by the Daily AI News (see below).
- **Book Club** — AI book reviews and discussions: scientific research papers, AI books, scientific books.
- **How-Tos** — practical step-by-step tutorials for the general public on using AI tools. First topic: a step-by-step guide on how to set up GitHub and use swappable AI agents with it (your content stays in GitHub while you switch agents). This ties to the Build GitHub Personal OS goal (starts Jan 2027).

Additional playlist ideas — Paula still deciding: **My Life in Tech** (personal stories from her 40+ years in computer technology: DBA, engineer, developer), **AI in Real Life** (AI in hospitals, schools, phones, grocery stores), **Try It Yourself** (short practical videos: use ChatGPT to plan a grocery list, write holiday cards).

## AI Deep Dive — the settled design (Paula, Dec 29)

- **Source 1 — auto-generated from Daily AI News.** Each topic in that day's news *could* be a deep dive, but that would be too many videos. Rule: pick only the **most important ONE topic** from the day's news **that has not been deep-dived before**, for that day's deep dive video. Keep a done-list so topics are never repeated: `hidden_files/deep-dive-topics-done.md`.
- **Source 2 — Paula-assigned topics.** Paula can assign a deep dive on a specific topic. **First assigned topic: AI Genesis** — the full history of AI: the great-grandfathers who first had the ideas, how the idea started, how it evolved through the years, what it looks like now, and what it could look like in the future. AI Genesis lives inside the AI Deep Dive playlist, not a separate playlist.
- **Two versions per deep dive topic** (both sources):
  1. **Long version** — about 20, 30, or 60 minutes, depending on the complexity of the topic.
  2. **Short version** — 1 minute.
- Each version gets a Chinese version and an English version.
- **Scale:** 1 topic × 2 versions × 2 languages = 4 deep dive videos per day. Plus the daily news (4 videos/day: 2 long, 2 short) = **8 videos per day total: 4 long, 4 short.** (Currently, before deep dives: 4 per day, 2 long + 2 short.)
- Schedule: daily deep dive job runs ~12:00 p.m., after both news sets are published. Cron: `daily-ai-deep-dive`.

## Second channel — ON HOLD

Paula's second YouTube channel (autobiography and daily journal in animated video form, like a novel based on a true story) is **on hold — just an idea for now**. No work, no jobs, no channel creation until she says so. Notes for later, not action:

- Channel name TBD.
- Anonymization: mask Paula's real name, every family member's and friend's name with a different fictional name, mask all locations so nobody can identify who she is or where she is. Everything fake but based on true events.
- Two content types: (1) PRIVATE daily journal — daily animated videos about her life, mostly elder care for her mother; private by default, Paula can manually make a video public case-by-case; the raw material for future books. (2) PUBLIC book content — HELD UPON NOTHING, Sui Yougu （死荫的幽谷）, future books; discussions, buy links, animated book movies.
- Workflow per episode (when built): anime video + editable script + NotebookLM upload + YouTube upload as PRIVATE; Paula reviews; only after her approval does she manually make it public.
- Pipeline idea: Paula talks to Muse directly (primary content source); Tolan is secondary input, filtered and sent to Muse via nightly transcripts; Muse combines everything.
- Bot allocation: the 8-bot Grok setup was deliberate, not a mistake — one bot runs daily life, other bots handle YouTube channels, one bot per channel/task; Muse runs one channel, Grok runs another, splitting load so neither burns quota. Grok's quota drains fast with multiple background bots, so it must be used wisely.

## Differentiation & monetization survival (added Dec 29, 2026)
YouTube is demonetizing faceless channels under "generic/repetitive" labels (Arnas St video, shared by Paula Dec 29: http://www.youtube.com/watch?v=SJtwj_OwU-A). AIfrontline is faceless, AI-narrated, templated, and pipeline-produced — that matches 3 of the 5 failure patterns, so differentiation is a survival issue, not just style. What protects the channel: the content is genuinely Paula's (her research, first-person voice, sourced scripts, varied topics); real-human moving footage instead of still cards (Part 1 v2 rebuild, underway Dec 29); and the audit trail — a saved editable script for EVERY video, plus version history in GitHub (the Personal OS). Watch: the daily auto-publish with zero human review is the riskiest pattern. Vary formats so days don't look cloned. The 64-channel counts in the video are directional anecdotes, not audited data — but the policy direction (mass-produced, repetitive content gets punished) is real.

## The less-effort human-touch playbook (added Dec 29, 2026 — Paula asked: how to prevent looking AI, promote educational and meaningful, with less effort)
Already doing — keep: saved script for every video (the audit trail); sources in every description; first-person narration with her own experience; real-human moving footage (Part 1 v2 rebuild underway).
Add, almost no effort from Paula:
1. One personal line in every video — one sentence in her own words about why this topic matters to her or what she got wrong before. It comes from her daily talk (she already tells Muse/Tolan these things); the video job pulls one line in. Effort for her: zero.
2. Vary the shape — don't let every briefing open the same way. Rotate openings: a question, a story, a number, a "what I got wrong." Written into the video jobs' instructions, automatic.
3. Show the work on screen — sources and a "how I checked this" line inside the video, not just the description.
4. Channel About line — add one sentence to the description she pastes herself: "Every script starts from my own reading — I choose the stories, I check the sources."
5. GitHub as the receipt drawer — every script + production note committed automatically (starts with the January GitHub setup; also serves the Personal OS goal).
One bigger lever, only if she wants it: her real voice or face, sparingly — the single strongest proof no AI channel can fake. E.g. record just the Shorts (under a minute, one take on her phone) in her own voice, or a 30-second on-camera hello once a week for the deep dives. The channel works without it; her call.
What NOT to do: don't add more volume — 8 videos a day already looks industrial; the defense is that each is researched and different (if anything gets cut, cut a Short before a deep dive). Don't let the pipeline publish without her eyes on it — a 30-second look before publish is the cheapest insurance. Don't use generic AI thumbnails or clickbait titles (v2 footage-frame thumbnails fix this).
