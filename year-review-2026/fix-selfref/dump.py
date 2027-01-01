import sys
from match import *
from detect import parse
l=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
for i,(raw,fin,s) in enumerate(clips(l),1):
 if a<=i<=b:
  print(f"=== {l} {i} {fin.name}")
  print(" | ".join(f"{c[0]:.1f} "+(" " if l=="en" else "").join(c[2].splitlines()) for c in parse(s)))
