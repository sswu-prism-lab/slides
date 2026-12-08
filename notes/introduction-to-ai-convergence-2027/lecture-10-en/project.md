# 3. Planning the Team Project

> 🌐 [한국어판](../lecture-10/project)

The team project starts this week. This section covers how to decide what to build, how to cut it down to a size you can finish in a month, and how to put it on a one-page proposal.

## 3.1 The goal of the project

- The team project is hands-on practice of the **AI convergence** from Week 1: **take a concrete problem in some field (X) and try to solve it with AI tools.**
- What is assessed is not how impressive the result looks. It is the third ability from Week 1: **the ability to define problems and verify results**.
- Conditions to keep to
  - Build it **within the free tier**. Results that can only be reproduced with a paid subscription are not accepted.
  - **Do not handle real personal data.**
  - **Disclose how you used AI.** Submit your process and verification record as well.

- What is fixed
  - Teams have **four members**. (Formed in Week 9)
  - The result is **presented with slides**. The presentation is **10 minutes**.
  - Prepare any **video, such as a demonstration, at about 2 minutes**.
  - Assessment follows [Section 3.5](#_3-5-assessment-criteria) and the schedule follows [Section 3.6](#_3-6-schedule). The team project is worth 40 points.

## 3.2 Choosing a topic: start from a problem

- A common mistake is **starting from a tool**: "let's make a chatbot", "let's do something with image generation".
- A good project **starts from a problem**: "who, in what situation, is inconvenienced by what?"
- Take out what you wrote for Think about it 1-3 in Week 1. You wrote down a problem in a field X that AI might help with.

Three questions for finding a good problem:

| Question | Poor example | Good example |
| --- | --- | --- |
| **Whose** problem is it? | "People" | "First-year students in our department taking a class in English for the first time" |
| **When** does it arise? | "When studying" | "When trying to learn the week's English terms before class" |
| What do they do **now**? | "They just do it" | "They skim the table of terms and cannot recall the terms in class" |

- If you can answer the three questions concretely, what to build is almost settled.
- Choosing **a problem you have yourselves** is a good idea. You do not need to find users, and you can judge for yourselves whether it turned out well.

## 3.3 Cutting scope

- The first idea is almost always **too big.** It has to be cut down to something three or four people can finish in a month with free tools.
- The standard is the **minimum viable product (MVP)**: **the smallest thing that is useful.**

| How to cut | At first | After cutting |
| --- | --- | --- |
| Narrow the users | All university students | Students in our class |
| Keep one feature | Word list, quiz, pronunciation, review reminders, competing with friends | A quiz on the week's terms |
| Narrow the coverage | Every course | Weeks 3–7 of Introduction to AI Convergence |
| Let people do it | AI extracts the terms automatically | We copy the list of terms from the lecture notes ourselves |

- Note the last row. **Not everything has to be handed to AI.** Where a person is more accurate and faster, a person does it. Judging that is also part of AI convergence.

::: info ✏️ Think about it 10-3 (4 min)
A team came up with the idea below. Cut its scope so that it can be finished in a month. Write down the users, one core feature, and two things you will not do.

> "An app in which AI analyzes a student's grades, study habits, and sleep hours to make a personalized study plan, sends reminders every day, and compares progress with friends"
:::

::: details Solution
One example:

- **Users**: the four members of our team, two weeks before the midterm
- **One core feature**: enter the exam coverage and the days remaining for each course, and get a table dividing what to study by date
- **What we will not do**
  - Collecting grades and sleep hours. They are **real personal data**, and could not be gathered in a month anyway
  - Sending reminders and comparing with friends. Those are for after we have confirmed that the core feature is useful

The question to ask while cutting is "is the core feature still useful without this?" If so, cut it.

And only after cutting does **a way to verify** come into view. You can check directly whether the four team members feel the plan is one they could actually follow, and whether the workload the AI allotted is realistic.
:::

## 3.4 The proposal

The proposal is one A4 page. It is the spec of Section 2 with a **verification method** and **roles and schedule** added.

| Item | What to write |
| --- | --- |
| 1. Project name | A name that tells at a glance what it is |
| 2. Problem | Whose problem, when it arises, what it is, and what people do now (the three questions of Section 3.2) |
| 3. Solution | What you will build, in one or two sentences |
| 4. Core features | Three at most, numbered |
| 5. What you will not do | Two or three things left out of scope, with reasons |
| 6. The role of AI | Separately: what AI does inside the result, and what AI does in the process of making it |
| 7. Tools | Confirm that all are within the free tier |
| 8. Acceptance criteria | What must work for it to be done? |
| 9. **Verification method** | **How will you check** that the result works correctly and that what the AI produces is right? |
| 10. Roles and schedule | Who does what, and what is finished in which week |

- Item 9, the **verification method**, is the most important item in this course's project. For example:
  - Check every quiz answer against the lecture notes.
  - Have three friends outside the team use it and record where they got stuck.
  - Pick ten factual claims from an AI-written summary and check them against the original.

## 3.5 Assessment criteria

| Criterion | The question |
| --- | --- |
| Problem definition | Is it concrete whose problem this is and what it is? Is the scope right? |
| It works | Does it actually work as the acceptance criteria say? |
| Verification | How did you check that the result is right? Are the errors found and the fixes recorded? |
| Transparency about AI use | Did you state which tools you used for what, and what you did yourselves? |
| Presentation | Does it convey the problem, the solution, and the limits clearly within the time given? |

- **A presentation that states its limits honestly** is rated above one that hides them.

## 3.6 Schedule

| Week | What to do |
| :---: | --- |
| 9 | Form teams |
| 10 | Settle the topic, **draft proposal** (written in Thursday's lab) |
| 11 | Finalize the proposal, build the smallest working version |
| 12 | Add features, begin verification |
| 13 | **Project workshop**: check-in, debugging, how to share, presentation prep |
| 14–15 | **Presentations** (10 minutes per team, with slides) |

## 3.7 Working as a team

- **Divide the roles, but everyone must be able to explain the whole.** At the presentation, any member should be able to answer.
- **Keep a record of conversations.** Write down the conversations with AI, what was fixed, and the errors found in a document the whole team can see. That becomes your process record as it is.
- **Save versions that work.** Keep dated copies of files.
- **Set team rules.** Confirm again, for your team, the generated-image rules from the Week 7 lab and the AI use rules from Week 2.

## Summary

- The project is to **take a concrete problem in some field and try to solve it with AI tools**. Assessment centers on problem definition and verification.
- A topic starts **from a problem**, not a tool: whose problem, when it arises, what people do now.
- Cut the scope to **the smallest thing that is useful**. What a person does better, a person does.
- The **proposal** is one page, and its core is the **verification method**.

Next: [Lab: a web page made by talking](./lab)
