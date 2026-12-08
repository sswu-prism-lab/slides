---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 13
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-13-ko/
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
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">Artificial Intelligence</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 13: Deep Learning in Practice and Reinforcement Learning</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">Intro and Intelligent Agents</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">Solving Problems by Searching</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">Local Search and Games</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">Game Search and CSPs</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">CSPs and Propositional Logic</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">Inference, First-Order Logic</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">Planning and Uncertainty</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">Midterm Exam</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">Bayesian Networks</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">Temporal Models, Decisions</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">Learning from Examples</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">k-NN, SVM, Neural Networks</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">Deep &amp; Reinforcement Learning</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">Language, Vision, and AI Ethics</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">Final Exam</span></p>
  </div>
</div>

---
layout: prism
heading: "This Week: Two Sessions"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session A</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Convolutional Networks</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Generalization</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Recurrent Networks</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Learning from Rewards</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Passive Reinforcement Learning</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Active Reinforcement Learning</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Convolutional Networks</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Convolution and Kernels</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Pooling and Architecture</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Generalization</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Recurrent Networks</span></p>
  </div>

</div>

---
layout: prism
heading: Why Convolution?
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.83em;">

- Last week's networks were fully connected: every unit sees every input. For images this fails in two ways.
  - Too many weights: a 1,000 × 1,000 color image has 3 million inputs. One hidden layer of 1,000 units would need 3 billion weights.
  - No use of structure: nearby pixels belong together, and a cat is a cat wherever it is in the picture. A fully connected layer would have to learn this again for every position.

- A <span class="hl">convolutional neural network</span> (CNN) builds both facts into the architecture.
  - <span class="hl">Local connections</span>: a unit looks only at a small window of the layer before.
  - <span class="hl">Weight sharing</span>: all units of a layer use the same weights, at different positions. This small set of weights is a <span class="hl">kernel</span> (or filter).

- A <span class="hl">convolution</span> slides the kernel over the input and writes down the weighted sum at every position. Example in one dimension, with the kernel $(-1, 0, 1)$:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| Input | 1 | 1 | 2 | 5 | 6 | 6 | 2 |
|---|---|---|---|---|---|---|---|
| Output | | 1 | 4 | 4 | 1 | −4 | |

</div>

- The output is large where the input rises and negative where it falls: this kernel detects <span class="hl">edges</span>. The kernel is not designed by hand. Its weights are learned by backpropagation.

</div>

---
layout: prism
heading: Convolution in Two Dimensions
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.857em;">

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- For images the kernel is a small square that slides in two directions. The result is a <span class="hl">feature map</span>. Right: a 2 × 2 kernel that responds where the left side is dark and the right side is bright.

- The size of the output, for an input of width $n$ and a kernel of width $k$:

$$\text{output width} = \frac{n - k + 2p}{s} + 1$$

  - <span class="hl">Stride</span> $s$: how far the kernel moves at a time. <span class="hl">Padding</span> $p$: the border of zeros around the input.

- A layer has many kernels, each with its own feature map (a <span class="hl">channel</span>). The number of weights <span class="hl">does not depend on the image size</span>: $k \cdot k \cdot c_{in} \cdot c_{out} + c_{out}$.
  - 8 kernels of size 3 × 3 on a gray image: 80 weights. A 28 × 28 image fully connected to 100 units: 78,500.

</div>
<div>

<svg viewBox="0 0 330 150" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="6" y="24" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="24" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="50" y="24" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="72" y="24" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="24" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="46" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="46" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="50" y="46" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="72" y="46" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="46" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="68" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="68" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="50" y="68" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="72" y="68" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="68" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="90" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="50" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="72" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="112" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="50" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="72" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="50" y="24" width="44" height="44" style="fill: none; stroke: #c2410c; stroke-width: 2.4;"/>
  <text x="61" y="16" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">image</text>
  <rect x="136" y="46" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="148.0" y="62.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">−1</text>
  <rect x="160" y="46" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="172.0" y="62.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="136" y="70" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="148.0" y="86.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">−1</text>
  <rect x="160" y="70" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="172.0" y="86.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <text x="160" y="38" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">kernel</text>
  <text x="124" y="74" text-anchor="middle" style="font-size: 14px; fill: currentColor;">∗</text><text x="198" y="74" text-anchor="middle" style="font-size: 14px; fill: currentColor;">=</text>
  <rect x="214" y="30" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="240" y="30" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="266" y="30" width="26" height="26" style="fill: rgba(75,160,143,0.72); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">2</text>
  <rect x="292" y="30" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="214" y="56" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="240" y="56" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="266" y="56" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="292" y="56" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="214" y="82" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="240" y="82" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="266" y="82" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="292" y="82" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="214" y="108" width="26" height="26" style="fill: rgba(75,160,143,0.72); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">2</text>
  <rect x="240" y="108" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="266" y="108" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="292" y="108" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="266" y="30" width="26" height="26" style="fill: none; stroke: #c2410c; stroke-width: 2.4;"/>
  <text x="266" y="22" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">feature map</text>
  <text x="165" y="146" text-anchor="middle" style="font-size: 10.5px; fill: #c2410c;">−0 + 1 − 0 + 1 = 2</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Pooling and the Architecture of a CNN
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.937em;">

- <span class="hl">Pooling</span> shrinks a feature map. <span class="hl">Max pooling</span> keeps only the largest value of every 2 × 2 block.
  - The width and height are halved, and the output hardly changes when a feature moves by a pixel.

- A typical CNN stacks (convolution + ReLU, pooling) several times and ends with fully connected layers and a softmax. Example: classifying 28 × 28 handwritten digits into 10 classes.

<svg viewBox="0 0 640 112" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="8" y="18.0" width="88" height="64" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="52.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">image</text>
  <text x="52.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">28 × 28 × 1</text>
  <path d="M98 50 L113 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="115" y="20.0" width="88" height="60" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/>
  <text x="159.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">conv + ReLU</text>
  <text x="159.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">26 × 26 × 8</text>
  <path d="M205 50 L220 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="222" y="27.0" width="88" height="46" rx="6" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="266.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">pooling</text>
  <text x="266.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">13 × 13 × 8</text>
  <path d="M312 50 L327 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="329" y="30.0" width="88" height="40" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/>
  <text x="373.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">conv + ReLU</text>
  <text x="373.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">11 × 11 × 16</text>
  <path d="M419 50 L434 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="436" y="36.0" width="88" height="28" rx="6" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="480.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">pooling</text>
  <text x="480.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">5 × 5 × 16</text>
  <path d="M526 50 L541 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="543" y="23.0" width="88" height="54" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="587.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">fully connected</text>
  <text x="587.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">400 → 10</text>
</svg>

- With depth, one unit sees a larger region of the original image (its <span class="hl">receptive field</span>).
  - Early layers: edges, colors, textures. Middle layers: corners, patterns, parts. Late layers: parts of objects and whole objects, such as eyes, wheels, faces.
  - This <span class="hl">hierarchy of features</span> is not set by a person. It is learned from the data.

</div>

---
layout: prism
heading: "Exercise: Convolution by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.955em;">

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- A 5 × 5 image (0 = dark, 1 = bright) and a 2 × 2 kernel. The stride is 1, and there is no padding.

- (a) What is the size of the feature map?

- (b) Compute the feature map. In every window, multiply the left column by −1 and the right column by 1, and add.

- &#40;c&#41; Apply ReLU and then 2 × 2 max pooling (stride 2).

- (d) How many weights does this convolutional layer have, with the bias? How many would a fully connected layer from 25 inputs to 16 outputs have?

- (e) What in the image does this kernel respond to?

</div>
<div>

<div style="display: flex; gap: 1.2rem; justify-content: center; align-items: center; font-size: 0.8em;">
<div>

|   |   |   |   |   |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |

</div>
<div>

|   |   |
|---|---|
| −1 | 1 |
| −1 | 1 |

</div>
</div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Convolution by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.975em;">

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- (a) $(5 - 2 + 0) / 1 + 1 = 4$, so it is 4 × 4.

- (b) The left table. For example, the window of the third entry in the top row is $\begin{smallmatrix} 0 & 1 \\ 0 & 1 \end{smallmatrix}$, so $-0 + 1 - 0 + 1 = 2$.

- &#40;c&#41; There are no negative values, so ReLU changes nothing. The pooled result is the right table.

- (d) The convolutional layer: 4 weights and 1 bias, <span class="hl">5</span> in all. The fully connected layer: $25 \times 16 + 16 =$ <span class="hl">416</span>.

- (e) It responds where the left side is dark and the right side is bright: a vertical edge. The nonzero values of the feature map lie along the diagonal where the bright region of the image begins. Where the brightness is constant, −1 and 1 cancel and the response is 0.

</div>
<div>

<div style="display: flex; gap: 1.4rem; justify-content: center; align-items: center; font-size: 0.8em;">
<div>

|   |   |   |   |
|---|---|---|---|
| 0 | 0 | 2 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 |
| 2 | 0 | 0 | 0 |

</div>
<div>

|   |   |
|---|---|
| 1 | 2 |
| 2 | 0 |

</div>
</div>

</div>
</div>

</div>

---
layout: prism
heading: "Playground: Convolution"
---

<ConvPlayground lang="en" />

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Convolutional Networks</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Generalization</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Why Deep Networks Overfit</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Regularization Techniques</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Recurrent Networks</span></p>
  </div>

</div>

---
layout: prism
heading: Generalization in Deep Networks
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.862em;">

- A deep network has millions of weights and can fit almost any training set perfectly, even one with random labels. The training loss alone says little. What counts is the validation loss.

- Several techniques help a network generalize. They are used together.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.88em;">

| Technique | What it does | Why it helps |
|---|---|---|
| <span class="hl">Weight decay</span> | adds $\lambda \sum_i w_i^2$ to the loss | keeps the weights small (the regularization of W11) |
| <span class="hl">Dropout</span> | switches off a random part of the units at every training step | no unit can rely on particular other units. It acts like an ensemble of many thinned networks |
| <span class="hl">Early stopping</span> | stops training when the validation loss starts to rise | the number of training steps becomes a hyperparameter |
| <span class="hl">Data augmentation</span> | adds changed copies of the examples: shifted, mirrored, cropped, recolored images | more data, and the network learns what does not matter |

</div>

- The best remedy is <span class="hl">more data</span>. When data are scarce, start from a network that was trained on a large data set and adapt it (transfer learning, next week).

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Convolutional Networks</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Generalization</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Recurrent Networks</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Sequences and Hidden State</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Long-Term Memory</span></p>
  </div>

</div>

---
layout: prism
heading: Recurrent Neural Networks
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.84em;">

<div style="display: grid; grid-template-columns: 1.3fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">Sequential data</span> such as sentences and speech have different lengths, and the order matters. A network with a fixed input size does not fit.

- A <span class="hl">recurrent neural network</span> (RNN) reads the inputs one at a time and updates a <span class="hl">hidden state</span> $\mathbf{z}_t$, a summary of what it has read so far.

$$\mathbf{z}_t = g(\mathbf{W}_{z} \mathbf{z}_{t-1} + \mathbf{W}_{x} \mathbf{x}_t), \qquad \hat{\mathbf{y}}_t = g_y(\mathbf{W}_{y} \mathbf{z}_t)$$

- <span class="hl">All time steps use the same weights</span>. Convolution shares weights across positions, and an RNN shares them across time.

- Right: <span class="hl">unrolled</span> in time, an RNN is a deep feedforward network with the same weights in every layer. Backpropagation runs on this graph (backpropagation through time).

</div>
<div>

<svg viewBox="0 0 430 150" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="16" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="40" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z</text>
  <path d="M40 126 L40 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="40" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x</text>
  <path d="M40 56 L40 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="40" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y</text>
  <path d="M64 66 C92 50, 92 96, 66 82" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="94" y="77" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">w</text>
  <text x="128" y="78" text-anchor="middle" style="font-size: 16px; fill: currentColor;">=</text>
  <rect x="161" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="185" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z₁</text>
  <path d="M185 126 L185 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="185" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x₁</text>
  <path d="M185 56 L185 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="185" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y₁</text>
  <path d="M209 73 L244 73" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="227" y="67" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">w</text>
  <rect x="246" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="270" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z₂</text>
  <path d="M270 126 L270 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="270" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x₂</text>
  <path d="M270 56 L270 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="270" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y₂</text>
  <path d="M294 73 L329 73" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="312" y="67" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">w</text>
  <rect x="331" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="355" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z₃</text>
  <path d="M355 126 L355 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="355" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x₃</text>
  <path d="M355 56 L355 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="355" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y₃</text>
  <path d="M379 73 L412 73" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="420" y="77" style="font-size: 15px; fill: currentColor;">…</text>
  <text x="270" y="118" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;"></text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Long-Term Memory
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Can an RNN connect "The <span class="hl">students</span> who took the exam last week ... <span class="hl">were</span> happy" across many words? The gradient must travel back through every time step, and each step multiplies it by about the same factor $w$.

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.88em;">

| Factor per step $w$ | 0.5 | 1.0 | 1.5 |
|---|---|---|---|
| After 20 steps, $w^{20}$ | 0.00000095 | 1 | 3,325 |
| What happens | <span class="hl">vanishing</span> gradient: the past is forgotten | stable | <span class="hl">exploding</span> gradient: training breaks down |

</div>

- <span class="hl">Long short-term memory</span> (LSTM) adds a memory cell that is copied from step to step almost unchanged ($w \approx 1$), and three learned <span class="hl">gates</span>.
  - The forget gate decides what to erase from the cell, the input gate what to write into it, and the output gate what to show to the rest of the network.

- LSTMs were the standard for language and speech until about 2017. They still read strictly in order, one step after another, which is slow and makes very long connections hard.

- Next week: <span class="hl">attention</span> lets every word look at every other word directly. This is the transformer.

</div>

---
layout: prism
heading: "Lab: Convolution, Pooling, and a Recurrent Unit"
---

<div style="font-size: 0.859em;">

<PyRunner>

```python
image = [[0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0]]
kernels = {"vertical edge": [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]],
           "horizontal edge": [[-1, -1, -1], [0, 0, 0], [1, 1, 1]]}
def convolve(img, k):                                       # slide the kernel over the image
    n, m = len(img) - len(k) + 1, len(img[0]) - len(k[0]) + 1
    window = lambda r, c: sum(k[i][j] * img[r + i][c + j] for i in range(len(k)) for j in range(len(k[0])))
    return [[window(r, c) for c in range(m)] for r in range(n)]
relu = lambda fmap: [[max(0, v) for v in row] for row in fmap]
def max_pool(fmap):                                         # the largest value of every 2 x 2 block
    return [[max(fmap[r][c], fmap[r][c + 1], fmap[r + 1][c], fmap[r + 1][c + 1])
             for c in range(0, len(fmap[0]) - 1, 2)] for r in range(0, len(fmap) - 1, 2)]
for name, k in kernels.items():
    fmap = relu(convolve(image, k))
    print(f"{name}: feature map after ReLU")
    for row in fmap:
        print("   ", " ".join(f"{v:2d}" for v in row))
    print("    after 2 x 2 max pooling:", max_pool(fmap))
# how many weights? a 28 x 28 image and 100 hidden units, or 8 kernels of size 3 x 3
print("fully connected layer:", 28 * 28 * 100 + 100, "weights")
print("convolutional layer:  ", 3 * 3 * 8 + 8, "weights")
# a recurrent unit z_t = w * z_(t-1) + x_t remembers an input from the past
for w in (0.5, 1.0, 1.5):
    z, trace = 0.0, []
    for x in [1, 0, 0, 0, 0, 0]:
        z = w * z + x; trace.append(round(z, 3))
    print(f"w = {w}: states {trace}   gradient through 20 steps = w^20 = {w ** 20:.3g}")
```

</PyRunner>

</div>

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.936em;">

- A <span class="hl">convolutional network</span> uses local connections and shared weights. A kernel slides over the input and produces a feature map.

- The number of weights of a convolutional layer does not depend on the image size. <span class="hl">Pooling</span> shrinks the feature maps, and deeper layers see larger regions and more abstract features.

- Deep networks can fit anything, so generalization needs help: a fitting architecture, <span class="hl">weight decay</span>, <span class="hl">dropout</span>, <span class="hl">early stopping</span>, <span class="hl">data augmentation</span>, and above all more data.

- A <span class="hl">recurrent network</span> reads a sequence step by step and keeps a hidden state. It shares its weights across time.

- Over long sequences the gradient vanishes or explodes. <span class="hl">LSTM</span> units keep a memory cell that is controlled by gates.

- In every case the idea is the same: put what we know about the structure of the data into the architecture, and learn the rest.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 13 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Learning from Rewards · Passive Reinforcement Learning · Active Reinforcement Learning</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Learning from Rewards</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Reinforcement Learning Problem</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">With or without a Model</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Passive Reinforcement Learning</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Active Reinforcement Learning</span></p>
  </div>

</div>

---
layout: prism
heading: Learning from Rewards
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- In W10 we solved MDPs by value iteration. There the transition model $P(s' \mid s, a)$ and the reward function were <span class="hl">known</span>.

- In <span class="hl">reinforcement learning</span> the agent knows neither. It can only act and observe the next state and the <span class="hl">reward</span>.
  - Unlike supervised learning, nobody tells it the correct action.
  - The reward can come late. In chess it comes once, at the very end.

- Right: the grid robot of W10. Reward −0.04 per step, 0.8 for the intended direction and 0.1 for each side. Now the robot does not know these numbers. It learns from repeated <span class="hl">episodes</span> (trials from the start to a terminal state).

- Two approaches
  - <span class="hl">Model-based</span>: estimate the transition model and the rewards from experience, and plan with this model (value iteration).
  - <span class="hl">Model-free</span>: skip the model and learn utilities or action values directly. This is today's topic.

</div>
<div>

<svg viewBox="0 0 290 215" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="26" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="26" y="70" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="26" y="8" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="88" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="88" y="70" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="88" y="8" width="62" height="62" style="fill: rgba(220,38,38,0.3); stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="150" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="150" y="70" width="62" height="62" style="fill: rgba(107,114,128,0.55); stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="150" y="8" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="212" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="212" y="70" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="212" y="8" width="62" height="62" style="fill: rgba(75,160,143,0.45); stroke: currentColor; stroke-opacity: 0.45;"/>
  <text x="243.0" y="44.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: currentColor;">+1</text>
  <text x="119.0" y="44.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: currentColor;">−1</text>
  <path d="M70.6 163.0 L105.4 163.0" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M132.6 163.0 L167.4 163.0" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M194.6 163.0 L229.4 163.0" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M243.0 149.4 L243.0 114.6" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M243.0 87.4 L243.0 52.6" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <circle cx="57.0" cy="163.0" r="9" style="fill: #5c60a8;"/>
  <text x="57.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <text x="119.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="181.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
  <text x="243.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="14" y="167.0" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <text x="14" y="105.0" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="14" y="43.0" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Learning from Rewards</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Passive Reinforcement Learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Learning from Complete Episodes</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Temporal-Difference Learning</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Active Reinforcement Learning</span></p>
  </div>

</div>

---
layout: prism
heading: Learning from Complete Episodes
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- <span class="hl">Passive</span> reinforcement learning: the policy $\pi$ is fixed, and the agent learns the utility $U^\pi(s)$ of every state: the policy evaluation of W10 without a model.

- Example: a corridor A → B → C. Reaching the goal gives the reward +10, and every other step gives 0. $\gamma = 0.9$, and the policy is "always go right".

<svg viewBox="0 0 394 64" style="width: 50%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="10" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="41" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">A</text>
  <path d="M74 32 L102 32" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="88" y="24" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">0</text>
  <rect x="106" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="137" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">B</text>
  <path d="M170 32 L198 32" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="184" y="24" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">0</text>
  <rect x="202" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="233" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">C</text>
  <path d="M266 32 L294 32" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="280" y="24" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">+10</text>
  <rect x="298" y="14" width="62" height="36" rx="8" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="329" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">+10</text>
</svg>

- <span class="hl">Direct utility estimation</span>: after an episode ends, record for every visited state the <span class="hl">return</span> that was actually obtained from there to the end. The estimate is the average over many episodes.
  - One episode: the return from C is 10, from B it is $0.9 \times 10 = 9$, and from A it is $0.9^2 \times 10 = 8.1$.
  - With slipping, as for the grid robot, the return differs between episodes, and many must be averaged.

- Two weaknesses
  - Nothing is learned <span class="hl">until the episode ends</span>.
  - It ignores that the utilities of states are tied together by the Bellman equation $U(s) = r + \gamma U(s')$.

</div>

---
layout: prism
heading: Temporal-Difference Learning
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.841em;">

- <span class="hl">Temporal-difference learning</span> (TD) does not wait. After every single step $s \to s'$ with the reward $r$, it updates

$$U(s) \leftarrow U(s) + \alpha \big( r + \gamma\, U(s') - U(s) \big)$$

- The bracket is the <span class="hl">TD error</span>: the estimate after one step of experience, $r + \gamma U(s')$, minus the present estimate $U(s)$. No model $P$ is needed.

- The corridor with $\alpha = 0.5$, all estimates 0 at the start, and three episodes A → B → C → goal:

<div style="margin: 0.3rem auto 0 auto; width: 72%; font-size: 0.88em;">

| | $U(A)$ | $U(B)$ | $U(C)$ |
|---|---|---|---|
| After episode 1 | 0 | 0 | 5 |
| After episode 2 | 0 | 2.25 | 7.5 |
| After episode 3 | 1.01 | 4.5 | 8.75 |
| True value | 8.1 | 9 | 10 |

</div>

- Episode 2: $U(B) \leftarrow 0 + 0.5\,(0 + 0.9 \times 5 - 0) = 2.25$. The estimates build on each other (<span class="hl">bootstrapping</span>), and knowledge about the reward moves back one state per episode.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Learning from Rewards</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Passive Reinforcement Learning</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Active Reinforcement Learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Exploration</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Q-Learning</span></p>
  </div>

</div>

---
layout: prism
heading: Exploration and Q-Learning
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.935em;">

- An <span class="hl">active</span> agent also chooses its actions. Utilities of states are not enough for that: to pick an action from $U$, the agent would need the model. So it learns the value of <span class="hl">actions</span>.

- $Q(s, a)$ is the expected return of doing $a$ in $s$ and acting optimally afterward. Then $U(s) = \max_a Q(s, a)$, and the best action is simply $\arg\max_a Q(s, a)$.

- <span class="hl">Q-learning</span>: after every observed step $(s, a, r, s')$,

$$Q(s, a) \leftarrow Q(s, a) + \alpha \big( r + \gamma \max_{a'} Q(s', a') - Q(s, a) \big)$$

- It is TD learning for action values, and it is <span class="hl">model-free</span>. With enough visits to every state–action pair and a suitably decreasing $\alpha$, it converges to the optimal $Q$.

- <span class="hl">Exploration or exploitation?</span> An agent that always takes the action that looks best now (greedy) may never try the action that is actually best. One that only explores never uses what it has learned.
  - <span class="hl">$\varepsilon$-greedy</span>: with probability $\varepsilon$ take a random action, otherwise the greedy one. $\varepsilon$ is often lowered over time.

</div>

---
layout: prism
heading: "Exercise: Q-Learning by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A corridor of three squares. Going left from S1 leads into a pit (reward −1, the end), and going right from S3 reaches the goal (reward +1, the end). All other steps give 0, and the moves are deterministic.

<svg viewBox="0 0 490 64" style="width: 64%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="10" y="14" width="62" height="36" rx="8" style="fill: #fef2f2; stroke: #dc2626; stroke-width: 1.5;"/><text x="41" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">−1</text>
  <path d="M74 32 L104 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="106" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="137" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">S1</text>
  <path d="M170 32 L200 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="202" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="233" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">S2</text>
  <path d="M266 32 L296 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="298" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="329" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">S3</text>
  <path d="M362 32 L392 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="394" y="14" width="62" height="36" rx="8" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="425" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">+1</text>
</svg>

- All $Q$-values start at 0. $\alpha = 0.5$ and $\gamma = 0.9$. The agent experiences the following six steps in this order (state, action, reward, next state).

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.88em;">

| Step | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Experience | S2, right, 0, S3 | S3, right, +1, end | S2, right, 0, S3 | S3, right, +1, end | S2, left, 0, S1 | S1, left, −1, end |

</div>

- (a) Apply the Q-learning update after every step. For a terminal state, $\max Q$ is 0.

- (b) What is the greedy action in each square according to the $Q$ table after the six steps?

- &#40;c&#41; Step 1 changed nothing, but step 3 did. Why?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Q-Learning by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- (a) Each update is $Q \leftarrow Q + 0.5\,(r + 0.9 \max Q(s', \cdot) - Q)$.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| Step | Update | New value |
|---|---|---|
| 1 | $Q(S2, \text{right}) = 0 + 0.5\,(0 + 0.9 \times 0 - 0)$ | 0 |
| 2 | $Q(S3, \text{right}) = 0 + 0.5\,(1 + 0 - 0)$ | 0.5 |
| 3 | $Q(S2, \text{right}) = 0 + 0.5\,(0 + 0.9 \times 0.5 - 0)$ | 0.225 |
| 4 | $Q(S3, \text{right}) = 0.5 + 0.5\,(1 + 0 - 0.5)$ | 0.75 |
| 5 | $Q(S2, \text{left}) = 0 + 0.5\,(0 + 0.9 \times 0 - 0)$ | 0 |
| 6 | $Q(S1, \text{left}) = 0 + 0.5\,(-1 + 0 - 0)$ | −0.5 |

</div>

- (b) S3: right (0.75 against 0). S2: right (0.225 against 0). S1: right (0 against −0.5). The agent has learned to walk to the goal, and in S1 it has learned what to avoid.

- &#40;c&#41; At step 1 the agent had not yet seen any reward, so S3 looked worthless and there was nothing to pass back. At step 3, $Q(S3, \text{right})$ was already 0.5. Each visit passes the information <span class="hl">one step back</span>. The reward at the goal reaches S2 on the second pass, and it would reach S1 on a third.

</div>

---
layout: prism
heading: "Playground: Q-Learning"
---

<QLearnPlayground lang="en" />

---
layout: prism
heading: Beyond Tables
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A table of $Q$-values works for 9 squares. Backgammon has about $10^{20}$ states and Go about $10^{170}$. Most states are never visited even once.

- <span class="hl">Function approximation</span>: represent $Q(s, a)$ by a function with weights, such as a neural network, and learn the weights by gradient descent on the TD error.
  - The network <span class="hl">generalizes</span>: what it learns in one state changes its estimates for similar states.
  - With deep networks this is <span class="hl">deep reinforcement learning</span>.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| System | Year | What it learned |
|---|---|---|
| TD-Gammon | 1992 | backgammon at the level of the best human players, by TD learning from games against itself |
| DQN | 2015 | dozens of Atari video games from the pixels of the screen, with Q-learning and a CNN |
| AlphaGo, AlphaZero | 2016–2017 | Go, chess, and shogi, by combining deep networks, self-play, and Monte Carlo tree search (W4) |

</div>

- What makes reinforcement learning hard in practice
  - It needs very many trials. In a simulator this is fine. On a real robot or with real patients it is not.
  - The <span class="hl">reward must say what we really want</span>. An agent maximizes the reward that it is given, not the intention behind it. We return to this in the last session of the course.

</div>

---
layout: prism
heading: "Lab: Q-Learning on the Grid"
---

<div style="font-size: 0.839em;">

<PyRunner>

```python
import random
W, H, WALL, TERMINAL = 4, 3, {(3, 2)}, {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
start_states = [s for s in states if s not in TERMINAL]
def go(s, direction):
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def step(s, a, rnd):                                        # the environment: the agent cannot look inside
    u = rnd.random()
    return -0.04, go(s, a if u < 0.8 else SIDES[a][0] if u < 0.9 else SIDES[a][1])
def q_learning(episodes, alpha=0.1, epsilon=0.1, gamma=0.9, seed=1):
    rnd = random.Random(seed)
    Q = {(s, a): 0.0 for s in start_states for a in MOVE}
    for _ in range(episodes):
        s = rnd.choice(start_states)
        while s not in TERMINAL:                            # epsilon-greedy: sometimes a random action
            a = rnd.choice(list(MOVE)) if rnd.random() < epsilon else max(MOVE, key=lambda a: Q[(s, a)])
            r, s2 = step(s, a, rnd)
            future = TERMINAL[s2] if s2 in TERMINAL else max(Q[(s2, b)] for b in MOVE)
            Q[(s, a)] += alpha * (r + gamma * future - Q[(s, a)])              # the Q-learning update
            s = s2
    return Q
def cell(Q, s):
    if s not in start_states:
        return f"   {TERMINAL[s]:+.0f}       " if s in TERMINAL else "   wall     "
    best = max(MOVE, key=lambda a: Q[(s, a)])
    return f"{Q[(s, best)]:6.3f} {best:5s}"
def show(Q):
    for y in (3, 2, 1):
        print("   " + " | ".join(cell(Q, (x, y)) for x in range(1, W + 1)))
for episodes in (10, 100, 5000):
    print(f"after {episodes} episodes"); show(q_learning(episodes))
```

</PyRunner>

</div>

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.869em;">

- In <span class="hl">reinforcement learning</span> the agent does not know the transition model or the rewards. It learns from the rewards that follow its own actions.

- <span class="hl">Temporal-difference learning</span> moves the estimate of a state toward the reward plus the estimate of the next state. It needs no model and learns after every step.

- <span class="hl">Q-learning</span> learns the value of actions. The best action is the one with the largest $Q$-value.

- An agent must balance <span class="hl">exploration</span> and exploitation, for example with an $\varepsilon$-greedy policy.

- For large problems the table is replaced by a function such as a neural network: deep reinforcement learning.

- <span class="hl">Next week (W14)</span>: language, vision, and the responsibility that comes with AI
  - Session A: language models, word embeddings, transformers, large language models
  - Session B: computer vision, and the ethics and safety of AI
  - Reading: textbook Sections 23.1, 24.1, 24.4–24.5, 25.1, 25.4–25.5, and 27.3

- The final exam is in W15 and covers W9 to W14.

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
