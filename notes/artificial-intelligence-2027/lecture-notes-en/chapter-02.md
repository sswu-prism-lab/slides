# 2 · Solving Problems by Searching

> 🌐 [한국어판](../lecture-notes/chapter-02) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-2/) · Textbook Chapter 3 (3.1–3.6)

> When the right action is not obvious, an agent must find a sequence of actions that leads to its goal before acting. Search algorithms differ only in which frontier node they expand next.

## 2.1 Problem-Solving Agents

- A **problem-solving agent** finds a sequence of actions that reaches a goal state. The computation is called **search**.
- It works in four phases: **goal formulation** (which states count as success), **problem formulation** (which states and actions to consider), **search** (simulating action sequences in the model), and **execution**.
- This chapter assumes the simplest task environment: fully observable, deterministic, known, and discrete. In that case the solution is a fixed sequence of actions.

### Definition of a search problem

A **search problem** is defined by six parts.

| Component | Description |
| --- | --- |
| **State space** | The set of possible states |
| **Initial state** | $s_0$ |
| **Goal states** | Given by a test $\text{IS-GOAL}(s)$ |
| **Actions** | The set $\text{ACTIONS}(s)$ of actions available in state $s$ |
| **Transition model** | $\text{RESULT}(s, a)$: the state that results from doing $a$ in $s$ |
| **Action cost function** | $c(s, a, s')$ |

- A sequence of actions forms a **path**, and a **solution** is a path from the initial state to a goal state. The solution with the lowest path cost is the **optimal solution**.
- The state space can be drawn as a graph whose vertices are states and whose edges are actions.
- A good formulation removes every detail that does not matter for the solution. This is **abstraction**.

### The example graph of this chapter

Seven cities S, A, B, C, D, E, G are connected by roads. The initial state is S and the goal state is G. The heuristic values $h$ are used later.

| Road | S–A | S–B | S–E | A–B | A–C | B–D | C–D | C–G | D–G |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cost | 2 | 5 | 3 | 2 | 4 | 4 | 1 | 6 | 3 |

| City | S | A | B | C | D | E | G |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ | 8 | 6 | 4 | 3 | 2 | 11 | 0 |

Paths from S to G include S–A–C–G (cost 12), S–B–D–G (cost 12), and S–A–C–D–G (cost 10). The optimal cost is 10.

### Other example problems

- The **8-puzzle**: a state is the arrangement of eight tiles and the blank, an action moves the blank, and each move costs 1. There are $9!/2 = 181{,}440$ reachable states.
- The **vacuum world**: a state is the agent location and the dirt in each square, which gives $2 \times 2^2 = 8$ states.
- Real-world problems: route finding, touring problems (the traveling salesperson problem), VLSI layout, robot navigation, assembly sequencing.

::: info Exercise · Formulating a problem
You have a 4-liter jug, a 3-liter jug, and a water tap. The jugs have no measuring marks. You can fill a jug completely, empty a jug, or pour water from one jug into the other (until the first is empty or the second is full). The goal is to have exactly 2 liters in the 4-liter jug.

1. Formulate this as a search problem.
2. How many states are in the state space?
3. Find a solution.
:::

::: details Solution
1. A state is a pair $(x, y)$, where $x \in \{0,\ldots,4\}$ is the water in the 4-liter jug and $y \in \{0,\ldots,3\}$ the water in the 3-liter jug. The initial state is $(0,0)$, the actions are two fills, two empties, and two pours, the goal test is $x = 2$, and each action costs 1.
2. $5 \times 4 = 20$ states. Not all of them can be reached from $(0,0)$.
3. The shortest solution has six actions: $(0,0) \rightarrow (4,0) \rightarrow (1,3) \rightarrow (1,0) \rightarrow (0,1) \rightarrow (4,1) \rightarrow (2,3)$
:::

## 2.2 Search Algorithms

- A search algorithm builds a **search tree** on top of the state-space graph. The state space describes the world, and the search tree describes the paths that the algorithm has tried.
- A **node** stores the state, the parent node, the action that produced it, and the path cost $g(n)$ from the root.
- To **expand** a node, apply every available action and generate the child nodes.
- The **frontier** is the set of nodes that have been generated but not yet expanded, and **reached** is the set of states for which a node has been generated.

### Best-first search

**Best-first search** expands the frontier node with the lowest value of an evaluation function $f(n)$.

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

The `reached` table prevents the search from exploring a state twice. Changing $f$ gives a different algorithm, and almost every algorithm of this chapter is a special case of this program.

### Performance criteria

| Criterion | Question |
| --- | --- |
| **Completeness** | Does it always find a solution when one exists, and report failure when none exists? |
| **Cost optimality** | Does it find a solution with the lowest path cost? |
| **Time complexity** | The number of nodes generated |
| **Space complexity** | The number of nodes stored |

Complexity is measured with the **branching factor** $b$, the depth $d$ of the shallowest goal node, and the maximum path length $m$. A tree with branching factor $b$ has $b^k$ nodes at depth $k$, so the number of nodes grows exponentially with the depth. This exponential growth is the central difficulty of search.

## 2.3 Uninformed Search

An **uninformed search** algorithm knows nothing about how close a state is to the goal.

### Breadth-first search

- **Breadth-first search** (BFS) expands the shallowest node first: $f(n) = \text{depth}(n)$. The frontier is a first-in-first-out queue.
- It is complete if $b$ is finite. It is cost-optimal only if all actions have the same cost.
- Time and space are $1 + b + b^2 + \cdots + b^d = O(b^d)$. Memory is the bigger problem. With $b = 10$, one million nodes per second, and 1 KB per node, depth 8 needs 2 minutes and 110 GB, and depth 12 needs 13 days and 1,100 TB.

### Uniform-cost search

- **Uniform-cost search** (UCS) expands the node with the lowest path cost: $f(n) = g(n)$. It is the same as Dijkstra's algorithm.
- The search spreads like a wave from the initial state. Every state with cost less than $g$ is expanded before any state with cost $g$.
- The goal test must be applied when a node is expanded, not when it is generated. In the example, G is first generated through C with cost 12, but a path through D with cost 10 is found later.
- It is complete and cost-optimal if every action cost is at least some $\epsilon > 0$. The complexity is $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$.

::: info Exercise · BFS and UCS by hand
Find a path from S to G in the example graph. Break ties by expanding the node that comes first in the alphabet, and apply the goal test when a node is expanded.

1. Give the order in which breadth-first search expands the nodes, and the path it finds with its cost.
2. Give the order in which uniform-cost search expands the nodes, with the $g$ value of each, and the path it finds with its cost.
:::

::: details Solution
1. BFS expands by depth: S, A, B, E, C, D, G. G is first reached through C, so the path is S–A–C–G with cost 12. It has the fewest edges but is not the cheapest.
2. UCS expands in order of $g$.

| Step | Expand | Frontier after the step ($g$ in parentheses) |
| --- | --- | --- |
| 1 | S (0) | A (2), E (3), B (5) |
| 2 | A (2) | E (3), B (4), C (6) |
| 3 | E (3) | B (4), C (6) |
| 4 | B (4) | C (6), D (8) |
| 5 | C (6) | D (7), G (12) |
| 6 | D (7) | G (10) |
| 7 | G (10) | goal reached |

The path is S–A–C–D–G with cost 10, which is optimal.
:::

### Depth-first search and iterative deepening

- **Depth-first search** (DFS) expands the deepest node first. The frontier is a last-in-first-out stack.
- It is not cost-optimal, and in an infinite state space it is not complete. The time is $O(b^m)$.
- Its advantage is memory. A tree-like DFS stores only the current path and the siblings along it, which is $O(bm)$ nodes. With $b = 10$ and depth 12, that is about 120 nodes instead of $10^{12}$.
- **Depth-limited search** treats nodes at depth $\ell$ as if they had no successors.
- **Iterative deepening search** (IDS) repeats depth-limited search with $\ell = 0, 1, 2, \ldots$. Like BFS it is complete (and optimal for equal costs), and like DFS it needs only $O(bd)$ memory.

Repeating the upper levels costs little.

$$
N_{\text{IDS}} = d\,b + (d-1)\,b^2 + \cdots + 1 \cdot b^d, \qquad N_{\text{BFS}} = b + b^2 + \cdots + b^d
$$

For $b = 10$ and $d = 5$, $N_{\text{IDS}} = 123{,}450$ and $N_{\text{BFS}} = 111{,}110$, only 11% more. Most nodes of a tree are at the bottom level, and that level is generated only once.

### Comparison

| Criterion | Breadth-first | Uniform-cost | Depth-first | Depth-limited | Iterative deepening |
| --- | --- | --- | --- | --- | --- |
| Complete? | Yes | Yes | No | No | Yes |
| Cost-optimal? | Equal costs only | Yes | No | No | Equal costs only |
| Time | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(b^m)$ | $O(b^\ell)$ | $O(b^d)$ |
| Space | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(bm)$ | $O(b\ell)$ | $O(bd)$ |

::: tip Lab · Four algorithms from one best-first search
Only the priority function `f` changes: the lab runs BFS, UCS, greedy search, and A\* on the example graph. Greedy search and A\* are explained in Section 2.4.
:::

<PyRunner>

```python
import heapq
graph = {"S": {"A": 2, "B": 5, "E": 3}, "A": {"S": 2, "B": 2, "C": 4}, "B": {"S": 5, "A": 2, "D": 4},
         "C": {"A": 4, "D": 1, "G": 6}, "D": {"B": 4, "C": 1, "G": 3}, "E": {"S": 3}, "G": {"C": 6, "D": 3}}
h = {"S": 8, "A": 6, "B": 4, "C": 3, "D": 2, "E": 11, "G": 0}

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

for name, f in [("BFS", lambda s, g, d: d), ("UCS", lambda s, g, d: g),
                ("Greedy", lambda s, g, d: h[s]), ("A*", lambda s, g, d: g + h[s])]:
    path, cost, expanded = best_first(f)
    print(f"{name:7s} path {'-'.join(path):10s} cost {cost:2d}   expanded {' '.join(expanded)}")
```

</PyRunner>

## 2.4 Informed Search

**Informed search** uses knowledge about where the goal is, in the form of a **heuristic function**. $h(n)$ is the estimated cost of the cheapest path from the state at node $n$ to a goal state, and $h = 0$ at a goal state. In route finding, the straight-line distance is a natural heuristic.

### Greedy best-first search

- **Greedy best-first search** expands the node that appears to be closest to the goal: $f(n) = h(n)$.
- In the example it expands only four nodes, S, B, D, G, and finds the path S–B–D–G (cost 12). It is fast but not optimal, because it ignores the cost already paid.

### A* search

**A\* search** combines the cost paid so far and the estimated cost to go.

$$
f(n) = g(n) + h(n)
$$

$f(n)$ is the estimated cost of the best solution that passes through $n$. With $h = 0$ it becomes uniform-cost search, and ignoring $g$ gives greedy search.

| Step | Expand ($g$, $f$) | Frontier after the step ($f = g + h$) |
| --- | --- | --- |
| 1 | S (0, 8) | A (8), B (9), E (14) |
| 2 | A (2, 8) | B (8), C (9), E (14) |
| 3 | B (4, 8) | C (9), D (10), E (14) |
| 4 | C (6, 9) | D (9), G (12), E (14) |
| 5 | D (7, 9) | G (10), E (14) |
| 6 | G (10, 10) | goal reached |

The path is S–A–C–D–G with cost 10, which is optimal. Uniform-cost search also expanded E (seven nodes), but A\* never expands E because $f(\text{E}) = 14$ is larger than the solution cost 10 (six nodes).

## 2.5 Properties of A*

Let $h^*(n)$ be the true cost of the cheapest path from $n$ to a goal.

- A heuristic is **admissible** if it never overestimates: $h(n) \le h^*(n)$ for every $n$.
- A heuristic is **consistent** if for every node $n$ and every successor $n'$ generated by an action $a$:

$$
h(n) \le c(n, a, n') + h(n')
$$

This is a triangle inequality. Every consistent heuristic is admissible, and with a consistent heuristic $f$ never decreases along a path.

::: info Theorem · Cost optimality of A\*
If $h$ is admissible, then A\* returns a solution with the lowest path cost.
:::

The proof is by contradiction. Let $C^*$ be the cost of the optimal solution and suppose A\* returns a path with cost $C > C^*$. Then some node $n$ on the optimal path was never expanded. With $g^*(n)$ the cost of the optimal path from the start to $n$,

$$
f(n) = g^*(n) + h(n) \le g^*(n) + h^*(n) = C^* < C
$$

But A\* expands nodes in order of $f$ and it returned a goal node with $f = C$, so it would have expanded $n$ before that. This is a contradiction.

### Search contours

- Think of $f$ as a height on the state space. A\* expands states in order of increasing $f$, like water filling a landscape.
- With a consistent heuristic, A\* expands every node with $f(n) < C^*$ and no node with $f(n) > C^*$.
- Uniform-cost search ($h = 0$) has circular contours around the start. A good heuristic stretches the contours toward the goal, so fewer states lie inside the contour $f = C^*$.
- **Weighted A\***: $f(n) = g(n) + W \cdot h(n)$ with $W > 1$. It searches less, but the solution can cost up to $W \cdot C^*$. $W = 0$ is uniform-cost search and $W = 1$ is A\*.

::: info Exercise · An inadmissible heuristic
In the example graph, change the value to $h(\text{C}) = 7$. All other values stay the same.

1. Is the new heuristic admissible?
2. Run A\* with the new heuristic. Give the order of expansion, the path found, and its cost.
3. Is the result optimal? Which step of the optimality proof fails?
:::

::: details Solution
1. $h^*(\text{C}) = \min(6,\ 1 + 3) = 4$. Since $h(\text{C}) = 7 > 4$, it is not admissible.
2. The order of expansion is S (0, 8), A (2, 8), B (4, 8), D (8, 10), G (11, 11). C stays in the frontier with $f = 6 + 7 = 13$. The path is S–A–B–D–G with cost 11.
3. It is not optimal (the optimal cost is 10). C lies on the optimal path, but $f(\text{C}) = 13 > C^* = 10$. The step $f(n) \le C^*$ of the proof needs $h(n) \le h^*(n)$, and that fails at C.
:::

## 2.6 Heuristic Functions

Two admissible heuristics for the 8-puzzle:

- $h_1$ = the number of misplaced tiles
- $h_2$ = the sum of the **Manhattan distances** of the tiles from their goal positions

For the start state `8 1 3 / 4 _ 2 / 7 6 5` and the goal state `1 2 3 / 4 5 6 / 7 8 _`, $h_1 = 5$ and $h_2 = 3 + 1 + 2 + 2 + 2 = 10$, and the true optimal solution has length 14. Since $h_2 \ge h_1$ for every state, $h_2$ **dominates** $h_1$. With a dominating heuristic, A\* never expands more nodes.

### Relaxed problems

- A problem with fewer restrictions on the actions is called a **relaxed problem**.
- The rule of the 8-puzzle is "a tile can move from X to Y if X is adjacent to Y and Y is blank". Removing "Y is blank" gives $h_2$ as the optimal cost, and removing both conditions gives $h_1$.
- Relaxing a problem adds edges to the state-space graph, so the optimal cost can only become lower. Therefore **the optimal cost of a relaxed problem is an admissible heuristic**, and it is also consistent.
- With several admissible heuristics, use $h(n) = \max\{h_1(n), \ldots, h_k(n)\}$.
- Other sources are **pattern databases**, which store the exact solution cost of subproblems, and heuristics learned from solved examples.

::: tip Lab · A\* on the 8-puzzle
The lab solves the same start state with $h = 0$, $h_1$, and $h_2$ and compares the number of expanded nodes. The solution length is 14 in all cases, and a better heuristic expands fewer nodes.
:::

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

## Summary

- A search problem has states, an initial state, goal states, actions, a transition model, and action costs.
- Best-first search expands the node with the lowest $f(n)$, and the choice of $f$ defines the algorithm: depth (BFS), $g$ (UCS), $h$ (greedy), $g + h$ (A\*).
- Every uninformed algorithm takes exponential time in the worst case. Iterative deepening has the completeness of BFS with the memory of DFS.
- A\* is cost-optimal if $h$ is admissible. A better heuristic means fewer expanded nodes.
- Admissible heuristics can be derived from relaxed problems.
