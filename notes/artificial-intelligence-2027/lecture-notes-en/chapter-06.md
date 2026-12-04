# 6 · Logical Inference and First-Order Logic

> 🌐 [한국어판](../lecture-notes/chapter-06) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-6/) · Textbook Section 7.5, Sections 8.1–8.3 and 9.1–9.2

> A conclusion can be proved by applying inference rules to sentences, without enumerating models. Resolution is a rule that is complete on its own, and for definite clauses forward and backward chaining run in linear time. First-order logic introduces objects, relations, and quantifiers, so a rule that propositional logic must repeat for every square becomes one sentence.

## 6.1 Theorem Proving

Model checking enumerates all $2^n$ models, which is too slow when there are many symbols. **Theorem proving** applies rules of inference directly to the sentences of the knowledge base and builds a **proof** of $\alpha$, without looking at any model.

Two sentences are **logically equivalent**, $\alpha \equiv \beta$, if they are true in the same models.

| Equivalence | Name |
| --- | --- |
| $\neg(\neg \alpha) \equiv \alpha$ | double-negation elimination |
| $\alpha \Rightarrow \beta \equiv \neg \alpha \lor \beta$ | implication elimination |
| $\alpha \Rightarrow \beta \equiv \neg \beta \Rightarrow \neg \alpha$ | contraposition |
| $\alpha \Leftrightarrow \beta \equiv (\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)$ | biconditional elimination |
| $\neg(\alpha \land \beta) \equiv \neg \alpha \lor \neg \beta$, $\neg(\alpha \lor \beta) \equiv \neg \alpha \land \neg \beta$ | De Morgan |
| $\alpha \lor (\beta \land \gamma) \equiv (\alpha \lor \beta) \land (\alpha \lor \gamma)$ | distributivity |

- A sentence is **valid** if it is true in all models. Example: $P \lor \neg P$.
- A sentence is **satisfiable** if it is true in some model. Deciding satisfiability of a propositional sentence is the SAT problem, the first problem that was proved NP-complete.
- **Deduction theorem**: $\alpha \models \beta$ if and only if $\alpha \Rightarrow \beta$ is valid.
- **Proof by contradiction**: $\alpha \models \beta$ if and only if $\alpha \land \neg \beta$ is unsatisfiable. Resolution uses this form.

### Inference rules and proofs

An **inference rule** derives a new sentence from sentences of a given form. Every equivalence is also an inference rule, in both directions.

$$
\textbf{Modus Ponens: } \frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta} \qquad\qquad \textbf{And-Elimination: } \frac{\alpha \land \beta}{\alpha}
$$

Example: prove $\neg P_{2,1}$ from $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ and $R_4$: $\neg B_{1,1}$.

| Step | Sentence | Rule |
| --- | --- | --- |
| 1 | $(P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1}$ | biconditional elimination and And-Elimination on $R_2$ |
| 2 | $\neg B_{1,1} \Rightarrow \neg(P_{1,2} \lor P_{2,1})$ | contraposition of 1 |
| 3 | $\neg(P_{1,2} \lor P_{2,1})$ | Modus Ponens with 2 and $R_4$ |
| 4 | $\neg P_{1,2} \land \neg P_{2,1}$ | De Morgan on 3 |
| 5 | $\neg P_{2,1}$ | And-Elimination on 4 |

Finding a proof is a search problem: states are sets of sentences, actions are rule applications, and the goal is a state that contains $\alpha$. The proof used only 2 sentences of the KB, whereas model checking would enumerate all symbols, relevant or not.

## 6.2 Resolution

With Modus Ponens and And-Elimination alone, some entailed sentences cannot be proved. The single rule of **resolution** is enough for a complete procedure.

- A **clause** is a disjunction of literals.
- Two clauses with **complementary literals** ($\ell$ in one, $\neg \ell$ in the other) give the clause with all remaining literals, the **resolvent**.

$$
\frac{\ell \lor \alpha, \quad \neg \ell \lor \beta}{\alpha \lor \beta} \qquad\qquad \text{example: } \frac{P_{2,2} \lor P_{1,3}, \quad \neg P_{2,2}}{P_{1,3}}
$$

The rule is sound: $\ell$ is either true or false. If it is true, $\beta$ must hold, and if it is false, $\alpha$ must hold.

### Conjunctive normal form

Resolution works on clauses only. Every sentence of propositional logic is equivalent to a conjunction of clauses, its **conjunctive normal form** (CNF). The conversion of $R_2$:

| Step | Result |
| --- | --- |
| 1. Eliminate $\Leftrightarrow$ | $(B_{1,1} \Rightarrow (P_{1,2} \lor P_{2,1})) \land ((P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1})$ |
| 2. Eliminate $\Rightarrow$ | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg(P_{1,2} \lor P_{2,1}) \lor B_{1,1})$ |
| 3. Move $\neg$ inwards | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land ((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1})$ |
| 4. Distribute $\lor$ over $\land$ | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1})$ |

### The resolution algorithm

To show $\text{KB} \models \alpha$, show that $\text{KB} \land \neg \alpha$ is unsatisfiable. Convert $\text{KB} \land \neg \alpha$ to CNF, resolve pairs of clauses with complementary literals, and add every new resolvent to the set. If the **empty clause** appears, $\text{KB} \models \alpha$. If no new clause can be added, $\text{KB} \not\models \alpha$.

Example: $\text{KB} = R_2 \land R_4$ and $\alpha = \neg P_{2,1}$. The clauses are $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$, $\neg P_{1,2} \lor B_{1,1}$, $\neg P_{2,1} \lor B_{1,1}$, $\neg B_{1,1}$, and $P_{2,1}$ from $\neg \alpha$. The clauses $\neg P_{2,1} \lor B_{1,1}$ and $P_{2,1}$ give $B_{1,1}$, and $B_{1,1}$ and $\neg B_{1,1}$ give the empty clause.

Resolution is sound and complete for propositional logic: if a set of clauses is unsatisfiable, it always derives the empty clause.

::: info Exercise · Resolution by hand
The symbols are $R$ ("it rained"), $S$ ("the sprinkler was on"), and $W$ ("the grass is wet"). The knowledge base is $R \Rightarrow W$, $S \Rightarrow W$, $R \lor S$.

1. Convert the knowledge base to CNF.
2. Which clause must be added to prove $W$ by contradiction?
3. Derive the empty clause by resolution.
4. Can Modus Ponens alone prove $W$?
:::

::: details Solution
1. Three clauses: $\neg R \lor W$, $\neg S \lor W$, $R \lor S$.
2. The negation of the goal, $\neg W$.
3. $\neg R \lor W$ and $\neg W$ give $\neg R$. $\neg S \lor W$ and $\neg W$ give $\neg S$. $R \lor S$ and $\neg R$ give $S$. $S$ and $\neg S$ give the empty clause. So $\text{KB} \models W$.
4. No. Modus Ponens needs $R$ or $S$ as a known fact, and the KB contains only the disjunction $R \lor S$. Reasoning by cases is what resolution adds.
:::

## 6.3 Horn Clauses and Chaining

Resolution is complete, but exponential in the worst case. Knowledge bases of a restricted form allow inference in linear time.

- A **definite clause** is a clause with exactly one positive literal. $\neg \textit{Battery} \lor \neg \textit{Key} \lor \textit{Power}$ can be written as the implication $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$.
- A **fact** is a definite clause without a premise, and a **Horn clause** has at most one positive literal.

A knowledge base about a car:

| Rules | Facts |
| --- | --- |
| 1. $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$ | $\textit{Battery}$ |
| 2. $\textit{Power} \land \textit{Fuel} \Rightarrow \textit{EngineRuns}$ | $\textit{Key}$ |
| 3. $\textit{EngineRuns} \land \textit{GearDrive} \Rightarrow \textit{Moves}$ | $\textit{Fuel}$ |
| 4. $\textit{Power} \Rightarrow \textit{Lights}$ | $\textit{GearDrive}$ |
| 5. $\textit{Lights} \land \textit{Night} \Rightarrow \textit{Visible}$ | |

### Forward chaining

**Forward chaining** starts from the known facts and repeatedly adds the conclusion of every rule whose premises are all known. It runs in linear time when each rule keeps a **count** of premises that are not yet known and an **agenda** holds the symbols that are known but not yet processed.

| Symbol taken from the agenda | Effect | Agenda afterwards |
| --- | --- | --- |
| $\textit{Battery}$ | count of rule 1: 2 → 1 | $\textit{Key}$, $\textit{Fuel}$, $\textit{GearDrive}$ |
| $\textit{Key}$ | count of rule 1: 1 → 0, add $\textit{Power}$ | $\textit{Fuel}$, $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{Fuel}$ | count of rule 2: 2 → 1 | $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{GearDrive}$ | count of rule 3: 2 → 1 | $\textit{Power}$ |
| $\textit{Power}$ | rules 2 and 4 reach 0, add $\textit{EngineRuns}$ and $\textit{Lights}$ | $\textit{EngineRuns}$, $\textit{Lights}$ |
| $\textit{EngineRuns}$ | count of rule 3: 1 → 0, add $\textit{Moves}$ | $\textit{Lights}$, $\textit{Moves}$ |

$\textit{Moves}$ is entailed. $\textit{Visible}$ is never added, because $\textit{Night}$ is not known. Forward chaining is sound and complete for definite clauses. It is **data-driven**, so it also derives conclusions that are irrelevant to the query.

### Backward chaining

**Backward chaining** starts from the query. To prove a symbol, it finds a rule that concludes it and proves all premises of that rule recursively. $\textit{Moves}$ needs $\textit{EngineRuns}$ and $\textit{GearDrive}$, $\textit{EngineRuns}$ needs $\textit{Power}$ and $\textit{Fuel}$, and $\textit{Power}$ needs the facts $\textit{Battery}$ and $\textit{Key}$. The rules about $\textit{Lights}$ and $\textit{Visible}$ are never touched. Backward chaining is **goal-directed**.

| | Forward chaining | Backward chaining |
| --- | --- | --- |
| Direction | from the facts to conclusions | from the query to the facts |
| Driven by | data: new facts trigger rules | goals: a question triggers subgoals |
| Typical use | monitoring, rule engines | answering a question, diagnosis, Prolog |
| Weakness | derives irrelevant conclusions | can repeat subgoals and loop without care |

::: tip Lab · Forward and backward chaining
The lab queries $\textit{Moves}$ and $\textit{Visible}$ by forward chaining on the car knowledge base, and proves $\textit{Moves}$ by backward chaining while printing the order in which the subgoals are created.
:::

<PyRunner>

```python
from collections import deque
rules = [(["Battery", "Key"], "Power"), (["Power", "Fuel"], "EngineRuns"), (["EngineRuns", "GearDrive"], "Moves"),
         (["Power"], "Lights"), (["Lights", "Night"], "Visible")]
facts = ["Battery", "Key", "Fuel", "GearDrive"]
def forward_chaining(rules, facts, query):
    count = [len(premises) for premises, _ in rules]          # premises not yet known, for each rule
    inferred, agenda = set(), deque(facts)
    while agenda:
        p = agenda.popleft()
        if p == query:
            return True
        if p in inferred:
            continue
        inferred.add(p)
        for i, (premises, conclusion) in enumerate(rules):
            if p in premises:
                count[i] -= 1
                if count[i] == 0:                             # all premises known: Modus Ponens
                    print(f"  {' and '.join(premises)} => {conclusion}")
                    agenda.append(conclusion)
    return False
def backward_chaining(rules, facts, goal, depth=0, stack=()):
    print("  " * (depth + 1) + "prove", goal, "(fact)" if goal in facts else "")
    if goal in facts:
        return True
    if goal in stack:                                         # avoid loops
        return False
    return any(all(backward_chaining(rules, facts, p, depth + 1, stack + (goal,)) for p in premises)
               for premises, conclusion in rules if conclusion == goal)
print("forward chaining, query Moves:");   print("  entailed:", forward_chaining(rules, facts, "Moves"))
print("forward chaining, query Visible:"); print("  entailed:", forward_chaining(rules, facts, "Visible"))
print("backward chaining, query Moves:");  print("  entailed:", backward_chaining(rules, facts, "Moves"))
```

</PyRunner>

## 6.4 Why First-Order Logic?

In propositional logic the rule "a square is breezy if and only if a neighboring square has a pit" needs one sentence for each square: 16 for a 4 × 4 cave and 10,000 for a 100 × 100 cave. Propositional logic assumes that the world consists of facts that are true or false, and the symbol $P_{1,2}$ has no internal structure.

**First-order logic** (FOL) assumes that the world consists of objects and relations among them.

| Language | What exists in the world | What an agent believes about a fact |
| --- | --- | --- |
| Propositional logic | facts | true / false / unknown |
| First-order logic | facts, objects, relations | true / false / unknown |
| Probability theory (Chapter 7) | facts | a degree of belief between 0 and 1 |

- **Objects**: students, courses, squares, numbers, the wumpus.
- **Relations**: what holds among objects. Unary relations are **properties** (Student, Hard). Other relations have more arguments (Takes(student, course)).
- **Functions**: relations with exactly one value for each input (AdvisorOf(student)).

A **model** of first-order logic consists of a **domain**, the set of objects, and an **interpretation** that fixes what each constant, relation, and function symbol refers to. The number of possible models is huge or infinite, so truth tables are no longer an option.

## 6.5 Syntax and Semantics of First-Order Logic

| Symbols | Stand for | Examples |
| --- | --- | --- |
| Constant symbols | objects | $\textit{Mina}$, $\textit{AI}$, $\textit{Kim}$ |
| Predicate symbols | relations | $\textit{Student}$, $\textit{Takes}$, $\textit{Hard}$ |
| Function symbols | functions | $\textit{AdvisorOf}$ |

- A **term** is an expression that refers to an object: a constant, a variable, or a function applied to terms. Example: $\textit{AdvisorOf}(\textit{Mina})$.
- An **atomic sentence** is a predicate applied to terms: $\textit{Takes}(\textit{Mina}, \textit{AI})$.
- Complex sentences use the same five connectives as propositional logic.

### Quantifiers

- The **universal quantifier** $\forall$: $\forall x\; P$ is true if $P$ is true for every object $x$ of the domain. "Every student takes AI" is $\forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$.
- The **existential quantifier** $\exists$: $\exists x\; P$ is true if $P$ is true for at least one object $x$. "Some student takes AI" is $\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$.

The natural connective is $\Rightarrow$ with $\forall$ and $\land$ with $\exists$.

| Wrong sentence | What it really says |
| --- | --- |
| $\forall x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$ | everything in the domain is a student and takes AI |
| $\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$ | true as soon as some object is not a student |

The two quantifiers are connected by negation.

$$
\neg \forall x\; P \;\equiv\; \exists x\; \neg P \qquad\qquad \neg \exists x\; P \;\equiv\; \forall x\; \neg P
$$

The order of different quantifiers changes the meaning. $\forall x\; \exists y\; \textit{Likes}(x, y)$ says "everyone likes someone", and $\exists y\; \forall x\; \textit{Likes}(x, y)$ says "there is one person whom everyone likes". The second entails the first, but not the other way round. The playground of the slides lets you check this in models with three people.

The breeze rule becomes one sentence.

$$
\forall s\; \textit{Breezy}(s) \Leftrightarrow \exists r\; \textit{Adjacent}(r, s) \land \textit{Pit}(r)
$$

**Equality** $t_1 = t_2$ is true if both terms refer to the same object. "Mina takes at least two courses" is $\exists c\; \exists d\; \textit{Takes}(\textit{Mina}, c) \land \textit{Takes}(\textit{Mina}, d) \land \neg(c = d)$.

::: info Exercise · From English to first-order logic
Use the predicates $\textit{Student}(x)$, $\textit{Course}(c)$, $\textit{Takes}(x, c)$, $\textit{Hard}(c)$ and the constant $\textit{AI}$.

1. Translate "every student takes some course".
2. Translate "there is a course that every student takes".
3. Translate "no student takes every hard course".
4. $\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$ is a wrong translation of "some student takes AI". Describe a world in which no student takes AI but this sentence is true.
5. Which of the sentences 1 and 2 entails the other?
:::

::: details Solution
1. $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Takes}(x, c)$
2. $\exists c\; \textit{Course}(c) \land \forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, c)$
3. $\neg \exists x\; \textit{Student}(x) \land \forall c\; (\textit{Course}(c) \land \textit{Hard}(c)) \Rightarrow \textit{Takes}(x, c)$. An equivalent form is $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Hard}(c) \land \neg \textit{Takes}(x, c)$.
4. Any world with an object that is not a student, for example the course AI itself. For $x = \textit{AI}$ the premise is false, so the implication is true, and one such $x$ is enough for $\exists$. The correct translation is $\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$.
5. Sentence 2 entails sentence 1. In a world where each student takes a different course, sentence 1 is true and sentence 2 is false. The two sentences differ only in the order of the quantifiers.
:::

## 6.6 Inference in First-Order Logic

A first-order knowledge base is also used with TELL and ASK. The answer to a query with variables is a **substitution**, a list of bindings for the variables. The substitution that binds $x$ to $\textit{Mina}$ is written $x / \textit{Mina}$.

The knowledge base of the examples:

| | Sentence |
| --- | --- |
| Rule | $\forall x\; \forall c\; \textit{Student}(x) \land \textit{Takes}(x, c) \land \textit{Hard}(c) \Rightarrow \textit{Busy}(x)$ |
| Facts | $\textit{Student}(\textit{Mina})$, $\textit{Student}(\textit{Jisu})$, $\textit{Takes}(\textit{Mina}, \textit{AI})$, $\textit{Takes}(\textit{Jisu}, \textit{Art})$, $\textit{Hard}(\textit{AI})$ |

### Instantiation

- **Universal instantiation**: from $\forall x\; \alpha$ we may infer $\alpha$ with $x$ replaced by any ground term (a term without variables).
- **Existential instantiation**: from $\exists x\; \alpha$ we may infer $\alpha$ with $x$ replaced by a new constant that appears nowhere else (a Skolem constant).
- **Propositionalization**: if every rule is instantiated in all possible ways, the methods of propositional logic apply. But most instances are useless. With only 4 constants the rule above has 16 instances, and one of them fires. With function symbols there are infinitely many ground terms.

### Unification and generalized Modus Ponens

**Unification**: $\text{UNIFY}(p, q)$ returns a substitution that makes the two sentences identical, or fails if there is none.

| $p$ | $q$ | $\text{UNIFY}(p, q)$ |
| --- | --- | --- |
| $\textit{Takes}(\textit{Mina}, c)$ | $\textit{Takes}(\textit{Mina}, \textit{AI})$ | $c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Mina}, c)$ | $x / \textit{Mina}$, $c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Jisu}, \textit{Art})$ | fail |

**Generalized Modus Ponens**: if a substitution $\theta$ makes every premise $p_i$ of a rule identical to a known fact $p_i'$, infer the conclusion with $\theta$ applied.

$$
\frac{p_1', \; p_2', \; \ldots, \; p_n', \quad (p_1 \land p_2 \land \cdots \land p_n \Rightarrow q)}{\text{SUBST}(\theta, q)}
$$

The premises of the rule above match the facts with $\theta$ = $x / \textit{Mina}$, $c / \textit{AI}$, so $\textit{Busy}(\textit{Mina})$ is inferred. With $x / \textit{Jisu}$ no fact matches $\textit{Hard}(\textit{Art})$. Forward chaining, backward chaining, and resolution all carry over to first-order logic with unification in place of exact matching.

::: info Exercise · Unification by hand
Variables are lowercase and constants are uppercase. Find the unifier of each pair, or explain why unification fails.

1. $\textit{Likes}(\textit{Mina}, x)$ and $\textit{Likes}(\textit{Mina}, \textit{Jisu})$
2. $\textit{Likes}(\textit{Mina}, x)$ and $\textit{Likes}(y, \textit{Hana})$
3. $\textit{Likes}(\textit{Mina}, x)$ and $\textit{Likes}(y, \textit{MotherOf}(y))$
4. $\textit{Likes}(\textit{Mina}, x)$ and $\textit{Likes}(x, \textit{Hana})$
5. $\textit{Likes}(x, \textit{MotherOf}(x))$ and $\textit{Likes}(\textit{MotherOf}(z), z)$
:::

::: details Solution
1. $x / \textit{Jisu}$
2. $y / \textit{Mina}$, $x / \textit{Hana}$
3. $y / \textit{Mina}$, $x / \textit{MotherOf}(\textit{Mina})$
4. Fail. $x$ cannot be both $\textit{Mina}$ and $\textit{Hana}$. If the two sentences come from different rules, **standardizing apart** renames the variables of one of them. $\textit{Likes}(x_2, \textit{Hana})$ unifies with $x_2 / \textit{Mina}$, $x / \textit{Hana}$.
5. Fail. The first argument gives $x / \textit{MotherOf}(z)$, and then the second argument requires $\textit{MotherOf}(\textit{MotherOf}(z)) = z$. A variable would have to contain itself, which the **occur check** rejects.

A substitution that binds nothing more than necessary is the **most general unifier**.
:::

::: tip Lab · Unification in Python
The lab represents terms as strings and tuples and implements the unification algorithm. It solves the five pairs of the exercise above, and then uses generalized Modus Ponens to find every substitution that matches the premises of the rule and derives the conclusions.
:::

<PyRunner>

```python
# A term is a string or a tuple (functor, arg1, ...). Variables start with a lowercase letter.
def is_var(t): return isinstance(t, str) and t[0].islower()
def subst(t, s):                                              # apply the substitution s to the term t
    if is_var(t): return subst(s[t], s) if t in s else t
    return tuple(subst(a, s) for a in t) if isinstance(t, tuple) else t
def occurs(v, t): return v == t or (isinstance(t, tuple) and any(occurs(v, a) for a in t))
def unify(x, y, s):
    if s is None: return None
    x, y = subst(x, s), subst(y, s)
    if x == y: return s
    if is_var(x): return None if occurs(x, y) else {**s, x: y}        # occur check
    if is_var(y): return unify(y, x, s)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y): s = unify(a, b, s)
        return s
    return None
def show(t): return t if isinstance(t, str) else f"{t[0]}({', '.join(show(a) for a in t[1:])})"
pairs = [(("Likes", "Mina", "x"), ("Likes", "Mina", "Jisu")), (("Likes", "Mina", "x"), ("Likes", "y", "Hana")),
         (("Likes", "Mina", "x"), ("Likes", "y", ("MotherOf", "y"))),
         (("Likes", "Mina", "x"), ("Likes", "x", "Hana")),
         (("Likes", "x", ("MotherOf", "x")), ("Likes", ("MotherOf", "z"), "z"))]
for p, q in pairs:
    s = unify(p, q, {})
    print(f"{show(p):22s} {show(q):24s}", "fail" if s is None else {v: show(subst(v, s)) for v in s})
def match(premises, facts, s):                                # all substitutions that satisfy every premise
    if not premises: yield s; return
    for f in facts:
        s2 = unify(premises[0], f, s)
        if s2 is not None: yield from match(premises[1:], facts, s2)
F = [("Student", "Mina"), ("Student", "Jisu"), ("Takes", "Mina", "AI"), ("Takes", "Jisu", "Art"), ("Hard", "AI")]
rule = ([("Student", "x"), ("Takes", "x", "c"), ("Hard", "c")], ("Busy", "x"))
print("generalized Modus Ponens:", [show(subst(rule[1], s)) for s in match(rule[0], F, {})])
```

</PyRunner>

## Summary

- Theorem proving applies inference rules to sentences instead of enumerating models. $\alpha \models \beta$ if and only if $\alpha \land \neg \beta$ is unsatisfiable.
- Resolution on clauses in CNF is sound and complete: add $\neg \alpha$ to the KB and derive the empty clause.
- In knowledge bases of definite clauses, forward chaining (data-driven) and backward chaining (goal-directed) infer in linear time.
- First-order logic describes a world of objects, relations, and functions, and the quantifiers $\forall$ and $\exists$ state facts about all or some of the objects.
- Instantiation replaces variables by ground terms, and unification finds the substitution that makes two sentences identical. Generalized Modus Ponens carries chaining and resolution over to first-order logic.
