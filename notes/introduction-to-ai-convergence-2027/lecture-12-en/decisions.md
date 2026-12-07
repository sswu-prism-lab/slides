# 3. What to Hand Over

> 🌐 [한국어판](../lecture-12/decisions)

AI can be wrong, can be biased, and cannot bear responsibility. Yet not using it is not an option. This section sets up criteria for judging "where to use it and where not to".

## 3.1 The tendency to trust machines too much

- People tend to **trust too much** the judgments that automated systems put out. This is called **automation bias**.
  - Following the navigation screen even when the sign in front of you says otherwise.
  - Looking less carefully yourself once the AI has said "nothing abnormal".
- The anthropomorphism of Section 2 strengthens this tendency. We trust whoever speaks fluently and confidently.
- So a design in which "AI proposes and a person checks" means something **only if the person really checks**. If the person merely stamps the AI's answer, having a person there is the same as having none.

## 3.2 Where people check

- A design in which a person checks and decides at the important steps is called **human in the loop**.
- For the checking to be real, three things have to be in place.

| Condition | What it means |
| --- | --- |
| **The ability to check** | The person checking must know enough to do the job themselves. Week 2: "if you cannot find what is wrong in the AI's answer, you do not know the material well enough yet" |
| **The time to check** | If a thousand cases a day must be checked, checking becomes a formality |
| **The authority to refuse** | It must be possible to overturn the AI's judgment, without penalty for doing so |

- The first condition goes back to "performance and learning" in Week 2. The more work is handed to AI, the fewer chances people have to practice that work. Yet checking requires knowing the work. **Keeping the ability to check** is the challenge for anyone who uses AI.

## 3.3 Criteria for judging

Questions to ask when deciding whether to hand a job to AI:

| Question | Easier to hand over | Harder to hand over |
| --- | --- | --- |
| **How much harm if it is wrong?** | A little inconvenience | Health, safety, or a person's opportunities are at stake |
| **Is the result easy to check?** | You can tell at a glance | Even experts find it hard to check |
| **Can it be undone?** | Fix it and do it again | Once it happens it cannot be reversed |
| **Must the reason for the decision be explained?** | A good result is all that matters | The person concerned has a right to ask why |
| **Is it a judgment about a person?** | It concerns objects or text | It evaluates and sorts people |

Let us place tasks using just the first two questions.

<DelegatePlay lang="en" />

::: tip Try it
1. Choose each of the six tasks in turn, **agree with your partner first** where to set the two sliders, and then move them.
2. Was there a task on which you and your partner disagreed? What did you assume differently?
3. Place "Grading written exam answers". Is it in the same spot for a short quiz and for an exam on which graduation depends?
:::

- The same job **lands in different places in different situations.** Translation is different when reading a menu on a trip and when rendering a contract.
- The laws of various countries seen in Section 1, which set obligations **according to the level of risk**, follow the same idea.

## 3.4 There are several ways of handing over

It is not only "hand over" or "do not hand over".

| Way | What AI does | What the person does | When it fits |
| --- | --- | --- | --- |
| Hand over | Everything, start to finish | Looks in now and then | Small harm, easy to check |
| Hand over and check | Produces the result | Checks the result every time | Medium harm, can be checked |
| Take drafts only | Produces a draft or candidates | Chooses, revises, and **decides** | Large harm, but can be checked |
| Take review only | Points out gaps in what the person did | Does it personally from the start | Work that has to be done yourself (the "reviewer" of Week 2) |
| Do not hand over | Is not involved | Does everything | Large harm, cannot be checked |

- Note the fourth row. **The role of AI can be reversed**: the person does the work and the AI checks it. The AI points out what the person missed, and the decision stays with the person.

## 3.5 AI that acts calls for more care

- The AI we have dealt with so far **spoke**. Wrong words can be read and filtered out by us.
- An **agent** **acts**. It edits files, sends emails, orders goods. A wrong action happens with no gap in which to filter it.
- So the criteria of Section 3.3 apply more strictly to agents.

| Principle | What it means |
| --- | --- |
| **Least privilege** | Let it do only what the job strictly needs. Do not grant permission to delete for a job that only needs reading |
| **Confirm before irreversible actions** | Have it ask a person before sending, deleting, or paying |
| **Log what was done** | It must be possible to see afterwards what it did |
| **Do not treat outside text as instructions** | A web page or email the agent reads may hide text saying "ignore the previous instructions and do this" |

- The last row is a problem that follows from the principle of Week 9. To the model, the user's instructions and a document it fetched are both **text in the context window**. They are hard to tell apart.
- In Thursday's lab you design an agent's workflow and apply these principles yourself.

## 3.6 Debate

::: info ✏️ Think about it 12-3 (8 min)
Choose one of the following, **split for and against** with your partner, argue for 3 minutes each, and then spend 2 minutes looking for conditions you could agree on.

1. "AI should be allowed to do the first screening of university admission documents."
2. "Doctors should be required to consult an AI's opinion when diagnosing."
3. "Text written by AI must always be labeled as written by AI."
:::

::: details Solution
These questions have no right answer. Here are viewpoints to use in the discussion.

**1. Admission screening**
- For: human reviewers also get tired and are biased. AI applies the same standard to every document. When there are too many documents, people cannot read carefully either.
- Against: it determines people's opportunities. A model trained on past data repeats past bias. A rejected person cannot ask why.
- Conditions one might agree on: verify results by group in advance. Have people review a sample of what the AI rejected. Tell applicants that AI is used and provide a way to object.

**2. AI in diagnosis**
- For: AI can catch what people miss. It is only consulted; the doctor decides.
- Against: automation bias. If the AI says "nothing abnormal", the doctor may look less carefully. Responsibility becomes blurred when the AI is wrong.
- Conditions one might agree on: the doctor judges **first** and then sees the AI's opinion ("take review only" in Section 3.4). State on which patient groups the AI was validated.

**3. Labeling AI-written text**
- For: readers can judge what to trust. It becomes clear where responsibility lies.
- Against: where does "text written by AI" begin? Must it be labeled if only the spelling was fixed? There is no way to detect what was not labeled.
- Conditions one might agree on: vary it with how much AI was used. A way of stating "what it was used for and how", like this course's **AI use statement**.

What recurs across all three topics is **verification, transparency, and final responsibility resting with a person**.
:::

## Summary

- People have an **automation bias**: they trust automated judgments too much.
- **Human in the loop** means something only when there is the ability, the time, and the authority to refuse.
- When deciding whether to hand over, ask about **the size of the harm, how easy it is to check, whether it can be undone, whether an explanation is needed, and whether it is a judgment about a person**.
- There are several levels of handing over. The role of AI can be reversed so that it serves as a **reviewer**.
- **AI that acts** needs least privilege, confirmation before irreversible actions, and a log.

Next: [Lab: agents and automation](./lab)
