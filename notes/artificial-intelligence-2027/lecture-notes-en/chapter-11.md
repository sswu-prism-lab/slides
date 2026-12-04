# 11 · Learning from Examples

> 🌐 [한국어판](../lecture-notes/chapter-11) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-11/) · Textbook Sections 19.1–19.4 and 19.6

> Supervised learning finds a hypothesis that approximates an unknown function from labeled examples. A decision tree grows by testing the attributes with the largest information gain first, and a linear model moves its weights step by step in the direction that reduces the loss. For every model the goal is to be right on new examples, not on the training set.

## 11.1 Forms of Learning

An agent is **learning** if it improves its performance by observing the world. Learning is needed because the designer cannot foresee every situation, the world changes, and often nobody knows how to write the program.

| Kind | What the agent gets | Example |
| --- | --- | --- |
| **Supervised learning** | input–output pairs with the correct output (the label) | photos labeled "cat" or "dog" |
| **Unsupervised learning** | inputs only, with no labels | grouping customers into clusters |
| **Reinforcement learning** | rewards and punishments after its actions | winning or losing a game (Chapter 13) |

### Supervised learning

Given a **training set** of $N$ examples $(x_1, y_1), \ldots, (x_N, y_N)$, where each $y_j = f(x_j)$ comes from an unknown function $f$, find a function $h$ that approximates $f$.

- $h$ is a **hypothesis**, chosen from a **hypothesis space** $\mathcal{H}$.
- In **classification** the output is one of a finite set of values, and in **regression** it is a number.
- A hypothesis is good if it **generalizes**: it predicts the outputs of examples that it has never seen. This is measured on a separate **test set**.
- **Ockham's razor**: prefer the simplest hypothesis that agrees with the data. A larger hypothesis space can fit more functions, but it is also easier to fit the noise.

## 11.2 Decision Trees

The problem: will a student pass the next quiz? The records of 12 earlier students are the training set.

| # | Hours | Attended | Slept | Coffee | Pass |
| --- | --- | --- | --- | --- | --- |
| 1 | high | yes | yes | no | yes |
| 2 | high | no | yes | yes | yes |
| 3 | high | yes | no | yes | yes |
| 4 | high | no | no | no | yes |
| 5 | med | yes | yes | yes | yes |
| 6 | med | yes | no | no | yes |
| 7 | med | no | yes | no | no |
| 8 | med | no | no | yes | no |
| 9 | low | yes | yes | no | no |
| 10 | low | no | yes | yes | no |
| 11 | low | yes | no | yes | no |
| 12 | low | no | no | no | no |

A **decision tree** reaches a decision by testing attributes one after another. An internal node is a test of one attribute, a branch is a value of that attribute, and a leaf is the output. Each path from the root to a leaf is one "if ... then" rule, so people can read the hypothesis.

### Learning a decision tree

Finding the smallest tree is computationally hard, so the tree is built greedily: choose the attribute that splits the examples best, test it, and repeat recursively on the subset of every value.

- If all remaining examples have the same output, make a leaf with that output.
- If no examples are left, use the majority output of the parent node.
- If no attributes are left but the outputs are mixed (noise), use the majority output.
- Otherwise choose the best attribute and split further.

The tree learned from these data classifies all 12 examples correctly and does not use Slept and Coffee.

- Hours = high → pass
- Hours = low → fail
- Hours = med → pass if Attended = yes, fail if Attended = no

### Entropy and information gain

A good attribute splits the examples into subsets that are as pure as possible. **Entropy** measures uncertainty in bits. For a Boolean variable that is true with probability $q$,

$$
B(q) = -\big(q \log_2 q + (1 - q) \log_2 (1 - q)\big), \qquad B(0.5) = 1, \quad B(0) = B(1) = 0, \quad B(2/3) = 0.918
$$

Testing an attribute $A$ leaves a **remainder**, the weighted average of the entropies of the subsets. The **information gain** is the reduction of entropy.

$$
\textit{Gain}(A) = B\Big(\frac{p}{p + n}\Big) - \sum_{k} \frac{p_k + n_k}{p + n}\, B\Big(\frac{p_k}{p_k + n_k}\Big)
$$

| Attribute | Subsets (pass, fail) | Remainder | Gain |
| --- | --- | --- | --- |
| Hours | low (0, 4), med (2, 2), high (4, 0) | $\frac{4}{12} \times 0 + \frac{4}{12} \times 1 + \frac{4}{12} \times 0 = 0.333$ | 0.667 |
| Attended | yes (4, 2), no (2, 4) | $\frac{6}{12} \times 0.918 + \frac{6}{12} \times 0.918 = 0.918$ | 0.082 |
| Slept | yes (3, 3), no (3, 3) | 1 | 0 |
| Coffee | yes (3, 3), no (3, 3) | 1 | 0 |

The algorithm chooses Hours, the attribute with the largest gain, for the root.

::: info Exercise · Information gain by hand
1. Compute the information gain of the attribute Attended at the root.
2. For the 4 examples with Hours = med (numbers 5 to 8), compute the gains of Attended, Slept, and Coffee. Which attribute is chosen?
3. Classify the students (med, attended, slept badly, had coffee) and (low, attended, slept well, no coffee) with the finished tree.
:::

::: details Solution
1. Attended = yes: 4 pass, 2 fail. Attended = no: 2 pass, 4 fail. $\textit{Gain} = 1 - (\frac{6}{12} \times 0.918 + \frac{6}{12} \times 0.918) = 0.082$.
2. The entropy of the subset is 1 bit. Attended splits it into yes (2, 0) and no (0, 2), so its gain is 1. Slept and Coffee split it into (1, 1) and (1, 1), so their gains are 0. Attended is chosen.
3. The first student passes, and the second fails. Slept and Coffee are never looked at.

The same attribute can be nearly useless at the root (0.082) and decisive in a subset (1). Information gain is always measured on the examples that reach the node.
:::

## 11.3 Overfitting and Pruning

Suppose student 9 is marked "pass" by mistake. The algorithm grows new branches below "low", with tests of Attended and Slept, to fit this one example. The tree is again perfect on the training set, and worse on new students.

- **Overfitting**: the hypothesis fits peculiarities of the training set that do not hold in general. It becomes more likely with more attributes and a larger hypothesis space, and less likely with more training examples.
- **Pruning**: grow the full tree, and then replace a test node that has only leaves below it by a leaf with the majority output if the test is not clearly better than chance (a statistical significance test).
- The alternative is to stop early (a depth limit, a minimum number of examples per leaf). These limits are hyperparameters, chosen with a validation set.
- A single tree is readable and fast but unstable: small changes of the data can change it completely.

::: tip Lab · Learning a decision tree
The lab computes entropy and information gain, learns the tree recursively, and prints it.
:::

<PyRunner>

```python
from math import log2
from collections import Counter
attributes = ["Hours", "Attended", "Slept", "Coffee"]
data = [("high", "yes", "yes", "no", "pass"), ("high", "no", "yes", "yes", "pass"), ("high", "yes", "no", "yes", "pass"),
        ("high", "no", "no", "no", "pass"), ("med", "yes", "yes", "yes", "pass"), ("med", "yes", "no", "no", "pass"),
        ("med", "no", "yes", "no", "fail"), ("med", "no", "no", "yes", "fail"), ("low", "yes", "yes", "no", "fail"),
        ("low", "no", "yes", "yes", "fail"), ("low", "yes", "no", "yes", "fail"), ("low", "no", "no", "no", "fail")]
def entropy(examples):
    counts = Counter(e[-1] for e in examples)
    return -sum(c / len(examples) * log2(c / len(examples)) for c in counts.values())
def gain(examples, i):                                      # information gain of attribute number i
    remainder = 0.0
    for value, count in Counter(e[i] for e in examples).items():
        remainder += count / len(examples) * entropy([e for e in examples if e[i] == value])
    return entropy(examples) - remainder
def learn(examples, available, parent_majority=None):
    if not examples:
        return parent_majority
    majority = Counter(e[-1] for e in examples).most_common(1)[0][0]
    if len({e[-1] for e in examples}) == 1 or not available:
        return majority
    best = max(available, key=lambda i: gain(examples, i))  # the attribute with the largest gain
    rest = [i for i in available if i != best]
    values = sorted({e[best] for e in data})
    return (best, {v: learn([e for e in examples if e[best] == v], rest, majority) for v in values})
def show(tree, indent="  "):
    if isinstance(tree, str):
        print(indent + "-> " + tree); return
    for value, subtree in tree[1].items():
        print(f"{indent}{attributes[tree[0]]} = {value}"); show(subtree, indent + "    ")
for i, name in enumerate(attributes):
    print(f"gain({name}) = {gain(data, i):.3f}")
show(learn(data, [0, 1, 2, 3]))
```

</PyRunner>

## 11.4 Model Selection

We fit polynomials of degree 1 to 9 to 10 training points from a noisy curve and measure the mean squared error on the training points and on 10 other points.

| Degree | 1 | 2 | 3 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- | --- |
| Training error | 0.328 | 0.322 | 0.040 | 0.030 | 0.024 | 0.000 |
| Error on new points | 0.208 | 0.217 | 0.015 | 0.027 | 0.055 | 0.510 |

- The training error always goes down as the model becomes more complex.
- The error on new points goes down and then up again. Degree 1 or 2 is **underfitting** (too simple), and degree 9 is overfitting (it follows the noise).
- **Model selection** chooses the complexity of the hypothesis space so that the error on new data is smallest. The training error cannot be used for this choice.

### Validation and cross-validation

| Set | Used for | How often |
| --- | --- | --- |
| Training set | fitting the parameters of each candidate model | many times |
| **Validation set** | comparing the candidates and choosing the hyperparameters | many times |
| Test set | the final, unbiased estimate of the chosen model | once |

- **Hyperparameters** are settings of the learning algorithm that are not learned from the training set (the degree of the polynomial, the maximum depth of a tree, the learning rate).
- If the test set is used to make any choice, it stops being a fair estimate. This is called **peeking**.
- **$k$-fold cross-validation**: split the data into $k$ parts, train on $k - 1$ parts and validate on the remaining part, do this $k$ times, and average the validation errors.

## 11.5 Linear Regression and Gradient Descent

A **loss function** $L(y, \hat{y})$ gives the cost of predicting $\hat{y}$ when the correct answer is $y$.

| Loss | Definition | Typical use |
| --- | --- | --- |
| Absolute loss $L_1$ | $\lvert y - \hat{y} \rvert$ | regression, robust to outliers |
| Squared loss $L_2$ | $(y - \hat{y})^2$ | regression |
| 0/1 loss | 0 if $y = \hat{y}$, else 1 | classification |

Learning minimizes the **empirical loss**, the average loss over the training examples. **Regularization** adds a penalty for complexity: $\textit{Cost}(h) = \textit{EmpLoss}(h) + \lambda\, \textit{Complexity}(h)$. For linear models the complexity is usually $\sum_i w_i^2$, and $\lambda$ is chosen with the validation set.

### Linear regression

The hypotheses of **linear regression** are straight lines $h_{\mathbf{w}}(x) = w_1 x + w_0$ with the **weights** $w_0$ and $w_1$. The sum of squared losses $\sum_j (y_j - (w_1 x_j + w_0))^2$ is convex in the weights, so it has a single minimum, and there is a closed-form solution.

$$
w_1 = \frac{N \sum x_j y_j - \sum x_j \sum y_j}{N \sum x_j^2 - (\sum x_j)^2}, \qquad w_0 = \frac{\sum y_j - w_1 \sum x_j}{N}
$$

Example: for the hours of study (1 to 8 hours) and the scores (48, 50, 61, 62, 72, 74, 85, 88) of 8 students, $w_1 = 6.0$ and $w_0 = 40.5$.

### Gradient descent

Most models have no closed-form solution. **Gradient descent** starts with any weights and repeatedly moves a small step against the gradient.

$$
w_i \leftarrow w_i - \alpha\, \frac{\partial}{\partial w_i} \textit{Loss}(\mathbf{w})
$$

For linear regression with the squared loss,

$$
w_0 \leftarrow w_0 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j)), \qquad w_1 \leftarrow w_1 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j))\, x_j
$$

- $\alpha$ is the **learning rate**. If it is too small, very many steps are needed. If it is too large, the steps overshoot the minimum and the loss can grow.
- **Batch** gradient descent uses all examples for every step, and **stochastic** gradient descent (SGD) uses one example or a small minibatch.

::: info Exercise · A step of gradient descent
The training examples are $(1, 2)$, $(2, 3)$, $(3, 5)$, and we start with $w_0 = w_1 = 0$. The loss is the sum of squared errors.

1. Compute the loss at the start.
2. Do one step of batch gradient descent with $\alpha = 0.1$ and compute the loss.
3. Repeat with $\alpha = 0.05$. Which learning rate is better?
:::

::: details Solution
1. The errors are 2, 3, 5, so the loss is $4 + 9 + 25 = 38$.
2. $\sum (y_j - h) = 10$ and $\sum (y_j - h)\, x_j = 23$, so $w_0 = 1.0$ and $w_1 = 2.3$. The predictions are 3.3, 5.6, 7.9, the errors are −1.3, −2.6, −2.9, and the loss is $1.69 + 6.76 + 8.41 = 16.86$. Every prediction is too high: the step overshot the minimum.
3. $w_0 = 0.5$ and $w_1 = 1.15$. The predictions are 1.65, 2.8, 3.95, and the loss is about 1.27. The smaller step is far better. The best line is $w_1 = 1.5$, $w_0 = 0.33$ with the loss 0.17.
:::

## 11.6 Linear Classification

A linear function can also classify. The **decision boundary** $\mathbf{w} \cdot \mathbf{x} = 0$ separates the two classes. Data that a line can separate perfectly are **linearly separable**. The hard threshold has a zero gradient almost everywhere, so gradient descent does not work with it.

**Logistic regression** replaces the threshold by the smooth logistic function.

$$
h_{\mathbf{w}}(\mathbf{x}) = \frac{1}{1 + e^{-\mathbf{w} \cdot \mathbf{x}}}
$$

The output is a number between 0 and 1 and can be read as the probability of class 1. With the log loss the update has the same form as for linear regression: $w_i \leftarrow w_i + \alpha \sum_j (y_j - h_{\mathbf{w}}(\mathbf{x}_j))\, x_{j,i}$. A model of this kind is one unit of a neural network.

::: tip Lab · Linear and logistic regression
The lab compares the closed-form solution with gradient descent on the data of hours and scores and shows what happens when the learning rate is too large. It then treats a score of at least 70 as a pass and learns a decision boundary by logistic regression.
:::

<PyRunner>

```python
from math import exp
hours = [1, 2, 3, 4, 5, 6, 7, 8]
score = [48, 50, 61, 62, 72, 74, 85, 88]
n = len(hours)
# 1) linear regression: closed form
sx, sy = sum(hours), sum(score)
sxy, sxx = sum(x * y for x, y in zip(hours, score)), sum(x * x for x in hours)
w1 = (n * sxy - sx * sy) / (n * sxx - sx * sx); w0 = (sy - w1 * sx) / n
print(f"closed form:       w1 = {w1:.3f}  w0 = {w0:.3f}")
# 2) linear regression: batch gradient descent on the mean squared error
def descend(alpha, steps):
    a = b = 0.0                                             # a = w0, b = w1
    for _ in range(steps):
        errors = [y - (b * x + a) for x, y in zip(hours, score)]
        a += alpha * sum(errors) / n
        b += alpha * sum(e * x for e, x in zip(errors, hours)) / n
    loss = sum((y - (b * x + a)) ** 2 for x, y in zip(hours, score)) / n
    return a, b, loss
for steps in (1, 10, 100, 1000, 3000):
    a, b, loss = descend(0.04, steps)
    print(f"alpha 0.04, {steps:4d} steps: w1 = {b:6.3f}  w0 = {a:6.3f}  loss = {loss:8.3f}")
a, b, loss = descend(0.1, 20)
print(f"alpha 0.10,   20 steps: loss = {loss:.3g}   (too large: the loss explodes)")
# 3) logistic regression: pass = score of at least 70
passed = [1 if s >= 70 else 0 for s in score]
a = b = 0.0
for _ in range(5000):
    errors = [y - 1 / (1 + exp(-(b * x + a))) for x, y in zip(hours, passed)]
    a += 0.1 * sum(errors); b += 0.1 * sum(e * x for e, x in zip(errors, hours))
print(f"logistic regression: decision boundary at {-a / b:.2f} hours")
print("P(pass) for 3, 4, 5, 6 hours:", [round(1 / (1 + exp(-(b * x + a))), 2) for x in (3, 4, 5, 6)])
```

</PyRunner>

## Summary

- Supervised learning finds a hypothesis in a hypothesis space that approximates an unknown function from labeled examples.
- A decision tree is learned greedily by choosing, at every node, the attribute with the largest information gain. Entropy measures how mixed a set of examples is.
- The training error decreases with model complexity, but the error on new data has a minimum between underfitting and overfitting.
- Hyperparameters are chosen with a validation set or by cross-validation, and the test set is used once at the very end.
- Linear regression has a closed-form solution, and gradient descent works for any differentiable loss. Logistic regression turns a linear function into a classifier with a probability as its output.
