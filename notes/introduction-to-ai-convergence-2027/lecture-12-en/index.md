# W12 · Limits and Responsibility

> 🌐 [한국어판](../lecture-12/) · Slides: [W12 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-12/) · [W12 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-12-ko/)

So far we have mostly learned what AI can do. This week we look at the other side: what AI can get wrong, who is responsible for those failures, and the question we have put off for several weeks, "does a machine really understand?" Finally we bring all of this together into one practical question: which things do we hand over to AI, and which do we not?

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- When AI gets something wrong, who bears the **responsibility**?
- Does a machine that speaks well **understand** what it says?
- What separates **decisions that may be handed to AI** from those that may not?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Week 11 review, today's questions | 5 min |
| 1 | [What can go wrong](./harms) | Hallucination, bias, privacy, copyright, cost, misaligned goals, regulation | 25 min |
| 2 | [Does a machine understand?](./understanding) | Theory of mind, the Chinese room, anthropomorphism, consciousness | 20 min |
| 3 | [What to hand over](./decisions) | Automation bias, human checking, criteria for delegating, debate | 20 min |
| - | Wrap-up | Preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: agents and automation](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: experiment with the buttons and sliders.
- **✏️ Think about it**: many questions this week have no single right answer. Write your own answer and reasons first, then compare with the several viewpoints under "Solution".
:::

## Team project

- This week you **add features and begin verification**.
- Apply this week's lecture to your project. Where can our result go wrong? Who is put in a difficult position if it does? This is material for the "limits" part of your presentation.

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| bias | 치우침(편향) | A tilt that disadvantages or favors a particular group or direction |
| fairness | 공정성 | Not discriminating against people unjustly |
| privacy | 사생활 보호 | Keeping a person's information from being used against their wishes |
| copyright | 저작권 | The rights held by the person who made a text, image, piece of music, and so on |
| deepfake | 딥페이크 | A fabricated likeness or voice of a real person made with AI |
| misalignment | 목표의 어긋남 | The goal given to an AI differing from what people really wanted |
| accountability | 책임 | There being someone who must explain and answer for the outcome |
| transparency | 투명성 | Making it possible to know that AI was used, and how |
| theory of mind | 마음 이론 | The ability to know that others have beliefs and desires different from one's own |
| Chinese room | 중국어 방 | A thought experiment asking whether answering by rules alone is understanding |
| anthropomorphism | 의인화 | Reading a human mind into something that is not human |
| consciousness | 의식 | The subjective state of feeling and experiencing something |
| automation bias | 자동화 편향 | The tendency to trust the judgment of an automated system too much |
| human in the loop | 사람의 확인 | A design in which a person checks and decides at the important steps |
| agent | 에이전트 | An AI that takes a goal and carries out several steps by itself, using tools |
