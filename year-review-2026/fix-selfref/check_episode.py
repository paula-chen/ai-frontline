import sys,json,subprocess,io
from pathlib import Path
from PIL import Image,ImageDraw
F=Path(__file__).parent
p=F/"render"/(sys.argv[1] if len(sys.argv)>1 else "en-03")
ep=json.loads((p/"timeline.json").read_text())
def frame(t):
 b=subprocess.check_output(["ffmpeg","-v","error","-ss",f"{t:.3f}","-i",str(p/"episode.mp4"),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
 return Image.open(io.BytesIO(b)).convert("RGB")
shots=ep["shots"]
for k in range(0,len(shots),6):
 sheet=Image.new("RGB",(1920,1080+0))
 for z,j in enumerate(range(k,min(k+6,len(shots)))):
  s=shots[j];t=(s["start"]+s["end"])/60
  if j==0:t=1.5
  im=frame(t)
  im.save(p/f"check-{j:02d}.jpg",quality=92)
  small=im.resize((640,360))
  # 3 columns x 2 rows => only 720 high; use larger
 sheet=Image.new("RGB",(1920,1440))
 # use 2x? keep 960x540 and make 3x2 doesn't fit height.
 # create 1920x1620
 sheet=Image.new("RGB",(1440, 1215))
 for z,j in enumerate(range(k,min(k+6,len(shots)))):
  im=Image.open(p/f"check-{j:02d}.jpg").resize((720,405))
  sheet.paste(im,((z%2)*720,(z//2)*405))
 sheet.save(p/f"sheet-{k//6+1}.jpg",quality=90)
print(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,duration,nb_frames","-of","compact",str(p/"episode.mp4")]).decode())
print((p/"cap-00.ass").read_text()[-700:])
