import json,html,subprocess
from pathlib import Path
F=Path(__file__).parent
items={x["id"]:x for x in json.loads((F/"source-list.json").read_text())}
pubs={"s05":("Microsoft AI","October 22, 2026"),"s07":("Anthropic","November 20, 2026"),"s14":("The Decoder","December 29, 2026")}
for id,(pub,date) in pubs.items():
 d=json.loads((F/f"extract-{id}.json").read_text())
 size=62 if len(d["head"])<60 else 46
 page=f"""<!doctype html><html><head><meta charset="utf-8"><style>
 *{{box-sizing:border-box}} body{{margin:0;background:#faf8f2;color:#171717;font-family:'Noto Sans CJK SC',sans-serif}}
 main{{padding:30px 55px}} .pub{{font-size:28px;font-weight:700;border-bottom:1px solid #d8d5cd;padding-bottom:16px;display:flex;justify-content:space-between}}
 .date{{font-size:21px;font-weight:400;color:#555}}
 h1{{font-family:'Noto Serif CJK SC','DejaVu Serif',serif;font-size:{size}px;line-height:1.15;margin:30px 0 25px}}
 p{{font-size:27px;line-height:1.45;margin:0 0 18px;color:#333}}
 </style></head><body><main><div class="pub"><span>{html.escape(pub)}</span><span class="date">{date}</span></div>
 <h1>{html.escape(d["head"])}</h1>{''.join('<p>'+html.escape(x)+'</p>' for x in d["paras"])}</main></body></html>"""
 p=F/f"reader-{id}.html";p.write_text(page)
 subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--disable-dev-shm-usage","--hide-scrollbars",
  f"--user-data-dir=/tmp/aif-reader-{id}","--window-size=1200,520","--force-device-scale-factor=2",
  f"--screenshot={F}/screens/reader-{id}.png",p.as_uri()],check=True,capture_output=True,timeout=40)
 print(id,"done")
