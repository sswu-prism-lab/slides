# W10 · Building with AI

> 🌐 [한국어판](../lecture-10/) · Slides: [W10 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-10/) · [W10 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-10-ko/)

Last week we saw how a large language model works. From this week on we **build things** with it. A conversational AI writes not only prose but also program code. Even without having learned to code, you can now describe something in words and get a working web page. This week we learn how software gets made, what changes and what stays the same when you build with AI, and we begin planning the team project.

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- Does making a program mean only **writing code**?
- If AI writes the code, what is left for **people to do**?
- How do you settle on a project a team can finish in a month?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Week 9 review, today's questions | 5 min |
| 1 | [How software gets made](./software) | The process, the three ingredients of a web page | 20 min |
| 2 | [Writing code with AI](./ai-coding) | Three forms of AI coding assistant, specs, small steps, checking, risks | 25 min |
| 3 | [Planning the team project](./project) | Choosing a topic, cutting scope, the proposal | 20 min |
| - | Wrap-up | Preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: a web page made by talking](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: tick and untick the boxes, and edit the code yourself.
- **✏️ Think about it**: write your own answer first, then open "Solution" to check.
:::

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| software | 소프트웨어 | Programs that say what a computer should do, and what comes with them |
| requirements | 요구사항 | The agreement on what the thing being built must do |
| specification (spec) | 명세 | A document stating the requirements completely and concretely |
| implementation | 구현 | Turning the design into actual code |
| testing | 테스트 | Checking that what was built works as the requirements say |
| bug | 버그 | A defect that makes a program behave differently from what was intended |
| debugging | 디버깅 | Finding the cause of a bug and fixing it |
| deployment | 배포 | Releasing what was built so that others can use it |
| HTML / CSS / JavaScript | HTML / CSS / JavaScript | The three languages for the structure / style / behavior of a web page |
| AI coding assistant | AI 코딩 보조 | An AI tool that helps write and fix code |
| agent | 에이전트 | An AI tool that takes a goal and carries out several steps by itself |
| acceptance criteria | 완료 기준 | The conditions under which you can say "it is done" |
| minimum viable product (MVP) | 최소 기능 제품 | The smallest form of the result that is still useful |
| proposal | 기획서 | A document stating what will be built, why, and how |
