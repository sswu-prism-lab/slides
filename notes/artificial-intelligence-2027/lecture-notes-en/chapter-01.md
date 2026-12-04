# 1 · Introduction and Intelligent Agents

> 🌐 [한국어판](../lecture-notes/chapter-01) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-1/) · Textbook Chapters 1 and 2

> Artificial intelligence studies rational agents: systems that choose the action with the best expected outcome, given what they have perceived. This chapter explains where that view comes from and introduces the vocabulary for describing agents and environments.

## 1.1 What Is AI?

- Humans and other animals can learn, perceive, and reason. We call this ability **intelligence**, and the field that studies how to build machines with this ability is **artificial intelligence** (AI).
- Researchers have not agreed on a single goal. Two questions separate the approaches. Is the target human performance or an ideal standard called **rationality**? And do we care about the internal thought process or only about the external behavior?

| | Like humans | Rationally |
| --- | --- | --- |
| **Thinking** | Thinking humanly (cognitive modeling) | Thinking rationally (laws of thought) |
| **Acting** | Acting humanly (Turing test) | Acting rationally (rational agent) |

- **Acting humanly.** In the **Turing test**, a machine passes if a human who asks written questions cannot tell whether the answers come from a person or from a machine.
- **Thinking humanly.** Build a program whose reasoning steps match those of humans, and test it against experiments from psychology and brain imaging. This is **cognitive modeling**.
- **Thinking rationally.** Write knowledge in formal logic and derive correct conclusions. Probability extends this to uncertain knowledge.
- **Acting rationally.** A **rational agent** acts so as to achieve the best expected outcome. Correct inference is one useful tool, but not the only one.

This course follows the rational agent approach, as the textbook does. It is more general than the laws of thought, and it can be defined mathematically, which makes design and proof possible.

- The **standard model**: we give the machine an objective, and it finds the behavior that achieves it.
- Perfect rationality is not feasible in complex environments, because the computation takes too long. Real agents have **limited rationality**.
- The standard model assumes that the objective is fully and correctly specified. In practice this is hard, which leads to the **value alignment problem**: the objective we put into the machine must match what we actually want.

::: info Exercise · Four approaches
Decide which of the four approaches each system belongs to.

1. A chess engine that searches for the move with the best expected result
2. A chatbot built so that people cannot tell it apart from a human in a text conversation
3. A program that reproduces the response times and the errors of people in a memory experiment
4. A theorem prover that derives conclusions from axioms with logical inference rules
5. A self-driving car that chooses the route with the lowest expected travel time and risk
:::

::: details Solution
1. Acting rationally. Only the quality of the chosen move matters.
2. Acting humanly. The goal is behavior that looks human, which is the Turing test.
3. Thinking humanly. The program is judged by how well its internal process matches human data, including the mistakes.
4. Thinking rationally. It follows the laws of thought and does not act in an environment.
5. Acting rationally. It chooses the action with the best expected outcome under uncertainty.

One system can fit two cells. A chess engine trained to imitate human players would be closer to acting humanly.
:::

## 1.2 The Foundations of AI

AI is built on questions that other fields asked first.

| Field | Questions and tools it gave to AI |
| --- | --- |
| Philosophy | Can formal rules produce valid conclusions? How does knowledge lead to action? |
| Mathematics | What can be computed? How do we reason with uncertain information? Logic, probability, theory of computation |
| Economics | How should we decide to get the outcome we prefer? Utility theory, game theory, Markov decision processes |
| Neuroscience | How does the brain process information? The neuron inspired artificial neural networks |
| Psychology | How do humans and animals think and act? Cognitive psychology views the brain as an information-processing device |
| Computer engineering | How can we build an efficient computer? Fast hardware and software tools |
| Control theory | How can an artifact operate under its own control? Minimizing the error between the current state and the goal state |
| Linguistics | How does language relate to thought? Computational linguistics and natural language processing |

This course focuses on the parts from mathematics and computer science.

## 1.3 Turing Machines and Computability

Before asking whether a machine can think, we must ask what a machine can compute.

- In 1928 Hilbert asked the decision problem (**Entscheidungsproblem**): is there a mechanical procedure that decides whether any given mathematical statement is provable?
- To define "mechanical procedure", Turing introduced an abstract machine in 1936. A **Turing machine** has four parts.
  - A **tape** of cells, each holding one symbol, as long as needed
  - A **head** that reads and writes one cell at a time
  - A finite set of **states**
  - A **transition table**: (state, symbol read) → (symbol to write, direction, next state)
- The machine repeats one step: read, look up the table, write, move, change state. It stops when it reaches a halting state.

### Example: adding 1 to a binary number

The head starts on the leftmost digit. The blank symbol is written as `_`.

| State | Read | Write | Move | Next state |
| --- | --- | --- | --- | --- |
| right | 0 or 1 | same | R | right |
| right | _ | _ | L | carry |
| carry | 1 | 0 | L | carry |
| carry | 0 or _ | 1 | L | halt |

In state `right` the head moves to the end of the number. In state `carry` it turns trailing 1s into 0s and the first 0 into 1. For the input 1011 the tape becomes 1010, then 1000, then 1100, and the machine halts.

::: tip Lab · A Turing machine in Python
Write the transition table as a dictionary and a function that runs the machine step by step, then add 1 to binary numbers.
:::

<PyRunner>

```python
def run(tape, rules, state="right", blank="_", max_steps=200):
    tape = dict(enumerate(tape)); head = 0; steps = 0
    while state != "halt" and steps < max_steps:
        write, move, state = rules[(state, tape.get(head, blank))]
        tape[head] = write
        head += 1 if move == "R" else -1
        steps += 1
    cells = "".join(tape[i] for i in sorted(tape))
    return cells.strip(blank), steps

rules = {                                   # (state, read): (write, move, next)
    ("right", "0"): ("0", "R", "right"), ("right", "1"): ("1", "R", "right"),
    ("right", "_"): ("_", "L", "carry"), ("carry", "1"): ("0", "L", "carry"),
    ("carry", "0"): ("1", "L", "halt"),  ("carry", "_"): ("1", "L", "halt"),
}
for x in ["0", "1", "1011", "111"]:
    out, steps = run(x, rules)
    print(f"{x:>4} + 1 = {out:>4}   ({steps} steps)")
```

</PyRunner>

### The universal machine and the Church–Turing thesis

- A transition table is finite, so it can be written as a string of symbols and placed on a tape. The **universal Turing machine** reads the description of any machine $M$ and an input $x$ from its tape, and then simulates $M$ on $x$.
- One fixed machine can do the work of every other machine. The program has become data, which is the idea of the stored-program computer.
- The **Church–Turing thesis**: any function that can be computed by an effective procedure can be computed by a Turing machine. It is a thesis and not a theorem, because "effective procedure" is an informal notion.
- For AI this means that if intelligence is a kind of computation, a computer is in principle enough to realize it.

### The halting problem

The **halting problem**: given a program $P$ and an input $x$, decide whether $P$ eventually stops on $x$.

::: info Theorem
No program solves the halting problem for all $P$ and $x$.
:::

The proof is by contradiction.

1. Suppose a program $H(P, x)$ always answers "halts" or "loops" correctly.
2. Build a program $D(P)$: if $H(P, P)$ answers "halts", loop forever. Otherwise stop.
3. Run $D$ on itself. If $D(D)$ halts, then $H$ said "loops", so $D(D)$ does not halt. If $D(D)$ loops, then $H$ said "halts", so $D(D)$ halts.
4. Both cases are contradictions, so $H$ cannot exist.

This also answers Hilbert's question. There are two lessons for AI. Some problems are **undecidable**: no algorithm solves them, however fast the computer is. And in practice **tractability** matters more: many decidable problems need time that grows exponentially with the input size.

## 1.4 The History of AI

| Period | What happened |
| --- | --- |
| 1943–1956 The beginning | The artificial neuron model of McCulloch and Pitts (1943), Turing's "Computing Machinery and Intelligence" (1950), and the Dartmouth workshop (1956), which gave the field its name |
| 1952–1969 Early enthusiasm | The Logic Theorist and the General Problem Solver, Lisp (1958), the perceptron. Predictions of human-level machines within a decade or two |
| 1966–1973 A dose of reality | Early programs did not scale, because the number of cases to search grows exponentially. The ALPAC report (1966), the limits of the single-layer perceptron (1969), the Lighthill report (1973) |
| 1969–1986 Expert systems | The knowledge of human experts encoded as rules for a narrow domain. DENDRAL, MYCIN, R1 |
| Late 1980s The AI winter | Rules were hard to build and maintain, and the systems could not learn or handle uncertainty |
| 1986– The return of neural networks | Back-propagation made it possible to train networks with hidden layers |
| 1987– Probability and machine learning | Shared benchmarks and rigorous experiments. Hidden Markov models, Bayesian networks (Pearl, 1988) |
| 2001– Big data | Very large data sets made simple learning methods work much better |
| 2011– Deep learning | The ImageNet competition (2012), AlphaGo (2016), the Transformer (2017), large language models reaching the public (2022–) |

The items after 2017 in the last row are newer than the textbook, which was written in 2020. The history has cycles of optimism and disappointment, and the field moved from hand-written rules toward probability and learning from data.

## 1.5 The State of the Art, Risks and Benefits

- Today AI performs at a practical level in game playing (chess, Go, poker), planning and scheduling, robotic vehicles, diagnosis from medical images and protein structure prediction, machine translation and speech recognition, and image understanding. Most of these systems combine search, probabilistic models, and learning.
- Benefits: AI can take over repetitive and dangerous work and can speed up research in medicine, energy, and climate science.
- Risks that already exist: lethal autonomous weapons, surveillance and persuasion on a large scale, biased decision making, the impact on employment, errors in safety-critical applications, and the use of AI in cyberattacks.
- In the long term the question is how to keep control over systems that are more capable than humans. A machine that pursues a wrongly specified objective very well is dangerous.

## 1.6 Agents and Environments

- An **agent** is anything that perceives its **environment** through **sensors** and acts on it through **actuators**.
- A **percept** is what the agent senses at one moment, and the **percept sequence** is the complete history of everything it has perceived.
- The **agent function** maps any percept sequence to an action.

$$
f: \mathcal{P}^* \rightarrow \mathcal{A}
$$

- The agent function is an abstract mathematical description. The **agent program** is a concrete implementation of it, running on a physical system.

### The vacuum world

There are two squares, A and B, and each is either clean or dirty. The percept is the current location and whether it is dirty, and the actions are `Left`, `Right`, `Suck`, and `NoOp`. A simple agent function is "if the current square is dirty, suck; otherwise move to the other square".

| Percept sequence | Action |
| --- | --- |
| \[A, Clean\] | Right |
| \[A, Dirty\] | Suck |
| \[B, Clean\] | Left |
| \[B, Dirty\] | Suck |
| \[A, Clean\], \[A, Clean\] | Right |
| ... | ... |

To say whether this is a good agent, we must first decide what "good" means.

## 1.7 Rationality

- A **performance measure** evaluates the sequence of environment states that the agent's actions produce. Design it to measure what we actually want to happen in the environment, not how we think the agent should behave.
  - Example: "amount of dirt sucked" can be maximized by dumping the dirt and cleaning it again. "Number of clean squares at each time step" is better.
- What is rational at a given time depends on four things: the performance measure, the prior knowledge of the environment, the actions that can be performed, and the percept sequence to date.

::: info Definition of a rational agent
For each possible percept sequence, a rational agent selects an action that is expected to maximize its performance measure, given the percept sequence and its built-in knowledge.
:::

- Rationality is not **omniscience**. Rationality maximizes expected performance, and a rational choice can still turn out badly.
- A rational agent gathers information (looking both ways before crossing a road) and learns from what it perceives.
- An agent is **autonomous** to the extent that its behavior depends on its own experience and not only on the knowledge of its designer.

## 1.8 Task Environments

To design an agent, first specify its **task environment**. A task environment is described by **PEAS**: Performance measure, Environment, Actuators, Sensors.

| | Example: an automated taxi |
| --- | --- |
| Performance | Safe, fast, legal, comfortable trip; low cost |
| Environment | Roads, other traffic, pedestrians, weather, passengers |
| Actuators | Steering, accelerator, brake, signals, horn, display |
| Sensors | Cameras, radar, GPS, speedometer, odometer, engine sensors |

### Properties of task environments

| Property | Question |
| --- | --- |
| **Fully observable** / partially observable | Do the sensors give the complete state that is relevant to the choice of action? |
| **Single-agent** / multiagent | Are there other agents whose behavior depends on ours? |
| **Deterministic** / nondeterministic | Is the next state completely determined by the current state and the action? If the uncertainty is described with probabilities, the environment is stochastic |
| **Episodic** / sequential | Is each decision independent of the earlier ones? |
| **Static** / dynamic | Does the environment change while the agent is deciding? If only the score depends on time, it is semidynamic |
| **Discrete** / continuous | Are the state, time, percepts, and actions discrete? |
| **Known** / unknown | Does the agent know the rules of the environment? |

| Task environment | Observable | Agents | Deterministic | Episodic | Static | Discrete |
| --- | --- | --- | --- | --- | --- | --- |
| Crossword puzzle | Fully | Single | Deterministic | Sequential | Static | Discrete |
| Chess with a clock | Fully | Multi | Deterministic | Sequential | Semi | Discrete |
| Poker | Partially | Multi | Stochastic | Sequential | Static | Discrete |
| Taxi driving | Partially | Multi | Stochastic | Sequential | Dynamic | Continuous |
| Medical diagnosis | Partially | Single | Stochastic | Sequential | Dynamic | Continuous |

::: info Exercise · PEAS and properties
Consider a robot vacuum cleaner that cleans the floor of a real apartment.

1. Write its PEAS description.
2. Classify its task environment along the six properties.
3. Compare it with the two-square vacuum world. Which properties changed?
:::

::: details Solution
1. Performance: area cleaned, time and battery used, no collisions. Environment: rooms, furniture, carpets, dirt, people and pets. Actuators: wheels, brushes, suction motor. Sensors: bump sensor, cliff sensor, dirt sensor, camera or lidar, battery level.
2. Partially observable, single-agent, nondeterministic, sequential, dynamic, continuous.
3. The two-square world with a location sensor is deterministic, static, and discrete, and the agent needs no map. In the apartment the robot must estimate where it is and remember where it has cleaned.

Other answers are acceptable if the reasoning is consistent. For example, a pet that reacts to the robot makes the environment multiagent.
:::

## 1.9 The Structure of Agents

agent = **architecture** + **program**. The architecture is the computing device with its sensors and actuators, and the program takes the current percept and returns an action.

- A **table-driven agent** stores the whole agent function as a lookup table. With $|\mathcal{P}|$ possible percepts and a lifetime of $T$ steps, the table needs $\sum_{t=1}^{T}|\mathcal{P}|^{t}$ entries. Even for chess that is at least $10^{150}$, so it is impossible. The key challenge of AI is to produce rational behavior from a small program instead of a huge table.
- A **simple reflex agent** selects an action from the current percept only, using **condition–action rules**. It works correctly only if the environment is fully observable.
- A **model-based reflex agent** keeps an **internal state** that summarizes the percept history. To update it, the agent needs a **transition model** (how the world changes) and a **sensor model** (how the state of the world is reflected in the percepts).
- A **goal-based agent** has a description of the situations it wants to reach and asks "will this action achieve my goal?" Search and planning are the tools of this type.
- A **utility-based agent** has a **utility function** that scores how desirable each state is. Under uncertainty it maximizes expected utility.
- A **learning agent** consists of a performance element, a critic, a learning element, and a problem generator. It improves any of the types above with experience.

::: tip Lab · Reflex agent versus model-based agent
The agent earns 1 point for each clean square at each time step, and moving has a cost. Changing the probability that dirt comes back and the cost of a move changes which agent is better. The model-based agent stops when it believes that both squares are clean.
:::

<PyRunner>

```python
import random
def simulate(agent, p_dirt, move_cost, steps=1000, seed=0):
    rnd = random.Random(seed)
    dirty = {"A": True, "B": True}; loc = "A"; score = 0; memory = set()
    for _ in range(steps):
        action = agent(loc, dirty[loc], memory)
        if action == "Suck": dirty[loc] = False
        elif action != "NoOp": loc = "A" if action == "Left" else "B"; score -= move_cost
        score += sum(not d for d in dirty.values())   # +1 per clean square
        for s in dirty:                               # dirt may come back
            if rnd.random() < p_dirt: dirty[s] = True
    return score
def reflex(loc, is_dirty, memory):
    if is_dirty: return "Suck"
    return "Right" if loc == "A" else "Left"
def model_based(loc, is_dirty, memory):
    memory.add(loc)                                   # this square will be clean
    if is_dirty: return "Suck"
    if memory == {"A", "B"}: return "NoOp"            # believes both are clean
    return "Right" if loc == "A" else "Left"
print("p_dirt  move_cost   reflex  model-based")
for p, c in [(0.0, 1), (0.0, 0), (0.05, 1), (0.05, 0)]:
    print(f"{p:6.2f}  {c:9d}  {simulate(reflex, p, c):7d}  {simulate(model_based, p, c):11d}")
```

</PyRunner>

If dirt never comes back and moving has a cost, the model-based agent wins because it knows when to stop. If dirt comes back, its memory "both squares are clean" becomes wrong and the simple reflex agent wins. Which agent is rational depends on the environment and on the performance measure. You can run the same experiment in the playground of the slides.

## Summary

- AI can be defined in four ways, and this course takes the view of acting rationally.
- The Turing machine defines what computation is. A universal machine can run any program, but some problems, such as the halting problem, cannot be solved by any program.
- An agent perceives and acts in an environment. A rational agent maximizes the expected value of the performance measure, given what it has perceived so far.
- A task environment is specified by PEAS and classified by its properties.
- Agent programs are simple reflex, model-based reflex, goal-based, and utility-based, and all of them can become learning agents.
