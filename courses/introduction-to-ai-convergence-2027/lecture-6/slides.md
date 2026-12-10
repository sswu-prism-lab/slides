---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 6
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-6-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 06: How Machines Learn</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span class="text-gray-900 dark:text-gray-100">How Machines Learn</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">The Perceptron</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Two Winters and a Revival</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Memorizing and Generalizing</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Training a Model without Code</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Training a classifier</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Making it fail on purpose</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Analyzing a table with AI and checking it</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 5
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Animals learn <span class="hl">connections</span>. Physically, learning is a change in synaptic strength.

- <span class="hl">Hebb's rule</span> $w \leftarrow w + \eta\,x\,y$ only grows and does not look at the outcome.

- The brain learns when it is surprised: $V \leftarrow V + \alpha\,\delta$, with <span class="hl">prediction error</span> $\delta = R - V$.

- Supervised, unsupervised, and reinforcement learning all <span class="hl">adjust by the amount they were wrong</span>. This week a machine does the same.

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

- How does a machine adjust its weights <span class="hl">by itself</span>?

- Why did neural network research freeze twice, and what <span class="hl">revived</span> it?

- How do we tell whether a machine really learned or merely <span class="hl">memorized</span> the answers?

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

<div style="margin: 1.0rem auto 0 auto; width: 96%; font-size: 0.82em;">

| Year | Event | Trend |
|:---:|---|---|
| 1958 | Rosenblatt presents the perceptron | First wave of expectation |
| 1969 | Minsky and Papert publish *Perceptrons* | Start of the first winter |
| Early 1980s | Expert systems boom | Second wave of expectation (symbolic AI) |
| 1986 | Rumelhart, Hinton, and Williams publish the backpropagation paper | A way to train multi-layer networks |
| Late 1980s | The expert-system market collapses | Start of the second winter |
| 2012 | AlexNet wins the ImageNet competition | Revival as deep learning |

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">The Perceptron: A Neuron That Learns by Itself</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The learning rule: adjust when wrong</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Finding the boundary</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The limit of one straight line</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Two Winters and a Revival</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Memorizing and Generalizing</span></p>
  </div>

</div>

---
layout: prism
heading: "1958: A Machine That Learns"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In 1958 Frank Rosenblatt presented the <span class="hl">perceptron</span>. Its structure is almost the same as the McCulloch–Pitts neuron.

- There is one difference: <span class="hl">shown examples, it adjusts its own weights.</span>

- From threshold to bias. Moving $\theta$ to the left and writing $b=-\theta$:

$$
y=1 \quad\text{if}\quad w_1x_1+w_2x_2+b\ \ge\ 0
$$

- $b$ is the <span class="hl">bias</span>. It plays the same role as the threshold, with the opposite sign. Now $w_1, w_2, b$ can all be adjusted in the same manner.

- Expectations were enormous: reports said machines that walk, talk, and reproduce themselves would arrive soon.

---
layout: prism
heading: "The Learning Rule: Adjust When Wrong"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Each example has an input $(x_1, x_2)$ and a <span class="hl">target</span> $t$. Produce the output $y$, compare with the target, and adjust by the error $t-y$.

$$
w_i \leftarrow w_i + \eta\,(t-y)\,x_i, \qquad b \leftarrow b + \eta\,(t-y)
$$

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.8em;">

| Case | Error $t-y$ | What happens |
|---|:---:|---|
| Correct | 0 | Nothing changes |
| Should be 1, gave 0 | +1 | The weights **increase** (so it fires more easily next time) |
| Should be 0, gave 1 | −1 | The weights **decrease** (so it fires less next time) |

</div>

- Put this next to Week 5's $V \leftarrow V + \alpha\,\delta$: <span class="hl">they have the same shape.</span>

- Unlike Hebb's rule ($w \leftarrow w + \eta\,x\,y$), the <span class="hl">error</span> $(t-y)$ stands where $y$ was. The rule looks at the result before adjusting.

</div>

---
layout: prism
heading: "Exercise: One Step of Learning"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Initially $w_1=0,\ w_2=0,\ b=0$ and the learning rate is $\eta=0.5$.

- The perceptron sees an example with input $(x_1,x_2)=(1,1)$ and target $t=0$.
  - (1) What is the current output $y$? (Rule: 1 if $w_1x_1+w_2x_2+b\ge 0$)
  - (2) Find $w_1, w_2, b$ after applying the learning rule once.
  - (3) After the adjustment, what is the output for the same input?

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: One Step of Learning"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) The sum is $0\cdot1+0\cdot1+0=0$ and $0\ge 0$, so $y=1$. The target is 0, so it is <span class="hl">wrong</span>.

- (2) The error is $t-y=0-1=-1$.
  - $w_1 \leftarrow 0 + 0.5\times(-1)\times 1 = -0.5$, and likewise $w_2=-0.5$
  - $b \leftarrow 0 + 0.5\times(-1) = -0.5$

- (3) The sum is $-0.5-0.5-0.5=-1.5<0$, so $y=0$. Now it is <span class="hl">correct</span>.

- One adjustment made this example come out right. But it may make another example come out wrong. That is why all the examples are <span class="hl">gone through for several passes</span>.

---
layout: prism
heading: "Playground: Finding the Boundary"
---

<NotesPg :zoom="0.7"><PerceptronPlay lang="en" /></NotesPg>

---
layout: prism
heading: The Limit of One Straight Line
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Seen as a picture, a perceptron <span class="hl">draws one straight line</span>: the <span class="hl">decision boundary</span>. One side is judged 1 and the other 0.

- What the experiment shows:
  - On data a straight line can separate (<span class="hl">linearly separable</span>), the perceptron <span class="hl">always</span> finds a separating line. This is mathematically proven.
  - <span class="hl">On XOR it never finishes.</span> No straight line splits the four points (Week 3, now as a picture).

- The fix from Week 3: connect neurons <span class="hl">in several layers</span>.

- But the perceptron learning rule can adjust only <span class="hl">the weights of the output neuron</span>. Neurons in a middle layer have no "target", so their error cannot be computed.

- <span class="hl">How can a network with several layers be trained?</span> It took almost twenty years for an answer to arrive.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The Perceptron: A Neuron That Learns by Itself</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Two Winters and a Revival</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The first and second winters</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">A quiet breakthrough: backpropagation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">2012: three things come together</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Memorizing and Generalizing</span></p>
  </div>

</div>

---
layout: prism
heading: "The First Winter"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In 1969 Marvin Minsky and Seymour Papert published *Perceptrons*.

- The book showed with mathematical rigor <span class="hl">what a single-layer perceptron cannot do</span>. XOR is the best-known example.

- It was known that stacking layers could overcome the limit. But there was no <span class="hl">way to train</span> several layers, and the authors were skeptical about the prospects.

- Interest in and funding for neural network research fell sharply. Disappointment with AI as a whole was also growing, because early promises such as machine translation had not been kept.

- A period like this, when expectations and funding fall sharply, is called an <span class="hl">AI winter</span>.

---
layout: prism
heading: "Exercise: Why Did the Field Freeze?"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In Week 3 we built XOR by <span class="hl">connecting three neurons</span>.

- Why, then, did the fact that "a perceptron cannot do XOR" freeze the whole field?

- Think about the <span class="hl">difference</span> between the Week 3 network and the perceptron.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Why Did the Field Freeze?"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In the XOR network of Week 3, <span class="hl">we set the weights and thresholds ourselves</span>. That was possible because we analyzed the problem beforehand.

- The appeal of the perceptron was that it <span class="hl">learns by itself</span>. But its learning rule can adjust only the weights of a single output neuron.

- A neuron in a middle layer does not know its target. When the final output was wrong, there was no way to know <span class="hl">which middle neuron was responsible, and by how much</span>.

- So the problem was not "can several layers compute XOR?" but <span class="hl">"can several layers be trained?"</span> If a person has to set every weight by hand, it is not a machine that learns.

---
layout: prism
heading: Symbolic AI and the Second Winter
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The place neural networks left was filled by <span class="hl">symbolic AI</span>. In the early 1980s <span class="hl">expert systems</span> boomed.
  - Programs into which an expert's knowledge is written as hundreds or thousands of "if ... then ..." rules.
  - Systems that helped diagnose infectious diseases or configured computer parts were in real use.

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| Problem | Description |
|---|---|
| Knowledge is hard to extract | Experts themselves often cannot state as rules how they make a judgment |
| Hard to maintain | As rules multiply they conflict with each other, and revising them gets costly |
| Brittle outside the expected | In situations the rules do not cover, the system gives nonsensical answers |

</div>

- In the terms of Week 4, an expert system had <span class="hl">instinct only and no learning</span>: the hatchling fooled by street lamps.

- When the expert-system market collapsed in the late 1980s, <span class="hl">the second AI winter</span> arrived.

</div>

---
layout: prism
heading: "A Quiet Breakthrough: Backpropagation"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- In 1986 Rumelhart, Hinton, and Williams made widely known a way to train neural networks with several layers: <span class="hl">backpropagation</span>.
  - Feed in the input and compute through to the output (forward). Find the error at the output.
  - <span class="hl">Pass that error backwards from output toward input</span>, computing how much each weight is responsible for it (backward).
  - Adjust a weight more, the more responsible it is.

- This solved the problem that "the responsibility of middle neurons cannot be known". The layers between input and output are <span class="hl">hidden layers</span>.

- For this to work, a neuron's output must change <span class="hl">smoothly</span> rather than jumping between 0 and 1.

- Even then neural networks did not succeed right away: computers were slow and data was scarce.

<div class="sub-item">

A defective product: you trace back through assembly, parts, and design, work out how much each stage contributed, and fix the stages that contributed most.

</div>

</div>

---
layout: prism
heading: "2012: Three Things Come Together"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- At the 2012 <span class="hl">ImageNet</span> competition (about 1.2 million photos, 1,000 kinds of objects), <span class="hl">AlexNet</span> from the University of Toronto won.
  - Its error rate was about 15%, <span class="hl">more than 10 percentage points</span> better than the runner-up's 26%.
  - It was a neural network with many layers stacked deep. The name <span class="hl">deep learning</span> came into wide use.

<div style="margin: 0.5rem auto 0 auto; width: 96%; font-size: 0.78em;">

| Ingredient | 1980s | 2012 |
|---|---|---|
| **Data** | Examples in the thousands | Millions of photos gathered from the internet, with labels added by people |
| **Computing power** | Slow computers | Graphics processing units (GPUs) made for games, used for computation |
| **Algorithms** | Backpropagation | Backpropagation plus several techniques that help deep networks train well |

</div>

- What this history teaches: even a good idea has to <span class="hl">meet its time</span>; expectation and disappointment repeat; the center of AI moved from <span class="hl">writing the rules to having them learned</span>.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The Perceptron: A Neuron That Learns by Itself</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Two Winters and a Revival</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Memorizing and Generalizing</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Training data and test data</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Overfitting</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">If the data is skewed, the model is skewed</span></p>
  </div>

</div>

---
layout: prism
heading: Training Data and Test Data
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- You build a spam filter that classifies perfectly the 10,000 emails received so far. But the filter is needed for <span class="hl">the emails that will arrive tomorrow</span>.

- The goal of machine learning is not to get the training data right but <span class="hl">to get never-before-seen data right</span>. This is <span class="hl">generalization</span>.

<div style="margin: 0.5rem auto 0 auto; width: 80%; font-size: 0.82em;">

| | **Training data** | **Test data** |
|---|---|---|
| Used for | The model learns from it | Checking ability once learning is done |
| Has the model seen it? | Yes | **No** |
| In school terms | Practice problems | Exam questions |

</div>

- There is one principle: <span class="hl">test data is never used for learning.</span>

---
layout: prism
heading: "Exercise: A Perfect Score"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A student who saw the exam questions and answers in advance scores 100.

- Does this score show the student's <span class="hl">ability</span>?

- What does this situation correspond to in the <span class="hl">language of machine learning</span>?

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: A Perfect Score"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- It does not. The score measured <span class="hl">memory</span>, not the ability to apply what was learned to new problems. Change the questions slightly and the score would change.

- In machine-learning terms, <span class="hl">test data leaked into training</span>. High performance obtained this way does not reproduce in real use.

- It has the same structure as Week 2. Solving practice problems well with AI's help was not evidence that "I can do it"; high performance on training data is not evidence that "the model has learned".

- <span class="hl">Performance is not learning.</span>

---
layout: prism
heading: "Overfitting: Memorizing the Answers"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- When a model memorizes <span class="hl">even the accidental features</span> of the training data, doing well on the training data but badly on new data, this is <span class="hl">overfitting</span>.

- The opposite, when a model is too simple to follow even the training data, is <span class="hl">underfitting</span>.

<div style="margin: 0.6rem auto 0 auto; width: 92%; font-size: 0.82em;">

| | Underfitting | About right | Overfitting |
|---|---|---|---|
| The model | Too simple | Adequate | Too complex |
| On training data | Poor | Good | **Very** good |
| On test data | Poor | Good | **Poor** |
| As a student | Did not study enough | Understood the principle | Memorized only the answers to past papers |

</div>

---
layout: prism
heading: "Playground: Is More Complex Better?"
---

<NotesPg :zoom="0.8"><OverfitPlay lang="en" /></NotesPg>

---
layout: prism
heading: What the Experiment Shows
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Try it:
  - Raise the complexity slowly from 1 to 7. How does the <span class="hl">error on training data</span> change?
  - At complexity 7 the curve passes exactly through all eight points. Does it resemble the dashed line (the true rule)?
  - Press "Show test data" and go from 1 to 7 again. Where is the <span class="hl">error on test data</span> smallest?

- As the model gets more complex, <span class="hl">the training error keeps falling</span>. A complex model can memorize anything.

- <span class="hl">The test error falls and then rises again.</span> Past a certain point the model memorizes the accidental wobble of each point rather than the rule.

- The best model is not the one with the smallest training error but the one with <span class="hl">the smallest test error</span>.

---
layout: prism
heading: "If the Data Is Skewed, the Model Is Skewed"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A well-known experiment that researchers set up on purpose:
  - They trained a classifier to tell wolves from huskies, with skewed photos: <span class="hl">every wolf photo had snow in the background</span>.
  - It did well on the training data. But it was looking not at the animal but at <span class="hl">whether there was snow</span>. A husky in the snow was a "wolf".

- The model learned not what we meant to teach but <span class="hl">whatever in the data led most easily to the right answer</span>.

- This is <span class="hl">data bias</span>. Cases that matter in practice are far more serious.
  - A face recognition system trained with few photos of a particular group makes more errors on that group.
  - A model trained on past hiring records may repeat the prejudices of the past. (Week 12)

<div class="sub-item">

A model is a <b>mirror</b> of its data. Alongside "how often is it right?" always ask <b>"what did it learn from?"</b>

</div>

</div>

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

- The <span class="hl">perceptron</span> adjusts its own weights from examples: $w_i \leftarrow w_i + \eta\,(t-y)\,x_i$. It has the same shape as the prediction-error learning of Week 5.

- A perceptron draws <span class="hl">one straight line</span>. It cannot learn XOR, and there was no way to train the middle layers: <span class="hl">the first winter</span>.

- <span class="hl">Expert systems</span> exposed the limits of having people write in the rules: <span class="hl">the second winter</span>.

- <span class="hl">Backpropagation</span> passes the error backwards. In 2012, with <span class="hl">data, computing power, and algorithms</span> together, neural networks were revived as deep learning.

- The goal is <span class="hl">generalization</span>. Never use test data for learning. <span class="hl">Overfitting</span> is memorizing; skewed data makes a skewed model.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 06 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Training a Model without Code</p>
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

- Go through the whole process <span class="hl">collect data → train → test</span> yourself.

- Make a classifier fail with <span class="hl">deliberately skewed data</span>, and explain why.

- Have a conversational AI analyze tabular data, and <span class="hl">check its arithmetic</span>.

- Work in pairs. A no-code classifier (e.g. the Image Project of Teachable Machine, no sign-up), two objects to tell apart, and the table file from the LMS.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 20 min | 1. Training a classifier |
| 20 min | 2. Making it fail on purpose |
| 15 min | 3. Analyzing a table with AI and checking it |
| 10 min | Sharing results |
| 5 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: "Activity 1: Training a Classifier (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Open the tool and create two classes, for example "pen" and "eraser".

- <span class="hl">Collect data</span>: take about 30 webcam photos for each class. Turn the object, move it nearer and farther, and vary the shots. (No webcam: upload phone photos.)

- <span class="hl">Train</span>: press the train button and wait until it finishes.

- <span class="hl">Test</span>: show the object from new angles and distances not used in training. Test each class 10 times and write down how many were right.

- Try: both objects <span class="hl">at once</span>; <span class="hl">nothing</span>; <span class="hl">a third object</span> it was not trained on.

<div class="sub-item">

This classifier never answers "I don't know". Whatever you show, it picks one of the two classes it learned. In this it resembles the language model of Week 2.

</div>

</div>

---
layout: prism
heading: "Activity 2: Failing on Purpose (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- You reproduce the wolf-and-husky experiment. Create a new classifier and collect the data in a <span class="hl">deliberately skewed</span> way.
  - All photos of class A against <span class="hl">one background</span> (for example a white wall).
  - All photos of class B against <span class="hl">a different background</span> (for example a window or a desk).

- After training, test under the same conditions as in training. Does it do well?

- Now test with <span class="hl">the backgrounds swapped</span>. Then show <span class="hl">only the background</span>, with no object. What does it answer?

- Write in one sentence <span class="hl">what this classifier actually learned</span>.

- If you have time, collect data again with mixed backgrounds, retrain, and check whether the problem is fixed.

<div class="sub-item">

Make sure nobody's face ends up in the photos. Point the webcam at the object and the background only.

</div>

</div>

---
layout: prism
heading: "Activity 3: Checking a Table (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Upload the tabular data file from this week's LMS materials to a conversational AI. (If your tool cannot accept uploads, paste in the table.)

- Ask for the following.
  - "Explain what is in this table: what each column means and how many rows there are."
  - "Give me the mean, maximum, and minimum of &#91;numeric column&#93;."
  - "Draw a bar chart comparing the mean of &#91;numeric column&#93; for each &#91;category column&#93;."

- <span class="hl">Check.</span> Pick two of the values the AI gave and compute them yourself with a spreadsheet or calculator. Is the number of rows right? Is the mean right?

- If a value differs, find where the difference came from. (How were blank cells handled? Were only some rows read?)

<div class="sub-item">

A conversational AI sometimes runs code and sometimes states a plausible number without running anything. From the outside you cannot tell which.

</div>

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
  - <span class="hl">Test results from Activity 1</span>: how many out of 10 were right for each class
  - <span class="hl">One failure case</span>: what data you trained on, which input it got wrong and how, and what you think the classifier actually learned
  - <span class="hl">Check results</span>: two values the AI gave and the values you computed yourself
  - <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - Did the classifier learn what we meant to teach, or something else?
  - If the classifier of Activity 2 had been evaluated "on training data only", would the problem have been noticed?
  - What would we need to ask to find out whether an AI service we use was trained on skewed data?

</div>

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: the perceptron <span class="hl">adjusts when wrong</span>; neural networks went through two winters and were revived by backpropagation, data, and computing power; the real goal is <span class="hl">generalization</span>.

- In the lab you trained a classifier yourself, made it fail with <span class="hl">skewed data</span>, and checked an AI's arithmetic.

- <span class="hl">Next week (W07)</span>: Vision and language
  - Session A: the seeing brain, from visual cortex to convolutional neural networks, the meaning of words as numbers
  - Session B: multimodal tools
  - Before class: read the Week 7 overview page of the lecture notes

- <span class="hl">Midterm exam (W08)</span>: April 20 (Tue), 09:00–10:00, in the classroom

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
