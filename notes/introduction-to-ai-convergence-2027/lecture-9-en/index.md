# W9 · How Large Language Models Work

> 🌐 [한국어판](../lecture-9/) · Slides: [W9 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-9/) · [W9 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-9-ko/)

This is the first week of Part 3. In Week 2 we started from one sentence: "a language model predicts what comes next." Then in Part 2 we studied neurons, learning, neural networks, and word vectors in turn. Now we use all of those ingredients to follow, without formulas, what actually happens inside a conversational AI. Knowing the principle shows why it answers some questions well and gets others wrong, and how a question should be written.

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- **In what units** does a model read and write text?
- How does a model handle the same word meaning different things in different contexts?
- How does a model trained only to guess the next word become **a conversation partner that answers questions**?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Looking back at the midterm, Part 3 overview, today's questions | 5 min |
| 1 | [Tokens and next-token prediction](./tokens) | Tokens, vocabulary, generating one token at a time | 20 min |
| 2 | [Reading context: attention](./attention) | Meaning in context, attention, the transformer | 20 min |
| 3 | [From training to conversation](./training) | Pretraining, following instructions, temperature, context window, hallucination revisited | 25 min |
| - | Wrap-up | Team formation, preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: prompt design in depth](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: experiment with the buttons and sliders.
- **✏️ Think about it**: write your own answer first, then open "Solution" to check.
:::

## Team formation

- Teams have **four members**.
- You are **free to form** your own team. Students who would rather be assigned at random tell the instructor, who then forms those teams at random.
- Deadline: **before the Thursday class of Week 9**
- This week you settle the team you will do the team project with.
- What the project involves and how to write the proposal are covered in [Week 10, Section 3](../lecture-10-en/project).

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| large language model (LLM) | 거대 언어 모델 | A large neural network trained on vast text to predict the next token |
| token | 토큰 | The unit in which a model reads and writes text: a word or a piece of a word |
| vocabulary | 어휘 | The list of all tokens a model knows |
| embedding | 임베딩 | The set of numbers that represents a token (the word vector of Week 7) |
| attention | 어텐션 | The computation that sets how much a token consults the other tokens in its context |
| transformer | 트랜스포머 | A network architecture made by stacking many attention layers |
| parameter | 매개변수 | A number set by training; another word for a weight |
| pretraining | 사전학습 | The first stage of training: guessing the next token on vast text |
| fine-tuning | 미세조정 | Training a pretrained model further for a particular use |
| prompt | 프롬프트 | The input given to a model: the beginning of the text it will continue |
| system prompt | 시스템 프롬프트 | Instructions the service inserts before the conversation starts |
| temperature | 온도 | A value that sets how evenly the next token is drawn |
| context window | 문맥 창 | The maximum number of tokens a model can see at once |
| knowledge cutoff | 지식 기준 시점 | The point in time where the model's training data ends |
