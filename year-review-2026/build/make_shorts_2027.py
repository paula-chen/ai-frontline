#!/usr/bin/env python3
# Cut 8 Shorts (4 EN + 4 ZH) from the published vertical 2027 videos. No new rendering of avatar.
import subprocess, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
B = Path(__file__).resolve().parent
W = B/"shorts-2027"; W.mkdir(exist_ok=True)
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y=(255,226,20,255); K=(8,8,12,255)
FPS=30

CFG = {
 "en": dict(src="ep11-en-2027-v2.mp4",
   intro=(12.28, 24.05),
   preds=[(24.05, 49.40), (49.55, 74.55), (74.55, 99.10), (99.12, 119.62)],
   slugs=["humanoid-robots","office-work","ai-out-of-control","medical-breakthroughs"],
   hooks=[["ROBOTS IN HOMES AND","FACTORIES BY 2027?"],
          ["WILL AI DO MOST OFFICE","WORK IN 2027?"],
          ["COULD AI GET OUT OF","HUMAN CONTROL IN 2027?"],
          ["WILL AI BRING BIG MEDICAL","BREAKTHROUGHS IN 2027?"]],
   end=["FULL VIDEO:","AI IN 2027: 4 BOLD PREDICTIONS"], hook_size=62, end_size=58),
 "zh": dict(src="ep11-zh-2027-v2.mp4",
   intro=(11.66, 21.86),
   preds=[(21.86, 43.80), (43.80, 70.60), (70.55, 95.30), (95.30, 115.95)],
   slugs=["humanoid-robots","office-work","ai-out-of-control","medical-breakthroughs"],
   hooks=[["2027 年，像人一样的","机器人会普及吗？"],
          ["2027 年，AI 能做大多数","办公室电脑工作吗？"],
          ["2027 年，AI 会脱离","人类控制吗？"],
          ["2027 年，医疗会有","重大突破吗？"]],
   end=["完整版：2027 AI 四大预测"], hook_size=68, end_size=72),
}
END_DUR = 2.0
HOOK_DUR = 3.0

def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-3000:])
    return r

def card(lines, top, size, path):
    im = Image.new("RGBA", (1080,1920), (0,0,0,0)); d = ImageDraw.Draw(im)
    while True:
        f = ImageFont.truetype(BOLD, size, index=2)
        if max(d.textbbox((0,0), l, font=f)[2] for l in lines) <= 820 or size <= 30: break
        size -= 2
    lh = int(size*1.18); h = lh*len(lines) + 36
    d.rounded_rectangle((60, top, 940, top+h), radius=20, fill=Y, outline=K, width=6)
    for i, l in enumerate(lines):
        b = d.textbbox((0,0), l, font=f)
        d.text((500-(b[2]-b[0])/2-b[0], top+18+i*lh+lh/2-(b[3]-b[1])/2-b[1]), l, font=f, fill=K)
    im.save(path)
    return top+h

report = []
for lang, c in CFG.items():
    src = B/c["src"]
    for n in range(4):
        segs = [(c["intro"][0], c["preds"][n][1])] if n == 0 else [c["intro"], c["preds"][n]]
        name = f"short-{lang}-2027-{n+1}-{c['slugs'][n]}"
        hook = W/f"{name}-hook.png"; end = W/f"{name}-end.png"
        card(c["hooks"][n], 150, c["hook_size"], hook)
        card(c["end"], 150, c["end_size"], end)
        parts_v = []; parts_a = []; filt = []
        for i, (s, e) in enumerate(segs):
            d = e - s
            filt.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS,fps={FPS}[v{i}]")
            filt.append(f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]")
        k = len(segs)
        filt.append("".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[vc][ac]")
        # end hold: clone last frame, silent audio
        filt.append(f"[vc]tpad=stop_mode=clone:stop_duration={END_DUR}[vh]")
        filt.append(f"[ac]apad=pad_dur={END_DUR}[ah]")
        filt.append(f"[vh][1:v]overlay=0:0:enable='lt(t,{HOOK_DUR})'[v1]")
        filt.append(f"[v1][2:v]overlay=0:0:enable='gte(t,DUR-END)'[vout]".replace("DUR-END", "DUMMY"))
        # compute duration
        speech = sum(e-s for s, e in segs)
        total = speech + END_DUR
        filt[-1] = f"[v1][2:v]overlay=0:0:enable='gte(t,{speech:.3f})',format=yuv420p[vout]"
        out = B/f"{name}.mp4"
        run(["ffmpeg","-y","-v","error","-i",src,"-loop","1","-framerate",FPS,"-i",hook,"-loop","1","-framerate",FPS,"-i",end,
             "-filter_complex",";".join(filt),"-map","[vout]","-map","[ah]","-t",f"{total:.3f}",
             "-c:v","libx264","-preset","medium","-crf","19","-profile:v","high","-level:v","4.1","-pix_fmt","yuv420p","-r",FPS,
             "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart", out])
        report.append(dict(file=str(out), segs=segs, speech=round(speech,2), total=round(total,2)))
print(json.dumps(report, indent=1))
