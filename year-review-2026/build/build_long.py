#!/usr/bin/env python3
# Long review videos: title card + Shorts 1-10 (9:16 centered on branded background) + ep11.
# Usage: build_long.py en|zh
import sys, json, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

lang = sys.argv[1]
B = Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 30
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y = (255,226,20); K = (8,8,12); WHITE = (255,255,255)
ZH_NUM = ["一","二","三","四","五","六","七","八","九","十"]

SHORTS = {
 "en": ["short-en-01-riemann","short-en-02-ai-builds-ai","short-en-03-er-doctors","short-en-04-data-centers","short-en-05-stock-debut",
        "short-en-06-jobs","short-en-07-voice-scams","short-en-08-ai-rules","short-en-09-chatbots","short-en-10-ai-agents"],
 "zh": ["short-zh-01-riemann","short-zh-02-ai-builds-ai","short-zh-03-er-doctors","short-zh-04-data-centers","short-zh-05-stock-debut",
        "short-zh-06-jobs","short-zh-07-voice-scams","short-zh-08-ai-rules","short-zh-09-chatbots","short-zh-10-ai-agents"],
}[lang]
EP11 = B/f"ep11-{lang}-2027.mp4"
OUT = B/f"long-{lang}-2026-review.mp4"
WORK = B/f"long-{lang}-parts"; WORK.mkdir(exist_ok=True)

def dur_of(p):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]))

def font(sz): return ImageFont.truetype(BOLD, sz, index=2)

def centered(d, s, cx, cy, size, fill, maxw, stroke=0):
    while True:
        f = font(size); b = d.textbbox((0,0), s, font=f, stroke_width=stroke)
        if b[2]-b[0] <= maxw or size <= 20: break
        size -= 2
    d.text((cx-(b[2]-b[0])/2-b[0], cy-(b[3]-b[1])/2-b[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=K)

def background():
    bg = Image.open(B/"thumbnail-backgrounds"/"2026.jpg").convert("RGB")
    bg = ImageOps.fit(bg, (W,H), method=Image.Resampling.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.38)
    return bg

BG = background()
BG.save(WORK/"bg.png")

def label_png(text, path):
    f = font(54)
    tmp = Image.new("RGBA", (10,10)); b = ImageDraw.Draw(tmp).textbbox((0,0), text, font=f)
    tw, th = b[2]-b[0], b[3]-b[1]
    im = Image.new("RGBA", (tw+70, th+44), (0,0,0,0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,im.width-1,im.height-1), radius=16, fill=Y+(255,), outline=K+(255,), width=4)
    d.text((35-b[0], 22-b[1]), text, font=f, fill=K)
    im.save(path)
    return im.size

def title_card(path):
    im = BG.copy()
    art = Image.open(B/f"thumbnail-{lang}-1-v2.jpg").convert("RGB")
    # Right half of the thumbnail art as a side panel.
    panel = art.crop((int(art.width*0.45), 0, art.width, art.height))
    panel = ImageOps.fit(panel, (760, H), method=Image.Resampling.LANCZOS)
    mask = Image.new("L", panel.size, 255); md = ImageDraw.Draw(mask)
    for x in range(140):
        md.line((x,0,x,H), fill=int(255*x/140))
    im.paste(panel, (W-760, 0), mask)
    d = ImageDraw.Draw(im)
    d.rectangle((0,0,W,16), fill=Y)
    if lang == "en":
        centered(d, "The 10 Biggest AI Stories", 560, 330, 120, WHITE, 1000, stroke=5)
        centered(d, "of 2026", 560, 480, 120, WHITE, 1000, stroke=5)
        d.rounded_rectangle((160, 600, 960, 760), radius=18, fill=Y, outline=K, width=5)
        centered(d, "and What 2027 Brings", 560, 680, 84, K, 740)
    else:
        centered(d, "2026 年 AI 十大事件", 560, 330, 120, WHITE, 1000, stroke=5)
        centered(d, "这一年改变了什么", 560, 480, 100, WHITE, 1000, stroke=5)
        d.rounded_rectangle((110, 650, 1010, 800), radius=18, fill=Y, outline=K, width=5)
        centered(d, "2027 年又会怎样？", 560, 725, 76, K, 850)
    d.rounded_rectangle((60, 960, 470, 1030), radius=10, fill=K, outline=WHITE, width=3)
    centered(d, "AI Frontline", 265, 995, 34, WHITE, 380)
    im.save(path)

ENC = ["-c:v","libx264","-preset","veryfast","-crf","20","-profile:v","high","-level:v","4.1","-pix_fmt","yuv420p",
       "-r","30","-fps_mode","cfr","-video_track_timescale","15360","-c:a","aac","-b:a","192k","-ar","48000","-ac","2"]

def loudnorm(src, dst):
    # Two-pass loudnorm to -14 LUFS.
    p = subprocess.run(["ffmpeg","-hide_banner","-i",str(src),"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],
                       capture_output=True, text=True)
    txt = p.stderr; j = json.loads(txt[txt.rindex("{"):txt.rindex("}")+1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(src),"-af",af,"-ar","48000","-ac","2","-c:a","pcm_s16le",str(dst)], check=True)

parts = []
# Title card, 4 s, silent audio.
tc = WORK/"title.png"; title_card(tc)
p0 = WORK/"part-00.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-framerate","30","-i",str(tc),"-f","lavfi","-i","anullsrc=r=48000:cl=stereo",
                "-t","4","-vf","format=yuv420p",*ENC,"-shortest",str(p0)], check=True)
parts.append(("Intro", p0))

for i, name in enumerate(SHORTS, 1):
    src = B/f"{name}.mp4"
    lab = WORK/f"label-{i:02d}.png"
    label_png(f"#{i}" if lang=="en" else f"第{ZH_NUM[i-1]}件", lab)
    wav = WORK/f"audio-{i:02d}.wav"; loudnorm(src, wav)
    out = WORK/f"part-{i:02d}.mp4"
    fc = ("[1:v]scale=-2:1080,setsar=1[s];[0:v][s]overlay=(W-w)/2:0[b];[b][2:v]overlay=60:50,fps=30,format=yuv420p[v]")
    subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-framerate","30","-i",str(WORK/"bg.png"),"-i",str(src),
                    "-loop","1","-framerate","30","-i",str(lab),"-i",str(wav),
                    "-filter_complex",fc,"-map","[v]","-map","3:a:0","-t",f"{dur_of(src):.3f}",*ENC,str(out)], check=True)
    parts.append((f"#{i}" if lang=="en" else f"第{ZH_NUM[i-1]}件", out))
    print("part", i, "done", flush=True)

# ep11
lab = WORK/"label-11.png"
label_png("2027" if lang=="en" else "2027 展望", lab)
wav = WORK/"audio-11.wav"; loudnorm(EP11, wav)
out = WORK/"part-11.mp4"
fc = ("[1:v]scale=-2:1080,setsar=1[s];[0:v][s]overlay=(W-w)/2:0[b];[b][2:v]overlay=60:50,fps=30,format=yuv420p[v]")
subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-framerate","30","-i",str(WORK/"bg.png"),"-i",str(EP11),
                "-loop","1","-framerate","30","-i",str(lab),"-i",str(wav),
                "-filter_complex",fc,"-map","[v]","-map","3:a:0","-t",f"{dur_of(EP11):.3f}",*ENC,str(out)], check=True)
parts.append(("2027", out))

lst = WORK/"concat.txt"
lst.write_text("".join(f"file '{p}'\n" for _,p in parts))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(lst),"-c","copy","-movflags","+faststart",str(OUT)], check=True)

chapters = []; t = 0.0
for name, p in parts:
    chapters.append((t, name)); t += dur_of(p)
def ts(x):
    x = int(x); return f"{x//3600}:{x%3600//60:02d}:{x%60:02d}" if x >= 3600 else f"{x//60:02d}:{x%60:02d}"
(B/f"long-{lang}-chapters.json").write_text(json.dumps([(ts(t), n, t) for t,n in chapters], ensure_ascii=False, indent=1))
print(json.dumps(dict(output=str(OUT), duration=dur_of(OUT), chapters=[(ts(t), n) for t,n in chapters]), ensure_ascii=False))
