---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 10
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-10-ko/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 10: Building with AI</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span class="text-gray-900 dark:text-gray-100">Building with AI</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">How Software Gets Made</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Writing Code with AI</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Planning the Team Project</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Session B</span> <span style="color:#9aa0a6;">(Thu, 75 min, lab)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Lab: A Web Page Made by Talking</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Writing the spec</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Build, add, check; trying to break it</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Draft proposal for the team project</p>
  </div>
</div>

---
layout: prism
heading: Review of Week 9
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A model <span class="hl">continues text one token at a time</span>. A prompt is the beginning of the text the model will continue.

- A model outputs <span class="hl">high-probability tokens</span>; there is no separate step that checks truth. Hallucination is a basic property.

- If the request is vague, the model fills the gaps with the most common shape. <span class="hl">Put what is needed into the context window.</span>

- During training, a model also read vast amounts of <span class="hl">code</span>. So it can continue code too. This week we use that to build something.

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

- Does making a program mean only <span class="hl">writing code</span>?

- If AI writes the code, what is left for <span class="hl">people to do</span>?

- How do you settle on a project a team can finish in a month?

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">How Software Gets Made</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The process</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The three ingredients of a web page</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">A one-file web page</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Writing Code with AI</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Planning the Team Project</span></p>
  </div>

</div>

---
layout: prism
heading: The Process
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- A <span class="hl">program</span> is a set of instructions that says, in order, what a computer should do. A computer does only what is written. The essence is not typing but <span class="hl">deciding, without gaps, what has to be done</span>.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.8em;">

| Stage | The question | What comes out |
|:---:|---|---|
| 1. **Requirements** | Who uses it, and to do what? | A list of what it must do |
| 2. **Design** | What do the screens look like, and how is information stored? | Screen sketches, structure |
| 3. **Implementation** | How is the design written as code? | Code |
| 4. **Testing** | Does it work as the requirements say? | A record of checks, the **bugs** found |
| 5. **Deployment** | How do others get to use it? | The released result |

</div>

- In practice you <span class="hl">make something small, try it, and fix it, over and over</span>. Implementation is one of five stages.

<div class="sub-item">

The most expensive mistakes come early: getting the requirements wrong produces a wrong thing that works well. The faster AI writes code, the faster the wrong thing gets built too.

</div>

</div>

---
layout: prism
heading: "Exercise: A Vocabulary App"
---

<style>
.slidev-layout ul > li { margin-top: 2.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A friend asks you, <span class="hl">"Make me an English vocabulary app."</span>

- Write down five things you <span class="hl">need to ask</span> your friend before building it.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: A Vocabulary App"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- For example (there is no fixed answer):
  - <span class="hl">Where do the words come from?</span> Typed in by the user, or already included?
  - <span class="hl">What is shown?</span> The meaning only, or example sentences and pronunciation too?
  - <span class="hl">How is it checked whether a word was learned?</span> Is there a quiz? In what form?
  - <span class="hl">Must the words still be there after closing and reopening?</span>
  - <span class="hl">Where is it used?</span> On a phone or a computer?

- The phrase "vocabulary app" settles none of these.

- A person you ask will ask back, but an AI often <span class="hl">fills the gaps plausibly without asking</span> and just builds it. The "fills in rather than saying it does not know" of Week 2 happens in code as well.

- That is why <span class="hl">setting the requirements is our job</span>.

</div>

---
layout: prism
heading: The Three Ingredients of a Web Page
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A web page needs no installation and shows up as soon as you open one file in a browser: a good first thing to build.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.82em;">

| Ingredient | Its job | In terms of a house |
|---|---|---|
| **HTML** | **Structure**: what is there (headings, paragraphs, buttons, input boxes) | Pillars and walls, the layout of rooms |
| **CSS** | **Style**: how it looks (color, size, placement) | Wallpaper and furniture |
| **JavaScript** | **Behavior**: what happens when you press something | Electricity and water, the switches |

</div>

- It is fine if you cannot read code. But knowing <span class="hl">which part is in charge of what</span> lets you point to the place to fix.
  - "Change the button color" is a job for CSS.
  - "Nothing happens when I press the button" is a job for JavaScript.
  - "Add one more input box under the heading" is a job for HTML.

---
layout: prism
heading: "Playground: Structure, Style, Behavior"
---

<NotesPg :zoom="0.85"><HtmlLayersPlay lang="en" /></NotesPg>

---
layout: prism
heading: A One-File Web Page
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- All three ingredients can go into <span class="hl">one file</span>, a file whose name ends in `.html`.

- Double-click the file and it opens in a browser. No internet connection or installation is needed.

- This is the approach used in the lab.
  - Describe to the AI what you want to make and say <span class="hl">"make it as a single-file HTML page"</span>.
  - Paste the code you receive into a plain text editor and save it as `name.html`.
  - Open the file in a browser and check it.
  - Tell the AI what to fix, and repeat.

- Some conversational AI tools show the page they made right beside the conversation. The principle is the same.

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">How Software Gets Made</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Writing Code with AI</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">What changed and what did not</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The spec, small steps, feeding errors back</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The responsibility to read and check</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Planning the Team Project</span></p>
  </div>

</div>

---
layout: prism
heading: Three Forms of AI Coding Assistant
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Form | What it does | The person's role | Analogy |
|---|---|---|---|
| **Autocomplete** | Suggests the next few lines while you are writing code | Write the code yourself and decide whether to accept suggestions | A colleague beside you who supplies the next phrase |
| **Chat** | Writes code from a description, or explains and fixes code | Ask, then move the code over and run it | A senior who answers when asked |
| **Agent** | Takes a goal and, by itself, repeatedly creates files, runs them, and fixes errors | Set the goal and the limits, and review the result | A contractor you hand the job to and get a report from |

</div>

- Going down the table, the AI takes on more, and the person moves <span class="hl">from writing to deciding and checking</span>.

- This week's lab uses <span class="hl">chat</span>. Agents are covered in the Week 12 lab.

- <span class="hl">Vibe coding</span>: building things by describing them in words while hardly reading the code. Powerful for quick prototypes, but the risks below grow with it.

---
layout: prism
heading: What Changed and What Did Not
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.82em;">

| Stage | When working with AI |
|---|---|
| Requirements | **Still a job for people.** AI cannot decide for you what to build |
| Design | AI can offer several options. **A person chooses** |
| Implementation | **AI can take on most of it** |
| Testing | AI can help, but "is this what was intended?" can only be judged by **someone who knows the intention** |
| Deployment | Tools help. Whether it is fit to release is **a person's responsibility** |

</div>

- What shrank is <span class="hl">the time spent writing code by hand</span>.

- What grew is the share of <span class="hl">saying exactly what you want</span> and <span class="hl">checking that the result is right</span>.

- This is the third ability of AI convergence from Week 1: the ability to define problems and verify results.

---
layout: prism
heading: "The Spec: Saying Exactly What You Want"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- If the request is vague, the model fills the gaps with <span class="hl">the most common shape</span>. A document written to reduce the gaps is a <span class="hl">specification</span>, or spec.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| Item | What to write | Example (English vocabulary) |
|---|---|---|
| Purpose | Why are you making it? | "To memorize the English terms from this week's lecture" |
| Users | Who uses it? | "Me and my teammates, in a phone browser" |
| Features | What must it be able to do? (a numbered list) | "① enter a word and its meaning ② see the list ③ a quiz that hides the meaning" |
| Screen | What is where? | "Two input boxes and an add button at the top, the list below" |
| Constraints | What must be kept to, what must not be used | "A single-file HTML page. No connection to outside services" |
| **Acceptance criteria** | What must work for it to be done? | "I can enter five words and take the quiz through to the end" |

</div>

- <span class="hl">Acceptance criteria</span> matter especially. Without them there is no way to check "whether it is done".

</div>

---
layout: prism
heading: "Small Steps, Checked One at a Time"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.88em;">

- Asking for every feature at once causes two problems: when something is wrong it is hard to find <span class="hl">where</span>, and an early mistake spreads to what follows.

- Start with <span class="hl">the smallest thing that works</span> and add features <span class="hl">one at a time</span>.

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| Order | Request | What to check |
|:---:|---|---|
| 1 | A page where an entered word and meaning appear in a list below | Does what I entered show in the list? |
| 2 | A button that deletes a word from the list | Is only the one I pressed deleted? |
| 3 | A quiz that hides the meaning | Does it tell right from wrong answers properly? |
| 4 | Polishing colors and font sizes | Does it look fine on a phone too? |

</div>

- Move to the next step only <span class="hl">after</span> the current one has been checked, and check the earlier steps again too.

- <span class="hl">Save a separate copy</span> of each version that works. You need somewhere to go back to.

</div>

---
layout: prism
heading: "Exercise: Reporting an Error"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Code does not come out perfect the first time. Fixing it is <span class="hl">debugging</span>. Tell the AI three things: <span class="hl">what you did, what you expected, what actually happened</span> (copy any error message exactly).

- Which request gets the problem fixed faster? Explain why using the principle from Week 9.
  - (a) "It doesn't work. Fix it."
  - (b) "In the quiz I typed the right answer but it says 'Wrong'. The answer is 'neuron' and I typed 'Neuron' with a capital letter. Make it ignore the difference between capital and small letters."

<div class="sub-item">

Take 3 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Reporting an Error"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">(b).</span>

- The model decides the next token from <span class="hl">the text in its context window</span> alone. (a) contains no information about what does not work. The model can only guess the most common problem, and if the guess is wrong it touches something that was fine.

- (b) contains all of <span class="hl">what was done, what was expected, and what actually happened</span>. It even points to the cause (case sensitivity), so the place to fix narrows to one.

- A good error report is not a trick that works only on AI. It is needed just the same when asking a human colleague for help.

---
layout: prism
heading: The Responsibility to Read and Check
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.87em;">

- Code written by AI is <span class="hl">code that looks plausible</span>. Ways to check: <span class="hl">run it</span> against the acceptance criteria; <span class="hl">give it odd input</span>; <span class="hl">ask for an explanation</span>; <span class="hl">have someone else use it</span>.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.76em;">

| Risk | What it is | What to do |
|---|---|---|
| Silently wrong | Runs without errors but the result is wrong (for example, score calculation) | Check the result by hand with input whose answer you know |
| Exposing secrets | Writing a password or access key into the code and publishing it | Do not put secrets in code or prompts |
| Inventing things | Using the name of a feature or outside code that does not exist | Do not install unfamiliar outside code as is |
| Code you do not understand | If you do not know why it works, you cannot fix it | Ask for explanations, and cut down the parts you cannot explain |
| Handling other people's data | Collecting or storing other people's personal data | Do not handle real personal data in the project |

</div>

- Learning and building: in this course's team project, handing the code to AI fits the purpose. In a <span class="hl">Python programming assignment</span>, it removes the chance to learn. The judgment depends on <span class="hl">what the assignment is trying to teach</span>.

</div>

---
layout: prism
heading: Table of Contents
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">How Software Gets Made</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Writing Code with AI</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Planning the Team Project</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Choosing a topic: start from a problem</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Cutting scope</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">The proposal, assessment, schedule</span></p>
  </div>

</div>

---
layout: prism
heading: The Goal of the Project
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">Take a concrete problem in some field (X) and try to solve it with AI tools.</span> What is assessed is not how impressive the result looks but <span class="hl">the ability to define problems and verify results</span>.

- Conditions to keep to:
  - Build it <span class="hl">within the free tier</span>. Results that can only be reproduced with a paid subscription are not accepted.
  - <span class="hl">Do not handle real personal data.</span>
  - <span class="hl">Disclose how you used AI.</span> Submit your process and verification record as well.

- What is fixed:
  - Teams have four members (formed in Week 9). The team project is worth 40 points.
  - The result is presented with slides, in <span class="hl">10 minutes</span>. Any video, such as a demonstration, is <span class="hl">about 2 minutes</span>.

---
layout: prism
heading: "Choosing a Topic: Start from a Problem"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A common mistake is <span class="hl">starting from a tool</span>: "let's make a chatbot", "let's do something with image generation".

- A good project <span class="hl">starts from a problem</span>: who, in what situation, is inconvenienced by what? Take out what you wrote for Think about it 1-3 in Week 1.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| Question | Poor example | Good example |
|---|---|---|
| **Whose** problem is it? | "People" | "First-year students in our department taking a class in English for the first time" |
| **When** does it arise? | "When studying" | "When trying to learn the week's English terms before class" |
| What do they do **now**? | "They just do it" | "They skim the table of terms and cannot recall the terms in class" |

</div>

- Choosing <span class="hl">a problem you have yourselves</span> is a good idea. You do not need to find users, and you can judge for yourselves whether it turned out well.

---
layout: prism
heading: Cutting Scope
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- The first idea is almost always <span class="hl">too big</span>. The standard is the <span class="hl">minimum viable product (MVP)</span>: the smallest thing that is useful.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| How to cut | At first | After cutting |
|---|---|---|
| Narrow the users | All university students | Students in our class |
| Keep one feature | Word list, quiz, pronunciation, review reminders, competing with friends | A quiz on the week's terms |
| Narrow the coverage | Every course | Weeks 3–7 of Introduction to AI Convergence |
| Let people do it | AI extracts the terms automatically | We copy the list of terms from the lecture notes ourselves |

</div>

- Note the last row. <span class="hl">Not everything has to be handed to AI.</span> Where a person is more accurate and faster, a person does it. Judging that is also part of AI convergence.

---
layout: prism
heading: "Exercise: Cutting an Idea Down"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- A team came up with this idea:

- <span class="hl">"An app in which AI analyzes a student's grades, study habits, and sleep hours to make a personalized study plan, sends reminders every day, and compares progress with friends"</span>

- Cut its scope so that it can be finished in a month. Write down the <span class="hl">users</span>, <span class="hl">one core feature</span>, and <span class="hl">two things you will not do</span>.

<div class="sub-item">

Take 4 minutes. The solution is on the next slide.

</div>

---
layout: prism
heading: "Solution: Cutting an Idea Down"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- One example:
  - <span class="hl">Users</span>: the four members of our team, two weeks before the midterm
  - <span class="hl">One core feature</span>: enter the exam coverage and the days remaining for each course, and get a table dividing what to study by date
  - <span class="hl">What we will not do</span>: collecting grades and sleep hours (real personal data, and could not be gathered in a month anyway); sending reminders and comparing with friends (for after the core feature is confirmed useful)

- The question to ask while cutting: <span class="hl">"is the core feature still useful without this?"</span> If so, cut it.

- Only after cutting does <span class="hl">a way to verify</span> come into view: check directly whether the four members feel the plan is one they could follow, and whether the workload the AI allotted is realistic.

</div>

---
layout: prism
heading: The Proposal
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.74em;">

| Item | What to write |
|---|---|
| 1. Project name | A name that tells at a glance what it is |
| 2. Problem | Whose problem, when it arises, what it is, and what people do now |
| 3. Solution | What you will build, in one or two sentences |
| 4. Core features | Three at most, numbered |
| 5. What you will not do | Two or three things left out of scope, with reasons |
| 6. The role of AI | Separately: what AI does inside the result, and in the process of making it |
| 7. Tools | Confirm that all are within the free tier |
| 8. Acceptance criteria | What must work for it to be done? |
| 9. **Verification method** | **How will you check** that the result works correctly and that what the AI produces is right? |
| 10. Roles and schedule | Who does what, and what is finished in which week |

</div>

- One A4 page. Item 9, the <span class="hl">verification method</span>, is the most important: check every quiz answer against the lecture notes; have three friends outside the team use it; check ten factual claims against the original.

</div>

---
layout: prism
heading: Assessment Criteria and Schedule
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start; font-size: 0.76em;">
<div>

| Criterion | The question |
|---|---|
| Problem definition | Is it concrete whose problem this is and what it is? Is the scope right? |
| It works | Does it actually work as the acceptance criteria say? |
| Verification | How did you check that the result is right? Are the errors found and the fixes recorded? |
| Transparency about AI use | Did you state which tools you used for what, and what you did yourselves? |
| Presentation | Does it convey the problem, the solution, and the limits clearly within the time given? |

</div>
<div>

| Week | What to do |
|:---:|---|
| 9 | Form teams |
| 10 | Settle the topic, **draft proposal** |
| 11 | Finalize the proposal, smallest working version |
| 12 | Add features, begin verification |
| 13 | **Project workshop** |
| 14–15 | **Presentations** (10 min per team) |

</div>
</div>

- <span class="hl">A presentation that states its limits honestly</span> is rated above one that hides them.

- Working as a team: divide the roles, but <span class="hl">everyone must be able to explain the whole</span>. Keep a record of conversations with AI. Save versions that work. Set team rules.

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

- A program is <span class="hl">a set of instructions without gaps</span>. The process is requirements → design → implementation → testing → deployment, repeated in small rounds.

- A web page is made of <span class="hl">HTML (structure), CSS (style), and JavaScript (behavior)</span>, and can fit in one file.

- What AI takes on is mainly <span class="hl">implementation</span>. Setting the requirements and checking the result remain with people.

- Write a <span class="hl">spec</span> with acceptance criteria. Build in <span class="hl">small steps</span>. Report errors as what you did, what you expected, what actually happened. <span class="hl">Run it, give it odd input, check by hand.</span>

- A project <span class="hl">starts from a problem</span>, is cut to the smallest thing that is useful, and its proposal centers on the <span class="hl">verification method</span>.

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 10 · Second session (Thu, 75 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Lab: A Web Page Made by Talking</p>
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

- Write a spec and have AI make <span class="hl">a single-file web page</span>.

- Add features <span class="hl">one at a time</span>, checking yourself at each step.

- Fix errors by reporting <span class="hl">what you did, what you expected, what actually happened</span>.

- Write a <span class="hl">draft proposal</span> for the team project. Work in pairs (Activity 4 in project teams). Your own laptop; Claude is recommended.

</div>
<div style="font-size: 0.82em;">

| Time | Activity |
|:---:|---|
| 5 min | Goals and demonstration |
| 10 min | 1. Writing the spec |
| 25 min | 2. Build, add, check |
| 10 min | 3. Trying to break it |
| 20 min | 4. Draft proposal for the team project |
| 5 min | Preparing the submission |

</div>
</div>

---
layout: prism
heading: Creating, Opening, and Sharing the Page
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- How to create and open the file:
  - <span class="hl">Copy all</span> of the code the AI gave you (use the copy button on the code box).
  - Paste into a plain text editor. Choose <span class="hl">Save as</span> with a name ending in `.html`, such as `quiz.html`. Set the file type to "All files".
  - Double-click the saved file to open it in a browser. After changing the code, save again and press <span class="hl">Reload</span>.

- Keep versions: when it reaches a working state, save a numbered copy such as `quiz-1.html`, `quiz-2.html`.

- You submit <span class="hl">a link to the web page</span>, not a file.
  - In Claude, the page you make opens right beside the conversation. Use the <span class="hl">share (publish) feature</span> of that page to create a link. Other tools have their own sharing feature.
  - Open the link in <span class="hl">a browser window where you are not logged in</span>, to check that it opens for other people too.

</div>

---
layout: prism
heading: "Activity 1: Writing the Spec (10 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Choose one. All use the lecture content of Weeks 3–9 as material.
  - <span class="hl">Term quiz</span>: see the Korean meaning and give the English term
  - <span class="hl">Flash cards</span>: clicking a card flips it to show the meaning
  - <span class="hl">True/false quiz</span>: see a statement about the lecture content and choose whether it is right or wrong

- Write the spec <span class="hl">on paper first</span>: purpose, users, features (three at most, numbered), screen, constraints, acceptance criteria.
  - Constraints: a single-file HTML page, no connection to outside services.

- Choose the questions or words <span class="hl">directly from the lecture notes</span> and prepare at least five. Do not have the AI make them up.

---
layout: prism
heading: "Activity 2: Build, Add, Check (25 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- The <span class="hl">first request</span> contains <span class="hl">one feature only</span>, along with the purpose, users, and constraints from the spec.
  - "I want to make a quiz page that first-year AI majors use to memorize lecture terms. Make it as a single-file HTML page with no connection to outside services. For now make only this: show one Korean meaning, and when I type the English term and press 'Check', tell me whether it is right or wrong. Use these five items."

- Save it, open it, and <span class="hl">go through the acceptance criteria yourself</span>.

- If it works, save a numbered copy and ask for the next feature: <span class="hl">"add the following feature to the current code"</span>. Each time, check again that the earlier features still work.

- If a problem arises, report three things: what you did / what you expected / what actually happened.

- Polish the look last. Record each step: what was requested, how it was checked, result, how any problem was fixed.

</div>

---
layout: prism
heading: "Activity 3: Trying to Break It (10 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- The person who made a thing uses it only in the ways that work. This time use it <span class="hl">trying to make it fail</span>.
  - Press Check with nothing entered.
  - Enter the right answer <span class="hl">in capital letters</span>, or <span class="hl">with spaces before and after</span>.
  - Enter a very long text. After finishing the last item, press once more.
  - Open it on a phone (if you can send the file over).

- Pick <span class="hl">one</span> of the problems you found, report it to the AI, and fix it.

- <span class="hl">Swap seats</span> with the pair next to you and use each other's pages. Do they find a problem you missed?

- Ask the AI, "Explain to a beginner what this code does." Pick one part you do not understand and ask again.

<div class="sub-item">

Do not put passwords or personal data in code or prompts. If the AI suggests code that connects to an outside service, do not accept it.

</div>

</div>

---
layout: prism
heading: "Activity 4: Draft Proposal (20 min)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Meet in <span class="hl">project teams</span> and write a draft proposal using Tuesday's form.
  - Each member states one problem: the one from Think about it 1-3 in Week 1, or a new one. (5 min)
  - Choose one and answer <span class="hl">the three questions</span>: whose problem is it, when does it arise, what do they do now? (5 min)
  - <span class="hl">Cut the scope.</span> At most three core features and at least two things you will not do. (5 min)
  - Write the <span class="hl">verification method</span>: how will you check that the result is right? (5 min)
  - Fill in the remaining items. Blanks are fine; you will revise and finalize it by next week.

<div class="sub-item">

Do not ask the AI to pick your topic. Use it as a <b>reviewer</b>: "In the draft proposal below, point out with three questions where the scope is too large and where the verification method has gaps."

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

- <span class="hl">A link to the web page you made</span>, one per pair, in this week's submission box on the LMS.

- <span class="hl">Process record</span>, one per pair, at most one A4 page:
  - The spec, the step-by-step record, the problems found in Activity 3 and how they were fixed
  - AI use statement: tool, purpose, what I did, errors found

- <span class="hl">Draft proposal for the team project</span>, one per project team.

- Looking back:
  - What took the most time: waiting for the code, deciding what you wanted, or checking?
  - What would have happened if you had asked for everything at once?
  - After hearing the AI's explanation, is there a part of the code you now feel you could change yourself?

</div>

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

- This week: AI takes on <span class="hl">implementation</span>; people <span class="hl">set the requirements and check the result</span>. A spec, small steps, good error reports. The team project starts from a problem and centers on verification.

- In the lab you made a working web page by talking, tried to break it, and drafted your team's proposal.

- <span class="hl">Next week (W11)</span>: Open models and the ecosystem
  - Session A: open and closed models, model hubs and model cards, size, cost, and leaderboards
  - Session B: trying open models
  - Team project: <span class="hl">finalize the proposal</span> and build the smallest working version

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
