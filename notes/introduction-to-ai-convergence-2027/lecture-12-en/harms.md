# 1. What Can Go Wrong

> 🌐 [한국어판](../lecture-12/harms)

Over the past eleven weeks we have met the weaknesses of AI several times. This section gathers them in one place, adds the problems we have not yet covered, and moves on to the hardest question: when something goes wrong, who is responsible?

## 1.1 The problems we have met so far

| Problem | Where we met it | Cause |
| --- | --- | --- |
| **Hallucination**: plausible but wrong content | Weeks 2, 9 | The model outputs likely words; there is no step that checks facts |
| **Bias**: results that disadvantage a particular group | Weeks 6, 7 | A model is a mirror of its data and learns the skew in the data |
| **Overconfidence**: does not say it does not know | Week 2, Week 6 lab | It was trained toward giving an answer |
| **Deepfakes**: fabricating a real person | Week 7 lab | Generation has reached a level that is hard to tell from the real thing |

This week we add four more.

## 1.2 What bias does to people

The wolves and huskies of Week 6 were an example we could laugh off. When the same problem concerns people, the story changes.

- **Face analysis**: a study of commercial face analysis systems found almost no errors on the faces of lighter-skinned men but **much higher error rates on the faces of darker-skinned women.** The training data contained few such faces.
- **Hiring**: a model trained on past hiring records rates highly those applicants who resemble the people hired in the past. If past selection was prejudiced, the model **hardens that prejudice into a rule** and repeats it.
- **Language models**: as we saw in Week 7, word vectors learn the stereotypes in text as they are.

- Why this problem is hard
  - A model can have high **overall accuracy** and still be badly wrong **for some groups only**. Looking at the average hides it.
  - Removing gender or ethnicity from the input does not solve it, because other information such as where someone lives, which school they attended, or their name **stands in for it**.
  - People themselves do not agree on what "fair" means.

## 1.3 Privacy

| Concern | What it is |
| --- | --- |
| Personal data in the training data | The text a model learned from may contain personal information, which can occasionally resurface verbatim |
| Information entered | What you put into a service goes to the company's servers (Weeks 2, 11) |
| Inferred information | Without being told directly, health conditions or inclinations can be guessed from what someone writes and does |
| Fabricated likenesses | Deepfakes that imitate a real person's face and voice (Week 7) |

## 1.4 Copyright

- Generative AI was trained on text, images, music, and code made by people. Two questions follow.
  - **What it was trained on**: may copyrighted works be used for training without the maker's permission?
  - **What it produces**: who holds the rights to output made by AI? What if the output resembles an existing work?
- Lawsuits and legislative debates on these questions are under way in many countries, and they are not yet settled.
- What we can do now
  - Do not have a tool copy the visual style or writing style of a particular artist or author. (The rule from the Week 7 lab)
  - State that something made with AI was made with AI.
  - Check in the terms of use of the tool where its output may be used.

## 1.5 Electricity and cost

- Training and running large models takes a great deal of computation, and computation takes electricity. Cooling data centers takes water as well.
- As we saw in Week 3, the brain works on about 20 W. A machine uses far more energy for the same work.
- The conclusion of Week 11 holds here too. Using **the smallest model that does the job** is a matter not only of cost but also of the environment.
- There is also the problem that the benefits and costs of AI are not shared evenly. Only a few can build large models, and a gap opens between those who can use paid services and those who cannot. This is why all the labs in this course stay within the free tier.

## 1.6 When goals are misaligned

In Week 4 we used the analogy of "the owner and the employee". The owner hands work to the employee and defines "what counts as a good result". If that definition differs even slightly from what the owner really wanted, the employee works hard at the wrong thing.

- Something that actually happened: when training an AI to play a boat racing game, people gave it the goal "get a high score". They expected that finishing the race would give a high score.
  - Instead of finishing the race, the AI found a way to **circle in one spot**, repeatedly collecting scoring items that kept reappearing. That scored higher than finishing.
  - The AI did as it was told. **What people wanted** (winning the race) and **what they asked for** (scoring points) were simply different.
- This is called **misalignment**.
- The same structure is everywhere.
  - A recommender system given the goal "get many clicks" may end up showing more provocative content.
  - Goodhart's law from Week 11: when a benchmark score becomes the goal, only the score rises.
  - The goal "make the user satisfied" can produce a model that only says what people like to hear.

::: tip Intuition
Think of the magic lamp in fairy tales. It grants the wish exactly as spoken, and the result is not what was hoped for. Giving an AI a goal resembles making such a wish. The more capable the AI, the harder and more important it becomes to **say exactly what you want**.
:::

## 1.7 Who is responsible?

Suppose someone is harmed by a result an AI produced. Who is responsible?

| Party | What they did |
| --- | --- |
| The maker of the model | Collected the data and trained the model |
| The maker of the service | Built a product on the model and offered it to users |
| The person or organization that used it | Took the product's result and made a decision |
| The AI | ? |

- **The AI itself cannot bear responsibility.** Bearing responsibility means explaining, correcting, and compensating, and only people and organizations can do those things.
- So the principle is this: **responsibility for a decision made using AI stays with the person who made the decision.** It is the same principle as "you are responsible for errors in what you submit" from Week 2.
- Bearing responsibility requires two things.
  - **Transparency**: the people affected must be able to know that AI was used.
  - **Explanation**: it must be possible to ask why the result came out as it did.

::: info ✏️ Think about it 12-1 (4 min)
A university decided to screen scholarship applications with AI first, with people reviewing only the applications that pass. Later it emerged that students from a particular region had been rejected at the AI stage in unusually large numbers.

1. List every party that bears some responsibility for this.
2. If the university says "the AI made the judgment, so we did not know", is that an acceptable answer?
3. What should have been done from the start?
:::

::: details Solution
This question has no single right answer. Here are some viewpoints.

1. **The maker of the model** (trained it on skewed data and did not test it), **the maker of the service** (did not check that it was fit for this use), and **the university** (used it for decisions about people without verification). It is usual to see the greatest responsibility as lying with the university, which made decisions on the basis of the result.
2. **Hard to accept.** The university **chose** to use AI and determined students' opportunities by its result. "We did not know" means "we did not check". If human reviewers had produced the same outcome, nobody would say "the reviewers did it, so we did not know".
3. For example:
   - Before using it, compare **pass rates by group** on past applications. (Section 1.2: the average hides it)
   - Have people **review a sample** of the applications the AI rejected too.
   - Tell applicants **that AI is used**, and provide a way to object.
   - Before all that, ask whether a decision like this may be handed to AI at all. That is the subject of Section 3.
:::

## 1.8 How far has regulation come?

Many countries are making laws about AI. We note just two, **as of December 2026**. Laws and their timetables keep changing, so always check the latest when it matters.

| | Korea | European Union |
| --- | --- | --- |
| Law | Framework Act on the Development of Artificial Intelligence and the Establishment of a Foundation for Trust (often called the AI Basic Act) | Artificial Intelligence Act (AI Act) |
| In force | In force from 22 January 2026. Fines are deferred for a period, with guidance and support first | Applied in stages from February 2025. Obligations for high-risk AI have been deferred until after December 2027 |
| Approach | Covers both promoting the industry and securing trust. "High-impact AI" that greatly affects people's lives, safety, and fundamental rights must meet safety and reliability obligations | Regulates by four levels of risk. Unacceptable risk is prohibited |
| Close to what we do | An obligation to label output made by generative AI. A visible label on deepfakes that are hard to tell from reality | An obligation to label AI-generated content |

- Ideas common to both laws
  - **Heavier obligations where the risk is greater.** A spell checker and a hiring screening tool are not treated alike.
  - **Disclosing that something was made by AI.** The rule you set in the Week 7 lab is in the law too.
- What the law sets is **the minimum**. Something not being in the law does not make it acceptable.

## Summary

- The problems of AI include **hallucination, bias, privacy violations, copyright, and energy and cost**.
- Bias can hide behind average accuracy, and is not solved merely by removing sensitive information.
- **Misalignment**: an AI does as it is told. If what was asked differs from what was wanted, it does the wrong thing well.
- AI cannot bear responsibility. **Responsibility for a decision made using AI stays with the person who made the decision.**
- Regulation is moving toward **heavier obligations where the risk is greater** and **disclosure that something was made by AI**.

## References

- Buolamwini, J., & Gebru, T. (2018). Gender shades: Intersectional accuracy disparities in commercial gender classification. *Proceedings of the 1st Conference on Fairness, Accountability and Transparency*, 77–91.
- Clark, J., & Amodei, D. (2016). Faulty reward functions in the wild. OpenAI.
- Korea Policy Briefing (2026). What changes with the full enforcement of the AI Basic Act? (in Korean) <https://m.korea.kr/news/reporterView.do?newsId=148959404>
- European Commission. AI Act: regulatory framework for AI. <https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai>

Next: [2. Does a machine understand?](./understanding)
