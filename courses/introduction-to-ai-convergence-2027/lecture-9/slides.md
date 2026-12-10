---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 9
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-9-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 09: How Large Language Models Work</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span class="text-gray-900 dark:text-gray-100">Large Language Models</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Tokens and Next-Token Prediction</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Reading Context: Attention</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">From Training to Conversation</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: Prompt Design in Depth</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Trying the four techniques</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Changing one thing and comparing</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Revising three times</p>
  </div>
</div>

---
layout: prism
heading: "Part 3: From Week 2 to Here"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Week 2, in one sentence: <span class="hl">a language model reads the text so far and assigns probabilities to what comes next.</span> We did not open up the "model" then. Now we are ready to.

<div style="margin: 0.6rem auto 0 auto; width: 96%; font-size: 0.8em;">

| What we learned in Part 2 | Its role in a large language model |
|---|---|
| Neurons and weights (Week 3) | The model is a neural network made of billions of weights or more |
| Adjust by the amount you were wrong (Weeks 5–6) | When it gets the next token wrong, it adjusts its weights by that amount |
| Backpropagation and many layers (Week 6) | Dozens of layers are stacked and trained by backpropagation |
| Word vectors (Week 7) | Each token is turned into a set of numbers before computation starts |

</div>

- Knowing the principle shows why a model answers some questions well and gets others wrong, and <span class="hl">how a question should be written</span>.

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

- <span class="hl">In what units</span> does a model read and write text?

- How does a model handle the same word meaning different things in different contexts?

- How does a model trained only to guess the next word become <span class="hl">a conversation partner that answers questions</span>?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Tokens and Next-Token Prediction</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Tokens: the unit a model reads</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">One token at a time</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Conversation is continuation too</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Reading Context: Attention</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">From Training to Conversation</span></p>
  </div>

</div>

---
layout: prism
heading: "Tokens: The Unit a Model Reads"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A model reads text neither letter by letter nor word by word. It reads in a unit between the two: the <span class="hl">token</span>, a word or a piece of a word.

- The list of all tokens a model knows is its <span class="hl">vocabulary</span>, usually tens of thousands to somewhat over a hundred thousand. Each token has a number. To the model, text is <span class="hl">a string of numbers</span>.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.8em;">

| Step | What happens | Example |
|:---:|---|---|
| 1 | The text is cut into tokens | "Art", "ificial", " intelligence", … |
| 2 | Tokens are turned into numbers | 4821, 9307, 112, … |
| 3 | The **embedding** assigned to each number is looked up | One number becomes a set of hundreds to thousands of numbers |

</div>

- The <span class="hl">embedding</span> is the word vector of Week 7. Its values are also set by training; they are part of the model's weights.

---
layout: prism
heading: "Playground: Cutting Text into Tokens"
---

<NotesPg :zoom="1.0"><TokenPlay lang="en" /></NotesPg>

---
layout: prism
heading: "Exercise: Why Tokens?"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- What problems would arise if a model read text <span class="hl">word by word</span>?

- And if it read <span class="hl">letter by letter</span>?

- Think about why the token is a unit <span class="hl">in between</span>.

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Why Tokens?"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">The problem with words</span>: there is no end to the words in the world. New words, proper nouns, typos, and other languages keep appearing, and a word not in the vocabulary cannot be handled at all.

- <span class="hl">The problem with letters</span>: any text can be handled, but a single letter carries almost no meaning. The string becomes much longer, so computation is costly.

- <span class="hl">The token is a compromise.</span> Frequent words are kept whole; rare words are cut into pieces so that anything can be handled.

- Things that tokens explain:
  - <span class="hl">It cannot count letters</span>, because it sees tokens, not letters.
  - <span class="hl">It is weak at arithmetic</span>: long numbers are cut up without regard to place value.
  - <span class="hl">Length and cost are counted in tokens.</span>

</div>

---
layout: prism
heading: One Token at a Time
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- One run of the model's computation produces <span class="hl">one token</span>. A long answer is made by repeating it.
  - Feed in all the tokens so far. The model computes, for every token in the vocabulary, the probability that it comes next.
  - One token is chosen according to those probabilities and appended to the end of the string.
  - Repeat. Stop when the "end" token is drawn.

- The way an answer seems to flow out a bit at a time is not staging. Tokens really are being produced one by one.

- A token once produced <span class="hl">cannot be taken back</span>. If the model says something wrong early on, that becomes part of the context and affects what follows.

- This is the reason behind "one mistake in multi-step reasoning makes everything after it wrong" from Week 2.

---
layout: prism
heading: Conversation Is Continuation Too
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A conversational AI service turns the whole conversation into <span class="hl">one long text</span> and feeds it to the model. The model continues the text after the last line.

```text
[system] You are a helpful AI assistant. …
[user] What is a neuron?
[assistant] A neuron is a brain cell that receives, processes, and passes on signals. …
[user] Say it more briefly.
[assistant]
```

- The model <span class="hl">does not remember</span> the conversation. It reads the whole conversation again from the start each time.

- The <span class="hl">system prompt</span> at the top is a set of instructions the service inserts in advance. We do not see it, but it affects every answer.

- The <span class="hl">prompt</span> we write is "the beginning of the text the model will continue". A good prompt is a text after which a good answer follows naturally.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Tokens and Next-Token Prediction</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Reading Context: Attention</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Same word, different meanings</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Attention: whom to consult, and how much</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The transformer</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">From Training to Conversation</span></p>
  </div>

</div>

---
layout: prism
heading: "Attention: Whom to Consult"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- "I sat on the river <span class="hl">bank</span>." "I opened a <span class="hl">bank</span> account." The same token, the same embedding at first, but entirely different meanings. We tell them apart by <span class="hl">looking at the surrounding words</span>.

- Each token must consult the other tokens in its context and adjust its own vector. <span class="hl">Attention</span> is the computation that does this.
  - The token scores every other token for <span class="hl">"how relevant is this to me?"</span>
  - The scores are turned into <span class="hl">weights</span> that add up to 1.
  - The vectors of the other tokens are mixed in those proportions and <span class="hl">added to its own vector</span>.

- Every token in the sentence does this at the same time.

- The rule for which words to consult, and how much, is <span class="hl">not written in by people</span>. It is also made of weights, set in the course of training the model to guess the next token well.

</div>

---
layout: prism
heading: "Playground: Attention"
---

<NotesPg :zoom="1.0"><AttentionPlay lang="en" /></NotesPg>

---
layout: prism
heading: "Exercise: What Does It Refer To?"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- What does "it" refer to in each sentence?
  - (1) "The trophy did not fit in the suitcase because <span class="hl">it</span> was too big."
  - (2) "The trophy did not fit in the suitcase because <span class="hl">it</span> was too small."

- For "it" to consult the right word, <span class="hl">what else</span> must be known besides grammar?

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: What Does It Refer To?"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- (1) "It" is <span class="hl">the trophy</span>. A thing that is too big does not fit. (2) "It" is <span class="hl">the suitcase</span>. If the container is too small, things do not fit.

- The two sentences differ by one word and have exactly the same grammatical structure.

- Grammar alone cannot answer this. It takes <span class="hl">knowledge about the world</span>: what sizes things must be for one to fit inside another.

- Such sentences were for a long time very hard for machines, because solving them with rules would mean writing in all the common sense in the world.

- Today's large language models get most such problems right: while training to guess the next token, their weights were tuned so that attention picks out relations like these. Whether that is "understanding" is taken up in Week 12.

</div>

---
layout: prism
heading: "Stacking Layers: The Transformer"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- One round of attention gives each token a vector that reflects a little of its context. This is repeated over <span class="hl">many layers</span>, like the hierarchical processing of vision.

<div style="margin: 0.5rem auto 0 auto; width: 84%; font-size: 0.8em;">

| Layers | What the vectors mainly carry (a rough tendency) |
|---|---|
| Lower | The form of the word, part of speech, relations to nearby words |
| Middle | Sentence structure, who did what, what a pronoun refers to |
| Upper | The topic and flow of the whole text, clues about what comes next |

</div>

- The vector of the last token coming out of the top layer is used to compute <span class="hl">the probabilities of the next token</span>.

- The architecture built by stacking attention layers is the <span class="hl">transformer</span> (2017).

- The name was borrowed from human attention, but being <span class="hl">inspired by</span> something is different from copying it.

</div>

---
layout: prism
heading: What the Transformer Brought
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Language networks before the transformer read text <span class="hl">one token at a time, from the front</span>. They easily lost relations between far-apart words, and training was slow.

- In a transformer, all the tokens consult one another <span class="hl">directly and at the same time</span>.
  - Far-apart words are linked in one step.
  - The computation can be done in parallel, which suits GPUs.

- In terms of "data, computing power, algorithms" (Week 6), it was <span class="hl">the algorithm that made it possible to use vast data and large computing power to the full</span>.

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| | The perceptron of Week 6 | Today's large language models |
|---|---|---|
| Number of weights (**parameters**) | 3 | Billions to hundreds of billions, or more |
| Training data | 12 points | More text than a person could read in a lifetime |
| Principle of learning | Adjust by the amount you were wrong | **The same** |

</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Tokens and Next-Token Prediction</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Reading Context: Attention</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">From Training to Conversation</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Pretraining and becoming a conversation partner</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Temperature and the context window</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Hallucination revisited</span></p>
  </div>

</div>

---
layout: prism
heading: "Pretraining: Guessing the Next Token"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- The first stage of training is <span class="hl">pretraining</span>. There is a single task: <span class="hl">guess the next token</span>.
  - Feed the beginning of a text into the model. The model outputs probabilities for the next token.
  - Compare with the token that was actually there. Adjust the weights by backpropagation, <span class="hl">by the amount it was wrong</span>.

- This is repeated at every position of a vast amount of text.

- No person needs to supply the correct answers, because <span class="hl">the answer is in the text itself</span>. That is why text from the internet, books, and code could be used as they are.

- What must be known to guess the next token? "The capital of France is ___" needs geography. "3 plus 4 is ___" needs arithmetic. "The culprit was ___" needs the whole plot.

- The task is simple; <span class="hl">what it takes to be good at the task is not</span>.

</div>

---
layout: prism
heading: From Continuation to Conversation
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- A model that has only been pretrained is <span class="hl">a machine that continues text</span>. Given a question, it may list more similar questions instead of answering.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Stage | What is done | What is gained |
|---|---|---|
| **Pretraining** | Guessing the next token on vast text | Broad knowledge of language and the world |
| **Fine-tuning** | Further training on examples of "a question and a good answer" written by people | The manner of following instructions and answering questions |
| **Human feedback** | Adjusting toward the answers people judged better among several | Answers that are more helpful and not harmful |
| **System prompt** | Not training: instructions placed at the very start of the conversation | A tone and rules that differ by service |

</div>

- Pretraining yields broad <span class="hl">knowledge</span>; the later stages decide <span class="hl">the attitude with which that knowledge is used</span>.

- That is one reason two tools answered differently in the Week 1 lab.

</div>

---
layout: prism
heading: "Temperature"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- "One token is chosen according to those probabilities." The value that sets <span class="hl">how evenly it is drawn</span> is the <span class="hl">temperature</span>.

<div style="margin: 0.5rem auto 0 auto; width: 86%; font-size: 0.8em;">

| Temperature | Shape of the probabilities | Character of the answer |
|---|---|---|
| Low | Concentrated on the top-scoring token | Similar and safe every time |
| Medium | Spread out moderately according to the scores | Natural and varied |
| High | Spread out evenly | Odd and hard to predict |

</div>

- This is why answers to the same question differ each time. The model only outputs probabilities; chance enters in the act of <span class="hl">drawing</span> from them.

- It resembles the <span class="hl">exploration and exploitation</span> of Week 4: low temperature is exploitation, high temperature is exploration.

<div class="sub-item">

The name comes from physics: at low temperature particles gather in the lowest-energy state, and at high temperature they spread evenly over many states. The formula has the same shape.

</div>

</div>

---
layout: prism
heading: "Playground: Temperature"
---

<NotesPg :zoom="0.8"><TempPlay lang="en" /></NotesPg>

---
layout: prism
heading: "Exercise: Low or High Temperature?"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- For each job, is a <span class="hl">low</span> or a <span class="hl">high</span> temperature more suitable? Give a reason.
  - (1) Extracting the dates and amounts from a contract into a table
  - (2) Coming up with twenty candidate names for a club

- And: does lowering the temperature <span class="hl">make hallucinations go away</span>?

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Low or High Temperature?"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">Low.</span> There is one right answer and the result should be the same every time. Variety is not needed.

- (2) <span class="hl">High.</span> Many non-obvious candidates are wanted. It is fine if some are odd; a person does the choosing.

- <span class="hl">Lowering the temperature does not make hallucinations go away.</span> Temperature only changes how a token is drawn from the probabilities the model outputs.

- If the model gives the highest probability to a wrong answer, lowering the temperature makes it produce that wrong answer all the more surely ("The capital of Australia is Sydney", Week 2).

- Lowering the temperature makes answers <span class="hl">consistent</span>, not <span class="hl">correct</span>.

---
layout: prism
heading: Context Window and Knowledge Cutoff
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- There is a limit to the number of tokens a model can take in at once: the <span class="hl">context window</span>. The system prompt, the whole conversation, and uploaded material must all fit inside it.
  - Earlier content gets lost in a very long conversation. A new conversation does not know the previous one.
  - Giving it material improves the answer: the needed content is now inside the window (Week 3 lab).

- A model's knowledge is in its weights, which do not change once training is over. It does not know what happened after its <span class="hl">knowledge cutoff</span>.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Route | What it is | Character |
|---|---|---|
| **Weights** | What it learned from text seen during training | Broad but blurry. Cannot cite sources precisely. Nothing after the cutoff |
| **Context window** | The text that is in the window right now | Narrow but exact. Search results, uploaded files, the earlier conversation |

</div>

- "Answering from memory" vs. "answering by looking things up" (Week 4 lab) is the distinction between these two routes.

</div>

---
layout: prism
heading: Hallucination Revisited
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| The phenomenon seen in Week 2 | The principle seen this week |
|---|---|
| Gives plausible but wrong answers confidently | The model simply outputs **high-probability tokens**; there is no separate step that checks truth |
| Invents rather than saying it does not know | A plausible answer is often more likely to follow than "I don't know" |
| Invents references | It has seen the **format** many times, but the knowledge in the weights is blurry |
| Gets numbers and calculations wrong | Numbers are cut into tokens without regard to place value |
| Does not know recent events | Text after the knowledge cutoff is not in the weights |
| Once wrong, stays wrong | A token once produced cannot be taken back, and becomes context for the next token |

</div>

- Hallucination is not a malfunction but <span class="hl">a basic property of models built this way</span>. It can be reduced but not eliminated.

- The way to reduce it: <span class="hl">put the needed facts into the context window</span>. And the conclusion of Week 2 stands: <span class="hl">verify with material outside the AI.</span>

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

- A model reads and writes in <span class="hl">tokens</span>, produces <span class="hl">one token at a time</span>, and cannot take a token back. A conversation is the continuation of one long text; a <span class="hl">prompt</span> is its beginning.

- <span class="hl">Attention</span> lets each token consult the others and adjust its vector to fit the context. Stacking attention layers gives the <span class="hl">transformer</span>.

- <span class="hl">Pretraining</span> is guessing the next token and adjusting by the amount wrong. Fine-tuning and human feedback turn a continuation machine into a conversation partner.

- <span class="hl">Temperature</span> makes answers consistent, not correct. The <span class="hl">context window</span> is how much a model can see at once.

- A model knows things by two routes: <span class="hl">weights</span> (broad and blurry) and the <span class="hl">context window</span> (narrow and exact). Hallucination is a basic property; verification is still needed.

</div>

---
layout: prism
heading: Team Formation
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Teams have <span class="hl">four members</span>.

- You are <span class="hl">free to form</span> your own team. Students who would rather be assigned at random tell the instructor, who then forms those teams at random.

- Deadline: <span class="hl">before the Thursday class of Week 9</span>.

- This week you settle the team you will do the team project with.

- What the project involves and how to write the proposal are covered in Week 10, Section 3.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 09 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: Prompt Design in Depth</p>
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

- Design a prompt as <span class="hl">the beginning of the text the model will continue</span>.

- Try four techniques: <span class="hl">role, examples, step decomposition, output format</span>.

- Compare two prompts that differ in <span class="hl">only one thing</span>.

- Revise three times, recording what you changed and why. Work in pairs; Claude is recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 20 min | 1. Trying the four techniques |
| 15 min | 2. Changing one thing and comparing |
| 20 min | 3. Revising three times |
| 10 min | Sharing results |
| 5 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: Four Techniques from the Principle
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Technique | What you do | Why it works (Tuesday's lecture) |
|---|---|---|
| **Give a role** | Set who is answering, as in "You are a teaching assistant for first-year students" | Text written by a person in that role becomes the natural continuation |
| **Show examples** | Give one or two examples of the input and output you want first | The model continues the **shape** of the text before it. Examples are more exact than descriptions |
| **Break into steps** | Fix the order, as in "first do ..., then do ..." | The model writes one token at a time. Written-out intermediate steps become context for the next tokens |
| **Fix the output format** | Specify a table, a list, a length, or item names | With the format fixed, the range of text that can follow narrows |

</div>

- These techniques are not magic words. They all follow from one principle: <span class="hl">the model continues the text before it</span>.

---
layout: prism
heading: "Activity 1: Four Techniques (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Keep the task fixed: <span class="hl">write an explanation of "attention" for a high-school student.</span> Enter the baseline "Explain attention." and save the answer.

- Enter each prompt in a <span class="hl">new conversation</span>. Each adds one technique to the baseline.
  - <span class="hl">Role</span>: "You are a high-school computer science teacher. Explain attention."
  - <span class="hl">Example</span>: "Explain attention in the same way as the example below. Example: &#91;Convolution&#93; Moving a small magnifying glass over a photo one step at a time, looking for the same pattern. Analogy: scanning a spot-the-difference picture one area at a time."
  - <span class="hl">Steps</span>: "Explain attention. First state in one sentence the problem it solves, then show it with one example sentence, and finally summarize it in one sentence."
  - <span class="hl">Format</span>: "Explain attention. Use at most three sentences and no formulas, and write three key words on the last line."

- Put the five answers side by side in a table: length, would a high-school student understand it, does it agree with the lecture notes, what stands out. Which technique changed the answer the most?

</div>

---
layout: prism
heading: "Activity 2: Changing One Thing (15 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- If you change several places at once when revising a prompt, you cannot tell what had the effect.

- Choose the prompt that worked best in Activity 1. Call it <span class="hl">A</span>. Make <span class="hl">B</span> by changing <span class="hl">exactly one place</span> in A (only the role, one more example, only the length limit).

- Run A and B <span class="hl">twice each, in new conversations</span> (four runs in total).

- Check:
  - How different are the two answers from running A twice? (This difference comes from the <span class="hl">temperature</span>.)
  - Is the difference between A and B <span class="hl">larger</span> than the difference between two runs of the same prompt?

<div class="sub-item">

Comparing single runs, you cannot tell whether the answer changed because the prompt changed or by chance. It is the same problem as "the accidental wobble of the training data" in Week 6.

</div>

</div>

---
layout: prism
heading: "Activity 3: Revising Three Times (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- Choose one task: <span class="hl">five review quiz questions</span> on one week from Weeks 3–7 / <span class="hl">a one-page summary for a presentation</span> of one section of this week's notes / <span class="hl">three team project ideas in a table</span> (problem, users, AI capability needed).

- Write a first prompt and run it (Round 1). Write down exactly <span class="hl">one thing you are not satisfied with</span>: not "it's not good", but "all the questions test memorization".

- Change the prompt to fix that point and run it again (Round 2). Repeat once more (Round 3). Check the final result against the lecture notes for <span class="hl">factual errors</span>.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.78em;">

| Round | What changed in the prompt | Why | How the result changed |
|:---:|---|---|---|
| 1 | (the first prompt) | | |
| 2 | | | |
| 3 | | | |

</div>

<div class="sub-item">

A well-written prompt does not make hallucinations go away. A prompt changes the <b>format and direction</b> of an answer; it does not make the model know facts it does not know.

</div>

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

<div style="font-size: 0.97em;">

- One submission per pair, at most one A4 page.
  - <span class="hl">The comparison table from Activity 1</span>
  - <span class="hl">Prompt revision log</span>: the three rounds from Activity 3
  - <span class="hl">The full text of the final prompt</span> and the errors found in its result (if none, write "none" and say what you checked it against)
  - <span class="hl">AI use statement</span>: tool, purpose, what I did, errors found

- Looking back:
  - Which of the four techniques do you expect to use most often from now on?
  - What improved when you revised the prompt, and what did not improve however you revised it?
  - Which matters more: the ability to write a good prompt, or the ability to judge whether an answer is right?

</div>

---
layout: prism
heading: Summary and Next Week
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- This week: a model <span class="hl">continues text one token at a time</span>; attention reads context; training by next-token prediction, then fine-tuning, makes a conversation partner. Temperature, the context window, and hallucination all follow from the principle.

- In the lab you designed prompts as <span class="hl">the beginning of the text the model will continue</span>, changed one thing at a time, and revised three times.

- <span class="hl">Next week (W10)</span>: Building with AI
  - Session A: how software gets made, writing code with AI, planning the team project
  - Session B: a web page made by talking
  - Before class: read the Week 10 overview page of the lecture notes

- Team formation deadline: <span class="hl">before the Thursday class of Week 9</span>.

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
