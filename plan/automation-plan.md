# AI Frontline: recommended automated video setup (revised Dec 30, 2026)

Prepared by COO for Paula. Revised after review. Built to keep running after Grok Bot ends on Jan 16, 2027.

## The decision

**Keep the scripts and production notes in one private GitHub repo. A small rented server (about $5 a month) runs the pipeline on a schedule. It gathers news from licensed RSS feeds, drafts scripts with the free Gemini API using only Paula's own recorded opinions, narrates in a clone of her voice with ElevenLabs, builds the videos with the existing ffmpeg pipeline and footage from the Pixabay API, and uploads them to YouTube as Private. Paula watches and presses Publish.**

Changes from the first version:
- Cadence drops from about 112 to about 39 uploads a month, with her real opinions as the input.
- GitHub Actions is no longer the renderer, because GitHub's terms restrict Actions to work tied to a software project.
- ElevenLabs replaces Fish Audio for the voice, because it fits the lower volume and has stronger evidence for natural speech.
- News comes from RSS feeds, not Gemini search grounding.

## Cadence: about 39 uploads a month

| Series | Schedule | Uploads a month |
|---|---|---|
| AI Frontline Weekly, 8–10 min news and opinion | 1 English + 1 Chinese, once a week | about 9 |
| Deep Dive, 10–14 min | 1 topic a week, English + Chinese | about 9 |
| Short, under 60 s, cut from the weekly or the deep dive | 2 a week per language | about 17 |
| Book Club or How-To | 2 a month, English + Chinese | about 4 |
| **Total** | | **about 39** |

That is 9 + 9 + 17 + 4 = **about 39 uploads a month**, down from about 240 in the current 8-a-day plan and from 112 in the first version. The daily 5-minute news becomes one weekly episode built around what Paula thinks mattered that week. Fewer, more personal videos is what a 7-subscriber channel can sustain, and it moves away from the volume pattern YouTube calls mass-produced.

## How Paula's real opinions get into every script, with the least effort

- **Once a week, one voice note of 3–5 minutes.** She talks, in Chinese or English, about the AI stories that caught her attention and what she thinks, including anything from her 40+ years in tech. She can record it in her phone's voice recorder or say it to Muse while Muse is available.
- The recording is transcribed automatically (ElevenLabs speech-to-text, about 330 credits a minute, so about 1,500 credits a month). The transcript is saved in the private repo as that week's opinion file.
- Every script that week may use her opinions **only as quotes or close paraphrases of that transcript**, with the transcript line kept beside the script line. Where she said nothing about a topic, the script reports the sourced facts and does not add a personal view.
- **The model never invents her experiences, memories, or opinions.** A check step compares each first-person sentence in the script against the transcript and flags any that do not match, before rendering.
- Until Jan 16, Muse's daily recaps can add to the opinion file, but only with things Paula actually said.

## What Paula does each week

| Task | Minutes a week |
|---|---|
| Record the weekly voice note | 5 |
| Review and publish the weekly episode and deep dive: watch the Chinese versions, spot-check the English, check titles and thumbnails | 40 |
| Review the Shorts (about 4 a week, under a minute each) | 6 |
| Review Book Club or How-To, every other week | 8 |
| Reply to comments in her own words | 10 |
| **Total** | **about 70 minutes a week** |

## Monthly cost

| Item | Cost |
|---|---|
| GitHub Free, private repo for scripts and notes | $0 |
| Small Linux server to run the pipeline (for example a Hetzner or DigitalOcean basic instance) | about $4–6 |
| Gemini API free tier, script drafting | $0 |
| RSS news feeds | $0 |
| Pixabay API footage | $0 |
| ElevenLabs Creator, 121,000 credits | $22 ($11 first month) |
| YouTube Data API | $0 |
| **Total** | **about $27 a month** |

Voice volume at this cadence, from today's real scripts (English 12-minute script about 11,400 characters; Chinese about 4,000):
- Weekly episode, about 8 min: English about 7,600, Chinese about 2,300 characters.
- Deep dive: English about 11,400, Chinese about 4,000.
- Short: English about 900, Chinese about 320.
- Book Club or How-To: English about 10,000, Chinese about 3,900.
- Per month: English about 110,000 characters, Chinese about 38,000, total about 148,000 characters, plus about 10% for retakes: about 163,000.

ElevenLabs charges 1 credit per character on its best models, and **0.5 credit through the API on Flash/Turbo models**. At half price, about 163,000 characters use about 82,000 credits, inside Creator's 121,000. At full price it would need Pro at $99. Starter (30,000 credits, $6) is too small even at half price.

Fish Audio would cost about $3 a month at this volume ($15 per million UTF-8 bytes; Chinese characters are 3 bytes). It stays the fallback. It is not the choice because the public listening rankings below put ElevenLabs ahead, and the saving is about $19 a month against the risk of a less natural voice, which is the thing Paula dislikes most.

## News sources

- **Gemini search grounding is not free on the current Flash models.** Google's pricing page lists Grounding with Google Search as "Not available" on the free tier for Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite and 3.1 Flash-Lite. On paid tiers it includes 5,000 free search queries a month. Only the older Gemini 2.5 Flash-Lite lists free grounding, up to 500 requests a day. The free tier's terms also say content is used to improve Google's products.
- **Use RSS feeds instead, at $0.** Feeds published by the source for readers: Google's AI blog, OpenAI news, Microsoft, NVIDIA, MIT News, arXiv cs.AI, and major tech outlets' AI feeds. The pipeline reads headlines, summaries and links, and Gemini drafts from those texts with the link kept for every claim.
- Copyright: headlines and short summaries used as facts, rewritten in Paula's words, with the source named on screen and in the description. No copied article text, and no article images unless the license allows it.
- Google News RSS is not used; the pipeline reads the publishers' own feeds.

## Footage

- **Pixabay API**: free, 100 requests a minute, cache results 24 hours, video_type=film to prefer real footage. Pexels has paused new API keys.
- Real public-domain historical photos (Wikimedia Commons, Library of Congress) for people like Turing, as in today's corrected videos.
- Paula's own screen recordings for How-Tos.
- No scraping of Mixkit or Coverr: today's check found AI-generated and premium clips among them.

## Where it runs, and GitHub's terms

GitHub's terms for Actions say that on GitHub-hosted runners, Actions may not be used for "any other activity unrelated to the production, testing, deployment, or publication of the software project associated with the repository." A daily video factory is outside that, and GitHub may stop such jobs. So:
- The **private GitHub repo** stores scripts, opinion transcripts, sources, credits and the pipeline code, with full history. That is the saved script record the channel plan requires.
- A **small rented Linux server** (about $5 a month) checks the repo on a schedule, renders, and uploads. It does not depend on Grok or on Paula's computer being on.
- Private-repo Actions minutes (2,000 a month) are therefore not a constraint.

## Getting scripts into GitHub automatically

- Use Paula's existing GitHub account (paula-chen). Create one private repo and a fine-grained access token limited to that repo.
- **It is not verified that Muse can commit to GitHub**, so the plan does not rely on it.
- The server does the committing: it writes each drafted script, the opinion transcript and the sources into the repo using the token, stored only on the server.
- Paula's weekly voice note reaches the server through a Google Drive folder she drops the recording into, or by email to a dedicated address the server reads. Both are free.

## YouTube connection details

- **Refresh tokens:** Google says that for an External app in Testing, "Authorizations by a test user will expire seven days from the time of consent," refresh tokens included. **Fix:** in Google Auth Platform, under Audience, set Publishing status to **In production**, then authorize once more and save the new refresh token. A personal app used only by Paula does not need Google's verification to do this; she clicks through the "unverified app" warning once.
- **Private uploads:** since Nov 2, 2026, API uploads from unverified projects are no longer locked to private, and an upload with no privacy setting defaults to public. The job must set privacy to private explicitly and read it back to confirm.
- **Custom thumbnails:** YouTube says custom thumbnails can be uploaded "if your account is verified" (phone verification). The API accepts JPEG or PNG up to 50 MB, and for Shorts only after processing finishes. Paula verifies her channel once; thumbnails are frames from real footage with a short title.

## Voice choice and privacy

- **Fish Audio privacy:** Fish Audio's cloning docs say that voices created through the API default to private, and "The API does not publish voices: a model created with public is stored as private." Publishing to its public library happens only from the web app.
- **Fish Audio minimum:** the API is pay as you go "with no monthly minimum." A minimum single top-up amount is not stated on its pricing pages.
- **Mandarin quality evidence:** a December 2026 review of the blind-listening leaderboards (Artificial Analysis Speech Arena, which includes Mandarin) reports Alibaba Qwen at #1, ElevenLabs v4 and v4 Turbo after a September 2026 rewrite with "convincing regional accents," and ByteDance Seed-TTS as very strong for Mandarin. Fish Audio is described as split between a fast model and a newer expressive one, without a top ranking. This is not a clone-specific Mandarin test, so Paula listens to one Chinese sample of her ElevenLabs clone before full production.
- ElevenLabs paid plans include a commercial license and instant voice cloning (Starter and up).

## YouTube policy

- Since July 15, 2025, YouTube's "inauthentic content" policy (formerly "repetitious content") makes content that is "mass-produced, generic, repetitive" ineligible for monetization, including "AI-generated content made with generic or unoriginal templates giving the impression of mass production without adding the creator's original, authentic insights or perspective."
- This plan answers that with Paula's own weekly opinions in every script, a lower cadence, distinct topics, sources on screen, and real footage.
- Disclosure: YouTube lists "Cloning one's own voice to create voice overs or dubs" as not requiring disclosure. No avatar is used.
- Nothing goes public until Paula presses Publish.

## One channel or two languages

YouTube's own guidance, "Pick a strategy for reaching global audiences," says one channel with videos in multiple languages "consolidates your viewership and subscribers," but warns that mixed-language posts, comments and feeds "may be confusing." It says separate channels help "for languages with varied alphabets or search terms," which describes Chinese and English, but each channel "will need ongoing maintenance."

**Decision: one channel now, with separate English and Chinese sections and playlists on the channel page, as YouTube suggests for one-channel multilingual use.** With 7 subscribers, splitting would leave two channels with almost no audience, and Paula would have two channels to manage. Revisit only when the channel has a steady audience in both languages. Multi-language audio tracks are not used: the dub must be roughly the same length as the video, and the Chinese cuts run longer (14:02 vs 12:13 for the Turing video), and the on-screen text is in one language.

## Three growth tactics

1. **Language sections and playlists.** Put English and 中文 playlists in separate channel sections so each viewer sees their language first. This is YouTube's own suggestion for a multilingual single channel.
2. **Shorts that lead to the long video.** Use YouTube's Related Video link on each Short to point to the full video in the same language, so Shorts discovery feeds the long videos.
3. **Her opinion as the hook.** Start each weekly episode with Paula's own view from the voice note ("This week, the story that surprised me was…"). It is the part viewers cannot get from a generic AI news channel, and it gives a reason to come back next week.

## This week (Dec 30, 2026 – Jan 5, 2027)

1. Paula keeps uploading today's finished videos herself.
2. Create one private repo in the existing GitHub account.
3. Paula records one 3–5 minute voice note on this week's AI news, as the first opinion file.
4. ElevenLabs: Creator is $11 for the first month. Make one Chinese sample of her cloned voice for her to approve.
5. Before Jan 16, build the pipeline on the small server and run one Chinese weekly episode end to end as a private upload.

Nothing has been bought, signed up for, or sent.

## Sources

- YouTube monetization policies (inauthentic content): https://support.google.com/youtube/answer/1311392
- YouTube disclosing GenAI content: https://support.google.com/youtube/answer/14328491
- YouTube global audience strategies: https://support.google.com/youtube/answer/6070467
- YouTube multi-language audio: https://support.google.com/youtube/answer/13338784
- YouTube custom thumbnails (verified account): https://support.google.com/youtube/answer/72431
- YouTube thumbnails.set: https://developers.google.com/youtube/v3/docs/thumbnails/set
- YouTube Data API revision history (Nov 2, 2026): https://developers.google.com/youtube/v3/revision_history
- Google OAuth publishing status and 7-day expiry: https://support.google.com/cloud/answer/15549945
- Gemini API pricing (grounding by tier): https://ai.google.dev/gemini-api/docs/pricing
- Google News RSS terms: https://apis.io/api-terms/google-news/google-news-terms-of-service/
- Pixabay API: https://pixabay.com/api/docs/
- GitHub terms for Actions: https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- Fish Audio voice cloning visibility: https://docs.fish.audio/features/voice-cloning
- Fish Audio API pricing: https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits
- ElevenLabs pricing: https://elevenlabs.io/pricing
- TTS leaderboard review, Dec 2026: https://hearem.cc/en/blog/frontier-tts-models-ranking-2026/
- TechSmith AI voices and avatars study: https://www.techsmith.com/blog/ai-voices-avatars-in-training-videos/
