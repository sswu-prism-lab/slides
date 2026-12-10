---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 11
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-11-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 11: Open Models and the Ecosystem</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span class="text-gray-900 dark:text-gray-100">Open Models and the Ecosystem</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Open and Closed Models</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Model Hubs and Model Cards</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Size, Cost, and Leaderboards</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Trying Open Models</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">A model hub and its demos</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Running a small model; reading a model card</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Testing and choosing project tools</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 10
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI takes on <span class="hl">implementation</span>. Setting the requirements and checking the result remain with people.

- A <span class="hl">spec</span> with acceptance criteria, <span class="hl">small steps</span>, and good error reports.

- The team project <span class="hl">starts from a problem</span>, is cut to the smallest thing that is useful, and centers on the <span class="hl">verification method</span>.

- So far we have used models through a company's service. This week: models you can <span class="hl">download and run yourself</span>, and how to choose among them.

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

- When a model is <span class="hl">open</span>, what exactly has been made open?

- <span class="hl">What do you read</span> to judge whether a model you have never seen is fit to use?

- Is the model at the top of a leaderboard the best model <span class="hl">for me</span>?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Open and Closed Models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What is a model made of?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Stages of openness; gains and worries</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Licenses: what is permitted</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Model Hubs and Model Cards</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Size, Cost, and Leaderboards</span></p>
  </div>

</div>

---
layout: prism
heading: What Is a Model Made Of?
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.82em;">

| Component | What it is | Analogy (cooking) |
|---|---|---|
| **Architecture and code** | What the network looks like and how to run it | The equipment and the outline of the recipe |
| **Training data** | The text the model read and learned from | The ingredients |
| **Training procedure** | In what order and with what settings it was trained | Heat and timing |
| **Weights** | The billions of numbers obtained as the result of training | The finished dish |

</div>

- What is needed to <span class="hl">use</span> a model is the architecture and the <span class="hl">weights</span>, just as the finished dish is all you need to eat.

- To <span class="hl">rebuild a model identically or verify it thoroughly</span>, you need the training data and procedure as well.

---
layout: prism
heading: Stages of Openness
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Stage | What is released | How it is used | What you can do |
|---|---|---|---|
| **Closed model** | Nothing; you receive only results | Through the company's service or **API** | Send questions and receive answers |
| **Open-weight model** | Architecture and weights | Download and run it yourself | Run it on your own computer, train it further, look inside |
| **Fully open model** | Architecture, weights, training data, training procedure | Download and run it yourself | All of the above, plus rebuilding from scratch and verifying |

</div>

- The conversational AI services we have used so far are mostly at the first stage.

- What is commonly called an "open model" or "open-source model" is mostly at <span class="hl">the second stage</span>: you can get the weights but cannot fully know what it was trained on.

- Be careful with the word "open". <span class="hl">Open source</span> originally means anyone may inspect, modify, and redistribute. Look at <span class="hl">what was actually released and what is actually permitted</span>, not at the label.

---
layout: prism
heading: "Openness: Gains and Worries"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.76em;">

| | Open model | Closed model |
|---|---|---|
| **Performance** | Often below the largest closed models of the same period | The most advanced models are usually closed |
| **Cost** | Free to obtain; you need a computer to run it | Pay as you use; free tiers have limits |
| **My data** | Can be processed entirely on my own computer | What I enter goes to the company's servers |
| **Control** | The model does not change | The company can change or discontinue the model |
| **Looking inside** | The weights can be opened up and studied | The inside cannot be seen |
| **Adapting** | Can be trained further on my own data | Only as far as the company allows |
| **Preventing misuse** | Once released, hard to stop anyone from using it in any way | The company can filter out dangerous requests |
| **Ease of use** | Needs installation and setup | Just sign up |

</div>

- There is no answer to which is "better". <span class="hl">It depends on the situation.</span> Material that cannot leave the building, such as patients' medical records, calls for an open model that runs inside the hospital.

</div>

---
layout: prism
heading: "Licenses: What Is Permitted"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Released models, code, and data come with a <span class="hl">license</span>. "It can be downloaded" is different from "it may be used freely".

<div style="display: grid; grid-template-columns: 1fr 1.25fr; column-gap: 1.5rem; align-items: start; font-size: 0.74em; margin-top: 0.5rem;">
<div>

| What to check | Examples |
|---|---|
| May it be used **commercially**? | Allowed / non-commercial only |
| May it be **modified**? | Allowed / prohibited |
| May modified versions be **redistributed**? | Freely / must keep the same license |
| Must the **source be credited**? | Usually required |
| Are there **forbidden uses**? | Common in model-specific licenses |

</div>
<div>

| Family | Character | Examples |
|---|---|---|
| Permissive | Commercial use and modification largely free as long as you give credit | MIT, Apache 2.0 |
| Share-alike | A redistributed modified version must use the same license | GPL |
| Non-commercial | May not be used to make money | CC BY-NC |
| Model-specific | Terms written by the company; may restrict use or scale | Differs by model |

</div>
</div>

- When in doubt, <span class="hl">read the license text itself</span>. Do not rely on summaries or on an AI's explanation.

---
layout: prism
heading: "Exercise: Is There a Problem?"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- For each situation, write down whether there is a problem and, if so, what it is.

- (1) You used a model released under a <span class="hl">non-commercial license</span> in the team project (a class assignment).

- (2) You released an app built with the same model, <span class="hl">with advertisements in it</span>.

- (3) You used a model under a <span class="hl">permissive license</span>, but the model's name appears nowhere in your presentation.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Is There a Problem?"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">Generally no problem.</span> A class assignment is not a money-making use. Still, check in the license text that research and educational purposes are permitted, and state which model you used.

- (2) <span class="hl">There is a problem.</span> Earning revenue from advertisements is commercial use, even if the app itself is free.

- (3) <span class="hl">There is a problem.</span> Permissive licenses too mostly require <span class="hl">attribution</span>. And the rules of this course (Week 2) require you to state which tools you used.

<div class="sub-item">

A license is a prime example of the content from Week 2 that "AI easily gets wrong, and that it is costly to get wrong".

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Open and Closed Models</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Model Hubs and Model Cards</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Model hubs</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Reading a model's name</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Model cards; what is missing is information too</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Size, Cost, and Leaderboards</span></p>
  </div>

</div>

---
layout: prism
heading: Model Hubs, and Reading a Model's Name
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A <span class="hl">model hub</span> is a place where released models are gathered: <span class="hl">models</span> (weights, files, documentation), <span class="hl">datasets</span>, and <span class="hl">demos</span> you can try in a browser. The most widely used is Hugging Face.

- It resembles an <span class="hl">app store</span>. Anyone can upload, so good and less good things are mixed. Check who made a model and what it does before using it.

- A model's name packs in information. A fictional example: `haneul-mini-3b-instruct-q4`

<div style="margin: 0.4rem auto 0 auto; width: 84%; font-size: 0.8em;">

| Part | Meaning |
|---|---|
| `haneul-mini` | The name of the model family |
| `3b` | About 3 billion parameters (b for billion) |
| `instruct` | A version **fine-tuned** to follow instructions (Week 9); sometimes written `chat` |
| `q4` | A version whose weights are **quantized** to 4 bits (Section 3) |

</div>

- The name is only a clue; what is certain is in the <span class="hl">model card</span>.

</div>

---
layout: prism
heading: Model Cards
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A <span class="hl">model card</span> is the document attached to a model: the leaflet in a box of medicine, the ingredients label on a food package.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Item | What it tells you | Why it matters |
|---|---|---|
| **Intended use** | What the model was made for | These are the uses the makers tested |
| **Out of scope** | Where it should not be used | Uses the makers say they do not stand behind |
| **Training data** | What it learned from, and up to when | A model is a mirror of its data (Week 6); the knowledge cutoff (Week 9) |
| **Evaluation** | What scores it got on which tests | Section 3 covers how to read them |
| **Limitations and bias** | Known weaknesses | Problems the makers themselves disclosed |
| **License** | What is permitted | Section 1 |

</div>

- A model card is written by <span class="hl">the makers themselves</span>. Nobody is forced to have it verified.

---
layout: prism
heading: "Playground: Reading a Model Card"
---

<NotesPg :zoom="0.72"><ModelCardPlay lang="en" /></NotesPg>

---
layout: prism
heading: What Is Missing Is Information Too
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 96%; font-size: 0.82em;">

| What the card looks like | How to read it |
|---|---|
| The training data is described only as "various public sources" | You cannot know what it learned from, and it is hard to guess its biases |
| No limitations are listed at all | This does not mean there are none. They were not investigated or not disclosed |
| Only high evaluation scores are listed | Unfavorable results may have been left out |
| The card itself is empty | Do not use the model for anything important |

</div>

- There is a document of the same kind for data: a <span class="hl">datasheet</span> stating who collected it, how, and why.

---
layout: prism
heading: "Exercise: Which Model?"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- For a team project that builds "a tool that summarizes lecture notes", you found two open models. They seem to perform about the same.

- <span class="hl">Model A</span>: intended use, training data, limitations, and license are all stated. Under limitations it says "sometimes gets proper nouns wrong when summarizing Korean".

- <span class="hl">Model B</span>: only evaluation scores are stated. There is no limitations item.

- Which would you choose, and why?

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Which Model?"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Model A</span> is the better choice.

- A states a weakness and B does not. That does not mean B has no weakness. It means <span class="hl">you do not know</span>.

- A's weakness is information you can use directly: knowing that it "gets proper nouns wrong", you can put <span class="hl">"check the names and terms in the summary against the original"</span> into your verification method.

- That the one who discloses weaknesses is more trustworthy applies equally to people, and to the project assessment criteria of Week 10 ("a presentation that states its limits honestly").

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Open and Closed Models</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Model Hubs and Model Cards</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Size, Cost, and Leaderboards</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Size and quantization</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Large models and small models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Benchmarks and reading a leaderboard</span></p>
  </div>

</div>

---
layout: prism
heading: Size and Quantization
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The size of a model is usually stated as <span class="hl">the number of parameters</span>. Storing one parameter takes memory, so size amounts to <span class="hl">the size of the computer needed</span>.

$$
\text{memory needed} \approx \text{number of parameters} \times \frac{\text{bits per parameter}}{8}\ \text{bytes}
$$

- One parameter in 16 bits takes 2 bytes. A model with 7 billion parameters needs <span class="hl">about 14 GB</span>.

- <span class="hl">Quantization</span> represents each weight with fewer bits. Going from 16 bits to 4 bits makes the model a quarter of the size.

- The price is <span class="hl">precision</span>: performance drops a little, but often little compared with the size saved.

<div class="sub-item">

Lowering the quality a little when saving a photo shrinks the file a lot, and to the eye it looks almost the same. Lower it too far and it turns to mush.

</div>

</div>

---
layout: prism
heading: "Playground: Does It Fit?"
---

<NotesPg :zoom="1.0"><SizePlay lang="en" /></NotesPg>

---
layout: prism
heading: Large Models and Small Models
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="margin: 0rem auto 0 auto; width: 86%; font-size: 0.82em;">

| | Large model | Small model |
|---|---|---|
| Ability | Strong at hard reasoning, long texts, broad knowledge | Good enough for simple, narrow tasks |
| Speed | Slow | Fast |
| Cost and power | High | Low |
| Where it runs | Data center | Laptop, phone |
| My data | Usually has to be sent out | Can be processed on the device |

</div>

- <span class="hl">The largest model is not always the answer.</span> Using the largest model to fix spelling is like hiring a bus to go to the corner shop.

- A good choice is <span class="hl">the smallest model that can do the job</span>: the same idea as "the smallest thing that is useful" from Week 10.

- Power matters too. Training and running large models uses a lot of electricity. (Week 12)

</div>

---
layout: prism
heading: Benchmarks and Reading a Leaderboard
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- A <span class="hl">benchmark</span> is a standard test made to compare models; a <span class="hl">leaderboard</span> ranks models by its scores. It plays the role of the test data of Week 6.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Question | Why ask it |
|---|---|
| **What** does the test measure? | A high score on math problems does not mean it summarizes Korean well |
| Did the test questions **stay out of the training data?** | Published test questions get mixed into the next model's training data: **data contamination** |
| **Who** measured it? | A score measured by the maker carries different weight from a third party's |
| Is the difference **large enough to mean something?** | A gap between 71 and 72 may flip when measured again |
| How close is it to **what I want to do?** | The most important question |

</div>

- The score of a student who saw the exam in advance is not ability (Week 6). The same goes for models.

- <span class="hl">Goodhart's law</span>: once a measure is made a target, it stops being a good measure. A model tuned to a test may see only its test score rise.

</div>

---
layout: prism
heading: "Exercise: First on the Leaderboard"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- To choose a model for the team project, you looked at a leaderboard. Model <span class="hl">X is first overall</span> and model <span class="hl">Y is fifth</span>.

- Your project is <span class="hl">"making quizzes from Korean lecture notes"</span>.

- Can you choose X from the leaderboard alone?

- Write down <span class="hl">what you can try yourselves</span> before choosing.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: First on the Leaderboard"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The leaderboard alone cannot settle it. An overall rank is an average over several tests; you do not know whether they measure <span class="hl">Korean</span>, or <span class="hl">quiz making</span>. Check too whether X fits your conditions (free tier, license, size).

- What you can try yourselves:
  - Choose one section of your lecture notes.
  - Have X and Y make quizzes with <span class="hl">the same prompt</span>. Run each two or three times.
  - Check the results against the lecture notes and count the wrong and ambiguous questions.
  - Choose the one with fewer errors.

- This is <span class="hl">your own small benchmark</span>. Even with ten questions, it is exactly the same test as your task, so it tells you more than the thousands of questions on a leaderboard. The record goes straight into the project's verification record.

</div>

---
layout: prism
heading: The Order for Choosing a Model
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- First decide <span class="hl">what has to be done</span>. (The spec from Week 10)

- Check the <span class="hl">conditions</span>: free tier, license, whether your data may be sent out, the computer available.

- Choose two or three candidates that meet the conditions. <span class="hl">Read their model cards.</span>

- <span class="hl">Test them yourself on your own task.</span>

- Among those that can do the job, choose <span class="hl">the smallest and easiest to use</span>.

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

- A model consists of architecture, training data, training procedure, and <span class="hl">weights</span>. Openness comes in <span class="hl">stages</span>; most "open models" have released only their weights.

- You may use a model only within what its <span class="hl">license</span> permits.

- A <span class="hl">model hub</span> gathers models, datasets, and demos. In a <span class="hl">model card</span>, read the intended use, out-of-scope uses, training data, evaluation, limitations, and license. <span class="hl">What is missing is information too.</span>

- Size is the number of parameters; <span class="hl">quantization</span> shrinks it. <span class="hl">The smallest model that does the job</span> is a good choice.

- When reading a <span class="hl">leaderboard</span>, ask what was measured, whether the questions leaked, who measured, and whether it resembles your task. The most reliable test is <span class="hl">trying it yourself on your own task</span>.

</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 11 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Trying Open Models</p>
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

- Find and try <span class="hl">demos</span> on a model hub (Hugging Face: Models, Spaces).

- Run <span class="hl">a small open model</span> yourself in a free notebook environment (Google Colab).

- Read a <span class="hl">model card</span> and lay out its intended use, limitations, and license.

- Choose project tools by <span class="hl">testing them on your own task</span>. Pairs (Activity 4 in project teams); laptop and a Google account.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 15 min | 1. A model hub and its demos |
| 20 min | 2. Running a small model yourself |
| 15 min | 3. Reading and summarizing a model card |
| 15 min | 4. Testing and choosing project tools |
| 5 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: "Activity 1: Hub and Demos (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Open Models on Hugging Face. Find how to filter models <span class="hl">by task</span> (translation, summarization, image classification, speech recognition) and <span class="hl">by language</span>. How many models support Korean?

- On Spaces, search with the words below, pick <span class="hl">three demos</span> whose status is "Running", and try them.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Demo | Search word | What to try |
|---|---|---|
| Translation | translation | Translate one sentence of this week's Korean lecture notes into English. Compare with the English version |
| Summarization | summarization | Enter one paragraph of the lecture notes. Is anything missing or wrong? |
| Image classification | image classification | Enter a photo of an object on your desk. How does it differ from the classifier of Week 6? |

</div>

- For each demo, write down <span class="hl">one thing it did well and one thing it got wrong</span>. In one sentence, how does it differ from the conversational AI services you have used?

<div class="sub-item">

Anyone can build and upload a demo page. Do not enter personal data or sensitive material.

</div>

</div>

---
layout: prism
heading: "Activity 2: Running a Small Model (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- You do not write new code. Paste the two cells into a new Google Colab notebook and <span class="hl">run them in order</span>.

```python
# Cell 1: download the model
from transformers import pipeline
pipe = pipeline("text-generation", model="HuggingFaceTB/SmolLM2-360M-Instruct")

# Cell 2: feed in a sentence and get an answer
messages = [{"role": "user", "content": "Explain what a neuron is in two sentences."}]
out = pipe(messages, max_new_tokens=100)
print(out[0]["generated_text"][-1]["content"])
```

- <span class="hl">Edit the input sentence yourself</span> and run again. Test three inputs; make one of them <span class="hl">Korean</span>.

- Write down: how large is the downloaded model, and does it match parameters × bits ÷ 8? How long did an answer take? How does the quality compare with a conversational AI service?

<div class="sub-item">

This model ran inside a computer you borrowed. The sentence you entered did not go to the company that made the model. If it does not run, copy the error message exactly.

</div>

</div>

---
layout: prism
heading: "Activity 3: Reading a Model Card (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Open the <span class="hl">model card</span> of the model you ran in Activity 2.

- Summarize in one or two sentences each: intended use, out of scope, training data, evaluation, limitations and bias, license. For items the card does not state, write <span class="hl">"not stated"</span>.

- Answer two questions.
  - May this model be used in the team project (a class assignment)? Which item supports your answer?
  - What information is <span class="hl">missing from this card that you wish were there</span>?

- You may have AI translate or summarize the card. But <span class="hl">check the license item in the original text yourself</span>.

---
layout: prism
heading: "Activity 4: Choosing Project Tools (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Meet in <span class="hl">project teams</span> and apply the method of Tuesday's exercise to your own project.
  - Decide on <span class="hl">one</span> job that AI will do in your project (for example, making quizzes from lecture notes).
  - Prepare <span class="hl">three test inputs</span> for that job, chosen from the material you will actually use.
  - Test <span class="hl">two</span> candidate tools with the same prompt. Run each twice.
  - Check the results against the source material and fill in the table.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.78em;">

| Test input | Tool A: wrong / ambiguous | Tool B: wrong / ambiguous |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

</div>

- Decide which tool to use and write the reason in one sentence. Check the free tier and terms of use as well. Put this table into the project's <span class="hl">verification record</span>.

</div>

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

- <span class="hl">Demo record</span>: one thing done well and one thing wrong for each of the three demos, one per pair

- <span class="hl">Model card summary table</span> and the answers to the two questions, one per pair

- <span class="hl">Tool comparison table</span> and the reason for your choice, one per project team

- <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - Where did you feel the difference most between the small model you ran yourself and a conversational AI service?
  - Did your view of the model change between before and after reading its model card?
  - Does our project really need the largest model?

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

- This week: "open" comes in <span class="hl">stages</span>; a <span class="hl">license</span> says what is permitted; a <span class="hl">model card</span> says what a model is for; a leaderboard is only a starting point. <span class="hl">Test on your own task.</span>

- In the lab you tried demos, ran a small open model yourself, read its model card, and chose your project tools by testing them.

- <span class="hl">Next week (W12)</span>: Limits and responsibility
  - Session A: what can go wrong, does a machine understand, what to hand over
  - Session B: agents and automation
  - Team project: add features and begin verification

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
