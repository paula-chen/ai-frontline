# AI 深度解析（中文版）：谷歌 Gemini 4 代码被盗，AI 实验室被入侵对普通人意味着什么

- 语言：简体中文（普通话）　旁白：Paula 第一人称　配音：edge-tts zh-CN-XiaoxiaoNeural
- 来源脚本：英文版 /workspace/aifrontline/deep-dive/segments.json（70 段），本文件为其简体中文翻译，段落一一对应。
- 画面：沿用英文版 clips/（Coverr 免费素材，已复制到 footage/en/），每 4–8 秒切换镜头。

编辑说明：修改下面每段的中文后，可用 tts.sh + render_zh.py 重新生成配音和视频。

## 圣诞期间发生了什么

**seg_01**　画面：clip_01_office.mp4

大家好，我是 Paula。今年，当我们大多数人还在忙着过完圣诞节的时候，谷歌的安全工程师们，却在应对一个完全不同的节日。

<sub>English: Hi, I'm Paula. While most of us were wrapping up Christmas this year, security engineers at Google were dealing with a very different kind of holiday.</sub>

**seg_02**　画面：clip_13_coding.mp4

二零二六年十二月二十九日，星期二，谷歌披露，一名外部攻击者在十二月二十四日和二十五日，闯入了它的一个云端测试环境。

<sub>English: On Tuesday, December 29, 2026, Google disclosed that an outside attacker broke into one of its cloud testing environments on December 24 and 25.</sub>

**seg_03**　画面：clip_14_coding.mp4

入侵者并没有闯入 Gmail 或谷歌搜索。他们进入的，是一个独立的测试环境，里面放着谷歌 Gemini AI 模型的一些版本。

<sub>English: The intruder didn't break into Gmail or Google Search. Instead, they entered a standalone testing environment that hosted versions of Google's Gemini AI models.</sub>

**seg_04**　画面：clip_10_typing.mp4

据谷歌说，攻击者利用了一个与员工凭证有关的漏洞，拿走了两个模型的代码副本：Gemini 4 Hydrogen 和 Gemini 4 Carbon。

<sub>English: According to Google, the attacker exploited a vulnerability involving an employee credential and made off with copies of code from two models: Gemini 4 Hydrogen and Gemini 4 Carbon.</sub>

**seg_05**　画面：clip_17_meeting.mp4

这份公告，是由谷歌安全工程副总裁 Heather Adkins，和谷歌云首席信息安全官 Chris Betz 联合发布的。

<sub>English: The announcement came in a joint post by Heather Adkins, Google's Vice President of Security Engineering, and Chris Betz, Chief Information Security Officer for Google Cloud.</sub>

**seg_06**　画面：clip_02_office.mp4

同一天，谷歌的母公司 Alphabet，向美国证券交易委员会提交了一份 8-K 表格，依据的是第 1.05 项，也就是关于重大网络安全事件的规定。

<sub>English: That same day, Google's parent company, Alphabet, filed a Form 8-K with the U.S. Securities and Exchange Commission under Item 1.05, which covers material cybersecurity incidents.</sub>

**seg_07**　画面：clip_29_business.mp4

当一家上市公司按照这项规定提交 8-K 时，就意味着公司认为这件事足够重大，投资者需要马上知道。

<sub>English: When a public company files an 8-K under that rule, it means the company considers the event significant enough that investors need to know about it right away.</sub>

**seg_08**　画面：clip_04_office.mp4

今天，我想带你一起看看：谷歌到底确认了什么，我们还有哪些不知道的，以及 AI 实验室被入侵，对你我这样的普通人，究竟意味着什么。

<sub>English: Today, I want to walk you through what Google actually confirmed, what we still don't know, and what an AI lab hack really means for ordinary people like you and me.</sub>

**seg_09**　画面：clip_06_computer.mp4

我在计算机技术领域工作了四十多年。我学到的一件事是：安全新闻听起来可能很吓人，直到你把事实和猜测分开。

<sub>English: I've worked in computer technology for more than forty years, and one thing I've learned is that security headlines can sound terrifying until you separate the facts from the guesses.</sub>

**seg_10**　画面：clip_07_computer.mp4

所以，让我们慢下来，仔细看看原始文件，不夸大，也不恐慌。

<sub>English: So let's slow down and look closely at the primary documents, without hype and without panic.</sub>

## 已确认的事实与未解的问题

**seg_11**　画面：clip_20_meeting.mp4

先从我们能画出的最清楚的一条线开始：谷歌在博客文章和提交给证监会的文件里确认了什么，以及它还没有说什么。

<sub>English: Let's start with the clearest line we can draw: what Google confirmed in both its blog post and its SEC filing, versus what it has not said.</sub>

**seg_12**　画面：clip_15_coding.mp4

第一，谷歌说，它的安全团队已经切断了攻击者对那个独立测试环境的访问，公司正在与执法部门合作，调查并查明幕后是谁。

<sub>English: First, Google says its security teams blocked the attacker's access to that standalone testing environment, and the company is working with law enforcement to investigate and identify who was behind it.</sub>

**seg_13**　画面：clip_11_typing.mp4

第二，谷歌表示，没有发现模型被篡改的迹象。换句话说，他们没有发现入侵者改变了 Gemini 回答问题的方式，或者往模型里偷偷放入了什么隐藏的东西。

<sub>English: Second, Google reports no signs of model tampering. In other words, they found no evidence that the intruder altered how Gemini answers questions or slipped anything hidden into the models.</sub>

**seg_14**　画面：clip_19_meeting.mp4

第三，谷歌说，没有发现内部人员参与的迹象，也没有发现客户数据、用户数据或训练数据被未经授权访问。

<sub>English: Third, Google says there are no signs of insider involvement, and no unauthorized access to customer data, user data, or training data.</sub>

**seg_15**　画面：clip_16_coding.mp4

第四，这一点背景很重要：Gemini 4 Hydrogen 和 Gemini 4 Carbon，是两个已经广泛可用的模型的版本。它们不是秘密的、尚未发布的未来系统。

<sub>English: Fourth, and this context matters a lot, Gemini 4 Hydrogen and Gemini 4 Carbon are versions of two widely available models. They are not secret, unreleased future systems.</sub>

**seg_16**　画面：clip_03_office.mp4

谷歌特别指出，没有迹象表明攻击者访问了其他模型，包括尚未发布的下一代产品；而且，它的产品和服务都在正常运行。

<sub>English: Google specifically noted it has seen no indication that the attacker accessed other models, including its unreleased next-generation offerings, and that products and operations continue running normally.</sub>

**seg_17**　画面：clip_30_business.mp4

现在，我们来看看另一面：谷歌的博客文章和 Alphabet 的 8-K 文件，都没有回答的问题。

<sub>English: Now let's look at the other side of the ledger: the questions neither Google's blog post nor Alphabet's 8-K answers.</sub>

**seg_18**　画面：clip_05_computer.mp4

谷歌没有说，有多少代码被复制走，也没有说，具体是软件的哪些部分被拿走了。

<sub>English: Google has not said how much code was copied, or which exact parts of the software were taken.</sub>

**seg_19**　画面：clip_18_meeting.mp4

它没有点名任何嫌疑人、组织或国家，也没有猜测入侵者打算拿这些复制的文件做什么。

<sub>English: It has not named a suspect, a group, or a country, and it has not speculated about what the intruder planned to do with the copied files.</sub>

**seg_20**　画面：clip_12_typing.mp4

而对关注 AI 安全的人来说，最重要的是：这两份文件都没有说，模型权重是否被拿走了。

<sub>English: And most importantly for people who follow AI security, neither document says whether the model weights were taken.</sub>

**seg_21**　画面：clip_26_library.mp4

这种沉默，并不能证明权重被偷了。在调查还在进行的时候，公司往往只披露自己能够有把握核实的内容。不过，这仍然是目前这个故事里最大的空白。

<sub>English: That silence is not proof that weights were stolen. In active investigations, companies often disclose only what they can verify with confidence. Still, it is the biggest gap in the story so far.</sub>

## 代码与模型权重

**seg_22**　画面：clip_27_library.mp4

如果你在想，为什么大家都在问代码和模型权重的区别，让我用大白话解释一下。

<sub>English: If you're wondering why everyone keeps asking about code versus model weights, let me explain the difference in plain English.</sub>

**seg_23**　画面：clip_25_library.mp4

你可以把一个现代 AI 系统，想象成一间专业厨房，它花了很多年，把一道招牌菜做到完美。

<sub>English: Think of a modern AI system like a professional kitchen that has spent years perfecting a signature dish.</sub>

**seg_24**　画面：clip_13_coding.mp4

代码，就是那份写下来的菜谱、厨房的布局，以及烤箱、计时器和出餐台如何配合工作的说明。

<sub>English: The code is the written recipe, the kitchen layout, and the instructions for how the ovens, timers, and serving counters work together.</sub>

**seg_25**　画面：clip_14_coding.mp4

在 AI 实验室里，代码包括这些软件：定义模型架构的软件，管理模型如何在云服务器上运行的软件，测试模型表现的软件，以及把模型连接到各种应用的软件。

<sub>English: In an AI lab, code includes the software that defines the model's architecture, manages how it runs on cloud servers, tests its behavior, and connects it to apps.</sub>

**seg_26**　画面：clip_15_coding.mp4

偷走这些代码，仍然是一起严重的知识产权盗窃。它可能让竞争对手看到工程上的技巧、测试流程，或者一个实验室如何搭建系统的细节。

<sub>English: Stealing that code is still a serious theft of intellectual property. It can show competitors engineering tricks, testing pipelines, or details about how a lab builds its systems.</sub>

**seg_27**　画面：clip_16_coding.mp4

模型权重则完全是另一回事。权重，是 AI 在大型数据中心里，经过大规模训练后学到的数十亿个数值。

<sub>English: Model weights are something else entirely. Weights are the billions of numerical values that the AI learned during massive training runs across huge data centers.</sub>

**seg_28**　画面：clip_04_office.mp4

如果把代码比作乐谱和音乐厅的设计，那么权重，就是储存在整个乐团记忆里、几十年积累下来的演奏功力。

<sub>English: If the code is the sheet music and the design of the concert hall, the weights are the decades of musical skill stored inside the orchestra's memory.</sub>

**seg_29**　画面：clip_01_office.mp4

你可以雇优秀的工程师写出干净的代码。但要重新做出前沿模型的权重，就没那么容易了，那需要花掉巨额的资金、电力、专用芯片，还有精心准备的数据。

<sub>English: You can hire talented engineers to write clean code. You cannot easily recreate frontier model weights without spending enormous amounts of money, electricity, specialized chips, and carefully prepared data.</sub>

**seg_30**　画面：clip_10_typing.mp4

研究人员把模型权重称为 AI 实验室的“皇冠上的明珠”，还有一个安全方面的原因。

<sub>English: There is also a safety reason researchers call model weights the crown jewels of an AI lab.</sub>

**seg_31**　画面：clip_21_smartphone.mp4

当你通过谷歌的网站或应用使用 Gemini 时，谷歌会在模型周围设置安全检查、使用限制和监控。

<sub>English: When you use Gemini through Google's website or app, Google runs safety checks, usage limits, and monitoring around the model.</sub>

**seg_32**　画面：clip_11_typing.mp4

如果有人偷走了一个强大模型的原始权重，他们就有可能在自己的机器上运行它，去掉实验室设置的安全防护，或者在没有人监督的情况下，把它调整成用于有害用途的工具。

<sub>English: If someone steals the raw weights of a powerful model, they can potentially run it on their own machines, strip away the lab's safeguards, or fine-tune it for harmful uses without anyone watching.</sub>

**seg_33**　画面：clip_06_computer.mp4

所以，谷歌披露时的用词才这么重要。谷歌确认，被拿走的是代码的副本，而对权重只字未提。

<sub>English: That's why the wording in Google's disclosure matters so much. Google confirmed that copies of code were taken, and said nothing about weights.</sub>

**seg_34**　画面：clip_02_office.mp4

在谷歌或调查人员澄清这一点之前，最公平的看法是：这是一家领先 AI 实验室发生的严重安全事件，但它的范围是有限的，因为目前看来，没有涉及未发布的模型，也没有涉及用户数据。

<sub>English: Until Google or investigators clarify that point, the fairest way to read this news is as a serious security breach at a leading AI lab, bounded by the fact that no unreleased models or user data appear to be involved.</sub>

## 普通用户受到影响了吗？

**seg_35**　画面：clip_09_typing.mp4

现在，我们来问大多数人最先关心的问题：如果你使用 Gemini、Gmail、谷歌文档或谷歌搜索，你今天有危险吗？

<sub>English: Now let's ask the question most people care about first: if you use Gemini, Gmail, Google Docs, or Google Search, are you in danger today?</sub>

**seg_36**　画面：clip_22_smartphone.mp4

根据谷歌向公众和美国证监会披露的全部信息，简短的回答是：没有。

<sub>English: Based on everything Google disclosed to the public and to the SEC, the short answer is no.</sub>

**seg_37**　画面：clip_23_smartphone.mp4

谷歌表示，客户数据、用户数据和训练数据都没有被未经授权访问，也没有迹象表明任何模型被篡改。

<sub>English: Google stated that there was no unauthorized access to customer data, user data, or training data, and no signs that any model was tampered with.</sub>

**seg_38**　画面：clip_28_library.mp4

这使得这次事件，和我们平时听到的数据泄露很不一样。在那些事件里，黑客偷走的是信用卡号、社会安全号码，或者私人邮件存档。

<sub>English: That makes this incident very different from the data breaches we're used to hearing about, where hackers steal credit card numbers, Social Security numbers, or private email archives.</sub>

**seg_39**　画面：clip_24_smartphone.mp4

你不需要因为这次披露，就注销账号，或者停止使用你平时用的工具。

<sub>English: You don't need to cancel your accounts or stop using your normal tools because of this disclosure.</sub>

**seg_40**　画面：clip_30_business.mp4

但同时，如果耸耸肩说，这和普通人毫无关系，那也是不对的。

<sub>English: At the same time, it would be a mistake to shrug and say this has nothing to do with regular people.</sub>

**seg_41**　画面：clip_07_computer.mp4

每个月，都有更多的日常生活通过 AI 模型来完成。人们用它们理解医学术语、起草信件、规划预算、帮助学生复习，以及安排工作。

<sub>English: Every month, more of daily life runs through AI models. People use them to understand medical terms, draft letters, plan budgets, help students study, and organize work.</sub>

**seg_42**　画面：clip_03_office.mp4

当一项技术变成日常的基础设施，建造它的实验室安不安全，就成了一个公众信任的问题，而不只是一家公司的问题。

<sub>English: When a piece of technology becomes everyday infrastructure, the security of the lab that builds it becomes a public trust issue, not just a corporate problem.</sub>

**seg_43**　画面：clip_08_computer.mp4

如果攻击者不是复制代码，而是篡改了模型，那么数百万人可能会收到不易察觉的错误建议，却永远不知道原因。测试环境之所以应该和正式上线的产品隔开，就是为了避免这种结果。

<sub>English: If an attacker had tampered with a model rather than copying code, millions of people could receive subtly bad advice without ever knowing why. Avoiding that outcome is why testing environments are supposed to be walled off from live products.</sub>

## 外部入侵与内部威胁

**seg_44**　画面：clip_17_meeting.mp4

谷歌声明里有一个细节，特别引起了我的注意：谷歌说，没有发现内部人员参与的迹象。

<sub>English: One detail in Google's statement really caught my eye: Google said there are no signs of insider involvement.</sub>

**seg_45**　画面：clip_19_meeting.mp4

尽管入侵者利用了一个与员工凭证有关的漏洞，谷歌仍然把这描述为一次外部攻击，而不是员工偷走文件。

<sub>English: Even though the intruder exploited a vulnerability involving an employee credential, Google describes this as an external attack, not an employee stealing files.</sub>

**seg_46**　画面：clip_02_office.mp4

这和今年在联邦法院审理的另一起备受关注的谷歌 AI 盗窃案，形成了鲜明的对比。

<sub>English: That creates a sharp contrast with another high-profile AI theft case at Google that played out in federal court this very year.</sub>

**seg_47**　画面：clip_12_typing.mp4

二零二二年五月到二零二三年四月期间，一名前谷歌软件工程师 Linwei Ding，把五百多个机密文件，也就是两千多页的 AI 商业机密，从谷歌的网络上传到了他的个人云端账户。

<sub>English: Between May 2022 and April 2023, a former Google software engineer named Linwei Ding uploaded more than five hundred confidential files, over two thousand pages of AI trade secrets, from Google's network to his personal cloud account.</sub>

**seg_48**　画面：clip_14_coding.mp4

根据美国司法部的说法，这些文件涉及谷歌的定制 AI 芯片、图形系统，以及用于训练和运行大型模型的软件平台。

<sub>English: According to the U.S. Department of Justice, those files covered Google's custom AI chips, graphics systems, and the software platforms used to train and serve large models.</sub>

**seg_49**　画面：clip_20_meeting.mp4

二零二六年一月，旧金山的一个联邦陪审团，裁定 Ding 犯有七项窃取商业机密罪和七项经济间谍罪。

<sub>English: In January 2026, a federal jury in San Francisco convicted Ding of seven counts of trade-secret theft and seven counts of economic espionage.</sub>

**seg_50**　画面：clip_29_business.mp4

后来，在二零二六年八月，美国地区法官 Vince Chhabria 以证据不足为由，推翻了经济间谍罪的定罪，但维持了七项窃取商业机密罪的定罪；九月，他判处 Ding 将近一年监禁。

<sub>English: Later, in August 2026, U.S. District Judge Vince Chhabria overturned the economic espionage counts for insufficient evidence while upholding the seven trade-secret theft convictions, and in September sentenced Ding to nearly one year in prison.</sub>

**seg_51**　画面：clip_01_office.mp4

把这两件事放在一起看，就能明白，保护一个 AI 实验室为什么这么难。防守方既要防备本来就拿着合法钥匙的内部人员，也要防备在凭证或测试服务器上寻找任何薄弱点的外部人员。

<sub>English: Putting those two events side by side shows why securing an AI lab is so difficult. Defenders have to guard against insiders who already have legitimate keys, and outsiders hunting for any weak spot in a credential or test server.</sub>

## AI 实验室如何保护前沿模型

**seg_52**　画面：clip_13_coding.mp4

那么，大型 AI 实验室到底是怎样保护它们的模型的？为什么这是一个这么难的工程问题？

<sub>English: So how do major AI labs actually protect their models, and why is it such a tough engineering problem?</sub>

**seg_53**　画面：clip_26_library.mp4

二零二四年，兰德公司的研究人员发布了一份具有标志性意义的报告，名为《保护 AI 模型权重》。他们的核心结论很直接：没有什么万能的解决办法。

<sub>English: In 2024, researchers at the RAND Corporation published a landmark report called Securing AI Model Weights. Their central conclusion was blunt: there is no silver bullet.</sub>

**seg_54**　画面：clip_15_coding.mp4

你不可能买一套安全软件，就万事大吉。兰德公司发现，保护前沿模型需要纵深防御，也就是许多层层重叠的防护，这样，即使一道锁失效了，另一道还能守住。

<sub>English: You can't buy one piece of security software and call it a day. RAND found that protecting frontier models requires defense-in-depth — many overlapping layers so that if one lock fails, another still holds.</sub>

**seg_55**　画面：clip_05_computer.mp4

他们的建议，首先是把模型权重的副本，集中存放在极少数受到严密监控的系统上，并且严格缩小被允许接触它们的人员名单。

<sub>English: Their recommendations start with keeping copies of model weights centralized on a very small number of heavily monitored systems, and strictly shrinking the list of people allowed to touch them.</sub>

**seg_56**　画面：clip_16_coding.mp4

他们还呼吁：加固接口，防止大文件悄悄流出；设立专门的内部威胁防范机制；由独立的红队来测试防御；以及使用机密计算，让权重即使在使用过程中也保持加密。

<sub>English: They also call for hardened interfaces so large files can't quietly slip out, dedicated insider-threat programs, independent red teams that test defenses, and confidential computing that keeps weights encrypted even while in use.</sub>

**seg_57**　画面：clip_18_meeting.mp4

谷歌自己十二月二十九日的文章，让我们得以一窥一家大型实验室内部所面对的真实威胁。

<sub>English: Google's own December 29 post gives us a glimpse of the active threat landscape from inside a major lab.</sub>

**seg_58**　画面：clip_10_typing.mp4

谷歌写道，它已经看到多次企图，想要访问、蒸馏，或者复制谷歌和其他 AI 公司的 AI 模型代码。

<sub>English: Google wrote that it has seen repeated attempts to access, distill, or copy AI model code across Google and other AI companies.</sub>

**seg_59**　画面：clip_27_library.mp4

如果你没听说过“蒸馏”这个词，它是一种技术：有人向一个强大的模型发送大量提问，然后用它的回答，去训练一个较小的仿制模型。

<sub>English: If you haven't heard the word distillation before, it's a technique where someone sends huge volumes of prompts to a strong model and uses its answers to train a smaller copycat model.</sub>

**seg_60**　画面：clip_11_typing.mp4

为了应对这些攻击，谷歌说，它把自动检测、反蒸馏采样、快速账号处置，以及谷歌“安全 AI 框架”（简称 SAIF）的多层防护结合在一起。

<sub>English: To push back, Google says it combines automated detection, anti-distillation sampling, rapid account enforcement, and the layered controls of its Secure AI Framework, known as SAIF.</sub>

**seg_61**　画面：clip_06_computer.mp4

请注意，即使有这么多层防护，一个独立的测试环境，还是通过一个凭证漏洞被攻入了。测试环境向来很难管，因为工程师需要它们来快速推进工作，可它们里面仍然存放着很有价值的软件。

<sub>English: And notice that even with all of those layers, a standalone testing environment was still reached through a credential vulnerability. Testing environments are notoriously tricky because engineers need them to move fast, yet they still hold valuable software.</sub>

**seg_62**　画面：clip_17_meeting.mp4

谷歌在声明的最后，呼吁共同防御，也就是在各个实验室之间共享威胁情报，并与执法部门协调，因为同一批对手，往往会同时针对多家 AI 公司。

<sub>English: Google ended its statement by calling for collective defense — sharing threat intelligence across labs and coordinating with law enforcement — because the same adversaries often target multiple AI companies at once.</sub>

## 给你的三个实用建议

**seg_63**　画面：clip_04_office.mp4

在结束之前，我想给你留下三个实用的建议，是你在自己的数字生活里真正用得上的。

<sub>English: Before we wrap up, I want to leave you with three practical takeaways you can actually use in your own digital life.</sub>

**seg_64**　画面：clip_25_library.mp4

第一，当重大的科技安全新闻出现时，冷静地去读原始来源。注意公司在正式文件里确认了什么，比如提交给证监会的 8-K，也注意它还有什么没有回答。

<sub>English: First, practice calm, primary-source reading when big tech security news breaks. Notice what a company confirms in a formal filing, like an SEC 8-K, and notice what it hasn't answered yet.</sub>

**seg_65**　画面：clip_20_meeting.mp4

在这件事里，经过核实的情况是严重的，但范围有限：两个广泛可用模型的代码，从一个测试环境里被复制走了；用户数据和未发布的模型，看来没有受到影响；而权重的问题，仍然没有答案。

<sub>English: Here, the verified story is serious, yet bounded: code from two widely available models was copied from a testing setup, while user data and unreleased models appear untouched, and the question of weights remains open.</sub>

**seg_66**　画面：clip_21_smartphone.mp4

第二，认真对待你自己的凭证。如果一个员工凭证的漏洞，能在世界上防御最好的科技公司之一打开一道门，那么在个人账号上，脆弱或重复使用的密码，就等于敞开大门邀请别人进来。

<sub>English: Second, take your own credentials seriously. If an employee credential vulnerability can open a door inside one of the world's best-defended tech companies, weak or reused passwords are an open invitation on personal accounts.</sub>

**seg_67**　画面：clip_09_typing.mp4

使用密码管理器，开启通行密钥或多重身份验证，并检查自己在哪些设备上登录着，这些都是很无聊的习惯。但正是这些无聊的习惯，能防止大多数账号被盗。

<sub>English: Using a password manager, turning on passkeys or multi-factor authentication, and reviewing where you are signed in are boring habits — and boring habits prevent most account takeovers.</sub>

**seg_68**　画面：clip_07_computer.mp4

第三，永远不要以为某一个云端存储是牢不可破的。即使是最大的服务商，也会遇到入侵和故障。所以，请把你自己重要的文件、照片和笔记，另外保存一份在你自己掌控的地方。

<sub>English: Third, never assume any single cloud vault is invincible. Even the biggest providers face intrusions and outages, so keep independent copies of your own important documents, photos, and notes somewhere you control.</sub>

**seg_69**　画面：clip_30_business.mp4

我们会继续关注谷歌或调查人员的后续消息，看看模型权重是否受到影响，以及整个行业会怎样加强测试环境的安全。

<sub>English: We'll keep watching for any follow-up from Google or investigators on whether model weights were affected and how the industry tightens its testing environments.</sub>

**seg_70**　画面：clip_24_smartphone.mp4

谢谢你今天在 AIfrontline 和我一起度过这几分钟。如果这期节目帮你看懂了这条新闻，欢迎订阅，并在评论里告诉我，你希望我下次讲清楚哪个 AI 安全问题。

<sub>English: Thanks for spending a few minutes with me today on AIfrontline. If this helped make sense of the news, subscribe and tell me in the comments what AI security question you want me to unpack next.</sub>
