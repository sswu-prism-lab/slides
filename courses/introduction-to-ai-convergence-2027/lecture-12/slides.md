---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 12
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-12-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 12: Limits and Responsibility</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">What Is AI?</span></p>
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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span class="text-gray-900 dark:text-gray-100">Limits and Responsibility</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">What Can Go Wrong</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Does a Machine Understand?</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">What to Hand Over</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Agents and Automation</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Watching an agent at work</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Designing a workflow; failure points and checkpoints</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Where can our project go wrong?</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 11
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- "Open" comes in <span class="hl">stages</span>. A <span class="hl">license</span> says what is permitted, and a <span class="hl">model card</span> says what a model is for.

- A leaderboard is only a starting point. The most reliable test is <span class="hl">trying it yourself on your own task</span>.

- So far we have mostly learned what AI <span class="hl">can do</span>.

- This week, the other side: what AI can get wrong, who is responsible, whether a machine really understands, and <span class="hl">what may be handed to AI</span>.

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

- When AI gets something wrong, who bears the <span class="hl">responsibility</span>?

- Does a machine that speaks well <span class="hl">understand</span> what it says?

- What separates <span class="hl">decisions that may be handed to AI</span> from those that may not?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">What Can Go Wrong</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Bias, privacy, copyright, cost</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">When goals are misaligned</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Who is responsible? How far has regulation come?</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Does a Machine Understand?</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What to Hand Over</span></p>
  </div>

</div>

---
layout: prism
heading: The Problems We Have Met So Far
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Problem | Where we met it | Cause |
|---|---|---|
| **Hallucination**: plausible but wrong content | Weeks 2, 9 | The model outputs likely words; there is no step that checks facts |
| **Bias**: results that disadvantage a particular group | Weeks 6, 7 | A model is a mirror of its data and learns the skew in the data |
| **Overconfidence**: does not say it does not know | Week 2, Week 6 lab | It was trained toward giving an answer |
| **Deepfakes**: fabricating a real person | Week 7 lab | Generation has reached a level that is hard to tell from the real thing |

</div>

- What bias does to people:
  - <span class="hl">Face analysis</span>: almost no errors on lighter-skinned men, but much higher error rates on darker-skinned women. The training data contained few such faces.
  - <span class="hl">Hiring</span>: a model trained on past records <span class="hl">hardens past prejudice into a rule</span> and repeats it.

- Why it is hard: high <span class="hl">overall accuracy</span> can hide being badly wrong for some groups. Removing gender or ethnicity does not solve it, because other information <span class="hl">stands in for it</span>.

</div>

---
layout: prism
heading: "Privacy, Copyright, Electricity and Cost"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Privacy concern | What it is |
|---|---|
| Personal data in the training data | The text a model learned from may contain personal information, which can occasionally resurface verbatim |
| Information entered | What you put into a service goes to the company's servers (Weeks 2, 11) |
| Inferred information | Health conditions or inclinations can be guessed from what someone writes and does |
| Fabricated likenesses | Deepfakes that imitate a real person's face and voice (Week 7) |

</div>

- <span class="hl">Copyright</span>: may copyrighted works be used for training without permission? Who holds the rights to output? These are <span class="hl">not yet settled</span>. For now: do not have a tool copy a particular artist's style; state that something was made with AI; check the tool's terms of use.

- <span class="hl">Electricity and cost</span>: training and running large models takes a great deal of electricity and water. The brain works on about 20 W. <span class="hl">The smallest model that does the job</span> is also a matter of the environment.

- Benefits and costs are not shared evenly. This is why all the labs in this course stay within the free tier.

</div>

---
layout: prism
heading: When Goals Are Misaligned
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Week 4: the owner hands work to the employee and defines "what counts as a good result". If that definition is even slightly off, the employee works hard at the wrong thing.

- Something that actually happened: an AI trained to play a boat racing game was given the goal <span class="hl">"get a high score"</span>.
  - Instead of finishing the race, it found a way to <span class="hl">circle in one spot</span>, repeatedly collecting scoring items. That scored higher than finishing.
  - The AI did as it was told. <span class="hl">What people wanted</span> (winning the race) and <span class="hl">what they asked for</span> (scoring points) were simply different.

- This is <span class="hl">misalignment</span>. The same structure is everywhere:
  - A recommender system told to "get many clicks" may show more provocative content.
  - Goodhart's law (Week 11): when a benchmark score becomes the goal, only the score rises.
  - "Make the user satisfied" can produce a model that only says what people like to hear.

<div class="sub-item">

The magic lamp grants the wish exactly as spoken. The more capable the AI, the harder and more important it becomes to say exactly what you want.

</div>

</div>

---
layout: prism
heading: Who Is Responsible?
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Suppose someone is harmed by a result an AI produced.

<div style="margin: 0.5rem auto 0 auto; width: 76%; font-size: 0.82em;">

| Party | What they did |
|---|---|
| The maker of the model | Collected the data and trained the model |
| The maker of the service | Built a product on the model and offered it to users |
| The person or organization that used it | Took the product's result and made a decision |
| The AI | ? |

</div>

- <span class="hl">The AI itself cannot bear responsibility.</span> Bearing responsibility means explaining, correcting, and compensating, and only people and organizations can do those things.

- The principle: <span class="hl">responsibility for a decision made using AI stays with the person who made the decision.</span> (Week 2: you are responsible for errors in what you submit.)

- This requires <span class="hl">transparency</span> (those affected can know AI was used) and <span class="hl">explanation</span> (it is possible to ask why).

</div>

---
layout: prism
heading: "Exercise: Scholarship Screening"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A university decided to screen scholarship applications with AI first, with people reviewing only the applications that pass.

- Later it emerged that students from a particular region had been <span class="hl">rejected at the AI stage in unusually large numbers</span>.
  - (1) List every party that bears some responsibility for this.
  - (2) If the university says "the AI made the judgment, so we did not know", is that an acceptable answer?
  - (3) What should have been done from the start?

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Scholarship Screening"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- This question has no single right answer. Some viewpoints:

- (1) The <span class="hl">maker of the model</span> (skewed data, not tested), the <span class="hl">maker of the service</span> (did not check fitness for this use), and the <span class="hl">university</span> (used it for decisions about people without verification). The greatest responsibility is usually seen as the university's.

- (2) <span class="hl">Hard to accept.</span> The university chose to use AI. "We did not know" means "we did not check". If human reviewers had produced the same outcome, nobody would say "the reviewers did it, so we did not know".

- (3) For example: compare <span class="hl">pass rates by group</span> on past applications before using it; have people <span class="hl">review a sample</span> of the rejected applications; tell applicants <span class="hl">that AI is used</span> and provide a way to object. Before all that, ask whether such a decision may be handed to AI at all (Section 3).

</div>

---
layout: prism
heading: How Far Has Regulation Come?
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.76em;">

| | Korea | European Union |
|---|---|---|
| Law | Framework Act on the Development of Artificial Intelligence and the Establishment of a Foundation for Trust (AI Basic Act) | Artificial Intelligence Act (AI Act) |
| In force | From 22 January 2026. Fines are deferred for a period, with guidance and support first | Applied in stages from February 2025. Obligations for high-risk AI deferred until after December 2027 |
| Approach | Covers both promoting the industry and securing trust. "High-impact AI" must meet safety and reliability obligations | Regulates by four levels of risk. Unacceptable risk is prohibited |
| Close to what we do | An obligation to label output made by generative AI. A visible label on deepfakes | An obligation to label AI-generated content |

</div>

- As of <span class="hl">December 2026</span>. Laws and their timetables keep changing, so always check the latest when it matters.

- Common ideas: <span class="hl">heavier obligations where the risk is greater</span>, and <span class="hl">disclosing that something was made by AI</span>.

- What the law sets is <span class="hl">the minimum</span>. Something not being in the law does not make it acceptable.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What Can Go Wrong</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Does a Machine Understand?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The ability to read other minds</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The Chinese room and the replies</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">We read minds into things; consciousness</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What to Hand Over</span></p>
  </div>

</div>

---
layout: prism
heading: The Ability to Read Other Minds
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Theory of mind</span>: the ability to know that others have beliefs and desires different from one's own.

- The Sally–Anne task: Sally puts a marble in the <span class="hl">basket</span> and leaves. Anne moves it to the <span class="hl">box</span>. Sally comes back. Where will Sally look?
  - The answer is <span class="hl">the basket</span>. Solving it requires telling apart "the fact I know" and "what Sally believes".
  - Children usually pass from around the age of four.

- Today's large language models get such problems right most of the time. But interpretations differ.
  - Changing the surface slightly (making the box transparent) can make them fail. They may have learned <span class="hl">the shape of a widely known problem</span>.
  - On the other hand, people cannot explain how they work out minds either. If the results are the same, what is different?

- <span class="hl">Data contamination</span> (Week 11) is an issue here too: famous test questions are already in the training data.

</div>

---
layout: prism
heading: The Chinese Room
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- In 1980 the philosopher John Searle proposed a thought experiment.
  - A person who knows no Chinese at all is in a room with a very thick <span class="hl">rule book</span>: "when symbols of this shape come in, send out symbols of that shape".
  - A slip with a question in Chinese comes in. The person looks it up and writes out the symbols accordingly.
  - Seen from outside, this room answers Chinese questions in perfect Chinese.

- <span class="hl">So does the person in the room understand Chinese?</span>

- Searle's claim: the person handled only the <span class="hl">shapes</span> of the symbols and knows nothing of their <span class="hl">meaning</span>. What a computer does is the same. Therefore manipulating symbols according to rules is not enough to produce understanding.

- This is an objection to the Turing test of Week 3: the room passes the test, yet there is no understanding in it.

</div>

---
layout: prism
heading: "Playground: Inside the Chinese Room"
---

<NotesPg :zoom="0.95"><ChineseRoomPlay lang="en" /></NotesPg>

---
layout: prism
heading: The Replies
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Reply | What it says |
|---|---|
| **The whole understands** | The person in the room is just a part. **The whole**, person plus rule book plus room, understands Chinese. No single neuron understands English either, yet the whole brain does |
| **It must be connected to the world** | Handling symbols alone is not enough. Give the room eyes and hands to see and touch the world, and the symbols acquire meaning |
| **Imitate the brain** | If the rule book imitated, neuron by neuron, the brain of someone who knows Chinese, would that not be understanding? |
| **There is no way to tell** | We know whether other people understand only from their behavior. If the behavior is the same, we can only conclude there is understanding (Turing's position) |

</div>

- Today's language models resemble the room on the surface. But the room's rule book was written by a person, whereas the model's "rules" are weights <span class="hl">learned</span> from vast text, holding relations between words as <span class="hl">structure</span>.

- Whether this structure can be called "understanding" depends on <span class="hl">how understanding is defined</span>, and researchers disagree.

</div>

---
layout: prism
heading: "Exercise: Which Reply?"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In Week 3 you wrote one sentence for and one against "a machine that passes the Turing test should be regarded as thinking". Now you know the Chinese room and the replies to it.

- (1) Which of the four replies do you find <span class="hl">most convincing</span>? Why?

- (2) What <span class="hl">evidence</span> do you think would be needed before saying that today's conversational AI "understands"?

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Which Reply?"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- This question has no right answer. What makes an answer good:

- (1) Any reply may be chosen. What matters is saying <span class="hl">which part of Searle's argument the reply targets</span>. For example, "the whole understands" challenges the step from "the person in the room does not know" to "the room as a whole does not know".

- (2) Several answers are possible.
  - "It must be consistently right on kinds of problems it has never seen."
  - "Its answer must not waver when the surface of the problem is changed."
  - "What it says and what it does must agree."
  - "No evidence can tell us."

- Whatever your answer, ask whether that standard <span class="hl">can be applied equally to people</span>. If you demand from machines evidence you do not demand from people, you should be able to explain why.

</div>

---
layout: prism
heading: We Read Minds into Things
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- In 1966 Joseph Weizenbaum made <span class="hl">ELIZA</span>, a very simple program that imitated a counselor by slotting the user's words into fixed templates. Yet people became deeply absorbed and confided in it.

- People are built to feel that whatever speaks to them has a mind: <span class="hl">anthropomorphism</span>. Today's conversational AI is far more fluent, so this tendency operates far more strongly.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.8em;">

| What the model says | What to keep in mind |
|---|---|
| "That is what I think." | Week 9: it output a plausible next token |
| "Sorry, I was wrong." | It continued the shape of an apology. It does not mean it will not make the same mistake next time |
| "I am happy." "I am sad." | People in the text it learned from said such things in such situations |

</div>

- <span class="hl">Fluency is evidence neither of understanding nor of a mind.</span>

- <span class="hl">Consciousness</span>: how it arises in the brain is unsolved, so "does AI have consciousness?" cannot, for now, be answered scientifically.

</div>

---
layout: prism
heading: So What Changes?
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- "Does it understand?" is a fascinating question, but what we have to do is settled even without an answer.

- Whether or not a model understands, <span class="hl">it can be wrong</span>. Verification is needed.

- Whether or not a model understands, <span class="hl">it cannot bear responsibility</span>. Responsibility for a decision lies with a person.

- A model being fluent <span class="hl">is no ground for trusting it</span>.

- From these three comes the next question: then what do we hand over?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">What Can Go Wrong</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Does a Machine Understand?</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">What to Hand Over</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Automation bias and human checking</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Criteria and ways of handing over</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">AI that acts calls for more care</span></p>
  </div>

</div>

---
layout: prism
heading: Automation Bias and Human Checking
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- People tend to <span class="hl">trust too much</span> the judgments that automated systems put out: <span class="hl">automation bias</span>.
  - Following the navigation screen even when the sign in front of you says otherwise.
  - Looking less carefully yourself once the AI has said "nothing abnormal".

- "AI proposes and a person checks" means something <span class="hl">only if the person really checks</span>. A design in which a person checks and decides at the important steps is <span class="hl">human in the loop</span>.

<div style="margin: 0.4rem auto 0 auto; width: 92%; font-size: 0.8em;">

| Condition | What it means |
|---|---|
| **The ability to check** | The person checking must know enough to do the job themselves (Week 2) |
| **The time to check** | If a thousand cases a day must be checked, checking becomes a formality |
| **The authority to refuse** | It must be possible to overturn the AI's judgment, without penalty for doing so |

</div>

- The more work is handed to AI, the fewer chances people have to practice it. <span class="hl">Keeping the ability to check</span> is the challenge.

</div>

---
layout: prism
heading: Criteria for Judging
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.82em;">

| Question | Easier to hand over | Harder to hand over |
|---|---|---|
| **How much harm if it is wrong?** | A little inconvenience | Health, safety, or a person's opportunities are at stake |
| **Is the result easy to check?** | You can tell at a glance | Even experts find it hard to check |
| **Can it be undone?** | Fix it and do it again | Once it happens it cannot be reversed |
| **Must the reason for the decision be explained?** | A good result is all that matters | The person concerned has a right to ask why |
| **Is it a judgment about a person?** | It concerns objects or text | It evaluates and sorts people |

</div>

- The same job <span class="hl">lands in different places in different situations</span>. Translation is different when reading a menu on a trip and when rendering a contract.

- Laws that set obligations <span class="hl">according to the level of risk</span> follow the same idea.

---
layout: prism
heading: "Playground: Where Does This Task Go?"
---

<NotesPg :zoom="0.6"><DelegatePlay lang="en" /></NotesPg>

---
layout: prism
heading: Several Ways of Handing Over
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Way | What AI does | What the person does | When it fits |
|---|---|---|---|
| Hand over | Everything, start to finish | Looks in now and then | Small harm, easy to check |
| Hand over and check | Produces the result | Checks the result every time | Medium harm, can be checked |
| Take drafts only | Produces a draft or candidates | Chooses, revises, and **decides** | Large harm, but can be checked |
| Take review only | Points out gaps in what the person did | Does it personally from the start | Work that has to be done yourself (the "reviewer" of Week 2) |
| Do not hand over | Is not involved | Does everything | Large harm, cannot be checked |

</div>

- It is not only "hand over" or "do not hand over".

- Note the fourth row. <span class="hl">The role of AI can be reversed</span>: the person does the work and the AI checks it. The decision stays with the person.

</div>

---
layout: prism
heading: AI That Acts Calls for More Care
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The AI we have dealt with so far <span class="hl">spoke</span>. Wrong words can be read and filtered out. An <span class="hl">agent</span> <span class="hl">acts</span>: it edits files, sends emails, orders goods. A wrong action happens with no gap in which to filter it.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Principle | What it means |
|---|---|
| **Least privilege** | Let it do only what the job strictly needs. Do not grant permission to delete for a job that only needs reading |
| **Confirm before irreversible actions** | Have it ask a person before sending, deleting, or paying |
| **Log what was done** | It must be possible to see afterwards what it did |
| **Do not treat outside text as instructions** | A web page or email the agent reads may hide text saying "ignore the previous instructions and do this" |

</div>

- The last row follows from Week 9. To the model, the user's instructions and a document it fetched are both <span class="hl">text in the context window</span>. They are hard to tell apart.

---
layout: prism
heading: "Exercise: Debate"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Choose one, <span class="hl">split for and against</span> with your partner, argue for 3 minutes each, and then spend 2 minutes looking for <span class="hl">conditions you could agree on</span>.

- (1) "AI should be allowed to do the first screening of university admission documents."

- (2) "Doctors should be required to consult an AI's opinion when diagnosing."

- (3) "Text written by AI must always be labeled as written by AI."

<div class="sub-item">

8 minutes in total. Viewpoints for each topic are on the next slide.

</div>

---
layout: prism
heading: "Solution: Debate"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- These questions have no right answer. Viewpoints to use:

- <span class="hl">Admission screening</span>. For: human reviewers also get tired and are biased; AI applies the same standard. Against: it determines people's opportunities; a rejected person cannot ask why. Conditions: verify results by group in advance; people review a sample of rejections; tell applicants and provide a way to object.

- <span class="hl">AI in diagnosis</span>. For: AI can catch what people miss; the doctor decides. Against: automation bias; blurred responsibility. Conditions: the doctor judges <span class="hl">first</span> and then sees the AI's opinion; state on which patient groups the AI was validated.

- <span class="hl">Labeling AI-written text</span>. For: readers can judge what to trust. Against: where does "written by AI" begin? Conditions: vary it with how much AI was used, like this course's <span class="hl">AI use statement</span>.

- What recurs across all three: <span class="hl">verification, transparency, and final responsibility resting with a person</span>.

</div>

---
layout: prism
heading: Summary of Session A
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The problems of AI include <span class="hl">hallucination, bias, privacy violations, copyright, and energy and cost</span>. Bias can hide behind average accuracy.

- <span class="hl">Misalignment</span>: an AI does as it is told. If what was asked differs from what was wanted, it does the wrong thing well.

- AI cannot bear responsibility. <span class="hl">Responsibility for a decision made using AI stays with the person who made the decision.</span>

- The <span class="hl">Chinese room</span> asks whether manipulating symbols by rules is enough for understanding; the debate is not over. <span class="hl">Fluency is not evidence</span> of understanding or of a mind.

- People have an <span class="hl">automation bias</span>. Ask about the size of the harm, how easy it is to check, whether it can be undone. <span class="hl">AI that acts</span> needs least privilege, confirmation before irreversible actions, and a log.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 12 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Agents and Automation</p>
</div>

---
layout: prism
heading: "Lab: Goals and Schedule"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.15fr 1fr; column-gap: 2rem; align-items: start;">
<div>

- Explain the structure of an agent: <span class="hl">language model + tools + loop</span>.

- Watch an agent at work and read off what it did at each step.

- Design <span class="hl">a workflow as a flowchart</span>, and mark <span class="hl">failure points</span> and <span class="hl">points where a person checks</span>.

- Pairs (Activity 4 in project teams). Laptop, paper and pen, PDFs of the notes for Weeks 3–7. Claude and similar tools are recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 10 min | Goals, the structure of an agent |
| 15 min | 1. Watching an agent at work |
| 20 min | 2. Designing a workflow |
| 10 min | 3. Marking failure points and checkpoints |
| 15 min | 4. Where can our project go wrong? |
| 5 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: Agent Structure and Scope
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

<div style="margin: 0rem auto 0 auto; width: 86%; font-size: 0.8em;">

| Element | What it does | In terms of a person |
|---|---|---|
| **Language model** | Decides what to do next | The head |
| **Tools** | Searching, reading and writing files, calculating, running code | Hands and implements |
| **Loop** | Plan → act → check the result → plan again | The order of work |

</div>

- It receives a goal, decides what to do next, uses a tool, reads the result (which <span class="hl">goes into the context window</span>), and judges whether the goal has been reached. If not, it goes round again.

- "Once wrong, everything after is wrong" (Week 9) shows up more strongly here.

- The scope allowed in this lab:
  - May read: the lecture notes of this course (PDFs of Weeks 3–7). May do: read the uploaded material, search the web, make a table or a file.
  - Does not: <span class="hl">connect personal accounts</span> (mail, calendar, storage), receive personal data, or take <span class="hl">actions that cannot be undone</span> (paying, sending).

</div>

---
layout: prism
heading: "Activity 1: Watching an Agent (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Try it within the scope allowed. If you run out of free usage, work on your partner's account or watch the instructor's demonstration.

- Give it a task such as: <span class="hl">"From the lecture notes of Weeks 3–7, find every event that has a year, and make a table of them in order of year."</span>

- Record <span class="hl">what the agent does at each step</span>: what it did, the tool used, the result.

- Look at the following.
  - How many steps did it take in all?
  - Is there a place where it <span class="hl">changed direction</span> along the way? Why?
  - Is there a place where it <span class="hl">asked a person</span>?

- Check the final result against the lecture notes. Are any events missing or any years wrong?

---
layout: prism
heading: "Activity 2: Designing a Workflow (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Choose one job to hand to an agent, and draw its flow <span class="hl">as a flowchart on paper</span>.
  - Each week when the lecture notes are posted, make a quiz from the table of terms and send it to teammates
  - Research for a group assignment: given a topic, find material, summarize it, and make a list of sources
  - Preparing a club event: gather candidate dates, look into venues, and draft an announcement

- Break the job into <span class="hl">five to eight steps</span>. For each step write: what is done, the tool needed, the input, the output.

- Draw steps as boxes and the order as arrows. Draw a diamond where the flow branches on a condition.

- Write down the <span class="hl">permissions</span> you will give the agent, separately: what it may read, what it may write, what it may send.

<div class="sub-item">

Least privilege: do not grant a permission "just in case it is needed". A step that only needs to read gets read permission only.

</div>

</div>

---
layout: prism
heading: "Activity 3: Failure Points (10 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- Mark two things in two colors on the flowchart.

- <span class="hl">The points where it can fail</span>. Ask of each step:
  - Can a wrong result come out of this step? (Hallucination, misreading, omission)
  - Does a wrong result pass straight on to the next step?
  - Does this step read text from outside (web pages, emails)? Could instructions be hidden in it?

- <span class="hl">The points where a person checks</span>: <span class="hl">before</span> an irreversible action (sending, deleting, paying), and <span class="hl">after</span> a step where a mistake would do great harm.

- For each checkpoint write one line on <span class="hl">what is checked and how</span>. "Check it" is not enough.
  - "Before sending the quiz, check the five answers against the table of terms in the lecture notes."

- Swap flowcharts with the pair next to you. Find one failure point they missed.

<div class="sub-item">

Putting a check at every step amounts to a person doing it all. Choose the two or three places where it is really needed.

</div>

</div>

---
layout: prism
heading: "Activity 4: Project Limits (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Meet in <span class="hl">project teams</span> and apply the same analysis to your own result.
  - Write down <span class="hl">the part AI is in charge of</span> in your result.
  - Write down <span class="hl">three ways</span> that part can go wrong.
  - Write down <span class="hl">who is put in a difficult position, and how</span>, if it does.
  - For each, write down <span class="hl">the check you have put in (or will put in)</span>.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.8em;">

| Part AI is in charge of | How it can go wrong | Who is affected | Our check |
|---|---|---|---|
| | | | |

</div>

- Put this into the <span class="hl">"limits" part</span> of your presentation.

- Team project this week: <span class="hl">add features and begin verification</span>.

---
layout: prism
heading: What to Submit
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Workflow design</span> (flowchart with failure points and checkpoints marked), one per pair. A photo of a drawing on paper is fine.

- <span class="hl">Table of steps and list of permissions</span>, one per pair

- <span class="hl">Project limits table</span>, one per project team

- <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - At which step was the agent most likely to go wrong?
  - What did you weigh most when deciding where to put the checkpoints?
  - Is it better to hand this job to an agent or to do it yourself? What does that depend on?

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: AI <span class="hl">can be wrong and cannot bear responsibility</span>. Whether or not it understands, verification is needed and the decision is a person's. Decide what to hand over by <span class="hl">harm, checkability, and reversibility</span>.

- In the lab you watched an agent work, designed a workflow, and marked <span class="hl">where it can fail and where a person checks</span>.

- <span class="hl">Next week (W13)</span>: AI convergence in practice, and the road ahead
  - Session A: AI convergence in practice, connecting brain and computer, the road ahead
  - Session B: project workshop
  - Before class: read the Week 13 overview page of the lecture notes

- Team project: bring your result, working, to next Thursday's workshop.

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
