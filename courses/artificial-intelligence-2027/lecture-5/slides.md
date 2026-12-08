---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 5
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-5-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 05: CSP Search and Propositional Logic</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span class="text-gray-900 dark:text-gray-100">CSPs and Propositional Logic</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Backtracking Search</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Ordering Heuristics</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Search with Inference</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Knowledge-Based Agents</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Logic</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Propositional Logic</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Backtracking Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">CSPs as Search Problems</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Backtracking Algorithm</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Ordering Heuristics</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Search with Inference</span></p>
  </div>

</div>

---
layout: prism
heading: CSPs as Search Problems
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.842em;">

- Last week: a CSP has variables, domains, and constraints. <span class="hl">Constraint propagation</span> (AC-3) removes values that cannot be part of a solution.

- Propagation alone often leaves several values in a domain. Then we must <span class="hl">search</span>: choose a value, and see where it leads.

- A CSP as a search problem of W02
  - State: a partial assignment. Initial state: the empty assignment
  - Action: give a value to an unassigned variable, without violating a constraint
  - Goal test: the assignment is complete

- With $n$ variables and $d$ values, the root has $nd$ children, the next level $(n - 1)d$, and so on: $n! \cdot d^n$ leaves, although there are only $d^n$ complete assignments.

- The remedy is <span class="hl">commutativity</span>: the order of the assignments does not change the result. GG = red then CB = blue is the same state as CB = blue then GG = red.
  - So each node of the tree considers <span class="hl">one variable</span> only. The tree then has at most $d^n$ leaves.
  - Map of Korea with 4 colors: $9! \cdot 4^9 \approx 9.5 \times 10^{10}$ leaves become $4^9 = 262{,}144$.

</div>

---
layout: prism
heading: Backtracking Search
---

<style>
.slidev-layout { --slidev-code-font-size: 0.62rem; --slidev-code-line-height: 1.24; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

<div style="font-size: 0.82em;">

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Backtracking search</span>: a depth-first search that assigns one variable at a time and goes back when a variable has no legal value left.

```python
def backtrack(csp, assignment):
    if len(assignment) == len(csp.variables):
        return assignment                                    # complete and consistent: a solution
    var = select_unassigned_variable(csp, assignment)        # which variable next?
    for value in order_domain_values(csp, var, assignment):  # which value first?
        if consistent(csp, var, value, assignment):
            assignment[var] = value
            inferences = inference(csp, var, assignment)     # what does this assignment imply?
            if inferences is not FAILURE:
                result = backtrack(csp, assignment)
                if result is not FAILURE: return result
            undo(inferences); del assignment[var]            # this value failed: try the next one
    return FAILURE                                           # no value works: go back to the caller
```

- Three functions decide how fast it is: the ordering heuristics (`select_unassigned_variable`, `order_domain_values`) and `inference`. None of them needs knowledge about the particular problem. The memory is linear in the number of variables.

</div>

---
layout: prism
heading: "Backtracking Search: An Example"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.872em;">

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The 4-queens problem: variables $Q_1, \ldots, Q_4$ (the row of the queen in column $i$), domains 1, 2, 3, 4.

- Variables are tried in the order $Q_1, Q_2, Q_3, Q_4$ and values in the order 1, 2, 3, 4, with no inference.

- The search
  - $Q_1 = 1$, $Q_2 = 3$. No row is legal for $Q_3$. <span class="hl">Backtrack</span> to $Q_2 = 4$.
  - $Q_3 = 2$. No row is legal for $Q_4$. Neither $Q_3$ nor $Q_2$ has a value left, so the search goes back to $Q_1$.
  - $Q_1 = 2$, $Q_2 = 4$, $Q_3 = 1$, $Q_4 = 3$. A solution.

- 8 assignments and 4 backtracks, far fewer than generating and testing all 256 complete assignments.

- The reason: as soon as a partial assignment violates a constraint, all of its extensions are discarded.

</div>
<div>

<div style="display: flex; justify-content: space-between; margin-top: 0.3rem;">
<svg viewBox="0 0 106 126" style="width: 30%;">
  <rect x="5" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="17.0" cy="89.0" r="8" style="fill: #5c60a8;"/>
  <text x="17.0" y="92.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="41.0" cy="41.0" r="8" style="fill: #5c60a8;"/>
  <text x="41.0" y="44.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="53.0" y="118" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #dc2626;">Q3: no row left</text>
</svg>
<svg viewBox="0 0 106 126" style="width: 30%;">
  <rect x="5" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="17.0" cy="89.0" r="8" style="fill: #5c60a8;"/>
  <text x="17.0" y="92.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="41.0" cy="17.0" r="8" style="fill: #5c60a8;"/>
  <text x="41.0" y="20.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="65.0" cy="65.0" r="8" style="fill: #5c60a8;"/>
  <text x="65.0" y="68.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="53.0" y="118" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #dc2626;">Q4: no row left</text>
</svg>
<svg viewBox="0 0 106 126" style="width: 30%;">
  <rect x="5" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="17.0" cy="65.0" r="8" style="fill: #5c60a8;"/>
  <text x="17.0" y="68.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="41.0" cy="17.0" r="8" style="fill: #5c60a8;"/>
  <text x="41.0" y="20.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="65.0" cy="89.0" r="8" style="fill: #5c60a8;"/>
  <text x="65.0" y="92.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="89.0" cy="41.0" r="8" style="fill: #5c60a8;"/>
  <text x="89.0" y="44.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="53.0" y="118" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #4ba08f;">solution</text>
</svg>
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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Backtracking Search</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Ordering Heuristics</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Which Variable Next? MRV and Degree</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Which Value First? LCV</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Search with Inference</span></p>
  </div>

</div>

---
layout: prism
heading: "Variable Ordering: MRV and Degree"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Which variable should be assigned next? The fixed order $X_1, X_2, \ldots$ is rarely the best.

- <span class="hl">Minimum-remaining-values</span> (MRV): choose the variable with the <span class="hl">fewest legal values</span> left.
  - It is also called the "fail-first" heuristic. A variable with one value left has no choice anyway, and a variable with no value left shows at once that the current assignment is a dead end.
  - If every variable is going to be assigned, it is better to find the failures near the root of the tree.

- MRV does not help with the first variable, when all domains have the same size.

- <span class="hl">Degree heuristic</span>: choose the variable that is involved in the most constraints on <span class="hl">other unassigned variables</span>. It is used to break ties of MRV.
  - On the map of Korea: CB and JB have 5 neighbors each, JN has 2, and JJ has none.
  - Starting with CB reduces the choices of five other variables at once.

- MRV needs to know how many values are left. That number comes from inference (forward checking), the last part of today.

---
layout: prism
heading: "Value Ordering: Least-Constraining Value"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Once a variable is chosen, in which order should its values be tried?

- <span class="hl">Least-constraining value</span> (LCV): prefer the value that rules out the <span class="hl">fewest choices</span> for the neighboring unassigned variables.
  - It leaves the most freedom for the rest of the assignment.

- Example (4 colors): CB = red and JB = green are assigned. We choose a value for GW, whose domain is green, blue, yellow.
  - Its unassigned neighbors are GG (green, blue, yellow) and GB (blue, yellow).
  - GW = green removes one value from GG: 4 values remain in the two neighbors.
  - GW = blue or yellow removes a value from both GG and GB: 3 values remain.
  - LCV tries <span class="hl">green</span> first.

- Why fail-first for variables but succeed-first for values?
  - Every variable must be assigned at some point, so a variable that fails should fail early.
  - Only one value per variable is needed, so we look for the value that is most likely to lead to a solution.

- If we want all solutions, or if there is none, the value order makes no difference.

</div>

---
layout: prism
heading: "Exercise: Ordering Heuristics by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Color the map of Korea with 4 colors (red, green, blue, yellow). After every assignment, that color is deleted from the domains of the neighbors.

- Variables are chosen by MRV, and ties are broken by the degree heuristic.

- (a) CB was chosen first and got red (figure). Which variable ties with CB under the degree heuristic?

- (b) How many values are left for each unassigned variable now? Which variable is next?

- &#40;c&#41; That variable gets green. Which variable comes after it?

</div>
<div>

<svg viewBox="40 0 370 292" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M150 40 L300 34" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M150 40 L226 98" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M150 40 L110 120" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M300 34 L226 98" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M300 34 L340 126" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L110 120" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L340 126" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M110 120 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M340 126 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M340 126 L318 206" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M318 206 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M318 206 L130 240" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M170 180 L130 240" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <circle cx="150" cy="40" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="150" y="44.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">GG</text>
  <circle cx="300" cy="34" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="300" y="38.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">GW</text>
  <circle cx="226" cy="98" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="226" y="102.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">CB</text>
  <circle cx="110" cy="120" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="110" y="124.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">CN</text>
  <circle cx="340" cy="126" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="340" y="130.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">GB</text>
  <circle cx="170" cy="180" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="170" y="184.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">JB</text>
  <circle cx="318" cy="206" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="318" y="210.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">GN</text>
  <circle cx="130" cy="240" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="130" y="244.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">JN</text>
  <circle cx="290" cy="262" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="290" y="266.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">JJ</text>
</svg>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Ordering Heuristics by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) <span class="hl">JB</span>. Both CB and JB have 5 neighbors, more than any other variable.

- (b) The five neighbors of CB (GG, GW, CN, GB, JB) have 3 values left. GN, JN, and JJ still have 4.
  - MRV gives a tie among the five. The degree heuristic counts their unassigned neighbors:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| Variable | GG | GW | CN | GB | JB |
|---|---|---|---|---|---|
| Unassigned neighbors | 2 | 2 | 2 | 3 | <span class="hl">4</span> |

</div>

- The next variable is <span class="hl">JB</span> (its unassigned neighbors are CN, GB, GN, JN).

- &#40;c&#41; After JB = green: CN and GB have 2 values left (blue, yellow). GG, GW, GN, and JN have 3.
  - MRV gives a tie between CN and GB. CN has 1 unassigned neighbor (GG), and GB has 2 (GW, GN).
  - The next variable is <span class="hl">GB</span>.

- The search moves along the most constrained part of the graph first and leaves the easy regions (JN, JJ) for the end.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Backtracking Search</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Ordering Heuristics</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Search with Inference</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Forward Checking</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Maintaining Arc Consistency</span></p>
  </div>

</div>

---
layout: prism
heading: Forward Checking
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.876em;">

- <span class="hl">Forward checking</span>: after assigning $X$, delete from the domain of every unassigned neighbor of $X$ the values that are inconsistent with the assignment. If a domain becomes empty, backtrack at once.

- Example: the map of Korea with <span class="hl">3 colors</span> (no solution exists). Domains of the five regions around CB:

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.84em;">

| After | GG | GW | CN | GB | JB |
|---|---|---|---|---|---|
| CB = R | G B | G B | G B | G B | G B |
| GG = G | G | <span class="hl">B</span> | <span class="hl">B</span> | G B | G B |
| GW = B | G | B | B | <span class="hl">G</span> | G B |
| CN = B | G | B | B | G | <span class="hl">G</span> |
| GB = G | G | B | B | G | <span class="hl">empty</span> |

</div>

- Forward checking gives MRV the information it needs: after GG = G, the variables GW and CN have one value left, so they are next.

- It finds the dead end only after five assignments, because it looks at the arcs into the assigned variable only.

</div>

---
layout: prism
heading: Maintaining Arc Consistency
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.829em;">

- <span class="hl">Maintaining arc consistency</span> (MAC): after assigning $X$, run AC-3 starting with the arcs $(Y, X)$ for the unassigned neighbors $Y$ of $X$. Every deletion is propagated further, as in last week's algorithm.

- The same example. After CB = R and GG = G:
  - GW and CN are reduced to B (this is what forward checking does).
  - GW = B deletes B from GB, and CN = B deletes B from JB. Both are left with G.
  - GB and JB are neighbors, so the domain of JB becomes <span class="hl">empty</span>. Backtrack.

- MAC finds the dead end after <span class="hl">two</span> assignments instead of five.

- Assignments needed to prove that 3 colors are not enough (measured with the playground of the next slide):

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.86em;">

| Variable order | No inference | Forward checking | MAC |
|---|---|---|---|
| Fixed, north to south | 27 | 27 | <span class="hl">9</span> |
| Fixed, south to north | 138 | 138 | 30 |
| MRV + degree | 51 | 27 | <span class="hl">9</span> |

</div>

- Both the variable order and the inference matter. Stronger inference costs more time per node and visits fewer nodes.

</div>

---
layout: prism
heading: "Playground: Backtracking Search"
---

<BacktrackPlayground lang="en" />

---
layout: prism
heading: "Lab: Backtracking for n-Queens"
---

<div style="font-size: 0.928em;">

<PyRunner>

```python
# n-queens as a CSP: the variable of column c is the row of its queen.
def solve(n, mrv=False, fc=False):
    domains = {c: list(range(n)) for c in range(n)}
    assignment, count = {}, [0]
    ok = lambda c1, r1, c2, r2: r1 != r2 and abs(r1 - r2) != abs(c1 - c2)
    def backtrack():
        if len(assignment) == n:
            return True
        free = [c for c in range(n) if c not in assignment]
        var = min(free, key=lambda c: len(domains[c])) if mrv else free[0]     # MRV or fixed order
        for row in domains[var]:
            if not all(ok(var, row, c, r) for c, r in assignment.items()):
                continue
            assignment[var] = row; count[0] += 1
            saved = {c: domains[c] for c in free}
            if fc:                                                             # forward checking
                for c in free:
                    if c != var:
                        domains[c] = [r for r in domains[c] if ok(var, row, c, r)]
            if all(domains[c] for c in free) and backtrack():
                return True
            domains.update(saved); del assignment[var]                         # undo and try the next row
        return False
    backtrack()
    return count[0], [assignment[c] + 1 for c in range(n)]
print(" n   plain backtracking   forward checking   MRV + forward checking")
for n in (8, 12, 16):
    a, b, c = solve(n)[0], solve(n, fc=True)[0], solve(n, mrv=True, fc=True)[0]
    print(f"{n:2d} {a:20,d} {b:18,d} {c:24,d}   assignments")
print("solution for n = 8:", solve(8, mrv=True, fc=True)[1])
```

</PyRunner>

</div>

---
layout: prism
heading: Local Search and Problem Structure
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.892em;">

- <span class="hl">Local search</span> (W03) also works for CSPs. Start with a complete assignment that violates some constraints and repair it.
  - <span class="hl">Min-conflicts</span>: choose a variable that is in conflict and give it the value that violates the fewest constraints.
  - It solves $n$-queens with a million queens in about 50 steps on average, after the initial assignment.
  - It cannot prove that a problem has no solution.

- The <span class="hl">structure</span> of the constraint graph can make a problem easy.
  - <span class="hl">Independent subproblems</span> are solved separately: JJ on the map of Korea.
  - A <span class="hl">tree-structured</span> CSP (a constraint graph without cycles) is solved in time $O(nd^2)$, without any backtracking.
  - A graph that is almost a tree: assign a few variables so that the rest becomes a tree. On the map of Korea, after CB and JB are assigned, the other regions form a chain CN – GG – GW – GB – GN – JN.

- General CSPs are NP-complete, so no algorithm is fast on every problem. Ordering heuristics, inference, and structure are what make real problems solvable.

- Real solvers (for timetables, scheduling, and configuration) combine all of the techniques of these two weeks.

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

- <span class="hl">Backtracking search</span> assigns one variable at a time, depth first, and goes back when a variable has no legal value. Commutativity reduces the tree from $n! \cdot d^n$ to $d^n$ leaves.

- <span class="hl">MRV</span> chooses the variable with the fewest remaining values (fail first), and the <span class="hl">degree heuristic</span> breaks ties.

- <span class="hl">LCV</span> tries first the value that leaves the most choices for the neighbors (succeed first).

- <span class="hl">Forward checking</span> deletes inconsistent values from the neighbors of the assigned variable. <span class="hl">MAC</span> propagates the deletions with AC-3 and finds dead ends earlier.

- <span class="hl">Min-conflicts</span> local search and the <span class="hl">structure</span> of the constraint graph (independent subproblems, trees) make large CSPs solvable.

- None of these techniques uses knowledge about a particular problem. This is the benefit of a factored representation.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 05 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Knowledge-Based Agents · Logic · Propositional Logic</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Knowledge-Based Agents</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Knowledge Bases, TELL and ASK</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Wumpus World</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Logic</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Propositional Logic</span></p>
  </div>

</div>

---
layout: prism
heading: Knowledge-Based Agents
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.864em;">

- The search agents of W02–W04 know things only in a narrow sense: the transition model tells them what each action does. They cannot conclude that "there must be a pit in that square".

- A <span class="hl">knowledge-based agent</span> keeps a <span class="hl">knowledge base</span> (KB): a set of <span class="hl">sentences</span> written in a knowledge representation language. Each sentence asserts something about the world.

- Two operations
  - <span class="hl">TELL</span>: add a new sentence to the knowledge base (for example, the current percept).
  - <span class="hl">ASK</span>: query what follows from the knowledge base (for example, which action is safe).
  - Answering a query requires <span class="hl">inference</span>: deriving new sentences from old ones.

- At each time step the agent does three things: TELL the KB what it perceives, ASK the KB which action to take, and TELL the KB that it took that action.

- This is the <span class="hl">declarative</span> approach: we tell the agent what it needs to know, instead of programming the behavior for every situation (the procedural approach).
  - The same agent program works for any task, and the agent can use knowledge in ways that the designer did not foresee.

</div>

---
layout: prism
heading: The Wumpus World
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

- The <span class="hl">wumpus world</span>: a 4 × 4 cave. The agent starts in (1,1). In a square $(x, y)$, $x$ is the column and $y$ the row.

- Somewhere in the cave there are one <span class="hl">wumpus</span> (a monster), several <span class="hl">pits</span>, and one heap of <span class="hl">gold</span>. Entering a square with the wumpus or a pit is fatal.

- The agent perceives only the square it is in.
  - <span class="hl">Breeze</span>: a pit is in a neighboring square (up, down, left, right)
  - <span class="hl">Stench</span>: the wumpus is in a neighboring square
  - <span class="hl">Glitter</span>: the gold is in this square

- Task environment: partially observable, deterministic, sequential, single-agent.

- The agent does not know the map of the cave. It must <span class="hl">infer</span> which squares are safe from its percepts and the rules.

</div>
<div>

<svg viewBox="0 0 270 268" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">Agent</text>
  <rect x="24" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="159.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <rect x="24" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">Pit</text>
  <rect x="24" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="39.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <rect x="84" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">stench</text>
  <rect x="84" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="84" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="91.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #b08900;">Gold</text>
  <text x="114.0" y="107.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <rect x="84" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">Wumpus</text>
  <rect x="144" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="151.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <text x="174.0" y="167.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">stench</text>
  <rect x="144" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">Pit</text>
  <rect x="144" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="39.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <rect x="204" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="234.0" y="211.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <text x="234.0" y="227.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">stench</text>
  <rect x="204" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="234.0" y="159.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">Pit</text>
  <rect x="204" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="234.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <rect x="204" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="218.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="114.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="158.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="174.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="10" y="98.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="234.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="38.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Reasoning in the Wumpus World
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.929em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- How the knowledge of the agent grows (right: the knowledge after three squares)

- <span class="hl">(1,1)</span>: no breeze and no stench. So (1,2) and (2,1) are safe.

- <span class="hl">(1,2)</span>: a breeze. There is a pit in (1,3) or (2,2), and the agent cannot tell which. It goes back to (1,1).

- <span class="hl">(2,1)</span>: a stench and no breeze.
  - No breeze: there is no pit in (2,2) or (3,1). So the pit is in <span class="hl">(1,3)</span>.
  - Stench: the wumpus is in (2,2) or (3,1). But there was no stench in (1,2), so it is not in (2,2). The wumpus is in <span class="hl">(3,1)</span>.
  - Therefore (2,2) is <span class="hl">safe</span>.

- Each conclusion combines percepts from different squares and different times. If the percepts and the rules are correct, the conclusions are <span class="hl">guaranteed</span> to be correct.

</div>
<div>

<svg viewBox="0 0 270 268" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="184" width="60" height="60" style="fill: #eef2ff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="24" y="124" width="60" height="60" style="fill: #eef2ff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="151.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">breeze</text>
  <text x="54.0" y="167.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="24" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #dc2626;">Pit!</text>
  <rect x="24" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="84" y="184" width="60" height="60" style="fill: #eef2ff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="211.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">stench</text>
  <text x="114.0" y="227.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="84" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="159.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="84" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="84" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #dc2626;">Wumpus!</text>
  <rect x="144" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="218.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="114.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="158.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="174.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="10" y="98.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="234.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="38.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: "Playground: The Wumpus World"
---

<WumpusPlayground lang="en" />

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Knowledge-Based Agents</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Logic</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Syntax, Semantics, Models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Entailment and Inference</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Propositional Logic</span></p>
  </div>

</div>

---
layout: prism
heading: "Logic: Syntax and Semantics"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.955em;">

- A logic is a formal language for sentences, with two parts.

- <span class="hl">Syntax</span>: which strings are well-formed sentences.
  - In arithmetic, "$x + y = 4$" is a sentence, and "$x4y+ =$" is not.

- <span class="hl">Semantics</span>: what the sentences mean. It defines the <span class="hl">truth</span> of each sentence in each possible world.
  - "$x + y = 4$" is true in a world where $x = 1$ and $y = 3$, and false in a world where $x = 1$ and $y = 1$.

- A <span class="hl">model</span> is a mathematical abstraction of a possible world: it fixes a value for everything that the sentences talk about.
  - If a sentence $\alpha$ is true in a model $m$, we say that $m$ <span class="hl">satisfies</span> $\alpha$, or that $m$ is a model of $\alpha$.
  - $M(\alpha)$ is the set of all models of $\alpha$.

- In the wumpus world, a model says for each square whether it contains a pit. The more the agent knows, the fewer models remain possible.

- In classical logic every sentence is either true or false in each model. There is no "half true".

</div>

---
layout: prism
heading: Entailment
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.87em;">

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">Entailment</span>: $\alpha$ entails $\beta$, written $\alpha \models \beta$, if $\beta$ is true in every model in which $\alpha$ is true.

$$\alpha \models \beta \iff M(\alpha) \subseteq M(\beta)$$

- Example: the agent perceived nothing in (1,1) and a breeze in (1,2). There are $2^3 = 8$ models for pits in the squares (2,1), (2,2), and (1,3).

- The KB (the rules and the percepts) is true in <span class="hl">3</span> of them.

- $\alpha_1$ = "there is no pit in (2,1)": true in every model in which the KB is true. $\text{KB} \models \alpha_1$.

- $\alpha_2$ = "there is no pit in (2,2)": false in two of the models of the KB. $\text{KB} \not\models \alpha_2$.
  - The agent can conclude neither that (2,2) is safe nor that it is dangerous.

</div>
<div>

<div style="font-size: 0.82em;">

| $P_{2,1}$ | $P_{2,2}$ | $P_{1,3}$ | KB | $\alpha_1$ | $\alpha_2$ |
|---|---|---|---|---|---|
| F | F | F | F | T | T |
| F | F | T | <span class="hl">T</span> | <span class="hl">T</span> | <span class="hl">T</span> |
| F | T | F | <span class="hl">T</span> | <span class="hl">T</span> | <span class="hl">F</span> |
| F | T | T | <span class="hl">T</span> | <span class="hl">T</span> | <span class="hl">F</span> |
| T | F | F | F | F | T |
| T | F | T | F | F | T |
| T | T | F | F | F | F |
| T | T | T | F | F | F |

</div>

</div>
</div>

</div>

---
layout: prism
heading: Inference
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.892em;">

- Entailment says what <span class="hl">follows</span> from the knowledge base. <span class="hl">Inference</span> is the procedure that finds it.
  - An analogy: the consequences of the KB are a haystack, and $\alpha$ is a needle. Entailment says that the needle is in the haystack, and inference finds it.
  - If an inference algorithm $i$ derives $\alpha$ from the KB, we write $\text{KB} \vdash_i \alpha$.

- <span class="hl">Model checking</span>: enumerate all models and check that $\alpha$ is true in every model in which the KB is true. This is what we did on the previous slide.

- Two properties of an inference algorithm
  - <span class="hl">Sound</span> (truth-preserving): it derives only sentences that are entailed. An unsound algorithm makes things up.
  - <span class="hl">Complete</span>: it can derive every sentence that is entailed.

- Model checking is sound and complete whenever the number of models is finite.

- If the KB is true in the real world, then every sentence derived by a sound procedure is also true in the real world.
  - Inference works on the syntax, the sentences in the agent's memory. Its conclusions hold for the world itself.

</div>

---
layout: prism
heading: "Exercise: Entailment by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.968em;">

- The agent has visited (1,1), (1,2), and (2,1) in the cave of the earlier slides. Now consider the <span class="hl">wumpus</span> only.

- The knowledge base
  - There is exactly one wumpus, and it is not in a visited square.
  - A square has a stench if and only if the wumpus is in a neighboring square.
  - Percepts: no stench in (1,1), no stench in (1,2), a stench in (2,1).

- A model is a position of the wumpus. There are 13 unvisited squares, so there are 13 models.

- (a) In which models is the knowledge base true?

- (b) Does the KB entail "the wumpus is in (3,1)"?

- &#40;c&#41; Suppose the agent had <span class="hl">not</span> visited (1,2). In which models is the KB true now? Does it entail "the wumpus is in (3,1)"? Does it entail "the wumpus is in (2,2) or in (3,1)"?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Entailment by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) The stench in (2,1) means that the wumpus is in a neighbor of (2,1): (2,2) or (3,1). The square (1,1) is visited.
  - No stench in (1,2) means that the wumpus is not in (1,3) or (2,2).
  - The KB is true in <span class="hl">one</span> model only: the wumpus is in (3,1).

- (b) <span class="hl">Yes</span>. The sentence is true in every model of the KB, and there is only one such model.

- &#40;c&#41; Without the percept from (1,2), the KB is true in <span class="hl">two</span> models: the wumpus is in (2,2), or it is in (3,1).
  - "The wumpus is in (3,1)" is false in one of them. It is <span class="hl">not entailed</span>.
  - "The wumpus is in (2,2) or in (3,1)" is true in both. It is <span class="hl">entailed</span>.

- Not entailed does not mean false. The KB does not entail "the wumpus is not in (3,1)" either. The agent simply does not know yet.

- More knowledge means fewer models, and fewer models mean more entailed sentences. The percept from (1,2) removed one model and turned a possibility into a certainty.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Knowledge-Based Agents</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Logic</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Propositional Logic</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Sentences and Truth Tables</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Inference by Model Checking</span></p>
  </div>

</div>

---
layout: prism
heading: "Propositional Logic: Syntax"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.873em;">

- <span class="hl">Propositional logic</span> is the simplest logic. Its <span class="hl">atomic sentences</span> are proposition symbols, each of which stands for a statement that is true or false.
  - $P_{1,3}$: "there is a pit in (1,3)". $\;B_{1,2}$: "there is a breeze in (1,2)". The symbols have no internal structure.

- <span class="hl">Complex sentences</span> are built with five connectives.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| Connective | Name | Example | Reading |
|---|---|---|---|
| $\neg$ | negation | $\neg P_{1,1}$ | not $P_{1,1}$ |
| $\land$ | conjunction | $B_{1,2} \land \neg B_{1,1}$ | and |
| $\lor$ | disjunction | $P_{2,2} \lor P_{1,3}$ | or (one or both) |
| $\Rightarrow$ | implication | $P_{1,3} \Rightarrow B_{1,2}$ | if ... then |
| $\Leftrightarrow$ | biconditional | $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ | if and only if |

</div>

- Precedence, from the highest: $\neg$, $\land$, $\lor$, $\Rightarrow$, $\Leftrightarrow$. So $\neg A \land B \Rightarrow C$ means $((\neg A) \land B) \Rightarrow C$.

- A <span class="hl">literal</span> is an atomic sentence or its negation: $P_{1,3}$ and $\neg P_{1,3}$.

</div>

---
layout: prism
heading: "Propositional Logic: Semantics"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.877em;">

- A <span class="hl">model</span> assigns true or false to every proposition symbol. With $n$ symbols there are $2^n$ models.

- The truth of a complex sentence in a model follows from the <span class="hl">truth table</span> of its connectives.

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.86em;">

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \Rightarrow Q$ | $P \Leftrightarrow Q$ |
|---|---|---|---|---|---|---|
| F | F | T | F | F | <span class="hl">T</span> | T |
| F | T | T | F | T | <span class="hl">T</span> | F |
| T | F | F | F | T | F | F |
| T | T | F | T | T | T | T |

</div>

- $P \Rightarrow Q$ is false only when $P$ is true and $Q$ is false. It says "if $P$ is true, then I claim that $Q$ is true, and otherwise I make no claim". It needs no causal relation between $P$ and $Q$.
  - $P \Rightarrow Q$ has the same truth table as $\neg P \lor Q$.

- A breeze rule must be a biconditional. $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ says that a breeze appears with a pit <span class="hl">and only</span> with a pit. The implication $P_{1,2} \Rightarrow B_{1,1}$ alone would allow a breeze without any pit.

</div>

---
layout: prism
heading: A Simple Knowledge Base
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.838em;">

- The knowledge about pits after the agent has visited (1,1) and (1,2), written in propositional logic.

- Symbols: $P_{x,y}$ is true if there is a pit in $(x, y)$, and $B_{x,y}$ is true if there is a breeze in $(x, y)$.

- Rules of the world
  - $R_1$: $\neg P_{1,1}$ — the start square has no pit
  - $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$
  - $R_3$: $B_{1,2} \Leftrightarrow (P_{1,1} \lor P_{2,2} \lor P_{1,3})$

- Percepts
  - $R_4$: $\neg B_{1,1}$ — no breeze in (1,1)
  - $R_5$: $B_{1,2}$ — a breeze in (1,2)

- The knowledge base is the conjunction $R_1 \land R_2 \land R_3 \land R_4 \land R_5$. Adding a sentence with TELL adds one more conjunct.

- Propositional logic needs one breeze rule for <span class="hl">each square</span>. It cannot say "for every square" once. This limitation leads to first-order logic next week.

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

<div style="font-size: 0.82em;">

- Inference by <span class="hl">truth-table enumeration</span>: with 7 symbols there are $2^7 = 128$ models. Evaluate $R_1, \ldots, R_5$ in each of them.

<div style="font-size: 0.78em; margin: 0.3rem auto 0 auto; width: 92%;">

| $B_{1,1}$ | $B_{1,2}$ | $P_{1,1}$ | $P_{1,2}$ | $P_{2,1}$ | $P_{2,2}$ | $P_{1,3}$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ | KB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F | F | F | F | F | F | F | T | T | T | T | F | F |
| ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ |
| F | T | F | F | F | F | T | T | T | T | T | T | <span class="hl">T</span> |
| F | T | F | F | F | T | F | T | T | T | T | T | <span class="hl">T</span> |
| F | T | F | F | F | T | T | T | T | T | T | T | <span class="hl">T</span> |
| ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ |
| T | T | T | T | T | T | T | F | T | T | F | T | F |

</div>

- The KB is true in only <span class="hl">3</span> of the 128 models. $P_{2,1}$ and $P_{1,2}$ are false in all three: $\text{KB} \models \neg P_{2,1}$ and $\text{KB} \models \neg P_{1,2}$.

- $P_{2,2}$ is true in two of them and false in one. Neither $P_{2,2}$ nor $\neg P_{2,2}$ is entailed, but $\text{KB} \models P_{2,2} \lor P_{1,3}$.

- The algorithm is sound and complete, but its time is $O(2^n)$. Next week: inference that does not enumerate models.

</div>

---
layout: prism
heading: "Exercise: Truth Tables"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Three proposition symbols: $R$ ("it rained last night"), $S$ ("the sprinkler was on"), $W$ ("the grass is wet").

- We know two rules: $R \Rightarrow W$ and $S \Rightarrow W$.

- (a) Write the truth table of the two rules for the 8 models. In how many models are both rules true?

- (b) This morning the grass is wet: we add $W$ to the knowledge base. Does the KB entail $R$?

- &#40;c&#41; On another morning the grass is dry: the KB is the two rules and $\neg W$. Does it entail $\neg R$?

- (d) Explain the difference between (b) and &#40;c&#41; in one sentence.

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Truth Tables"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.863em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- (a) Both rules are true in <span class="hl">5</span> models (table on the right).

- (b) <span class="hl">No</span>. The KB with $W$ has 4 models, and $R$ is false in 2 of them. The sprinkler may be the reason, or something that is not in the table at all.

- &#40;c&#41; <span class="hl">Yes</span>. The KB with $\neg W$ has one model, in which $R$, $S$, and $W$ are all false, and $\neg R$ is true there.

- (d) The implication $R \Rightarrow W$ allows conclusions from $R$ to $W$ and from $\neg W$ to $\neg R$ only. It does not allow a conclusion from $W$ to $R$.

- The wrong inference in (b) is the fallacy of <span class="hl">affirming the consequent</span>. Guessing a cause (diagnosis) is not logical entailment. It is the topic of probabilistic reasoning in W07 and W09.

</div>
<div>

<div style="font-size: 0.8em;">

| $R$ | $S$ | $W$ | $R \Rightarrow W$ | $S \Rightarrow W$ | both |
|---|---|---|---|---|---|
| F | F | F | T | T | <span class="hl">T</span> |
| F | F | T | T | T | <span class="hl">T</span> |
| F | T | F | T | F | F |
| F | T | T | T | T | <span class="hl">T</span> |
| T | F | F | F | T | F |
| T | F | T | T | T | <span class="hl">T</span> |
| T | T | F | F | F | F |
| T | T | T | T | T | <span class="hl">T</span> |

</div>

</div>
</div>

</div>

---
layout: prism
heading: "Lab: Truth-Table Entailment in Python"
---

<PyRunner>

```python
from itertools import product
symbols = ["B11", "B12", "P11", "P12", "P21", "P22", "P13"]
KB = [                                                        # every sentence is a function of a model
    lambda m: not m["P11"],                                   # R1
    lambda m: m["B11"] == (m["P12"] or m["P21"]),             # R2: B11 <=> (P12 or P21)
    lambda m: m["B12"] == (m["P11"] or m["P22"] or m["P13"]), # R3
    lambda m: not m["B11"],                                   # R4: percept in (1,1)
    lambda m: m["B12"],                                       # R5: percept in (1,2)
]
def models():
    for values in product([False, True], repeat=len(symbols)):
        yield dict(zip(symbols, values))
def tt_entails(kb, alpha):                                    # is alpha true in every model of the KB?
    return all(alpha(m) for m in models() if all(rule(m) for rule in kb))
kb_models = [m for m in models() if all(rule(m) for rule in KB)]
print(len(list(models())), "models,", len(kb_models), "of them satisfy the KB")
for m in kb_models:
    print("  pits in:", [s for s in symbols if s[0] == "P" and m[s]])
queries = {"not P21": lambda m: not m["P21"], "not P12": lambda m: not m["P12"], "P22": lambda m: m["P22"],
           "not P22": lambda m: not m["P22"], "P22 or P13": lambda m: m["P22"] or m["P13"]}
for name, alpha in queries.items():
    print(f"KB entails {name:10s}:", tt_entails(KB, alpha))
KB.append(lambda m: not m["P22"])                             # TELL: the agent learns that (2,2) has no pit
print("after TELL(not P22), KB entails P13:", tt_entails(KB, lambda m: m["P13"]))
```

</PyRunner>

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

- A <span class="hl">knowledge-based agent</span> keeps a knowledge base of sentences, adds to it with TELL, and queries it with ASK.

- A logic has a <span class="hl">syntax</span> (which sentences exist) and a <span class="hl">semantics</span> (in which models each sentence is true).

- <span class="hl">Entailment</span>: $\alpha \models \beta$ if $\beta$ is true in every model of $\alpha$. Inference algorithms should be <span class="hl">sound</span> and <span class="hl">complete</span>.

- <span class="hl">Propositional logic</span> builds sentences from proposition symbols with $\neg$, $\land$, $\lor$, $\Rightarrow$, $\Leftrightarrow$. Truth-table enumeration decides entailment in time $O(2^n)$.

- <span class="hl">Next week (W06)</span>: logical inference and first-order logic
  - Session A: propositional theorem proving (inference rules, resolution, forward and backward chaining)
  - Session B: first-order logic
  - Reading: textbook Section 7.5, Sections 8.1–8.3 and 9.1–9.2

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
