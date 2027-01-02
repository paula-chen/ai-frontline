# AI Explained, Episode 1 — Revised English narration script (v1)

**Prepared by the COO, Jan 1, 2027, for Paula's review.** Script text only. Nothing has been rendered: no voice, no avatar, no video, and no HeyGen or ElevenLabs credits used.
**Scope (Paula, Jan 1, 2027):** ONE idea — how a chatbot turns your question into an answer. It predicts the plausible next piece (token) and doesn't check truth; it's built to sound right, not to be right. Episode 2 is "How AI learns" ("Does AI learn from your chats?").
**Language:** English narration for review. The full Chinese version follows once Paula approves this English script, so she reviews changes only once. No subtitle plan and no voice assumption: the voice waits for the voice test.

## Title options

1. **AI Chatbots: Why the Same Question Gets Two Different Answers** ← **my pick**
2. AI Chatbots: What's Really Happening Behind the Screen?
3. AI Chatbots: How They Write an Answer, One Piece at a Time

Why the pick: the keyword "AI" comes first, it carries one idea, and it opens the exact mystery the video answers, which is also the 3-second hook. Option 2 is close to ChatGPT's draft title but vaguer. Option 3 gives away the answer, so it leaves less curiosity. The old draft title ("How AI Actually Works: Chatbots, LLMs & AI Agents") promised agents, which are no longer in this episode.

## Thumbnail text

**SAME QUESTION, 2 ANSWERS?** (COO decision, Jan 1, 2027)

The thumbnail has to restate this video's own promise. "AI IS NOT MAGIC" was agreed for the broader draft, but it no longer matches the new title, and it doesn't tell viewers what they will learn. "2" counts the answers. Image: one chat window showing the same question twice with two different answers. No face or avatar.

## Runtime, word count, avatar share

- **Spoken words:** 1,029 (target 900–1,150).
- **Estimated runtime:** about **7:21** at 140 words per minute; 6:52 at 150 wpm and 7:55 at 130 wpm. Inside the 6–8 minute target at every pace.
- **Avatar:** 199 of 1,029 spoken words, about **19.3%** of the runtime (target 17–20%). Avatar appears in the opening hook, three short beats (the return to the mystery, the "sounding right vs being right" line, the turn to training), and the ending with the subscribe line.
- **History:** one sentence plus the pointer to AI Genesis, Part 1 (22 words, about 9 seconds), within the 20–30 second limit.
- **Agents:** no chapter and no teaser. A teaser would compete with the Episode 2 hook, so I left it out.
- **Credit estimate (only if approved later):** about 1.4 avatar minutes × ~20 credits ≈ 28 credits for English, and about 56 for English plus Chinese.

## The script

Markers: **[AVATAR]** = the host on screen. **[VISUAL: …]** = full-screen graphic or demo under the narration. Only the spoken lines count toward the word count. Timestamps assume about 140 spoken words per minute.

### Chapter 1 — The hook (0:00)

**[AVATAR]**
Ask a chatbot the same question twice, and you can get two different answers.
Here's why. And it tells you exactly how AI works.

**[VISUAL: a chat window. The same question is typed twice. Two different answers appear side by side.]**
So what's going on behind that screen?

### Chapter 2 — Does it understand you? (0:13)

**[VISUAL: the question "Does it understand?" appears, then fades into a stream of text patterns.]**
Does it understand you?
Honestly, not the way a person does.
It works from patterns. Patterns it learned from enormous amounts of text.
Whether that counts as real understanding is still debated, even among experts.
Here's what we do know. It's built to sound right. Not to be right.

### Chapter 3 — Chatbot, model, tools (0:34)

**[VISUAL: three layers stack up on screen. Top: "CHATBOT — the app you talk to". Middle: "MODEL — the AI that writes the answer". Side box plugged into the app: "TOOLS — search, calculator". Bottom: "COMPUTERS — where it all runs".]**
The chatbot and the AI are not the same thing.
The chatbot is the app you talk to.
Inside it sits the AI model. That's the part that writes the answer.
It's called a large language model. A very large neural network trained on huge amounts of text.
The app can also plug in tools. Like web search, or a calculator.
And all of it runs on powerful computers.
So you talk to the app. But the model writes the answer.
Let's watch how.

### Chapter 4 — Your question becomes tokens (1:10)

**[VISUAL: the sentence "The capital of France is" splits into colored blocks: The | capital | of | France | is]**
The model doesn't read your question the way you do. It breaks your text into small pieces.
These pieces are called tokens.
A token can be a whole word, part of a word, or punctuation.
Look at this sentence: "The capital of France is".
It splits into pieces.
Now the model has to decide what comes next.

### Chapter 5 — Predicting the next piece (1:35)

**[VISUAL: a ranked list of likely next tokens appears: "Paris" with the longest bar, then "a", "located", "home" with much shorter bars. "Paris" lights up and drops into the sentence.]**
It doesn't look up a fact.
It predicts.
For every possible next piece, it works out how likely that piece is.
And after "The capital of France is", one piece is very likely.
"Paris."
Why Paris?
Not because the model checked a map.
Because in the text it learned from, "Paris" is what usually comes next.
So it adds "Paris".
Then it looks at everything so far, and predicts the next piece.
And the next.
One piece at a time, until the answer is done.
Piece by piece. Prediction after prediction.

### Chapter 6 — Why the same question gets different answers (2:14)

**[AVATAR]**
So back to our mystery.
Why two different answers to the same question?

**[VISUAL: an open question, "Give me an idea for dinner", is asked twice. Each time a ranked list of likely next pieces appears; a marker lands on a different likely choice each time, and the two answers continue down different paths. (An open question is used on purpose: for "The capital of France is", a different pick would look like a wrong answer.)]**
Here's the key.
The model doesn't always pick the single most likely piece.
It picks from the likely ones.
But there's some randomness built in.
Think of it like a weighted dice.
The likely pieces get the big sides.
The unlikely ones get tiny sides.
Most rolls land on a top choice.
But not every roll.
So the first time, it might start one way.
The second time, another way.
And once one piece is different, the rest can go down a different path.
That's why the same question can get two different answers.
Both can sound smooth. Both can sound sure.
But neither one was checked against the truth.

### Chapter 7 — Not simple guessing (3:06)

**[VISUAL: a huge wall of books and web pages flows into a neural network.]**
Now, don't picture this as a party trick. Yes, it's prediction.
But it's prediction trained on more text than any human could read in thousands of lifetimes.
From all that text, it picked up grammar. Facts. And patterns of reasoning.
That's why it can explain a hard topic, write computer code, or translate a language.
It sounds intelligent because it learned the patterns of intelligent writing.

**[AVATAR]**
But sounding right and being right are still two different things.

### Chapter 8 — Attention: how it uses context (3:39)

**[VISUAL: the sentence "The animal didn't cross the street because it was too tired." A glowing line links "it" back to "animal". A small label reads "Attention (analogy)".]**
One more trick makes these answers so good. It's called attention.
The name is an analogy, not a literal description.
Attention is how the model weighs which earlier words matter most when it produces the next piece.
Here's an example.
"The animal didn't cross the street because it was too tired."
What does "it" mean? The animal, or the street?
Attention links "it" to "animal".
That's how the model keeps track of context, even across a long sentence.

**[VISUAL: the paper's title page: "Attention Is All You Need", Vaswani et al., June 2017.]**
This idea comes from a famous paper.
In June 2017, Google researchers, Vaswani and colleagues, published "Attention Is All You Need".
It introduced the Transformer. The design behind nearly all modern large language models.
And its key trick is attention.

**[VISUAL: a short timeline strip flashes by, then a card: "The full story: AI Genesis, Part 1".]**
How did AI get here? That's a story of people, ideas and big bets. We tell it in AI Genesis, Part 1.

### Chapter 9 — Training is not chatting (4:39)

**[AVATAR]**
So where did all those patterns come from? From training.

**[VISUAL: split screen. Left: "TRAINING — builds the model, adjusts its weights". Right: "INFERENCE — using the trained model to answer you".]**
Training builds the model. It shows the model enormous amounts of text, and adjusts its internal numbers, called weights, until its predictions match real language.
Using the trained model is called inference.
You type. It generates the next pieces.
That's what happens every time you chat.
So while it's answering you, it isn't rewriting what it learned.
Keep that in mind. We'll come back to it.

### Chapter 10 — When it sounds sure but is wrong (5:12)

**[VISUAL: a chat answer appears with a confident tone, then a red stamp: "FALSE".]**
Now the part that matters most. If a chatbot predicts what sounds likely, what happens when the likely answer is wrong?
It can still say it. Confidently.
Researchers call this a hallucination.
An answer that sounds confident but is false.

**[VISUAL: four cards appear one by one: "Gaps in what it learned", "Wrong or biased text", "A vague question", "Guessing instead of saying 'I don't know'".]**
It doesn't happen for just one reason.
Sometimes the model never learned the fact well. It fills the gap with something that sounds right.
Sometimes its training text had mistakes, or bias.
Sometimes the question is vague, and it guesses what you meant.
And sometimes it guesses instead of saying "I don't know".
In September 2025, OpenAI published research called "Why language models hallucinate".
It argued that common ways of testing AI reward a lucky guess more than admitting uncertainty.
So the model learns to answer, even when it isn't sure.

**[VISUAL: the tools box from Chapter 3 plugs back into the app. A search result appears next to the answer.]**
Some chatbots can use tools, like web search, to check information.
That helps. But it depends on how the app is built, and it doesn't make every answer true.

### Chapter 11 — What it means for you (6:21)

**[AVATAR]**
So what does this mean for you?
A chatbot can be a great helper. For writing, for ideas, for explaining things.
But it isn't a source of truth.
It's a prediction machine. Built to sound right.
So next time an AI sounds sure, remember: it's predicting.
Check anything important before you act on it.
A health question. A money decision. A date, a rule, a fact you'll repeat to someone else.
Look it up. Or ask someone who knows.

### Chapter 12 — Next episode and subscribe (6:54)

**[AVATAR]**
And that leaves one big question.
If the model isn't learning while it chats with you, where did everything it knows come from?
And does AI learn from your chats?
That's next time, in Episode 2: How AI learns.

**[AVATAR, over the end screen: AI Frontline logo, the Episode 2 thumbnail, and a subscribe button]**
If this helped you see what's behind the screen, subscribe to AI Frontline.
Thanks for watching. I'll see you in the next video.

## The 12 agreed fixes — where each one landed

1. **Training vs inference:** Chapter 9, "Training builds the model… Using the trained model is called inference."
2. **"Does it understand?":** Chapter 2, answered honestly: not the way a person does; it works from patterns; whether that counts as real understanding is still debated.
3. **"The capital of France is…" token example:** Chapters 4–5. It predicts "Paris" because that is what usually comes next in the text it learned from, not because it checked a map.
4. **"Simple word guessing" fixed, plus randomness:** Chapter 7 ("prediction trained on more text than any human could read in thousands of lifetimes"). Chapter 6 adds the randomness when picking from likely next pieces, shown as a weighted dice, which explains the two different answers.
5. **Attention as an analogy:** Chapter 8 says "The name is an analogy, not a literal description," and uses the glossary's "it"/"animal" example.
6. **Hallucination has several causes:** Chapter 10 lists four: gaps in what it learned, wrong or biased training text, a vague question, and guessing instead of saying "I don't know". It cites OpenAI, September 2025.
7. **Chatbot vs model vs tools, made visual:** Chapter 3, a stacked-layers graphic (chatbot app, model, tools, computers).
8. **Agent precision:** not applicable. Agents are out of this episode, so there is no agent claim to get wrong.
9. **Named sources with dates, spoken:** "In June 2017, Google researchers, Vaswani and colleagues, published 'Attention Is All You Need'" and "In September 2025, OpenAI published research called 'Why language models hallucinate'." Turing 1950 is left out because the history is now one sentence. The OECD definition is not used, so it is not cited.
10. **Strong ending:** Chapter 11 gives what it means for the viewer plus the tip: "next time an AI sounds sure, remember: it's predicting. Check anything important before you act on it."
11. **3-second hook:** Chapter 1 opens with the agreed line.
12. **No ElevenLabs or subtitle assumptions:** stated in the header. The Chinese version will be a full version after approval.

## Sources (checked Jan 1, 2027)

- **Vaswani et al., "Attention Is All You Need"**, submitted to arXiv June 12, 2017. Supports the June 2017 date, the authors, and the Transformer. https://arxiv.org/abs/1706.03762
- **OpenAI Help Center, "How ChatGPT and our foundation models are developed."** Supports tokens as whole words, parts of words or punctuation; predicting the next word one word at a time; and "Because there are multiple plausible ways to complete a sentence… there is an inherent element of randomness… the same question may yield different answers." https://help.openai.com/en/articles/7842364-how-chatgpt-and-our-language-models-are-developed
- **OpenAI API reference (official Python SDK source), temperature parameter:** "Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic." Supports the randomness in picking. https://github.com/openai/openai-python/blob/main/src/openai/resources/chat/completions/completions.py
- **OpenAI, "Why language models hallucinate," September 5, 2025.** Supports the definition (confident but untrue answers), the point that evaluations reward guessing over acknowledging uncertainty, and the link to next-word prediction on rare facts. https://openai.com/index/why-language-models-hallucinate
- **Huang et al., "A Survey on Hallucination in Large Language Models," arXiv, November 2023 (ACM TOIS).** Groups the causes of hallucination into data, training and inference, including flawed or biased training data, the limits of what the training data covers, and randomness in decoding. Supports "several causes". https://arxiv.org/abs/2311.05232
- **OpenAI Help Center, "How your data is used to improve model performance."** Says chats on personal plans may be used to train models unless the user opts out. That is why Chapter 9 says only that the model isn't rewriting what it learned *while* it answers, and leaves "Does AI learn from your chats?" for Episode 2. https://help.openai.com/en/articles/5722486-how-chatgpt-and-our-language-models-are-developed
- **Glossary (glossary.md):** wording for large language model, token, attention and the "it"/"animal" example, Transformer, training, inference and hallucination. No parameter count is cited, and the "1,000 tokens ≈ 750 words" rule of thumb is not used.
- Not used, so not cited: Turing 1950 and the OECD AI-system definition.

## What changed from the ChatGPT draft, and why

- **One idea instead of four.** The "what is AI" chapter, the 85-second history and the agents chapter are gone. A viewer who clicks for "how AI works" now gets that answer within the first two minutes, and the video runs about 7:20 instead of 9–10 minutes.
- **New opening.** The lecture-style "In the next few minutes, we'll break down…" is replaced by the 3-second hook about two different answers, and that mystery is paid off in Chapter 6.
- **New title.** The draft title promised agents. The new one leads with "AI Chatbots" and poses the mystery the video solves.
- **Added the missing mechanics:** the training-vs-inference line, the honest answer to "does it understand?", the "capital of France" example, and randomness in picking the next piece.
- **Fixed "don't misunderstand this as simple word guessing,"** which contradicted the chapter. It now says it IS prediction, but prediction trained on more text than any human could read.
- **Hallucination gets several causes and a named, dated source** (OpenAI, September 2025), instead of one cause and no source.
- **History cut to one sentence** with a pointer to AI Genesis, Part 1. Attention is labeled an analogy and credited to Vaswani and colleagues, June 2017.
- **Ending rebuilt:** what it means for the viewer, the "check anything important" tip, the hook to Episode 2 ("Does AI learn from your chats?"), and the subscribe line. The ElevenLabs and subtitle notes are removed.

## Production notes (for later, only after Paula approves)

- Long video first, in 16:9 with its own framing. Shorts are cut from it afterwards.
- Avatar about 19% of the runtime, as marked. Everything else is full-screen visuals under the narration.
- No rendering, voice or avatar generation until Paula approves the script.
