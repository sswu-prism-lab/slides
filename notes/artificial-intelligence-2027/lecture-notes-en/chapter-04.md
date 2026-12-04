# 4 · Game Search and Constraint Satisfaction

> 🌐 [한국어판](../lecture-notes/chapter-04) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-4/) · Textbook Sections 5.4–5.5 and 6.1–6.2

> In games where a good evaluation function is hard to write, the value of a position is estimated by the average result of games played to the end. When a state is described by variables and constraints, inference alone can remove impossible values before any search.

## 4.1 Monte Carlo Tree Search

- Alpha–beta search with a cutoff and an evaluation function fails for the game of Go. The **branching factor** starts at 361, which limits the search to 4 or 5 plies, and a good evaluation function is hard to write.
- **Monte Carlo tree search** (MCTS) does not evaluate a position by features. It plays many games from that position to the end and averages the results.
- A **playout** plays a game from a given position to a terminal state. The moves are chosen by a fast **playout policy**, in the simplest case at random. With win = 1 and loss = 0, the value of a position is its win rate (wins / playouts).
- **Pure Monte Carlo search**, which runs the same number of playouts for every legal move, wastes playouts on moves that are clearly bad. We need a **selection policy** that spends more playouts on the promising moves and a search tree that grows deeper along them.

### The four steps

MCTS repeats four steps for as long as time allows. Each node of the tree stores the number of playouts through it and the number of wins among them.

| Step | Description |
| --- | --- |
| **Selection** | Start at the root and follow the selection policy down to a leaf of the tree |
| **Expansion** | Add one new child node to that leaf |
| **Simulation** | Run a playout from the new node to the end of the game |
| **Back-propagation** | Use the result of the playout to update the statistics of every node on the path back to the root |

When time runs out, the move at the root with the most playouts is played. It is statistically more reliable than the move with the highest win rate.

## 4.2 The Selection Policy: UCB1

Two aims conflict during selection. **Exploitation** follows the child with the best win rate so far, and **exploration** tries children whose win rates are still unreliable because they have few playouts. The **UCB1** formula combines both.

$$
\text{UCB1}(n) = \frac{U(n)}{N(n)} + C \sqrt{\frac{\ln N(\text{Parent}(n))}{N(n)}}
$$

- $U(n)$ is the number of wins and $N(n)$ the number of playouts through $n$.
- The first term is the win rate (exploitation). The second term is the exploration term, which is large when $n$ has few playouts compared to its parent.
- $C$ balances the two. Theory suggests $C = \sqrt{2}$, and in practice it is tuned for each game.
- MCTS with UCB1 as the selection policy is called **UCT**. With enough playouts it converges to the minimax decision.

::: info Exercise · UCB1 by hand
The root has had 20 playouts, and its three children have the statistics (wins / playouts) A: 9 / 12, B: 3 / 5, C: 1 / 3. Use $C = \sqrt{2} \approx 1.414$ and $\ln 20 \approx 3.0$.

1. Compute the UCB1 value of each child. Which child is selected for the next playout?
2. If that playout is a loss ($\ln 21 \approx 3.04$), which child is selected next?
3. If the search stopped now, which move would be played?
:::

::: details Solution
1. A: $0.75 + 1.414\sqrt{3.0/12} = 0.75 + 0.71 = 1.46$. B: $0.60 + 1.414\sqrt{3.0/5} = 0.60 + 1.09 = 1.69$. C: $0.33 + 1.414\sqrt{3.0/3} = 0.33 + 1.41 = 1.75$. C is selected. It has the worst win rate, but with only 3 playouts that estimate is unreliable.
2. C becomes 1 / 4, so its UCB1 value is $0.25 + 1.414\sqrt{3.04/4} = 1.48$. A and B barely change (1.46 and 1.70), so B is selected.
3. A, the move with the most playouts. Exploration decides where to look next, not which move to play.
:::

### Strengths and weaknesses of MCTS

- It needs no evaluation function, and it copes with a large branching factor because the tree grows only along the promising moves. It is an **anytime** algorithm, and one playout takes time proportional to the length of the game.
- Because the search is random, it can miss a single critical move, and it needs many playouts even in positions that are clearly won.
- AlphaGo and AlphaZero combine MCTS with neural networks that suggest moves for selection and estimate the value of a position.

In the playground of the slides you can change the exploration constant $C$. With $C = 0$ (greedy) the best move is chosen in only about 50% of the experiments, and with $C$ between 0.7 and 1.4 in more than 90%.

::: tip Lab · MCTS for the game of Nim
In Nim two players take turns removing 1 to 3 stones from a pile, and the player who takes the last stone wins. The best strategy leaves the opponent a multiple of 4, so with 10 stones the right move is to take 2. MCTS finds this move from the rules of the game and random playouts alone.
:::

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

## 4.3 Stochastic Games

In a **stochastic game** such as backgammon, the game tree gets **chance nodes**. The value of a chance node is the expected value of its children. Computing the values of MAX, MIN, and chance nodes in this way is **expectiminimax**.

$$
\text{EXPECTIMINIMAX}(s) = \begin{cases} \text{UTILITY}(s, \text{MAX}) & \text{if } s \text{ is terminal} \\ \max_a \text{EXPECTIMINIMAX}(\text{RESULT}(s, a)) & \text{if MAX moves} \\ \min_a \text{EXPECTIMINIMAX}(\text{RESULT}(s, a)) & \text{if MIN moves} \\ \sum_r P(r)\, \text{EXPECTIMINIMAX}(\text{RESULT}(s, r)) & \text{at a chance node} \end{cases}
$$

Example: MAX chooses between the moves $a_1$ and $a_2$. Each move is followed by two outcomes with probability 0.5 each, and the MIN nodes below them have the leaves (4, 8), (6, 2), (10, 1), (7, 9) from the left. The MIN nodes have the values 4, 2, 1, 7, the expected value of $a_1$ is $0.5 \times 4 + 0.5 \times 2 = 3$, and that of $a_2$ is $0.5 \times 1 + 0.5 \times 7 = 4$. MAX chooses $a_2$.

- With $n$ distinct outcomes of the dice, the time is $O(b^m n^m)$. Backgammon has $n = 21$ and $b \approx 20$, so three plies already mean about $7 \times 10^7$ nodes.
- In minimax only the order of the leaf values matters. With chance nodes the sizes matter, because we average them. Suppose move $a_1$ leads to the values 2 and 3 with probabilities 0.9 and 0.1, and move $a_2$ to the values 1 and 4.

| Leaf values | Expected value of $a_1$ | Expected value of $a_2$ | Best move |
| --- | --- | --- | --- |
| 1, 2, 3, 4 | 2.1 | 1.3 | $a_1$ |
| 1, 10, 20, 300 (same order) | 11 | 30.9 | $a_2$ |

The evaluation function must therefore be a positive linear transformation of the probability of winning (or of the expected utility).

::: info Exercise · Expectiminimax by hand
In the example above, the left outcome of each chance node now has probability 0.8 and the right outcome 0.2.

1. Compute the expected values of the two chance nodes. Which move does MAX choose?
2. Did the answer change compared to the probability 0.5? Why?
:::

::: details Solution
1. $a_1$: $0.8 \times 4 + 0.2 \times 2 = 3.6$, $a_2$: $0.8 \times 1 + 0.2 \times 7 = 2.2$. MAX chooses $a_1$.
2. Yes. The move $a_2$ is good only when the right outcome occurs, and its probability dropped from 0.5 to 0.2. In a stochastic game the best move depends on the probabilities as well as on the utilities.
:::

## 4.4 Constraint Satisfaction Problems

In Chapters 2 and 3 a state was a black box. Now a state is described by a set of variables, each with a value. This is a **factored representation**.

A **constraint satisfaction problem** (CSP) has three components.

| Component | Description |
| --- | --- |
| $\mathcal{X}$ | A set of **variables** $\{X_1, \ldots, X_n\}$ |
| $\mathcal{D}$ | A set of **domains**. $D_i$ is the set of allowed values of $X_i$ |
| $\mathcal{C}$ | A set of **constraints** that say which combinations of values are allowed |

- An **assignment** gives values to some or all variables. It is **consistent** if it violates no constraint and **complete** if every variable has a value.
- A **solution** of a CSP is a consistent, complete assignment.

### Example: map coloring

Color a simplified map of Korea (eight provinces and Jeju, with the metropolitan cities merged into the surrounding province) so that neighboring regions have different colors.

- Variables: GG (Gyeonggi), GW (Gangwon), CB (Chungbuk), CN (Chungnam), GB (Gyeongbuk), JB (Jeonbuk), GN (Gyeongnam), JN (Jeonnam), JJ (Jeju)
- Domains: red, green, blue, yellow for every variable
- Constraints: two regions that share a border must differ. There are 14 of them.

| Region | Neighbors |
| --- | --- |
| GG | GW, CB, CN |
| GW | GG, CB, GB |
| CB | GG, GW, CN, GB, JB |
| CN | GG, CB, JB |
| GB | GW, CB, JB, GN |
| JB | CB, CN, GB, GN, JN |
| GN | GB, JB, JN |
| JN | GN, JB |
| JJ | none |

With four colors there are 1,920 solutions (among $4^9 = 262{,}144$ complete assignments), and with three colors there is none.

### Why formulate a problem as a CSP?

- Many real problems are naturally stated as variables and constraints (timetables, seat assignments, Sudoku).
- A CSP solver uses the structure of the constraints, so no new heuristic has to be written for each problem.
- It can see why a partial assignment fails and discard all of its extensions at once. For example, after choosing CB = red, the five neighbors have $3^5 = 243$ combinations left instead of $4^5 = 1024$.

### The constraint graph

In the **constraint graph** the nodes are the variables, and an edge joins two variables that appear in the same constraint. The structure of the graph tells us how hard the problem is.

- JJ is not connected to any other node, so it is an independent subproblem.
- The five regions around CB (GG, GW, GB, JB, CN) form a cycle of length 5. Coloring an odd cycle needs three colors and CB must differ from all three, so this map needs four colors.

### Types of variables and constraints

| | Types |
| --- | --- |
| Variables | Discrete with finite domains (map coloring, 8-queens, Sudoku), discrete with infinite domains (start times of jobs as integers), continuous domains |
| Constraints | **Unary** (one variable), **binary** (two variables), **global** (any number of variables, for example Alldiff: all values must differ), **preferences** (soft constraints) |

Sudoku has 81 variables with the domain $\{1, \ldots, 9\}$ and 27 Alldiff constraints.

::: info Exercise · Formulating a CSP
Formulate the 4-queens problem of Chapter 3 as a CSP.

1. Choose the variables and their domains.
2. Write the constraint between two variables $Q_i$ and $Q_j$ as a formula.
3. How many complete assignments are there? How many edges does the constraint graph have?
4. Is $(Q_1, Q_2, Q_3, Q_4) = (2, 4, 1, 3)$ a solution?
:::

::: details Solution
1. Variables $Q_1, \ldots, Q_4$, where $Q_i$ is the row of the queen in column $i$, each with the domain $\{1, 2, 3, 4\}$. "One queen per column" is built into the representation.
2. For every pair $i < j$: $Q_i \neq Q_j$ (not in the same row) and $|Q_i - Q_j| \neq j - i$ (not on the same diagonal).
3. There are $4^4 = 256$ complete assignments. Every pair of variables is constrained, so the constraint graph is complete and has 6 edges.
4. Yes. The values are all different, and for the pairs (1,2), (1,3), (1,4), (2,3), (2,4), (3,4) the values of $|Q_i - Q_j|$ are 2, 1, 1, 3, 1, 2, which all differ from $j - i$ = 1, 2, 3, 1, 2, 1. The only other solution is $(3, 1, 4, 2)$.
:::

## 4.5 Constraint Propagation

**Constraint propagation** is inference that uses the constraints to reduce the legal values of a variable, which in turn can reduce the legal values of another variable, and so on. The key idea is **local consistency**.

- **Node consistency**: every value in the domain of a variable satisfies its unary constraints.
- **Arc consistency**: $X_i$ is arc-consistent with respect to $X_j$ if for every value in $D_i$ there is some value in $D_j$ that satisfies the binary constraint between them. A value without such a partner, without **support**, can never be part of a solution, so it is removed.

Example: if $X$ and $Y$ are digits with the constraint $Y = 2X$, arc consistency leaves $D_X = \{0, 1, 2, 3, 4\}$ and $D_Y = \{0, 2, 4, 6, 8\}$.

### The AC-3 algorithm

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

When a value is removed from $D_i$, a value of a neighbor that relied on it may have lost its support, so the arcs $(X_k, X_i)$ go back into the queue. With $c$ constraints and domain size $d$, the worst-case time is $O(cd^3)$.

### An example

The variables $X$, $Y$, $Z$ have the domains $\{1, 2, 3\}$ and the constraints are $X < Y$ and $Y < Z$.

| Arc | Values removed | Domains after the step |
| --- | --- | --- |
| $(X, Y)$ | 3 from $X$ | $X\{1,2\}$, $Y\{1,2,3\}$, $Z\{1,2,3\}$ |
| $(Y, X)$ | 1 from $Y$ | $X\{1,2\}$, $Y\{2,3\}$, $Z\{1,2,3\}$ |
| $(Y, Z)$ | 3 from $Y$ | $X\{1,2\}$, $Y\{2\}$, $Z\{1,2,3\}$ |
| $(Z, Y)$ | 1, 2 from $Z$ | $X\{1,2\}$, $Y\{2\}$, $Z\{3\}$ |
| $(X, Y)$ | 2 from $X$ | $X\{1\}$, $Y\{2\}$, $Z\{3\}$ |

Constraint propagation alone has solved the problem. The arc $(X, Y)$ was processed twice, because $D_Y$ had changed in between.

::: info Exercise · AC-3 by hand
Take the same problem with the domains $\{1, 2, 3, 4\}$.

1. Which values remain in each domain after AC-3?
2. Is every combination of the remaining values a solution?
3. How many solutions are there?
4. Is arc consistency enough to solve a CSP?
:::

::: details Solution
1. $D_X = \{1, 2\}$, $D_Y = \{2, 3\}$, $D_Z = \{3, 4\}$.
2. No. For example $X = 2$, $Y = 2$ violates $X < Y$. Arc consistency only guarantees that each value has some partner in each neighbor.
3. Four: $(1, 2, 3)$, $(1, 2, 4)$, $(1, 3, 4)$, $(2, 3, 4)$. The remaining domains allow 8 combinations.
4. Not in general. After propagation a domain is empty (no solution), or every domain has one value (that is the solution), or several values remain (search is needed). Even then the search space is 8 combinations instead of 64.
:::

::: tip Lab · AC-3 in Python
The lab solves the exercise above with AC-3, and then runs AC-3 on the map of Korea with three colors after assigning colors to CB and GG. Two assignments are enough for AC-3 to find an empty domain, which shows that three colors fail.
:::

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

### Beyond arc consistency

- Arc consistency can do nothing when every value has support. On a map coloring problem with all domains full, AC-3 removes nothing.
- **Path consistency** and **$k$-consistency** look at more variables at once and remove more values, at a higher cost.
- Global constraints have their own propagation algorithms. For Alldiff, if $m$ variables have only $n < m$ different values left among them, the constraint cannot be satisfied.
- In easy Sudoku puzzles, AC-3 alone fills in every cell.

## Summary

- Monte Carlo tree search estimates the value of a position by the average result of playouts and repeats selection, expansion, simulation, and back-propagation.
- UCB1 adds an exploration term to the win rate to balance exploration and exploitation.
- Stochastic games use expectiminimax, which takes the expected value at chance nodes, and the evaluation function must be proportional to the expected utility.
- A CSP consists of variables, domains, and constraints, and a solution is a consistent, complete assignment.
- Constraint propagation removes values that cannot be part of any solution. AC-3 can prove that no solution exists, solve the problem outright, or leave a smaller problem for search.
