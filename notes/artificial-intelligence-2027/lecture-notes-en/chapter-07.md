# 7 · Knowledge Representation, Planning, and Uncertainty

> 🌐 [한국어판](../lecture-notes/chapter-07) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-7/) · Textbook Sections 10.1–10.2 and 11.1–11.2, and Sections 12.1–12.6

> The content of a knowledge base is organized by categories and their relations, and when actions are described by preconditions and effects, one planner can solve any problem. When the world cannot be known for certain, degrees of belief are expressed as probabilities, and Bayes' rule infers causes from evidence.

## 7.1 Knowledge Representation

Chapters 5 and 6 gave us languages and inference methods. The remaining question is what content to put into the knowledge base.

- **Ontological engineering** decides how to represent general concepts that appear everywhere: categories of objects, substances and measures, events and time, beliefs of other agents.
- An **ontology** fixes the vocabulary of a domain: its categories, relations, and the rules that connect them. An **upper ontology** is a framework of the most general concepts.
- Knowledge bases written by different people can be combined only if they share an ontology. Knowledge graphs of search engines, medical terminologies, and product catalogs are large ontologies.

### Categories and objects

Much reasoning happens at the level of **categories**. We see one object, recognize its category, and use what we know about the category.

| Content | Sentence of first-order logic |
| --- | --- |
| Membership | $\textit{Mina} \in \textit{Students}$ |
| Subcategory | $\textit{Students} \subset \textit{Persons}$ |
| A property of all members | $\forall x\; x \in \textit{Students} \Rightarrow \textit{HasStudentID}(x)$ |

- **Inheritance**: a member of a subcategory is a member of the category, so it has the properties of the category.
- Subcategory relations organize categories into a **taxonomy**.
- Relations between categories: **disjoint** (no common members), **exhaustive decomposition** (together they cover the category), **partition** (both).

### Semantic networks and defaults

A **semantic network** draws categories and objects as nodes and relations as links. Inheritance means following the links upwards. Example: Animals ⊃ Birds ⊃ Parrots, Penguins. Birds carry "can fly: yes", Penguins carry "can fly: no", Polly is a parrot, and Pip is a penguin.

- "Can Polly fly?" Going up from Polly to Parrots to Birds finds "yes".
- "Can Pip fly?" The search finds "no" at Penguins first. The value of the more specific category overrides the **default** of the general one.
- In first-order logic this is hard. $\forall x\; x \in \textit{Birds} \Rightarrow \textit{CanFly}(x)$ together with "penguins cannot fly" is a contradiction. Logic is **monotonic**: adding a sentence never removes something that was entailed.
- Defaults with exceptions need **nonmonotonic reasoning**. Another way is to say "most birds fly" with a probability.

## 7.2 Classical Planning

**Planning** finds a sequence of actions that leads from the initial state to a goal. For the search agents of Chapter 2, states were black boxes, so a person had to write a successor function and a heuristic for every problem.

**Classical planning** uses a factored representation. A state is described by facts, and actions are described by what they require and what they change. One planner then solves every problem written in this language (PDDL). The environment is assumed to be fully observable, deterministic, static, and to have a single agent.

- A **state** is a conjunction of ground atomic **fluents** (facts that can change over time). By the **closed-world assumption**, every fluent that is not mentioned is false.
- A **goal** is a conjunction of literals that must hold.

### Action schemas

An **action schema** describes a whole family of actions with variables. It has a **precondition** and an **effect**.

| Action | Precondition | Effect |
| --- | --- | --- |
| $\textit{Move}(a, b)$ | $\textit{At}(\textit{Robot}, a) \land \textit{Adjacent}(a, b)$ | $\neg \textit{At}(\textit{Robot}, a) \land \textit{At}(\textit{Robot}, b)$ |
| $\textit{Pick}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{In}(p, r) \land \textit{HandEmpty}$ | $\neg \textit{In}(p, r) \land \neg \textit{HandEmpty} \land \textit{Holding}(p)$ |
| $\textit{Drop}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{Holding}(p)$ | $\textit{In}(p, r) \land \textit{HandEmpty} \land \neg \textit{Holding}(p)$ |

A ground action is **applicable** in a state $s$ if $s$ contains every positive literal of its precondition. The positive literals of the effect are the **add list**, and the negated ones are the **delete list**.

$$
\text{RESULT}(s, a) = (s - \text{DEL}(a)) \cup \text{ADD}(a)
$$

Everything that the effect does not mention stays as it was. The schema does not have to list what does not change.

### Example: a delivery robot

Three rooms lie in a row (Lab – Hall – Office). The robot carries one package at a time.

- Initial state: $\textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{HandEmpty} \land \textit{In}(P_1, \textit{Office}) \land \textit{In}(P_2, \textit{Lab})$
- Goal: $\textit{In}(P_1, \textit{Lab}) \land \textit{In}(P_2, \textit{Office})$

A **plan** is a sequence of actions that can be applied one after another from the initial state and ends in a state that satisfies the goal. The shortest plan has 9 actions: $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Pick}(P_2, \textit{Lab})$, $\textit{Move}(\textit{Lab}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Office})$, $\textit{Drop}(P_2, \textit{Office})$, $\textit{Pick}(P_1, \textit{Office})$, $\textit{Move}(\textit{Office}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Drop}(P_1, \textit{Lab})$.

::: info Exercise · Applying actions
Use the initial state $s_0$ of the delivery domain.

1. Which ground actions are applicable in $s_0$?
2. Apply $\textit{Move}(\textit{Hall}, \textit{Lab})$ and then $\textit{Pick}(P_2, \textit{Lab})$. Write down the add list and the delete list of each action and the resulting state $s_2$.
3. Is $\textit{Pick}(P_1, \textit{Office})$ applicable in $s_2$?
4. If the robot could carry both packages at once, how would the schemas change? Does the shortest plan become shorter?
:::

::: details Solution
1. Only $\textit{Move}(\textit{Hall}, \textit{Lab})$ and $\textit{Move}(\textit{Hall}, \textit{Office})$.
2. Move: delete $\textit{At}(\textit{Robot}, \textit{Hall})$, add $\textit{At}(\textit{Robot}, \textit{Lab})$. Pick: delete $\textit{In}(P_2, \textit{Lab})$ and $\textit{HandEmpty}$, add $\textit{Holding}(P_2)$. The result is $s_2 = \textit{At}(\textit{Robot}, \textit{Lab}) \land \textit{Holding}(P_2) \land \textit{In}(P_1, \textit{Office})$.
3. No. $\textit{At}(\textit{Robot}, \textit{Office})$ and $\textit{HandEmpty}$ do not hold.
4. Remove $\textit{HandEmpty}$ from the precondition of $\textit{Pick}$ and from the effects of $\textit{Pick}$ and $\textit{Drop}$. The shortest plan still has 9 actions. Each package needs one pick and one drop (4 actions), and the robot must go to one end, then to the other end, and back ($1 + 2 + 2 = 5$ moves). Each package travels in the opposite direction, so carrying both at once saves nothing.
:::

## 7.3 Planning as Search

A planning problem defines a search problem. The actions are the ground actions whose preconditions hold in the state, the result deletes the delete list and adds the add list, and the goal test asks whether the state contains every literal of the goal.

- **Forward search** (progression) starts at the initial state and applies actions until a goal state appears. Its difficulties: many applicable actions are irrelevant to the goal, and with $n$ fluents there can be $2^n$ states.
- **Backward search** (regression) starts from the goal and asks which action could have been the last step. Only **relevant** actions are considered: actions that add a literal of the goal and delete none. Regressing the goal $g$ through an action $a$ gives $g' = (g - \text{ADD}(a)) \cup \text{PRECOND}(a)$.
- Because states and actions have a known structure, a heuristic can be derived automatically from the problem description. As in Chapter 2, we solve a **relaxed problem**.
  - **Ignore preconditions**: every action is always applicable. The estimate is roughly the number of unsatisfied goals.
  - **Ignore delete lists**: nothing ever becomes false, so progress is never undone.

States expanded in the delivery problem (measured with the playground of the slides). All three find a 9-step plan, and 45 states are reachable.

| Search | Breadth-first | A\* with the number of unsatisfied goals | A\* with pick, carry, and drop costs |
| --- | --- | --- | --- |
| States expanded | 37 | 34 | 18 |

::: tip Lab · A planner in Python
The lab writes the actions of the delivery domain with add lists and delete lists and finds a plan by forward breadth-first search. Changing only the goal lets the same planner solve another problem.
:::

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

## 7.4 Acting under Uncertainty

Real agents rarely know the whole truth. The environment is partially observable, sensors are noisy, and the outcomes of actions are not certain. If we try to write a rule for medical diagnosis in logic, $\textit{Fever} \Rightarrow \textit{Flu}$ is wrong (a fever has many causes), and $\textit{Flu} \Rightarrow \textit{Fever}$ is wrong too (not every patient with the flu has a fever).

Logic fails for three reasons.

- **Laziness**: listing all conditions and exceptions is too much work.
- **Theoretical ignorance**: there is no complete theory of the domain.
- **Practical ignorance**: even with all rules, not every test can be run on this patient.

The agent can have only a **degree of belief**, and probability theory is the tool for it.

### Probability and utility

Beliefs alone do not decide what to do. Example: how early should you leave home for the midterm exam? Assume a **utility** of 100 for arriving on time, −500 for missing the exam, and −0.2 for every minute spent early.

| Plan | Probability of arriving on time | Expected utility |
| --- | --- | --- |
| Leave 30 minutes before | 0.70 | $0.70 \times 100 + 0.30 \times (-500) - 6 = -86$ |
| Leave 60 minutes before | 0.95 | $0.95 \times 100 + 0.05 \times (-500) - 12 = 58$ |
| Leave 120 minutes before | 0.999 | $0.999 \times 100 + 0.001 \times (-500) - 24 = 75.4$ |
| Leave 240 minutes before | 0.9999 | $0.9999 \times 100 + 0.0001 \times (-500) - 48 = 51.9$ |

The plan with the highest probability of success is not the best one. **Decision theory = probability theory + utility theory**, and a rational agent chooses the action with the **maximum expected utility** (MEU).

## 7.5 Probability

- A **possible world** $\omega$ is one complete description of how things are. Each world has a probability between 0 and 1, and the probabilities sum to 1.
- An **event** is a set of worlds, described by a proposition, and its probability is the sum over its worlds. So $P(\neg a) = 1 - P(a)$ and $P(a \lor b) = P(a) + P(b) - P(a \land b)$.
- A **random variable** has a domain of values. We write $\textit{flu}$ for $\textit{Flu} = \textit{true}$ and $\neg \textit{flu}$ for $\textit{Flu} = \textit{false}$.
- A **prior probability** is the belief without any other information, and a **conditional probability** is the belief given evidence.

$$
P(a \mid b) = \frac{P(a \land b)}{P(b)}, \qquad P(a \land b) = P(a \mid b)\, P(b) \quad \text{(product rule)}
$$

- $\mathbf{P}(X)$ in bold is the whole **distribution**: the probabilities of all values of $X$.

### Inference with the full joint distribution

The **full joint distribution** gives a probability to every combination of values of all variables.

| | $\textit{fever}$, $\textit{cough}$ | $\textit{fever}$, $\neg \textit{cough}$ | $\neg \textit{fever}$, $\textit{cough}$ | $\neg \textit{fever}$, $\neg \textit{cough}$ |
| --- | --- | --- | --- | --- |
| $\textit{flu}$ | 0.056 | 0.024 | 0.014 | 0.006 |
| $\neg \textit{flu}$ | 0.018 | 0.072 | 0.162 | 0.648 |

- **Marginalization**: sum out all other variables. $P(\textit{fever}) = 0.056 + 0.024 + 0.018 + 0.072 = 0.17$.
- Conditional probabilities: keep only the cells that agree with the evidence and take the fraction among them.

$$
P(\textit{flu} \mid \textit{fever}) = \frac{P(\textit{flu} \land \textit{fever})}{P(\textit{fever})} = \frac{0.056 + 0.024}{0.17} = 0.47
$$

- **Normalization**: the denominator is the same for both values of $\textit{Flu}$, so compute the numerators and scale them to sum to 1. $\mathbf{P}(\textit{Flu} \mid \textit{fever}) = \alpha \langle 0.08, 0.09 \rangle = \langle 0.47, 0.53 \rangle$.
- With $n$ Boolean variables the table needs $2^n$ entries.

::: info Exercise · Inference with a joint table
Use the full joint distribution above.

1. Compute $P(\textit{flu})$ and $P(\textit{cough})$.
2. Compute $P(\textit{flu} \lor \textit{fever})$.
3. Compute $P(\textit{flu} \mid \textit{fever} \land \textit{cough})$.
4. Compute $P(\textit{flu} \mid \textit{fever} \land \neg \textit{cough})$. Is the absence of a cough evidence too?
:::

::: details Solution
1. $P(\textit{flu}) = 0.056 + 0.024 + 0.014 + 0.006 = 0.10$ and $P(\textit{cough}) = 0.056 + 0.014 + 0.018 + 0.162 = 0.25$.
2. $P(\textit{flu}) + P(\textit{fever}) - P(\textit{flu} \land \textit{fever}) = 0.10 + 0.17 - 0.08 = 0.19$.
3. $0.056 / (0.056 + 0.018) = 0.76$. A second symptom raises the belief from 0.47 to 0.76.
4. $0.024 / (0.024 + 0.072) = 0.25$. A missing symptom is evidence against the flu: the belief drops from 0.47 to 0.25. Unlike logic, probabilistic reasoning is nonmonotonic, so new evidence can lower a belief.
:::

### Independence

Two variables are **independent** if knowing one tells us nothing about the other.

$$
P(a \mid b) = P(a) \qquad\text{or}\qquad P(a \land b) = P(a)\, P(b)
$$

- Adding $\textit{Weather}$ with 4 values to the table would give 32 entries. But the weather does not depend on the patient's flu, so two tables with 8 and 4 entries are enough. For $n$ independent coin flips, $n$ numbers replace $2^n$.
- Independence is knowledge about the domain.
- $\textit{Fever}$ and $\textit{Cough}$ are not independent. $P(\textit{fever} \land \textit{cough}) = 0.074$, but $P(\textit{fever})\, P(\textit{cough}) = 0.17 \times 0.25 = 0.0425$. Both are caused by the flu, so seeing one makes the other more likely.

## 7.6 Bayes' Rule

Writing the product rule in two ways and dividing by $P(a)$ gives **Bayes' rule**.

$$
P(b \mid a) = \frac{P(a \mid b)\, P(b)}{P(a)} \qquad\qquad P(\textit{cause} \mid \textit{effect}) = \frac{P(\textit{effect} \mid \textit{cause})\, P(\textit{cause})}{P(\textit{effect})}
$$

We usually know the **causal** direction $P(\textit{effect} \mid \textit{cause})$, and what we need is the **diagnostic** direction $P(\textit{cause} \mid \textit{effect})$.

Example: a disease affects 1% of the population. A test detects it in 90% of the sick (sensitivity) and gives a false alarm for 5% of the healthy. The probability that a person with a positive test has the disease is

$$
P(d \mid +) = \frac{0.90 \times 0.01}{0.90 \times 0.01 + 0.05 \times 0.99} = \frac{0.009}{0.0585} = 0.154
$$

Among 10,000 people, 90 of the 100 sick test positive, but so do 495 of the 9,900 healthy. Ignoring the prior is a common mistake, known as base-rate neglect. The playground of the slides lets you change the three numbers.

::: info Exercise · Bayes' rule by hand
1. A spam filter flags 95% of all spam messages and 2% of all normal messages. 20% of the incoming mail is spam. What is the probability that a flagged message is spam?
2. The test above (sensitivity 90%, false alarms 5%) is used for a disease that affects 0.1% of the population. What is $P(d \mid +)$?
3. For the disease with a prior of 1%, the test is taken a second time and is positive again. Assume that the two results are independent given the true state. What is the probability of the disease?
4. Why are the answers to questions 1 and 2 so different?
:::

::: details Solution
1. $\dfrac{0.95 \times 0.2}{0.95 \times 0.2 + 0.02 \times 0.8} = \dfrac{0.19}{0.206} = 0.92$
2. $\dfrac{0.90 \times 0.001}{0.90 \times 0.001 + 0.05 \times 0.999} = \dfrac{0.0009}{0.05085} = 0.018$
3. The posterior 0.154 after the first test becomes the prior for the second. $\dfrac{0.90 \times 0.154}{0.90 \times 0.154 + 0.05 \times 0.846} = 0.77$. Beliefs are updated step by step as evidence arrives.
4. The prior is different: 20% of the mail is spam, but only 0.1% of the people have the disease. When the cause is rare, most positive results come from the many cases without the cause.
:::

### Conditional independence and naive Bayes

$\textit{Fever}$ and $\textit{Cough}$ are not independent, but once we know whether the patient has the flu, the cough tells us nothing more about the fever. They are **conditionally independent** given $\textit{Flu}$.

$$
P(\textit{fever} \land \textit{cough} \mid \textit{flu}) = P(\textit{fever} \mid \textit{flu})\, P(\textit{cough} \mid \textit{flu}) \qquad (0.56 = 0.8 \times 0.7)
$$

The whole joint table of 8 entries follows from 5 numbers: $P(\textit{flu}) = 0.1$, $P(\textit{fever} \mid \textit{flu}) = 0.8$, $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$, $P(\textit{cough} \mid \textit{flu}) = 0.7$, $P(\textit{cough} \mid \neg \textit{flu}) = 0.2$.

The **naive Bayes model** has one cause and several effects that are conditionally independent given the cause.

$$
\mathbf{P}(\textit{Cause} \mid e_1, \ldots, e_n) = \alpha\, \mathbf{P}(\textit{Cause}) \prod_{i} \mathbf{P}(e_i \mid \textit{Cause})
$$

- With $n$ Boolean effects it needs $2n + 1$ numbers instead of $2^{n+1}$.
- Checking with the table: $\mathbf{P}(\textit{Flu} \mid \textit{fever}, \textit{cough}) = \alpha \langle 0.1 \times 0.8 \times 0.7,\; 0.9 \times 0.1 \times 0.2 \rangle = \langle 0.76, 0.24 \rangle$.
- It is called "naive" because the effects are often not really independent given the cause. It works well anyway, for example for classifying text.

::: tip Lab · A naive Bayes spam filter
The lab estimates the conditional probabilities of words from 10 messages (with add-one smoothing) and computes the probability that a new message is spam: the prior of each class times the likelihood of every word, followed by normalization.
:::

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

## Summary

- Ontological engineering organizes the content of a knowledge base by categories and their relations. Members inherit the properties of their categories, and defaults with exceptions do not fit monotonic logic.
- Classical planning describes states as conjunctions of fluents and actions as schemas with preconditions and effects (add list and delete list).
- A planning problem is a search problem, and the factored representation gives domain-independent heuristics from relaxed problems.
- Under uncertainty an agent holds degrees of belief, and a rational agent maximizes expected utility.
- The full joint distribution answers every query by marginalization and normalization, but its size is exponential.
- Bayes' rule turns causal knowledge into diagnostic belief. The naive Bayes model uses conditional independence and needs a linear number of parameters.
