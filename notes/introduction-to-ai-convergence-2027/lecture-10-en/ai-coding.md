# 2. Writing Code with AI

> 🌐 [한국어판](../lecture-10/ai-coding)

During training, a large language model read vast amounts of code along with text written by people. So it can "continue" code too. This section covers how to hand code over to AI, and what remains for people to do after handing it over.

## 2.1 Three forms of AI coding assistant

| Form | What it does | The person's role | Analogy |
| --- | --- | --- | --- |
| **Autocomplete** | Suggests the next few lines while you are writing code | Write the code yourself and decide whether to accept suggestions | A colleague beside you who supplies the next phrase |
| **Chat** | Writes code from a description, or explains and fixes code | Ask, then move the code over and run it | A senior who answers when asked |
| **Agent** | Takes a goal and, by itself, repeatedly creates files, runs them, and fixes errors | Set the goal and the limits, and review the result | A contractor you hand the job to and get a report from |

- Going down the table, the AI takes on more, and the person moves **from writing to deciding and checking**.
- This week's lab uses the middle form, **chat**. Agents are covered in the Week 12 lab.
- From around 2025, the term **vibe coding** came into wide use for building things by describing them in words while hardly reading the code. It is powerful for making prototypes quickly, but the risks we look at below grow with it.

## 2.2 What changed and what did not

| Stage | When working with AI |
| --- | --- |
| Requirements | **Still a job for people.** AI cannot decide for you what to build |
| Design | AI can offer several options. **A person chooses** |
| Implementation | **AI can take on most of it** |
| Testing | AI can help, but "is this what was intended?" can only be judged by **someone who knows the intention** |
| Deployment | Tools help. Whether it is fit to release is **a person's responsibility** |

- What shrank is **the time spent writing code by hand**.
- What grew is the share of **saying exactly what you want** and **checking that the result is right**.
- This is the third ability of AI convergence from Week 1: "the ability to define problems and verify results".

## 2.3 The spec: saying exactly what you want

As we learned in Week 9, a prompt is the beginning of the text the model will continue. If the request is vague, the model fills the gaps with **the most common shape**. To get what you want, you have to reduce the gaps. A document written that way is a **specification**, or spec.

| Item | What to write | Example (English vocabulary) |
| --- | --- | --- |
| Purpose | Why are you making it? | "To memorize the English terms from this week's lecture" |
| Users | Who uses it? | "Me and my teammates, in a phone browser" |
| Features | What must it be able to do? (a numbered list) | "① enter a word and its meaning ② see the list ③ a quiz that hides the meaning" |
| Screen | What is where? | "Two input boxes and an add button at the top, the list below" |
| Constraints | What must be kept to, what must not be used | "A single-file HTML page. No connection to outside services" |
| **Acceptance criteria** | What must work for it to be done? | "I can enter five words and take the quiz through to the end" |

- The last item, **acceptance criteria**, matters especially. Without it there is no way to check "whether it is done".

## 2.4 Small steps, checked one at a time

- Asking for every feature at once causes two problems.
  - When something is wrong, it is hard to find **where**.
  - As we saw in Week 9, the longer the continuation, the more an early mistake spreads to what follows.
- So start with **the smallest thing that works** and add features **one at a time**.

| Order | Request | What to check |
| :---: | --- | --- |
| 1 | A page where an entered word and meaning appear in a list below | Does what I entered show in the list? |
| 2 | A button that deletes a word from the list | Is only the one I pressed deleted? |
| 3 | A quiz that hides the meaning | Does it tell right from wrong answers properly? |
| 4 | Polishing colors and font sizes | Does it look fine on a phone too? |

- Move to the next step only **after** the current one has been checked. It is common for something that worked to break after the next request, so check the earlier steps again too.
- **Save a separate copy** of each version that works. You need somewhere to go back to when things break.

## 2.5 Feeding errors back

Code does not come out perfect the first time. The process of fixing it is **debugging**.

- When asking the AI to fix something, tell it three things.
  1. **What you did**: "I typed a word and pressed the add button."
  2. **What you expected**: "The word should appear in the list."
  3. **What actually happened**: "Nothing happened." If there is an error message, **copy it exactly** and paste it.

::: info ✏️ Think about it 10-2 (3 min)
Which of the following two requests gets the problem fixed faster? Explain why using the principle from Week 9.

- (a) "It doesn't work. Fix it."
- (b) "In the quiz I typed the right answer but it says 'Wrong'. The answer is 'neuron' and I typed 'Neuron' with a capital letter. Make it ignore the difference between capital and small letters."
:::

::: details Solution
**(b).**

- The model decides the next token from **the text in its context window** alone. (a) contains no information about what does not work. The model can only guess the most common problem and fix that, and if the guess is wrong it touches something that was fine.
- (b) contains all of **what was done, what was expected, and what actually happened**. It even points to the cause (case sensitivity), so the place to fix narrows to one.
- A good error report is not a trick that works only on AI. It is needed just the same when asking a human colleague for help.
:::

## 2.6 The responsibility to read and check

Code written by AI is **code that looks plausible**. As we saw in Week 9, the model outputs high-probability tokens and does not check whether the code works.

- Ways to check
  - **Run it.** Go through the acceptance criteria yourself. This is the most basic check.
  - **Give it odd input.** Leave a box empty, enter very long text, enter the same word twice, enter letters where a number is expected.
  - **Ask for an explanation.** "Explain line by line what this code does." If the explanation and the actual behavior differ, something is wrong somewhere.
  - **Have someone else use it.** The person who made it unknowingly uses it only in the ways that work.

| Risk | What it is | What to do |
| --- | --- | --- |
| Silently wrong | Runs without errors but the result is wrong (for example, score calculation) | Check the result by hand with input whose answer you know |
| Exposing secrets | Writing a password or access key into the code and publishing it | Do not put secrets in code or prompts |
| Inventing things | Using the name of a feature or outside code that does not exist | Do not install unfamiliar outside code as is |
| Code you do not understand | If you do not know why it works, you cannot fix it | Ask for explanations, and cut down the parts you cannot explain |
| Handling other people's data | Collecting or storing other people's personal data | Do not handle real personal data in the project |

## 2.7 Learning and building

- Recall the distinction from Week 2. Using AI as a **substitute** is reasonable when the purpose of the task is not learning.
- In **this course's team project**, the purpose is to define a problem, build a solution with AI, and verify it. Handing the code to AI fits that purpose.
- In **an assignment for the Python programming course**, the purpose is to learn to write code. Handing the code to AI there removes the chance to learn.
- The same tool and the same action call for a different judgment depending on **what the assignment is trying to teach**.
- And people who can read and write code themselves use AI far better, because they know what to ask for and whether what they got is right.

## Summary

- AI coding assistants come in three forms: **autocomplete, chat, and agent**. The further along, the more the person moves to deciding and checking.
- What AI takes on is mainly **implementation**. Setting the requirements and checking the result remain with people.
- A **spec** states the purpose, users, features, screen, constraints, and **acceptance criteria**.
- Build and check in **small steps**, one at a time. Save versions that work.
- When reporting an error, state **what you did, what you expected, and what actually happened**.
- Code written by AI is only plausible code. **Run it, give it odd input, and check the results by hand.**

Next: [3. Planning the team project](./project)
