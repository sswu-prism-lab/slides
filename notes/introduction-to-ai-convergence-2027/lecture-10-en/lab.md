# Lab · A Web Page Made by Talking

> 🌐 [한국어판](../lecture-10/lab)

This is the guide for Session B (Thu, 75 min). You describe something in words to a conversational AI and get a web page that actually works. You do not write code yourself, but you have to use everything from Tuesday: **writing a spec, taking small steps, feeding errors back, and checking**. In the second half of the lab you write a draft proposal for the team project.

## Goals

- Write a spec and have AI make **a single-file web page**.
- Add features **one at a time**, checking yourself at each step.
- Fix errors by reporting **what you did, what you expected, and what actually happened**.
- Write a **draft proposal** for the team project.

## What you need

- Your own laptop
- A conversational AI tool. Claude is recommended.
- A plain text editor and a web browser
- Work in pairs. Activity 4 is done in project teams.

## Schedule

| Time | Activity |
| :---: | --- |
| 5 min | Goals and demonstration |
| 10 min | Activity 1: writing the spec |
| 25 min | Activity 2: build, add, check |
| 10 min | Activity 3: trying to break it |
| 20 min | Activity 4: draft proposal for the team project |
| 5 min | Preparing the submission |

## How to create and open the file

1. **Copy all** of the code the AI gave you. Using the copy button on the code box copies it without missing anything.
2. Open a plain text editor and paste.
3. Choose **Save as** and give the file a name ending in `.html`, such as `quiz.html`. Set the file type to "All files".
4. Double-click the saved file to open it in a browser.
5. After changing the code, save again and press **Reload** in the browser.

::: tip Keep versions
When it reaches a working state, save a numbered copy such as `quiz-1.html`, `quiz-2.html`. If the next step breaks it, you can go back.
:::

## How to share it as a link

You submit **a link to the web page**, not a file.

- In Claude, the page you make opens right beside the conversation. Use the **share (publish) feature** of that page to create a link.
- If you use another tool, use that tool's sharing feature. Its name and place differ by tool and may change.
- After creating the link, open it in **a browser window where you are not logged in**, to check that it opens for other people too.

## Activity 1: writing the spec (10 min)

1. Choose one of the following. All use the lecture content of Weeks 3–9 as material.
   - **Term quiz**: see the Korean meaning and give the English term
   - **Flash cards**: clicking a card flips it to show the meaning
   - **True/false quiz**: see a statement about the lecture content and choose whether it is right or wrong
2. Write the spec **on paper first**, following the table in Section 2.3 from Tuesday.

| Item | Our pair's content |
| --- | --- |
| Purpose | |
| Users | |
| Features (three at most, numbered) | |
| Screen | |
| Constraints | A single-file HTML page. No connection to outside services. |
| Acceptance criteria | |

3. Choose the questions or words **directly from the lecture notes** and prepare at least five. Do not have the AI make them up.

## Activity 2: build, add, check (25 min)

1. The **first request** contains **one feature only**. Along with the purpose, users, and constraints from the spec, ask for feature ① alone.
   - Example: "I want to make a quiz page that first-year AI majors use to memorize lecture terms. Make it as a single-file HTML page with no connection to outside services. For now make only this: show one Korean meaning, and when I type the English term and press 'Check', tell me whether it is right or wrong. Use these five items. [list of items]"
2. Save it as a file, open it, and **go through the acceptance criteria yourself.**
3. If it works, save a numbered copy and ask for feature ②. Say **"add the following feature to the current code"**.
4. Each time you add a feature, check again that **the earlier features still work**.
5. If a problem arises, report three things.
   - What you did / what you expected / what actually happened (copy any error message exactly)
6. Polish the look last. As you saw in Tuesday's playground, color and size are a job for CSS.

Record each step in the table.

| Order | What was requested | How it was checked | Result | If there was a problem, how it was fixed |
| :---: | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Activity 3: trying to break it (10 min)

The person who made a thing uses it only in the ways that work. This time use it **trying to make it fail**.

1. Try the following in turn and write down what happens.
   - Press Check with nothing entered.
   - Enter the right answer **in capital letters**, or **with spaces before and after**.
   - Enter a very long text.
   - After finishing the last item, press once more.
   - Open it on a phone (if you can send the file over).
2. Pick **one** of the problems you found, report it to the AI, and fix it.
3. **Swap seats** with the pair next to you and use each other's pages. Do they find a problem you missed?
4. Ask the AI, "Explain to a beginner what this code does." Pick one part of the explanation you do not understand and ask again.

::: warning Caution
- Do not put passwords or personal data in code or prompts.
- If the AI suggests code that connects to an outside service, do not accept it. The constraint for this lab is "one file, no connections".
:::

## Activity 4: draft proposal for the team project (20 min)

Meet in project teams and write a draft proposal using the form in [Section 3.4](./project) from Tuesday.

1. Each member states one problem: the one written for Think about it 1-3 in Week 1, or a new one. (5 min)
2. Choose one of them and answer **the three questions**: whose problem is it, when does it arise, what do they do now? (5 min)
3. **Cut the scope.** Write at most three core features and at least two things you will not do. (5 min)
4. Write the **verification method**: how will you check that the result is right? (5 min)
5. Fill in the remaining items of the proposal. Blanks are fine; you will revise and finalize it by next week. (if time remains)

::: tip If you use AI in planning
Do not ask the AI to pick your topic. Use it as a **reviewer** instead: "In the draft proposal below, point out with three questions where the scope is too large and where the verification method has gaps." That is a "question that supports learning" from Week 2.
:::

## What to submit

1. **A link to the web page you made**, one per pair. Submit it in this week's submission box on the LMS.
2. **Process record**, one per pair, at most one A4 page
   - The spec (the table from Activity 1)
   - The step-by-step record (the table from Activity 2)
   - The problems found in Activity 3 and how they were fixed
   - AI use statement: tool, purpose, what I did, errors found
3. **Draft proposal for the team project**, one per project team

## Looking back

- What took the most time: waiting for the code to be produced, deciding what you wanted, or checking?
- What would have happened if you had asked for everything at once instead of adding features one at a time?
- After hearing the AI's explanation, is there a part of the code you now feel you could change yourself?
