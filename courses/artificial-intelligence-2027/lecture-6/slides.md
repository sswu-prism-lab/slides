---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 6
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-6-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 06: Logical Inference and First-Order Logic</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">Game Search and CSPs</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">CSPs and Propositional Logic</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span class="text-gray-900 dark:text-gray-100">Inference, First-Order Logic</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Theorem Proving</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Resolution</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Horn Clauses and Chaining</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Why First-Order Logic?</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Syntax and Semantics</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Inference in First-Order Logic</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Theorem Proving</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Equivalence, Validity, Satisfiability</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Inference Rules and Proofs</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Resolution</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Horn Clauses and Chaining</span></p>
  </div>

</div>

---
layout: prism
heading: From Model Checking to Theorem Proving
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Last week: $\text{KB} \models \alpha$ can be decided by enumerating all $2^n$ models. This is sound and complete, but too slow when there are many symbols.

- <span class="hl">Theorem proving</span>: apply rules of inference directly to the sentences of the knowledge base and build a <span class="hl">proof</span> of $\alpha$, without looking at any model.
  - When the proof is short, this is much faster than model checking.

- Two sentences are <span class="hl">logically equivalent</span>, $\alpha \equiv \beta$, if they are true in the same models. Equivalences let us rewrite sentences.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.85em;">

| Equivalence | Name |
|---|---|
| $\neg(\neg \alpha) \equiv \alpha$ | double-negation elimination |
| $\alpha \Rightarrow \beta \equiv \neg \alpha \lor \beta$ | implication elimination |
| $\alpha \Rightarrow \beta \equiv \neg \beta \Rightarrow \neg \alpha$ | contraposition |
| $\alpha \Leftrightarrow \beta \equiv (\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)$ | biconditional elimination |
| $\neg(\alpha \land \beta) \equiv \neg \alpha \lor \neg \beta$, $\;\neg(\alpha \lor \beta) \equiv \neg \alpha \land \neg \beta$ | De Morgan |
| $\alpha \lor (\beta \land \gamma) \equiv (\alpha \lor \beta) \land (\alpha \lor \gamma)$ | distributivity of $\lor$ over $\land$ |

</div>

</div>

---
layout: prism
heading: Validity and Satisfiability
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A sentence is <span class="hl">valid</span> if it is true in <span class="hl">all</span> models. Valid sentences are also called tautologies.
  - $P \lor \neg P$ is valid. So is $(P \land (P \Rightarrow Q)) \Rightarrow Q$.

- A sentence is <span class="hl">satisfiable</span> if it is true in <span class="hl">some</span> model.
  - The knowledge base of last week is satisfiable: it is true in 3 of the 128 models.
  - $P \land \neg P$ is unsatisfiable.

- Deciding whether a propositional sentence is satisfiable is the <span class="hl">SAT</span> problem, the first problem that was proved NP-complete.

- Both notions are connected to entailment.
  - <span class="hl">Deduction theorem</span>: $\alpha \models \beta$ if and only if the sentence $\alpha \Rightarrow \beta$ is valid.
  - <span class="hl">Proof by contradiction</span> (refutation): $\alpha \models \beta$ if and only if the sentence $\alpha \land \neg \beta$ is unsatisfiable.

- The second form is what resolution uses: to prove $\alpha$ from the KB, assume $\neg \alpha$ and derive a contradiction.

---
layout: prism
heading: Inference Rules and Proofs
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.861em;">

- An <span class="hl">inference rule</span> derives a new sentence from sentences of a given form. Two sound rules (every equivalence is also a rule):

$$\textbf{Modus Ponens: } \frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta} \qquad\qquad \textbf{And-Elimination: } \frac{\alpha \land \beta}{\alpha}$$

- A <span class="hl">proof</span> is a sequence of rule applications. Example: prove $\neg P_{2,1}$ from $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ and $R_4$: $\neg B_{1,1}$.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.85em;">

| Step | Sentence | Rule |
|---|---|---|
| 1 | $(P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1}$ | biconditional elimination and And-Elimination on $R_2$ |
| 2 | $\neg B_{1,1} \Rightarrow \neg(P_{1,2} \lor P_{2,1})$ | contraposition of 1 |
| 3 | $\neg(P_{1,2} \lor P_{2,1})$ | Modus Ponens with 2 and $R_4$ |
| 4 | $\neg P_{1,2} \land \neg P_{2,1}$ | De Morgan on 3 |
| 5 | $\neg P_{2,1}$ | And-Elimination on 4 |

</div>

- Finding a proof is a <span class="hl">search problem</span>: states are sets of sentences, actions are rule applications, and the goal is a state that contains $\alpha$.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Theorem Proving</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Resolution</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Conjunctive Normal Form</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Resolution Algorithm</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Horn Clauses and Chaining</span></p>
  </div>

</div>

---
layout: prism
heading: The Resolution Rule
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.861em;">

- Modus Ponens and And-Elimination are sound, but with them alone some entailed sentences cannot be proved. One rule is enough for a complete procedure: <span class="hl">resolution</span>.

- A <span class="hl">clause</span> is a disjunction of literals, for example $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$.

- <span class="hl">Unit resolution</span>: a clause and a literal that contradicts one of its literals give a shorter clause.

$$\frac{P_{2,2} \lor P_{1,3}, \quad \neg P_{2,2}}{P_{1,3}}$$

- <span class="hl">Full resolution</span>: two clauses with <span class="hl">complementary literals</span> ($\ell$ in one, $\neg \ell$ in the other) give the clause with all remaining literals, the <span class="hl">resolvent</span>.

$$\frac{\ell \lor \alpha, \quad \neg \ell \lor \beta}{\alpha \lor \beta} \qquad\qquad \text{example: } \frac{P_{1,1} \lor P_{2,2} \lor P_{1,3}, \quad \neg P_{1,1} \lor \neg P_{2,2}}{P_{2,2} \lor P_{1,3} \lor \neg P_{2,2}}$$

- Resolve on one pair of complementary literals at a time, and remove duplicate literals from the resolvent.

- Why it is sound: $\ell$ is either true or false. If it is true, $\beta$ must hold. If it is false, $\alpha$ must hold.

</div>

---
layout: prism
heading: Conjunctive Normal Form
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Resolution works on clauses only. Every sentence of propositional logic is equivalent to a conjunction of clauses: its <span class="hl">conjunctive normal form</span> (CNF).

- Conversion in four steps, shown for $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$.

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.85em;">

| Step | Result |
|---|---|
| 1. Eliminate $\Leftrightarrow$ | $(B_{1,1} \Rightarrow (P_{1,2} \lor P_{2,1})) \land ((P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1})$ |
| 2. Eliminate $\Rightarrow$ | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg(P_{1,2} \lor P_{2,1}) \lor B_{1,1})$ |
| 3. Move $\neg$ inwards (De Morgan, double negation) | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land ((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1})$ |
| 4. Distribute $\lor$ over $\land$ | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1})$ |

</div>

- The result is three clauses. Each of them can be read on its own:
  - $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$: if there is a breeze in (1,1), there is a pit in (1,2) or (2,1).
  - $\neg P_{1,2} \lor B_{1,1}$: if there is a pit in (1,2), there is a breeze in (1,1).

- A knowledge base in CNF is a set of clauses. The original sentences are harder for a machine to use but easier for people to read.

</div>

---
layout: prism
heading: The Resolution Algorithm
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.863em;">

- To show $\text{KB} \models \alpha$, show that $\text{KB} \land \neg \alpha$ is <span class="hl">unsatisfiable</span>.
  - Convert $\text{KB} \land \neg \alpha$ to CNF.
  - Resolve pairs of clauses with complementary literals and add every new resolvent to the set.
  - If the <span class="hl">empty clause</span> appears, there is a contradiction: $\text{KB} \models \alpha$.
  - If no new clause can be added, $\text{KB} \not\models \alpha$.

- Example: $\text{KB} = R_2 \land R_4$ and $\alpha = \neg P_{2,1}$. The clauses of $\text{KB} \land \neg \alpha$:

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| From | Clause |
|---|---|
| $R_2$ | $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$, $\quad\neg P_{1,2} \lor B_{1,1}$, $\quad\neg P_{2,1} \lor B_{1,1}$ |
| $R_4$ | $\neg B_{1,1}$ |
| $\neg \alpha$ | $P_{2,1}$ |

</div>

- $\neg P_{2,1} \lor B_{1,1}$ and $P_{2,1}$ give $B_{1,1}$. Then $B_{1,1}$ and $\neg B_{1,1}$ give the <span class="hl">empty clause</span>. So $\text{KB} \models \neg P_{2,1}$.

- Resolution is <span class="hl">sound and complete</span> for propositional logic: if a set of clauses is unsatisfiable, resolution always derives the empty clause. Modern SAT solvers build on the same ideas.

</div>

---
layout: prism
heading: "Exercise: Resolution by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Last week's symbols: $R$ ("it rained"), $S$ ("the sprinkler was on"), $W$ ("the grass is wet").

- The knowledge base has three sentences.
  - $R \Rightarrow W$
  - $S \Rightarrow W$
  - $R \lor S$ — one of the two happened, but we do not know which

- (a) Convert the knowledge base to CNF. How many clauses are there?

- (b) We want to prove $W$. Which clause must be added for a proof by contradiction?

- &#40;c&#41; Derive the empty clause by resolution. Write down each step.

- (d) Can Modus Ponens alone prove $W$ from this knowledge base?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Resolution by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- (a) Three clauses: $\neg R \lor W$, $\;\neg S \lor W$, $\;R \lor S$.

- (b) The negation of the goal: $\neg W$.

- &#40;c&#41; One possible derivation:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| Step | Resolve | Resolvent |
|---|---|---|
| 1 | $\neg R \lor W$ and $\neg W$ | $\neg R$ |
| 2 | $\neg S \lor W$ and $\neg W$ | $\neg S$ |
| 3 | $R \lor S$ and $\neg R$ | $S$ |
| 4 | $S$ and $\neg S$ | <span class="hl">empty clause</span> |

</div>

- The assumption $\neg W$ leads to a contradiction, so $\text{KB} \models W$.

- (d) <span class="hl">No</span>. Modus Ponens needs $R$ or $S$ as a known fact, and the KB contains only the disjunction $R \lor S$. Reasoning by cases ("whichever happened, the grass is wet") is what resolution adds.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Theorem Proving</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Resolution</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Horn Clauses and Chaining</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Forward Chaining</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Backward Chaining</span></p>
  </div>

</div>

---
layout: prism
heading: Horn Clauses and Definite Clauses
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.861em;">

- Resolution is complete, but exponential in the worst case. Many real knowledge bases have a restricted form that allows inference in <span class="hl">linear</span> time.

- A <span class="hl">definite clause</span> is a clause with <span class="hl">exactly one</span> positive literal. It can be written as an implication: $\neg \textit{Battery} \lor \neg \textit{Key} \lor \textit{Power}$ is $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$.

- A <span class="hl">fact</span> is a definite clause without a premise. A <span class="hl">Horn clause</span> has at most one positive literal.

- A knowledge base about a car, used in the rest of this session:

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.86em;">

| Rules | Facts |
|---|---|
| $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$ | $\textit{Battery}$ |
| $\textit{Power} \land \textit{Fuel} \Rightarrow \textit{EngineRuns}$ | $\textit{Key}$ |
| $\textit{EngineRuns} \land \textit{GearDrive} \Rightarrow \textit{Moves}$ | $\textit{Fuel}$ |
| $\textit{Power} \Rightarrow \textit{Lights}$ | $\textit{GearDrive}$ |
| $\textit{Lights} \land \textit{Night} \Rightarrow \textit{Visible}$ | |

</div>

</div>

---
layout: prism
heading: Forward Chaining
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Forward chaining</span>: start from the known facts. Whenever all premises of a rule are known, add its conclusion. Repeat until the query appears or nothing new can be added.

- Bookkeeping that makes it linear: each rule keeps a <span class="hl">count</span> of premises that are not yet known, and an <span class="hl">agenda</span> holds the symbols that are known but not yet processed.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.84em;">

| Symbol taken from the agenda | Effect | Agenda afterwards |
|---|---|---|
| $\textit{Battery}$ | count of rule 1: 2 → 1 | $\textit{Key}$, $\textit{Fuel}$, $\textit{GearDrive}$ |
| $\textit{Key}$ | count of rule 1: 1 → 0, add $\textit{Power}$ | $\textit{Fuel}$, $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{Fuel}$ | count of rule 2: 2 → 1 | $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{GearDrive}$ | count of rule 3: 2 → 1 | $\textit{Power}$ |
| $\textit{Power}$ | rules 2 and 4 reach 0, add $\textit{EngineRuns}$ and $\textit{Lights}$ | $\textit{EngineRuns}$, $\textit{Lights}$ |
| $\textit{EngineRuns}$ | count of rule 3: 1 → 0, add $\textit{Moves}$ | $\textit{Lights}$, $\textit{Moves}$ |

</div>

- $\textit{Moves}$ is entailed. $\textit{Visible}$ is never added, because $\textit{Night}$ is not known. Forward chaining is sound and complete for definite clauses.

</div>

---
layout: prism
heading: Backward Chaining
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.876em;">

- <span class="hl">Backward chaining</span>: start from the query. To prove a symbol, find a rule that concludes it and prove all premises of that rule, recursively. A known fact needs no further proof.

- Proving $\textit{Moves}$ with the car knowledge base:
  - $\textit{Moves}$ needs $\textit{EngineRuns}$ and $\textit{GearDrive}$.
  - $\textit{EngineRuns}$ needs $\textit{Power}$ and $\textit{Fuel}$. $\textit{Power}$ needs $\textit{Battery}$ and $\textit{Key}$, which are facts. $\textit{Fuel}$ is a fact.
  - $\textit{GearDrive}$ is a fact. The proof is complete.

- The rules about $\textit{Lights}$ and $\textit{Visible}$ were never touched. Backward chaining is <span class="hl">goal-directed</span>: it looks only at what is relevant to the query, and its cost is often much less than linear in the size of the KB.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| | Forward chaining | Backward chaining |
|---|---|---|
| Direction | from the facts to conclusions | from the query to the facts |
| Driven by | data: new facts trigger rules | goals: a question triggers subgoals |
| Typical use | monitoring, rule engines | answering a question, diagnosis, Prolog |
| Weakness | derives irrelevant conclusions | can repeat subgoals and loop without care |

</div>

</div>

---
layout: prism
heading: "Playground: Forward Chaining"
---

<ChainPlayground lang="en" />

---
layout: prism
heading: "Lab: Forward and Backward Chaining"
---

<div style="font-size: 0.881em;">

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

</div>

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Theorem proving</span> applies inference rules to sentences instead of enumerating models. Finding a proof is a search problem.

- A sentence is <span class="hl">valid</span> if it is true in all models and <span class="hl">satisfiable</span> if it is true in some model. $\alpha \models \beta$ if and only if $\alpha \land \neg \beta$ is unsatisfiable.

- <span class="hl">Resolution</span> on clauses in CNF is a sound and complete inference procedure: add $\neg \alpha$ to the KB and derive the empty clause.

- Knowledge bases of <span class="hl">definite clauses</span> allow inference in linear time.
  - <span class="hl">Forward chaining</span> goes from the facts to conclusions (data-driven).
  - <span class="hl">Backward chaining</span> goes from the query to the facts (goal-directed).

- All of this is still propositional: one symbol per fact, and one rule per square. The second session removes this limitation.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 06 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Why First-Order Logic? · Syntax and Semantics · Inference in First-Order Logic</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Why First-Order Logic?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Limits of Propositional Logic</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Objects, Relations, Functions</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Syntax and Semantics</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Inference in First-Order Logic</span></p>
  </div>

</div>

---
layout: prism
heading: Limits of Propositional Logic
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.829em;">

- Propositional logic is declarative and compositional, and its inference is well understood. But its expressive power is small.

- The rule "a square is breezy if and only if a neighboring square has a pit" needs one sentence <span class="hl">for each square</span>:
  - $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$, $\;B_{1,2} \Leftrightarrow (P_{1,1} \lor P_{2,2} \lor P_{1,3})$, ... 16 sentences for a 4 × 4 cave, 10,000 for a 100 × 100 cave.
  - In English one sentence is enough, because English can talk about squares in general.

- Propositional logic assumes that the world consists of <span class="hl">facts</span> that are true or false. The symbol $P_{1,2}$ has no parts: the logic does not know that it is about a pit, or about the square (1,2).

- <span class="hl">First-order logic</span> (FOL) assumes that the world consists of <span class="hl">objects</span> and <span class="hl">relations</span> among them, and it can state facts about some or all of the objects.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.86em;">

| Language | What exists in the world | What an agent believes about a fact |
|---|---|---|
| Propositional logic | facts | true / false / unknown |
| First-order logic | facts, objects, relations | true / false / unknown |
| Probability theory (W07) | facts | a degree of belief between 0 and 1 |

</div>

</div>

---
layout: prism
heading: Objects, Relations, Functions
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.909em;">

- <span class="hl">Objects</span>: the things we talk about. Students, courses, squares, numbers, the wumpus.

- <span class="hl">Relations</span>: what holds among objects.
  - Unary relations are <span class="hl">properties</span>: Student, Hard, Breezy.
  - Relations with more arguments: Takes(student, course), Adjacent(square, square).

- <span class="hl">Functions</span>: relations with exactly one value for each input. AdvisorOf(student), LeftOf(square).

- Example: "Mina takes a hard course taught by her advisor."
  - Objects: Mina, a course, her advisor. Property: hard. Relations: takes, teaches. Function: advisor of.

- A <span class="hl">model</span> of first-order logic has two parts.
  - A <span class="hl">domain</span>: the set of objects. It must not be empty.
  - An <span class="hl">interpretation</span>: which object each constant refers to, which tuples of objects each relation contains, and which mapping each function is.

- The number of possible models is huge, or infinite. Truth tables are no longer an option, so inference must work with the sentences themselves.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Why First-Order Logic?</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Syntax and Semantics</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Terms and Atomic Sentences</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Quantifiers</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Inference in First-Order Logic</span></p>
  </div>

</div>

---
layout: prism
heading: "Syntax: Terms and Atomic Sentences"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Three kinds of symbols (by convention they start with an uppercase letter, and variables with a lowercase letter)

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.86em;">

| Symbols | Stand for | Examples |
|---|---|---|
| Constant symbols | objects | $\textit{Mina}$, $\textit{AI}$, $\textit{Kim}$ |
| Predicate symbols | relations | $\textit{Student}$, $\textit{Takes}$, $\textit{Hard}$ |
| Function symbols | functions | $\textit{AdvisorOf}$ |

</div>

- A <span class="hl">term</span> is an expression that refers to an object: a constant, a variable, or a function applied to terms.
  - $\textit{Mina}$, $\;x$, $\;\textit{AdvisorOf}(\textit{Mina})$, $\;\textit{AdvisorOf}(\textit{AdvisorOf}(x))$

- An <span class="hl">atomic sentence</span> is a predicate applied to terms. It states a fact.
  - $\textit{Student}(\textit{Mina})$, $\;\textit{Takes}(\textit{Mina}, \textit{AI})$, $\;\textit{Teaches}(\textit{AdvisorOf}(\textit{Mina}), \textit{AI})$

- <span class="hl">Complex sentences</span> use the same five connectives as propositional logic.
  - $\textit{Takes}(\textit{Mina}, \textit{AI}) \land \textit{Hard}(\textit{AI}) \Rightarrow \textit{Busy}(\textit{Mina})$

- A function symbol does not compute anything. $\textit{AdvisorOf}(\textit{Mina})$ is a name for an object, like "Mina's advisor" in English.

</div>

---
layout: prism
heading: Universal and Existential Quantifiers
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.947em;">

- <span class="hl">Universal quantifier</span> $\forall$ ("for all"): $\forall x\; P$ is true if $P$ is true for <span class="hl">every</span> object $x$ of the domain.
  - "Every student takes AI": $\;\forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$

- <span class="hl">Existential quantifier</span> $\exists$ ("there exists"): $\exists x\; P$ is true if $P$ is true for <span class="hl">at least one</span> object $x$.
  - "Some student takes AI": $\;\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$

- The natural connective is $\Rightarrow$ with $\forall$ and $\land$ with $\exists$. The other combinations are common mistakes.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.86em;">

| Wrong sentence | What it really says |
|---|---|
| $\forall x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$ | everything in the domain is a student and takes AI (also the courses) |
| $\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$ | true as soon as some object is not a student |

</div>

- The two quantifiers are connected by negation, like De Morgan's rules.

$$\neg \forall x\; P \;\equiv\; \exists x\; \neg P \qquad\qquad \neg \exists x\; P \;\equiv\; \forall x\; \neg P$$

- "Not every student takes AI" is the same as "some student does not take AI".

</div>

---
layout: prism
heading: Nested Quantifiers and Equality
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.857em;">

- Quantifiers can be nested. With the same quantifier the order does not matter: $\forall x\; \forall y$ is the same as $\forall y\; \forall x$.

- With <span class="hl">different</span> quantifiers the order changes the meaning.
  - $\forall x\; \exists y\; \textit{Likes}(x, y)$: everyone likes someone (possibly a different person for each $x$).
  - $\exists y\; \forall x\; \textit{Likes}(x, y)$: there is one person whom everyone likes.
  - The second sentence entails the first, but not the other way round.

- A rule with two variables: "a square is breezy if and only if a neighboring square has a pit".

$$\forall s\; \textit{Breezy}(s) \Leftrightarrow \exists r\; \textit{Adjacent}(r, s) \land \textit{Pit}(r)$$

- This <span class="hl">one sentence</span> replaces the 16 breeze rules of propositional logic, and it holds for a cave of any size.

- <span class="hl">Equality</span>: $t_1 = t_2$ is true if both terms refer to the same object.
  - $\textit{AdvisorOf}(\textit{Mina}) = \textit{Kim}$
  - "Mina takes at least two courses": $\;\exists c\; \exists d\; \textit{Takes}(\textit{Mina}, c) \land \textit{Takes}(\textit{Mina}, d) \land \neg(c = d)$
  - Without $\neg(c = d)$ the sentence would be true with a single course, because $c$ and $d$ may refer to the same object.

</div>

---
layout: prism
heading: "Playground: Quantifiers"
---

<QuantifierPlayground lang="en" />

---
layout: prism
heading: "Exercise: From English to First-Order Logic"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Use the predicates $\textit{Student}(x)$, $\textit{Course}(c)$, $\textit{Takes}(x, c)$, $\textit{Hard}(c)$ and the constant $\textit{AI}$.

- Translate each sentence into first-order logic.
  - (a) Every student takes some course.
  - (b) There is a course that every student takes.
  - &#40;c&#41; No student takes every hard course.

- (d) A classmate translates "some student takes AI" as

$$\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$$

- Describe a world in which no student takes AI but this sentence is true.

- (e) Which of the sentences (a) and (b) entails the other?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: From English to First-Order Logic"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.954em;">

- (a) $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Takes}(x, c)$

- (b) $\exists c\; \textit{Course}(c) \land \forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, c)$

- &#40;c&#41; $\neg \exists x\; \textit{Student}(x) \land \forall c\; (\textit{Course}(c) \land \textit{Hard}(c)) \Rightarrow \textit{Takes}(x, c)$
  - An equivalent form: $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Hard}(c) \land \neg \textit{Takes}(x, c)$. Every student skips at least one hard course.

- (d) Any world with an object that is not a student, for example the course AI itself. For $x = \textit{AI}$ the premise $\textit{Student}(\textit{AI})$ is false, so the implication is true, and one such $x$ is enough for $\exists$.
  - The correct translation is $\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$.

- (e) <span class="hl">(b) entails (a)</span>. If one course is taken by every student, then every student takes some course. The converse fails: in a world where each student takes a different course, (a) is true and (b) is false.

- In (a) and (b) the same words appear, and only the <span class="hl">order of the quantifiers</span> differs.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Why First-Order Logic?</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Syntax and Semantics</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Inference in First-Order Logic</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Instantiation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Unification and Generalized Modus Ponens</span></p>
  </div>

</div>

---
layout: prism
heading: Using First-Order Logic
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.876em;">

- A first-order knowledge base is used with the same two operations as before.
  - <span class="hl">TELL</span> adds sentences (assertions): $\textit{Student}(\textit{Mina})$, $\;\forall x\; \textit{Student}(x) \Rightarrow \textit{Person}(x)$.
  - <span class="hl">ASK</span> poses a query: $\textit{Person}(\textit{Mina})$ returns true.

- A query with a variable asks <span class="hl">for which objects</span> the sentence is true. The answer is a <span class="hl">substitution</span>, a list of bindings for the variables.
  - Asking $\textit{Person}(x)$ returns the substitution that binds $x$ to $\textit{Mina}$, written $x / \textit{Mina}$.

- A small knowledge base, used on the next slides:

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.86em;">

| | Sentence |
|---|---|
| Rule | $\forall x\; \forall c\; \textit{Student}(x) \land \textit{Takes}(x, c) \land \textit{Hard}(c) \Rightarrow \textit{Busy}(x)$ |
| Facts | $\textit{Student}(\textit{Mina})$, $\;\textit{Student}(\textit{Jisu})$, $\;\textit{Takes}(\textit{Mina}, \textit{AI})$, $\;\textit{Takes}(\textit{Jisu}, \textit{Art})$, $\;\textit{Hard}(\textit{AI})$ |

</div>

- The rule is a first-order <span class="hl">definite clause</span>. It talks about every student and every course at once.

- The question: how can a machine derive $\textit{Busy}(\textit{Mina})$? And who else is busy?

</div>

---
layout: prism
heading: Inference by Instantiation
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.837em;">

- <span class="hl">Universal instantiation</span>: from $\forall x\; \alpha$ we may infer $\alpha$ with $x$ replaced by any ground term (a term without variables).
  - From the rule, with $x / \textit{Mina}$ and $c / \textit{AI}$:
  - $\textit{Student}(\textit{Mina}) \land \textit{Takes}(\textit{Mina}, \textit{AI}) \land \textit{Hard}(\textit{AI}) \Rightarrow \textit{Busy}(\textit{Mina})$

- <span class="hl">Existential instantiation</span>: from $\exists x\; \alpha$ we may infer $\alpha$ with $x$ replaced by a <span class="hl">new</span> constant that appears nowhere else (a Skolem constant).
  - From $\exists c\; \textit{Takes}(\textit{Jisu}, c)$ infer $\textit{Takes}(\textit{Jisu}, C_1)$. We give the unknown course a name.

- <span class="hl">Propositionalization</span>: instantiate every rule in all possible ways. The result has no variables, so each ground atomic sentence can be treated as a proposition symbol, and the methods of Session A apply.

- The problem: most instances are useless.
  - With 2 students and 2 courses, and 4 constants in total, the rule already has $4 \times 4 = 16$ instances, such as the one with $x / \textit{AI}$ and $c / \textit{Mina}$. Only one of them fires.
  - With function symbols there are infinitely many ground terms: $\textit{AdvisorOf}(\textit{Mina})$, $\textit{AdvisorOf}(\textit{AdvisorOf}(\textit{Mina}))$, ...

- A better idea: find directly the substitution that makes the premises of a rule match known facts.

</div>

---
layout: prism
heading: Unification and Generalized Modus Ponens
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.867em;">

- <span class="hl">Unification</span>: $\text{UNIFY}(p, q)$ returns a substitution $\theta$ that makes the two sentences identical, or fails if there is none.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.86em;">

| $p$ | $q$ | $\text{UNIFY}(p, q)$ |
|---|---|---|
| $\textit{Takes}(\textit{Mina}, c)$ | $\textit{Takes}(\textit{Mina}, \textit{AI})$ | $c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Mina}, c)$ | $x / \textit{Mina}$, $\;c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Jisu}, \textit{Art})$ | fail: $\textit{AI}$ and $\textit{Art}$ are different constants |

</div>

- <span class="hl">Generalized Modus Ponens</span>: if a substitution $\theta$ makes every premise $p_i$ of a rule identical to a known fact $p_i'$, infer the conclusion with $\theta$ applied.

$$\frac{p_1', \; p_2', \; \ldots, \; p_n', \quad (p_1 \land p_2 \land \cdots \land p_n \Rightarrow q)}{\text{SUBST}(\theta, q)}$$

- For our rule: the premises $\textit{Student}(x)$, $\textit{Takes}(x, c)$, $\textit{Hard}(c)$ match the facts $\textit{Student}(\textit{Mina})$, $\textit{Takes}(\textit{Mina}, \textit{AI})$, $\textit{Hard}(\textit{AI})$ with $\theta$ = $x / \textit{Mina}$, $c / \textit{AI}$. Infer $\textit{Busy}(\textit{Mina})$.
  - With $x / \textit{Jisu}$ the premise $\textit{Hard}(\textit{Art})$ matches no fact, so $\textit{Busy}(\textit{Jisu})$ is not inferred.

</div>

---
layout: prism
heading: "Exercise: Unification by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.98em;">

- Variables are lowercase ($x$, $y$, $z$) and constants are uppercase. Find the unifier of each pair, or explain why unification fails.

<div style="margin: 0.5rem auto 0 auto; width: 76%; font-size: 0.92em;">

| | $p$ | $q$ |
|---|---|---|
| (a) | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(\textit{Mina}, \textit{Jisu})$ |
| (b) | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(y, \textit{Hana})$ |
| &#40;c&#41; | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(y, \textit{MotherOf}(y))$ |
| (d) | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(x, \textit{Hana})$ |
| (e) | $\textit{Likes}(x, \textit{MotherOf}(x))$ | $\textit{Likes}(\textit{MotherOf}(z), z)$ |

</div>

- (f) In (d), the two sentences come from different rules of a knowledge base. How can the failure be avoided?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Unification by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- (a) $x / \textit{Jisu}$

- (b) $y / \textit{Mina}$, $\;x / \textit{Hana}$

- &#40;c&#41; $y / \textit{Mina}$, $\;x / \textit{MotherOf}(\textit{Mina})$. The first argument binds $y$, and then the second argument becomes $\textit{MotherOf}(\textit{Mina})$.

- (d) <span class="hl">Fail</span>. The first argument requires $x / \textit{Mina}$ and the second requires $x / \textit{Hana}$. One variable cannot be two different constants.

- (e) <span class="hl">Fail</span>. The first argument gives $x / \textit{MotherOf}(z)$. The second argument then requires $\textit{MotherOf}(\textit{MotherOf}(z)) = z$: the variable $z$ would have to contain itself. This is rejected by the <span class="hl">occur check</span>.

- (f) The two sentences use the name $x$ by accident. <span class="hl">Standardizing apart</span> renames the variables of one sentence before unification.
  - $\textit{Likes}(x_2, \textit{Hana})$ unifies with $\textit{Likes}(\textit{Mina}, x)$: $\;x_2 / \textit{Mina}$, $\;x / \textit{Hana}$.

- A unifier should be as general as possible. In (b), binding nothing more than necessary gives the <span class="hl">most general unifier</span>, and it is unique up to renaming of variables.

</div>

---
layout: prism
heading: "Lab: Unification in Python"
---

<div style="font-size: 0.879em;">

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

- <span class="hl">First-order logic</span> describes a world of objects, relations, and functions. Terms refer to objects, and atomic sentences state facts about them.

- <span class="hl">Quantifiers</span> state facts about all objects ($\forall$, usually with $\Rightarrow$) or about some object ($\exists$, usually with $\land$). The order of different quantifiers matters.

- Inference with quantifiers: <span class="hl">instantiation</span> replaces variables by ground terms, and <span class="hl">unification</span> finds the substitution that makes two sentences identical.

- <span class="hl">Generalized Modus Ponens</span> applies a rule to all facts that match its premises. With it, chaining and resolution carry over to first-order logic.

- <span class="hl">Next week (W07)</span>: planning and uncertainty
  - Session A: knowledge representation and classical planning
  - Session B: uncertainty, Bayes' rule, and naive Bayes
  - Reading: textbook Sections 10.1–10.2 and 11.1–11.2, and Sections 12.1–12.6

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
