# AI Terms Glossary — for the AI Frontline educational videos

**Prepared by Muse, Jan 1, 2027.** Plain-language explanations that stay technically true. Chinese terms are the standard translations used in Chinese AI writing; where usage varies, the common alternative is noted. Use these consistently across scripts, subtitles, and thumbnails so the English and Chinese versions always mean the same thing.

## The field

- **AI (Artificial Intelligence) — 人工智能.** The broad field of building computer systems that perform tasks needing human-like intelligence: learning, recognizing patterns, understanding language, solving problems, making predictions, choosing actions. Not one program.
- **Machine learning (ML) — 机器学习.** AI that learns patterns from data instead of following hand-written rules.
- **Neural network — 神经网络.** A machine-learning model built of layers of simple units, loosely inspired by brain cells; it learns by adjusting numbers.
- **Deep learning — 深度学习.** Machine learning with neural networks that have many layers. The breakthrough behind image recognition (2012) and modern language models.
- **Generative AI — 生成式人工智能.** AI that creates new content (text, images, code, audio) rather than only classifying or predicting.

## How a chatbot works

- **LLM (Large Language Model) — 大语言模型.** A very large neural network trained on huge amounts of text, built to process and generate language.
- **Token — 词元 (also seen: 标记; often left as "token").** The small piece a model reads and writes: a word, part of a word, or punctuation. Models think in tokens, not words. Roughly, 1,000 tokens ≈ 750 English words.
- **Transformer — Transformer 架构.** The architecture introduced in 2017 ("Attention Is All You Need") behind nearly all modern LLMs. Its key trick is attention.
- **Attention (attention mechanism) — 注意力机制.** How the model weighs which earlier words matter most when producing the next one. Example: in "the animal didn't cross the street because it was too tired," attention links "it" to "animal."
- **Parameters / weights — 参数 / 权重.** The numbers the model learned during training — billions or trillions of them. They encode the patterns the model knows. (Grok 5 is described as having 1.8 trillion parameters.)
- **Training — 训练.** The process of adjusting the weights by showing the model enormous amounts of text and correcting its predictions until they match real language. The expensive part — done once, on huge computers.
- **Inference — 推理.** Using the trained model: you give it tokens, it generates the next ones. This is what happens when you chat with a chatbot.
- **Context window — 上下文窗口.** How much text the model can consider at once — its short-term memory — measured in tokens. Once a conversation exceeds it, the earliest part drops out.
- **Hallucination — 幻觉.** Output that sounds confident but is false. It happens because generating plausible language and checking facts are different jobs.

## How you use it

- **Chatbot — 聊天机器人.** The application you talk to. It connects you to an AI model, and sometimes to additional tools and services.
- **Prompt — 提示词.** The text you give the model: your question or instruction.
- **AI agent — AI 智能体.** A system given a goal that works through steps — plan, use a tool, observe the result, adjust — instead of only answering one question.
- **Tool use / function calling — 工具调用 / 函数调用.** Letting the model call outside functions (web search, calculator, calendar, database) so it can check facts or take actions.
- **RAG (Retrieval-Augmented Generation) — 检索增强生成.** The model looks up documents from a source you provide before answering, so its answer is grounded in those documents instead of only its training.
- **Embedding — 嵌入 (向量表示).** Turning text into numbers that capture meaning, so texts with similar meanings sit close together. Used for search and retrieval.
- **Fine-tuning — 微调.** Extra training on a smaller, specific set of examples to specialize a general model for one task or style.

## Where each term first appears

- **AI Explained, Episode 1 ("How AI Actually Works"):** AI, machine learning, deep learning, LLM, token, Transformer, attention, hallucination, chatbot, AI agent, tool use (implied in the agent chapter).
- **Planned later episodes:** parameters/weights and training/inference (Episode 2, "How does AI learn?"); RAG and fine-tuning (when the series covers how chatbots get better answers); context window (wherever the series explains why a chatbot forgets the start of a long conversation); embedding (with RAG); prompt (when the series teaches asking better questions).
- **Genesis series:** Transformer and deep learning appear in the history (2012, 2017) — keep the wording identical to this glossary so the two series agree.
