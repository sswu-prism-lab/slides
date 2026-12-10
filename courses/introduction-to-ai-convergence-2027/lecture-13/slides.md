---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 13
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-13-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 13: AI Convergence in Practice, and the Road Ahead</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">Limits and Responsibility</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">AI Convergence in Practice</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI Convergence in Practice</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Connecting Brain and Computer</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">The Road Ahead</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Project Workshop</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Checking yourselves</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Swapping with another team; deciding what to fix</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Building the presentation skeleton</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 12
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI <span class="hl">can be wrong and cannot bear responsibility</span>. Responsibility for a decision made using AI stays with the person who made it.

- <span class="hl">Fluency is not evidence</span> of understanding or of a mind.

- Decide what to hand over by the size of the harm, how easy it is to check, and whether it can be undone.

- In Week 1 we called AI convergence "combining AI with field knowledge to solve the field's problems" and passed over it with one table. Now you know how a model learns and where it goes wrong. <span class="hl">With those eyes we look again.</span>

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

- <span class="hl">By what process</span> does AI become something useful in a real setting?

- How is AI, which started from the brain, used in turn <span class="hl">to understand and help the brain</span>?

- <span class="hl">What should you prepare</span> over the next four years?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI Convergence in Practice</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Science: a fifty-year-old problem</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Medicine and industry</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The process the three cases share</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Connecting Brain and Computer</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The Road Ahead</span></p>
  </div>

</div>

---
layout: prism
heading: "Science: A Fifty-Year-Old Problem"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- A <span class="hl">protein</span> is a chain of amino acids that folds into a particular three-dimensional shape. <span class="hl">The shape is the function.</span> Computing the shape from the order alone was a major open problem in biology for half a century.

- In 2020 <span class="hl">AlphaFold</span> reached accuracy close to that of experiment. Predicted structures for more than 200 million proteins are free to use. (2024 Nobel Prize in Chemistry)

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Element | In the case of AlphaFold | Where we learned it |
|---|---|---|
| **The problem was clear** | The input (amino-acid order) and the output (3D structure) are well defined | Week 10: the spec |
| **There was data** | About 170,000 structures determined by experiment and made public over decades | Week 6: the three ingredients |
| **There was a test** | A competition every two years on structures not yet published | Week 11: no data contamination |
| **Field knowledge went in** | Amino acids that change together in evolution lie close together | Week 1: understanding a field |
| **Verification continues** | A prediction is a hypothesis. Important structures are still confirmed by experiment | Week 2: verify outside the AI |

</div>

- This success does not belong to AI alone: experimental scientists <span class="hl">made their data available to everyone</span>, and others ran a fair <span class="hl">test</span>.

</div>

---
layout: prism
heading: "Medicine: AI That Reads the Brain"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Method | What it measures | Strength | Limit |
|---|---|---|---|
| **EEG** | Electrical signals at the surface of the head | Fast, at the scale of thousandths of a second. Cheap and simple | Hard to tell which region a signal came from. Noisy |
| **fMRI** | Changes in blood flow by brain region | Shows in detail which regions are active | Slow, at the scale of seconds. Large and expensive equipment |

</div>

- These signals are too complex and subtle to read by eye. Research applies deep learning to find signs of brain disease early or to assist diagnosis. This is the instructor's research field.

---
layout: prism
heading: PRISM Lab Research Overview
---

<div style="text-align: center;">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aic/prism-research-overview.png" style="max-height: 20.5rem; margin: 0 auto; display: block;" />
  <p style="color:#9aa0a6; font-size: 0.8rem; margin: 0.3rem 0 0 0;">From left: biomedical data, deep representation learning, downstream tasks.</p>
</div>

---
layout: prism
heading: Why Medicine Is Hard for AI
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Difficulty | What it is | Where we learned it |
|---|---|---|
| Data is scarce | Obtaining one patient's data takes great cost and consent | Week 6: data |
| People differ | A model that worked in one hospital may fail in another | Week 6: generalization |
| Bias is dangerous | If data from a particular age, sex, or ethnicity is scarce, misdiagnosis rises in that group | Week 12: bias |
| The data cannot leave | Medical records are the most sensitive personal data | Week 11: running locally |
| Reasons must be given | Doctor and patient need to know "why was it judged so?" | Week 12: explanation |
| Mistakes do great harm | A missed disease, an unnecessary treatment | Week 12: criteria for handing over |

</div>

- The question is the same across topics: <span class="hl">how can something reliable be learned from data that is scarce, noisy, and different for every person?</span>

- So medical AI is designed <span class="hl">to assist doctors, not to replace them</span>: "take drafts only" or "take review only" (Week 12). Before use on patients it must pass <span class="hl">validation</span> on data from several hospitals and <span class="hl">approval</span> by the authorities.

</div>

---
layout: prism
heading: "Industry: Data from the Factory"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- In a factory that makes products such as semiconductors, countless sensors record temperature, pressure, and time through hundreds of process steps.
  - <span class="hl">Predicting defects</span> before final inspection; <span class="hl">finding causes</span> among hundreds of steps; <span class="hl">detecting equipment anomalies</span> before a machine breaks down.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Difficulty | What it is |
|---|---|
| Defects are rare | Most products are normal. Answering "all normal" already gives high accuracy. It is easy to be fooled by the single number called accuracy |
| The environment changes | Replacing equipment or revising a process changes the data: the "changing environment" of Week 4. The model has to be retrained continually |
| The shop floor must accept it | Even if the model says "this machine is abnormal", it is useless unless the engineers on site trust it and act |
| The data is a company secret | It cannot be sent out |

</div>

- <span class="hl">What is measured</span> often matters more than the model.

</div>

---
layout: prism
heading: The Process the Three Cases Share
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.94em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Step | What is done | The ability mainly needed |
|:---:|---|---|
| 1 | **Define the problem**: whose problem is it, and what changes if it is solved? | Field knowledge |
| 2 | **Gather and examine the data**: what is there, what is missing, where is it skewed? | Field knowledge + AI |
| 3 | **Build the model** | AI |
| 4 | **Validate**: does it work on unseen data and under other conditions? | AI + field knowledge |
| 5 | **Put it into the field**: who uses it, when, and how? What happens when it is wrong? | Field knowledge |
| 6 | **Monitor and revise**: when the environment changes, do it again | Both |

</div>

- Building the model is <span class="hl">one of six steps</span>: the same shape as the software process of Week 10.

- As AI advances, step 3 gets easier. The share of <span class="hl">defining the problem, validating, and putting it into the field</span> grows.

- Your team project went through this process too, on a small scale.

</div>

---
layout: prism
heading: "Exercise: 97% Accuracy"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A hospital announces: <span class="hl">"The AI we built diagnoses lung disease with 97% accuracy."</span>

- Write down <span class="hl">five things to ask</span> before trusting and using this number.

- Draw on everything you have learned so far.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: 97% Accuracy"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">What data was it tested on?</span> The same hospital as the training data, or a different one? (Week 6: generalization)

- <span class="hl">What fraction of the patients actually had the disease?</span> If only 3 in 100 have it, answering "all normal" already gives 97%.

- <span class="hl">How does it do by group?</span> Does accuracy differ by age or sex? (Week 12: bias hidden by the average)

- <span class="hl">What kind of errors are the 3%?</span> Missing a disease that is there, or reporting one that is not? The harm of the two mistakes differs.

- <span class="hl">Who measured it?</span> The makers themselves, or an independent body? (Week 11: reading leaderboards)

- <span class="hl">A single number is not an answer but the start of the questions.</span>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI Convergence in Practice</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Connecting Brain and Computer</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Reading brain signals</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Decoding and brain–computer interfaces</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The questions this technology raises</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">The Road Ahead</span></p>
  </div>

</div>

---
layout: prism
heading: Reading Brain Signals
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- This course started from the brain. Now we reverse the direction: AI is used <span class="hl">to read and help the brain</span>.

- When very many neurons are active together, the electrical trace can be picked up outside the head: <span class="hl">EEG</span> (first recorded in humans in the 1920s).

- The signal is <span class="hl">very small and buried in noise</span>.
  - It is weakened and smeared on its way through skull and skin.
  - Merely blinking or clenching the jaw mixes in far larger electrical signals.

- The most basic method is surprisingly simple: <span class="hl">measure many times and average</span>.
  - The <span class="hl">response</span> to a stimulus is the same every time, so it remains after averaging.
  - The <span class="hl">noise</span> differs every time, so it cancels.

- Averaging $N$ trials shrinks the noise by a factor of $\sqrt{N}$. To halve the noise you have to measure four times as many.

</div>

---
layout: prism
heading: "Playground: Finding a Signal in the Noise"
---

<NotesPg :zoom="0.75"><AveragePlay lang="en" /></NotesPg>

---
layout: prism
heading: "Decoding Intention from Brain Signals"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- Averaging requires doing the same thing many times. To read something off <span class="hl">a single signal</span> right away, machine learning is needed.

- Working out a person's intention or state from brain signals is <span class="hl">decoding</span>: a <span class="hl">supervised learning</span> problem.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.8em;">

| Element of supervised learning | In decoding brain signals |
|---|---|
| Input | Brain signals recorded from several electrodes |
| Target | What the person was trying to do at that moment (imagining moving the left hand or the right hand) |
| Training | Show many pairs of signal and target, and have the model guess the intention from the signal alone |
| Generalization | It has to be right on signals it has never seen |

</div>

- Data is scarce, signals differ between people, and even the same person differs from day to day.

- The convolutional networks of Week 7 are used here too: as a filter finds edges in a photo, it finds particular patterns in a brain signal.

</div>

---
layout: prism
heading: Brain–Computer Interfaces
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- Technology that reads brain signals to move a machine or convey what someone means is a <span class="hl">brain–computer interface (BCI)</span>.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Type | Where the signal comes from | Strength | Limit |
|---|---|---|---|
| **Non-invasive** | The surface of the head (EEG) | No surgery needed. Safe | The signal is weak and smeared. Slow |
| **Invasive** | Electrodes placed directly in the brain | The signal is sharp, down to single neurons | Surgery is needed. Risks such as infection |

</div>

- <span class="hl">Typing letters</span>: letters flash in turn; the wanted letter produces a particular brain response. A person who cannot move at all can write using EEG alone.

- <span class="hl">Cursors and robotic arms</span>: in 2006 a person with paralyzed limbs moved a cursor by thought alone; later a robotic arm, to the point of taking a drink unaided.

- <span class="hl">Speaking</span>: in 2023 studies decoded the brain signals of a person who can no longer speak into sentences. Where the brain signal is blurry, "the probability of what comes next" (Week 9) fills in.

</div>

---
layout: prism
heading: The Circle Closes
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- The story of this course in one line:

- <span class="hl">We observed the brain → turned the neuron into mathematics → stacked it into machines that learn → and those machines now read the signals of the brain and give speech back to people who lost it.</span>

- Brain research gave ideas to AI, and AI in turn gives tools to brain research and to patients.

- Different fields meeting to achieve what neither could alone: this is the <span class="hl">AI convergence</span> we spoke of in Week 1.

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Question raised | What it is |
|---|---|
| **Privacy** | Brain signals are the most intimate information. Who may store them, and use them for what? |
| **Consent** | How is consent obtained from patients who can hardly convey what they mean? |
| **Responsibility for errors** | If decoding is wrong and a robotic arm moves wrongly, whose responsibility is it? |
| **Fair access; treatment and enhancement** | Who benefits from expensive technology? Where is the line between restoring a function and raising ability? |

</div>

</div>

---
layout: prism
heading: "Exercise: Filling the Gap"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In the "speaking" case, when the brain signal is blurry the decoding system fills the gap with <span class="hl">a plausible word predicted by a language model</span>.

- Write down <span class="hl">one good thing</span> and <span class="hl">one worrying thing</span> about this.

- Recall what you learned in Weeks 2 and 9.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Filling the Gap"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">The good thing</span>: when the brain signal alone cannot tell which of several words was meant, choosing the word that fits the context raises accuracy and speed greatly. It is like how we fill gaps from context when listening in a noisy place.

- <span class="hl">The worrying thing</span>: a language model chooses <span class="hl">plausible</span> words. If what the user meant was an unusual expression, the system may replace it with a more common one. The sentence that comes out is fluent but not that person's words.

- "Plausible is not the same as true" (Week 2) becomes here <span class="hl">"plausible is not the same as what the person meant"</span>.

- So such a system must give the user <span class="hl">a way to check and correct</span> the result. The "human in the loop" of Week 12 is here the person themselves.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI Convergence in Practice</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Connecting Brain and Computer</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">The Road Ahead</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The road so far</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What to prepare over the next four years</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What matters more as AI gets better</span></p>
  </div>

</div>

---
layout: prism
heading: The Road So Far
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.72em;">

| Week | Topic | In one line |
|:---:|---|---|
| 1 | What is AI? | Intelligence is the ability to grasp a situation and choose actions that fit a goal |
| 2 | Using AI well at university | Plausible is not the same as true. Performance is not learning |
| 3 | Brain and computer | A neuron adds, compares, and sends. Ability comes from connections |
| 4 | The evolution of intelligence | We learn because the world changes and is complex |
| 5 | How the brain learns | To learn is for synapses to change, and to adjust by the amount you were wrong |
| 6 | How machines learn | Machines too adjust by the amount they were wrong. The goal is to get the unseen right |
| 7 | Vision and language | Ideas taken from the brain became the design of the machine |
| 9 | Large language models | The single task of predicting the next token produced a conversation partner |
| 10 | Building with AI | AI can write the code. Deciding what to build and checking it remain with people |
| 11 | Open models and the ecosystem | The most reliable test is trying it yourself on your own task |
| 12 | Limits and responsibility | AI can be wrong and cannot bear responsibility |
| 13 | AI convergence in practice | The model is one step of a long process |

</div>

---
layout: prism
heading: The Course in Three Lines
---

<style>
.slidev-layout ul > li { margin-top: 2.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">AI learned from the brain.</span>
  - Neurons, learning, hierarchical processing.

- <span class="hl">AI learns by predicting and adjusting by the amount it was wrong.</span>
  - So it is a mirror of its data, and can be plausible but wrong.

- <span class="hl">So people define the problem, verify, and bear responsibility.</span>

---
layout: prism
heading: What Graduates of the Department Do
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Path | What they do | What is especially needed |
|---|---|---|
| **AI research** | Create new models and learning methods | Mathematics, experimental design, reading and writing papers. Usually graduate school |
| **AI development** | Turn models into products and services | Programming, systems, collaboration |
| **Data analysis** | Find meaning in data to support decisions | Statistics, understanding of the field, communication |
| **AI specialist within a field** | Apply AI in one field such as medicine, manufacturing, finance, or content | The knowledge and language of that field |
| **Planning and policy** | Decide what to build and how it should be used | Problem definition, understanding of society and institutions |

</div>

- The paths are not sharply separate, and many people move between them.

- Every path uses the three abilities of Week 1: <span class="hl">handling AI, understanding a field, and defining problems and verifying results</span>.

<div class="sub-item">

For information about careers after graduation, see the notices of the university and department websites, the Job Plus Center, and similar sources.

</div>

</div>

---
layout: prism
heading: What to Prepare over the Next Four Years
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- <span class="hl">Mathematics</span>: linear algebra, calculus, probability and statistics. What you passed over with "so this exists", you will compute yourself in Mathematics for AI in the second semester.

- <span class="hl">Programming</span>: even when AI writes code, people who can read and write code use AI far better. Do the assignments of programming courses yourself.

- <span class="hl">English</span>: almost all new knowledge in this field appears first in English. You need to be able to read and write it yourself to get proper help.

- <span class="hl">One field</span>: find the X of "AI + X". The problem you chose for this semester's team project may be the starting point.

- <span class="hl">The habit of verifying</span>: every lab had "find one thing the AI got wrong". Tools change. <span class="hl">The habit of checking remains.</span>

<div class="sub-item">

Taking part in research: undergraduates can help with projects in a lab or take on a small topic. If a topic interests you, look at the lab's website, then ask the professor by email.

</div>

</div>

---
layout: prism
heading: "Labs in the Department: PRISM Lab"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Item | Details |
|---|---|
| In one line | Builds **deep representation learning** algorithms for analyzing biomedical data well |
| Data | Biosignals such as EEG, brain images (MRI · fMRI), genetic information, health records |
| Topics | Network architectures shaped by the nature of the data / learning algorithms grounded in Bayesian statistics, topology, and physics / biomedical AI such as brain disease diagnosis, sleep, and brain–computer interfaces |
| Link to this course | Generalization in Week 6; Sections 1 and 2 of this week |
| Undergraduates | Take on a small topic, run experiments, and present the results at a conference or in a paper. Undergraduate researchers from the lab have presented at domestic and international conferences |
| Prepare | Python and PyTorch |
| Contact | wjko@sungshin.ac.kr, Sujeong Hall A-704, sswu-prism-lab.github.io |

</div>

- Pattern Recognition and Intelligent System Modeling Lab · Prof. Wonjun Ko

---
layout: prism
heading: What Matters More as AI Improves
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| What remains | Why it remains | Where we learned it |
|---|---|---|
| **Deciding what to solve** | AI heads toward the goal it is given. People give the goal | Week 10: requirements; Week 12: misalignment |
| **Checking that it is right** | Fluency is not evidence of being right | Weeks 2, 9, 11 |
| **Knowing a field** | Only someone who knows the field knows which problems matter and which answers make sense | Weeks 1, 13 |
| **Bearing responsibility** | AI cannot bear responsibility | Week 12 |
| **Being able to do it yourself** | To check something, you have to know it | Week 2: performance and learning; Week 12: the ability to check |

</div>

- Getting an answer from AI is easy. But only if you <span class="hl">can do it yourself</span> can you tell whether the answer is right, and know what to ask for.

- So what you learn at university does not become less important in the age of AI. It becomes <span class="hl">more important</span>.

</div>

---
layout: prism
heading: "Exercise: Looking Back, Looking Ahead"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- In the pre-course survey of the Week 1 lab you wrote "what I look forward to most in this course" and "what worries me most". Recall those answers and write down:

- (1) One way your view of AI <span class="hl">has changed</span> since the start of the semester

- (2) One thing learned in this course that you will <span class="hl">use right away next semester</span>

- (3) <span class="hl">Your X</span> that you want to look for over the next four years (a field you want to work on together with AI)

<div class="sub-item">

Take 5 minutes. There is no fixed answer; your own answer is the right one. Share it with your partner, and write the answer to (3) down somewhere so that you do not forget it.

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

- <span class="hl">AlphaFold</span>: a clear problem, public data, a fair test, and field knowledge came together. <span class="hl">Medical AI</span> is designed to assist doctors. In <span class="hl">industrial AI</span>, what is measured matters.

- In any field the process is <span class="hl">define the problem → data → model → validate → field → monitor</span>. The model is one step. A single number is the start of the questions.

- Brain signals are small and buried in noise. <span class="hl">Decoding</span> is supervised learning. A <span class="hl">brain–computer interface</span> moves a machine or conveys meaning from brain signals.

- AI, which learned from the brain, helps the brain in return. This is <span class="hl">AI convergence</span>.

- Prepare <span class="hl">mathematics, programming, English, one field, and the habit of verifying</span>. The better AI gets, the more deciding what to solve, checking, and bearing responsibility matter.

</div>

---
layout: prism
heading: About the Presentations
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Team project presentations take place in <span class="hl">Weeks 14 and 15</span>.

- The order of presentations is decided <span class="hl">at random</span>.

- Each team has <span class="hl">10 minutes</span>.

- What you submit is <span class="hl">the presentation slides</span>, <span class="hl">before your own team's presentation time</span>.

- Assessment is done <span class="hl">by the instructor</span>.

- Teams that present early receive bonus points.

- How to structure the presentation is covered in Thursday's workshop.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 13 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Project Workshop</p>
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

- Check whether the project meets <span class="hl">the acceptance criteria in the proposal</span>.

- <span class="hl">Have another team use it</span> and find the problems you could not see.

- Build <span class="hl">the skeleton of the presentation</span> and run through it once.

- Run in project teams. Bring a saved version that works, the proposal, the process and verification records, and the tables from Weeks 11 and 12.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | About the workshop |
| 10 min | 1. Checking yourselves |
| 20 min | 2. Swapping with another team |
| 15 min | 3. Deciding what to fix and fixing it |
| 20 min | 4. Building the presentation skeleton |
| 5 min | Dividing the remaining work |

</div>
</div>

---
layout: prism
heading: "Activity 1: Checking Yourselves (10 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- Lay out the proposal and mark each item <span class="hl">done / partly / not done</span>, with the evidence or the remaining work. Write <span class="hl">honestly</span>.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.78em;">

| Check item |
|---|
| It works from start to finish as the acceptance criteria say |
| All the core features are in |
| The verification method in the proposal was actually carried out |
| The errors found in verification and the fixes are recorded |
| It can be rebuilt within the free tier, and it handles no real personal data |
| It is written down which tools were used for what |
| The terms of use of the models and material used were checked |
| Any team member can explain the whole |

</div>

- Sort anything "partly" or "not done" into <span class="hl">what to fix</span> before the presentation and <span class="hl">what to state as a limit</span>. Do not try to fix everything.

</div>

---
layout: prism
heading: "Activity 2: Swapping Teams (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Pair up with the team next to you. One team is the <span class="hl">user</span> first and the other the <span class="hl">observer</span>. Swap after 9 minutes.

- The <span class="hl">user team</span> uses the result without hearing any explanation, <span class="hl">saying aloud</span> whatever comes to mind. ("What happens if I press this button?")

- The <span class="hl">observer team</span> (the makers) <span class="hl">does not help</span>. Only write down:
  - Where the user <span class="hl">got stuck</span>; where the user used it <span class="hl">differently from what you expected</span>
  - Where an <span class="hl">error</span> occurred (what was done, what was expected, what actually happened)
  - Anything the AI produced that was <span class="hl">wrong</span>; what the user said was <span class="hl">good</span>

- In the last 2 minutes the user team tells you <span class="hl">the single biggest problem</span> and <span class="hl">the single best thing</span>.

<div class="sub-item">

Why not help? After the presentation, we will not be at the side of whoever uses this. Where the user gets stuck is exactly what needs fixing.

</div>

</div>

---
layout: prism
heading: "Activity 3: Deciding What to Fix (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Write down every problem found in Activities 1 and 2, and sort each into one of two kinds.

<div style="margin: 0.5rem auto 0 auto; width: 96%; font-size: 0.8em;">

| Kind | Criterion | What to do |
|---|---|---|
| **Fix** | It can be fixed before the presentation, and without the fix the core feature is useless | Start fixing now |
| **State as a limit** | There is not enough time to fix it, or it is out of scope | Write it in the "limits" part of the presentation |

</div>

- Decide on <span class="hl">at most two things to fix</span>. Fixing a lot just before the presentation breaks things that worked.

- <span class="hl">Save the current version</span> before fixing. After fixing, go through the acceptance criteria again from the start.

---
layout: prism
heading: "Activity 4: Presentation Skeleton (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- The presentation is not for showing off the result but for conveying <span class="hl">how you solved the problem and what you checked</span>.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Order | Content | The question to answer | Share |
|:---:|---|---|:---:|
| 1 | Problem | Whose problem is it, when does it arise, and what is it? | 15% |
| 2 | Solution and demonstration | What did you build? Show it actually working | 30% |
| 3 | The role of AI | What AI did inside the result and in making it, and **what you did** | 15% |
| 4 | Verification | How did you check that it is right? **The errors you found** and how you fixed them | 20% |
| 5 | Limits | What does not work? Where can it go wrong? Who is affected? | 15% |
| 6 | What you learned | What would you do differently if you did it again? | 5% |

</div>

- Write <span class="hl">one sentence</span> for each box (8 min). <span class="hl">Present once</span> within the team and time it (6 min). Each listener asks one question (4 min). Divide up who presents which part (2 min).

<div class="sub-item">

Record the screen in advance showing it working, in case the demonstration fails. Common mistakes: showing the result before the problem, hiding the limits, saying 'AI did it all'.

</div>

</div>

---
layout: prism
heading: What to Submit, and What Remains
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- One of each per project team:
  - <span class="hl">Self-check table</span> (Activity 1)
  - <span class="hl">User observation record</span> (Activity 2)
  - <span class="hl">List of what to fix and what to state as limits</span> (Activity 3)
  - <span class="hl">Presentation skeleton</span>, six sentences (Activity 4)

- What remains before presentation day:
  - Fix what you decided to fix, and go through the acceptance criteria again.
  - Record the demonstration on screen.
  - Run through the whole presentation at least once. Time it.
  - Finish the process record and the AI use statement.

---
layout: prism
heading: Summary and What Comes Next
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: in any field, the model is <span class="hl">one step of a long process</span>. AI, which learned from the brain, now helps the brain. What matters more as AI gets better is <span class="hl">deciding what to solve, checking, and bearing responsibility</span>.

- In the workshop you checked your project, had another team use it, decided what to fix, and built the presentation skeleton.

- <span class="hl">Weeks 14 and 15</span>: team project presentations
  - Random order, 10 minutes per team, with slides
  - Submit the slides before your own team's presentation time

- This was the last lecture. <span class="hl">Tools change. The habit of checking remains.</span>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
