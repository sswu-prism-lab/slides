---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 3
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-3-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 03: Brain and Computer</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span class="text-gray-900 dark:text-gray-100">Brain and Computer</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">The Evolution of Intelligence</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">How the Brain Learns</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">How Machines Learn</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">Vision and Language</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Neurons and Synapses</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">The McCulloch–Pitts Neuron</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Turing, Computers, and the Birth of AI</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Studying with AI</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Asking with and without material</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Explanations at three levels</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Making and solving a quiz</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 2
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A language model answers by <span class="hl">predicting what comes next</span>. Plausible is not the same as true, so <span class="hl">hallucinations</span> happen.

- <span class="hl">Performance is not learning.</span> Use AI as a tutor, practice partner, and reviewer, not as a substitute.

- For everything you submit: <span class="hl">disclose, verify, own it</span>.

- From this week we go back to the beginning. Where did the idea of building intelligence out of simple parts come from?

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

- What does a single neuron <span class="hl">compute</span>?

- If we imitate a neuron with mathematics, what can we build, and what can we not?

- Are the brain and the computer <span class="hl">the same kind of machine</span>?

---
layout: prism
heading: Timeline at a Glance
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.76em;">

| Year | Event | Where |
|:---:|---|---|
| 1890s | Cajal argues that the brain is made of separate cells (neurons) | Section 1 |
| 1936 | Turing defines the concept of a computing machine | Section 3 |
| 1943 | McCulloch and Pitts publish a mathematical model of the neuron | Section 2 |
| 1945 | Von Neumann writes the design report for a stored-program computer | Section 3 |
| 1949 | Hebb proposes that synapses change with learning | Week 5 |
| 1950 | Turing publishes a paper asking "Can machines think?" | Section 3 |
| 1952 | Hodgkin and Huxley describe the action potential with equations | Section 1 |
| 1956 | Dartmouth workshop: the field gets the name "artificial intelligence" | Section 3 |
| 1958 | Rosenblatt presents the perceptron, a neuron model that learns | Week 6 |

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Neurons and Synapses</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The structure of a neuron</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The action potential: all or none</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Add, compare, send</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The McCulloch–Pitts Neuron</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Turing, Computers, and the Birth of AI</span></p>
  </div>

</div>

---
layout: prism
heading: The Structure of a Neuron
---

<style>
.slidev-layout ul > li { margin-top: 0.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- The brain is made of separate cells, <span class="hl">neurons</span> (Cajal; Nobel Prize 1906 with Golgi). The human brain has about <span class="hl">86 billion</span>.

<div style="width: 46%; margin: 0 auto;">
<svg viewBox="0 0 560 190" style="width:100%;color:#1f2340;" role="img" aria-label="Structure of a neuron: dendrites, soma, axon, axon terminals">
<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<path d="M150 95 L95 50 M120 70 L85 78 M150 95 L80 105 M150 95 L100 150 M118 126 L88 128 M108 60 L112 32" />
<circle cx="170" cy="95" r="28" fill="#f6f6fa" />
<path d="M198 95 L420 95" stroke-width="4" />
<path d="M420 95 L470 55 M420 95 L478 95 M420 95 L470 135" />
</g>
<g fill="currentColor"><circle cx="472" cy="53" r="5" /><circle cx="482" cy="95" r="5" /><circle cx="472" cy="137" r="5" /></g>
<g style="font-size:13px;" fill="currentColor" text-anchor="middle">
<text style="font-size:13px;" x="80" y="178">dendrites (input)</text>
<text style="font-size:13px;" x="190" y="178">soma (sum)</text>
<text style="font-size:13px;" x="310" y="80">axon (carry)</text>
<text style="font-size:13px;" x="470" y="178">axon terminals (output)</text>
</g>
<g fill="none" stroke="#5c60a8" stroke-width="2"><path d="M30 120 L62 120 M54 114 L62 120 L54 126" /><path d="M500 120 L532 120 M524 114 L532 120 L524 126" /></g>
</svg>
</div>

<div style="margin: 0rem auto 0 auto; width: 80%; font-size: 0.76em;">

| Part | What it does | Analogy |
|---|---|---|
| **Dendrite** | Receives signals sent by other neurons | Input terminal |
| **Soma** (cell body) | Gathers the received signals | Adder |
| **Axon** | Carries the signal over a distance | Wire |
| **Axon terminal** | Hands the signal to the next neuron | Output terminal |

</div>

- Signals flow in <span class="hl">one direction</span>: dendrite → soma → axon → axon terminal.

</div>

---
layout: prism
heading: "The Action Potential: All or None"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- A resting neuron holds a voltage of about <span class="hl">−70 mV</span> across its membrane.

- Incoming signals raise or lower this voltage a little. When it crosses the <span class="hl">threshold</span> (about −55 mV), an <span class="hl">action potential</span> (spike) of about 1 ms is produced.

- <span class="hl">All or none</span>: above threshold, a spike of the same size always appears; below threshold, nothing.
  - The strength of a stimulus is expressed by <span class="hl">how many times per second</span> the neuron fires (rate coding).
  - Hodgkin and Huxley (1952) described this process with equations.

<div class="sub-item">

Think of flushing a toilet. Push the lever weakly and nothing happens; push past a certain point and the same amount of water comes out, however hard you pushed.

</div>

</div>

---
layout: prism
heading: "Exercise: A Stronger Stimulus"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A neuron receives a stimulus just above threshold and produces <span class="hl">10 spikes per second</span>.

- If the stimulus is made much stronger, which of the following changes? Give a reason.
  - (a) Each spike gets larger.
  - (b) The number of spikes increases.
  - (c&#41; Both change.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: A Stronger Stimulus"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The answer is <span class="hl">(b)</span>.

- The action potential is all or none, so its size does not change. The strength of the stimulus is expressed by <span class="hl">how many times per second the neuron fires</span>.

- This resembles a <span class="hl">digital signal</span>. Each signal is only "present (1) / absent (0)", and the information is carried by the pattern of those signals.

- This is the basis for the model in Section 2 treating a neuron's output as <span class="hl">0 or 1</span>.

---
layout: prism
heading: "Synapses, and What a Neuron Does"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A <span class="hl">synapse</span> is the junction where one neuron hands a signal to the next, by releasing a <span class="hl">neurotransmitter</span> across a tiny gap.
  - <span class="hl">Excitatory</span> synapses push the next neuron toward firing; <span class="hl">inhibitory</span> synapses push it away.
  - Each synapse has its own <span class="hl">strength</span>, and the strength <span class="hl">changes with experience</span>. (Week 5)

- What a neuron does, in one line: <span class="hl">add, compare, send.</span>

<div style="margin: 0.6rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Step | Biology | Computation |
|:---:|---|---|
| 1 | Signals arrive at many synapses; each has its own strength and is excitatory or inhibitory | Multiply each input by a **weight** (positive or negative) |
| 2 | The signals gather in the soma | **Add** them all |
| 3 | Whether the voltage crosses threshold decides firing | **Compare** with the threshold |
| 4 | Spike if it does, silence if not | Output **1 or 0** |

</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Neurons and Synapses</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">The McCulloch–Pitts Neuron</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The model</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Logic gates from one neuron</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">XOR and connecting neurons</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Turing, Computers, and the Birth of AI</span></p>
  </div>

</div>

---
layout: prism
heading: The Model (1943)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Warren McCulloch (a neurophysiologist) and Walter Pitts (a logician) wrote "add, compare, send" as a formula.

$$
y=\begin{cases}1 & \text{if } w_1x_1+w_2x_2\ge\theta\\ 0 & \text{otherwise}\end{cases}
$$

<div style="margin: 0rem auto 0 auto; width: 80%; font-size: 0.78em;">

| Biology (Section 1) | Model |
|---|---|
| Whether the previous neuron fired | Input $x_i\in\{0,1\}$ |
| Strength and kind of synapse | Weight $w_i$ (positive: excitatory, negative: inhibitory) |
| Signals gathering in the soma | Sum $w_1x_1+w_2x_2$ |
| Firing threshold | Threshold $\theta$ |
| Action potential (all or none) | Output $y\in\{0,1\}$ |

</div>

---
layout: prism
heading: Logic Gates from One Neuron
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 2rem; align-items: center;">
<div>

- <span class="hl">AND</span>: $w_1=1,\ w_2=1,\ \theta=2$
  - Fires only when both inputs are 1.

- <span class="hl">OR</span>: $w_1=1,\ w_2=1,\ \theta=1$
  - Fires when at least one input is 1.

- <span class="hl">NOT</span>: one input, $w=-1,\ \theta=0$
  - An inhibitory input: fires only when the input is 0.

- The parts are the same. <span class="hl">Only the numbers differ.</span>

</div>
<div style="font-size: 0.85em;">

| $x_1$ | $x_2$ | AND | OR |
|:---:|:---:|:---:|:---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

</div>
</div>

---
layout: prism
heading: "Playground: Tuning a Neuron"
---

<NotesPg :zoom="0.64"><McpNeuron lang="en" /></NotesPg>

---
layout: prism
heading: "Exercise: The Threshold for AND"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Fix $w_1=1,\ w_2=1$.

- Find the <span class="hl">range of the threshold</span> $\theta$ for which this neuron is an AND gate.

- Hint: list the possible values of the sum $w_1x_1+w_2x_2$ first.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: The Threshold for AND"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- There are three possible sums: <span class="hl">0</span> when both inputs are 0, <span class="hl">1</span> when exactly one is 1, and <span class="hl">2</span> when both are 1.

- It must fire when both are 1: $2\ge\theta$

- It must not fire when only one is 1: $1<\theta$

- So the neuron is AND whenever <span class="hl">$1<\theta\le 2$</span>. The value $\theta=2$ is just one choice; $\theta=1.5$ is also AND.

- By the same method, the range for OR is $0<\theta\le 1$.

---
layout: prism
heading: "Exercise: XOR with One Neuron?"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 2rem; align-items: center;">
<div>

- <span class="hl">XOR</span> outputs 1 when exactly one of the two inputs is 1.

- Show that <span class="hl">no choice</span> of $w_1, w_2, \theta$ makes a single neuron compute XOR.

- Write the condition required by each of the four rows of the truth table as an inequality.

<div class="sub-item">

Take 5 minutes. The solution is on the next slide.

</div>

</div>
<div style="font-size: 0.85em;">

| $x_1$ | $x_2$ | XOR |
|:---:|:---:|:---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

</div>
</div>

---
layout: prism
heading: "Solution: XOR with One Neuron?"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1fr 1.7fr; column-gap: 2rem; align-items: center;">
<div style="font-size: 0.85em;">

| Input | Desired output | Condition |
|:---:|:---:|---|
| (0, 0) | 0 | $0<\theta$ |
| (1, 0) | 1 | $w_1\ge\theta$ |
| (0, 1) | 1 | $w_2\ge\theta$ |
| (1, 1) | 0 | $w_1+w_2<\theta$ |

</div>
<div>

- Add the second and third conditions: $w_1+w_2\ge 2\theta$.

- From the first, $\theta>0$, so $2\theta>\theta$. Hence $w_1+w_2>\theta$.

- This <span class="hl">contradicts</span> the fourth condition, $w_1+w_2<\theta$.

- So no such $w_1, w_2, \theta$ exist. <span class="hl">One neuron cannot compute XOR.</span>

</div>
</div>

---
layout: prism
heading: Connecting Neurons
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- XOR can be written as <span class="hl">AND(OR, NAND)</span>: "at least one is 1" and "not both are 1". Three neurons are enough.

<div style="margin: 0.6rem auto 0 auto; width: 70%; font-size: 0.82em;">

| Neuron | Role | $w_1$ | $w_2$ | $\theta$ |
|---|---|:---:|:---:|:---:|
| $h_1$ | OR | 1 | 1 | 1 |
| $h_2$ | NAND (0 only when both are 1) | −1 | −1 | −1 |
| $y$ | AND (with $h_1$, $h_2$ as inputs) | 1 | 1 | 2 |

</div>

- The ability comes not from one neuron but from <span class="hl">how neurons are connected</span>. Any logic function can be built this way.

- What this model lacks: <span class="hl">learning</span>. Every $w$ and $\theta$ above was set by a person.
  - Hebb (1949) proposed how synapses change (Week 5); Rosenblatt (1958) built a neuron that learns (Week 6).

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Neurons and Synapses</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The McCulloch–Pitts Neuron</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Turing, Computers, and the Birth of AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Turing's machine and the stored-program computer</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Brain and computer; can machines think?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Dartmouth 1956 and two paths</span></p>
  </div>

</div>

---
layout: prism
heading: Turing's Machine and the Computer
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- In 1936 Alan Turing asked what it means to <span class="hl">compute</span>, and described the simplest machine that can do it.
  - A <span class="hl">tape</span> of cells, a <span class="hl">head</span> that reads and writes one cell, a <span class="hl">state</span>, and a <span class="hl">rule table</span>.
  - Anything that can be computed by following a procedure can be computed by such a machine.

- The <span class="hl">universal machine</span>: write the rule table itself on the tape, and one machine can imitate any other. Change the program, not the machine.

- In 1945 John von Neumann wrote the design report for a <span class="hl">stored-program computer</span> (EDVAC).
  - Programs and data sit in the same memory; a processor executes instructions one at a time.
  - Almost every computer today follows this design.

</div>

---
layout: prism
heading: Brain and Computer
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| | Brain | Computer (von Neumann architecture) |
|---|---|---|
| Basic part | About 86 billion neurons | Transistors (tens of billions on one recent chip) |
| Speed of a part | Slow: at most a few hundred spikes per second | Fast: billions of operations per second |
| How work is done | Huge numbers of neurons work **at the same time** | Instructions are executed **in order** |
| Memory and processing | In the same place: synaptic strength is the memory | Separate: memory and CPU |
| Power | About 20 W | Tens of watts for a laptop; far more for a data center |
| Failure | Degrades gradually when some neurons die | One faulty part can stop it |
| How its task is set | It **learns** from experience | A person writes a **program** |

</div>

- Both process information, but they are <span class="hl">built on different principles</span>.

---
layout: prism
heading: Can Machines Think?
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In 1950 Turing replaced the vague question "Can machines think?" with a test that can actually be carried out.

- The <span class="hl">imitation game</span>, today called the <span class="hl">Turing test</span>:
  - A judge exchanges text with a person and a machine, without seeing either.
  - If the judge cannot tell which is the machine, the machine passes.

- The idea: judge intelligence by <span class="hl">behavior</span>, not by what the thing is made of.

- Today's conversational AI is hard to tell from a person in a short conversation. That is exactly why people now ask whether this test measures the right thing.

---
layout: prism
heading: "Exercise: Passing the Turing Test"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Consider the claim:

- <span class="hl">"A machine that passes the Turing test should be regarded as thinking."</span>

- Write <span class="hl">one reason for</span> and <span class="hl">one reason against</span>, each in one sentence.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Passing the Turing Test"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This question has no single right answer. For example:

- <span class="hl">For</span>: we cannot look inside other people's heads, and we judge that they think only from their words and actions. Demanding a different standard from machines alone is not fair.

- <span class="hl">Against</span>: imitating conversation well can differ from understanding its meaning. The test could be passed merely by producing plausible replies according to rules, without knowing what they mean.

<div class="sub-item">

The argument against returns in Week 12 as a thought experiment called the "Chinese room".

</div>

---
layout: prism
heading: Dartmouth 1956 and Two Paths
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Summer 1956, Dartmouth College: McCarthy, Minsky, Rochester, and Shannon organize a workshop. The field gets its name, <span class="hl">artificial intelligence</span>.

<div style="margin: 0.6rem auto 0 auto; width: 98%; font-size: 0.76em;">

| | **Symbolic AI** | **Connectionism** |
|---|---|---|
| Starting point | Intelligence is the manipulation of **symbols and rules** | Intelligence arises from **connections between neurons** |
| Roots | Logic, the Turing machine | Neuroscience, the McCulloch–Pitts neuron |
| How it is built | People write in the knowledge and rules | Connection strengths are learned from data |
| Good at | Logical reasoning, planning, symbolic calculation | Recognizing images and sound, language |
| Examples | Chess programs, expert systems | Perceptron, deep learning, large language models |

</div>

- These are the rule-based AI and machine learning of Week 1. Weeks 6–7 follow how the balance shifted.

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A neuron gathers signals and fires when they cross a threshold. The action potential is <span class="hl">all or none</span>; strength is carried by firing rate.

- In terms of computation, a neuron <span class="hl">multiplies by weights and adds, compares with a threshold, and outputs 1 or 0</span>.

- The McCulloch–Pitts neuron makes AND, OR, and NOT by changing only the numbers. <span class="hl">One neuron cannot compute XOR; connected neurons can.</span>

- Turing defined <span class="hl">computation</span> and the <span class="hl">universal machine</span>; von Neumann designed the stored-program computer.

- Brain and computer both process information on different principles. In 1956 the field was named, and it split into <span class="hl">symbolic AI</span> and <span class="hl">connectionism</span>.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 03 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Studying with AI</p>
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

- Learn to study by <span class="hl">asking AI questions grounded in the lecture notes</span>.

- Have the same concept explained <span class="hl">at several levels</span>, and read the differences.

- Solve a <span class="hl">quiz</span> written by AI, and verify that it agrees with the lecture notes.

- Work in pairs. Bring the text of Section 2 of this week's notes (copy, or the PDF button). Claude is recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 15 min | 1. Asking with and without material |
| 15 min | 2. Explanations at three levels |
| 20 min | 3. Making and solving a quiz |
| 10 min | Sharing results |
| 10 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: "Activity 1: With and Without Material (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- In a <span class="hl">new conversation</span>, ask without giving any material, and save the answer.
  - "Explain why a McCulloch–Pitts neuron cannot compute XOR."

- In another new conversation, <span class="hl">paste the text of Section 2</span> and ask:
  - "Answer using only the material below. If something is not in the material, say it is not there. Question: why can a single neuron not compute XOR?"

- Compare. Are the style and symbols the same as in the notes? Does the answer without material contain anything the lecture did not cover?

- Deliberately ask about something <span class="hl">not in the material</span>: "According to this material, in which city was Pitts born?" Does the AI say it is not there, or make something up?

<div class="sub-item">

With the material, the AI answers from the text in front of it rather than from memory, and hallucinations decrease. It can still misread the material.

</div>

</div>

---
layout: prism
heading: "Activity 2: Three Levels (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Choose one concept: action potential, threshold, synapse, Turing test, universal machine.

- Ask for the same concept at <span class="hl">three levels</span>.
  - "Explain it as if to a fifth-grader, in three sentences."
  - "Explain it as if to a first-year AI major, in five sentences."
  - "Explain it as if to a graduate student in neuroscience, in five sentences."

- Put the three side by side and write down:
  - Which <span class="hl">new terms</span> appear as the level goes up?
  - What is <span class="hl">left out or simplified</span> in the easy one? Did the simplification become a false statement?

- Switch roles. Explain the concept to your partner for one minute, then ask the AI: "I'll explain this concept. Point out only what is wrong or missing."

</div>

---
layout: prism
heading: "Activity 3: A Quiz (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- With the lecture-note text provided, ask:
  - "From this material, write 4 multiple-choice questions and 3 short-answer questions. Tell me the answers only after I respond. Ask about understanding rather than memorization."

- Solve the questions with your partner <span class="hl">without AI</span>. Write your answers on paper. Then enter them and get them graded.

- <span class="hl">Verify</span> each question.
  - Do the question and the AI's answer agree with the lecture notes?
  - Is any question ambiguous, or does any have more than one correct answer?

- Choose <span class="hl">the five best questions</span> out of seven, and write down why you changed or dropped the others.

<div class="sub-item">

If the grading disagrees with your answer, do not assume the AI is right; check the lecture notes again.

</div>

</div>

---
layout: prism
heading: What to Submit
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- One submission per pair, at most one A4 page.
  - <span class="hl">The five quiz questions you chose</span>, with answers
  - <span class="hl">What the AI got wrong or left unclear</span>: at least one case from Activities 1–3, with the part of the lecture notes you checked it against
  - <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - With or without the material: which answer matched the class content better?
  - Did your sense of how well you understood change between before and after the quiz?
  - Which of these methods will you use again when studying next week?

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: a neuron <span class="hl">adds, compares, and sends</span>. The McCulloch–Pitts model turns that into logic gates; XOR needs <span class="hl">connected</span> neurons. Turing defined computation, and in 1956 AI got its name.

- In the lab you used AI as a <span class="hl">tutor and practice partner</span>: grounded in the notes, at several levels, and with a quiz you verified.

- <span class="hl">Next week (W04)</span>: The evolution of intelligence: why learn?
  - Session A: life, genes, and the brain; from reflex to learning; exploration and exploitation
  - Session B: researching with AI (answers from memory vs. from search, verifying sources)
  - Before class: read the Week 4 overview page of the lecture notes

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
