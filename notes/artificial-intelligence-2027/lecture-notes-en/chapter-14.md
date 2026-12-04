# 14 · Language, Vision, and the Ethics of AI

> 🌐 [한국어판](../lecture-notes/chapter-14) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-14/) · Textbook Sections 23.1, 24.1, 24.4–24.5, 25.1, 25.4–25.5, and 27.3

> A language model predicts the next word. An n-gram model does it by counting, and a transformer by reading the context with attention. A transformer pretrained on a huge amount of text is a large language model. Computer vision classifies images and detects objects with CNNs. When such systems are used for decisions about people, fairness, privacy, accountability, and safety become part of the design.

## 14.1 Language Models and N-grams

Natural language is ambiguous ("I saw the student with the telescope"), and understanding it needs knowledge about the world. A **language model** is a probability distribution over sequences of words. By the chain rule,

$$
P(w_1, w_2, \ldots, w_n) = \prod_{i=1}^{n} P(w_i \mid w_1, \ldots, w_{i-1})
$$

so a language model answers one question again and again: given the words so far, which word comes next? It is used to choose between candidates (speech recognition, spelling correction, translation) and to generate text (sample the next word, append it, and repeat).

An **$n$-gram model** makes a Markov assumption: the next word depends only on the $n - 1$ words before it. The probabilities of a **bigram** model ($n = 2$) are estimated by counting in a **corpus**.

$$
P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i)}{\textit{count}(w_{i-1})}
$$

The example corpus has the following five sentences (&lt;s&gt; marks the start of a sentence and &lt;/s&gt; the end).

| | Sentence |
| --- | --- |
| 1 | &lt;s&gt; the student reads the book &lt;/s&gt; |
| 2 | &lt;s&gt; the student writes the code &lt;/s&gt; |
| 3 | &lt;s&gt; the teacher reads the paper &lt;/s&gt; |
| 4 | &lt;s&gt; a student reads a paper &lt;/s&gt; |
| 5 | &lt;s&gt; the teacher writes the book &lt;/s&gt; |

"student" occurs 3 times and is followed by "reads" 2 times, so $P(\text{reads} \mid \text{student}) = 2/3$. "the" occurs 8 times and is followed by "book" 2 times, so $P(\text{book} \mid \text{the}) = 2/8$.

### Sparse data and smoothing

A larger $n$ sees more context, but the data needed explode. With a vocabulary of 100,000 words there are $10^{10}$ possible bigrams and $10^{15}$ trigrams, and most of them never occur. A pair that was never seen gets the probability 0 and makes a whole sentence impossible. **Smoothing** moves a little probability to unseen events. Add-one smoothing, for a vocabulary of size $V$:

$$
P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i) + 1}{\textit{count}(w_{i-1}) + V}
$$

An $n$-gram model cannot connect words that are far apart, and it treats words as unrelated symbols.

::: info Exercise · A bigram model by hand
Use the bigram model of the corpus above. The counts: &lt;s&gt; 5, the 8, a 2, student 3, teacher 2, reads 3, writes 2.

1. Compute $P(\text{the} \mid \langle s \rangle)$, $P(\text{teacher} \mid \text{the})$, $P(\text{reads} \mid \text{teacher})$, $P(\text{the} \mid \text{reads})$, and $P(\langle /s \rangle \mid \text{book})$.
2. Compute the probability of the sentence "the teacher reads the book". This sentence is not in the corpus.
3. What is the probability of the sentence "the student reads a book"? Why?
4. Compute $P(\text{book} \mid \text{a})$ with add-one smoothing. The vocabulary has 10 entries, including &lt;/s&gt;.
:::

::: details Solution
1. In order: 4/5 = 0.8, 2/8 = 0.25, 1/2 = 0.5, 2/3 = 0.667, 2/2 = 1.
2. With $P(\text{book} \mid \text{the}) = 2/8$, the product is $0.8 \times 0.25 \times 0.5 \times 0.667 \times 0.25 \times 1 = 0.0167$. The sentence was never seen, but every pair of neighbors has occurred, so it gets a sensible probability.
3. It is 0. The pair "a book" never occurs in the corpus, so $P(\text{book} \mid \text{a}) = 0/2$, and one zero factor makes the whole product zero. The sentence is fine English. The corpus is simply too small.
4. $(0 + 1) / (2 + 10) = 0.083$. With smoothing the sentence of item 3 gets a small but positive probability (0.00004). In exchange, the probabilities of the pairs that did occur go down: $P(\text{paper} \mid \text{a})$ falls from $1/2$ to $2/12$.
:::

## 14.2 Word Embeddings

A **word embedding** represents each word by a vector of a few hundred numbers. Words that are used in similar contexts get similar vectors. The vectors are learned by training a network to predict a word from its neighbors in a huge corpus (word2vec, 2013). Similarity is measured by the cosine: $\cos(\mathbf{u}, \mathbf{v}) = \mathbf{u} \cdot \mathbf{v} / (\lVert \mathbf{u} \rVert \lVert \mathbf{v} \rVert)$.

| Word | Vector (a toy example with 3 dimensions) | cos with coffee | cos with book |
| --- | --- | --- | --- |
| coffee | (0.9, 0.1, 0.2) | 1.00 | 0.27 |
| tea | (0.8, 0.2, 0.1) | 0.99 | 0.37 |
| book | (0.1, 0.9, 0.3) | 0.27 | 1.00 |
| paper | (0.2, 0.8, 0.4) | 0.40 | 0.98 |

Directions in the space can carry meaning: in real embeddings $\mathbf{v}_{king} - \mathbf{v}_{man} + \mathbf{v}_{woman}$ lies close to $\mathbf{v}_{queen}$. But one fixed vector per word is not enough. "bank" differs in "river bank" and "bank account", so the vectors must depend on the context.

## 14.3 Self-Attention and the Transformer

In **self-attention** every word looks at all other words and builds a new vector for itself from the relevant ones. Every word has a learned query $\mathbf{q}$, key $\mathbf{k}$, and value $\mathbf{v}$, and the attention weight of word $i$ for word $j$ is a softmax of the scores $\mathbf{q}_i \cdot \mathbf{k}_j$.

$$
a_{ij} = \frac{e^{\mathbf{q}_i \cdot \mathbf{k}_j / \sqrt{d}}}{\sum_m e^{\mathbf{q}_i \cdot \mathbf{k}_m / \sqrt{d}}}, \qquad \mathbf{c}_i = \sum_j a_{ij}\, \mathbf{v}_j
$$

Example: in "The robot dropped the cup because it was slippery," if the scores of "it" are 2.0 for cup, 0.5 for robot, and 0.0 for dropped, the weights are 0.74, 0.16, and 0.10. The new vector of "it" is mostly the information of "cup".

The **transformer** (2017) stacks layers of (self-attention, feedforward network) many times.

- Every word sees every word directly, so long distances are no problem, and all positions are computed at once, so training is fast on GPUs.
- Attention does not know the order, so position information is added to the input.
- The inputs are not words but **tokens**: words or pieces of words. The output is a softmax over the vocabulary that gives the probability of the next token.

## 14.4 Large Language Models

**Pretraining** trains a transformer on a huge amount of text with a task that needs no labels: predict the next token. The text is its own label (self-supervised learning). The pretrained model is then used for other tasks by **transfer learning**.

- **Fine-tuning**: continue training on a small labeled data set for the task.
- **Prompting**: describe the task in words, perhaps with a few examples, and let the model continue the text. No weights are changed.

A **large language model** (LLM) is a transformer with billions of weights, pretrained on a large part of the text that people have written.

| Year | Step |
| --- | --- |
| 2017 | the transformer architecture, first for machine translation |
| 2018 | BERT and GPT: pretraining on unlabeled text, then fine-tuning |
| 2020 | GPT-3: one model does many tasks from a prompt with a few examples |
| 2022 | ChatGPT: a language model trained further to hold a conversation, open to everyone |

A chat assistant is still a next-token predictor, and it writes its answer one token at a time.

### Abilities and limits

- What they do well: fluent text in many languages (summarizing, translating, rewriting, explaining), writing and explaining code, answering questions from a given document, and following instructions that they were never explicitly trained for.
- **Hallucination**: the model writes what is likely to follow, not what it has checked. It can state false facts and invent sources in the same confident tone.
- Unless it is given a search tool or documents, its knowledge ends at the date of its training data. It can make mistakes in arithmetic and in long chains of reasoning, and it reproduces the biases of its training text.
- How to use them well: treat the output as a draft, and check facts, numbers, citations, and code. Give the task, the audience, the documents, and an example as context. Do not paste private or confidential data into a public service. Whoever hands in a text remains responsible for it.

This field changes within months. What a model can do today is best checked today.

::: tip Lab · A bigram model and attention weights
The lab builds a bigram model, computes the probabilities of sentences, generates text, and computes the attention weights of the example above. The generated sentences are sensible from word to word, but often not as a whole.
:::

<PyRunner>

```python
import random
from math import exp
from collections import Counter
corpus = ["the student reads the book", "the student writes the code", "the teacher reads the paper",
          "a student reads a paper", "the teacher writes the book"]
unigrams, bigrams = Counter(), Counter()                    # 1) a bigram model: count pairs of neighboring words
for sentence in corpus:
    words = ["<s>"] + sentence.split() + ["</s>"]
    unigrams.update(words[:-1]); bigrams.update(zip(words, words[1:]))
vocabulary = sorted({w for s in corpus for w in s.split()} | {"</s>"})
def prob(a, b, k=0):                                        # P(b | a), with add-k smoothing
    return (bigrams[(a, b)] + k) / (unigrams[a] + k * len(vocabulary))
def sentence_prob(sentence, k=0):
    words = ["<s>"] + sentence.split() + ["</s>"]; p = 1.0
    for a, b in zip(words, words[1:]):
        p *= prob(a, b, k)
    return p
for s in ("the teacher reads the book", "the student reads a book"):
    print(f"P({s}) = {sentence_prob(s):.5f}   with add-one smoothing: {sentence_prob(s, 1):.7f}")
rnd = random.Random(3)
for _ in range(4):                                          # generate text one word at a time
    word, out = "<s>", []
    while len(out) < 12:
        choices = sorted(b for (a, b) in bigrams if a == word)
        word = rnd.choices(choices, weights=[bigrams[(word, b)] for b in choices])[0]
        if word == "</s>": break
        out.append(word)
    print("generated:", " ".join(out), "" if " ".join(out) in corpus else "  (not in the corpus)")
# 2) self-attention for the word "it" in: the robot dropped the cup because it was slippery
scores = {"robot": 0.5, "dropped": 0.0, "cup": 2.0}         # how well each word matches the query of "it"
values = {"robot": (1.0, 0.0), "dropped": (0.5, 0.5), "cup": (0.0, 1.0)}
weights = {w: exp(s) / sum(exp(x) for x in scores.values()) for w, s in scores.items()}    # softmax
new_vector = [sum(weights[w] * values[w][i] for w in scores) for i in (0, 1)]
print("attention weights:", {w: round(a, 3) for w, a in weights.items()}, " new vector:", [round(x, 3) for x in new_vector])
```

</PyRunner>

## 14.5 Computer Vision and Image Classification

**Computer vision** extracts information about the world from images. For a computer an image is a grid of numbers, and vision is hard because the same object appears as completely different grids, depending on viewpoint and distance, lighting, occlusion by other objects, and the variation within a category.

| Task | Output |
| --- | --- |
| **Classification** | one label for the whole image |
| **Detection** | a box and a label for every object |
| **Segmentation** | a label for every pixel |

Before 2012, vision systems put a classifier on top of features designed by people. Now a CNN learns the features. ImageNet, a data set of 1.2 million training images in 1,000 classes, drove the progress. The measure is the top-5 error: the correct class is not among the five most probable ones.

| Year | System | Top-5 error |
| --- | --- | --- |
| 2011 | hand-designed features | about 26% |
| 2012 | AlexNet: a CNN with 8 layers, trained on GPUs | 15.3% |
| 2015 | ResNet: 152 layers with skip connections | 3.6% |
| | a trained human, for comparison | about 5% |

Transfer learning makes this usable with little data: replace the last layer of a network that was pretrained on a large data set, and train on the new data (perhaps only a few hundred images). A high score is not understanding. A classifier can be fooled by changes that people cannot see (adversarial examples), and it can fail on images unlike its training data.

## 14.6 Detecting Objects

The output of object detection is a list: for every object a **bounding box**, a class, and a confidence score. Whether a predicted box is right is judged by its overlap with the true box, the **intersection over union** (IoU).

$$
\textit{IoU} = \frac{\text{area of the intersection}}{\text{area of the union}}
$$

If the true box is (2, 2, 8, 8) and the prediction is (4, 4, 10, 10), both boxes have the area 36, the intersection is 16, and the union is 56, so the IoU is 0.29. A box usually counts as correct from 0.5. Detection is evaluated by precision (the share of the reported boxes that is correct) and recall (the share of the true objects that was found).

| | How it works | Strength |
| --- | --- | --- |
| Two-stage detector | first proposes regions that may contain an object, then classifies each region and refines its box | accurate |
| One-stage detector | predicts boxes and classes for every cell of a grid in a single pass | fast enough for video |

A detector produces many overlapping boxes for the same object. **Non-maximum suppression** keeps the box with the highest score, deletes the boxes whose IoU with it is above a threshold, and repeats with the boxes that remain.

::: info Exercise · IoU and non-maximum suppression
A detector returns three boxes of the class "cup" in one image. A box is written as (left, bottom, right, top).

| Detection | Score | Box |
| --- | --- | --- |
| D1 | 0.9 | (2, 2, 8, 8) |
| D2 | 0.8 | (3, 3, 9, 9) |
| D3 | 0.7 | (10, 2, 14, 6) |

1. Compute the IoU of D1 and D2.
2. What is the IoU of D1 and D3?
3. Apply non-maximum suppression with the threshold 0.5. Which detections remain?
4. What changes with the threshold 0.6? What goes wrong when the threshold is too high or too low?
:::

::: details Solution
1. Each box has the area 36, and the intersection is $5 \times 5 = 25$. The IoU is $25 / (36 + 36 - 25) = 25/47 = 0.53$.
2. The boxes do not overlap, so it is 0.
3. Sorted by score: D1, D2, D3. Keep D1. D2 has the IoU 0.53 with D1, which is above 0.5, so it is deleted. D3 is kept. The result is D1 and D3: two cups.
4. The IoU 0.53 is not above 0.6, so D2 stays and three cups are reported. With a threshold that is too high, duplicate boxes of the same object survive. With one that is too low, one of two objects that stand close together is deleted.
:::

## 14.7 Ethics and Safety of AI

### Fairness and bias

A model learns from past data, and past data carry past bias. The data may under-represent a group, the labels may record biased decisions, and leaving out the sensitive attribute does not help, because other attributes (address, school, name) reveal it.

Example: a model scores 20 scholarship applicants in each of two groups, and everyone at or above a threshold is selected. Group A has 12 qualified people and group B has 8, and in group B equally qualified people get lower scores.

| Thresholds (A, B) | Selected | Qualified who are selected | Selected who are qualified |
| --- | --- | --- | --- |
| 60, 60: the same rule for all | A 65%, B 35% | A 92%, B 63% | A 85%, B 71% |
| 60, 46: equal selection rates | A 65%, B 65% | A 92%, B 88% | A 85%, B 54% |
| 60, 48: equal opportunity | A 65%, B 60% | A 92%, B 88% | A 85%, B 58% |

- Demographic parity: the same share of each group is selected.
- Equal opportunity: qualified people have the same chance in each group.
- Calibration: a selected person is equally likely to be qualified in each group.

When the groups differ in the data, these definitions cannot all hold at once. Which one to use is not a technical question. People must decide and justify it.

### Other issues

| Issue | The concern | What can be done |
| --- | --- | --- |
| Privacy and surveillance | models are trained on personal data, and face recognition makes mass surveillance cheap | collect less, anonymize, ask for consent, limit the use by law |
| Transparency and accountability | a deep network gives no reasons, and it is unclear who is responsible for harm | explainable models, human review, audits, clear liability |
| Misuse | fake images, voices, and texts (deepfakes), fraud, autonomous weapons | marking of generated content, safeguards in the systems, international rules |
| Work | tasks are automated, jobs change, and the gains may go to few | education and retraining, policy on how the gains are shared |
| Safety | a system pursues the objective that it was given, not the one we meant (the reward of Chapter 13) | careful objectives, human oversight, the ability to switch a system off |

Many governments regulate AI by the level of risk. The European Union adopted its AI Act in 2024, and Korea's AI Basic Act has been in force since January 2026. The details are still changing.

::: tip Lab · Overlapping boxes and fair thresholds
The lab implements IoU and non-maximum suppression and computes the four rates of the scholarship example for each choice of thresholds.
:::

<PyRunner>

```python
# 1) intersection over union and non-maximum suppression. A box is (x1, y1, x2, y2).
def area(b):
    return max(0, b[2] - b[0]) * max(0, b[3] - b[1])
def iou(a, b):
    inter = area((max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])))
    return inter / (area(a) + area(b) - inter)
truth, predicted = (2, 2, 8, 8), (4, 4, 10, 10)
print(f"IoU of the predicted box with the true box: {iou(truth, predicted):.3f}")
detections = [(0.9, (2, 2, 8, 8)), (0.8, (3, 3, 9, 9)), (0.7, (10, 2, 14, 6)), (0.6, (11, 3, 15, 7))]
def nms(dets, threshold):
    keep = []
    for score, box in sorted(dets, reverse=True):           # from the most confident detection down
        if all(iou(box, kept) <= threshold for _, kept in keep):
            keep.append((score, box))
    return keep
for threshold in (0.5, 0.3):
    print(f"NMS with threshold {threshold}: keeps the scores", [s for s, _ in nms(detections, threshold)])
# 2) fairness of a threshold. Each group: (scores, number of qualified people; their scores come first)
groups = {"A": ([75, 70, 57, 80, 73, 74, 72, 88, 81, 84, 67, 65, 38, 47, 20, 69, 52, 51, 60, 46], 12),
          "B": ([64, 70, 43, 82, 63, 68, 49, 54, 61, 35, 36, 47, 58, 20, 59, 44, 52, 29, 45, 60], 8)}
def rates(group, threshold):
    scores, qualified = group
    tp = sum(s >= threshold for s in scores[:qualified])    # qualified and selected
    fp = sum(s >= threshold for s in scores[qualified:])    # not qualified, but selected
    return f"selected {tp + fp:2d}/20   qualified who are selected {tp:2d}/{qualified:<2d}  " \
           f"unqualified who are selected {fp}/{20 - qualified:<2d}  selected who are qualified {tp:2d}/{tp + fp}"
settings = {"one threshold": (60, 60), "equal selection rate": (60, 46), "equal opportunity": (60, 48)}
for name, thresholds in settings.items():
    print(name)
    for g, t in zip("AB", thresholds):
        print(f"  group {g}, threshold {t}: {rates(groups[g], t)}")
```

</PyRunner>

## Summary

- A language model predicts the next word. An n-gram model estimates the probabilities by counting in a corpus and needs smoothing.
- A word embedding represents a word by a learned vector, and self-attention lets every token gather information from all other tokens.
- A transformer pretrained on a huge amount of text is a large language model. It is fluent and useful, and it can be wrong in a confident voice.
- Computer vision classifies images with CNNs, and object detection uses IoU and non-maximum suppression.
- Definitions of fairness conflict, and choosing among them is a human decision. Privacy, accountability, and safety are part of building AI.
