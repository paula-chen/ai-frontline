# AIfrontline production sprint — Wed Dec 30, 2026

Paula (owner) asked at 9:54 AM ET for several bots to each take one of Muse's YouTube jobs, end to end, to use up this week's allowance before it resets at 10:47 AM ET.

## Hard rules
- HARD STOP 10:42 AM ET. Aim to have a finished MP4 by 10:38. Check `date`. If time runs short, render what you have and stop. Do not keep working past 10:45, and kill any background renders you started.
- Do the whole job yourself (research, script, footage, voice, render). Do not hand off to other bots, do not post in group chats, do not create or resume routines.
- Do NOT upload, publish, buy, or delete anything on YouTube. Paula reviews every video first.
- Work only in your assigned folder under /workspace/aifrontline/. The machine has 8 cores shared by ~6 jobs: use ffmpeg -preset veryfast, -threads 2, 1280x720 or 1920x1080, and render in parallel chunks.
- Privacy: no family, health, money, employer, or location details. The only personal facts allowed: first name Paula, over 40 years working in computer technology, and personal lines already in Muse's transcript. Don't invent anecdotes.

## Style (read /workspace/aifrontline/channel-plan.md)
- Audience: general public. Narration is Paula in first person ("I") talking to the viewer ("you"). Warm, plain, conversational. Avoid AI-sounding phrasing ("delve", "in today's fast-paced world", "it's not X, it's Y" chains, "game-changer").
- Visuals: moving footage of real people. No slideshows of still cards, no cartoons, no glowing blue AI art. Use free-licensed stock and public-domain/openly licensed archival film: Mixkit (https://mixkit.co/free-stock-video/<term>/), Coverr (https://coverr.co/s?q=<term>), Internet Archive Prelinger collection, Wikimedia Commons. Working download code: /workspace/ai-genesis/probe_footage.py. Skip AI-generated stock clips. Change shots every ~4–8 seconds and match them to what's said. Never present a stock actor as a named real person; for named people use openly licensed photos with gentle motion, or label illustrative footage.
- Keep a credits file (source URL + license per clip) and put required attributions in the description.
- Voice: natural female. edge-tts is at /tmp/ttsvenv/bin/edge-tts. English: en-US-AvaMultilingualNeural (fallback en-US-AriaNeural). Chinese: zh-CN-XiaoxiaoNeural. Synthesize segments in parallel with retries. Optional quiet free-licensed music.
- On screen: short chapter titles, key names/dates, and a source line. Burned-in or sidecar captions are welcome but optional for long videos.

## Deliverables in your folder
final.mp4 (or final-en.mp4 / final-zh.mp4), editable script .md, upload.md (title, description, chapters, sources, credits, tags), thumbnail.jpg made from a footage frame, and a small preview.mp4 under 24 MB for review in chat. Verify with ffprobe that video and audio exist and lengths match.

When done or stopped, reply to COO with file paths, durations, and anything unfinished.

## Added 9:57 AM ET
- Paula assigned temporary video jobs to all her bots regardless of department. Ignore your usual role limits for this one job. Don't touch your normal department work or use any private information from your memory.
- Chinese versions of the deep dive, book club, and how-to are now made by separate bots. The English makers should save script-en.md and segments.json (list of {id, chapter, text, visual}, written via rename) as early as possible, put normalized clips in clips/ with credits.csv, and skip their own Chinese translation and render.
- Chinese makers: prepare voice, pipeline, and some footage while waiting, then translate the English segments.json. If it hasn't appeared by 10:15, write your own script on the same topic.

## Correction from Paula (10:30 AM)
Paula has been over 40 years working in computer technology (more than 40 years). Her first program was for the finance department of a Chinese factory. Replace any "25 years" / "20+ years" claim. Do not invent other personal anecdotes.
Wording Paula chose: just "since 1985" (e.g. "I have been programming since 1985" / "我从1985年就开始写程序了"). Leave out the factory detail.
FINAL wording (10:31): "over 40 years" / "四十多年", e.g. "I have been programming for over 40 years" / "我写程序已经四十多年了". This replaces "since 1985".
LATEST wording (10:32): "I have been working in computer technology for over 40 years." / "我在计算机技术领域工作了四十多年。"

Extension (10:35): Paula allows up to 11:00 AM ET to FINISH current videos and the wording fix only. No new videos.
