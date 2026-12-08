---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 2
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-2-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 02: Solving Problems by Searching</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span class="text-gray-900 dark:text-gray-100">Solving Problems by Searching</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Problem-Solving Agents</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Search Algorithms</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Uninformed Search</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Informed Search</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Properties of A*</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Heuristic Functions</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Problem-Solving Agents</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Search Problems and Solutions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Example Problems</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Search Algorithms</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Uninformed Search</span></p>
  </div>

</div>

---
layout: prism
heading: Problem-Solving Agents (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.933em;">

- Last week: a goal-based agent asks which actions lead to its goal. When the right action is not obvious, the agent must <span class="hl">plan ahead</span>.

- A <span class="hl">problem-solving agent</span> finds a sequence of actions that reaches a goal state. The computation is called <span class="hl">search</span>.

- It works in four phases:
  - <span class="hl">Goal formulation</span>: decide which states count as success
  - <span class="hl">Problem formulation</span>: decide which states and actions to consider
  - <span class="hl">Search</span>: simulate action sequences in the model until one reaches the goal
  - <span class="hl">Execution</span>: carry out the actions of the solution, one at a time

- This week we assume the simplest task environment: fully observable, deterministic, known, and discrete.
  - Then the solution is a fixed sequence of actions. The agent can execute it without looking at the percepts.

- The agent searches in an abstract <span class="hl">model</span> of the world, not in the world itself.

</div>

---
layout: prism
heading: Problem-Solving Agents (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A <span class="hl">search problem</span> is defined by six parts:
  - A set of possible <span class="hl">states</span>, called the state space
  - The <span class="hl">initial state</span> $s_0$
  - A set of <span class="hl">goal states</span>, given by a test $\text{IS-GOAL}(s)$
  - The <span class="hl">actions</span> available in each state: $\text{ACTIONS}(s)$
  - A <span class="hl">transition model</span>: $\text{RESULT}(s, a)$ is the state that results from doing $a$ in $s$
  - An <span class="hl">action cost function</span>: $c(s, a, s')$

- A sequence of actions forms a <span class="hl">path</span>. A <span class="hl">solution</span> is a path from the initial state to a goal state.

- The cost of a path is the sum of its action costs. An <span class="hl">optimal solution</span> has the lowest path cost among all solutions.

- The state space can be drawn as a <span class="hl">graph</span>: the vertices are states and the edges are actions.

- A good formulation removes every detail that does not matter for the solution. This is called <span class="hl">abstraction</span>.

</div>

---
layout: prism
heading: "Example: Route Finding"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.927em;">

- Our running example for this week: finding a route on a map

<svg viewBox="0 0 560 240" style="width: 46%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
</svg>

- <span class="hl">States</span>: the city we are in (S, A, B, C, D, E, G). The <span class="hl">initial state</span> is S and the <span class="hl">goal state</span> is G.

- <span class="hl">Actions</span>: move to a neighboring city along a road. The <span class="hl">action cost</span> is the number next to the edge (the length of the road).

- There are several paths from S to G. For example: S–A–C–G (cost 12), S–B–D–G (cost 12), S–A–C–D–G (cost 10)

</div>

---
layout: prism
heading: Example Problems
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The <span class="hl">8-puzzle</span>
  - States: the arrangement of eight tiles and the blank
  - Actions: move the blank Left, Right, Up, or Down
  - Action cost: 1 per move
  - There are $9!/2 = 181{,}440$ reachable states.

- The <span class="hl">vacuum world</span>
  - States: the agent location and the dirt in each square, $2 \times 2^2 = 8$ states
  - Actions: Left, Right, Suck

- <span class="hl">Real-world problems</span>
  - Route finding (navigation, airline travel planning)
  - Touring problems (the traveling salesperson problem)
  - VLSI layout, robot navigation, assembly sequencing

</div>
<div>

<div style="display: flex; gap: 1.2rem; justify-content: center; margin-top: 0.4rem;">
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">Start state</text>
</svg>
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">Goal state</text>
</svg>
</div>

</div>
</div>

---
layout: prism
heading: "Exercise: Formulating a Problem"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- You have a 4-liter jug and a 3-liter jug, and a water tap. The jugs have no measuring marks.

- You can fill a jug completely, empty a jug, or pour water from one jug into the other until the first is empty or the second is full.

- The goal is to have exactly 2 liters in the 4-liter jug.

- (a) Formulate this as a search problem: states, initial state, actions, goal test, and action cost.

- (b) How many states are in the state space?

- &#40;c&#41; Find a solution.

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Formulating a Problem"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) One formulation
  - State: a pair $(x, y)$, where $x \in \{0,\ldots,4\}$ is the water in the 4-liter jug and $y \in \{0,\ldots,3\}$ the water in the 3-liter jug
  - Initial state: $(0, 0)$
  - Actions: fill either jug, empty either jug, pour from one jug into the other (six actions)
  - Goal test: $x = 2$
  - Action cost: 1 per action

- (b) There are $5 \times 4 = 20$ states. Not all of them can be reached from $(0, 0)$.

- &#40;c&#41; A solution with six actions, which is the shortest possible:

$$(0,0) \rightarrow (4,0) \rightarrow (1,3) \rightarrow (1,0) \rightarrow (0,1) \rightarrow (4,1) \rightarrow (2,3)$$

<div class="sub-item">

The amount of water is a real number, but only integer amounts can occur. Choosing the pair of integers as the state is the abstraction step.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Problem-Solving Agents</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Search Algorithms</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Search Trees and Best-First Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Measuring Performance</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Uninformed Search</span></p>
  </div>

</div>

---
layout: prism
heading: Search Algorithms (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A search algorithm builds a <span class="hl">search tree</span> on top of the state-space graph.
  - The root is the initial state. Each <span class="hl">node</span> of the tree corresponds to a state, and each edge to an action.
  - The state space describes the world. The search tree describes the paths that the algorithm has tried.

- A node stores four things: the <span class="hl">state</span>, the <span class="hl">parent</span> node, the <span class="hl">action</span> that produced it, and the <span class="hl">path cost</span> $g(n)$ from the root.
  - Following the parent pointers from a goal node back to the root gives the solution.

- To <span class="hl">expand</span> a node, apply every available action to its state and generate a child node for each result.

- The <span class="hl">frontier</span> is the set of nodes that have been generated but not yet expanded. The set of states for which a node has been generated is called <span class="hl">reached</span>.

- The frontier separates the reached part of the state space from the unreached part. Search algorithms differ only in <span class="hl">which frontier node they expand next</span>.

---
layout: prism
heading: Search Algorithms (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.822em;">

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">Best-first search</span>: expand the frontier node with the lowest value of an evaluation function $f(n)$.

```python
def best_first_search(problem, f):
    node = Node(problem.initial)
    frontier = PriorityQueue(order_by=f)      # the node with the lowest f comes out first
    frontier.add(node)
    reached = {problem.initial: node}
    while frontier:
        node = frontier.pop()
        if problem.is_goal(node.state):
            return node                        # follow the parents to read the solution
        for child in expand(problem, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                frontier.add(child)
    return None                                # no solution
```

- The <span class="hl">reached</span> table prevents the search from exploring a state twice. Changing $f$ gives a different algorithm: almost every algorithm of today is a special case of this program.

</div>

---
layout: prism
heading: Search Algorithms (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- We compare search algorithms by four criteria:
  - <span class="hl">Completeness</span>: does it always find a solution when one exists, and report failure when none exists?
  - <span class="hl">Cost optimality</span>: does it find a solution with the lowest path cost?
  - <span class="hl">Time complexity</span>: how long does it take? We count the nodes generated.
  - <span class="hl">Space complexity</span>: how much memory does it need? We count the nodes stored.

- The state-space graph is often given implicitly and can be infinite, so we measure complexity with three numbers:
  - $b$: the <span class="hl">branching factor</span>, the maximum number of successors of a node
  - $d$: the <span class="hl">depth</span> of the shallowest goal node
  - $m$: the maximum length of any path in the state space

- A search tree with branching factor $b$ has $b^k$ nodes at depth $k$. The number of nodes grows <span class="hl">exponentially</span> with the depth.
  - This exponential growth is the central difficulty of search. Everything else today is about fighting it.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Problem-Solving Agents</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Search Algorithms</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Uninformed Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Breadth-First and Uniform-Cost Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Depth-First Search and Iterative Deepening</span></p>
  </div>

</div>

---
layout: prism
heading: Breadth-First Search
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.883em;">

- An <span class="hl">uninformed</span> search algorithm knows nothing about how close a state is to the goal.

- <span class="hl">Breadth-first search</span> (BFS) expands the shallowest node first: $f(n) = \text{depth}(n)$.
  - The frontier is a first-in-first-out queue.
  - All nodes at depth $k$ are expanded before any node at depth $k+1$.

- Properties
  - Complete: yes, if $b$ is finite
  - Cost-optimal: only if all actions have the same cost. It finds the solution with the fewest actions.
  - Time and space: $1 + b + b^2 + \cdots + b^d = O(b^d)$

- Memory is the bigger problem. With $b = 10$, one million nodes per second, and 1 KB per node:

<div style="margin: 0.4rem auto 0 auto; width: 70%; font-size: 0.82em;">

| Depth $d$ | Nodes | Time | Memory |
|---|---|---|---|
| 4 | about $10^4$ | 11 milliseconds | 11 MB |
| 8 | about $10^8$ | 2 minutes | 110 GB |
| 12 | about $10^{12}$ | 13 days | 1,100 TB |

</div>

</div>

---
layout: prism
heading: Uniform-Cost Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- When actions have different costs, expand the node with the lowest path cost: $f(n) = g(n)$.
  - This is <span class="hl">uniform-cost search</span> (UCS). In algorithms courses it is called Dijkstra's algorithm.
  - The frontier is a priority queue ordered by $g$.

- Physical picture: the search spreads like a wave from the initial state. Every state with cost less than $g$ is expanded before any state with cost $g$.

- The goal test must be applied when a node is <span class="hl">expanded</span>, not when it is generated.
  - In our example, G is first generated through C with cost 12. A cheaper path through D with cost 10 is found later.

- Properties
  - Complete and cost-optimal, if every action cost is at least some $\epsilon > 0$
  - Time and space: $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$, where $C^*$ is the cost of the optimal solution
  - With equal action costs this is $O(b^{d+1})$, similar to breadth-first search.

---
layout: prism
heading: "Exercise: BFS and UCS by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.975em;">

<svg viewBox="0 0 560 240" style="width: 40%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
</svg>

- Find a path from S to G in the graph above. Break ties by expanding the node that comes first in the alphabet.

- (a) Give the order in which <span class="hl">breadth-first search</span> expands the nodes, and the path it finds with its cost. Apply the goal test when a node is expanded.

- (b) Give the order in which <span class="hl">uniform-cost search</span> expands the nodes, with the $g$ value of each, and the path it finds with its cost.

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: BFS and UCS by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.884em;">

- (a) BFS expands by depth: S, then A, B, E, then C, D, then G.
  - G is first reached through C, so the path is S–A–C–G with <span class="hl">cost 12</span>. It has the fewest edges (three) but is not the cheapest.

- (b) UCS expands in order of $g$:

<div style="margin: 0.4rem auto 0 auto; width: 88%; font-size: 0.8em;">

| Step | Expand | Frontier after the step ($g$ in parentheses) |
|---|---|---|
| 1 | S (0) | A (2), E (3), B (5) |
| 2 | A (2) | E (3), B (4), C (6) |
| 3 | E (3) | B (4), C (6) |
| 4 | B (4) | C (6), D (8) |
| 5 | C (6) | D (7), G (12) |
| 6 | D (7) | G (10) |
| 7 | G (10) | goal reached |

</div>

- The path is S–A–C–D–G with <span class="hl">cost 10</span>, which is optimal. Note how B, D, and G were each replaced by a cheaper entry.

</div>

---
layout: prism
heading: Depth-First Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Depth-first search</span> (DFS) expands the deepest node first: $f(n) = -\text{depth}(n)$.
  - The frontier is a last-in-first-out stack. The search follows one path to its end and then backs up.

- Properties
  - Cost-optimal: no. It returns the first solution it finds.
  - Complete: in a finite state space, yes if it checks for cycles. In an infinite state space it can follow one path forever.
  - Time: $O(b^m)$, which can be much larger than $O(b^d)$

- Then why use it? <span class="hl">Memory</span>.
  - A tree-like DFS stores only the current path and the unexpanded siblings along it: $O(bm)$ nodes.
  - At depth 12 with $b = 10$, that is about 120 nodes instead of $10^{12}$.

- <span class="hl">Depth-limited search</span>: treat nodes at depth $\ell$ as if they had no successors.
  - It never runs forever, but it fails if the shallowest solution is deeper than $\ell$.
  - A good limit $\ell$ is usually not known in advance.

---
layout: prism
heading: Iterative Deepening Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Iterative deepening search</span> (IDS): run depth-limited search with $\ell = 0, 1, 2, \ldots$ until a solution is found.

- It combines the advantages of the two algorithms:
  - Like BFS it is complete, and cost-optimal when all actions have the same cost.
  - Like DFS it needs only $O(bd)$ memory.

- It repeats the upper levels of the tree many times. Is that wasteful? Count the generated nodes:

$$N_{\text{IDS}} = d\,b + (d-1)\,b^2 + \cdots + 1 \cdot b^d, \qquad N_{\text{BFS}} = b + b^2 + \cdots + b^d$$

- For $b = 10$ and $d = 5$: $N_{\text{IDS}} = 123{,}450$ and $N_{\text{BFS}} = 111{,}110$. Only 11% more.
  - Most nodes of a tree are at the bottom level, and that level is generated only once.

- Iterative deepening is the preferred uninformed method when the state space is larger than memory and the depth of the solution is unknown.

---
layout: prism
heading: Comparing Uninformed Search Algorithms
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0.6rem auto 0 auto; width: 100%; font-size: 0.86em;">

| Criterion | Breadth-first | Uniform-cost | Depth-first | Depth-limited | Iterative deepening |
|---|---|---|---|---|---|
| Complete? | Yes | Yes | No | No | Yes |
| Cost-optimal? | Equal costs only | Yes | No | No | Equal costs only |
| Time | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(b^m)$ | $O(b^\ell)$ | $O(b^d)$ |
| Space | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(bm)$ | $O(b\ell)$ | $O(bd)$ |

</div>

- The table assumes a finite branching factor $b$, action costs of at least $\epsilon > 0$, and tree-like versions of the depth-first algorithms.

- Every algorithm takes exponential time in the worst case. The algorithms differ in memory and in which solution they return.

- To do better we need <span class="hl">information about the goal</span>. That is the topic of Session B.

---
layout: prism
heading: "Playground: Uninformed Search"
---

<SearchPlayground lang="en" mode="uninformed" />

---
layout: prism
heading: "Lab: BFS and UCS as Best-First Search"
---

<PyRunner>

```python
import heapq
graph = {"S": {"A": 2, "B": 5, "E": 3}, "A": {"S": 2, "B": 2, "C": 4}, "B": {"S": 5, "A": 2, "D": 4},
         "C": {"A": 4, "D": 1, "G": 6}, "D": {"B": 4, "C": 1, "G": 3}, "E": {"S": 3}, "G": {"C": 6, "D": 3}}

def best_first(f, start="S", goal="G"):
    frontier = [(f(start, 0, 0), 0, start, 0, 0, [start])]    # (priority, tie, state, g, depth, path)
    reached = {start: frontier[0][0]}; expanded = []; tie = 0
    while frontier:
        p, _, s, g, d, path = heapq.heappop(frontier)
        if p > reached[s]: continue                           # a better entry was already expanded
        expanded.append(s)
        if s == goal: return path, g, expanded
        for s2, c in graph[s].items():
            p2 = f(s2, g + c, d + 1)
            if s2 not in reached or p2 < reached[s2]:
                reached[s2] = p2; tie += 1
                heapq.heappush(frontier, (p2, tie, s2, g + c, d + 1, path + [s2]))

for name, f in [("BFS", lambda s, g, d: d), ("UCS", lambda s, g, d: g)]:
    path, cost, expanded = best_first(f)
    print(f"{name}  path {'-'.join(path):10s} cost {cost:2d}   expanded {' '.join(expanded)}")
```

</PyRunner>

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

- A <span class="hl">search problem</span> has states, an initial state, goal states, actions, a transition model, and action costs. A solution is a path from the initial state to a goal state.

- Search algorithms build a <span class="hl">search tree</span>. They keep a <span class="hl">frontier</span> of nodes to expand and a table of <span class="hl">reached</span> states.

- <span class="hl">Best-first search</span> expands the node with the lowest $f(n)$. The choice of $f$ defines the algorithm.

- Uninformed algorithms
  - Breadth-first: $f$ = depth. Optimal for equal costs, but needs $O(b^d)$ memory.
  - Uniform-cost: $f = g$. Optimal for any positive costs.
  - Depth-first: needs only $O(bm)$ memory, but is neither complete nor optimal.
  - Iterative deepening: the completeness of BFS with the memory of DFS.

- All of them take exponential time in the worst case.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 02 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Informed Search · Properties of A* · Heuristic Functions</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Informed Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Greedy Best-First Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">A* Search</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Properties of A*</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Heuristic Functions</span></p>
  </div>

</div>

---
layout: prism
heading: Heuristic Functions and Informed Search
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.925em;">

- <span class="hl">Informed search</span> uses problem-specific knowledge about where the goal is. The knowledge comes as a <span class="hl">heuristic function</span>.

- $h(n)$ = <span class="hl">estimated</span> cost of the cheapest path from the state at node $n$ to a goal state
  - At a goal state, $h = 0$.
  - In route finding, the straight-line distance to the goal is a natural heuristic.

<svg viewBox="0 0 560 240" style="width: 44%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <text x="28" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=8</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <text x="70" y="9" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=11</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <text x="205" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=6</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <text x="205" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=4</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <text x="365" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=3</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <text x="365" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=2</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
  <text x="539" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=0</text>
</svg>

- We attach heuristic values to the example graph. For example, $h(\text{B}) = 4$, while the true cheapest cost from B to G is 7.

</div>

---
layout: prism
heading: Greedy Best-First Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Greedy best-first search</span> expands the node that appears to be closest to the goal: $f(n) = h(n)$.

- On the example graph:
  - Expand S. Its successors are A ($h = 6$), B ($h = 4$), E ($h = 11$).
  - Expand B, the lowest. Its new successor is D ($h = 2$).
  - Expand D. Its new successor is G ($h = 0$).
  - The path is S–B–D–G with <span class="hl">cost 12</span>. Only four nodes were expanded.

- It is fast, but the path is <span class="hl">not optimal</span>. The optimal cost is 10.
  - The algorithm ignores the cost already paid. The first step to B costs 5, and greedy search never reconsiders it.

- Properties
  - Complete in finite state spaces (with a reached table), not complete in infinite ones
  - Not cost-optimal
  - Worst-case time and space $O(|V|)$, but with a good heuristic often close to $O(bm)$

---
layout: prism
heading: A* Search (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">A* search</span> combines the cost paid so far and the estimated cost to go:

$$f(n) = g(n) + h(n)$$

- $g(n)$ is the path cost from the initial state to $n$, and $h(n)$ is the estimated cost from $n$ to the goal.
  - So $f(n)$ is the <span class="hl">estimated cost of the best solution that passes through $n$</span>.

- Two extreme cases show what A* interpolates between:
  - $h = 0$ gives $f = g$: uniform-cost search. It is optimal but uses no information.
  - Ignoring $g$ gives $f = h$: greedy search. It uses the information but forgets the cost paid.

- As in uniform-cost search, the goal test is applied when a node is expanded, and a state can be reached again through a cheaper path.

- A* is complete if every action cost is at least $\epsilon > 0$ and the state space is finite or has a solution.

---
layout: prism
heading: A* Search (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1fr 1.25fr; column-gap: 1.2rem; align-items: center;">
<div>

<svg viewBox="0 0 560 240" style="width: 100%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <text x="28" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=8</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <text x="70" y="9" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=11</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <text x="205" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=6</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <text x="205" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=4</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <text x="365" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=3</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <text x="365" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=2</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
  <text x="539" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=0</text>
</svg>

</div>
<div style="font-size: 0.8em;">

| Step | Expand ($g$, $f$) | Frontier after the step ($f = g + h$) |
|---|---|---|
| 1 | S (0, 8) | A (8), B (9), E (14) |
| 2 | A (2, 8) | B (8), C (9), E (14) |
| 3 | B (4, 8) | C (9), D (10), E (14) |
| 4 | C (6, 9) | D (9), G (12), E (14) |
| 5 | D (7, 9) | G (10), E (14) |
| 6 | G (10, 10) | goal reached |

</div>
</div>

- The path is S–A–C–D–G with <span class="hl">cost 10</span>, which is optimal.

- Uniform-cost search also expanded E (seven nodes). A* never expands E, because $f(\text{E}) = 14$ is larger than the solution cost 10 (six nodes).

- B was replaced in step 2 ($f$ from 9 to 8) and D in step 4 ($f$ from 10 to 9).

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Informed Search</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Properties of A*</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Admissibility and Consistency</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Optimality and Search Contours</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Heuristic Functions</span></p>
  </div>

</div>

---
layout: prism
heading: Admissibility and Consistency
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.917em;">

- Let $h^*(n)$ be the true cost of the cheapest path from $n$ to a goal.

- A heuristic is <span class="hl">admissible</span> if it never overestimates: $h(n) \le h^*(n)$ for every $n$.
  - An admissible heuristic is optimistic. The straight-line distance is admissible, because no road is shorter than the straight line.

- A heuristic is <span class="hl">consistent</span> if for every node $n$ and every successor $n'$ generated by an action $a$:

$$h(n) \le c(n, a, n') + h(n')$$

- This is a <span class="hl">triangle inequality</span>: the estimate from $n$ cannot exceed the cost of one step plus the estimate from $n'$.

- Consistency is the stronger condition: every consistent heuristic is admissible. (Proof: induction on the number of steps to the goal.)

- With a consistent heuristic, $f$ never decreases along a path, and the first time A* expands a state it has already found the cheapest path to it.

</div>

---
layout: prism
heading: Why A* Is Cost-Optimal
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.849em;">

<div class="theorem-box" style="margin: 0.2rem auto 0.8rem auto;">
<div class="theorem-box-title">Theorem</div>
<div class="theorem-box-body">

If $h$ is admissible, then A* returns a solution with the lowest path cost.

</div>
</div>

- Proof by contradiction. Let $C^*$ be the cost of the optimal solution, and suppose A* returns a path with cost $C > C^*$.

- Then some node $n$ on the optimal path was never expanded. Otherwise A* would have returned the optimal path.

- For this node, with $g^*(n)$ the cost of the optimal path from the start to $n$:

$$f(n) = g^*(n) + h(n) \le g^*(n) + h^*(n) = C^*$$

- The inequality uses admissibility. So $f(n) \le C^* < C$.

- But A* expands nodes in order of $f$, and it returned a goal node with $f = C$. It would have expanded $n$ before that. This is a contradiction.

</div>

---
layout: prism
heading: Search Contours
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.884em;">

- Think of $f$ as a height on the state space. A* expands states in order of increasing $f$, like water filling a landscape.

- With a consistent heuristic and optimal cost $C^*$:
  - A* expands every node with $f(n) < C^*$,
  - and no node with $f(n) > C^*$.

- Uniform-cost search ($h = 0$) has circular contours around the start: it spreads in all directions.
  - A good heuristic stretches the contours toward the goal, so fewer states lie inside the contour $f = C^*$.
  - The closer $h$ is to $h^*$, the narrower the band around the optimal path.

- A* is <span class="hl">optimally efficient</span>: no other algorithm that extends paths from the start and uses the same heuristic can safely expand fewer nodes with $f < C^*$.

- <span class="hl">Weighted A*</span>: $f(n) = g(n) + W \cdot h(n)$ with $W > 1$.
  - It searches less but the solution can cost up to $W \cdot C^*$. This trades optimality for speed.
  - $W = 0$ is uniform-cost search, $W = 1$ is A*, and $W \to \infty$ approaches greedy search.

</div>

---
layout: prism
heading: "Playground: Informed Search"
---

<SearchPlayground lang="en" mode="informed" />

---
layout: prism
heading: "Exercise: An Inadmissible Heuristic"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<svg viewBox="0 0 560 240" style="width: 40%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <text x="28" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=8</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <text x="70" y="9" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=11</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <text x="205" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=6</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <text x="205" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=4</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <text x="365" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=3</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <text x="365" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=2</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
  <text x="539" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=0</text>
</svg>

- In the graph above, change the heuristic value of C to $h(\text{C}) = 7$. All other values stay the same.

- (a) Is the new heuristic admissible? Answer by computing the true cheapest cost $h^*(\text{C})$ from C to G.

- (b) Run A* with the new heuristic. Give the order of expansion, the path found, and its cost.

- &#40;c&#41; Is the result optimal? Which step of the optimality proof fails?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: An Inadmissible Heuristic"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.921em;">

- (a) $h^*(\text{C}) = \min(6,\ 1 + 3) = 4$. Since $h(\text{C}) = 7 > 4$, the heuristic overestimates. It is <span class="hl">not admissible</span>.

- (b) A* with $h(\text{C}) = 7$:

<div style="margin: 0.4rem auto 0 auto; width: 84%; font-size: 0.8em;">

| Step | Expand ($g$, $f$) | Frontier after the step ($f$) |
|---|---|---|
| 1 | S (0, 8) | A (8), B (9), E (14) |
| 2 | A (2, 8) | B (8), C (13), E (14) |
| 3 | B (4, 8) | D (10), C (13), E (14) |
| 4 | D (8, 10) | G (11), C (13), E (14) |
| 5 | G (11, 11) | goal reached |

</div>

- The path is S–A–B–D–G with <span class="hl">cost 11</span>.

- &#40;c&#41; It is not optimal: the optimal cost is 10. The node C lies on the optimal path, but $f(\text{C}) = 6 + 7 = 13 > C^* = 10$. The step $f(n) \le C^*$ of the proof needs $h(n) \le h^*(n)$, and that fails at C.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Informed Search</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Properties of A*</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Heuristic Functions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Heuristics for the 8-Puzzle</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Heuristics from Relaxed Problems</span></p>
  </div>

</div>

---
layout: prism
heading: Heuristics for the 8-Puzzle
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Two admissible heuristics for the 8-puzzle
  - $h_1$ = the <span class="hl">number of misplaced tiles</span>
  - $h_2$ = the sum of the <span class="hl">Manhattan distances</span> of the tiles from their goal positions

- For the start state on the right
  - $h_1 = 5$ (tiles 8, 1, 2, 6, 5)
  - $h_2 = 3 + 1 + 2 + 2 + 2 = 10$
  - The true optimal solution has length 14.

- Both are admissible: a misplaced tile must move at least once, and one move shifts one tile by one square.

- $h_2 \ge h_1$ for every state. We say that $h_2$ <span class="hl">dominates</span> $h_1$.
  - With a dominating heuristic, A* never expands more nodes.

</div>
<div>

<div style="display: flex; gap: 1.2rem; justify-content: center; margin-top: 0.4rem;">
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">Start state</text>
</svg>
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">Goal state</text>
</svg>
</div>

</div>
</div>

---
layout: prism
heading: Heuristics from Relaxed Problems
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.881em;">

- Where do good heuristics come from? A problem with fewer restrictions on the actions is called a <span class="hl">relaxed problem</span>.

- The rule of the 8-puzzle: a tile can move from square X to square Y if X is adjacent to Y <span class="hl">and</span> Y is blank.
  - Remove "Y is blank": a tile can move to any adjacent square. The optimal cost of this relaxed problem is $h_2$, the Manhattan distance.
  - Remove both conditions: a tile can jump to any square. The optimal cost is $h_1$, the number of misplaced tiles.

- Relaxing a problem adds edges to the state-space graph. Every solution of the original problem is still a solution, so the optimal cost of the relaxed problem can only be lower.
  - Therefore <span class="hl">the optimal cost of a relaxed problem is an admissible heuristic</span>. It is also consistent.

- With several admissible heuristics and none dominating, use $h(n) = \max\{h_1(n), \ldots, h_k(n)\}$. It is admissible and dominates each of them.

- Other sources: <span class="hl">pattern databases</span> store the exact solution cost of subproblems, and heuristics can also be <span class="hl">learned</span> from solved examples.

</div>

---
layout: prism
heading: "Lab: A* on the 8-Puzzle"
---

<PyRunner>

```python
import heapq
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
def h1(s): return sum(1 for i, t in enumerate(s) if t and t != GOAL[i])          # misplaced tiles
def h2(s): return sum(abs(i // 3 - (t - 1) // 3) + abs(i % 3 - (t - 1) % 3)      # Manhattan distance
                      for i, t in enumerate(s) if t)
def neighbors(s):
    i = s.index(0); r, c = divmod(i, 3)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            j = (r + dr) * 3 + c + dc; t = list(s); t[i], t[j] = t[j], t[i]; yield tuple(t)
def astar(start, h):
    frontier = [(h(start), 0, start)]; g = {start: 0}; expanded = 0
    while frontier:
        f, cost, s = heapq.heappop(frontier)
        if cost > g[s]: continue
        if s == GOAL: return cost, expanded
        expanded += 1
        for s2 in neighbors(s):
            if s2 not in g or cost + 1 < g[s2]:
                g[s2] = cost + 1; heapq.heappush(frontier, (cost + 1 + h(s2), cost + 1, s2))
start = (8, 1, 3, 4, 0, 2, 7, 6, 5)
print("h1 =", h1(start), " h2 =", h2(start))
for name, h in [("h = 0 (uniform-cost)", lambda s: 0), ("h1 (misplaced tiles)", h1), ("h2 (Manhattan)", h2)]:
    cost, expanded = astar(start, h)
    print(f"{name:22s} solution length {cost:2d}   nodes expanded {expanded:6d}")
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

<div style="font-size: 0.98em;">

- A <span class="hl">heuristic</span> $h(n)$ estimates the cost from $n$ to the goal. Informed search uses it to decide which node to expand.

- <span class="hl">Greedy best-first search</span>: $f = h$. Fast, but not optimal.

- <span class="hl">A* search</span>: $f = g + h$. Complete, and cost-optimal if $h$ is admissible.
  - A consistent heuristic satisfies a triangle inequality, and then $f$ never decreases along a path.
  - A better heuristic means fewer expanded nodes. In the lab: 4157, 301, and 76 nodes for $h = 0$, $h_1$, and $h_2$.

- Admissible heuristics can be derived from <span class="hl">relaxed problems</span>.

- <span class="hl">Next week (W03)</span>: Local search and games
  - Session A: hill climbing, simulated annealing, genetic algorithms
  - Session B: minimax and alpha–beta pruning
  - Reading: textbook Section 4.1 and Sections 5.1–5.3

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
