---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 4
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-4-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 04: Game Search and Constraint Satisfaction</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span class="text-gray-900 dark:text-gray-100">Game Search and CSPs</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Monte Carlo Tree Search</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Selection Policy</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Stochastic Games</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Constraint Satisfaction Problems</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Formulating CSPs</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Constraint Propagation</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Monte Carlo Tree Search</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Playouts Instead of Evaluation Functions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Selection, Expansion, Simulation, Back-Propagation</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Selection Policy</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Stochastic Games</span></p>
  </div>

</div>

---
layout: prism
heading: Beyond Alpha–Beta Search
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Last week: alpha–beta search with a cutoff and a heuristic evaluation function. This is how chess programs became stronger than humans.

- For the game of Go this approach fails, for two reasons.
  - The <span class="hl">branching factor</span> starts at 361. Alpha–beta search is limited to 4 or 5 plies.
  - A good <span class="hl">evaluation function</span> is hard to write. The value of a position depends on subtle patterns, not on counting material.

- A different idea: do not evaluate a position by features. Estimate its value by <span class="hl">playing many games</span> from that position to the end and averaging the results.

- This is <span class="hl">Monte Carlo tree search</span> (MCTS). "Monte Carlo" means that the estimate comes from random samples.

- MCTS is the search method of AlphaGo, which defeated the Go professional Lee Sedol in 2016.

---
layout: prism
heading: Monte Carlo Tree Search (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.962em;">

- A <span class="hl">playout</span> (or simulation) plays a game from a given position to a terminal state. The moves are chosen by a fast <span class="hl">playout policy</span>, in the simplest case at random.

- The value of a position is estimated by the average result of its playouts.
  - With results win = 1 and loss = 0, the value is the <span class="hl">win rate</span>: wins / playouts.

- <span class="hl">Pure Monte Carlo search</span>: run $N$ playouts from each legal move and choose the move with the highest win rate.
  - It works for some games, but it wastes playouts on moves that are clearly bad.

- To do better we need two things.
  - A <span class="hl">selection policy</span> that spends more playouts on the promising moves
  - A search <span class="hl">tree</span> that grows deeper along those moves, so that the statistics near the root become more accurate

- The tree stores two numbers at each node: the number of playouts through the node and the number of wins among them.

</div>

---
layout: prism
heading: Monte Carlo Tree Search (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- MCTS repeats four steps for as long as time allows. The numbers in the figure are wins / playouts, and the arrows show the values after one iteration.

<svg viewBox="0 0 780 270" style="width: 76%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M200 26 L90 84" style="stroke: #c2410c; stroke-width: 3; fill: none;"/>
  <path d="M200 26 L200 84" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <path d="M200 26 L310 84" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <path d="M90 84 L50 142" style="stroke: #c2410c; stroke-width: 3; fill: none;"/>
  <path d="M90 84 L135 142" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <path d="M50 142 L50 200" style="stroke: #c2410c; stroke-width: 3; fill: none;"/>
  <path d="M50 214 q-12 10 0 18 q12 8 0 18" style="stroke: #5c60a8; stroke-width: 2; stroke-dasharray: 4 3; fill: none;"/>
  <rect x="34" y="250" width="32" height="18" rx="4" style="fill: #4ba08f;"/>
  <text x="50" y="263" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #ffffff;">win</text>
  <rect x="163.0" y="14" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="200" y="30.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">11/20 → 12/21</text>
  <rect x="53.0" y="72" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="90" y="88.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">7/10 → 8/11</text>
  <rect x="178.0" y="72" width="44" height="24" rx="6" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.2;"/>
  <text x="200" y="88.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">3/6</text>
  <rect x="288.0" y="72" width="44" height="24" rx="6" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.2;"/>
  <text x="310" y="88.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">1/4</text>
  <rect x="13.0" y="130" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="50" y="146.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">4/5 → 5/6</text>
  <rect x="113.0" y="130" width="44" height="24" rx="6" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.2;"/>
  <text x="135" y="146.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">3/5</text>
  <rect x="13.0" y="188" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="50" y="204.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">new → 1/1</text>
  <text x="372" y="40" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">1. Selection</text>
  <text x="372" y="58" style="font-size: 11.5px; fill: currentColor;">follow the best UCB1 values down to a leaf of the tree</text>
  <text x="372" y="94" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">2. Expansion</text>
  <text x="372" y="112" style="font-size: 11.5px; fill: currentColor;">add one new child of that leaf</text>
  <text x="372" y="148" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">3. Simulation</text>
  <text x="372" y="166" style="font-size: 11.5px; fill: currentColor;">play out the game from the new node to the end</text>
  <text x="372" y="202" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">4. Back-propagation</text>
  <text x="372" y="220" style="font-size: 11.5px; fill: currentColor;">update wins / playouts on the path back to the root</text>
</svg>

- When time runs out, play the move at the root with the <span class="hl">most playouts</span>. It is statistically more reliable than the move with the highest win rate.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Monte Carlo Tree Search</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Selection Policy</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Exploration and Exploitation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The UCB1 Formula</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Stochastic Games</span></p>
  </div>

</div>

---
layout: prism
heading: "UCB1: Exploration and Exploitation"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.873em;">

- During selection we must decide which child to follow. Two aims conflict.
  - <span class="hl">Exploitation</span>: follow the child with the best win rate so far, to make its estimate more accurate.
  - <span class="hl">Exploration</span>: try children with few playouts, because their win rates are still unreliable.

- The <span class="hl">UCB1</span> formula (upper confidence bound) combines both. For a node $n$:

$$\text{UCB1}(n) = \frac{U(n)}{N(n)} + C \sqrt{\frac{\ln N(\text{Parent}(n))}{N(n)}}$$

- $U(n)$ is the number of wins and $N(n)$ the number of playouts through $n$.
  - The first term is the win rate: exploitation.
  - The second term is large when $n$ has few playouts compared to its parent: exploration. It shrinks every time $n$ is tried.

- $C$ balances the two. Theory suggests $C = \sqrt{2}$, and in practice it is tuned for each game.

- MCTS with UCB1 as the selection policy is called <span class="hl">UCT</span>. With enough playouts it converges to the minimax decision.

</div>

---
layout: prism
heading: "Exercise: UCB1 by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The root of an MCTS tree has had 20 playouts. Its three children have these statistics (wins / playouts):

<div style="margin: 0.5rem auto 0 auto; width: 56%; font-size: 0.9em;">

| Child | A | B | C |
|---|---|---|---|
| Wins / playouts | 9 / 12 | 3 / 5 | 1 / 3 |

</div>

- Use $C = \sqrt{2} \approx 1.414$ and $\ln 20 \approx 3.0$.

- (a) Compute the UCB1 value of each child. Which child is selected for the next playout?

- (b) Suppose that playout is a loss, so the selected child now has one more playout and the root has 21 ($\ln 21 \approx 3.04$). Which child is selected next?

- &#40;c&#41; If the search stopped now, which move would be played?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: UCB1 by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) With $N(\text{Parent}) = 20$:

<div style="margin: 0.4rem auto 0 auto; width: 84%; font-size: 0.85em;">

| Child | Win rate | Exploration term $1.414\sqrt{\ln 20 / N}$ | UCB1 |
|---|---|---|---|
| A | $9/12 = 0.75$ | $1.414\sqrt{3.0/12} = 0.71$ | 1.46 |
| B | $3/5 = 0.60$ | $1.414\sqrt{3.0/5} = 1.09$ | 1.69 |
| C | $1/3 = 0.33$ | $1.414\sqrt{3.0/3} = 1.41$ | <span class="hl">1.75</span> |

</div>

- <span class="hl">C</span> is selected. It has the worst win rate, but with only 3 playouts that estimate is unreliable.

- (b) C now has 1 / 4: win rate 0.25, exploration term $1.414\sqrt{3.04/4} = 1.23$, UCB1 = 1.48. The values of A and B barely change (1.46 and 1.70), so <span class="hl">B</span> is selected next.

- &#40;c&#41; <span class="hl">A</span>, the move with the most playouts (12). Exploration decides where to look next, not which move to play.

---
layout: prism
heading: "Playground: Selection with UCB1"
---

<UcbPlayground lang="en" />

---
layout: prism
heading: Monte Carlo Tree Search (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Advantages
  - It needs <span class="hl">no evaluation function</span>. The rules of the game are enough to run playouts.
  - It copes with a large branching factor, because the tree grows only along the promising moves.
  - It is an <span class="hl">anytime</span> algorithm: it can stop at any moment and return the best move found so far.
  - One playout takes time proportional to the length of the game, not exponential in it.

- Disadvantages
  - A single critical move can be missed, because the search is random and might not try that line.
  - In positions that are clearly won, it still needs many playouts to confirm what an evaluation function would see at once.

- The playout policy matters. Random moves are fast, but playouts that prefer sensible moves (captures in chess, good shapes in Go) give much better estimates.

- <span class="hl">AlphaGo</span> and <span class="hl">AlphaZero</span> combine both ideas: a neural network suggests moves for selection, and another estimates the value of a position, which shortens or replaces the playouts (W12–W13).

---
layout: prism
heading: "Lab: MCTS for the Game of Nim"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
import math, random
rnd = random.Random(0)
# Nim: a pile of stones, a move takes 1, 2 or 3 stones, and the player who takes the last stone wins.
class Node:
    def __init__(self, pile, parent=None, move=None):
        self.pile, self.parent, self.move = pile, parent, move
        self.children, self.wins, self.visits = [], 0, 0
        self.untried = [m for m in (1, 2, 3) if m <= pile]
def ucb1(n, C=1.4):
    return n.wins / n.visits + C * math.sqrt(math.log(n.parent.visits) / n.visits)
def mcts(pile, playouts):
    root = Node(pile)
    for _ in range(playouts):
        node = root
        while not node.untried and node.children:             # 1. selection
            node = max(node.children, key=ucb1)
        if node.untried:                                      # 2. expansion
            m = node.untried.pop(); child = Node(node.pile - m, node, m)
            node.children.append(child); node = child
        p, turn = node.pile, 0                                # 3. simulation with random moves
        while p > 0:
            p -= rnd.randint(1, min(3, p)); turn += 1
        win = turn % 2 == 0                                   # did the player who moved into `node` win?
        while node:                                           # 4. back-propagation
            node.visits += 1; node.wins += win
            win = not win; node = node.parent
    return root
root = mcts(10, 3000)
for c in sorted(root.children, key=lambda c: c.move):
    print(f"take {c.move}: playouts {c.visits:5d}   win rate {c.wins / c.visits:.2f}")
print("chosen move: take", max(root.children, key=lambda c: c.visits).move)
```

</PyRunner>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Monte Carlo Tree Search</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Selection Policy</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Stochastic Games</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Chance Nodes and Expectiminimax</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Evaluation in Games of Chance</span></p>
  </div>

</div>

---
layout: prism
heading: Stochastic Games (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.884em;">

- In a <span class="hl">stochastic game</span> such as backgammon, dice are rolled before each move, so we do not know which moves the opponent will have. The game tree gets <span class="hl">chance nodes</span>.

<svg viewBox="0 0 560 240" style="width: 46%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L140 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L420 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L70 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="89.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M70 150 L40 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M70 150 L100 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L210 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="191.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M210 150 L180 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M210 150 L240 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L350 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="369.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M350 150 L320 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M350 150 L380 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L490 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="471.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M490 150 L460 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M490 150 L520 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">4</text>
  <circle cx="140" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="140" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">3</text>
  <text x="106" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a1</text>
  <circle cx="420" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="420" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">4</text>
  <text x="454" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a2</text>
  <path d="M70 167 L88 138 L52 138 Z" style="fill: #c2410c;"/>
  <text x="70" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">4</text>
  <path d="M210 167 L228 138 L192 138 Z" style="fill: #c2410c;"/>
  <text x="210" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M350 167 L368 138 L332 138 Z" style="fill: #c2410c;"/>
  <text x="350" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">1</text>
  <path d="M490 167 L508 138 L472 138 Z" style="fill: #c2410c;"/>
  <text x="490" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="27" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="40" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="87" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="100" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="167" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="180" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="227" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="240" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="307" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="320" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">10</text>
  <rect x="367" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="380" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="447" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="460" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="507" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="520" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">9</text>
  <text x="2" y="30" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="90" style="font-size: 11px; font-weight: 700; fill: #b08900;">CHANCE</text>
  <text x="2" y="154" style="font-size: 11px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- The value of a chance node is the <span class="hl">expected value</span> of its children. In the figure both outcomes have probability 0.5.
  - $a_1$: $0.5 \times 4 + 0.5 \times 2 = 3$, $\quad a_2$: $0.5 \times 1 + 0.5 \times 7 = 4$. MAX chooses $a_2$.

- Computing the values of MAX, MIN, and chance nodes in this way is <span class="hl">expectiminimax</span>. At a chance node it takes $\sum_r P(r)\,\text{value}(\text{RESULT}(s, r))$.

</div>

---
layout: prism
heading: Stochastic Games (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

- The cost: with $n$ distinct outcomes of the dice, expectiminimax takes time $O(b^m n^m)$.
  - Backgammon has $n = 21$ distinct rolls of two dice and $b \approx 20$. Three plies already mean $20^3 \times 21^3 \approx 7 \times 10^7$ nodes.
  - Looking far ahead is also less useful: the probability of any particular sequence of rolls becomes very small.

- The <span class="hl">evaluation function</span> needs more care than in deterministic games.
  - In minimax only the order of the leaf values matters. With chance nodes the <span class="hl">sizes</span> matter, because we average them.
  - Example: move $a_1$ leads to the values 2 and 3 with probabilities 0.9 and 0.1, and move $a_2$ to the values 1 and 4.

<div style="margin: 0.4rem auto 0 auto; width: 80%; font-size: 0.85em;">

| Leaf values | Expected value of $a_1$ | Expected value of $a_2$ | Best move |
|---|---|---|---|
| 1, 2, 3, 4 | $0.9 \times 2 + 0.1 \times 3 = 2.1$ | $0.9 \times 1 + 0.1 \times 4 = 1.3$ | $a_1$ |
| 1, 10, 20, 300 (same order) | $0.9 \times 10 + 0.1 \times 20 = 11$ | $0.9 \times 1 + 0.1 \times 300 = 30.9$ | $a_2$ |

</div>

- The evaluation function must be a positive linear transformation of the probability of winning (or of the expected utility).

- Monte Carlo tree search handles dice naturally: the playouts simply include the random rolls.

</div>

---
layout: prism
heading: "Exercise: Expectiminimax by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.967em;">

<svg viewBox="0 0 560 240" style="width: 44%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L140 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L420 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L70 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="89.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M70 150 L40 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M70 150 L100 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L210 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="191.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M210 150 L180 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M210 150 L240 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L350 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="369.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M350 150 L320 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M350 150 L380 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L490 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="471.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M490 150 L460 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M490 150 L520 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <circle cx="140" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="106" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a1</text>
  <circle cx="420" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="454" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a2</text>
  <path d="M70 167 L88 138 L52 138 Z" style="fill: #c2410c;"/>
  <path d="M210 167 L228 138 L192 138 Z" style="fill: #c2410c;"/>
  <path d="M350 167 L368 138 L332 138 Z" style="fill: #c2410c;"/>
  <path d="M490 167 L508 138 L472 138 Z" style="fill: #c2410c;"/>
  <rect x="27" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="40" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="87" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="100" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="167" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="180" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="227" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="240" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="307" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="320" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">10</text>
  <rect x="367" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="380" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="447" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="460" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="507" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="520" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">9</text>
  <text x="2" y="30" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="90" style="font-size: 11px; font-weight: 700; fill: #b08900;">CHANCE</text>
  <text x="2" y="154" style="font-size: 11px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- This is the tree of the previous slide, but the coin is no longer fair: at each chance node the left outcome has probability 0.8 and the right outcome 0.2.

- (a) Compute the values of the four MIN nodes.

- (b) Compute the expected values of the two chance nodes. Which move does MAX choose?

- &#40;c&#41; Did the answer change compared to the probability 0.5? Why?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Expectiminimax by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.918em;">

<svg viewBox="0 0 560 240" style="width: 44%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L140 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L420 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L70 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="89.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M70 150 L40 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M70 150 L100 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L210 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="191.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M210 150 L180 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M210 150 L240 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L350 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="369.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M350 150 L320 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M350 150 L380 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L490 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="471.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M490 150 L460 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M490 150 L520 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">3.6</text>
  <circle cx="140" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="140" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">3.6</text>
  <text x="106" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a1</text>
  <circle cx="420" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="420" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">2.2</text>
  <text x="454" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a2</text>
  <path d="M70 167 L88 138 L52 138 Z" style="fill: #c2410c;"/>
  <text x="70" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">4</text>
  <path d="M210 167 L228 138 L192 138 Z" style="fill: #c2410c;"/>
  <text x="210" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M350 167 L368 138 L332 138 Z" style="fill: #c2410c;"/>
  <text x="350" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">1</text>
  <path d="M490 167 L508 138 L472 138 Z" style="fill: #c2410c;"/>
  <text x="490" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="27" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="40" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="87" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="100" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="167" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="180" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="227" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="240" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="307" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="320" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">10</text>
  <rect x="367" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="380" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="447" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="460" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="507" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="520" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">9</text>
  <text x="2" y="30" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="90" style="font-size: 11px; font-weight: 700; fill: #b08900;">CHANCE</text>
  <text x="2" y="154" style="font-size: 11px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- (a) A MIN node takes the minimum of its children: 4, 2, 1, 7 from the left. The probabilities do not affect this.

- (b) $a_1$: $0.8 \times 4 + 0.2 \times 2 = 3.6$, $\quad a_2$: $0.8 \times 1 + 0.2 \times 7 = 2.2$. MAX chooses <span class="hl">$a_1$</span> with the value 3.6.

- &#40;c&#41; Yes. With probability 0.5 the best move was $a_2$ (value 4). The move $a_2$ is good only when the right outcome occurs, and its probability dropped from 0.5 to 0.2.

- In a stochastic game the best move depends on the <span class="hl">probabilities</span> as well as on the utilities.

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

- <span class="hl">Monte Carlo tree search</span> estimates the value of a position by the average result of playouts. It needs no evaluation function.

- Each iteration has four steps: <span class="hl">selection</span>, <span class="hl">expansion</span>, <span class="hl">simulation</span>, and <span class="hl">back-propagation</span>. At the end the move with the most playouts is played.

- The <span class="hl">UCB1</span> formula adds an exploration term to the win rate. Rarely tried moves get a bonus that shrinks as they are tried.

- MCTS copes with large branching factors and can stop at any time. Combined with neural networks it produced AlphaGo and AlphaZero.

- <span class="hl">Stochastic games</span> add chance nodes to the game tree. <span class="hl">Expectiminimax</span> takes the expected value at chance nodes, and the best move depends on the probabilities.

- With chance nodes, the evaluation function must be proportional to the true expected utility, not only ordered correctly.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 04 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Constraint Satisfaction Problems · Formulating CSPs · Constraint Propagation</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Constraint Satisfaction Problems</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Variables, Domains, Constraints</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Example: Map Coloring</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Formulating CSPs</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Constraint Propagation</span></p>
  </div>

</div>

---
layout: prism
heading: Constraint Satisfaction Problems (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In W02 and W03 a state was a black box: the algorithms could only test whether it is a goal and generate its successors.

- Now we open the box. A state is described by a set of <span class="hl">variables</span>, each with a value. This is a <span class="hl">factored representation</span>.

- A <span class="hl">constraint satisfaction problem</span> (CSP) has three components.
  - $\mathcal{X}$: a set of <span class="hl">variables</span> $\{X_1, \ldots, X_n\}$
  - $\mathcal{D}$: a set of <span class="hl">domains</span> $\{D_1, \ldots, D_n\}$, where $D_i$ is the set of allowed values of $X_i$
  - $\mathcal{C}$: a set of <span class="hl">constraints</span> that say which combinations of values are allowed

- An <span class="hl">assignment</span> gives values to some or all variables.
  - It is <span class="hl">consistent</span> if it violates no constraint.
  - It is <span class="hl">complete</span> if every variable has a value. Otherwise it is a partial assignment.

- A <span class="hl">solution</span> of a CSP is a consistent, complete assignment.

---
layout: prism
heading: "Example: Map Coloring"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.865em;">

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">Map coloring</span>: color a map so that neighboring regions have different colors.

- A simplified map of Korea: eight provinces and Jeju. The metropolitan cities are merged into the surrounding province.

- As a CSP
  - Variables: GG (Gyeonggi), GW (Gangwon), CB (Chungbuk), CN (Chungnam), GB (Gyeongbuk), JB (Jeonbuk), GN (Gyeongnam), JN (Jeonnam), JJ (Jeju)
  - Domains: red, green, blue, yellow for every variable
  - Constraints: two regions that share a border must differ, for example GG $\neq$ GW. There are 14 of them.

- One solution is shown on the right. The problem has 1,920 solutions among $4^9 = 262{,}144$ complete assignments.

- Jeju has no constraints, so it can take any color.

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
  <circle cx="150" cy="40" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="150" y="44.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">GG</text>
  <circle cx="300" cy="34" r="20" style="fill: #4ba08f; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="300" y="38.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">GW</text>
  <circle cx="226" cy="98" r="20" style="fill: #5c60a8; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="226" y="102.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">CB</text>
  <circle cx="110" cy="120" r="20" style="fill: #4ba08f; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="110" y="124.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">CN</text>
  <circle cx="340" cy="126" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="340" y="130.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">GB</text>
  <circle cx="170" cy="180" r="20" style="fill: #e2b93b; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="170" y="184.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">JB</text>
  <circle cx="318" cy="206" r="20" style="fill: #4ba08f; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="318" y="210.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">GN</text>
  <circle cx="130" cy="240" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="130" y="244.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">JN</text>
  <circle cx="290" cy="262" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="290" y="266.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">JJ</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Constraint Satisfaction Problems (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.965em;">

- Why formulate a problem as a CSP instead of a general search problem?

- <span class="hl">A natural representation</span>. Many real problems are stated as variables and constraints: timetables, seat assignments, configuration of products, Sudoku.

- <span class="hl">General-purpose solvers</span>. A search problem needs a heuristic written for that problem. A CSP solver uses the structure of the constraints, so the same solver works for every CSP.

- <span class="hl">Early pruning</span>. A state-space search can only ask "is this state a goal?" A CSP solver can see <span class="hl">why</span> a partial assignment fails and discard all of its extensions at once.
  - Example: after choosing CB = red, none of its five neighbors can be red.
  - The five neighbors then have $3^5 = 243$ combinations left instead of $4^5 = 1024$, before any search.

- Two techniques work together.
  - <span class="hl">Constraint propagation</span> (inference): use the constraints to remove values from the domains. This is the topic of today.
  - <span class="hl">Search</span>: choose a value for a variable and continue. This is the topic of next week.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Constraint Satisfaction Problems</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Formulating CSPs</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Constraint Graphs</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Types of Variables and Constraints</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Constraint Propagation</span></p>
  </div>

</div>

---
layout: prism
heading: Constraint Graphs
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The <span class="hl">constraint graph</span>: the nodes are the variables, and an edge joins two variables that appear in the same constraint.

- The structure of the graph tells us how hard the problem is.
  - JJ is not connected to any other node, so it is an <span class="hl">independent subproblem</span>.
  - CB and JB have five neighbors each. They are the most constrained variables.

- The five regions around CB (GG, GW, GB, JB, CN) form a cycle of length 5.
  - Coloring an odd cycle needs three colors, and CB must differ from all three.
  - So this map <span class="hl">cannot be colored with three colors</span>. It needs four.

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
  <circle cx="226" cy="98" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="226" y="102.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">CB</text>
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

---
layout: prism
heading: Types of Variables and Constraints
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.949em;">

- Variables
  - <span class="hl">Discrete, finite domains</span>: map coloring, 8-queens, Sudoku. With $n$ variables and domain size $d$ there are $d^n$ complete assignments.
  - <span class="hl">Discrete, infinite domains</span>: the start times of jobs as integers. Constraints are written in a constraint language, for example $T_1 + d_1 \le T_2$.

- Constraints
  - <span class="hl">Unary</span>: restricts one variable, for example GG $\neq$ green
  - <span class="hl">Binary</span>: relates two variables, for example GG $\neq$ GW. A CSP with only unary and binary constraints is a binary CSP and can be drawn as a constraint graph.
  - <span class="hl">Global</span>: involves an arbitrary number of variables. The most common is $\text{Alldiff}$: all the variables must have different values.
  - <span class="hl">Preferences</span> (soft constraints): "the professor prefers morning classes". They turn the CSP into a constrained optimization problem.

- Example: <span class="hl">Sudoku</span> has 81 variables with the domain $\{1, \ldots, 9\}$ and 27 Alldiff constraints, one for each row, column, and box.

</div>

---
layout: prism
heading: "Exercise: Formulating a CSP"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 2.4fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Formulate last week's 4-queens problem as a CSP: place 4 queens on a $4 \times 4$ board so that no queen attacks another.

- (a) Choose the variables and their domains. Hint: each column contains exactly one queen.

- (b) Write the constraint between two variables $Q_i$ and $Q_j$ as a formula.

- &#40;c&#41; How many complete assignments are there? How many edges does the constraint graph have?

- (d) Is the assignment on the right a solution? Check the constraints one by one.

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
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 4, 1, 3)</text>
</svg>
</div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Formulating a CSP"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.902em;">

- (a) Variables $Q_1, Q_2, Q_3, Q_4$, where $Q_i$ is the row of the queen in column $i$. Every domain is $\{1, 2, 3, 4\}$.
  - "One queen per column" is built into the representation, so it needs no constraint.

- (b) For every pair $i < j$, two conditions:

$$Q_i \neq Q_j \quad \text{(not in the same row)}, \qquad |Q_i - Q_j| \neq j - i \quad \text{(not on the same diagonal)}$$

- &#40;c&#41; There are $4^4 = 256$ complete assignments. Every pair of variables is constrained, so the constraint graph is complete: $\binom{4}{2} = 6$ edges.

- (d) $(Q_1, Q_2, Q_3, Q_4) = (2, 4, 1, 3)$. The values are all different, and the differences are

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.85em;">

| Pair $(i, j)$ | (1,2) | (1,3) | (1,4) | (2,3) | (2,4) | (3,4) |
|---|---|---|---|---|---|---|
| $\lvert Q_i - Q_j \rvert$ | 2 | 1 | 1 | 3 | 1 | 2 |
| $j - i$ | 1 | 2 | 3 | 1 | 2 | 1 |

</div>

- No pair has equal entries, so it is a solution. The only other solution is its mirror image $(3, 1, 4, 2)$.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Constraint Satisfaction Problems</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Formulating CSPs</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Constraint Propagation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Node and Arc Consistency</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The AC-3 Algorithm</span></p>
  </div>

</div>

---
layout: prism
heading: Constraint Propagation
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.899em;">

- <span class="hl">Constraint propagation</span> uses the constraints to reduce the number of legal values of a variable, which in turn can reduce the legal values of another variable, and so on.

- The idea is <span class="hl">local consistency</span>: make each small part of the constraint graph consistent, and inconsistent values disappear from the whole graph.

- <span class="hl">Node consistency</span>: every value in the domain of a variable satisfies its unary constraints.
  - If GG dislikes green, remove green from its domain. Then the unary constraint can be forgotten.

- <span class="hl">Arc consistency</span>: $X_i$ is arc-consistent with respect to $X_j$ if for every value in $D_i$ there is some value in $D_j$ that satisfies the binary constraint between them.
  - A value of $X_i$ without such a partner (without <span class="hl">support</span>) can never be part of a solution, so we remove it.

- Example: $X$ and $Y$ are digits with the constraint $Y = 2X$.
  - To make $X$ arc-consistent with respect to $Y$, keep only the values of $X$ whose double is a digit: $D_X = \{0, 1, 2, 3, 4\}$.
  - To make $Y$ arc-consistent with respect to $X$, keep only the even digits: $D_Y = \{0, 2, 4, 6, 8\}$.

</div>

---
layout: prism
heading: The AC-3 Algorithm
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">AC-3</span> is the most widely used algorithm for making every variable arc-consistent.

```python
def ac3(csp):
    queue = deque(csp.arcs)                         # every arc (Xi, Xj), in both directions
    while queue:
        Xi, Xj = queue.popleft()
        if revise(csp, Xi, Xj):                     # remove the values of Xi that have no support in Xj
            if not csp.domain[Xi]:
                return False                        # an empty domain: the CSP has no solution
            queue.extend((Xk, Xi) for Xk in csp.neighbors[Xi] if Xk != Xj)
    return True
```

- `revise` deletes every value of $X_i$ that has no supporting value in $D_j$ and reports whether it deleted anything.

- When a value is removed from $D_i$, a value of a neighbor that relied on it may have lost its support. This is why the arcs $(X_k, X_i)$ go back into the queue.

- With $c$ constraints and domain size $d$, the worst-case time is $O(cd^3)$: each arc enters the queue at most $d$ times, and one check takes $O(d^2)$.

</div>

---
layout: prism
heading: "AC-3: An Example"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.902em;">

- Variables $X$, $Y$, $Z$ with the domains $\{1, 2, 3\}$ and the constraints $X < Y$ and $Y < Z$.

- The queue starts with the arcs $(X, Y)$, $(Y, X)$, $(Y, Z)$, $(Z, Y)$.

<div style="margin: 0.4rem auto 0 auto; width: 96%; font-size: 0.82em;">

| Arc | Values removed | Reason | Domains after the step | Arcs added |
|---|---|---|---|---|
| $(X, Y)$ | 3 from $X$ | no $Y$ is larger than 3 | $X\{1,2\}$, $Y\{1,2,3\}$, $Z\{1,2,3\}$ | none |
| $(Y, X)$ | 1 from $Y$ | no $X$ is smaller than 1 | $X\{1,2\}$, $Y\{2,3\}$, $Z\{1,2,3\}$ | $(Z, Y)$, already queued |
| $(Y, Z)$ | 3 from $Y$ | no $Z$ is larger than 3 | $X\{1,2\}$, $Y\{2\}$, $Z\{1,2,3\}$ | $(X, Y)$ |
| $(Z, Y)$ | 1, 2 from $Z$ | $Z$ must exceed 2 | $X\{1,2\}$, $Y\{2\}$, $Z\{3\}$ | none |
| $(X, Y)$ | 2 from $X$ | $X$ must be below 2 | $X\{1\}$, $Y\{2\}$, $Z\{3\}$ | none |

</div>

- Every domain has one value left. Constraint propagation alone has <span class="hl">solved</span> the problem: $X = 1$, $Y = 2$, $Z = 3$.

- The arc $(X, Y)$ was processed twice. The second time it removed a value, because $D_Y$ had changed in between.

</div>

---
layout: prism
heading: "Exercise: AC-3 by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Take the same problem with larger domains: variables $X$, $Y$, $Z$ with the domains $\{1, 2, 3, 4\}$ and the constraints $X < Y$ and $Y < Z$.

- (a) Run AC-3. Which values remain in each domain?

- (b) Is every combination of the remaining values a solution? Give an example.

- &#40;c&#41; How many solutions does the problem have? List them.

- (d) What does this say about arc consistency: is it enough to solve a CSP?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: AC-3 by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.968em;">

- (a) AC-3 removes 4 from $X$, then 1 from $Y$, then 4 from $Y$, then 1 and 2 from $Z$, and finally 3 from $X$.

$$D_X = \{1, 2\}, \qquad D_Y = \{2, 3\}, \qquad D_Z = \{3, 4\}$$

- (b) No. For example $X = 2$, $Y = 2$ violates $X < Y$, and $Y = 3$, $Z = 3$ violates $Y < Z$.
  - Arc consistency only guarantees that each value has <span class="hl">some</span> partner in each neighbor, not that the partners fit together.

- &#40;c&#41; Four solutions: $(1, 2, 3)$, $(1, 2, 4)$, $(1, 3, 4)$, $(2, 3, 4)$. The remaining domains allow $2 \times 2 \times 2 = 8$ combinations.

- (d) Arc consistency is not enough in general. After propagation there are three possible outcomes:
  - A domain is empty: the CSP has no solution.
  - Every domain has exactly one value: that is the solution.
  - Some domain has several values: we must <span class="hl">search</span>. But the search space is now 8 combinations instead of $4^3 = 64$.

</div>

---
layout: prism
heading: "Playground: Map Coloring with AC-3"
---

<MapColorPlayground lang="en" />

---
layout: prism
heading: "Lab: AC-3 in Python"
---

<PyRunner>

```python
from collections import deque
def ac3(domains, neighbors, ok, trace=False):
    queue = deque((x, y) for x in domains for y in neighbors[x])
    while queue:
        x, y = queue.popleft()
        removed = [vx for vx in domains[x] if not any(ok(x, vx, y, vy) for vy in domains[y])]
        if removed:
            domains[x] = [v for v in domains[x] if v not in removed]
            if trace: print(f"  arc ({x}, {y}): remove {removed} from {x} -> {domains[x]}")
            if not domains[x]: return False
            queue.extend((z, x) for z in neighbors[x] if z != y)
    return True

less = {("X", "Y"), ("Y", "Z")}                               # 1) X < Y < Z
ok = lambda x, vx, y, vy: vx < vy if (x, y) in less else vx > vy
d = {v: [1, 2, 3, 4] for v in "XYZ"}
print("X < Y < Z:", ac3(d, {"X": ["Y"], "Y": ["X", "Z"], "Z": ["Y"]}, ok), d)

edges = "GG-GW GG-CB GG-CN GW-CB GW-GB CB-CN CB-GB CB-JB CN-JB GB-JB GB-GN GN-JB GN-JN JB-JN".split()
nb = {n: [] for n in "GG GW CB CN GB JB GN JN JJ".split()}    # 2) the map of Korea with 3 colors
for e in edges:
    a, b = e.split("-"); nb[a].append(b); nb[b].append(a)
d = {n: ["R", "G", "B"] for n in nb}; d["CB"] = ["R"]; d["GG"] = ["G"]
print("Korea, 3 colors, after CB = R and GG = G:")
print("  consistent:", ac3(d, nb, lambda x, vx, y, vy: vx != vy, trace=True))
```

</PyRunner>

---
layout: prism
heading: Beyond Arc Consistency
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.868em;">

- Arc consistency can do nothing when every value has support.
  - Map coloring with all domains full: for any color of GG there is a different color for GW. AC-3 removes nothing.
  - It becomes useful after some variables have values. In the lab, two assignments were enough for AC-3 to prove that three colors fail.

- Stronger forms of consistency look at more variables at once.
  - <span class="hl">Path consistency</span> considers triples of variables.
  - <span class="hl">$k$-consistency</span>: any consistent assignment to $k - 1$ variables can be extended to any $k$-th variable.
  - They remove more values but cost more time and memory. Arc consistency is the usual compromise.

- <span class="hl">Global constraints</span> have their own efficient propagation algorithms.
  - Alldiff: if $m$ variables have only $n < m$ different values left among them, the constraint cannot be satisfied.

- In easy Sudoku puzzles, AC-3 alone fills in every cell. Harder puzzles need stronger inference or search.

- Next week: <span class="hl">backtracking search</span> for CSPs, which interleaves search with constraint propagation, and heuristics for choosing the next variable and value.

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

- A <span class="hl">CSP</span> consists of variables, domains, and constraints. A solution is a consistent, complete assignment.

- The <span class="hl">constraint graph</span> shows the structure of the problem: independent subproblems, heavily constrained variables, and cycles.

- <span class="hl">Constraint propagation</span> removes values that cannot be part of any solution. <span class="hl">Arc consistency</span> requires that every value has a supporting value in each neighboring variable.

- <span class="hl">AC-3</span> makes a CSP arc-consistent in time $O(cd^3)$. It can prove that no solution exists, solve the problem outright, or leave a smaller problem for search.

- <span class="hl">Next week (W05)</span>: CSP search and propositional logic
  - Session A: backtracking search for CSPs and its heuristics
  - Session B: logical agents and propositional logic
  - Reading: textbook Section 6.3 and Sections 7.1–7.4

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
