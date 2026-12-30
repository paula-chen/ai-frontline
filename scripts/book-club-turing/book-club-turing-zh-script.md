# 读书会（中文版）：图灵《计算机器与智能》（1950）

旁白：Paula，第一人称，普通话（语音合成 zh-CN-XiaoxiaoNeural）。本脚本是英文版 `/workspace/aifrontline/book-club-2/segments.json` 的中文翻译，逐段对应。可直接编辑；修改某段文字后，重新合成该段语音即可。


## 1. 机器能思考吗？  （0:00）

**s01** · 画面：library shelves; person reading a book

有一个问题，听起来很简单，其实一点也不简单：机器能思考吗？一九五零年，英国数学家艾伦·图灵在《心灵》期刊上发表了一篇论文，叫《计算机器与智能》。文章开头，问的正是这个问题。而他对这个问题所做的事情，直到今天，还影响着我们谈论人工智能的方式。

<sub>English: Here's a question that sounds simple, and turns out to be anything but. Can machines think? In 1950, the British mathematician Alan Turing published a paper in the journal Mind, called "Computing Machinery and Intelligence." It opens with that exact question. And what he did with it still shapes how we talk about artificial intelligence today.</sub>

**s02** · 画面：hands typing on a phone; person using a smartphone

我是Paula。我在计算机技术领域工作了四十多年，我觉得每个人都应该至少认识一下这篇论文。所以在这期读书会里，我会用平实的话带你读一遍：他设计的游戏，他回应的反对意见，他的预测，还有到了今天，你能在手机上和机器聊天的时候，这些想法还站不站得住。

<sub>English: I'm Paula. I've worked in computer technology for more than forty years, and I think everyone should meet this paper at least once. So in this Book Club episode, I'll walk you through it in plain language: the game he invented, the objections he answered, his prediction, and how it holds up now that you can chat with a machine on your phone.</sub>

**s03** · 画面：student making notes; person writing in a notebook

图灵一开始就指出了一个陷阱。要回答这个问题，你得先定义什么是“机器”，什么是“思考”。他说，如果按照人们平常使用这两个词的方式来定义，最后就会像盖洛普民意调查那样，去找答案。他的判断是：“但这是荒唐的。”所以，他换了一个问题，一个“和原问题密切相关，而且用词相对明确”的问题。

<sub>English: Turing starts by pointing out a trap. To answer the question, you'd first have to define "machine" and "think." And if you go by how people normally use the words, he says, you end up looking for the answer in something like a Gallup poll. His verdict: "But this is absurd." So instead, he replaces the question with another one, "which is closely related to it and is expressed in relatively unambiguous words."</sub>


## 2. 模仿游戏  （1:18）

**s04** · 画面：two business people walking and talking; group talking

这个新问题，是以一个游戏的形式出现的，他称之为模仿游戏。游戏有三个人：一个男人，叫A；一个女人，叫B；还有一个提问者，叫C，男女都可以。提问者坐在另一个房间里。他的任务，是弄清楚另外两个人谁是男人，谁是女人。他只知道他们的代号，X和Y。

<sub>English: The new question comes as a game, which he calls the imitation game. It's played with three people: a man, called A, a woman, called B, and an interrogator, called C, who can be either sex. The interrogator sits in a separate room. His job is to figure out which of the other two is the man and which is the woman. He knows them only by labels, X and Y.</sub>

**s05** · 画面：woman writing in a notebook; hands writing on paper

他用书面的方式向他们提问。图灵举的例子是：“请X告诉我，他或她的头发有多长？”关键在这里：男人的任务，是让提问者猜错。所以他可能会回答：“我的头发是短发，最长的几缕大约九英寸。”女人的任务，是帮助提问者，大概就是说实话。她甚至可以加上一句：“我才是女人，别听他的！”可是男人也可以说类似的话。

<sub>English: He asks them questions in writing. Turing's example: "Will X please tell me the length of his or her hair?" Here's the twist. The man's job is to make the interrogator guess wrong. So he might answer, "My hair is shingled, and the longest strands are about nine inches long." The woman's job is to help the interrogator, probably by telling the truth. She can even add, "I am the woman, don't listen to him!" But the man can say the same kind of thing.</sub>

**s06** · 画面：hands typing on a typewriter; typewriter close up

为什么要用写的？因为声音会暴露身份。图灵说，回答应该写下来，“最好是用打字机打出来”，最理想的是用连接两个房间的电传打字机。记住这一点，因为这基本上就是今天的聊天窗口。

<sub>English: Why writing? Because a voice would give the game away. Turing says the answers should be written, "or better still, typewritten," ideally through a teleprinter connecting the two rooms. Keep that in mind, because it's basically what a chat window is.</sub>

**s07** · 画面：man thinking while playing chess; chess board

接下来，是整篇论文的关键一步。图灵问：“当一台机器在这个游戏里扮演A的角色时，会发生什么？”提问者判断错误的次数，会不会和男人来扮演时一样多？他说，这些问题，就代替了原来的“机器能思考吗？”

<sub>English: Then comes the move the whole paper turns on. Turing asks: "What will happen when a machine takes the part of A in this game?" Will the interrogator decide wrongly as often as when a man is playing? Those questions, he says, replace the original, "Can machines think?"</sub>

**s08** · 画面：chess pieces; person at a laptop

注意他做了什么。他没有问机器内部发生了什么。他问的是，机器能不能把一场对话进行得足够好，好到一个人无法可靠地把它分辨出来。他还解释了为什么这样是公平的。这样的安排，在“人的身体能力和智力之间划出了一条相当清楚的界线”。我们不会因为一台思考机器长得不像人就否定它，就像我们不会因为一个人跑不过飞机就否定他一样。

<sub>English: Notice what he did. He didn't ask what's going on inside the machine. He asked whether it can hold a conversation well enough that a person can't reliably tell it apart. And he explains why that's fair. The setup draws "a fairly sharp line between the physical and the intellectual capacities of a man." We don't judge a thinking machine by whether it looks human, any more than we'd judge a person by whether they can race an aeroplane.</sub>

**s09** · 画面：chess board overhead; student studying

他甚至给出了几个示例问题。“请以福斯桥为题，给我写一首十四行诗。”回答是：“这个就算了吧，我从来不会写诗。”然后是一道加法题，停顿了大约三十秒之后才回答，而且答错了：十万五千六百二十一。换句话说，一台参加游戏的机器，不会努力成为一台完美的计算器。它会努力听起来像一个人。

<sub>English: He even gives sample questions. "Please write me a sonnet on the subject of the Forth Bridge." The answer: "Count me out on this one. I never could write poetry." Then an addition problem, answered after a pause of about thirty seconds, and wrongly: 105621. A machine playing the game, in other words, wouldn't try to be a perfect calculator. It would try to sound like a person.</sub>


## 3. 图灵的预测  （3:52）

**s10** · 画面：programmer working on computers; screens with code

在回应批评者之前，图灵先坦白地说出了自己的看法。而且他很谨慎，称之为一种信念，而不是证明。他写道：“我相信，大约五十年后，人们将能够为存储容量约为十的九次方的计算机编写程序，让它们把模仿游戏玩得很好，好到一个普通的提问者在提问五分钟之后，正确辨认的机会不超过百分之七十。”

<sub>English: Before dealing with the critics, Turing tells you plainly what he believes. And he's careful to call it a belief, not a proof. He writes: "I believe that in about fifty years' time it will be possible, to programme computers, with a storage capacity of about" ten to the ninth, "to make them play the imitation game so well that an average interrogator will not have more than 70 per cent chance of making the right identification after five minutes of questioning."</sub>

**s11** · 画面：close up of code on a screen; software developer

我们来拆开看看。从一九五零年往后五十年，就是二零零零年。那个存储量大约是十亿比特，差不多一百二十五兆字节，按今天的标准来说很小。再注意那个百分之七十。他不是说机器每次都会赢。他是说，在仅仅五分钟的提问之后，提问者答对的比例不会超过百分之七十。

<sub>English: Let's unpack that. Fifty years from 1950 is the year 2000. The storage figure is about a billion bits, roughly a hundred and twenty-five megabytes, tiny by today's standards. And notice the seventy percent. He isn't saying the machine wins every time. He's saying the interrogator would be right no more than seventy percent of the time, after just five minutes of questions.</sub>

**s12** · 画面：people walking in a city street; busy street

他还提出了第二个预测，关于语言，而不是表现。他说，原来那个问题“太没有意义，不值得讨论”。但是：“我相信，到本世纪末，人们使用词语的方式和一般有教养的看法，会发生很大的改变，以至于人们可以说机器在思考，而不用担心遭到反驳。”

<sub>English: He adds a second prediction, about language rather than performance. The original question, he says, is "too meaningless to deserve discussion." But: "I believe that at the end of the century the use of words and general educated opinion will have altered so much that one will be able to speak of machines thinking without expecting to be contradicted."</sub>


## 4. 反对意见  （5:11）

**s13** · 画面：teacher talking with a young man; group discussion

接着，图灵做了一件很大方的事。他列出了九种反对他的论点，并逐一回答。其中好几种，每当人们争论聊天机器人的时候，仍然会被提出来。

<sub>English: Then Turing does something generous. He lays out nine arguments against him, and answers each one. Several of them still come up whenever people argue about chatbots.</sub>

**s14** · 画面：old architecture; person reading

第一，神学上的反对：思考属于不朽的灵魂，灵魂是上帝赐给人的，而没有赐给动物或机器。图灵用这个反对意见自己的语言来回应，说它似乎限制了上帝能做的事。然后他补充说，他“对神学论证不太信服，不管它们是用来支持什么的”，并回顾了过去人们曾用经文来反对哥白尼。

<sub>English: First, the theological objection: thinking belongs to an immortal soul, given by God to people but not to animals or machines. Turing replies in the objection's own terms, saying it seems to limit what God could do. Then he adds that he's "not very impressed with theological arguments whatever they may be used to support," and recalls how scripture was once used against Copernicus.</sub>

**s15** · 画面：frustrated student at a computer; thoughtful face

第二，“把头埋进沙子里”的反对：机器会思考的后果太可怕了，所以我们还是希望它们不能思考吧。图灵说，这种话很少有人说得这么直白，但它影响着我们大多数人。他的回应很冷淡。他认为这个论点“不够有分量，不需要反驳”。

<sub>English: Second, the heads in the sand objection: the consequences of machines thinking would be too dreadful, so let's hope they can't. Turing says this is seldom said so openly, but it affects most of us. His response is dry. He doesn't think the argument is "sufficiently substantial to require refutation."</sub>

**s16** · 画面：student solving formulas on a blackboard; mathematical notes

第三，数学上的反对。像哥德尔定理这样的结果表明，任何形式系统，因而也就是任何机器，能做的事情是有限的。图灵回答说，机器的局限已经被证明了，但没有人证明过人的头脑自身没有局限。而且，我们自己也常常出错。

<sub>English: Third, the mathematical objection. Results like Gödel's theorem show limits to what any formal system, and so any machine, can do. Turing answers that the limits of machines have been proved, but nobody has proved that human minds have no limits of their own. And we get things wrong often enough ourselves.</sub>

**s17** · 画面：pianist hands; person writing notes

第四，从意识出发的论证。图灵引用了脑外科医生杰弗逊教授的话。杰弗逊在一九四九年说，机器必须“因为感受到的思想和情感，而不是因为符号的偶然组合”写出一首十四行诗，我们才能同意机器等于大脑。图灵说，这种观点推到极端就是唯我论：要确定一台机器在思考，唯一的办法就是成为那台机器。可是我们也无法进入别人的头脑，而我们仍然接受一种礼貌的约定，认为别人是会思考的。

<sub>English: Fourth, the argument from consciousness. Turing quotes the brain surgeon Professor Jefferson, who said in 1949 that a machine would have to write a sonnet "because of thoughts and emotions felt, and not by the chance fall of symbols" before we could agree that machine equals brain. Turing says the extreme version of this is solipsism: the only way to be sure a machine thinks is to be the machine. But we can't get inside anyone else's head either, and we still accept, as a polite convention, that other people think.</sub>

**s18** · 画面：teacher and student; students at university

他把这个游戏比作口试：老师通过口试来判断，学生是真的理解了，还是只是“鹦鹉学舌般地背下来了”。不过，他并没有把这个谜一笔带过：“我不希望给人留下这样的印象，以为我认为意识没有任何神秘之处。”

<sub>English: He compares the game to an oral exam, where a teacher finds out whether a student really understands or has only "learnt it parrot fashion." But he doesn't brush the mystery aside: "I do not wish to give the impression that I think there is no mystery about consciousness."</sub>

**s19** · 画面：friends drinking and talking; people in a cafe

第五，从各种缺陷出发的论证。这类说法是：好吧，机器能做到这些，但你永远造不出一台能做某件事的机器。他列的清单很精彩：“友善、足智多谋、美丽、友好、有主动性、有幽默感、分辨是非、犯错误、坠入爱河、享受草莓加奶油。”他认为，人们这么说，是因为他们见过的机器都很有限，于是就以为所有机器都必然如此。

<sub>English: Fifth, arguments from various disabilities. These say: fine, machines can do all that, but you'll never make one that can do X. His list is wonderful. "Be kind, resourceful, beautiful, friendly, have initiative, have a sense of humour, tell right from wrong, make mistakes, fall in love, enjoy strawberries and cream." He thinks people say this because the machines they've seen were limited, and they assume all machines must be.</sub>

**s20** · 画面：woman writing with pencil; typewriter

第六，洛夫莱斯夫人的反对。阿达·洛夫莱斯在一八四二年写道，巴贝奇的分析机“并不自认为能创造任何东西。凡是我们知道如何命令它去做的事，它都能做。”说白了，就是计算机只会做别人吩咐它做的事。图灵回答说，机器“非常频繁地”让他吃惊，往往是因为他自己没有仔细推算过机器会做什么。

<sub>English: Sixth, Lady Lovelace's objection. Ada Lovelace wrote in 1842 that Babbage's Analytical Engine "has no pretensions to originate anything. It can do whatever we know how to order it to perform." In plain terms, a computer only does what it's told. Turing answers that machines surprise him "with great frequency," often because he didn't carefully work out what they would do.</sub>

**s21** · 画面：scientist in laboratory; programmer working

第七，神经系统的连续性：大脑不是一台数字的、一步一步运作的机器，所以计算机无法复制它。图灵同意两者不同，但他说，在游戏里，提问者无法利用这种差别。第八，行为的非形式性：人不遵循一套固定的规则，所以人不可能是机器。图灵说，这混淆了两种规则：一种是行为准则，是我们知道并且遵守的规则；另一种是行为规律，是支配我们身体的自然规律。

<sub>English: Seventh, continuity in the nervous system: the brain isn't a digital, step-by-step machine, so a computer can't copy it. Turing agrees they're different, but says that in the game, the interrogator couldn't use that difference. Eighth, informality of behaviour: people don't follow a fixed set of rules, so they can't be machines. Turing says this mixes up rules of conduct, which we know and follow, with laws of behaviour, the laws of nature governing our bodies.</sub>

**s22** · 画面：person thinking; city at night

第九，这一点会让人意外：超感官知觉。图灵说，统计证据“至少对心灵感应来说，是压倒性的”，并称这个反对意见“相当有力”。他的解决办法有点开玩笑：把参与者放进一个“能隔绝心灵感应的房间”。今天，大多数科学家并不接受那些证据，所以这个反对意见是最经不起时间考验的一个。

<sub>English: Ninth, and this one surprises people, extrasensory perception. Turing says the statistical evidence, "at least for telepathy, is overwhelming," and calls this argument "quite a strong one." His fix is half joking: put the players in a "telepathy-proof room." Today most scientists don't accept that evidence, so this objection has aged the least well.</sub>


## 5. 会学习的机器  （9:33）

**s23** · 画面：boy studying at home; notebook and writing

讨论完反对意见之后，图灵转向这样一个问题：这样的机器可能怎样造出来。他承认，自己没有很有说服力的正面论证。但他有一个计划。与其给成年人的头脑编程，为什么不给孩子的头脑编程，然后再教育它呢？“大概孩子的头脑就像从文具店买来的笔记本。机制很少，空白页却很多。”

<sub>English: After the objections, Turing turns to how such a machine might be built. He admits he has no very convincing positive argument. But he has a plan. Instead of programming an adult mind, why not program a child's mind, and then educate it? "Presumably the child brain is something like a notebook as one buys it from the stationer's. Rather little mechanism, and lots of blank sheets."</sub>

**s24** · 画面：student making notes; young student reading

他描述了用奖励和惩罚来教学，并说他已经用这样一台“儿童机器”做过一些实验。他还指出，学习机器的老师“往往在很大程度上不知道里面到底在发生什么”，尽管他能预测机器的行为。这听起来很像今天人们谈论大型模型的方式。文章的结尾是这样一句话：“我们只能看到不远的前方，但我们能看到，那里有很多事情需要去做。”

<sub>English: He describes teaching with rewards and punishments, and says he's tried experiments with one such "child machine." He also notes that a teacher of a learning machine "will often be very largely ignorant of quite what is going on inside," even while predicting how it behaves. That sounds a lot like how people talk about today's large models. And he closes with this line: "We can only see a short distance ahead, but we can see plenty there that needs to be done."</sub>


## 6. 今天再看这篇论文  （10:31）

**s25** · 画面：girl chatting on her cell phone; hands texting

那么，它经受住时间的考验了吗？到二零零零年，还没有哪台计算机能在五分钟的对话里，可靠地骗过一个普通的提问者。按这种严格的理解，时间表推迟了。但第二个预测，关于语言的那个，看起来好多了。现在人们经常说“AI认为”之类的话，而且常常没有人反对。

<sub>English: So how does it hold up? By 2000, no computer could reliably fool an average interrogator in a five-minute conversation. On that strict reading, the timetable slipped. But the second prediction, about language, looks much better. People now say things like "the AI thinks" all the time, often without anyone objecting.</sub>

**s26** · 画面：man working on his laptop; typing on a laptop

此外，还有最近的一些测试。二零二五年，研究人员卡梅伦·琼斯和本杰明·伯根进行了他们所说的随机、对照、预先注册的图灵测试。人们同时与另一个人和一台机器进行五分钟的对话，然后判断哪一位对话伙伴是人类。这很接近图灵的三人设置，也接近他设定的五分钟时限。

<sub>English: And then there are recent tests. In 2025, researchers Cameron Jones and Benjamin Bergen ran what they describe as randomised, controlled, preregistered Turing tests. People had five-minute conversations, at the same time, with another person and with a machine, then judged which partner was human. That's close to Turing's three-player setup, and to his five-minute limit.</sub>

**s27** · 画面：hands texting on a smartphone; developer at computer

当GPT-4.5被提示采用一个像人的角色时，有百分之七十三的时候被判断为人类。LLaMa 3.1在同类提示下，有百分之五十六的时候被选为人类。ELIZA和GPT-4o被选中的比例远低于随机水平，分别是百分之二十三和百分之二十一。作者称，这是第一个经验证据，表明一个人工系统通过了标准的三人图灵测试。

<sub>English: When it was prompted to adopt a humanlike persona, GPT-4.5 was judged to be the human 73 percent of the time. LLaMa 3.1, with the same kind of prompt, was picked 56 percent of the time. ELIZA and GPT-4o were picked well below chance, 23 and 21 percent. The authors called it the first empirical evidence of an artificial system passing a standard three-party Turing test.</sub>

**s28** · 画面：thoughtful person; person reading a book

不过，对这个标题要小心。这些只是简短的文字聊天，角色提示起了很大作用，而且研究人员仍然在争论，这样的结果对“思考”说明了什么。图灵自己区分了两件事：机器能不能赢得这个游戏，以及它是不是真的在思考。这个游戏是他用来代替原问题的，并不是内心生活的证明。

<sub>English: Be careful with that headline, though. These were short text chats, with a persona prompt doing a lot of the work, and researchers still debate what such a result tells us about thinking. Turing himself separated two things: whether a machine can win the game, and whether it really thinks. The game was his replacement for the question, not proof of an inner life.</sub>

**s29** · 画面：friends talking; people in discussion

令人惊讶的是，他列出的反对意见，有多少至今仍然存在。“它只做别人吩咐它做的事”，这是洛夫莱斯夫人的观点。“它并不是真的理解，只是在预测词语”，这接近意识论证和鹦鹉学舌式的考试。“它不可能真正有创造力”，这是关于意外的反对意见。而担心后果太可怕的那种忧虑，也并没有消失。

<sub>English: What's striking is how many of his objections are still alive. "It only does what it's told" is Lady Lovelace. "It doesn't really understand, it just predicts words" is close to the consciousness argument and the parrot-fashion exam. "It can't truly be creative" is the surprise objection. And the worry that the consequences would be dreadful hasn't gone away.</sub>

**s30** · 画面：students walking at university; programmer coding

他关于儿童机器的想法，也经受住了时间。今天的聊天机器人，并不是由人事先一行一行写好规则，规定每一句话怎么说。它们是在大量人类文字上训练出来的，然后再通过人的反馈来调整。这不完全是他设想的课堂，但它更接近学习，而不是事先把每一个答案都写出来。

<sub>English: His idea of the child machine also aged well. Today's chatbots aren't programmed line by line with rules for every sentence. They're trained on huge amounts of human writing, and then tuned with feedback from people. That's not exactly his classroom, but it's much closer to learning than to writing out every answer in advance.</sub>


## 7. 我想从中带走的  （13:12）

**s31** · 画面：library shelves; woman reading a book

那么，我想从这篇论文里带走什么呢？图灵并没有解决机器能不能思考的问题。他把这个问题换成了一个我们真正能够检验的问题，而且他认真对待那些反对意见，认真到把它们全部写了下来。七十六年后，我们仍然在玩他的游戏，也仍然在争论，赢得这个游戏到底意味着什么。

<sub>English: So here's what I'd take from this paper. Turing didn't settle whether machines can think. He changed the question into one we could actually test, and he took the objections seriously enough to write them all down. Seventy-six years later, we're still running his game, and still arguing about what winning it would mean.</sub>

**s32** · 画面：hands typing on a phone; person using laptop

如果你看完之后想试一件事，那就打开一个AI聊天窗口，当五分钟的提问者。问它一个有点奇怪的问题，看看它会不会让你意外。然后问问自己图灵真正的问题：如果你分辨不出来，那说明了什么？谢谢你和我一起阅读。我们下期读书会再见。

<sub>English: If you try one thing after this, open a chat with an AI and play interrogator for five minutes. Ask it something odd, and see if it surprises you. Then ask yourself Turing's real question: if you couldn't tell, what would that tell you? Thanks for reading along with me. I'll see you in the next Book Club.</sub>
