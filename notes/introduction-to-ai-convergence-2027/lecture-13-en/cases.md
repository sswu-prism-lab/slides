# 1. AI Convergence in Practice

> 🌐 [한국어판](../lecture-13/cases)

In Week 1 we called AI convergence "combining AI with field knowledge to solve the field's problems". At that point we passed over it with a single table. Now you know how a model learns and where it goes wrong. With those eyes we look at three cases again.

## 1.1 Science: a fifty-year-old problem

- Most of the work in our bodies is done by **proteins**. A protein is a chain of amino acids strung in a line, and this chain folds into a particular three-dimensional shape. **The shape is the function.**
- The order of the amino acids is easy to find out. But working out **what shape the chain folds into** was very hard.
  - Determining the structure of one protein by experiment could take months or years.
  - Computing the shape from the order alone was a major open problem in biology for half a century.
- In 2020 the deep learning model **AlphaFold** reached accuracy close to that of experiment at the protein structure prediction competition.
- Since then, predicted structures for more than 200 million proteins have been released, and researchers around the world use them for free.
- The researchers who led this work received the **2024 Nobel Prize in Chemistry**.

Let us take this case apart with what we have learned so far.

| Element | In the case of AlphaFold | Where we learned it |
| --- | --- | --- |
| **The problem was clear** | The input (amino-acid order) and the output (3D structure) are well defined | Week 10: the spec |
| **There was data** | About 170,000 structures that scientists had determined by experiment and made public over decades | Week 6: the three ingredients |
| **There was a test** | A competition held every two years on structures not yet published. The questions cannot leak in advance | Week 11: a benchmark without data contamination |
| **Field knowledge went in** | The biological knowledge that amino acids which change together in evolution lie close together was built into the model's design | Week 1: the ability to understand a field |
| **Verification continues** | A prediction is a hypothesis. Important structures are still confirmed by experiment | Week 2: verify outside the AI |

::: tip Something to notice
This success does not belong to AI alone. Without the experimental scientists who determined structures one by one over decades **and made them available to everyone**, there would have been no data to learn from. And without the people who steadily ran a fair **test**, progress could not have been measured.
:::

## 1.2 Medicine: AI that reads the brain

- There are ways of measuring the activity of the brain from outside the body.

| Method | What it measures | Strength | Limit |
| --- | --- | --- | --- |
| **EEG** | Electrical signals at the surface of the head | Fast, at the scale of thousandths of a second. Cheap and simple | Hard to tell which region a signal came from. Noisy |
| **fMRI** | Changes in blood flow by brain region | Shows in detail which regions are active | Slow, at the scale of seconds. The equipment is large and expensive |

- These signals carry information about the state of the brain. But they are too complex and subtle to read by eye.
- Research applies deep learning to them, to find signs of brain disease early or to assist diagnosis. This is the instructor's research field.

The instructor's lab (PRISM Lab) studies **deep representation learning algorithms for the analysis of biomedical data**. A few of the studies listed on the lab website that connect to this course:

<div class="fig">
<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aic/prism-research-overview.png" alt="Overview of the PRISM Lab research: biomedical data, deep representation learning, downstream tasks" />
<div class="cap">Overview of the PRISM Lab research. From left: biomedical data, deep representation learning, downstream tasks.</div>
</div>

| Topic | What is done | Connection to this course |
| --- | --- | --- |
| **Representation learning for EEG** | Building methods that learn useful features by themselves, even from EEG with no labels | Learning from data with few labels (Week 6; pretraining in Week 9) |
| **Brain–computer interfaces** | When reading a person's intention from EEG, selecting the useful signals and classifying them | [Section 2](./bci) of this week |
| **Sleep and drowsiness** | Using EEG to divide sleep into stages and to find signs of sleep apnea or fatigue | Supervised and unsupervised learning that reads a state from a signal (Weeks 5 and 6) |
| **Brain imaging and genes** | Using brain images and genetic information together to find signs of brain disease | Handling several kinds of information together (multimodal, Week 7) |
| **Functional MRI** | Finding early signs of cognitive decline in the relations between brain regions | The fMRI above |

- The subjects differ but the question is the same: **how can something reliable be learned from data that is scarce, noisy, and different for every person?**
- The list of papers and recent news are on the [lab website](https://sswu-prism-lab.github.io/).

**Why AI is especially hard in medicine**

| Difficulty | What it is | Where we learned it |
| --- | --- | --- |
| Data is scarce | Obtaining one patient's data takes great cost and consent. It is nothing like millions of photos | Week 6: data |
| People differ | The shape and signals of the brain differ from person to person and from one hospital's equipment to another's. A model that worked in one hospital may fail in another | Week 6: generalization |
| Bias is dangerous | If data from a particular age, sex, or ethnicity is scarce, misdiagnosis rises in that group | Week 12: bias |
| The data cannot leave | Medical records are the most sensitive personal data | Week 11: open models and running locally |
| Reasons must be given | Doctor and patient need to know "why was it judged so?" | Week 12: explanation and responsibility |
| Mistakes do great harm | A missed disease, an unnecessary treatment | Week 12: criteria for handing over |

- So medical AI is designed **to assist doctors, not to replace them**. In the table of Week 12, it sits at "take drafts only" or "take review only".
- And before it is used on actual patients it must pass **validation** on data from several hospitals and **approval** by the authorities.

## 1.3 Industry: data from the factory

- In a factory that makes products such as semiconductors, countless sensors record temperature, pressure, time, and so on without pause through hundreds of process steps.
- What can be done with this data
  - **Predicting defects**: find products that will be defective from process data alone, before final inspection.
  - **Finding causes**: when defects increase, narrow down which of hundreds of steps is the cause.
  - **Detecting equipment anomalies**: notice signs that differ from normal before a machine breaks down.

**Difficulties in industry**

| Difficulty | What it is |
| --- | --- |
| Defects are rare | Most products are normal and very few are defective. Answering "all normal" already gives high accuracy. It is easy to be fooled by the single number called accuracy |
| The environment changes | Replacing equipment or revising a process changes the nature of the data. This is the "changing environment" of Week 4. The model has to be retrained continually |
| The shop floor must accept it | Even if the model says "this machine is abnormal", it is useless unless the engineers on site trust it and act |
| The data is a company secret | It cannot be sent out |

- The first row is the same problem as "the average hides it" in Week 12. **What is measured** often matters more than the model.

## 1.4 The process the three cases share

The fields differ, but the process is the same.

| Step | What is done | The ability mainly needed |
| :---: | --- | --- |
| 1 | **Define the problem**: whose problem is it, and what changes if it is solved? | Field knowledge |
| 2 | **Gather and examine the data**: what is there, what is missing, where is it skewed? | Field knowledge + AI |
| 3 | **Build the model** | AI |
| 4 | **Validate**: does it work on unseen data and under other conditions? | AI + field knowledge |
| 5 | **Put it into the field**: who uses it, when, and how? What happens when it is wrong? | Field knowledge |
| 6 | **Monitor and revise**: when the environment changes, do it again | Both |

- Step 3, building the model, is **one of six steps**. It has the same shape as the software process of Week 10.
- As AI advances, step 3 gets easier. The share of the other steps, **defining the problem, validating, and putting it into the field**, grows.
- Your team project went through this process too, on a small scale.

::: info ✏️ Think about it 13-1 (4 min)
A hospital announces, "The AI we built diagnoses lung disease with 97% accuracy." Write down **five things to ask** before trusting and using this number. Draw on everything you have learned so far.
:::

::: details Solution
For example:

1. **What data was it tested on?** Data from the same hospital as the training data, or from a different one? (Week 6: training and test, generalization)
2. **What fraction of the patients actually had the disease?** If only 3 in 100 have it, answering "all normal" already gives 97%. (Section 1.3)
3. **How does it do by group?** Does accuracy differ by age or sex? (Week 12: bias hidden by the average)
4. **What kind of errors are the 3%?** Missing a disease that is there, or reporting one that is not? The harm of the two mistakes differs.
5. **Who measured it?** The makers themselves, or an independent body? (Week 11: reading leaderboards)

More to ask: who uses it and how in actual care, who is responsible when it is wrong, has it been approved by the authorities.

**A single number is not an answer but the start of the questions.**
:::

## Summary

- **AlphaFold** is a case in which a clear problem, public data, a fair test, and field knowledge came together to solve a long-standing problem in science.
- **Medical AI** has scarce data, differences between people, and great harm when wrong. It is designed to assist doctors.
- In **industrial AI** the issues are rare defects, a changing environment, and trust on the shop floor.
- In any field the process is **define the problem → data → model → validate → field → monitor**, and the model is one step of it.
- **A single number is not an answer but the start of the questions.**

## References

- Jumper, J., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature*, 596, 583–589.
- Varadi, M., et al. (2022). AlphaFold Protein Structure Database: Massively expanding the structural coverage of protein-sequence space with high-accuracy models. *Nucleic Acids Research*, 50(D1), D439–D444.

Next: [2. Connecting brain and computer](./bci)
