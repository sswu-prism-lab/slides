# 2. Synapses Change

> 🌐 [한국어판](../lecture-5/synapse)

If animals learn connections, where in the brain, and in what form, are those connections stored? This section is about what "learning" is physically. The answer lies in the synapse from Week 3.

## 2.1 Hebb's hypothesis

- In 1949 the Canadian psychologist Donald Hebb, in his book *The Organization of Behavior*, proposed a hypothesis about how learning happens in the brain.
- The core idea: if neuron A **repeatedly takes part** in making neuron B fire, the connection from A to B **grows stronger.**
- It is often summarized as: **"Neurons that fire together wire together."**
- This is called **Hebb's rule**.

Apply it to Pavlov's dog.

| Time | What happens |
| --- | --- |
| At first | The connection "food" neuron → "saliva" neuron is strong. The connection "bell" neuron → "saliva" neuron is weak |
| During learning | Bell and food come together. The "bell" neuron and the "saliva" neuron **fire at the same time** |
| Result | The "bell" → "saliva" connection **grows stronger** little by little |
| After learning | The bell alone makes the "saliva" neuron fire |

## 2.2 Written as a formula

In the McCulloch–Pitts neuron of Week 3, the strength of a synapse was the weight $w$. Hebb's rule says how this weight changes.

$$
w \leftarrow w + \eta\, x\, y
$$

- $x$: firing of the earlier neuron (0 or 1)
- $y$: firing of the later neuron (0 or 1)
- $\eta$ (eta): the **learning rate**, a small positive number that sets how much to change at once
- $w$ grows **only when both** $x$ and $y$ are 1. If either is 0, nothing changes.

::: info ✏️ Think about it 5-2 (3 min)
Initially $w=0$ and the learning rate is $\eta=0.5$. What is $w$ after the following four experiences, in order?

| Experience | $x$ (earlier neuron) | $y$ (later neuron) |
| :---: | :---: | :---: |
| 1 | 1 | 1 |
| 2 | 1 | 0 |
| 3 | 1 | 1 |
| 4 | 0 | 1 |
:::

::: details Solution
Each time, add $\eta\,x\,y$ to $w$.

| Experience | $x\,y$ | Amount added | $w$ |
| :---: | :---: | :---: | :---: |
| 1 | 1 | 0.5 | 0.5 |
| 2 | 0 | 0 | 0.5 |
| 3 | 1 | 0.5 | 1.0 |
| 4 | 0 | 0 | 1.0 |

The answer is $w=1.0$. Only **the two times the neurons fired together** strengthened the connection.

One thing to notice: under this rule $w$ can **only grow**. There is no way for it to shrink. We return to this limit in Section 2.5.
:::

## 2.3 Synapses really do change

Hebb's idea remained a hypothesis for more than twenty years before experiments confirmed it.

- **Long-term potentiation (LTP)**
  - In 1973 Bliss and Lømo showed, in the hippocampus of the rabbit, that strong repeated stimulation of a pathway leaves the response of its synapses **enlarged for hours or longer**.
  - It was the first direct evidence that synaptic strength can change lastingly with activity.
- **Learning in *Aplysia***
  - Kandel's work from Week 4: when the sea slug learns, particular synapses weaken or strengthen.
  - Short-term memory is stored as a change in the strength of existing synapses; long-term memory as **the growth of new synapses**.
- The property that synaptic strength changes with experience is called **synaptic plasticity**.

::: tip Intuition
Walk across a grassy field once and no trace remains. When many people walk the same way again and again, a path forms. Once there is a path, people walk it more easily, and it becomes clearer still. With synapses too, connections that are used often grow stronger, and stronger connections are used more easily.
:::

## 2.4 Where is memory? Patient H.M.

- In 1953 Henry Molaison (long known only as H.M.), who had severe epilepsy, underwent surgery to remove the **hippocampus** and surrounding tissue on both sides of his brain in order to reduce his seizures.
- The seizures decreased, but something unexpected happened.
  - His old memories from before the surgery, his intelligence, and his personality were largely intact.
  - But he **could no longer remember new things.** If he met someone again a few minutes after meeting them, he treated them as a stranger.
- An even more surprising finding: he **could learn new skills.**
  - Practicing for several days a task of tracing a star while watching his hand in a mirror, he got better at it.
  - Yet he had no memory of ever having practiced the task.
- What this case taught us
  - Memory is not one thing. **Memory for facts and events** and **memory for skills** are handled by different systems in the brain.
  - The hippocampus is necessary for forming new memories of facts and events.

| Kind of memory | Examples | In H.M. |
| --- | --- | --- |
| Memory for facts and events | Yesterday's lunch, the name of someone you just met | Could not form new ones |
| Memory for skills and habits | Riding a bicycle, mirror drawing | Could learn new ones |

## 2.5 What Hebb's rule lacks

Hebb's rule gave us the big picture: "learning = change at the synapse". As a learning rule, however, it falls short.

- **It only grows.** Each joint firing strengthens the connection, and there is no way to weaken it. It cannot explain extinction.
- **It does not look at the outcome.** The rule checks only whether two neurons fired together. Whether the result was good or bad, whether the prediction was right or wrong, is not taken into account.
- Yet all the learning in Section 1 was about **outcomes** and **predictions**.
- What is needed is a rule that **"adjusts by the amount it was wrong"**. That is the subject of the next section.

## Summary

- **Hebb's rule**: the connection between neurons that fire together grows stronger. As a formula, $w \leftarrow w + \eta\,x\,y$.
- Physically, learning is **a change in synaptic strength**, called **synaptic plasticity**.
- **Long-term potentiation** is experimental evidence that synapses change lastingly with activity.
- The case of patient H.M. showed that the **hippocampus** is needed to form new memories, and that there are several kinds of memory.
- Hebb's rule does not look at outcomes or errors. A rule that **adjusts by the amount it was wrong** is needed.

## References

- Hebb, D. O. (1949). *The organization of behavior: A neuropsychological theory*. Wiley.
- Bliss, T. V. P., & Lømo, T. (1973). Long-lasting potentiation of synaptic transmission in the dentate area of the anaesthetized rabbit following stimulation of the perforant path. *The Journal of Physiology*, 232(2), 331–356.
- Scoville, W. B., & Milner, B. (1957). Loss of recent memory after bilateral hippocampal lesions. *Journal of Neurology, Neurosurgery, and Psychiatry*, 20(1), 11–21.

Next: [3. Reward and prediction error](./reward)
