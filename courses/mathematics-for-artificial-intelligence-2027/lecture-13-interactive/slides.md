---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: MAI - Lecture 13 (Interactive)
download: true
info: |
  ## Mathematics for Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/mathematics-for-artificial-intelligence-2027/lecture-13-interactive-ko/
---
<style>
.dark .slidev-page,
.dark .slidev-layout,
.dark .slide-container,
.dark #slide-content,
.dark .slidev-nav-go-container {
  background: #000000 !important;
}
.tikz-fig {
  background: #ffffff;
  border-radius: 8px;
  padding: 0.4rem 0.6rem;
}
</style>

<div class="absolute top-0 left-0 right-0 border-t border-gray-300"></div>

<div class="absolute top-4 left-6 flex items-center gap-3">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo.png" class="dark:hidden" style="height: 4rem;" />
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo_dark.png" class="hidden dark:block" style="height: 4rem;" />
</div>

<div class="h-full flex flex-col items-center justify-center text-center px-10" style="padding-top: 4rem;">
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">Mathematics for Artificial Intelligence</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 13: Data Flow in Neural Networks <span style="font-size:0.75em;">(interactive)</span></p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">Wonjun Ko, Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">Assistant Professor</p>
    <p style="margin: 0;">School of AI Convergence</p>
    <p style="margin: 0;">Sungshin Women's University</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">Spring 2027</p>
</div>

---
layout: prism
heading: Course Schedule
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">Course Overview</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">Numbers, Operations, and Systems</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">Analysis of Functions</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">Probability, Part 1</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">Probability, Part 2</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">Statistics</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">Midterm Review</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">Midterm Exam</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">Linear Algebra, Part 1</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">Linear Algebra, Part 2</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">Differentiation</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">Matrix Calculus</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">Data Flow in Neural Networks</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">Final Review</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">Final Exam</span></p>
  </div>
</div>

---
layout: prism
heading: "Today's schedule"
---

<div class="ex">

| # | Topic | Key content | Time |
| :---: | --- | --- | :---: |
| 1 | Data flow in a perceptron | neuron → layer → batch, shapes and parameter counts | 30 min |
| 2 | Data flow in a CNN | 1-D and 2-D convolution, output size, channels, pooling, flattening | 40 min |
| 3 | Backpropagation | loss, computation graphs, the chain rule, a 2-2-1 network | 30 min |
| 4 | Gradient descent and training | learning rate, softmax and cross-entropy, mini-batch SGD | 25 min |

</div>

- Each topic runs **concept → playground → pen-and-paper exercise → numpy lab**.
  - In a playground press `▶ Play` or step with `◀ ▶`, and change the settings yourself.

---
layout: prism
heading: "Week-12 recap: shapes of derivatives"
---

| Function | Derivative | Shape |
| --- | --- | --- |
| $f:\mathbb{R}\to\mathbb{R}^n$ | tangent vector | $n\times 1$ |
| $f:\mathbb{R}^m\to\mathbb{R}$ | gradient | $1\times m$ |
| $\mathbf{f}:\mathbb{R}^m\to\mathbb{R}^n$ | Jacobian matrix | $n\times m$ |
| $f:\mathbb{R}^{n\times m}\to\mathbb{R}$ | gradient matrix | as many entries as the variable matrix |

- Today's loss $L$ is **a function of many parameters that returns one scalar**.
  - What we want is the gradient: the partial derivative for every parameter.

---
layout: prism
heading: "Outline"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">1. Data flow in a perceptron</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">2. Data flow in a CNN</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">3. Backpropagation</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">4. Gradient descent and training</span></p>
  </div>

</div>

---
layout: prism
heading: "A neural network is a function"
---

- A network is a **function** $\hat{\mathbf{y}}=f(\mathbf{x};\boldsymbol{\theta})$ of the input $\mathbf{x}$ and the parameters $\boldsymbol{\theta}$.
- It is a **composition** of simple functions (layers).

$$
f = f_L \circ f_{L-1} \circ \cdots \circ f_1
$$

- The input is a vector of numbers, a [feature vector]{.hl}.
- Computing values from the input towards the output is [forward propagation]{.hl}.

---
layout: prism
heading: "One neuron: weighted sum and activation"
---

- **Weighted sum**: multiply inputs by weights, add them and add a bias — the **dot product** of week 9.
- **Activation**: apply a nonlinear function $\sigma$ to the result.

$$
z = \sum_{i=1}^{m} w_i x_i + b = \mathbf{w}^\top \mathbf{x} + b, \qquad a = \sigma(z)
$$

- A weight says "how much does this input matter"; the bias says "how easily does the neuron switch on".
  - The dot product is large when $\mathbf{x}$ points along $\mathbf{w}$: a neuron measures how closely the input resembles its pattern.

---
layout: prism
heading: "Lab: one neuron"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

x = np.array([1.0, 2.0, -1.0])    # three inputs
w = np.array([0.5, -0.3, 0.8])    # three weights
b = 0.1                           # bias

z = w @ x + b                     # weighted sum (dot product + bias)
a = sigmoid(z)                    # activation

print("weighted sum z =", round(z, 4))
print("output a = sigmoid(z) =", round(a, 4))
```

</PyRunner>

---
layout: prism
heading: "One layer: one matrix multiplication"
---

- If $n$ neurons receive the same $m$ inputs, **stack their weight vectors as rows** of an $n\times m$ matrix $\mathbf{W}$.

$$
\mathbf{a}_i = \sigma(\mathbf{W}_i \mathbf{a}_{i-1} + \mathbf{b}_i),
\qquad \mathbf{W}_i \in \mathbb{R}^{n\times m},\ \ \mathbf{a}_{i-1}\in\mathbb{R}^{m},\ \ \mathbf{b}_i,\mathbf{a}_i\in\mathbb{R}^{n}
$$

- $\sigma$ is applied to each component separately.
- **Check shapes**: $(n\times m)(m\times 1)=(n\times 1)$
  - The inner numbers $m$ must agree; the result takes the outer number $n$.

---
layout: prism
heading: "Exercise 1-1 (3 min)"
---

<div class="ex">

Compute the layer output $\mathbf{a}=\mathrm{ReLU}(\mathbf{W}\mathbf{x}+\mathbf{b})$, where $\mathrm{ReLU}(z)=\max(0,z)$.

$$
\mathbf{W}=\begin{bmatrix}1&-2\\0&3\\2&1\end{bmatrix},\quad
\mathbf{b}=\begin{bmatrix}-1\\-1\\0\end{bmatrix},\quad
\mathbf{x}=\begin{bmatrix}2\\1\end{bmatrix}
$$

</div>

---
layout: prism
heading: "Exercise 1-1 · Solution"
---

<div class="ex sol">

$\mathbf{W}$ is $3\times 2$ and $\mathbf{x}$ is $2\times 1$, so the result is $3\times 1$.

$$
\mathbf{W}\mathbf{x}=\begin{bmatrix}1\cdot 2+(-2)\cdot 1\\0\cdot 2+3\cdot 1\\2\cdot 2+1\cdot 1\end{bmatrix}=\begin{bmatrix}0\\3\\5\end{bmatrix},
\qquad
\mathbf{z}=\mathbf{W}\mathbf{x}+\mathbf{b}=\begin{bmatrix}-1\\2\\5\end{bmatrix}
$$

ReLU replaces negatives by $0$, so $\mathbf{a}=\begin{bmatrix}0&2&5\end{bmatrix}^\top$.

</div>

---
layout: prism
heading: "Activation functions: why nonlinear?"
---

| Name | Formula | Output range | Typical use |
| --- | --- | --- | --- |
| ReLU | $\max(0, z)$ | $[0,\infty)$ | between layers (hidden layers) |
| sigmoid | $\dfrac{1}{1+e^{-z}}$ | $(0,1)$ | output of binary classification |
| tanh | $\dfrac{e^{z}-e^{-z}}{e^{z}+e^{-z}}$ | $(-1,1)$ | hidden layers |

- Without activation functions, stacking layers achieves nothing. The next exercise shows why.

---
layout: prism
heading: "Exercise 1-2 (4 min)"
---

<div class="ex">

Consider two layers with no activation function: $\mathbf{a}_1=\mathbf{W}_1\mathbf{x}+\mathbf{b}_1$ and $\mathbf{a}_2=\mathbf{W}_2\mathbf{a}_1+\mathbf{b}_2$.

$$
\mathbf{W}_1=\begin{bmatrix}1&2\\0&1\end{bmatrix},\ \mathbf{b}_1=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\mathbf{W}_2=\begin{bmatrix}1&-1\end{bmatrix},\ \mathbf{b}_2=\begin{bmatrix}2\end{bmatrix}
$$

Merge them into a **single layer** $\mathbf{a}_2=\mathbf{W}\mathbf{x}+\mathbf{b}$ and find $\mathbf{W}$ and $\mathbf{b}$.

</div>

---
layout: prism
heading: "Exercise 1-2 · Solution"
---

<div class="ex sol">

Substituting and expanding,

$$
\mathbf{a}_2=\mathbf{W}_2(\mathbf{W}_1\mathbf{x}+\mathbf{b}_1)+\mathbf{b}_2=(\mathbf{W}_2\mathbf{W}_1)\mathbf{x}+(\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2)
$$

$$
\mathbf{W}=\mathbf{W}_2\mathbf{W}_1=\begin{bmatrix}1\cdot1+(-1)\cdot0 & 1\cdot2+(-1)\cdot1\end{bmatrix}=\begin{bmatrix}1&1\end{bmatrix},\qquad
\mathbf{b}=\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2=1+2=3
$$

So **any stack of linear layers equals one linear layer.** Only by inserting a nonlinear function between layers does depth start to matter.

</div>

---
layout: prism
heading: "Playground: follow the forward pass"
---

<MlpFlow lang="en" />

---
layout: prism
heading: "Batches: many inputs at once"
---

- Stack $B$ inputs **one per row** into a matrix $\mathbf{X}\in\mathbb{R}^{B\times m}$: a [batch]{.hl}.
- The inputs now lie as row vectors, so transpose the weight matrix and multiply on the **right**.

$$
\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top\in\mathbb{R}^{B\times n},\qquad \mathbf{A}=\sigma(\mathbf{Z})
$$

- Shapes: $(B\times m)(m\times n)=(B\times n)$
  - Row $k$ of the result equals what input $k$ would give on its own.
  - The bias is added to every row (broadcasting).

---
layout: prism
heading: "Lab: forward pass of a batch"
---

<PyRunner side>

```python
import numpy as np

W = np.array([[1.0, -2.0],
              [0.0,  3.0],
              [2.0,  1.0]])          # 3 x 2  (2 inputs -> 3 nodes)
b = np.array([-1.0, -1.0, 0.0])      # biases of the 3 nodes

# a batch of 4 inputs, one per row: 4 x 2
X = np.array([[2.0, 1.0],
              [0.0, 0.0],
              [1.0, -1.0],
              [-1.0, 2.0]])

Z = X @ W.T + b                      # (4 x 2)(2 x 3) = 4 x 3; b is added to every row
A = np.maximum(0.0, Z)               # ReLU

print("X :", X.shape, " W.T :", W.T.shape, " Z :", Z.shape)
print("Z =\n", Z)
print("A = ReLU(Z) =\n", A)

# Does the first input alone give the same result? (same input as Exercise 1-1)
print("first row on its own:", np.maximum(0.0, W @ X[0] + b))
```

</PyRunner>

---
layout: prism
heading: "Counting shapes and parameters"
---

- Number of parameters of a layer with $m$ inputs and $n$ outputs

$$
\underbrace{n\times m}_{\text{weights}}+\underbrace{n}_{\text{biases}}=n(m+1)
$$

- The batch size $B$ changes only the **shape of the data**, not the number of parameters.

---
layout: prism
heading: "Exercise 1-3 (4 min)"
---

<div class="ex">

An MLP takes $28\times28$ handwritten-digit images flattened into vectors of length $784$. The layer sizes are $784\to128\to64\to10$.

1. Give the shapes of the weight matrices $\mathbf{W}_1,\mathbf{W}_2,\mathbf{W}_3$.
2. Find the total number of parameters.
3. If $32$ images are fed as a batch, what are the shapes of the input matrix and of the final output matrix?

</div>

---
layout: prism
heading: "Exercise 1-3 · Solution"
---

<div class="ex sol">

1. $\mathbf{W}_1\in\mathbb{R}^{128\times784}$, $\mathbf{W}_2\in\mathbb{R}^{64\times128}$, $\mathbf{W}_3\in\mathbb{R}^{10\times64}$
2. Apply $n(m+1)$ layer by layer.
   - Layer 1: $128\times(784+1)=100{,}480$
   - Layer 2: $64\times(128+1)=8{,}256$
   - Layer 3: $10\times(64+1)=650$
   - Total: $100{,}480+8{,}256+650=109{,}386$
3. Input $\mathbf{X}\in\mathbb{R}^{32\times784}$, output $\in\mathbb{R}^{32\times10}$. In between the shape flows $32\times128\to32\times64$.

</div>

---
layout: prism
heading: "Lab: tracing shapes through an MLP"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

sizes = [784, 128, 64, 10]           # layer sizes
B = 32                               # batch size

# create the parameters
params = []
for m, n in zip(sizes[:-1], sizes[1:]):
    W = rng.standard_normal((n, m)) * 0.05
    b = np.zeros(n)
    params.append((W, b))

# forward pass, printing the shape at every stage
A = rng.random((B, sizes[0]))        # 32 fake images
print("input         :", A.shape)
total = 0
for i, (W, b) in enumerate(params, start=1):
    Z = A @ W.T + b
    A = np.maximum(0.0, Z) if i < len(params) else Z   # no activation on the last layer
    total += W.size + b.size
    print(f"after layer {i} :", A.shape, f"({W.size + b.size:,} parameters)")
print(f"total parameters : {total:,}")
```

</PyRunner>

---
layout: prism
heading: "Summary: perceptron"
---

- One neuron is a **dot product + bias + nonlinear function**.
- One layer is $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$: a matrix product and an element-wise function.
- Without nonlinear activations, several layers collapse into one.
- A batch is processed at once by $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$.
- A layer has $n(m+1)$ parameters.

---
layout: prism
heading: "Outline"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">1. Data flow in a perceptron</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">2. Data flow in a CNN</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">3. Backpropagation</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">4. Gradient descent and training</span></p>
  </div>

</div>

---
layout: prism
heading: "Why convolution?"
---

- Flattening an image into a perceptron causes two problems.
  - **Too many parameters.** Connecting $224\times224\times3=150{,}528$ numbers to $1{,}000$ nodes takes about $150$ million weights.
  - **Spatial structure is lost.** "This pixel is next to that one" disappears.
- A [convolutional neural network (CNN)]{.hl} **reuses one small set of weights at every position**.
- An image tensor is $\mathbb{R}^{H\times W\times C}$: greyscale has $C=1$, colour has $C=3$.

---
layout: prism
heading: "One-dimensional convolution"
---

- Convolution slides one function over another, multiplying the overlap and adding.

$$
(f \star g)(t) \equiv \int_{-\infty}^{\infty} f(\tau)\, g(t-\tau)\, \mathrm{d}\tau
\qquad\Longrightarrow\qquad
y[i]=\sum_{j=0}^{K-1} x[i+j]\,k[j]
$$

- The small array $k$ sliding over the input is the [kernel]{.hl}.
  - One output cell is **the dot product of the kernel with the input inside the window**.
- The mathematical definition **flips** the kernel. Without flipping it is properly cross-correlation, but deep learning calls it convolution by convention.

---
layout: prism
heading: "Playground: 1-D convolution"
---

<Conv1dPlay lang="en" />

---
layout: prism
heading: "Exercise 2-1 (4 min)"
---

<div class="ex">

For the input $x=[2,\ 6,\ 15,\ 31,\ 56,\ 27,\ 15,\ 0,\ -11]$ and the kernel $k=[-1,\ 0,\ 1]$,

1. compute the result with no padding;
2. compute the result after appending one $0$ on each side (zero padding).

</div>

---
layout: prism
heading: "Exercise 2-1 · Solution"
---

<div class="ex sol">

With the kernel $[-1,0,1]$ in place, $y[i]=-x[i]+0\cdot x[i+1]+x[i+2]=x[i+2]-x[i]$: **the difference of two values two cells apart**.

1. No padding: the kernel fits in $9-3+1=7$ positions.

   $$
   [\,15-2,\ 31-6,\ 56-15,\ 27-31,\ 15-56,\ 0-27,\ -11-15\,]=[\,13,\ 25,\ 41,\ -4,\ -41,\ -27,\ -26\,]
   $$

2. Zero padding: the input becomes $[0,2,6,15,31,56,27,15,0,-11,0]$, so the output length is $11-3+1=9$, the same as the input. One value is added at each end.

   $$
   [\,6-0,\ 13,\ 25,\ 41,\ -4,\ -41,\ -27,\ -26,\ 0-0\,]=[\,6,\ 13,\ 25,\ 41,\ -4,\ -41,\ -27,\ -26,\ 0\,]
   $$

**Interpretation.** This kernel is the discrete version of the derivative from week 11 (a central difference). It is positive where the input rises, negative where it falls, and larger in magnitude where the change is steeper. A kernel is thus a **detector for a particular pattern** in the input.

</div>

---
layout: prism
heading: "Lab: 1-D convolution"
---

<PyRunner side>

```python
import numpy as np

def conv1d(x, k, pad=0, stride=1):
    """1-D convolution (deep-learning style: the kernel is not flipped)."""
    x = np.concatenate([np.zeros(pad), x, np.zeros(pad)])   # zero padding
    K = len(k)
    n_out = (len(x) - K) // stride + 1                      # output length
    y = np.zeros(n_out)
    for i in range(n_out):
        window = x[i * stride : i * stride + K]             # input inside the window
        y[i] = window @ k                                   # dot product
    return y

x = np.array([2, 6, 15, 31, 56, 27, 15, 0, -11], dtype=float)
k = np.array([-1, 0, 1], dtype=float)

print("no padding          :", conv1d(x, k))
print("zero padding (P=1)  :", conv1d(x, k, pad=1))
print("stride 2 (P=1, S=2) :", conv1d(x, k, pad=1, stride=2))
print("flipped kernel      :", conv1d(x, k[::-1]), "<- mathematical convolution")
```

</PyRunner>

---
layout: prism
heading: "Padding, stride and output size"
---

- [Zero padding]{.hl}: pad the border with zeros to keep the size; $P$ cells on each side.
- [Stride]{.hl}: the number of cells $S$ the kernel moves at a time.

$$
N_{\text{out}}=\left\lfloor\frac{N+2P-K}{S}\right\rfloor+1
$$

- How to read it: with padded length $N+2P$ and the kernel at the far left, $N+2P-K$ cells of room remain.
  - Moving $S$ at a time allows $\lfloor (N+2P-K)/S\rfloor$ more moves; $+1$ counts the start.

---
layout: prism
heading: "Exercise 2-2 (3 min)"
---

<div class="ex">

Find the output size (side length) in each case.

1. Input $32\times32$, kernel $5\times5$, $P=2$, $S=1$
2. Input $32\times32$, kernel $3\times3$, $P=0$, $S=2$
3. Input $28\times28$, kernel $3\times3$, $P=1$, $S=2$
4. With $S=1$ and an odd kernel size $K$, what must $P$ be for the output to keep the input size?

</div>

---
layout: prism
heading: "Exercise 2-2 · Solution"
---

<div class="ex sol">

1. $\lfloor(32+4-5)/1\rfloor+1=31+1=32$ → $32\times32$ (size preserved)
2. $\lfloor(32+0-3)/2\rfloor+1=\lfloor14.5\rfloor+1=15$ → $15\times15$
3. $\lfloor(28+2-3)/2\rfloor+1=\lfloor13.5\rfloor+1=14$ → $14\times14$
4. From $N+2P-K+1=N$ we get $P=\dfrac{K-1}{2}$: $P=1$ for $K=3$, $P=2$ for $K=5$.

</div>

---
layout: prism
heading: "Two-dimensional convolution"
---

- Place the $K\times K$ kernel on the top-left of the input, multiply overlapping cells, add, and write one output cell.
- Move the kernel right, and at the end of a row one row down.

$$
y[i,j]=\sum_{a=0}^{K-1}\sum_{b=0}^{K-1} x[\,iS+a,\ jS+b\,]\;k[a,b]
$$

- Apply the output-size formula to the height and the width separately.

---
layout: prism
heading: "Playground: 2-D convolution"
---

<Window2dPlay mode="conv" lang="en" />

---
layout: prism
heading: "Exercise 2-3 (5 min)"
---

<div class="ex">

Apply the $3\times3$ kernel to the $4\times4$ input below with no padding and stride $1$.

$$
x=\begin{bmatrix}1&2&0&1\\0&1&3&1\\2&1&0&0\\1&0&1&2\end{bmatrix},\qquad
k=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

</div>

---
layout: prism
heading: "Exercise 2-3 · Solution"
---

<div class="ex sol">

The output size is $\lfloor(4-3)/1\rfloor+1=2$, so the output is $2\times2$.

The middle column of this kernel is $0$, so inside each window we only need **(sum of the left column) − (sum of the right column)**.

- $y[0,0]$: window rows 0–2, columns 0–2. Left $1+0+2=3$, right $0+3+0=3$ → $3-3=0$
- $y[0,1]$: window rows 0–2, columns 1–3. Left $2+1+1=4$, right $1+1+0=2$ → $4-2=2$
- $y[1,0]$: window rows 1–3, columns 0–2. Left $0+2+1=3$, right $3+0+1=4$ → $3-4=-1$
- $y[1,1]$: window rows 1–3, columns 1–3. Left $1+1+0=2$, right $1+0+2=3$ → $2-3=-1$

$$
y=\begin{bmatrix}0&2\\-1&-1\end{bmatrix}
$$

</div>

---
layout: prism
heading: "Lab: 2-D convolution"
---

<PyRunner side>

```python
import numpy as np

def conv2d(x, k, pad=0, stride=1):
    """2-D convolution: input x (H x W), kernel k (K x K)."""
    x = np.pad(x, pad)                                   # zeros on all four sides
    K = k.shape[0]
    H_out = (x.shape[0] - K) // stride + 1
    W_out = (x.shape[1] - K) // stride + 1
    y = np.zeros((H_out, W_out))
    for i in range(H_out):
        for j in range(W_out):
            window = x[i*stride : i*stride+K, j*stride : j*stride+K]
            y[i, j] = np.sum(window * k)                 # multiply element-wise, add everything
    return y

x = np.array([[1, 2, 0, 1],
              [0, 1, 3, 1],
              [2, 1, 0, 0],
              [1, 0, 1, 2]], dtype=float)
k = np.array([[1, 0, -1],
              [1, 0, -1],
              [1, 0, -1]], dtype=float)

print("no padding (2 x 2):\n", conv2d(x, k))
print("P = 1 (4 x 4):\n", conv2d(x, k, pad=1))
print("P = 1, S = 2 (2 x 2):\n", conv2d(x, k, pad=1, stride=2))
```

</PyRunner>

---
layout: prism
heading: "Several channels, several kernels"
---

- **Several input channels**: the kernel has the same depth, $K\times K\times C_{\text{in}}$. One kernel still outputs a single matrix.
- **$F$ kernels**: $F$ output matrices, stacked into $C_{\text{out}}=F$ channels.

$$
\underbrace{H\times W\times C_{\text{in}}}_{\text{input}}\ \longrightarrow\ \underbrace{H_{\text{out}}\times W_{\text{out}}\times F}_{\text{output}},
\qquad
\text{parameters}=F\,(K\cdot K\cdot C_{\text{in}}+1)
$$

- The parameter count **does not depend on the image size $H$, $W$**.
  - $64$ kernels of $3\times3$ on a $224\times224\times3$ image: only $64\times(27+1)=1{,}792$.

---
layout: prism
heading: "Lab: a multi-channel convolution layer"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

def conv_layer(x, kernels, bias, pad=0, stride=1):
    """x: (H, W, C_in), kernels: (F, K, K, C_in), bias: (F,) -> (H_out, W_out, F)"""
    x = np.pad(x, ((pad, pad), (pad, pad), (0, 0)))      # pad height and width only
    F, K = kernels.shape[0], kernels.shape[1]
    H_out = (x.shape[0] - K) // stride + 1
    W_out = (x.shape[1] - K) // stride + 1
    y = np.zeros((H_out, W_out, F))
    for f in range(F):                                   # for each kernel
        for i in range(H_out):
            for j in range(W_out):
                window = x[i*stride : i*stride+K, j*stride : j*stride+K, :]
                y[i, j, f] = np.sum(window * kernels[f]) + bias[f]
    return y

x = rng.random((8, 8, 3))                # an 8 x 8 colour image
kernels = rng.standard_normal((4, 3, 3, 3))   # four 3 x 3 kernels of depth 3
bias = np.zeros(4)

y = conv_layer(x, kernels, bias, pad=1)
print("input      :", x.shape)
print("kernels    :", kernels.shape, "(F, K, K, C_in)")
print("output     :", y.shape)
print("parameters :", kernels.size + bias.size, "= 4 x (3*3*3 + 1)")
```

</PyRunner>

---
layout: prism
heading: "Pooling"
---

- [Pooling]{.hl} reduces height and width while keeping the number of channels.
  - [Max pooling]{.hl}: the largest value in the window; keeps only "was the pattern around here?".
  - [Average pooling]{.hl}: the mean of the window.
- The output size follows the same formula with $P=0$. The usual setting is a $2\times2$ window with stride $2$.
- Pooling has **no learnable parameters.** It discards information, so use it where appropriate.

---
layout: prism
heading: "Playground: pooling"
---

<Window2dPlay mode="pool" lang="en" />

---
layout: prism
heading: "Exercise 2-4 (3 min)"
---

<div class="ex">

Apply max pooling and average pooling with a $2\times2$ window and stride $2$ to this $4\times4$ input.

$$
\begin{bmatrix}1&3&2&4\\5&6&1&2\\7&8&3&0\\1&2&4&9\end{bmatrix}
$$

</div>

---
layout: prism
heading: "Exercise 2-4 · Solution"
---

<div class="ex sol">

Split the input into four $2\times2$ blocks.

$$
\left[\begin{array}{cc|cc}1&3&2&4\\5&6&1&2\\\hline 7&8&3&0\\1&2&4&9\end{array}\right]
$$

- Max pooling: the largest value of each block → $\begin{bmatrix}6&4\\8&9\end{bmatrix}$
- Average pooling: the mean of each block → $\begin{bmatrix}15/4&9/4\\18/4&16/4\end{bmatrix}=\begin{bmatrix}3.75&2.25\\4.5&4\end{bmatrix}$

</div>

---
layout: prism
heading: "Flattening and the whole pipeline"
---

- Repeating convolution and pooling shrinks height and width and increases the channels.
- At the end the tensor is unrolled — [flattening]{.hl} — and fed to a perceptron.
  - An $H\times W\times C$ tensor becomes a vector of length $H\cdot W\cdot C$.

$$
\text{image}\ \to\ [\text{convolution}\to\text{activation}\to\text{pooling}]\times\text{several}\ \to\ \text{flatten}\ \to\ \text{perceptron}\ \to\ \text{output}
$$

---
layout: prism
heading: "Exercise 2-5 (5 min)"
---

<div class="ex">

A $28\times28\times1$ greyscale image passes through the layers below in order. Find the **shape** after each layer and the **number of parameters** of each layer.

1. Convolution: $8$ kernels of size $3\times3$, $P=1$, $S=1$
2. Max pooling: $2\times2$, stride $2$
3. Convolution: $16$ kernels of size $3\times3$, $P=0$, $S=1$
4. Max pooling: $2\times2$, stride $2$
5. Flatten
6. Fully connected layer: $10$ outputs

</div>

---
layout: prism
heading: "Exercise 2-5 · Solution"
---

<div class="ex sol">

| Layer | Output shape | Computation | Parameters |
| --- | --- | --- | --- |
| Input | $28\times28\times1$ | | |
| Convolution 1 | $28\times28\times8$ | $\lfloor(28+2-3)/1\rfloor+1=28$ | $8\times(3\cdot3\cdot1+1)=80$ |
| Pooling 1 | $14\times14\times8$ | $\lfloor(28-2)/2\rfloor+1=14$ | $0$ |
| Convolution 2 | $12\times12\times16$ | $\lfloor(14-3)/1\rfloor+1=12$ | $16\times(3\cdot3\cdot8+1)=1{,}168$ |
| Pooling 2 | $6\times6\times16$ | $\lfloor(12-2)/2\rfloor+1=6$ | $0$ |
| Flatten | $576$ | $6\cdot6\cdot16$ | $0$ |
| Fully connected | $10$ | | $10\times(576+1)=5{,}770$ |

The total is $80+1{,}168+5{,}770=7{,}018$ parameters. Compare with the $109{,}386$ of the MLP in Exercise 1-3 for the same image.

</div>

---
layout: prism
heading: "Lab: forward pass of a small CNN"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

def conv_layer(x, kernels, bias, pad=0):
    x = np.pad(x, ((pad, pad), (pad, pad), (0, 0)))
    F, K = kernels.shape[0], kernels.shape[1]
    H_out, W_out = x.shape[0] - K + 1, x.shape[1] - K + 1
    y = np.zeros((H_out, W_out, F))
    for f in range(F):
        for i in range(H_out):
            for j in range(W_out):
                y[i, j, f] = np.sum(x[i:i+K, j:j+K, :] * kernels[f]) + bias[f]
    return y

def max_pool(x):                              # 2 x 2, stride 2, applied per channel
    H, W, C = x.shape
    return x.reshape(H // 2, 2, W // 2, 2, C).max(axis=(1, 3))

relu = lambda z: np.maximum(0.0, z)

# parameters (random initialisation)
k1, b1 = rng.standard_normal((8, 3, 3, 1)) * 0.1, np.zeros(8)
k2, b2 = rng.standard_normal((16, 3, 3, 8)) * 0.1, np.zeros(16)
W3, b3 = rng.standard_normal((10, 576)) * 0.1, np.zeros(10)

x = rng.random((28, 28, 1))                   # a fake greyscale image
print("input           :", x.shape)
x = relu(conv_layer(x, k1, b1, pad=1)); print("convolution 1   :", x.shape)
x = max_pool(x);                         print("pooling 1       :", x.shape)
x = relu(conv_layer(x, k2, b2));         print("convolution 2   :", x.shape)
x = max_pool(x);                         print("pooling 2       :", x.shape)
x = x.reshape(-1);                       print("flatten         :", x.shape)
x = W3 @ x + b3;                         print("fully connected :", x.shape)

n_params = sum(p.size for p in (k1, b1, k2, b2, W3, b3))
print("total parameters :", n_params)
```

</PyRunner>

---
layout: prism
heading: "Summary: CNN"
---

- Convolution repeats **the dot product of a kernel with a window** at every position.
- The output size is $\lfloor (N+2P-K)/S\rfloor+1$.
- A convolution layer has $F(K\cdot K\cdot C_{\text{in}}+1)$ parameters, independent of the image size.
- Pooling reduces height and width with no parameters.
- At the end the tensor is flattened and handed to a perceptron.

---
layout: prism
heading: "Outline"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">1. Data flow in a perceptron</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">2. Data flow in a CNN</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">3. Backpropagation</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">4. Gradient descent and training</span></p>
  </div>

</div>

---
layout: prism
heading: "Training is an optimisation problem"
---

- Training means **adjusting the parameters** so that the right output comes out.
- The [loss function]{.hl} expresses "how wrong are we?" as one number.

$$
L=\frac{1}{2}(y-\hat{y})^2 \qquad\qquad L = L(\boldsymbol{\theta};\mathbf{x},y)
$$

- Training finds the $\boldsymbol{\theta}$ that minimises $L$; for that we need the gradient $\nabla L(\boldsymbol{\theta})$.
  - If $\partial L/\partial w>0$, decreasing $w$ lowers the loss; if $<0$, increasing it does.
- [Backpropagation]{.hl} is the algorithm that computes all partial derivatives efficiently.

---
layout: prism
heading: "The chain rule and computation graphs"
---

- The chain rule: multiply the derivatives along the path.

$$
\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{\mathrm{d}y}{\mathrm{d}u}\cdot\frac{\mathrm{d}u}{\mathrm{d}x}
\qquad\qquad
\underbrace{\frac{\partial f}{\partial(\text{input})}}_{\text{pass on}}=\underbrace{\frac{\partial f}{\partial(\text{output})}}_{\text{received}}\times\underbrace{\frac{\partial(\text{output})}{\partial(\text{input})}}_{\text{local derivative}}
$$

- A [computation graph]{.hl} draws an expression as a graph of elementary operations.
  - **Add node**: the local derivative is $1$, so the gradient is copied to both inputs.
  - **Multiply node**: multiplies by the **other input**.

---
layout: prism
heading: "Playground: computation graph"
---

<CompGraphPlay lang="en" />

---
layout: prism
heading: "Exercise 3-1 (3 min)"
---

<div class="ex">

For $f=(x+y)\cdot z$ with $x=2,\ y=3,\ z=-4$, find the value of $f$ and $\dfrac{\partial f}{\partial x},\ \dfrac{\partial f}{\partial y},\ \dfrac{\partial f}{\partial z}$. (These are the playground defaults: solve by hand first, then check.)

</div>

---
layout: prism
heading: "Exercise 3-1 · Solution"
---

<div class="ex sol">

Forward: $q=2+3=5$, $f=5\cdot(-4)=-20$.

Backward:

- $\dfrac{\partial f}{\partial q}=z=-4$, $\quad\dfrac{\partial f}{\partial z}=q=5$
- $\dfrac{\partial f}{\partial x}=\dfrac{\partial f}{\partial q}\cdot\dfrac{\partial q}{\partial x}=-4\cdot1=-4$, $\quad\dfrac{\partial f}{\partial y}=-4\cdot1=-4$

Check: expanding $f=xz+yz$ gives $\partial f/\partial x=z=-4$ and $\partial f/\partial z=x+y=5$, in agreement.

</div>

---
layout: prism
heading: "Exercise 3-2 (4 min)"
---

<div class="ex">

For $\sigma(x)=\dfrac{1}{1+e^{-x}}$, show that $\dfrac{\mathrm{d}}{\mathrm{d}x}\sigma(x)=\sigma(x)\bigl(1-\sigma(x)\bigr)$.

</div>

---
layout: prism
heading: "Exercise 3-2 · Solution"
---

<div class="ex sol">

Write $\sigma(x)=(1+e^{-x})^{-1}$ and apply the chain rule.

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}x}=-(1+e^{-x})^{-2}\cdot(-e^{-x})=\frac{e^{-x}}{(1+e^{-x})^{2}}
=\frac{1}{1+e^{-x}}\cdot\frac{e^{-x}}{1+e^{-x}}
$$

Since $\dfrac{e^{-x}}{1+e^{-x}}=\dfrac{(1+e^{-x})-1}{1+e^{-x}}=1-\sigma(x)$,

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}x}=\sigma(x)\bigl(1-\sigma(x)\bigr)
$$

In practice this matters because the value $a=\sigma(z)$ already computed in the forward pass can be reused as $a(1-a)$. It peaks at $0.25$ when $a=0.5$ and approaches $0$ as $a$ approaches $0$ or $1$.

</div>

---
layout: prism
heading: "Lab: the derivative of the sigmoid"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(x):  return 1.0 / (1.0 + np.exp(-x))
def dsigmoid(x): return sigmoid(x) * (1.0 - sigmoid(x))

xs = np.array([-4.0, -2.0, -0.5, 0.0, 0.5, 2.0, 4.0])
h = 1e-6
numeric = (sigmoid(xs + h) - sigmoid(xs - h)) / (2 * h)   # approximate from the definition

print("x               :", xs)
print("sigmoid(x)      :", np.round(sigmoid(xs), 4))
print("formula a(1-a)  :", np.round(dsigmoid(xs), 6))
print("numerical deriv :", np.round(numeric, 6))
print("they agree      :", bool(np.allclose(dsigmoid(xs), numeric)))
```

</PyRunner>

---
layout: prism
heading: "Backpropagation through one neuron"
---

$$
x\ \xrightarrow{\ \times w,\ +b\ }\ z\ \xrightarrow{\ \sigma\ }\ a\ \xrightarrow{\ \frac12(y-a)^2\ }\ L
$$

- Multiply the derivatives along the path from the loss to $w$.

$$
\frac{\partial L}{\partial w}=\frac{\partial L}{\partial a}\cdot\frac{\partial a}{\partial z}\cdot\frac{\partial z}{\partial w}
=(a-y)\cdot a(1-a)\cdot x,
\qquad
\frac{\partial L}{\partial b}=(a-y)\cdot a(1-a)\cdot 1
$$

---
layout: prism
heading: "Exercise 3-3 (5 min)"
---

<div class="ex">

Let $x=2,\ w=0.5,\ b=-1,\ y=1$ with $a=\sigma(wx+b)$ and $L=\frac12(y-a)^2$.

1. Find $z,\ a,\ L$ by the forward pass.
2. Find $\dfrac{\partial L}{\partial w}$ and $\dfrac{\partial L}{\partial b}$ by the backward pass.
3. From the signs of the gradients, should $w$ and $b$ be increased or decreased to lower the loss?

</div>

---
layout: prism
heading: "Exercise 3-3 · Solution"
---

<div class="ex sol">

1. $z=0.5\cdot2-1=0$, $\ a=\sigma(0)=0.5$, $\ L=\frac12(1-0.5)^2=0.125$
2. Take the derivatives along the path one at a time.
   - $\dfrac{\partial L}{\partial a}=a-y=-0.5$
   - $\dfrac{\partial a}{\partial z}=a(1-a)=0.25$
   - $\dfrac{\partial z}{\partial w}=x=2$, $\ \dfrac{\partial z}{\partial b}=1$

   Hence $\dfrac{\partial L}{\partial w}=(-0.5)(0.25)(2)=-0.25$ and $\dfrac{\partial L}{\partial b}=(-0.5)(0.25)(1)=-0.125$.
3. Both gradients are **negative**, so **increasing** $w$ and $b$ lowers the loss. This matches the intuition: the output $a=0.5$ is below the target $y=1$, so $z$ must grow.

</div>

---
layout: prism
heading: "The 2-2-1 network: forward pass"
---

- 2 inputs, 2 hidden nodes (sigmoid), 1 output node (no activation), squared-error loss.
- **Nine** parameters: the weights $w_0,\dots,w_5$ and the biases $b_0,b_1,b_2$.

$$
\begin{aligned}
z_0 &= w_0 x_0 + w_2 x_1 + b_0, & a_0 &= \sigma(z_0)\\
z_1 &= w_1 x_0 + w_3 x_1 + b_1, & a_1 &= \sigma(z_1)\\
a_2 &= w_4 a_0 + w_5 a_1 + b_2, & L &= \tfrac{1}{2}(y - a_2)^2
\end{aligned}
$$

---
layout: prism
heading: "The 2-2-1 network: backward pass"
---

<div class="ex">

① Output: $\dfrac{\partial L}{\partial a_2}=a_2-y$
&emsp;&emsp;② Output layer: $\dfrac{\partial L}{\partial w_4}=\dfrac{\partial L}{\partial a_2}\,a_0,\quad
\dfrac{\partial L}{\partial w_5}=\dfrac{\partial L}{\partial a_2}\,a_1,\quad
\dfrac{\partial L}{\partial b_2}=\dfrac{\partial L}{\partial a_2}$

③ Pass to the hidden nodes: $\dfrac{\partial L}{\partial z_0}=\dfrac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0),\qquad
\dfrac{\partial L}{\partial z_1}=\dfrac{\partial L}{\partial a_2}\,w_5\,a_1(1-a_1)$

④ Hidden layer:

$$
\begin{aligned}
\frac{\partial L}{\partial w_0}&=\frac{\partial L}{\partial z_0}\,x_0, &
\frac{\partial L}{\partial w_2}&=\frac{\partial L}{\partial z_0}\,x_1, &
\frac{\partial L}{\partial b_0}&=\frac{\partial L}{\partial z_0}\\
\frac{\partial L}{\partial w_1}&=\frac{\partial L}{\partial z_1}\,x_0, &
\frac{\partial L}{\partial w_3}&=\frac{\partial L}{\partial z_1}\,x_1, &
\frac{\partial L}{\partial b_1}&=\frac{\partial L}{\partial z_1}
\end{aligned}
$$

**Pattern**: gradient of a weight = (gradient arriving at the node it points to) × (value that travelled along it)

</div>

---
layout: prism
heading: "Playground: forward, backward, update"
---

<BackpropPlay lang="en" />

---
layout: prism
heading: "Exercise 3-4 (5 min)"
---

<div class="ex">

In the network above let $x_0=1,\ x_1=2,\ y=1$, and suppose the forward pass gave $a_0=a_1=0.690$ and $a_2=0.809$. The weights are $w_4=0.5$ and $w_5=0.6$. Find the following to three decimal places.

1. $\dfrac{\partial L}{\partial a_2}$ 2. $\dfrac{\partial L}{\partial w_4}$ 3. $\dfrac{\partial L}{\partial z_0}$ 4. $\dfrac{\partial L}{\partial w_2}$

</div>

---
layout: prism
heading: "Exercise 3-4 · Solution"
---

<div class="ex sol">

1. $\dfrac{\partial L}{\partial a_2}=a_2-y=0.809-1=-0.191$
2. $\dfrac{\partial L}{\partial w_4}=\dfrac{\partial L}{\partial a_2}\,a_0=(-0.191)(0.690)\approx-0.132$
3. $\dfrac{\partial L}{\partial z_0}=\dfrac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0)=(-0.191)(0.5)(0.690)(0.310)\approx-0.020$
4. $\dfrac{\partial L}{\partial w_2}=\dfrac{\partial L}{\partial z_0}\,x_1=(-0.020)(2)\approx-0.041$

(Item 4 multiplies the unrounded value $-0.02043$ by $2$.) The playground's default setting is exactly this problem, so you can compare with each stage.

</div>

---
layout: prism
heading: "Lab: backpropagation vs numerical derivative"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(x): return 1.0 / (1.0 + np.exp(-x))

x0, x1, y = 1.0, 2.0, 1.0

def forward(theta):
    """theta = [w0..w5, b0, b1, b2] -> intermediate values and the loss"""
    w, b = theta[:6], theta[6:]
    a0 = sigmoid(w[0]*x0 + w[2]*x1 + b[0])
    a1 = sigmoid(w[1]*x0 + w[3]*x1 + b[1])
    a2 = w[4]*a0 + w[5]*a1 + b[2]
    L = 0.5 * (y - a2)**2
    return a0, a1, a2, L

def backward(theta):
    """backpropagation: gradients of all nine parameters"""
    w = theta[:6]
    a0, a1, a2, _ = forward(theta)
    d2  = a2 - y                       # (1) dL/da2
    dz0 = d2 * w[4] * a0 * (1 - a0)    # (3) dL/dz0
    dz1 = d2 * w[5] * a1 * (1 - a1)    #     dL/dz1
    return np.array([dz0*x0, dz1*x0, dz0*x1, dz1*x1,   # w0, w1, w2, w3
                     d2*a0, d2*a1,                     # w4, w5
                     dz0, dz1, d2])                    # b0, b1, b2

theta = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.1, -0.2, 0.05])
a0, a1, a2, L = forward(theta)
print(f"forward: a0={a0:.4f}, a1={a1:.4f}, a2={a2:.4f}, L={L:.6f}\n")

analytic = backward(theta)
h = 1e-6
numeric = np.array([(forward(theta + h*e)[3] - forward(theta - h*e)[3]) / (2*h) for e in np.eye(9)])

names = ["w0", "w1", "w2", "w3", "w4", "w5", "b0", "b1", "b2"]
print("param   backprop     numerical")
for n, g1, g2 in zip(names, analytic, numeric):
    print(f"  {n}   {g1: .6f}   {g2: .6f}")
print("\nlargest difference:", np.max(np.abs(analytic - numeric)))
```

</PyRunner>

---
layout: prism
heading: "Why backwards?"
---

- Numerical differentiation needs two forward passes per parameter: $2P$ passes for $P$ parameters.
  - Even the small MLP of Exercise 1-3 would need about $220{,}000$.
- Backpropagation gets every gradient with **one forward pass + one backward pass**.
- The secret is **reuse of computation**.
  - $\partial L/\partial a_2$ is computed once and used in all nine gradients.
  - Starting from the output is what lets earlier results be reused later.
- In matrix form every layer looks the same: $\ \dfrac{\partial L}{\partial \mathbf{W}_i}=\boldsymbol{\delta}_i\,\mathbf{a}_{i-1}^\top,\quad \boldsymbol{\delta}_{i-1}=\bigl(\mathbf{W}_i^\top\boldsymbol{\delta}_i\bigr)\odot\sigma'(\mathbf{z}_{i-1})$

---
layout: prism
heading: "Outline"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">1. Data flow in a perceptron</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">2. Data flow in a CNN</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">3. Backpropagation</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">4. Gradient descent and training</span></p>
  </div>

</div>

---
layout: prism
heading: "Gradient descent"
---

- The gradient $\nabla L$ points where the function **increases fastest**. Take a small step the **opposite way**.

$$
\mathbf{W}\leftarrow\mathbf{W}-\eta\,\frac{\partial L}{\partial\mathbf{W}},\qquad
\mathbf{b}\leftarrow\mathbf{b}-\eta\,\frac{\partial L}{\partial\mathbf{b}}
$$

- $\eta$ is the [learning rate]{.hl}: how far to move in one step.
  - Walking down a foggy mountain by the slope under your feet: the gradient says "which way is downhill", the learning rate is the "stride".
- One round of training = **forward → backward → update**

---
layout: prism
heading: "Playground: gradient descent and the learning rate"
---

<GdPlay lang="en" />

---
layout: prism
heading: "Exercise 4-1 (4 min)"
---

<div class="ex">

Apply gradient descent to $f(w)=w^2$ starting from $w_0=4$.

1. For $\eta=0.25$, find $w_1,\ w_2,\ w_3$.
2. For $\eta=1$, find $w_1,\ w_2$.
3. For $\eta=1.5$, find $w_1,\ w_2$.
4. For which range of $\eta$ does gradient descent converge on this function?

</div>

---
layout: prism
heading: "Exercise 4-1 · Solution"
---

<div class="ex sol">

Since $f'(w)=2w$, the update is $w_{t+1}=w_t-\eta\cdot2w_t=(1-2\eta)\,w_t$: a **geometric sequence** with ratio $(1-2\eta)$.

1. $\eta=0.25$: ratio $0.5$ → $w_1=2,\ w_2=1,\ w_3=0.5$. Converges to the minimum $0$.
2. $\eta=1$: ratio $-1$ → $w_1=-4,\ w_2=4$. It **oscillates** between the two sides and never gets closer.
3. $\eta=1.5$: ratio $-2$ → $w_1=-8,\ w_2=16$. It moves further away each time: it **diverges**.
4. A geometric sequence converges to $0$ when $|1-2\eta|<1$, that is, $0<\eta<1$.

A large learning rate diverges because each step **jumps so far across the valley** that it lands higher than where it started.

</div>

---
layout: prism
heading: "Lab: training the 2-2-1 network"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(x): return 1.0 / (1.0 + np.exp(-x))

x0, x1, y = 1.0, 2.0, 1.0

def loss_and_grad(theta):
    w = theta[:6]; b = theta[6:]
    # forward pass
    a0 = sigmoid(w[0]*x0 + w[2]*x1 + b[0])
    a1 = sigmoid(w[1]*x0 + w[3]*x1 + b[1])
    a2 = w[4]*a0 + w[5]*a1 + b[2]
    L = 0.5 * (y - a2)**2
    # backward pass
    d2  = a2 - y
    dz0 = d2 * w[4] * a0 * (1 - a0)
    dz1 = d2 * w[5] * a1 * (1 - a1)
    g = np.array([dz0*x0, dz1*x0, dz0*x1, dz1*x1, d2*a0, d2*a1, dz0, dz1, d2])
    return L, g

theta0 = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.1, -0.2, 0.05])

# (1) six updates with learning rate 0.5
theta = theta0.copy()
for step in range(6):
    L, g = loss_and_grad(theta)
    print(f"loss after {step} updates = {L:.6f}")
    theta = theta - 0.5 * g                    # update: move against the gradient

# (2) effect of the learning rate (loss after 20 updates)
print()
for eta in [0.01, 0.5, 3.0]:
    theta = theta0.copy()
    for _ in range(20):
        L, g = loss_and_grad(theta)
        theta = theta - eta * g
    print(f"eta = {eta:>4} : loss after 20 updates = {loss_and_grad(theta)[0]:.6f}")
```

</PyRunner>

---
layout: prism
heading: "Classification: softmax and cross-entropy"
---

- For classification use one output node per class and turn the values ([logits]{.hl}) into **probabilities** with [softmax]{.hl}.

$$
p_k=\frac{e^{z_k}}{\sum_{j=1}^{K}e^{z_j}}\qquad\qquad L=-\ln p_c\quad(c\text{ is the correct class})
$$

- $p_k>0$ and $\sum_k p_k=1$. The largest logit takes most of the probability.
- [Cross-entropy]{.hl}: $L=0$ when $p_c=1$, $L\to\infty$ as $p_c\to0$. Being **confidently wrong** is punished heavily.
- The gradient with respect to the logits is **(predicted probability) − (target)**: $\ \dfrac{\partial L}{\partial z_k}=p_k-y_k$

---
layout: prism
heading: "Playground: softmax and cross-entropy"
---

<SoftmaxPlay lang="en" />

---
layout: prism
heading: "Exercise 4-2 (4 min)"
---

<div class="ex">

The logits are $\mathbf{z}=[2,\ 1,\ 0]$ and the correct class is $0$. Use $e^2\approx7.389$, $e\approx2.718$ and $\ln 0.665\approx-0.408$.

1. Find the softmax probabilities $\mathbf{p}$.
2. Find the cross-entropy loss $L$.
3. Find the gradient $\partial L/\partial\mathbf{z}$ and explain in which direction each logit should move.

</div>

---
layout: prism
heading: "Exercise 4-2 · Solution"
---

<div class="ex sol">

1. $\sum_j e^{z_j}=7.389+2.718+1=11.107$, so

   $$
   \mathbf{p}=\left[\frac{7.389}{11.107},\ \frac{2.718}{11.107},\ \frac{1}{11.107}\right]\approx[0.665,\ 0.245,\ 0.090]
   $$

2. $L=-\ln p_0=-\ln0.665\approx0.408$
3. With $\mathbf{y}=[1,0,0]$, $\dfrac{\partial L}{\partial\mathbf{z}}=\mathbf{p}-\mathbf{y}\approx[-0.335,\ 0.245,\ 0.090]$.

   Gradient descent moves against the gradient, so the logit of the correct class $z_0$ **increases** and the others, $z_1$ and $z_2$, **decrease**. Note also that the gradient components sum to $0$.

The playground defaults are this problem.

</div>

---
layout: prism
heading: "Lab: softmax and cross-entropy"
---

<PyRunner side>

```python
import numpy as np

def softmax(z):
    e = np.exp(z - np.max(z))          # subtract the max to avoid overflow (same result)
    return e / e.sum()

def cross_entropy(z, c):
    return -np.log(softmax(z)[c])

z = np.array([2.0, 1.0, 0.0])
c = 0                                  # correct class
p = softmax(z)
y = np.eye(3)[c]                       # one-hot vector [1, 0, 0]

print("probabilities p :", np.round(p, 4), " sum =", round(float(p.sum()), 4))
print("loss L          :", round(float(cross_entropy(z, c)), 4))
print("gradient p - y  :", np.round(p - y, 4))

# check by numerical differentiation
h = 1e-6
numeric = np.array([(cross_entropy(z + h*e, c) - cross_entropy(z - h*e, c)) / (2*h) for e in np.eye(3)])
print("numerical       :", np.round(numeric, 4))
```

</PyRunner>

---
layout: prism
heading: "Mini-batch stochastic gradient descent"
---

- With $N$ data points the total loss and gradient are **averages**: $\ \nabla L=\dfrac{1}{N}\sum_{n=1}^{N}\nabla L_n$

| Method | Data per update | Character |
| --- | --- | --- |
| Batch gradient descent | all $N$ | exact gradient, expensive updates |
| Stochastic gradient descent (SGD) | $1$ | cheap updates, very noisy gradient |
| **Mini-batch SGD** | $B$ (typically $16$–$256$) | a compromise; the most widely used |

- A mini-batch's average gradient is an **estimate** of the full one (a sample mean for a population mean).
- One pass through the data is an [epoch]{.hl}: $\lceil N/B\rceil$ updates per epoch.

---
layout: prism
heading: "Exercise 4-3 (3 min)"
---

<div class="ex">

There are $N=1{,}000$ training examples and the mini-batch size is $B=50$.

1. How many times are the parameters updated in one epoch?
2. How many updates are made in $10$ epochs?
3. In some mini-batch of $4$ examples the values of $\partial L_n/\partial w$ are $0.2,\ -0.6,\ 0.1,\ -0.5$. With $\eta=0.5$ and current $w=1$, find $w$ after the update.

</div>

---
layout: prism
heading: "Exercise 4-3 · Solution"
---

<div class="ex sol">

1. $1000/50=20$ updates
2. $20\times10=200$ updates
3. The average gradient is $\dfrac{0.2-0.6+0.1-0.5}{4}=-0.2$, so $w\leftarrow1-0.5\times(-0.2)=1.1$

</div>

---
layout: prism
heading: "Capstone lab: code and formulas"
---

<div class="ex">

Classify whether a point in the plane lies **inside or outside a circle**. Architecture: 2 inputs → 8 hidden (ReLU) → 2 outputs (softmax); cross-entropy loss; mini-batch SGD ($B=20$, $\eta=0.5$).

| Code | Formula |
| --- | --- |
| `Z1 = X @ W1.T + b1` | $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$ |
| `P = E / E.sum(...)` | $p_k=e^{z_k}/\sum_j e^{z_j}$ |
| `dZ2 = (P - yb) / len(idx)` | $\partial L/\partial z_k=p_k-y_k$, batch average |
| `dW2 = dZ2.T @ A1` | arriving gradient × incoming value |
| `dZ1 = (dZ2 @ W2) * (Z1 > 0)` | back through $\mathbf{W}^\top$, times ReLU's local derivative |
| `W2 -= eta * dW2` | $\mathbf{W}\leftarrow\mathbf{W}-\eta\,\partial L/\partial\mathbf{W}$ |

</div>

---
layout: prism
heading: "Capstone lab: training a network with numpy alone"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

# ---- 1) data: inside the circle (class 0) / outside (class 1) ----
N = 200
X = rng.uniform(-1, 1, size=(N, 2))                 # N x 2
labels = (np.sum(X**2, axis=1) > 0.5).astype(int)   # index of the correct class
Y = np.eye(2)[labels]                               # one-hot, N x 2

# ---- 2) parameters: 2 -> 8 -> 2 ----
W1 = rng.standard_normal((8, 2)) * 0.5; b1 = np.zeros(8)
W2 = rng.standard_normal((2, 8)) * 0.5; b2 = np.zeros(2)
print("number of parameters:", W1.size + b1.size + W2.size + b2.size)

# ---- 3) forward pass ----
def forward(X):
    Z1 = X @ W1.T + b1                              # B x 8
    A1 = np.maximum(0.0, Z1)                        # ReLU
    Z2 = A1 @ W2.T + b2                             # B x 2 (logits)
    E = np.exp(Z2 - Z2.max(axis=1, keepdims=True))
    P = E / E.sum(axis=1, keepdims=True)            # softmax (row by row)
    return Z1, A1, P

def evaluate():
    P = forward(X)[2]
    loss = -np.mean(np.log(P[np.arange(N), labels]))    # mean cross-entropy
    acc = np.mean(P.argmax(axis=1) == labels)           # accuracy
    return loss, acc

loss, acc = evaluate()
print(f"before training : loss {loss:.4f}, accuracy {acc:.1%}")

# ---- 4) mini-batch SGD ----
eta, B = 0.5, 20
for epoch in range(1, 201):
    order = rng.permutation(N)                      # shuffle the data
    for s in range(0, N, B):
        idx = order[s:s+B]
        xb, yb = X[idx], Y[idx]

        Z1, A1, P = forward(xb)                     # forward

        dZ2 = (P - yb) / len(idx)                   # backward: output layer
        dW2 = dZ2.T @ A1
        db2 = dZ2.sum(axis=0)
        dZ1 = (dZ2 @ W2) * (Z1 > 0)                 # backward: hidden layer
        dW1 = dZ1.T @ xb
        db1 = dZ1.sum(axis=0)

        W2 -= eta * dW2; b2 -= eta * db2            # update
        W1 -= eta * dW1; b1 -= eta * db1

    if epoch in (1, 5, 20, 50, 100, 200):
        loss, acc = evaluate()
        print(f"epoch {epoch:>3}       : loss {loss:.4f}, accuracy {acc:.1%}")
```

</PyRunner>

---
layout: prism
heading: "Today in six lines"
---

<div class="ex">

1. **Forward pass**: one layer is $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$. A convolution layer repeats the dot product of a kernel with a window.
2. **Shapes**: a fully connected layer has $n(m+1)$ parameters, a convolution layer $F(K\cdot K\cdot C_{\text{in}}+1)$; a convolution's output size is $\lfloor(N+2P-K)/S\rfloor+1$.
3. **Backpropagation**: multiply the received gradient by the local derivative, from the output towards the input.
4. **Gradient descent**: $\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\eta\nabla L$. Too small a learning rate is slow; too large diverges.
5. **Classification**: softmax makes probabilities, cross-entropy measures the loss. The logit gradient is $\mathbf{p}-\mathbf{y}$.
6. **Mini-batch SGD**: split the data into small groups and update with each group's average gradient.

Review problems and fuller explanations are in the [interactive notes](https://sswu-prism-lab.github.io/slides/notes/mathematics-for-artificial-intelligence-2027/lecture-13-interactive-en/).

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
