# 3. Size, Cost, and Leaderboards

> 🌐 [한국어판](../lecture-11/size-and-benchmarks)

When choosing a model, people look first at two things: how big it is, and where it ranks on a leaderboard. This section covers what each of those two numbers tells you and what it does not.

## 3.1 What the size of a model is

- The size of a model is usually stated as **the number of parameters**. As we saw in Week 9, a parameter is a number set by training, that is, a weight.
- Storing one parameter takes memory. So size amounts to **the size of the computer needed**.

$$
\text{memory needed} \approx \text{number of parameters} \times \frac{\text{bits per parameter}}{8}\ \text{bytes}
$$

- Storing one parameter in 16 bits takes 2 bytes. A model with 7 billion parameters needs about 14 billion bytes, or **about 14 GB**.

<SizePlay lang="en" />

::: tip Try it
1. Set 7 billion parameters and 16 bits. Which devices does it fit in?
2. Lower the bits to 4. Which devices does it fit in now?
3. Raise the parameters to 70 billion. Does it fit in a laptop even at 4 bits?
:::

## 3.2 Quantization: less precise, smaller

- **Quantization** represents each weight with fewer bits. Going from 16 bits to 4 bits makes the model a quarter of the size.
- The price is **precision**. The numbers are written less finely, so performance drops a little. But the drop is often small compared with the size saved, which is why it is widely used.

::: tip Intuition
Lowering the quality a little when saving a photo shrinks the file a lot, and to the eye it looks almost the same. Lower it too far and it turns to mush. Quantization does the same to a model.
:::

## 3.3 Large models and small models

| | Large model | Small model |
| --- | --- | --- |
| Ability | Strong at hard reasoning, long texts, broad knowledge | Good enough for simple, narrow tasks |
| Speed | Slow | Fast |
| Cost and power | High | Low |
| Where it runs | Data center | Laptop, phone |
| My data | Usually has to be sent out | Can be processed on the device |

- **The largest model is not always the answer.** Using the largest model to fix spelling or classify short texts is like hiring a bus to go to the corner shop.
- A good choice is **the smallest model that can do the job**. It is the same idea as "the smallest thing that is useful" from Week 10.
- Power matters too. Training and running large models uses a lot of electricity. We return to this in Week 12.

## 3.4 Benchmarks: exams for models

- A **benchmark** is a standard test made to compare the abilities of models. Models solve a fixed set of problems and get a score.
- A table ranking many models by score is a **leaderboard**.
- It plays the same role as the **test data** of Week 6. Since everyone sits the same test, comparison is possible.
- Just as the 2012 ImageNet competition announced the revival of neural networks as deep learning, benchmarks have served as the ruler for measuring progress in the field.

## 3.5 Questions to ask when reading a leaderboard

| Question | Why ask it |
| --- | --- |
| **What** does the test measure? | A high score on math problems does not mean it summarizes Korean well. A test measures one slice of ability |
| Did the test questions **stay out of the training data?** | Test questions published on the internet get mixed into the training data of the next model. This is **data contamination** |
| **Who** measured it? | A score measured by the model's maker carries different weight from one measured by a third party |
| Is the difference in scores **large enough to mean something?** | A gap between 71 and 72 may flip when measured again, for the same reason as "the same prompt gives a different answer each run" in the Week 9 lab |
| How close is it to **what I want to do?** | The most important question |

- The second question is exactly the situation of Think about it 6-3 in Week 6. **The score of a student who saw the exam in advance is not ability.** The same goes for models.
- And once scores matter, people put their effort into **raising the score**. A model tuned to a test may see only its test score rise, with real ability not rising to match.

::: tip When a measure becomes a target
"When a measure becomes a target, it ceases to be a good measure." This is known as **Goodhart's law**, after an economist. Grades are a good indicator of ability only until students make the grade itself the goal and start gaming it. Benchmarks are the same.
:::

::: info ✏️ Think about it 11-3 (4 min)
To choose a model for the team project, you looked at a leaderboard. Model X is first overall and model Y is fifth. Your project is "making quizzes from Korean lecture notes". Can you choose X from the leaderboard alone? Write down **what you can try yourselves** before choosing.
:::

::: details Solution
The leaderboard alone cannot settle it.

- An overall rank is an average over several tests. You do not know whether those tests measure **Korean**, or **quiz making**. If they are mostly English tests, the ranking may flip for Korean.
- You also have to check whether X fits the conditions under which you can use it (free tier, license, size).

**What you can try yourselves**

1. Choose one section of your lecture notes.
2. Have X and Y make quizzes with **the same prompt**. Run each two or three times.
3. Check the results against the lecture notes and count the wrong and ambiguous questions.
4. Choose the one with fewer errors.

This is **your own small benchmark**. Even with only ten questions, it is exactly the same test as your task, so it tells you more than the thousands of questions on a leaderboard. And this comparison record can go straight into the project's verification record.
:::

## 3.6 The order for choosing a model

1. First decide **what has to be done**. (The spec from Week 10)
2. Check the **conditions**: free tier, license, whether your data may be sent out, the computer available.
3. Choose two or three candidates that meet the conditions. Read their model cards.
4. **Test them yourself on your own task.**
5. Among those that can do the job, choose **the smallest and easiest to use**.

## Summary

- The size of a model is its **number of parameters**, and it sets the memory needed. **Quantization** shrinks the size at a small cost in precision.
- Large models are more capable but slow and expensive. **The smallest model that does the job** is a good choice.
- A **benchmark** is a standard test, and a **leaderboard** ranks models by its scores.
- When reading a leaderboard, ask what was measured, whether the questions leaked, who measured, whether the gap means anything, and **whether it resembles your task**.
- The most reliable test is **trying it yourself on your own task**.

Next: [Lab: trying open models](./lab)
