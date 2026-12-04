# 10 · Temporal Models and Decisions

> 🌐 [한국어판](../lecture-notes/chapter-10) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-10/) · Textbook Sections 14.1–14.3, 16.1–16.2, and 17.1–17.2

> A hidden state that changes over time is represented by a hidden Markov model, and a belief about the present is maintained by repeating prediction and update. A problem with stochastic outcomes and late rewards is represented by a Markov decision process, and value iteration solves the Bellman equation to find the best action in every state.

## 10.1 Time and Uncertainty

The networks of Chapter 9 described a static world. Many problems are dynamic: the state changes over time, and evidence arrives step by step. We divide time into discrete steps $t = 0, 1, 2, \ldots$ and use **state variables** $\mathbf{X}_t$ (hidden) and **evidence variables** $\mathbf{E}_t$ (observed) at each step.

Example: is a classmate tired today? The state $\textit{Tired}_t$ cannot be seen directly, and we observe only the evidence $\textit{Yawn}_t$ (does the classmate yawn in class?).

### Markov chains

- **Markov assumption**: the current state depends only on the previous state. $\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{0:t-1}) = \mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$.
- $\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$ is the **transition model**. In a **stationary** process the same transition model holds for every $t$.
- A sequence of states with these properties is a **Markov chain**.

| $\textit{Tired}_{t-1}$ | $P(\textit{tired}_t \mid \textit{Tired}_{t-1})$ |
| --- | --- |
| true | 0.7 |
| false | 0.2 |

Without evidence we can only predict. Starting from $P(\textit{tired}_0) = 0.3$ we get $P(\textit{tired}_1) = 0.7 \times 0.3 + 0.2 \times 0.7 = 0.35$, then 0.375 and 0.3875, converging to the **stationary distribution** $P(\textit{tired}) = 0.4$ (the solution of $p = 0.7p + 0.2(1 - p)$).

### Hidden Markov models

In a **hidden Markov model** (HMM) the state is hidden, and we see only evidence that depends on it. By the **sensor Markov assumption** the evidence depends only on the current state, and $\mathbf{P}(\mathbf{E}_t \mid \mathbf{X}_t)$ is the **sensor model**. In the example, $P(\textit{yawn} \mid \textit{tired}) = 0.8$ and $P(\textit{yawn} \mid \neg \textit{tired}) = 0.1$.

An HMM is a Bayesian network defined by the prior, the transition model, and the sensor model, and its joint distribution is a product.

$$
\mathbf{P}(\mathbf{X}_{0:t}, \mathbf{E}_{1:t}) = \mathbf{P}(\mathbf{X}_0) \prod_{i=1}^{t} \mathbf{P}(\mathbf{X}_i \mid \mathbf{X}_{i-1})\, \mathbf{P}(\mathbf{E}_i \mid \mathbf{X}_i)
$$

## 10.2 Filtering

| Task | Computes | Question in the example |
| --- | --- | --- |
| **Filtering** | $\mathbf{P}(\mathbf{X}_t \mid \mathbf{e}_{1:t})$ | Is the classmate tired today, given all yawns so far? |
| **Prediction** | $\mathbf{P}(\mathbf{X}_{t+k} \mid \mathbf{e}_{1:t})$, $k > 0$ | Will the classmate be tired in three days? |
| **Smoothing** | $\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t})$, $k < t$ | Was the classmate tired last Monday, given what we saw since? |
| **Most likely explanation** | $\arg\max_{\mathbf{x}_{1:t}} P(\mathbf{x}_{1:t} \mid \mathbf{e}_{1:t})$ | Which sequence explains the yawns best? |

Filtering gives a **belief state** about the present, and it can be computed recursively (the **forward algorithm**).

$$
\mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{e}_{1:t+1}) = \alpha\, \mathbf{P}(\mathbf{e}_{t+1} \mid \mathbf{X}_{t+1}) \sum_{\mathbf{x}_t} \mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{x}_t)\, P(\mathbf{x}_t \mid \mathbf{e}_{1:t})
$$

- **Predict**: push the current belief through the transition model.
- **Update**: multiply by the sensor model for the evidence that arrived, and normalize.

With a yawn on day 1: predict $P(\textit{tired}_1) = 0.35$, update $\alpha \langle 0.8 \times 0.35,\; 0.1 \times 0.65 \rangle = \alpha \langle 0.28, 0.065 \rangle = \langle 0.812, 0.188 \rangle$. The cost per step is constant, however long the sequence is.

::: info Exercise · Filtering by hand
After day 1 (a yawn) the belief is $P(\textit{tired}_1 \mid \textit{yawn}_1) = 0.812$.

1. On day 2 the classmate yawns again. Compute $P(\textit{tired}_2 \mid \textit{yawn}_1, \textit{yawn}_2)$.
2. If there is no yawn on day 2 instead, what is $P(\textit{tired}_2 \mid \textit{yawn}_1, \neg \textit{yawn}_2)$?
3. After two yawns, nothing is observed on day 3. What is $P(\textit{tired}_3 \mid \textit{yawn}_1, \textit{yawn}_2)$?
4. Which is stronger evidence: a yawn, or the absence of a yawn?
:::

::: details Solution
Predict first: $0.7 \times 0.812 + 0.2 \times 0.188 = 0.606$.

1. $\alpha \langle 0.8 \times 0.606,\; 0.1 \times 0.394 \rangle = \alpha \langle 0.485, 0.039 \rangle = \langle 0.925, 0.075 \rangle$
2. $\alpha \langle 0.2 \times 0.606,\; 0.9 \times 0.394 \rangle = \alpha \langle 0.121, 0.355 \rangle = \langle 0.255, 0.745 \rangle$
3. No evidence means prediction only: $0.7 \times 0.925 + 0.2 \times 0.075 = 0.662$. The belief drifts back towards the stationary value 0.4.
4. A yawn multiplies the odds by $0.8 / 0.1 = 8$ in favor of tired, and no yawn multiplies them by $0.9 / 0.2 = 4.5$ in favor of rested. The yawn is the stronger evidence.
:::

## 10.3 Prediction, Smoothing, and the Most Likely Sequence

- **Prediction** is filtering without the update step. After two yawns it gives 0.925, 0.662, 0.531, 0.466, converging to 0.4.
- **Smoothing** estimates a past state with evidence from both sides. It multiplies the forward message (the filtered belief) by a backward message that is computed by a recursion from $t$ back to $k$ (the **forward–backward algorithm**).

$$
\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t}) = \alpha\, \mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:k})\, \mathbf{P}(\mathbf{e}_{k+1:t} \mid \mathbf{X}_k)
$$

- The **Viterbi algorithm** finds the most likely sequence of states. It is the forward algorithm with max in place of sum. For every state it keeps the probability of the best path that ends there and the previous state of that path, and at the end it follows the pointers backwards.

$$
m_{t+1}(\mathbf{x}_{t+1}) = P(\mathbf{e}_{t+1} \mid \mathbf{x}_{t+1}) \max_{\mathbf{x}_t} P(\mathbf{x}_{t+1} \mid \mathbf{x}_t)\, m_t(\mathbf{x}_t)
$$

Example: five days with yawn, yawn, no yawn, yawn, yawn.

| Day | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Filtered $P(\textit{tired})$ | 0.812 | 0.925 | 0.304 | 0.813 | 0.925 |
| Smoothed $P(\textit{tired})$ | 0.909 | 0.910 | 0.564 | 0.914 | 0.925 |
| Most likely sequence | tired | tired | tired | tired | tired |

On day 3 itself the filter said "probably rested", but with the days around it the best explanation is one tired week with one day without a yawn. The playground of the slides lets you change the evidence and compare the three results.

::: tip Lab · Filtering, smoothing, and Viterbi
The lab implements the forward algorithm, the forward–backward algorithm, and the Viterbi algorithm for the yawn model and applies them to five days of evidence.
:::

<PyRunner>

```python
prior = 0.3                                    # P(tired on day 0)
trans = {True: 0.7, False: 0.2}                # P(tired today | tired yesterday?)
sensor = {True: 0.8, False: 0.1}               # P(yawn | tired?)
def likelihood(yawn, tired):
    return sensor[tired] if yawn else 1 - sensor[tired]
def forward(belief, yawn):                     # one step of filtering: predict, update, normalize
    predicted = trans[True] * belief + trans[False] * (1 - belief)
    a, b = likelihood(yawn, True) * predicted, likelihood(yawn, False) * (1 - predicted)
    return a / (a + b)
def smooth(evidence):                          # forward-backward algorithm
    f, filtered = prior, []
    for yawn in evidence: f = forward(f, yawn); filtered.append(f)
    b, smoothed = (1.0, 1.0), [0.0] * len(evidence)          # backward message for (tired, rested)
    for k in range(len(evidence) - 1, -1, -1):
        a, c = filtered[k] * b[0], (1 - filtered[k]) * b[1]
        smoothed[k] = a / (a + c)
        lt, lr = likelihood(evidence[k], True) * b[0], likelihood(evidence[k], False) * b[1]
        b = (lt * trans[True] + lr * (1 - trans[True]), lt * trans[False] + lr * (1 - trans[False]))
    return filtered, smoothed
def viterbi(evidence):
    m, pointers = {True: prior, False: 1 - prior}, []
    step = lambda prev, cur: trans[prev] if cur else 1 - trans[prev]
    for yawn in evidence:
        best = {x: max((True, False), key=lambda p: m[p] * step(p, x)) for x in (True, False)}
        m = {x: likelihood(yawn, x) * m[best[x]] * step(best[x], x) for x in (True, False)}
        pointers.append(best)
    x = max(m, key=m.get); path = [x]
    for best in reversed(pointers[1:]): x = best[x]; path.append(x)
    return path[::-1]
evidence = [True, True, False, True, True]     # yawn, yawn, no yawn, yawn, yawn
filtered, smoothed = smooth(evidence)
print("filtered:", [round(p, 3) for p in filtered])
print("smoothed:", [round(p, 3) for p in smoothed])
print("most likely sequence:", ["tired" if x else "rested" for x in viterbi(evidence)])
```

</PyRunner>

## 10.4 Utility and Sequential Decisions

Facing uncertain outcomes, an agent chooses the action with the **maximum expected utility**: $EU(a) = \sum_{s'} P(\text{RESULT}(a) = s')\, U(s')$.

- The utility function comes from the agent's **preferences**. If the preferences between **lotteries** (outcomes with probabilities) obey consistency rules such as transitivity, a function $U$ exists such that the agent behaves as if it maximized expected utility.
- Utility is not money. Most people prefer a sure 500,000 won to a coin flip for 1,000,000 won (**risk aversion**).
- Utilities are defined only up to a positive linear transformation.

### Markov decision processes

Example: a robot in a 4 × 3 grid. Reaching (4,3) gives +1 and entering (2,3) gives −1, and both end the episode. (3,2) is a wall. The robot goes in the intended direction with probability 0.8 and slips to each side with probability 0.1. Bumping into a wall leaves it where it is.

A **Markov decision process** (MDP) consists of a set of states $S$, the actions of each state, a transition model $P(s' \mid s, a)$, and a reward function $R(s, a, s')$. In the example every transition from a nonterminal state has the reward −0.04.

- The solution of an MDP is a **policy** $\pi$, which gives an action $\pi(s)$ for every state. A fixed sequence of actions cannot solve the problem, because a slip puts the robot somewhere else.
- The utility of a sequence is the sum of **discounted** rewards, with a discount factor $0 \le \gamma \le 1$.

$$
U(s_0, a_0, s_1, \ldots) = R(s_0, a_0, s_1) + \gamma R(s_1, a_1, s_2) + \gamma^2 R(s_2, a_2, s_3) + \cdots
$$

- With $\gamma < 1$ and bounded rewards the sum is finite even for infinite sequences.
- The **utility of a state** $U(s)$ is the expected discounted sum of rewards when the agent starts in $s$ and acts optimally.

## 10.5 The Bellman Equation and Value Iteration

The utility of a state is tied to the utilities of its neighbors. This is the **Bellman equation**.

$$
U(s) = \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U(s') \big]
$$

Given the utilities, the optimal policy needs to look ahead only one step: $\pi^*(s) = \arg\max_{a} \sum_{s'} P(s' \mid s, a)\, [R(s, a, s') + \gamma\, U(s')]$.

The utilities and the optimal policy of the grid for $\gamma = 0.9$ and the reward −0.04:

| $y$ | $x = 1$ | $x = 2$ | $x = 3$ | $x = 4$ |
| --- | --- | --- | --- | --- |
| 3 | 0.035 ↓ | −1 | 0.829 → | +1 |
| 2 | 0.225 ↓ | 0.302 ↓ | wall | 0.829 ↑ |
| 1 | 0.302 → | 0.409 → | 0.535 → | 0.665 ↑ |

**Value iteration** starts with $U_0(s) = 0$ for all states and repeatedly applies the **Bellman update** to all states at once.

$$
U_{i+1}(s) \leftarrow \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U_i(s') \big]
$$

| Iteration | (3,3) | (4,2) | (3,1) | (1,1) |
| --- | --- | --- | --- | --- |
| 1 | −0.040 | −0.040 | −0.040 | −0.040 |
| 2 | 0.673 | 0.673 | −0.076 | −0.076 |
| 5 | 0.828 | 0.828 | 0.412 | −0.164 |
| 26 (converged) | 0.829 | 0.829 | 0.535 | 0.302 |

Information spreads outwards from the rewards, one step per iteration. With $\gamma < 1$ the update is a **contraction**, so value iteration always converges to the unique solution of the Bellman equations.

::: info Exercise · A Bellman update by hand
Use the utilities of the table above. The right neighbor of the state (1,3) is the −1 state, and there are walls above and to the left.

1. Compute the value $\sum_{s'} P(s' \mid s, a)\, [R + \gamma U(s')]$ of the action "down".
2. Compute the value of the action "up".
3. The value of "left" is 0.009 and that of "right" is −0.737. Which action is optimal, and what is $U(1,3)$?
4. Why is "left", towards a wall, better than "up"?
:::

::: details Solution
$R + \gamma U(s')$ for each outcome: moving to (1,2) gives $-0.04 + 0.9 \times 0.225 = 0.1625$, staying in (1,3) gives $-0.04 + 0.9 \times 0.035 = -0.0085$, and entering (2,3) gives $-0.04 + 0.9 \times (-1) = -0.94$.

1. $0.8 \times 0.1625 + 0.1 \times (-0.0085) + 0.1 \times (-0.94) = 0.035$
2. $0.9 \times (-0.0085) + 0.1 \times (-0.94) = -0.102$
3. The optimal action is down, and $U(1,3) = 0.035$.
4. Both mostly bump into a wall. But a slip from "up" can go into −1, whereas the slips from "left" go up (a wall) or down (a good square). "Left" has no risk of entering −1.
:::

### From utilities to a policy

The optimal policy depends on the balance between risk and reward.

| Reward per step | Policy in (1,3) | Behavior |
| --- | --- | --- |
| 0 | down, $U = 0.254$ | no hurry: take the long, safe way around |
| −0.04 | down, $U = 0.035$ | the same route, with lower utilities |
| −0.5 | right (into −1), $U = -1.53$ | life is so costly that ending at once is better |

- **Policy iteration** alternates policy evaluation (computing the utilities of the current policy, a set of linear equations) and policy improvement (choosing the best action with these utilities).
- Both algorithms need the model: the transition probabilities and the rewards. Without the model the agent must learn from experience, which is reinforcement learning (Chapter 13).

::: tip Lab · Value iteration in Python
The lab runs value iteration on the grid MDP and prints the utilities and the policy. It then changes the reward per step from −0.04 to −0.5 to show how the policy changes.
:::

<PyRunner>

```python
W, H, WALL = 4, 3, {(3, 2)}
TERMINAL = {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
def go(s, direction):                                     # deterministic move; bumping into a wall stays
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def q_value(s, a, U, reward, gamma, slip=0.1):            # sum over s' of P(s' | s, a) [R + gamma U(s')]
    outcomes = [(a, 1 - 2 * slip), (SIDES[a][0], slip), (SIDES[a][1], slip)]
    return sum(p * (reward + gamma * U[go(s, d)]) for d, p in outcomes)
def value_iteration(reward=-0.04, gamma=0.9, eps=1e-6):
    U, iterations = {s: 0.0 for s in states}, 0
    while True:
        best = lambda s: max(q_value(s, a, U, reward, gamma) for a in MOVE)       # the Bellman update
        new = {s: TERMINAL[s] if s in TERMINAL else best(s) for s in states}
        iterations += 1
        if max(abs(new[s] - U[s]) for s in states) < eps:
            return new, iterations
        U = new
def show(reward):
    U, n = value_iteration(reward)
    policy = {s: max(MOVE, key=lambda a: q_value(s, a, U, reward, 0.9)) for s in states if s not in TERMINAL}
    print(f"reward per step {reward}: converged after {n} iterations")
    for y in (3, 2, 1):
        cell = lambda x: f"{U[(x, y)]:6.3f} {policy.get((x, y), ''):5s}" if (x, y) in states else "   wall     "
        print("   " + " | ".join(cell(x) for x in range(1, W + 1)))
show(-0.04)
show(-0.5)
```

</PyRunner>

## Summary

- Temporal models use state and evidence variables at every time step, and the Markov assumption and a stationary transition model keep them finite.
- Filtering keeps a belief about the present by repeating predict and update. Smoothing improves estimates of the past with later evidence, and the Viterbi algorithm finds the most likely sequence of states.
- A rational agent maximizes expected utility. The solution of a Markov decision process is a policy: an action for every state.
- The Bellman equation ties the utility of a state to the utilities of its successors, and value iteration solves it by repeated updates.
- The optimal policy follows from the utilities by a one-step look-ahead, and it balances risk against reward.
