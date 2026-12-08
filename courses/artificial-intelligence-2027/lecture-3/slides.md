---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 3
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-3-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 03: Local Search and Games</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span class="text-gray-900 dark:text-gray-100">Local Search and Games</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Local Search</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Escaping Local Maxima</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Population-Based Search</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Games</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Optimal Decisions in Games</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Imperfect Real-Time Decisions</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Local Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">State-Space Landscapes</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Hill Climbing</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Escaping Local Maxima</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Population-Based Search</span></p>
  </div>

</div>

---
layout: prism
heading: Local Search (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Last week the solution was a <span class="hl">path</span> from the initial state to a goal. The algorithms kept the paths in memory and explored them systematically.

- In many problems only the <span class="hl">final state</span> matters, not the path that leads to it.
  - Placing 8 queens on a board, scheduling classes, designing a circuit layout, training a neural network

- <span class="hl">Local search</span> keeps a single current state and moves only to neighboring states. It does not remember where it has been.

- Two advantages
  - It uses very little memory, usually a constant amount.
  - It often finds reasonable solutions in state spaces that are too large or infinite for systematic search.

- Local search also solves <span class="hl">optimization problems</span>: find the state with the best value of an <span class="hl">objective function</span>.

- The price is that local search is not systematic. It may never visit the part of the state space where the solution is.

</div>

---
layout: prism
heading: Local Search (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The <span class="hl">state-space landscape</span>: each state has an "elevation", the value of the objective function. The aim is to find the highest peak, the <span class="hl">global maximum</span>.

<svg viewBox="0 0 560 220" style="width: 52%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M30.0 176.1 L32.5 176.1 L35.0 176.0 L37.5 175.9 L40.0 175.8 L42.5 175.7 L45.0 175.5 L47.5 175.3 L50.0 174.9 L52.5 174.5 L55.0 174.0 L57.5 173.4 L60.0 172.5 L62.5 171.6 L65.0 170.4 L67.5 168.9 L70.0 167.2 L72.5 165.3 L75.0 163.0 L77.5 160.4 L80.0 157.5 L82.5 154.3 L85.0 150.8 L87.5 147.1 L90.0 143.1 L92.5 139.0 L95.0 134.8 L97.5 130.6 L100.0 126.4 L102.5 122.5 L105.0 118.8 L107.5 115.5 L110.0 112.6 L112.5 110.3 L115.0 108.6 L117.5 107.6 L120.0 107.2 L122.5 107.5 L125.0 108.6 L127.5 110.3 L130.0 112.6 L132.5 115.5 L135.0 118.8 L137.5 122.4 L140.0 126.4 L142.5 130.5 L145.0 134.7 L147.5 138.9 L150.0 143.0 L152.5 146.9 L155.0 150.5 L157.5 153.9 L160.0 157.0 L162.5 159.7 L165.0 162.1 L167.5 164.1 L170.0 165.7 L172.5 166.9 L175.0 167.7 L177.5 168.2 L180.0 168.3 L182.5 168.0 L185.0 167.3 L187.5 166.3 L190.0 164.8 L192.5 162.8 L195.0 160.5 L197.5 157.6 L200.0 154.3 L202.5 150.5 L205.0 146.1 L207.5 141.3 L210.0 135.9 L212.5 130.0 L215.0 123.7 L217.5 117.0 L220.0 109.9 L222.5 102.5 L225.0 94.9 L227.5 87.3 L230.0 79.7 L232.5 72.3 L235.0 65.1 L237.5 58.4 L240.0 52.3 L242.5 46.9 L245.0 42.2 L247.5 38.5 L250.0 35.8 L252.5 34.2 L255.0 33.6 L257.5 34.2 L260.0 35.8 L262.5 38.5 L265.0 42.2 L267.5 46.9 L270.0 52.3 L272.5 58.4 L275.0 65.1 L277.5 72.3 L280.0 79.7 L282.5 87.3 L285.0 94.9 L287.5 102.4 L290.0 109.8 L292.5 116.8 L295.0 123.5 L297.5 129.8 L300.0 135.6 L302.5 140.8 L305.0 145.6 L307.5 149.7 L310.0 153.3 L312.5 156.3 L315.0 158.7 L317.5 160.4 L320.0 161.5 L322.5 161.9 L325.0 161.6 L327.5 160.5 L330.0 158.6 L332.5 156.0 L335.0 152.7 L337.5 148.9 L340.0 144.7 L342.5 140.5 L345.0 136.3 L347.5 132.6 L350.0 129.2 L352.5 126.4 L355.0 124.1 L357.5 122.2 L360.0 120.8 L362.5 119.7 L365.0 118.9 L367.5 118.2 L370.0 117.8 L372.5 117.4 L375.0 117.2 L377.5 117.0 L380.0 116.9 L382.5 116.8 L385.0 116.8 L387.5 116.8 L390.0 116.9 L392.5 117.0 L395.0 117.2 L397.5 117.5 L400.0 117.8 L402.5 118.3 L405.0 118.9 L407.5 119.8 L410.0 120.9 L412.5 122.4 L415.0 124.4 L417.5 126.8 L420.0 129.7 L422.5 133.2 L425.0 137.2 L427.5 141.7 L430.0 146.3 L432.5 150.9 L435.0 155.3 L437.5 159.3 L440.0 162.8 L442.5 165.7 L445.0 168.0 L447.5 169.8 L450.0 171.1 L452.5 171.9 L455.0 172.2 L457.5 172.0 L460.0 171.4 L462.5 170.3 L465.0 168.7 L467.5 166.6 L470.0 164.0 L472.5 160.9 L475.0 157.6 L477.5 154.3 L480.0 151.0 L482.5 148.1 L485.0 145.9 L487.5 144.5 L490.0 144.0 L492.5 144.5 L495.0 145.9 L497.5 148.2 L500.0 151.1 L502.5 154.4 L505.0 157.8 L507.5 161.2 L510.0 164.4 L512.5 167.1 L515.0 169.4 L517.5 171.3 L520.0 172.8 L522.5 173.9 L525.0 174.7 L527.5 175.2 L530.0 175.6 L530 190 L30 190 Z" style="fill: rgba(92,96,168,0.12); stroke: none;"/>
  <path d="M30.0 176.1 L32.5 176.1 L35.0 176.0 L37.5 175.9 L40.0 175.8 L42.5 175.7 L45.0 175.5 L47.5 175.3 L50.0 174.9 L52.5 174.5 L55.0 174.0 L57.5 173.4 L60.0 172.5 L62.5 171.6 L65.0 170.4 L67.5 168.9 L70.0 167.2 L72.5 165.3 L75.0 163.0 L77.5 160.4 L80.0 157.5 L82.5 154.3 L85.0 150.8 L87.5 147.1 L90.0 143.1 L92.5 139.0 L95.0 134.8 L97.5 130.6 L100.0 126.4 L102.5 122.5 L105.0 118.8 L107.5 115.5 L110.0 112.6 L112.5 110.3 L115.0 108.6 L117.5 107.6 L120.0 107.2 L122.5 107.5 L125.0 108.6 L127.5 110.3 L130.0 112.6 L132.5 115.5 L135.0 118.8 L137.5 122.4 L140.0 126.4 L142.5 130.5 L145.0 134.7 L147.5 138.9 L150.0 143.0 L152.5 146.9 L155.0 150.5 L157.5 153.9 L160.0 157.0 L162.5 159.7 L165.0 162.1 L167.5 164.1 L170.0 165.7 L172.5 166.9 L175.0 167.7 L177.5 168.2 L180.0 168.3 L182.5 168.0 L185.0 167.3 L187.5 166.3 L190.0 164.8 L192.5 162.8 L195.0 160.5 L197.5 157.6 L200.0 154.3 L202.5 150.5 L205.0 146.1 L207.5 141.3 L210.0 135.9 L212.5 130.0 L215.0 123.7 L217.5 117.0 L220.0 109.9 L222.5 102.5 L225.0 94.9 L227.5 87.3 L230.0 79.7 L232.5 72.3 L235.0 65.1 L237.5 58.4 L240.0 52.3 L242.5 46.9 L245.0 42.2 L247.5 38.5 L250.0 35.8 L252.5 34.2 L255.0 33.6 L257.5 34.2 L260.0 35.8 L262.5 38.5 L265.0 42.2 L267.5 46.9 L270.0 52.3 L272.5 58.4 L275.0 65.1 L277.5 72.3 L280.0 79.7 L282.5 87.3 L285.0 94.9 L287.5 102.4 L290.0 109.8 L292.5 116.8 L295.0 123.5 L297.5 129.8 L300.0 135.6 L302.5 140.8 L305.0 145.6 L307.5 149.7 L310.0 153.3 L312.5 156.3 L315.0 158.7 L317.5 160.4 L320.0 161.5 L322.5 161.9 L325.0 161.6 L327.5 160.5 L330.0 158.6 L332.5 156.0 L335.0 152.7 L337.5 148.9 L340.0 144.7 L342.5 140.5 L345.0 136.3 L347.5 132.6 L350.0 129.2 L352.5 126.4 L355.0 124.1 L357.5 122.2 L360.0 120.8 L362.5 119.7 L365.0 118.9 L367.5 118.2 L370.0 117.8 L372.5 117.4 L375.0 117.2 L377.5 117.0 L380.0 116.9 L382.5 116.8 L385.0 116.8 L387.5 116.8 L390.0 116.9 L392.5 117.0 L395.0 117.2 L397.5 117.5 L400.0 117.8 L402.5 118.3 L405.0 118.9 L407.5 119.8 L410.0 120.9 L412.5 122.4 L415.0 124.4 L417.5 126.8 L420.0 129.7 L422.5 133.2 L425.0 137.2 L427.5 141.7 L430.0 146.3 L432.5 150.9 L435.0 155.3 L437.5 159.3 L440.0 162.8 L442.5 165.7 L445.0 168.0 L447.5 169.8 L450.0 171.1 L452.5 171.9 L455.0 172.2 L457.5 172.0 L460.0 171.4 L462.5 170.3 L465.0 168.7 L467.5 166.6 L470.0 164.0 L472.5 160.9 L475.0 157.6 L477.5 154.3 L480.0 151.0 L482.5 148.1 L485.0 145.9 L487.5 144.5 L490.0 144.0 L492.5 144.5 L495.0 145.9 L497.5 148.2 L500.0 151.1 L502.5 154.4 L505.0 157.8 L507.5 161.2 L510.0 164.4 L512.5 167.1 L515.0 169.4 L517.5 171.3 L520.0 172.8 L522.5 173.9 L525.0 174.7 L527.5 175.2 L530.0 175.6" style="fill: none; stroke: #5c60a8; stroke-width: 2.5;"/>
  <path d="M30 12 V190 H536" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5;"/>
  <text x="14" y="100" text-anchor="middle" transform="rotate(-90 14 100)" style="font-size: 13px; fill: currentColor;">objective function</text>
  <text x="283" y="212" text-anchor="middle" style="font-size: 13px; fill: currentColor;">state space</text>
  <text x="255" y="22" text-anchor="middle" style="font-size: 13px; fill: #4ba08f;">global maximum</text>
  <text x="120" y="95" text-anchor="middle" style="font-size: 13px; fill: currentColor;">local maximum</text>
  <text x="385" y="105" text-anchor="middle" style="font-size: 13px; fill: currentColor;">plateau</text>
  <text x="490" y="132" text-anchor="middle" style="font-size: 13px; fill: currentColor;">local maximum</text>
  <circle cx="185" cy="167" r="6" style="fill: #c2410c;"/>
  <text x="195" y="183" style="font-size: 13px; fill: #c2410c;">current state</text>
</svg>

- A <span class="hl">local maximum</span> is a peak that is higher than its neighbors but lower than the global maximum.
- A <span class="hl">plateau</span> is a flat area of the landscape. No direction looks better than another.

---
layout: prism
heading: "Example: The 8-Queens Problem"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The <span class="hl">8-queens problem</span>: place 8 queens on a chess board so that no queen attacks another.

- A <span class="hl">complete-state formulation</span>
  - State: a board with one queen in each column, $8^8 \approx 1.7 \times 10^7$ states
  - Neighbors: move one queen to another square in its column, $8 \times 7 = 56$ neighbors
  - Cost $h$: the number of pairs of queens that attack each other. A solution has $h = 0$.

- The state on the right has $h = 6$. Its best neighbor has $h = 3$.

- The path does not matter. We only need a board with $h = 0$.

</div>
<div>

<div style="display: flex; justify-content: center; margin-top: 0.3rem;">
<svg viewBox="0 0 186 206" style="width: 11rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="170.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="173.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="126.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="129.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="104.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="107.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="104.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="104.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="126.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="126.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="148.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="148.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="170.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="170.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="93.0" y="198" text-anchor="middle" style="font-size: 11px; fill: currentColor;">h = 6</text>
</svg>
</div>

</div>
</div>

</div>

---
layout: prism
heading: Hill Climbing (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.968em;">

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">Hill climbing</span>: move to the neighbor with the highest value, repeat, and stop when no neighbor is better.

```python
def hill_climbing(problem):
    current = problem.initial
    while True:
        neighbor = max(problem.neighbors(current), key=problem.value)   # the best neighbor
        if problem.value(neighbor) <= problem.value(current):
            return current                                               # no neighbor is better
        current = neighbor
```

- It looks only at the immediate neighbors of the current state. This is why it is also called <span class="hl">greedy local search</span>.

- On the 8-queens problem, starting from a random state (measured over 1,000 random starts)
  - only about 14% of the runs reach a solution. The other 86% get stuck in a state with $h > 0$.
  - A successful run takes 4 steps on average and a stuck run 3 steps. That is very fast for a space of 17 million states.

</div>

---
layout: prism
heading: Hill Climbing (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Hill climbing gets stuck in three situations.

- <span class="hl">Local maxima</span>
  - Every neighbor is worse, but the state is not the global maximum. The algorithm stops there.

- <span class="hl">Plateaus</span>
  - All neighbors have the same value. The algorithm has no direction to follow.
  - A plateau can be a flat local maximum, or a <span class="hl">shoulder</span> from which progress is still possible.

- <span class="hl">Ridges</span>
  - A sequence of local maxima that is not directly connected by single moves. Every single move leads downhill, although the ridge as a whole rises.

- In all three cases the algorithm reaches a point where it makes no progress. The rest of this session is about ways to continue.

---
layout: prism
heading: "Exercise: Hill Climbing by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 2.4fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Solve the 4-queens problem by hill climbing. A state lists the row of the queen in each column, from the left column, and the rows are numbered 1, 2, 3, 4 from the bottom.

- The start state is $(1, 2, 3, 4)$, shown on the right.

- (a) Compute $h$ (the number of attacking pairs) of the start state.

- (b) Repeatedly move to the neighbor with the lowest $h$. Break ties by moving the queen in the leftmost column, and then to the lowest row.

- &#40;c&#41; Where does the algorithm stop? Is that state a solution?

</div>
<div>

<div style="display: flex; justify-content: center;">
<svg viewBox="0 0 98 118" style="width: 8rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(1, 2, 3, 4)</text>
</svg>
</div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Hill Climbing by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="display: flex; justify-content: center; gap: 0.6rem; margin-top: 0.4rem;">
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(1, 2, 3, 4)  h = 6</text>
</svg>
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 2, 3, 4)  h = 4</text>
</svg>
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 1, 3, 4)  h = 2</text>
</svg>
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 4, 1, 3)  h = 0</text>
</svg>
</div>

- (a) All four queens are on one diagonal, so all six pairs attack each other: $h = 6$.

- (b) Moving the queen in column 1 to row 2 gives $(2, 2, 3, 4)$ with $h = 4$. Then moving the queen in column 2 to row 1 gives $(2, 1, 3, 4)$ with $h = 2$.

- &#40;c&#41; All 12 neighbors of $(2, 1, 3, 4)$ have $h \ge 2$. The algorithm stops here, and the state is not a solution. It is a <span class="hl">local minimum</span>.

- One solution is $(2, 4, 1, 3)$, on the far right. To reach it we must restart from another state, or accept moves that are equal or worse.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Local Search</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Escaping Local Maxima</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Random Restarts and Sideways Moves</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Simulated Annealing</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Population-Based Search</span></p>
  </div>

</div>

---
layout: prism
heading: Variants of Hill Climbing
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.957em;">

- <span class="hl">Sideways moves</span>: allow a move to a neighbor with the same value, hoping that the plateau is a shoulder.
  - Put a limit on the number of consecutive sideways moves, or the search can wander forever on a flat local maximum.
  - 8-queens with a limit of 100: about 94% of the runs succeed instead of 14%, at the price of about 20 steps per success.

- <span class="hl">Stochastic hill climbing</span>: choose at random among the uphill moves. It converges more slowly but sometimes finds better solutions.

- <span class="hl">First-choice hill climbing</span>: generate neighbors at random until one is better than the current state. Useful when a state has thousands of neighbors.

- <span class="hl">Random-restart hill climbing</span>: if you do not succeed, start again from a random state.
  - If one run succeeds with probability $p$, the expected number of runs is $1/p$.
  - 8-queens without sideways moves: $p \approx 0.14$, so about 7 runs and roughly 23 steps in total.
  - It is complete with probability approaching 1, because sooner or later it starts in the right place.

</div>

---
layout: prism
heading: Simulated Annealing (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.899em;">

- Hill climbing never moves downhill, so it gets stuck. A random walk never gets stuck but is hopelessly slow. <span class="hl">Simulated annealing</span> combines the two.

- The idea comes from metallurgy. <span class="hl">Annealing</span> heats a metal and then cools it slowly, so that the atoms settle into a low-energy crystal.

- At each step
  - pick a <span class="hl">random</span> neighbor (not the best one),
  - compute $\Delta E = \text{value(next)} - \text{value(current)}$,
  - if $\Delta E > 0$, always accept the move,
  - otherwise accept it with probability $e^{\Delta E / T}$,
  - then lower the <span class="hl">temperature</span> $T$ according to a cooling schedule.

- The probability of accepting a bad move with $\Delta E = -1$ falls as $T$ decreases:

<div style="margin: 0.4rem auto 0 auto; width: 60%; font-size: 0.85em;">

| Temperature $T$ | 10 | 1 | 0.1 |
|---|---|---|---|
| $e^{-1/T}$ | 0.90 | 0.37 | 0.00005 |

</div>

</div>

---
layout: prism
heading: Simulated Annealing (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The acceptance rule is the <span class="hl">Metropolis algorithm</span> of statistical physics.

- At a fixed temperature $T$, the search visits each state $s$ with a probability given by the <span class="hl">Boltzmann distribution</span>:

$$p(s) \propto e^{E(s)/T}$$

<div class="sub-item">

Here $E$ is the value to be maximized. In physics the energy is minimized and the distribution is $e^{-E/k_B T}$.

</div>

- The temperature controls how strongly the search prefers good states.
  - High $T$: all states are almost equally likely. The search is a random walk that explores the whole landscape.
  - Low $T$: the probability concentrates on the highest states. The search behaves like hill climbing.

- Two states whose values differ by $\Delta$ have the probability ratio $e^{\Delta/T}$.

---
layout: prism
heading: Simulated Annealing (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.939em;">

- The <span class="hl">cooling schedule</span> decides how $T$ decreases. A common choice multiplies $T$ by a constant slightly below 1 at every step.

- Lowering $T$ slowly lets the search first choose the right region of the landscape and then the right peak inside it.

- If the schedule lowers $T$ slowly enough, the search ends in a global maximum with probability approaching 1.

- Cooling too quickly freezes the search in a local maximum. In physics this is called <span class="hl">quenching</span>: a metal cooled too fast keeps its defects.

- The schedule is a trade-off between the quality of the solution and the running time. Try it in the playground on the next slide.

- Simulated annealing is widely used for VLSI layout, factory scheduling, and other large optimization tasks.

</div>

---
layout: prism
heading: "Playground: Hill Climbing and Simulated Annealing"
---

<AnnealPlayground lang="en" />

---
layout: prism
heading: "Lab: Hill Climbing on the 8-Queens Problem"
---

<PyRunner>

```python
import random
def conflicts(s):                       # attacking pairs; s[c] = row of the queen in column c
    n = len(s)
    return sum(1 for a in range(n) for b in range(a + 1, n) if s[a] == s[b] or abs(s[a] - s[b]) == b - a)
def best_neighbors(s):
    best, moves = None, []
    for c in range(len(s)):
        for r in range(len(s)):
            if r != s[c]:
                t = s[:c] + [r] + s[c + 1:]; h = conflicts(t)
                if best is None or h < best: best, moves = h, [t]
                elif h == best: moves.append(t)
    return best, moves
def hill_climb(s, rnd, sideways=0):
    steps = 0; budget = sideways
    while True:
        h = conflicts(s)
        if h == 0: return True, steps
        best, moves = best_neighbors(s)
        if best > h or (best == h and budget == 0): return False, steps
        budget = budget - 1 if best == h else sideways
        s = rnd.choice(moves); steps += 1
rnd = random.Random(0); N = 200
for sideways in [0, 100]:
    res = [hill_climb([rnd.randrange(8) for _ in range(8)], rnd, sideways) for _ in range(N)]
    ok = [st for good, st in res if good]
    print(f"sideways moves {sideways:3d}:  solved {len(ok) / N:4.0%},  steps when solved {sum(ok) / len(ok):4.1f}")
```

</PyRunner>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Local Search</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Escaping Local Maxima</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Population-Based Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Local Beam Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Genetic Algorithms</span></p>
  </div>

</div>

---
layout: prism
heading: Local Beam Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.896em;">

- Keeping one state in memory is an extreme reaction to memory limits. <span class="hl">Local beam search</span> keeps $k$ states.

- The algorithm
  - Start with $k$ randomly generated states.
  - At each step, generate all successors of all $k$ states.
  - If one of them is a goal, stop. Otherwise keep the best $k$ successors and repeat.

- This is different from running $k$ random restarts in parallel.
  - In parallel restarts each search runs independently.
  - In beam search the $k$ states compete. Successors of good states replace the successors of poor states, so the effort moves to the promising region.

- The weakness is a lack of diversity: the $k$ states can quickly gather in a small region, and the search becomes an expensive version of hill climbing.

- <span class="hl">Stochastic beam search</span> chooses the $k$ successors at random, with probability proportional to their value. This resembles natural selection, which leads to the next idea.

</div>

---
layout: prism
heading: Genetic Algorithms (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A <span class="hl">genetic algorithm</span> is a stochastic beam search in which a successor is made from <span class="hl">two</span> parent states instead of one.

- Its ingredients
  - A <span class="hl">population</span> of $k$ states, called individuals. Each is a string over a finite alphabet.
  - A <span class="hl">fitness function</span> that gives a higher value to a better state.
  - <span class="hl">Selection</span>: choose parents with a probability that increases with their fitness.
  - <span class="hl">Crossover</span>: cut both parents at a random point and join the left part of one to the right part of the other.
  - <span class="hl">Mutation</span>: change each position of the child with a small probability.

- 8-queens as a genetic algorithm
  - Individual: a string of 8 digits, the row of the queen in each column, for example 16257483
  - Fitness: the number of pairs of queens that do <span class="hl">not</span> attack each other. A solution has $\binom{8}{2} = 28$.

<div style="margin: 0.5rem auto 0 auto; width: 72%; font-size: 0.85em;">

| | Parent 1 | Parent 2 | Child after crossover at 3 | After mutation |
|---|---|---|---|---|
| String | 162&#124;57483 | 742&#124;86135 | 162&#124;86135 | 162861**7**5 |

</div>

---
layout: prism
heading: Genetic Algorithms (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.933em;">

- One generation
  - Compute the fitness of every individual.
  - Repeat $k$ times: select two parents, cross them over, mutate the child.
  - The children form the next population. <span class="hl">Elitism</span> copies the best individuals unchanged, so the best fitness never decreases.

- When does crossover help?
  - Early on the population is diverse, so crossover takes large steps in the state space. Later the individuals are similar and the steps become small. This is similar to lowering the temperature in simulated annealing.
  - Crossover is useful when good solutions are made of good <span class="hl">blocks</span> that can be combined, for example a correct placement of the first three queens.
  - If the positions of the string have no meaningful structure, crossover gives no advantage over mutation alone.

- Design choices matter: the representation, the population size, the mutation rate, and how strongly selection prefers fit individuals.
  - Too strong a preference makes the population converge too early to a local maximum.

</div>

---
layout: prism
heading: "Lab: A Genetic Algorithm for 8-Queens"
---

<PyRunner>

```python
import random
rnd = random.Random(1)
def fitness(s):                         # non-attacking pairs of queens: 28 means a solution
    return 28 - sum(1 for a in range(8) for b in range(a + 1, 8) if s[a] == s[b] or abs(s[a] - s[b]) == b - a)
def child(pop, weights, mutation_rate=0.3):
    x, y = rnd.choices(pop, weights=weights, k=2)             # selection: fitter parents are chosen more often
    c = rnd.randrange(1, 8); s = x[:c] + y[c:]                # crossover at a random point
    if rnd.random() < mutation_rate: s[rnd.randrange(8)] = rnd.randrange(8)   # mutation
    return s
pop = [[rnd.randrange(8) for _ in range(8)] for _ in range(100)]
for gen in range(1, 1001):
    fit = [fitness(s) for s in pop]; best = pop[fit.index(max(fit))]
    if gen % 4 == 1 or max(fit) == 28:
        print(f"generation {gen:3d}: best fitness {max(fit)}, average {sum(fit) / len(fit):.1f}")
    if max(fit) == 28: break
    weights = [f ** 3 for f in fit]
    pop = [best] + [child(pop, weights) for _ in range(len(pop) - 1)]        # keep the best state (elitism)
print("solution:", [r + 1 for r in best])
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

- <span class="hl">Local search</span> keeps only the current state and moves to neighbors. It uses little memory and works in very large state spaces, but it is not systematic.

- <span class="hl">Hill climbing</span> moves to the best neighbor and stops at local maxima, plateaus, and ridges. Sideways moves and random restarts make it much more successful.

- <span class="hl">Simulated annealing</span> accepts a worse move with probability $e^{\Delta E/T}$ and lowers the temperature $T$ over time. Slow cooling finds the global maximum with high probability.

- <span class="hl">Local beam search</span> keeps $k$ states that compete with each other.

- <span class="hl">Genetic algorithms</span> keep a population and create new states by selection, crossover, and mutation.

- All of these methods trade <span class="hl">exploration</span> (trying new regions) against <span class="hl">exploitation</span> (improving the current state). The temperature, the number of restarts, and the mutation rate are different controls for the same trade-off.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 03 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Games · Optimal Decisions in Games · Imperfect Real-Time Decisions</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Games</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Two-Player Zero-Sum Games</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Game Trees</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Optimal Decisions in Games</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Imperfect Real-Time Decisions</span></p>
  </div>

</div>

---
layout: prism
heading: Games (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.896em;">

- So far the agent was alone in its environment. In a <span class="hl">competitive multiagent environment</span> another agent plans against us, and its goals conflict with ours.

- Searching in such an environment is called <span class="hl">adversarial search</span>.

- We study the simplest and most common kind of game:
  - <span class="hl">Two players</span> who take turns
  - <span class="hl">Deterministic</span>: no dice
  - <span class="hl">Perfect information</span>: both players see the whole state (fully observable)
  - <span class="hl">Zero-sum</span>: what is good for one player is equally bad for the other. There is no "win-win" outcome.
  - Examples: chess, Go, checkers, tic-tac-toe

- We call the two players <span class="hl">MAX</span> and <span class="hl">MIN</span>. MAX moves first and tries to maximize the final score. MIN tries to minimize it.

- Why are games interesting for AI?
  - They are hard: chess has a branching factor of about 35 and a game lasts about 80 moves, counting both players, so the tree has about $35^{80} \approx 10^{123}$ nodes.

</div>

---
layout: prism
heading: Games (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

- A game is defined by six elements:
  - $S_0$: the <span class="hl">initial state</span>
  - $\text{TO-MOVE}(s)$: the player whose turn it is in state $s$
  - $\text{ACTIONS}(s)$: the legal moves in state $s$
  - $\text{RESULT}(s, a)$: the <span class="hl">transition model</span>, the state after move $a$
  - $\text{IS-TERMINAL}(s)$: true when the game is over. Such states are <span class="hl">terminal states</span>.
  - $\text{UTILITY}(s, p)$: the final numeric value for player $p$ in a terminal state $s$. In chess: 1 for a win, 0 for a loss, $\tfrac{1}{2}$ for a draw.

- The initial state, the actions, and the transition model define the <span class="hl">game tree</span>: the nodes are states and the edges are moves.
  - One move of one player is called a <span class="hl">ply</span>.

- Tic-tac-toe is small: the complete game tree has 549,946 nodes and fewer than $9! = 362{,}880$ terminal nodes.

- A solution of a search problem was a sequence of actions. That is not enough here, because MIN chooses every second move.
  - MAX needs a <span class="hl">strategy</span>: a move for the initial state, then a move for every possible reply of MIN, and so on.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Games</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Optimal Decisions in Games</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Minimax Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Alpha–Beta Pruning</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Imperfect Real-Time Decisions</span></p>
  </div>

</div>

---
layout: prism
heading: Minimax Search (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.923em;">

- Define the value of each state under the assumption that the opponent plays as well as possible. This is the <span class="hl">minimax value</span>.

$$\text{MINIMAX}(s) = \begin{cases} \text{UTILITY}(s, \text{MAX}) & \text{if } s \text{ is terminal} \\ \max_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{if MAX moves} \\ \min_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{if MIN moves} \end{cases}$$

<svg viewBox="0 0 560 184" style="width: 50%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L113 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L58 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L113 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L169 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L280 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L224 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L280 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L336 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L447 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L391 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L447 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L502 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M113 105 L131 76 L95 76 Z" style="fill: #c2410c;"/>
  <text x="113" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="44" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="58" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="99" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="113" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">9</text>
  <rect x="155" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="169" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">7</text>
  <path d="M280 105 L298 76 L262 76 Z" style="fill: #c2410c;"/>
  <text x="280" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="210" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="224" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="266" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="280" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="322" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="336" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <path d="M447 105 L465 76 L429 76 Z" style="fill: #c2410c;"/>
  <text x="447" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="377" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="391" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">12</text>
  <rect x="433" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="447" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="488" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="502" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">4</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- The numbers at the leaves are utilities for MAX. Each MIN node takes the minimum of its children (5, 3, 4), and the MAX node at the root takes the maximum of these, 5. The best move for MAX is the left one.

</div>

---
layout: prism
heading: Minimax Search (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">Minimax search</span> goes down the game tree depth-first to the terminal states, computes their utilities, and passes the values back up as it returns.

```python
def minimax(game, state):
    if game.is_terminal(state):
        return game.utility(state, "MAX"), None
    values = [(minimax(game, game.result(state, a))[0], a) for a in game.actions(state)]
    return max(values) if game.to_move(state) == "MAX" else min(values)   # (value, move)
```

- Properties (maximum depth $m$, branching factor $b$)
  - Complete, if the game tree is finite
  - Optimal against an opponent who plays optimally. If the opponent makes mistakes, MAX gets at least the minimax value.
  - Time $O(b^m)$, space $O(bm)$

- Tic-tac-toe is no problem. In chess we cannot look at $35^{80}$ nodes. We need a way to get the same answer without looking at part of the tree.

---
layout: prism
heading: Alpha–Beta Pruning (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.877em;">

- We can skip part of the tree without changing the minimax answer. This is <span class="hl">alpha–beta pruning</span>.

<svg viewBox="0 0 560 184" style="width: 48%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L113 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L58 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L113 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L169 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L280 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L224 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L280 150" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 88 L336 150" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 26 L447 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L391 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L447 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L502 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M113 105 L131 76 L95 76 Z" style="fill: #c2410c;"/>
  <text x="113" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="44" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="58" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="99" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="113" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">9</text>
  <rect x="155" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="169" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">7</text>
  <path d="M280 105 L298 76 L262 76 Z" style="fill: #c2410c;"/>
  <text x="280" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">≤3</text>
  <rect x="210" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="224" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="266" y="137" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="280" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">8</text>
  <rect x="322" y="137" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="336" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">6</text>
  <path d="M447 105 L465 76 L429 76 Z" style="fill: #c2410c;"/>
  <text x="447" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="377" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="391" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">12</text>
  <rect x="433" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="447" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="488" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="502" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">4</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- The left MIN node has the value 5. So the value of the root is at least 5.

- The first leaf of the middle MIN node is 3. The value of this node is at most 3, and MAX is already guaranteed 5, so MAX will not choose this node. The other two leaves (8, 6) <span class="hl">need not be examined</span>.

- The leaves of the right MIN node are 12, 6, 4. Since 12 and 6 are larger than 5 we must continue, and the last leaf fixes the value at 4.

- We examined seven of the nine leaves and got the same answer, 5.

</div>

---
layout: prism
heading: Alpha–Beta Pruning (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- Two values are passed along the search path.
  - $\alpha$: the best (highest) value found so far that <span class="hl">MAX</span> can guarantee
  - $\beta$: the best (lowest) value found so far that <span class="hl">MIN</span> can guarantee

```python
def max_value(game, state, alpha, beta):
    if game.is_terminal(state): return game.utility(state, "MAX")
    v = -infinity
    for a in game.actions(state):
        v = max(v, min_value(game, game.result(state, a), alpha, beta))
        if v >= beta: return v             # MIN above will never let the game come here
        alpha = max(alpha, v)
    return v
```

- `min_value` is symmetric: it takes the minimum, returns early when $v \le \alpha$, and updates $\beta$.

- The first call uses $\alpha = -\infty$ and $\beta = +\infty$. When $\alpha \ge \beta$ at a node, its remaining children need not be examined.

---
layout: prism
heading: Alpha–Beta Pruning (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Alpha–beta pruning returns exactly the same move as minimax. Only the amount of work changes.

- How much it saves depends on the <span class="hl">order</span> in which the moves are examined.
  - In the example, if the right MIN node had its leaves in the order 4, 6, 12, we could prune two more leaves.
  - Best case (the best move is always examined first): $O(b^{m/2})$ nodes instead of $O(b^m)$.
  - This means the effective branching factor is $\sqrt{b}$ instead of $b$: about 6 instead of 35 for chess. In the same time, alpha–beta can search <span class="hl">twice as deep</span> as minimax.
  - Random move order: roughly $O(b^{3m/4})$ for moderate $b$.

- We do not know the best move in advance, but good guesses are possible.
  - Try captures first, then threats, then forward moves.
  - <span class="hl">Killer moves</span>: try first the moves that caused a cutoff elsewhere at the same depth.
  - Use <span class="hl">iterative deepening</span>: the best move found at depth $d - 1$ is tried first at depth $d$.

- Different move orders can reach the same position (a <span class="hl">transposition</span>). A transposition table stores the values of positions that were already evaluated, like the reached table in graph search.

---
layout: prism
heading: "Exercise: Alpha–Beta by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<svg viewBox="0 0 560 246" style="width: 48%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L155 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L92 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L61 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L124 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L218 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L186 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L249 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L405 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L342 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L311 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L374 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L468 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M468 150 L436 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M468 150 L499 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <path d="M155 105 L173 76 L137 76 Z" style="fill: #c2410c;"/>
  <path d="M92 133 L110 162 L74 162 Z" style="fill: #5c60a8;"/>
  <rect x="47" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="61" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="110" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="124" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M218 133 L236 162 L200 162 Z" style="fill: #5c60a8;"/>
  <rect x="172" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="186" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="235" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="249" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">9</text>
  <path d="M405 105 L423 76 L387 76 Z" style="fill: #c2410c;"/>
  <path d="M342 133 L360 162 L324 162 Z" style="fill: #5c60a8;"/>
  <rect x="297" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="311" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="360" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="374" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M468 133 L486 162 L450 162 Z" style="fill: #5c60a8;"/>
  <rect x="422" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="436" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">0</text>
  <rect x="485" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="499" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">7</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
  <text x="2" y="154" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
</svg>

- In the game tree above the root is MAX, the level below is MIN, and the level below that is MAX again. The numbers at the leaves are utilities for MAX.

- (a) Compute the minimax value of every internal node. Which move is best for MAX, left or right?

- (b) Run alpha–beta pruning from left to right. Which leaves are not examined?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Alpha–Beta by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

<svg viewBox="0 0 560 246" style="width: 46%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L155 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L92 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L61 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L124 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L218 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L186 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L249 212" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 26 L405 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L342 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L311 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L374 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L468 150" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M468 150 L436 212" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M468 150 L499 212" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M155 105 L173 76 L137 76 Z" style="fill: #c2410c;"/>
  <text x="155" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M92 133 L110 162 L74 162 Z" style="fill: #5c60a8;"/>
  <text x="92" y="158" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="47" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="61" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="110" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="124" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M218 133 L236 162 L200 162 Z" style="fill: #5c60a8;"/>
  <text x="218" y="158" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">≥6</text>
  <rect x="172" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="186" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="235" y="199" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="249" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">9</text>
  <path d="M405 105 L423 76 L387 76 Z" style="fill: #c2410c;"/>
  <text x="405" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">≤2</text>
  <path d="M342 133 L360 162 L324 162 Z" style="fill: #5c60a8;"/>
  <text x="342" y="158" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="297" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="311" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="360" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="374" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M468 133 L486 162 L450 162 Z" style="fill: #d1d5db;"/>
  <rect x="422" y="199" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="436" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">0</text>
  <rect x="485" y="199" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="499" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">7</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
  <text x="2" y="154" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
</svg>

- (a) The MAX nodes of the third level are 5, 9, 2, 7 from the left. The MIN nodes are $\min(5, 9) = 5$ and $\min(2, 7) = 2$, and the root is $\max(5, 2) = 5$. The best move is the left one.

- (b) Five leaves are examined: 3, 5, 6, 1, 2. <span class="hl">The leaves 9, 0, and 7 are not examined</span>.
  - After the leaves 3 and 5, the first MAX node has the value 5. At the MIN node above it, $\beta = 5$.
  - At the next MAX node the leaf 6 shows that the value is at least 6, and $6 \ge \beta$. MIN will not choose this side, so 9 is pruned.
  - At the root, $\alpha = 5$. On the right, the leaves 1 and 2 give the MAX node the value 2, so the MIN node above it is at most 2. Since $2 \le \alpha$, the whole remaining subtree (0, 7) is pruned.

</div>

---
layout: prism
heading: "Playground: Minimax and Alpha–Beta"
---

<MinimaxPlayground lang="en" />

---
layout: prism
heading: "Lab: Minimax and Alpha–Beta on Tic-Tac-Toe"
---

<PyRunner>

```python
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
count = 0
def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]: return b[i]
def value(b, player, alpha, beta, prune):   # utility for X: +1 win, 0 draw, -1 loss
    global count; count += 1
    w = winner(b)
    if w: return 1 if w == "X" else -1
    if " " not in b: return 0
    best = -2 if player == "X" else 2
    for i in range(9):
        if b[i] == " ":
            v = value(b[:i] + player + b[i + 1:], "O" if player == "X" else "X", alpha, beta, prune)
            if player == "X": best = max(best, v); alpha = max(alpha, v)
            else: best = min(best, v); beta = min(beta, v)
            if prune and alpha >= beta: break
    return best
for name, prune in [("minimax", False), ("alpha-beta", True)]:
    count = 0; v = value(" " * 9, "X", -2, 2, prune)
    print(f"{name:10s}  value of the empty board {v:2d}   nodes visited {count:7d}")
```

</PyRunner>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Games</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Optimal Decisions in Games</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Imperfect Real-Time Decisions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Evaluation Functions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Cutting Off Search</span></p>
  </div>

</div>

---
layout: prism
heading: Evaluation Functions
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.872em;">

- Even with alpha–beta pruning, a chess program cannot search to the terminal states. It must decide within a time limit.

- The idea, proposed by Claude Shannon in 1950: <span class="hl">cut off</span> the search early and apply a heuristic <span class="hl">evaluation function</span> $\text{EVAL}(s)$ to the states at the cutoff, as if they were terminal.
  - Replace $\text{UTILITY}$ by $\text{EVAL}$ and the terminal test by a <span class="hl">cutoff test</span>, for example a depth limit.

- A good evaluation function orders terminal states like the true utility, is fast to compute, and is strongly correlated with the actual chance of winning.

- Most evaluation functions compute <span class="hl">features</span> of the state and combine them, often as a weighted sum:

$$\text{EVAL}(s) = w_1 f_1(s) + w_2 f_2(s) + \cdots + w_n f_n(s)$$

- In chess the classic features are the material values: pawn 1, knight 3, bishop 3, rook 5, queen 9. Other features describe pawn structure and king safety.

- Modern programs <span class="hl">learn</span> the evaluation function from data, usually with a neural network (W12–W13).

</div>

---
layout: prism
heading: Cutting Off Search
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.88em;">

- The simplest cutoff test is a fixed <span class="hl">depth limit</span> $d$: stop when the depth reaches $d$.
  - With a time limit, use <span class="hl">iterative deepening</span>: search to depth 1, 2, 3, ... and return the move of the deepest search that finished in time.

- A fixed depth can give wrong answers in unstable positions.
  - Suppose the search stops just after we capture a knight. The evaluation says we are ahead, but the opponent captures our queen on the next move.

- <span class="hl">Quiescence search</span>: apply the evaluation function only to quiet positions. If a capture is pending, extend the search until the position is stable.

- The <span class="hl">horizon effect</span>: the program faces a loss that it cannot avoid. With delaying moves it pushes the loss beyond the depth limit, where it cannot see it, and believes that the loss has been avoided.

- With about 200 million nodes per move and $b \approx 35$, plain minimax reaches about 5 plies and alpha–beta with good move ordering about 10 plies.

- Next week: Monte Carlo tree search, which needs no evaluation function, and games with chance.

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

<div style="font-size: 0.947em;">

- A <span class="hl">game</span> is defined by the initial state, the player to move, the actions, the transition model, the terminal test, and the utility. In a two-player zero-sum game, MAX maximizes and MIN minimizes the same number.

- The <span class="hl">minimax value</span> of a state is the outcome when both players play optimally. Minimax search computes it depth-first in time $O(b^m)$.

- <span class="hl">Alpha–beta pruning</span> returns the same move and skips the subtrees that cannot change the result. With good move ordering it examines $O(b^{m/2})$ nodes and searches twice as deep.

- Real programs <span class="hl">cut off</span> the search and apply an <span class="hl">evaluation function</span>. Quiescence search and iterative deepening make the cutoff reliable.

- <span class="hl">Next week (W04)</span>: Game search and constraint satisfaction
  - Session A: Monte Carlo tree search and stochastic games
  - Session B: constraint satisfaction problems and constraint propagation
  - Reading: textbook Sections 5.4–5.5 and 6.1–6.2

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
