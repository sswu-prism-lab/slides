---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 1
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-1-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 01: Introduction and Intelligent Agents</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">Intro and Intelligent Agents</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">Solving Problems by Searching</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">Local Search and Games</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">Game Search and CSPs</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">CSPs and Propositional Logic</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">Inference, First-Order Logic</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">What Is AI?</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Foundations and Turing Machines</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">History of AI</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">State of the Art, Risks and Benefits</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Agents and Environments</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Rationality</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Task Environments</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Agent Structures</p>
  </div>
</div>

---
layout: prism
heading: Who am I?
---

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig_01_01.JPG" style="height: 11rem; border-radius: 4px;" />
</div>

- Education
  - Ph.D. in Brain and Cognitive Engineering (Sep. 2017 ~ Aug. 2022)
    - Ph.D. Dissertation Title: Deep Representation Learning in Biomedicine
  - B.Sc. in Physics (Mar. 2013 ~ Feb. 2017)

- Work Experience
  - Data Scientist (Aug. 2022 ~ Aug. 2023)
    - Senior researcher, R&D/M&T Data Analytics, Data Intelligence, SK hynix Inc.
  - Assistant Professor (Sep. 2023 ~ Current)
    - Department of AI Convergence, Sungshin Women's University
    - 수정관 A-704; [e-mail](mailto:wjko@sungshin.ac.kr){style="color:#c2410c;"} | [Website](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline;"}
  
- Research Interests
  - Topological deep learning; Bayesian deep learning
  - 28 papers (16 papers as the main author) in biomedicine-related fields
    - [Google Scholar](https://scholar.google.com/citations?user=mzssJTUAAAAJ&hl=ko&oi=ao){style="color:#4285F4;"} | [ORCiD](https://orcid.org/0000-0001-7496-9007){style="color:#A6CE39;"}
  - New Basic Research Project (Outstanding Young Scientist) Program, National Research Foundation, Ministry of Science and ICT, Korea Government (about $400,000 over three years)

---
layout: prism
heading: What I Studied - Brain Signal Representation
---

<div class="absolute top-0 left-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig0.png" style="height: 23rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig1.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig2.png" style="height: 8rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: What I Studied - Neuroimaging Analysis
---

<div class="absolute top-0 left-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig3.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig5.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-15">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig9.png" style="height: 11.5rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-15">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig4.png" style="height: 11.5rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: What I Studied - Biomedical Data Mining
---

<div class="absolute top-0 left-10">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig6.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-10">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig7.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig8.png" style="height: 12rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-53">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig10.png" style="height: 12rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig12.png" style="height: 12rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: The Course in a Nutshell
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Title: Artificial Intelligence

- After finishing this course, students will understand how the main ideas of AI fit together: search, logic, probabilistic reasoning, decision making, and learning.

- Grading will be based on:
  - Two exams (40% for the midterm and 60% for the final exam)
  - No homework
  - Attendance (0%, Note that four or more absences will automatically result in the F grade)

- Text: Russell, Stuart and Norvig, Peter. _Artificial Intelligence: A Modern Approach_, 4th Edition. Pearson Education, 2022.
  - 번역서: 스튜어트 러셀, 피터 노빅. _인공지능: 현대적 접근방식_, 제4판.

- The lecture is given in English. Every deck has a Korean version (use the language button at the top right).

---
layout: prism
heading: "Course Schedule: Two Sessions per Week"
---

<div class="absolute left-10 right-10" style="top: 0; bottom: 0rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: start;">
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W01</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Introduction, History, Turing Machines</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Intelligent Agents and Environments</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W02</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Problem Formulation, Uninformed Search</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Informed Search: A*, Heuristics</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W03</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Local Search: Hill Climbing, Annealing, GA</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Games: Minimax, Alpha–Beta Pruning</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W04</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Monte Carlo Tree Search, Stochastic Games</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; CSPs: Definition, Constraint Propagation</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W05</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; CSPs: Backtracking Search and Heuristics</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Logical Agents, Propositional Logic</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W06</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Propositional Inference: Resolution, Chaining</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; First-Order Logic</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W07</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Knowledge Representation, Classical Planning</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Uncertainty: Bayes' Rule, Naive Bayes</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W08</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Midterm Exam</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Exam Solutions &amp; Feedback</span></span></div>
  </div>
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W09</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Bayesian Networks: Semantics, Construction</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Inference: Enumeration, Sampling</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W10</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Markov Models, Hidden Markov Models</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Utility, MDPs, Value Iteration</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W11</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Forms of Learning, Decision Trees</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Model Selection, Linear Models</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W12</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; k-NN, SVM, Ensemble Learning</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Neural Networks, Backpropagation</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W13</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; CNNs, RNNs, Generalization</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Reinforcement Learning: TD, Q-Learning</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W14</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; NLP and Large Language Models</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Computer Vision, AI Ethics and Safety</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W15</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Final Exam</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Exam Solutions &amp; Feedback</span></span></div>
    <p style="margin: 1.2rem 0 0 0; font-size: 0.85rem; color:#9aa0a6;">Each week has two 75-minute sessions (A and B).</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">What Is AI?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Four Approaches to AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Rational Agents</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Foundations and Turing Machines</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">History of AI</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">State of the Art, Risks and Benefits</span></p>
  </div>

</div>

---
layout: prism
heading: What Is AI? (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Humans and other animals can learn, perceive, and reason. We call this ability <span class="hl">intelligence</span>.

- <span class="hl">Artificial intelligence</span> (AI) studies how to build machines that show this ability.

- Researchers have not agreed on a single goal. Two questions separate the approaches:
  - Is the target <span class="hl">human performance</span> or an ideal standard called <span class="hl">rationality</span>?
  - Do we care about the internal <span class="hl">thought process</span> or only the external <span class="hl">behavior</span>?

<div style="margin: 1.2rem auto 0 auto; width: 70%; font-size: 0.9em;">

| | Like humans | Rationally |
|---|---|---|
| **Thinking** | Thinking humanly | Thinking rationally |
| **Acting** | Acting humanly | Acting rationally |

</div>

---
layout: prism
heading: What Is AI? (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Acting humanly</span>: the Turing test
  - A machine passes if a human who asks written questions cannot tell whether the answers come from a person or a machine.

- <span class="hl">Thinking humanly</span>: cognitive modeling
  - Build a program whose reasoning steps match those of humans, and test it against experiments from psychology and brain imaging.

- <span class="hl">Thinking rationally</span>: the laws of thought
  - Write knowledge in formal logic and derive correct conclusions. Probability extends this to uncertain knowledge.

- <span class="hl">Acting rationally</span>: the rational agent
  - An agent acts so as to achieve the best expected outcome. Correct inference is one useful tool, but not the only one.

---
layout: prism
heading: What Is AI? (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This course follows the <span class="hl">rational agent</span> approach, as the textbook does.
  - It is more general than the laws of thought, because good behavior does not always come from logical inference.
  - It can be defined mathematically, so we can design agents and prove that they achieve it.

- The <span class="hl">standard model</span>: we give the machine an objective, and it finds the behavior that achieves it.

- Perfect rationality is not feasible in complex environments, because the computation takes too long. Real agents have <span class="hl">limited rationality</span>.

- The standard model assumes the objective is fully and correctly specified. For real problems this is hard, which leads to the <span class="hl">value alignment problem</span>: the objective we put into the machine must match what we actually want.

---
layout: prism
heading: "Exercise: Four Approaches"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Decide which of the four approaches each system belongs to.

- (a) A chess engine that searches for the move with the best expected result.

- (b) A chatbot built so that people cannot tell it apart from a human in a text conversation.

- &#40;c&#41; A program that reproduces the response times and the errors of people in a memory experiment.

- (d) A theorem prover that derives conclusions from axioms with logical inference rules.

- (e) A self-driving car that chooses the route with the lowest expected travel time and risk.

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Four Approaches"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) <span class="hl">Acting rationally</span>. Only the quality of the chosen move matters, not whether a human would think the same way.

- (b) <span class="hl">Acting humanly</span>. The goal is behavior that looks human, which is the Turing test.

- &#40;c&#41; <span class="hl">Thinking humanly</span>. The program is judged by how well its internal process matches human data, including the mistakes.

- (d) <span class="hl">Thinking rationally</span>. The program follows the laws of thought and does not act in an environment.

- (e) <span class="hl">Acting rationally</span>. It chooses the action with the best expected outcome under uncertainty.

<div class="sub-item">

One system can fit two cells. A chess engine trained to imitate human players would be closer to acting humanly.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What Is AI?</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Foundations and Turing Machines</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Foundations of AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Turing Machines and the Halting Problem</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">History of AI</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">State of the Art, Risks and Benefits</span></p>
  </div>

</div>

---
layout: prism
heading: Foundations of AI (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI is built on questions that other fields asked first.

- <span class="hl">Philosophy</span>
  - Can formal rules produce valid conclusions? How does knowledge lead to action?

- <span class="hl">Mathematics</span>
  - What can be computed? How do we reason with uncertain information?
  - Logic, probability, and the theory of computation give AI its formal language.

- <span class="hl">Economics</span>
  - How should we decide to get the outcome we prefer, when others also decide and when the payoff comes later?
  - Utility theory, game theory, and Markov decision processes.

- <span class="hl">Neuroscience</span>
  - How does the brain process information? The neuron inspired artificial neural networks.

---
layout: prism
heading: Foundations of AI (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Psychology</span>
  - How do humans and animals think and act? Cognitive psychology views the brain as an information-processing device.

- <span class="hl">Computer engineering</span>
  - How can we build an efficient computer? AI needs both fast hardware and good software tools.

- <span class="hl">Control theory and cybernetics</span>
  - How can an artifact operate under its own control? A controller minimizes the error between the current state and the goal state.

- <span class="hl">Linguistics</span>
  - How does language relate to thought? This led to computational linguistics and natural language processing.

- In this course we focus on the parts from <span class="hl">mathematics</span> and <span class="hl">computer science</span>.

---
layout: prism
heading: Turing Machines (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Before asking whether a machine can think, we must ask what a machine can <span class="hl">compute</span>.

- In 1928 David Hilbert asked the decision problem (<span class="hl">Entscheidungsproblem</span>): is there a mechanical procedure that decides whether any given mathematical statement is provable?

- To answer it, Alan Turing defined in 1936 what a "mechanical procedure" is. His abstract machine has four parts:
  - A <span class="hl">tape</span> of cells, each holding one symbol, as long as needed
  - A <span class="hl">head</span> that reads and writes one cell at a time
  - A finite set of <span class="hl">states</span>, one of which is the current state
  - A <span class="hl">transition table</span>: (state, symbol read) → (symbol to write, move left or right, next state)

- The machine repeats one step: read, look up the table, write, move, change state. It stops when it reaches a halting state.

---
layout: prism
heading: Turing Machines (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Example: a machine that adds 1 to a binary number. The head starts on the leftmost digit. The blank symbol is written as _.

<div style="margin: 0.6rem auto 0 auto; width: 78%; font-size: 0.82em;">

| State | Read | Write | Move | Next state |
|---|---|---|---|---|
| right | 0 or 1 | same | R | right |
| right | _ | _ | L | carry |
| carry | 1 | 0 | L | carry |
| carry | 0 or _ | 1 | L | halt |

</div>

- In state <span class="hl">right</span> the head moves to the end of the number. In state <span class="hl">carry</span> it turns trailing 1s into 0s and the first 0 into 1.

- Trace for the input 1011: the tape becomes 1010, then 1000, then 1100, and the machine halts. 1011 + 1 = 1100.

---
layout: prism
heading: "Lab: A Turing Machine in Python"
---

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

---
layout: prism
heading: Turing Machines (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A transition table is finite, so it can be written as a string of symbols and placed on a tape.

- The <span class="hl">universal Turing machine</span> reads the description of any machine M and an input x from its tape, and then simulates M on x.
  - One fixed machine can do the work of every other machine.
  - The program has become data. This is the idea of the stored-program computer.

- The <span class="hl">Church–Turing thesis</span>: any function that can be computed by an effective procedure can be computed by a Turing machine.
  - It is a thesis and not a theorem, because "effective procedure" is an informal notion.
  - Every general model of computation proposed so far has turned out to be equivalent.

- For AI this means that if intelligence is a kind of computation, a computer is in principle enough to realize it.

---
layout: prism
heading: Turing Machines (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The <span class="hl">halting problem</span>: given a program P and an input x, decide whether P eventually stops on x.

- Turing proved that no program can solve it for all P and x. Sketch of the proof by contradiction:
  - Suppose a program H(P, x) always answers "halts" or "loops" correctly.
  - Build a program D(P): if H(P, P) answers "halts", loop forever. Otherwise stop.
  - Run D on itself. If D(D) halts, then H said "loops", so D(D) does not halt. If D(D) loops, then H said "halts", so D(D) halts.
  - Both cases are contradictions, so H cannot exist.

- This also answers Hilbert's question: no mechanical procedure decides every mathematical statement.

- Two lessons for AI
  - Some problems are <span class="hl">undecidable</span>. No algorithm solves them, however fast the computer is.
  - In practice <span class="hl">tractability</span> matters more: many decidable problems need time that grows exponentially with the input size.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What Is AI?</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Foundations and Turing Machines</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">History of AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">From the Birth of AI to Deep Learning</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">State of the Art, Risks and Benefits</span></p>
  </div>

</div>

---
layout: prism
heading: History of AI (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">The beginning (1943–1956)</span>
  - 1943: McCulloch and Pitts proposed a model of the artificial neuron and showed that networks of them can compute logical functions.
  - 1950: Turing's article "Computing Machinery and Intelligence" introduced the Turing test and the idea of machine learning.
  - 1956: The Dartmouth summer workshop, organized by John McCarthy and others, gave the field its name.

- <span class="hl">Early enthusiasm (1952–1969)</span>
  - Newell and Simon built the Logic Theorist and the General Problem Solver.
  - McCarthy defined the language Lisp in 1958.
  - Rosenblatt studied the perceptron and proved that its learning rule converges when a solution exists.
  - Programs solved puzzles, proved theorems, and played checkers. Researchers predicted human-level machines within a decade or two.

---
layout: prism
heading: History of AI (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">A dose of reality (1966–1973)</span>
  - Early programs worked on small examples but did not scale: the number of cases to search grows exponentially.
  - 1966: The ALPAC report criticized machine translation and funding was cut.
  - 1969: Minsky and Papert showed that a single-layer perceptron cannot represent some simple functions such as XOR.
  - 1973: The Lighthill report led to large cuts of AI funding in the United Kingdom.

- <span class="hl">Expert systems (1969–1986)</span>
  - Instead of general methods, encode the knowledge of human experts as rules for a narrow domain.
  - DENDRAL (molecular structure), MYCIN (blood infections), R1 (computer configuration at DEC)

- <span class="hl">The AI winter (late 1980s)</span>
  - Rules were hard to build and maintain, and the systems could not learn or handle uncertainty. Many companies failed to deliver on their promises.

---
layout: prism
heading: History of AI (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">The return of neural networks (1986–)</span>
  - The back-propagation algorithm made it possible to train networks with hidden layers.

- <span class="hl">Probabilistic reasoning and machine learning (1987–)</span>
  - AI adopted the scientific method: shared benchmarks, statistics, and rigorous experiments.
  - Hidden Markov models in speech recognition; Bayesian networks (Pearl, 1988) for reasoning under uncertainty

- <span class="hl">Big data (2001–)</span>
  - Very large data sets from the web made simple learning methods work much better.

- <span class="hl">Deep learning (2011–)</span>
  - 2012: A deep convolutional network won the ImageNet competition by a large margin.
  - 2016: AlphaGo defeated the professional Go player Lee Sedol.
  - 2017: The Transformer architecture; from 2022, large language models reached the general public.

<div class="sub-item">

The last items are newer than the textbook, which was written in 2020.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What Is AI?</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Foundations and Turing Machines</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">History of AI</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">State of the Art, Risks and Benefits</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What AI Can Do Today</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Risks and Benefits</span></p>
  </div>

</div>

---
layout: prism
heading: The State of the Art
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- What can AI do today? Some examples, each linked to a week of this course:

- <span class="hl">Game playing</span>: programs beat the best humans at chess, Go, and poker. (W03–W04)

- <span class="hl">Planning and scheduling</span>: logistics, factory scheduling, and spacecraft operations. (W07)

- <span class="hl">Robotic vehicles</span>: cars and drones that drive and fly under their own control. (W10, W13)

- <span class="hl">Medicine and science</span>: diagnosis from medical images; prediction of protein structure. (W11–W13)

- <span class="hl">Language</span>: machine translation, speech recognition, and assistants based on large language models. (W14)

- <span class="hl">Image understanding</span>: object recognition, image captioning, and image generation. (W13–W14)

<div class="sub-item">

Most of these systems combine several ideas: search, probabilistic models, and learning.

</div>

---
layout: prism
heading: Risks and Benefits of AI
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Benefits</span>: AI can take over repetitive and dangerous work, and can speed up research in medicine, energy, and climate science.

- <span class="hl">Risks</span> that already exist
  - Lethal autonomous weapons
  - Surveillance and persuasion on a large scale
  - Biased decision making, when the data or the objective is biased
  - Impact on employment
  - Errors in safety-critical applications such as driving and medicine
  - Use of AI in cyberattacks

- A longer-term question is how to keep control over systems that are more capable than humans.
  - A machine that pursues a wrongly specified objective very well is dangerous.
  - This is why the value alignment problem matters. We return to it in W14.

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI can be defined in four ways. This course takes the view of <span class="hl">acting rationally</span>: an agent should do the right thing, given what it knows.

- AI builds on philosophy, mathematics, economics, neuroscience, psychology, computer engineering, control theory, and linguistics.

- The <span class="hl">Turing machine</span> defines what computation is. A universal machine can run any program, but some problems, such as the halting problem, cannot be solved by any program.

- The history of AI has cycles of optimism and disappointment. The field moved from hand-written rules toward probability and learning from data.

- Powerful AI brings both benefits and risks. The objective we give to a machine must match what we actually want.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 01 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Agents and Environments · Rationality · Task Environments · Agent Structures</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Agents and Environments</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Agents, Percepts, Actions</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Vacuum World</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Rationality</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Task Environments</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Agent Structures</span></p>
  </div>

</div>

---
layout: prism
heading: Agents and Environments (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- An <span class="hl">agent</span> is anything that perceives its <span class="hl">environment</span> through <span class="hl">sensors</span> and acts on it through <span class="hl">actuators</span>.

<svg viewBox="0 0 640 170" style="width: 62%; display: block; margin: 0.2rem auto 0 auto;">
  <defs><marker id="ag-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#4a6fa5"/></marker></defs>
  <rect x="20" y="20" width="250" height="130" rx="10" fill="none" stroke="#5c60a8" stroke-width="2"/>
  <text x="145" y="44" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #5c60a8;">Agent</text>
  <rect x="170" y="56" width="84" height="30" rx="6" fill="none" stroke="#4a6fa5" stroke-width="1.5"/>
  <text x="212" y="76" text-anchor="middle" style="font-size: 13px; fill: currentColor;">Sensors</text>
  <rect x="170" y="106" width="84" height="30" rx="6" fill="none" stroke="#4a6fa5" stroke-width="1.5"/>
  <text x="212" y="126" text-anchor="middle" style="font-size: 13px; fill: currentColor;">Actuators</text>
  <rect x="40" y="76" width="84" height="40" rx="6" fill="none" stroke="#4ba08f" stroke-width="1.5"/>
  <text x="82" y="101" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #4ba08f;">?</text>
  <path d="M170 71 H140 Q124 71 124 86" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <path d="M124 106 Q124 121 140 121 H170" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <rect x="440" y="20" width="180" height="130" rx="10" fill="none" stroke="#9aa0a6" stroke-width="2"/>
  <text x="530" y="90" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #9aa0a6;">Environment</text>
  <path d="M440 71 H254" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <text x="347" y="63" text-anchor="middle" style="font-size: 13px; fill: currentColor;">Percepts</text>
  <path d="M254 121 H440" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <text x="347" y="141" text-anchor="middle" style="font-size: 13px; fill: currentColor;">Actions</text>
</svg>

- A <span class="hl">percept</span> is what the agent senses at one moment. The <span class="hl">percept sequence</span> is the complete history of everything it has perceived.

- The <span class="hl">agent function</span> maps any percept sequence to an action: $f: \mathcal{P}^* \rightarrow \mathcal{A}$
  - The agent function is an abstract mathematical description.
  - The <span class="hl">agent program</span> is a concrete implementation of it, running on a physical system.

---
layout: prism
heading: Agents and Environments (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.35fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The <span class="hl">vacuum world</span>: two squares A and B. Each square is either clean or dirty.
  - Percept: the current location and whether it is dirty, for example &#91;A, Dirty&#93;
  - Actions: Left, Right, Suck, NoOp (do nothing)

- A simple agent function: if the current square is dirty, suck. Otherwise move to the other square.

- The table on the right shows a part of this agent function. It grows without end as the percept sequence gets longer.

- Is this a good agent? To answer, we must first say what "good" means.

</div>
<div style="font-size: 0.8em; margin-top: 0.5rem;">

| Percept sequence | Action |
|---|---|
| &#91;A, Clean&#93; | Right |
| &#91;A, Dirty&#93; | Suck |
| &#91;B, Clean&#93; | Left |
| &#91;B, Dirty&#93; | Suck |
| &#91;A, Clean&#93;, &#91;A, Clean&#93; | Right |
| &#91;A, Clean&#93;, &#91;A, Dirty&#93; | Suck |
| ... | ... |

</div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Agents and Environments</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Rationality</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Performance Measures</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Rationality vs. Omniscience</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Task Environments</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Agent Structures</span></p>
  </div>

</div>

---
layout: prism
heading: Rationality (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- A <span class="hl">performance measure</span> evaluates the sequence of environment states that the agent's actions produce.
  - It measures what we actually want to happen in the environment, not how we think the agent should behave.
  - Example: "amount of dirt sucked" can be maximized by dumping the dirt and cleaning it again. "Number of clean squares at each time step" is better.

- What is rational at a given time depends on four things:
  - The performance measure that defines success
  - The agent's prior knowledge of the environment
  - The actions that the agent can perform
  - The agent's percept sequence to date

<div class="theorem-box" style="margin: 0.6rem auto 0 auto;">
<div class="theorem-box-title">Rational agent</div>
<div class="theorem-box-body">

For each possible percept sequence, a rational agent selects an action that is expected to maximize its performance measure, given the percept sequence and its built-in knowledge.

</div>
</div>

</div>

---
layout: prism
heading: Rationality (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Rationality is not <span class="hl">omniscience</span>.
  - An omniscient agent knows the actual outcome of its actions. That is impossible in reality.
  - Rationality maximizes <span class="hl">expected</span> performance. A rational choice can still turn out badly.

- A rational agent <span class="hl">gathers information</span>.
  - Looking both ways before crossing a road is an action taken to change future percepts.

- A rational agent <span class="hl">learns</span> from what it perceives.
  - Its prior knowledge may be incomplete or wrong, and the environment may change.

- An agent is <span class="hl">autonomous</span> to the extent that its behavior depends on its own experience and not only on the knowledge of its designer.

- The vacuum agent of the previous slide is rational only under some assumptions. Change the assumptions in the playground and see when it stops being rational.

</div>

---
layout: prism
heading: "Playground: The Vacuum World"
---

<VacuumPlayground lang="en" />

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Agents and Environments</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Rationality</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Task Environments</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">PEAS Description</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Properties of Task Environments</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Agent Structures</span></p>
  </div>

</div>

---
layout: prism
heading: "Task Environments: PEAS"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- To design an agent, first specify its <span class="hl">task environment</span>: the problem to which the agent is the solution.

- <span class="hl">PEAS</span>: Performance measure, Environment, Actuators, Sensors

- Example: an automated taxi

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| | Description |
|---|---|
| **P**erformance | Safe, fast, legal, comfortable trip; low cost; small impact on other road users |
| **E**nvironment | Roads, other traffic, pedestrians, weather, passengers |
| **A**ctuators | Steering, accelerator, brake, signals, horn, display |
| **S**ensors | Cameras, radar, GPS, speedometer, odometer, engine sensors, microphone |

</div>

- The items of the performance measure often conflict (fast versus safe). The designer must decide how to trade them off.

---
layout: prism
heading: Properties of Task Environments (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Fully observable</span> vs. <span class="hl">partially observable</span>
  - Do the sensors give the complete state of the environment that is relevant to the choice of action?
  - A chess program sees the whole board. A taxi cannot see around a corner.

- <span class="hl">Single-agent</span> vs. <span class="hl">multiagent</span>
  - Are there other agents whose behavior depends on ours? They can be competitive (chess) or cooperative (cars avoiding collisions).

- <span class="hl">Deterministic</span> vs. <span class="hl">nondeterministic</span>
  - Is the next state completely determined by the current state and the action?
  - If the uncertainty is described with probabilities, the environment is called <span class="hl">stochastic</span>.

- <span class="hl">Episodic</span> vs. <span class="hl">sequential</span>
  - In an episodic environment each decision is independent of the earlier ones (classifying one image at a time).
  - In a sequential environment the current decision affects all future decisions (chess, driving).

---
layout: prism
heading: Properties of Task Environments (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Static</span> vs. <span class="hl">dynamic</span>: does the environment change while the agent is deciding?

- <span class="hl">Discrete</span> vs. <span class="hl">continuous</span>: applies to the state, to time, and to the percepts and actions.

- <span class="hl">Known</span> vs. <span class="hl">unknown</span>: does the agent know the rules of the environment?

<div style="margin: 0.5rem auto 0 auto; width: 100%; font-size: 0.7em;">

| Task environment | Observable | Agents | Deterministic | Episodic | Static | Discrete |
|---|---|---|---|---|---|---|
| Crossword puzzle | Fully | Single | Deterministic | Sequential | Static | Discrete |
| Chess with a clock | Fully | Multi | Deterministic | Sequential | Semi | Discrete |
| Poker | Partially | Multi | Stochastic | Sequential | Static | Discrete |
| Taxi driving | Partially | Multi | Stochastic | Sequential | Dynamic | Continuous |
| Medical diagnosis | Partially | Single | Stochastic | Sequential | Dynamic | Continuous |

</div>

- "Semi" means semidynamic: the environment itself does not change, but the score depends on time. Taxi driving is the hard case on every property.

---
layout: prism
heading: "Exercise: PEAS and Properties"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Consider a <span class="hl">robot vacuum cleaner</span> that cleans the floor of a real apartment.

- (a) Write its PEAS description: performance measure, environment, actuators, and sensors.

- (b) Classify its task environment along six properties: observable, agents, deterministic, episodic, static, discrete.

- &#40;c&#41; Compare with the two-square vacuum world. Which properties changed?

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: PEAS and Properties"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) One possible PEAS description
  - Performance: area cleaned, time and battery used, no collisions, no damage to furniture
  - Environment: rooms, furniture, carpets, dirt, people and pets
  - Actuators: wheels, brushes, suction motor
  - Sensors: bump sensor, cliff sensor, dirt sensor, camera or lidar, battery level

- (b) <span class="hl">Partially observable</span> (it senses only its surroundings), <span class="hl">single-agent</span> (people and pets can be treated as part of the environment), <span class="hl">nondeterministic</span> (wheels slip, dirt appears), <span class="hl">sequential</span>, <span class="hl">dynamic</span>, <span class="hl">continuous</span>

- &#40;c&#41; The two-square world with a location sensor is deterministic, static, and discrete, and the agent needs no map. In the apartment the robot must estimate where it is and remember where it has cleaned.

<div class="sub-item">

Other answers are acceptable if the reasoning is consistent. For example, a pet that reacts to the robot makes the environment multiagent.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Agents and Environments</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Rationality</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Task Environments</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Agent Structures</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Reflex and Model-Based Agents</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Goal-Based, Utility-Based, Learning Agents</span></p>
  </div>

</div>

---
layout: prism
heading: Agent Structures (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- agent = <span class="hl">architecture</span> + <span class="hl">program</span>
  - The architecture is the computing device with its sensors and actuators.
  - The agent program takes the current percept as input and returns an action.

- The simplest program is a <span class="hl">table-driven agent</span>: store the whole agent function as a lookup table indexed by the percept sequence.

- With $|\mathcal{P}|$ possible percepts and a lifetime of $T$ steps, the table needs $\sum_{t=1}^{T} |\mathcal{P}|^{t}$ entries.
  - Even for chess the table would need at least $10^{150}$ entries.
  - The number of atoms in the observable universe is less than $10^{80}$.

- The key challenge of AI is to produce rational behavior from a small program instead of a huge table.

---
layout: prism
heading: Agent Structures (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A <span class="hl">simple reflex agent</span> selects an action from the current percept only and ignores the percept history.
  - It uses <span class="hl">condition–action rules</span>: if the car in front is braking, then start braking.
  - The vacuum agent "if dirty then Suck, else move" is a simple reflex agent with a program of three lines.

- It works only if the correct decision can be made from the current percept, that is, if the environment is fully observable.

- Under partial observability it often fails.
  - Remove the location sensor from the vacuum agent. The percept is only Dirty or Clean.
  - On a clean square, a fixed rule must always answer Left or always Right, so the agent can get stuck forever at a wall.
  - Choosing the direction at random avoids the infinite loop, but it is rarely the rational choice.

- A simple reflex agent has no memory. To do better, the agent must keep track of the part of the world it cannot see now.

---
layout: prism
heading: Agent Structures (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A <span class="hl">model-based reflex agent</span> keeps an <span class="hl">internal state</span> that summarizes the percept history.

- To update the state it needs two kinds of knowledge:
  - A <span class="hl">transition model</span>: how the world changes over time, both by itself and as a result of the agent's actions
  - A <span class="hl">sensor model</span>: how the state of the world is reflected in the percepts

- At each step the agent
  - updates its internal state from the old state, the last action, and the new percept,
  - then applies condition–action rules to the internal state.

- The internal state is the agent's best guess. It cannot be exact under partial observability.
  - A vacuum agent can remember "square B was clean when I left it".
  - If dirt can come back, that memory becomes wrong after a while.

- Later in the course: Bayesian networks and hidden Markov models are ways to maintain such a state with probabilities (W09–W10).

</div>

---
layout: prism
heading: "Lab: Reflex vs. Model-Based Agent"
---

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

---
layout: prism
heading: Agent Structures (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A <span class="hl">goal-based agent</span> also has a description of the situations it wants to reach.
  - It asks "what will happen if I do this?" and "will that achieve my goal?"
  - Finding action sequences that reach a goal is the topic of search and planning (W02–W07).

- A <span class="hl">utility-based agent</span> has a <span class="hl">utility function</span> that scores how desirable each state is.
  - A goal only separates good states from bad ones. Utility allows trade-offs: faster or safer, cheaper or more reliable.
  - Under uncertainty the agent maximizes <span class="hl">expected utility</span> (W10).

- A <span class="hl">learning agent</span> improves each of these with experience. It has four components:
  - <span class="hl">Performance element</span>: selects actions (any of the agent types above)
  - <span class="hl">Critic</span>: tells how well the agent is doing with respect to a fixed performance standard
  - <span class="hl">Learning element</span>: uses the feedback of the critic to change the performance element
  - <span class="hl">Problem generator</span>: suggests exploratory actions that lead to new experience

- Learning from data is the topic of W11–W13.

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- An <span class="hl">agent</span> perceives and acts in an environment. The agent function maps percept sequences to actions, and the agent program implements it.

- A <span class="hl">rational agent</span> maximizes the expected value of the performance measure, given what it has perceived so far.

- A task environment is specified by <span class="hl">PEAS</span> and classified by its properties: observable, agents, deterministic, episodic, static, discrete, known.

- Agent programs: simple reflex, model-based reflex, goal-based, utility-based. All of them can become learning agents.

- <span class="hl">Next week (W02)</span>: Solving problems by searching
  - Session A: problem formulation and uninformed search (breadth-first, uniform-cost, depth-first)
  - Session B: informed search (A* and heuristic functions)
  - Reading: textbook Chapter 3, Sections 3.1–3.6

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
