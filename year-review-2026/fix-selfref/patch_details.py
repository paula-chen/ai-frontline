import json,copy,shutil
from timeline import *

FIXES={
"专门统计裁员数据的美国公司 Challenger":"专门统计裁员数据的|美国公司 Challenger",
"6 月，Anthropic 发布了 Claude Fable 5":"6 月，Anthropic|发布了 Claude Fable 5",
"路透社报道了微软 AI 部门负责人苏莱曼的预测":"路透社报道了|微软 AI 部门负责人苏莱曼的预测",
"他预测，AI 能完成大多数办公室里用电脑做的工作":"他预测，AI 能完成|大多数办公室里用电脑做的工作",
"2027 年可能发生一起严重的 AI 失控事件":"2027 年|可能发生一起严重的 AI 失控事件",
"谷歌的 Gemini 4 模型代码也被攻击者复制":"谷歌的 Gemini 4 模型代码|也被攻击者复制",
"10 月，微软的 AI 在过去的急诊病例上，赢了医生":"10 月，微软的 AI|在过去的急诊病例上，赢了医生",
}

def correct(ep):
 l=ep["lang"];e=ep["episode"]
 if e==10:
  for s in ep["shots"]:
   if s["kind"]=="timeline":
    for item in s["data"]["timeline"]:
     item[2]=item[2].replace("Deep "+"Seek","Deep"+"Seek")
     item[3]=item[3].replace("Deep "+"Seek","Deep"+"Seek")
 if l=="zh" and e==6 and not any("14 万+" in str(s["data"].get("head")) for s in ep["shots"]):
  row=next(r for r in E[6]["rows"] if r[2]=="number" and r[3]["head"][1]=="14 万+")
  j=next(j for j,s in enumerate(ep["shots"]) if s["kind"]=="stock" and s["start"]==round(14.1*30))
  s=ep["shots"][j];end=s["end"];s["end"]=round(17.3*30)
  ep["shots"].insert(j+1,dict(start=s["end"],end=end,kind="number",data=copy.deepcopy(row[3])))
 if l=="zh" and e==8 and not any(s["kind"]=="timeline" for s in ep["shots"]):
  row=next(r for r in E[8]["rows"] if r[2]=="timeline")
  j=next(j for j,s in enumerate(ep["shots"]) if s["kind"]=="screen" and s["data"].get("src")=="s18")
  s=ep["shots"][j];end=s["end"];s["end"]=round(38.7*30)
  ep["shots"].insert(j+1,dict(start=s["end"],end=end,kind="timeline",data=copy.deepcopy(row[3])))
 if l=="zh":
  for c in ep["captions"]:
   whole=c[2].replace(chr(10),"")
   for k,v in FIXES.items():
    if whole==k:
     c[2]=v.replace("|",chr(10))
 return ep

if __name__=="__main__" and "--test" in __import__("sys").argv:
 for k,v in FIXES.items():
  print([len(x) for x in v.split("|")],v)
  assert all(len(x)<=22 for x in v.split("|"))
