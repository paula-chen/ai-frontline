import json,subprocess,wave
import numpy as np
from timeline import *


def load(p):
 raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(p),"-vn","-af","pan=mono|c0=c0","-ar","8000","-f","f32le","-"])
 return np.frombuffer(raw,np.float32)

def corr(a,b):
 n=min(len(a),len(b))
 return float(np.dot(a[:n],b[:n])/(np.linalg.norm(a[:n])*np.linalg.norm(b[:n])+1e-12))

for l in ["en","zh"]:
 data=json.loads((F/f"timeline-{l}.json").read_text())
 full=load(B/f"long-{l}-2026-review-v2.mp4")
 print(l,"decoded",len(full)/8000)
 offset=0
 for e in data:
  ep=load(F/f'render/{l}-{e["episode"]:02d}/audio.wav')
  s=8000
  ref=ep[s:s+4*8000]
  t=offset/30+1
  center=round(t*8000)
  windows=[]
  lo=max(0,center-8000*2);hi=center+len(ref)+8000*2
  area=full[lo:hi]
  nfft=1 << (len(area)+len(ref)-1).bit_length()
  cc=np.fft.irfft(np.fft.rfft(area,nfft)*np.conj(np.fft.rfft(ref,nfft)),nfft)[:len(area)-len(ref)+1]
  idx=int(np.argmax(cc))
  lag=(lo+idx-center)/8000
  print(e["episode"],"at",round(t,3),"direct",round(corr(full[center:center+len(ref)],ref),3),"best lag",round(lag,4),"corr",round(corr(full[lo+idx:lo+idx+len(ref)],ref),3))
  offset+=e["frames"]
