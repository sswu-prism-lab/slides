# 1. Tokens and Next-Token Prediction

> 🌐 [한국어판](../lecture-9/tokens)

In Week 2 we said, for convenience, that a model predicts a "word". In this section we make that unit precise and follow, step by step, how one long answer gets produced.

## 1.1 From Week 2 to here

What we learned in Week 2, in one sentence: **a language model reads the text so far and assigns probabilities to what comes next.** At that point we did not open up the "model". Now we are ready to.

| What we learned in Part 2 | Its role in a large language model |
| --- | --- |
| Neurons and weights (Week 3) | The model is a neural network made of billions of weights or more |
| Adjust by the amount you were wrong (Weeks 5–6) | When it gets the next token wrong, it adjusts its weights by that amount |
| Backpropagation and many layers (Week 6) | Dozens of layers are stacked and trained by backpropagation |
| Word vectors (Week 7) | Each token is turned into a set of numbers before computation starts |

## 1.2 Tokens: the unit a model reads

- A model reads text neither letter by letter nor word by word. It reads in a unit between the two: the **token**.
- A token can be a word or a piece of a word.
- The list of all tokens a model knows is its **vocabulary**, usually tens of thousands to somewhat over a hundred thousand.
- Each token in the vocabulary has a number. To the model, text is **a string of numbers**.

<TokenPlay lang="en" />

::: tip Try it
1. Click through the four examples. Which one has many tokens for its number of characters?
2. Why is "A rare proper noun" cut into small pieces?
3. In "Numbers and dates", how is the number split? Does the split follow place value?
:::

::: info ✏️ Think about it 9-1 (3 min)
What problems would arise if a model read text **word by word**? And if it read **letter by letter**? Think about why the token is a unit in between.
:::

::: details Solution
- **The problem with words**: there is no end to the words in the world. New words, proper nouns, typos, and other languages keep appearing. A word not in the vocabulary cannot be handled at all. In a language like Korean, where particles and endings attach to words, every inflected form becomes a different word and the vocabulary grows without limit.
- **The problem with letters**: any text can be handled, but a single letter carries almost no meaning. The same sentence becomes a much longer string, so computation is costly and relations between far-apart letters are hard to learn.
- **The token is a compromise between the two.** Frequent words are kept whole as a single token for efficiency, and rare words are cut into pieces so that anything can be handled.
:::

- Things that tokens explain
  - **It cannot count letters.** Models often get "how many letters are in this word?" wrong, because they see tokens, not letters.
  - **It is weak at arithmetic.** Long numbers are cut up without regard to place value.
  - **Length and cost are counted in tokens.** Both how much a model can see at once and the usage limits of a service are set in numbers of tokens.

## 1.3 Becoming numbers

Text enters the model as follows.

| Step | What happens | Example |
| :---: | --- | --- |
| 1 | The text is cut into tokens | "Art", "ificial", " intelligence", … |
| 2 | Tokens are turned into numbers | 4821, 9307, 112, … |
| 3 | The **embedding** assigned to each number is looked up | One number becomes a set of hundreds to thousands of numbers |

- The **embedding** in step 3 is the word vector of Week 7. Tokens with similar meanings sit close together.
- The values of the embeddings are also set by training. They are part of the model's weights.

## 1.4 One token at a time

One run of the model's computation produces **one token**. A long answer is made by repeating that computation.

1. Feed in all the tokens so far.
2. The model computes, for every token in the vocabulary, "the probability that it comes next".
3. One token is chosen according to those probabilities.
4. The chosen token is appended to the end of the string.
5. Go back to 1. Stop when the "end" token is drawn.

- The way a conversational AI's answer seems to flow out a bit at a time is not staging. Tokens really are being produced one by one.
- The model does not write the whole answer in advance and then send it. It reads again up to the token it has just produced and then decides the next one.
- A token once produced **cannot be taken back.** If the model says something wrong early on, that becomes part of the context and affects what follows. This is the reason behind "one mistake in multi-step reasoning makes everything after it wrong" from Week 2.

## 1.5 Conversation is continuation too

- All a model does is continue text. So how does that become a conversation?
- A conversational AI service turns the whole conversation into **one long text** and feeds it to the model. It looks roughly like this.

```text
[system] You are a helpful AI assistant. …
[user] What is a neuron?
[assistant] A neuron is a brain cell that receives, processes, and passes on signals. …
[user] Say it more briefly.
[assistant]
```

- The model continues the text after the last line. That is the answer we see.
- What this picture tells us
  - The model **does not remember** the conversation. It simply reads the whole conversation again from the start each time. Because the earlier turns are in the text, it looks as if it remembers.
  - The **system prompt** at the top is a set of instructions the service inserts in advance. We do not see it, but it affects every answer.
  - The **prompt** we write is "the beginning of the text the model will continue". A good prompt is a text after which a good answer follows naturally. This is the starting point of Thursday's lab.

## Summary

- A model reads and writes text in **tokens**. A token is a word or a piece of a word.
- A token becomes a number, the number becomes an **embedding**, and computation begins.
- The model produces **one token at a time** and repeats this to build an answer. A token once produced cannot be taken back.
- A conversation is **the continuation of one long text**. The model does not remember the conversation; it reads it again each time.
- A **prompt** is the beginning of the text the model will continue.

Next: [2. Reading context: attention](./attention)
