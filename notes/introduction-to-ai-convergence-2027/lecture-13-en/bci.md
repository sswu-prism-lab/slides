# 2. Connecting Brain and Computer

> 🌐 [한국어판](../lecture-13/bci)

This course started from the brain. We modeled artificial neurons on neurons, convolutional networks on the visual cortex, and met a learning rule with the same shape as the dopamine signal. In this last lecture we reverse the direction. AI, built from what was learned from the brain, is now used **to read and help the brain**.

## 2.1 What it means to read brain signals

- As we saw in Week 3, neurons work by electrical signals. When very many neurons are active together, the electrical trace can be picked up even outside the head. This is **EEG**. Human EEG was first recorded in the 1920s.
- The problem is that this signal is **very small and buried in noise**.
  - It is weakened and smeared on its way through skull and skin.
  - Merely blinking or clenching the jaw mixes in far larger electrical signals.
  - The brain response we want to know is much smaller than the noise.
- So how is it read? The most basic method is surprisingly simple: **measure many times and average.**

## 2.2 Playground: finding a signal in the noise

The same stimulus (for example a flash on a screen) is given many times, and the brain signal is recorded each time. The brain's response to the stimulus appears **at the same time and in the same shape** every time. The noise is **different** every time.

<AveragePlay lang="en" />

::: tip Try it
1. Set N = 1. This is a single measurement. Can you see the true response drawn as a dashed line?
2. Raise N slowly. From about how many trials does the response emerge?
3. Each time you make N four times larger, check in the numbers how "Remaining noise" changes.
:::

- What averaging does
  - The **response** is the same every time, so it remains after averaging.
  - The **noise** differs every time, so what jumped up and what jumped down cancel each other.
- Averaging $N$ trials shrinks the noise by a factor of $\sqrt{N}$. To halve the noise you have to measure four times as many.

::: tip Intuition
In a noisy restaurant it is hard to catch what a friend says the first time. If the friend repeats the same words several times, you get it. The surrounding noise is different each time, but your friend's words are the same each time.
:::

- The limit of this method: averaging requires **doing the same thing many times**. It cannot be used when something must be read off from a single signal right away. That is where **machine learning** is needed.

## 2.3 Decoding: reading intention from brain signals

- Working out a person's intention or state from brain signals is called **decoding**.
- It is a **supervised learning** problem, as in Week 6.

| Element of supervised learning | In decoding brain signals |
| --- | --- |
| Input | Brain signals recorded from several electrodes |
| Target | What the person was trying to do at that moment (for example, imagining moving the left hand or the right hand) |
| Training | Show many pairs of signal and target, and have the model guess the intention from the signal alone |
| Generalization | It has to be right on signals it has never seen |

- All the difficulties of medical AI from Section 1 are here. Data is scarce, signals differ between people, and even the same person differs from day to day.
- The convolutional networks of Week 7 are used not only on images but also on brain signals. Just as a filter finds edges in a photo, it finds particular patterns in a brain signal.

## 2.4 Brain–computer interfaces

- Technology that reads brain signals to move a machine or convey what someone means is called a **brain–computer interface (BCI)**.

| Type | Where the signal comes from | Strength | Limit |
| --- | --- | --- | --- |
| **Non-invasive** | The surface of the head (EEG) | No surgery needed. Safe | The signal is weak and smeared. Slow |
| **Invasive** | Electrodes placed directly in the brain | The signal is sharp. Even the activity of single neurons is picked up | Surgery is needed. There are risks such as infection |

**What has become possible**

- **Typing letters**: letters on a screen flash in turn. When the letter the user wants flashes, a particular response appears in the brain. The method of Section 2.2 finds that response and identifies the letter. A person who cannot move at all can write using EEG alone.
- **Cursors and robotic arms**: in 2006 a person with paralyzed limbs **moved a cursor on a screen by thought alone**, through electrodes placed in the brain. A few years later the same approach moved a robotic arm, to the point of the person taking a drink unaided.
- **Speaking**: in 2023 studies were published that **decode the brain signals of a person who can no longer speak, as they attempt to speak, into sentences**. Neural networks and a language model were used for the decoding. Where the brain signal alone is blurry, "the probability of what comes next" from Week 9 fills in.

::: tip The circle closes
The story of this course in one line:

**We observed the brain → turned the neuron into mathematics → stacked it into machines that learn → and those machines now read the signals of the brain and give speech back to people who lost it.**

Brain research gave ideas to AI, and AI in turn gives tools to brain research and to patients. Different fields meeting to achieve what neither could alone: this is the **AI convergence** we spoke of in Week 1.
:::

## 2.5 The questions raised by technology that reads the brain

The questions of Week 12 are at their sharpest here.

| Question | What it is |
| --- | --- |
| **Privacy** | Brain signals are the most intimate information. Who may store them, and use them for what? |
| **Consent** | How is consent obtained from patients who can hardly convey what they mean? |
| **Responsibility for errors** | If decoding is wrong and a robotic arm moves wrongly, whose responsibility is it? |
| **Fair access** | Who gets to benefit from expensive technology? |
| **Treatment and enhancement** | Where is the line between restoring a lost function and raising the abilities of a healthy person? |

::: info ✏️ Think about it 13-2 (4 min)
In the "speaking" case of Section 2.4, when the brain signal is blurry the decoding system fills the gap with **a plausible word predicted by a language model**. Write down one good thing and one worrying thing about this. Recall what you learned in Weeks 2 and 9.
:::

::: details Solution
- **The good thing**: when the brain signal alone cannot tell which of several words was meant, choosing the word that fits the context raises accuracy and speed greatly. It is like how we fill gaps from context when listening in a noisy place.
- **The worrying thing**: a language model chooses **plausible** words. If what the user actually meant to say was an unusual expression, the system may replace it with a different, more common one. The sentence that comes out is then fluent but **not that person's words.** "Plausible is not the same as true" from Week 2 becomes here "plausible is not the same as **what the person meant**".
- So a system like this must give the user **a way to check and correct** the result. The "human in the loop" of Week 12 is here the person themselves.
:::

## Summary

- Brain signals are **small and buried in noise.** Measuring many times and averaging shrinks the noise by a factor of $\sqrt{N}$.
- **Decoding** an intention from a single signal is a supervised learning problem.
- A **brain–computer interface** uses brain signals to move a machine or convey meaning. There are non-invasive and invasive types.
- In research, paralyzed people have moved cursors and robotic arms, and people who lost speech have produced sentences.
- AI, which learned from the brain, helps the brain in return. This is **AI convergence**.
- Technology that reads the brain raises the questions of privacy, consent, and responsibility in their sharpest form.

## References

- Hochberg, L. R., et al. (2006). Neuronal ensemble control of prosthetic devices by a human with tetraplegia. *Nature*, 442, 164–171.
- Hochberg, L. R., et al. (2012). Reach and grasp by people with tetraplegia using a neurally controlled robotic arm. *Nature*, 485, 372–375.
- Willett, F. R., et al. (2023). A high-performance speech neuroprosthesis. *Nature*, 620, 1031–1036.
- Farwell, L. A., & Donchin, E. (1988). Talking off the top of your head: Toward a mental prosthesis utilizing event-related brain potentials. *Electroencephalography and Clinical Neurophysiology*, 70(6), 510–523.

Next: [3. The road ahead](./path)
