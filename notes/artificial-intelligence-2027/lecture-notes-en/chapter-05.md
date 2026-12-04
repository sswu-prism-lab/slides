# 5 · CSP Search and Propositional Logic

> 🌐 [한국어판](../lecture-notes/chapter-05) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-5/) · Textbook Section 6.3 and Sections 7.1–7.4

> A CSP that constraint propagation cannot solve is solved by backtracking search, which fixes one value at a time. The order of the variables and values and the inference during the search decide how fast it is. A knowledge-based agent collects sentences about the world in a knowledge base and acts on what follows from them logically.

## 5.1 Backtracking Search

Constraint propagation (AC-3) alone often leaves several values in a domain. Then we must search: choose a value and see where it leads.

As a search problem of Chapter 2, a state of a CSP is a partial assignment, an action gives a value to an unassigned variable without violating a constraint, and the goal test asks whether the assignment is complete. With $n$ variables and $d$ values, this search tree has $n! \cdot d^n$ leaves, although there are only $d^n$ complete assignments.

- CSPs are **commutative**: the order of the assignments does not change the result. So each node of the tree needs to consider one variable only, and the tree has at most $d^n$ leaves.
- For the map of Korea with 4 colors, $9! \cdot 4^9 \approx 9.5 \times 10^{10}$ leaves become $4^9 = 262{,}144$.

**Backtracking search** is a depth-first search that assigns one variable at a time and goes back when a variable has no legal value left.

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

The three functions `select_unassigned_variable`, `order_domain_values`, and `inference` decide how fast the search is, and none of them needs knowledge about the particular problem. Only one assignment is kept, so the memory is linear in the number of variables.

### Example: 4-queens

The variables $Q_1, \ldots, Q_4$ (the row of the queen in column $i$) are tried in order, the values in the order 1, 2, 3, 4, and there is no inference.

| Step | Assignment | Result |
| --- | --- | --- |
| 1 | $Q_1 = 1$, $Q_2 = 3$ | No row is legal for $Q_3$. Backtrack to $Q_2 = 4$ |
| 2 | $Q_1 = 1$, $Q_2 = 4$, $Q_3 = 2$ | No row is legal for $Q_4$. $Q_3$ and $Q_2$ have no value left, so go back to $Q_1$ |
| 3 | $Q_1 = 2$, $Q_2 = 4$, $Q_3 = 1$, $Q_4 = 3$ | A solution |

The search needs 8 assignments and 4 backtracks. This is far fewer than testing all 256 complete assignments, because all extensions of a partial assignment are discarded as soon as it violates a constraint.

## 5.2 Ordering Heuristics

### The order of the variables

- **Minimum-remaining-values** (MRV): choose the variable with the fewest legal values left. It is also called the fail-first heuristic. A variable with no value left shows at once that the current assignment is a dead end, and it is better to find failures near the root of the tree.
- **Degree heuristic**: choose the variable that is involved in the most constraints on other unassigned variables. It breaks ties of MRV, for example for the first variable, when all domains have the same size. On the map of Korea, CB and JB have 5 neighbors each, JN has 2, and JJ has none.

### The order of the values

- **Least-constraining value** (LCV): try first the value that rules out the fewest choices for the neighboring unassigned variables.
- Example (4 colors): CB = red and JB = green are assigned, and we choose a value for GW (green, blue, yellow). Its unassigned neighbors are GG (green, blue, yellow) and GB (blue, yellow). GW = green leaves 4 values in the two neighbors, and blue or yellow leaves 3. LCV tries green first.
- Every variable must be assigned at some point, so a variable that fails should fail early (fail first for variables). Only one value per variable is needed, so we look for the value that is most likely to lead to a solution (succeed first for values). If we want all solutions, or if there is none, the value order makes no difference.

::: info Exercise · Ordering heuristics by hand
Color the map of Korea with 4 colors (red, green, blue, yellow). After every assignment, that color is deleted from the domains of the neighbors. Variables are chosen by MRV, and ties are broken by the degree heuristic.

1. CB was chosen first and got red. Which variable ties with CB under the degree heuristic?
2. How many values are left for each unassigned variable now? Which variable is next?
3. That variable gets green. Which variable comes after it?
:::

::: details Solution
1. JB. Both CB and JB have 5 neighbors, more than any other variable.
2. The five neighbors of CB (GG, GW, CN, GB, JB) have 3 values left, and GN, JN, JJ have 4. MRV gives a tie among the five. Their numbers of unassigned neighbors are GG 2, GW 2, CN 2, GB 3, JB 4, so the next variable is JB.
3. After JB = green, CN and GB have 2 values left (blue, yellow), and GG, GW, GN, JN have 3. CN has 1 unassigned neighbor (GG) and GB has 2 (GW, GN), so the next variable is GB. The search moves along the most constrained part of the graph first.
:::

## 5.3 Search with Inference

### Forward checking

**Forward checking**: after assigning $X$, delete from the domain of every unassigned neighbor of $X$ the values that are inconsistent with the assignment. If a domain becomes empty, backtrack at once.

Example: the domains of the five regions around CB on the map of Korea with 3 colors (which has no solution).

| After | GG | GW | CN | GB | JB |
| --- | --- | --- | --- | --- | --- |
| CB = R | G B | G B | G B | G B | G B |
| GG = G | G | B | B | G B | G B |
| GW = B | G | B | B | G | G B |
| CN = B | G | B | B | G | G |
| GB = G | G | B | B | G | empty |

- Forward checking gives MRV the information it needs. After GG = G, the variables GW and CN have one value left, so they are next.
- It finds the dead end only after five assignments, because it looks at the arcs into the assigned variable only.

### Maintaining arc consistency

**Maintaining arc consistency** (MAC): after assigning $X$, run AC-3 starting with the arcs $(Y, X)$ for the unassigned neighbors $Y$ of $X$. Every deletion is propagated further.

In the same example, GW and CN are reduced to B after CB = R and GG = G. GW = B deletes B from GB, and CN = B deletes B from JB, so both are left with G. GB and JB are neighbors, so the domain of JB becomes empty. MAC finds the dead end after two assignments instead of five.

Assignments needed to prove that 3 colors are not enough (measured with the playground of the slides):

| Variable order | No inference | Forward checking | MAC |
| --- | --- | --- | --- |
| Fixed, north to south | 27 | 27 | 9 |
| Fixed, south to north | 138 | 138 | 30 |
| MRV + degree | 51 | 27 | 9 |

Both the variable order and the inference matter. Stronger inference costs more time per node and visits fewer nodes.

::: tip Lab · Backtracking for n-queens
The lab solves the $n$-queens problem in three ways and compares the numbers of assignments: backtracking in a fixed order, the same with forward checking, and MRV together with forward checking. As $n$ grows, the combination of MRV and forward checking finds a solution with far fewer assignments.
:::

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

## 5.4 Local Search and Problem Structure

- The **local search** of Chapter 3 also works for CSPs. It starts with a complete assignment that violates some constraints and repairs it. The **min-conflicts** heuristic chooses a variable that is in conflict and gives it the value that violates the fewest constraints. It solves $n$-queens with a million queens in about 50 steps on average after the initial assignment, but it cannot prove that a problem has no solution.
- The structure of the constraint graph can make a problem easy.
  - Independent subproblems are solved separately (JJ on the map of Korea).
  - A **tree-structured** CSP (a constraint graph without cycles) is solved in time $O(nd^2)$ without backtracking.
  - For a graph that is almost a tree, assign a few variables so that the rest becomes a tree. On the map of Korea, after CB and JB are assigned, the other regions form the chain CN – GG – GW – GB – GN – JN.
- General CSPs are NP-complete, so no algorithm is fast on every problem. Ordering heuristics, inference, and structure are what make real problems solvable.

## 5.5 Knowledge-Based Agents and the Wumpus World

The search agents of Chapters 2 to 4 know only what the transition model tells them. They cannot conclude that "there must be a pit in that square".

- A **knowledge-based agent** keeps a **knowledge base** (KB): a set of **sentences** written in a knowledge representation language. Each sentence asserts something about the world.
- **TELL** adds a new sentence to the knowledge base, and **ASK** queries what follows from it. Answering a query requires **inference**: deriving new sentences from old ones.
- At each time step the agent TELLs the KB what it perceives, ASKs which action to take, and TELLs the KB that it took that action.
- This is the **declarative** approach: we tell the agent what it needs to know, instead of programming the behavior for every situation.

### The wumpus world

The **wumpus world** is a 4 × 4 cave. The agent starts in (1,1). In a square $(x, y)$, $x$ is the column and $y$ the row. The cave contains one wumpus (a monster), several pits, and one heap of gold. Entering a square with the wumpus or a pit is fatal. The agent perceives only the square it is in.

| Percept | Meaning |
| --- | --- |
| **Breeze** | A pit is in a neighboring square (up, down, left, right) |
| **Stench** | The wumpus is in a neighboring square |
| **Glitter** | The gold is in this square |

The cave of the lecture (the agent does not know this map):

| $y$ | $x = 1$ | $x = 2$ | $x = 3$ | $x = 4$ |
| --- | --- | --- | --- | --- |
| 4 | breeze | | breeze | |
| 3 | pit | gold, breeze | pit | breeze |
| 2 | breeze | | breeze, stench | pit |
| 1 | agent | stench | wumpus | breeze, stench |

### Reasoning in the wumpus world

- (1,1): no breeze and no stench. So (1,2) and (2,1) are safe.
- (1,2): a breeze. There is a pit in (1,3) or (2,2), and the agent cannot tell which.
- (2,1): a stench and no breeze.
  - No breeze: there is no pit in (2,2) or (3,1). So the pit is in (1,3).
  - Stench: the wumpus is in (2,2) or (3,1). There was no stench in (1,2), so it is not in (2,2). The wumpus is in (3,1).
  - Therefore (2,2) is safe.

Each conclusion combines percepts from different squares and different times. If the percepts and the rules are correct, the conclusions are guaranteed to be correct. The playground of the slides lets you follow this reasoning yourself.

## 5.6 Logic: Entailment and Inference

A logic is a formal language for sentences, with two parts.

- The **syntax** says which strings are well-formed sentences. In arithmetic, "$x + y = 4$" is a sentence, and "$x4y+ =$" is not.
- The **semantics** defines the truth of each sentence in each possible world. "$x + y = 4$" is true in a world where $x = 1$ and $y = 3$.
- A **model** is a mathematical abstraction of a possible world. If a sentence $\alpha$ is true in a model $m$, then $m$ **satisfies** $\alpha$, and $M(\alpha)$ is the set of all models of $\alpha$.

### Entailment

$\alpha$ **entails** $\beta$, written $\alpha \models \beta$, if $\beta$ is true in every model in which $\alpha$ is true.

$$
\alpha \models \beta \iff M(\alpha) \subseteq M(\beta)
$$

Example: the agent perceived nothing in (1,1) and a breeze in (1,2). There are $2^3 = 8$ models for pits in the squares (2,1), (2,2), and (1,3), and the KB (the rules and the percepts) is true in 3 of them.

| Pit in (2,1) | Pit in (2,2) | Pit in (1,3) | KB |
| --- | --- | --- | --- |
| no | no | yes | true |
| no | yes | no | true |
| no | yes | yes | true |
| the other five models | | | false |

- $\alpha_1$ = "there is no pit in (2,1)" is true in every model in which the KB is true. $\text{KB} \models \alpha_1$.
- $\alpha_2$ = "there is no pit in (2,2)" is false in two of the models of the KB. $\text{KB} \not\models \alpha_2$. The agent can conclude neither that (2,2) is safe nor that it is dangerous.

### Inference

Entailment says what follows from the knowledge base, and inference is the procedure that finds it. If an inference algorithm $i$ derives $\alpha$ from the KB, we write $\text{KB} \vdash_i \alpha$.

- **Model checking**: enumerate all models and check that $\alpha$ is true in every model in which the KB is true.
- **Soundness**: the algorithm derives only sentences that are entailed.
- **Completeness**: the algorithm can derive every sentence that is entailed.
- Model checking is sound and complete whenever the number of models is finite.
- If the KB is true in the real world, every sentence derived by a sound procedure is also true in the real world.

::: info Exercise · Entailment by hand
The agent has visited (1,1), (1,2), and (2,1) in the cave above. Consider the wumpus only. There is exactly one wumpus, it is not in a visited square, and a square has a stench if and only if the wumpus is in a neighboring square. The percepts are: no stench in (1,1), no stench in (1,2), a stench in (2,1). A model is a position of the wumpus, and with 13 unvisited squares there are 13 models.

1. In which models is the knowledge base true?
2. Does the KB entail "the wumpus is in (3,1)"?
3. If the agent had not visited (1,2), in which models would the KB be true? Would it entail "the wumpus is in (3,1)"? Would it entail "the wumpus is in (2,2) or in (3,1)"?
:::

::: details Solution
1. The stench in (2,1) means that the wumpus is in (2,2) or (3,1). No stench in (1,2) means that it is not in (1,3) or (2,2). The KB is true in one model only: the wumpus is in (3,1).
2. Yes. The sentence is true in every model of the KB.
3. The KB is true in two models (the wumpus is in (2,2) or in (3,1)). "The wumpus is in (3,1)" is false in one of them, so it is not entailed. "The wumpus is in (2,2) or in (3,1)" is true in both, so it is entailed. Not entailed does not mean false. More knowledge means fewer models, and fewer models mean more entailed sentences.
:::

## 5.7 Propositional Logic

### Syntax

The **atomic sentences** of **propositional logic** are proposition symbols, each of which stands for a statement that is true or false. For example, $P_{1,3}$ means "there is a pit in (1,3)" and $B_{1,2}$ means "there is a breeze in (1,2)". Complex sentences are built with five connectives.

| Connective | Name | Example | Reading |
| --- | --- | --- | --- |
| $\neg$ | **negation** | $\neg P_{1,1}$ | not $P_{1,1}$ |
| $\land$ | **conjunction** | $B_{1,2} \land \neg B_{1,1}$ | and |
| $\lor$ | **disjunction** | $P_{2,2} \lor P_{1,3}$ | or (one or both) |
| $\Rightarrow$ | **implication** | $P_{1,3} \Rightarrow B_{1,2}$ | if ... then |
| $\Leftrightarrow$ | **biconditional** | $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ | if and only if |

The precedence, from the highest, is $\neg$, $\land$, $\lor$, $\Rightarrow$, $\Leftrightarrow$. A **literal** is an atomic sentence or its negation.

### Semantics

A model assigns true or false to every proposition symbol. With $n$ symbols there are $2^n$ models. The truth of a complex sentence follows from the **truth table** of its connectives.

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \Rightarrow Q$ | $P \Leftrightarrow Q$ |
| --- | --- | --- | --- | --- | --- | --- |
| F | F | T | F | F | T | T |
| F | T | T | F | T | T | F |
| T | F | F | F | T | F | F |
| T | T | F | T | T | T | T |

- $P \Rightarrow Q$ is false only when $P$ is true and $Q$ is false. It needs no causal relation between $P$ and $Q$, and it has the same truth table as $\neg P \lor Q$.
- A breeze rule must be a biconditional. $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ says that a breeze appears with a pit and only with a pit. The implication $P_{1,2} \Rightarrow B_{1,1}$ alone would allow a breeze without any pit.

### A simple knowledge base

The knowledge about pits after the agent has visited (1,1) and (1,2).

| Sentence | Meaning |
| --- | --- |
| $R_1$: $\neg P_{1,1}$ | The start square has no pit |
| $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ | The breeze rule of (1,1) |
| $R_3$: $B_{1,2} \Leftrightarrow (P_{1,1} \lor P_{2,2} \lor P_{1,3})$ | The breeze rule of (1,2) |
| $R_4$: $\neg B_{1,1}$ | Percept: no breeze in (1,1) |
| $R_5$: $B_{1,2}$ | Percept: a breeze in (1,2) |

The knowledge base is the conjunction $R_1 \land R_2 \land R_3 \land R_4 \land R_5$. Propositional logic needs one breeze rule for each square. It cannot say "for every square" once, and this limitation leads to first-order logic next week.

### Inference by enumeration

With 7 symbols there are $2^7 = 128$ models. Evaluating $R_1, \ldots, R_5$ in each of them shows that the KB is true in only 3 models.

- $P_{2,1}$ and $P_{1,2}$ are false in all three: $\text{KB} \models \neg P_{2,1}$ and $\text{KB} \models \neg P_{1,2}$.
- $P_{2,2}$ is true in two of them and false in one. Neither $P_{2,2}$ nor $\neg P_{2,2}$ is entailed, but $\text{KB} \models P_{2,2} \lor P_{1,3}$.
- The algorithm is sound and complete, but its time is $O(2^n)$.

::: info Exercise · Truth tables
There are three proposition symbols: $R$ ("it rained last night"), $S$ ("the sprinkler was on"), and $W$ ("the grass is wet"). We know the two rules $R \Rightarrow W$ and $S \Rightarrow W$.

1. In how many of the 8 models are both rules true?
2. We add $W$ to the knowledge base. Does the KB entail $R$?
3. If the KB is the two rules and $\neg W$, does it entail $\neg R$?
4. Explain the difference between questions 2 and 3 in one sentence.
:::

::: details Solution
1. Five: the four models in which $W$ is true, and the model in which $R$, $S$, and $W$ are all false.
2. No. The KB with $W$ has 4 models, and $R$ is false in 2 of them. The sprinkler may be the reason.
3. Yes. The KB with $\neg W$ has one model, in which $R$, $S$, and $W$ are all false, and $\neg R$ is true there.
4. The implication $R \Rightarrow W$ allows conclusions from $R$ to $W$ and from $\neg W$ to $\neg R$ only. The wrong inference from $W$ to $R$ is the fallacy of affirming the consequent. Guessing a cause is not logical entailment, and it is the topic of probabilistic reasoning in Chapters 7 and 9.
:::

::: tip Lab · Truth-table entailment in Python
The lab writes the knowledge base above as a list of Python functions and decides entailment by enumerating the 128 models. At the end it adds one sentence with TELL and shows that more sentences are entailed afterwards.
:::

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

## Summary

- Backtracking search assigns one variable at a time, depth first, and goes back when a variable has no legal value. Commutativity reduces the tree from $n! \cdot d^n$ to $d^n$ leaves.
- MRV chooses the variable with the fewest remaining values, and the degree heuristic breaks ties. LCV tries first the value that leaves the most choices for the neighbors.
- Forward checking deletes inconsistent values from the neighbors of the assigned variable, and MAC propagates the deletions with AC-3 and finds dead ends earlier.
- A knowledge-based agent keeps a knowledge base of sentences, adds to it with TELL, and queries it with ASK.
- $\alpha \models \beta$ if $\beta$ is true in every model of $\alpha$. Inference algorithms should be sound and complete.
- Propositional logic builds sentences from proposition symbols with five connectives, and truth-table enumeration decides entailment in time $O(2^n)$.
