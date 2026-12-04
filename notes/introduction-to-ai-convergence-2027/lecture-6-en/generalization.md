# 3. Memorizing and Generalizing

> 🌐 [한국어판](../lecture-6/generalization)

If a machine gets every example it was trained on right, can we say it has "learned"? This section is about what the real goal of machine learning is, and how to check whether that goal has been reached.

## 3.1 The goal is to get unseen problems right

- Suppose you build a spam filter. You make one that classifies perfectly the 10,000 emails you have received so far.
- But the filter is needed for **the emails that will arrive tomorrow**. Emails already received do not need classifying again.
- The goal of machine learning is not to get the training data right but **to get never-before-seen data right**. This is called **generalization**.

## 3.2 Training data and test data

To check generalization, the data is split into two sets.

| | **Training data** | **Test data** |
| --- | --- | --- |
| Used for | The model learns from it | Checking ability once learning is done |
| Has the model seen it? | Yes | **No** |
| In school terms | Practice problems | Exam questions |

- There is one principle: **test data is never used for learning.**

::: info ✏️ Think about it 6-3 (3 min)
A student who saw the exam questions and answers in advance scores 100. Does this score show the student's ability? What does this situation correspond to in the language of machine learning?
:::

::: details Solution
- It does not. The score measured **memory**, not the ability to apply what was learned to new problems. Change the questions slightly and the score would change.
- In machine-learning terms, **test data leaked into training**. High performance obtained this way does not reproduce in real use.
- It has the same structure as what we saw in Week 2. Just as solving practice problems well with AI's help was not evidence that "I can do it", high performance on training data is not evidence that "the model has learned". **Performance is not learning.**
:::

## 3.3 Overfitting: a model that memorized the answers

- When a model memorizes **even the accidental features** of the training data, doing well on the training data but badly on new data, this is called **overfitting**.
- The opposite, when a model is too simple to follow even the training data properly, is **underfitting**.

| | Underfitting | About right | Overfitting |
| --- | --- | --- | --- |
| The model | Too simple | Adequate | Too complex |
| On training data | Poor | Good | **Very** good |
| On test data | Poor | Good | **Poor** |
| As a student | Did not study enough | Understood the principle | Memorized only the answers to past papers |

## 3.4 Playground: is more complex better?

The playground below has eight points (training data), and the model fits a curve to them. The slider changes the complexity of the model. The higher the complexity, the more the curve can bend.

<OverfitPlay lang="en" />

::: tip Try it
1. Raise the complexity slowly from 1 to 7. How does the **error on training data** change?
2. At complexity 7 the curve passes exactly through all eight points. Does this curve resemble the dashed line (the true rule)?
3. Press **"Show test data"** and go from 1 to 7 again. At which complexity is the **error on test data** smallest?
4. Is the model with the smallest training error the same as the one with the smallest test error?
:::

- What the experiment shows
  - As the model gets more complex, **the training error keeps falling.** A complex model can memorize anything.
  - **The test error falls and then rises again.** Past a certain point the model starts memorizing the accidental wobble of each point rather than the rule.
  - The best model is not the one with the smallest training error but the one with **the smallest test error**.

## 3.5 If the data is skewed, the model is skewed

Even without overfitting, if the training data itself captures only part of the world, the model learns the wrong thing.

- There is a well-known experiment that researchers set up on purpose.
  - They trained a classifier to tell photos of wolves from photos of huskies, but deliberately chose skewed training photos: **every wolf photo had snow in the background**, and the husky photos did not.
  - The classifier did well on the training data. But when they looked into what it was basing its judgment on, it was looking not at the animal but at **whether there was snow in the background**.
  - Given a photo of a husky in the snow, it answered "wolf".
- The model learned not what we meant to teach (what a wolf looks like) but **whatever in the data led most easily to the right answer** (snow).
- This is **data bias**. Cases that matter in practice are far more serious.
  - A face recognition system trained on data with few photos of faces from a particular group makes more errors on that group.
  - A model trained on past hiring records may repeat the prejudices of the past.
- We return to this in Week 12, "Limits and responsibility".

::: tip Intuition
A model is a **mirror** of its data. It cannot learn what is not in the data, and it learns whatever skew the data has. So when judging an AI, alongside "how often is it right?" you must always ask **"what did it learn from?"**
:::

## 3.6 On to Thursday's lab

- In this week's lab you train a classifier yourself without writing code.
- And you give it **deliberately skewed data** to make it fail. In effect you reproduce the wolf-and-husky experiment yourself.

## Summary

- The goal of machine learning is **generalization**: getting never-before-seen data right.
- Split the data into **training data** and **test data**, and never use the test data for learning.
- **Overfitting** is memorizing the training data and doing badly on new data. It happens more easily the more complex the model.
- Training error keeps falling with complexity, while test error falls and then rises again.
- If the data is **skewed**, the model learns the skew.

## References

- Ribeiro, M. T., Singh, S., & Guestrin, C. (2016). "Why should I trust you?": Explaining the predictions of any classifier. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 1135–1144.

Next: [Lab: training a model without code](./lab)
