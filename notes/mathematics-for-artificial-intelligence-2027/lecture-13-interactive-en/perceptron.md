# 1. Data Flow in a Perceptron

> 🌐 [한국어판](../lecture-13-interactive/perceptron) · about 30 minutes

> Starting from a single neuron, the basic unit of a neural network, we see that one layer is **one matrix multiplication**, and then send many inputs through at once as a **batch**.

## 1.1 A neural network is a function

- A neural network is a **function** from inputs to outputs. Once the input $\mathbf{x}$ and the parameters $\boldsymbol{\theta}$ are fixed, the output $\hat{\mathbf{y}}=f(\mathbf{x};\boldsymbol{\theta})$ is determined.
- That function is a **composition** of simple functions (layers), exactly the composite functions of week 3.

$$
f = f_L \circ f_{L-1} \circ \cdots \circ f_1
$$

- In a classical network the input is a vector of numbers, a **feature vector**. Training uses a dataset in which every feature vector carries a label.
- Computing values from the input towards the output is called **forward propagation**.

## 1.2 One neuron: weighted sum and activation

A single neuron performs two steps.

1. **Weighted sum**: multiply the inputs $x_1,\dots,x_m$ by the weights $w_1,\dots,w_m$, add them up and add a bias $b$. This is the **dot product** of week 9.
2. **Activation**: apply a nonlinear function $\sigma$ to the result.

$$
z = \sum_{i=1}^{m} w_i x_i + b = \mathbf{w}^\top \mathbf{x} + b, \qquad a = \sigma(z)
$$

::: tip Intuition
A weight says "how much does this input matter"; the bias says "how easily does the neuron switch on". The dot product $\mathbf{w}^\top\mathbf{x}$ grows as $\mathbf{x}$ points in the same direction as $\mathbf{w}$, so one neuron can be read as a device that measures "how closely does the input resemble the pattern I am looking for".
:::

<PyRunner>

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

## 1.3 One layer: one matrix multiplication

If $n$ neurons receive the same $m$ inputs, we can **stack their weight vectors as rows** of an $n\times m$ matrix $\mathbf{W}$. The $n$ dot products then become a single matrix product.

::: info Forward pass of a layer
With $m$ outputs from layer $i-1$ and $n$ nodes in layer $i$,

$$
\mathbf{a}_i = \sigma(\mathbf{W}_i \mathbf{a}_{i-1} + \mathbf{b}_i),
\qquad \mathbf{W}_i \in \mathbb{R}^{n\times m},\ \ \mathbf{a}_{i-1}\in\mathbb{R}^{m},\ \ \mathbf{b}_i,\mathbf{a}_i\in\mathbb{R}^{n}
$$

$\sigma$ is applied to each component separately.
:::

Make a habit of checking shapes. An $(n\times m)$ matrix times an $(m\times 1)$ vector gives $(n\times 1)$. The **inner numbers $m$ must agree**, and the result takes the outer number $n$.

::: info ✏️ Exercise 1-1 (3 min)
Compute the layer output $\mathbf{a}=\mathrm{ReLU}(\mathbf{W}\mathbf{x}+\mathbf{b})$, where $\mathrm{ReLU}(z)=\max(0,z)$.

$$
\mathbf{W}=\begin{bmatrix}1&-2\\0&3\\2&1\end{bmatrix},\quad
\mathbf{b}=\begin{bmatrix}-1\\-1\\0\end{bmatrix},\quad
\mathbf{x}=\begin{bmatrix}2\\1\end{bmatrix}
$$
:::

::: details Solution
$\mathbf{W}$ is $3\times 2$ and $\mathbf{x}$ is $2\times 1$, so the result is $3\times 1$.

$$
\mathbf{W}\mathbf{x}=\begin{bmatrix}1\cdot 2+(-2)\cdot 1\\0\cdot 2+3\cdot 1\\2\cdot 2+1\cdot 1\end{bmatrix}=\begin{bmatrix}0\\3\\5\end{bmatrix},
\qquad
\mathbf{z}=\mathbf{W}\mathbf{x}+\mathbf{b}=\begin{bmatrix}-1\\2\\5\end{bmatrix}
$$

ReLU replaces negatives by $0$, so $\mathbf{a}=\begin{bmatrix}0&2&5\end{bmatrix}^\top$.
:::

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)

# layer i has n = 3 nodes; layer i-1 produces m = 4 outputs
n, m = 3, 4
W = rng.standard_normal((n, m))       # weight matrix: n x m
b = rng.standard_normal((n, 1))       # bias: n x 1
a_prev = rng.standard_normal((m, 1))  # previous layer output: m x 1

z = W @ a_prev + b                    # n x 1
a = np.maximum(0.0, z)                # ReLU

print("W      :", W.shape)
print("a_prev :", a_prev.shape)
print("z      :", z.shape, "->", z.ravel().round(3))
print("a      :", a.shape, "->", a.ravel().round(3))
```

</PyRunner>

## 1.4 Activation functions: why nonlinear?

| Name | Formula | Output range | Typical use |
| --- | --- | --- | --- |
| ReLU | $\max(0, z)$ | $[0,\infty)$ | between layers (hidden layers) |
| sigmoid | $\dfrac{1}{1+e^{-z}}$ | $(0,1)$ | output layer of binary classification |
| tanh | $\dfrac{e^{z}-e^{-z}}{e^{z}+e^{-z}}$ | $(-1,1)$ | hidden layers |

Without activation functions, stacking layers achieves nothing. The next exercise shows why.

::: info ✏️ Exercise 1-2 (4 min)
Consider two layers with no activation function: $\mathbf{a}_1=\mathbf{W}_1\mathbf{x}+\mathbf{b}_1$ and $\mathbf{a}_2=\mathbf{W}_2\mathbf{a}_1+\mathbf{b}_2$.

$$
\mathbf{W}_1=\begin{bmatrix}1&2\\0&1\end{bmatrix},\ \mathbf{b}_1=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\mathbf{W}_2=\begin{bmatrix}1&-1\end{bmatrix},\ \mathbf{b}_2=\begin{bmatrix}2\end{bmatrix}
$$

Merge them into a **single layer** $\mathbf{a}_2=\mathbf{W}\mathbf{x}+\mathbf{b}$ and find $\mathbf{W}$ and $\mathbf{b}$.
:::

::: details Solution
Substituting and expanding,

$$
\mathbf{a}_2=\mathbf{W}_2(\mathbf{W}_1\mathbf{x}+\mathbf{b}_1)+\mathbf{b}_2=(\mathbf{W}_2\mathbf{W}_1)\mathbf{x}+(\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2)
$$

$$
\mathbf{W}=\mathbf{W}_2\mathbf{W}_1=\begin{bmatrix}1\cdot1+(-1)\cdot0 & 1\cdot2+(-1)\cdot1\end{bmatrix}=\begin{bmatrix}1&1\end{bmatrix},\qquad
\mathbf{b}=\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2=1+2=3
$$

So **any stack of linear layers equals one linear layer.** Only by inserting a nonlinear function between layers does depth start to matter.
:::

## 1.5 Playground: follow the forward pass

A small **multilayer perceptron (MLP)** with 2 inputs, 3 hidden nodes and 2 output nodes. Step through it to see how the values change from layer to layer.

<MlpFlow lang="en" />

::: tip Try it
1. Stop at stage 1, compute $z_1[0]$ by hand and compare with the screen.
2. Keep the hidden activation at **ReLU** and move $x_0$. Is there a moment when some hidden node is "switched off" to $0$?
3. Switch the activation to **none (identity)**. How does the output now depend on the input? Connect this with the conclusion of Exercise 1-2.
:::

## 1.6 Batches: many inputs at once

In practice inputs are not fed one at a time but in groups, called **batches**.

- One input is one vector, so $B$ inputs are naturally a **matrix**. By convention **each row is one input**.

$$
\mathbf{X}=\begin{bmatrix}\text{— }\mathbf{x}^{(1)\top}\text{ —}\\ \vdots\\ \text{— }\mathbf{x}^{(B)\top}\text{ —}\end{bmatrix}\in\mathbb{R}^{B\times m}
$$

- Because the inputs now lie down as row vectors, we transpose the weight matrix and multiply on the **right**.

$$
\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top\in\mathbb{R}^{B\times n},\qquad \mathbf{A}=\sigma(\mathbf{Z})
$$

The shapes are $(B\times m)(m\times n)=(B\times n)$. Row $k$ of the result is exactly what you would get by feeding input $k$ on its own. The bias is added to every row (numpy broadcasting).

<PyRunner>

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

## 1.7 Counting shapes and parameters

A layer with $m$ inputs and $n$ outputs has

$$
\underbrace{n\times m}_{\text{weights}}+\underbrace{n}_{\text{biases}}=n(m+1)
$$

parameters. Note that the batch size $B$ changes only the **shape of the data**; it has nothing to do with the number of parameters.

::: info ✏️ Exercise 1-3 (4 min)
An MLP takes $28\times28$ handwritten-digit images flattened into vectors of length $784$. The layer sizes are $784\to128\to64\to10$.

1. Give the shapes of the weight matrices $\mathbf{W}_1,\mathbf{W}_2,\mathbf{W}_3$.
2. Find the total number of parameters.
3. If $32$ images are fed as a batch, what are the shapes of the input matrix and of the final output matrix?
:::

::: details Solution
1. $\mathbf{W}_1\in\mathbb{R}^{128\times784}$, $\mathbf{W}_2\in\mathbb{R}^{64\times128}$, $\mathbf{W}_3\in\mathbb{R}^{10\times64}$
2. Apply $n(m+1)$ layer by layer.
   - Layer 1: $128\times(784+1)=100{,}480$
   - Layer 2: $64\times(128+1)=8{,}256$
   - Layer 3: $10\times(64+1)=650$
   - Total: $100{,}480+8{,}256+650=109{,}386$
3. Input $\mathbf{X}\in\mathbb{R}^{32\times784}$, output $\in\mathbb{R}^{32\times10}$. In between the shape flows $32\times128\to32\times64$.
:::

<PyRunner>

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

## Summary

- One neuron is a **dot product + bias + nonlinear function**.
- One layer is $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$: one matrix product and an element-wise function.
- Without nonlinear activations, several layers collapse into one.
- A batch is a matrix with one input per row, processed at once by $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$.
- A layer has $n(m+1)$ parameters.

Next: [2. Data flow in a CNN](./convolution)
