---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 5
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-5-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 05: How the Brain Learns</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span class="text-gray-900 dark:text-gray-100">How the Brain Learns</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Conditioning: Learning Connections</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Synapses Change</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Reward and Prediction Error</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Writing in English with AI</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Writing a draft on your own</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Corrections with reasons</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Comparing with a translation tool</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 4
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The brain is for <span class="hl">deciding the next action</span>. Genes change slowly, so they delegate decisions to the brain.

- <span class="hl">Instinct</span> is fast but fixed. <span class="hl">Learning</span> adapts to a changing, complex world, at a cost.

- Every learner faces <span class="hl">exploration vs. exploitation</span>.

- We said learning is "a change in synaptic strength". This week: what exactly changes, and by what rule?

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

- What do animals <span class="hl">connect</span> with what when they learn?

- When something has been learned, <span class="hl">what has changed</span> in the brain?

- When does the brain learn: when it gets a reward, or when it is <span class="hl">surprised</span>?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Conditioning: Learning Connections</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Pavlov's dogs: classical conditioning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The law of effect and operant conditioning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Comparing the two</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Synapses Change</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Reward and Prediction Error</span></p>
  </div>

</div>

---
layout: prism
heading: "Pavlov's Dogs: Classical Conditioning"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.94em;">

- Ivan Pavlov, studying digestion, noticed that his dogs salivated <span class="hl">before they even saw</span> the food, merely on hearing the feeder's footsteps.

- The experiment: always sound a bell just before giving food.

<div style="margin: 0.5rem auto 0 auto; width: 70%; font-size: 0.82em;">

| Stage | What happens |
|---|---|
| Before learning | Food → saliva. Bell → no response |
| During learning | The bell is followed by food, again and again |
| After learning | **The bell alone produces saliva** |

</div>

- This is <span class="hl">classical conditioning</span>. The dog learned that the bell <span class="hl">announces food</span>: it came to predict one stimulus from another.

- <span class="hl">Extinction</span>: sound the bell repeatedly without food and the salivation fades. When the prediction is wrong, it is revised.

</div>

---
layout: prism
heading: Law of Effect, Operant Conditioning
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Edward Thorndike shut cats in a box and timed how long they took to escape.
  - At first the cat opens the door <span class="hl">by accident</span>. With repetition the escape time gets shorter and shorter.
  - There was no moment of sudden insight. The behavior that led to success simply appeared a little more often each time.

- <span class="hl">The law of effect</span>: a behavior followed by a good outcome is done more often next time, and one followed by a bad outcome is done less often.

- B. F. Skinner developed this into <span class="hl">operant conditioning</span>: the frequency of a behavior changes according to <span class="hl">its consequences</span>.
  - <span class="hl">Reinforcement</span> makes the behavior more frequent (food, praise); <span class="hl">punishment</span> makes it less frequent.

- In the two-armed bandit of Week 4, "pulling the arm that paid out more often" is exactly this kind of learning.

</div>

---
layout: prism
heading: Comparing the Two
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.82em;">

| | Classical conditioning | Operant conditioning |
|---|---|---|
| What is learned | The relation between stimulus and stimulus | The relation between behavior and outcome |
| In one sentence | "After this comes that" | "If I do this, that happens" |
| The learner's role | Learns even while doing nothing | Must act in order to learn |
| The ability gained | **Prediction** | **Control** |
| Classic experiment | Pavlov's dogs | Thorndike's cats, Skinner's rats |

</div>

- What the two share: both learn <span class="hl">connections</span>, and those connections are <span class="hl">revised</span> when experience changes.

- Questions that behavior alone cannot answer:
  - When we learn, <span class="hl">what</span> changes in the brain? → Section 2
  - <span class="hl">How much, and when,</span> does the brain revise a connection? → Section 3

---
layout: prism
heading: "Exercise: Classical or Operant?"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Sort the four cases into <span class="hl">classical</span> and <span class="hl">operant</span> conditioning.

- (1) When your phone's notification sound goes off, you feel good before you have even checked the message.

- (2) After being praised for handing in homework early, you started handing it in early.

- (3) The sound of a dentist's drill alone makes your body tense.

- (4) After scoring with a certain button combination in a game, you use that combination often.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Classical or Operant?"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- (1) <span class="hl">Classical.</span> You learned that the notification sound (stimulus) announces a welcome message (stimulus). You did nothing.

- (2) <span class="hl">Operant.</span> The behavior of handing in early was followed by praise, and the behavior increased.

- (3) <span class="hl">Classical.</span> You learned that the drill sound announces pain.

- (4) <span class="hl">Operant.</span> The behavior (button combination) was followed by an outcome (points).

- One question separates them: <span class="hl">"Does my behavior change the outcome?"</span> If so, it is operant; if two stimuli simply follow one another regardless of what I do, it is classical.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Conditioning: Learning Connections</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Synapses Change</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Hebb's rule</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Synaptic plasticity</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Where is memory? Patient H.M.</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Reward and Prediction Error</span></p>
  </div>

</div>

---
layout: prism
heading: "Hebb's Rule"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- In 1949 Donald Hebb proposed how learning happens in the brain: if neuron A <span class="hl">repeatedly takes part</span> in making neuron B fire, the connection from A to B <span class="hl">grows stronger</span>.
  - Often summarized as <span class="hl">"Neurons that fire together wire together."</span>

- Applied to Pavlov's dog: bell and food come together, so the "bell" neuron and the "saliva" neuron fire at the same time, and the "bell" → "saliva" connection grows stronger little by little.

- As a formula, with the weight $w$ of Week 3:

$$
w \leftarrow w + \eta\, x\, y
$$

- $x$, $y$: firing of the earlier and later neuron (0 or 1). $\eta$: the <span class="hl">learning rate</span>, a small positive number.

- $w$ grows <span class="hl">only when both</span> $x$ and $y$ are 1.

</div>

---
layout: prism
heading: "Exercise: Applying Hebb's Rule"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 2rem; align-items: center;">
<div>

- Initially $w=0$ and the learning rate is $\eta=0.5$.

- What is $w$ after the four experiences on the right, in order?

- Rule: $w \leftarrow w + \eta\, x\, y$

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

</div>
<div style="font-size: 0.85em;">

| Experience | $x$ (earlier) | $y$ (later) |
|:---:|:---:|:---:|
| 1 | 1 | 1 |
| 2 | 1 | 0 |
| 3 | 1 | 1 |
| 4 | 0 | 1 |

</div>
</div>

---
layout: prism
heading: "Solution: Applying Hebb's Rule"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1fr 1.4fr; column-gap: 2rem; align-items: center;">
<div style="font-size: 0.85em;">

| Experience | $x\,y$ | Added | $w$ |
|:---:|:---:|:---:|:---:|
| 1 | 1 | 0.5 | 0.5 |
| 2 | 0 | 0 | 0.5 |
| 3 | 1 | 0.5 | 1.0 |
| 4 | 0 | 0 | 1.0 |

</div>
<div>

- Each time, add $\eta\,x\,y$ to $w$.

- The answer is <span class="hl">$w=1.0$</span>. Only the two times the neurons <span class="hl">fired together</span> strengthened the connection.

- Notice: under this rule $w$ can <span class="hl">only grow</span>. There is no way for it to shrink.

</div>
</div>

---
layout: prism
heading: Synapses Really Do Change
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Hebb's idea remained a hypothesis for more than twenty years before experiments confirmed it.

- <span class="hl">Long-term potentiation (LTP)</span>: in 1973 Bliss and Lømo showed, in the rabbit hippocampus, that strong repeated stimulation leaves the response of synapses <span class="hl">enlarged for hours or longer</span>.

- Learning in *Aplysia* (Kandel, Week 4): when the sea slug learns, particular synapses weaken or strengthen.
  - Short-term memory: a change in the strength of existing synapses. Long-term memory: <span class="hl">the growth of new synapses</span>.

- The property that synaptic strength changes with experience is <span class="hl">synaptic plasticity</span>.

<div class="sub-item">

Walk across a grassy field once and no trace remains. When many people walk the same way again and again, a path forms, and once there is a path it is walked more easily.

</div>

</div>

---
layout: prism
heading: "Where Is Memory? Patient H.M."
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- In 1953 Henry Molaison (H.M.), who had severe epilepsy, had the <span class="hl">hippocampus</span> and surrounding tissue removed on both sides of his brain.
  - Old memories, intelligence, and personality were largely intact.
  - But he <span class="hl">could no longer remember new things</span>. Meeting someone again a few minutes later, he treated them as a stranger.

- He <span class="hl">could learn new skills</span>: practicing mirror drawing for several days, he got better, yet had no memory of ever having practiced.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.78em;">

| Kind of memory | Examples | In H.M. |
|---|---|---|
| Memory for facts and events | Yesterday's lunch, the name of someone you just met | Could not form new ones |
| Memory for skills and habits | Riding a bicycle, mirror drawing | Could learn new ones |

</div>

- Memory is not one thing. The hippocampus is necessary for forming <span class="hl">new memories of facts and events</span>.

</div>

---
layout: prism
heading: "What Hebb's Rule Lacks"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Hebb's rule gave us the big picture: <span class="hl">learning = change at the synapse</span>. As a learning rule, however, it falls short.

- <span class="hl">It only grows.</span> Each joint firing strengthens the connection, and there is no way to weaken it. It cannot explain extinction.

- <span class="hl">It does not look at the outcome.</span> The rule checks only whether two neurons fired together. Whether the result was good or bad, whether the prediction was right or wrong, is not taken into account.

- Yet all the learning in Section 1 was about outcomes and predictions.

- What is needed is a rule that <span class="hl">"adjusts by the amount it was wrong"</span>.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Conditioning: Learning Connections</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Synapses Change</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Reward and Prediction Error</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Learning happens when you are surprised</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Dopamine and reinforcement learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Three kinds of learning</span></p>
  </div>

</div>

---
layout: prism
heading: Learning Happens When You Are Surprised
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Rescorla and Wagner (1972): learning happens <span class="hl">only when expectation and reality differ</span>.
  - The first time food follows the bell, the dog is surprised. It learns a lot.
  - After many repetitions, food is not surprising. There is nothing more to learn.

- The difference is the <span class="hl">prediction error</span>, and the expectation is adjusted by it:

$$
\delta = R - V, \qquad V \leftarrow V + \alpha\,\delta
$$

- $R$: the reward actually received (1 or 0). $V$: the expectation on hearing the bell. $\alpha$: the learning rate, between 0 and 1.

- $\delta>0$: better than expected. $\delta<0$: worse than expected. $\delta=0$: as expected.

<div class="sub-item">

What changes your opinion of a restaurant is not the taste itself but the difference between the taste and what you expected.

</div>

</div>

---
layout: prism
heading: "Playground: Expectation and Surprise"
---

<NotesPg :zoom="0.8"><RpePlay lang="en" /></NotesPg>

---
layout: prism
heading: "Exercise: Two Bells"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The initial expectation is $V=0$ and the learning rate is $\alpha=0.5$.

- Food ($R=1$) follows the bell <span class="hl">twice</span>. What is the expectation $V$ after the second time?

- If this continues, what value does $V$ approach?

- Rule: $\delta = R - V$, then $V \leftarrow V + \alpha\,\delta$

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Two Bells"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- First time: $\delta = 1 - 0 = 1$, $\ V \leftarrow 0 + 0.5\times 1 = 0.5$

- Second time: $\delta = 1 - 0.5 = 0.5$, $\ V \leftarrow 0.5 + 0.5\times 0.5 = 0.75$. The answer is <span class="hl">$V=0.75$</span>.

- Continuing gives $0.875,\ 0.9375,\ \dots$, getting <span class="hl">closer and closer to 1</span>, because each step covers half the remaining distance.

- As $V$ approaches 1, the error $\delta$ approaches 0 and learning stops by itself. The <span class="hl">learning curve</span>, fast at first and slow later, comes out of this formula.

- This rule fixes both limits of Hebb's rule: a negative error <span class="hl">lowers</span> the expectation (extinction), and it looks at the <span class="hl">outcome</span> $R$.

</div>

---
layout: prism
heading: "Dopamine: Prediction Error in the Brain"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- In the 1990s Wolfram Schultz recorded <span class="hl">dopamine</span> neurons in monkeys shown a cue (a light) and given juice a moment later.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Situation | Activity of dopamine neurons | $\delta$ |
|---|---|:---:|
| Before learning: juice arrives unannounced | **Increases** when the juice arrives | Positive |
| After learning: juice arrives after the cue, as expected | **No change** when the juice arrives (it increases at the cue instead) | 0 |
| After learning: the cue appears but no juice comes | **Decreases** at the time the juice was due | Negative |

</div>

- Dopamine neurons signal not the reward itself but <span class="hl">"was it better or worse than expected?"</span>: the <span class="hl">reward prediction error</span>.

- A remarkable match: Sutton and Barto built algorithms for machines that learn from reward, with a prediction error as the key signal. In 1997 Schultz, Dayan, and Montague showed that dopamine neurons are active <span class="hl">in the same pattern</span>.

</div>

---
layout: prism
heading: Reinforcement Learning
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Learning by trial and error while receiving rewards is <span class="hl">reinforcement learning</span>: the operant conditioning of Section 1, carried out by a machine.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Element | Meaning | A rat in a maze | An AI playing Go |
|---|---|---|---|
| State | The current situation | Where it is standing | The position on the board |
| Action | What can be chosen | Left, right, straight | The points where a stone can go |
| Reward | What is obtained as a result | Cheese | +1 for a win, −1 for a loss |
| Goal | Find the way of acting that earns the most reward | The route to the cheese | Winning moves |

</div>

- The method is the same: hold an <span class="hl">expectation</span> of how good each situation and action is, and <span class="hl">adjust it by the error</span> against the actual result.

- The <span class="hl">exploration and exploitation</span> of Week 4 is needed here. AlphaGo (2016) improved by playing itself an enormous number of times.

---
layout: prism
heading: Three Kinds of Learning
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Kind | What it learns from | In people | Machine examples |
|---|---|---|---|
| **Supervised learning** | Examples labeled with the correct answer | A teacher says "this is a cat" | Photo classification, spam filters |
| **Unsupervised learning** | Data without correct answers | A baby comes to tell speech sounds apart just by listening | Grouping similar things |
| **Reinforcement learning** | Rewards that follow actions | Learning to ride a bicycle by falling off | Games, robot control |

</div>

- What the three share: all <span class="hl">predict, compare with reality, and adjust by the amount they were wrong</span>. They differ only in what they compare against.

- In Week 6 we study the perceptron, the simplest machine that does supervised learning. Its learning rule too is "adjust by the amount you were wrong".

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

- <span class="hl">Classical conditioning</span> learns the relation between stimuli and yields prediction. <span class="hl">Operant conditioning</span> learns the relation between behavior and outcome and yields control.

- <span class="hl">Hebb's rule</span>: the connection between neurons that fire together grows stronger, $w \leftarrow w + \eta\,x\,y$. Physically, learning is <span class="hl">synaptic plasticity</span>.

- Patient H.M. showed that the <span class="hl">hippocampus</span> is needed to form new memories, and that there are several kinds of memory.

- Learning happens when expectation and reality differ: <span class="hl">prediction error</span> $\delta = R - V$, and $V \leftarrow V + \alpha\,\delta$.

- <span class="hl">Dopamine</span> neurons signal reward prediction error. Supervised, unsupervised, and reinforcement learning all <span class="hl">adjust by the amount they were wrong</span>.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 05 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Writing in English with AI</p>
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

- Turn ideas you organized in Korean into an English paragraph <span class="hl">yourself</span>.

- Get corrections from AI with <span class="hl">a reason for each change</span>, and judge for yourself whether to accept it.

- Set your own standard for <span class="hl">where help ends and ghostwriting begins</span>.

- Activities 1–3 individually, Activity 4 with your partner. One conversational AI tool and one translation tool; Claude and similar tools are recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 20 min | 1. Writing a draft on your own |
| 20 min | 2. Corrections with reasons |
| 10 min | 3. Comparing with a translation tool |
| 15 min | 4. Swapping with your partner |
| 5 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: The Line between Help and Ghostwriting
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- You practice using AI as a <span class="hl">writing teacher</span>, not as someone who writes for you. Applying the distinction from Week 2 to writing:

<div style="margin: 0.6rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Uses that support learning | Uses that replace learning |
|---|---|
| Having grammar errors in your own sentences found and explained | Giving only a topic and receiving a whole paragraph |
| Receiving two or three alternatives for an awkward phrase and choosing one yourself | Having a Korean text translated whole and submitting it as is |
| Having gaps in your argument pointed out as questions | Pasting in the AI's rewrite without reading it |

</div>

- There is one test: <span class="hl">can I explain why every sentence I submit is written the way it is?</span>

---
layout: prism
heading: "Activity 1: A Draft on Your Own (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Choose the one thing from this week's lecture that struck you most (for example Pavlov's dogs, patient H.M., dopamine and prediction error).

- First write three lines of notes <span class="hl">in Korean</span>: what it is, why it is interesting, what it connects to.

- From those notes, write an English paragraph <span class="hl">without AI</span>, 150–200 words.
  - You may use a dictionary. Clumsy sentences are fine.
  - Use the table of terms on this week's overview page.

- <span class="hl">Save this draft as it is.</span> You will compare it with the revised text later.

---
layout: prism
heading: "Activity 2: Reasoned Corrections (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Give the draft to the AI with a request like this:
  - "Below is an English paragraph I wrote. <span class="hl">Do not rewrite it.</span> Point out, one by one, the places where the grammar is wrong or the phrasing is awkward. For each, give (1) the original sentence, (2) the corrected sentence, and (3) the reason, in a table."

- Read the suggestions one at a time and decide: <span class="hl">accept</span> (I understand the reason and judge it correct), <span class="hl">reject</span> (it changes the meaning), or <span class="hl">hold</span> (I do not understand; ask for a simpler explanation).

- Apply only the accepted ones to your draft <span class="hl">by hand</span>. Do not copy and paste.

- Look for error types that repeat (articles, tense, singular and plural). Write down the single most frequent type.

<div class="sub-item">

If you only say "fix it", the AI smoothly rewrites the whole text and you cannot tell what changed or why. Its grammar explanations can be wrong too; check odd ones in a dictionary or grammar reference.

</div>

</div>

---
layout: prism
heading: "Activities 3 and 4 (10 + 15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">Activity 3: comparing with a translation tool</span>
  - Put the three lines of Korean notes into a translation tool and translate them into English.
  - Compare with your paragraph. Are there expressions you did not know? Does the translation say something different from what you meant?
  - Pick just <span class="hl">two expressions worth learning</span> and write them down. Do not use the translated text as it is.

- <span class="hl">Activity 4: swapping with your partner</span>
  - Swap revised paragraphs and read.
  - Pick <span class="hl">one sentence whose meaning is not clear</span> in your partner's text and ask about it. The writer explains the sentence out loud in other words.
  - If there is a sentence you cannot explain, it is not yet your sentence. Rewrite it in your own words.

</div>

---
layout: prism
heading: What to Submit
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Individually, at most one A4 page.
  - <span class="hl">The first draft</span> (before using AI) and <span class="hl">the revised paragraph</span> (150–200 words)
  - <span class="hl">Revision record</span>: three suggestions you accepted and one you rejected, with the reason for each
  - Your single <span class="hl">most frequent type of error</span>
  - <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - Comparing the first draft with the revised paragraph, what changed the most?
  - Was there a suggestion from the AI that you did not accept? Why?
  - What is one thing you will watch for yourself the next time you write in English?

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: animals learn <span class="hl">connections</span>; physically, learning is a <span class="hl">change at the synapse</span>; and the brain learns when it is <span class="hl">surprised</span>, adjusting by the prediction error.

- In the lab you used AI as a <span class="hl">writing teacher</span>: your own draft first, corrections with reasons, and your own decision on each.

- <span class="hl">Next week (W06)</span>: How machines learn
  - Session A: the perceptron, two winters and a revival, memorizing and generalizing
  - Session B: training a model without code
  - Before class: read the Week 6 overview page of the lecture notes

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
