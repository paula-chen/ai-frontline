import json
from pathlib import Path
F=Path(__file__).parent
good=[f"s{i:02d}" for i in range(25)]
for x in ["s01","s06","s11","s14"]:good.remove(x)
fallback={
"s01":dict(kind="card",data=dict(head=["Two different approaches","两种不同的方式"],sub=["One AI-assisted proof, one human proof","一份 AI 参与的证明，一份人类独立证明"],src="s01")),
"s06":dict(kind="card",data=dict(head=["Reuters looks back at AI in 2026","路透社回顾 2026 年的 AI"],sub=["December 29, 2026","2026 年 12 月 29 日"],src="s06")),
"s11":dict(kind="card",data=dict(head=["Reuters reports Suleyman's predictions","路透社报道苏莱曼的预测"],sub=["Microsoft AI · December 30, 2026","微软 AI · 2026 年 12 月 30 日"],src="s11")),
"s14":dict(kind="stock",data=dict(cat="coding",n=0))
}
(F/"available-screens.json").write_text(json.dumps(dict(good=good,fallback=fallback),ensure_ascii=False,indent=1))
from timeline import *
for l in ["en","zh"]:
 d=build(l)
 print(l,stats(d))
 for e in d:
  av=sum(s["end"]-s["start"] for s in e["shots"] if s["kind"]=="avatar")
  shorts=[(j,round((s["end"]-s["start"])/30,2),s["kind"]) for j,s in enumerate(e["shots"]) if s["end"]-s["start"]<60]
  print(e["episode"],e["chapter"],"avatar",round(av/e["frames"]*100,1),"short",shorts)
