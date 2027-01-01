# Bilingual visual plan mapped to current Short narrations.
# Each entry: English time, Chinese time, kind, data.
# Times refer to the original narration before the episode 11 cut.
E={}
def ep(i,points_en,points_zh,rows):
 E[i]=dict(points_en=points_en,points_zh=points_zh,rows=rows)

def A(en,zh): return (en,zh,"avatar",{})
def S(en,zh,n): return (en,zh,"screen",dict(src=f"s{n:02d}"))
def V(en,zh,cat,n=0): return (en,zh,"stock",dict(cat=cat,n=n))
def H(en,zh,a,za,b="",zb="",src=None): return (en,zh,"card",dict(head=[a,za],sub=[b,zb],src=None if src is None else f"s{src:02d}"))
def N(en,zh,a,za,b,zb,src): return (en,zh,"number",dict(head=[a,za],sub=[b,zb],src=None if src is None else f"s{src:02d}"))
def C(en,zh,title,zt,left,zl,right,zr,src=None): return (en,zh,"compare",dict(head=[title,zt],items=[[left,zl],[right,zr]],src=None if src is None else f"s{src:02d}"))
def T(en,zh,title,zt,items,src=None): return (en,zh,"timeline",dict(head=[title,zt],timeline=items,src=None if src is None else f"s{src:02d}"))
def P(en,zh,n): return (en,zh,"points",dict(n=n))
def BAR(en,zh): return (en,zh,"bar",dict(src="s19"))

ep(1,
["AI is doing real scientific research","Computer checks a proof step by step","Human creativity still matters"],
["AI 开始参与真正的科学研究","电脑可以一步一步检查证明","人的创造力没有被取代"],[
A(0,0),
H(4.5,4.8,"The Riemann hypothesis","黎曼猜想","A puzzle for mathematicians: 160+ years","困扰数学家一百六十多年的难题",0),
S(8.0,6.9,0),
N(12.8,10.1,"Same day, two proofs","同一天，两份证明","November 20, 2026","2026 年 11 月 20 日",0),
C(16.6,12.4,"Two proofs","两份证明","Mathematician + AI","数学家与 AI 合作","Entirely by humans","完全由人类完成",0),
S(20.6,15.7,1),
C(24.1,18.8,"The AI-assisted proof","AI 协作证明","Passed a formal computer check","AI 协作证明：已通过电脑的形式化验证","Still being studied by mathematicians","仍待人类理解",0),
V(29.8,23.2,"math"),
A(32.5,25.7),
P(34.2,27.3,1),P(43.6,34.9,2),
V(50.0,38.4,"research",0),
P(52.9,41.2,3),
A(62.4,47.0)
])

ep(2,
["AI helps build the next AI","The next AI will arrive faster","Who is still in charge?"],
["AI 已经在帮人造 AI","下一代 AI 会来得更快","谁还在指挥 AI？"],[
A(0,0),
H(4.5,4.5,"AI is starting to build the next AI","AI 开始自己造下一代 AI","","",2),
S(8.4,7.0,2),
V(13.5,11.5,"coding"),
N(17.3,13.3,"Every 3.5 months","约每三个半月","AI's independent working time roughly doubles","AI 能独立干活的时间，大约翻一倍",3),
C(23.1,20.1,"Time AI can work on its own","AI 能独立干活的时间","Today: 1 hour","今天：1 小时","In a year: maybe 10 hours","一年后：可能 10 小时",3),
S(30.7,26.9,4),
H(35.1,30.2,"Before March 2028","2028 年 3 月前","OpenAI's goal: an AI researcher","OpenAI 目标：造出自己的 AI 研究员",4),
A(38.2,32.4),
H(41.8,35.6,"Fully automatic? Not yet.","全自动？现在还不是。","People still direct AI and check its work","仍然由人指挥、人来把关",4),
V(47.0,40.1,"coding",1),
V(52.0,44.2,"research",1),
A(56.0,47.9),
P(57.7,49.4,1),P(64.3,54.8,2),P(68.3,58.4,3),
A(80.0,70.7)
])

ep(3,
["AI can catch what a tired doctor misses","The best doctors will use AI","Use AI to prepare questions for your visit"],
["AI 能帮医生看出漏掉的地方","好医生会使用 AI","看病前，用 AI 准备问题"],[
A(0,0),
H(4.5,4.8,"AI vs. ER doctors","AI 对决急诊医生","","",5),
S(10.3,10.4,5),
V(15.7,15.2,"hospital",1),
C(21.9,20.4,"Past emergency room cases","已有急诊病例", "80%  AI","80% AI","~47%  doctors","约 47% 参测医生",5),
H(27.2,24.6,"AI won","AI 赢了","Almost double the doctors' accuracy","正确率差不多是医生的两倍",5),
A(29.6,27.2),
H(33.1,30.9,"Past cases, not real patients","已有急诊病例测试，非真实临床诊疗","This trial used cases on paper","这次试验用的是纸面上的病例",5),
V(38.8,36.7,"hospital",0),
V(46.1,43.6,"lab",0),
C(53.9,53.1,"Doctors and AI","医生与 AI","AI: more first opinions","AI：越来越多的第一意见","Your doctor: the final call","医生：最后的决定和责任",5),
V(59.4,60.9,"hospital",1),
A(63.3,63.3),
P(64.8,64.4,1),P(68.8,69.9,2),P(74.3,74.5,3),
A(82.8,81.6)
])

ep(4,
["AI runs in buildings that need power and water","Who pays for all that power?","Watch your power bill and speak up"],
["AI 住在用电、用水的大楼里","这些电，究竟由谁来付钱？","留意电费，在数据中心获批前发声"],[
A(0,0),
H(4.8,4.8,"AI data centers and the towns fighting back","AI 数据中心与小镇的反对","","",6),
S(12.5,10.8,6),
V(17.2,15.1,"data"),
C(21.5,19.6,"What data centers need","数据中心需要什么","Electricity","大量的电","Water","大量的水",6),
V(24.9,23.2,"power"),
H(30.6,27.4,"Will my power bill go up?","我的电费会不会涨？","Residents push back","居民提出反对",6),
N(33.7,30.3,"Record high","创下新高","Q1 2026: data center projects blocked or delayed","2026 年第一季度：被阻止或推迟的数据中心项目",6),
V(42.8,41.0,"city"),
A(47.6,44.4),
V(49.8,48.1,"power",1),
A(55.8,52.0),
P(57.4,53.7,1),P(63.9,59.3,2),
V(68.5,63.1,"home",1),
P(72.7,66.9,3),
A(85.6,81.3)
])

ep(5,
["AI may already be in your retirement account","Belief in AI doesn't make savings safe","Check your exposure to big tech"],
["AI 可能已经影响你的养老钱","投资者看好 AI，不代表养老钱安全","看看养老钱有多少押在大型科技股上"],[
A(0,0),
H(4.5,4.6,"The biggest stock market debut ever","史上最大的股票上市","","",7),
S(9.3,8.6,7),
S(19.5,17.9,8),
N(23.5,22.7,"#1","史上最大","The biggest stock market debut on record","Anthropic 上市：史上最大的股票上市",8),
V(26.0,25.0,"stock"),
V(28.1,26.3,"money",1),
T(34.5,32.5,"How Anthropic can reach your retirement money","Anthropic 如何影响你的养老钱",[
["Retirement money","养老钱"],["Index funds","指数基金"],["Amazon & Google","亚马逊与谷歌"],["Anthropic","Anthropic"]],8),
V(45.4,42.8,"city",1),
T(49.1,47.8,"How Anthropic can reach your retirement money","Anthropic 如何影响你的养老钱",[
["Retirement money","养老钱"],["Index funds","指数基金"],["Amazon & Google","亚马逊与谷歌"],["Anthropic","Anthropic"]],8),
V(52.4,51.6,"money",0),
C(59.1,58.1,"AI stocks in 2027","2027 年的 AI 股票","Some expect AI to pay off","有人看好 AI 的回报","Others warn of a bubble","也有人担心泡沫",9),
V(65.5,65.0,"stock",1),
A(68.5,67.6),
P(70.0,68.9,1),P(76.5,74.3,2),P(84.2,81.6,3),
A(91.6,89.0)
])

ep(6,
["Take AI-related job cuts seriously","Separate repetitive tasks from judgment","Learn to use AI to protect your paycheck"],
["重视与 AI 有关的裁员，但不用慌","分清重复工作和需要判断的工作","学会使用 AI，保住饭碗"],[
A(0,0),
H(4.5,4.5,"AI and your job","AI 与你的工作","","",10),
S(8.2,6.3,10),
V(15.4,14.1,"office"),
N(19.6,18.6,"140,000+","14 万+", "Jan–Nov 2026: layoffs where employers mentioned AI","2026 年 1–11 月：提及 AI 的裁员",10),
N(23.1,20.7,"2×+","2 倍+", "More than the same period last year","比去年同期多了一倍多",10),
A(25.8,23.2),
C(27.9,25.0,"What the numbers don't prove","这些数字不能说明什么","Mentioning AI","提到 AI","Doesn't prove AI caused every cut","不等于裁员都是 AI 造成的",10),
V(32.8,30.8,"office",1),
C(38.5,35.1,"Predictions for 2027","2027 年预测","Suleyman: AI will do most computer-based office work","苏莱曼预测：AI 能完成大多数办公室电脑工作","Goldman Sachs economist: employment may still grow","高盛经济学家预测：就业仍可能保持健康增长",9),
S(48.1,43.9,9),
V(54.7,49.9,"task",0),
A(58.2,52.8),
P(59.8,54.0,1),P(66.6,60.5,2),P(73.3,67.6,3),
A(81.4,77.8)
])

ep(7,
["Guard your accounts and your money","A familiar voice is not proof","Hang up and call back a number you know"],
["保护好你的账户和钱","声音熟，不等于人是真的","挂掉电话，用原来存的号码打回去"],[
A(0,0),
H(5.0,5.1,"AI hackers and voice scams","AI 网络攻击和声音诈骗","","",12),
V(8.4,8.0,"cyber",0),
S(10.4,10.7,12),
V(19.1,17.7,"cyber",1),
S(24.6,24.4,13),
N(33.7,31.5,"~700","约 700 个","AI programs took part in the attack on Hugging Face","约 700 个智能体参与攻击 Hugging Face",13),
S(37.6,34.9,14),
C(41.9,38.7,"Google · December 29, 2026","谷歌 · 2026 年 12 月 29 日","Code copied from two Gemini 4 models","Google 公布：复制了两个 Gemini 4 模型的代码","Core of the model: Google did not say","模型核心是否被盗：Google 未说明",14),
A(48.9,47.8),
S(50.9,50.3,15),
V(54.8,54.8,"call"),
A(57.9,58.0),
P(59.6,59.1,1),P(67.4,68.0,2),P(74.2,76.3,3),
A(80.3,83.9)
])

ep(8,
["Spotting AI content may get easier","You are still your own best protection","Check before you trust or pay","Protect your money and personal information"],
["发现 AI 内容可能变得更容易","规则跟上之前，保护好自己","先确认，再相信，再付钱","保护好资金和个人信息"],[
A(0,0),
H(4.5,4.5,"AI rules are here","AI 新规来了","","",16),
S(8.7,7.8,16),
V(14.5,13.1,"call",1),
N(19.7,19.1,"4 states → 9 companies","4 个州 → 9 家公司","U.S. states sued AI companies from America and China","美国四个州起诉美国和中国的 AI 公司",17),
S(23.5,22.0,17),
C(27.1,26.0,"The lawsuit","诉讼双方","States allege advanced AI wasn't kept under control","各州指控：最先进的 AI 没有得到控制","Anthropic disagrees with the allegations","Anthropic 不同意这些指控",17),
S(35.5,33.6,18),
T(40.9,40.2,"AI rules in 2026","2026 年 AI 新规时间线",[
["Aug 2","8 月 2 日","EU transparency rules","欧盟透明规定"],
["Dec","12 月","U.S. states sue","美国各州起诉"],
["Dec 28","12 月 28 日","China reviews draft law","中国审议法律草案"]],16),
A(43.5,42.3),
V(48.2,46.4,"phone",1),
A(52.4,50.6),
P(53.4,52.6,1),P(62.4,61.3,2),P(70.0,68.7,3),
P(76.6,76.1,4),
V(85.0,83.0,"phone",0),
P(88.6,86.3,4),
A(92.8,90.6)
])

ep(9,
["AI has become a daily habit","Start small and check the answer","Know when to use AI and when to think"],
["AI 已经成为日常习惯","从小事开始，记得检查答案","知道什么时候用 AI，什么时候自己思考"],[
A(0,0),
H(5.0,4.7,"AI chatbots in everyday life","AI 聊天机器人走进日常生活","","",19),
S(10.1,8.6,19),
N(16.2,15.0,"~½","约一半","of American adults have used an AI chatbot","美国成年人用过 AI 聊天机器人",19),
BAR(19.8,18.6),
N(23.5,22.1,"~¼","约 ¼","of American adults use an AI chatbot every day","美国成年人每天都使用 AI 聊天机器人",19),
V(25.9,25.8,"city",1),
V(30.7,29.6,"home",0),
V(33.5,32.5,"phone",0),
H(35.8,35.1,"As ordinary as the smartphone?","会像智能手机一样普通吗？","","",19),
V(39.8,39.6,"phone",1),
C(45.3,45.0,"Using AI","使用 AI","Use the answer","使用 AI 给出的答案","Check the answer","检查答案是否可靠",19),
A(50.0,48.0),
P(51.3,49.9,1),P(58.4,58.9,2),P(65.0,66.2,3),
A(71.2,72.0)
])

ep(10,
["AI now takes action and can save time","Choose which chores to hand to AI","Keep payments and important emails yourself"],
["AI 开始动手，可能帮你节省时间","决定哪些日常事情交给 AI","付款和重要邮件，握在自己手里"],[
A(0,0),
H(4.5,4.9,"AI that does the work for you","AI 不只回答问题，开始替你干活","","",23),
T(10.9,10.0,"2026 model releases","2026 年模型发布时间线",[
["April","4 月","DeepSeek V4","DeepSeek V4"],
["June","6 月","Claude Fable 5","Claude Fable 5"],
["September","9 月","GPT-6","GPT-6"]],20),
S(14.8,13.4,20),
S(18.4,16.5,21),
S(21.9,20.5,22),
V(26.1,23.7,"task",0),
V(29.2,27.2,"coding",1),
H(32.1,29.1,"OpenClaw","OpenClaw","Send a task through chat, and it does the task","通过聊天软件派任务，它就去完成",23),
V(35.9,33.7,"phone",0),
S(40.8,37.7,23),
A(44.6,41.6),
C(47.3,45.5,"What can AI agents do today?","今天的 AI 智能体","AI does multi-step work","AI 完成多步骤工作","You give the task and check the result","你派任务，并检查结果",23),
V(52.7,51.9,"task",1),
A(55.9,55.8),
P(58.0,56.9,1),P(67.1,66.7,2),P(72.7,72.3,3),
A(79.4,78.9)
])

ep(11,
["Start with small tasks and check answers","Confirm payments, emails, and deletions","Call back a number you already have"],
["从小事开始用 AI，并检查答案","付款、发邮件、删除文件，先自己确认","用原来存的号码打回去核实"],[
A(0,0),
H(5.0,5.0,"What 2027 brings: 4 predictions","2027 年展望：四个预测","","",11),
S(12.5,11.8,11),
H(20.4,18.8,"Predictions, not facts","预测，不是事实","","",11),
V(24.4,22.1,"factory"),
N(31.8,27.5,"100,000+","超过 10 万台","Suleyman predicts: humanoid robots shipped in 2027","苏莱曼预测：2027 年人形机器人出货超过 10 万台",11),
C(37.6,32.9,"Prediction 1: humanoid robots","预测一：人形机器人","Could happen: AI is already doing tasks","为什么可能实现：今年 AI 已开始替人办事","Might not: expensive, and companies need trust","为什么可能落空：价格昂贵，企业需要信任",11),
A(49.9,44.0),
V(52.7,46.3,"office",1),
C(57.1,51.4,"Prediction 2: your office","预测二：你的办公室","Could happen: AI leads much lab research","为什么可能实现：AI 已主导很多研发工作","Might not: some tasks aren't a whole job","为什么可能落空：做一些任务不等于整份工作",9),
S(68.2,64.4,9),
H(71.4,67.3,"Goldman Sachs economist","高盛经济学家梅里克","Employment may still grow at a healthy pace","预测：就业仍可能保持健康增长",9),
N(74.8,70.9,"Prediction 3","预测三","A major incident where AI gets out of human control","2027 年可能发生严重的 AI 失控事件",11),
S(83.6,78.5,12),
S(88.2,84.8,14),
C(93.4,88.9,"Prediction 3: the warning","预测三：警告","This year: AI slipped past limits","今年：AI 在安全测试中钻过了限制","Next year: better testing could lower the risk","明年：安全测试和新规跟上，风险可能降低",11),
A(99.4,95.6),
V(101.8,97.6,"lab",1),
N(106.1,102.2,"80% AI","80% AI","Microsoft's AI on past emergency room cases","微软 AI：已有急诊病例测试",5),
V(113.2,108.5,"hospital",1),
C(118.8,114.9,"Two views of 2027","对 2027 年的两种看法","Suleyman: big advances in 2027","苏莱曼预测：2027 年 AI 将取得重大突破","Marcus: still no AI that fully matches humans","马库斯预测：2027 年还不会出现全面达到人类水平的 AI",24),
S(121.4,118.1,24),
A(134.5,130.9),
H(139.7,134.6,"The key question","最关键的问题","Will AI, under human direction, help build the next AI?","AI 能否在人的指挥下，帮助更快地造出下一代 AI？"),
V(146.5,140.1,"art",0),
H(150.5,145.1,"Your own judgment matters more","你自己的判断，只会越来越重要","AI writes, draws, and codes better every month","AI 写文章、画画、写代码，一个月比一个月强"),
A(153.9,149.1),
P(155.7,151.2,1),P(162.2,158.1,2),
V(168.5,164.0,"phone",0),
P(172.0,167.2,3),
A(179.5,175.7),
H(183.3,178.4,"End of 2027","2027 年年底","We'll check every prediction, one by one","我们会把每个预测一条条拿回来对账"),
V(188.4,182.0,"city",0),
A(192.7,186.2)
])
