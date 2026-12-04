# 2. From Reflex to Learning

> 🌐 [한국어판](../lecture-4/reflex-to-learning)

The brain has more than one way of deciding what to do. It can respond as it was born to, or it can change by learning from experience. This section compares the two and looks at when each is the better choice.

## 2.1 Reflex: the fastest route

- A **reflex** is a fixed response that follows a fixed stimulus automatically.
  - Tap below the knee and the leg kicks.
  - Touch something hot and the hand pulls away. The hand moves before you even feel the heat.
- A reflex passes through only a few neurons, so it is **fast.** In exchange, it **does not change.**
- In terms of the McCulloch–Pitts neuron of Week 3, it is a circuit whose weights are set from birth.

## 2.2 Instinct: an inborn program

- An **instinct** is a way of behaving that is inborn and need not be learned. It includes behaviors longer and more complex than a reflex.
- A famous observation: egg-rolling in the greylag goose
  - When an egg rolls out of the nest, the mother goose rolls it back with her bill.
  - If the egg is taken away while she is rolling it, the goose **keeps going through the rolling motion to the end with no egg there.**
  - It is like a program that, once started, runs to completion.
- Advantages of instinct
  - It is ready at birth. No time is needed to learn.
  - There are no dangerous mistakes during learning. How to avoid a predator cannot be learned "by experience".
- The disadvantage of instinct: **when the environment changes, it is wrong.**
  - Newly hatched sea turtles crawl toward brightness. For a very long time, the brightest place on a beach at night was the moonlit sea.
  - With street lamps and buildings along the shore, hatchlings crawl toward the lights on land instead of the sea.
  - The rule is the same as ever; the assumption under which the rule was formed has broken.

## 2.3 Learning: adjusting while alive

- **Learning** is a change in behavior as a result of experience.
- The simplest learning: **habituation**
  - Touch the body of the sea slug *Aplysia* lightly and it withdraws its gill.
  - Repeat the harmless touch many times and it withdraws less and less.
  - Eric Kandel showed that in this process **the synapse** between the sensory neuron and the motor neuron **weakens**. He received the Nobel Prize in 2000 for this work.
- The important point: learning is not a mysterious process but **a change in synaptic strength**. In terms of the Week 3 model, the weight $w$ changes. Week 5 covers this in detail.

## 2.4 The cost of learning

Being able to learn sounds purely good, but learning comes at a price.

| Cost | Description |
| --- | --- |
| Time | While learning, you are not yet good at it. A human takes well over ten years to become able to live independently |
| Mistakes | The "error" in trial and error can be fatal |
| Energy | A large brain capable of learning takes a lot of energy to maintain |
| Care | Someone has to protect the learner while it learns |

## 2.5 The trade-off between instinct and learning

| | Instinct | Learning |
| --- | --- | --- |
| Ready when | At birth | After experience |
| When the environment stays the same | Fast and accurate | Loses by the cost of learning |
| When the environment changes | Repeats the wrong action | Adapts to the new environment |
| Where the knowledge is stored | Genes | Brain |
| Who revises the knowledge | Evolution (over generations) | The individual itself (within a lifetime) |

- Which is better depends on **how fast the environment changes**.
  - What does not change for millions of years (gravity, day and night) is better left to instinct.
  - What changes within a lifetime (where the food is, who is a friend) has to be learned.
- Real animals mix the two. Humans too have reflexes and instincts, and build learning on top.

::: info ✏️ Think about it 4-2 (4 min)
If the environment **never changed at all**, would learning be needed? Consider two cases separately.

1. The environment does not change, and the genes can hold everything needed for that environment.
2. The environment does not change, but the knowledge needed is too much to fit in the genes.
:::

::: details Solution
1. **Not needed.** If the environment stays the same and all the needed behavior can be written in the genes, instinct is best. The time and mistakes of learning and the cost of a large brain are all wasted. You can check this in the playground of Section 3 by setting the environment to "never changes".
2. **Needed.** There is a limit to how much information genes can hold. The layout of the forest you live in, the faces of your group, the words of your mother tongue cannot all be written in the genes. Even if the environment does not change, such things **have to be filled in after birth**.

So there are two reasons learning is needed: because the environment **changes**, and because the world is **too complex**.
:::

## 2.6 Instinct and learning in AI

This distinction lines up exactly with the two approaches to AI from Week 1.

| Living things | AI | What they share |
| --- | --- | --- |
| Instinct | Rule-based AI | Knowledge is put in **in advance**. Accurate in anticipated situations, wrong outside them |
| Learning | Machine learning | Knowledge is obtained **from experience (data)**. Can adapt to new situations, at the cost of learning |
| Evolution revises the genes | People revise the rules | Slow, and revised from outside |
| The individual learns by itself | The model learns from data | Fast, and revised from inside |

- A hatchling fooled by street lamps on the beach is like a rule-based program that gives a nonsensical answer to an input nobody anticipated.
- As we will see in Week 6, the history of AI is a history of moving from "writing in the rules" to "having them learned". It resembles the path taken by living things.
- Today's AI also mixes the two. The structure of a neural network is designed by people (the counterpart of instinct), and the weights are learned from data.

## Summary

- **Reflexes and instincts** are inborn responses. They are fast and need no learning, but are wrong when the environment changes.
- **Learning** changes behavior through experience, and what it really is is **a change in synaptic strength**.
- Learning has **costs**: time, mistakes, and energy.
- Learning is needed because the environment **changes** and the world is **too complex** to fit in the genes.
- The relation between instinct and learning is the same as that between **rule-based AI and machine learning**.

## References

- Lorenz, K., & Tinbergen, N. (1938). Taxis und Instinkthandlung in der Eirollbewegung der Graugans. *Zeitschrift für Tierpsychologie*, 2, 1–29.
- Kandel, E. R. (2001). The molecular biology of memory storage: A dialogue between genes and synapses. *Science*, 294(5544), 1030–1038.

Next: [3. Exploration and exploitation](./explore-exploit)
