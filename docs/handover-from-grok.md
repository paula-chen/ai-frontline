# AI Frontline production handover (from Grok)

Written Jan 1, 2027 (ET) for anyone, including ChatGPT, who needs to reproduce the AI Frontline YouTube workflow without Grok. Every statement below comes from files on the production computer, the repo `paula-chen/ai-frontline`, or the production chat log. Nothing here was pushed to GitHub.

## Status labels

- **VERIFIED**: the step ran and produced a published or approved result. The file, script, or log is cited.
- **PLANNED**: described or designed, but never run.
- **EXPERIMENTAL**: tried, and the result was partial, rejected, or abandoned. What happened is stated.

A label applies to the paragraph or bullet it starts. Anything not labeled is background.

## Public-repo rule for IDs

The `ai-frontline` repo is public. This document and the copied tools therefore contain **no HeyGen avatar, twin, or voice IDs and no account details**. They use placeholders:

| Placeholder | Meaning |
|---|---|
| `HEYGEN_AVATAR_EN` | Photo avatar used for English narration |
| `HEYGEN_AVATAR_ZH` | Photo avatar used for Chinese narration |
| `HEYGEN_VOICE_EN` | HeyGen English voice clone |
| `HEYGEN_VOICE_ZH` | HeyGen Chinese voice clone |
| `HEYGEN_VOICE_ALT` | A second HeyGen voice clone on the same account, not used in the saved year-review requests |
| `HEYGEN_AVATAR_GROUP` | Avatar group that holds the two photo avatars |
| `HEYGEN_TWIN_LANDSCAPE`, `HEYGEN_TWIN_PORTRAIT` | Older digital-twin looks, no longer available (see section 2) |

Read the real values from environment variables of the same names, or from a local config file that is **not committed** (for example `config/ai-frontline-ids.local.json`, added to `.gitignore`). The real values are kept in Paula's private my-life-os repo, `config/ai-frontline-ids.md`. API keys stay in the provider dashboards and in environment variables, never in either repo.

---

## 1. Overview

**VERIFIED.** Channel: AI Frontline, handle `@AIfrontline-r5y`, channel id `UCs6SGHdj71_ufnhKbE6LrLw` (recorded in `channel-plan.md`; published titles and channel confirmed by YouTube oEmbed on Jan 1, 2027).

**VERIFIED.** The Google account that owns AI Frontline also holds three other channels. On Dec 31, 2026 at 10:02 PM ET the upload session opened a different, empty channel first. The chat log at that time says the account "has four channels" and that the upload continued only after switching to AI Frontline. **Always switch to AI Frontline before uploading or editing.**

**VERIFIED.** Formats produced for the 2026 review and 2027 predictions, each in English (EN) and Chinese (ZH):

| Format | Size | Example |
|---|---|---|
| Long video, 2026 review v2 | 1920x1080 | EN 17:21, ZH 16:36 |
| Standalone 2027 predictions video | 1920x1080 | EN 3:08, ZH 3:00 |
| Shorts | 1080x1920 | 2026 series: 10 EN + 10 ZH; 2027: 4 EN + 4 ZH |

Published links: `year-review-2026/PUBLISHED.md` (section 14).

**VERIFIED** as written rules (`docs/video-workflow.md`, recorded Jan 1, 2027):

1. Build the long video first, then cut the Shorts from it.
2. For every new project, give Paula the script and wait until she approves it before generating any video. Never generate video until she clearly says to.
3. Do not render, batch-produce, or redo videos without her OK. Do not redo finished videos; apply fixes only to new ones. Do not spend quota on a separate test video.
4. Nothing is uploaded or published without Paula's review and approval.
5. Every video has an English and a Chinese version.
6. Once a Short is approved, its other-language version may be made automatically.

History note: the 2026 review Shorts were made first, one episode at a time, and the long video was assembled from them. The "long video first" rule was set on Jan 1, 2027, after that series. The 2027 Shorts were cut from the approved 2027 video (section 6).

## 2. Assets and IDs

**VERIFIED** (HeyGen account read on Jan 1, 2027, and the saved request records `year-review-2026/build/heygen-*.json`, which are not in the repo):

- Current production avatars are two private **photo avatars** in one group (`HEYGEN_AVATAR_GROUP`):
  - `HEYGEN_AVATAR_EN`: "Paula in a professional blazer", portrait, used with `HEYGEN_VOICE_EN`.
  - `HEYGEN_AVATAR_ZH`: "Paula in a patterned scarf", portrait, used with `HEYGEN_VOICE_ZH`.
- Voices on the account are HeyGen instant voice clones: `HEYGEN_VOICE_EN` (English), `HEYGEN_VOICE_ZH` (Chinese), and `HEYGEN_VOICE_ALT`. Every saved year-review request uses either `HEYGEN_VOICE_EN` or `HEYGEN_VOICE_ZH`.
- Plan: **Pro**. Premium credits remaining on Jan 1, 2027: 167. The reset time reported by HeyGen is 2027-02-01 00:38 UTC, which is **Jan 31, 2027, 7:38 PM ET**. Chat on Dec 31 at 8:10 PM ET also said the Pro credits reset Feb 1.

**EXPERIMENTAL.** Two digital-twin looks (`HEYGEN_TWIN_LANDSCAPE`, `HEYGEN_TWIN_PORTRAIT`) were created on Dec 30, 2026 from Paula's own footage. Looking them up on Jan 1, 2027 returned "avatar not found". Paula later kept only her two best avatars, the photo avatars above. Treat the twins as historical, not as production assets.

**VERIFIED.** Original footage, kept outside the repo in a private folder on the production computer (`/home/box/private/heygen/`):
- `source.mov`: HEVC, 1920x1080, 62.8 s.
- `paula-twin.mp4`: H.264/AAC conversion, 1920x1080, 62.8 s.
- `paula-voice.mp3` and reference audio files.

Do not commit this footage. The same folder holds upload records with signed URLs; do not copy those.

**ElevenLabs clone voice ID: none.** See section 4. Paula does not have an ElevenLabs subscription yet.

**VERIFIED.** Fonts:
- `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc`, face index 2: captions, cards, overlays, and Chinese thumbnail text.
- `/usr/share/fonts/truetype/sand-box/google/Anton/Anton-Regular.ttf`: English thumbnail text.

**VERIFIED.** Thumbnail backgrounds: `year-review-2026/build/thumbnail-backgrounds/2026.jpg` and `2027.jpg` (1280x720). They were not in the repo; copies are included in this handover at the same repo path. The repo `.gitignore` ignores `*.jpg` except `year-review-2026/thumbnails/*.jpg`, so add an exception if they should be committed.

Brand colors used throughout: yellow (255,226,20), near-black (8,8,12), navy (7,13,34).

## 3. HeyGen avatar workflow as actually run

**VERIFIED.** All avatar narration for the year-review series was rendered by HeyGen, with HeyGen's own voice clones speaking the script. The saved requests show the voice engine `heygen_voice`, model `heygen-voice-1`.

Request shape, copied from `build/heygen-short-en-04.json` with the IDs replaced by placeholders:

```json
{
  "avatarId": "HEYGEN_AVATAR_EN",
  "voiceId": "HEYGEN_VOICE_EN",
  "title": "AI Frontline Short 04 English",
  "resolution": "1080p",
  "aspectRatio": "9:16",
  "outputFormat": "mp4",
  "engine": { "type": "heygen-avatar-6-turbo" },
  "serviceTier": "default",
  "voiceSettings": {
    "speed": 1,
    "engine_settings": { "engine_type": "heygen_voice", "model": "heygen-voice-1" }
  },
  "script": "<approved narration text>"
}
```

The Chinese renders use `HEYGEN_AVATAR_ZH` and `HEYGEN_VOICE_ZH` with the same settings.

The create response, as saved:

```json
{
  "video_id": "<id>",
  "status": "waiting",
  "output_format": "mp4",
  "service_tier": "default",
  "resolution": "1080p",
  "library_items": [{ "item_id": "<library item>", "output_id": "<video id>" }]
}
```

The response also carries a note that a redo can be sent as a new version by passing the library `item_id` as `revision_of_item_id`. Each record also stores `credits_before`, the credit balance read just before the request.

**VERIFIED.** Aspect ratio: every saved year-review avatar render is **9:16, 1080x1920** (checked with ffprobe on `part1.mp4`, `ep11-*-raw.mp4`, and all `short-*-raw.mp4`). The 16:9 long videos were assembled locally from these portrait renders; HeyGen was never asked for a landscape render in this series. The early test on Dec 31 at about 10:00 AM ET (`year-review-2026/test/heygen-test.mp4`) is 1280x720, 32 s.

Note: `year-review-2026/build/README.md` says "landscape 16:9". That note is from early Dec 31 and does not match the renders. Follow the request records.

**Polling and download: not recorded.** No script or log on the computer shows how render status was polled or how the finished MP4 was downloaded. The raw files are saved as `*-raw.mp4` next to the finished Shorts. A builder should use HeyGen's documented "get video" call, poll until `completed`, and download the returned video URL, then check the result with ffprobe. Treat that procedure as **PLANNED** until it has been run.

Render time: usually a few minutes. English Short 3 took about 23 minutes (chat, Dec 31, 8:22 PM ET: "HeyGen took 23 minutes on this one").

### Credit cost observed

**VERIFIED** where a balance was recorded before and after one render:

| Render | Length | Credits | Rate |
|---|---|---|---|
| English Short 3 | 85.3 s | 29 (1000 → 971) | about 20 per minute |
| English Short 4 | 87.3 s | 29 (971 → 942) | about 20 per minute |
| Chinese Short 1 remake | 52.2 s | 18 (466 → 448) | about 21 per minute |
| Chinese Part 1 of the long video plus the first Chinese Short | 370 s + 34 s | 134 together (600 → 466) | about 20 per minute |

Later snapshots were taken while several renders were in flight, so they cannot be split per video. Plan on **about 20 credits per finished minute** of avatar video at 1080p with this engine. One unrelated 27.8 s "Avatar Video" on Jan 1 used 18 credits (about 39 per minute); it is not part of the published set and the difference is unexplained.

Credit history that matters for planning:
- The account was on Creator (600 credits) until the evening of Dec 31, then upgraded to Pro (1,000 credits).
- Dec 31, 9:57 PM ET: 185 credits left after all year-review renders.
- Jan 1, 2027: 167 credits left.

### Known HeyGen-related failures

- **EXPERIMENTAL.** Dec 31, about 8:35 PM ET: renders for several English episodes were sent before Paula approved those scripts, and some were sent after she said to stop. About 175 credits were spent on renders that then needed script changes. Fix: render only after the last note on a script, and only after approval.
- **EXPERIMENTAL.** English Short 5 was rendered twice because the first render lacked an explanation line (`heygen-short-en-05-v2.json` note). English Shorts 6, 7 and 8 also have v2/v3 records. Each redo costs credits again.
- The rebuilds after 10:25 PM ET (long v2, 2027 standalone, 2027 Shorts) reused existing renders and spent **0** HeyGen credits.

## 4. ElevenLabs voice workflow

**PLANNED. Subscription decision pending for Jan 2, 2027.** Paula does not have an ElevenLabs subscription yet.

**VERIFIED from the files:** no production script calls ElevenLabs. A search of the project folders for "elevenlabs" finds only plan documents (`AI-Frontline-automation-plan.md`, `automation-recommendation.md`) and a note at the top of the locked script drafts saying an ElevenLabs clone voice "already exists". That note is not supported by the production files.

What narration actually used:
- **Year-review series (Dec 31, 2026, all published 2026 review and 2027 videos and Shorts): HeyGen voice clones**, spoken by the HeyGen avatar renders (`voiceSettings.engine_settings.engine_type = "heygen_voice"`). The later long videos, the 2027 standalone videos and the 2027 Shorts reuse that same HeyGen narration audio.
- **Earlier Dec 30 videos (AI Genesis, book club, deep dives, how-to): edge-tts**, a generic text-to-speech voice, in scripts such as `genesis-en/synth.py` and `deep-dive/synth_tts.py`. Kokoro was tested locally (`/workspace/ai-genesis/voice-tests/test.py`) but is not the narration of the published year-review videos. `assemble.py` only lists the Kokoro virtual environment as a fallback place to find a Python that can run Whisper.

If ElevenLabs is adopted later, the planned use (from the automation plan) is narration over screenshots, cards and stock footage, which avoids HeyGen credits. That has not been run. No ElevenLabs voice ID exists to record.

## 5. Long-form assembly: 2026 review v2

**VERIFIED.** Outputs: `build/long-en-2026-review-v2.mp4` (1920x1080, 1040.7 s) and `build/long-zh-2026-review-v2.mp4` (1920x1080, 996.4 s). Both were approved by Paula on Dec 31 at 11:16 PM ET and published as Public by 11:20 PM ET.

**EXPERIMENTAL, rejected.** The first long videos, `build/long-*-2026-review.mp4` (about 21:47 and 21:53 long), were built by `build_long.py`, which placed the 9:16 Shorts centered on a branded background. Paula said the picture was small and looked bad. They were set to Private. Do not reuse `build_long.py` for long videos.

### Design (locked)

`year-review-2026/final-locked.md`, section 5: the avatar appears only at the opening, at transitions, in the two opinion passages and at the ending, about 17% of the running time and never over 30%. Everything else is full-screen news screenshots, number cards, key-point cards and real footage, with a small source label (outlet and date) in a corner. Only chapter names, key facts and sources go on screen. The later workflow rule says the avatar is on screen about 20% of the long video, and long videos are built full-screen 16:9.

Measured on v2 (`fix-selfref/after-render.log`):

| | Duration | Avatar seconds | Avatar share | Longest stretch without avatar |
|---|---|---|---|---|
| EN | 1040.7 s | 187.0 s | 17.97% | 64.0 s |
| ZH | 996.4 s | 182.7 s | 18.33% | 63.0 s |

Screen time by visual type, EN: points cards 219.2 s, avatar 187.0 s, stock footage 184.8 s, screenshots 127.5 s, title cards 124.1 s, compare cards 108.7 s, number cards 64.9 s, timeline 20.7 s, bar 3.7 s.

### How v2 was built

**VERIFIED.** Scripts are in `year-review-2026/fix-selfref/` (in the repo except where noted).

1. **Inputs.** `match.py` `clips()` finds, for each language, episodes 1–10 as the finished Short `short-<lang>-NN-*.mp4`, its HeyGen raw render `*-raw.mp4`, and its `.srt`; episode 11 is `ep11-<lang>-raw.mp4`, `ep11-<lang>-2027.mp4` and its `.srt`. Episode audio comes from `build/long-<lang>-parts/audio-NN.wav` (48 kHz, 16-bit stereo). The `.srt` files and media are not in the repo (`.gitignore` ignores `*.srt`, `*.wav`, and video is not committed).
2. **Visual plan.** `spec.py` lists, per episode, the shots with separate EN and ZH start times. Shot kinds: `avatar`, `screen` (source screenshot), `stock`, `card`, `number`, `compare`, `timeline`, `points`, `bar`.
3. **Timeline.** `timeline.py` `build()` turns the plan into shots, drops shots whose screenshot is missing and uses the fallback card from `available-screens.json`, lengthens avatar shots that are too short (closing avatar at least 160 frames, other avatar shots at least 90 frames), and removes non-avatar shots shorter than 66 frames. It writes `timeline-<lang>.json`.
4. **Self-reference cut.** In episode 11 the spoken line about working in technology for over 40 years is removed: `CUT` frames EN (3812, 4030), ZH (3716, 3925). Captions containing that line are dropped and later caption times are shifted. Audio is cut with a 60 ms crossfade (`render.py` `cut_audio`).
5. **Avatar shots in 16:9.** The portrait render is cropped to head and shoulders (`CROP` EN (1080, 740, 0, 92), ZH (1080, 740, 0, 64)), scaled to full height, and the sides are filled with a mirrored, blurred copy of the frame, blended with a feathered mask (`avatar-mask.png`). See `render.py`.
6. **Graphics.** `graphics.py` draws cards, number cards, compare cards, timelines, point cards, screenshot frames (with the site name in a browser-style bar), the yellow chapter badge at top left, the "AI Frontline" badge at top right, and the source label (outlet and date) at top left. Background: the thumbnail background, blurred and darkened, with a yellow top bar.
7. **Screenshots.** Headless Google Chrome driven over the DevTools protocol: `capture.js`, then `recapture.js` and `retry3.js` for pages that failed. These three scripts and `sources.json`, `stock.json`, `available-screens.json` were not in the repo; copies are in this handover. Where a site blocked capture, a labeled card with the source was used instead.
8. **Stock footage.** Mixkit free stock video (`download_stock.py`, `get_stock.py`, `stock.json`). License recorded as Mixkit videoFree in `credits.csv`.
9. **Captions.** Burned in with ASS. Style: Noto Sans CJK SC, size 64, white text, dark outline 3.5, bottom center, PlayRes 1920x1080 (`render.py` `ASS_HEAD`).
10. **Episode finish.** Shots are concatenated as video only and the episode's PCM narration is muxed once (`render.py` `finish_episode`).
11. **Whole video.** `mux_continuous.py` joins only the video streams of the episodes, writes one continuous WAV of all episode narration, and encodes the audio once. Comment in the script: "Join only the video streams; encode the original PCM narration once." Before this remux, the output had a video `start_time` of 0.021029 s; after it, 0.000000 s (`after-render.log` vs `verify.log`).
12. **Patch and checks.** `after_render.sh` waits for the main render, runs `apply_patch.py`, `credits.py`, `verify.py`, then a Whisper re-transcription, and prints `ALL_VERIFIED`. It waits on a hard-coded process id and uses absolute paths, so treat it as a record of what ran, not a reusable command.

### Encode settings

**VERIFIED** (`render.py`):

```
MID:   -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 -fps_mode cfr -video_track_timescale 15360 -threads 2
FINAL: -c:v libx264 -preset veryfast -crf 20 -profile:v high -level:v 4.1 -pix_fmt yuv420p -r 30 -fps_mode cfr -video_track_timescale 15360 -threads 2
Audio: -c:a aac -b:a 192k -ar 48000 -ac 2, -movflags +faststart
```

The older `assemble.py` uses level 4.0 instead of 4.1. All checked outputs have the `moov` atom before `mdat` (faststart).

### Credits file

**VERIFIED.** `build/credits.csv`: 319 rows. Columns: `video, episode, start, end, type, title, provider, url, license, notes`. Types: card 50, source screenshot 40, number 26, compare 34, stock footage 81, points 70, source excerpt image 8, timeline 8, bar 2. Screenshot rows say the copyright remains with the publisher.

### Verification of v2

**VERIFIED** (`fix-selfref/verification.json`, `verify.log`, `after-render.log`):
- Duration equals the expected duration; 1920x1080; 30 fps; start time 0.
- Audio sync correlation per episode about 0.9992 to 0.9998.
- `caption_violations`: none (checks caption length, overlap, and personal references).
- Whisper re-transcription of the cut passage shows the self-reference line is gone.
- `after-render.log` ends with `ALL_VERIFIED`.
- Preview frames `build/preview-long-en-1..4.jpg` show the avatar close-up with chapter badge, a number card, a source screenshot, and stock footage.

## 6. Shorts production

### 2026 review Shorts

**VERIFIED.** Each 2026 Short is one HeyGen portrait render (9:16, 1080x1920) with overlays and burned-in captions added locally. Scripts: `build/render_short_en_03.py` … `render_short_en_10.py`, `render_short_zh_01.py`, `render_short_zh_02.py`, `render_secondlang.py`, `render_ep11.py`, `shorts.py`. English captions are written by hand in each script (`CAPTIONS=[...]`) and aligned to Whisper small word timestamps; the script stops if a caption does not match the narration text. Chinese captions use the Chinese caption logic of `render_short_zh_02.py`.

**VERIFIED.** Safe zone (`build/shorts_safe_layout.py`): all text within x 60–940 and above y 1300 of the 1080x1920 frame. Overlay cards at y 860; captions start at y 1080 (ASS alignment 8, top). Early English Short 3 placed overlays lower (around y 1130), before the safe layout; those Shorts were later redone locally with no new HeyGen credits (chat, Dec 31, 8:55 PM ET).

### 2027 Shorts cut from the 2027 video

**VERIFIED.** `build/make_shorts_2027.py` ("Cut 8 Shorts (4 EN + 4 ZH) from the published vertical 2027 videos. No new rendering of avatar."). Paula approved this on Dec 31 at 11:47 PM ET, and all eight were live by Jan 1, 12:13 AM ET.

- Sources: `build/ep11-en-2027-v2.mp4` and `ep11-zh-2027-v2.mp4`, vertical 1080x1920 (193.5 s and 184.9 s), made by `fix-selfref/portrait.py` from the episode 11 timeline with the self-reference removed. These are vertical versions; the standalone 2027 videos Paula approved are the wide `ep11-*-2027-standalone.mp4` (see below).
- Cut points, in seconds of the source:

| | Intro | Prediction 1 | Prediction 2 | Prediction 3 | Prediction 4 |
|---|---|---|---|---|---|
| EN | 12.28–24.05 | 24.05–49.40 | 49.55–74.55 | 74.55–99.10 | 99.12–119.62 |
| ZH | 11.66–21.86 | 21.86–43.80 | 43.80–70.60 | 70.55–95.30 | 95.30–115.95 |

- Short 1 is one continuous piece, intro plus prediction 1. Shorts 2–4 join the intro and then that prediction.
- Cut points were chosen from Whisper small word timestamps (`shorts-2027/words.py`, faster-whisper small, CPU int8, word timestamps) saved in `shorts-2027/en-full.json` and `zh-full.json`, and from silence ranges in `en-sil.txt` and `zh-sil.txt`. Copies of these four files are in this handover. Example: the EN intro starts at 12.28 s, inside the silence before "On" at 12.46 s.
- Hook card: yellow rounded card, x 60–940, top at y 150, shown for the first 3 s. End card: same style, held for 2 s on a cloned last frame with silent audio. End text EN "FULL VIDEO:" / "AI IN 2027: 4 BOLD PREDICTIONS"; ZH "完整版：2027 AI 四大预测".
- Audio joins use 30 ms fade-in and 40 ms fade-out on each piece.
- Encode: `-c:v libx264 -preset medium -crf 19 -profile:v high -level:v 4.1 -pix_fmt yuv420p -r 30`, AAC 192k 48 kHz, `+faststart`. Outputs are 1080x1920, 32.9–39.1 s, with moov before mdat.
- Check: `shorts-2027/gate/` holds a Whisper transcript and frames for each Short. All eight transcripts begin "On December 30th, 2026, Reuters reported…" or "2026年12月30日，路透社…", so the 2026 series line is absent.

**Not found: an "SRT drift" issue.** No script, log, or chat message on the computer describes SRT captions drifting. The Shorts carry burned-in captions, and the 2027 Shorts have no separate SRT. The related timing facts that are recorded: episode 11 caption times are shifted by the self-reference cut (`timeline.py`), and the long-video remux removed a 0.021 s start offset (section 5). If a drift problem happened, it is not in the saved records.

**Not found: an "iPhone-compatible encode" note.** No file mentions iPhone or a phone playback test. What is recorded is the encode above (H.264 High, yuv420p, AAC 48 kHz, faststart), which is the usual widely compatible MP4 layout. Whether it was tested on an iPhone is unverified.

### 2027 standalone videos

**VERIFIED as files, published file not confirmed from YouTube.** `ep11-*-2027-long-style.mp4` (1920x1080, 23:12) is the wide 2027 video. `ep11-*-2027-standalone.mp4` (1920x1080, EN 187.7 s, ZH 179.7 s, 23:18/23:19) is the version with the "10 biggest AI stories of 2026" line cut, which Paula approved at 11:35 PM ET and which was uploaded at 11:36–11:38 PM ET. The timestamps make the standalone files the likely uploads, but the YouTube duration could not be read to confirm it. No script that produced the standalone cut was found.

## 7. Thumbnails

**VERIFIED** approved thumbnails, in the repo at `year-review-2026/thumbnails/`, all 1280x720 JPEG, no face:

| File | Text |
|---|---|
| `thumb-long-en-v4.jpg` | 10 BIGGEST / AI STORIES 2026 |
| `thumb-long-zh-v3.jpg` | 2026 AI / 十大事件 |
| `thumb-2027-en-v2.jpg` | AI IN 2027 / 4 BIG PREDICTIONS |
| `thumb-2027-zh-v2.jpg` | 2027 AI / 四大预测 |

**VERIFIED** generator: `build/make_thumbnails_v2.py` (and `make_thumbnails.py`). It fits a saved background to 1280x720, darkens the left side, and draws two lines on the left. English uses Anton, Chinese uses Noto Sans CJK Bold. The second line sits on a yellow rounded box. `fix-selfref/thumbs.py` created v2 by removing the Paula badge from `make_thumbnails.py`.

**Gap.** The saved scripts still contain the older text ("2026 AI RECAP", "2027 PREDICTIONS"). The final approved strings were made on Dec 31 between 11:22 and 11:26 PM ET, and no saved script with those exact strings was found. To reproduce them, change the `lines` passed to `make()` and compare against the approved images.

Rules (**VERIFIED** as Paula's rules, `docs/video-workflow.md` and `docs/creator-rules.md`):
- Thumbnail text restates the video's own promise or title in 2–5 words and stands alone as a complete idea. Say what a number counts ("10 BIGGEST AI STORIES 2026", not "TOP 10").
- Never use a bare big number such as 十万 or 一百万 as a hook.
- No avatar or face. Use the image most attractive to viewers.
- Nothing about Paula.

## 8. Metadata

**VERIFIED.** Upload text is stored as pairs in `build/upload-meta/`: `<name>.title.txt` and `<name>.desc.txt`.

Description format, from the saved files:
1. A short summary of what the viewer will see.
2. For long videos, `Chapters:` with `mm:ss` timestamps.
3. `What this means:` (ZH `这说明了什么？`) with 2–3 numbered points.
4. `Sources:` (ZH `资料来源：`), one per line: outlet, date in parentheses, URL. Example: `METR (Nov 20, 2026): https://metr.org/...`. Always a named source and a date.
5. For Shorts, `Full video: <title>: <link>`.
6. Subscribe line, for example "Subscribe to AI Frontline for daily AI news and what it means for you." (ZH "想每天了解 AI 新闻，以及它和你的关系，欢迎订阅 AI Frontline。")
7. 3–5 hashtags. Shorts include `#Shorts` in the description.

Title rules (**VERIFIED** as rules): eye-catching, keyword first, a striking number or contrast, one idea, leave curiosity. Never a plain narrative sentence. Nothing about Paula in titles, descriptions, thumbnails or badges.

## 9. YouTube upload as actually done

**VERIFIED.** Uploads were done in a browser, in YouTube Studio. On Dec 30 Paula uploaded some videos herself from her phone. On Dec 31 at 9:53 PM ET Paula uploaded the English Shorts and six Chinese Shorts. After that, COO uploaded Chinese Shorts 7–10 and the long videos through Studio in a browser, after Paula signed in to Google. TubeAlfred can read YouTube but cannot upload (chat, Dec 31, 9:58 PM ET).

Checklist, from the chat and the workflow rules:
1. Switch to the **AI Frontline** channel first (section 1).
2. Upload the video file, then paste the title and description from `upload-meta`.
3. Audience: "No, it's not made for kids" (instruction given to Paula on Dec 30, 3:04 PM ET).
4. Altered content / AI use: **Yes** (chat, Dec 31, 7:21 PM, 8:22 PM and 10:02 PM ET; workflow rule 7).
5. Thumbnail: upload the approved thumbnail. On Dec 31 Paula offered to upload thumbnails herself.
6. Visibility: Public only after Paula approves. Old rejected versions were set to Private, not deleted.
7. Shorts: vertical file; YouTube treats it as a Short.

**PLANNED.** No YouTube Data API uploader exists. No upload script was found in the project or the repo. A private-draft upload through the YouTube Data API is only a proposal in planning notes.

## 10. Verification gates

**VERIFIED** checks that ran on v2 and the 2027 Shorts:
- ffprobe: size, duration, frame rate, start time, codecs.
- Audio sync correlation against the source narration (`verify.py`, `diag_audio.py`).
- Caption checks: line length, overlap, personal references (`verify.py`).
- Whisper re-transcription (faster-whisper small) to confirm removed lines are gone and the spoken text matches.
- Avatar percentage from the timeline (`timeline.py` `stats()`).
- Frame grabs and contact sheets looked at by eye (`preview-long-*.jpg`, `shorts-2027/gate/`).

**VERIFIED** as a written rule, `docs/creator-rules.md`, FINAL GATE, run before showing Paula any title, script, thumbnail or video:
1. Does it match the video's promise/title and the locked spec file (final-locked.md etc.)?
2. Does every word and number make sense on its own? (No bare "TOP 10", no 十万/一百万 without everyday meaning, no jargon.)
3. Is anything about Paula herself in it? (Only allowed in intro/bio.)
4. Is it gripping: keyword first, one idea, curiosity?
5. Re-read every lesson. Does this deliverable repeat any of them?

## 11. Known failures and lessons

| Failure | What happened | Fix | Status |
|---|---|---|---|
| Self-reference | The videos, captions, thumbnails and descriptions mentioned Paula or her 40 years in technology. | Removed from captions and metadata (`metadata.py`, `timeline.py`), spoken line cut from episode 11 with a crossfade, badge removed from thumbnails. Nothing about Paula in tech-news videos. | VERIFIED (fixed, republished) |
| Shorts inside 16:9 | The first long video placed vertical Shorts in a wide frame; the picture was small. | Rebuild full-screen 16:9 from the locked design, avatar cropped to head and shoulders with filled sides. | VERIFIED (v2 published) |
| Design drift | The plan changed to 10 Shorts plus a long video, and the build brief was written from memory instead of rereading `final-locked.md`. | Reread the locked design before building; preview frames before upload. | VERIFIED (lesson recorded) |
| "TOP 10" | Thumbnail said "TOP 10"; Paula asked "Top 10 what?" | Say what the number counts: "10 BIGGEST AI STORIES 2026". | VERIFIED |
| Bare big numbers | A 2027 thumbnail used a bare number (十万) that viewers cannot interpret, and did not match the video. | No bare big numbers; thumbnail matches the video's promise: "2027 AI 四大预测", "AI IN 2027 / 4 BIG PREDICTIONS". | VERIFIED |
| 2026 series line in the standalone 2027 video | The standalone 2027 video kept "The 10 biggest AI stories of 2026. And now, 2027." | Cut the line; a standalone video must not refer to the series it came from. | VERIFIED |
| Renders before approval | HeyGen renders were sent before scripts were approved (section 3). | Render only after approval and after the last edit note. | VERIFIED (lesson recorded) |
| Unnamed sources | "An investigation found" without a name or date. | Always give a named source and a date. | VERIFIED (lesson recorded) |

## 12. Tools and environment

**VERIFIED** on the production computer, Jan 1, 2027:
- Python 3.13.5. System packages: Pillow 13.0.0, numpy 2.5.5.
- ffmpeg and ffprobe 7.1.6, with libx264, libass, fontconfig, freetype, harfbuzz.
- Node v24.24.0 (screenshot capture scripts; they use only built-in modules and the DevTools protocol).
- Google Chrome (headless) for source screenshots.
- Whisper: faster-whisper 1.2.1 in `/workspace/yt-codes/.venv` (ctranslate2 4.9.3, av 19.1.0, onnxruntime 1.32.0). Model `small`, CPU, int8. Cached models: Systran faster-whisper-base and faster-whisper-small. `assemble.py` looks for `WHISPER_PYTHON`, then `/workspace/yt-codes/.venv/bin/python`, then the Kokoro virtual environment, then the current Python.
- Fonts listed in section 2.

**PLANNED.** Reproducible setup for a fresh Linux machine or GitHub Actions runner (not yet built or tested):

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg fonts-noto-cjk fonts-crosextra-carlito chromium nodejs python3 python3-venv
# Anton is not in Debian; download Anton-Regular.ttf from the Google Fonts repository
python3 -m venv .venv
.venv/bin/pip install pillow numpy faster-whisper==1.2.1
```

Most build scripts use absolute paths under `/workspace/aifrontline` and `/workspace/yt-codes`. They must be made relative before they run elsewhere.

## 13. Gaps for the builder

1. **Uploader (PLANNED).** No YouTube Data API uploader. Uploads were manual in Studio.
2. **Reusable pipeline (PLANNED).** The build is a set of one-off scripts tied to the 2026 review, with absolute paths, hard-coded cut frames, and one script (`portrait.py`) that edits and executes the source of another script.
3. **Workflows / CI (PLANNED).** No GitHub Actions workflow exists.
4. **HeyGen polling and download** are not recorded (section 3).
5. **Final thumbnail script** with the approved text was not saved (section 7).
6. **Standalone 2027 cut script** was not found (section 6).
7. **Inputs not in the repo:** HeyGen raw renders, finished Shorts, `.srt` files, episode audio WAVs, screenshots (`fix-selfref/screens`, 18 MB), stock clips (`fix-selfref/stock`, 1.5 GB), `avatar-mask.png` (regenerated by `render.py` if missing), and the HeyGen request records.
8. **Reusable code to start from:** `fix-selfref/render.py`, `timeline.py`, `graphics.py`, `spec.py`, `mux_continuous.py`, `verify.py`; `build/shorts_safe_layout.py`, `make_shorts_2027.py`, `make_thumbnails_v2.py`, `assemble.py` (alignment and ASS writing).
9. **ElevenLabs (PLANNED)**, pending the subscription decision on Jan 2, 2027.

## 14. Published video index

See `year-review-2026/PUBLISHED.md` in the repo. It lists:
- 2026 review long videos: EN https://youtu.be/1x4PsjwawFI, ZH https://youtu.be/rMIYvRHD84s
- 2027 predictions videos: EN https://youtu.be/UDQJVwfxg-4, ZH https://youtu.be/aFwXoJv0OKw
- Eight 2027 prediction Shorts.
- The 2026 review Shorts. Two English links (EN 1 and EN 2) were not found in local records or on the public Shorts page.

## Files added by this handover

Copied from the production computer because the handover relies on them and they were not in the repo. No keys, IDs, or personal data.

- `year-review-2026/fix-selfref/after_render.sh`
- `year-review-2026/fix-selfref/capture.js`, `recapture.js`, `retry3.js`
- `year-review-2026/fix-selfref/sources.json`, `stock.json`, `available-screens.json`
- `year-review-2026/build/shorts-2027/en-full.json`, `zh-full.json`, `en-sil.txt`, `zh-sil.txt`
- `year-review-2026/build/thumbnail-backgrounds/2026.jpg`, `2027.jpg`
