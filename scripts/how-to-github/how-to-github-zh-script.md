# GitHub 笔记教程：把笔记放在自己手里，随时换 AI 助手（中文版脚本）

旁白：Paula（第一人称），普通话女声 zh-CN-XiaoxiaoNeural。

来源：译自英文版 /workspace/aifrontline/howto/segments.json（同一内容的中文版）。画面中的示例人物 Alex Rivera 和仓库 my-ai-notes 都是虚构的。

说明：按 Paula 10:33 的更正，旁白中的工作年限为“我在计算机技术领域工作了四十多年”。

## 为什么把笔记放在GitHub

**[seg_01]** 你有没有过这样的经历：花了好几个星期，教一个AI助手你的写作风格和项目，结果一换新工具，才发现一切都得从头再来？

<sub>英文原文：Have you ever spent weeks teaching an AI assistant your writing style and projects, only to try a new tool and realize you have to start over from scratch?</sub>

**[seg_02]** 你好，我是Paula。我在计算机技术领域工作了四十多年。有一条建议，我总是跟人分享：别让某一个软件，把你自己的笔记困在里面。

<sub>英文原文：Hi, I'm Paula. After more than forty years working in computer technology, here is one piece of advice I always share: don't let a single app trap your own notes.</sub>

**[seg_03]** AI助手差不多每隔几个月就进步一大截。今天某个工具可能特别适合帮你想点子，下个月另一个可能更擅长改稿。如果你的笔记只存在某一个聊天记录里，换工具的感觉，就像搬家的时候一个箱子都没有。

<sub>英文原文：AI assistants improve every few months. One tool might be great for brainstorming today, and another better for editing next month. If your notes live inside one chat history, switching feels like moving houses without boxes.</sub>

**[seg_04]** 今天，我会一步一步带你做一个简单的解决办法：在GitHub上建一个免费的私人文件夹，让你的笔记一直属于你，也能轻松地在不同的AI助手之间搬来搬去。

<sub>英文原文：Today, I'll walk you step by step through a simple fix: setting up a free, private folder on GitHub so your notes stay yours and move easily between AI assistants.</sub>

**[seg_05]** 你不需要会编程，也不需要碰任何一行代码。我们每一步都在网页浏览器里完成，用的是纯文本文件，还有虚构的示例笔记。

<sub>英文原文：You do not need to be a programmer or touch a line of code. We'll do every step in a web browser, using plain text files and fictional example notes.</sub>

**[seg_06]** 用大白话说，GitHub是一个云端服务，可以存放私人文件夹，有点像Google云端硬盘或者Dropbox。但它多了一个功能：每次你保存修改，它都会把旧的版本记住，带着日期和一句简短的说明。

<sub>英文原文：In plain English, GitHub is a cloud service that can hold a private folder—similar to Google Drive or Dropbox—with one extra feature: every time you save a change, it remembers the older version with a date and a short note.</sub>

## 第一步：注册GitHub账号

**[seg_07]** 我们从第一步开始：注册你自己的免费GitHub个人账号。按照GitHub的官方说明，你只需要一个个人账号，和一个验证过的电子邮箱。

<sub>英文原文：Let's start with Step One: creating your free personal GitHub account. According to GitHub's official docs, all you need is a personal account and a verified email address.</sub>

**[seg_08]** 打开浏览器，进入 github.com/signup。填上你的邮箱，设一个强一点的密码，再选一个用户名。如果你更喜欢，也可以用Google或者Apple账号注册。

<sub>英文原文：Open your browser and go to github.com/signup. Enter your email, choose a strong password, and pick a username. You can also sign up with a Google or Apple account if you prefer.</sub>

**[seg_09]** 在我们的虚构例子里，想象一位叫Alex Rivera的作者，选了用户名 alex-rivera-notes。用户名尽量简单，别把出生年份这类私人信息放进去，因为用户名在GitHub上是别人看得见的。

<sub>英文原文：For our fictional example, let's imagine a writer named Alex Rivera choosing alex-rivera-notes. Keep your username simple and avoid private details like your birth year, because usernames are visible on GitHub.</sub>

**[seg_10]** 接下来，完成那个简单的真人验证，然后去邮箱里找验证码，把它贴回注册页面。

<sub>英文原文：Next, finish the quick human verification puzzle and check your email for a verification code. Paste that code back into the sign-up page.</sub>

**[seg_11]** 邮箱验证以后，那些可选的设置问题可以跳过，然后选择免费的个人方案。免费方案可以建不限数量的私人仓库，用来放个人笔记，完全够用。

<sub>英文原文：After verifying your email, you can skip the optional setup questions and pick the free personal plan. The free plan includes unlimited private repositories—plenty for personal notes.</sub>

**[seg_12]** 新的GitHub首页打开以后，页面上那些给开发者用的按钮，可以先不管。你现在唯一需要的，是右上角那个小小的加号。

<sub>英文原文：When your new GitHub home screen opens, ignore the developer buttons on the page. The only button you need right now is the small plus sign in the upper-right corner.</sub>

## 第二步：建一个私人仓库

**[seg_13]** 第二步，是创建一个私人仓库。在GitHub上，repository，简称repo，其实就是一个项目文件夹，里面放着你的文件，还有它们的修改记录。

<sub>英文原文：Step Two is creating a private repository. On GitHub, a repository—or repo—is simply a project folder that holds your files and their edit history.</sub>

**[seg_14]** 在GitHub任何一个页面的右上角点那个加号，再点 New repository，也就是新建仓库，就会打开设置页面。

<sub>英文原文：Click the plus sign in the upper-right corner of any GitHub page, then click New repository to open the setup form.</sub>

**[seg_15]** 起一个清楚的名字，可以用字母、数字、连字符、下划线或者点。在Alex的例子里，我们用 my-ai-notes，还可以加一句可选的简短说明，方便以后记得里面放了什么。

<sub>英文原文：Type a clear name using letters, numbers, hyphens, underscores, or dots. For Alex's example, we'll use my-ai-notes, plus an optional short description so we remember what's inside.</sub>

**[seg_16]** 现在请仔细看可见性设置。这是整个设置过程中最重要的一次点击：请选择 Private，也就是私人，不要选 Public，也就是公开。

<sub>英文原文：Now check the visibility setting carefully. This is the most important click in the whole setup: select Private, not Public.</sub>

**[seg_17]** 公开的仓库，互联网上任何人都能看到。私人的仓库，只有你自己，以及你明确批准的特定应用或人，才能看到。

<sub>英文原文：Anyone on the internet can view a public repository. A private repository is visible only to you and the specific apps or people you explicitly approve.</sub>

**[seg_18]** 就在可见性设置下面，勾选 Add a README file，也就是添加README文件。它会加上一张简单的欢迎便条，并把文件夹建好，这样你马上就能上传文件。

<sub>英文原文：Right below visibility, check Add a README file. That adds a simple welcome note and initializes your folder so you can upload files right away.</sub>

**[seg_19]** 高级选项，比如点gitignore、许可证和哈希算法，都保持默认，然后点 Create repository，创建仓库。

<sub>英文原文：Leave the advanced options—like .gitignore, license, and hash algorithm—at their defaults, then click Create repository.</sub>

**[seg_20]** 新文件夹马上就打开了。看看左上角仓库名字的旁边，确认有一个 Private 标记。有这个标记，就说明你的笔记不是公开的。

<sub>英文原文：Your new folder opens right away. Look next to the repository name at the top left and confirm you see the Private badge. That badge means your notes are not public.</sub>

## 第三步：整理并上传笔记

**[seg_21]** 现在是第三步：整理你的笔记，并把它们上传。上传之前，花两分钟选一种每个AI助手都能清楚读懂的文件格式。

<sub>英文原文：Now for Step Three: organizing your notes and uploading them. Before uploading, spend two minutes choosing a file format every AI assistant can read cleanly.</sub>

**[seg_22]** 一个实用的做法，是尽量用纯文本，或者以点md、点txt结尾的Markdown文件。它们很轻巧，在各种设备上都能轻松打开，而且几乎每个AI助手都能清楚地读懂。

<sub>英文原文：A practical approach is to stick to plain text or Markdown files ending in .md or .txt. They are lightweight, open easily across devices, and almost every AI assistant can read them cleanly.</sub>

**[seg_23]** 在Alex的虚构示例仓库里，我们只放了四个带编号的短Markdown文件：01-about-my-work，介绍我的工作；02-writing-style，我的写作风格；03-garden-blog-ideas，园艺博客的点子；还有04-book-notes，读书笔记。

<sub>英文原文：In Alex's fictional demo repo, we kept four short numbered Markdown files: 01-about-my-work.md, 02-writing-style.md, 03-garden-blog-ideas.md, and 04-book-notes.md.</sub>

**[seg_24]** Markdown就是普通的文字。在标题前面加一个井号和一个空格，在要点前面加一个短横线和一个空格。你需要知道的，就是这些。

<sub>英文原文：Markdown is just ordinary text. Put a hash mark and a space before a heading, and a dash and a space before a bullet point. That's all you need.</sub>

**[seg_25]** Alex的写作风格文件里，列了四条简短的规则：用平实的日常语言，每段不超过四句话，不用套话，改写私人故事之前先问一声。任何助手读了它，马上就能抓住Alex的语气。

<sub>英文原文：Alex's writing style file lists four short rules: plain everyday English, paragraphs under four sentences, no buzzwords, and ask before rewriting a personal story. Any assistant reading that immediately gets Alex's voice.</sub>

**[seg_26]** 要在浏览器里上传文件，先打开你的 my-ai-notes 仓库，点文件列表上方的 Add file 下拉菜单，再选 Upload files，也就是上传文件。

<sub>英文原文：To upload files in the browser, open your my-ai-notes repository, click the Add file dropdown above the file list, and choose Upload files.</sub>

**[seg_27]** 把笔记拖进浏览器，或者点 choose your files 来挑选。按照GitHub的说明，通过浏览器一次最多可以上传一百个文件，每个最大二十五兆。

<sub>英文原文：Drag and drop your notes into the browser, or click choose your files. Per GitHub's docs, browser uploads allow up to one hundred files at once, up to twenty-five megabytes each.</sub>

**[seg_28]** 往下滚到页面底部的 Commit changes 框。commit，就是保存下来的一个快照。写一句简短的说明，比如“添加最初的写作风格和园艺博客笔记”。

<sub>英文原文：Scroll to the Commit changes box at the bottom. A commit is simply a saved snapshot. Type a short message like Add initial writing style and garden blog notes.</sub>

**[seg_29]** 保持默认选中的 main 分支，然后点 Commit changes。GitHub就会上传你的文件，并保存这个快照。

<sub>英文原文：Leave the default main branch selected, and click Commit changes. GitHub uploads your files and saves that snapshot.</sub>

**[seg_30]** 每次你修改笔记，或者重新上传，GitHub都会把它记进历史。如果你不小心删掉了一段好文字，可以打开历史记录，把它找回来。

<sub>英文原文：Every time you edit or re-upload a note, GitHub records it in your history. If you ever accidentally delete a good paragraph, you can open the history and recover it.</sub>

## 第四步：连接AI助手

**[seg_31]** 现在，你的笔记有了一个长久的家。第四步，是把它们接到一个AI助手上。你有两种选择：如果助手支持，就用它自带的GitHub连接；或者用一种到处都能用的通用办法。

<sub>英文原文：Now your notes have a permanent home. Step Four is connecting them to an AI assistant. You have two options: a built-in GitHub integration when supported, or a universal method that works everywhere.</sub>

**[seg_32]** 我们先看一个有官方说明的内置连接。根据Anthropic官方的Claude帮助中心，Claude在对话和Projects项目里，都支持连接GitHub仓库。

<sub>英文原文：Let's look at one documented built-in integration. According to Anthropic's official Claude Help Center, Claude supports connecting GitHub repositories in both chats and Projects.</sub>

**[seg_33]** 在Claude的对话里，点左下角的加号，选择 Add from GitHub，也就是从GitHub添加，再选你的仓库，或者粘贴它的网址。如果你还没登录，它会先请你在GitHub上授权。

<sub>英文原文：In a Claude chat, click the plus button in the lower-left corner, choose Add from GitHub, and select your repo or paste its URL. If you aren't signed in yet, you'll authenticate with GitHub first.</sub>

**[seg_34]** 在Claude Projects里，在项目知识区域点加号，选择GitHub，再挑选具体的文件或文件夹。以后你在GitHub上更新了笔记，点一下同步图标就可以了。

<sub>英文原文：In Claude Projects, click the plus button in project knowledge, select GitHub, and pick specific files or folders. Later, click the Sync icon whenever you update your notes on GitHub.</sub>

**[seg_35]** 因为你的仓库是私人的，Claude会显示一个链接，指向它的GitHub应用。点开这个链接，只授权它访问你的笔记仓库，比如 my-ai-notes，而不是所有仓库。

<sub>英文原文：Because your repo is private, Claude will show a link to its GitHub App. Follow it and grant access only to your notes repository, like my-ai-notes, rather than all repositories.</sub>

**[seg_36]** 如果你想试的助手没有GitHub按钮，或者你用的免费方案没有连接功能，怎么办？那就用通用的办法。

<sub>英文原文：What if the assistant you want to try has no GitHub button, or you're on a free plan without connectors? Use the universal method.</sub>

**[seg_37]** 因为你的笔记是纯Markdown文件，你可以在GitHub上打开任何一个文件，下载它，或者复制里面的原始文字，再直接上传或粘贴到任何助手的聊天窗口或项目文件夹里。

<sub>英文原文：Because your notes are plain Markdown files, open any file on GitHub, download it or copy the raw text, and upload or paste it straight into any assistant's chat or project folder.</sub>

**[seg_38]** 这只要十秒钟，不需要插件，ChatGPT、Gemini、Grok、Claude，或者以后的任何工具，都能用。GitHub始终是你那一份最可靠的原本。

<sub>英文原文：It takes ten seconds, needs no plugins, and works with ChatGPT, Gemini, Grok, Claude, or any future tool. GitHub stays your single source of truth.</sub>

## 第五步：随时更换助手

**[seg_39]** 接下来是真正有收获的地方，第五步：换助手，却不丢掉已经做好的进度。我们看看Alex在平常的一周里是怎么用的。

<sub>英文原文：Here is the real payoff—Step Five: switching assistants without losing momentum. Let's see how Alex uses this in a normal week.</sub>

**[seg_40]** 周一早上，Alex和助手A一起构思一篇新文章，最后得到一份清楚的提纲，还有两条新的写作规则。

<sub>英文原文：On Monday morning, Alex brainstorms a new article with Assistant A and ends up with a clean outline and two new style rules.</sub>

**[seg_41]** Alex没有把这些决定埋在周一的聊天记录里，而是请助手A整理一份干净的Markdown总结，然后更新GitHub里的 03-garden-blog-ideas 文件，并提交这次修改。

<sub>英文原文：Instead of leaving those decisions buried in Monday's chat, Alex asks Assistant A for a clean Markdown summary, then updates 03-garden-blog-ideas.md in GitHub and commits the change.</sub>

**[seg_42]** 到了周三，Alex想请助手B用新的眼光改一改。Alex只要同步仓库，或者把那两份更新过的Markdown文件上传给助手B就行。

<sub>英文原文：On Wednesday, Alex wants a fresh edit from Assistant B. Alex simply syncs the repo or uploads those two updated Markdown files into Assistant B.</sub>

**[seg_43]** 几秒钟后，助手B就知道了Alex的语气、文章提纲，还有周一的决定，一个字都不用重新打。而且，就算Alex哪天不用某个AI服务了，重要的东西也不会丢。

<sub>英文原文：Seconds later, Assistant B knows Alex's voice, the outline, and Monday's decisions—with zero retyping. And if Alex ever cancels an AI subscription, nothing important is lost.</sub>

**[seg_44]** 有一个简单的习惯，能让这一切一直好用：每次有用的对话结束时，请助手用Markdown给你一份五条要点的总结，写下你们决定了什么，好让你存进笔记。

<sub>英文原文：One easy habit keeps this working: at the end of a useful chat, ask for a five-bullet Markdown summary of what you decided so you can save it to your notes.</sub>

## 第六步：保护私人资料

**[seg_45]** 最后是第六步：保护好你的私人资料。私人GitHub仓库很方便，但它仍然是云服务，所以好的安全习惯很重要。

<sub>英文原文：Finally, Step Six: keeping your private data safe. A private GitHub repo is convenient, but it is still a cloud service, so good security habits matter.</sub>

**[seg_46]** 第一，马上打开双重验证，也就是二步验证，英文叫2FA。GitHub的官方说明建议，用验证器应用或者通行密钥，并且把恢复码保存在安全的线下地方。

<sub>英文原文：First, enable two-factor authentication—2FA—right away. GitHub's official docs recommend an authenticator app or passkey, plus saving your recovery codes offline in a safe place.</sub>

**[seg_47]** 打开双重验证以后，就算密码被人猜到了，没有第二步验证，也打不开你的笔记。

<sub>英文原文：With 2FA enabled, even a guessed password cannot open your notes without that second verification step.</sub>

**[seg_48]** 第二，对哪些东西绝对不能放进GitHub，要非常严格，就算是私人仓库也一样。千万不要上传密码、API密钥、银行或税务资料、医疗记录、社会安全号码，或者别人的私人信息。

<sub>英文原文：Second, be strict about what never goes into GitHub, even in a private repo. Never upload passwords, API keys, bank or tax details, medical records, Social Security numbers, or private info about other people.</sub>

**[seg_49]** 让你的仓库只放可以反复使用的背景资料：写作偏好、项目提纲、公开的研究笔记，还有提示词。如果某一行出现在明信片上会让你不自在，就别把它放进云端笔记。

<sub>英文原文：Keep your repo focused on reusable context: writing preferences, project outlines, public research notes, and prompts. If you'd be uneasy seeing a line on a postcard, keep it out of cloud notes.</sub>

**[seg_50]** 第三，每次都确认仓库名字旁边的 Private 标记还在，这样就不会不小心把笔记仓库改成公开。另外，千万别指望GitHub替你发现不小心放进去的密码或密钥。

<sub>英文原文：Third, always verify that the Private badge stays next to your repository name so you never flip a notes repo to Public by mistake—and never rely on GitHub to catch accidental passwords or secret keys for you.</sub>

**[seg_51]** 第四，当你不再使用某个连接过的AI助手时，打开GitHub账号设置里的 Applications，也就是应用，撤销它的访问权限，就像把备用钥匙收回来一样。

<sub>英文原文：Fourth, when you stop using a connected AI assistant, open your GitHub account settings under Applications and revoke its access—just like taking back a spare key.</sub>

**[seg_52]** 还有，任何时候你想在本地留一份备份，都可以点仓库页面上绿色的 Code 按钮，选择 Download ZIP，把完整的副本下载到你的电脑上。

<sub>英文原文：And anytime you want a local backup, click the green Code button on your repository and choose Download ZIP to save a full copy to your computer.</sub>

## 回顾与下一步

**[seg_53]** 我们用六个步骤回顾一下。注册免费的GitHub账号，并打开双重验证。建一个带README的私人仓库。写几份简短的Markdown笔记。

<sub>英文原文：Let's recap in six steps. Create a free GitHub account and turn on 2FA. Make one private repository with a README. Write a few short Markdown notes.</sub>

**[seg_54]** 在浏览器里上传并提交它们。直接连接一个助手，或者上传你的Markdown文件。这样，你随时都能换助手，不用从头再来。

<sub>英文原文：Upload and commit them in your browser. Connect an assistant directly or upload your Markdown files. And switch assistants anytime without starting over.</sub>

**[seg_55]** 你不需要今天就把所有东西都整理好。先从一个文件开始，比如你的写作偏好，或者一个项目，试着把它分享给两个助手。

<sub>英文原文：You don't need to organize everything today. Start with just one file—your writing preferences or a single project—and try sharing it with two assistants.</sub>

**[seg_56]** 我提到的每一个GitHub和Claude官方链接，都放在下面的简介里。谢谢你收看，我们下期实用教程再见。

<sub>英文原文：Every official GitHub and Claude link I mentioned is in the description below. Thanks for watching, and I'll see you in the next How-To.</sub>
