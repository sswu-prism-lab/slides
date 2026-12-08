# Lab · Agents and Automation

> 🌐 [한국어판](../lecture-12/lab)

This is the guide for Session B (Thu, 75 min). The AI you have used so far answered what it was asked. An **agent**, given a goal, carries out several steps by itself. In this lab you see how an agent works and design a workflow yourself, deciding **where it can go wrong and where a person must check**.

## Goals

- Explain the structure of an agent (**language model + tools + loop**).
- Watch an agent at work and read off what it did at each step.
- Design **a workflow for one job as a flowchart**.
- Mark on the flowchart **the points where it can fail** and **the points where a person checks**.

## What you need

- **The tool to try**: within a free tier, a conversational AI that **works in several steps while using tools**, such as web search and reading and creating files. Claude and similar tools are recommended. What a free tier includes changes often, so it is checked again just before class; if it does not work, Activity 1 is run as **a demonstration by the instructor**.
- **The scope allowed**
  - What it may read: the lecture notes of this course (save the pages of Weeks 3–7 with the `PDF` button and upload them)
  - What it may do: read the uploaded material, search the web, make a table or a file
  - What it does not do: **connect personal accounts** such as mail, calendar, or storage; receive personal data; or take **actions that cannot be undone**, such as paying or sending
- Your own laptop, paper and pen (for drawing the flowchart)
- PDF files of the lecture notes for Weeks 3–7
- Work in pairs. Activity 4 is done in project teams.

## Schedule

| Time | Activity |
| :---: | --- |
| 10 min | Goals, the structure of an agent |
| 15 min | Activity 1: watching an agent at work |
| 20 min | Activity 2: designing a workflow |
| 10 min | Activity 3: marking failure points and checkpoints |
| 15 min | Activity 4: where can our project go wrong? |
| 5 min | Preparing the submission |

## The structure of an agent

| Element | What it does | In terms of a person |
| --- | --- | --- |
| **Language model** | Decides what to do next | The head |
| **Tools** | Searching, reading and writing files, calculating, running code | Hands and implements |
| **Loop** | Plan → act → check the result → plan again | The order of work |

- The order in which an agent works
  1. It receives a goal.
  2. It decides what to do next. ("I should search first.")
  3. It uses a tool. (It searches.)
  4. It reads the result. As we saw in Week 9, the result **goes into the context window.**
  5. It judges whether the goal has been reached. If not, it goes back to 2.
- "Once wrong, everything after is wrong" from Week 9 shows up more strongly here, because a wrong result from an earlier step becomes the basis for the next.

## Activity 1: watching an agent at work (15 min)

Try it yourself, within the scope written under "What you need". If you run out of free usage, work together on your partner's account or watch the instructor's demonstration.

1. Give it a task such as the following.
   - "From the lecture notes of Weeks 3–7, find every event that has a year, and make a table of them in order of year."
2. Record **what the agent does at each step**.

| Step | What the agent did | Tool used | Result |
| :---: | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

3. Look at the following.
   - How many steps did it take in all?
   - Is there a place where it **changed direction** along the way? Why?
   - Is there a place where it **asked a person**?
4. Check the final result against the lecture notes. Are any events missing or any years wrong?

## Activity 2: designing a workflow (20 min)

Choose one job to hand to an agent, and draw its flow **as a flowchart on paper**.

1. Choose one of the following.
   - Each week when the lecture notes are posted, make a quiz from the table of terms and send it to teammates
   - Research for a group assignment: given a topic, find material, summarize it, and make a list of sources
   - Preparing a club event: gather candidate dates, look into venues, and draft an announcement
2. Break the job into **five to eight steps**. For each step write the following.

| Step | What is done | Tool needed | Input | Output |
| :---: | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |

3. Draw steps as boxes and the order as arrows. Draw a diamond where the flow branches on a condition.
4. Write down the **permissions** you will give the agent, separately: what it may read, what it may write, what it may send.

::: tip Least privilege
This is the first principle of Section 3.5 from Tuesday. Do not grant a permission "just in case it is needed". A step that only needs to read gets read permission only.
:::

## Activity 3: marking failure points and checkpoints (10 min)

Mark two things in two colors on the flowchart from Activity 2.

1. Mark **the points where it can fail**. Ask of each step:
   - Can a wrong result come out of this step? (Hallucination, misreading, omission)
   - Does a wrong result **pass straight on to the next step?**
   - Does this step read text from outside (web pages, emails)? Could instructions be hidden in it?
2. Mark **the points where a person checks**, using the criteria of Section 3.3 from Tuesday.
   - **Before** an irreversible action (sending, deleting, paying)
   - **After** a step where a mistake would do great harm
3. For each checkpoint write one line on **what is checked and how**. "Check it" is not enough.
   - Example: "Before sending the quiz, check the five answers against the table of terms in the lecture notes."
4. Swap flowcharts with the pair next to you. Find one failure point they missed.

::: warning Too many checkpoints
Putting a check at every step amounts to a person doing it all, and checking becomes a formality. As we saw on Tuesday, checking means something **only when there is time for it**. Choose the two or three places where it is really needed.
:::

## Activity 4: where can our project go wrong? (15 min)

Meet in project teams and apply the same analysis to your own result.

1. Write down **the part AI is in charge of** in your result.
2. Write down **three ways** that part can go wrong.
3. Write down **who is put in a difficult position, and how**, if it does.
4. For each, write down **the check you have put in (or will put in)**.
5. Put this into the **"limits" part** of your presentation.

| Part AI is in charge of | How it can go wrong | Who is affected | Our check |
| --- | --- | --- | --- |
| | | | |

## What to submit

1. **Workflow design** (flowchart with failure points and checkpoints marked), one per pair. A photo of a drawing on paper is fine.
2. **Table of steps and list of permissions**, one per pair
3. **Project limits table**, one per project team
4. **AI use statement**: tool, purpose, what I did, errors found

## Looking back

- At which step was the agent most likely to go wrong?
- What did you weigh most when deciding where to put the checkpoints?
- Is it better to hand this job to an agent or to do it yourself? What does that depend on?
