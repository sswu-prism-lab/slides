# 3. From Training to Conversation

> 🌐 [한국어판](../lecture-9/training)

Having seen the structure of the model, we now look at how it is trained into the conversation partner we use. Along the way we connect to the principle several properties that arise: why answers differ each time, why earlier content gets lost in a long conversation, and why hallucinations occur.

## 3.1 Pretraining: guessing the next token

- The first stage of training is **pretraining**. There is a single task: **guess the next token**.
- The method is, in principle, the same as for the perceptron of Week 6.
  1. Feed the beginning of a text into the model.
  2. The model outputs probabilities for the next token.
  3. Compare with the token that was actually there.
  4. Adjust the weights by backpropagation, **by the amount it was wrong**.
- This is repeated at every position of a vast amount of text.
- No person needs to supply the correct answers for this training, because **the answer is in the text itself**: the next token is already written there. That is why text from the internet, books, and code could be used for training as they are.

| This week | What we have learned so far |
| --- | --- |
| Output probabilities for the next token | Predict |
| Compare with the actual token | Compare with reality |
| Adjust the weights by the amount wrong | Adjust by the amount you were wrong (prediction error in Week 5, the perceptron in Week 6) |

::: tip What must be known to guess the next token?
To guess "The capital of France is ___" you need geography. To guess "3 plus 4 is ___" you need arithmetic. To guess the last sentence of a detective novel, "The culprit was ___", you need to have followed the whole plot. **The single goal of guessing the next token well** pushes the model to learn grammar, facts, and reasoning. The task is simple; what it takes to be good at the task is not.
:::

## 3.2 From a continuation machine to a conversation partner

- A model that has only been pretrained is **a machine that continues text**. Given a question, it may list more similar questions instead of answering, because there is plenty of text in the world in which questions follow questions.
- Further stages turn it into a conversation partner.

| Stage | What is done | What is gained |
| --- | --- | --- |
| **Pretraining** | Guessing the next token on vast text | Broad knowledge of language and the world |
| **Fine-tuning** | Further training on examples of "a question and a good answer" written by people | The manner of following instructions and answering questions |
| **Human feedback** | Adjusting toward the answers people judged better among several | Answers that are more helpful and not harmful |
| **System prompt** | Not training: instructions placed at the very start of the conversation | A tone and rules that differ by service |

- In the terms of Week 4, what pretraining yields is broad **knowledge**, and the later stages decide **the attitude with which that knowledge is used**.
- Because of these stages, models built on the same principle answer differently from service to service. This is one reason the answers differed when you compared two tools in the Week 1 lab.

## 3.3 Temperature: different answers to the same question

- In Section 1 we said "one token is chosen according to those probabilities". The value that sets **how evenly it is drawn** is the **temperature**.

<TempPlay lang="en" />

::: tip Try it
1. Lower the temperature to **0.1** and draw 12 times. How many different words come out?
2. Set the temperature to **1.0** and draw again.
3. Raise the temperature to **2.5** and draw. Does "a cloud" come out?
4. Watch the bars to see how the probability of the top candidate changes with temperature.
:::

| Temperature | Shape of the probabilities | Character of the answer |
| --- | --- | --- |
| Low | Concentrated on the top-scoring token | Similar and safe every time |
| Medium | Spread out moderately according to the scores | Natural and varied |
| High | Spread out evenly | Odd and hard to predict |

- This is why answers to the same question differ each time. The model only outputs probabilities, and chance enters in the act of **drawing** from them.
- Temperature resembles the **exploration and exploitation** of Week 4. A low temperature is exploitation, picking only what looks best; a high temperature is exploration, trying other things as well.
- In conversation services for general users, the temperature often cannot be changed directly. The service sets it to a suitable value.

::: tip Why "temperature"?
The name comes from physics. In physics, at low temperature particles gather in the lowest-energy state, and at high temperature they spread evenly over many states. The formula describing that distribution has the same shape as the one by which a model chooses a token.
:::

::: info ✏️ Think about it 9-3 (3 min)
For each of the following two jobs, is a low or a high temperature more suitable? Give a reason.

1. Extracting the dates and amounts from a contract into a table
2. Coming up with twenty candidate names for a club

And: does lowering the temperature **make hallucinations go away?**
:::

::: details Solution
1. **Low.** There is one right answer and the result should be the same every time. Variety is not needed.
2. **High.** Many non-obvious candidates are wanted. It is fine if some are odd; a person does the choosing.

**Lowering the temperature does not make hallucinations go away.** Temperature only changes how a token is drawn from the probabilities the model outputs. If the model **gives the highest probability to a wrong answer**, lowering the temperature makes it produce that wrong answer all the more surely. "The capital of Australia is Sydney" in the Week 2 playground was such a case. Lowering the temperature makes answers **consistent**, not **correct**.
:::

## 3.4 The context window: as much as it can see at once

- There is a limit to the number of tokens a model can take in at once. This is the **context window**.
- As we saw in Section 1, the whole conversation goes into the model as one long text. The system prompt, all the questions and answers so far, and any uploaded material must all fit inside this window.
- Properties that follow from this

| Property | Reason |
| --- | --- |
| Earlier content gets lost in a very long conversation | What overflows the window is cut off or summarized |
| A new conversation does not know the previous one | The model sees only the text in the window. There is no memory inside the model that carries across conversations |
| Giving it material improves the answer | The needed content is now inside the window (Week 3 lab) |
| It sometimes misses content in the middle even when it is in the window | The longer the text, the harder it is to consult every part evenly |

- Some services have a feature that remembers content from earlier conversations. This is not the model remembering; the service **puts notes it kept separately back into the window of the new conversation**.

## 3.5 The boundary of what a model knows

- A model's knowledge is **in its weights**. The weights do not change once training is over.
- So a model does not know what happened after the point where its training data ends, its **knowledge cutoff**.
- There are only two routes by which a model "knows" something.

| Route | What it is | Character |
| --- | --- | --- |
| **Weights** | What it learned from text seen during training | Broad but blurry. Cannot cite sources precisely. Nothing after the cutoff |
| **Context window** | The text that is in the window right now | Narrow but exact. Search results, uploaded files, the earlier conversation |

- A tool with web search answers by **putting what it searched into the context window**. The distinction between "answering from memory" and "answering by looking things up" in the Week 4 lab is the distinction between these two routes.

## 3.6 Hallucination revisited

In Week 2 we learned about hallucination as a phenomenon. Now we can connect it to the principle.

| The phenomenon seen in Week 2 | The principle seen this week |
| --- | --- |
| Gives plausible but wrong answers confidently | The model simply outputs **high-probability tokens**; there is no separate step that checks truth |
| Invents rather than saying it does not know | It was often trained such that a plausible answer is more likely to follow than "I don't know" |
| Invents references | It has seen the **format** of references many times, but the knowledge in the weights is blurry and cannot restore specific bibliographic details exactly |
| Gets numbers and calculations wrong | Numbers are cut into tokens without regard to place value |
| Does not know recent events | Text after the knowledge cutoff is not in the weights |
| Once wrong, stays wrong | A token once produced cannot be taken back, and becomes context for the next token |

- Hallucination is not a malfunction but **a basic property of models built this way**. It can be reduced but not eliminated.
- The way to reduce it also follows from the principle: **put the needed facts into the context window**. Asking with material provided and using a search feature do exactly that.
- And the conclusion of Week 2 stands unchanged: **verify with material outside the AI.**

## Summary

- **Pretraining** is learning by guessing the next token on vast text and "adjusting by the amount wrong". The answer is in the text itself, so no person has to supply it.
- Through **fine-tuning** and human feedback, a continuation machine becomes a conversation partner that follows instructions.
- **Temperature** sets how evenly a token is drawn from the probabilities. Lowering it makes answers consistent, not correct.
- The **context window** is how much a model can see at once. A model does not remember what happened between conversations.
- There are two routes by which a model knows things: its **weights** (broad and blurry) and the **context window** (narrow and exact).
- **Hallucination** is a basic property of this approach. Putting facts into the context reduces it, but verification is still needed.

## References

- Brown, T. B., et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems*, 33.
- Ouyang, L., et al. (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems*, 35.

Next: [Lab: prompt design in depth](./lab)
