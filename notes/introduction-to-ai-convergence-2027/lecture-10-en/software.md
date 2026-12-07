# 1. How Software Gets Made

> 🌐 [한국어판](../lecture-10/software)

Before telling an AI "make me an app", you need to know what process people go through when they make software, because what the AI takes over is one part of that process. The rest is still ours to do.

## 1.1 What is a program?

- A **program** is a set of instructions that says, in order, what a computer should do. As in Turing's idea from Week 3, there is one machine and **the program decides what it does.**
- A computer does only what is written. It does not fill in what you did not say, and if you write it wrong it does it wrong.
- So the essence of making a program is not typing but **deciding, without gaps, what has to be done**.

## 1.2 The process

| Stage | The question | What comes out |
| :---: | --- | --- |
| 1. **Requirements** | Who uses it, and to do what? | A list of what it must do |
| 2. **Design** | What do the screens look like, and how is information stored? | Screen sketches, structure |
| 3. **Implementation** | How is the design written as code? | Code |
| 4. **Testing** | Does it work as the requirements say? | A record of checks, the **bugs** found |
| 5. **Deployment** | How do others get to use it? | The released result |

- In practice you do not go straight through once. You **make something small, try it, and fix it, over and over.**
- **Implementation**, the writing of code, is one of five stages.

::: tip The most expensive mistakes come early
When building a house, picking the wrong wallpaper color means repapering. Getting the number of rooms wrong means knocking down walls. Software is the same. A typo in the code is fixed quickly, but **getting the requirements wrong** produces a wrong thing that works well. The faster AI writes code, the faster the wrong thing gets built too.
:::

::: info ✏️ Think about it 10-1 (4 min)
A friend asks you, "Make me an English vocabulary app." Write down five things you **need to ask** your friend before building it.
:::

::: details Solution
For example (there is no fixed answer):

1. **Where do the words come from?** Typed in by the user, or already included?
2. **What is shown?** The meaning only, or example sentences and pronunciation too?
3. **How is it checked whether a word was learned?** Is there a quiz? In what form?
4. **Must the words still be there after closing and reopening?**
5. **Where is it used?** On a phone or a computer?

The phrase "vocabulary app" settles none of these. A person you ask will ask back, but an AI often **fills the gaps plausibly without asking** and just builds it. The "fills in rather than saying it does not know" that we saw in Week 2 happens in code as well. That is why setting the requirements is our job.
:::

## 1.3 The three ingredients of a web page

In this week's lab you make a **web page**. A web page needs no installation and shows up as soon as you open one file in a browser, which makes it a good first thing to build.

A web page is made of three languages.

| Ingredient | Its job | In terms of a house |
| --- | --- | --- |
| **HTML** | **Structure**: what is there (headings, paragraphs, buttons, input boxes) | Pillars and walls, the layout of rooms |
| **CSS** | **Style**: how it looks (color, size, placement) | Wallpaper and furniture |
| **JavaScript** | **Behavior**: what happens when you press something | Electricity and water, the switches |

<HtmlLayersPlay lang="en" />

::: tip Try it
1. Look at the view on the right with both boxes unticked. Pressing the button does nothing. Why?
2. Tick **"Style (CSS)"**. What changed? What was added to the code?
3. Tick **"Behavior (JavaScript)"** and press the button.
4. In the code, change `#2f6f62` to `crimson`. What changes?
5. In the code, change the word or the meaning to something else.
:::

- It is fine if you cannot read code. But knowing **which part is in charge of what** lets you point to the place to fix in code an AI gave you.
  - "Change the button color" is a job for CSS.
  - "Nothing happens when I press the button" is a job for JavaScript.
  - "Add one more input box under the heading" is a job for HTML.

## 1.4 A one-file web page

- All three ingredients can go into **one file**, a file whose name ends in `.html`.
- Double-click the file and it opens in a browser. No internet connection or installation is needed.
- This is the approach used in the lab.
  1. Describe to the AI what you want to make and say "make it as a single-file HTML page".
  2. Paste the code you receive into a plain text editor and save it as `name.html`.
  3. Open the file in a browser and check it.
  4. Tell the AI what to fix, and repeat steps 2–3.
- Some conversational AI tools show the page they made right beside the conversation. The principle is the same.

## Summary

- A program is **a set of instructions without gaps** given to a computer. A computer does only what is written.
- The process is **requirements → design → implementation → testing → deployment**, repeated in small rounds.
- Implementation, the writing of code, is **one stage** of it. The most expensive mistakes come from the requirements.
- A web page is made of **HTML (structure), CSS (style), and JavaScript (behavior)**, and can fit in one file.

Next: [2. Writing code with AI](./ai-coding)
