# W13 · Data Flow in Neural Networks

> 🌐 [한국어판](../lecture-13-interactive/) · 🖥️ [Slide version](https://sswu-prism-lab.github.io/slides/mathematics-for-artificial-intelligence-2027/lecture-13-interactive/)

This week traces **what computations a vector or tensor goes through** as it passes layer by layer through a neural network, and **how the network learns** by following those computations backwards. Linear algebra (weeks 9–10), differentiation (week 11) and matrix calculus (week 12) all meet in this one topic.

> Author: Wonjun Ko, School of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- A neural network is a **function**. Which operations, exactly, is it composed of?
- Why do we handle grid-structured data such as images with **convolution**?
- **In which direction, and by how much**, should each of the many weights change so that the output moves closer to the target?

## Schedule (about 130 minutes)

| # | Topic | Key content | Time |
| :---: | --- | --- | :---: |
| 0 | Introduction | Week-12 recap, today's questions | 5 min |
| 1 | [Data flow in a perceptron](./perceptron) | Neuron → layer → batch, shapes and parameter counts | 30 min |
| 2 | [Data flow in a CNN](./convolution) | 1-D and 2-D convolution, output size, channels, pooling, flattening | 40 min |
| 3 | [Backpropagation](./backpropagation) | Loss functions, computation graphs, the chain rule, a 2-2-1 network | 30 min |
| 4 | [Gradient descent and training](./training) | Learning rate, softmax and cross-entropy, mini-batch SGD, capstone lab | 25 min |

Every page repeats the same cycle: **concept → playground → pen-and-paper exercise → numpy lab**. Each exercise is sized for 3–5 minutes.

::: tip How to use these notes
- **Playground**: press `▶ Play` to watch the animation or use `◀ ▶` to move one step at a time, and change the sliders and settings yourself. The computation being performed is shown underneath, with numbers.
- **✏️ Exercise**: solve it on paper first, then open "Solution" to check.
- **Lab code**: `▶ Run` executes Python inside your browser (the first run takes a few seconds to download the runtime). The labs use **numpy only**, with no high-level library such as PyTorch, so that you can see what actually happens inside each layer.
:::

## Week-12 recap: shapes of derivatives

The derivatives we will need for backpropagation, organised by shape.

| Function | Derivative | Shape |
| --- | --- | --- |
| $f:\mathbb{R}\to\mathbb{R}^n$ | tangent vector | $n\times 1$ |
| $f:\mathbb{R}^m\to\mathbb{R}$ | gradient | $1\times m$ |
| $\mathbf{f}:\mathbb{R}^m\to\mathbb{R}^n$ | Jacobian matrix | $n\times m$ |
| $f:\mathbb{R}^{n\times m}\to\mathbb{R}$ | gradient matrix | as many entries as the variable matrix |

The loss $L$ we study today is **a function that takes many parameters and returns a single scalar**. What we want is therefore the second and fourth rows of the table: the gradient that collects the partial derivative with respect to every parameter.

## Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbf{a}_{i}$ | output (activation) vector of layer $i$; $\mathbf{a}_0=\mathbf{x}$ is the input |
| $\mathbf{W}_i,\ \mathbf{b}_i$ | weight matrix and bias vector of layer $i$ |
| $\mathbf{z}_i$ | weighted sum before the activation, $\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i$ |
| $\sigma$ | activation function (the sigmoid, depending on context) |
| $L$ | loss function |
| $\eta$ | learning rate |
