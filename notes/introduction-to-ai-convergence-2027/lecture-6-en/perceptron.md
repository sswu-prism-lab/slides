# 1. The Perceptron: A Neuron That Learns by Itself

> 🌐 [한국어판](../lecture-6/perceptron)

The McCulloch–Pitts neuron of Week 3 needed a person to set its weights. Fifteen years later came a way for **the machine to find the weights itself**. In this section we follow that method by hand.

## 1.1 1958: a machine that learns

- In 1958 the American psychologist Frank Rosenblatt presented the **perceptron**.
- Its structure is almost the same as the McCulloch–Pitts neuron: multiply inputs by weights, add, and output 1 if the sum passes the mark.
- There is one difference. **Shown examples, it adjusts its own weights.**
- Rosenblatt also built it as an actual machine: a device with 400 light sensors for an eye, which learned to tell simple shapes apart.
- Expectations at the time were enormous. Reports followed one another that machines that walk, talk, and reproduce themselves would arrive soon.

## 1.2 From threshold to bias

Let us tidy the formula a little. In Week 3 we wrote the neuron's rule as

$$
y=1 \quad\text{if}\quad w_1x_1+w_2x_2\ \ge\ \theta
$$

Moving the threshold $\theta$ to the left and writing $b=-\theta$ gives the same rule as

$$
y=1 \quad\text{if}\quad w_1x_1+w_2x_2+b\ \ge\ 0
$$

- $b$ is called the **bias**. It plays the same role as the threshold, with the opposite sign.
- Written this way, $w_1, w_2, b$ can all be **adjusted in the same manner**, which is convenient.

## 1.3 The learning rule: adjust when wrong

The perceptron looks at examples one at a time. Each example comes with an input $(x_1, x_2)$ and a **target** $t$.

1. Produce the output $y$ with the current weights.
2. Compare with the target. The error is $t-y$.
3. Adjust the weights by the error.

$$
w_i \leftarrow w_i + \eta\,(t-y)\,x_i, \qquad b \leftarrow b + \eta\,(t-y)
$$

| Case | Error $t-y$ | What happens |
| --- | :---: | --- |
| Correct | 0 | Nothing changes |
| Should be 1, gave 0 | +1 | The weights **increase** (so it fires more easily next time) |
| Should be 0, gave 1 | −1 | The weights **decrease** (so it fires less next time) |

- $\eta$ is the **learning rate** from Week 5.
- Put this next to the Week 5 formula $V \leftarrow V + \alpha\,\delta$. **They have the same shape.** Both "predict, compare with reality, and adjust by the amount they were wrong".
- The difference from Hebb's rule ($w \leftarrow w + \eta\,x\,y$) is that the **error** $(t-y)$ stands where $y$ was. The rule looks at the result before adjusting.

::: info ✏️ Think about it 6-1 (4 min)
Initially $w_1=0,\ w_2=0,\ b=0$ and the learning rate is $\eta=0.5$. The perceptron sees an example with input $(x_1,x_2)=(1,1)$ and target $t=0$.

1. What is the current output $y$? (Rule: 1 if $w_1x_1+w_2x_2+b\ge 0$)
2. Find $w_1, w_2, b$ after applying the learning rule once.
3. After the adjustment, what is the output for the same input?
:::

::: details Solution
1. The sum is $0\cdot1+0\cdot1+0=0$ and $0\ge 0$, so $y=1$. The target is 0, so it is **wrong.**
2. The error is $t-y=0-1=-1$.
   - $w_1 \leftarrow 0 + 0.5\times(-1)\times 1 = -0.5$
   - $w_2 \leftarrow 0 + 0.5\times(-1)\times 1 = -0.5$
   - $b \leftarrow 0 + 0.5\times(-1) = -0.5$
3. The sum is $-0.5-0.5-0.5=-1.5<0$, so $y=0$. Now it is **correct.**

One adjustment made this example come out right. But this adjustment may make another example come out wrong. That is why all the examples are gone through for several passes.
:::

## 1.4 Playground: finding the boundary

Seen as a picture, what a perceptron does is **draw one straight line**. One side of the line is judged 1 and the other side 0. This line is the **decision boundary**.

<PerceptronPlay lang="en" />

::: tip Try it
1. Press **"Look at one point"** several times. Check that the line moves only when the point was wrong.
2. Press **"Auto"** and watch until no points are wrong. How many points were looked at in total?
3. Switch the data to **AND** and repeat. Compare the weights found with the values we set by hand in Week 3 ($w_1=1, w_2=1, \theta=2$).
4. Switch the data to **XOR** and press "Auto". Does the number of wrong points reach 0?
:::

- What the experiment shows
  - On data that a straight line can separate, the perceptron **always** finds a separating line. This is mathematically proven.
  - The weights it finds may differ from those a person would set, because there is more than one separating line.
  - **On XOR it never finishes.** The line keeps moving around and never gets all four points right.

## 1.5 The limit of one straight line

- Data whose two classes can be split by a single straight line is called **linearly separable**.
- AND and OR are linearly separable. XOR is not.
  - What we showed with inequalities in Think about it 3-3 of Week 3, we now see as a picture. No straight line splits the four points of XOR.
- The fix from Week 3: connecting neurons **in several layers** can compute XOR.
- But here was a big problem. The perceptron learning rule can adjust only **the weights of the output neuron**. Neurons in a middle layer have no "target", so their error cannot be computed.
- **How can a network with several layers be trained?** It took almost twenty years for an answer to arrive. That is the story of the next section.

## Summary

- The **perceptron** is a neuron model that adjusts its own weights from examples.
- Its learning rule is **"when wrong, adjust against the direction of the error"**: $w_i \leftarrow w_i + \eta\,(t-y)\,x_i$.
- This rule has the same shape as the prediction-error learning of Week 5.
- A perceptron draws **one straight line**. It always learns data a line can separate, but it cannot learn XOR.
- Stacking layers would work, but there was **no way to train the middle layers**.

## References

- Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. *Psychological Review*, 65(6), 386–408.

Next: [2. Two winters and a revival](./winters)
