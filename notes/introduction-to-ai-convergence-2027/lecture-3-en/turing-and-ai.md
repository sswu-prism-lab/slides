# 3. Turing, Computers, and the Birth of AI

> 🌐 [한국어판](../lecture-3/turing-and-ai)

At the very time the idea of the neuron as a computing device appeared, one person defined what computation is and another designed an actual computer. This section compares how the brain and the computer are alike and how they differ, and follows the story up to the naming of "artificial intelligence".

## 3.1 What is computation? Turing's machine

- In 1936 Alan Turing, a mathematician in his early twenties, set out to define exactly what it means "to compute".
- He broke down what a person does when calculating on paper into the simplest possible actions.
  - A long **tape** divided into cells (the paper)
  - A **head** that reads and writes one cell at a time (the eyes and pencil)
  - A **state** that says which step we are at (memory in the head)
  - A **rule table**: "in this state, reading this symbol, write this, move one cell this way, and go to that state"
- This is the **Turing machine**. It was never built; it is a machine of thought.
- Turing's claim: **anything that can be computed by a step-by-step procedure can be computed by this simple machine.**

::: tip Key idea: one machine imitates every machine
Turing went one step further. If the rule table itself is written on the tape, one machine can read that table and **imitate any other Turing machine**. This is called the **universal machine**.

There is no need to build one machine for addition and another for sorting. One machine is enough, and what it does is decided by changing the **program**. A single phone that becomes a calculator or a map by switching apps is exactly this idea.
:::

- The precise definition and limits of Turing machines are covered in the second-year course Artificial Intelligence.

## 3.2 Von Neumann and the stored-program computer

- In the 1940s Turing's idea began to be realized in actual electronic devices.
- In 1945 John von Neumann wrote a draft design report for a computer called EDVAC. The structure in it is the **von Neumann architecture** that most computers still follow.
  - Separate the **processing unit** (CPU) from the **memory**.
  - Store programs and data in **the same memory**.
  - Fetch and execute instructions **one at a time, in order**.
- A notable fact: in this report von Neumann borrowed **the neuron notation of McCulloch and Pitts** to describe the computer's logic circuits. The first computer design drew on a model of the brain.

## 3.3 Brain and computer: similarities and differences

Both the brain and the computer take in information, process it, and send it out. Since logic gates can be built from neurons, they are connected in principle. But they operate very differently.

| | Brain | Computer (von Neumann architecture) |
| --- | --- | --- |
| Basic part | About 86 billion neurons | Transistors (tens of billions on one recent chip) |
| Speed of a part | Slow: at most a few hundred spikes per second | Fast: billions of operations per second |
| How work is done | Huge numbers of neurons work **at the same time** | Instructions are executed **in order** |
| Memory and processing | In the same place: synaptic strength is the memory | Separate: memory and CPU |
| Power | About 20 W | Tens of watts for a laptop; far more for a data center |
| Failure | Degrades gradually when some neurons die | One faulty part can stop it |
| How its task is set | It **learns** from experience | A person writes a **program** |

::: tip Intuition
Part for part, a computer is millions of times faster than a brain. Yet the brain recognizes a face in the blink of an eye. Doing that in the time it takes a neuron to fire only a few hundred times means the brain does not work step by step; it works with **an enormous number of neurons at the same time**.
:::

- Today's artificial neural networks resemble the left column. Many simple units compute at the same time, knowledge is stored in connection strengths, and instead of being programmed they learn from data.
- However, those networks run on the right column, that is, on computers with the von Neumann architecture. This is one reason why work the brain does on 20 W takes far more power.

## 3.4 Can machines think?

- In 1950 Turing asked this question in a paper titled "Computing machinery and intelligence".
- He saw that trying to define "thinking" leads to endless argument, so he replaced the question with **one that can be tested**.
- This is the **imitation game**, now called the **Turing test**.
  - A questioner converses in writing with an unseen partner.
  - The partner may be a person or a machine.
  - If the questioner cannot tell machine from person by conversation alone, may we not say that the machine thinks?
- The heart of the proposal is to **judge by behavior, not by what is inside**. We believe that other people think on the basis of their behavior, too.
- Today's conversational AI has reached a level that is hard to tell from a person in a short conversation. As a result, whether this test is a sufficient standard for intelligence has become a matter of debate again. As we saw in Week 2, saying what sounds right can differ from knowing. We return to this in Week 12.

::: info ✏️ Think about it 3-4 (4 min)
Consider the claim "A machine that passes the Turing test should be regarded as thinking." Write one reason for and one reason against, each in one sentence.
:::

::: details Solution
This question has no single right answer. For example:

- **For**: We cannot look inside other people's heads and judge that they think only from their words and actions, so demanding a different standard from machines alone is not fair.
- **Against**: Imitating conversation well can differ from understanding its meaning, and the test could be passed merely by producing plausible replies according to rules without knowing what they mean.

The argument against returns in Week 12 as a thought experiment called the "Chinese room".
:::

## 3.5 Dartmouth, 1956: the field gets its name

- In 1955 a young mathematician, John McCarthy, together with Marvin Minsky, Nathaniel Rochester, and Claude Shannon, wrote a document proposing a summer research meeting.
- This proposal is known as the document in which the term **artificial intelligence** was first used.
- The starting assumption of the proposal: every aspect of learning, and of intelligence in general, can in principle be described so precisely that a machine can be made to simulate it.
- The meeting took place in the summer of 1956 at Dartmouth College in the United States. It is regarded as the starting point of artificial intelligence as a research field.
- The early researchers in the field were very optimistic. Some predicted human-level machines within a generation. The actual history had many more ups and downs, and that story continues in Week 6.

## 3.6 Two roads

After Dartmouth, two broad streams formed about how to build intelligence.

| | **Symbolic AI** | **Connectionism** |
| --- | --- | --- |
| Starting point | Intelligence is the manipulation of **symbols and rules** | Intelligence arises from **connections between neurons** |
| Roots | Logic, the Turing machine | Neuroscience, the McCulloch–Pitts neuron |
| How it is built | People write in the knowledge and rules | Connection strengths are learned from data |
| Good at | Logical reasoning, planning, symbolic calculation | Recognizing images and sound, language |
| Examples | Chess programs, expert systems | Perceptron, deep learning, large language models |

- The two streams took turns leading the field over several decades.
- Today's generative AI is a descendant of connectionism. Part 2 of this course (Weeks 3–7) mostly follows this stream.
- The methods of symbolic AI (search, logic, planning) are studied in detail in the second-year course Artificial Intelligence.

## Summary

- Turing defined what **computation** is and conceived the **universal machine**, which computes anything once the program is changed.
- A computer with the von Neumann architecture separates processing from memory and executes instructions in order.
- The brain works **in parallel** with slow parts, stores memory in **connection strengths**, and **learns from experience**.
- The Turing test proposes to judge "does it think?" by **behavior**.
- The field of **artificial intelligence** began at the 1956 Dartmouth workshop, and afterwards two streams formed: **symbolic AI** and **connectionism**.

## References

- Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society*, s2-42(1), 230–265.
- von Neumann, J. (1945). *First draft of a report on the EDVAC*. Moore School of Electrical Engineering, University of Pennsylvania.
- Turing, A. M. (1950). Computing machinery and intelligence. *Mind*, 59(236), 433–460.
- McCarthy, J., Minsky, M. L., Rochester, N., & Shannon, C. E. (1955). *A proposal for the Dartmouth summer research project on artificial intelligence*.

Next: [Lab: studying with AI](./lab)
