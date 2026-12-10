# W7 · Vision and Language

> 🌐 [한국어판](../lecture-7/) · Slides: [W7 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-7/) · [W7 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-7-ko/)

This is the last week of Part 2. So far we have looked at neurons, learning, and neural networks in turn. This week we see what those ingredients actually achieve when put together, through two abilities: **seeing** and **speaking**. We follow how the way the brain sees the world became the blueprint for image-recognition networks, and how the idea of turning the meaning of words into numbers leads to today's conversational AI.

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- How does the brain recognize **objects** from the dots of light that enter the eye?
- What shape does the brain's way of seeing take when moved into a machine?
- Can the **meaning** of a word be expressed in numbers?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Week 6 review, today's questions | 5 min |
| 1 | [The seeing brain](./vision) | Visual pathway, Hubel and Wiesel, hierarchical processing | 20 min |
| 2 | [From visual cortex to convolutional networks](./cnn) | Filters, convolution, pooling, stacking layers | 25 min |
| 3 | [Language: the meaning of words as numbers](./language) | Language areas, distributional hypothesis, word vectors, a preview of transformers | 20 min |
| - | Wrap-up | Midterm information, preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: multimodal tools](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: experiment with the buttons and sliders.
- **✏️ Think about it**: write your own answer first, then open "Solution" to check.
:::

## About the midterm exam

- Date and place: Tuesday, April 20, 09:00–10:00, in the classroom
- Coverage: all of Part 2 (lecture notes for Weeks 3–7)
- How to prepare: redo the "Summary" and "Think about it" items of each section without AI. As practiced in the Week 3 lab, giving the lecture notes to an AI and having it quiz you also works well.

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| retina | 망막 | The layer at the back of the eye that turns light into nerve signals |
| visual cortex | 시각 피질 | The part of the cerebral cortex that processes visual information |
| receptive field | 수용장 | The region of the visual field a neuron responds to |
| simple cell / complex cell | 단순 세포 / 복합 세포 | Visual-cortex neurons that respond to a line at a specific position / even when the position shifts a little |
| hierarchical processing | 계층적 처리 | Combining simple features into more and more complex ones |
| convolutional neural network (CNN) | 합성곱 신경망 | A network built from layers that apply small filters across the whole image |
| filter (kernel) | 필터(커널) | A small set of weights that looks for a particular pattern in a small region |
| convolution | 합성곱 | Applying the same filter at every position of the image in turn |
| pooling | 풀링 | Reducing nearby values to one, making the result less sensitive to position |
| distributional hypothesis | 분포 가설 | The idea that words appearing in similar contexts have similar meanings |
| word vector (embedding) | 낱말 벡터(임베딩) | A set of numbers that represents the meaning of a word |
| transformer | 트랜스포머 | The network architecture underlying today's conversational AI |
| multimodal | 멀티모달 | Handling several kinds of information together, such as text, images, and sound |
