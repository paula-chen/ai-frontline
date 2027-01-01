import re,json,collections
from pathlib import Path
F=Path(__file__).parent
R=F.parent
pat=re.compile(r"40[ -]*(?:years|yrs)|40\s*[+]|forty[ -]+years|四十多年|40\s*多年|40\s*年|Paula|我是\s*Paula|我的看法|我自己的看法",re.I)
# Use explicit expressions.
pat=re.compile("|".join([
 r"40[ -]*(?:years|yrs)",r"40\s*[+]",r"forty[ -]+years",r"四十多年",r"40\s*多年",r"Paula",r"我自己的看法"
]),re.I)
groups=collections.defaultdict(list)
exts={".txt",".md",".json",".py",".srt",".ass",".csv",".html",".js"}
for p in sorted(R.rglob("*")):
 if not p.is_file() or p.suffix.lower() not in exts:continue
 rel=p.relative_to(R)
 try:s=p.read_text(errors="ignore")
 except:continue
 if p.suffix==".json":
  try:s=json.dumps(json.loads(s),ensure_ascii=False,indent=1)
  except:pass
 hits=[]
 for i,line in enumerate(s.splitlines(),1):
  if pat.search(line):hits.append((i,line.strip()))
 if not hits:continue
 if str(rel).startswith("fix-selfref/"):g="working files"
 elif str(rel).startswith("series-backup"):g="series backups"
 elif "/.align-cache/" in "/"+str(rel):g="alignment cache"
 else:g="other"
 for i,line in hits:groups[g].append((str(rel),i,line))

out=[]
for g,items in groups.items():
 out.append(f"=== {g}: {len(items)} matches in {len(set(x[0] for x in items))} files")
 for f,i,line in items:
  out.append(f"{f}:{i}: {line[:220]}")
(F/"self-reference-scan.txt").write_text(chr(10).join(out))

# compact current narration
for f,i,line in groups["other"]:
 if f.startswith("build/short-") or f.startswith("series/") or f.startswith("build/upload-meta/") or f.startswith("build/ep11") or f.startswith("build/long-"):
  print(f"{f}:{i}: {line[:180]}")
print("--- summary other files ---")
c=collections.Counter(f for f,i,l in groups["other"])
for f,n in c.items():print(f,n)
for g in groups:
 if g!="other":print(g,len(groups[g]),"matches",len(set(x[0] for x in groups[g])),"files")
