---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 1
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-1-ko/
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
  <h1 style="color:#5c60a8; font-size: 3rem; font-weight: bold; margin: 0rem;">Introduction to AI Convergence</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 01: What Is AI, and Where Are We Going?</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">What Is AI?</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">Using AI Well at University</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">Brain and Computer</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">The Evolution of Intelligence</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">How the Brain Learns</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">How Machines Learn</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">Vision and Language</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">Midterm Exam</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">Large Language Models</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">Building with AI</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">Open Models and the Ecosystem</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">Limits and Responsibility</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">AI Convergence in Practice</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">Team Project Presentations I</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">Team Project Presentations II</span></p>
  </div>
</div>

---
layout: prism
heading: "This Week: Two Sessions"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session A</span> <span style="color:#9aa0a6;">(Tue, 75 min, lecture)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">About This Course</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">What Is AI?</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI Convergence and the Road Ahead</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Getting Set Up and a First Conversation</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Accounts and settings</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Touring the lecture notes</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Comparing two AI tools</p>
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
heading: What I Study
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.6rem;">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aic/prism-research-overview.png" style="max-height: 21.5rem; max-width: 100%; border-radius: 6px; background: #fff;" />
  <p style="margin: 0; font-size: 0.85rem; color:#9aa0a6;">PRISM Lab: deep representation learning for biomedical data. More in Week 13.</p>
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

<div style="font-size: 0.95em;">

- Title: Introduction to AI Convergence, the first major course for first-year students

- After finishing this course, you will be able to:
  - <span class="hl">Tell the story</span> of how intelligence arose and how AI started from the study of the brain
  - <span class="hl">Explain intuitively</span> what today's AI can and cannot do
  - <span class="hl">Use AI tools</span> for studying, writing, and building, and <span class="hl">verify the results yourself</span>

- Grading (100 points):
  - Midterm exam 30, weekly lab submissions 30 (3 points × 10), team project 40
  - There are no points for attendance.

- There is <span class="hl">no textbook</span>. Lecture notes in Korean and English take its place.

</div>

---
layout: prism
heading: "Course Schedule: Two Sessions per Week"
---

<div class="absolute left-10 right-10" style="top: 0; bottom: 0rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: start;">
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W01</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; What is AI, and where are we going?</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Getting set up, a first conversation</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W02</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Using AI well at university</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Good questions, hunting hallucinations</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W03</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Brain and computer</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Studying with AI</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W04</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; The evolution of intelligence</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Researching with AI</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W05</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; How the brain learns</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Writing in English with AI</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W06</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; How machines learn</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Training a model without code</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W07</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Vision and language</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Multimodal tools</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W08</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Midterm exam</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Exam review, team project briefing</span></span></div>
  </div>
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W09</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; How large language models work</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Prompt design in depth</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W10</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Building with AI</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; A web page made by talking</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W11</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Open models and the ecosystem</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Trying open models</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W12</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Limits and responsibility</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Agents and automation</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W13</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; AI convergence in practice, and your path</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Project workshop</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W14</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Team project presentations I</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Team project presentations I</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W15</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Team project presentations II</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Wrap-up</span></span></div>
    <p style="margin: 1.2rem 0 0 0; font-size: 0.85rem; color:#9aa0a6;">Each week has two 75-minute sessions: A is a lecture (Tue), B is a lab (Thu).</p>
  </div>
</div>

---
layout: prism
heading: How Classes Run
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Tuesday (Session A)</span> is a lecture and <span class="hl">Thursday (Session B)</span> is a lab. Class time is 09:00–10:15.
  - On Thursday you work hands-on with AI tools on Tuesday's concepts, in pairs.
  - Bring <span class="hl">your own laptop</span> on Thursdays. You are free to choose the AI tools; no paid plan is needed.

- Classes are taught in <span class="hl">English</span>. Slides and lecture notes come in <span class="hl">both Korean and English</span>.
  - The 🌐 button at the top right of each slide switches the language.

- This course <span class="hl">assumes</span> that you use AI tools. You do not hide it; you state how you used them.
  - Three rules to remember: <span class="hl">disclose, verify, take responsibility</span>. Details come in Week 2.

- Announcements are posted on the LMS. For questions or a meeting, send an email.

</div>

---
layout: prism
heading: The Lecture Notes
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The lecture notes replace the textbook: [sswu-prism-lab.github.io/slides/notes/introduction-to-ai-convergence-2027/](https://sswu-prism-lab.github.io/slides/notes/introduction-to-ai-convergence-2027/)

<div style="margin: 0.8rem auto 0 auto; width: 88%; font-size: 0.82em;">

| Element | How to use it |
|---|---|
| Overview page | Today's questions, the schedule, and a table of terms. Read it before class |
| Playground | A small tool for checking a concept by changing values yourself |
| Think about it | Answer by yourself for 3–5 minutes, then open the solution |
| Lab guide | Goals, steps, and what to submit for Thursday. Read it before the lab |
| Language switch | The link at the top of each page shows the same page in the other language |

</div>

- Recommended order: overview page → Tuesday lecture → notes and "Think about it" → lab guide → Thursday lab

---
layout: prism
heading: Today's Questions
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- What must something be able to do before we say it has <span class="hl">intelligence</span>?

- How are artificial intelligence, machine learning, deep learning, and generative AI <span class="hl">related</span>?

- What is <span class="hl">AI convergence</span>, and what will you learn over the next four years?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">What Is AI?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What is intelligence?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Four views of AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The map of terms</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Narrow AI and general AI</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI Convergence and the Road Ahead</span></p>
  </div>

</div>

---
layout: prism
heading: "Exercise: What Requires Intelligence?"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Choose every item that you think <span class="hl">requires intelligence</span>, and rank them starting with the hardest.

- (a) Beating the world champion at chess

- (b) Finding one sock in a messy room and picking it up

- &#40;c&#41; Laughing at a joke you hear for the first time

- (d) Solving a math equation

- (e) Walking down a crowded street without bumping into people

<div class="sub-item">

Take 3 minutes. Compare your ranking with your neighbor's.

</div>

---
layout: prism
heading: "Solution: Moravec's Paradox"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- There is no single right answer. The point is that what is <span class="hl">hard for people</span> and what is <span class="hl">hard for machines</span> are different.

- People find (a) and (d) hard, and do (b) and (e) without thinking.

- For machines it was the reverse. They were good at chess and equations early on, while picking up a sock and walking down a crowded street stayed very hard for a long time.

- This is called <span class="hl">Moravec's paradox</span>. Seeing, walking, and grasping feel easy because long evolution refined them. Their difficulty is invisible to us.

<div class="sub-item">

So "intelligence = solving hard problems" is not enough as a definition: what counts as hard depends on whom you ask.

</div>

</div>

---
layout: prism
heading: What Is Intelligence?
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- It is hard to define intelligence in one sentence. Psychologists, philosophers, and engineers use different definitions. In this course we use a <span class="hl">working definition</span>.

<div style="margin: 1.4rem auto 0 auto; width: 82%; border: 1.5px solid #6b74b3; border-radius: 10px; padding: 0.7rem 1.2rem; background: rgba(107,116,179,0.07); font-size: 1.02em; line-height: 1.6;">
<b>Intelligence</b> is the ability to grasp a situation and choose actions that fit a goal.<b></b><br/>
<b>Artificial intelligence</b> is the field of making machines that have that ability.<b></b>
</div>

- The definition has three elements:
  - <span class="hl">Grasping the situation</span>: seeing, hearing, and reading to know what is going on now
  - <span class="hl">A goal</span>: there is something to achieve
  - <span class="hl">Choosing an action</span>: picking, among possible actions, one that fits the goal

- We return to this definition in Week 4, when we ask why intelligence arose at all.

</div>

---
layout: prism
heading: Four Views of AI
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- What researchers were "trying to build" can be sorted by two questions.
  - Is the standard <span class="hl">the human</span> or <span class="hl">rationality</span>? Do we look at <span class="hl">thinking</span> or at <span class="hl">behavior</span>?

<div style="margin: 0.9rem auto 0 auto; width: 92%; font-size: 0.82em;">

| | Like a human | Rationally |
|---|---|---|
| **Thinks** | Imitates the human thought process | Reasons by the rules of logic |
| **Acts** | Behaves indistinguishably from a person | Chooses the action that best serves the goal |

</div>

- <span class="hl">Acting like a human</span>: the Turing test (Week 3). <span class="hl">Thinking like a human</span>: cognitive science, where Part 2 of this course starts.

- <span class="hl">Acting rationally</span> is the mainstream view in AI engineering today. <span class="hl">Rational</span> means making the choice that best serves the goal, given what is known.

- The four views are less competing answers than <span class="hl">different questions</span>.

</div>

---
layout: prism
heading: The Map of Terms (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- The news uses these four terms almost interchangeably, but <span class="hl">each larger one contains the smaller ones</span>.

<div style="display: grid; grid-template-columns: 17rem 1fr; column-gap: 2rem; align-items: center; margin-top: 0.8rem;">
<div><div style="border: 1.5px solid #6b74b3; border-radius: 14px; background: #eef0fa; padding: 0.3rem 0.6rem 0.45rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0.25rem;">Artificial intelligence (AI)</div><div style="border: 1.5px solid #6b74b3; border-radius: 12px; background: #dde1f4; padding: 0.3rem 0.6rem 0.45rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0.25rem;">Machine learning</div><div style="border: 1.5px solid #6b74b3; border-radius: 10px; background: #c7cdec; padding: 0.3rem 0.6rem 0.45rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0.25rem;">Deep learning</div><div style="border: 1.5px solid #6b74b3; border-radius: 8px; background: #aab2e0; padding: 0.3rem 0.6rem 0.3rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0rem;">Generative AI</div></div></div></div></div></div>
<div style="font-size: 0.8em;">

| Term | Meaning |
|---|---|
| **AI** | The whole field of making machines do things that require intelligence |
| **Machine learning** | The rules are learned from data instead of written by people |
| **Deep learning** | Machine learning with neural networks stacked in many layers |
| **Generative AI** | AI that produces new text, images, or sound |

</div>
</div>

- There is also AI that is not machine learning: <span class="hl">rule-based AI</span>, in which people write the knowledge and rules in directly. Most early AI worked this way.

</div>

---
layout: prism
heading: The Map of Terms (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Writing the rules vs. having them learned

<div style="margin: 0.8rem auto 0 auto; width: 94%; font-size: 0.8em;">

| | Traditional programming | Machine learning |
|---|---|---|
| **People provide** | Rules and data | Data and example answers |
| **The computer produces** | Answers | Rules (a model) |
| **Example** | A person writes "if the subject contains 'free', it is spam" | Show many spam and normal emails; the computer finds how to tell them apart |

</div>

- The term "machine learning" was popularized in 1959 by Arthur Samuel. His checkers program improved as it played more games and came to play better than its maker.

- What results from learning on data is called a <span class="hl">model</span>. A model takes an input and gives an output.

</div>

---
layout: prism
heading: "Exercise: Rules for a Cat"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- You want a program that decides whether a photo contains a cat.

- Suppose <span class="hl">a person writes the rules directly</span>, without machine learning. What rules would be needed?

- Write just three rules.

- For each rule, think of a photo on which it <span class="hl">fails</span>.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Rules for a Cat"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 92%; font-size: 0.82em;">

| Rule | Where it fails |
|---|---|
| "It has two pointed ears" | Folded ears, hidden ears, foxes and dogs |
| "It has whiskers" | Photos too small to show whiskers, other animals with whiskers |
| "It has fur and four legs" | Curled up with legs hidden, hairless cats, dogs |

</div>

- The more rules you add, the more exceptions appear. And it is unclear how to write "pointed ear" in terms of pixel numbers.

- We recognize a cat at a glance, but <span class="hl">we cannot put into words how we do it</span>.

- For such a task it works far better to show many cat photos and <span class="hl">let the machine learn</span>. This is why machine learning is needed.

---
layout: prism
heading: "Playground: The AI Map"
---

<AiMapPlay lang="en" />

---
layout: prism
heading: Narrow AI and General AI
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Most AI built so far is <span class="hl">narrow AI</span>: it does one fixed task well.
  - An AI that plays Go only plays Go. An AI that classifies photos cannot translate.

- <span class="hl">Artificial general intelligence (AGI)</span> refers to AI that handles many kinds of tasks, as a person does.

- Today's conversational AI writes, translates, codes, and answers questions with a single model, which has blurred this distinction. Researchers disagree on how close this is to AGI. We return to it in Week 12.

- The <span class="hl">AI effect</span>: once a machine manages to do something, people soon regard it as "not real intelligence". It happened with chess, character reading, and route finding.

<div class="sub-item">

This is why the range of things the term "artificial intelligence" refers to shifts over time.

</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What Is AI?</span></p>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI Convergence and the Road Ahead</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What is AI convergence?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Examples</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Three abilities</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Curriculum roadmap</span></p>
  </div>

</div>

---
layout: prism
heading: What Is AI Convergence?
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Our department is the Department of AI <span class="hl">Convergence</span>, not the "Department of AI".

- <span class="hl">AI convergence</span> means combining AI with knowledge of another field to solve that field's problems. It is often written <span class="hl">AI + X</span>: medicine, science, manufacturing, finance, education, the arts.

- The key point: <span class="hl">AI is a tool, and the problems to solve are in each field.</span>
  - If you know only AI, you do not know what needs solving.
  - If you know only the field, you do not know what AI makes possible.
  - Someone who knows both finds problems that are worth solving and can be solved.

<div class="sub-item">

AI is a powerful hammer. To build a house, hammering is not enough: what to build is decided by someone who knows how a house stands up.

</div>

</div>

---
layout: prism
heading: Examples of AI Convergence
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 98%; font-size: 0.76em;">

| Field (X) | What AI does | Where field knowledge is needed |
|---|---|---|
| Medicine | Finds lesions in images to assist reading | Which findings matter clinically, and what a misdiagnosis costs |
| Science | Predicts the 3D structure of a protein from its sequence | Verifying the prediction by experiment |
| Manufacturing | Spots early signs of defects in process data | Which sensor values are meaningful, and how the process can change |
| Education | Translates, and explains at the learner's level | What should be taught, and where learners get stuck |
| Arts and content | Produces drafts of text, images, and music | Judging what makes a good work |

</div>

- Researchers who built AI that predicts protein structure received the <span class="hl">2024 Nobel Prize in Chemistry</span>. AI has become a tool for long-standing problems in other disciplines.

- My own research is AI convergence too: deep learning on brain images and brain signals to help diagnose disease.

---
layout: prism
heading: Three Abilities for AI Convergence
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 98%; font-size: 0.8em;">

| Ability | What it involves | Where you mainly learn it |
|---|---|---|
| **Understanding and handling AI** | Mathematics, programming, machine learning and deep learning | Major courses |
| **Understanding a field** | The knowledge and language of the field the problem belongs to | Convergence courses, other majors, projects |
| **Defining problems and verifying results** | Deciding what to solve and checking that the result is right | Every lab and project, including this course |

</div>

- The third ability matters <span class="hl">more</span> as AI advances.

- The more easily AI produces plausible answers, the more we need <span class="hl">people who can judge whether those answers are right</span>. Week 2 covers this in detail.

---
layout: prism
heading: "Exercise: Your Field X"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Choose a field X that interests you.
  - For example: music, sports, fashion, the environment, games, law, psychology

- Write one sentence for each of the following.

- (1) One problem in that field that AI might help with

- (2) One reason why AI alone is not enough to solve it and <span class="hl">field knowledge is needed</span>

<div class="sub-item">

Take 4 minutes. Keep your answer: we use it again when choosing a team project topic in Week 10.

</div>

---
layout: prism
heading: "Solution: Your Field X"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- There is no single right answer. Here is one example.

- <span class="hl">Field</span>: sports (baseball)

- <span class="hl">A problem AI might help with</span>: spotting early signs of rising injury risk in a pitcher's video and records

- <span class="hl">Why field knowledge is needed</span>: which changes in motion relate to injury, and what the player and team can actually change in response to the warning, must be judged by people who know baseball and sports medicine.

<div class="sub-item">

Good answers have two things in common: the problem is specific, and it is clear who uses the AI's result and how.

</div>

---
layout: prism
heading: Curriculum Roadmap
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 96%; font-size: 0.78em;">

| When | Course | Relation to this course |
|---|---|---|
| Year 1, semester 1 | **Introduction to AI Convergence** | The overall map and story, using AI tools |
| Year 1, semester 1 | Python programming | The coding syntax this course leaves out |
| Year 1, semester 2 | Mathematics for AI | Neural networks and learning, with formulas |
| Year 2, semester 1 | Artificial Intelligence | Search, logic, and learning algorithms |
| Year 2, semester 2 | Machine Learning | Learning, generalization, and overfitting in earnest |
| Year 3, semester 1 | Advanced Machine Learning | Deeper theory and methods |
| Year 3, semester 1 | Deep Learning | Designing and training multi-layer networks |

</div>

- When a formula or code appears in this course, it is fine to note "so this exists" and move on.

- What you must take away is two things: <span class="hl">the overall map</span> and <span class="hl">the habit of verifying</span>.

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

- <span class="hl">Intelligence</span> is the ability to grasp a situation and choose actions that fit a goal. What is easy for people can be hard for machines.

- Views of AI divide along two questions: <span class="hl">like a human or rationally</span>, and <span class="hl">thinking or acting</span>.

- <span class="hl">AI ⊃ machine learning ⊃ deep learning</span>, and today's generative AI is mostly built with deep learning. Machine learning has the rules learned from data instead of written by people.

- <span class="hl">AI convergence</span> combines AI with field knowledge to solve the field's problems. AI is the tool; the problems are in the field.

- It requires three abilities: handling AI, understanding a field, and <span class="hl">defining problems and verifying results</span>.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 01 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Getting Set Up and a First Conversation</p>
</div>

---
layout: prism
heading: "Lab: Goals and Schedule"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.15fr 1fr; column-gap: 2rem; align-items: start;">
<div>

- Create the <span class="hl">AI tool accounts</span> you will use this semester and check their privacy settings.

- Try the features of the <span class="hl">lecture-notes site</span>.

- Ask <span class="hl">two tools</span> the same question and compare the answers.

- Answer the <span class="hl">pre-course survey</span>.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals, forming pairs |
| 20 min | 1. Accounts and settings |
| 15 min | 2. Touring the lecture notes |
| 20 min | 3. Comparing two tools |
| 10 min | 4. Pre-course survey |
| 5 min | Preview of next week |

</div>
</div>

---
layout: prism
heading: "Lab: What You Need"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Your own laptop</span>, a web browser, and an internet connection

- A university or personal email account, for signing up

- You are free to choose which AI tools to use. Work in pairs.

- This course does not require a paid subscription. Every lab is designed to be done within the <span class="hl">free tier</span>.
  - Free tiers have usage limits. When you hit a limit, switch to your other tool.

- Do <span class="hl">not</span> enter personal data such as national ID numbers, addresses, or account details into AI tools. Week 2 covers this in detail.

---
layout: prism
heading: "Activity 1: Accounts and Settings (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Choose <span class="hl">two conversational AI tools</span> and sign up. One is your main tool; the other is for comparison.

- While signing up, check:
  - <span class="hl">What you can use for free</span>: the usage limits per day or per few hours
  - <span class="hl">Sign-up conditions</span>: age limits, phone verification. If you cannot sign up, raise your hand.
  - <span class="hl">Password</span>: do not reuse a password from another service.

- After logging in, look in the <span class="hl">settings</span>:
  - Are your conversations used to train the model? Can you turn that off?
  - Can you delete your conversation history?

- Compare what you found with your partner. How do the two tools' settings differ?

</div>

---
layout: prism
heading: "Activity 2: Touring the Lecture Notes (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Open this week's overview page and use the 🌐 link at the top to go to the <span class="hl">Korean version</span> and back.

- From the <span class="hl">table of terms</span> on the overview page, choose three words that are new to you and write them down.

- In the <span class="hl">playground</span> of Section 2, work through all eight examples.

- Go to Week 3, Section 2 and press the <span class="hl">▶ Run</span> button to run the code. You do not need to understand it yet; just check that the button works.

- Save one page with the <span class="hl">PDF</span> button.

---
layout: prism
heading: "Activity 3: Comparing Two Tools (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Enter <span class="hl">exactly the same question</span> into both tools:
  - "Explain the difference between artificial intelligence, machine learning, and deep learning in three sentences that a first-year university student can understand."

- Put the two answers side by side and write down:
  - What do they say <span class="hl">the same</span>? What do they say <span class="hl">differently</span>?
  - Which answer was easier to understand? Why?

- Compare both answers with Section 2.3 of the lecture notes. Is anything different from the notes?

<div class="sub-item">

Why two tools? With one answer it is hard to judge whether it is right. Where the two answers diverge is exactly where you need to check for yourself.

</div>

</div>

---
layout: prism
heading: "Activity 4: Pre-Course Survey (10 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The survey is used to adjust the pace of the class and the difficulty of the labs. It does <span class="hl">not</span> count toward your grade.

- For the survey, see the <span class="hl">survey link on the LMS</span>.

- What to submit this week:
  - Your answers to the pre-course survey (individually)
  - <span class="hl">Comparison of two tools</span>: one paragraph on what was the same, what was different, and how the answers compared with the lecture notes (one per pair)

- Looking back:
  - How different were the two tools' answers? Was that what you expected?
  - Did you find anything in the settings that you had not known?

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: what <span class="hl">intelligence</span> and <span class="hl">artificial intelligence</span> are, how the terms relate, and what <span class="hl">AI convergence</span> means.

- In the lab you prepared your tools and saw that two AI tools can answer the same question differently.

- <span class="hl">Next week (W02)</span>: Using AI well at university
  - Session A: how AI answers (predicting what comes next, hallucination), learning with AI, and writing honestly
  - Session B: writing good questions and hunting hallucinations
  - Before class: read the Week 2 overview page of the lecture notes

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
