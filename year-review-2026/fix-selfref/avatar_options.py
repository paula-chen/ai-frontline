import subprocess
from PIL import Image,ImageDraw
from timeline import *
def make(l,name,y,h,out):
 raw=clips(l)[2][0]
 # Extend the scene to full screen using a blurred, edge-stretched continuation.
 fc=(f"[0:v]crop=1080:{h}:0:{y},split=2[a][b];"
     f"[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,gblur=sigma=35[bg];"
     f"[b]scale=-2:1080:flags=lanczos[fg];"
     f"[bg][fg]overlay=(W-w)/2:0[v]")
 subprocess.run(["ffmpeg","-y","-v","error","-ss","10","-i",str(raw),"-filter_complex",fc,"-map","[v]","-frames:v","1",str(F/out)],check=True)

# Feather edges to avoid visible seams.
def feather(l,y,h,out):
 import numpy as np,io
 raw=clips(l)[2][0]
 b=subprocess.check_output(["ffmpeg","-v","error","-ss","10","-i",str(raw),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
 im=Image.open(io.BytesIO(b)).convert("RGB").crop((0,y,1080,y+h))
 scale=1080/h
 fg=im.resize((round(1080*scale),1080),Image.Resampling.LANCZOS)
 if fg.width>=1920:
  x=(fg.width-1920)//2
  fg.crop((x,0,x+1920,1080)).save(F/out);return
 arr=np.asarray(fg)
 left=(1920-fg.width)//2;right=1920-fg.width-left
 padded=np.pad(arr,((0,0),(left,right),(0,0)),mode="reflect")
 from PIL import ImageFilter
 bg=Image.fromarray(padded).filter(ImageFilter.GaussianBlur(28))
 mask=Image.new("L",fg.size,255)
 m=np.ones(fg.width,dtype=np.float32)
 edge=100
 m[:edge]=np.linspace(0,1,edge);m[-edge:]=np.linspace(1,0,edge)
 mask=Image.fromarray(np.uint8(np.tile(m,(1080,1))*255))
 bg.paste(fg,(left,0),mask)
 bg.save(F/out)

sheet=Image.new("RGB",(1920,1080))
items=[("en",100,640),("en",100,760),("zh",70,640),("zh",70,760)]
for i,(l,y,h) in enumerate(items):
 out=f"avatar-option-{i}.jpg"
 feather(l,y,h,out)
 im=Image.open(F/out).resize((960,540))
 ImageDraw.Draw(im).text((10,10),f"{l} y={y} h={h}",fill="red")
 sheet.paste(im,((i%2)*960,(i//2)*540))
sheet.save(F/"avatar-options.jpg",quality=92)
