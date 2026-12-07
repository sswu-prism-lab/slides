# 2. Reading Context: Attention

> 🌐 [한국어판](../lecture-9/attention)

At the end of Week 7 we saw a limit of word vectors: since each word is given one fixed point, they cannot capture meaning that changes with context. This section covers the way past that limit, the computation at the center of every large language model today.

## 2.1 Same word, different meanings

- "I sat on the river bank." "I opened a bank account."
- "Bank" in the two sentences is the same token, and the embedding first looked up is the same. But the meanings are entirely different.
- How do we tell them apart? **We look at the surrounding words.** With "river" it is the side of a river; with "account" it is a place that keeps money.
- The model has to do the same. Each token must **consult the other tokens in its context and adjust its own vector**.

## 2.2 Attention: whom to consult, and how much

- **Attention** is the computation that does exactly this.
- For a single token in a sentence, it goes as follows.
  1. The token scores every other token in the sentence for **"how relevant is this to me?"**
  2. The scores are turned into **weights** that add up to 1.
  3. The vectors of the other tokens are mixed in those proportions and **added to its own vector.**
- As a result the vector for "bank" differs from sentence to sentence. A "bank" that consulted "river" heavily and a "bank" that consulted "account" heavily become different points.
- **Every token in the sentence does this at the same time.**

<AttentionPlay lang="en" />

::: tip Try it
1. Click the two "bank" sentences. Which word does "bank" consult most in each?
2. Click the two "animal" sentences. They differ in only the last word. What does "it" consult in each?
3. Small words such as "the", "a", and "on" are hardly consulted. Why?
:::

- An important point: the rule for which words to consult, and how much, is **not written in by people.** That rule is also made of weights, and they are set in the course of training the model to guess the next token well.

::: info ✏️ Think about it 9-2 (4 min)
What does "it" refer to in each of the following sentences?

1. "The trophy did not fit in the suitcase because **it** was too big."
2. "The trophy did not fit in the suitcase because **it** was too small."

For "it" to consult the right word, **what else** must be known besides grammar?
:::

::: details Solution
1. "It" is **the trophy**. A thing that is too big does not fit.
2. "It" is **the suitcase**. If the container is too small, things do not fit.

The two sentences differ by one word and have exactly the same grammatical structure. Yet what "it" refers to changes.

- Grammar alone cannot answer this. It takes knowledge about the world: **what sizes things must be for one to fit inside another**.
- Sentences like these were for a long time a very hard problem for machines, because solving them with rules would mean writing in all the common sense in the world.
- Today's large language models get most such problems right. While training to guess the next token on vast text, their weights were tuned so that attention picks out relations like these. Whether that can be called "understanding" is taken up again in Week 12.
:::

## 2.3 Stacking layers

- One round of attention gives each token a vector that reflects a little of its context. This is repeated over **many layers**.
- It resembles the hierarchical processing of vision from Week 7. What the vectors carry changes as you go up the layers.

| Layers | What the vectors mainly carry (a rough tendency) |
| --- | --- |
| Lower | The form of the word, part of speech, relations to nearby words |
| Middle | Sentence structure, who did what, what a pronoun refers to |
| Upper | The topic and flow of the whole text, clues about what comes next |

- **The vector of the last token** coming out of the top layer is used to compute "the probabilities of the next token".
- The network architecture built by stacking attention layers like this is the **transformer**. It was published in 2017.

## 2.4 What the transformer brought

- Language networks before the transformer read text **one token at a time, from the front**. They easily lost relations between far-apart words, and having to read in order made training slow.
- In a transformer, all the tokens of a sentence consult one another **directly and at the same time**.
  - Far-apart words are linked in one step.
  - The computation can be done in parallel, which suits GPUs.
- In terms of "data, computing power, algorithms" from Week 6, the transformer was **the algorithm that made it possible to use vast data and large computing power to the full**.
- That is why models could be made very large.

| | The perceptron of Week 6 | Today's large language models |
| --- | --- | --- |
| Number of weights (**parameters**) | 3 | Billions to hundreds of billions, or more |
| Training data | 12 points | More text than a person could read in a lifetime |
| Principle of learning | Adjust by the amount you were wrong | **The same** |

::: tip Intuition
When someone in a meeting asks "So what happened with that matter?", we work out what "that matter" is by recalling **the relevant things said earlier**. We do not reread the minutes from start to finish giving every line equal weight. Attention is a device that does this "pick out what is relevant and consult it" for every word, at every layer.
:::

- A note on the name: attention borrowed its name from human "attention", but that does not mean it works the way attention does in the brain. As we saw in Week 7, being **inspired by** something is different from **copying** it.

## Summary

- The same token means different things in different contexts. The model must **adjust each token's vector to fit its context**.
- **Attention** computes weights for how much a token consults the others, mixes them in those proportions, and adjusts the token's own vector.
- The rule for what to consult is not written by people but **set by training**.
- Stacking many attention layers gives the **transformer**.
- Because it can be computed in parallel, the transformer made very large models possible. The principle of learning is the same as for the perceptron.

## References

- Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems*, 30.
- Levesque, H. J., Davis, E., & Morgenstern, L. (2012). The Winograd schema challenge. *Proceedings of the Thirteenth International Conference on Principles of Knowledge Representation and Reasoning*, 552–561.

Next: [3. From training to conversation](./training)
