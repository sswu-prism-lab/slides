---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 12
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-12-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 12: Nonparametric Models, Ensembles, and Neural Networks</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span class="text-gray-900 dark:text-gray-100">k-NN, SVM, Neural Networks</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Nonparametric Models</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Support Vector Machines</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Ensemble Learning</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Neural Networks</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Backpropagation</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Training a Network</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Nonparametric Models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Parametric and Nonparametric</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">k-Nearest Neighbors</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Support Vector Machines</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Ensemble Learning</span></p>
  </div>

</div>

---
layout: prism
heading: Parametric and Nonparametric Models
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.827em;">

- Last week's linear models summarize the training set in a fixed number of weights. After training, the data can be thrown away. Such a model is <span class="hl">parametric</span>.
  - A line through 8 points has 2 weights. A line through 8 million points still has 2 weights.
  - If the true function is not close to a line, more data do not help.

- A <span class="hl">nonparametric model</span> has no fixed number of parameters. It grows with the data.
  - The simplest one keeps <span class="hl">all training examples</span> and looks them up at prediction time. This is called instance-based learning.
  - A decision tree is also nonparametric: with more data it can grow more nodes.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.88em;">

| | Parametric | Nonparametric |
|---|---|---|
| What is stored | a fixed set of weights | the examples (or a structure that grows with them) |
| Assumption | a strong one about the form of the function | a weak one: similar inputs have similar outputs |
| With little data | works well if the assumption is right | overfits easily |
| With a lot of data | cannot improve beyond its form | can fit very complex functions |
| Cost of a prediction | small | grows with the training set |

</div>

</div>

---
layout: prism
heading: k-Nearest Neighbors
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.35fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The data: hours of study per week and hours of sleep per night of 18 students, and whether they passed the quiz.

- <span class="hl">$k$-nearest neighbors</span> ($k$-NN): given a new input $\mathbf{x}_q$,
  - find the $k$ training examples that are nearest to $\mathbf{x}_q$;
  - classification: output the <span class="hl">majority vote</span> of the neighbors. Regression: output their average.

- There is no training step. All the work happens at prediction time.

- The distance is usually the Euclidean distance.

$$d(\mathbf{x}_q, \mathbf{x}_j) = \sqrt{\textstyle\sum_i (x_{q,i} - x_{j,i})^2}$$

- The new student (7.5, 6.0)
  - $k = 1$: the nearest neighbor is a student who failed. Prediction: <span class="hl">fail</span>.
  - $k = 3$: 2 pass, 1 fail. Prediction: <span class="hl">pass</span>.
  - $k = 5$: 4 pass, 1 fail. Prediction: pass.

</div>
<div>

<svg viewBox="0 0 320 250" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M34 10 L34 214 L308 214" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <text x="34" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <text x="88" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="142" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="196" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="250" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <text x="304" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">10</text>
  <text x="28" y="217.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="28" y="177.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">5</text>
  <text x="28" y="137.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="28" y="97.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">7</text>
  <text x="28" y="57.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <text x="28" y="17.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">9</text>
  <ellipse cx="236.5" cy="134.0" rx="42.9" ry="63.7" style="fill: none; stroke: #5c60a8; stroke-width: 1.2; stroke-dasharray: 4 3;"/>
  <path d="M236.5 134.0 L225.7 134.0" style="stroke: #5c60a8; stroke-width: 1.3; fill: none;"/>
  <path d="M236.5 134.0 L250.0 174.0" style="stroke: #5c60a8; stroke-width: 1.3; fill: none;"/>
  <path d="M236.5 134.0 L204.1 102.0" style="stroke: #5c60a8; stroke-width: 1.3; fill: none;"/>
  <circle cx="255.4" cy="42.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="282.4" cy="146.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="223.0" cy="70.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="204.1" cy="34.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="250.0" cy="174.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="279.7" cy="70.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="166.3" cy="90.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="109.6" cy="158.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="204.1" cy="102.0" r="4.6" style="fill: #4ba08f;"/>
  <rect x="48.7" y="165.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="83.8" y="85.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="105.4" y="53.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="48.7" y="41.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="129.7" y="157.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="86.5" y="189.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="175.6" y="201.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="221.5" y="129.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="140.5" y="105.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <path d="M230.5 134.0 h12 M236.5 128.0 v12" style="stroke: #c2410c; stroke-width: 2.6; fill: none;"/>
  <text x="227.5" y="149.0" text-anchor="end" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">new student</text>
  <text x="308" y="244" text-anchor="end" style="font-size: 10.5px; fill: currentColor;">hours of study per week</text>
  <text x="40" y="18" style="font-size: 10.5px; fill: currentColor;">hours of sleep per night</text>
  <circle cx="200" cy="15" r="4.2" style="fill: #4ba08f;"/><text x="208" y="18.5" style="font-size: 10px; fill: currentColor;">pass</text>
  <rect x="246" y="11" width="8" height="8" style="fill: #e2913b;"/><text x="258" y="18.5" style="font-size: 10px; fill: currentColor;">fail</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Choosing k and Measuring Distance
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.889em;">

- $k$ is a hyperparameter, and it controls the complexity of the model.
  - $k = 1$: every training point, even an unusual one, decides its own surroundings. The training error is 0: <span class="hl">overfitting</span>.
  - Large $k$: the vote covers a wide area and details are lost: <span class="hl">underfitting</span>.

- Choose $k$ by cross-validation. Leave-one-out cross-validation on our 18 students: predict each student from the other 17.

<div style="margin: 0.3rem auto 0 auto; width: 62%; font-size: 0.88em;">

| $k$ | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| Errors of 18 | 7 | 3 | <span class="hl">2</span> | 4 | 4 |

</div>

- The distance depends on the <span class="hl">units</span>. With study time in minutes, sleep would hardly count. Rescale every attribute first, for example to mean 0 and standard deviation 1.

- The <span class="hl">curse of dimensionality</span>: with many attributes the nearest neighbors are not near. For 1,000,000 points spread evenly in a unit cube, the box that holds the 10 nearest neighbors has an edge of 0.003 in 2 dimensions, 0.5 in 17 dimensions, and 0.94 in 200 dimensions.

</div>

---
layout: prism
heading: "Exercise: k-NN by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.872em;">

<div style="display: grid; grid-template-columns: 1.25fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- There are 8 training examples (squares fail, circles pass) and a new point $q = (6, 4)$.

- (a) Compute the <span class="hl">squared</span> Euclidean distance from $q$ to every point and sort the points from nearest to farthest. Only the order matters, so the square roots are not needed.

- (b) Give the prediction for $k = 1$, $k = 3$, and $k = 5$.

- &#40;c&#41; What happens with $k = 8$? Name two things that this tells you about choosing $k$.

- (d) What is the training error of $k = 1$ on this training set? Does that mean it is a good model?

</div>
<div>

<svg viewBox="0 0 270 225" style="width: 78%; display: block; margin: 0 auto;">
  <path d="M24 206 L24 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 206 L258 206" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M50 206 L50 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 182 L258 182" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M76 206 L76 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 158 L258 158" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M102 206 L102 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 134 L258 134" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M128 206 L128 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 110 L258 110" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M154 206 L154 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 86 L258 86" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M180 206 L180 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 62 L258 62" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M206 206 L206 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 38 L258 38" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M232 206 L232 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 14 L258 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M258 206 L258 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="24" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <text x="76" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="18" y="161.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="128" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="18" y="113.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="180" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="18" y="65.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="232" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <text x="18" y="17.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <rect x="45.5" y="153.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="58" y="153" style="font-size: 11px; font-weight: 700; fill: currentColor;">A</text>
  <rect x="71.5" y="81.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="84" y="81" style="font-size: 11px; font-weight: 700; fill: currentColor;">B</text>
  <rect x="123.5" y="177.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="136" y="177" style="font-size: 11px; font-weight: 700; fill: currentColor;">C</text>
  <rect x="149.5" y="105.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="162" y="105" style="font-size: 11px; font-weight: 700; fill: currentColor;">D</text>
  <circle cx="128" cy="62" r="5" style="fill: #4ba08f;"/>
  <text x="136" y="57" style="font-size: 11px; font-weight: 700; fill: currentColor;">E</text>
  <circle cx="206" cy="134" r="5" style="fill: #4ba08f;"/>
  <text x="214" y="129" style="font-size: 11px; font-weight: 700; fill: currentColor;">F</text>
  <circle cx="206" cy="38" r="5" style="fill: #4ba08f;"/>
  <text x="214" y="33" style="font-size: 11px; font-weight: 700; fill: currentColor;">G</text>
  <circle cx="232" cy="86" r="5" style="fill: #4ba08f;"/>
  <text x="240" y="81" style="font-size: 11px; font-weight: 700; fill: currentColor;">H</text>
  <path d="M174 110 h12 M180 104 v12" style="stroke: #c2410c; stroke-width: 2.6; fill: none;"/>
  <text x="188" y="124" style="font-size: 11px; font-weight: 700; fill: #c2410c;">q</text>
</svg>

<div style="font-size: 0.72em; margin-top: 0.3rem;">

| | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| $x_1$ | 1 | 2 | 4 | 5 | 4 | 7 | 7 | 8 |
| $x_2$ | 2 | 5 | 1 | 4 | 6 | 3 | 7 | 5 |
| Class | fail | fail | fail | fail | pass | pass | pass | pass |

</div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: k-NN by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.876em;">

- (a) Squared distances from $q = (6, 4)$, for example D: $(5 - 6)^2 + (4 - 4)^2 = 1$.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.88em;">

| Point | D | F | H | E | G | C | B | A |
|---|---|---|---|---|---|---|---|---|
| Squared distance | 1 | 2 | 5 | 8 | 10 | 13 | 17 | 29 |
| Class | fail | pass | pass | pass | pass | fail | fail | fail |

</div>

- (b) $k = 1$: D alone, so <span class="hl">fail</span>. $k = 3$: D, F, H give 2 pass and 1 fail, so <span class="hl">pass</span>. $k = 5$: 4 pass and 1 fail, so pass.
  - D is a failed student in the middle of students who passed. With $k = 1$ this single point decides. With $k = 3$ it is outvoted.

- &#40;c&#41; With $k = 8$ all points vote: 4 pass and 4 fail, a <span class="hl">tie</span>.
  - Use an odd $k$ for two classes, so that ties cannot happen.
  - With $k = N$ the prediction no longer depends on $q$ at all. It is only the majority class of the training set.

- (d) The training error is 0: the nearest neighbor of a training point is the point itself (distance 0). This says nothing about new points. The error must be measured on examples that were left out, as in cross-validation.

</div>

---
layout: prism
heading: "Playground: k-Nearest Neighbors"
---

<KnnPlayground lang="en" />

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Nonparametric Models</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Support Vector Machines</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Maximum Margin</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Kernel Trick</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Ensemble Learning</span></p>
  </div>

</div>

---
layout: prism
heading: Support Vector Machines
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Linearly separable data have infinitely many separating lines. Which is the best?

- A <span class="hl">support vector machine</span> (SVM) chooses the separator with the largest <span class="hl">margin</span>: the width of the empty band around the boundary. A boundary far from all points generalizes well.

- The classifier is $h(\mathbf{x}) = \operatorname{sign}(\mathbf{w} \cdot \mathbf{x} + b)$, with the classes written as $y = +1$ and $-1$.

$$\text{minimize } \tfrac{1}{2} \lVert \mathbf{w} \rVert^2 \quad \text{subject to } y_j (\mathbf{w} \cdot \mathbf{x}_j + b) \ge 1 \text{ for all } j$$

- The margin is $2 / \lVert \mathbf{w} \rVert$ wide. The problem is convex: a single optimum.

- The points on the edge of the band are the <span class="hl">support vectors</span>. They alone fix the boundary. Right: (1, 1) and (3, 3), with $\mathbf{w} = (0.5, 0.5)$, $b = -2$, and the margin 2.83.

</div>
<div>

<svg viewBox="0 0 290 250" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M30 8 L30 232 L282 232" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <path d="M30.0 140.0 L134.0 232.0" style="stroke: currentColor; stroke-opacity: 0.55; stroke-width: 1; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M30.0 48.0 L238.0 232.0" style="stroke: #c2410c; stroke-width: 2.2; fill: none;"/>
  <path d="M102.8 20.4 L269.2 167.6" style="stroke: currentColor; stroke-opacity: 0.55; stroke-width: 1; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M82.0 186.0 L186.0 94.0" style="stroke: #5c60a8; stroke-width: 1.4; fill: none;"/>
  <rect x="77.5" y="181.5" width="9" height="9" style="fill: #e2913b;"/>
  <rect x="35.9" y="153.9" width="9" height="9" style="fill: #e2913b;"/>
  <rect x="103.5" y="218.3" width="9" height="9" style="fill: #e2913b;"/>
  <rect x="46.3" y="204.5" width="9" height="9" style="fill: #e2913b;"/>
  <circle cx="186.0" cy="94.0" r="5" style="fill: #4ba08f;"/>
  <circle cx="238.0" cy="117.0" r="5" style="fill: #4ba08f;"/>
  <circle cx="160.0" cy="38.8" r="5" style="fill: #4ba08f;"/>
  <circle cx="248.4" cy="48.0" r="5" style="fill: #4ba08f;"/>
  <circle cx="82.0" cy="186.0" r="10" style="fill: none; stroke: #5c60a8; stroke-width: 1.8;"/>
  <circle cx="186.0" cy="94.0" r="10" style="fill: none; stroke: #5c60a8; stroke-width: 1.8;"/>
  <text x="101.0" y="156.0" text-anchor="end" style="font-size: 10.5px; font-weight: 700; fill: #5c60a8;">margin</text>
  <text x="200.0" y="98.0" style="font-size: 10px; fill: #5c60a8;">support vector</text>
  <text x="37.8" y="36.5" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">x₁ + x₂ = 4</text>
  <text x="282" y="246" text-anchor="end" style="font-size: 10.5px; fill: currentColor;">x₁</text><text x="18" y="16" style="font-size: 10.5px; fill: currentColor;">x₂</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Soft Margins and the Kernel Trick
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

- If the data are not linearly separable, there are two remedies.

- A <span class="hl">soft margin</span> allows a few points inside the band or on the wrong side, for a penalty. The hyperparameter $C$ balances a wide margin against few violations.

- <span class="hl">New features</span>: in a higher dimension the data can become separable.
  - Example: students with 0–1 cups of coffee failed (sleepy), and so did those with 5–6 cups (nervous). Those with 2–4 cups passed. No threshold on $x$ separates them, but with the feature $(x - 3)^2$ one line does.

- The <span class="hl">kernel trick</span>: an SVM uses the examples only in dot products $\mathbf{x}_j \cdot \mathbf{x}_k$. Replacing them by a <span class="hl">kernel function</span> $K(\mathbf{x}_j, \mathbf{x}_k)$ finds a separator in a high dimension without computing the new features.
  - Polynomial: $K(\mathbf{x}, \mathbf{z}) = (1 + \mathbf{x} \cdot \mathbf{z})^d$. Gaussian: $K(\mathbf{x}, \mathbf{z}) = e^{-\gamma \lVert \mathbf{x} - \mathbf{z} \rVert^2}$.

- Seen in the original space, the boundary is a curve.

</div>
<div>

<svg viewBox="0 0 300 250" style="width: 100%; display: block; margin: 0 auto;">
  <text x="10" y="14" style="font-size: 10.5px; fill: currentColor;">cups of coffee x: not separable by one threshold</text>
  <path d="M30 36 L282 36" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <rect x="39.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="44" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <rect x="75.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="80" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <circle cx="116" cy="36" r="5" style="fill: #4ba08f;"/>
  <text x="116" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <circle cx="152" cy="36" r="5" style="fill: #4ba08f;"/>
  <text x="152" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
  <circle cx="188" cy="36" r="5" style="fill: #4ba08f;"/>
  <text x="188" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <rect x="219.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="224" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">5</text>
  <rect x="255.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="260" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="10" y="80" style="font-size: 10.5px; fill: currentColor;">with the new feature (x − 3)²: separable by a line</text>
  <path d="M30 88 L30 222 L282 222" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <text x="24" y="225.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">0</text>
  <text x="24" y="169.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="24" y="99.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">9</text>
  <rect x="39.5" y="91.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="44" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <rect x="75.5" y="161.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="80" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <circle cx="116" cy="208" r="5" style="fill: #4ba08f;"/>
  <text x="116" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <circle cx="152" cy="222" r="5" style="fill: #4ba08f;"/>
  <text x="152" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
  <circle cx="188" cy="208" r="5" style="fill: #4ba08f;"/>
  <text x="188" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <rect x="219.5" y="161.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="224" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">5</text>
  <rect x="255.5" y="91.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="260" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M30 187.0 L282 187.0" style="stroke: #c2410c; stroke-width: 2; fill: none;"/>
  <text x="282" y="182.0" text-anchor="end" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">(x − 3)² = 2.5</text>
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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Nonparametric Models</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Support Vector Machines</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Ensemble Learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Bagging and Random Forests</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Boosting</span></p>
  </div>

</div>

---
layout: prism
heading: Bagging and Random Forests
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Ensemble learning</span>: train many models (the base models) and combine their predictions. A committee is often better than its best member.

- Why can voting help? Take 5 classifiers that are each right 80% of the time and make their errors <span class="hl">independently</span>. The majority is wrong only if at least 3 are wrong at once.

$$P(\text{majority is right}) = \binom{5}{3} 0.8^3\, 0.2^2 + \binom{5}{4} 0.8^4\, 0.2 + 0.8^5 = 0.942$$

- In practice the errors are correlated, because the models learn from the same data. The task is to make the models <span class="hl">different</span>.

- <span class="hl">Bagging</span>: make $K$ training sets by drawing $N$ examples <span class="hl">with replacement</span> from the original $N$ (a bootstrap sample). Train one model on each. Classify by vote, or average for regression.
  - It helps most with unstable models, such as deep decision trees.

- A <span class="hl">random forest</span> is bagging of decision trees with one more source of difference: at every split, only a random subset of the attributes may be used (about $\sqrt{n}$ of $n$).
  - It needs little tuning and resists overfitting, but hundreds of trees are no longer readable.

</div>

---
layout: prism
heading: Boosting
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Bagging trains its models independently. <span class="hl">Boosting</span> trains them one after another, and each new model concentrates on the examples that the earlier ones got wrong.

- <span class="hl">AdaBoost</span> works with <span class="hl">weighted</span> training examples.
  - Start with equal weights. Train the first model.
  - Raise the weights of the examples it got wrong and lower the others. Train the next model on the reweighted examples.
  - Repeat $K$ times. The final answer is a vote in which more accurate models have a larger say.

- The base model can be a <span class="hl">weak learner</span>, only a little better than guessing. A common choice is a <span class="hl">decision stump</span>: a tree with a single test. Example: stumps on our 18 students ("study > 4.5 hours → pass").

<div style="margin: 0.3rem auto 0 auto; width: 74%; font-size: 0.88em;">

| Number of stumps | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| Training errors of the vote (of 18) | 3 | 2 | 2 | 2 | 0 |

</div>

- Nine stumps fit all 18 students, including the two unusual ones. Boosting can overfit noise too, so the number of rounds is chosen by validation.

- <span class="hl">Gradient boosting</span> fits each new model to the errors that remain. It is among the most successful methods for data in tables.

</div>

---
layout: prism
heading: "Lab: k-NN and AdaBoost"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
from math import log, exp
# (hours of study per week, hours of sleep per night, 1 = passed)
data = [(8.2, 8.3, 1), (9.2, 5.7, 1), (7.0, 7.6, 1), (6.3, 8.5, 1), (8.0, 5.0, 1), (9.1, 7.6, 1),
        (4.9, 7.1, 1), (2.8, 5.4, 1), (6.3, 6.8, 1), (0.7, 5.1, 0), (2.0, 7.1, 0), (2.8, 7.9, 0),
        (0.7, 8.2, 0), (3.7, 5.3, 0), (2.1, 4.5, 0), (5.4, 4.2, 0), (7.1, 6.0, 0), (4.1, 6.6, 0)]
n = len(data)
# 1) k-nearest neighbors, with leave-one-out cross-validation to choose k
def knn(train, q, k):
    nearest = sorted(train, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:k]
    return 1 if 2 * sum(p[2] for p in nearest) > k else 0
print("new student (7.5, 6.0):", {k: "pass" if knn(data, (7.5, 6.0), k) else "fail" for k in (1, 3, 5)})
for k in (1, 3, 5, 7, 9, 17):
    errors = sum(knn(data[:i] + data[i + 1:], data[i], k) != data[i][2] for i in range(n))
    print(f"k = {k:2d}: {errors:2d} errors of {n} when each student is left out in turn")
# 2) AdaBoost with decision stumps: (attribute, threshold, output above the threshold)
stumps = []
for f in (0, 1):
    values = sorted({p[f] for p in data})
    for a, b in zip(values, values[1:]):
        stumps += [(f, (a + b) / 2, 1), (f, (a + b) / 2, 0)]
predict = lambda s, p: s[2] if p[s[0]] > s[1] else 1 - s[2]
w = [1 / n] * n; ensemble = []
for rnd in range(1, 10):
    error, s = min((sum(wi for wi, p in zip(w, data) if predict(s, p) != p[2]), s) for s in stumps)
    z = 0.5 * log((1 - error) / error)                      # the weight of this stump in the vote
    w = [wi * exp(z if predict(s, p) != p[2] else -z) for wi, p in zip(w, data)]  # raise the mistakes
    w = [wi / sum(w) for wi in w]; ensemble.append((z, s))
    vote = lambda p: 1 if sum(z if predict(s, p) else -z for z, s in ensemble) > 0 else 0
    wrong = sum(vote(p) != p[2] for p in data)
    rule = f"{'study' if s[0] == 0 else 'sleep'} > {s[1]:.2f} -> {'pass' if s[2] else 'fail'}"
    print(f"round {rnd}: {rule:22s} weighted error {error:.3f}  errors of the vote {wrong}")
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

<div style="font-size: 0.944em;">

- A <span class="hl">parametric</span> model summarizes the data in a fixed number of weights. A <span class="hl">nonparametric</span> model grows with the data.

- <span class="hl">$k$-nearest neighbors</span> predicts by a vote of the $k$ closest training examples. Small $k$ overfits and large $k$ underfits. It needs rescaled attributes and suffers in high dimensions.

- A <span class="hl">support vector machine</span> finds the separator with the largest margin. Only the support vectors matter. Kernels give curved boundaries.

- An <span class="hl">ensemble</span> combines many models. <span class="hl">Bagging</span> and random forests train different models independently and vote. <span class="hl">Boosting</span> trains models in sequence, each one on the mistakes of the earlier ones.

- No single method is best for every problem. Model selection with validation data decides.

- All of these methods use the attributes as they are given. The second session introduces models that learn their own features: <span class="hl">neural networks</span>.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 12 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Neural Networks · Backpropagation · Training a Network</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Neural Networks</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Units and Activation Functions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Feedforward Networks</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Backpropagation</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Training a Network</span></p>
  </div>

</div>

---
layout: prism
heading: Units and Activation Functions
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.838em;">

<div style="display: grid; grid-template-columns: 1.2fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- A neural network is made of simple <span class="hl">units</span>. A unit applies an <span class="hl">activation function</span> $g$ to a weighted sum of its inputs. $b$ is the bias.

- If $g$ is the logistic function, a single unit is last week's logistic regression.

- $g$ must be <span class="hl">nonlinear</span>, because a composition of linear functions is still a linear function.

</div>
<div>

<svg viewBox="0 0 360 150" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ua" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <circle cx="30" cy="28" r="15" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="32" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">a₁</text>
  <path d="M46 28 L126 63.2" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="80" y="40.9" text-anchor="middle" style="font-size: 11px; fill: #c2410c; font-weight: 700;">w₁</text>
  <circle cx="30" cy="75" r="15" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="79" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">a₂</text>
  <path d="M46 75 L126 75.0" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="80" y="70.0" text-anchor="middle" style="font-size: 11px; fill: #c2410c; font-weight: 700;">w₂</text>
  <circle cx="30" cy="122" r="15" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="126" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">a₃</text>
  <path d="M46 122 L126 86.8" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="80" y="99.1" text-anchor="middle" style="font-size: 11px; fill: #c2410c; font-weight: 700;">w₃</text>
  <rect x="128" y="48" width="108" height="54" rx="8" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="182" y="70" text-anchor="middle" style="font-size: 11px; fill: #374151;">weighted sum</text><text x="182" y="89" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">in = Σ wᵢaᵢ + b</text>
  <path d="M236 75 L258 75" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="260" y="55" width="40" height="40" rx="8" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="280" y="80" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #374151;">g</text>
  <path d="M300 75 L332 75" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="352" y="48" text-anchor="end" style="font-size: 12px; font-weight: 700; fill: currentColor;">a = g(in)</text>
</svg>

</div>
</div>

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| Activation | $g(z)$ | Range | Derivative $g'(z)$ |
|---|---|---|---|
| Logistic (sigmoid) | $\sigma(z) = 1 / (1 + e^{-z})$ | 0 to 1 | $\sigma(z)(1 - \sigma(z))$, at most 0.25 |
| tanh | $\tanh(z)$ | −1 to 1 | $1 - \tanh^2(z)$, at most 1 |
| <span class="hl">ReLU</span> | $\max(0, z)$ | 0 and above | 1 if $z > 0$, else 0 |

</div>

- Deep networks today mostly use ReLU for their hidden units. It is cheap to compute, and its gradient does not shrink for positive inputs.

</div>

---
layout: prism
heading: Feedforward Networks
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- In a <span class="hl">feedforward network</span> the connections go in one direction only, through <span class="hl">layers</span> of units: an input layer, one or more <span class="hl">hidden layers</span>, and an output layer.

- One unit separates with one line. XOR (exactly one input is 1) is not linearly separable, so no single unit can compute it. Two hidden units are enough (right).

$$h_1 = \operatorname{ReLU}(x_1 + x_2), \quad h_2 = \operatorname{ReLU}(x_1 + x_2 - 1), \quad y = h_1 - 2 h_2$$

- Check: the input (0, 0) gives $y = 0$. (0, 1) and (1, 0) give $h = (1, 0)$ and $y = 1$. (1, 1) gives $h = (2, 1)$ and $y = 2 - 2 = 0$.

</div>
<div>

<svg viewBox="0 0 300 170" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="na" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M47.0 45.0 L131.0 45.0" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="66.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M44.1 54.4 L134.2 114.5" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="74.0" y="71.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M44.1 115.6 L134.2 55.5" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="74.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M47.0 125.0 L131.0 125.0" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="66.0" y="139.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M166.1 50.6 L247.1 78.8" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="184.5" y="51.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M166.1 119.4 L247.1 91.2" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="184.5" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">−2</text>
  <circle cx="30" cy="45" r="16" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="49" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">x₁</text>
  <circle cx="30" cy="125" r="16" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="129" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">x₂</text>
  <circle cx="150" cy="45" r="16" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="150" y="49" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">h₁</text>
  <text x="150" y="23" text-anchor="middle" style="font-size: 10px; fill: currentColor;">ReLU, b = 0</text>
  <circle cx="150" cy="125" r="16" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="150" y="129" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">h₂</text>
  <text x="150" y="157" text-anchor="middle" style="font-size: 10px; fill: currentColor;">ReLU, b = −1</text>
  <circle cx="265" cy="85" r="16" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="265" y="89" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">y</text>
</svg>

</div>
</div>

- The hidden layer turns the input into <span class="hl">new features</span>, and the output layer is a linear model on them. The features are <span class="hl">learned</span>, not chosen by a person.

- One hidden layer with enough units can approximate any continuous function, but it may need very many units. A <span class="hl">deep</span> network with many layers often needs far fewer: deep learning.

</div>

---
layout: prism
heading: Output Layers and Loss Functions
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.839em;">

- The hidden layers can be the same for many tasks. The <span class="hl">output layer</span> and the <span class="hl">loss function</span> are chosen to fit the kind of output.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.88em;">

| Task | Output layer | Loss for one example |
|---|---|---|
| Regression (a number) | one linear unit: $\hat{y} = in$ | squared loss $(y - \hat{y})^2$ |
| Two classes | one sigmoid unit: $\hat{y} = \sigma(in)$, read as $P(y = 1)$ | $-\big(y \log \hat{y} + (1 - y) \log (1 - \hat{y})\big)$ |
| $K$ classes | $K$ units with <span class="hl">softmax</span>: $\hat{y}_k = e^{in_k} / \sum_{m} e^{in_m}$ | $-\log \hat{y}_c$ for the correct class $c$ |

</div>

- The softmax outputs are positive and sum to 1, so they form a probability distribution over the classes.
  - Example: $in = (2, 1, 0)$ gives $\hat{y} = (0.665, 0.245, 0.090)$.

- The two classification losses are the <span class="hl">negative log likelihood</span> (also called cross-entropy): the loss is small when the network gives the correct class a high probability.
  - Probability 0.9 for the correct class: loss $-\log 0.9 = 0.105$. Probability 0.1: loss $2.303$.

- The 0/1 loss, the error rate, is what we care about in the end, but its gradient is zero almost everywhere. The log loss is a smooth stand-in that gradient descent can follow.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Neural Networks</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Backpropagation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Computation Graphs</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Chain Rule, Backward</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Training a Network</span></p>
  </div>

</div>

---
layout: prism
heading: Computation Graphs
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Training needs the gradient of the loss with respect to <span class="hl">every</span> weight, and there can be millions. A <span class="hl">computation graph</span> writes the network as simple operations (nodes) connected by edges that carry values.

- Example: one hidden ReLU unit and one linear output unit. The training example is $x = 2$, $y = 1$.

$$h = \operatorname{ReLU}(w_1 x + b_1), \qquad \hat{y} = w_2 h + b_2, \qquad L = (y - \hat{y})^2$$

<svg viewBox="0 0 668 118" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ga" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <text x="14" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">x</text>
  <path d="M26 58 L43.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="36" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">2</text>
  <rect x="45.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="70" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₁</text>
  <path d="M95.0 58 L138.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="118" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <rect x="140.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="165" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₁</text>
  <path d="M190.0 58 L233.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="212" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <rect x="235.0" y="42" width="50" height="32" rx="7" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="260" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">ReLU</text>
  <path d="M285.0 58 L328.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="308" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <rect x="330.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="355" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₂</text>
  <path d="M380.0 58 L423.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="402" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <rect x="425.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="450" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₂</text>
  <path d="M475.0 58 L527.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="502" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <rect x="529.0" y="42" width="62" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="560" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">(y − ŷ)²</text>
  <path d="M591.0 58 L646 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="618" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.25</text>
  <text x="651" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">L</text>
  <path d="M70 100 L70 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="70" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₁ = 0.5</text>
  <path d="M165 100 L165 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="165" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₁ = 0</text>
  <path d="M355 100 L355 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="355" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₂ = 0.5</text>
  <path d="M450 100 L450 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="450" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₂ = 0</text>
</svg>

- The <span class="hl">forward pass</span> computes the values from left to right. The numbers on the edges are these values.
  - $w_1 x = 1$, adding $b_1$ gives 1, $\;h = \operatorname{ReLU}(1) = 1$, $\;w_2 h = 0.5$, $\;\hat{y} = 0.5$, $\;L = (1 - 0.5)^2 = 0.25$

</div>

---
layout: prism
heading: Backpropagation
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Backpropagation</span> applies the chain rule from the output back to the input. Every edge gets the derivative of the loss with respect to its value (the lower numbers). One backward pass gives all of them, at about the cost of one forward pass.

<svg viewBox="0 0 668 118" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ga" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <text x="14" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">x</text>
  <path d="M26 58 L43.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="36" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">2</text>
  <text x="36" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;"></text>
  <rect x="45.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="70" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₁</text>
  <path d="M95.0 58 L138.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="118" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <text x="118" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <rect x="140.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="165" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₁</text>
  <path d="M190.0 58 L233.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="212" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <text x="212" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <rect x="235.0" y="42" width="50" height="32" rx="7" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="260" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">ReLU</text>
  <path d="M285.0 58 L328.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="308" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <text x="308" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <rect x="330.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="355" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₂</text>
  <path d="M380.0 58 L423.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="402" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <text x="402" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <rect x="425.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="450" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₂</text>
  <path d="M475.0 58 L527.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="502" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <text x="502" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <rect x="529.0" y="42" width="62" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="560" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">(y − ŷ)²</text>
  <path d="M591.0 58 L646 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="618" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.25</text>
  <text x="651" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">L</text>
  <path d="M70 100 L70 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="70" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₁ = 0.5</text>
  <path d="M165 100 L165 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="165" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₁ = 0</text>
  <path d="M355 100 L355 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="355" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₂ = 0.5</text>
  <path d="M450 100 L450 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="450" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₂ = 0</text>
  <text x="100" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <text x="195" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <text x="385" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <text x="480" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
</svg>

- Start at the end: $\partial L / \partial \hat{y} = 2(\hat{y} - y) = -1$. Then every node passes back <span class="hl">the incoming gradient × its local derivative</span>.
  - Addition passes the gradient on unchanged: $\partial L / \partial b_2 = -1$.
  - Multiplication $w_2 h$: toward $h$ it passes $-1 \times w_2 = -0.5$, and for the weight $\partial L / \partial w_2 = -1 \times h = -1$.
  - ReLU: unchanged if its input is positive, else 0. Then $\partial L / \partial b_1 = -0.5$ and $\partial L / \partial w_1 = -0.5 \times x = -1$.

- One step with $\alpha = 0.1$: $w_1 = 0.6$, $b_1 = 0.05$, $w_2 = 0.6$, $b_2 = 0.1$. Now $\hat{y} = 0.85$, and the loss falls from 0.25 to <span class="hl">0.0225</span>.

</div>

---
layout: prism
heading: "Exercise: Backpropagation by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The same small network, with other numbers.

$$h = \operatorname{ReLU}(w_1 x + b_1), \qquad \hat{y} = w_2 h + b_2, \qquad L = (y - \hat{y})^2$$

- The training example is $x = 1$, $y = 2$. The weights are $w_1 = 1$, $b_1 = 1$, $w_2 = 0.5$, $b_2 = 0$.

- (a) Forward pass: compute $h$, $\hat{y}$, and $L$.

- (b) Backward pass: compute $\partial L / \partial \hat{y}$, and then the gradients for $w_2$, $b_2$, $w_1$, and $b_1$.

- &#40;c&#41; Do one step of gradient descent with $\alpha = 0.1$ and compute the new loss.

- (d) Now start instead from $w_1 = -1$, $b_1 = 0$ (the other weights as before). Repeat (a) and (b). Which weights can learn from this example, and which cannot? Why?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Backpropagation by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.96em;">

- (a) $w_1 x + b_1 = 2$, so $h = 2$. $\hat{y} = 0.5 \times 2 + 0 = 1$. $L = (2 - 1)^2 = 1$.

- (b) $\partial L / \partial \hat{y} = 2(\hat{y} - y) = -2$.
  - Output unit: $\partial L / \partial b_2 = -2$ and $\partial L / \partial w_2 = -2 \times h = -4$.
  - Back through $w_2$: $\partial L / \partial h = -2 \times 0.5 = -1$. The input of the ReLU is positive, so the gradient passes unchanged.
  - Hidden unit: $\partial L / \partial b_1 = -1$ and $\partial L / \partial w_1 = -1 \times x = -1$.

- &#40;c&#41; Every weight moves against its gradient: $w_1 = 1.1$, $b_1 = 1.1$, $w_2 = 0.9$, $b_2 = 0.2$.
  - Now $h = 2.2$ and $\hat{y} = 0.9 \times 2.2 + 0.2 = 2.18$. The loss is $(2 - 2.18)^2 = 0.0324$, down from 1.

- (d) $w_1 x + b_1 = -1$, so $h = \operatorname{ReLU}(-1) = 0$, $\hat{y} = 0$, and $L = 4$. $\partial L / \partial \hat{y} = -4$.
  - $\partial L / \partial b_2 = -4$, but $\partial L / \partial w_2 = -4 \times h = 0$.
  - The ReLU is switched off, so it passes back 0: $\partial L / \partial w_1 = \partial L / \partial b_1 = 0$.
  - Only $b_2$ learns. A ReLU unit whose input is negative gets <span class="hl">no gradient</span>. If that is the case for every training example, the unit never recovers (a "dead" unit). This is one reason why the starting weights matter.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Neural Networks</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Backpropagation</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Training a Network</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Stochastic Gradient Descent</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What Can Go Wrong</span></p>
  </div>

</div>

---
layout: prism
heading: Training a Network
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.824em;">

- Training is gradient descent on the loss, with the gradients from backpropagation. In practice it is <span class="hl">stochastic gradient descent</span> (SGD).
  - Draw a <span class="hl">minibatch</span> of examples (for example 32 or 256), average the gradient over it, and take one step.
  - One pass through the whole training set is an <span class="hl">epoch</span>. Training runs for many epochs.

- <span class="hl">Initialization</span>: the weights start at small random values. If they all started equal, the hidden units of a layer would receive the same gradient and stay identical forever.

- The loss of a network is <span class="hl">not convex</span>. Gradient descent finds a good minimum, not a guaranteed best one.

- <span class="hl">Vanishing gradients</span>: backpropagation multiplies one local derivative per layer. The derivative of the sigmoid is at most 0.25, so after 10 layers the gradient can be a million times smaller, and the early layers stop learning. ReLU units avoid this for positive inputs.

- The <span class="hl">learning rate</span> is the most important hyperparameter. Variants of SGD such as momentum and Adam adapt the steps.

- Software such as PyTorch builds the computation graph and does the backward pass for us: <span class="hl">automatic differentiation</span>.

</div>

---
layout: prism
heading: "Playground: Training a Network"
---

<NetPlayground lang="en" />

---
layout: prism
heading: "Lab: Backpropagation from Scratch"
---

<PyRunner>

```python
import random
from math import exp, log
X = [(0, 0), (0, 1), (1, 0), (1, 1)]
Y = [0, 1, 1, 0]                                            # XOR: no single unit can compute it
g = lambda z: 1 / (1 + exp(-z))
def train(hidden, steps, alpha=0.5, seed=1):
    rnd = random.Random(seed)
    W1 = [[rnd.uniform(-1, 1) for _ in range(3)] for _ in range(hidden)]  # hidden unit: w for x1, w for x2, bias
    W2 = [rnd.uniform(-1, 1) for _ in range(hidden + 1)]                  # output unit: w per hidden unit, bias
    for step in range(steps + 1):
        G1 = [[0.0] * 3 for _ in range(hidden)]; G2 = [0.0] * (hidden + 1); loss = 0.0; outputs = []
        for (x1, x2), y in zip(X, Y):
            h = [g(w[0] * x1 + w[1] * x2 + w[2]) for w in W1]             # forward pass
            out = g(sum(w * a for w, a in zip(W2, h)) + W2[-1])
            loss -= y * log(out) + (1 - y) * log(1 - out); outputs.append(round(out, 2))
            d_out = out - y                                               # backward pass, from the output
            for j in range(hidden):
                d_h = d_out * W2[j] * h[j] * (1 - h[j])                   # chain rule through hidden unit j
                G1[j][0] += d_h * x1; G1[j][1] += d_h * x2; G1[j][2] += d_h
                G2[j] += d_out * h[j]
            G2[-1] += d_out
        if step in (0, 100, 1000, steps):
            print(f"  step {step:5d}: loss = {loss:.3f}  outputs = {outputs}")
        W1 = [[w - alpha * d for w, d in zip(ws, ds)] for ws, ds in zip(W1, G1)]
        W2 = [w - alpha * d for w, d in zip(W2, G2)]
for hidden in (1, 3):
    print(f"{hidden} hidden unit(s)")
    train(hidden, 3000)
```

</PyRunner>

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

<div style="font-size: 0.858em;">

- A <span class="hl">unit</span> applies a nonlinear activation function to a weighted sum. A <span class="hl">feedforward network</span> connects units in layers.

- <span class="hl">Hidden layers</span> learn new features of the input. With them a network can compute functions, such as XOR, that no single unit can.

- The output layer and the loss fit the task: a linear unit with the squared loss, or sigmoid and softmax units with the log loss.

- <span class="hl">Backpropagation</span> computes the gradient for every weight with one backward pass through the computation graph: the incoming gradient times the local derivative.

- Networks are trained by <span class="hl">stochastic gradient descent</span> on minibatches, from random starting weights. The loss is not convex, and the learning rate needs care.

- <span class="hl">Next week (W13)</span>: deep learning in practice, and learning from rewards
  - Session A: convolutional networks, generalization, recurrent networks
  - Session B: reinforcement learning (temporal-difference learning, Q-learning)
  - Reading: textbook Sections 21.3, 21.5–21.6 and 22.1–22.3

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
