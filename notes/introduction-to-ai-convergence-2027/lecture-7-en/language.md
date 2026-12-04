# 3. Language: The Meaning of Words as Numbers

> 🌐 [한국어판](../lecture-7/language)

A neural network can handle only numbers. An image was a table of numbers from the start, but a word is not. How can the **meaning** of the word "cat" be expressed in numbers? This section starts from how the brain handles language and follows the story to the idea underlying today's conversational AI.

## 3.1 Language in the brain

- That the ability to use language is tied to particular parts of the brain became known in the 19th century through patients.

| Discovery | Damaged area | Symptoms |
| --- | --- | --- |
| Broca, 1861 | Lower rear part of the left frontal lobe | **Understands** speech but cannot **speak** fluently |
| Wernicke, 1874 | Upper rear part of the left temporal lobe | **Speaks** fluently but without sense, and cannot **understand** speech |

- Broca's patient understood what others said, but could himself utter only the single syllable "tan".
- What these cases taught us
  - Language is not one lump. **Producing speech** and **understanding speech** depend more heavily on different areas.
  - In most people, language is handled mainly by **the left side of the brain**.
- Today language is thought to be processed across a broad network in the brain, not by these two areas alone.

## 3.2 Two ways of handling meaning

Ways of giving a machine the meaning of words divide along the two roads of AI from Week 3.

| | As symbols | As numbers |
| --- | --- | --- |
| Method | People write in a dictionary and rules: "a cat is an animal", "an animal is a living thing" | Have the machine learn from vast text **how words are used** |
| Road | Symbolic AI | Connectionism |
| Strength | Precise and explainable | People do not have to write everything by hand |
| Weakness | All the world's knowledge cannot be written in | Hard to explain why the values came out as they did |

- It is the same story as the expert systems of Week 6. The meanings and uses of words are too many and too subtle to write down fully as rules.

## 3.3 The distributional hypothesis: knowing a word by its neighbors

::: info ✏️ Think about it 7-3 (3 min)
The same word fills the blank in each sentence below. Suppose it is a made-up word that does not really exist, "**tuba-tea**".

- "Every morning I drink a cup of warm **tuba-tea**."
- "Would you like sugar or milk in your **tuba-tea**?"
- "This café is famous for the aroma of its **tuba-tea**."

What is "tuba-tea" similar to? Why can you guess that without looking in a dictionary?
:::

::: details Solution
- You can guess that "tuba-tea" is **a drink similar to coffee or tea**.
- You can tell without a dictionary because of **the words that appear with it**. A word used with "warm", "a cup of", "drink", "sugar", "milk", "café", and "aroma" sits in the same places where coffee or tea would be used.
- This is how we learned the meaning of most words. Nobody learned to speak as a child by looking words up in a dictionary. We came to know meanings by hearing and reading, countless times, **in what places a word is used**.
:::

- This idea is called the **distributional hypothesis**: **words that appear in similar contexts have similar meanings.**
- Accept this idea and there is no need to define the meaning of a word separately. Just count **which words it appears with**. And that is a number.

## 3.4 Word vectors: meaning as position

- Each word is represented by **a set of several numbers**. This is called a **word vector** or an **embedding**.
- A set of two numbers can be seen as a point on a map (across, up). With hundreds of numbers the idea is the same: one word becomes **one point** in a very large space.
- The positions of these points are set **by learning**. As vast amounts of text are read, positions are adjusted little by little so that words appearing in similar contexts end up close to each other.
- As a result, **words with similar meanings sit close together and words with different meanings sit far apart.**

## 3.5 Playground: a map of words

<WordMapPlay lang="en" />

::: tip Try it
1. Click **"cat"**. What are its three nearest words?
2. Click **"coffee"** and **"Seoul"** too. What groups do the words on the map form?
3. Press the **"king − man + woman = ?"** button. Compare the two arrows.
4. Press **"Seoul − Korea + Japan = ?"** as well. What relation do the arrows stand for here?
:::

- What the experiment shows
  - **Closeness stands for similarity of meaning.**
  - **Direction stands for a relation.** "The direction from man to woman" is the same as "the direction from king to queen". "The direction from a country to its capital" is also the same across countries.
- A method for learning word vectors published in 2013 drew great attention by showing that such relations appear, to some degree, in real word vectors too.
- The striking part is that nobody taught it that "king and queen differ in gender". It was only trained **to guess the next word**, and this structure arose by itself along the way.

::: warning Caution
Because word vectors are learned from text, **they also learn the prejudices in the text.** Problems such as a particular occupation sitting close to a particular gender have been confirmed in real word vectors. This is "if the data is skewed, the model is skewed" from Week 6, showing up in language.
:::

## 3.6 From words to sentences

- Word vectors have a limit. Since each word is given one fixed point, they cannot capture **meaning that changes with context**.
  - "Bank" in "I sat on the river bank" and in "I opened a bank account" has different meanings but becomes the same point.
- Understanding a sentence requires handling **the order of words and their relations to each other**.
- In 2017 a network architecture called the **transformer** was published. In it, the words of a sentence consult one another and adjust their own vectors to fit the context.
- Today's conversational AI is this architecture made very large and trained on vast text at "guessing what comes next", the very task we met in Week 2.
- The details come in **Week 9**.

## 3.7 Language in the brain and in the machine

| | A person | A large language model |
| --- | --- | --- |
| Amount of language needed to learn | What is heard over a few years of childhood | More text than a person could read in a lifetime |
| How it learns | By hearing, speaking, seeing, and touching | By reading text alone |
| Link between words and the world | Knows "hot" from having been burned | Knows "hot" from which words appear with it |

- A machine has to read far more text than a person to reach a comparable level. It means there is something in how the human brain learns language that machines cannot yet do.
- Can what is learned from text alone, without experiencing the world directly, be called "understanding"? We return to this question in Week 12.

## Closing Part 2

Here is the story from Week 3 to Week 7, one line each.

| Week | In one line |
| :---: | --- |
| 3 | A neuron adds, compares, and sends. Connect neurons and anything can be computed |
| 4 | The brain arose to choose actions in a changing world, and that is why it learns |
| 5 | To learn is for synapses to change, and to adjust by the amount you were wrong |
| 6 | Machines learn by the same principle. Once data and computing power were in place, the principle showed its power |
| 7 | In both seeing and speaking, ideas taken from the brain became the design of the machine |

In Part 3 we build on this to understand today's AI and use it ourselves.

## Summary

- In the brain, **producing speech** and **understanding speech** depend more heavily on different areas.
- **The distributional hypothesis**: words that appear in similar contexts have similar meanings.
- A **word vector** represents the meaning of a word as a set of numbers, that is, a point in space. Closeness stands for similarity of meaning, and direction for a relation.
- Word vectors are learned from text, so they also learn the **prejudices** of the text.
- The **transformer** architecture, which handles context, underlies today's conversational AI.

## References

- Firth, J. R. (1957). A synopsis of linguistic theory, 1930–1955. In *Studies in linguistic analysis* (pp. 1–32). Blackwell.
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). Efficient estimation of word representations in vector space. *arXiv:1301.3781*.
- Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems*, 30.

Next: [Lab: multimodal tools](./lab)
