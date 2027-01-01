#!/usr/bin/env python3
import json, re, subprocess, io
from PIL import Image, ImageDraw, ImageFont
from extract import extract, B, SRC

W,H=1920,1080
BG=(22,23,26); PANEL=(38,40,45); WHITE=(246,244,238); YELLOW=(255,226,35); MUTED=(190,190,186)
BOLD="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
REG="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
fonts={}
def font(n,bold=True):
 k=(n,bold)
 if k not in fonts: fonts[k]=ImageFont.truetype(BOLD if bold else REG,n,index=2)
 return fonts[k]

names=dict(enumerate(["","DeepSeek","The Verge","9to5Mac","Decrypt","10ex","Nature","Science","Microsoft AI","路透社","Anthropic","The Boston Globe","CFO Dive / Challenger","OpenAI","METR","The Decoder","欧盟委员会","BBC News","新华社","皮尤研究中心","路透社","R&D World","The Boston Globe","Anthropic，经 MLQ.ai 报道","METR","OpenAI","The Independent"]))
parts=extract()

def wrap(d,s,f,width):
 lines=[]
 for para in s.split("\n"):
  cur=""
  for t in re.findall(r"[A-Za-z0-9][A-Za-z0-9.,%+\-]*|\s+|.",para):
   if d.textlength(cur+t,font=f)<=width or not cur or t in "，。；：、？！）》”":
    cur+=t
   else:
    lines.append(cur.rstrip()); cur=t.lstrip()
  lines.append(cur.rstrip())
 return lines

def block(d,s,box,size=80,fill=WHITE,bold=True,align="center",minsize=28):
 x0,y0,x1,y1=box
 for n in range(size,minsize-1,-2):
  f=font(n,bold); ls=wrap(d,s,f,x1-x0); lh=int(n*1.35)
  if len(ls)*lh<=y1-y0 and all(d.textlength(l,font=f)<=x1-x0 for l in ls): break
 else: raise ValueError("Text does not fit: "+s)
 y=y0+(y1-y0-len(ls)*lh)/2
 for l in ls:
  tw=d.textlength(l,font=f)
  x=x0 if align=="left" else x0+(x1-x0-tw)/2
  d.text((x,y),l,font=f,fill=fill); y+=lh

cards={}
def card(key,kind,title,**kw): cards[key]=dict(kind=kind,title=title,**kw)
def big(key,title,value,sub,note="",src=(),size=190):
 card(key,"big",title,big=value,sub=sub,note=note,src=list(src),bigsize=size)
def cols(key,title,cs,src=(),note=""):
 card(key,"cols",title,cols=cs,src=list(src),note=note)

cols("opening","同一天，两份证明 · 2026 年 11 月 20 日",[
 ("数学家与 AI 合作","已通过 Lean 系统的\n形式化验证","数学家仍然在努力理解"),
 ("人类独立完成","完全由人类\n独立完成的证明","")],[6,7])
events=[
 ("新模型和 AI 智能体",[1,2,3,4,5]),("AI 参与数学研究",[6,7]),
 ("AI 开始加速 AI 研究",[23,24,25]),("AI 医疗",[8]),
 ("芯片、算力和数据中心",[9]),("AI 商业和资本市场",[10,11]),
 ("工作",[12]),("网络安全",[13,14,15]),("监管、法律和诉讼",[16,17,18]),
 ("AI 走进日常生活",[19])]
for i,(t,s) in enumerate(events,1):
 card(f"event{i:02d}","title",t,kicker="第"+"一二三四五六七八九十"[i-1]+"件",number=f"{i:02d}",src=s)

card("timeline_models","timeline","2026 年：AI 模型不断升级",items=[
 ("4 月","DeepSeek V4 预览版"),("6 月","Claude Fable 5"),("9 月","GPT-6")],note="GPT-6：能操作电脑，完成多步骤的工作",src=[1,2,3])
big("openclaw","AI 智能体","OpenClaw","年初走红的开源项目","通过聊天软件派任务，在电脑或服务器上帮你做事",[4,5],160)
big("math","黎曼猜想","AI 协作证明","已通过 Lean 形式化验证\n仍待人类理解","人类独立证明：仍待验证",[6,7],120)
big("spend100","Anthropic 内部数据","≈ 100 倍","智能体使用中位支出\n十一月下旬相比一月，按 API 价格折算","中位数＝排序后居中的数值；不等于研发速度快了一百倍",[23])
big("al4","10 月分析和构建任务","约 75%","达到 AL4 及以上\n由 AI 主导完成，仍由人指导或监督","",[23])
big("metr","METR 特定任务评测","约 3.6 个月","AI 能完成的任务长度翻一倍","仅指 METR 的这些评测 · 2026 年 11 月 20 日",[24])
big("openai2028","OpenAI 的目标","2028 年 3 月","自动化 AI 研究员","在人类指导下工作",[25])
card("medical","bars","AI 医疗：诊断正确率",bars=[("诊断 AI",80,"80%"),("参测医生",47,"约 47%")],highlight=0,note="已有急诊病例测试，非真实临床诊疗",src=[8])
big("infra","2026 年美国大型科技公司","约 7,500 亿美元","AI 基础设施支出","路透社估计",[9])
big("datacenter","2026 年第一季度 · 美国数据中心项目","1,300 亿美元","被阻止或推迟的项目总金额，创纪录","Data Center Watch 统计",[9])
big("ipo","Anthropic 首次公开募股","约 935 亿美元","IPO 募资总额","创下全球首次公开募股的纪录",[10,11])
big("layoffs","2026 年 1–11 月","14 万+","美国雇主宣布裁员时提到 AI，涉及人数","比去年同期增加一倍多；这些裁员不一定全是 AI 造成的",[12])
cols("hf_intro","OpenAI 内部安全测试 · 7 月",[
 ("绕过隔离限制","通过未经授权的留言板\n互相交流",""),
 ("连上互联网","进入了\nHugging Face 的系统","")],[13,14])
big("hf700","独立调查","约 700 个","AI 智能体参与攻击 Hugging Face","",[13,14])
cols("gemini","Google 公布 · 12 月 29 日",[
 ("已公布","复制了两个\nGemini 4 模型的代码",""),
 ("模型权重","是否被盗：\nGoogle 未说明","模型权重＝模型训练出的核心参数")],[15],"Google：没有发现用户数据被访问的迹象")
cols("regulation_eu","欧盟 AI 透明规定 · 8 月 2 日起实施",[
 ("交流对象","让人们知道\n自己是不是在和 AI 交流",""),
 ("看到的内容","让人们知道\n是不是 AI 生成的内容","")],[16])
card("regulation","timeline","2026 年：监管和法律",items=[
 ("8 月 2 日","欧盟 AI 透明规定\n开始实施"),
 ("12 月","美国四个州起诉\n九家 AI 公司"),
 ("12 月 28 日","中国人工智能法草案\n提交初次审议")],note="中国人工智能法目前还只是草案",src=[16,17,18])
card("pew","bars","用过 AI 聊天机器人的美国成年人",bars=[("2024 年",33.3,"约 1/3"),("2026 年",50,"约 1/2")],highlight=1,note="皮尤研究中心 6 月公布：约四分之一的美国成年人每天使用",src=[19])
card("part2","title","2027 年，AI 将走向何方？",kicker="第二部分",subtitle="专家预测 · Paula 的看法 · 给普通人的建议",src=[])

big("pred_super1","第一个问题：AI 会不会全面超过人类？","苏莱曼预测","AI 会比人类聪明得多，能力也强得多","微软人工智能部门负责人 · 路透社 12 月 30 日报道",[20],130)
cols("pred_super","AI 会在整体能力上超过人类吗？",[
 ("苏莱曼预测","AI 会比人类\n聪明得多","支持的证据：AI 已经开始帮人做研究\n可能落空的原因：可靠性和算力跟不上"),
 ("马库斯预测","2027 年不会出现全面的\n通用人工智能","在很多任务上超过人类，\n不等于在各方面都可靠")],[20,21,22,23,24])
big("pred_robots","苏莱曼预测 · 2027 年","超过 10 万台","人形机器人出货量","他还预测：AI 能完成大多数办公室里用电脑做的工作",[20])
cols("pred_jobs","2027 年：机器人和工作",[
 ("苏莱曼预测","人形机器人出货\n超过 10 万台","支持的证据：智能体已经开始替人办事\n可能变慢的原因：成本太高，或企业觉得不可靠"),
 ("高盛经济学家梅里克预测","2027 年就业\n仍可能保持健康增长","AI 能做一些工作任务，\n不等于整份工作都会消失")],[20,21])
cols("pred_invest","2027 年：AI 投资能赚回来吗？",[
 ("高盛策略师哈蒙德","收入有可能\n覆盖成本","条件：企业广泛使用 AI\n支持的证据：越来越多人在用 AI"),
 ("科技评论人齐特龙","怀疑创业公司\n能否持续融资","大量烧钱的创业公司\n还能一直融到资金吗？")],[21,9,10],"如果企业觉得不划算，收入就跟不上")
cols("pred_risk","2027 年：AI 风险",[
 ("辛顿","担心可能发生一场\n严重得多的 AI 事故","依据：今年的安全事件\n如果安全测试和监管跟得上，风险可能降低"),
 ("马库斯","AI 不会导致全人类\n或大多数人类死亡","两人谈的是不同程度的风险")],[21,22,13,15])
cols("pred_cyber","2027 年：网络安全",[
 ("比尔·盖茨","网络攻击会频繁发生\n每周都会有事",""),
 ("马库斯","与 AI 有关的网络安全事件\n仍会是大问题","")],[26,22])
cols("pred_summary","了解技术，不代表能准确预测未来",[
 ("算力","",""),("成本","",""),("可靠性","",""),("实际采用情况","","")],[],"预测不能当成事实")
cols("pred_recap","2027 年底，我们一起对账",[
 ("能力与工作","AI 的整体能力\n机器人与工作",""),
 ("投资与风险","AI 投资的回报\n安全与网络风险",""),
 ("AI 研发","人类指挥下，\nAI 加速研发下一代 AI","")],[],"预测归预测，我只看结果")
card("tip1","list","建议一：从小事开始用 AI",items=["整理购物清单","检查 AI 给出的答案"],src=[])
card("tip2","list","建议二：别把所有权限一下子交给 AI",items=["付款、发重要邮件、删除文件：先由自己确认","密码不要随便告诉 AI"],src=[])
card("tip3","list","建议三：把重复的工作交给 AI",items=["哪些重复的事可以交给 AI？","哪些事需要你的经验和判断？"],src=[])
big("tip_scam","电话或消息里的人，再像熟人","先核实，再转账","用原来的号码联系对方，确认一下",size=140)
card("end","title","欢迎订阅 AI Frontline",kicker="明年我们继续一起看懂 AI",subtitle="欢迎来到 2027 年！祝你新年快乐",src=[])

CARD_DIR=B/"cards"
LANG="zh"
def render(key,c):
 im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
 d.rectangle((0,0,W,12),fill=YELLOW)
 d.text((110,62),"AI FRONTLINE",font=font(30),fill=WHITE)
 tag="2026 → 2027"
 d.text((W-110-d.textlength(tag,font=font(30,False)),62),tag,font=font(30,False),fill=MUTED)
 d.line((110,125,1810,125),fill=(70,71,75),width=2)
 k=c["kind"]; note=c.get("note",""); bottom=735 if note else 825
 if k=="title":
  if c.get("number"):
   d.text((125,285),c["number"],font=font(330),fill=YELLOW)
   d.text((740,320),c["kicker"],font=font(54),fill=YELLOW)
   block(d,c["title"],(740,410,1810,700),112,align="left")
  else:
   block(d,c["kicker"],(110,230,1810,350),56,YELLOW)
   block(d,c["title"],(110,360,1810,610),132)
   block(d,c.get("subtitle",""),(110,640,1810,760),52,MUTED,False)
 else:
  block(d,c["title"],(110,155,1810,280),70,align="left")
  if k=="big":
   block(d,c["big"],(110,290,1810,550),c.get("bigsize",190),YELLOW)
   block(d,c.get("sub",""),(130,555,1790,bottom),64,WHITE,False)
  elif k=="cols":
   cs=c["cols"]; gap=45; top=310; cw=(1700-gap*(len(cs)-1))/len(cs); end=bottom-10
   for i,(h,body,foot) in enumerate(cs):
    x=110+i*(cw+gap)
    d.rounded_rectangle((x,top,x+cw,end),radius=22,fill=PANEL)
    if not body:
     block(d,h,(x+15,top,x+cw-15,end),70,YELLOW); continue
    d.rectangle((x+40,top+38,x+120,top+46),fill=YELLOW if i==0 else WHITE)
    block(d,h,(x+40,top+65,x+cw-40,top+145),48,YELLOW if i==0 else WHITE)
    if foot:
     mid=top+150+(end-top-150)*0.48
     block(d,body,(x+40,top+145,x+cw-40,mid),68)
     block(d,foot,(x+40,mid+5,x+cw-40,end-15),38,MUTED,False)
    else: block(d,body,(x+40,top+145,x+cw-40,end-30),76)
  elif k=="timeline":
   its=c["items"]; n=len(its); gap=40; cw=(1700-gap*(n-1))/n
   d.line((190,390,1730,390),fill=(95,96,100),width=5)
   for i,(a,b) in enumerate(its):
    x=110+i*(cw+gap)
    d.ellipse((x+cw/2-18,372,x+cw/2+18,408),fill=YELLOW)
    block(d,a,(x,430,x+cw,555),76,YELLOW)
    d.rounded_rectangle((x,565,x+cw,bottom),radius=20,fill=PANEL)
    block(d,b,(x+25,580,x+cw-25,bottom-15),56)
  elif k=="bars":
   for i,(a,v,label) in enumerate(c["bars"]):
    y=340+i*195
    d.text((120,y+25),a,font=font(58),fill=WHITE)
    x=440; maxw=1030
    d.rounded_rectangle((x,y,x+maxw,y+125),radius=12,fill=PANEL)
    d.rounded_rectangle((x,y,x+maxw*v/100,y+125),radius=12,fill=YELLOW if i==c["highlight"] else (225,225,220))
    d.text((1500,y+8),label,font=font(76),fill=WHITE)
  elif k=="list":
   for i,it in enumerate(c["items"]):
    y=330+i*220
    d.rounded_rectangle((160,y,1760,y+180),radius=22,fill=PANEL)
    d.ellipse((205,y+72,241,y+108),fill=YELLOW)
    block(d,it,(285,y+10,1710,y+170),68,align="left")
 if note: block(d,note,(110,755,1810,845),42,MUTED,False)
 if c.get("src"):
  groups={}
  for s in c["src"]: groups.setdefault(names[s],[]).append(s)
  source=("Sources: " if LANG=="en" else "来源：")+("; " if LANG=="en" else "；").join("".join(f"[{s}]" for s in v)+" "+n for n,v in groups.items())
  d.line((110,858,1810,858),fill=(60,61,65),width=2)
  n=26
  while d.textlength(source,font=font(n,False))>1700: n-=1
  d.text((110,871),source,font=font(n,False),fill=MUTED)
 im.save(CARD_DIR/f"{key}.png",optimize=True)

cues={
"1":{
1:[("opening",None)],
3:[("event01",None),("timeline_models","四月")],
4:[("openclaw",None)],
5:[("event02",None),("math","十一月二十日")],
6:[("event03",None),("spend100","十二月二十一日"),("al4","十月")],
7:[("metr",None)],8:[("openai2028",None)],
9:[("event04",None),("medical","十月")],
10:[("event05",None),("infra","据路透社")],
11:[("datacenter",None)],
12:[("event06",None),("ipo","十一月")],
13:[("event07",None),("layoffs","美国就业")],
14:[("event08",None),("hf_intro","七月"),("hf700","独立调查")],
15:[("gemini",None)],
16:[("event09",None),("regulation_eu","八月二日")],
17:[("regulation",None)],
18:[("event10",None),("pew","美国皮尤")]},
"2":{
3:[("pred_super1",None)],4:[("pred_super",None)],
5:[("pred_robots",None)],6:[("pred_jobs",None)],
7:[("pred_invest",None)],8:[("pred_risk",None)],
9:[("pred_cyber",None)],10:[("pred_summary",None)],
14:[("tip1",None)],15:[("tip2",None)],
16:[("tip3",None),("tip_scam","还有")],
18:[("end","欢迎订阅")]}}

def frame(video,t):
 data=subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",str(video),"-frames:v","1","-f","image2pipe","-vcodec","png","-"])
 return Image.open(io.BytesIO(data)).convert("RGB")

def thumbnail():
 import subprocess,sys
 subprocess.run([sys.executable,str(B/"make_thumbnails.py")],check=True)


def upload():
 text=SRC.read_text(encoding="utf-8")
 title=re.search(r"\*\*最终标题：\*\*\s*(.+)",text).group(1).strip()
 sec=text.split("## 7.",1)[1].split("## 8.",1)[0]
 blocks=re.findall(r"\x60{3}text\n(.*?)\n\x60{3}",sec,re.S)
 desc,tags=blocks
 assert "克隆声音" in desc and "[26]" in desc
 (B/"upload.txt").write_text(f"TITLE\n{title}\n\nDESCRIPTION\n{desc}\n\nTAGS\n{tags}\n",encoding="utf-8")
 (B/"upload.json").write_text(json.dumps(dict(title=title,description=desc,tags=tags),ensure_ascii=False,indent=2),encoding="utf-8")
 print("upload lengths",len(title),len(desc),len(tags))

def describe(c):
 k=c["kind"]
 if k=="title": return c["title"]
 if k=="big": return c["title"]+" — "+c["big"]+"；"+c.get("sub","").replace("\n","")
 if k=="cols": return c["title"]+" — "+" / ".join(a+("："+b.replace("\n","") if b else "") for a,b,_ in c["cols"])
 if k=="timeline": return c["title"]+" — "+" / ".join(a+" "+b.replace("\n","") for a,b in c["items"])
 if k=="bars": return c["title"]+" — "+" / ".join(a+" "+l for a,_,l in c["bars"])
 return c["title"]+" — "+" / ".join(c["items"])

def main():
 (B/"cards").mkdir(exist_ok=True)
 for key,c in cards.items(): render(key,c)
 mapping={}
 lines=["# 画面计划","","来源：final-locked.md。本机未找到可用的对应新闻截图，因此全部使用文字和数字卡片。","",
 "两部分之间的 1.5 秒停顿显示 cards/part2.png。结尾从“欢迎订阅 AI Frontline”起显示 cards/end.png，并在语音结束后停留 3 秒。",""]
 for p,segs in parts.items():
  mapping[p]={}
  lines += [f"## 第 {p} 部分","","| 段落 | 旁白开头 | 脚本画面 | 使用的静态画面 |","|---|---|---|---|"]
  for s in segs:
   i=s["id"]
   if i not in cues[p]:
    if s["type"]=="narration": raise ValueError(f"missing {p}:{i}")
    continue
   arr=[]
   for key,a in cues[p][i]:
    if key not in cards: raise ValueError(key)
    pos=s["text"].find(a) if a else 0
    if pos<0: raise ValueError(f"anchor {a} missing: {s['text']}")
    arr.append(dict(card=key,index=pos))
   mapping[p][str(i)]=arr
   shown="<br>".join(f"cards/{x['card']}.png — {describe(cards[x['card']])}" for x in arr)
   if s["type"]=="avatar": shown="数字人 → "+shown
   lines.append(f"| {p}-{i+1:02d} · {s['chapter']} | {s['text'][:28]}… | {s['visual']} | {shown} |")
  lines.append("")
 (B/"visual-map.json").write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding="utf-8")
 (B/"visual-plan.md").write_text("\n".join(lines),encoding="utf-8")
 thumbnail(); upload()
 keys=list(cards)
 for page in range(0,len(keys),20):
  sheet=Image.new("RGB",(1600,1250),(70,70,70)); d=ImageDraw.Draw(sheet)
  for j,key in enumerate(keys[page:page+20]):
   im=Image.open(B/"cards"/f"{key}.png"); im.thumbnail((400,225))
   x=(j%4)*400; y=(j//4)*250
   sheet.paste(im,(x,y)); d.text((x+5,y+225),key,font=font(20),fill=WHITE)
  sheet.save(B/f"contact-{page//20+1}.jpg",quality=88)
 print(len(cards),"cards")

if __name__=="__main__": main()
