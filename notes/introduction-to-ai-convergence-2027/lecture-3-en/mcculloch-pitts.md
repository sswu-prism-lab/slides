# 2. The McCulloch–Pitts Neuron

> 🌐 [한국어판](../lecture-3/mcculloch-pitts)

In Section 1 we reduced what a neuron does to "add, compare, send". In this section we play with the first model that turned that line into an actual formula, and find out what this simple device can and cannot build.

## 2.1 1943: a neurophysiologist meets a logician

- In 1943 McCulloch and Pitts published a paper titled "A logical calculus of the ideas immanent in nervous activity".
  - Warren McCulloch: a neurophysiologist who wanted to know how the brain produces thought.
  - Walter Pitts: a self-taught logician, about twenty years old at the time.
- Their idea
  - A neuron either fires (1) or does not fire (0). That has the same shape as true and false in logic.
  - So a network of neurons can be seen as **a device that computes logical expressions**.
- Why the paper matters: it described the activity of the brain in the language of **computation** for the first time. It opened the possibility that thought is not something mysterious but a computation carried out by simple parts.

## 2.2 The model

We describe the case of two inputs.

- The inputs $x_1, x_2$ are each $0$ or $1$. (Did the previous neuron fire?)
- Each input has a **weight** $w_1, w_2$. (The strength of the synapse. Positive is excitatory, negative is inhibitory.)
- The neuron compares the weighted sum with a **threshold** $\theta$.

$$
y=\begin{cases}1 & (w_1x_1+w_2x_2\ \ge\ \theta)\\ 0 & (w_1x_1+w_2x_2\ <\ \theta)\end{cases}
$$

| Biology (Section 1) | Model |
| --- | --- |
| Whether the previous neuron fired | Input $x_i\in\{0,1\}$ |
| Strength and kind of synapse | Weight $w_i$ (positive: excitatory, negative: inhibitory) |
| Signals gathering in the soma | Sum $w_1x_1+w_2x_2$ |
| Firing threshold | Threshold $\theta$ |
| Action potential (all or none) | Output $y\in\{0,1\}$ |

::: info How this differs from the original paper
The model in the 1943 paper was more restricted than the one shown here. All excitatory inputs had the same strength, and a single inhibitory input blocked firing completely. Here we present the form commonly used today, in which weights can be set freely. The core idea, "add and compare with a threshold", is the same.
:::

## 2.3 Building logic gates with one neuron

A **logic gate** is a basic device that takes 0s and 1s and outputs 0 or 1; a computer is built by wiring together enormous numbers of them. A table listing the output for every combination of inputs is a **truth table**.

| $x_1$ | $x_2$ | AND | OR |
| :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

- **AND** (1 only when both are 1): $w_1=1,\ w_2=1,\ \theta=2$
  - Both inputs must be 1 for the sum to reach 2 and cross the threshold.
- **OR** (1 when at least one is 1): $w_1=1,\ w_2=1,\ \theta=1$
  - A single 1 makes the sum 1, which crosses the threshold.
- **NOT** (flips the input): one input with $w=-1,\ \theta=0$
  - If $x=0$ the sum is $0\ge 0$, so the output is 1; if $x=1$ the sum is $-1<0$, so the output is 0.

Notice that the same neuron becomes AND or OR **just by changing the threshold**.

## 2.4 Playground: tuning a neuron yourself

<McpNeuron lang="en" />

::: tip Try it
1. Press **AND** and change $x_1, x_2$ to check the truth table.
2. Keep the weights and move only the threshold to make **OR**.
3. Make $w_1$ negative. What role does an inhibitory input play?
4. Change the weights and threshold freely and try to make **XOR** (1 only when the inputs differ). Can you?
:::

::: info ✏️ Think about it 3-2 (3 min)
With $w_1=1,\ w_2=1$ fixed, find the range of the threshold $\theta$ for which this neuron is an AND gate.
:::

::: details Solution
There are three possible sums: 0 when both inputs are 0, 1 when exactly one is 1, and 2 when both are 1.

- It must fire when both are 1: $2\ge\theta$
- It must not fire when only one is 1: $1<\theta$

So the neuron is AND whenever $1<\theta\le 2$. The value $\theta=2$ is just one choice; $\theta=1.5$ is also AND. By the same method, the range for OR is $0<\theta\le 1$.
:::

## 2.5 What one neuron cannot build: XOR

**XOR** (exclusive OR) outputs 1 only when the two inputs differ.

| $x_1$ | $x_2$ | XOR |
| :---: | :---: | :---: |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

::: info ✏️ Think about it 3-3 (5 min)
Show that no choice of $w_1, w_2, \theta$ makes a single neuron compute XOR. Write the condition required by each of the four rows of the truth table as an inequality.
:::

::: details Solution
The four rows give the following conditions.

| Input | Desired output | Condition |
| :---: | :---: | --- |
| (0, 0) | 0 | $0<\theta$ |
| (1, 0) | 1 | $w_1\ge\theta$ |
| (0, 1) | 1 | $w_2\ge\theta$ |
| (1, 1) | 0 | $w_1+w_2<\theta$ |

Adding the second and third conditions gives $w_1+w_2\ge 2\theta$. From the first condition $\theta>0$, so $2\theta>\theta$, and therefore $w_1+w_2>\theta$. This contradicts the fourth condition $w_1+w_2<\theta$.

In words: if each weight is large enough to cross the threshold on its own, then the two inputs together cross it all the more. A single neuron only works in the direction "the more input, the easier it fires", so it cannot behave as "on for one input, off for two".
:::

## 2.6 Connect neurons and it works

What one neuron cannot do, **several connected neurons** can. XOR can be rewritten as "at least one is 1" and "not both are 1".

$$
\text{XOR}(x_1,x_2)=\text{AND}\big(\ \text{OR}(x_1,x_2),\ \ \text{NAND}(x_1,x_2)\ \big)
$$

| Neuron | Role | $w_1$ | $w_2$ | $\theta$ |
| --- | --- | :---: | :---: | :---: |
| $h_1$ | OR | 1 | 1 | 1 |
| $h_2$ | NAND (0 only when both are 1) | −1 | −1 | −1 |
| $y$ | AND (with $h_1$, $h_2$ as inputs) | 1 | 1 | 2 |

Run the code below to check that the network of three neurons really computes XOR. You do not need to understand every line. Changing the numbers and running it again is enough.

<PyRunner>

```python
def neuron(x1, x2, w1, w2, theta):
    # Output 1 if the weighted sum reaches the threshold, otherwise 0
    total = w1 * x1 + w2 * x2
    return 1 if total >= theta else 0

print("x1 x2 | OR NAND | XOR")
for x1 in [0, 1]:
    for x2 in [0, 1]:
        h1 = neuron(x1, x2, 1, 1, 1)       # OR
        h2 = neuron(x1, x2, -1, -1, -1)    # NAND
        y = neuron(h1, h2, 1, 1, 2)        # AND
        print(f" {x1}  {x2} |  {h1}   {h2}  |  {y}")
```

</PyRunner>

- What McCulloch and Pitts showed: connect enough of these neurons and you can compute **any logical expression**.
- An important idea follows. **The ability comes from the connections, not from a single neuron.** This is why today's artificial neural networks stack neurons in many layers.

## 2.7 What this model lacks

- So far **we** chose the weights and thresholds by hand.
- Nobody sets the weights in the brain. The brain changes the strength of its synapses by itself, through experience.
- The McCulloch–Pitts model has no such **learning**.
  - In 1949 Hebb proposes that neurons that fire together strengthen their connection. → Week 5
  - In 1958 Rosenblatt builds the perceptron, a model that adjusts its own weights. → Week 6
- And the fact that one neuron cannot do XOR later becomes the seed of a dispute that froze AI research as a whole. → Week 6

## Summary

- A McCulloch–Pitts neuron **multiplies inputs by weights and adds them, compares with a threshold, and outputs 0 or 1**.
- By tuning the weights and threshold, one neuron becomes AND, OR, or NOT.
- One neuron **cannot compute XOR**. Three connected neurons can.
- The ability comes from the **connections**.
- The model has no **learning**. A person has to set the weights.

## References

- McCulloch, W. S., & Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. *Bulletin of Mathematical Biophysics*, 5, 115–133.

Next: [3. Turing, computers, and the birth of AI](./turing-and-ai)
