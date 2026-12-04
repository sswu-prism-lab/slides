# 1. How AI Produces an Answer

> 🌐 [한국어판](../lecture-2/how-ai-answers)

Ask a conversational AI a question and it replies fluently, like someone who knows the answer. This section gives the simplest possible picture of how that reply is actually produced. The details come in Week 9.

## 1.1 Predicting what comes next

- At the center of a conversational AI is a **large language model (LLM)**.
- A language model does one thing: **it reads the text so far and predicts what comes next.**
  - After "The sky is clear and the sunlight is", the words "warm", "bright", and "dazzling" fit naturally; "salty" does not.
  - The model assigns a **probability** to every possible next word.
- A whole answer is built by repeating this prediction.
  1. Read the question and choose one next word.
  2. Append that word to the end of the text.
  3. Read the longer text and choose the following word.
  4. Repeat until done.
- The unit the model works with is a **token**. A token can be a word or a piece of a word. In these notes we simply say "word".

::: tip Intuition
Think of the **next-word suggestions** on a phone keyboard. Keep tapping the suggested word and you get a sentence that sounds reasonable. A language model is that feature trained on an enormous amount of text, so that it takes into account the flow of a whole document, not just one sentence.
:::

- Where does this ability come from?
  - The model learned by playing "guess the missing word" over and over on a vast collection of books, web pages, and code.
  - To guess the next word well, it has to capture grammar, facts, document formats, and even the flow of an argument to some degree. That is why a model trained only to predict the next word can translate, summarize, and explain.

## 1.2 Playground: choosing the next word

The playground below shows a sentence and candidates for the next word. Pick the most likely word, or draw several times according to the probabilities.

<NextWordPlay lang="en" />

::: tip Try it
1. In the first sentence, pick **the most likely word**. Is that answer correct?
2. In the same sentence, press **Draw 20 times**. How many wrong answers come out?
3. Switch to the second sentence and draw 20 times. What is different from the first?
4. The third sentence asks about a **novel that does not exist**. What answers come out?
:::

## 1.3 Plausible is not the same as true

- The model's criterion is not "is this true?" but **"is this likely to appear here?"**
  - Most of the time the likely word and the true word coincide, because facts that are stated often and consistently in text get high probability.
  - Sometimes they do not coincide. Then the model gives **plausible but wrong content** in a confident voice.
- This is called **hallucination**.
- What hallucinations are like
  - You cannot tell from the tone. Right and wrong answers are equally fluent.
  - The more perfect the format, the easier it is to be fooled. A reference with authors, a year, and a title may be invented from start to finish.
  - Saying something is often more "likely" than saying "I don't know". The third sentence in the playground is an example.

::: info ✏️ Think about it 2-1 (3 min)
In the first playground sentence, "The capital of Australia is", the wrong answer "Sydney" is set to a higher probability than the correct answer "Canberra". Explain why this could happen to a model trained by next-word prediction.
:::

::: details Solution
- The model learns which words **often appear together**. In text about Australia, Sydney, the largest and most famous city, appears far more often than Canberra.
- If "Australia" and "Sydney" are strongly tied together, Sydney's probability can go up even after "The capital of Australia is".
- So **appearing together often** is different from **the sentence being true**.
- Note: real models get widely known facts like this one right most of the time. The probabilities in the playground are made up to show the principle. Where this really happens is with facts that appear rarely in text and facts that are easy to confuse with similar ones.
:::

## 1.4 When to be especially careful

| Be careful with | Why |
| --- | --- |
| References, quotations, links | The format is easy to imitate, and the model does not check that the item exists |
| Numbers, dates, statistics | Many similar-looking values are easy to mix up |
| Recent events | The model's training ends at some point in time; it does not know what happened after |
| Little-known people, places, events | They appear rarely in the training text, so the evidence is weak |
| Long calculations, multi-step reasoning | One mistake in the middle makes everything after it wrong |

| Relatively reliable for | Why |
| --- | --- |
| Explaining widely known concepts | Many texts state them consistently |
| Polishing or summarizing text you provide | The needed content is in the input |
| Brainstorming, offering several viewpoints | There is no single right answer, so the risk of being wrong is small |

- Some tools search the web or read material you upload before answering. This reduces errors but does not remove them. The tool may misread a source, or add content that is not in the source.

## 1.5 The habit of verifying

Every lab in this course includes **"find one thing the AI got wrong"**. Make these three steps a habit.

1. **Check the original.** If the AI gives a source, open it. Does it exist? Does it really say that?
2. **Check through another route.** Compare with a textbook, the lecture notes, or material from a trustworthy institution. Asking a different AI tool the same question and looking for where the answers disagree also helps.
3. **Compare with what you know.** Once you have seen how often AI is wrong on a topic you know well, you get a feel for how much to doubt it on topics you do not know.

::: warning Caution
Asking the AI "Are you sure?" or "Give me evidence" is not verification. The evidence is produced the same way, so the AI can invent plausible evidence too. Verification must use **material outside the AI**.
:::

## Summary

- A language model builds an answer by repeatedly **predicting the next word**.
- Its criterion is **plausibility**, not truth. When the two diverge, you get a **hallucination**.
- Hallucinations cannot be detected from tone. Be especially careful with references, numbers, recent information, and little-known subjects.
- Verify with **material outside the AI**, not by asking the AI again.

Next: [2. Learning with AI](./learning-with-ai)
