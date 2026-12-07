# 2. Model Hubs and Model Cards

> 🌐 [한국어판](../lecture-11/hub)

There are more released models than anyone can count. To find a usable one among them and judge whether it is fit to use, where do you look and what do you read? This section covers the place where models are gathered and how to read the document attached to each one.

## 2.1 Model hubs

- A **model hub** is a place where released models are gathered. Anyone can upload and download models.
- It holds more than models.

| What is there | What it is |
| --- | --- |
| **Models** | Weights, the files needed to run them, and documentation |
| **Datasets** | Data used for training and evaluation |
| **Demos** | Pages where a model can be tried in a web browser with no installation |

- Nor is it only language models. Models that classify images, draw pictures, turn speech into text, and translate are all there: the kinds you tried in the Week 7 lab.
- The most widely used hub is Hugging Face. We look around it in Thursday's lab.

::: tip Intuition
A model hub resembles an **app store**. Since anyone can upload, good and less good things are mixed together. Just as you check the maker, the description, and the permissions before installing an app, you should check who made a model and what it does before using it.
:::

## 2.2 Reading a model's name

A model's name packs in information. Let us take apart the fictional name `haneul-mini-3b-instruct-q4`.

| Part | Meaning |
| --- | --- |
| `haneul-mini` | The name of the model family |
| `3b` | About 3 billion parameters (b for billion) |
| `instruct` | A version **fine-tuned** to follow instructions (Week 9); sometimes written `chat` |
| `q4` | A version whose weights are **quantized** to 4 bits (covered in Section 3) |

- Even within one family, performance and the computer needed differ greatly by size and version.
- A version without `instruct` or `chat` may be a pretrained-only "continuation machine". It is not suited to answering questions.
- Naming conventions differ from maker to maker. The name is only a clue; what is certain is in the **model card**.

## 2.3 Model cards

- A **model card** is the document attached to a model. It plays the role of the leaflet in a box of medicine or the ingredients label on a food package.
- It spread widely after researchers proposed in 2019 that "when releasing a model, we should also state what it was made for and under what conditions it was tested".

What to read in a model card:

| Item | What it tells you | Why it matters |
| --- | --- | --- |
| **Intended use** | What the model was made for | These are the uses the makers tested |
| **Out of scope** | Where it should not be used | These are uses the makers say they do not stand behind |
| **Training data** | What it learned from, and up to when | Week 6: a model is a mirror of its data. Week 9: the knowledge cutoff |
| **Evaluation** | What scores it got on which tests | Section 3 covers how to read them |
| **Limitations and bias** | Known weaknesses | These are problems the makers themselves disclosed |
| **License** | What is permitted | Section 1 |

<ModelCardPlay lang="en" />

::: tip Try it
1. First read the card from top to bottom.
2. Judge the five cases one by one. When you choose an answer, the item on the card that supports it is marked.
3. For the cases whose answer is "Use with care", tell your partner **what exactly needs care**.
:::

## 2.4 What is missing from a card is information too

- A model card is a document **the makers write themselves**. Nobody is forced to have it verified.
- So the missing items have to be read as well.

| What the card looks like | How to read it |
| --- | --- |
| The training data is described only as "various public sources" | You cannot know what it learned from, and it is hard to guess its biases |
| No limitations are listed at all | This does not mean there are none. They were not investigated or not disclosed |
| Only high evaluation scores are listed | Unfavorable results may have been left out |
| The card itself is empty | Do not use the model for anything important |

- There is a document of the same kind for data: a **datasheet** stating who collected it, how, and why. Read it when training or evaluating a model with that data.

::: info ✏️ Think about it 11-2 (3 min)
For a team project that builds "a tool that summarizes lecture notes", you found two open models. They seem to perform about the same. Their model cards read as follows. Which would you choose, and why?

- **Model A**: Intended use, training data, limitations, and license are all stated. Under limitations it says "sometimes gets proper nouns wrong when summarizing Korean".
- **Model B**: Only evaluation scores are stated. There is no limitations item.
:::

::: details Solution
**Model A** is the better choice.

- A states a weakness and B does not. That does not mean B has no weakness. It means **you do not know**.
- A's weakness is information you can use directly in the project. Knowing that it "gets proper nouns wrong", you can put **"check the names and terms in the summary against the original"** into your verification method.
- That the one who discloses weaknesses is more trustworthy applies equally to people, and to the project assessment criteria of Week 10 ("a presentation that states its limits honestly").
:::

## Summary

- A **model hub** gathers models, datasets, and demos. Anyone can upload, so you have to choose carefully.
- A **model's name** carries clues about its family, size, and version.
- In a **model card**, read the intended use, out-of-scope uses, training data, evaluation, limitations and bias, and license.
- A model card is written by the makers. **What is missing is information too.**

## References

- Mitchell, M., et al. (2019). Model cards for model reporting. *Proceedings of the Conference on Fairness, Accountability, and Transparency*, 220–229.
- Gebru, T., et al. (2021). Datasheets for datasets. *Communications of the ACM*, 64(12), 86–92.

Next: [3. Size, cost, and leaderboards](./size-and-benchmarks)
