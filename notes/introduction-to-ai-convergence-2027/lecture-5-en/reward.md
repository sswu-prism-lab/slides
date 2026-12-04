# 3. Reward and Prediction Error

> 🌐 [한국어판](../lecture-5/reward)

Hebb's rule was missing the idea of "adjusting by the amount you were wrong". This section fills in that missing piece. We will see that one learning rule from psychology has the same shape as the activity of dopamine neurons in the brain and as a learning algorithm in AI.

## 3.1 Learning happens when you are surprised

- Back to Pavlov's dog. Learning happens when bell and food come together. But **for how long** does it go on?
- The answer of Rescorla and Wagner in 1972: learning happens **only when expectation and reality differ**.
  - The first time food follows the bell, the dog is **surprised**; it did not expect it. It learns a lot.
  - After many repetitions the dog expects food on hearing the bell. When food comes it is **not surprising.** There is nothing more to learn.
- The difference between expectation and reality is the **prediction error**.

$$
\delta = R - V
$$

- $R$: the reward actually received (1 if food comes, 0 if not)
- $V$: the expectation on hearing the bell
- $\delta$ (delta): the prediction error. Positive means "better than expected", negative means "worse than expected", zero means "as expected"

The expectation is adjusted by the error.

$$
V \leftarrow V + \alpha\,\delta
$$

- $\alpha$ (alpha): the **learning rate**. It sets how much of the error is applied at once, and lies between 0 and 1.

::: tip Intuition
If a restaurant you visit for the first time is better than expected, your opinion of it rises a lot. If it is still good on your tenth visit, your opinion hardly changes; you already knew it would be. Then one day it is terrible, and your opinion drops sharply. What changes your opinion is not the taste itself but **the difference between the taste and what you expected**.
:::

## 3.2 Playground: expectation and surprise

<RpePlay lang="en" />

::: tip Try it
1. Press **"Food ×10"**. How does the expectation $V$ change? How does the prediction error $\delta$ change?
2. Then press **"No food ×10"**. This is the **extinction** from Section 1. What happens to the sign of the error?
3. Reset, lower the learning rate to 0.1, and repeat the experiment. What is different?
4. What happens if you raise the learning rate to 1? What problem would such a learner have?
:::

::: info ✏️ Think about it 5-3 (3 min)
The initial expectation is $V=0$ and the learning rate is $\alpha=0.5$. Food ($R=1$) follows the bell **twice**. What is the expectation $V$ after the second time? If this continues, what value does $V$ approach?
:::

::: details Solution
- First time: $\delta = 1 - 0 = 1$, $V \leftarrow 0 + 0.5\times 1 = 0.5$
- Second time: $\delta = 1 - 0.5 = 0.5$, $V \leftarrow 0.5 + 0.5\times 0.5 = 0.75$

The answer is $V=0.75$.

Continuing gives $0.875,\ 0.9375,\ \dots$, getting **closer and closer to 1**, because each step covers half the remaining distance. As $V$ approaches 1, the error $\delta$ approaches 0 and learning stops by itself. The **learning curve**, fast at first and slow later, comes out of this formula.
:::

- This rule fixes both limits of Hebb's rule.
  - When the error is negative, the expectation **decreases.** That explains extinction.
  - It adjusts by looking at the **outcome** ($R$).

## 3.3 Dopamine: prediction error in the brain

- Deep in the brain there are neurons that release a neurotransmitter called **dopamine**. For a long time dopamine was thought of as the "pleasure chemical".
- In the 1990s Wolfram Schultz recorded the activity of dopamine neurons in monkeys. In the experiment a monkey was shown a cue (a light) and given juice a moment later.

| Situation | Activity of dopamine neurons | Prediction error $\delta$ |
| --- | --- | :---: |
| Before learning: juice arrives unannounced | **Increases** when the juice arrives | Positive |
| After learning: juice arrives after the cue, as expected | **No change** when the juice arrives (instead it increases at the cue) | 0 |
| After learning: the cue appears but no juice comes | **Decreases** at the time the juice was due | Negative |

- Dopamine neurons signal not the reward itself but **"was it better or worse than expected?"** That is, they signal the **reward prediction error**.
- When this signal spreads, the strengths of the synapses that were active at that moment are adjusted. This is what $\delta$ does in the formula of Section 3.1.

::: tip A remarkable match
In the 1980s the computer scientists Richard Sutton and Andrew Barto were building algorithms by which machines learn from reward. The key signal in those algorithms was a prediction error.

In 1997 Schultz, Dayan, and Montague showed that dopamine neurons in monkeys are active **in the same pattern as that very signal**. A formula written for machines was found inside the brain. It is a prime example of brain research and AI research answering each other's questions.
:::

## 3.4 Reinforcement learning

Learning by trial and error while receiving rewards is called **reinforcement learning**. It is the operant conditioning of Section 1, carried out by a machine.

| Element | Meaning | A rat in a maze | An AI playing Go |
| --- | --- | --- | --- |
| State | The current situation | Where it is standing | The position on the board |
| Action | What can be chosen | Left, right, straight | The points where a stone can go |
| Reward | What is obtained as a result | Cheese | +1 for a win, −1 for a loss |
| Goal | Find the way of acting that earns the most reward | The route to the cheese | Winning moves |

- The method of learning is the same as in Section 3.1. Hold an **expectation** of how good each situation and action is, and **adjust it by the error** against the actual result.
- The **exploration and exploitation** of Week 4 is needed here. Choosing only actions with high expectation never finds better ones.
- AlphaGo, which beat Lee Sedol in 2016, improved through reinforcement learning by playing itself an enormous number of times.

## 3.5 Three kinds of learning

Machine learning divides broadly into three kinds, according to what the learner learns from. All three have a counterpart in how brains learn.

| Kind | What it learns from | In people | Machine examples |
| --- | --- | --- | --- |
| **Supervised learning** | Examples labeled with the correct answer | A teacher says "this is a cat" | Photo classification, spam filters |
| **Unsupervised learning** | Data without correct answers | A baby comes to tell speech sounds apart just by listening | Grouping similar things |
| **Reinforcement learning** | Rewards that follow actions | Learning to ride a bicycle by falling off | Games, robot control |

- What the three share: all **predict, compare with reality, and adjust by the amount they were wrong.** They differ only in what they compare against.
- In Week 6 we study the perceptron, the simplest machine that does supervised learning. Its learning rule too is "adjust by the amount you were wrong".

## Summary

- Learning happens **when expectation and reality differ**. That difference is the **prediction error** $\delta = R - V$.
- The expectation is adjusted by the error: $V \leftarrow V + \alpha\,\delta$. When the error reaches 0, learning stops.
- **Dopamine** neurons in the brain signal reward prediction error, in the same form as a learning rule written for machines.
- **Reinforcement learning** is learning by trial and error while receiving rewards.
- Supervised, unsupervised, and reinforcement learning all follow the principle **"adjust by the amount you were wrong"**.

## References

- Rescorla, R. A., & Wagner, A. R. (1972). A theory of Pavlovian conditioning: Variations in the effectiveness of reinforcement and nonreinforcement. In A. H. Black & W. F. Prokasy (Eds.), *Classical conditioning II* (pp. 64–99). Appleton-Century-Crofts.
- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*, 275(5306), 1593–1599.
- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.

Next: [Lab: writing in English with AI](./lab)
