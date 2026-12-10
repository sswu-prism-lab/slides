# W6 · How Machines Learn

> 🌐 [한국어판](../lecture-6/) · Slides: [W6 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-6/) · [W6 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-6-ko/)

In Week 5 we saw that the brain learns by "adjusting by the amount it was wrong". This week we work hands-on with the perceptron, the first machine to learn by the same principle. We then follow the history in which great expectation and deep disappointment came twice before neural networks returned to center stage in 2012, and we look at how to check that a machine has really "learned".

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- How does a machine adjust its weights **by itself**?
- Why did neural network research freeze twice, and what **revived** it?
- How do we tell whether a machine has really learned or has only **memorized** the answers?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Week 5 review, today's questions | 5 min |
| 1 | [The perceptron: a neuron that learns by itself](./perceptron) | Learning rule, decision boundary, XOR | 25 min |
| 2 | [Two winters and a revival](./winters) | AI winters, backpropagation, expert systems, 2012 | 20 min |
| 3 | [Memorizing and generalizing](./generalization) | Training and test, overfitting, biased data | 20 min |
| - | Wrap-up | Preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: training a model without code](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: experiment with the buttons and sliders.
- **✏️ Think about it**: write your own answer first, then open "Solution" to check.
:::

## Timeline at a glance

| Year | Event | Trend |
| :---: | --- | --- |
| 1958 | Rosenblatt presents the perceptron | First wave of expectation |
| 1969 | Minsky and Papert publish *Perceptrons* | Start of the first winter |
| Early 1980s | Expert systems boom | Second wave of expectation (symbolic AI) |
| 1986 | Rumelhart, Hinton, and Williams publish the backpropagation paper | A way to train multi-layer networks |
| Late 1980s | The expert-system market collapses | Start of the second winter |
| 2012 | AlexNet wins the ImageNet competition | Revival as deep learning |

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| perceptron | 퍼셉트론 | A neuron model that learns by adjusting its own weights |
| bias | 편향 | A value added regardless of the input, playing the role of the threshold |
| decision boundary | 결정 경계 | The line where the output switches from 0 to 1 |
| linearly separable | 선형 분리 가능 | Able to be split into two classes by a single straight line |
| AI winter | AI 겨울 | A period when expectations and funding for AI fell sharply |
| expert system | 전문가 시스템 | A program into which an expert's knowledge is written as rules |
| backpropagation | 역전파 | Passing the output error backwards to adjust the weights of many layers |
| hidden layer | 은닉층 | A layer of neurons between input and output |
| training data | 훈련 데이터 | The data a model learns from |
| test data | 시험 데이터 | Unseen data used to check ability after learning |
| generalization | 일반화 | Doing well on data never seen before |
| overfitting | 과적합 | Memorizing the training data and so doing badly on new data |
| data bias | 데이터의 치우침 | Data that captures only part of the world |
