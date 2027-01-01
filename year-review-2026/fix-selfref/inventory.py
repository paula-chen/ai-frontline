import subprocess,json,datetime,os
from pathlib import Path
B=Path("/workspace/aifrontline/year-review-2026/build")
for p in sorted(list(B.glob("short-*.mp4"))+list(B.glob("ep11*.mp4"))):
 j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,width,height,r_frame_rate,duration,start_time","-of","json",str(p)]))
 st=p.stat()
 print(p.name,datetime.datetime.fromtimestamp(st.st_mtime).strftime("%H:%M:%S"),j["format"]["duration"],[(s.get("codec_type"),s.get("width"),s.get("height"),s.get("r_frame_rate"),s.get("duration"),s.get("start_time")) for s in j["streams"]])
print("--- srt ---")
print(" ".join(p.name for p in sorted(B.glob("*.srt"))))
print("--- dirs ---")
for p in sorted(B.iterdir()):
 if p.is_dir(): print(p.name, [x.name for x in sorted(p.iterdir()) if x.suffix in [".mp4",".srt"]][:20])
