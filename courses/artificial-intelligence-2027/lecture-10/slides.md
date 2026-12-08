---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 10
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-10-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 10: Temporal Models and Decisions</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span class="text-gray-900 dark:text-gray-100">Temporal Models, Decisions</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">Learning from Examples</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">k-NN, SVM, Neural Networks</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">Deep &amp; Reinforcement Learning</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Time and Uncertainty</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Filtering</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Looking Forward and Back</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Utility</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Markov Decision Processes</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Value Iteration</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Time and Uncertainty</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">States and Observations over Time</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Markov Chains and Hidden Markov Models</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Filtering</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Looking Forward and Back</span></p>
  </div>

</div>

---
layout: prism
heading: Time and Uncertainty
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.912em;">

- The networks of W09 described a <span class="hl">static</span> world: a patient has the flu or not, and the question was asked once.

- Many problems are <span class="hl">dynamic</span>. The state changes over time, and evidence arrives step by step.
  - Where is the robot now, given the sensor readings so far?
  - Which words were spoken, given the sound signal?
  - Is the patient getting better, given the measurements of the last days?

- We divide time into discrete steps $t = 0, 1, 2, \ldots$ and use one copy of each variable per step.
  - $\mathbf{X}_t$: the <span class="hl">state variables</span> at time $t$. They are hidden.
  - $\mathbf{E}_t$: the <span class="hl">evidence variables</span> at time $t$. They are observed.

- The example of this session: is a classmate tired today?
  - State $\textit{Tired}_t$: tired or rested on day $t$. We cannot see it directly.
  - Evidence $\textit{Yawn}_t$: does the classmate yawn in class on day $t$?

- With one variable per day, the network would grow without bound, and each variable could depend on all earlier ones. Two assumptions keep the model finite.

</div>

---
layout: prism
heading: Markov Chains
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.839em;">

- <span class="hl">Markov assumption</span>: the current state depends only on the previous state, not on the earlier history.

$$\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{0:t-1}) = \mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$$

- $\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$ is the <span class="hl">transition model</span>. We also assume a <span class="hl">stationary</span> process: the same transition model holds for every $t$. The world changes, but its laws do not.

- A sequence of states with these properties is a <span class="hl">Markov chain</span>. Our transition model:

<div style="margin: 0.3rem auto 0 auto; width: 62%; font-size: 0.88em;">

| $\textit{Tired}_{t-1}$ | $P(\textit{tired}_t \mid \textit{Tired}_{t-1})$ | $P(\neg \textit{tired}_t \mid \textit{Tired}_{t-1})$ |
|---|---|---|
| true | 0.7 | 0.3 |
| false | 0.2 | 0.8 |

</div>

- Without evidence we can only predict. Starting from $P(\textit{tired}_0) = 0.3$:

$$P(\textit{tired}_1) = 0.7 \times 0.3 + 0.2 \times 0.7 = 0.35, \quad P(\textit{tired}_2) = 0.375, \quad P(\textit{tired}_3) = 0.3875, \;\ldots$$

- The prediction converges to the <span class="hl">stationary distribution</span>, here $P(\textit{tired}) = 0.4$, whatever the starting point: it satisfies $p = 0.7p + 0.2(1 - p)$.

</div>

---
layout: prism
heading: Hidden Markov Models
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A <span class="hl">hidden Markov model</span> (HMM): the state is hidden, and we see only evidence that depends on it.

<svg viewBox="0 0 520 150" style="width: 52%; display: block; margin: 0.2rem auto 0 auto;">
  <defs><marker id="hm-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <ellipse cx="70" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="70" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Tired<tspan style="font-size: 9px;" dy="3">0</tspan></text>
  <path d="M111 36 L148 36" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="190" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="190" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Tired<tspan style="font-size: 9px;" dy="3">1</tspan></text>
  <path d="M231 36 L268 36" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M190 55 L190 94" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="190" cy="114" rx="40" ry="18" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.4;"/>
  <text x="190" y="118.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Yawn<tspan style="font-size: 9px;" dy="3">1</tspan></text>
  <ellipse cx="310" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="310" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Tired<tspan style="font-size: 9px;" dy="3">2</tspan></text>
  <path d="M351 36 L388 36" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M310 55 L310 94" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="310" cy="114" rx="40" ry="18" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.4;"/>
  <text x="310" y="118.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Yawn<tspan style="font-size: 9px;" dy="3">2</tspan></text>
  <ellipse cx="430" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="430" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Tired<tspan style="font-size: 9px;" dy="3">3</tspan></text>
  <path d="M430 55 L430 94" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="430" cy="114" rx="40" ry="18" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.4;"/>
  <text x="430" y="118.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Yawn<tspan style="font-size: 9px;" dy="3">3</tspan></text>
  <text x="510" y="40" text-anchor="end" style="font-size: 14px; fill: currentColor;">…</text>
  <text x="6" y="118" style="font-size: 10.5px; fill: #c2410c; font-weight: 700;">observed</text>
  <text x="6" y="14" style="font-size: 10.5px; fill: #5c60a8; font-weight: 700;">hidden</text>
</svg>

- <span class="hl">Sensor Markov assumption</span>: the evidence depends only on the current state. $\mathbf{P}(\mathbf{E}_t \mid \mathbf{X}_t)$ is the <span class="hl">sensor model</span>.
  - $P(\textit{yawn}_t \mid \textit{tired}_t) = 0.8$, $\quad P(\textit{yawn}_t \mid \neg \textit{tired}_t) = 0.1$

- An HMM is the prior $\mathbf{P}(\mathbf{X}_0)$, the transition model, and the sensor model: five numbers here. It is a Bayesian network, so the joint distribution is a product.

$$\mathbf{P}(\mathbf{X}_{0:t}, \mathbf{E}_{1:t}) = \mathbf{P}(\mathbf{X}_0) \prod_{i=1}^{t} \mathbf{P}(\mathbf{X}_i \mid \mathbf{X}_{i-1})\, \mathbf{P}(\mathbf{E}_i \mid \mathbf{X}_i)$$

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Time and Uncertainty</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Filtering</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Inference Tasks in Temporal Models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Forward Algorithm</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Looking Forward and Back</span></p>
  </div>

</div>

---
layout: prism
heading: Inference Tasks in Temporal Models
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- With the evidence $\mathbf{e}_{1:t}$ observed so far, four questions can be asked.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.88em;">

| Task | Computes | Question in the example |
|---|---|---|
| <span class="hl">Filtering</span> | $\mathbf{P}(\mathbf{X}_t \mid \mathbf{e}_{1:t})$ | Is the classmate tired <span class="hl">today</span>, given all yawns so far? |
| <span class="hl">Prediction</span> | $\mathbf{P}(\mathbf{X}_{t+k} \mid \mathbf{e}_{1:t})$ for $k > 0$ | Will the classmate be tired in three days? |
| <span class="hl">Smoothing</span> | $\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t})$ for $k < t$ | Was the classmate tired <span class="hl">last Monday</span>, given what we saw since? |
| <span class="hl">Most likely explanation</span> | $\arg\max_{\mathbf{x}_{1:t}} P(\mathbf{x}_{1:t} \mid \mathbf{e}_{1:t})$ | Which sequence of tired and rested days explains the yawns best? |

</div>

- Filtering is what an agent needs in order to act: a <span class="hl">belief state</span> about the present. It is also called state estimation.

- Smoothing gives better estimates of the past than filtering did at the time, because it also uses later evidence.

- The most likely explanation is used for sequences: speech recognition (sounds to words), decoding of noisy signals, gene finding in DNA.

- All four can be computed in time linear in $t$, because of the Markov assumptions.

</div>

---
layout: prism
heading: "Filtering: The Forward Algorithm"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Filtering can be done <span class="hl">recursively</span>: the new belief is computed from the old belief and the new evidence. The history does not have to be stored.

$$\mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{e}_{1:t+1}) = \alpha\, \underbrace{\mathbf{P}(\mathbf{e}_{t+1} \mid \mathbf{X}_{t+1})}_{\text{update}} \; \underbrace{\sum_{\mathbf{x}_t} \mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{x}_t)\, P(\mathbf{x}_t \mid \mathbf{e}_{1:t})}_{\text{predict}}$$

- <span class="hl">Predict</span>: push the current belief through the transition model. This gives the belief about tomorrow before looking.

- <span class="hl">Update</span>: multiply by the sensor model for the evidence that actually arrived, and normalize.

- Day 1, with $P(\textit{tired}_0) = 0.3$ and the evidence $\textit{yawn}_1$:
  - Predict: $P(\textit{tired}_1) = 0.7 \times 0.3 + 0.2 \times 0.7 = 0.35$
  - Update: $\alpha \langle 0.8 \times 0.35,\; 0.1 \times 0.65 \rangle = \alpha \langle 0.28, 0.065 \rangle = \langle 0.812, 0.188 \rangle$

- One yawn raises the belief from 0.35 to <span class="hl">0.81</span>.

- Each step costs the same, however long the sequence is: constant time and memory per step. This is what makes filtering usable in a robot that runs for hours.

</div>

---
layout: prism
heading: "Exercise: Filtering by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The model: $P(\textit{tired}_t \mid \textit{tired}_{t-1}) = 0.7$, $\;P(\textit{tired}_t \mid \neg \textit{tired}_{t-1}) = 0.2$, $\;P(\textit{yawn} \mid \textit{tired}) = 0.8$, $\;P(\textit{yawn} \mid \neg \textit{tired}) = 0.1$.

- After day 1 (a yawn) the belief is $P(\textit{tired}_1 \mid \textit{yawn}_1) = 0.812$.

- (a) On day 2 the classmate yawns again. Compute $P(\textit{tired}_2 \mid \textit{yawn}_1, \textit{yawn}_2)$.

- (b) Suppose instead that there is <span class="hl">no</span> yawn on day 2. Compute $P(\textit{tired}_2 \mid \textit{yawn}_1, \neg \textit{yawn}_2)$.

- &#40;c&#41; After two yawns, you miss class on day 3 and observe nothing. What is your belief $P(\textit{tired}_3 \mid \textit{yawn}_1, \textit{yawn}_2)$?

- (d) Which is stronger evidence in this model: a yawn, or the absence of a yawn?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Filtering by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.972em;">

- Predict first, for both (a) and (b): $P(\textit{tired}_2 \mid \textit{yawn}_1) = 0.7 \times 0.812 + 0.2 \times 0.188 = 0.606$.

- (a) Update with a yawn:

$$\alpha \langle 0.8 \times 0.606,\; 0.1 \times 0.394 \rangle = \alpha \langle 0.485, 0.039 \rangle = \langle 0.925, 0.075 \rangle$$

- (b) Update with no yawn. The sensor model gives $P(\neg \textit{yawn} \mid \textit{tired}) = 0.2$ and $P(\neg \textit{yawn} \mid \neg \textit{tired}) = 0.9$.

$$\alpha \langle 0.2 \times 0.606,\; 0.9 \times 0.394 \rangle = \alpha \langle 0.121, 0.355 \rangle = \langle 0.255, 0.745 \rangle$$

- &#40;c&#41; No evidence means prediction only: $0.7 \times 0.925 + 0.2 \times 0.075 = 0.662$. Without new evidence the belief drifts back towards the stationary value 0.4.

- (d) A yawn multiplies the odds by $0.8 / 0.1 = 8$ in favor of tired. No yawn multiplies them by $0.9 / 0.2 = 4.5$ in favor of rested. The yawn is the stronger evidence, but one day without a yawn is enough to bring the belief from 0.61 down to <span class="hl">0.25</span>.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Time and Uncertainty</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Filtering</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Looking Forward and Back</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Prediction and Smoothing</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Most Likely Sequence</span></p>
  </div>

</div>

---
layout: prism
heading: Prediction and Smoothing
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Prediction</span> is filtering without the update step: apply the transition model again and again.
  - After two yawns: 0.925 today, then 0.662, 0.531, 0.466, ... towards 0.4.

- <span class="hl">Smoothing</span> estimates a past state with evidence from both sides.

$$\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t}) = \alpha\, \underbrace{\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:k})}_{\text{forward message}} \; \underbrace{\mathbf{P}(\mathbf{e}_{k+1:t} \mid \mathbf{X}_k)}_{\text{backward message}}$$

- The forward message is the filtered belief. The backward message is computed by a recursion that runs from $t$ back to $k$. Together they form the <span class="hl">forward–backward algorithm</span>.

- Example: three days with yawn, yawn, no yawn.

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.88em;">

| Day | 1 (yawn) | 2 (yawn) | 3 (no yawn) |
|---|---|---|---|
| Filtered $P(\textit{tired}_k \mid \mathbf{e}_{1:k})$ | 0.812 | 0.925 | 0.304 |
| Smoothed $P(\textit{tired}_k \mid \mathbf{e}_{1:3})$ | 0.896 | 0.869 | 0.304 |

</div>

- Day 1 goes up (the yawn of day 2 supports it), and day 2 goes down (day 3 looks rested). The last day has no later evidence.

</div>

---
layout: prism
heading: The Most Likely Sequence
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.882em;">

- The <span class="hl">Viterbi algorithm</span> finds the sequence of states that explains the evidence best. It is the forward algorithm with <span class="hl">max in place of sum</span>, in time linear in the length.
  - For every state of day $t$, keep the probability of the best path that ends in it, and remember which previous state that path came from.
  - At the end, start from the best final state and follow the pointers backwards.

$$m_{t+1}(\mathbf{x}_{t+1}) = P(\mathbf{e}_{t+1} \mid \mathbf{x}_{t+1}) \max_{\mathbf{x}_t} P(\mathbf{x}_{t+1} \mid \mathbf{x}_t)\, m_t(\mathbf{x}_t)$$

- Example: five days with yawn, yawn, <span class="hl">no yawn</span>, yawn, yawn.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| Day | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Filtered $P(\textit{tired})$ | 0.812 | 0.925 | 0.304 | 0.813 | 0.925 |
| Smoothed $P(\textit{tired})$ | 0.909 | 0.910 | 0.564 | 0.914 | 0.925 |
| Most likely sequence | tired | tired | <span class="hl">tired</span> | tired | tired |

</div>

- On day 3 itself the filter said "probably rested". With the days around it, the best explanation is one tired week with one day without a yawn: tiredness tends to persist.

</div>

---
layout: prism
heading: "Playground: A Hidden Markov Model"
---

<HmmPlayground lang="en" />

---
layout: prism
heading: "Lab: Filtering, Smoothing, and Viterbi"
---

<div style="font-size: 0.82em;">

<PyRunner>

```python
prior = 0.3                                    # P(tired on day 0)
trans = {True: 0.7, False: 0.2}                # P(tired today | tired yesterday?)
sensor = {True: 0.8, False: 0.1}               # P(yawn | tired?)
def likelihood(yawn, tired):
    return sensor[tired] if yawn else 1 - sensor[tired]
def forward(belief, yawn):                     # one step of filtering: predict, update, normalize
    predicted = trans[True] * belief + trans[False] * (1 - belief)
    a, b = likelihood(yawn, True) * predicted, likelihood(yawn, False) * (1 - predicted)
    return a / (a + b)
def smooth(evidence):                          # forward-backward algorithm
    f, filtered = prior, []
    for yawn in evidence: f = forward(f, yawn); filtered.append(f)
    b, smoothed = (1.0, 1.0), [0.0] * len(evidence)          # backward message for (tired, rested)
    for k in range(len(evidence) - 1, -1, -1):
        a, c = filtered[k] * b[0], (1 - filtered[k]) * b[1]
        smoothed[k] = a / (a + c)
        lt, lr = likelihood(evidence[k], True) * b[0], likelihood(evidence[k], False) * b[1]
        b = (lt * trans[True] + lr * (1 - trans[True]), lt * trans[False] + lr * (1 - trans[False]))
    return filtered, smoothed
def viterbi(evidence):
    m, pointers = {True: prior, False: 1 - prior}, []
    step = lambda prev, cur: trans[prev] if cur else 1 - trans[prev]
    for yawn in evidence:
        best = {x: max((True, False), key=lambda p: m[p] * step(p, x)) for x in (True, False)}
        m = {x: likelihood(yawn, x) * m[best[x]] * step(best[x], x) for x in (True, False)}
        pointers.append(best)
    x = max(m, key=m.get); path = [x]
    for best in reversed(pointers[1:]): x = best[x]; path.append(x)
    return path[::-1]
evidence = [True, True, False, True, True]     # yawn, yawn, no yawn, yawn, yawn
filtered, smoothed = smooth(evidence)
print("filtered:", [round(p, 3) for p in filtered])
print("smoothed:", [round(p, 3) for p in smoothed])
print("most likely sequence:", ["tired" if x else "rested" for x in viterbi(evidence)])
```

</PyRunner>

</div>

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Temporal models use one copy of the state and evidence variables per time step. The <span class="hl">Markov assumption</span> and a stationary <span class="hl">transition model</span> keep them finite.

- A <span class="hl">hidden Markov model</span> has a hidden state and a <span class="hl">sensor model</span> for the evidence.

- <span class="hl">Filtering</span> keeps a belief about the present by repeating predict and update. Its cost per step is constant.

- <span class="hl">Prediction</span> converges to the stationary distribution. <span class="hl">Smoothing</span> improves estimates of the past with later evidence (forward–backward).

- The <span class="hl">Viterbi algorithm</span> finds the most likely sequence of states by replacing the sum of filtering with a max.

- So far the agent only watches. In the second session it acts: its actions change the state, and it must choose them well over many steps.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 10 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Utility · Markov Decision Processes · Value Iteration</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Utility</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Preferences and Expected Utility</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Sequential Decision Problems</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Markov Decision Processes</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Value Iteration</span></p>
  </div>

</div>

---
layout: prism
heading: Preferences and Expected Utility
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- W07: an agent that is uncertain about outcomes should choose the action with the <span class="hl">maximum expected utility</span> (MEU).

$$EU(a) = \sum_{s'} P(\text{RESULT}(a) = s')\, U(s'), \qquad a^* = \arg\max_a EU(a)$$

- Where does the utility function $U$ come from? From the agent's <span class="hl">preferences</span>.
  - A <span class="hl">lottery</span> is a set of outcomes with probabilities: $[0.8, A;\; 0.2, B]$.
  - If the preferences between lotteries obey a few consistency rules (for example transitivity: if $A$ is preferred to $B$ and $B$ to $C$, then $A$ is preferred to $C$), then a function $U$ exists such that the agent behaves as if it maximized expected utility.
  - An agent that violates the rules can be exploited: with intransitive preferences it would pay to go around in circles.

- Utility is not money. Most people prefer a sure 500,000 won to a coin flip for 1,000,000 won: the second half million adds less utility than the first. This is <span class="hl">risk aversion</span>.

- Utilities are defined only up to a positive linear transformation: $U' = aU + b$ with $a > 0$ leads to the same decisions.

- One decision is easy to evaluate. The hard case is a <span class="hl">sequence</span> of decisions, where the reward comes late and every action changes what is possible afterwards.

</div>

---
layout: prism
heading: Sequential Decision Problems
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- A robot in a 4 × 3 grid. Reaching (4,3) gives +1 and entering (2,3) gives −1, and both end the episode. (3,2) is a wall.

- Actions are <span class="hl">stochastic</span>. The robot goes in the intended direction with probability 0.8 and slips to the left or right of it with probability 0.1 each. Bumping into a wall leaves it where it is.

- A <span class="hl">Markov decision process</span> (MDP)
  - A set of states $S$ with an initial state $s_0$
  - The actions $\text{ACTIONS}(s)$ of each state
  - A transition model $P(s' \mid s, a)$
  - A reward function $R(s, a, s')$

- Here every transition from a nonterminal state has the reward −0.04. It is a reason to finish soon.

- A fixed sequence of actions cannot solve the problem: a slip puts the robot somewhere else.

</div>
<div>

<svg viewBox="0 0 278 216" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="163.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">start</text>
  <rect x="24" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="24" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="86" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="86" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="86" y="4" width="62" height="62" style="fill: #fef2f2; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #dc2626;">−1</text>
  <rect x="148" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="148" y="66" width="62" height="62" style="fill: #6b7280; stroke: #374151; stroke-width: 1;"/>
  <rect x="148" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="210" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="210" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="210" y="4" width="62" height="62" style="fill: #ecfdf5; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #4ba08f;">+1</text>
  <text x="55.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="117.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="179.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="241.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="163.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="101.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="39.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Utility</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Markov Decision Processes</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Policies and Discounted Rewards</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Bellman Equation</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Value Iteration</span></p>
  </div>

</div>

---
layout: prism
heading: Policies and Discounted Rewards
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.848em;">

- The solution of an MDP is a <span class="hl">policy</span> $\pi$: a function that gives an action $\pi(s)$ for <span class="hl">every</span> state. Whatever happens, the agent knows what to do next.
  - Compare with search (W02), whose solution was one fixed path.

- Following a policy gives a random sequence of states and rewards. The quality of a policy is its <span class="hl">expected utility</span>, and an <span class="hl">optimal policy</span> $\pi^*$ has the highest expected utility.

- The utility of a sequence is the sum of its rewards, with <span class="hl">discounting</span>: a reward that arrives $t$ steps later counts $\gamma^t$ times as much, with a discount factor $0 \le \gamma \le 1$.

$$U(s_0, a_0, s_1, a_1, s_2, \ldots) = R(s_0, a_0, s_1) + \gamma R(s_1, a_1, s_2) + \gamma^2 R(s_2, a_2, s_3) + \cdots$$

- Why discount?
  - Sooner is usually better than later: for people, for money (interest), and for a robot that may break down.
  - With $\gamma < 1$ and bounded rewards the sum stays finite even for infinite sequences: at most $R_{\max} / (1 - \gamma)$.

- The <span class="hl">utility of a state</span> $U(s)$ is the expected discounted sum of rewards when the agent starts in $s$ and acts optimally. It is the long-term value of being in $s$, in contrast to the short-term reward.

</div>

---
layout: prism
heading: The Bellman Equation
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.828em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The utility of a state is tied to the utilities of its neighbors: choose the best action, and take the expected value of the reward now plus the discounted utility of the next state.

$$U(s) = \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U(s') \big]$$

- This is the <span class="hl">Bellman equation</span>. There is one equation for every state.

- Given the utilities, the optimal policy needs to look ahead only one step.

$$\pi^*(s) = \arg\max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U(s') \big]$$

- Right: the utilities and the optimal policy of the grid for $\gamma = 0.9$ and the reward −0.04.
  - In (2,2) the robot goes down, because going up would enter −1.
  - (3,3) is one step from +1, but its utility is 0.83: the robot may slip, and every step costs something.

</div>
<div>

<svg viewBox="0 0 278 216" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <text x="55.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="24" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="94.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.225</text>
  <text x="55.0" y="113.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↓</text>
  <rect x="24" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="32.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.035</text>
  <text x="55.0" y="51.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↓</text>
  <rect x="86" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.409</text>
  <text x="117.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="86" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="94.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <text x="117.0" y="113.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↓</text>
  <rect x="86" y="4" width="62" height="62" style="fill: #fef2f2; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #dc2626;">−1</text>
  <rect x="148" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.535</text>
  <text x="179.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="148" y="66" width="62" height="62" style="fill: #6b7280; stroke: #374151; stroke-width: 1;"/>
  <rect x="148" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="32.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <text x="179.0" y="51.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="210" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.665</text>
  <text x="241.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↑</text>
  <rect x="210" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="94.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <text x="241.0" y="113.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↑</text>
  <rect x="210" y="4" width="62" height="62" style="fill: #ecfdf5; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #4ba08f;">+1</text>
  <text x="55.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="117.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="179.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="241.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="163.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="101.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="39.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: "Exercise: A Bellman Update by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.877em;">

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Right: the utilities of the grid. $\gamma = 0.9$, the reward of every transition is −0.04, and the robot slips with probability 0.1 to each side.

- Look at the state <span class="hl">(1,3)</span>, the top-left square. Its right neighbor is the −1 state, and there are walls above and to the left.

- (a) Compute $\sum_{s'} P(s' \mid s, a)\, [R + \gamma U(s')]$ for the action "down". There are three possible outcomes.

- (b) Compute the same for the action "up".

- &#40;c&#41; The value of "left" is 0.009 and that of "right" is −0.737. Which action is optimal, and what is $U(1,3)$ according to the Bellman equation?

- (d) Why is "left", towards a wall, better than "up"?

</div>
<div>

<svg viewBox="0 0 278 216" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <rect x="24" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="101.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.225</text>
  <rect x="24" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="39.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.035</text>
  <rect x="86" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.409</text>
  <rect x="86" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="101.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <rect x="86" y="4" width="62" height="62" style="fill: #fef2f2; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #dc2626;">−1</text>
  <rect x="148" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.535</text>
  <rect x="148" y="66" width="62" height="62" style="fill: #6b7280; stroke: #374151; stroke-width: 1;"/>
  <rect x="148" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="39.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <rect x="210" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.665</text>
  <rect x="210" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="101.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <rect x="210" y="4" width="62" height="62" style="fill: #ecfdf5; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #4ba08f;">+1</text>
  <text x="55.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="117.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="179.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="241.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="163.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="101.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="39.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
</svg>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: A Bellman Update by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- For each outcome, $R + \gamma U(s')$:
  - moving to (1,2): $-0.04 + 0.9 \times 0.225 = 0.1625$
  - staying in (1,3) after bumping into a wall: $-0.04 + 0.9 \times 0.035 = -0.0085$
  - entering (2,3): $-0.04 + 0.9 \times (-1) = -0.94$

- (a) "Down": 0.8 down to (1,2), 0.1 left (wall, stay), 0.1 right into −1.

$$0.8 \times 0.1625 + 0.1 \times (-0.0085) + 0.1 \times (-0.94) = 0.130 - 0.001 - 0.094 = 0.035$$

- (b) "Up": 0.8 up (wall, stay), 0.1 left (wall, stay), 0.1 right into −1.

$$0.9 \times (-0.0085) + 0.1 \times (-0.94) = -0.008 - 0.094 = -0.102$$

- &#40;c&#41; The values are down 0.035, left 0.009, up −0.102, right −0.737. The optimal action is <span class="hl">down</span>, and $U(1,3) = 0.035$, which agrees with the figure.

- (d) Both mostly bump into a wall. But a slip from "up" can go right into −1, whereas the slips from "left" go up (a wall) or down (a good square). "Left" has <span class="hl">no risk</span> of entering −1.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Utility</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Markov Decision Processes</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Value Iteration</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Repeated Bellman Updates</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">From Utilities to a Policy</span></p>
  </div>

</div>

---
layout: prism
heading: Value Iteration
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- The Bellman equations are not linear because of the max, so they are solved by iteration. <span class="hl">Value iteration</span>: start with $U_0(s) = 0$ for all states. Apply the <span class="hl">Bellman update</span> to all states at once, and repeat.

$$U_{i+1}(s) \leftarrow \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U_i(s') \big]$$

- Information spreads outwards from the rewards, one step per iteration.

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.88em;">

| Iteration | (3,3) | (4,2) | (3,1) | (1,1) |
|---|---|---|---|---|
| 1 | −0.040 | −0.040 | −0.040 | −0.040 |
| 2 | 0.673 | 0.673 | −0.076 | −0.076 |
| 5 | 0.828 | 0.828 | 0.412 | −0.164 |
| 26 (converged) | 0.829 | 0.829 | 0.535 | 0.302 |

</div>

- With $\gamma < 1$ the update is a <span class="hl">contraction</span>: every iteration reduces the largest error by the factor $\gamma$. Value iteration always converges to the unique solution of the Bellman equations.

</div>

---
layout: prism
heading: From Utilities to a Policy
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.821em;">

- The optimal policy depends on the balance between risk and reward. Changing the reward of each step changes the behavior (measured with the playground of the next slide).

<div style="margin: 0.4rem auto 0 auto; width: 92%; font-size: 0.88em;">

| Reward per step | Policy in (1,3), next to the −1 state | Behavior |
|---|---|---|
| 0 | down, $U = 0.254$ | no hurry: take the long, safe way around |
| −0.04 | down, $U = 0.035$ | the same route, with lower utilities |
| −0.5 | <span class="hl">right</span>, into −1, $U = -1.53$ | life is so costly that ending at once is better than the long walk to +1 |

</div>

- <span class="hl">Policy iteration</span> is an alternative to value iteration. It alternates two steps until the policy stops changing.
  - Policy evaluation: compute the utilities of the current policy. Without the max these are linear equations.
  - Policy improvement: in every state choose the action that looks best with these utilities.

- Both algorithms need the <span class="hl">model</span>: the transition probabilities and the rewards. When the agent does not know them, it must learn from experience. That is <span class="hl">reinforcement learning</span> (W13).

- When the state is not fully observable, the agent must act on a belief state, as in Session A. This combination is a partially observable MDP (POMDP), and it is much harder.

</div>

---
layout: prism
heading: "Playground: Value Iteration"
---

<div style="font-size: 0.858em;">

<MdpPlayground lang="en" />

</div>

---
layout: prism
heading: "Lab: Value Iteration in Python"
---

<div style="font-size: 0.967em;">

<PyRunner>

```python
W, H, WALL = 4, 3, {(3, 2)}
TERMINAL = {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
def go(s, direction):                                     # deterministic move; bumping into a wall stays
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def q_value(s, a, U, reward, gamma, slip=0.1):            # sum over s' of P(s' | s, a) [R + gamma U(s')]
    outcomes = [(a, 1 - 2 * slip), (SIDES[a][0], slip), (SIDES[a][1], slip)]
    return sum(p * (reward + gamma * U[go(s, d)]) for d, p in outcomes)
def value_iteration(reward=-0.04, gamma=0.9, eps=1e-6):
    U, iterations = {s: 0.0 for s in states}, 0
    while True:
        best = lambda s: max(q_value(s, a, U, reward, gamma) for a in MOVE)       # the Bellman update
        new = {s: TERMINAL[s] if s in TERMINAL else best(s) for s in states}
        iterations += 1
        if max(abs(new[s] - U[s]) for s in states) < eps:
            return new, iterations
        U = new
def show(reward):
    U, n = value_iteration(reward)
    policy = {s: max(MOVE, key=lambda a: q_value(s, a, U, reward, 0.9)) for s in states if s not in TERMINAL}
    print(f"reward per step {reward}: converged after {n} iterations")
    for y in (3, 2, 1):
        cell = lambda x: f"{U[(x, y)]:6.3f} {policy.get((x, y), ''):5s}" if (x, y) in states else "   wall     "
        print("   " + " | ".join(cell(x) for x in range(1, W + 1)))
show(-0.04)
show(-0.5)
```

</PyRunner>

</div>

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A rational agent maximizes <span class="hl">expected utility</span>. Utilities express preferences, including the attitude to risk.

- A <span class="hl">Markov decision process</span> has states, actions, a transition model $P(s' \mid s, a)$, and rewards. Its solution is a <span class="hl">policy</span>: an action for every state.

- The <span class="hl">Bellman equation</span> ties the utility of a state to the utilities of its successors. <span class="hl">Value iteration</span> solves it by repeated updates, and it always converges for $\gamma < 1$.

- The optimal policy follows from the utilities by a one-step look-ahead, and it balances risk against reward.

- <span class="hl">Next week (W11)</span>: learning from examples
  - Session A: forms of learning, supervised learning, decision trees
  - Session B: model selection, linear regression and classification
  - Reading: textbook Sections 19.1–19.4 and 19.6

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
