# 12 · Nonparametric Models, Ensembles, and Neural Networks

> 🌐 [한국어판](../lecture-notes/chapter-12) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-12/) · Textbook Sections 19.7–19.8, 21.1–21.2, and 21.4

> Nearest neighbors keep the examples and predict by a vote of the closest ones, a support vector machine finds the boundary with the largest margin, and an ensemble combines the answers of many models. A neural network connects simple units in layers and learns its own features, and backpropagation computes the gradient for every weight in one pass.

## 12.1 Nonparametric Models and k-Nearest Neighbors

A linear model summarizes the training set in a fixed number of weights. Such a model is **parametric**. A **nonparametric model** has no fixed number of parameters and grows with the data.

| | Parametric | Nonparametric |
| --- | --- | --- |
| What is stored | a fixed set of weights | the examples (or a structure that grows with them) |
| Assumption | a strong one about the form of the function | a weak one: similar inputs have similar outputs |
| With little data | works well if the assumption is right | overfits easily |
| With a lot of data | cannot improve beyond its form | can fit very complex functions |
| Cost of a prediction | small | grows with the training set |

### k-nearest neighbors

**$k$-nearest neighbors** finds the $k$ training examples nearest to a new input $\mathbf{x}_q$ and outputs their majority vote (classification) or their average (regression). There is no training step: all the work happens at prediction time. The distance is usually the Euclidean distance.

$$
d(\mathbf{x}_q, \mathbf{x}_j) = \sqrt{\textstyle\sum_i (x_{q,i} - x_{j,i})^2}
$$

The example data are the hours of study per week and the hours of sleep per night of 18 students, and whether they passed the quiz (the full list is in the lab code). The nearest neighbor of the new student (7.5, 6.0) is a student who failed, so $k = 1$ predicts fail. With $k = 3$ there are 2 pass and 1 fail, and with $k = 5$ there are 4 pass and 1 fail, so the prediction is pass.

### Choosing k and measuring distance

- $k$ is a hyperparameter. With $k = 1$ even an unusual point decides its own surroundings, which is overfitting (the training error is 0). With a large $k$ the details are lost, which is underfitting.
- $k$ is chosen by cross-validation. Leave-one-out cross-validation on the 18 students, where each student is predicted from the other 17, gives the following.

| $k$ | 1 | 3 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- |
| Errors of 18 | 7 | 3 | 2 | 4 | 4 |

- The distance depends on the units, so every attribute is rescaled first (for example to mean 0 and standard deviation 1).
- The **curse of dimensionality**: with many attributes the nearest neighbors are not near. For 1,000,000 points spread evenly in a unit cube, the box that holds the 10 nearest neighbors has an edge of $(10 / 10^6)^{1/n}$: 0.003 in 2 dimensions, 0.5 in 17 dimensions, and 0.94 in 200 dimensions.

::: info Exercise · k-NN by hand
There are 8 training examples and a new point $q = (6, 4)$.

| | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x_1$ | 1 | 2 | 4 | 5 | 4 | 7 | 7 | 8 |
| $x_2$ | 2 | 5 | 1 | 4 | 6 | 3 | 7 | 5 |
| Class | fail | fail | fail | fail | pass | pass | pass | pass |

1. Compute the squared Euclidean distance from $q$ to every point and sort the points from nearest to farthest.
2. Give the prediction for $k = 1$, $k = 3$, and $k = 5$.
3. What happens with $k = 8$? Name two things that this tells you about choosing $k$.
4. What is the training error of $k = 1$ on this training set? Does that mean it is a good model?
:::

::: details Solution
1. From nearest to farthest: D (1), F (2), H (5), E (8), G (10), C (13), B (17), A (29).
2. $k = 1$: D alone, so fail. $k = 3$: D, F, H give 2 pass and 1 fail, so pass. $k = 5$: 4 pass and 1 fail, so pass. D is a failed student in the middle of students who passed. With $k = 1$ this single point decides, and with $k = 3$ it is outvoted.
3. A tie, 4 pass and 4 fail. Use an odd $k$ for two classes to avoid ties. And with $k = N$ the prediction no longer depends on $q$: it is the majority class of the training set.
4. It is 0, because the nearest neighbor of a training point is the point itself. This says nothing about new points, so the error must be measured on examples that were left out.
:::

## 12.2 Support Vector Machines

Linearly separable data have infinitely many separating lines. A **support vector machine** (SVM) chooses the one with the largest **margin**, the width of the empty band around the boundary. With the classes written as $y = +1$ and $-1$, the classifier is $h(\mathbf{x}) = \operatorname{sign}(\mathbf{w} \cdot \mathbf{x} + b)$, and learning solves the following problem.

$$
\text{minimize } \tfrac{1}{2} \lVert \mathbf{w} \rVert^2 \quad \text{subject to } y_j (\mathbf{w} \cdot \mathbf{x}_j + b) \ge 1 \text{ for all } j
$$

- The margin is $2 / \lVert \mathbf{w} \rVert$ wide. The problem is convex, so it has a single optimum.
- The points on the edge of the band are the **support vectors**. They alone fix the boundary: any other point can be moved or deleted without changing it.
- Example: if the support vectors are (1, 1) and (3, 3), the boundary is $x_1 + x_2 = 4$ with $\mathbf{w} = (0.5, 0.5)$ and $b = -2$, and the margin is $2 / \lVert \mathbf{w} \rVert = 2.83$.

If the data are not linearly separable, there are two remedies.

- A **soft margin** allows a few points inside the band or on the wrong side, for a penalty. The hyperparameter $C$ balances a wide margin against few violations.
- New features: in a higher dimension the data can become separable. If students with 0–1 or 5–6 cups of coffee failed and those with 2–4 cups passed, no threshold on $x$ separates them, but with the added feature $(x - 3)^2$ the line $(x - 3)^2 = 2.5$ does.
- The **kernel trick**: an SVM uses the examples only in dot products $\mathbf{x}_j \cdot \mathbf{x}_k$. Replacing the dot product by a **kernel function** $K(\mathbf{x}_j, \mathbf{x}_k)$ finds a separator in a high dimension without computing the new features. Common choices are the polynomial kernel $K(\mathbf{x}, \mathbf{z}) = (1 + \mathbf{x} \cdot \mathbf{z})^d$ and the Gaussian kernel $K(\mathbf{x}, \mathbf{z}) = e^{-\gamma \lVert \mathbf{x} - \mathbf{z} \rVert^2}$. Seen in the original space, the boundary is a curve.

## 12.3 Ensemble Learning

**Ensemble learning** trains many models (the base models) and combines their predictions. The majority of 5 classifiers that are each right 80% of the time and make their errors independently is right with the following probability.

$$
\binom{5}{3} 0.8^3\, 0.2^2 + \binom{5}{4} 0.8^4\, 0.2 + 0.8^5 = 0.942
$$

In practice the errors are correlated, because the models learn from the same data. The task is to make the models different.

- **Bagging**: make $K$ training sets by drawing $N$ examples with replacement from the original $N$ (a bootstrap sample), and train one model on each. Classify by vote, or average for regression. It helps most with unstable models such as deep decision trees.
- A **random forest** is bagging of decision trees in which every split may use only a random subset of the attributes (about $\sqrt{n}$ of $n$). It needs little tuning and resists overfitting, but hundreds of trees are no longer readable.
- **Boosting** trains the models one after another, and each new model concentrates on the examples that the earlier ones got wrong. AdaBoost gives the examples weights, raises the weights of the mistakes before it trains the next model, and ends with a vote in which more accurate models have a larger say. The base model only needs to be a **weak learner**. A common choice is a **decision stump**, a tree with a single test.
- **Gradient boosting** fits each new model to the errors that remain. It is among the most successful methods for data in tables.

AdaBoost with stumps on the 18 students gives the following training errors of the vote. Nine stumps fit all students, including the two unusual ones. Boosting can overfit noise too, so the number of rounds is chosen by validation.

| Number of stumps | 1 | 3 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- |
| Training errors of the vote (of 18) | 3 | 2 | 2 | 2 | 0 |

::: tip Lab · k-NN and AdaBoost
The lab chooses $k$ by leave-one-out cross-validation and runs AdaBoost with decision stumps. With $k = 17$ all 18 students are wrong: when one student is left out, the opposite class is always the majority of the other 17.
:::

<PyRunner>

```python
from math import log, exp
# (hours of study per week, hours of sleep per night, 1 = passed)
data = [(8.2, 8.3, 1), (9.2, 5.7, 1), (7.0, 7.6, 1), (6.3, 8.5, 1), (8.0, 5.0, 1), (9.1, 7.6, 1),
        (4.9, 7.1, 1), (2.8, 5.4, 1), (6.3, 6.8, 1), (0.7, 5.1, 0), (2.0, 7.1, 0), (2.8, 7.9, 0),
        (0.7, 8.2, 0), (3.7, 5.3, 0), (2.1, 4.5, 0), (5.4, 4.2, 0), (7.1, 6.0, 0), (4.1, 6.6, 0)]
n = len(data)
# 1) k-nearest neighbors, with leave-one-out cross-validation to choose k
def knn(train, q, k):
    nearest = sorted(train, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:k]
    return 1 if 2 * sum(p[2] for p in nearest) > k else 0
print("new student (7.5, 6.0):", {k: "pass" if knn(data, (7.5, 6.0), k) else "fail" for k in (1, 3, 5)})
for k in (1, 3, 5, 7, 9, 17):
    errors = sum(knn(data[:i] + data[i + 1:], data[i], k) != data[i][2] for i in range(n))
    print(f"k = {k:2d}: {errors:2d} errors of {n} when each student is left out in turn")
# 2) AdaBoost with decision stumps: (attribute, threshold, output above the threshold)
stumps = []
for f in (0, 1):
    values = sorted({p[f] for p in data})
    for a, b in zip(values, values[1:]):
        stumps += [(f, (a + b) / 2, 1), (f, (a + b) / 2, 0)]
predict = lambda s, p: s[2] if p[s[0]] > s[1] else 1 - s[2]
w = [1 / n] * n; ensemble = []
for rnd in range(1, 10):
    error, s = min((sum(wi for wi, p in zip(w, data) if predict(s, p) != p[2]), s) for s in stumps)
    z = 0.5 * log((1 - error) / error)                      # the weight of this stump in the vote
    w = [wi * exp(z if predict(s, p) != p[2] else -z) for wi, p in zip(w, data)]  # raise the mistakes
    w = [wi / sum(w) for wi in w]; ensemble.append((z, s))
    vote = lambda p: 1 if sum(z if predict(s, p) else -z for z, s in ensemble) > 0 else 0
    wrong = sum(vote(p) != p[2] for p in data)
    rule = f"{'study' if s[0] == 0 else 'sleep'} > {s[1]:.2f} -> {'pass' if s[2] else 'fail'}"
    print(f"round {rnd}: {rule:22s} weighted error {error:.3f}  errors of the vote {wrong}")
```

</PyRunner>

## 12.4 Neural Networks

A neural network is made of simple **units**. A unit applies an **activation function** $g$ to a weighted sum of its inputs: $a = g\big(\sum_i w_i a_i + b\big)$. If $g$ is the logistic function, a single unit is logistic regression. A composition of linear functions is still linear, so $g$ must be nonlinear.

| Activation | $g(z)$ | Range | Derivative $g'(z)$ |
| --- | --- | --- | --- |
| Logistic (sigmoid) | $\sigma(z) = 1 / (1 + e^{-z})$ | 0 to 1 | $\sigma(z)(1 - \sigma(z))$, at most 0.25 |
| tanh | $\tanh(z)$ | −1 to 1 | $1 - \tanh^2(z)$, at most 1 |
| ReLU | $\max(0, z)$ | 0 and above | 1 if $z > 0$, else 0 |

In a **feedforward network** the connections go in one direction only, through layers of units: an input layer, one or more **hidden layers**, and an output layer.

One unit separates with one line, so it cannot compute XOR (exactly one input is 1). Two hidden units are enough.

$$
h_1 = \operatorname{ReLU}(x_1 + x_2), \quad h_2 = \operatorname{ReLU}(x_1 + x_2 - 1), \quad y = h_1 - 2 h_2
$$

| $x_1, x_2$ | 0, 0 | 0, 1 | 1, 0 | 1, 1 |
| --- | --- | --- | --- | --- |
| $h_1, h_2$ | 0, 0 | 1, 0 | 1, 0 | 2, 1 |
| $y$ | 0 | 1 | 1 | 0 |

- The hidden layer turns the input into new features, and the output layer is a linear model on them. The features are learned, not chosen by a person.
- One hidden layer with enough units can approximate any continuous function, but it may need very many units. A deep network with many layers often needs far fewer (deep learning).

### Output layers and loss functions

| Task | Output layer | Loss for one example |
| --- | --- | --- |
| Regression (a number) | one linear unit: $\hat{y} = in$ | squared loss $(y - \hat{y})^2$ |
| Two classes | one sigmoid unit: $\hat{y} = \sigma(in)$ | $-\big(y \log \hat{y} + (1 - y) \log (1 - \hat{y})\big)$ |
| $K$ classes | $K$ units with **softmax**: $\hat{y}_k = e^{in_k} / \sum_m e^{in_m}$ | $-\log \hat{y}_c$ for the correct class $c$ |

The softmax outputs are positive and sum to 1. For example, $in = (2, 1, 0)$ gives $\hat{y} = (0.665, 0.245, 0.090)$. The two classification losses are the negative log likelihood (cross-entropy): a probability of 0.9 for the correct class gives the loss 0.105, and 0.1 gives 2.303. The error rate (the 0/1 loss) has a zero gradient almost everywhere, so the log loss is used in its place.

## 12.5 Backpropagation

Training needs the gradient of the loss with respect to every weight. A **computation graph** writes the network as simple operations (nodes) connected by edges that carry values. The example is a network with one hidden ReLU unit and one linear output unit.

$$
h = \operatorname{ReLU}(w_1 x + b_1), \qquad \hat{y} = w_2 h + b_2, \qquad L = (y - \hat{y})^2
$$

With the training example $x = 2$, $y = 1$ and the weights $w_1 = 0.5$, $b_1 = 0$, $w_2 = 0.5$, $b_2 = 0$:

- The **forward pass**: $w_1 x + b_1 = 1$, $h = 1$, $\hat{y} = 0.5$, $L = 0.25$.
- **Backpropagation** applies the chain rule from the output back to the input. It starts at the end with $\partial L / \partial \hat{y} = 2(\hat{y} - y) = -1$, and every node passes back the incoming gradient times its local derivative.
  - Addition passes the gradient on unchanged: $\partial L / \partial b_2 = -1$.
  - Multiplication $w_2 h$: toward $h$ it passes $-1 \times w_2 = -0.5$, and for the weight $\partial L / \partial w_2 = -1 \times h = -1$.
  - ReLU passes the gradient unchanged if its input is positive, else 0. Then $\partial L / \partial b_1 = -0.5$ and $\partial L / \partial w_1 = -0.5 \times x = -1$.
- One step with $\alpha = 0.1$ gives $w_1 = 0.6$, $b_1 = 0.05$, $w_2 = 0.6$, $b_2 = 0.1$. The new prediction is $\hat{y} = 0.85$, and the loss falls from 0.25 to 0.0225.

One backward pass gives all gradients, at about the cost of one forward pass. Written for layers, $\Delta_j = g'(in_j) \sum_k w_{j,k} \Delta_k$ for unit $j$, and $\partial L / \partial w_{i,j} = a_i \Delta_j$.

::: info Exercise · Backpropagation by hand
In the network above, the training example is $x = 1$, $y = 2$, and the weights are $w_1 = 1$, $b_1 = 1$, $w_2 = 0.5$, $b_2 = 0$.

1. Forward pass: compute $h$, $\hat{y}$, and $L$.
2. Backward pass: compute $\partial L / \partial \hat{y}$ and the gradients for $w_2$, $b_2$, $w_1$, and $b_1$.
3. Do one step of gradient descent with $\alpha = 0.1$ and compute the new loss.
4. If we start from $w_1 = -1$, $b_1 = 0$ instead (the other weights as before), which weights can learn?
:::

::: details Solution
1. $w_1 x + b_1 = 2$, so $h = 2$, $\hat{y} = 1$, and $L = 1$.
2. $\partial L / \partial \hat{y} = -2$. $\partial L / \partial b_2 = -2$ and $\partial L / \partial w_2 = -2 \times h = -4$. $\partial L / \partial h = -2 \times 0.5 = -1$, and the input of the ReLU is positive, so it passes unchanged: $\partial L / \partial b_1 = -1$ and $\partial L / \partial w_1 = -1$.
3. $w_1 = 1.1$, $b_1 = 1.1$, $w_2 = 0.9$, $b_2 = 0.2$. Now $h = 2.2$ and $\hat{y} = 2.18$, and the loss is 0.0324.
4. $w_1 x + b_1 = -1$, so $h = 0$, $\hat{y} = 0$, $L = 4$, and $\partial L / \partial \hat{y} = -4$. $\partial L / \partial b_2 = -4$, but $\partial L / \partial w_2 = -4 \times h = 0$, and the ReLU is switched off, so $\partial L / \partial w_1 = \partial L / \partial b_1 = 0$. Only $b_2$ learns. A ReLU unit whose input is negative gets no gradient, and if that is the case for every training example, the unit never recovers (a "dead" unit).
:::

## 12.6 Training a Network

- Training is **stochastic gradient descent** with the gradients from backpropagation. Draw a **minibatch** of examples, average the gradient over it, and take one step. One pass through the whole training set is an **epoch**.
- Initialization: the weights start at small random values. If they all started equal, the hidden units of a layer would receive the same gradient and stay identical forever.
- The loss of a network is not convex. Gradient descent finds a good minimum, not a guaranteed best one.
- **Vanishing gradients**: backpropagation multiplies one local derivative per layer. The derivative of the sigmoid is at most 0.25, so after 10 layers the gradient can be a million times smaller. ReLU units avoid this for positive inputs.
- The learning rate is the most important hyperparameter. Variants such as momentum and Adam adapt the steps.
- Software such as PyTorch builds the computation graph and does the backward pass (automatic differentiation).

::: tip Lab · Backpropagation from scratch
The lab trains a network with one hidden layer on XOR. With one hidden unit the loss stops near 1.91, and with three it gets all four inputs right.
:::

<PyRunner>

```python
import random
from math import exp, log
X = [(0, 0), (0, 1), (1, 0), (1, 1)]
Y = [0, 1, 1, 0]                                            # XOR: no single unit can compute it
g = lambda z: 1 / (1 + exp(-z))
def train(hidden, steps, alpha=0.5, seed=1):
    rnd = random.Random(seed)
    W1 = [[rnd.uniform(-1, 1) for _ in range(3)] for _ in range(hidden)]  # hidden unit: w for x1, w for x2, bias
    W2 = [rnd.uniform(-1, 1) for _ in range(hidden + 1)]                  # output unit: w per hidden unit, bias
    for step in range(steps + 1):
        G1 = [[0.0] * 3 for _ in range(hidden)]; G2 = [0.0] * (hidden + 1); loss = 0.0; outputs = []
        for (x1, x2), y in zip(X, Y):
            h = [g(w[0] * x1 + w[1] * x2 + w[2]) for w in W1]             # forward pass
            out = g(sum(w * a for w, a in zip(W2, h)) + W2[-1])
            loss -= y * log(out) + (1 - y) * log(1 - out); outputs.append(round(out, 2))
            d_out = out - y                                               # backward pass, from the output
            for j in range(hidden):
                d_h = d_out * W2[j] * h[j] * (1 - h[j])                   # chain rule through hidden unit j
                G1[j][0] += d_h * x1; G1[j][1] += d_h * x2; G1[j][2] += d_h
                G2[j] += d_out * h[j]
            G2[-1] += d_out
        if step in (0, 100, 1000, steps):
            print(f"  step {step:5d}: loss = {loss:.3f}  outputs = {outputs}")
        W1 = [[w - alpha * d for w, d in zip(ws, ds)] for ws, ds in zip(W1, G1)]
        W2 = [w - alpha * d for w, d in zip(W2, G2)]
for hidden in (1, 3):
    print(f"{hidden} hidden unit(s)")
    train(hidden, 3000)
```

</PyRunner>

## Summary

- A parametric model summarizes the data in a fixed number of weights, and a nonparametric model grows with the data.
- $k$-nearest neighbors predicts by a vote of the $k$ closest training examples. Small $k$ overfits and large $k$ underfits.
- A support vector machine finds the separator with the largest margin, and kernels give curved boundaries.
- Bagging and random forests train different models independently and vote. Boosting adds models in sequence, each one concentrating on the mistakes of the earlier ones.
- A neural network connects nonlinear units in layers. The hidden layers learn features.
- Backpropagation computes the gradient for every weight with one backward pass through the computation graph, and networks are trained by stochastic gradient descent on minibatches.
