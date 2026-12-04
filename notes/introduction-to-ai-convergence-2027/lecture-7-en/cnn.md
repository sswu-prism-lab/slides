# 2. From Visual Cortex to Convolutional Networks

> 🌐 [한국어판](../lecture-7/cnn)

Section 1 summarized four principles of how the brain sees. This section looks at the convolutional neural network, a network built by carrying those principles over directly. The AlexNet of 2012 that we met in Week 6 has exactly this structure.

## 2.1 A design modeled on the brain

- In 1980 Kunihiko Fukushima in Japan built a network called the **Neocognitron**, modeled directly on the findings of Hubel and Wiesel. It alternated layers corresponding to simple cells with layers corresponding to complex cells.
- From the late 1980s Yann LeCun combined this structure with the **backpropagation** of Week 6. The filters were no longer designed by people but **learned from data**. This network was put to real use reading handwritten postal codes and the digits on checks.
- Networks of this family are called **convolutional neural networks (CNNs)**.

## 2.2 Filters: looking for a pattern in a small region

- To a computer an image is **a table of numbers**. Each cell gives the brightness of one point.
- A **filter** (also called a **kernel**) is a small table of numbers, usually about 3×3.
- Lay the filter over one region of the image, **multiply the numbers in matching positions, and add everything up.** A large result means "the pattern this filter looks for is present in that region".
- This is the neuron of Week 3: multiply the inputs (a small region of the image) by the weights (the filter) and add. A filter is **a neuron with a narrow receptive field**.

An example of a filter that looks for vertical edges:

$$
\text{filter}=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

- The left column is $+1$ and the right column is $-1$. So this filter gives a large value **where the left is bright and the right is dark**.

::: info ✏️ Think about it 7-2 (4 min)
Apply the vertical-edge filter above to each of the following three regions and find the value. (1 is bright, 0 is dark.)

$$
A=\begin{bmatrix}1&1&0\\1&1&0\\1&1&0\end{bmatrix},\qquad
B=\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix},\qquad
C=\begin{bmatrix}1&1&1\\1&1&1\\0&0&0\end{bmatrix}
$$
:::

::: details Solution
Multiply the numbers in matching positions and add them all. The middle column of the filter is 0, so only the left and right columns matter.

- **A**: left column $1+1+1=3$, right column $-(0+0+0)=0$. The sum is **3**. There is a vertical edge.
- **B**: left column $3$, right column $-(1+1+1)=-3$. The sum is **0**. It is evenly bright, so there is no edge.
- **C**: left column $1+1+0=2$, right column $-(1+1+0)=-2$. The sum is **0**. There is an edge, but it is **horizontal**.

This filter behaves exactly like the simple cell of Think about it 7-1. It responds strongly to an edge of its preferred orientation, and does not respond to even brightness or to an edge of another orientation.
:::

## 2.3 Convolution: the same filter everywhere

- A vertical edge can be anywhere in the image. So **the same filter is applied at every position of the image in turn**, starting at the top left and moving one cell at a time.
- This operation is called **convolution**.
- The result is a new table of numbers. Each cell says "how much of that pattern is at this position".
- It corresponds to the principle "do the same job everywhere" from Section 1.
- There is a big advantage. Because **one filter is shared** rather than having different weights at each position, the number of weights to learn drops greatly.

## 2.4 Playground: sliding a filter

In the playground below you can watch a 3×3 filter (kernel) move over a 6×6 image one cell at a time. Initially the input is set to "Vertical edge" and the kernel to "Vertical-edge detector".

<Window2dPlay mode="conv" lang="en" />

::: tip Try it
1. Press ▶ and watch the window move. Which part of the input do the large cells of the output correspond to?
2. Change the input pattern to **"Horizontal edge"**. The kernel stays "Vertical-edge detector". What happens to the output?
3. Now change the kernel to **"Horizontal-edge detector"**. How does the output change?
4. Set the input pattern to **"Cross"** and apply the two kernels in turn. Which part of the cross does each kernel find?
:::

- What the experiment shows: one filter finds only **one kind of pattern**. That is why real networks have tens or hundreds of filters in a layer.

## 2.5 Pooling: becoming tolerant of position

- **Pooling** groups nearby cells of the convolution result and **reduces them to one value**. For example, keep only the largest value in each 2×2 block.
- If the pattern moves one cell sideways, the value after pooling hardly changes. This is what the **complex cell** of Section 1 does.
- Since the table gets smaller, a filter in the next layer sees **a wider region** of the original image.

## 2.6 When layers are stacked

Convolution and pooling are repeated and stacked many times.

| Layer | What the filters find | Counterpart in the brain |
| --- | --- | --- |
| First | Edges of various orientations, color borders | Simple cells of the primary visual cortex |
| Middle | Corners, curves, textures | Intermediate visual areas |
| Deep | Parts of objects such as eyes, wheels, fur | Higher visual areas |
| Last | A verdict such as "cat" or "car" | Object recognition |

- The most important point: these filters are **not designed by people.** Train the network on millions of labeled photos and backpropagation finds the numbers in the filters by itself.
- **Take out the first-layer filters of a network trained this way and you find edge detectors of various orientations**, resembling what Hubel and Wiesel found in the cat's brain.
  - Nobody told it to do that. It was only trained to tell photos apart well.
  - It means that brain and machine, solving the same problem, **arrived at similar solutions**.

## 2.7 Similarities and differences

| | Vision in the brain | Convolutional network |
| --- | --- | --- |
| Similarities | Narrow receptive fields, hierarchical processing, starting from edges | The same |
| How it learns | Without labels, by looking and moving | Needs millions of labeled photos |
| Direction of signals | Many signals also come from the top down (expectation affects what is seen) | Flows mainly from the bottom up |
| How it is fooled | Optical illusions | A tiny change invisible to the human eye can flip its verdict |

- A convolutional network was **inspired by** the brain; it is not a **copy** of the brain.

## Summary

- A **convolutional neural network** is a network modeled on the principles of the visual cortex.
- A **filter** is a neuron with a narrow receptive field that looks for one pattern in a small region.
- **Convolution** applies the same filter at every position of the image; **pooling** makes the result less sensitive to position.
- Stacking layers finds features **hierarchically**, from edges up to objects.
- Filters are **learned from data**, and the learned first layer comes to resemble cells of the visual cortex.

## References

- Fukushima, K. (1980). Neocognitron: A self-organizing neural network model for a mechanism of pattern recognition unaffected by shift in position. *Biological Cybernetics*, 36, 193–202.
- LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86(11), 2278–2324.

Next: [3. Language: the meaning of words as numbers](./language)
