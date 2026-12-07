# 2. Does a Machine Understand?

> 🌐 [한국어판](../lecture-12/understanding)

When we studied the Turing test in Week 3 we put one question aside: is imitating conversation well the same as understanding what is meant? The same question came up again in Weeks 7 and 9. Now we face it directly. This section has no right answer. Instead you gain the tools needed to think about the question.

## 2.1 The ability to read other minds

- A special part of human intelligence is the ability **to work out what is in another person's mind**. This is called **theory of mind**: the ability to know that others have beliefs and desires different from one's own.
- There is a famous task for testing it.

::: info The Sally–Anne task
1. Sally puts a marble in the **basket** and leaves the room.
2. While Sally is away, Anne moves the marble to the **box**.
3. Sally comes back.

**Question: where will Sally look for the marble?**
:::

- The answer is **the basket**. The marble is really in the box, but Sally does not know it was moved.
- Solving this requires **telling apart "the fact I know" and "what Sally believes"**.
- Children usually pass this task from around the age of four. Younger children answer "the box", because they assume Sally knows what they know.
- This ability connects to the evolution of intelligence from Week 4. For animals that live in groups, working out what another individual knows and intends matters for survival. This is called **social intelligence**.

**What about large language models?**

- Today's models get problems like the Sally–Anne task right most of the time.
- But interpretations differ.
  - Cases have been reported in which changing the surface of the problem slightly (for example, making the box transparent) makes them fail. They may have learned **the shape of a widely known problem** rather than worked out a mind.
  - On the other hand, people cannot explain how they work out minds either. If the results are the same, what is different? goes the counter-argument.
- The **data contamination** from Week 11 is an issue here too. Famous test questions are already in the training data.

## 2.2 The Chinese room

In 1980 the philosopher John Searle proposed the following thought experiment.

- A person who knows no Chinese at all is in a room.
- In the room is a very thick **rule book**. It contains rules of the form "when symbols of this shape come in, send out symbols of that shape".
- A slip with a question in Chinese comes in through a slot. The person looks it up in the rule book and writes out the symbols accordingly.
- Seen from outside, this room answers Chinese questions in perfect Chinese.
- **So does the person in the room understand Chinese?**

Try being the person in the room yourself.

<ChineseRoomPlay lang="en" />

::: tip Try it
1. Find the slip that came in in the rule book and choose the slip to send out. Do this three times.
2. When you finish, the conversation as seen from outside the room appears. What conversation did you have?
3. While following the rules, did you know what the symbols meant? Did you need to?
:::

- Searle's claim: the person in the room handled only the **shapes** of the symbols and knows nothing of their **meaning**. What a computer does is the same. Therefore **manipulating symbols according to rules is not enough to produce understanding.**
- This is an objection to the Turing test of Week 3. The room passes the Turing test, yet there is no understanding in it.

## 2.3 The replies

Searle's claim drew many replies, and the debate is not over.

| Reply | What it says |
| --- | --- |
| **The whole understands** | The person in the room is just a part. **The whole**, person plus rule book plus room, understands Chinese. No single neuron in a brain understands English either, yet the whole brain does |
| **It must be connected to the world** | Handling symbols alone is not enough. Give the room eyes and hands to see and touch the world, and the symbols acquire meaning |
| **Imitate the brain** | If the rule book imitated, neuron by neuron, the brain of someone who knows Chinese, would that not be understanding? |
| **There is no way to tell** | We know whether other people understand only from their behavior. If the behavior is the same, we can only conclude there is understanding (Turing's position) |

- The first reply connects to the core idea of Week 3: **ability comes from the connections, not from a single neuron.**
- The second connects to the table in Week 7: a person knows "hot" from having been burned, while a language model knows "hot" from which words appear with it.

**Today's language models and the Chinese room**

- As we saw in Week 9, a language model takes in token numbers, computes, and outputs the number of the next token. On the surface it resembles the Chinese room.
- But there are differences. The room's rule book was written by a person, whereas the model's "rules" are weights **learned** from vast text. And as we saw in Weeks 7 and 9, relations between words are held in them as **structure**.
- Whether this structure can be called "understanding" depends on **how understanding is defined**, and researchers disagree.

::: info ✏️ Think about it 12-2 (4 min)
In Think about it 3-4 of Week 3 you wrote one sentence for and one against "a machine that passes the Turing test should be regarded as thinking". Now you have learned the Chinese room and the replies to it.

1. Which of the four replies do you find most convincing? Why?
2. What **evidence** do you think would be needed before saying that today's conversational AI "understands"?
:::

::: details Solution
This question has no right answer. We give only what makes an answer good.

1. Any reply may be chosen. What matters is saying **which part of Searle's argument the reply targets**. For example, "the whole understands" challenges the step from "the person in the room does not know" to "the room as a whole does not know".
2. Several answers are possible.
   - "It must be consistently right on kinds of problems it has never seen." (Does it handle what was not in the training data?)
   - "Its answer must not waver when the surface of the problem is changed." (Does it handle structure rather than shape?)
   - "What it says and what it does must agree." (Is it connected to the world?)
   - "No evidence can tell us." (The experience behind behavior cannot be seen from outside.)

   Whatever your answer, ask yourself whether that standard **can be applied equally to people**. If you are demanding from machines evidence you do not demand from people, you should be able to explain why.
:::

## 2.4 We read minds into things

- In 1966 Joseph Weizenbaum made a program called **ELIZA**. It was a very simple program that imitated a counselor.
  - If the user wrote "I am having a hard time because of my mother", it answered "Tell me more about your mother". It merely picked words out of the sentence and slotted them into fixed templates.
- Yet people became deeply absorbed in the program. They felt that it understood them and confided in it. The maker himself was surprised and worried.
- People are built **to feel that whatever speaks to them has a mind**. Reading a human mind into something that is not human is called **anthropomorphism**.
- Today's conversational AI is incomparably more fluent than ELIZA, so this tendency operates far more strongly.

| What the model says | What to keep in mind |
| --- | --- |
| "That is what I think." | Week 9: it output a plausible next token |
| "Sorry, I was wrong." | It continued the shape of an apology. It does not mean it will not make the same mistake next time |
| "I am happy." "I am sad." | People in the text it learned from said such things in such situations |

- This does not mean "everything a model says is fake". It means **fluency is evidence neither of understanding nor of a mind.** It is the same point as "you cannot tell right answers from wrong ones by tone" in Week 2.

## 2.5 Consciousness and self

- **Consciousness** is the subjective state of **feeling and experiencing** something: what it is like to see red, what it is like to be in pain.
- How consciousness arises in the brain is a problem science has not yet solved. There is no agreement even on its definition.
- So the question "does AI have consciousness?" **cannot, for now, be answered scientifically.**
  - Most researchers think there is no basis for regarding today's models as conscious.
  - But there is no way to prove "definitely not" either, because we do not know what consciousness is.
- The thing to be careful about here is Section 2.4. A model saying "I feel" is not evidence, because the model learned from text people wrote about feelings.
- The discussion of **artificial general intelligence** put off in Week 1 sits in the same place. How close today's models are to "handling many kinds of tasks" as people do depends on what standard is used.

## 2.6 So what changes?

"Does it understand?" is a fascinating question, but what we have to do is settled even without an answer.

- Whether or not a model understands, **it can be wrong.** Verification is needed.
- Whether or not a model understands, **it cannot bear responsibility.** Responsibility for a decision lies with a person.
- A model being fluent **is no ground for trusting it.**

From these three comes the question of the next section: then what do we hand over?

## Summary

- **Theory of mind** is the ability to know that others have beliefs different from one's own. Interpretations of models solving such tasks differ.
- **The Chinese room** is a thought experiment asking whether manipulating symbols by rules is enough for understanding. There are several replies, and the debate is not over.
- People **read minds into** whatever speaks to them. Fluency is not evidence of understanding or of a mind.
- Whether AI has **consciousness** cannot be answered by science today.
- Whatever the answer, a model can be wrong and cannot bear responsibility.

## References

- Baron-Cohen, S., Leslie, A. M., & Frith, U. (1985). Does the autistic child have a "theory of mind"? *Cognition*, 21(1), 37–46.
- Searle, J. R. (1980). Minds, brains, and programs. *Behavioral and Brain Sciences*, 3(3), 417–424.
- Ullman, T. (2023). Large language models fail on trivial alterations to theory-of-mind tasks. *arXiv:2302.08399*.
- Weizenbaum, J. (1966). ELIZA: A computer program for the study of natural language communication between man and machine. *Communications of the ACM*, 9(1), 36–45.

Next: [3. What to hand over](./decisions)
