# 1. The Seeing Brain

> 🌐 [한국어판](../lecture-7/vision)

Open your eyes and the world is simply there. It is so easy that nothing seems to be happening. But as we saw in Week 1, what is easy for people was the hardest thing for machines. This section looks at how the brain manages to see.

## 1.1 The eye is not a camera

- The **retina** at the back of the eye has more than 100 million cells that take in light. They turn the brightness and color of light into nerve signals.
- Up to here it resembles a camera. But what falls on the retina is only **dots of light**. There is no information there saying "cup" or "my friend's face".
- The same cup produces completely different patterns on the retina depending on viewing angle, distance, and lighting. Yet we know it is the same cup.
- **Seeing** is **a computation that works out objects** from dots of light. This computation happens not in the eye but in the brain.

## 1.2 The route visual information takes

| Step | Where | What it does |
| :---: | --- | --- |
| 1 | Retina | Turns light into nerve signals |
| 2 | Relay station in the thalamus | Passes the signal on to the cerebrum |
| 3 | Primary visual cortex (V1) | Finds **lines and edges** with an orientation |
| 4 | Subsequent visual areas | Combine lines to find **corners, curves, textures** |
| 5 | Higher areas | Recognize **objects and faces** |

- The primary **visual cortex** is at the back of the head.
- The signal passes through several stages from back to front, and each stage works out something a little more complex.

## 1.3 The discovery of Hubel and Wiesel

- In the late 1950s David Hubel and Torsten Wiesel inserted a fine electrode into the primary visual cortex of a cat and recorded what each individual neuron responded to.
- At first they shone dots on a screen, but the neurons hardly responded.
- One day, as they were changing a slide, a neuron suddenly fired vigorously. What it responded to was not a dot but **the shadow of a line cast by the edge of the slide**.
- What the experiments that followed revealed
  - A V1 neuron sees only a very small region of the visual field. This region is the neuron's **receptive field**.
  - Each neuron responds most strongly to **a line of a particular orientation**. There are separate neurons for vertical lines, for slanted lines, and so on.

| Type | Responds to | Property |
| --- | --- | --- |
| **Simple cell** | A line of a particular orientation at **a fixed position** in the receptive field | The response drops if the line moves even slightly sideways |
| **Complex cell** | A line of a particular orientation **anywhere** in the receptive field | Keeps responding when the position shifts a little |

- They proposed that a complex cell is formed by **pooling** the outputs of several simple cells. Group simple cells that prefer the same orientation but sit at slightly different positions, and you get a cell less sensitive to position.
- For this work they received the Nobel Prize in 1981.

::: info ✏️ Think about it 7-1 (3 min)
A simple cell responds most strongly to vertical lines. The following stimuli are shown in its receptive field one after another. Rank them from strongest to weakest response.

(a) A vertical line in the middle of the receptive field
(b) A horizontal line in the middle of the receptive field
(c) Bright light covering the whole receptive field evenly
(d) A slightly tilted line in the middle of the receptive field
:::

::: details Solution
**(a) > (d) > (b) ≈ (c)**.

- (a) A line of the preferred orientation at the right position gives the strongest response.
- (d) The orientation is slightly off, so the response is smaller. The greater the tilt, the smaller it gets.
- (b) The orientation is completely different, so there is almost no response.
- (c) This is the most surprising one. The most light is coming in, yet there is almost no response. The cell responds not to "brightness" but to **the orientation of a border between light and dark**. Evenly bright light has no border.

The visual cortex looks not for brightness itself but for **change**, that is, edges. The outlines of objects are made of edges.
:::

## 1.4 Hierarchical processing: from lines to faces

- Moving to areas beyond V1, receptive fields get **wider** and preferred stimuli get **more complex.**

| Stage | What neurons respond to | Receptive field |
| --- | --- | --- |
| Early | Oriented lines, edges | Very narrow |
| Middle | Corners, curves, simple textures | Medium |
| Late | Parts of objects, faces, hands | Wide |

- Neurons at a higher stage are built by **combining** the outputs of neurons at the stage below. Lines make corners, corners make shapes, shapes make objects.
- This is called **hierarchical processing**.
- At the higher stages there is a region that responds especially strongly to faces. When it is damaged, a person still sees eyes, nose, and mouth but **can no longer tell whose face it is**.

::: tip Intuition
Think of reading. Strokes make letters, letters make words. You are not aware of each stroke when recognizing a word, but underneath, the building-up from strokes is taking place. The visual cortex does this for every object.
:::

## 1.5 The blueprint this discovery left

The discovery of Hubel and Wiesel gave four principles to people trying to build "machines that see".

| Principle | In the brain | The name we meet in the next section |
| --- | --- | --- |
| **Look narrowly** | One neuron sees only a small region of the visual field | Filter |
| **Do the same job everywhere** | There are neurons looking for vertical lines at every position of the visual field | Convolution |
| **Be tolerant of position** | A complex cell responds even when the position shifts a little | Pooling |
| **Stack** | Combine simple features into complex ones | Many layers |

## Summary

- **Seeing** is **a computation** that works out objects from dots of light, and it happens in the brain.
- Neurons in the primary visual cortex respond to **lines of a particular orientation** within a narrow **receptive field**.
- A **simple cell** responds to a line at a fixed position; a **complex cell** responds even when the position shifts a little.
- Visual processing is **hierarchical**: it builds up from lines to shapes and from shapes to objects.

## References

- Hubel, D. H., & Wiesel, T. N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *The Journal of Physiology*, 160(1), 106–154.

Next: [2. From visual cortex to convolutional networks](./cnn)
