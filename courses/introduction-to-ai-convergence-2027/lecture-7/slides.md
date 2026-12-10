---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 7
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-7-ko/
---

<style>
.dark .slidev-page,
.dark .slidev-layout,
.dark .slide-container,
.dark #slide-content,
.dark .slidev-nav-go-container {
  background: #000000 !important;
}
</style>

<div class="absolute top-0 left-0 right-0 border-t border-gray-300"></div>

<div class="absolute top-4 left-6 flex items-center gap-3">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo.png" class="dark:hidden" style="height: 4rem;" />
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo_dark.png" class="hidden dark:block" style="height: 4rem;" />
</div>

<div class="h-full flex flex-col items-center justify-center text-center px-10" style="padding-top: 4rem;">
  <h1 style="color:#5c60a8; font-size: 3rem; font-weight: bold; margin: 0rem;">Introduction to AI Convergence</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 07: Vision and Language</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">Wonjun Ko, Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">Assistant Professor</p>
    <p style="margin: 0;">Department of AI Convergence</p>
    <p style="margin: 0;">Sungshin Women's University</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">Spring 2027</p>
</div>

---
layout: prism
heading: Course Schedule
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">What Is AI?</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">Using AI Well at University</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">Brain and Computer</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">The Evolution of Intelligence</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">How the Brain Learns</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">How Machines Learn</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span class="text-gray-900 dark:text-gray-100">Vision and Language</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">Midterm Exam</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">Large Language Models</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">Building with AI</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">Open Models and the Ecosystem</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">Limits and Responsibility</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">AI Convergence in Practice</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">Team Project Presentations I</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">Team Project Presentations II</span></p>
  </div>
</div>

---
layout: prism
heading: "This Week: Two Sessions"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session A</span> <span style="color:#9aa0a6;">(Tue, 75 min, lecture)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">The Seeing Brain</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">From Visual Cortex to Convolutional Networks</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Language: The Meaning of Words as Numbers</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Multimodal Tools</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Reading images</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Making a concept picture</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Speech recognition; real vs. generated</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 6
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The <span class="hl">perceptron</span> adjusts its own weights by the error. One straight line cannot learn XOR.

- <span class="hl">Backpropagation</span> made it possible to train several layers. In 2012 data, computing power, and algorithms came together: <span class="hl">AlexNet</span> and deep learning.

- The goal is <span class="hl">generalization</span>. A model is a mirror of its data.

- This week: AlexNet was a network that <span class="hl">sees</span>. Where did its design come from? And how can a network handle <span class="hl">words</span>?

---
layout: prism
heading: Today's Questions
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- How does the brain recognize <span class="hl">objects</span> from the dots of light that enter the eye?

- If we carry the brain's way of seeing over to a machine, what shape does it take?

- Can the <span class="hl">meaning</span> of a word be expressed in numbers?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">The Seeing Brain</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The eye is not a camera</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The discovery of Hubel and Wiesel</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Hierarchical processing: from lines to faces</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">From Visual Cortex to Convolutional Networks</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Language: The Meaning of Words as Numbers</span></p>
  </div>

</div>

---
layout: prism
heading: The Eye Is Not a Camera
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The <span class="hl">retina</span> has more than 100 million cells that take in light. But what falls on it is only <span class="hl">dots of light</span>. Nothing there says "cup" or "my friend's face".

- <span class="hl">Seeing</span> is <span class="hl">a computation that works out objects</span> from dots of light. It happens not in the eye but in the brain.

<div style="margin: 0.5rem auto 0 auto; width: 84%; font-size: 0.8em;">

| Step | Where | What it does |
|:---:|---|---|
| 1 | Retina | Turns light into nerve signals |
| 2 | Relay station in the thalamus | Passes the signal on to the cerebrum |
| 3 | Primary visual cortex (V1) | Finds **lines and edges** with an orientation |
| 4 | Subsequent visual areas | Combine lines to find **corners, curves, textures** |
| 5 | Higher areas | Recognize **objects and faces** |

</div>

- The signal passes through several stages, and each stage works out something a little more complex.

</div>

---
layout: prism
heading: The Discovery of Hubel and Wiesel
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- In the late 1950s Hubel and Wiesel recorded single neurons in the primary visual cortex of a cat.
  - Dots on a screen hardly made the neurons respond. A neuron fired vigorously at <span class="hl">the shadow of a line</span> cast by the edge of a slide.

- A V1 neuron sees only a very small region of the visual field, its <span class="hl">receptive field</span>, and responds most strongly to <span class="hl">a line of a particular orientation</span>.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Type | Responds to | Property |
|---|---|---|
| **Simple cell** | A line of a particular orientation at **a fixed position** in the receptive field | The response drops if the line moves even slightly sideways |
| **Complex cell** | A line of a particular orientation **anywhere** in the receptive field | Keeps responding when the position shifts a little |

</div>

- A complex cell is formed by <span class="hl">pooling</span> the outputs of several simple cells. (Nobel Prize 1981)

</div>

---
layout: prism
heading: "Exercise: A Simple Cell"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A simple cell responds most strongly to <span class="hl">vertical lines</span>. The following stimuli are shown in its receptive field one after another.

- Rank them from <span class="hl">strongest to weakest</span> response.
  - (a) A vertical line in the middle of the receptive field
  - (b) A horizontal line in the middle of the receptive field
  - (c&#41; Bright light covering the whole receptive field evenly
  - (d) A slightly tilted line in the middle of the receptive field

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: A Simple Cell"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">(a) > (d) > (b) ≈ (c&#41;</span>

- (a) A line of the preferred orientation at the right position gives the strongest response.

- (d) The orientation is slightly off, so the response is smaller. (b) The orientation is completely different, so there is almost no response.

- (c&#41; The most surprising one. The most light is coming in, yet there is almost no response. The cell responds not to "brightness" but to <span class="hl">the orientation of a border between light and dark</span>.

- The visual cortex looks not for brightness itself but for <span class="hl">change</span>, that is, edges. The outlines of objects are made of edges.

---
layout: prism
heading: "From Lines to Faces"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Beyond V1, receptive fields get <span class="hl">wider</span> and preferred stimuli get <span class="hl">more complex</span>. Higher neurons are built by <span class="hl">combining</span> the outputs of the stage below: <span class="hl">hierarchical processing</span>.

<div style="margin: 0.4rem auto 0 auto; width: 70%; font-size: 0.8em;">

| Stage | What neurons respond to | Receptive field |
|---|---|---|
| Early | Oriented lines, edges | Very narrow |
| Middle | Corners, curves, simple textures | Medium |
| Late | Parts of objects, faces, hands | Wide |

</div>

- The blueprint this discovery left for "machines that see":

<div style="margin: 0.4rem auto 0 auto; width: 92%; font-size: 0.8em;">

| Principle | In the brain | Name in the next section |
|---|---|---|
| **Look narrowly** | One neuron sees only a small region of the visual field | Filter |
| **Do the same job everywhere** | Neurons looking for vertical lines exist at every position | Convolution |
| **Be tolerant of position** | A complex cell responds even when the position shifts a little | Pooling |
| **Stack** | Combine simple features into complex ones | Many layers |

</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The Seeing Brain</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">From Visual Cortex to Convolutional Networks</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Filters and convolution</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Pooling and stacking layers</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Similarities and differences</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Language: The Meaning of Words as Numbers</span></p>
  </div>

</div>

---
layout: prism
heading: "Filters: Patterns in a Small Region"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Fukushima's <span class="hl">Neocognitron</span> (1980) was modeled on Hubel and Wiesel. LeCun combined it with backpropagation: filters are <span class="hl">learned from data</span>. These are <span class="hl">convolutional neural networks (CNNs)</span>.

- To a computer an image is <span class="hl">a table of numbers</span>. A <span class="hl">filter</span> (kernel) is a small table of numbers, usually about 3×3.

- Lay the filter over one region, <span class="hl">multiply the numbers in matching positions, and add everything up</span>. A large result means the pattern is present there.

$$
\text{vertical-edge filter}=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

- It gives a large value where the left is bright and the right is dark. A filter is the neuron of Week 3 <span class="hl">with a narrow receptive field</span>.

</div>

---
layout: prism
heading: "Exercise: Applying a Filter"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Apply the vertical-edge filter to each of the three regions and find the value. (1 is bright, 0 is dark.)

$$
\text{filter}=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

$$
A=\begin{bmatrix}1&1&0\\1&1&0\\1&1&0\end{bmatrix},\qquad
B=\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix},\qquad
C=\begin{bmatrix}1&1&1\\1&1&1\\0&0&0\end{bmatrix}
$$

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Applying a Filter"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Multiply the numbers in matching positions and add them all. The middle column of the filter is 0, so only the left and right columns matter.

- <span class="hl">A</span>: left column $1+1+1=3$, right column $-(0+0+0)=0$. The sum is <span class="hl">3</span>. There is a vertical edge.

- <span class="hl">B</span>: left column $3$, right column $-(1+1+1)=-3$. The sum is <span class="hl">0</span>. It is evenly bright, so there is no edge.

- <span class="hl">C</span>: left column $1+1+0=2$, right column $-(1+1+0)=-2$. The sum is <span class="hl">0</span>. There is an edge, but it is horizontal.

- This filter behaves exactly like the <span class="hl">simple cell</span>: it responds strongly to an edge of its preferred orientation, and not to even brightness or to an edge of another orientation.

</div>

---
layout: prism
heading: "Convolution: The Same Filter Everywhere"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A vertical edge can be anywhere in the image. So <span class="hl">the same filter is applied at every position in turn</span>, starting at the top left and moving one cell at a time.

- This operation is <span class="hl">convolution</span>. The result is a new table of numbers: each cell says "how much of that pattern is at this position".

- It corresponds to the principle "do the same job everywhere".

- A big advantage: because <span class="hl">one filter is shared</span> rather than having different weights at each position, the number of weights to learn drops greatly.

- One filter finds only <span class="hl">one kind of pattern</span>. That is why real networks have tens or hundreds of filters in a layer.

---
layout: prism
heading: "Playground: Sliding a Filter"
---

<NotesPg :zoom="0.72"><Window2dPlay mode="conv" lang="en" /></NotesPg>

---
layout: prism
heading: Pooling and Stacking Layers
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Pooling</span> groups nearby cells of the convolution result and reduces them to one value, for example the largest in each 2×2 block.
  - If the pattern moves one cell sideways, the value hardly changes. This is what the <span class="hl">complex cell</span> does.

<div style="margin: 0.5rem auto 0 auto; width: 90%; font-size: 0.8em;">

| Layer | What the filters find | Counterpart in the brain |
|---|---|---|
| First | Edges of various orientations, color borders | Simple cells of the primary visual cortex |
| Middle | Corners, curves, textures | Intermediate visual areas |
| Deep | Parts of objects such as eyes, wheels, fur | Higher visual areas |
| Last | A verdict such as "cat" or "car" | Object recognition |

</div>

- These filters are <span class="hl">not designed by people</span>. Train on millions of labeled photos and backpropagation finds the numbers.

- The learned first-layer filters turn out to be <span class="hl">edge detectors</span>, resembling what Hubel and Wiesel found. Brain and machine, solving the same problem, arrived at similar solutions.

</div>

---
layout: prism
heading: Similarities and Differences
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.82em;">

| | Vision in the brain | Convolutional network |
|---|---|---|
| Similarities | Narrow receptive fields, hierarchical processing, starting from edges | The same |
| How it learns | Without labels, by looking and moving | Needs millions of labeled photos |
| Direction of signals | Many signals also come from the top down (expectation affects what is seen) | Flows mainly from the bottom up |
| How it is fooled | Optical illusions | A tiny change invisible to the human eye can flip its verdict |

</div>

- A convolutional network was <span class="hl">inspired by</span> the brain; it is not a <span class="hl">copy</span> of the brain.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The Seeing Brain</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">From Visual Cortex to Convolutional Networks</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Language: The Meaning of Words as Numbers</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Language in the brain</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The distributional hypothesis and word vectors</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">From words to sentences</span></p>
  </div>

</div>

---
layout: prism
heading: Language in the Brain
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A neural network can handle only numbers. An image was a table of numbers from the start; a word is not.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Discovery | Damaged area | Symptoms |
|---|---|---|
| Broca, 1861 | Lower rear part of the left frontal lobe | **Understands** speech but cannot **speak** fluently |
| Wernicke, 1874 | Upper rear part of the left temporal lobe | **Speaks** fluently but without sense, and cannot **understand** speech |

</div>

- <span class="hl">Producing</span> and <span class="hl">understanding</span> speech depend more heavily on different areas, mainly on the left side of the brain.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| | As symbols | As numbers |
|---|---|---|
| Method | People write in a dictionary and rules | The machine learns from vast text **how words are used** |
| Strength | Precise and explainable | People do not have to write everything by hand |
| Weakness | All the world's knowledge cannot be written in | Hard to explain why the values came out as they did |

</div>

</div>

---
layout: prism
heading: "Exercise: A Made-Up Word"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The same made-up word, <span class="hl">"tuba-tea"</span>, fills the blank in each sentence.
  - "Every morning I drink a cup of warm **tuba-tea**."
  - "Would you like sugar or milk in your **tuba-tea**?"
  - "This café is famous for the aroma of its **tuba-tea**."

- What is "tuba-tea" similar to?

- Why can you guess that <span class="hl">without looking in a dictionary</span>?

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: A Made-Up Word"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- You can guess that "tuba-tea" is <span class="hl">a drink similar to coffee or tea</span>.

- You can tell because of <span class="hl">the words that appear with it</span>: "warm", "a cup of", "drink", "sugar", "milk", "café", "aroma". It sits in the same places where coffee or tea would be used.

- This is how we learned the meaning of most words. Nobody learned to speak as a child by looking words up in a dictionary.

- The <span class="hl">distributional hypothesis</span>: <span class="hl">words that appear in similar contexts have similar meanings.</span>

- So there is no need to define the meaning of a word separately. Just count which words it appears with. And that is a number.

---
layout: prism
heading: "Word Vectors: Meaning as Position"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Each word is represented by <span class="hl">a set of several numbers</span>: a <span class="hl">word vector</span> or <span class="hl">embedding</span>.

- Two numbers are a point on a map. With hundreds of numbers the idea is the same: one word becomes <span class="hl">one point</span> in a very large space.

- The positions are set <span class="hl">by learning</span>. As vast amounts of text are read, positions are adjusted little by little so that words appearing in similar contexts end up close to each other.

- As a result, <span class="hl">words with similar meanings sit close together</span> and words with different meanings sit far apart.

- <span class="hl">Closeness</span> stands for similarity of meaning. <span class="hl">Direction</span> stands for a relation: "from man to woman" is the same direction as "from king to queen".

---
layout: prism
heading: "Playground: A Map of Words"
---

<NotesPg :zoom="0.75"><WordMapPlay lang="en" /></NotesPg>

---
layout: prism
heading: From Words to Sentences
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Nobody taught the vectors that "king and queen differ in gender". The model was only trained <span class="hl">to guess the next word</span>, and this structure arose by itself.

- Caution: word vectors are learned from text, so <span class="hl">they also learn the prejudices in the text</span>. "If the data is skewed, the model is skewed" (Week 6), showing up in language.

- A limit: each word is one fixed point, so vectors cannot capture <span class="hl">meaning that changes with context</span> ("river bank" vs. "bank account").

- In 2017 the <span class="hl">transformer</span> was published: the words of a sentence consult one another and adjust their vectors to fit the context. Today's conversational AI is this architecture made very large. (Week 9)

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.78em;">

| | A person | A large language model |
|---|---|---|
| Language needed to learn | What is heard over a few years of childhood | More text than a person could read in a lifetime |
| Link between words and the world | Knows "hot" from having been burned | Knows "hot" from which words appear with it |

</div>

</div>

---
layout: prism
heading: Closing Part 2
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 96%; font-size: 0.84em;">

| Week | In one line |
|:---:|---|
| 3 | A neuron adds, compares, and sends. Connect neurons and anything can be computed |
| 4 | The brain arose to choose actions in a changing world, and that is why it learns |
| 5 | To learn is for synapses to change, and to adjust by the amount you were wrong |
| 6 | Machines learn by the same principle. Once data and computing power were in place, the principle showed its power |
| 7 | In both seeing and speaking, ideas taken from the brain became the design of the machine |

</div>

- <span class="hl">Midterm exam</span>: Tuesday, April 20, 09:00–10:00, in the classroom. Coverage: all of Part 2 (lecture notes for Weeks 3–7).

- How to prepare: redo the "Summary" and "Think about it" items of each section <span class="hl">without AI</span>. Giving the lecture notes to an AI and having it quiz you (Week 3 lab) also works well.

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">Seeing</span> is a computation that works out objects from dots of light. V1 neurons respond to <span class="hl">lines of a particular orientation</span> within a narrow <span class="hl">receptive field</span>; processing is <span class="hl">hierarchical</span>.

- A <span class="hl">convolutional neural network</span> carries these principles over: a <span class="hl">filter</span> looks for one pattern in a small region, <span class="hl">convolution</span> applies it everywhere, <span class="hl">pooling</span> makes the result tolerant of position.

- Filters are <span class="hl">learned from data</span>, and the learned first layer resembles cells of the visual cortex.

- The <span class="hl">distributional hypothesis</span>: words in similar contexts have similar meanings. A <span class="hl">word vector</span> is a point in space: closeness is similarity, direction is a relation.

- Word vectors also learn the prejudices of the text. The <span class="hl">transformer</span>, which handles context, underlies today's conversational AI.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 07 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Multimodal Tools</p>
</div>

---
layout: prism
heading: "Lab: Goals and Schedule"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.15fr 1fr; column-gap: 2rem; align-items: start;">
<div>

- Have AI <span class="hl">read photos and charts</span>, and find out where it does well and where it goes wrong.

- Learn the elements of an <span class="hl">image generation</span> prompt and make a picture that explains a concept.

- Try <span class="hl">speech recognition</span> and look for errors.

- Know and follow the rules on <span class="hl">labeling, copyright, and deepfakes</span>. Work in pairs; Claude and similar tools are recommended. Make only a few images.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 15 min | 1. Reading images |
| 20 min | 2. Making a concept picture |
| 10 min | 3. Speech recognition |
| 15 min | 4. Real vs. generated, setting rules |
| 10 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: "Rules, and Activity 1 (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Always:
  - <span class="hl">Do not upload photos of real people's faces</span> (your own, your friends', celebrities').
  - <span class="hl">Do not generate images or voices that resemble a real person.</span>
  - Do not have the tool copy the style of a particular artist or an existing character.
  - Always label generated images as <span class="hl">made with AI</span>.

- Activity 1: upload three images with no faces: a <span class="hl">photo</span> of the classroom or a desk, a <span class="hl">screenshot</span> of the Section 2 playground, one line of <span class="hl">handwritten notes</span>.
  - "Describe what is in this image." / "How many objects are there? Count them one by one." / "Read out the numbers in this table exactly." / "What does it say?"

- Compare the answers with reality. Where does it go wrong: overall description, number of objects, small letters and digits, left and right?

- Pick one error and discuss why that kind of thing might be easy to get wrong.

</div>

---
layout: prism
heading: "Activity 2: A Concept Picture (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Choose a concept from Weeks 3–7 (the structure of a neuron, exploration and exploitation, prediction error, overfitting, hierarchical visual processing). First sketch the layout <span class="hl">by hand on paper</span>.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Element | It answers | Example |
|---|---|---|
| Subject | What is drawn? | "One neuron: dendrites on the left, the cell body in the middle, a long axon to the right" |
| Layout | How is it arranged? | "Side view, with the signal flowing from left to right" |
| Style | What feel? | "Textbook illustration, simple lines, white background" |
| Exclusions | What to leave out | "No text, no people" |

</div>

- Generate the picture and look for <span class="hl">what is wrong compared with the lecture notes</span>. In scientific illustrations the structure is often wrong.

- Revise the prompt once or twice. Write down what you changed and what changed as a result. Choose the best picture and write down the errors that remain.

<div class="sub-item">

Image generation tools often get text inside the picture wrong. Leave text out of the prompt and add labels yourself afterwards.

</div>

</div>

---
layout: prism
heading: "Activities 3 and 4 (10 + 15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Activity 3: speech recognition</span>
  - Read one paragraph (3–4 sentences) of the lecture notes aloud and have speech recognition transcribe it: once in Korean and once from the English version.
  - Compare the transcript with the original and mark the words that are wrong. Which words went wrong? (Technical terms, names of people, places where English and Korean mix)

- <span class="hl">Activity 4: telling real from generated</span>
  - Swap the pictures from Activity 2 with another pair. Are there traces that show the picture was made by AI?
  - If traces are hard to find, what does that mean? Why should images made with AI be labeled? Why is it a problem to imitate a real person's face or voice? What about the rights of the people who made the pictures used for training?
  - As a pair, decide on <span class="hl">three rules</span> to follow when using generated images in the team project.

</div>

---
layout: prism
heading: What to Submit
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- One submission per pair, at most one A4 page.
  - <span class="hl">One concept picture</span> (labeled as made with AI)
  - <span class="hl">Record of the process</span>: the prompts used, what you revised, the errors remaining in the picture
  - <span class="hl">One error found in reading images</span>
  - <span class="hl">The three rules your pair decided on</span>
  - <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - What does AI read well in an image, and what does it often get wrong?
  - Which element of the prompt helped most in getting the picture you wanted?
  - May the picture you made go straight into presentation slides? If so, what must be written alongside it?

</div>

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: in both <span class="hl">seeing</span> and <span class="hl">speaking</span>, ideas taken from the brain became the design of the machine. Filters and word vectors are <span class="hl">learned from data</span>.

- In the lab you had AI read images, made a concept picture, tried speech recognition, and set rules for generated content.

- <span class="hl">Next week (W08)</span>: midterm exam, Tuesday, April 20, 09:00–10:00, in the classroom. Coverage: lecture notes for Weeks 3–7.

- <span class="hl">After the midterm (W09)</span>: Large language models
  - Part 3 builds on Part 2 to understand today's AI and use it ourselves.

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
