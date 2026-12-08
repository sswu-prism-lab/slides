---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 11
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-11-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 11: Learning from Examples</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span class="text-gray-900 dark:text-gray-100">Learning from Examples</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Learning from Examples</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Decision Trees</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Generalization</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Model Selection</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Linear Regression</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Linear Classification</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Learning from Examples</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Forms of Learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Supervised Learning</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Decision Trees</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Generalization</span></p>
  </div>

</div>

---
layout: prism
heading: Forms of Learning
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Until now a designer gave the agent everything: the heuristic, the rules of the knowledge base, the probabilities of the network. An agent is <span class="hl">learning</span> if it improves its performance by observing the world.

- Why let an agent learn?
  - The designer cannot foresee every situation the agent will meet.
  - The world changes over time.
  - Often nobody knows how to write the program at all. We recognize faces easily, but we cannot say how.

- Any part of an agent can be learned: the transition model, a utility function, a mapping from percepts to actions.

- Three kinds of <span class="hl">feedback</span> give three kinds of learning.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| Kind | What the agent gets | Example |
|---|---|---|
| <span class="hl">Supervised learning</span> | input–output pairs with the correct output (the label) | photos labeled "cat" or "dog" |
| <span class="hl">Unsupervised learning</span> | inputs only, with no labels | grouping customers into clusters |
| <span class="hl">Reinforcement learning</span> | rewards and punishments after its actions | winning or losing a game (W13) |

</div>

- This week and the next two are about supervised learning, the most widely used form.

</div>

---
layout: prism
heading: Supervised Learning
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.867em;">

- Given a <span class="hl">training set</span> of $N$ examples $(x_1, y_1), \ldots, (x_N, y_N)$, where each $y_j = f(x_j)$ comes from an unknown function $f$, find a function $h$ that approximates $f$.

- $h$ is a <span class="hl">hypothesis</span>, chosen from a <span class="hl">hypothesis space</span> $\mathcal{H}$: all decision trees, all straight lines, all neural networks of a given shape.

- Two kinds of problems
  - <span class="hl">Classification</span>: the output is one of a finite set of values. Pass or fail, spam or not, a digit from 0 to 9.
  - <span class="hl">Regression</span>: the output is a number. A score, a price, tomorrow's temperature.

- What counts is not the training set. A hypothesis is good if it <span class="hl">generalizes</span>: it predicts the outputs of examples that it has never seen. We measure this on a separate <span class="hl">test set</span>.

- A hypothesis that agrees with all training examples is <span class="hl">consistent</span>. Usually many hypotheses are consistent, and we must choose among them.
  - <span class="hl">Ockham's razor</span>: prefer the simplest hypothesis that agrees with the data.
  - A larger hypothesis space can fit more functions, but it is also easier to fit the noise. This trade-off is the theme of the whole week.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Learning from Examples</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Decision Trees</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Trees as Hypotheses</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Entropy and Information Gain</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Generalization</span></p>
  </div>

</div>

---
layout: prism
heading: Decision Trees
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.25fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The problem: will a student pass the next quiz? The records of 12 earlier students are the training set.

- Four attributes
  - Hours: hours of study (low, med, high)
  - Attended: came to the last class
  - Slept: slept well the night before
  - Coffee: had coffee before the quiz

- The output: pass (6 students) or fail (6 students).

- A <span class="hl">decision tree</span> reaches a decision by testing attributes one after another.
  - Internal node: a test of one attribute
  - Branch: a value of that attribute
  - Leaf: the output

- A decision tree is a hypothesis that people can read. Each path from the root to a leaf is one "if ... then" rule.

</div>
<div>

<div style="font-size: 0.74em; width: 100%; margin: 0 auto;">

| # | Hours | Attended | Slept | Coffee | Pass |
|---|---|---|---|---|---|
| 1 | high | yes | yes | no | <span class="hl">yes</span> |
| 2 | high | no | yes | yes | <span class="hl">yes</span> |
| 3 | high | yes | no | yes | <span class="hl">yes</span> |
| 4 | high | no | no | no | <span class="hl">yes</span> |
| 5 | med | yes | yes | yes | <span class="hl">yes</span> |
| 6 | med | yes | no | no | <span class="hl">yes</span> |
| 7 | med | no | yes | no | no |
| 8 | med | no | no | yes | no |
| 9 | low | yes | yes | no | no |
| 10 | low | no | yes | yes | no |
| 11 | low | yes | no | yes | no |
| 12 | low | no | no | no | no |

</div>

</div>
</div>

</div>

---
layout: prism
heading: Learning a Decision Tree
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

- Many trees agree with the 12 examples. Finding the smallest one is computationally hard, so the tree is built <span class="hl">greedily</span>.

- The algorithm: choose the attribute that splits the examples best and test it. Each value gives a subset of the examples, and the procedure is repeated recursively on every subset.

- Four cases stop the recursion.
  - All remaining examples have the same output: make a leaf with that output.
  - No examples are left: use the majority output of the parent node.
  - No attributes are left but the outputs are mixed (noise): use the majority output.
  - Otherwise: choose the best attribute and split further.

- Right: the tree learned from our data. It classifies all 12 examples correctly, and it <span class="hl">does not use</span> Slept and Coffee. Irrelevant attributes are ignored automatically.

</div>
<div>

<svg viewBox="0 0 330 230" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M165 40 L55 96" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="100.0" y="72.0" text-anchor="end" style="font-size: 10.5px; fill: #6b7280;">low</text>
  <path d="M165 40 L165 96" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="175.0" y="72.0" text-anchor="start" style="font-size: 10.5px; fill: #6b7280;">med</text>
  <path d="M165 40 L275 96" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="230.0" y="72.0" text-anchor="start" style="font-size: 10.5px; fill: #6b7280;">high</text>
  <path d="M165 124 L110 186" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="127.5" y="159.0" text-anchor="end" style="font-size: 10.5px; fill: #6b7280;">no</text>
  <path d="M165 124 L220 186" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="202.5" y="159.0" text-anchor="start" style="font-size: 10.5px; fill: #6b7280;">yes</text>
  <rect x="121" y="12" width="88" height="28" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="165" y="30.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Hours?</text>
  <rect x="11" y="96" width="88" height="28" rx="14" style="fill: #fef2f2; stroke: #dc2626; stroke-width: 1.5;"/>
  <text x="55" y="114.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">fail</text>
  <rect x="121" y="96" width="88" height="28" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="165" y="114.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Attended?</text>
  <rect x="231" y="96" width="88" height="28" rx="14" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="275" y="114.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">pass</text>
  <rect x="66" y="186" width="88" height="28" rx="14" style="fill: #fef2f2; stroke: #dc2626; stroke-width: 1.5;"/>
  <text x="110" y="204.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">fail</text>
  <rect x="176" y="186" width="88" height="28" rx="14" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="220" y="204.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">pass</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Entropy and Information Gain
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.863em;">

- A good attribute splits the examples into subsets that are as <span class="hl">pure</span> as possible: all pass or all fail.

- <span class="hl">Entropy</span> measures the uncertainty of a random variable in bits. For a Boolean variable that is true with probability $q$:

$$B(q) = -\big(q \log_2 q + (1 - q) \log_2 (1 - q)\big), \qquad B(0.5) = 1, \quad B(1) = B(0) = 0, \quad B(2/3) = 0.918$$

- The training set has 6 pass and 6 fail: $B(6/12) = 1$ bit. Testing an attribute $A$ leaves a <span class="hl">remainder</span>: the weighted average of the entropies of the subsets. The <span class="hl">information gain</span> is the reduction of entropy.

$$\textit{Gain}(A) = B\Big(\frac{p}{p + n}\Big) - \sum_{k} \frac{p_k + n_k}{p + n}\, B\Big(\frac{p_k}{p_k + n_k}\Big)$$

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.86em;">

| Attribute | Subsets (pass, fail) | Remainder | Gain |
|---|---|---|---|
| Hours | low (0, 4), med (2, 2), high (4, 0) | $\frac{4}{12} \times 0 + \frac{4}{12} \times 1 + \frac{4}{12} \times 0 = 0.333$ | <span class="hl">0.667</span> |
| Slept, Coffee | yes (3, 3), no (3, 3) | $\frac{6}{12} \times 1 + \frac{6}{12} \times 1 = 1$ | 0 |

</div>

- The algorithm chooses the attribute with the largest gain: <span class="hl">Hours</span>. Attended is left for the exercise.

</div>

---
layout: prism
heading: "Exercise: Information Gain by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.887em;">

<div style="display: grid; grid-template-columns: 1.35fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Use the training set on the right. $B(1/2) = 1$, $B(1/3) = B(2/3) = 0.918$, $B(0) = B(1) = 0$.

- (a) Compute the information gain of the attribute Attended at the root. First count how many students who attended passed and failed, and the same for those who did not.

- (b) After the split on Hours at the root, look only at the 4 examples with Hours = med (numbers 5 to 8). Compute the gains of Attended, Slept, and Coffee in this subset. Which attribute is chosen?

- &#40;c&#41; Classify two students with the finished tree.
  - Hours = med, attended, slept badly, had coffee
  - Hours = low, attended, slept well, no coffee

</div>
<div>

<div style="font-size: 0.7em; width: 100%; margin: 0 auto;">

| # | Hours | Attended | Slept | Coffee | Pass |
|---|---|---|---|---|---|
| 1 | high | yes | yes | no | <span class="hl">yes</span> |
| 2 | high | no | yes | yes | <span class="hl">yes</span> |
| 3 | high | yes | no | yes | <span class="hl">yes</span> |
| 4 | high | no | no | no | <span class="hl">yes</span> |
| 5 | med | yes | yes | yes | <span class="hl">yes</span> |
| 6 | med | yes | no | no | <span class="hl">yes</span> |
| 7 | med | no | yes | no | no |
| 8 | med | no | no | yes | no |
| 9 | low | yes | yes | no | no |
| 10 | low | no | yes | yes | no |
| 11 | low | yes | no | yes | no |
| 12 | low | no | no | no | no |

</div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Information Gain by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

- (a) Attended = yes: examples 1, 3, 5, 6, 9, 11 with 4 pass and 2 fail. Attended = no: 2 pass and 4 fail.

$$\textit{Gain}(\textit{Attended}) = 1 - \Big( \frac{6}{12} B(4/6) + \frac{6}{12} B(2/6) \Big) = 1 - 0.918 = 0.082$$

- Attending helps a little, but far less than Hours (0.667). The root stays Hours.

- (b) The subset has 2 pass and 2 fail, so its entropy is 1 bit.
  - Attended: yes (2 pass, 0 fail), no (0 pass, 2 fail). Both subsets are pure, the remainder is 0, and the gain is <span class="hl">1</span>.
  - Slept: yes (1, 1), no (1, 1). Gain 0. Coffee: yes (1, 1), no (1, 1). Gain 0.
  - Attended is chosen, and both of its branches become leaves.

- &#40;c&#41; The first student: Hours = med, then Attended = yes: <span class="hl">pass</span>. The second: Hours = low: <span class="hl">fail</span>. Slept and Coffee are never looked at.

- The same attribute can be nearly useless at one node (0.082 at the root) and decisive at another (1 in the subset). Information gain is always measured on the examples that reach the node.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Learning from Examples</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Decision Trees</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Generalization</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Overfitting</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Pruning</span></p>
  </div>

</div>

---
layout: prism
heading: Overfitting and Pruning
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Our tree is perfect on the training set. Is that good news? Suppose one record is wrong: student 9 (low hours) is marked "pass" by mistake.
  - The algorithm grows new branches below "low" to fit this one example, with tests of Attended and Slept.
  - The tree is again perfect on the training set, and worse on new students.

- <span class="hl">Overfitting</span>: the hypothesis fits peculiarities of the training set (noise, coincidences) that do not hold in general.
  - It becomes more likely with more attributes and a larger hypothesis space, and less likely with more training examples.

- <span class="hl">Pruning</span> fights overfitting in decision trees.
  - Grow the full tree. Then look at each test node that has only leaves below it.
  - If the test is not clearly better than chance (a statistical significance test on its information gain), replace the node by a leaf with the majority output.
  - Repeat until every remaining test is significant.

- Alternatives: stop early (limit the depth, or require a minimum number of examples per leaf). These limits are hyperparameters, chosen with a validation set (second session).

- A single tree is readable and fast but unstable: small changes of the data can change it completely. Next week: many trees together.

</div>

---
layout: prism
heading: "Playground: Growing a Decision Tree"
---

<TreePlayground lang="en" />

---
layout: prism
heading: "Lab: Learning a Decision Tree"
---

<div style="font-size: 0.859em;">

<PyRunner>

```python
from math import log2
from collections import Counter
attributes = ["Hours", "Attended", "Slept", "Coffee"]
data = [("high", "yes", "yes", "no", "pass"), ("high", "no", "yes", "yes", "pass"), ("high", "yes", "no", "yes", "pass"),
        ("high", "no", "no", "no", "pass"), ("med", "yes", "yes", "yes", "pass"), ("med", "yes", "no", "no", "pass"),
        ("med", "no", "yes", "no", "fail"), ("med", "no", "no", "yes", "fail"), ("low", "yes", "yes", "no", "fail"),
        ("low", "no", "yes", "yes", "fail"), ("low", "yes", "no", "yes", "fail"), ("low", "no", "no", "no", "fail")]
def entropy(examples):
    counts = Counter(e[-1] for e in examples)
    return -sum(c / len(examples) * log2(c / len(examples)) for c in counts.values())
def gain(examples, i):                                      # information gain of attribute number i
    remainder = 0.0
    for value, count in Counter(e[i] for e in examples).items():
        remainder += count / len(examples) * entropy([e for e in examples if e[i] == value])
    return entropy(examples) - remainder
def learn(examples, available, parent_majority=None):
    if not examples:
        return parent_majority
    majority = Counter(e[-1] for e in examples).most_common(1)[0][0]
    if len({e[-1] for e in examples}) == 1 or not available:
        return majority
    best = max(available, key=lambda i: gain(examples, i))  # the attribute with the largest gain
    rest = [i for i in available if i != best]
    values = sorted({e[best] for e in data})
    return (best, {v: learn([e for e in examples if e[best] == v], rest, majority) for v in values})
def show(tree, indent="  "):
    if isinstance(tree, str):
        print(indent + "-> " + tree); return
    for value, subtree in tree[1].items():
        print(f"{indent}{attributes[tree[0]]} = {value}"); show(subtree, indent + "    ")
for i, name in enumerate(attributes):
    print(f"gain({name}) = {gain(data, i):.3f}")
show(learn(data, [0, 1, 2, 3]))
```

</PyRunner>

</div>

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- An agent <span class="hl">learns</span> if it improves its performance from observations. The kind of feedback gives supervised, unsupervised, and reinforcement learning.

- <span class="hl">Supervised learning</span> finds a hypothesis $h$ in a hypothesis space that approximates an unknown function from labeled examples. Classification has discrete outputs, and regression has numeric outputs.

- A <span class="hl">decision tree</span> tests attributes one after another. It is learned greedily by choosing, at every node, the attribute with the largest <span class="hl">information gain</span>.

- <span class="hl">Entropy</span> measures how mixed a set of examples is. A good test produces pure subsets.

- A hypothesis that fits the training set perfectly can still be bad: <span class="hl">overfitting</span>. <span class="hl">Pruning</span> and early stopping keep trees small.

- The goal is <span class="hl">generalization</span> to new examples. The second session shows how to measure it and how to choose a model.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 11 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Model Selection · Linear Regression · Linear Classification</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Model Selection</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Underfitting and Overfitting</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Validation and Cross-Validation</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Linear Regression</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Linear Classification</span></p>
  </div>

</div>

---
layout: prism
heading: Underfitting and Overfitting
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Example: 10 training points from an unknown curve with noise. We fit polynomials of degree 1 to 9 by least squares and measure the mean squared error on the training points and on 10 other points.

<div style="margin: 0.4rem auto 0 auto; width: 80%; font-size: 0.88em;">

| Degree | 1 | 2 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|---|
| Training error | 0.328 | 0.322 | 0.040 | 0.030 | 0.024 | 0.000 |
| Error on new points | 0.208 | 0.217 | <span class="hl">0.015</span> | 0.027 | 0.055 | 0.510 |

</div>

- The training error <span class="hl">always goes down</span> as the model becomes more complex. With degree 9 the curve passes through all 10 points exactly.

- The error on new points first goes down and then <span class="hl">up again</span>.
  - Degree 1 or 2: <span class="hl">underfitting</span>. The model is too simple to follow the pattern. Both errors are high.
  - Degree 9: <span class="hl">overfitting</span>. The model follows the noise. The training error is zero, and the error on new points is the worst of all.
  - Degree 3 is the best balance here.

- <span class="hl">Model selection</span>: choose the complexity of the hypothesis space (the degree, the depth of a tree, the size of a network) so that the error on new data is smallest. The training error cannot be used for this choice.

</div>

---
layout: prism
heading: Validation and Cross-Validation
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.844em;">

- The data are divided into three parts with three different jobs.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.88em;">

| Set | Used for | How often |
|---|---|---|
| <span class="hl">Training set</span> | fitting the parameters of each candidate model | many times |
| <span class="hl">Validation set</span> | comparing the candidates and choosing the hyperparameters | many times |
| <span class="hl">Test set</span> | the final, unbiased estimate of the chosen model | <span class="hl">once</span> |

</div>

- <span class="hl">Hyperparameters</span> are settings of the learning algorithm that are not learned from the training set: the degree of the polynomial, the maximum depth of a tree, the learning rate.

- If the test set is used to make any choice, it stops being a fair estimate. Looking at it early is called <span class="hl">peeking</span>. It is the most common mistake in machine learning.

- When data are scarce, <span class="hl">$k$-fold cross-validation</span> uses every example for both training and validation.
  - Split the data into $k$ equal parts (typically $k = 5$ or 10).
  - Train $k$ times, each time on $k - 1$ parts, and validate on the remaining part.
  - Average the $k$ validation errors.

</div>

---
layout: prism
heading: "Playground: Model Selection"
---

<FitPlayground lang="en" />

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Model Selection</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Linear Regression</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Loss Functions and Regularization</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Gradient Descent</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Linear Classification</span></p>
  </div>

</div>

---
layout: prism
heading: Loss Functions and Regularization
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.822em;">

- A <span class="hl">loss function</span> $L(y, \hat{y})$ gives the cost of predicting $\hat{y}$ when the correct answer is $y$.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| Loss | Definition | Typical use |
|---|---|---|
| Absolute loss $L_1$ | $\lvert y - \hat{y} \rvert$ | regression, robust to outliers |
| Squared loss $L_2$ | $(y - \hat{y})^2$ | regression |
| 0/1 loss | 0 if $y = \hat{y}$, else 1 | classification (the error rate) |

</div>

- Learning minimizes the <span class="hl">empirical loss</span>: the average loss over the training examples.

$$h^* = \arg\min_{h \in \mathcal{H}} \frac{1}{N} \sum_{j=1}^{N} L(y_j, h(x_j))$$

- <span class="hl">Regularization</span> adds a penalty for complexity, so that simple hypotheses are preferred unless the data clearly ask for more.

$$\textit{Cost}(h) = \textit{EmpLoss}(h) + \lambda\, \textit{Complexity}(h)$$

- For linear models the complexity is usually the size of the weights, $\sum_i w_i^2$. The hyperparameter $\lambda$ controls the balance and is chosen with the validation set.

</div>

---
layout: prism
heading: Linear Regression
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">Linear regression</span>: the hypotheses are straight lines $h_{\mathbf{w}}(x) = w_1 x + w_0$ with the <span class="hl">weights</span> $w_0$ and $w_1$. Learning finds the weights that minimize the sum of squared losses.

$$\textit{Loss}(\mathbf{w}) = \sum_{j=1}^{N} (y_j - (w_1 x_j + w_0))^2$$

- This loss is a convex bowl in the weights, with a single minimum. Setting both partial derivatives to zero gives a closed-form solution.

$$w_1 = \frac{N \sum x_j y_j - \sum x_j \sum y_j}{N \sum x_j^2 - (\sum x_j)^2}, \qquad w_0 = \frac{\sum y_j - w_1 \sum x_j}{N}$$

- Right: hours of study and scores of 8 students. $w_1 = 6.0$ and $w_0 = 40.5$: one more hour adds 6 points.

</div>
<div>

<svg viewBox="0 0 310 230" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M40 20 L40 190 L295 190" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <text x="34" y="194" text-anchor="end" style="font-size: 10px; fill: currentColor;">40</text>
  <text x="34" y="134" text-anchor="end" style="font-size: 10px; fill: currentColor;">60</text>
  <text x="34" y="74" text-anchor="end" style="font-size: 10px; fill: currentColor;">80</text>
  <text x="34" y="14" text-anchor="end" style="font-size: 10px; fill: currentColor;">100</text>
  <text x="100" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="160" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="220" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="280" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M55.0 179.5 L295.0 35.5" style="stroke: #c2410c; stroke-width: 2; fill: none;"/>
  <path d="M70 166 L70 170.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="70" cy="166" r="4" style="fill: #5c60a8;"/>
  <path d="M100 160 L100 152.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="100" cy="160" r="4" style="fill: #5c60a8;"/>
  <path d="M130 127 L130 134.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="130" cy="127" r="4" style="fill: #5c60a8;"/>
  <path d="M160 124 L160 116.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="160" cy="124" r="4" style="fill: #5c60a8;"/>
  <path d="M190 94 L190 98.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="190" cy="94" r="4" style="fill: #5c60a8;"/>
  <path d="M220 88 L220 80.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="220" cy="88" r="4" style="fill: #5c60a8;"/>
  <path d="M250 55 L250 62.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="250" cy="55" r="4" style="fill: #5c60a8;"/>
  <path d="M280 46 L280 44.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="280" cy="46" r="4" style="fill: #5c60a8;"/>
  <text x="168" y="222" text-anchor="middle" style="font-size: 11px; fill: currentColor;">hours of study</text>
  <text x="48" y="16" style="font-size: 11px; fill: currentColor;">score</text>
  <text x="170" y="172" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">y = 6.0x + 40.5</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Gradient Descent
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Most models have no closed-form solution. <span class="hl">Gradient descent</span> works whenever the loss can be differentiated: start with any weights and repeatedly move a small step in the direction in which the loss decreases fastest: against the gradient.

$$w_i \leftarrow w_i - \alpha\, \frac{\partial}{\partial w_i} \textit{Loss}(\mathbf{w})$$

- For linear regression with the squared loss (the factor 2 is absorbed into $\alpha$):

$$w_0 \leftarrow w_0 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j)), \qquad w_1 \leftarrow w_1 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j))\, x_j$$

- $\alpha$ is the <span class="hl">learning rate</span> (step size).
  - Too small: the descent needs very many steps.
  - Too large: the steps overshoot the minimum, and the loss can grow without bound.

- <span class="hl">Batch</span> gradient descent uses all examples for every step. <span class="hl">Stochastic</span> gradient descent (SGD) uses one example, or a small minibatch, per step. It is noisier but much cheaper, and standard for neural networks.

</div>

---
layout: prism
heading: "Exercise: A Step of Gradient Descent"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Three training examples: $(x, y) = (1, 2)$, $(2, 3)$, $(3, 5)$. The model is $h_{\mathbf{w}}(x) = w_1 x + w_0$, and the loss is the sum of squared errors.

- Start with $w_0 = 0$ and $w_1 = 0$.

- (a) Compute the loss at the start.

- (b) Do one step of batch gradient descent with $\alpha = 0.1$, using the update rules

$$w_0 \leftarrow w_0 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j)), \qquad w_1 \leftarrow w_1 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j))\, x_j$$

- &#40;c&#41; Compute the loss after the step. Did it go down?

- (d) Repeat (b) and &#40;c&#41; with $\alpha = 0.05$. Which learning rate is better for this first step, and why?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: A Step of Gradient Descent"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.899em;">

- (a) With both weights 0 every prediction is 0, so the errors are 2, 3, 5: $\textit{Loss} = 4 + 9 + 25 = 38$.

- (b) $\sum (y_j - h) = 2 + 3 + 5 = 10$ and $\sum (y_j - h)\, x_j = 2 \times 1 + 3 \times 2 + 5 \times 3 = 23$.

$$w_0 = 0 + 0.1 \times 10 = 1.0, \qquad w_1 = 0 + 0.1 \times 23 = 2.3$$

- &#40;c&#41; The predictions are 3.3, 5.6, 7.9, and the errors are −1.3, −2.6, −2.9.

$$\textit{Loss} = 1.69 + 6.76 + 8.41 = 16.86$$

- The loss went down from 38 to 16.86, but every prediction is now too <span class="hl">high</span>: the step overshot the minimum.

- (d) With $\alpha = 0.05$: $w_0 = 0.5$, $w_1 = 1.15$. Predictions 1.65, 2.8, 3.95, errors 0.35, 0.2, 1.05.

$$\textit{Loss} = 0.12 + 0.04 + 1.10 = 1.27$$

- The smaller step is far better here. The best possible line is $w_1 = 1.5$, $w_0 = 0.33$ with the loss 0.17. A learning rate that is too large jumps across the valley, and with a still larger one the loss would increase.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Model Selection</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Linear Regression</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Linear Classification</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Decision Boundaries</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Logistic Regression</span></p>
  </div>

</div>

---
layout: prism
heading: Linear Classification
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A linear function can also classify. The <span class="hl">decision boundary</span> $\mathbf{w} \cdot \mathbf{x} = 0$ is a line (a plane in more dimensions) that separates the two classes: output 1 if $\mathbf{w} \cdot \mathbf{x} \ge 0$, and 0 otherwise.

- Data that a line can separate perfectly are <span class="hl">linearly separable</span>. The hard threshold has a zero gradient almost everywhere, so gradient descent does not work, and it gives no confidence.

- <span class="hl">Logistic regression</span> replaces the threshold by the smooth <span class="hl">logistic function</span> (sigmoid).

$$h_{\mathbf{w}}(\mathbf{x}) = \frac{1}{1 + e^{-\mathbf{w} \cdot \mathbf{x}}}$$

- The output is a number between 0 and 1 and can be read as the probability of class 1.

- The weights are learned by gradient descent. With the log loss the update has the same form as for linear regression:

$$w_i \leftarrow w_i + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(\mathbf{x}_j))\, x_{j,i}$$

- A model of this kind is one <span class="hl">unit</span> of a neural network. Next week we connect many of them.

</div>

---
layout: prism
heading: "Lab: Linear and Logistic Regression"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
from math import exp
hours = [1, 2, 3, 4, 5, 6, 7, 8]
score = [48, 50, 61, 62, 72, 74, 85, 88]
n = len(hours)
# 1) linear regression: closed form
sx, sy = sum(hours), sum(score)
sxy, sxx = sum(x * y for x, y in zip(hours, score)), sum(x * x for x in hours)
w1 = (n * sxy - sx * sy) / (n * sxx - sx * sx); w0 = (sy - w1 * sx) / n
print(f"closed form:       w1 = {w1:.3f}  w0 = {w0:.3f}")
# 2) linear regression: batch gradient descent on the mean squared error
def descend(alpha, steps):
    a = b = 0.0                                             # a = w0, b = w1
    for _ in range(steps):
        errors = [y - (b * x + a) for x, y in zip(hours, score)]
        a += alpha * sum(errors) / n
        b += alpha * sum(e * x for e, x in zip(errors, hours)) / n
    loss = sum((y - (b * x + a)) ** 2 for x, y in zip(hours, score)) / n
    return a, b, loss
for steps in (1, 10, 100, 1000, 3000):
    a, b, loss = descend(0.04, steps)
    print(f"alpha 0.04, {steps:4d} steps: w1 = {b:6.3f}  w0 = {a:6.3f}  loss = {loss:8.3f}")
a, b, loss = descend(0.1, 20)
print(f"alpha 0.10,   20 steps: loss = {loss:.3g}   (too large: the loss explodes)")
# 3) logistic regression: pass = score of at least 70
passed = [1 if s >= 70 else 0 for s in score]
a = b = 0.0
for _ in range(5000):
    errors = [y - 1 / (1 + exp(-(b * x + a))) for x, y in zip(hours, passed)]
    a += 0.1 * sum(errors); b += 0.1 * sum(e * x for e, x in zip(errors, hours))
print(f"logistic regression: decision boundary at {-a / b:.2f} hours")
print("P(pass) for 3, 4, 5, 6 hours:", [round(1 / (1 + exp(-(b * x + a))), 2) for x in (3, 4, 5, 6)])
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

<div style="font-size: 0.968em;">

- The training error always decreases with model complexity. The error on new data has a minimum between <span class="hl">underfitting</span> and <span class="hl">overfitting</span>.

- Hyperparameters are chosen with a <span class="hl">validation set</span> or by <span class="hl">cross-validation</span>. The test set is used once, at the very end.

- Learning minimizes a <span class="hl">loss function</span> over the training set, and <span class="hl">regularization</span> penalizes complexity.

- <span class="hl">Linear regression</span> has a closed-form solution. <span class="hl">Gradient descent</span> works for any differentiable loss, and its learning rate must be chosen with care.

- <span class="hl">Logistic regression</span> turns a linear function into a classifier with a probability as its output.

- <span class="hl">Next week (W12)</span>: more models
  - Session A: nearest neighbors, support vector machines, ensembles
  - Session B: neural networks and backpropagation
  - Reading: textbook Sections 19.7–19.8 and 21.1–21.2, 21.4

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
