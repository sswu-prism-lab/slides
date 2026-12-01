# 3. Backpropagation

> 🌐 [한국어판](../lecture-13-interactive/backpropagation) · about 30 minutes

> So far values have flowed from the input to the output: forward propagation. Now we reverse direction and compute, **from the output back towards the input**, how much each parameter is responsible for the error. The only tool is the chain rule of week 11.

## 3.1 Training is an optimisation problem

- Training a neural network means **adjusting its parameters (weights and biases)** so that it produces the right output for each input.
- The **loss function** expresses "how wrong are we?" as a single number. For a target $y$ and an output $\hat{y}$, the **squared error** is

$$
L=\frac{1}{2}(y-\hat{y})^2
$$

- With the data $(\mathbf{x},y)$ given, the loss is a **function of the parameters**. Collecting all weights and biases into one vector $\boldsymbol{\theta}$, we write $L(\boldsymbol{\theta};\mathbf{x},y)$.
- Training is therefore the **optimisation problem of finding the $\boldsymbol{\theta}$ that minimises $L$**. What we need for it is the gradient $\nabla L(\boldsymbol{\theta})$: the partial derivative $\partial L/\partial\theta_k$ for every parameter.

::: tip What a partial derivative says
$\dfrac{\partial L}{\partial w}$ answers "if everything else stays fixed and $w$ grows a tiny bit, how much does the loss change?". If it is positive, decreasing $w$ lowers the loss; if it is negative, increasing $w$ lowers the loss.
:::

**Backpropagation** is the algorithm that computes these partial derivatives for all parameters, completely and efficiently. It is the de facto standard for training deep networks; without it, training would be extremely slow or outright impossible.

## 3.2 Chain-rule recap

If $y$ is a function of $u$ and $u$ is a function of $x$, then

$$
\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{\mathrm{d}y}{\mathrm{d}u}\cdot\frac{\mathrm{d}u}{\mathrm{d}x}
$$

A neural network is a many-fold composition of functions, so to differentiate the loss with respect to a parameter we **multiply the derivatives along the path** from that parameter to the loss.

## 3.3 Computation graphs

A **computation graph** draws a complicated expression as a graph of elementary operations such as addition and multiplication. For example $f=(x+y)\cdot z$ splits into two steps with the intermediate variable $q=x+y$.

- **Forward pass**: compute values from left to right: $q=x+y$, then $f=q\cdot z$.
- **Backward pass**: start from $\partial f/\partial f=1$ at the right end and pass gradients to the left.

::: info The rule of backpropagation
Each node multiplies the **gradient it receives** from the right by its own **local derivative** and passes the result to the left.

$$
\underbrace{\frac{\partial f}{\partial(\text{input})}}_{\text{gradient to pass on}}=\underbrace{\frac{\partial f}{\partial(\text{output})}}_{\text{gradient received}}\times\underbrace{\frac{\partial(\text{output})}{\partial(\text{input})}}_{\text{local derivative}}
$$

- **Add node** $q=x+y$: the local derivative is $1$, so the received gradient is copied to both inputs.
- **Multiply node** $f=q\cdot z$: $\partial f/\partial q=z$ and $\partial f/\partial z=q$, so it multiplies by the **other input**.
:::

<CompGraphPlay lang="en" />

::: info ✏️ Exercise 3-1 (3 min)
For $f=(x+y)\cdot z$ with $x=2,\ y=3,\ z=-4$, find the value of $f$ and $\dfrac{\partial f}{\partial x},\ \dfrac{\partial f}{\partial y},\ \dfrac{\partial f}{\partial z}$. (These are the playground defaults: solve by hand first, then check.)
:::

::: details Solution
Forward: $q=2+3=5$, $f=5\cdot(-4)=-20$.

Backward:

- $\dfrac{\partial f}{\partial q}=z=-4$, $\quad\dfrac{\partial f}{\partial z}=q=5$
- $\dfrac{\partial f}{\partial x}=\dfrac{\partial f}{\partial q}\cdot\dfrac{\partial q}{\partial x}=-4\cdot1=-4$, $\quad\dfrac{\partial f}{\partial y}=-4\cdot1=-4$

Check: expanding $f=xz+yz$ gives $\partial f/\partial x=z=-4$ and $\partial f/\partial z=x+y=5$, in agreement.
:::

## 3.4 The derivative of the sigmoid

Backpropagation needs the local derivative of the activation node. For the sigmoid it has a neat expression in terms of the sigmoid itself.

::: info ✏️ Exercise 3-2 (4 min)
For $\sigma(x)=\dfrac{1}{1+e^{-x}}$, show that $\dfrac{\mathrm{d}}{\mathrm{d}x}\sigma(x)=\sigma(x)\bigl(1-\sigma(x)\bigr)$.
:::

::: details Solution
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
:::

<PyRunner>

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

## 3.5 Backpropagation through one neuron

Let us rehearse the whole procedure on the smallest network: a single neuron.

$$
x\ \xrightarrow{\ \times w,\ +b\ }\ z\ \xrightarrow{\ \sigma\ }\ a\ \xrightarrow{\ \frac12(y-a)^2\ }\ L
$$

By the chain rule we multiply the derivatives along the path from the loss to $w$.

$$
\frac{\partial L}{\partial w}=\frac{\partial L}{\partial a}\cdot\frac{\partial a}{\partial z}\cdot\frac{\partial z}{\partial w}
=(a-y)\cdot a(1-a)\cdot x,
\qquad
\frac{\partial L}{\partial b}=(a-y)\cdot a(1-a)\cdot 1
$$

::: info ✏️ Exercise 3-3 (5 min)
Let $x=2,\ w=0.5,\ b=-1,\ y=1$ with $a=\sigma(wx+b)$ and $L=\frac12(y-a)^2$.

1. Find $z,\ a,\ L$ by the forward pass.
2. Find $\dfrac{\partial L}{\partial w}$ and $\dfrac{\partial L}{\partial b}$ by the backward pass.
3. From the signs of the gradients, should $w$ and $b$ be increased or decreased to lower the loss?
:::

::: details Solution
1. $z=0.5\cdot2-1=0$, $\ a=\sigma(0)=0.5$, $\ L=\frac12(1-0.5)^2=0.125$
2. Take the derivatives along the path one at a time.
   - $\dfrac{\partial L}{\partial a}=a-y=-0.5$
   - $\dfrac{\partial a}{\partial z}=a(1-a)=0.25$
   - $\dfrac{\partial z}{\partial w}=x=2$, $\ \dfrac{\partial z}{\partial b}=1$

   Hence $\dfrac{\partial L}{\partial w}=(-0.5)(0.25)(2)=-0.25$ and $\dfrac{\partial L}{\partial b}=(-0.5)(0.25)(1)=-0.125$.
3. Both gradients are **negative**, so **increasing** $w$ and $b$ lowers the loss. This matches the intuition: the output $a=0.5$ is below the target $y=1$, so $z$ must grow.
:::

## 3.6 Backpropagation through a 2-2-1 network

Now widen the network to 2 inputs, 2 hidden nodes and 1 output node. The hidden layer uses the sigmoid, the output node has no activation, and the loss is the squared error. There are **nine** parameters in all: the weights $w_0,\dots,w_5$ and the biases $b_0,b_1,b_2$.

**Forward pass**

$$
\begin{aligned}
z_0 &= w_0 x_0 + w_2 x_1 + b_0, & a_0 &= \sigma(z_0)\\
z_1 &= w_1 x_0 + w_3 x_1 + b_1, & a_1 &= \sigma(z_1)\\
a_2 &= w_4 a_0 + w_5 a_1 + b_2, & L &= \tfrac{1}{2}(y - a_2)^2
\end{aligned}
$$

**Backward pass** — start at the output and go down one layer at a time.

① Gradient with respect to the output

$$
\frac{\partial L}{\partial a_2}=-(y-a_2)=a_2-y
$$

② Parameters of the output layer (differentiate $a_2=w_4a_0+w_5a_1+b_2$ with respect to each)

$$
\frac{\partial L}{\partial w_4}=\frac{\partial L}{\partial a_2}\,a_0,\qquad
\frac{\partial L}{\partial w_5}=\frac{\partial L}{\partial a_2}\,a_1,\qquad
\frac{\partial L}{\partial b_2}=\frac{\partial L}{\partial a_2}
$$

③ Pass to the hidden nodes (multiply by the sigmoid's local derivative $a(1-a)$)

$$
\frac{\partial L}{\partial z_0}=\frac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0),\qquad
\frac{\partial L}{\partial z_1}=\frac{\partial L}{\partial a_2}\,w_5\,a_1(1-a_1)
$$

④ Parameters of the hidden layer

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

::: tip Read the pattern
Every weight gradient has the form **(gradient arriving at the node the weight points to) × (value that travelled along the weight)**. A bias is simply a weight whose incoming value is $1$.
:::

### Playground

Follow the 4 forward stages and the 6 backward stages below, one at a time and with numbers. When the backward pass is finished you can choose a learning rate $\eta$ and update the parameters once (the update rule is the subject of the next page).

<BackpropPlay lang="en" />

::: tip Try it
1. At stage 5, look at the **sign** of $\partial L/\partial a_2$. Is the output $a_2$ above or below the target $y$?
2. Go to stage 10, press `θ ← θ − η∇L` and check that the loss went down. Then press `Restore initial parameters`, lower the learning rate to $\eta=0.05$ and try again. How does the speed at which the loss falls change?
3. Set $x_0=0$. What are the gradients of $w_0$ and $w_1$? Explain with formula ④ above.
:::

::: info ✏️ Exercise 3-4 (5 min)
In the network above let $x_0=1,\ x_1=2,\ y=1$, and suppose the forward pass gave $a_0=a_1=0.690$ and $a_2=0.809$. The weights are $w_4=0.5$ and $w_5=0.6$. Find the following to three decimal places.

1. $\dfrac{\partial L}{\partial a_2}$ 2. $\dfrac{\partial L}{\partial w_4}$ 3. $\dfrac{\partial L}{\partial z_0}$ 4. $\dfrac{\partial L}{\partial w_2}$
:::

::: details Solution
1. $\dfrac{\partial L}{\partial a_2}=a_2-y=0.809-1=-0.191$
2. $\dfrac{\partial L}{\partial w_4}=\dfrac{\partial L}{\partial a_2}\,a_0=(-0.191)(0.690)\approx-0.132$
3. $\dfrac{\partial L}{\partial z_0}=\dfrac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0)=(-0.191)(0.5)(0.690)(0.310)\approx-0.020$
4. $\dfrac{\partial L}{\partial w_2}=\dfrac{\partial L}{\partial z_0}\,x_1=(-0.020)(2)\approx-0.041$

(Item 4 multiplies the unrounded value $-0.02043$ by $2$.) The playground's default setting is exactly this problem, so you can compare with each stage.
:::

### Checking with numpy

The surest way to check gradients obtained by backpropagation is to compare them with an approximation straight from the **definition of the derivative**: nudge one parameter by a tiny $h$ and measure the change in the loss.

$$
\frac{\partial L}{\partial\theta_k}\approx\frac{L(\theta_k+h)-L(\theta_k-h)}{2h}
$$

<PyRunner>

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

## 3.7 Why backwards?

Numerical differentiation also yields gradients, so why use backpropagation? Because of **cost**.

- Numerical differentiation needs two forward passes per parameter: $2P$ forward passes for $P$ parameters. Even the small MLP of Exercise 1-3 would need about $220{,}000$.
- Backpropagation obtains every gradient at once with **one forward pass + one backward pass**.

The secret is **reuse of computation**. In Section 3.6, $\partial L/\partial a_2$ was computed once and used in all nine gradients, and $\partial L/\partial z_0$ was shared by $w_0,w_2,b_0$. Starting from the output is what makes it possible to reuse earlier results later on.

## 3.8 Going further: backpropagation in matrix form

::: details Connecting with the matrix calculus of week 12 (optional)
Written with matrices, the formulas of Section 3.6 take the same shape in every layer. Let $\boldsymbol{\delta}_i=\partial L/\partial\mathbf{z}_i$ (a column vector) be the gradient with respect to the weighted sum of layer $i$. Then

$$
\frac{\partial L}{\partial \mathbf{W}_i}=\boldsymbol{\delta}_i\,\mathbf{a}_{i-1}^\top,\qquad
\frac{\partial L}{\partial \mathbf{b}_i}=\boldsymbol{\delta}_i,\qquad
\boldsymbol{\delta}_{i-1}=\bigl(\mathbf{W}_i^\top\boldsymbol{\delta}_i\bigr)\odot\sigma'(\mathbf{z}_{i-1})
$$

where $\odot$ is the element-wise product. The first formula is the pattern "arriving gradient × incoming value" written as an outer product; the third says that where the forward pass multiplied by $\mathbf{W}_i$, the backward pass multiplies by $\mathbf{W}_i^\top$. Checking shapes, $\boldsymbol{\delta}_i\,\mathbf{a}_{i-1}^\top$ is $(n\times1)(1\times m)=n\times m$, the same as $\mathbf{W}_i$.

For the 2-2-1 network, $\mathbf{W}_1=\begin{bmatrix}w_0&w_2\\w_1&w_3\end{bmatrix}$ and $\mathbf{W}_2=\begin{bmatrix}w_4&w_5\end{bmatrix}$, and the three formulas reproduce ①–④ of Section 3.6 exactly. The capstone lab on the next page is this matrix form extended to batches.
:::

## Summary

- Training is the optimisation of the loss $L(\boldsymbol{\theta})$, for which we need the gradient $\nabla L$.
- Backpropagation repeats **received gradient × local derivative** from the output towards the input. It is the chain rule itself.
- The local derivative of the sigmoid is $a(1-a)$.
- The gradient of a weight is **arriving gradient × incoming value**.
- Because backpropagation reuses intermediate results, all gradients cost about as much as one forward pass.

Previous: [2. Data flow in a CNN](./convolution) · Next: [4. Gradient descent and training](./training)
