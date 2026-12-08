---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 7
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-7-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 07: Planning and Uncertainty</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span class="text-gray-900 dark:text-gray-100">Planning and Uncertainty</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Knowledge Representation</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Classical Planning</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Planning as Search</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Acting under Uncertainty</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Probability</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Bayes' Rule</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Knowledge Representation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Ontologies and Categories</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Inheritance and Defaults</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Classical Planning</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Planning as Search</span></p>
  </div>

</div>

---
layout: prism
heading: Ontological Engineering
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.858em;">

- W05 and W06 gave us languages (propositional and first-order logic) and inference methods. The remaining question: <span class="hl">what content</span> do we put into the knowledge base?

- Toy domains need a handful of predicates. Real domains need general concepts that appear everywhere:
  - categories of objects, substances and measures, events and time, beliefs of other agents.

- <span class="hl">Ontological engineering</span>: deciding how to represent such general concepts. An <span class="hl">ontology</span> fixes the vocabulary of a domain: its categories, relations, and the rules that connect them.

- An <span class="hl">upper ontology</span> is a framework of the most general concepts (Thing, Physical object, Event, Person, ...). More specific concepts are placed below them.

- Why it matters in practice
  - Knowledge bases written by different people can be combined only if they share an ontology.
  - Knowledge graphs of search engines, medical terminologies, and product catalogs are large ontologies.

- No single ontology has been accepted for everything. In practice an ontology is built for a purpose, and a good one is general enough to be reused.

</div>

---
layout: prism
heading: Categories and Objects
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Much reasoning happens at the level of <span class="hl">categories</span>. We see one object, recognize its category, and use what we know about the category.
  - "This is a laptop, so it has a battery and it can be closed."

- Categories in first-order logic
  - Membership: $\textit{Mina} \in \textit{Students}$
  - Subcategory: $\textit{Students} \subset \textit{Persons}$
  - A property of all members: $\forall x\; x \in \textit{Students} \Rightarrow \textit{HasStudentID}(x)$

- <span class="hl">Inheritance</span>: a member of a subcategory is a member of the category, so it has the properties of the category.
  - $\textit{Mina} \in \textit{Students}$ and $\textit{Students} \subset \textit{Persons}$ give $\textit{Mina} \in \textit{Persons}$, and then every rule about persons applies to Mina.

- Subcategory relations organize categories into a <span class="hl">taxonomy</span>: a hierarchy such as the classification of living things, library subjects, or the courses of a curriculum.

- Relations between categories
  - <span class="hl">Disjoint</span>: no common members. Undergraduates and graduate students.
  - <span class="hl">Exhaustive decomposition</span>: together they cover the category. Every student is an undergraduate or a graduate student.
  - <span class="hl">Partition</span>: disjoint and exhaustive.

</div>

---
layout: prism
heading: Semantic Networks and Defaults
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.828em;">

<div style="display: grid; grid-template-columns: 1.9fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- A <span class="hl">semantic network</span> draws categories and objects as nodes and relations as links. Inheritance means following the links upwards.

- "Can Polly fly?" Going up from Polly to Parrots to Birds finds "can fly: yes".

- "Can Pip fly?" The search finds "no" at Penguins first. The value of the more specific category overrides the <span class="hl">default</span> of the general one.

- In first-order logic this is hard.
  - $\forall x\; x \in \textit{Birds} \Rightarrow \textit{CanFly}(x)$ together with "penguins cannot fly" is a contradiction.
  - Logic is <span class="hl">monotonic</span>: adding a sentence never removes something that was entailed.

- Defaults with exceptions need <span class="hl">nonmonotonic reasoning</span>, in which new information can withdraw a conclusion, or probabilities ("most birds fly", Session B).

</div>
<div>

<svg viewBox="0 0 330 250" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M150 79 L150 39" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="158.0" y="63.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">subset</text>
  <path d="M70 147 L150 105" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="102.0" y="130.0" text-anchor="end" style="font-size: 9.5px; fill: #6b7280;">subset</text>
  <path d="M230 147 L150 105" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="198.0" y="130.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">subset</text>
  <path d="M70 213 L70 173" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="78.0" y="197.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">member</text>
  <path d="M230 213 L230 173" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="238.0" y="197.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">member</text>
  <rect x="108" y="13" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="150" y="30.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Animals</text>
  <rect x="108" y="79" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="150" y="96.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Birds</text>
  <rect x="28" y="147" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="70" y="164.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Parrots</text>
  <rect x="188" y="147" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="230" y="164.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Penguins</text>
  <rect x="28" y="213" width="84" height="26" rx="13" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.3;"/>
  <text x="70" y="230.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Polly</text>
  <rect x="188" y="213" width="84" height="26" rx="13" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.3;"/>
  <text x="230" y="230.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Pip</text>
  <text x="200" y="96" style="font-size: 10.5px; font-weight: 700; fill: #4ba08f;">can fly: yes</text>
  <text x="278" y="164" style="font-size: 10.5px; font-weight: 700; fill: #dc2626;">no</text>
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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Knowledge Representation</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Classical Planning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">States, Goals, Action Schemas</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Example: A Delivery Robot</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Planning as Search</span></p>
  </div>

</div>

---
layout: prism
heading: Classical Planning
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- <span class="hl">Planning</span>: find a sequence of actions that leads from the initial state to a goal. The search agents of W02 did this too, but with two limits.
  - States were black boxes, so every problem needed its own successor function and its own heuristic.
  - A person had to write that code for every new problem.

- <span class="hl">Classical planning</span> uses a factored representation: a state is described by facts, and actions are described by what they require and what they change. One planner then solves every problem written in this language.
  - The environment is fully observable, deterministic, static, and has a single agent.

- The language is <span class="hl">PDDL</span> (Planning Domain Definition Language).

- A <span class="hl">state</span> is a conjunction of ground atomic <span class="hl">fluents</span> (facts that can change over time).
  - $\textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{In}(P_1, \textit{Office}) \land \textit{HandEmpty}$
  - <span class="hl">Closed-world assumption</span>: every fluent that is not mentioned is false.

- A <span class="hl">goal</span> is a conjunction of literals that must hold: $\textit{In}(P_1, \textit{Lab}) \land \textit{In}(P_2, \textit{Office})$. Any state that contains them is a goal state, wherever the robot is.

</div>

---
layout: prism
heading: Action Schemas
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.824em;">

- An <span class="hl">action schema</span> describes a whole family of actions with variables. It has a <span class="hl">precondition</span> (what must hold before) and an <span class="hl">effect</span> (what changes).

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.86em;">

| Action | Precondition | Effect |
|---|---|---|
| $\textit{Move}(a, b)$ | $\textit{At}(\textit{Robot}, a) \land \textit{Adjacent}(a, b)$ | $\neg \textit{At}(\textit{Robot}, a) \land \textit{At}(\textit{Robot}, b)$ |
| $\textit{Pick}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{In}(p, r) \land \textit{HandEmpty}$ | $\neg \textit{In}(p, r) \land \neg \textit{HandEmpty} \land \textit{Holding}(p)$ |
| $\textit{Drop}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{Holding}(p)$ | $\textit{In}(p, r) \land \textit{HandEmpty} \land \neg \textit{Holding}(p)$ |

</div>

- A ground action is <span class="hl">applicable</span> in a state $s$ if $s$ contains every positive literal of its precondition.

- The positive literals of the effect are the <span class="hl">add list</span>, and the negated ones are the <span class="hl">delete list</span>. The result of an action is

$$\text{RESULT}(s, a) = (s - \text{DEL}(a)) \cup \text{ADD}(a)$$

- Everything that the effect does not mention stays as it was. The schema does not have to list what does <span class="hl">not</span> change, which solves the frame problem for this simple setting.

- Three schemas describe all actions of the domain: 4 moves, 6 picks, and 6 drops for 3 rooms and 2 packages.

</div>

---
layout: prism
heading: "Example: A Delivery Robot"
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

- Three rooms in a row: Lab – Hall – Office. The robot can carry one package at a time.

- Initial state
  - $\textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{HandEmpty}$
  - $\textit{In}(P_1, \textit{Office}) \land \textit{In}(P_2, \textit{Lab})$

- Goal: swap the two packages.
  - $\textit{In}(P_1, \textit{Lab}) \land \textit{In}(P_2, \textit{Office})$

- A <span class="hl">plan</span> is a sequence of applicable actions from the initial state to a state that satisfies the goal. The shortest plan has 9 actions.
  - $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Pick}(P_2, \textit{Lab})$, $\textit{Move}(\textit{Lab}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Office})$, $\textit{Drop}(P_2, \textit{Office})$,
  - $\textit{Pick}(P_1, \textit{Office})$, $\textit{Move}(\textit{Office}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Drop}(P_1, \textit{Lab})$

</div>
<div>

<svg viewBox="0 0 360 130" style="width: 100%; display: block; margin: 0.2rem auto 0 auto;">
  <rect x="10" y="10" width="104" height="96" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;"/>
  <text x="62" y="124" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">Lab</text>
  <path d="M114 58 L128 58" style="stroke: #6b7280; stroke-width: 5; fill: none;"/>
  <rect x="128" y="10" width="104" height="96" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;"/>
  <text x="180" y="124" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">Hall</text>
  <path d="M232 58 L246 58" style="stroke: #6b7280; stroke-width: 5; fill: none;"/>
  <rect x="246" y="10" width="104" height="96" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;"/>
  <text x="298" y="124" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">Office</text>
  <rect x="36" y="56" width="52" height="24" rx="5" style="fill: #4ba08f;"/><text x="62" y="72.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #ffffff;">P2</text>
  <rect x="272" y="56" width="52" height="24" rx="5" style="fill: #5c60a8;"/><text x="298" y="72.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #ffffff;">P1</text>
  <circle cx="180" cy="50" r="17" style="fill: #c2410c;"/><text x="180" y="54.5" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #ffffff;">Robot</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: "Exercise: Applying Actions"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Use the delivery domain and its initial state $s_0$:

$$s_0 = \textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{HandEmpty} \land \textit{In}(P_1, \textit{Office}) \land \textit{In}(P_2, \textit{Lab})$$

- (a) Which ground actions are applicable in $s_0$?

- (b) Apply $\textit{Move}(\textit{Hall}, \textit{Lab})$ and then $\textit{Pick}(P_2, \textit{Lab})$. Write down the add list and the delete list of each action and the resulting state $s_2$.

- &#40;c&#41; Is $\textit{Pick}(P_1, \textit{Office})$ applicable in $s_2$? Which preconditions fail?

- (d) Suppose the robot could carry both packages at once. How would you change the schemas? Does the shortest plan (9 actions) become shorter?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Applying Actions"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.896em;">

- (a) Only $\textit{Move}(\textit{Hall}, \textit{Lab})$ and $\textit{Move}(\textit{Hall}, \textit{Office})$. No package is in the hall, and the robot holds nothing.

- (b) The two steps:

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.84em;">

| Action | Delete list | Add list | State afterwards |
|---|---|---|---|
| $\textit{Move}(\textit{Hall}, \textit{Lab})$ | $\textit{At}(\textit{Robot}, \textit{Hall})$ | $\textit{At}(\textit{Robot}, \textit{Lab})$ | $\textit{At}(\textit{Robot}, \textit{Lab})$, $\textit{HandEmpty}$, $\textit{In}(P_1, \textit{Office})$, $\textit{In}(P_2, \textit{Lab})$ |
| $\textit{Pick}(P_2, \textit{Lab})$ | $\textit{In}(P_2, \textit{Lab})$, $\textit{HandEmpty}$ | $\textit{Holding}(P_2)$ | $\textit{At}(\textit{Robot}, \textit{Lab})$, $\textit{Holding}(P_2)$, $\textit{In}(P_1, \textit{Office})$ |

</div>

- &#40;c&#41; <span class="hl">No</span>. Two preconditions fail: $\textit{At}(\textit{Robot}, \textit{Office})$ and $\textit{HandEmpty}$. Only $\textit{In}(P_1, \textit{Office})$ holds.

- (d) Remove $\textit{HandEmpty}$ from the precondition of $\textit{Pick}$ and from the effects of $\textit{Pick}$ and $\textit{Drop}$. The shortest plan still has <span class="hl">9</span> actions.
  - Each package needs one pick and one drop: 4 actions.
  - The robot must go to one end, then to the other end, and back: $1 + 2 + 2 = 5$ moves. Each package travels in the opposite direction, so carrying both at once saves nothing.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Knowledge Representation</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Classical Planning</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Planning as Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Forward and Backward Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Heuristics from Relaxed Problems</span></p>
  </div>

</div>

---
layout: prism
heading: Forward State-Space Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.838em;">

- A planning problem defines a search problem, so the algorithms of W02 apply directly.
  - Initial state: the initial state of the problem
  - Actions: the ground actions whose preconditions hold in the state
  - Result: delete the delete list, add the add list
  - Goal test: does the state contain every literal of the goal?

- <span class="hl">Forward search</span> (progression) starts at the initial state and applies actions until a goal state appears.

- Two difficulties
  - Many applicable actions are <span class="hl">irrelevant</span> to the goal. A robot in a building with 100 rooms can move in many directions that do not help.
  - The state space is huge. With $n$ fluents there can be $2^n$ states.

- Forward search became practical only with good heuristics. The important point: because states and actions have a known structure, a heuristic can be derived <span class="hl">automatically</span> from the problem description. Nobody has to invent one for each domain.

- In the delivery problem, breadth-first search expands 37 of the 45 reachable states before it finds the 9-step plan.

</div>

---
layout: prism
heading: Backward Search and Heuristics
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Backward search</span> (regression) starts from the goal and asks: which action could have produced this as its last step?
  - Only <span class="hl">relevant</span> actions are considered: actions that add a literal of the goal and delete none.
  - Regressing the goal $g$ through an action $a$ gives a new subgoal: $g' = (g - \text{ADD}(a)) \cup \text{PRECOND}(a)$.
  - Example: the goal $\textit{In}(P_1, \textit{Lab})$ regressed through $\textit{Drop}(P_1, \textit{Lab})$ becomes $\textit{At}(\textit{Robot}, \textit{Lab}) \land \textit{Holding}(P_1)$.

- <span class="hl">Heuristics from relaxed problems</span> (as in W02): make the problem easier, solve the easier problem, and use its cost as an estimate.
  - <span class="hl">Ignore preconditions</span>: every action is always applicable. The estimate is roughly the number of unsatisfied goals.
  - <span class="hl">Ignore delete lists</span>: nothing ever becomes false, so progress is never undone. This relaxed problem is much easier, and its solution length is a good estimate.

- States expanded in the delivery problem (measured with the playground of the next slide). All three find a 9-step plan.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.86em;">

| Search | Breadth-first | A\* with the number of unsatisfied goals | A\* with pick, carry, and drop costs |
|---|---|---|---|
| States expanded | 37 | 34 | <span class="hl">18</span> |

</div>

- The second heuristic counts, for every misplaced package, the picks, drops, and carrying moves that are still needed. It ignores the moves of the empty robot, so it is admissible.

</div>

---
layout: prism
heading: "Playground: Planning for a Delivery Robot"
---

<PlanPlayground lang="en" />

---
layout: prism
heading: "Lab: A Planner in Python"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
from collections import deque
rooms, packages = ["Lab", "Hall", "Office"], ["P1", "P2"]
adjacent = {("Lab", "Hall"), ("Hall", "Lab"), ("Hall", "Office"), ("Office", "Hall")}
def actions(state):                                     # (name, delete list, add list) of applicable actions
    here = next(f[1] for f in state if f[0] == "At")
    for r in rooms:
        if (here, r) in adjacent:
            yield f"Move({here}, {r})", {("At", here)}, {("At", r)}
    for p in packages:
        if ("In", p, here) in state and ("HandEmpty",) in state:
            yield f"Pick({p}, {here})", {("In", p, here), ("HandEmpty",)}, {("Holding", p)}
        if ("Holding", p) in state:
            yield f"Drop({p}, {here})", {("Holding", p)}, {("In", p, here), ("HandEmpty",)}
def plan(initial, goal):                                # forward breadth-first search
    frontier, reached, expanded = deque([(initial, [])]), {initial}, 0
    while frontier:
        state, steps = frontier.popleft(); expanded += 1
        if goal <= state:                               # the state contains every literal of the goal
            return steps, expanded
        for name, delete, add in actions(state):
            result = frozenset((state - delete) | add)  # RESULT(s, a) = (s - DEL(a)) + ADD(a)
            if result not in reached:
                reached.add(result); frontier.append((result, steps + [name]))
    return None, expanded
initial = frozenset({("At", "Hall"), ("HandEmpty",), ("In", "P1", "Office"), ("In", "P2", "Lab")})
steps, expanded = plan(initial, {("In", "P1", "Lab"), ("In", "P2", "Office")})
print(f"plan with {len(steps)} actions, {expanded} states expanded")
for i, name in enumerate(steps, 1):
    print(f"  {i}. {name}")
steps, expanded = plan(initial, {("In", "P1", "Hall"), ("In", "P2", "Hall")})
print("another goal, both packages in the hall:", len(steps), "actions,", expanded, "states expanded")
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

- <span class="hl">Ontological engineering</span> decides what to put into a knowledge base: categories, their relations, and general concepts that can be reused.

- Categories form <span class="hl">taxonomies</span>, and members <span class="hl">inherit</span> the properties of their categories. Defaults with exceptions do not fit monotonic logic.

- <span class="hl">Classical planning</span> describes states as conjunctions of fluents and actions as schemas with <span class="hl">preconditions</span> and <span class="hl">effects</span> (add list and delete list).

- A planning problem is a search problem. <span class="hl">Forward search</span> starts from the initial state, and <span class="hl">backward search</span> regresses the goal through relevant actions.

- The factored representation gives <span class="hl">domain-independent heuristics</span>: ignore preconditions or ignore delete lists, and solve the relaxed problem.

- Classical planning assumes a deterministic and fully observable world. When actions can fail or the state is unknown, the agent needs probabilities. That is the second session.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 07 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Acting under Uncertainty · Probability · Bayes' Rule</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Acting under Uncertainty</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Why Logic Is Not Enough</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Probability and Utility</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Probability</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Bayes' Rule</span></p>
  </div>

</div>

---
layout: prism
heading: Acting under Uncertainty
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.834em;">

- Real agents rarely know the whole truth. The environment is partially observable, sensors are noisy, and the outcomes of actions are not certain.

- A logical agent must consider every possible world that is consistent with its percepts. In the wumpus world it could get stuck when no square is <span class="hl">provably</span> safe, although one square is far safer than the others.

- Try to write a rule for medical diagnosis.
  - $\textit{Fever} \Rightarrow \textit{Flu}$ is wrong: a fever has many other causes.
  - $\textit{Fever} \Rightarrow \textit{Flu} \lor \textit{Cold} \lor \textit{COVID} \lor \ldots$ needs an endless list.
  - $\textit{Flu} \Rightarrow \textit{Fever}$ is wrong too: not every patient with the flu has a fever.

- Logic fails here for three reasons.
  - <span class="hl">Laziness</span>: listing all conditions and exceptions is too much work.
  - <span class="hl">Theoretical ignorance</span>: medicine has no complete theory of the domain.
  - <span class="hl">Practical ignorance</span>: even with all rules, not every test can be run on this patient.

- The agent can have only a <span class="hl">degree of belief</span>. Probability theory is the tool: "given a fever, the probability of the flu is 0.47" summarizes everything we do not know or do not want to list.

</div>

---
layout: prism
heading: Probability and Utility
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Beliefs alone do not decide what to do. Example: how early should you leave home for the midterm exam?

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.86em;">

| Plan | Probability of arriving on time | Waiting time | Expected utility |
|---|---|---|---|
| Leave 30 minutes before | 0.70 | short | $0.70 \times 100 + 0.30 \times (-500) - 6 = -86$ |
| Leave 60 minutes before | 0.95 | medium | $0.95 \times 100 + 0.05 \times (-500) - 12 = 58$ |
| Leave 120 minutes before | 0.999 | long | $0.999 \times 100 + 0.001 \times (-500) - 24 = 75.4$ |
| Leave 240 minutes before | 0.9999 | very long | $0.9999 \times 100 + 0.0001 \times (-500) - 48 = 51.9$ |

</div>

- The numbers assume a <span class="hl">utility</span> of 100 for arriving on time, −500 for missing the exam, and −0.2 for every minute spent early.

- The plan with the highest probability of success is not the best one. The choice depends on both probabilities and preferences: <span class="hl">decision theory = probability theory + utility theory</span>.

- An agent is rational if it chooses the action with the <span class="hl">maximum expected utility</span> (MEU), averaged over all possible outcomes of the action. Utilities return in W10.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Acting under Uncertainty</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Probability</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Joint Distributions and Conditioning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Independence</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Bayes' Rule</span></p>
  </div>

</div>

---
layout: prism
heading: Basic Probability Notation
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.841em;">

- A <span class="hl">possible world</span> $\omega$ is one complete description of how things are (a model, in the language of logic). Each world has a probability between 0 and 1, and the probabilities sum to 1.

- An <span class="hl">event</span> is a set of worlds, described by a proposition. Its probability is the sum over its worlds, so $P(\neg a) = 1 - P(a)$ and $P(a \lor b) = P(a) + P(b) - P(a \land b)$.
  - Two dice: $P(\textit{Total} = 11) = P((5,6)) + P((6,5)) = 2/36$.

- A <span class="hl">random variable</span> has a domain of values: $\textit{Flu}$ with true and false, $\textit{Weather}$ with sun, rain, cloud, snow. We write $\textit{flu}$ for $\textit{Flu} = \textit{true}$ and $\neg \textit{flu}$ for $\textit{Flu} = \textit{false}$.

- <span class="hl">Prior</span> (unconditional) probability: the belief without any other information, $P(\textit{flu}) = 0.1$.

- <span class="hl">Conditional</span> (posterior) probability: the belief given evidence.

$$P(a \mid b) = \frac{P(a \land b)}{P(b)} \qquad\text{and so}\qquad P(a \land b) = P(a \mid b)\, P(b) \quad \text{(product rule)}$$

- $\mathbf{P}(X)$ in bold is the whole <span class="hl">distribution</span>: the probabilities of all values of $X$. $\mathbf{P}(\textit{Weather}) = \langle 0.6, 0.1, 0.29, 0.01 \rangle$.

</div>

---
layout: prism
heading: Inference with the Full Joint Distribution
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- The <span class="hl">full joint distribution</span> gives a probability to every combination of values of all variables. It can answer every question, but with $n$ Boolean variables it has $2^n$ entries. An example:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.86em;">

| | $\textit{fever}$, $\textit{cough}$ | $\textit{fever}$, $\neg \textit{cough}$ | $\neg \textit{fever}$, $\textit{cough}$ | $\neg \textit{fever}$, $\neg \textit{cough}$ |
|---|---|---|---|---|
| $\textit{flu}$ | 0.056 | 0.024 | 0.014 | 0.006 |
| $\neg \textit{flu}$ | 0.018 | 0.072 | 0.162 | 0.648 |

</div>

- <span class="hl">Marginalization</span>: sum out all other variables. $P(\textit{fever}) = 0.056 + 0.024 + 0.018 + 0.072 = 0.17$

- <span class="hl">Conditional probabilities</span>: keep only the cells that agree with the evidence and take the fraction among them.

$$P(\textit{flu} \mid \textit{fever}) = \frac{P(\textit{flu} \land \textit{fever})}{P(\textit{fever})} = \frac{0.056 + 0.024}{0.17} = 0.47$$

- <span class="hl">Normalization</span>: the denominator is the same for both values of $\textit{Flu}$, so compute the numerators and scale them to sum to 1.

$$\mathbf{P}(\textit{Flu} \mid \textit{fever}) = \alpha \langle 0.08, 0.09 \rangle = \langle 0.47, 0.53 \rangle$$

</div>

---
layout: prism
heading: "Exercise: Inference with a Joint Table"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Use the full joint distribution of the previous slide.

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.86em;">

| | $\textit{fever}$, $\textit{cough}$ | $\textit{fever}$, $\neg \textit{cough}$ | $\neg \textit{fever}$, $\textit{cough}$ | $\neg \textit{fever}$, $\neg \textit{cough}$ |
|---|---|---|---|---|
| $\textit{flu}$ | 0.056 | 0.024 | 0.014 | 0.006 |
| $\neg \textit{flu}$ | 0.018 | 0.072 | 0.162 | 0.648 |

</div>

- (a) Compute $P(\textit{flu})$ and $P(\textit{cough})$.

- (b) Compute $P(\textit{flu} \lor \textit{fever})$.

- &#40;c&#41; Compute $P(\textit{flu} \mid \textit{fever} \land \textit{cough})$. Compare it with 0.47, the value for a fever alone.

- (d) Compute $P(\textit{flu} \mid \textit{fever} \land \neg \textit{cough})$. Is the absence of a cough evidence too?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Inference with a Joint Table"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.946em;">

- (a) $P(\textit{flu}) = 0.056 + 0.024 + 0.014 + 0.006 = 0.10$
  - $P(\textit{cough}) = 0.056 + 0.014 + 0.018 + 0.162 = 0.25$

- (b) Add the six cells in which at least one of the two is true: $0.10 + 0.018 + 0.072 = 0.19$.
  - Or with the rule for disjunction: $P(\textit{flu}) + P(\textit{fever}) - P(\textit{flu} \land \textit{fever}) = 0.10 + 0.17 - 0.08 = 0.19$.

- &#40;c&#41; Only the column $\textit{fever}$, $\textit{cough}$ agrees with the evidence.

$$P(\textit{flu} \mid \textit{fever} \land \textit{cough}) = \frac{0.056}{0.056 + 0.018} = \frac{0.056}{0.074} = 0.76$$

- A second symptom raises the belief from 0.47 to <span class="hl">0.76</span>.

- (d) $P(\textit{flu} \mid \textit{fever} \land \neg \textit{cough}) = \dfrac{0.024}{0.024 + 0.072} = 0.25$

- Yes. A missing symptom is evidence against the flu: the belief drops from 0.47 to <span class="hl">0.25</span>. Probabilistic reasoning is nonmonotonic in exactly the way logic is not: new evidence can lower a belief.

</div>

---
layout: prism
heading: Independence
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.851em;">

- Two variables are <span class="hl">independent</span> if knowing one tells us nothing about the other.

$$P(a \mid b) = P(a) \qquad\text{or equivalently}\qquad P(a \land b) = P(a)\, P(b)$$

- Example: add the variable $\textit{Weather}$ (4 values) to our table. The full joint distribution would have $8 \times 4 = 32$ entries. But the weather today does not depend on whether this patient has the flu:

$$\mathbf{P}(\textit{Flu}, \textit{Fever}, \textit{Cough}, \textit{Weather}) = \mathbf{P}(\textit{Flu}, \textit{Fever}, \textit{Cough})\, \mathbf{P}(\textit{Weather})$$

- Two small tables with $8 + 4 = 12$ entries replace one table with 32. For $n$ independent coin flips, $n$ numbers replace $2^n$.

- Independence is knowledge about the domain. It comes from understanding how the world works, not from the data.

- Are $\textit{Fever}$ and $\textit{Cough}$ independent? No.
  - $P(\textit{fever} \land \textit{cough}) = 0.074$, but $P(\textit{fever})\, P(\textit{cough}) = 0.17 \times 0.25 = 0.0425$.
  - Both are caused by the flu, so seeing one makes the other more likely.

- Full independence is rare. A weaker and much more common form, <span class="hl">conditional independence</span>, is what makes probabilistic reasoning practical. We meet it after Bayes' rule.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Acting under Uncertainty</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Probability</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Bayes' Rule</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Causal and Diagnostic Knowledge</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Naive Bayes Models</span></p>
  </div>

</div>

---
layout: prism
heading: Bayes' Rule
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.833em;">

- The product rule can be written in two ways: $P(a \land b) = P(a \mid b)\, P(b) = P(b \mid a)\, P(a)$. Dividing by $P(a)$ gives <span class="hl">Bayes' rule</span>.

$$P(b \mid a) = \frac{P(a \mid b)\, P(b)}{P(a)} \qquad\qquad P(\textit{cause} \mid \textit{effect}) = \frac{P(\textit{effect} \mid \textit{cause})\, P(\textit{cause})}{P(\textit{effect})}$$

- Why it is useful: we usually know the <span class="hl">causal</span> direction, $P(\textit{effect} \mid \textit{cause})$, from how the world works. What we need is the <span class="hl">diagnostic</span> direction, $P(\textit{cause} \mid \textit{effect})$.

- Example: a disease affects 1% of the population. A test detects it in 90% of the sick (sensitivity) and gives a false alarm for 5% of the healthy. A person tests positive.

$$P(d \mid +) = \frac{P(+ \mid d)\, P(d)}{P(+ \mid d)\, P(d) + P(+ \mid \neg d)\, P(\neg d)} = \frac{0.90 \times 0.01}{0.90 \times 0.01 + 0.05 \times 0.99} = \frac{0.009}{0.0585} = 0.154$$

- Only <span class="hl">15%</span>, although the test is "90% accurate". Among 10,000 people, 90 of the 100 sick test positive, but so do 495 of the 9,900 healthy.

- Ignoring the prior $P(d)$ is a common mistake, known as base-rate neglect.

</div>

---
layout: prism
heading: "Playground: Bayes' Rule"
---

<BayesPlayground lang="en" />

---
layout: prism
heading: "Exercise: Bayes' Rule by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) A spam filter flags 95% of all spam messages and 2% of all normal messages. 20% of the incoming mail is spam. A message is flagged. What is the probability that it is spam?

- (b) The test of the lecture (sensitivity 90%, false alarms 5%) is used for a much rarer disease that affects 0.1% of the population. What is $P(d \mid +)$ now?

- &#40;c&#41; Back to the disease with a prior of 1%. The person takes the test a second time, and it is positive again. Assume that the two results are independent given the true state of the person. What is the probability of the disease after two positive tests?
  - Hint: use the answer of the lecture, 0.154, as the new prior.

- (d) In one sentence: why are the answers to (a) and (b) so different, although both tests are quite accurate?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Bayes' Rule by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

- (a) With $P(\textit{spam}) = 0.2$:

$$P(\textit{spam} \mid \textit{flag}) = \frac{0.95 \times 0.2}{0.95 \times 0.2 + 0.02 \times 0.8} = \frac{0.19}{0.206} = 0.92$$

- (b) With $P(d) = 0.001$:

$$P(d \mid +) = \frac{0.90 \times 0.001}{0.90 \times 0.001 + 0.05 \times 0.999} = \frac{0.0009}{0.05085} = 0.018$$

- &#40;c&#41; The posterior after the first test becomes the prior for the second.

$$P(d \mid +, +) = \frac{0.90 \times 0.154}{0.90 \times 0.154 + 0.05 \times 0.846} = \frac{0.1385}{0.1808} = 0.77$$

- One positive test gives 15%, two give <span class="hl">77%</span>. Beliefs are updated step by step as evidence arrives.

- (d) The <span class="hl">prior</span> is different: 20% of the mail is spam, but only 0.1% of the people have the disease. When the cause is rare, most positive results come from the many cases without the cause.

</div>

---
layout: prism
heading: Conditional Independence and Naive Bayes
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- $\textit{Fever}$ and $\textit{Cough}$ are not independent. But <span class="hl">once we know</span> whether the patient has the flu, the cough tells us nothing more about the fever. They are <span class="hl">conditionally independent</span> given $\textit{Flu}$.

$$P(\textit{fever} \land \textit{cough} \mid \textit{flu}) = P(\textit{fever} \mid \textit{flu})\, P(\textit{cough} \mid \textit{flu}) \qquad \text{in our table: } 0.56 = 0.8 \times 0.7$$

- The whole joint table of 8 entries follows from only 5 numbers: $P(\textit{flu}) = 0.1$, $\;P(\textit{fever} \mid \textit{flu}) = 0.8$, $\;P(\textit{fever} \mid \neg \textit{flu}) = 0.1$, $\;P(\textit{cough} \mid \textit{flu}) = 0.7$, $\;P(\textit{cough} \mid \neg \textit{flu}) = 0.2$.

- The <span class="hl">naive Bayes model</span>: one cause and several effects that are conditionally independent given the cause.

$$\mathbf{P}(\textit{Cause}, e_1, \ldots, e_n) = \mathbf{P}(\textit{Cause}) \prod_{i} \mathbf{P}(e_i \mid \textit{Cause}) \qquad\qquad \mathbf{P}(\textit{Cause} \mid e_1, \ldots, e_n) = \alpha\, \mathbf{P}(\textit{Cause}) \prod_{i} \mathbf{P}(e_i \mid \textit{Cause})$$

- The size grows <span class="hl">linearly</span>: with $n$ Boolean effects it needs $2n + 1$ numbers instead of $2^{n+1}$.

- Checking with the table: $\mathbf{P}(\textit{Flu} \mid \textit{fever}, \textit{cough}) = \alpha \langle 0.1 \times 0.8 \times 0.7,\; 0.9 \times 0.1 \times 0.2 \rangle = \alpha \langle 0.056, 0.018 \rangle = \langle 0.76, 0.24 \rangle$.

- It is called "naive" because the effects are often not really independent given the cause. The model works well in practice anyway, for example for classifying text.

</div>

---
layout: prism
heading: "Lab: A Naive Bayes Spam Filter"
---

<PyRunner>

```python
from collections import Counter
spam = ["win free prize now", "free money now", "claim your free prize", "win money"]
ham = ["meeting at noon", "project meeting tomorrow", "lunch at noon", "free for lunch tomorrow",
       "see you at the meeting", "project report"]
train = [("spam", text) for text in spam] + [("ham", text) for text in ham]
classes = ["spam", "ham"]
prior = {c: sum(label == c for label, _ in train) / len(train) for c in classes}
counts = {c: Counter(w for label, text in train if label == c for w in text.split()) for c in classes}
vocabulary = {w for _, text in train for w in text.split()}
def likelihood(word, c):                                   # P(word | class) with add-one smoothing
    return (counts[c][word] + 1) / (sum(counts[c].values()) + len(vocabulary))
def classify(text):
    score = dict(prior)                                    # P(class) * product of P(word | class)
    for word in text.split():
        if word in vocabulary:
            for c in classes:
                score[c] *= likelihood(word, c)
    total = sum(score.values())                            # normalization
    return {c: round(score[c] / total, 3) for c in classes}
print("priors:", prior, " vocabulary size:", len(vocabulary))
for word in ["free", "prize", "meeting"]:
    print(f"P({word} | spam) = {likelihood(word, 'spam'):.3f}   P({word} | ham) = {likelihood(word, 'ham'):.3f}")
for text in ["free prize tomorrow", "meeting about the project", "free lunch at the meeting"]:
    print(f"{text!r:30s} ->", classify(text))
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

<div style="font-size: 0.957em;">

- Logic fails under uncertainty because of laziness and ignorance. An agent holds <span class="hl">degrees of belief</span>, and a rational agent maximizes <span class="hl">expected utility</span>.

- The <span class="hl">full joint distribution</span> answers every query by marginalization and normalization, but its size is exponential.

- <span class="hl">Bayes' rule</span> turns causal knowledge $P(\textit{effect} \mid \textit{cause})$ into diagnostic belief $P(\textit{cause} \mid \textit{effect})$. The prior matters.

- <span class="hl">Independence</span> and <span class="hl">conditional independence</span> break the joint distribution into small pieces. The <span class="hl">naive Bayes</span> model needs a linear number of parameters.

- <span class="hl">Next week (W08)</span>: midterm exam
  - Session A: the midterm exam. It covers W01 to W07: agents, search, games, CSPs, logic, planning, and uncertainty.
  - Session B: solutions and feedback
  - After the exam (W09): Bayesian networks, which generalize naive Bayes to many causes and effects

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
