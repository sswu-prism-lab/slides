# 9 · Bayesian Networks

> 🌐 [한국어판](../lecture-notes/chapter-09) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-9/) · Textbook Sections 13.1–13.4

> A Bayesian network draws the direct dependencies among variables as a graph and attaches a small probability table to every node, which defines the whole joint distribution compactly. The answer to a query is computed exactly by summing over the hidden variables, or approximately by generating samples from the network.

## 9.1 Bayesian Networks

The full joint distribution answers every query, but with $n$ Boolean variables it needs $2^n - 1$ numbers. The naive Bayes model of Chapter 7 used one fixed pattern: a single cause and effects that are conditionally independent. In real domains a symptom can have several causes, and effects have further effects.

A **Bayesian network** is a directed graph with probabilities attached.

- Each **node** is a random variable.
- A directed edge from $X$ to $Y$ means that $X$ is a **parent** of $Y$: $X$ has a direct influence on $Y$.
- The graph has no directed cycles (a directed acyclic graph, DAG).
- Each node has a conditional distribution $\mathbf{P}(X_i \mid \textit{Parents}(X_i))$. For discrete variables it is a **conditional probability table** (CPT) with one row for each combination of values of the parents.

The structure (nodes and edges) says which variables depend directly on which, and the parameters (the numbers in the CPTs) say how strongly.

### Example: a diagnosis network

Five Boolean variables describe a student: $\textit{Flu}$, $\textit{Allergy}$, $\textit{Fever}$, $\textit{Cough}$, and $\textit{Absent}$ (missing class). The edges are $\textit{Flu} \to \textit{Fever}$, $\textit{Flu} \to \textit{Cough}$, $\textit{Allergy} \to \textit{Cough}$, and $\textit{Fever} \to \textit{Absent}$.

| Node | Parents | Probability of being true |
| --- | --- | --- |
| $\textit{Flu}$ | none | 0.1 |
| $\textit{Allergy}$ | none | 0.2 |
| $\textit{Fever}$ | $\textit{Flu}$ | 0.8 if $\textit{Flu}$ is true, 0.1 if it is false |
| $\textit{Cough}$ | $\textit{Flu}$, $\textit{Allergy}$ | (T, T) 0.9, (T, F) 0.65, (F, T) 0.6, (F, F) 0.1 |
| $\textit{Absent}$ | $\textit{Fever}$ | 0.7 if $\textit{Fever}$ is true, 0.05 if it is false |

10 numbers define the whole joint table of 31 entries. They agree with Chapter 7: $P(\textit{cough} \mid \textit{flu}) = 0.2 \times 0.9 + 0.8 \times 0.65 = 0.7$.

## 9.2 Semantics

The meaning of a Bayesian network: every entry of the full joint distribution is the product of one number from each CPT.

$$
P(x_1, \ldots, x_n) = \prod_{i=1}^{n} P(x_i \mid \textit{parents}(X_i))
$$

Example: $P(\textit{flu}, \neg \textit{allergy}, \textit{fever}, \textit{cough}, \textit{absent}) = 0.1 \times 0.8 \times 0.8 \times 0.65 \times 0.7 = 0.029$.

The product rule always allows the **chain rule** $P(x_1, \ldots, x_n) = P(x_1)\, P(x_2 \mid x_1) \cdots P(x_n \mid x_1, \ldots, x_{n-1})$. The network claims that in each factor only the parents matter. Each missing edge is a statement of conditional independence.

### Compactness

| | Full joint distribution | Bayesian network |
| --- | --- | --- |
| $n$ Boolean variables, at most $k$ parents | $2^n - 1$ | at most $n \cdot 2^k$ |
| The diagnosis network ($n = 5$) | 31 | $1 + 1 + 2 + 4 + 2 = 10$ |
| $n = 30$, $k = 5$ | about $10^9$ | at most 960 |

As long as the number of parents stays small, the size grows linearly with the number of variables. Compactness comes from the missing edges. Fewer numbers also mean that the numbers can be obtained from data or from an expert.

::: info Exercise · Reading a network
Use the diagnosis network.

1. Compute the probability that all five variables are false.
2. Compute $P(\neg \textit{flu}, \textit{allergy}, \neg \textit{fever}, \textit{cough}, \neg \textit{absent})$.
3. If we add a node $\textit{Tired}$ with the parents $\textit{Fever}$ and $\textit{Cough}$, how many more numbers does the network need? How many entries does the full joint table have then?
4. According to this network, does an allergy influence the fever directly?
:::

::: details Solution
1. $0.9 \times 0.8 \times 0.9 \times 0.9 \times 0.95 = 0.554$
2. $0.9 \times 0.2 \times 0.9 \times 0.6 \times 0.95 = 0.092$
3. With 2 Boolean parents, 4 more numbers (14 in total). The full joint table grows from 31 to $2^6 - 1 = 63$ entries.
4. No. There is no edge from $\textit{Allergy}$ to $\textit{Fever}$, and the only parent of $\textit{Fever}$ is $\textit{Flu}$. The two have no common cause either, so they are even fully independent.
:::

## 9.3 Structure

### Constructing a network

1. Choose an order of the variables $X_1, \ldots, X_n$.
2. For each $X_i$, choose as parents a minimal set of earlier variables such that the other earlier variables no longer matter.
3. Write the CPT of $X_i$.

Every order gives a network that represents the same joint distribution, but the order decides how compact it is. With **causes before effects** we get the network with 4 edges and 10 numbers. With effects first ($\textit{Absent}$, $\textit{Cough}$, $\textit{Fever}$, $\textit{Allergy}$, $\textit{Flu}$) more edges are needed, and so are numbers that are unnatural to give, such as $P(\textit{cough} \mid \textit{absent})$.

### Conditional independence

A node is conditionally independent of all its non-descendants given its parents. There are three basic patterns.

| Pattern | Example | Property |
| --- | --- | --- |
| Chain | Flu → Fever → Absent | Once the fever is known, the flu tells us nothing more about the absence |
| Common cause | Fever ← Flu → Cough | Fever and cough are dependent, but independent given the flu |
| Common effect | Flu → Cough ← Allergy | Flu and allergy are independent, but dependent once the cough is observed |

The last pattern is **explaining away**. If we learn that a coughing student has the flu, the cough is already explained, so an allergy becomes less likely: $P(\textit{allergy}) = 0.20$, $P(\textit{allergy} \mid \textit{cough}) = 0.50$, $P(\textit{allergy} \mid \textit{cough}, \textit{flu}) = 0.26$.

The **Markov blanket** of a node is its parents, its children, and the other parents of its children. Given the blanket, the node is independent of everything else in the network. The playground of the slides lets you check these properties by giving evidence to the nodes.

::: tip Lab · A Bayesian network in Python
The lab writes the diagnosis network as dictionaries and computes a joint probability as the product of one factor per node. It answers queries by summing over all 32 worlds and checks explaining away and the conditional independence along the chain.
:::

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

## 9.4 Exact Inference

The basic task is to compute the posterior distribution of a **query variable** $X$, given observed values $\mathbf{e}$ of the **evidence variables**. All other variables are **hidden variables** $\mathbf{Y}$, and we must sum over all of their values.

$$
\mathbf{P}(X \mid \mathbf{e}) = \alpha\, \mathbf{P}(X, \mathbf{e}) = \alpha \sum_{\mathbf{y}} \mathbf{P}(X, \mathbf{e}, \mathbf{y})
$$

Every term of the sum is one entry of the full joint distribution, which the network gives as a product. The same network answers diagnostic queries ($\mathbf{P}(\textit{Flu} \mid \textit{absent})$), causal queries ($\mathbf{P}(\textit{Absent} \mid \textit{flu})$), and queries between causes ($\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$).

### Inference by enumeration

For the query $\mathbf{P}(\textit{Flu} \mid \textit{cough})$ the hidden variables are $a$ (allergy), $v$ (fever), and $s$ (absent). Moving each factor out of the sums that do not involve it gives

$$
P(\textit{flu} \mid \textit{cough}) = \alpha\, P(\textit{flu}) \sum_{a} P(a)\, P(\textit{cough} \mid \textit{flu}, a) \sum_{v} P(v \mid \textit{flu}) \sum_{s} P(s \mid v)
$$

The sums over $s$ and $v$ are sums of a whole distribution, so each equals 1. $\textit{Fever}$ and $\textit{Absent}$ are neither ancestors of the query nor of the evidence, so they are irrelevant to this query.

| $\textit{Flu}$ | Prior | Sum over $\textit{Allergy}$ | Product |
| --- | --- | --- | --- |
| true | 0.1 | $0.2 \times 0.9 + 0.8 \times 0.65 = 0.70$ | 0.07 |
| false | 0.9 | $0.2 \times 0.6 + 0.8 \times 0.1 = 0.20$ | 0.18 |

Normalizing gives $\mathbf{P}(\textit{Flu} \mid \textit{cough}) = \alpha \langle 0.07, 0.18 \rangle = \langle 0.28, 0.72 \rangle$.

### The cost of exact inference

- Enumeration needs linear memory, but its time is $O(2^n)$ in the worst case.
- **Variable elimination** removes the repetition: it computes each inner sum once, stores it as a table, and reuses it.
- In a **polytree** (a network with at most one undirected path between any two nodes), exact inference takes time linear in the size of the network. The diagnosis network is a polytree.
- In general, exact inference in Bayesian networks is NP-hard.

::: info Exercise · Enumeration by hand
1. Compute $\mathbf{P}(\textit{Allergy} \mid \textit{cough})$ by enumeration. Which hidden variable must be summed out?
2. Compute $\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$.
3. Compare $P(\textit{allergy})$, $P(\textit{allergy} \mid \textit{cough})$, and $P(\textit{allergy} \mid \textit{cough}, \textit{flu})$, and explain why the third value is smaller than the second.
:::

::: details Solution
1. Sum out $\textit{Flu}$. True: $0.2 \times (0.1 \times 0.9 + 0.9 \times 0.6) = 0.2 \times 0.63 = 0.126$. False: $0.8 \times (0.1 \times 0.65 + 0.9 \times 0.1) = 0.8 \times 0.155 = 0.124$. $\mathbf{P}(\textit{Allergy} \mid \textit{cough}) = \alpha \langle 0.126, 0.124 \rangle = \langle 0.504, 0.496 \rangle$.
2. $\textit{Flu}$ is evidence, so no sum is needed. $\alpha \langle 0.2 \times 0.9,\; 0.8 \times 0.65 \rangle = \alpha \langle 0.18, 0.52 \rangle = \langle 0.257, 0.743 \rangle$.
3. $0.20 \to 0.50 \to 0.26$. The cough is evidence for an allergy, but the flu already explains the cough, so the cough no longer supports the allergy as strongly.
:::

## 9.5 Approximate Inference by Sampling

For large, densely connected networks we give up exact answers, generate many random worlds from the network, and count.

### Direct sampling

**Direct sampling** goes through the nodes in an order in which parents come before children and samples each variable from its CPT row for the values that its parents already have. Each world appears with exactly its joint probability. The fraction of samples in which an event occurs is an estimate of its probability, and it converges to the true value as the number of samples $N$ grows (the error shrinks like $1 / \sqrt{N}$).

### Rejection sampling

**Rejection sampling** generates samples by direct sampling, rejects every sample that does not match the evidence, and estimates $P(X \mid \mathbf{e})$ by the fraction of the remaining samples in which $X$ is true.

- Example: estimating $P(\textit{flu} \mid \textit{absent})$ with 1,000 samples. Because $P(\textit{absent}) = 0.16$, about 160 samples remain, and about 57 of them have the flu. The estimate is about 0.36, and the true value is 0.355.
- The fraction of samples kept is $P(\mathbf{e})$. With the evidence $\textit{absent} \land \textit{cough}$ only 6% remain. With more evidence variables it usually shrinks exponentially.

### Likelihood weighting

**Likelihood weighting** fixes the evidence variables to their observed values and samples only the other variables. Each sample gets a **weight**: the product of the probabilities of the evidence values, given their parents in that sample.

Example: evidence $\textit{cough}$ and $\textit{absent}$.

| Variable | Action | Result |
| --- | --- | --- |
| $\textit{Flu}$ | sample from $P(\textit{flu}) = 0.1$ | false |
| $\textit{Allergy}$ | sample from $P(\textit{allergy}) = 0.2$ | true |
| $\textit{Fever}$ | sample from $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$ | false |
| $\textit{Cough}$ | evidence: $w \leftarrow w \times P(\textit{cough} \mid \neg \textit{flu}, \textit{allergy})$ | $w = 0.6$ |
| $\textit{Absent}$ | evidence: $w \leftarrow w \times P(\textit{absent} \mid \neg \textit{fever})$ | $w = 0.6 \times 0.05 = 0.03$ |

The estimate uses weights in place of counts: $P(X \mid \mathbf{e}) \approx$ (total weight of the samples with $X$ true) / (total weight of all samples). No sample is rejected, so it is more efficient than rejection sampling, but when the evidence is at the bottom of the network many samples get tiny weights.

::: tip Lab · Sampling in Python
The lab implements direct sampling, rejection sampling, and likelihood weighting and estimates $P(\textit{flu} \mid \textit{cough}, \textit{absent})$. It compares the estimates with the exact value 0.658 for growing numbers of samples and shows how many samples rejection sampling keeps.
:::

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

## Summary

- A Bayesian network is a directed acyclic graph of random variables, and each node has a conditional probability table given its parents.
- The network defines the full joint distribution as $P(x_1, \ldots, x_n) = \prod_i P(x_i \mid \textit{parents}(X_i))$, and with few parents the number of parameters is linear in the number of variables.
- An order with causes before effects gives a compact network. Observing a common effect makes its causes dependent (explaining away).
- Inference computes $\mathbf{P}(X \mid \mathbf{e})$ by summing the joint distribution over the hidden variables. Enumeration takes exponential time in the worst case, and polytrees allow inference in linear time.
- Direct sampling generates worlds from the network, rejection sampling keeps only the samples that match the evidence, and likelihood weighting fixes the evidence and weights the samples.
