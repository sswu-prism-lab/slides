---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 2
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-2-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 02: Using AI Well at University</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span class="text-gray-900 dark:text-gray-100">Using AI Well at University</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">How AI Produces an Answer</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Learning with AI</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Using AI Honestly</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Good Questions and Hunting Hallucinations</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Rewriting a question</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Hunting hallucinations</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Your first AI use statement</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 1
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Intelligence</span> is the ability to grasp a situation and choose actions that fit a goal.

- <span class="hl">AI ⊃ machine learning ⊃ deep learning</span>. Today's generative AI is mostly built with deep learning.

- <span class="hl">AI convergence</span> combines AI with field knowledge. AI is the tool; the problems are in the field.

- In the lab, two AI tools answered the same question <span class="hl">differently</span>. Today we ask why, and what to do about it.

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

- Does a conversational AI <span class="hl">know</span> the answer, or does it say what <span class="hl">sounds right</span>?

- Asking AI gets the assignment done quickly. Why can that be a problem for <span class="hl">learning</span>?

- Where does getting help end, and where does the work stop being <span class="hl">yours</span>?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">How AI Produces an Answer</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Predicting what comes next</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Plausible is not the same as true</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The habit of verifying</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Learning with AI</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Using AI Honestly</span></p>
  </div>

</div>

---
layout: prism
heading: Predicting What Comes Next (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- At the center of a conversational AI is a <span class="hl">large language model (LLM)</span>.

- A language model does one thing: <span class="hl">it reads the text so far and predicts what comes next.</span>
  - After "The sky is clear and the sunlight is", the words "warm", "bright", and "dazzling" fit naturally; "salty" does not.
  - The model assigns a <span class="hl">probability</span> to every possible next word.

- A whole answer is built by repeating this prediction.
  - Read the question and choose one next word. Append it to the end of the text.
  - Read the longer text and choose the following word. Repeat until done.

- The unit the model works with is a <span class="hl">token</span>: a word or a piece of a word. Here we simply say "word".

</div>

---
layout: prism
heading: Predicting What Comes Next (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Think of the <span class="hl">next-word suggestions</span> on a phone keyboard. Keep tapping the suggested word and you get a sentence that sounds reasonable.

- A language model is that feature trained on an enormous amount of text, so that it takes into account the flow of a whole document, not just one sentence.

- Where does this ability come from?
  - The model learned by playing "guess the missing word" over and over on a vast collection of books, web pages, and code.
  - To guess the next word well, it has to capture grammar, facts, document formats, and even the flow of an argument to some degree.

- That is why a model trained only to predict the next word can <span class="hl">translate, summarize, and explain</span>. The details come in Week 9.

---
layout: prism
heading: "Playground: Choosing the Next Word"
---

<NotesPg :zoom="0.85"><NextWordPlay lang="en" /></NotesPg>

---
layout: prism
heading: Plausible Is Not the Same as True
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The model's criterion is not "is this true?" but <span class="hl">"is this likely to appear here?"</span>
  - Most of the time the likely word and the true word coincide, because facts stated often and consistently get high probability.
  - Sometimes they do not. Then the model gives <span class="hl">plausible but wrong content</span> in a confident voice.

- This is called <span class="hl">hallucination</span>.

- What hallucinations are like:
  - You cannot tell from the tone. Right and wrong answers are equally fluent.
  - The more perfect the format, the easier it is to be fooled. A reference with authors, a year, and a title may be invented from start to finish.
  - Saying something is often more "likely" than saying "I don't know".

</div>

---
layout: prism
heading: "Exercise: Sydney or Canberra?"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In the first playground sentence, "The capital of Australia is", the wrong answer <span class="hl">"Sydney"</span> is set to a higher probability than the correct answer <span class="hl">"Canberra"</span>.

- Explain why this could happen to a model trained by <span class="hl">next-word prediction</span>.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Sydney or Canberra?"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The model learns which words <span class="hl">often appear together</span>. In text about Australia, Sydney, the largest and most famous city, appears far more often than Canberra.

- If "Australia" and "Sydney" are strongly tied together, Sydney's probability can go up even after "The capital of Australia is".

- So <span class="hl">appearing together often</span> is different from <span class="hl">the sentence being true</span>.

<div class="sub-item">

Real models get widely known facts like this one right most of the time. The probabilities in the playground are made up to show the principle. Where this really happens is with facts that appear rarely in text and facts that are easy to confuse with similar ones.

</div>

---
layout: prism
heading: When to Be Especially Careful
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Be careful with | Why |
|---|---|
| References, quotations, links | The format is easy to imitate, and the model does not check that the item exists |
| Numbers, dates, statistics | Many similar-looking values are easy to mix up |
| Recent events | The model's training ends at some point in time |
| Little-known people, places, events | They appear rarely in the training text |
| Long calculations, multi-step reasoning | One mistake in the middle makes everything after it wrong |

</div>

- Relatively reliable: explaining <span class="hl">widely known concepts</span>, polishing or summarizing <span class="hl">text you provide</span>, and brainstorming.

- Some tools search the web or read material you upload before answering. This reduces errors but does not remove them.

---
layout: prism
heading: The Habit of Verifying
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Every lab in this course includes <span class="hl">"find one thing the AI got wrong"</span>. Make these three steps a habit.

- <span class="hl">Check the original.</span> If the AI gives a source, open it. Does it exist? Does it really say that?

- <span class="hl">Check through another route.</span> Compare with the lecture notes or material from a trustworthy institution. Asking a different AI tool and looking for where the answers disagree also helps.

- <span class="hl">Compare with what you know.</span> Once you have seen how often AI is wrong on a topic you know well, you get a feel for how much to doubt it elsewhere.

<div class="sub-item">

Asking the AI "Are you sure?" is not verification. The evidence is produced the same way, so it can be invented too. Verification must use <b>material outside the AI</b>.

</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">How AI Produces an Answer</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Learning with AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Performance is not learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Getting answers vs. getting explanations</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Four roles AI can play</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Using AI Honestly</span></p>
  </div>

</div>

---
layout: prism
heading: Performance Is Not Learning
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Performance</span>: how well you did on this task, right now. <span class="hl">Learning</span>: whether you can do it without help, later, on a different problem.

- The two do not always move together. Help that raises performance can lower learning.

<div style="margin: 0.7rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Condition (about 1,000 high-school students, math practice) | Score during practice | Exam taken without AI |
|---|---|---|
| Practice without AI | baseline | baseline |
| Ordinary conversational AI | 48% above baseline | 17% below baseline |
| AI tutor designed to give hints rather than answers | above baseline | the harm largely disappeared |

</div>

- The issue is not AI itself but <span class="hl">how it is used</span>. A high score during practice is not evidence that "I can do this".

<div class="sub-item">

Bastani et al. (2025), <i>PNAS</i>

</div>

</div>

---
layout: prism
heading: "Why: Difficulty Produces Learning"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Retrieval practice</span>: recalling what you learned without looking is more effective for long-term memory than reading it again.
  - If you get the answer from AI right away, the chance to recall disappears.

- <span class="hl">Desirable difficulties</span>: practice that feels slow and hard in the moment leaves more behind in the long run.
  - Time spent stuck and thinking is not wasted; it is when learning happens.

- <span class="hl">Illusion of fluency</span>: reading a well-written explanation gives the feeling "I understand". But understanding what you read is different from being able to do it yourself.
  - AI explanations are especially smooth, so this illusion arises more easily.

<div class="sub-item">

If someone else lifts the barbell for you at the gym, the barbell goes up but your muscles do not grow. AI can be the person who lifts for you, or the trainer who watches your form.

</div>

</div>

---
layout: prism
heading: Getting Answers vs. Getting Explanations
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The same tool plays a different role when you change the question.

<div style="margin: 0.7rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Questions that replace learning | Questions that support learning |
|---|---|
| "Solve this problem." | "Tell me only which line of my solution goes wrong first. Don't give the answer." |
| "Summarize this text." | "Compare my summary with the original and tell me what I missed." |
| "Write the report." | "Point out gaps in the logic of my outline with three questions." |
| "Explain this concept." (read and stop) | "I'll explain this concept. Point out what I get wrong." |
| "Summarize what's on the exam." | "Give me five questions on this material. Grade them after I answer." |

</div>

- What the right-hand questions share: <span class="hl">you do the thinking</span>, and AI checks and asks back.

---
layout: prism
heading: Four Roles AI Can Play
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.82em;">

| Role | What it does | Effect on learning |
|---|---|---|
| **Tutor** | Gives hints, asks step-by-step questions | Helps |
| **Practice partner** | Sets problems, listens to your explanation | Helps |
| **Reviewer** | Finds errors and gaps in what you made | Helps |
| **Substitute** | Produces the result in your place | The chance to learn from that task is gone |

</div>

- Using AI as a substitute is not always bad. It is a reasonable choice <span class="hl">when the purpose of the task is not learning</span>.
  - Examples: repetitive work you already know how to do, formatting unrelated to the learning goals.

- There is one test: <span class="hl">"What is this assignment trying to teach me?"</span> Do that part yourself.

---
layout: prism
heading: "Exercise: Supports or Replaces?"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Sort the five uses into <span class="hl">"supports learning"</span> and <span class="hl">"replaces learning"</span>. If it depends on the situation, say which situation.

- (1) Pasting an error message from a programming assignment and saying "fix it".

- (2) Giving a paragraph you wrote in English and saying "fix the grammar and explain each change".

- (3) Getting stuck on a math problem and saying "give me a hint for just the next step".

- (4) Not reading the assigned reading and saying "summarize it in three lines".

- (5) Asking it to make the font sizes and alignment of your slides consistent.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: Supports or Replaces?"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- (1) <span class="hl">Replaces.</span> Reading the error and finding its cause is the core of a programming assignment. "Explain what this error means; I'll fix it myself" turns it into support.

- (2) <span class="hl">Supports.</span> You wrote the text, and you learn by reading the reasons. Pasting the result without reading the reasons becomes replacement.

- (3) <span class="hl">Supports.</span> You tried first and took the minimum help.

- (4) <span class="hl">Replaces.</span> The purpose of a reading assignment is to think while reading. Reading first, writing your own summary, and then comparing turns it into support.

- (5) <span class="hl">It depends.</span> Where the content of the presentation is the learning goal, formatting can be delegated. In a class that teaches slide design, do it yourself.

</div>

---
layout: prism
heading: Checking Yourself
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- When you have finished something with help from AI, ask three questions.

- <span class="hl">Can I do it again without AI?</span> Close the window and write the key points on a blank page.

- <span class="hl">Can I explain it to someone else?</span> Explain it to the person next to you for one minute.

- <span class="hl">Can I find what is wrong in the AI's answer?</span> If you cannot, you do not know the material well enough yet.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">How AI Produces an Answer</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Learning with AI</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Using AI Honestly</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What an assignment is checking</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">AI rules for this course</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Citing, and what not to enter</span></p>
  </div>

</div>

---
layout: prism
heading: What an Assignment Is Checking
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Using AI is not cheating in itself. The problems are <span class="hl">using it without saying so</span> and <span class="hl">using it where it is not allowed</span>.

- Assignments and exams are about obtaining <span class="hl">evidence that the person who submitted it can do the work</span>. So who made it, and with what help, matters as much as the product.

- <span class="hl">Plagiarism</span> is presenting someone else's words or ideas as your own. Submitting AI-written text and saying you wrote it has the same problem.

- What is allowed <span class="hl">differs from class to class</span>. Check the syllabus and the assignment instructions. If they say nothing, ask the instructor <span class="hl">before</span> you use it.

- <span class="hl">You are responsible for errors</span> in AI-produced content that you submit. "The AI said so" is not an excuse.

</div>

---
layout: prism
heading: AI Rules for This Course
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.82em;">

| Activity | AI use | Condition |
|---|---|---|
| Thursday labs | Expected | Attach an **AI use statement** to what you submit |
| Team project | Encouraged | Submit your process and verification record as well |
| Studying the notes, review | Free | The "supports learning" uses are recommended |
| Midterm exam | Not allowed | Questions come from the lecture notes |

</div>

- Principles for everything you submit:
  - <span class="hl">Disclose.</span> State which tool you used and for what.
  - <span class="hl">Verify.</span> Check facts against material outside the AI.
  - <span class="hl">Own it.</span> You must be able to explain everything you submit.

---
layout: prism
heading: The AI Use Statement
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Write three or four lines at the end of your submission. It does not need to be long, but it must be <span class="hl">specific</span>.

<div style="margin: 0.7rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Item | What to write | Example |
|---|---|---|
| **Tool** | The name of the tool you used | Conversational AI tool A |
| **Purpose** | What you used it for | Grammar correction of an English paragraph I wrote, with reasons |
| **What I did** | How you checked and changed the output | Accepted 4 of 6 suggestions; kept my sentence for the 2 that changed the meaning |
| **Errors found** | What the AI got wrong or left unclear | It said Hebb's rule was published in 1959; the lecture notes say 1949 |

</div>

- A poor statement: <span class="hl">"I referred to AI."</span> It does not say what was used or how.

---
layout: prism
heading: Citing, and What Not to Enter
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- AI is <span class="hl">a tool, not a source</span>.
  - If you learned a fact from AI, find and read the <span class="hl">original source</span> and cite that.
  - Do not use a fact whose original source you cannot find. It may have been invented.
  - Put a reference suggested by AI in your list <span class="hl">only if you opened it yourself</span>.

- What you type into a conversational AI is sent to the provider's servers. <span class="hl">Do not enter</span>:
  - Personal data such as national ID numbers, addresses, phone numbers, account details (yours or anyone else's)
  - Passwords and verification codes
  - Someone else's unpublished writing or assignment; confidential material from a lab or company
  - Exam questions and other material that must not leave the class

</div>

---
layout: prism
heading: "Exercise: What Is the Problem?"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- For each situation, write <span class="hl">what the problem is</span> and <span class="hl">what to do instead</span>.

- (1) You put three papers that AI told you about in the reference list of your report. You did not open them.

- (2) In a group assignment, you pasted a friend's whole draft into AI and asked it to polish the text.

- (3) The assignment instructions said nothing about AI, so you used it and did not mention it.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: What Is the Problem?"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">The papers may not exist.</span> Even if they exist, they may not say that. Find and open each one, and include only those you checked.

- (2) <span class="hl">You sent a friend's unpublished writing to an outside service without consent.</span> Ask your friend first, and agree on a rule for the group.

- (3) <span class="hl">Silence does not mean permission.</span> Ask the instructor before using it, and attach a statement if you did.

<div class="sub-item">

Hiding causes trouble far more often than disclosing does.

</div>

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

- A language model builds an answer by repeatedly <span class="hl">predicting the next word</span>. Its criterion is plausibility, not truth. When the two diverge, you get a <span class="hl">hallucination</span>.

- Hallucinations cannot be detected from tone. Verify with <span class="hl">material outside the AI</span>, not by asking the AI again.

- <span class="hl">Performance</span> and <span class="hl">learning</span> are different. Recalling, getting stuck, and struggling are what produce learning.

- Use AI as a <span class="hl">tutor, practice partner, and reviewer</span>, and do the core of what the assignment teaches yourself.

- In this course, follow three principles: <span class="hl">disclose, verify, own it</span>. AI is a tool, not a source.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 02 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Writing Good Questions and Hunting Hallucinations</p>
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

- See for yourself how an answer changes when the question includes <span class="hl">context, goal, format, and constraints</span>.

- <span class="hl">Find a wrong answer</span> from AI on a topic you know well, and confirm it with material outside the AI.

- Write your first <span class="hl">AI use statement</span>.

- Work in pairs with the two tools from Week 1. Claude is recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 10 min | Goals and demonstration |
| 20 min | 1. Rewriting a question |
| 25 min | 2. Hunting hallucinations |
| 10 min | Sharing results |
| 10 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: Four Elements of a Good Question
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Element | It answers | Example |
|---|---|---|
| **Context** | Who am I, and what is my situation? | "I'm a first-year AI major and I've studied math up to high school." |
| **Goal** | What do I want to get? | "I want to understand how a neuron passes on a signal." |
| **Format** | What shape should the answer take? | "In at most five sentences, with one analogy." |
| **Constraints** | What must or must not be done? | "Explain each technical term the first time. If you don't know, say so." |

</div>

- A poor question leaves all four to the model's guess.

- We return to these four elements in Week 9, when we see <span class="hl">why</span> they work.

---
layout: prism
heading: "Activity 1: Rewriting a Question (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Choose one of the "poor questions":
  - "Explain artificial intelligence." / "Make me a study plan." / "Tell me how to get good at English."

- Enter it as it is and save the answer.

- Rewrite the question with the <span class="hl">four elements</span>. Discuss with your partner and add one element at a time.

- Enter the rewritten question in a <span class="hl">new conversation</span> and save the answer. Write down three differences between the two answers.

- Enter the rewritten question in the comparison tool too, and see where the two tools' answers diverge.

<div class="sub-item">

Why a new conversation? Within one conversation, earlier content affects later answers.

</div>

</div>

---
layout: prism
heading: "Activity 2: Hunting Hallucinations (25 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Choose <span class="hl">a topic you know well</span>: your high school, your neighborhood, a singer or athlete you like, a hobby.

- Write five questions that ask for specific facts. Numbers, dates, names, and order work well.

- Get the answers and judge each one: correct / wrong / cannot check.

- Pick one wrong answer, confirm it with <span class="hl">material outside the AI</span> (an official website, a trustworthy news article, a book), and record that evidence.

- Ask the comparison tool the same questions. Is it wrong in the same place?

<div class="sub-item">

If you found no wrong answer, make the questions more specific and less widely known. Do not enter personal data.

</div>

</div>

---
layout: prism
heading: What to Submit
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- One submission per pair, at most one A4 page.
  - <span class="hl">Rewriting a question</span>: the question before, the question after, three differences
  - <span class="hl">Hunting hallucinations</span>: a table of the five questions and your judgments; one wrong answer with the evidence you found, including the source
  - <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - Which of the four elements changed the answer the most?
  - Did the wrong answer sound different from the right ones?
  - If this had been a topic you did not know, would you have noticed the error?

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

- This week: AI answers by <span class="hl">predicting what comes next</span>, so plausible is not the same as true. <span class="hl">Performance is not learning.</span> Disclose, verify, own it.

- In the lab you saw how the question changes the answer, and you found an error that sounded as fluent as the truth.

- <span class="hl">Next week (W03)</span>: Brain and computer
  - Session A: neurons and synapses, the McCulloch–Pitts neuron, Turing and the birth of AI
  - Session B: studying with AI (asking with material, explanations at three levels, quizzes)
  - Before class: read the Week 3 overview page of the lecture notes

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
