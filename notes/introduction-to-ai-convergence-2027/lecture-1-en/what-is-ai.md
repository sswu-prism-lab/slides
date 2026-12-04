# 2. What Is Artificial Intelligence?

> 🌐 [한국어판](../lecture-1/what-is-ai)

Everyone uses the term "artificial intelligence", but it is hard to say exactly what it refers to. In this section we first think about what "intelligence" is, then lay out four views of artificial intelligence and the relationship between terms that are often mixed up.

## 2.1 What is intelligence?

::: info ✏️ Think about it 1-1 (3 min)
Choose every item below that you think "requires intelligence", and rank them starting with the hardest.

(a) Beating the world champion at chess
(b) Finding one sock in a messy room and picking it up
(c) Laughing at a joke you hear for the first time
(d) Solving a math equation
(e) Walking down a crowded street without bumping into people
:::

::: details Solution
- This question has no single right answer. The point is that **what is hard for people** and **what is hard for machines** are different.
- People find (a) and (d) hard, and do (b) and (e) without thinking.
- For machines it was the reverse. They were good at chess and equations early on, while picking up a sock and walking down a crowded street remained very hard problems for a long time.
- This is called **Moravec's paradox**. Seeing, walking, and grasping feel "easy" to us because they are abilities refined by long evolution; their difficulty is simply invisible to us.
- So the definition "intelligence = solving hard problems" is not enough, because what counts as hard depends on whom you ask.
:::

- It is hard to define intelligence in one sentence. Psychologists, philosophers, and engineers use different definitions.
- In this course we use the following **working definition**.

::: tip Working definition for this course
**Intelligence** is the ability to grasp a situation and choose actions that fit a goal.
**Artificial intelligence** is the field of making machines that have that ability.
:::

- Three elements of this definition
  - **Grasping the situation**: seeing, hearing, and reading to know what is going on now.
  - **A goal**: there is something to achieve.
  - **Choosing an action**: picking, among possible actions, one that fits the goal.
- We return to this definition in Week 4, when we ask why intelligence arose at all.

## 2.2 Four views of artificial intelligence

What AI researchers have thought they were "trying to build" can be sorted by two questions.

- Is the standard **the human** or **rationality**? (Is the aim to do it the way people do, or to make the best choice?)
- Do we look at **thinking** or at **behavior**? (At the process inside, or at the result that shows outside?)

| | Like a human | Rationally |
| --- | --- | --- |
| **Thinks** | Machines that think like humans: imitate the human thought process | Machines that think rationally: reason by the rules of logic |
| **Acts** | Machines that act like humans: behave indistinguishably from a person | Machines that act rationally: choose the action that best serves the goal |

- The best-known example of **acting like a human** is the **Turing test**, which we study in Week 3.
- **Thinking like a human** connects to cognitive science, the study of brain and mind. Part 2 of this course starts from this view.
- **Acting rationally** is the mainstream view in AI engineering today. Here **rational** means "making the choice that best serves the goal, given what is known". The second-year course Artificial Intelligence takes this view.
- The four views are less competing answers than **different questions**. Which one you choose depends on whether you want to understand people or to build machines that do a job well.

## 2.3 The map of terms: AI, machine learning, deep learning, generative AI

The news uses these four terms almost interchangeably, but in fact **each larger one contains the smaller ones**.

| Term | Meaning | Key point |
| --- | --- | --- |
| **Artificial intelligence (AI)** | The whole field of making machines do things that require intelligence | The broadest goal |
| **Machine learning** | Having the rules learned from data instead of written by people | One way to build AI |
| **Deep learning** | Machine learning that uses neural networks: units modeled on neurons, stacked in many layers | One branch of machine learning |
| **Generative AI** | AI that produces new content such as text, images, or sound | Today mostly built with deep learning |

- There is also AI that is not machine learning: **rule-based AI**, in which people write the knowledge and rules in directly. Most early AI worked this way.

### Writing the rules vs. having them learned

| | Traditional programming | Machine learning |
| --- | --- | --- |
| What people provide | **Rules** and data | Data and **example answers** |
| What the computer produces | Answers | **Rules** (a model) |
| Example | A person writes rules such as "if the subject contains 'free', it is spam" | Show many spam and normal emails and let the computer find how to tell them apart |

- The term "machine learning" was popularized in 1959 by Arthur Samuel, who studied a program that played checkers. His program improved as it played more games and eventually played checkers better than the person who made it.
- What results from learning on data is called a **model**. A model takes an input and gives an output.

::: info ✏️ Think about it 1-2 (4 min)
You want to write a program that decides whether a photo contains a cat. If **a person writes the rules directly**, without machine learning, what rules would be needed? Write just three. For each rule, think of a photo on which it fails.
:::

::: details Solution
For example:

| Rule | Where it fails |
| --- | --- |
| "It has two pointed ears" | Cats with folded ears, photos where the ears are hidden, foxes and dogs |
| "It has whiskers" | When the photo is too small to show whiskers, other animals with whiskers |
| "It has fur and four legs" | When it is curled up and the legs are hidden, hairless cats, dogs |

- The more rules you add, the more exceptions appear. And it is unclear from the start how to write "pointed ear" in terms of pixel numbers.
- We recognize a cat at a glance, but **we cannot put into words how we do it.**
- For a task like this, it works far better to show many cat photos and **let the machine learn** than to write rules. This is why machine learning is needed.
:::

## 2.4 Playground: finding the place on the AI map

The playground below shows several systems one at a time. First choose which region of the map each system belongs to, then check the explanation.

<AiMapPlay lang="en" />

::: tip Try it
1. Work through all eight examples. How many did you get right?
2. Deep Blue and AlphaGo both beat a top human player at a game. Why do the two systems sit in different places on the map?
3. Among the examples classified as "Not AI", is there one you see differently? Discuss with your partner.
:::

## 2.5 Narrow AI and artificial general intelligence

- Most AI built so far is **narrow AI**. It does one fixed task well.
  - An AI that plays Go only plays Go. An AI that classifies photos cannot translate.
- **Artificial general intelligence (AGI)** refers to AI that handles many kinds of tasks, as a person does.
- Today's conversational AI does writing, translation, coding, and question answering with a single model, which has blurred this distinction. How close this is to artificial general intelligence is something researchers themselves disagree about. We return to it in Week 12.

::: tip The AI effect
Once a machine manages to do something, people soon tend to regard it as "not real intelligence". This happened with programs that play chess, read characters, and find routes. It is called the **AI effect**, and it is why the range of things the term "artificial intelligence" refers to shifts over time.
:::

## Summary

- **Intelligence** is the ability to grasp a situation and choose actions that fit a goal. What is easy for people can be hard for machines.
- Views of artificial intelligence divide along two questions: **like a human or rationally**, and **thinking or acting**.
- **AI ⊃ machine learning ⊃ deep learning**, and today's **generative AI** is mostly built with deep learning.
- Machine learning has the rules **learned from data** instead of written by people.
- Most of today's AI is **narrow AI**, and what "AI" refers to shifts over time.

## References

- Russell, S., & Norvig, P. (2021). *Artificial intelligence: A modern approach* (4th ed.). Pearson.
- Samuel, A. L. (1959). Some studies in machine learning using the game of checkers. *IBM Journal of Research and Development*, 3(3), 210–229.
- Moravec, H. (1988). *Mind children: The future of robot and human intelligence*. Harvard University Press.

Next: [3. AI convergence and the road ahead](./convergence)
