from pathlib import Path
import json
F=Path(__file__).parent
s=(F/"capture.js").read_text()
ids=["s05","s07","s13","s14"]
items=json.loads((F/"source-list.json").read_text())
(F/"retry3-list.json").write_text(json.dumps([x for x in items if x["id"] in ids]),encoding="utf8")
s=s.replace("const port=9337;","const port=9339;").replace("source-list.json","retry3-list.json").replace("screens/results.json","screens/retry3-results.json")
a=s.index(" const info=await ev(")
b=s.index(" await sleep(1000);",a)
new=""" await sleep(3000);
 const expr=fs.readFileSync(F+'/pagefix.txt','utf8').replace('CURRENT_ID',JSON.stringify(it.id));
 const info=await ev(expr);
 console.log(it.id,'buttons',JSON.stringify(info && info.buttons));
"""
(F/"retry3.js").write_text(s[:a]+new+s[b:])
