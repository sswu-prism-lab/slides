# 2. Data Flow in a Convolutional Neural Network

> 🌐 [한국어판](../lecture-13-interactive/convolution) · about 40 minutes

> We look at convolution layers, which handle grid-structured data such as images. We first learn how a kernel slides over the input in one dimension, extend it to two dimensions and several channels, and then follow the whole pipeline — through pooling and flattening into a perceptron — with a focus on shapes.

## 2.1 Why convolution?

The perceptron of the previous page flattened the image into one long vector. That has two problems.

- **Too many parameters.** A $224\times224$ colour image is $224\times224\times3=150{,}528$ numbers. Fully connecting it to a layer of $1{,}000$ nodes takes about $150$ million weights.
- **Spatial structure is thrown away.** Once flattened, the information "this pixel is next to that pixel" is lost.

A **convolutional neural network (CNN)** solves both by **reusing one small set of weights at every position** of the image. The same pattern (a vertical edge, say) can be detected the same way wherever it appears.

## 2.2 An image is a tensor

- A greyscale image is one matrix; a colour image is a 3-D tensor of three stacked matrices (the primary colours R, G, B).
- An image tensor is usually written $\mathbb{R}^{H\times W\times C}$: $H$ is the height, $W$ the width and $C$ the number of **channels**. Greyscale has $C=1$, colour has $C=3$.

<PyRunner>

```python
import numpy as np

H, W = 4, 5
gray = np.zeros((H, W, 1))     # greyscale: C = 1
color = np.zeros((H, W, 3))    # colour:    C = 3

print("greyscale H x W x C :", gray.shape, "->", gray.size, "stored numbers")
print("colour    H x W x C :", color.shape, "->", color.size, "stored numbers")
print("numbers in a 224 x 224 colour image:", 224 * 224 * 3)
```

</PyRunner>

## 2.3 One-dimensional convolution

### Definition

**Convolution** slides one function over another, multiplying the overlapping parts and adding them up. For continuous functions $f$ and $g$,

$$
(f \star g)(t) \equiv \int_{-\infty}^{\infty} f(\tau)\, g(t-\tau)\, \mathrm{d}\tau
$$

Machine learning works on discrete domains, so the integral becomes a **sum**. The small array $k$ that slides over the input $x$ is called the **kernel** (or filter). For a kernel of length $K$, the $i$-th output is

$$
y[i]=\sum_{j=0}^{K-1} x[i+j]\,k[j]
$$

Place the kernel on the input, multiply overlapping cells and add: this is the **dot product of the kernel with the input inside the window**. Then shift the kernel by one cell and repeat.

::: warning A note on terminology
The $g(t-\tau)$ in the mathematical definition **flips** the kernel. The operation above, which multiplies without flipping, is properly called cross-correlation. In deep learning the kernel values are learned, so flipping makes no difference, and by convention the unflipped operation is called "convolution". Turn on "Flip kernel" in the playground below to compare the two.
:::

### Playground

<Conv1dPlay lang="en" />

::: tip Try it
1. With padding $P=0$ and stride $S=1$, play to the end and see how much shorter the output is than the input.
2. What happens to the output length with $P=1$?
3. With stride $S=2$, how does the kernel move and what is the output length?
4. Change the kernel to `1, 1, 1`. What does the output mean? What about `0, 1, 0`?
:::

::: info ✏️ Exercise 2-1 (4 min)
For the input $x=[2,\ 6,\ 15,\ 31,\ 56,\ 27,\ 15,\ 0,\ -11]$ and the kernel $k=[-1,\ 0,\ 1]$,

1. compute the result with no padding;
2. compute the result after appending one $0$ on each side (zero padding).
:::

::: details Solution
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
:::

<PyRunner>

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

## 2.4 Padding, stride and the output-size formula

- **Zero padding**: convolution makes the output smaller than the input. To keep the size, pad the border of the input with zeros. $P$ is the number of cells added on each side.
- **Stride**: the number of cells $S$ the kernel moves at a time. A larger stride gives a smaller output.

::: info Output-size formula
For input length $N$, kernel size $K$, padding $P$ and stride $S$,

$$
N_{\text{out}}=\left\lfloor\frac{N+2P-K}{S}\right\rfloor+1
$$

$\lfloor\cdot\rfloor$ rounds down. In two dimensions apply it to the height and the width separately.
:::

There is no need to memorise the formula; read it like this. The padded input has length $N+2P$. After placing the kernel at the far left there are $N+2P-K$ cells of room to move right. Moving $S$ cells at a time allows $\lfloor (N+2P-K)/S\rfloor$ more moves, and the $+1$ counts the starting position.

::: info ✏️ Exercise 2-2 (3 min)
Find the output size (side length) in each case.

1. Input $32\times32$, kernel $5\times5$, $P=2$, $S=1$
2. Input $32\times32$, kernel $3\times3$, $P=0$, $S=2$
3. Input $28\times28$, kernel $3\times3$, $P=1$, $S=2$
4. With $S=1$ and an odd kernel size $K$, what must $P$ be for the output to keep the input size?
:::

::: details Solution
1. $\lfloor(32+4-5)/1\rfloor+1=31+1=32$ → $32\times32$ (size preserved)
2. $\lfloor(32+0-3)/2\rfloor+1=\lfloor14.5\rfloor+1=15$ → $15\times15$
3. $\lfloor(28+2-3)/2\rfloor+1=\lfloor13.5\rfloor+1=14$ → $14\times14$
4. From $N+2P-K+1=N$ we get $P=\dfrac{K-1}{2}$: $P=1$ for $K=3$, $P=2$ for $K=5$.
:::

## 2.5 Two-dimensional convolution

The principle is the same in two dimensions. Place the $K\times K$ kernel on the top-left of the input, multiply overlapping cells, add everything and write the result into one cell of the output. Move the kernel to the right, and at the end of a row move one row down, repeating as you go.

$$
y[i,j]=\sum_{a=0}^{K-1}\sum_{b=0}^{K-1} x[\,iS+a,\ jS+b\,]\;k[a,b]
$$

<Window2dPlay mode="conv" lang="en" />

::: tip Try it
1. Play to the end with the **Vertical edge** input and the **Vertical-edge detector** kernel. Which columns of the output are large? What do they correspond to in the input?
2. Switch only the kernel to **Horizontal-edge detector**. What happens to the output, and why?
3. Switch the input pattern to **Horizontal edge** and compare with step 2.
4. Set $P=1$ and confirm that the output keeps the input size; then set $S=2$ and predict the output size with the formula before looking.
:::

::: info ✏️ Exercise 2-3 (5 min)
Apply the $3\times3$ kernel to the $4\times4$ input below with no padding and stride $1$.

$$
x=\begin{bmatrix}1&2&0&1\\0&1&3&1\\2&1&0&0\\1&0&1&2\end{bmatrix},\qquad
k=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$
:::

::: details Solution
The output size is $\lfloor(4-3)/1\rfloor+1=2$, so the output is $2\times2$.

The middle column of this kernel is $0$, so inside each window we only need **(sum of the left column) − (sum of the right column)**.

- $y[0,0]$: window rows 0–2, columns 0–2. Left $1+0+2=3$, right $0+3+0=3$ → $3-3=0$
- $y[0,1]$: window rows 0–2, columns 1–3. Left $2+1+1=4$, right $1+1+0=2$ → $4-2=2$
- $y[1,0]$: window rows 1–3, columns 0–2. Left $0+2+1=3$, right $3+0+1=4$ → $3-4=-1$
- $y[1,1]$: window rows 1–3, columns 1–3. Left $1+1+0=2$, right $1+0+2=3$ → $2-3=-1$

$$
y=\begin{bmatrix}0&2\\-1&-1\end{bmatrix}
$$
:::

<PyRunner>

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

## 2.6 Several channels, several kernels

A real convolution layer generalises this in two ways.

- **Several input channels**: if the input is $H\times W\times C_{\text{in}}$, the kernel has the same depth, $K\times K\times C_{\text{in}}$. We multiply and add across **all channels** inside the window, so one kernel still produces a single 2-D matrix.
- **Several kernels**: using $F$ kernels gives $F$ output matrices; stacked, they form an output with $C_{\text{out}}=F$ channels. Each kernel detects a different pattern.

$$
y[i,j,f]=\sum_{c=0}^{C_{\text{in}}-1}\ \sum_{a=0}^{K-1}\sum_{b=0}^{K-1} x[\,iS+a,\ jS+b,\ c\,]\;k_f[a,b,c]\;+\;b_f
$$

::: info Shapes and parameter count of a convolution layer
$$
\underbrace{H\times W\times C_{\text{in}}}_{\text{input}}\ \longrightarrow\ \underbrace{H_{\text{out}}\times W_{\text{out}}\times F}_{\text{output}},
\qquad
\text{parameters}=F\,(K\cdot K\cdot C_{\text{in}}+1)
$$

The $+1$ in the parentheses is the one bias per kernel. The key point is that the parameter count **does not depend on the image size $H$, $W$**.
:::

Compare with Section 2.1: a convolution layer with $64$ kernels of size $3\times3$ on a $224\times224\times3$ image has only $64\times(3\cdot3\cdot3+1)=1{,}792$ parameters.

<PyRunner>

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

## 2.7 Pooling

**Pooling** reduces the height and width while keeping the number of channels. It summarises the values inside a window by a single representative.

- **Max pooling**: take the largest value in the window. It keeps only "was the pattern present somewhere around here?".
- **Average pooling**: take the mean of the window.
- Pooling also has a window size and a stride, and its output size follows the formula of Section 2.4 with $P=0$. The most common setting is a $2\times2$ window with stride $2$, which halves the height and the width.
- Pooling has **no learnable parameters.** It also discards information, so it should be used where appropriate.

<Window2dPlay mode="pool" lang="en" />

::: info ✏️ Exercise 2-4 (3 min)
Apply max pooling and average pooling with a $2\times2$ window and stride $2$ to this $4\times4$ input.

$$
\begin{bmatrix}1&3&2&4\\5&6&1&2\\7&8&3&0\\1&2&4&9\end{bmatrix}
$$
:::

::: details Solution
Split the input into four $2\times2$ blocks.

$$
\left[\begin{array}{cc|cc}1&3&2&4\\5&6&1&2\\\hline 7&8&3&0\\1&2&4&9\end{array}\right]
$$

- Max pooling: the largest value of each block → $\begin{bmatrix}6&4\\8&9\end{bmatrix}$
- Average pooling: the mean of each block → $\begin{bmatrix}15/4&9/4\\18/4&16/4\end{bmatrix}=\begin{bmatrix}3.75&2.25\\4.5&4\end{bmatrix}$
:::

<PyRunner>

```python
import numpy as np

def pool2d(x, size=2, stride=2, op=np.max):
    H_out = (x.shape[0] - size) // stride + 1
    W_out = (x.shape[1] - size) // stride + 1
    y = np.zeros((H_out, W_out))
    for i in range(H_out):
        for j in range(W_out):
            y[i, j] = op(x[i*stride : i*stride+size, j*stride : j*stride+size])
    return y

img = np.array([[1, 3, 2, 4],
                [5, 6, 1, 2],
                [7, 8, 3, 0],
                [1, 2, 4, 9]], dtype=float)

print("max pooling:\n", pool2d(img, op=np.max))
print("average pooling:\n", pool2d(img, op=np.mean))
print("max pooling, window 3, stride 1:\n", pool2d(img, size=3, stride=1))
```

</PyRunner>

## 2.8 Flattening and the whole pipeline

Repeating convolution and pooling a few times shrinks the height and width and increases the number of channels. At the end the tensor is unrolled into one long vector — **flattening** — and fed to the perceptron (fully connected layers) of page 1 for the final decision. Flattening an $H\times W\times C$ tensor gives a vector of length $H\cdot W\cdot C$.

$$
\text{image}\ \to\ [\text{convolution}\to\text{activation}\to\text{pooling}]\times\text{several}\ \to\ \text{flatten}\ \to\ \text{perceptron}\ \to\ \text{output}
$$

::: info ✏️ Exercise 2-5 (5 min)
A $28\times28\times1$ greyscale image passes through the layers below in order. Find the **shape** after each layer and the **number of parameters** of each layer.

1. Convolution: $8$ kernels of size $3\times3$, $P=1$, $S=1$
2. Max pooling: $2\times2$, stride $2$
3. Convolution: $16$ kernels of size $3\times3$, $P=0$, $S=1$
4. Max pooling: $2\times2$, stride $2$
5. Flatten
6. Fully connected layer: $10$ outputs
:::

::: details Solution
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
:::

The code below implements this network with numpy alone and actually pushes data through it. The weights are random, so the output values mean nothing, but you can check that **the shapes match the table**.

<PyRunner>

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

## Summary

- Convolution repeats **the dot product of a kernel with the input inside a window** at every position, reusing the same kernel everywhere.
- The output size is $\lfloor (N+2P-K)/S\rfloor+1$.
- A convolution layer has $F(K\cdot K\cdot C_{\text{in}}+1)$ parameters, independent of the image size.
- Pooling reduces height and width with no parameters.
- At the end the tensor is flattened and handed to a perceptron.

Previous: [1. Data flow in a perceptron](./perceptron) · Next: [3. Backpropagation](./backpropagation)
