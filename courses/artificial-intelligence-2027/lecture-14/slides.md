---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 14
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-14-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 14: Language, Vision, and the Ethics of AI</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span class="text-gray-900 dark:text-gray-100">Language, Vision, and AI Ethics</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Language Models</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Embeddings and Attention</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Large Language Models</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(75 min)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Computer Vision</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Detecting Objects</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Ethics and Safety of AI</p>
  </div>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Language Models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Predicting the Next Word</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">N-gram Models</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Embeddings and Attention</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Large Language Models</span></p>
  </div>

</div>

---
layout: prism
heading: Language Models
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.872em;">

- Language is the way people store and pass on knowledge. An agent that reads and writes can use all of it.

- Natural language is hard for a machine.
  - It is <span class="hl">ambiguous</span>: "I saw the student with the telescope." Who has the telescope?
  - Understanding needs knowledge about the world: "The cup fell off the table. It broke."

- A <span class="hl">language model</span> is a probability distribution over sequences of words. By the chain rule (W7):

$$P(w_1, w_2, \ldots, w_n) = \prod_{i=1}^{n} P(w_i \mid w_1, \ldots, w_{i-1})$$

- So a language model answers one question again and again: given the words so far, <span class="hl">which word comes next</span>?

- What is it good for?
  - Choosing between candidates: speech recognition, spelling correction, machine translation.
  - <span class="hl">Generating</span> text: sample the next word, append it, and repeat.

- To predict the next word well, a model must capture grammar, meaning, and facts about the world.

</div>

---
layout: prism
heading: N-gram Models
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.9fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Conditioning on all earlier words is impossible. An <span class="hl">$n$-gram model</span> makes a Markov assumption: the next word depends only on the $n - 1$ words before it.

- A <span class="hl">bigram</span> model ($n = 2$) looks at one word. Its probabilities are estimated by counting in a <span class="hl">corpus</span>.

$$P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i)}{\textit{count}(w_{i-1})}$$

- In the corpus on the right (&lt;s&gt; marks the start of a sentence and &lt;/s&gt; the end)
  - "student" occurs 3 times, followed by "reads" 2 times: $P(\text{reads} \mid \text{student}) = 2/3$.
  - "the" occurs 8 times, followed by "book" 2 times: $P(\text{book} \mid \text{the}) = 2/8$.

- To generate text, start at &lt;s&gt; and sample the next word until &lt;/s&gt; comes.

</div>
<div>

<div style="border: 1px solid rgba(128,128,128,0.5); border-radius: 8px; padding: 0.4rem 0.7rem; font-size: 0.78em; line-height: 1.5;"><b>Corpus (5 sentences)</b><br/><span style="font-family: monospace;">&lt;s&gt; the student reads the book &lt;/s&gt;<br/>&lt;s&gt; the student writes the code &lt;/s&gt;<br/>&lt;s&gt; the teacher reads the paper &lt;/s&gt;<br/>&lt;s&gt; a student reads a paper &lt;/s&gt;<br/>&lt;s&gt; the teacher writes the book &lt;/s&gt;</span></div>

</div>
</div>

</div>

---
layout: prism
heading: Sparse Data and Smoothing
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- A larger $n$ sees more context, but the data needed explode. With a vocabulary of 100,000 words:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| Model | Context | Possible $n$-grams |
|---|---|---|
| Unigram | none | $10^{5}$ |
| Bigram | 1 word | $10^{10}$ |
| Trigram | 2 words | $10^{15}$ |

</div>

- Most of them never occur, even in a corpus of billions of words. A pair that was never seen gets the probability 0, and one zero factor makes a whole sentence impossible.

- <span class="hl">Smoothing</span> moves a little probability to unseen events. Add-one smoothing pretends that every pair was seen once more. For a vocabulary of size $V$:

$$P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i) + 1}{\textit{count}(w_{i-1}) + V}$$

- The deeper weakness stays: an $n$-gram model cannot connect words that are far apart, and it treats "book" and "paper" as unrelated symbols. The second part of this session removes both limits.

</div>

---
layout: prism
heading: "Exercise: A Bigram Model by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.967em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- Use the bigram model of the corpus on the right. The counts: &lt;s&gt; 5, the 8, a 2, student 3, teacher 2, reads 3, writes 2.

- (a) Compute $P(\text{the} \mid \langle s \rangle)$, $P(\text{teacher} \mid \text{the})$, $P(\text{reads} \mid \text{teacher})$, $P(\text{the} \mid \text{reads})$, and $P(\langle /s \rangle \mid \text{book})$.

- (b) Compute the probability of the sentence "the teacher reads the book". This sentence is not in the corpus.

- &#40;c&#41; What is the probability of the sentence "the student reads a book"? Why?

- (d) Compute $P(\text{book} \mid \text{a})$ with add-one smoothing. The vocabulary has 10 entries, including &lt;/s&gt;.

</div>
<div>

<div style="border: 1px solid rgba(128,128,128,0.5); border-radius: 8px; padding: 0.4rem 0.7rem; font-size: 0.78em; line-height: 1.5;"><b>Corpus (5 sentences)</b><br/><span style="font-family: monospace;">&lt;s&gt; the student reads the book &lt;/s&gt;<br/>&lt;s&gt; the student writes the code &lt;/s&gt;<br/>&lt;s&gt; the teacher reads the paper &lt;/s&gt;<br/>&lt;s&gt; a student reads a paper &lt;/s&gt;<br/>&lt;s&gt; the teacher writes the book &lt;/s&gt;</span></div>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: A Bigram Model by Hand"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- (a) Count how often the pair occurs and divide by the count of the first word.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.88em;">

| $P(\text{the} \mid \langle s \rangle)$ | $P(\text{teacher} \mid \text{the})$ | $P(\text{reads} \mid \text{teacher})$ | $P(\text{the} \mid \text{reads})$ | $P(\langle /s \rangle \mid \text{book})$ |
|---|---|---|---|---|
| 4/5 = 0.8 | 2/8 = 0.25 | 1/2 = 0.5 | 2/3 = 0.667 | 2/2 = 1 |

</div>

- (b) Multiply along the sentence, with $P(\text{book} \mid \text{the}) = 2/8$:

$$0.8 \times 0.25 \times 0.5 \times 0.667 \times 0.25 \times 1 = 0.0167$$

- The model gives a sensible probability to a sentence that it has <span class="hl">never seen</span>, because every pair of neighbors has occurred.

- &#40;c&#41; It is <span class="hl">0</span>. The pair "a book" never occurs in the corpus, so $P(\text{book} \mid \text{a}) = 0/2$, and one zero factor makes the whole product zero. Yet the sentence is perfectly fine English. The corpus is simply too small.

- (d) $P(\text{book} \mid \text{a}) = (0 + 1) / (2 + 10) = 0.083$. With smoothing the sentence of &#40;c&#41; gets a small but positive probability (0.00004).

</div>

---
layout: prism
heading: "Playground: Writing with an N-gram Model"
---

<NgramPlayground lang="en" />

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Language Models</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Embeddings and Attention</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Word Embeddings</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Self-Attention and the Transformer</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Large Language Models</span></p>
  </div>

</div>

---
layout: prism
heading: Word Embeddings
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- For an $n$-gram model "coffee" and "tea" are unrelated symbols. What it learns about one does not help with the other.

- A <span class="hl">word embedding</span> represents each word by a vector of a few hundred numbers. Words that are used in similar contexts get similar vectors.
  - The vectors are <span class="hl">learned</span> by training a network to predict a word from its neighbors in a huge corpus (word2vec, 2013).

- Similarity is measured by the cosine of the angle between two vectors: $\cos(\mathbf{u}, \mathbf{v}) = \mathbf{u} \cdot \mathbf{v} \,/\, (\lVert \mathbf{u} \rVert \lVert \mathbf{v} \rVert)$. A toy example with 3 dimensions:

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| Word | Vector | cos with coffee | cos with book |
|---|---|---|---|
| coffee | (0.9, 0.1, 0.2) | 1.00 | 0.27 |
| tea | (0.8, 0.2, 0.1) | <span class="hl">0.99</span> | 0.37 |
| book | (0.1, 0.9, 0.3) | 0.27 | 1.00 |
| paper | (0.2, 0.8, 0.4) | 0.40 | <span class="hl">0.98</span> |

</div>

- But one fixed vector per word is not enough: "bank" differs in "river bank" and "bank account". The vectors must depend on the <span class="hl">context</span>.

</div>

---
layout: prism
heading: Self-Attention and the Transformer
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 2.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">Self-attention</span>: every word looks at all other words and builds a new vector for itself from the relevant ones.

- Every word has a learned query $\mathbf{q}$, key $\mathbf{k}$, and value $\mathbf{v}$. The <span class="hl">attention weight</span> of word $i$ for word $j$ is a softmax of the scores $\mathbf{q}_i \cdot \mathbf{k}_j$.

$$a_{ij} = \frac{e^{\mathbf{q}_i \cdot \mathbf{k}_j / \sqrt{d}}}{\sum_m e^{\mathbf{q}_i \cdot \mathbf{k}_m / \sqrt{d}}}, \qquad \mathbf{c}_i = \sum_j a_{ij}\, \mathbf{v}_j$$

- "The robot dropped the cup because <span class="hl">it</span> was slippery." If the scores of "it" are 2.0 for cup, 0.5 for robot, and 0.0 for dropped, the weights are <span class="hl">0.74</span>, 0.16, 0.10: "it" becomes mostly "cup".

- The <span class="hl">transformer</span> (2017) stacks layers of (self-attention, feedforward network) many times (right). Its inputs are <span class="hl">tokens</span> (words or pieces of words) with their positions.
  - Every word sees every word <span class="hl">directly</span>, so long distances are no problem, and all positions are computed at once on GPUs.

</div>
<div>

<svg viewBox="0 0 250 262" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar14" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <text x="125" y="256" text-anchor="middle" style="font-size: 11px; fill: currentColor;">the robot dropped the …</text>
  <path d="M125 244 L125 232" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="28" y="206" width="194" height="24" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="125.0" y="222.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">token embeddings + positions</text>
  <path d="M125 206 L125 190" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="18" y="92" width="214" height="96" rx="10" style="fill: none; stroke: currentColor; stroke-opacity: 0.5; stroke-dasharray: 5 3;"/>
  <text x="236" y="86" text-anchor="end" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">× N</text>
  <rect x="28" y="152" width="194" height="26" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="125.0" y="169.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">self-attention</text>
  <path d="M125 152 L125 132" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="28" y="104" width="194" height="26" rx="7" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="125.0" y="121.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">feedforward network</text>
  <path d="M125 104 L125 76" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="28" y="50" width="194" height="24" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="125.0" y="66.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">softmax over the vocabulary</text>
  <path d="M125 50 L125 32" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="125" y="24" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">next token: cup</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Language Models</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Embeddings and Attention</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Large Language Models</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Pretraining and Transfer</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Abilities and Limits</span></p>
  </div>

</div>

---
layout: prism
heading: Pretraining and Large Language Models
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- Labeled data are scarce, but text is everywhere. <span class="hl">Pretraining</span> trains a transformer on a huge amount of text with a task that needs no labels: predict the next token. The text is its own label (self-supervised learning).

- <span class="hl">Transfer learning</span>: the pretrained model is then used for other tasks.
  - <span class="hl">Fine-tuning</span>: continue training on a small labeled data set for the task.
  - <span class="hl">Prompting</span>: describe the task in words, perhaps with a few examples, and let the model continue the text. No weights are changed.

- A <span class="hl">large language model</span> (LLM) is a transformer with billions of weights, pretrained on a large part of the text that people have written.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| Year | Step |
|---|---|
| 2017 | the transformer architecture, first for machine translation |
| 2018 | BERT and GPT: pretraining on unlabeled text, then fine-tuning |
| 2020 | GPT-3: one model does many tasks from a prompt with a few examples |
| 2022 | ChatGPT: a language model trained further to hold a conversation, open to everyone |

</div>

- A chat assistant is still a next-token predictor. It writes its answer one token at a time, like the playground.

</div>

---
layout: prism
heading: What Language Models Can and Cannot Do
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.822em;">

- What they do well
  - Fluent text in many languages: summarizing, translating, rewriting, explaining.
  - Writing and explaining code. Answering questions from a document that is given to them.
  - Following instructions that they were never explicitly trained for.

- Where they fail
  - <span class="hl">Hallucination</span>: the model writes what is likely to follow, not what it has checked. It can state false facts and invent sources in the same confident tone.
  - Its knowledge ends at the date of its training data, unless it is given a search tool or documents.
  - It can make mistakes in arithmetic and in long chains of reasoning, and the same question can get different answers.
  - It reproduces the <span class="hl">biases</span> of its training text.

- How to use them well
  - Treat the output as a draft from a well-read assistant who sometimes makes things up. <span class="hl">Check</span> facts, numbers, citations, and code.
  - Give context: the task, the audience, the documents, an example of what you want.
  - Do not paste private or confidential data into a public service.
  - You remain responsible for what you hand in. Follow the rules of each course on the use of AI tools.

- This field changes within months. What a model can do today is best checked today, not taken from a textbook.

</div>

---
layout: prism
heading: "Lab: A Bigram Model and Attention Weights"
---

<div style="font-size: 0.839em;">

<PyRunner>

```python
import random
from math import exp
from collections import Counter
corpus = ["the student reads the book", "the student writes the code", "the teacher reads the paper",
          "a student reads a paper", "the teacher writes the book"]
unigrams, bigrams = Counter(), Counter()                    # 1) a bigram model: count pairs of neighboring words
for sentence in corpus:
    words = ["<s>"] + sentence.split() + ["</s>"]
    unigrams.update(words[:-1]); bigrams.update(zip(words, words[1:]))
vocabulary = sorted({w for s in corpus for w in s.split()} | {"</s>"})
def prob(a, b, k=0):                                        # P(b | a), with add-k smoothing
    return (bigrams[(a, b)] + k) / (unigrams[a] + k * len(vocabulary))
def sentence_prob(sentence, k=0):
    words = ["<s>"] + sentence.split() + ["</s>"]; p = 1.0
    for a, b in zip(words, words[1:]):
        p *= prob(a, b, k)
    return p
for s in ("the teacher reads the book", "the student reads a book"):
    print(f"P({s}) = {sentence_prob(s):.5f}   with add-one smoothing: {sentence_prob(s, 1):.7f}")
rnd = random.Random(3)
for _ in range(4):                                          # generate text one word at a time
    word, out = "<s>", []
    while len(out) < 12:
        choices = sorted(b for (a, b) in bigrams if a == word)
        word = rnd.choices(choices, weights=[bigrams[(word, b)] for b in choices])[0]
        if word == "</s>": break
        out.append(word)
    print("generated:", " ".join(out), "" if " ".join(out) in corpus else "  (not in the corpus)")
# 2) self-attention for the word "it" in: the robot dropped the cup because it was slippery
scores = {"robot": 0.5, "dropped": 0.0, "cup": 2.0}         # how well each word matches the query of "it"
values = {"robot": (1.0, 0.0), "dropped": (0.5, 0.5), "cup": (0.0, 1.0)}
weights = {w: exp(s) / sum(exp(x) for x in scores.values()) for w, s in scores.items()}    # softmax
new_vector = [sum(weights[w] * values[w][i] for w in scores) for i in (0, 1)]
print("attention weights:", {w: round(a, 3) for w, a in weights.items()}, " new vector:", [round(x, 3) for x in new_vector])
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

- A <span class="hl">language model</span> gives probabilities to sequences of words. It works by predicting the next word.

- An <span class="hl">$n$-gram model</span> estimates these probabilities by counting in a corpus. It needs smoothing, and it cannot see beyond a few words.

- A <span class="hl">word embedding</span> represents a word by a learned vector. Words with similar uses have similar vectors.

- <span class="hl">Self-attention</span> lets every token gather information from all other tokens. The <span class="hl">transformer</span> stacks attention and feedforward layers and is trained in parallel.

- <span class="hl">Pretraining</span> on unlabeled text followed by fine-tuning or prompting gave large language models. They are fluent and useful, and they can be wrong in a confident voice.

- Second session: computer vision, and the ethics and safety of AI.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 14 · Second session (75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Computer Vision · Detecting Objects · Ethics and Safety of AI</p>
</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Computer Vision</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What Makes Vision Hard</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Classifying Images</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Detecting Objects</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Ethics and Safety of AI</span></p>
  </div>

</div>

---
layout: prism
heading: Computer Vision
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">Computer vision</span> extracts information about the world from images: what is there, where it is, and what is happening.

- For a computer an image is a grid of numbers. Vision is hard because the same object appears as completely different grids.
  - <span class="hl">Viewpoint</span> and distance, <span class="hl">lighting</span>, and <span class="hl">occlusion</span> by other objects
  - <span class="hl">Variation within a category</span>: chairs come in thousands of shapes, and a cat can stand or curl up.

- Three main tasks

<svg viewBox="0 0 400 120" style="width: 56%; display: block; margin: 0 auto;">
  <rect x="8" y="8" width="120.0" height="84.0" style="fill: rgba(128,128,128,0.08); stroke: currentColor; stroke-opacity: 0.4;"/>
  <rect x="17.6" y="68.0" width="100.8" height="6.0" style="fill: #9ca3af;"/>
  <rect x="29.599999999999998" y="44.0" width="19.2" height="24.0" rx="2.4" style="fill: #5c60a8;"/>
  <rect x="70.4" y="56.0" width="40.8" height="12.0" style="fill: #e2913b;"/>
  <text x="68" y="112" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">classification</text>
  <text x="68" y="26" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">"desk"</text>
  <rect x="140" y="8" width="120.0" height="84.0" style="fill: rgba(128,128,128,0.08); stroke: currentColor; stroke-opacity: 0.4;"/>
  <rect x="149.6" y="68.0" width="100.8" height="6.0" style="fill: #9ca3af;"/>
  <rect x="161.6" y="44.0" width="19.2" height="24.0" rx="2.4" style="fill: #5c60a8;"/>
  <rect x="202.4" y="56.0" width="40.8" height="12.0" style="fill: #e2913b;"/>
  <text x="200" y="112" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">detection</text>
  <rect x="158" y="40" width="26" height="31" style="fill: none; stroke: #c2410c; stroke-width: 1.8;"/><text x="158" y="36" style="font-size: 9.5px; font-weight: 700; fill: #c2410c;">cup</text>
  <rect x="199" y="52" width="48" height="19" style="fill: none; stroke: #c2410c; stroke-width: 1.8;"/><text x="199" y="48" style="font-size: 9.5px; font-weight: 700; fill: #c2410c;">book</text>
  <rect x="272" y="8" width="120.0" height="84.0" style="fill: rgba(128,128,128,0.08); stroke: currentColor; stroke-opacity: 0.4;"/>
  <rect x="281.6" y="68.0" width="100.8" height="6.0" style="fill: #9ca3af;"/>
  <rect x="293.6" y="44.0" width="19.2" height="24.0" rx="2.4" style="fill: #5c60a8;"/>
  <rect x="334.4" y="56.0" width="40.8" height="12.0" style="fill: #e2913b;"/>
  <text x="332" y="112" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">segmentation</text>
  <rect x="293.6" y="44" width="19.2" height="24" rx="2.4" style="fill: #c2410c; fill-opacity: 0.75;"/><rect x="334.4" y="56" width="40.8" height="12" style="fill: #4ba08f; fill-opacity: 0.9;"/>
</svg>

  - <span class="hl">Classification</span>: one label for the whole image. <span class="hl">Detection</span>: a box and a label for every object. <span class="hl">Segmentation</span>: a label for every pixel.

</div>

---
layout: prism
heading: Classifying Images
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- The standard recipe: a CNN turns the image into a vector of learned features, and a softmax layer gives a probability for every class.

- <span class="hl">ImageNet</span>, a data set of 1.2 million training images in 1,000 classes, drove the progress. The measure is the top-5 error: the correct class is not among the five most probable ones.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| Year | System | Top-5 error |
|---|---|---|
| 2011 | hand-designed features | about 26% |
| 2012 | AlexNet: a CNN with 8 layers, trained on GPUs | <span class="hl">15.3%</span> |
| 2015 | ResNet: 152 layers with skip connections | 3.6% |
| | a trained human, for comparison | about 5% |

</div>

- <span class="hl">Transfer learning</span> makes this usable with little data.
  - Take a network pretrained on a large data set. Its early layers detect edges and textures that are useful for any image.
  - Replace the last layer and train on the new data, perhaps only a few hundred images. Medical imaging works this way.

- A high score is not understanding: a classifier can be fooled by changes that people cannot see (adversarial examples).

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Computer Vision</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Detecting Objects</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Boxes and Overlap</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Detectors</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Ethics and Safety of AI</span></p>
  </div>

</div>

---
layout: prism
heading: Detecting Objects
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.87em;">

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- The output of <span class="hl">object detection</span> is a list: for every object a <span class="hl">bounding box</span>, a class, and a confidence score.

- Whether a predicted box is right is judged by its overlap with the true box. <span class="hl">Intersection over union</span> (IoU) is the area of the intersection divided by the area of the union.

$$\textit{IoU} = \frac{\text{area of the intersection}}{\text{area of the union}}$$

- Right: both boxes have the area 36, the intersection is 16, and the union is $36 + 36 - 16 = 56$. $\textit{IoU} = 16/56 = 0.29$. A box usually counts as correct from 0.5.

- Detection is evaluated with two numbers that pull against each other.
  - <span class="hl">Precision</span>: what share of the reported boxes is correct?
  - <span class="hl">Recall</span>: what share of the true objects was found?

</div>
<div>

<svg viewBox="0 0 280 276" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M26 252 L26 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="26" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <path d="M48 252 L48 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M70 252 L70 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="70" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M92 252 L92 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M114 252 L114 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="114" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M136 252 L136 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M158 252 L158 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="158" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M180 252 L180 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M202 252 L202 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="202" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M224 252 L224 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M246 252 L246 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="246" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">10</text>
  <path d="M268 252 L268 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 252 L268 252" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 230 L268 230" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 208 L268 208" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="211.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M26 186 L268 186" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 164 L268 164" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="167.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M26 142 L268 142" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 120 L268 120" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="123.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M26 98 L268 98" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 76 L268 76" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="79.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M26 54 L268 54" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 32 L268 32" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="35.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">10</text>
  <path d="M26 10 L268 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <rect x="70" y="76" width="132" height="132" style="fill: #4ba08f; fill-opacity: 0.18; stroke: #4ba08f; stroke-width: 2;"/>
  <text x="74" y="89" style="font-size: 11px; font-weight: 700; fill: #4ba08f;">truth</text>
  <rect x="114" y="32" width="132" height="132" style="fill: #c2410c; fill-opacity: 0.18; stroke: #c2410c; stroke-width: 2;"/>
  <text x="118" y="45" style="font-size: 11px; font-weight: 700; fill: #c2410c;">predicted</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: How a Detector Works
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.821em;">

- A CNN first computes feature maps of the whole image. Two families of detectors use them in different ways.

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.88em;">

| | How it works | Strength |
|---|---|---|
| <span class="hl">Two-stage</span> detector | first proposes a few hundred regions that may contain an object, then classifies each region and refines its box | accurate, also for small objects |
| <span class="hl">One-stage</span> detector | predicts boxes and classes for every cell of a grid in a single pass | fast enough for video |

</div>

- The network is trained on images with labeled boxes. The loss has two parts: a classification loss for the class, and a regression loss for the four numbers of the box.

- A detector produces many overlapping boxes for the same object. <span class="hl">Non-maximum suppression</span> (NMS) cleans up.
  - Sort the boxes by score. Keep the box with the highest score.
  - Delete every remaining box whose IoU with the kept box is above a threshold.
  - Repeat with the boxes that are left.

- Where it is used: driver assistance, medical images, quality control in factories, counting and tracking. In all of them a missed object and a false alarm have very different costs.

</div>

---
layout: prism
heading: "Exercise: IoU and NMS"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="display: grid; grid-template-columns: 1.2fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- A detector returns three boxes of the class "cup" in one image. A box is written as (left, bottom, right, top).

<div style="margin: 0.2rem 0; font-size: 0.86em;">

| Detection | Score | Box |
|---|---|---|
| D1 | 0.9 | (2, 2, 8, 8) |
| D2 | 0.8 | (3, 3, 9, 9) |
| D3 | 0.7 | (10, 2, 14, 6) |

</div>

- (a) Compute the IoU of D1 and D2.

- (b) What is the IoU of D1 and D3?

- &#40;c&#41; Apply non-maximum suppression with the threshold 0.5. Which detections remain?

- (d) What changes with the threshold 0.6? What goes wrong when the threshold is too high or too low?

</div>
<div>

<svg viewBox="0 0 368 254" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M26 230 L26 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="26" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <path d="M48 230 L48 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M70 230 L70 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="70" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M92 230 L92 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M114 230 L114 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="114" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M136 230 L136 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M158 230 L158 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="158" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M180 230 L180 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M202 230 L202 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="202" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M224 230 L224 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M246 230 L246 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="246" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">10</text>
  <path d="M268 230 L268 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M290 230 L290 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="290" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">12</text>
  <path d="M312 230 L312 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M334 230 L334 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="334" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">14</text>
  <path d="M356 230 L356 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 230 L356 230" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 208 L356 208" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 186 L356 186" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="189.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M26 164 L356 164" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 142 L356 142" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="145.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M26 120 L356 120" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 98 L356 98" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="101.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M26 76 L356 76" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 54 L356 54" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="57.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M26 32 L356 32" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 10 L356 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="13.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">10</text>
  <rect x="70" y="54" width="132" height="132" style="fill: #5c60a8; fill-opacity: 0.12; stroke: #5c60a8; stroke-width: 2;"/>
  <text x="74" y="67" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">D1</text>
  <rect x="92" y="32" width="132" height="132" style="fill: #e2913b; fill-opacity: 0.12; stroke: #e2913b; stroke-width: 2;"/>
  <text x="96" y="45" style="font-size: 11px; font-weight: 700; fill: #e2913b;">D2</text>
  <rect x="246" y="98" width="88" height="88" style="fill: #4ba08f; fill-opacity: 0.12; stroke: #4ba08f; stroke-width: 2;"/>
  <text x="250" y="111" style="font-size: 11px; font-weight: 700; fill: #4ba08f;">D3</text>
</svg>

</div>
</div>

<div class="sub-item">

Take 3–4 minutes. The solution is on the next slide.

</div>

</div>

---
layout: prism
heading: "Solution: IoU and NMS"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.914em;">

- (a) Both boxes are 6 × 6, so each area is 36. The intersection runs from 3 to 8 in both directions: $5 \times 5 = 25$.

$$\textit{IoU}(D1, D2) = \frac{25}{36 + 36 - 25} = \frac{25}{47} = 0.53$$

- (b) D3 starts at $x = 10$ and D1 ends at $x = 8$. The boxes do not overlap, so the IoU is <span class="hl">0</span>.

- &#40;c&#41; Sort by score: D1 (0.9), D2 (0.8), D3 (0.7).
  - Keep D1. D2 has the IoU 0.53 with D1, which is above 0.5: <span class="hl">delete D2</span>.
  - D3 has the IoU 0 with D1: keep it.
  - The result is D1 and D3: two cups.

- (d) With the threshold 0.6, the IoU 0.53 is no longer above it, so D2 stays. The detector now reports <span class="hl">three cups</span>, two of them at the same place.
  - Threshold too high: duplicate boxes of the same object survive.
  - Threshold too low: a correct box is deleted because it overlaps another object. Two cups that stand close together become one.
  - The threshold is a hyperparameter. It is chosen on validation images, as always.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Computer Vision</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Detecting Objects</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Ethics and Safety of AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Fairness and Bias</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Privacy, Work, and Safety</span></p>
  </div>

</div>

---
layout: prism
heading: Fairness and Bias
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- AI systems help decide who gets a loan, a job interview, or a scholarship. A model learns from past data, and past data carry past <span class="hl">bias</span>.

- Example: a model scores 20 scholarship applicants in each of two groups, and a score of at least 60 is selected. In group B, equally qualified people get lower scores.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.88em;">

| Thresholds (A, B) | Selected | Qualified who are selected | Selected who are qualified |
|---|---|---|---|
| 60, 60: the same rule for all | A 65%, B 35% | A 92%, B <span class="hl">63%</span> | A 85%, B 71% |
| 60, 46: equal selection rates | A 65%, B 65% | A 92%, B 88% | A 85%, B <span class="hl">54%</span> |
| 60, 48: equal opportunity | A 65%, B 60% | A 92%, B 88% | A 85%, B 58% |

</div>

- "Fair" has several reasonable definitions. <span class="hl">Demographic parity</span>: the same share of each group is selected. <span class="hl">Equal opportunity</span>: qualified people have the same chance in each group. <span class="hl">Calibration</span>: a selected person is equally likely to be qualified in each group.

- When the groups differ in the data, these definitions <span class="hl">cannot all hold at once</span>. Which one to use is not a technical question. People must decide and justify it.

</div>

---
layout: prism
heading: "Playground: Thresholds and Fairness"
---

<FairPlayground lang="en" />

---
layout: prism
heading: Privacy, Work, and Safety
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

<div style="margin: 0 auto; width: 98%; font-size: 0.88em;">

| Issue | The concern | What can be done |
|---|---|---|
| <span class="hl">Privacy</span> and surveillance | models are trained on personal data, and face recognition makes mass surveillance cheap | collect less, anonymize, ask for consent, limit the use by law |
| <span class="hl">Transparency</span> and accountability | a deep network gives no reasons, and it is unclear who is responsible for harm | explainable models, human review, audits, clear liability |
| <span class="hl">Misuse</span> | fake images, voices, and texts (deepfakes), fraud, autonomous weapons | marking of generated content, safeguards in the systems, international rules |
| <span class="hl">Work</span> | tasks are automated, jobs change, and the gains may go to few | education and retraining, policy on how the gains are shared |
| <span class="hl">Safety</span> | a system pursues the objective that it was given, not the one we meant (W13: the reward) | careful objectives, human oversight, the ability to switch a system off |

</div>

- Many governments now regulate AI by the level of risk. The European Union adopted its AI Act in 2024, and Korea's AI Basic Act has been in force since January 2026. The details are still changing.

- Those who build AI systems make these choices in what data they use, what they optimize, and what they test. Soon that will be you.

</div>

---
layout: prism
heading: "Lab: Boxes and Fair Thresholds"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
# 1) intersection over union and non-maximum suppression. A box is (x1, y1, x2, y2).
def area(b):
    return max(0, b[2] - b[0]) * max(0, b[3] - b[1])
def iou(a, b):
    inter = area((max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])))
    return inter / (area(a) + area(b) - inter)
truth, predicted = (2, 2, 8, 8), (4, 4, 10, 10)
print(f"IoU of the predicted box with the true box: {iou(truth, predicted):.3f}")
detections = [(0.9, (2, 2, 8, 8)), (0.8, (3, 3, 9, 9)), (0.7, (10, 2, 14, 6)), (0.6, (11, 3, 15, 7))]
def nms(dets, threshold):
    keep = []
    for score, box in sorted(dets, reverse=True):           # from the most confident detection down
        if all(iou(box, kept) <= threshold for _, kept in keep):
            keep.append((score, box))
    return keep
for threshold in (0.5, 0.3):
    print(f"NMS with threshold {threshold}: keeps the scores", [s for s, _ in nms(detections, threshold)])
# 2) fairness of a threshold. Each group: (scores, number of qualified people; their scores come first)
groups = {"A": ([75, 70, 57, 80, 73, 74, 72, 88, 81, 84, 67, 65, 38, 47, 20, 69, 52, 51, 60, 46], 12),
          "B": ([64, 70, 43, 82, 63, 68, 49, 54, 61, 35, 36, 47, 58, 20, 59, 44, 52, 29, 45, 60], 8)}
def rates(group, threshold):
    scores, qualified = group
    tp = sum(s >= threshold for s in scores[:qualified])    # qualified and selected
    fp = sum(s >= threshold for s in scores[qualified:])    # not qualified, but selected
    return f"selected {tp + fp:2d}/20   qualified who are selected {tp:2d}/{qualified:<2d}  " \
           f"unqualified who are selected {fp}/{20 - qualified:<2d}  selected who are qualified {tp:2d}/{tp + fp}"
settings = {"one threshold": (60, 60), "equal selection rate": (60, 46), "equal opportunity": (60, 48)}
for name, thresholds in settings.items():
    print(name)
    for g, t in zip("AB", thresholds):
        print(f"  group {g}, threshold {t}: {rates(groups[g], t)}")
```

</PyRunner>

</div>

---
layout: prism
heading: Summary and the Final Exam
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.958em;">

- <span class="hl">Computer vision</span> must cope with viewpoint, lighting, occlusion, and variation. CNNs learn the features, and pretrained networks transfer to new tasks with little data.

- <span class="hl">Object detection</span> returns boxes with classes and scores. Boxes are compared by IoU, and duplicates are removed by non-maximum suppression.

- A model trained on biased data makes biased decisions. Definitions of <span class="hl">fairness</span> conflict, and choosing among them is a human decision. Privacy, accountability, and safety are part of building AI.

- <span class="hl">The course in one line</span>: an agent perceives, decides, and acts. We made it search (W2–W4), satisfy constraints (W4–W5), reason with logic (W5–W7), reason under uncertainty (W7–W10), learn from data (W11–W13), and use language and vision (W14).

- <span class="hl">Next week (W15)</span>
  - Session A: the final exam, on W9 to W14
  - Session B: solutions and feedback
  - Thank you for a semester of hard work.

</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
