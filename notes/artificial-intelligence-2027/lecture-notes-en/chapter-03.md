# 3 · Local Search and Games

> 🌐 [한국어판](../lecture-notes/chapter-03) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-3/) · Textbook Sections 4.1 and 5.1–5.3

> When only the final state matters and not the path, local search keeps a single current state and moves between neighbors. In a game against an opponent, we compute the minimax value, which assumes that the opponent plays as well as possible, and alpha–beta pruning reduces the work of computing it.

## 3.1 Local Search

- In Chapter 2 a solution was a path from the initial state to a goal. In many problems only the **final state** matters, not the path (placing 8 queens, scheduling classes, circuit layout, training a neural network).
- **Local search** keeps a single current state and moves only to neighboring states. It uses very little memory and finds reasonable solutions in state spaces that are too large for systematic search. In return it is not systematic and may never visit the region where the solution is.
- Local search also solves **optimization problems**: find the state with the best value of an **objective function**.

### The state-space landscape

Giving each state an elevation, the value of the objective function, produces the **state-space landscape**.

| Term | Meaning |
| --- | --- |
| **Global maximum** | The highest peak, which we want to find |
| **Local maximum** | A peak that is higher than its neighbors but lower than the global maximum |
| **Plateau** | A flat area. It can be a flat local maximum, or a **shoulder** from which progress is still possible |
| **Ridge** | A sequence of local maxima that is not directly connected by single moves |

If the elevation is a cost, we look for the lowest valley, the global minimum. Changing the sign gives the same problem.

### The 8-queens problem

Place 8 queens on a chess board so that no queen attacks another. We use a **complete-state formulation**.

- State: a board with one queen in each column, $8^8 \approx 1.7 \times 10^7$ states
- Neighbors: move one queen to another square in its column, $8 \times 7 = 56$ neighbors
- Cost $h$: the number of pairs of queens that attack each other. A solution has $h = 0$.

Writing a state as the row of the queen in each column (rows numbered from 1 at the bottom), the state $(1, 3, 8, 4, 5, 7, 5, 7)$ has $h = 6$ and its best neighbor has $h = 3$.

## 3.2 Hill Climbing

**Hill climbing** moves to the neighbor with the highest value, repeats, and stops when no neighbor is better. It looks only at the immediate neighbors, so it is also called greedy local search.

```python
def hill_climbing(problem):
    current = problem.initial
    while True:
        neighbor = max(problem.neighbors(current), key=problem.value)   # the best neighbor
        if problem.value(neighbor) <= problem.value(current):
            return current                                               # no neighbor is better
        current = neighbor
```

On the 8-queens problem, starting from a random state (measured over 1,000 random starts), only about 14% of the runs reach a solution and the rest get stuck in a state with $h > 0$. A successful run takes 4 steps on average and a stuck run 3 steps. Hill climbing gets stuck in three situations: local maxima, plateaus, and ridges.

::: info Exercise · Hill climbing by hand
Solve the 4-queens problem by hill climbing. A state lists the row of the queen in each column, from the left column, and the rows are numbered 1, 2, 3, 4 from the bottom. The start state is $(1, 2, 3, 4)$.

1. Compute $h$ of the start state.
2. Repeatedly move to the neighbor with the lowest $h$. Break ties by moving the queen in the leftmost column, and then to the lowest row.
3. Where does the algorithm stop? Is that state a solution?
:::

::: details Solution
1. All four queens are on one diagonal, so all six pairs attack each other: $h = 6$.
2. Moving the queen in column 1 to row 2 gives $(2, 2, 3, 4)$ with $h = 4$. Then moving the queen in column 2 to row 1 gives $(2, 1, 3, 4)$ with $h = 2$.
3. All 12 neighbors of $(2, 1, 3, 4)$ have $h \ge 2$. The algorithm stops here, and the state is not a solution but a local minimum. One solution is $(2, 4, 1, 3)$. To reach it we must restart from another state, or accept moves that are equal or worse.
:::

### Variants of hill climbing

| Variant | Description |
| --- | --- |
| **Sideways moves** | Allow a move to a neighbor with the same value, with a limit on consecutive sideways moves. With a limit of 100 on 8-queens, about 94% of the runs succeed, at about 20 steps per success |
| **Stochastic hill climbing** | Choose at random among the uphill moves |
| **First-choice hill climbing** | Generate neighbors at random until one is better than the current state |
| **Random restart** | If you do not succeed, start again from a random state. If one run succeeds with probability $p$, the expected number of runs is $1/p$ |

For 8-queens without sideways moves, $p \approx 0.14$, so it takes about 7 runs and roughly 23 steps in total.

::: tip Lab · Hill climbing on the 8-queens problem
The lab runs hill climbing from 200 random states and reports the success rate and the average number of steps, without sideways moves and with up to 100 of them. With only 200 samples, the success rate can differ from the values in the text by a few percentage points.
:::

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

## 3.3 Simulated Annealing

Hill climbing never moves downhill, so it gets stuck. A pure random walk never gets stuck but is hopelessly slow. **Simulated annealing** combines the two. The name comes from the process that heats a metal and then cools it slowly to obtain a low-energy crystal.

At each step, pick a random neighbor and compute $\Delta E = \text{value(next)} - \text{value(current)}$. If $\Delta E > 0$, always accept the move. Otherwise accept it with probability $e^{\Delta E / T}$. Then lower the **temperature** $T$ according to a **cooling schedule**.

| Temperature $T$ | 10 | 1 | 0.1 |
| --- | --- | --- | --- |
| Probability $e^{-1/T}$ of accepting $\Delta E = -1$ | 0.90 | 0.37 | 0.00005 |

### The physical interpretation

The acceptance rule is the **Metropolis algorithm** of statistical physics. At a fixed temperature $T$, the search visits each state $s$ with a probability given by the **Boltzmann distribution**.

$$
p(s) \propto e^{E(s)/T}
$$

Here $E$ is the value to be maximized (in physics the energy is minimized and the distribution is $e^{-E/k_B T}$). Two states whose values differ by $\Delta$ have the probability ratio $e^{\Delta/T}$.

- High $T$: all states are almost equally likely. The search is a random walk that explores the whole landscape.
- Low $T$: the probability concentrates on the highest states. The search behaves like hill climbing.
- If $T$ is lowered slowly enough, the search ends in a global maximum with probability approaching 1. Cooling too quickly freezes the search in a local maximum, which corresponds to **quenching** in physics.

In the playground of the slides, changing the factor that multiplies $T$ at every step from 0.9 to 0.999 raises the fraction of runs that reach the global maximum from about the level of hill climbing (about 35%) to about 90%.

## 3.4 Population-Based Search

### Local beam search

**Local beam search** keeps $k$ states. At each step it generates all successors of all $k$ states and keeps the best $k$. Unlike $k$ random restarts in parallel, the states compete, so the effort moves to the promising region. Its weakness is a lack of diversity. **Stochastic beam search** chooses the successors at random, with probability proportional to their value.

### Genetic algorithms

A **genetic algorithm** is a stochastic beam search in which a successor is made from two parent states.

| Ingredient | Description |
| --- | --- |
| **Population** | $k$ states. Each state (individual) is a string over a finite alphabet |
| **Fitness function** | Gives a higher value to a better state |
| **Selection** | Parents are chosen with a probability that increases with their fitness |
| **Crossover** | Cut both parents at a random point and join the parts |
| **Mutation** | Change each position of the child with a small probability |

For 8-queens an individual is a string of 8 digits, the row of the queen in each column, and the fitness is the number of non-attacking pairs (28 for a solution). For example, crossing the parents `16257483` and `74286135` after the third position gives the child `16286135`.

- **Elitism** copies the best individuals unchanged, so the best fitness never decreases.
- Crossover is useful when good solutions are made of good blocks that can be combined. If the positions of the string have no meaningful structure, it gives no advantage over mutation alone.
- If selection prefers fit individuals too strongly, the population converges too early to a local maximum.

::: tip Lab · A genetic algorithm for 8-queens
The lab starts with 100 individuals and applies selection, crossover, mutation, and elitism. It stops when the best fitness reaches 28.
:::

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

All of these methods trade **exploration** against **exploitation**. The temperature, the number of restarts, and the mutation rate are different controls for the same trade-off.

## 3.5 Games

In a **competitive multiagent environment** another agent plans against us. Searching in such an environment is called **adversarial search**. This chapter studies games in which two players take turns and that are deterministic, have perfect information, and are **zero-sum**. The two players are called MAX and MIN.

| Element | Meaning |
| --- | --- |
| $S_0$ | The initial state |
| $\text{TO-MOVE}(s)$ | The player whose turn it is in state $s$ |
| $\text{ACTIONS}(s)$ | The legal moves in state $s$ |
| $\text{RESULT}(s, a)$ | The transition model |
| $\text{IS-TERMINAL}(s)$ | The test for the end of the game. Such states are **terminal states** |
| $\text{UTILITY}(s, p)$ | The numeric value for player $p$ in a terminal state $s$ |

- The initial state, the actions, and the transition model define the **game tree**. One move of one player is called a **ply**.
- The complete game tree of tic-tac-toe has 549,946 nodes. Chess has a branching factor of about 35 and a game lasts about 80 moves, so the tree has about $35^{80} \approx 10^{123}$ nodes.
- MIN chooses every second move, so MAX needs a **strategy** and not just a sequence of actions.

## 3.6 Minimax Search

The value of a state under the assumption that the opponent plays as well as possible is its **minimax value**.

$$
\text{MINIMAX}(s) = \begin{cases} \text{UTILITY}(s, \text{MAX}) & \text{if } s \text{ is terminal} \\ \max_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{if MAX moves} \\ \min_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{if MIN moves} \end{cases}
$$

Example: the root is a MAX node, and the three MIN nodes below it have the leaves (5, 9, 7), (3, 8, 6), and (12, 6, 4). The MIN nodes have the values 5, 3, 4, and the root has the value 5. The best move for MAX is the first one.

```python
def minimax(game, state):
    if game.is_terminal(state):
        return game.utility(state, "MAX"), None
    values = [(minimax(game, game.result(state, a))[0], a) for a in game.actions(state)]
    return max(values) if game.to_move(state) == "MAX" else min(values)   # (value, move)
```

Minimax search goes down to the terminal states depth-first. It is complete if the game tree is finite, it is optimal against an opponent who plays optimally, and it takes time $O(b^m)$ and space $O(bm)$.

## 3.7 Alpha–Beta Pruning

**Alpha–beta pruning** skips part of the tree without changing the minimax answer.

In the example above, the first MIN node has the value 5, so the value of the root is at least 5. If the first leaf of the second MIN node is 3, the value of that node is at most 3 and MAX will not choose it. The other two leaves (8, 6) therefore need not be examined. The leaves 12 and 6 of the third MIN node are larger than 5, so we must continue, and the last leaf 4 fixes the value. We examine seven of the nine leaves and get the same answer, 5.

Two values are passed along the search path.

- $\alpha$: the best (highest) value found so far that MAX can guarantee
- $\beta$: the best (lowest) value found so far that MIN can guarantee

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

`min_value` is symmetric: it takes the minimum, returns early when $v \le \alpha$, and updates $\beta$. When $\alpha \ge \beta$ at a node, its remaining children need not be examined.

### Move ordering

How much is saved depends on the order in which the moves are examined.

| Order | Nodes examined |
| --- | --- |
| No pruning (minimax) | $O(b^m)$ |
| Random order | Roughly $O(b^{3m/4})$ |
| Best order (the best move always first) | $O(b^{m/2})$ |

In the best case the effective branching factor is $\sqrt{b}$, so the search can go twice as deep in the same time. To get a good order, try captures first, try **killer moves** that caused a cutoff elsewhere, and use **iterative deepening** to reuse the result of the shallower search. A **transposition table** stores the values of positions that were already evaluated.

::: info Exercise · Alpha–beta by hand
A binary game tree has a MAX root, a MIN level below it, and a MAX level below that. Its leaves are 3, 5, 6, 9, 1, 2, 0, 7 from the left.

1. Compute the minimax value of every internal node. Which move is best for MAX, left or right?
2. Run alpha–beta pruning from left to right. Which leaves are not examined?
:::

::: details Solution
1. The MAX nodes of the third level are 5, 9, 2, 7 from the left. The MIN nodes are $\min(5, 9) = 5$ and $\min(2, 7) = 2$, and the root is $\max(5, 2) = 5$. The best move is the left one.
2. Five leaves are examined: 3, 5, 6, 1, 2. The leaves 9, 0, and 7 are not examined.
   - After the leaves 3 and 5, the first MAX node has the value 5. At the MIN node above it, $\beta = 5$.
   - At the next MAX node the leaf 6 shows that the value is at least 6, and $6 \ge \beta$. MIN will not choose this side, so 9 is pruned.
   - At the root, $\alpha = 5$. On the right, the leaves 1 and 2 give the MAX node the value 2, so the MIN node above it is at most 2. Since $2 \le \alpha$, the whole remaining subtree (0, 7) is pruned.
:::

::: tip Lab · Minimax and alpha–beta on tic-tac-toe
The lab searches the whole game tree from the empty board and compares the number of nodes visited. Both methods return the value 0 (a draw).
:::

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

## 3.8 Imperfect Real-Time Decisions

Even with alpha–beta pruning, a chess program cannot search to the terminal states. It **cuts off** the search early and applies a heuristic **evaluation function** to the states at the cutoff.

$$
\text{EVAL}(s) = w_1 f_1(s) + w_2 f_2(s) + \cdots + w_n f_n(s)
$$

- A good evaluation function orders terminal states like the true utility, is fast to compute, and is strongly correlated with the actual chance of winning.
- The classic **features** in chess are the material values: pawn 1, knight 3, bishop 3, rook 5, queen 9. Modern programs learn the evaluation function from data.
- The simplest cutoff test is a fixed depth limit. With a time limit, use iterative deepening.
- **Quiescence search**: in an unstable position where a capture is pending, extend the search until the position is stable.
- The **horizon effect**: the program pushes an unavoidable loss beyond the depth limit with delaying moves and believes that the loss has been avoided.
- With about 200 million nodes per move and $b \approx 35$, plain minimax reaches about 5 plies and alpha–beta with good move ordering about 10 plies.

## Summary

- Local search keeps only the current state and moves to neighbors. Hill climbing stops at local maxima, plateaus, and ridges.
- Simulated annealing accepts a worse move with probability $e^{\Delta E/T}$ and lowers the temperature. Slow cooling finds the global maximum with high probability.
- Local beam search and genetic algorithms keep several states, and genetic algorithms create new states by selection, crossover, and mutation.
- The minimax value is the outcome when both players play optimally. Alpha–beta pruning returns the same move and skips the subtrees that cannot change the result.
- Real programs cut off the search and apply an evaluation function.
