---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 4
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-4-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 04: The Evolution of Intelligence: Why Learn?</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span class="text-gray-900 dark:text-gray-100">The Evolution of Intelligence</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Life, Genes, and the Brain</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">From Reflex to Learning</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Exploration and Exploitation</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Researching with AI</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">From memory vs. looking things up</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Researching a topic</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Verifying sources in three steps</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 3
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A neuron <span class="hl">adds, compares, and sends</span>: it multiplies inputs by weights, adds them, and fires if the sum crosses a threshold.

- The McCulloch–Pitts neuron builds logic gates. One neuron cannot compute XOR; <span class="hl">connected neurons</span> can.

- In that model every weight was <span class="hl">set by a person</span>. It did not learn.

- This week: why did living things come to <span class="hl">learn</span> at all?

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

- <span class="hl">What</span> did the brain arise <span class="hl">to do</span>?

- Genes could fix all behavior in advance. Why bother <span class="hl">learning</span>?

- Should I choose the good thing I already know, or try something I do not know?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Life, Genes, and the Brain</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Choosing without a brain</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The brain is for moving</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What genes delegated to the brain</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">From Reflex to Learning</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Exploration and Exploitation</span></p>
  </div>

</div>

---
layout: prism
heading: Back to the Definition of Intelligence
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Week 1: <span class="hl">intelligence is the ability to grasp a situation and choose actions that fit a goal.</span>

- What is the goal of a living thing? The most basic feature of life is <span class="hl">self-replication</span>: maintaining itself and leaving offspring.

- So intelligence is not a special ability only humans have. It is <span class="hl">the ability to make decisions in order to survive in a changing environment</span>.

- Choosing a fitting action does not require a brain.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Organism | What it does | How |
|---|---|---|
| Bacterium | Moves toward where there is more food | Keeps going straight while the concentration rises; turns in a random direction when it falls |
| Plant | Grows toward the light | The side of the stem that gets less light grows faster, so the stem bends |

</div>

- These responses are <span class="hl">fixed</span>. They do not change.

</div>

---
layout: prism
heading: The Brain Is for Moving
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Nervous systems appear in <span class="hl">animals that move</span>. Plants and fungi have no brain.

- The life of the <span class="hl">sea squirt</span> shows this well.
  - A young sea squirt swims around like a tadpole, looking for a place to settle. At this stage it has a simple brain and nerve cord.
  - Once it attaches to a rock, it never moves again. It then absorbs much of the nervous system it no longer needs.

- An animal that moves must decide at every moment: where to go, approach or flee, eat or not. Without movement there is far less to decide.

<div class="sub-item">

Before it is "an organ for thinking", the brain is <b>an organ for deciding how to move next</b>. Seeing, hearing, and remembering all serve to choose better actions.

</div>

</div>

---
layout: prism
heading: "Exercise: Why Does a Tree Have No Brain?"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A tree lives for hundreds of years and goes through many changes in its environment.

- Why does a tree have <span class="hl">no brain</span>?

- Answer with this fact in mind: <span class="hl">building and maintaining a brain has a cost.</span>

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Why Does a Tree Have No Brain?"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The benefit of a brain is <span class="hl">choosing actions quickly</span>. A tree cannot move quickly, so quick decisions are of no use to it.

- A tree does respond to its environment: it grows toward light and drops its leaves with the seasons. Such slow responses can be handled by chemical signals and growth alone.

- Meanwhile the brain is an <span class="hl">expensive organ</span>. The human brain is about 2% of body weight but uses about 20% of the energy the body consumes at rest.

- An organ that brings cost without benefit is not maintained by evolution. The sea squirt removing its nervous system after settling is the same story.

---
layout: prism
heading: What Genes Delegated to the Brain
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- The body and basic behavior of an organism are written in its <span class="hl">genes</span>. Genes change through <span class="hl">evolution</span> by <span class="hl">natural selection</span>. The problem is <span class="hl">speed</span>.

<div style="margin: 0.5rem auto 0 auto; width: 86%; font-size: 0.8em;">

| Way of adapting to the environment | Time needed to change | What changes |
|---|---|---|
| Evolution | Many generations | Genes |
| Learning | Seconds to years | The brain (synaptic strengths) |
| Reflex | Thousandths of a second | Nothing; it is already fixed |

</div>

- Genes cannot respond to a predator that appeared today. So instead of deciding directly, genes <span class="hl">built an organ that makes decisions</span>: the brain.
  - Genes set the structure of the brain and the defaults for good and bad (hunger, pain, sweetness).
  - How exactly to act is decided by the brain on the spot.

<div class="sub-item">

Owner and employee: the owner cannot give instructions for every task, so hands over the work and sets reward rules. People handing work to AI must also define a "good result". (Week 12)

</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Life, Genes, and the Brain</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">From Reflex to Learning</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Reflex and instinct</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Learning and its cost</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The trade-off between instinct and learning</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Exploration and Exploitation</span></p>
  </div>

</div>

---
layout: prism
heading: Reflex and Instinct
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A <span class="hl">reflex</span> is a fixed response that follows a fixed stimulus automatically.
  - Touch something hot and the hand pulls away before you feel the heat.
  - It passes through only a few neurons, so it is <span class="hl">fast</span>. In exchange, it <span class="hl">does not change</span>.

- An <span class="hl">instinct</span> is an inborn way of behaving, longer and more complex than a reflex.
  - A greylag goose rolls a stray egg back to the nest. Take the egg away midway and she <span class="hl">finishes the motion with no egg there</span>.
  - It is ready at birth, and there are no dangerous mistakes during learning.

- The disadvantage of instinct: <span class="hl">when the environment changes, it is wrong.</span>
  - Hatchling sea turtles crawl toward brightness, once the moonlit sea. With street lamps, they crawl toward land.
  - The rule is the same as ever; the assumption behind the rule has broken.

</div>

---
layout: prism
heading: Learning and Its Cost
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">Learning</span> is a change in behavior as a result of experience.

- The simplest learning is <span class="hl">habituation</span>: touch the sea slug *Aplysia* lightly and it withdraws its gill; repeat the harmless touch and it withdraws less and less.
  - Eric Kandel showed that the <span class="hl">synapse</span> between the sensory and motor neuron <span class="hl">weakens</span> (Nobel Prize 2000).
  - Learning is a <span class="hl">change in synaptic strength</span>: the weight $w$ of Week 3 changes. (Week 5)

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.78em;">

| Cost | Description |
|---|---|
| Time | While learning, you are not yet good at it. A human takes well over ten years to live independently |
| Mistakes | The "error" in trial and error can be fatal |
| Energy | A large brain capable of learning takes a lot of energy to maintain |
| Care | Someone has to protect the learner while it learns |

</div>

</div>

---
layout: prism
heading: The Trade-off between Instinct and Learning
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.8em;">

| | Instinct | Learning |
|---|---|---|
| Ready when | At birth | After experience |
| When the environment stays the same | Fast and accurate | Loses by the cost of learning |
| When the environment changes | Repeats the wrong action | Adapts to the new environment |
| Where the knowledge is stored | Genes | Brain |
| Who revises the knowledge | Evolution (over generations) | The individual itself (within a lifetime) |

</div>

- Which is better depends on <span class="hl">how fast the environment changes</span>.
  - What does not change for millions of years (gravity, day and night) is better left to instinct.
  - What changes within a lifetime (where the food is, who is a friend) has to be learned.

- Real animals mix the two. Humans too have reflexes and instincts, and build learning on top.

---
layout: prism
heading: "Exercise: If the Environment Never Changed"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- If the environment <span class="hl">never changed at all</span>, would learning be needed?

- Consider two cases separately.
  - (1) The environment does not change, and the genes can hold everything needed for that environment.
  - (2) The environment does not change, but the knowledge needed is too much to fit in the genes.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: If the Environment Never Changed"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">Not needed.</span> If the environment stays the same and all the needed behavior can be written in the genes, instinct is best. The time and mistakes of learning and the cost of a large brain are all wasted.

- (2) <span class="hl">Needed.</span> There is a limit to how much information genes can hold. The layout of the forest you live in, the faces of your group, the words of your mother tongue cannot all be written in the genes. Such things have to be <span class="hl">filled in after birth</span>.

- So there are two reasons learning is needed: because the environment <span class="hl">changes</span>, and because the world is <span class="hl">too complex</span>.

<div class="sub-item">

You can check case (1) in the playground of Section 3 by setting the environment to "never changes".

</div>

---
layout: prism
heading: Instinct and Learning in AI
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.88em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Living things | AI | What they share |
|---|---|---|
| Instinct | Rule-based AI | Knowledge is put in **in advance**. Accurate in anticipated situations, wrong outside them |
| Learning | Machine learning | Knowledge is obtained **from experience (data)**. Can adapt to new situations, at the cost of learning |
| Evolution revises the genes | People revise the rules | Slow, and revised from outside |
| The individual learns by itself | The model learns from data | Fast, and revised from inside |

</div>

- A hatchling fooled by street lamps is like a rule-based program that gives a nonsensical answer to an input nobody anticipated.

- The history of AI moved from <span class="hl">"writing in the rules"</span> to <span class="hl">"having them learned"</span>. It resembles the path taken by living things. (Week 6)

- Today's AI mixes the two: people design the structure of a neural network (the counterpart of instinct), and the weights are learned from data.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Life, Genes, and the Brain</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">From Reflex to Learning</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Exploration and Exploitation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The usual restaurant and the new one</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The two-armed bandit problem</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Exploration in living things and in AI</span></p>
  </div>

</div>

---
layout: prism
heading: The Usual Restaurant and the New One
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- You are going out for lunch. There are two options.
  - <span class="hl">Your usual restaurant</span>: it has always been fine. It cannot go wrong.
  - <span class="hl">A newly opened restaurant</span>: it may be far better than the usual one, or terrible. You cannot know before going.

- This is the <span class="hl">exploration–exploitation dilemma</span>.
  - <span class="hl">Exploitation</span>: choose the best option found so far.
  - <span class="hl">Exploration</span>: try something unknown to find out whether it is better.

- Only exploiting means never discovering something better. Only exploring means never using what you found.

- To learn, you have to try things. But while you are trying things, you miss out on the good thing you already know.

---
layout: prism
heading: The Two-Armed Bandit Problem
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A slot machine has two levers (arms). Each arm pays out with a fixed probability every time it is pulled.
  - The two probabilities are <span class="hl">different</span>, and we <span class="hl">do not know</span> them.
  - The goal is to win as often as possible in a fixed number of pulls. A win is the <span class="hl">reward</span>.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Strategy | Method | In terms of living things |
|---|---|---|
| Instinct | Keep pulling the arm that was good at the start | Act as written in the genes |
| Learning | Mostly pull the arm that has done better so far, and occasionally (a fraction $\varepsilon$ of the time) pull a random arm | Revise judgments by experience, and sometimes try something new |
| Random | Pull a random arm every time | Make no use of experience |

</div>

- The $\varepsilon$ (epsilon) of the learning strategy is the <span class="hl">exploration rate</span>. With $\varepsilon=0.1$ it explores about one time in ten.

---
layout: prism
heading: "Playground: Instinct against Learning"
---

<NotesPg :zoom="0.8"><BanditPlay lang="en" /></NotesPg>

---
layout: prism
heading: What the Experiment Shows
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Try it:
  - Pull the arms yourself about 20 times. When did you become sure which arm is better?
  - Compare the three strategies with the environment set to <span class="hl">"never changes"</span>, then to <span class="hl">"the good arm switches every 30 pulls"</span>.
  - In the changing environment, set $\varepsilon$ to 0, 0.1, 0.5, and 1.

- <span class="hl">If the environment does not change, instinct wins.</span> It knows the good arm from the start, so it does not need to explore. The learning strategy loses by the amount it spends on exploring.

- <span class="hl">If the environment changes, learning wins.</span> Instinct does not notice that the good arm has switched and keeps pulling the bad one.

- This is the trade-off between instinct and learning from Section 2.

---
layout: prism
heading: "Exercise: The Exploration Rate"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- If the exploration rate of the learning strategy is <span class="hl">$\varepsilon=1$</span>, which strategy does it become?

- With <span class="hl">$\varepsilon=0$</span>, what is the danger in an environment where the good arm switches?

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: The Exploration Rate"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- With $\varepsilon=1$ it pulls a random arm every time. <span class="hl">It is the same as the random strategy.</span> It makes no use of what it has learned.

- With $\varepsilon=0$ it never explores and only pulls the arm it currently believes is better. Then <span class="hl">its information about the arm it does not pull is never updated.</span>

- If the other arm becomes good, it has no way of knowing, so it notices the change late.

- A good value lies somewhere in between, and <span class="hl">the faster the environment changes, the more exploring is needed</span>.

---
layout: prism
heading: Exploration in Living Things and in AI
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Animals solve this problem too.
  - Honeybees keep visiting a good patch of flowers, but some of them set out to find new patches.
  - Young animals try many things through play and curiosity, and tend to choose the familiar as they age. One view sees childhood as "the time for exploration".

- <span class="hl">Curiosity</span> can be seen as a device that makes us explore even when there is no immediate reward.

- The same problem appears in AI.
  - A recommender system: show only what has sold well, or test something new?
  - An AI learning a game: play only the best move found so far, or try a move it has never played?

- Learning by trial and error while receiving rewards is <span class="hl">reinforcement learning</span>. (Week 5)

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

- Intelligence is <span class="hl">the ability to make decisions in order to survive in a changing environment</span>. The brain appeared in animals that move; its job is to decide the next action.

- Genes change slowly, so they <span class="hl">delegate decisions to the brain</span> and set only the defaults for good and bad.

- <span class="hl">Reflexes and instincts</span> are fast and need no learning, but are wrong when the environment changes. <span class="hl">Learning</span> is a change in synaptic strength, and it has costs.

- Learning is needed because the environment <span class="hl">changes</span> and the world is <span class="hl">too complex</span> to fit in the genes. Instinct and learning correspond to rule-based AI and machine learning.

- To learn you must <span class="hl">explore</span>; to gain you must <span class="hl">exploit</span>. A fixed strategy wins when nothing changes; a learning strategy wins when things change.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 04 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Researching with AI</p>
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

- Tell apart an AI's <span class="hl">answer from memory</span> and its <span class="hl">answer grounded in search or material</span>.

- Check sources given by AI in <span class="hl">three steps</span>.

- Summarize what you found on one page, with a <span class="hl">source verification table</span>.

- Work in pairs: one tool with web search and one for comparison. Claude and similar tools are recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 15 min | 1. From memory vs. looking things up |
| 30 min | 2. Researching a topic and verifying sources |
| 15 min | Sharing results |
| 10 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: Two Ways of Answering, Three Steps of Checking
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.78em;">

| | Answering from memory | Answering by looking things up |
|---|---|---|
| Basis | Text seen during training | Web pages searched now, material you uploaded |
| Sources shown | None, or possibly invented | Real links attached |
| Recent information | Not known | Can be found |
| Remaining risk | Hallucination | Misreading a source, or choosing an unreliable one |

</div>

- Looking things up is more reliable, but <span class="hl">an attached link does not mean the content is right.</span>

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.78em;">

| Step | Question | How to check |
|:---:|---|---|
| 1 | Does the source **actually exist**? | Open the link. For a paper, search for its title |
| 2 | Does the source **really say that**? | Find the sentence in the original |
| 3 | Can the source **be trusted**? | Who wrote it, when, and does it agree with other sources? |

</div>

---
layout: prism
heading: "Activity 1: Memory vs. Looking Up (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- With search turned <span class="hl">off</span> (or in a tool without search), ask:
  - "Tell me the result of the 1997 match between Deep Blue and Kasparov, including the score by games, and give three sources."

- Ask the same question with search turned <span class="hl">on</span>.

- Compare the two answers.
  - Do the scores and dates agree?
  - Do the sources given actually open?

---
layout: prism
heading: "Activity 2: Researching and Verifying (30 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Choose one topic from the history of AI (they connect to Weeks 6–7):
  - The 1969 book *Perceptrons* / Deep Blue vs. Kasparov (1997) / ImageNet and AlexNet (2012) / AlphaGo vs. Lee Sedol (2016)

- Have the AI tool do the research. Put the <span class="hl">four elements</span> from Week 2 into your question.
  - "A first-year AI major is preparing a presentation. About &#91;topic&#93;, summarize what happened, why it matters, and what changed afterwards, in three sentences each. Attach a source to every sentence."

- Pick <span class="hl">five factual claims</span> (dates, numbers, names, cause and effect). For each, go through the <span class="hl">three steps</span> and record the result. Remove or correct claims that could not be confirmed.

- Ask the comparison tool about the same topic and find where the two tools differ.

<div class="sub-item">

Asking the AI to "check" a source is not verification. <b>Open it yourself</b> and read. Find-in-page (Ctrl+F) helps.

</div>

</div>

---
layout: prism
heading: What to Submit
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- One submission per pair, at most one A4 page.
  - <span class="hl">Research memo</span>: what happened, why it matters, what changed afterwards (2–3 sentences each, confirmed content only)
  - <span class="hl">Source verification table</span> (below) and <span class="hl">AI use statement</span>

<div style="margin: 0.4rem auto 0 auto; width: 96%; font-size: 0.78em;">

| Factual claim | Source given by AI | 1. Exists? | 2. Says that? | 3. Trustworthy? | Verdict |
|---|---|:---:|:---:|:---:|---|
| (e.g.) … | … | ○ | × | ○ | Rewritten |

</div>

- Looking back:
  - How many of the five claims passed all three steps?
  - At which step did the most common problem arise?
  - How will you change your question the next time you research with AI?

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

- This week: the brain is for <span class="hl">deciding the next action</span>. Genes delegate decisions to the brain. Instinct is fast but fixed; <span class="hl">learning adapts, at a cost</span>. Every learner faces <span class="hl">exploration vs. exploitation</span>.

- In the lab you separated answers from memory from answers that look things up, and <span class="hl">checked sources yourself</span> in three steps.

- <span class="hl">Next week (W05)</span>: How the brain learns
  - Session A: conditioning, how synapses change, reward and prediction error
  - Session B: writing in English with AI
  - Before class: read the Week 5 overview page of the lecture notes

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
