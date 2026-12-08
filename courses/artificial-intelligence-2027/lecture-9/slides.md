---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 9
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-9-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 09: Bayesian Networks</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span class="text-gray-900 dark:text-gray-100">Bayesian Networks</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">Temporal Models, Decisions</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Bayesian Networks</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Semantics</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Structure</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Exact Inference</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Sampling</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Likelihood Weighting</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Bayesian Networks</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">From Naive Bayes to Networks</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Nodes, Edges, Conditional Probability Tables</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Semantics</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Structure</span></p>
  </div>

</div>

---
layout: prism
heading: From Naive Bayes to Networks
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- W07: the full joint distribution answers every query, but with $n$ Boolean variables it needs $2^n - 1$ numbers. Nobody can estimate or store them for a real problem.

- Independence and conditional independence reduce the size. The naive Bayes model used one fixed pattern: a single cause, and effects that are conditionally independent given the cause.
  - $\mathbf{P}(\textit{Flu}, \textit{Fever}, \textit{Cough}) = \mathbf{P}(\textit{Flu})\, \mathbf{P}(\textit{Fever} \mid \textit{Flu})\, \mathbf{P}(\textit{Cough} \mid \textit{Flu})$: 5 numbers instead of 7.

- Real domains are richer.
  - A symptom can have <span class="hl">several causes</span>: a cough comes from the flu or from an allergy.
  - Effects have <span class="hl">further effects</span>: a fever makes a student miss class.

- A <span class="hl">Bayesian network</span> represents any such pattern of dependence as a graph. It is a complete description of the joint distribution, and usually a very compact one.

- Bayesian networks are to probability what a knowledge base of rules is to logic: we write down <span class="hl">local</span> knowledge (what depends directly on what), and inference derives the answers to all queries.

---
layout: prism
heading: Bayesian Networks
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.918em;">

- A <span class="hl">Bayesian network</span> is a directed graph with probabilities attached.
  - Each <span class="hl">node</span> is a random variable.
  - A directed <span class="hl">edge</span> from $X$ to $Y$ means that $X$ is a <span class="hl">parent</span> of $Y$: $X$ has a direct influence on $Y$.
  - The graph has no directed cycles. It is a directed acyclic graph (DAG).
  - Each node $X_i$ has a conditional distribution $\mathbf{P}(X_i \mid \textit{Parents}(X_i))$ that gives the effect of the parents on the node.

- For discrete variables the conditional distribution is a <span class="hl">conditional probability table</span> (CPT): one row for each combination of values of the parents.
  - A Boolean node with $k$ Boolean parents has $2^k$ rows, and each row needs one number, $P(x_i \mid \ldots)$. The probability of the other value is 1 minus that number.
  - A node without parents has one row: its prior probability.

- The <span class="hl">structure</span> (nodes and edges) says which variables depend directly on which. The <span class="hl">parameters</span> (the numbers in the CPTs) say how strongly.

- Edges usually go from causes to effects. This is the direction in which experts find it natural to give the numbers.

</div>

---
layout: prism
heading: "Example: A Diagnosis Network"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="display: grid; grid-template-columns: 1.2fr 0.95fr 0.95fr; column-gap: 1.2rem; align-items: start;">
<div>

- Five Boolean variables about a student: $\textit{Flu}$, $\textit{Allergy}$, $\textit{Fever}$, $\textit{Cough}$, and $\textit{Absent}$ (missing class).

- The knowledge in the structure
  - The flu causes fever and cough.
  - An allergy also causes cough.
  - A fever makes the student miss class.

- 10 numbers define the whole joint table of 31 entries.

- The numbers agree with W07: $P(\textit{cough} \mid \textit{flu}) = 0.2 \times 0.9 + 0.8 \times 0.65 = 0.7$.

</div>
<div>

<svg viewBox="0 0 330 236" style="width: 100%; display: block; margin: 0 auto;">
  <defs><marker id="bn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M97.4 49.3 L73.8 99.3" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M126.1 47.3 L165.9 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M245.9 47.3 L206.1 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M58.0 136.0 L58.0 180.0" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="110" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="110" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Flu</text>
  <ellipse cx="262" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="262" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Allergy</text>
  <ellipse cx="58" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Fever</text>
  <ellipse cx="186" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="186" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Cough</text>
  <ellipse cx="58" cy="202" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="206.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Absent</text>

</svg>

</div>
<div>

<div style="font-size: 0.74em;">

| $P(\textit{flu})$ | $P(\textit{allergy})$ |
|---|---|
| 0.1 | 0.2 |

| $\textit{Flu}$ | $P(\textit{fever} \mid \textit{Flu})$ | $\textit{Fever}$ | $P(\textit{absent} \mid \textit{Fever})$ |
|---|---|---|---|
| T | 0.8 | T | 0.7 |
| F | 0.1 | F | 0.05 |

| $\textit{Flu}$ | $\textit{Allergy}$ | $P(\textit{cough} \mid \textit{Flu}, \textit{Allergy})$ |
|---|---|---|
| T | T | 0.9 |
| T | F | 0.65 |
| F | T | 0.6 |
| F | F | 0.1 |

</div>

</div>
</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Bayesian Networks</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Semantics</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Joint Distribution as a Product</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Compactness</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Structure</span></p>
  </div>

</div>

---
layout: prism
heading: The Joint Distribution as a Product
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.838em;">

- The meaning of a Bayesian network: every entry of the full joint distribution is the <span class="hl">product</span> of one number from each CPT.

$$P(x_1, \ldots, x_n) = \prod_{i=1}^{n} P(x_i \mid \textit{parents}(X_i))$$

- For our network the joint distribution is a product of five factors:

$$\mathbf{P}(\textit{Flu})\, \mathbf{P}(\textit{Allergy})\, \mathbf{P}(\textit{Fever} \mid \textit{Flu})\, \mathbf{P}(\textit{Cough} \mid \textit{Flu}, \textit{Allergy})\, \mathbf{P}(\textit{Absent} \mid \textit{Fever})$$

- Example: a student with the flu, no allergy, a fever, a cough, who misses class.

$$P(\textit{flu}, \neg \textit{allergy}, \textit{fever}, \textit{cough}, \textit{absent}) = 0.1 \times 0.8 \times 0.8 \times 0.65 \times 0.7 = 0.029$$

- Where the formula comes from: the product rule always allows the <span class="hl">chain rule</span>

$$P(x_1, \ldots, x_n) = P(x_1)\, P(x_2 \mid x_1)\, P(x_3 \mid x_1, x_2) \cdots P(x_n \mid x_1, \ldots, x_{n-1})$$

- The network claims that in each factor only the parents matter: $P(x_i \mid x_1, \ldots, x_{i-1}) = P(x_i \mid \textit{parents}(X_i))$. Each missing edge is a statement of conditional independence.

</div>

---
layout: prism
heading: Compactness
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A network is compact because each variable depends directly on only a <span class="hl">few</span> others. Such systems are called locally structured, or sparse.

- Counting the numbers for $n$ Boolean variables, when each has at most $k$ parents:

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.88em;">

| | Full joint distribution | Bayesian network |
|---|---|---|
| In general | $2^n - 1$ | at most $n \cdot 2^k$ |
| Our network ($n = 5$) | 31 | $1 + 1 + 2 + 4 + 2 = 10$ |
| $n = 30$, $k = 5$ | about $10^9$ | at most 960 |

</div>

- The size grows <span class="hl">linearly</span> with the number of variables instead of exponentially, as long as the number of parents stays small.

- The cost is hidden in $k$. A node with many parents has a large CPT: 10 Boolean parents mean 1,024 rows.

- A fully connected network (every node has all earlier nodes as parents) is no better than the full joint table. Compactness comes from the <span class="hl">missing edges</span>.

- Fewer numbers also mean that the numbers can be estimated: from data, or by asking an expert 10 questions instead of 31.

</div>

---
layout: prism
heading: "Exercise: Reading a Network"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.98em;">

<div style="display: grid; grid-template-columns: 1.9fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Use the diagnosis network. $P(\textit{flu}) = 0.1$, $P(\textit{allergy}) = 0.2$, $P(\textit{fever} \mid \textit{flu}) = 0.8$, $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$, $P(\textit{absent} \mid \textit{fever}) = 0.7$, $P(\textit{absent} \mid \neg \textit{fever}) = 0.05$.

- (a) Compute the probability that all five variables are false.

- (b) Compute $P(\neg \textit{flu}, \textit{allergy}, \neg \textit{fever}, \textit{cough}, \neg \textit{absent})$.

- &#40;c&#41; We add a node $\textit{Tired}$ with the parents $\textit{Fever}$ and $\textit{Cough}$. How many more numbers does the network need? From how many to how many entries does the full joint table grow?

- (d) According to this network, does an allergy influence the fever directly? What in the graph tells you?

</div>
<div>

<svg viewBox="0 0 330 236" style="width: 100%; display: block; margin: 0 auto;">
  <defs><marker id="bn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M97.4 49.3 L73.8 99.3" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M126.1 47.3 L165.9 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M245.9 47.3 L206.1 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M58.0 136.0 L58.0 180.0" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="110" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="110" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Flu</text>
  <ellipse cx="262" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="262" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Allergy</text>
  <ellipse cx="58" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Fever</text>
  <ellipse cx="186" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="186" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Cough</text>
  <ellipse cx="58" cy="202" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="206.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Absent</text>

</svg>

<div style="font-size: 0.7em; margin-top: 0.4rem;">

| $\textit{Flu}$ | $\textit{Allergy}$ | $P(\textit{cough} \mid \textit{Flu}, \textit{Allergy})$ |
|---|---|---|
| T | T | 0.9 |
| T | F | 0.65 |
| F | T | 0.6 |
| F | F | 0.1 |

</div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Reading a Network"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) One factor from each CPT, each for the value "false":

$$P(\neg \textit{flu}, \neg \textit{allergy}, \neg \textit{fever}, \neg \textit{cough}, \neg \textit{absent}) = 0.9 \times 0.8 \times 0.9 \times 0.9 \times 0.95 = 0.554$$

- More than half of the students have none of the five.

- (b) The row of the cough table for $\textit{Flu}$ = F, $\textit{Allergy}$ = T gives 0.6.

$$P(\neg \textit{flu}, \textit{allergy}, \neg \textit{fever}, \textit{cough}, \neg \textit{absent}) = 0.9 \times 0.2 \times 0.9 \times 0.6 \times 0.95 = 0.092$$

- &#40;c&#41; A Boolean node with 2 Boolean parents has $2^2 = 4$ rows, so the network needs <span class="hl">4</span> more numbers: 14 in total. The full joint table grows from 31 to $2^6 - 1 = 63$ entries.

- (d) <span class="hl">No</span>. There is no edge from $\textit{Allergy}$ to $\textit{Fever}$, and $\textit{Fever}$ has only one parent, $\textit{Flu}$. Once we know whether the student has the flu, the allergy tells us nothing about the fever.
  - Without knowing anything else, $\textit{Allergy}$ and $\textit{Fever}$ are even fully independent here: they have no common cause.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Bayesian Networks</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Semantics</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Structure</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Constructing a Network</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Conditional Independence</span></p>
  </div>

</div>

---
layout: prism
heading: Constructing a Network
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A procedure that always gives a correct network
  - Choose an <span class="hl">order</span> of the variables $X_1, \ldots, X_n$.
  - For each $X_i$ in turn, choose as parents a <span class="hl">minimal set</span> of earlier variables such that the other earlier variables no longer matter: $\mathbf{P}(X_i \mid X_1, \ldots, X_{i-1}) = \mathbf{P}(X_i \mid \textit{Parents}(X_i))$.
  - Write the CPT of $X_i$.

- Every order gives a network that represents the same joint distribution. But the order decides how compact the network is.

- <span class="hl">Causes before effects</span>: with the order $\textit{Flu}$, $\textit{Allergy}$, $\textit{Fever}$, $\textit{Cough}$, $\textit{Absent}$ we get our network with 4 edges and 10 numbers.

- <span class="hl">Effects before causes</span>: with the order $\textit{Absent}$, $\textit{Cough}$, $\textit{Fever}$, $\textit{Allergy}$, $\textit{Flu}$ we need more edges.
  - $\textit{Cough}$ needs $\textit{Absent}$ as a parent: an absent student is more likely to be sick, so more likely to cough.
  - $\textit{Flu}$ needs $\textit{Fever}$, $\textit{Cough}$, and $\textit{Allergy}$ as parents.
  - The numbers are also unnatural to give: what is $P(\textit{cough} \mid \textit{absent})$?

- The practical rule: add the root causes first, then the variables they influence directly, and so on. A causal model is usually the most compact one, and its numbers are the easiest to obtain.

</div>

---
layout: prism
heading: Conditional Independence in a Network
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 2fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Conditional independence can be read from the graph. The basic property: a node is conditionally independent of all its non-descendants <span class="hl">given its parents</span>.

- Three basic patterns
  - <span class="hl">Chain</span> Flu → Fever → Absent: once the fever is known, the flu tells us nothing more about the absence.
  - <span class="hl">Common cause</span> Fever ← Flu → Cough: fever and cough are dependent, but independent given the flu (naive Bayes).
  - <span class="hl">Common effect</span> Flu → Cough ← Allergy: flu and allergy are independent. But they become <span class="hl">dependent</span> when the cough is observed.

- The last pattern is <span class="hl">explaining away</span>. If we learn that a coughing student has the flu, the cough is already explained, so an allergy becomes less likely.
  - $P(\textit{allergy}) = 0.20$, $\;P(\textit{allergy} \mid \textit{cough}) = 0.50$, $\;P(\textit{allergy} \mid \textit{cough}, \textit{flu}) = 0.26$

- Given its <span class="hl">Markov blanket</span> (parents, children, and the children's other parents), a node is independent of everything else.

</div>
<div>

<svg viewBox="0 0 330 236" style="width: 100%; display: block; margin: 0 auto;">
  <defs><marker id="bn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M97.4 49.3 L73.8 99.3" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M126.1 47.3 L165.9 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M245.9 47.3 L206.1 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M58.0 136.0 L58.0 180.0" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="110" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="110" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Flu</text>
  <ellipse cx="262" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="262" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Allergy</text>
  <ellipse cx="58" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Fever</text>
  <ellipse cx="186" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="186" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Cough</text>
  <ellipse cx="58" cy="202" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="206.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">Absent</text>

</svg>

</div>
</div>

</div>

---
layout: prism
heading: "Playground: A Bayesian Network"
---

<BayesNetPlayground lang="en" />

---
layout: prism
heading: "Lab: A Bayesian Network in Python"
---

<PyRunner>

```python
from itertools import product
parents = {"Flu": [], "Allergy": [], "Fever": ["Flu"], "Cough": ["Flu", "Allergy"], "Absent": ["Fever"]}
cpt = {"Flu": {(): 0.1}, "Allergy": {(): 0.2}, "Fever": {(True,): 0.8, (False,): 0.1},   # P(X = true | parents)
       "Cough": {(True, True): 0.9, (True, False): 0.65, (False, True): 0.6, (False, False): 0.1},
       "Absent": {(True,): 0.7, (False,): 0.05}}
variables = list(parents)
def prob(var, value, world):                               # P(var = value | values of its parents in world)
    p = cpt[var][tuple(world[x] for x in parents[var])]
    return p if value else 1 - p
def joint(world):                                          # product of one factor per node
    result = 1.0
    for var in variables:
        result *= prob(var, world[var], world)
    return result
worlds = [dict(zip(variables, values)) for values in product([True, False], repeat=len(variables))]
print("worlds:", len(worlds), "  sum of all joint probabilities:", round(sum(joint(w) for w in worlds), 6))
print("numbers in the network:", sum(len(t) for t in cpt.values()), "  full joint table:", len(worlds) - 1)
example = dict(Flu=True, Allergy=False, Fever=True, Cough=True, Absent=True)
print("P(flu, no allergy, fever, cough, absent) =", round(joint(example), 5))
def query(var, evidence):                                  # P(var = true | evidence) by summing joint entries
    match = [w for w in worlds if all(w[k] == v for k, v in evidence.items())]
    return sum(joint(w) for w in match if w[var]) / sum(joint(w) for w in match)
print("P(allergy)              =", round(query("Allergy", {}), 3))
print("P(allergy | cough)      =", round(query("Allergy", {"Cough": True}), 3))
print("P(allergy | cough, flu) =", round(query("Allergy", {"Cough": True, "Flu": True}), 3), "  <- explaining away")
print("P(flu | absent)         =", round(query("Flu", {"Absent": True}), 3))
print("P(flu | absent, fever)  =", round(query("Flu", {"Absent": True, "Fever": True}), 3),
      "  P(flu | fever) =", round(query("Flu", {"Fever": True}), 3))
```

</PyRunner>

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

<div style="font-size: 0.972em;">

- A <span class="hl">Bayesian network</span> is a directed acyclic graph of random variables. Each node has a <span class="hl">conditional probability table</span> given its parents.

- The network defines the full joint distribution as a product: $P(x_1, \ldots, x_n) = \prod_i P(x_i \mid \textit{parents}(X_i))$.

- It is <span class="hl">compact</span>: at most $n \cdot 2^k$ numbers instead of $2^n - 1$, when every node has at most $k$ parents.

- To construct a network, order the variables with <span class="hl">causes before effects</span> and give each node a minimal set of parents.

- The graph shows <span class="hl">conditional independence</span>: a node is independent of its non-descendants given its parents. Observing a common effect makes its causes dependent (<span class="hl">explaining away</span>).

- The network holds the knowledge. The second session is about using it: computing $\mathbf{P}(X \mid \mathbf{e})$ for any query.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 09 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Exact Inference · Sampling · Likelihood Weighting</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Exact Inference</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Inference by Enumeration</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Cost of Exact Inference</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Sampling</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Likelihood Weighting</span></p>
  </div>

</div>

---
layout: prism
heading: Inference in Bayesian Networks
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- The basic task: compute the posterior distribution of a <span class="hl">query variable</span> $X$, given observed values $\mathbf{e}$ of the <span class="hl">evidence variables</span>.
  - $\mathbf{P}(\textit{Flu} \mid \textit{cough})$: the query variable is $\textit{Flu}$, and the evidence is $\textit{Cough} = \textit{true}$.

- All other variables are <span class="hl">hidden variables</span> $\mathbf{Y}$: here $\textit{Allergy}$, $\textit{Fever}$, and $\textit{Absent}$. We do not know their values, so we must sum over all of them.

$$\mathbf{P}(X \mid \mathbf{e}) = \alpha\, \mathbf{P}(X, \mathbf{e}) = \alpha \sum_{\mathbf{y}} \mathbf{P}(X, \mathbf{e}, \mathbf{y})$$

- Every term of the sum is one entry of the full joint distribution, and the network gives each entry as a product of CPT numbers. So a Bayesian network can answer <span class="hl">any</span> query.

- The same network works in every direction.
  - Diagnostic (from effects to causes): $\mathbf{P}(\textit{Flu} \mid \textit{absent})$
  - Causal (from causes to effects): $\mathbf{P}(\textit{Absent} \mid \textit{flu})$
  - Between causes of a common effect: $\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$

</div>

---
layout: prism
heading: Inference by Enumeration
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Query: $\mathbf{P}(\textit{Flu} \mid \textit{cough})$. Sum the product of the network over the hidden variables $a$ (allergy), $v$ (fever), $s$ (absent), and move each factor out of the sums that do not involve it.

$$P(\textit{flu} \mid \textit{cough}) = \alpha\, P(\textit{flu}) \sum_{a} P(a)\, P(\textit{cough} \mid \textit{flu}, a) \sum_{v} P(v \mid \textit{flu}) \sum_{s} P(s \mid v)$$

- The sums over $s$ and over $v$ are sums of a whole distribution, so each equals 1. $\textit{Fever}$ and $\textit{Absent}$ are <span class="hl">irrelevant</span> to this query: they are neither ancestors of the query nor of the evidence.

- What remains, for both values of $\textit{Flu}$:

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| $\textit{Flu}$ | Prior | Sum over $\textit{Allergy}$ | Product |
|---|---|---|---|
| true | 0.1 | $0.2 \times 0.9 + 0.8 \times 0.65 = 0.70$ | 0.07 |
| false | 0.9 | $0.2 \times 0.6 + 0.8 \times 0.1 = 0.20$ | 0.18 |

</div>

- Normalize: $\mathbf{P}(\textit{Flu} \mid \textit{cough}) = \alpha \langle 0.07, 0.18 \rangle = \langle 0.28, 0.72 \rangle$. A cough raises the belief in the flu from 0.10 to <span class="hl">0.28</span>.

</div>

---
layout: prism
heading: The Cost of Exact Inference
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.891em;">

- Enumeration never builds the full joint table, so its memory is linear in the number of variables. But its <span class="hl">time</span> is still $O(2^n)$ in the worst case: it adds one term for every combination of the hidden variables.

- Much of that work is repeated. The same inner sums are computed again for every value of the outer variables.

- <span class="hl">Variable elimination</span> removes the repetition: it computes each inner sum once, stores the result as a table (a factor), and reuses it. This is dynamic programming.

- How expensive exact inference is depends on the <span class="hl">structure</span> of the network.
  - A <span class="hl">polytree</span> has at most one undirected path between any two nodes. Our network is a polytree. Exact inference takes time linear in the size of the network.
  - In networks with many loops, the stored factors can become exponentially large.

- In general, exact inference in Bayesian networks is <span class="hl">NP-hard</span>. A network can encode any propositional logic problem, so inference is at least as hard as SAT.

- For large, densely connected networks we give up exact answers and estimate the probabilities by <span class="hl">sampling</span>.

</div>

---
layout: prism
heading: "Exercise: Enumeration by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Use the diagnosis network. The numbers you need:
  - $P(\textit{flu}) = 0.1$, $\;P(\textit{allergy}) = 0.2$
  - $P(\textit{cough} \mid \textit{Flu}, \textit{Allergy})$: 0.9 for (T, T), 0.65 for (T, F), 0.6 for (F, T), 0.1 for (F, F)

- (a) Compute $\mathbf{P}(\textit{Allergy} \mid \textit{cough})$ by enumeration. Which hidden variable must be summed out, and which hidden variables are irrelevant?

- (b) Now the doctor finds that the student has the flu. Compute $\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$. No sum is needed. Why?

- &#40;c&#41; Compare $P(\textit{allergy})$, $P(\textit{allergy} \mid \textit{cough})$, and $P(\textit{allergy} \mid \textit{cough}, \textit{flu})$. Explain in one sentence why the third value is smaller than the second.

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Enumeration by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.908em;">

- (a) Sum out $\textit{Flu}$. $\textit{Fever}$ and $\textit{Absent}$ are irrelevant, because their sums equal 1.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| $\textit{Allergy}$ | Prior | Sum over $\textit{Flu}$ | Product |
|---|---|---|---|
| true | 0.2 | $0.1 \times 0.9 + 0.9 \times 0.6 = 0.63$ | 0.126 |
| false | 0.8 | $0.1 \times 0.65 + 0.9 \times 0.1 = 0.155$ | 0.124 |

</div>

- $\mathbf{P}(\textit{Allergy} \mid \textit{cough}) = \alpha \langle 0.126, 0.124 \rangle = \langle 0.504, 0.496 \rangle$

- (b) $\textit{Flu}$ is now evidence, so no hidden variable is left among the ancestors.

$$\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu}) = \alpha \langle 0.2 \times 0.9,\; 0.8 \times 0.65 \rangle = \alpha \langle 0.18, 0.52 \rangle = \langle 0.257, 0.743 \rangle$$

- &#40;c&#41; $0.20 \rightarrow 0.50 \rightarrow 0.26$. The cough is evidence for an allergy, but the flu already <span class="hl">explains</span> the cough, so the cough no longer supports the allergy as strongly.

- Flu and allergy have no edge between them and are independent a priori. They compete as explanations only after their common effect is observed.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Exact Inference</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Sampling</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Direct Sampling</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Rejection Sampling</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Likelihood Weighting</span></p>
  </div>

</div>

---
layout: prism
heading: Direct Sampling
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Idea: instead of adding up probabilities, <span class="hl">generate</span> many random worlds from the network and count.

- <span class="hl">Direct sampling</span> (prior sampling): go through the nodes in an order in which parents come before children. Sample each variable from its CPT row for the values that its parents already have. Each world then appears with exactly its joint probability.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.88em;">

| Step | Distribution | Random choice |
|---|---|---|
| $\textit{Flu}$ | $P(\textit{flu}) = 0.1$ | false |
| $\textit{Allergy}$ | $P(\textit{allergy}) = 0.2$ | true |
| $\textit{Fever}$ | $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$ | false |
| $\textit{Cough}$ | $P(\textit{cough} \mid \neg \textit{flu}, \textit{allergy}) = 0.6$ | true |
| $\textit{Absent}$ | $P(\textit{absent} \mid \neg \textit{fever}) = 0.05$ | false |

</div>

- The fraction of samples in which an event occurs is an estimate of its probability, and it converges to the true value as the number of samples $N$ grows (the error shrinks like $1 / \sqrt{N}$).
  - $P(\textit{cough}) \approx$ (number of samples with a cough) / $N$. The true value is 0.25.

</div>

---
layout: prism
heading: Rejection Sampling
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Direct sampling estimates prior probabilities. For a conditional probability $P(X \mid \mathbf{e})$ we need samples that <span class="hl">agree with the evidence</span>.

- <span class="hl">Rejection sampling</span>: generate samples by direct sampling, <span class="hl">reject</span> every sample that does not match the evidence, and estimate $P(X \mid \mathbf{e})$ by the fraction of the remaining samples in which $X$ is true.

- Example: $P(\textit{flu} \mid \textit{absent})$ with 1,000 samples.
  - About 160 samples have $\textit{Absent} = \textit{true}$, because $P(\textit{absent}) = 0.16$. The other 840 are thrown away.
  - Among the 160 that are kept, about 57 have the flu. The estimate is $57 / 160 \approx 0.36$. The true value is 0.355.

- The estimate converges to the true posterior, but the method rejects too much. The fraction of samples kept is $P(\mathbf{e})$.
  - With the evidence $\textit{absent} \land \textit{cough}$ only 6% of the samples survive.
  - The more evidence variables, the smaller $P(\mathbf{e})$ becomes, usually exponentially.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Exact Inference</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Sampling</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Likelihood Weighting</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Weighting Samples by the Evidence</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Comparing the Methods</span></p>
  </div>

</div>

---
layout: prism
heading: Likelihood Weighting
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Likelihood weighting</span> generates only samples that agree with the evidence, so nothing is rejected.
  - <span class="hl">Fix</span> the evidence variables to their observed values. Sample only the other variables, in the usual order.
  - Each sample gets a <span class="hl">weight</span>: the product of the probabilities of the evidence values, given their parents in that sample.

- Example: evidence $\textit{cough}$ and $\textit{absent}$. The weight starts at $w = 1$.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.86em;">

| Variable | Action | Result |
|---|---|---|
| $\textit{Flu}$ | sample from $P(\textit{flu}) = 0.1$ | false |
| $\textit{Allergy}$ | sample from $P(\textit{allergy}) = 0.2$ | true |
| $\textit{Fever}$ | sample from $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$ | false |
| $\textit{Cough}$ | evidence: $w \leftarrow w \times P(\textit{cough} \mid \neg \textit{flu}, \textit{allergy})$ | $w = 0.6$ |
| $\textit{Absent}$ | evidence: $w \leftarrow w \times P(\textit{absent} \mid \neg \textit{fever})$ | $w = 0.6 \times 0.05 = 0.03$ |

</div>

- This sample says "no flu" with the weight 0.03. With a fever it would have counted 14 times more.

- Estimate: $P(X \mid \mathbf{e}) \approx$ (total weight of the samples with $X$ true) / (total weight of all samples). It is consistent and wastes no samples, but many samples can get tiny weights.

</div>

---
layout: prism
heading: "Playground: Sampling"
---

<SamplingPlayground lang="en" />

---
layout: prism
heading: "Lab: Sampling in Python"
---

<div style="font-size: 0.859em;">

<PyRunner>

```python
import random
parents = {"Flu": [], "Allergy": [], "Fever": ["Flu"], "Cough": ["Flu", "Allergy"], "Absent": ["Fever"]}
cpt = {"Flu": {(): 0.1}, "Allergy": {(): 0.2}, "Fever": {(True,): 0.8, (False,): 0.1},
       "Cough": {(True, True): 0.9, (True, False): 0.65, (False, True): 0.6, (False, False): 0.1},
       "Absent": {(True,): 0.7, (False,): 0.05}}
order = list(parents)                                       # parents come before children
p_true = lambda var, sample: cpt[var][tuple(sample[x] for x in parents[var])]
def prior_sample(rnd):
    sample = {}
    for var in order:
        sample[var] = rnd.random() < p_true(var, sample)
    return sample
def rejection(query, evidence, n, rnd):
    kept = [s for s in (prior_sample(rnd) for _ in range(n)) if all(s[k] == v for k, v in evidence.items())]
    return sum(s[query] for s in kept) / len(kept), len(kept)
def likelihood_weighting(query, evidence, n, rnd):
    total = hit = 0.0
    for _ in range(n):
        sample, weight = {}, 1.0
        for var in order:
            if var in evidence:                             # fix the value and multiply the weight
                sample[var] = evidence[var]
                weight *= p_true(var, sample) if evidence[var] else 1 - p_true(var, sample)
            else:
                sample[var] = rnd.random() < p_true(var, sample)
        total += weight; hit += weight * sample[query]
    return hit / total
evidence = {"Cough": True, "Absent": True}
print("query P(flu | cough, absent), exact value 0.658")
for n in (100, 1000, 10000, 30000):
    r, kept = rejection("Flu", evidence, n, random.Random(1))
    lw = likelihood_weighting("Flu", evidence, n, random.Random(1))
    print(f"N = {n:6d}   rejection {r:.3f} (kept {kept:5d})   likelihood weighting {lw:.3f}")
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

- Inference computes $\mathbf{P}(X \mid \mathbf{e})$ by summing the joint distribution over the hidden variables. <span class="hl">Enumeration</span> does this directly, in exponential time in the worst case.

- Exact inference is linear in <span class="hl">polytrees</span> and NP-hard in general. Variable elimination avoids repeated work.

- <span class="hl">Direct sampling</span> generates worlds from the network. <span class="hl">Rejection sampling</span> keeps only the samples that match the evidence, and wastes most of them when the evidence is unlikely.

- <span class="hl">Likelihood weighting</span> fixes the evidence and weights each sample by the likelihood of the evidence. All sampling estimates converge as the number of samples grows.

- <span class="hl">Next week (W10)</span>: reasoning over time, and decisions
  - Session A: Markov models and hidden Markov models
  - Session B: utility, Markov decision processes, value iteration
  - Reading: textbook Sections 14.1–14.3, 16.1–16.2, and 17.1–17.2

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
