# 2. Two Winters and a Revival

> 🌐 [한국어판](../lecture-6/winters)

The history of AI is not a road running straight in one direction. Great expectation, deep disappointment, and research that quietly continued came around more than once. This section follows those ups and downs to understand why today's AI looks the way it does.

## 2.1 The first winter: the limits of the perceptron

- In 1969 Marvin Minsky and Seymour Papert published a book titled *Perceptrons*.
- The book showed with mathematical rigor **what a single-layer perceptron cannot do**. XOR is the best-known example.
- It was known that stacking layers could overcome the limit. But there was no **way to train** several layers, and the two authors were skeptical about the prospects.
- The result: interest in and funding for neural network research fell sharply.
- Around the same time, disappointment with AI as a whole was growing, because early promises in areas such as machine translation had not been kept.
- A period like this, when expectations and funding fall sharply, is called an **AI winter**.

::: info ✏️ Think about it 6-2 (3 min)
In Week 3 we built XOR by connecting three neurons. Why, then, did the fact that "a perceptron cannot do XOR" freeze the whole field? Think about the **difference** between the Week 3 network and the perceptron.
:::

::: details Solution
- In the XOR network of Week 3, **we set** the weights and thresholds **ourselves.** That was possible because we analyzed the problem beforehand and knew that "combining OR and NAND with AND works".
- The appeal of the perceptron was that it **learns by itself**. But the perceptron learning rule can adjust only the weights of a single output neuron.
- A neuron in a middle layer does not know its target. When the final output was wrong, there was no way to know **which middle neuron was responsible, and by how much**.
- So the problem was not "can several layers compute XOR?" but **"can several layers be trained?"** If a person has to set every weight by hand, it is not a machine that learns.
:::

## 2.2 The heyday of symbolic AI and the second winter

- The place neural networks left was filled by **symbolic AI**, the other of the two roads we saw in Week 3.
- In the early 1980s **expert systems** boomed.
  - These are programs into which an expert's knowledge is written as hundreds or thousands of "if ... then ..." rules.
  - Systems that helped diagnose infectious diseases or decided the configuration of computer parts were in real use.
- But the limits became clear.

| Problem | Description |
| --- | --- |
| Knowledge is hard to extract | Experts themselves often cannot state as rules how they make a judgment |
| Hard to maintain | As rules multiply they conflict with each other, and revising them gets costly |
| Brittle outside the expected | In situations the rules do not cover, the system gives nonsensical answers |

- In the terms of Week 4, an expert system was a system with **instinct only and no learning**. It had the same problem as the hatchling fooled by street lamps on the beach.
- When the expert-system market collapsed in the late 1980s, **the second AI winter** arrived.

## 2.3 A quiet breakthrough: backpropagation

- Even during the winters a small number of researchers kept working on neural networks.
- In 1986 Rumelhart, Hinton, and Williams published a paper that made widely known a way to train neural networks with several layers: **backpropagation**.
- The core idea
  1. Feed in the input and compute through to the output. (forward)
  2. Find the error at the output.
  3. **Pass that error backwards from output toward input**, computing how much each weight is responsible for it. (backward)
  4. Adjust a weight more, the more responsible it is.
- This solved the problem of Section 2.1, that "the responsibility of middle neurons cannot be known". The layers between input and output are called **hidden layers**.

::: tip Intuition
Suppose a company's product comes out defective. You cannot blame only the final inspector. You **trace back** through assembly, parts, and design, work out how much each stage contributed, and fix the stages that contributed most. Backpropagation does this with mathematics.
:::

- For this to work, a neuron's output must change **smoothly** rather than jumping between 0 and 1. Only then can we compute "how much does the error change if this weight changes a little?"
- You will carry out the calculations of backpropagation yourself in Mathematics for AI in the second semester.
- Even after backpropagation appeared, neural networks did not succeed right away. Computers of the day were slow and data was scarce.

## 2.4 2012: three things come together

- In 2012 something big happened at the **ImageNet** competition, in which programs name the object in a photo.
  - The task was to learn from about 1.2 million photos and distinguish 1,000 kinds of objects.
  - **AlexNet**, a neural network built by Krizhevsky, Sutskever, and Hinton at the University of Toronto, won.
  - Its error rate was about 15%, **more than 10 percentage points** better than the runner-up's 26%. An error rate that had been falling a little each year dropped a great deal at once.
- AlexNet was a neural network with many layers stacked deep. From this point the name **deep learning** came into wide use.
- Why did a method that already existed in 1986 succeed only in 2012? Because three things were in place together.

| Ingredient | 1980s | 2012 |
| --- | --- | --- |
| **Data** | Examples in the thousands | Millions of photos gathered from the internet, with labels added by people |
| **Computing power** | Slow computers | Graphics processing units (GPUs) made for games, used for computation |
| **Algorithms** | Backpropagation | Backpropagation plus several techniques that help deep networks train well |

- What followed
  - 2016: AlphaGo, which used deep learning, beat Lee Sedol.
  - 2018: Bengio, Hinton, and LeCun received the Turing Award, the highest prize in computer science, for their work on deep learning.
  - 2024: Hopfield and Hinton received the Nobel Prize in Physics for laying the foundations of neural network research.

## 2.5 What this history teaches

- **Even a good idea has to meet its time.** The core ideas of neural networks appeared between the 1940s and 1980s, but showed their power only once data and computing power were available.
- **Expectation and disappointment repeat.** Inflated promises bring disappointment, and disappointment freezes research. Today's expectations of AI deserve to be looked at calmly with the same eyes.
- **From writing the rules to having them learned.** Through two winters, the center of AI moved from "people writing in knowledge" to "learning from data".

## Summary

- In 1969 *Perceptrons* showed the limits of a single layer, and with no way to train several layers **the first winter** came.
- **Expert systems** in the 1980s exposed the limits of having people write in the rules, and **the second winter** came.
- **Backpropagation** passes the error backwards to adjust the weights of many layers.
- In 2012, with **data, computing power, and algorithms** in place together, neural networks were revived as deep learning.

## References

- Minsky, M., & Papert, S. (1969). *Perceptrons: An introduction to computational geometry*. MIT Press.
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323, 533–536.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems*, 25.

Next: [3. Memorizing and generalizing](./generalization)
