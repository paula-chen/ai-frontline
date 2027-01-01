> Historical assembly notes from early Dec 31, 2026. The final videos followed the later [video workflow](../../docs/video-workflow.md).

# 2026 AI year-review video: assembly

Use avatar [avatar ID kept offline], landscape 16:9, with the same voice and settings for both parts.
- Chinese voice: [Chinese voice ID kept offline] — part1.txt, part2.txt
- English voice: [English voice ID kept offline] — part1-en.txt, part2-en.txt

Save the HeyGen renders in this folder as part1.mp4 and part2.mp4 (English: part1-en.mp4 and part2-en.mp4), then run:

```bash
cd /workspace/aifrontline/year-review-2026/build
python3 assemble.py --lang zh
python3 shorts.py --lang zh
python3 assemble.py --lang en
python3 shorts.py --lang en
```

Custom paths: `python3 assemble.py --lang zh part1.mp4 part2.mp4 /path/output.mp4`.
Optional alignment settings: `--model small` for slower, potentially more accurate Whisper alignment, or `--alignment plain` for proportional timing.
If Whisper matches less than 30% of the narration, assembly falls back to proportional timing and prints a warning. Check the alignment report after the real render.

Outputs go to `final/`: the video, an SRT caption file, a timeline JSON, `upload-actual*.txt` with chapters timed to the rendered video, and a Shorts folder.
The base `upload.txt` and `upload-en.txt` contain the estimated chapters from the script; use the `upload-actual` files after rendering.

Visual mapping: visual-plan.md.
Thumbnails: thumbnail-zh-1.jpg, thumbnail-zh-2.jpg, thumbnail-en-1.jpg, thumbnail-en-2.jpg. thumbnail.jpg is a copy of thumbnail-zh-1.jpg.

To regenerate assets after changing the source script:
`python3 extract.py && python3 make_assets.py && python3 english_narration.py && python3 make_english.py`
English narration lives in english-narration.json; English card text lives in cards-en-text.json.

## Shorts

| Short | Script segments | Approximate Chinese script time |
|---|---|---|
| Riemann hypothesis | Part 1, segments 1-0 to 1-1 (0-based IDs) | 0:00–0:27 |
| AI speeding up AI research | Part 1, segments 1-6 to 1-8; shortened to 1-6–1-7 or 1-6 if over 60 seconds | 1:36–2:27 (shorter: ends around 2:17 or 2:02) |
| 2027 predictions | Part 2, segments 2-2 to 2-4; fallback 2-3 to 2-4 | 5:55–6:32 |

The Shorts script resolves the exact times from the final video's timeline and uses the first choice that fits within 60 seconds.
