# 4. Gradient Descent and Training

> 🌐 [한국어판](../lecture-13-interactive/training) · about 25 minutes

> With the gradients from backpropagation in hand, what remains is to use them to adjust the parameters. We look at the update rule of gradient descent and the role of the learning rate, add softmax and cross-entropy for classification and mini-batches for splitting the data, and finally train a small network from start to finish with numpy alone.

## 4.1 Gradient descent

As we saw in week 11, the gradient $\nabla L$ points in the direction in which a function **increases fastest**. We want the loss to go down, so we take a small step in the **opposite direction**. This is **gradient descent**.

::: info Update rule of basic gradient descent
$$
\mathbf{W}\leftarrow\mathbf{W}-\eta\,\frac{\partial L}{\partial\mathbf{W}},\qquad
\mathbf{b}\leftarrow\mathbf{b}-\eta\,\frac{\partial L}{\partial\mathbf{b}}
$$

With all parameters collected in $\boldsymbol{\theta}$ this reads $\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\eta\,\nabla L(\boldsymbol{\theta})$. $\eta$ is the **learning rate**: how far to move in one step.
:::

::: tip Intuition
Imagine walking down a mountain in thick fog, looking for the lowest point. You cannot see far, but you can feel the slope under your feet. Take one step in the steepest downhill direction, measure the slope again where you now stand, and repeat. The gradient decides "which way is downhill"; the learning rate decides the "stride".
:::

One round of training repeats three steps.

1. **Forward pass**: compute the output and the loss with the current parameters.
2. **Backward pass**: compute the gradient of the loss with respect to every parameter.
3. **Update**: move the parameters a little against the gradient.

## 4.2 The learning rate

A learning rate that is too small is a problem, and so is one that is too large. See for yourself on a function of one variable.

<GdPlay lang="en" />

::: tip Try it
With $f(w)=w^2$:
1. Play with $\eta=0.1$. Why does the point approach the minimum $w=0$ more and more slowly?
2. Try $\eta=0.01$ and $\eta=0.5$.
3. What happens at $\eta=1.0$ and $\eta=1.1$?

Switch to the second function:
4. Start from $w_0=4$ and from $w_0=-4$. Do you arrive at the same place? Gradient descent reaches **the bottom of the valley it started in** (a local minimum); it does not guarantee the lowest point overall (the global minimum).
:::

::: info ✏️ Exercise 4-1 (4 min)
Apply gradient descent to $f(w)=w^2$ starting from $w_0=4$.

1. For $\eta=0.25$, find $w_1,\ w_2,\ w_3$.
2. For $\eta=1$, find $w_1,\ w_2$.
3. For $\eta=1.5$, find $w_1,\ w_2$.
4. For which range of $\eta$ does gradient descent converge on this function?
:::

::: details Solution
Since $f'(w)=2w$, the update is $w_{t+1}=w_t-\eta\cdot2w_t=(1-2\eta)\,w_t$: a **geometric sequence** with ratio $(1-2\eta)$.

1. $\eta=0.25$: ratio $0.5$ → $w_1=2,\ w_2=1,\ w_3=0.5$. Converges to the minimum $0$.
2. $\eta=1$: ratio $-1$ → $w_1=-4,\ w_2=4$. It **oscillates** between the two sides and never gets closer.
3. $\eta=1.5$: ratio $-2$ → $w_1=-8,\ w_2=16$. It moves further away each time: it **diverges**.
4. A geometric sequence converges to $0$ when $|1-2\eta|<1$, that is, $0<\eta<1$.

A large learning rate diverges because each step **jumps so far across the valley** that it lands higher than where it started.
:::

### Training the 2-2-1 network

We apply "forward → backward → update" repeatedly to the network of the previous page and see how the outcome depends on the learning rate.

<PyRunner>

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

## 4.3 An output for classification: softmax

Until now the output was a single real number. In a **classification** problem such as "which digit from $0$ to $9$ is this image?", we use one output node per class and turn their values into **probabilities**.

The weighted sums of the output layer, $z_1,\dots,z_K$ (called **logits**), are turned into probabilities by the **softmax** function.

$$
p_k=\frac{e^{z_k}}{\sum_{j=1}^{K}e^{z_j}}
$$

- The exponential is always positive, so $p_k>0$, and dividing by the total gives $\sum_k p_k=1$: the conditions for a **probability distribution** from week 4.
- The exponential makes large values much larger, so the largest logit takes most of the probability.

## 4.4 The cross-entropy loss

Let $c$ be the correct class. The closer the probability $p_c$ assigned to the correct class is to $1$, the better. Turning this into a loss gives the **cross-entropy**.

$$
L=-\ln p_c
$$

- $L=0$ when $p_c=1$, and $L\to\infty$ as $p_c\to0$: being **confidently wrong** is punished heavily.
- Writing the target as a one-hot vector $\mathbf{y}$ ($1$ at position $c$, $0$ elsewhere), we can also write $L=-\sum_k y_k\ln p_k$.

<SoftmaxPlay lang="en" />

::: info Gradient of softmax + cross-entropy
The great advantage of this pair is that the gradient with respect to the logits is very simple.

$$
\frac{\partial L}{\partial z_k}=p_k-y_k
$$

That is, **(predicted probability) − (target)**: the same form as $\partial L/\partial a_2=a_2-y$ for the squared error on the previous page.
:::

::: details Derivation (optional)
Substituting $p_c=e^{z_c}/\sum_j e^{z_j}$ gives $L=-z_c+\ln\sum_j e^{z_j}$. Differentiating with respect to $z_k$,

$$
\frac{\partial L}{\partial z_k}=-\frac{\partial z_c}{\partial z_k}+\frac{e^{z_k}}{\sum_j e^{z_j}}=-y_k+p_k
$$

The first term is $1$ only when $k=c$, so it equals $y_k$; the second comes from the derivative of $\ln$ and the chain rule.
:::

::: info ✏️ Exercise 4-2 (4 min)
The logits are $\mathbf{z}=[2,\ 1,\ 0]$ and the correct class is $0$. Use $e^2\approx7.389$, $e\approx2.718$ and $\ln 0.665\approx-0.408$.

1. Find the softmax probabilities $\mathbf{p}$.
2. Find the cross-entropy loss $L$.
3. Find the gradient $\partial L/\partial\mathbf{z}$ and explain in which direction each logit should move.
:::

::: details Solution
1. $\sum_j e^{z_j}=7.389+2.718+1=11.107$, so

   $$
   \mathbf{p}=\left[\frac{7.389}{11.107},\ \frac{2.718}{11.107},\ \frac{1}{11.107}\right]\approx[0.665,\ 0.245,\ 0.090]
   $$

2. $L=-\ln p_0=-\ln0.665\approx0.408$
3. With $\mathbf{y}=[1,0,0]$, $\dfrac{\partial L}{\partial\mathbf{z}}=\mathbf{p}-\mathbf{y}\approx[-0.335,\ 0.245,\ 0.090]$.

   Gradient descent moves against the gradient, so the logit of the correct class $z_0$ **increases** and the others, $z_1$ and $z_2$, **decrease**. Note also that the gradient components sum to $0$.

The playground defaults are this problem.
:::

<PyRunner>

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

## 4.5 Mini-batch stochastic gradient descent

So far the loss was for a single data point. With $N$ data points the total loss is the **average** of the individual losses, and so is the gradient.

$$
L(\boldsymbol{\theta})=\frac{1}{N}\sum_{n=1}^{N}L_n(\boldsymbol{\theta}),\qquad
\nabla L=\frac{1}{N}\sum_{n=1}^{N}\nabla L_n
$$

When $N$ is in the tens of thousands or millions, looking at all the data for a single update is far too slow. Instead we shuffle the data, split it into small groups and update with **the average gradient of one group**.

| Method | Data used per update | Character |
| --- | --- | --- |
| Batch gradient descent | all $N$ | exact gradient, but each update is expensive |
| Stochastic gradient descent (SGD) | $1$ | cheap updates, but a very noisy gradient |
| **Mini-batch SGD** | $B$ (typically $16$–$256$) | a compromise; the most widely used in practice |

- The average gradient of a mini-batch is an **estimate** of the full average gradient — the same principle as estimating a population mean by a sample mean in week 6 — and the estimate is more stable for larger $B$.
- One pass through the whole dataset is called an **epoch**. The number of updates per epoch is $\lceil N/B\rceil$.

::: info ✏️ Exercise 4-3 (3 min)
There are $N=1{,}000$ training examples and the mini-batch size is $B=50$.

1. How many times are the parameters updated in one epoch?
2. How many updates are made in $10$ epochs?
3. In some mini-batch of $4$ examples the values of $\partial L_n/\partial w$ are $0.2,\ -0.6,\ 0.1,\ -0.5$. With $\eta=0.5$ and current $w=1$, find $w$ after the update.
:::

::: details Solution
1. $1000/50=20$ updates
2. $20\times10=200$ updates
3. The average gradient is $\dfrac{0.2-0.6+0.1-0.5}{4}=-0.2$, so $w\leftarrow1-0.5\times(-0.2)=1.1$
:::

## 4.6 Capstone lab: training a neural network with numpy alone

Everything from today comes together in one piece of code. The task is to classify whether a point in the plane lies **inside or outside a circle**. No single straight line separates the two, so a hidden layer is needed.

- Architecture: 2 inputs → 8 hidden (ReLU) → 2 outputs (softmax)
- Loss: cross-entropy
- Training: mini-batch SGD ($B=20$, $\eta=0.5$)

Match each line of code with the formula it implements.

| Code | Formula | Where |
| --- | --- | --- |
| `Z1 = X @ W1.T + b1` | $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$ | Section 1.6 |
| `P = E / E.sum(...)` | $p_k=e^{z_k}/\sum_j e^{z_j}$ | Section 4.3 |
| `dZ2 = (P - yb) / len(idx)` | $\partial L/\partial z_k=p_k-y_k$, batch average | Sections 4.4, 4.5 |
| `dW2 = dZ2.T @ A1` | arriving gradient × incoming value | Sections 3.6, 3.8 |
| `dZ1 = (dZ2 @ W2) * (Z1 > 0)` | send back through $\mathbf{W}^\top$, times ReLU's local derivative | Section 3.8 |
| `W2 -= eta * dW2` | $\mathbf{W}\leftarrow\mathbf{W}-\eta\,\partial L/\partial\mathbf{W}$ | Section 4.1 |

The local derivative of ReLU is $1$ for a positive input and $0$ for a negative one, hence the factor `(Z1 > 0)`.

<PyRunner>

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

::: tip Things to try
Copy this code to your own computer or to Colab and change it. (1) Set the learning rate `eta` to $0.01$ or $5$. (2) Set the batch size `B` to $1$ or $200$. (3) Reduce the hidden layer to $2$ nodes: how high does the accuracy get? (4) Delete the ReLU line so that there is no activation, and recall the conclusion of Exercise 1-2.
:::

## Today in six lines

1. **Forward pass**: one layer is $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$. A convolution layer repeats the dot product of a kernel with a window at every position.
2. **Shapes**: a fully connected layer has $n(m+1)$ parameters, a convolution layer $F(K\cdot K\cdot C_{\text{in}}+1)$, and the output size of a convolution is $\lfloor(N+2P-K)/S\rfloor+1$.
3. **Backpropagation**: multiply the received gradient by the local derivative and pass it from the output towards the input. A weight's gradient is "arriving gradient × incoming value".
4. **Gradient descent**: $\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\eta\nabla L$. Too small a learning rate is slow; too large diverges.
5. **Classification**: softmax makes probabilities and cross-entropy measures the loss. The gradient with respect to the logits is $\mathbf{p}-\mathbf{y}$.
6. **Mini-batch SGD**: split the data into small groups and update with each group's average gradient.

## Review problems

Problems to try on your own after class.

::: info Review 1 · Shapes in a convolution layer
A $64\times64\times3$ image goes through $16$ kernels of size $5\times5$ with $P=2$, $S=1$, followed by $2\times2$ max pooling with stride $2$. Find (1) the output shape of the convolution layer, (2) its number of parameters, and (3) the shape after pooling.
:::

::: details Solution
1. $\lfloor(64+4-5)/1\rfloor+1=64$, so $64\times64\times16$
2. $16\times(5\cdot5\cdot3+1)=16\times76=1{,}216$
3. $\lfloor(64-2)/2\rfloor+1=32$, so $32\times32\times16$
:::

::: info Review 2 · A switched-off ReLU
A single neuron is given by $a=\mathrm{ReLU}(wx+b)$ and $L=\frac12(y-a)^2$. For $x=3,\ w=-1,\ b=2,\ y=1$, find $\partial L/\partial w$ and explain what happens if gradient descent is applied in this state.
:::

::: details Solution
$z=-1\cdot3+2=-1<0$, so $a=0$ and $L=0.5$. We have $\partial L/\partial a=a-y=-1$, but the local derivative of ReLU is $0$ for $z<0$, so

$$
\frac{\partial L}{\partial w}=(-1)\cdot0\cdot3=0,\qquad \frac{\partial L}{\partial b}=0
$$

The loss is not $0$, yet the gradient is $0$, so **the parameters are not updated at all.** For this input the neuron cannot learn. This is known as a "dead ReLU".
:::

::: info Review 3 · Gradient descent
Apply three steps of gradient descent to $f(w)=(w-3)^2$ with $w_0=0$ and $\eta=0.25$, and find $w_1,w_2,w_3$.
:::

::: details Solution
$f'(w)=2(w-3)$, so $w_{t+1}=w_t-0.5(w_t-3)$: the distance to $3$ halves at every step.

$w_1=0-0.25\cdot(-6)=1.5$, $\quad w_2=1.5-0.25\cdot(-3)=2.25$, $\quad w_3=2.25-0.25\cdot(-1.5)=2.625$
:::

Previous: [3. Backpropagation](./backpropagation) · [Back to the overview](./)
