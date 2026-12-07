# Lab · Prompt Design in Depth

> 🌐 [한국어판](../lecture-9/lab)

This is the guide for Session B (Thu, 90 min). In Week 2 you learned the four elements of a good question (context, goal, format, constraints). This time, building on the principle from Tuesday, you practice **designing, comparing, and revising** prompts.

## Goals

- Design a prompt as "the beginning of the text the model will continue".
- Try four techniques: **role, examples, step decomposition, output format**.
- Compare two prompts that differ in **only one thing**.
- Revise three times, recording what you changed and why.

## What you need

::: warning To be confirmed
The names of the conversational AI tool and its backup will be decided and added just before the semester.
:::

- A conversational AI tool (one main tool, one backup)
- This week's lecture notes
- Work in pairs.

## Schedule

| Time | Activity |
| :---: | --- |
| 10 min | Goals and demonstration |
| 25 min | Activity 1: trying the four techniques |
| 15 min | Activity 2: changing one thing and comparing |
| 25 min | Activity 3: revising three times |
| 10 min | Sharing results |
| 5 min | Preparing the submission |

## Four techniques that follow from the principle

| Technique | What you do | Why it works (Tuesday's lecture) |
| --- | --- | --- |
| **Give a role** | Set who is answering, as in "You are a teaching assistant for first-year students" | Text written by a person in that role becomes the natural continuation |
| **Show examples** | Give one or two examples of the input and output you want first | The model continues the **shape** of the text before it. Examples are more exact than descriptions |
| **Break into steps** | Fix the order, as in "first do ..., then do ..." | The model writes one token at a time. Having it write out the intermediate steps makes them context for the next tokens |
| **Fix the output format** | Specify a table, a list, a length, or item names | With the format fixed, the range of text that can follow narrows |

- These techniques are not magic words. They all follow from one principle: "the model continues the text before it".

## Activity 1: trying the four techniques (25 min)

Keep the task fixed: **"write an explanation of this week's 'attention' for a high-school student."**

1. Enter the **baseline prompt** and save the answer.
   - "Explain attention."
2. Enter each of the four prompts below in a **new conversation** and save the answers. Each adds one technique to the baseline.
   - **Role**: "You are a high-school computer science teacher. Explain attention."
   - **Example**: "Explain attention in the same way as the example below. Example: [Convolution] Moving a small magnifying glass over a photo one step at a time, looking for the same pattern. Analogy: scanning a spot-the-difference picture one area at a time."
   - **Steps**: "Explain attention. First state in one sentence the problem it solves, then show it with one example sentence, and finally summarize it in one sentence."
   - **Format**: "Explain attention. Use at most three sentences and no formulas, and write three key words on the last line."
3. Put the five answers side by side and fill in the table.

| Prompt | Length | Would a high-school student understand it? | Does it agree with the lecture notes? | What stands out |
| --- | --- | --- | --- | --- |
| Baseline | | | | |
| Role | | | | |
| Example | | | | |
| Steps | | | | |
| Format | | | | |

4. Which technique changed the answer the most? Discuss with your partner.

## Activity 2: changing one thing and comparing (15 min)

If you change several places at once when revising a prompt, you cannot tell what had the effect.

1. Choose the prompt that worked best in Activity 1. Call it **A**.
2. Make **B** by changing **exactly one place** in A. For example: change only the role, add one more example, change only the length limit.
3. Run A and B **twice each, in new conversations** (four runs in total).
4. Check the following.
   - How different are the two answers from running A twice? (This difference comes from the **temperature** you learned about on Tuesday.)
   - Is the difference between A and B **larger** than the difference between two runs of the same prompt?

::: tip Why run each twice?
The same prompt gives a different answer each time it is run. Comparing single runs, you cannot tell whether the answer changed because the prompt changed or by chance. It is the same problem as "the accidental wobble of the training data" in Week 6.
:::

## Activity 3: revising three times (25 min)

1. Choose one of the tasks below.
   - Make **five review quiz questions** on the content of one week from Weeks 3–7
   - Turn one section of this week's lecture notes into **a one-page summary for a presentation**
   - Lay out **three team project ideas in a table** (problem, users, AI capability needed)
2. Write a first prompt and run it. (Round 1)
3. Write down exactly **one thing you are not satisfied with** in the result. Not "it's not good", but something like "all the questions test memorization".
4. Change the prompt to fix that point and run it again. (Round 2)
5. Repeat once more. (Round 3)
6. Check the final result against the lecture notes for **factual errors**.

| Round | What changed in the prompt | Why | How the result changed |
| :---: | --- | --- | --- |
| 1 | (the first prompt) | | |
| 2 | | | |
| 3 | | | |

::: warning Caution
A well-written prompt does not make hallucinations go away. A prompt changes the **format and direction** of an answer; it does not make the model know facts it does not know. Facts still have to be checked against the lecture notes and outside material.
:::

## What to submit

One submission per pair, at most one A4 page.

1. **The comparison table from Activity 1**
2. **Prompt revision log**: the three rounds from Activity 3
3. **The full text of the final prompt** and the errors found in its result (if none, write "none" and say what you checked it against)
4. **AI use statement**: tool, purpose, what I did, errors found

## Looking back

- Which of the four techniques do you expect to use most often from now on?
- What improved when you revised the prompt, and what did not improve however you revised it?
- Which do you think matters more: the ability to write a good prompt, or the ability to judge whether an answer is right?
