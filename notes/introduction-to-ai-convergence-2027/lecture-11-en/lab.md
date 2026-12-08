# Lab · Trying Open Models

> 🌐 [한국어판](../lecture-11/lab)

This is the guide for Session B (Thu, 90 min). You look around a model hub, run an open model yourself, and read and summarize a model card. In the second half you test and choose the tools for your project.

## Goals

- Find and try **demos** on a model hub.
- Run **a small open model** yourself in a free notebook environment.
- Read a **model card** and lay out its intended use, limitations, and license.
- Choose the tools for the team project by **testing them on your own task**.

## What you need

- **Model hub**: [Hugging Face](https://huggingface.co/). The list of models is under [Models](https://huggingface.co/models) and the demos under [Spaces](https://huggingface.co/spaces). You can look around without signing up.
- **Free notebook environment**: [Google Colab](https://colab.research.google.com/). A Google account is needed.
- **Model to run**: `HuggingFaceTB/SmolLM2-360M-Instruct`, a small open language model with about 360 million parameters.
- Demos and free environments change often. Check that they work again just before class.

- A web browser
- Your own laptop and a Google account
- Work in pairs. Activity 4 is done in project teams.

## Schedule

| Time | Activity |
| :---: | --- |
| 10 min | Goals and demonstration |
| 20 min | Activity 1: looking around a model hub and trying demos |
| 20 min | Activity 2: running a small model yourself |
| 15 min | Activity 3: reading and summarizing a model card |
| 20 min | Activity 4: testing and choosing project tools |
| 5 min | Preparing the submission |

## Activity 1: looking around a model hub and trying demos (20 min)

1. Open [Models](https://huggingface.co/models) on Hugging Face. In the list of models, find the following.
   - How to filter models **by task** (translation, summarization, image classification, speech recognition, and so on)
   - How to filter models **by language**. How many models support Korean?
2. On [Spaces](https://huggingface.co/spaces), search with the words below, pick **three demos**, and try them one after another. Pick ones whose status is "Running".

| Demo | Search word | What to try |
| --- | --- | --- |
| Translation | translation | Translate one sentence of this week's Korean lecture notes into English. Compare with the English version of the notes |
| Summarization | summarization | Enter one paragraph of the lecture notes. Is anything missing or wrong? |
| Image classification | image classification | Enter a photo of an object on your desk. How does it differ from the classifier you made in Week 6? |

3. For each demo, write down **one thing it did well and one thing it got wrong**.
4. In one sentence, write how it differs from the conversational AI services you have used so far. (Does it do one job or many? Is it fast or slow?)

::: warning Caution
Anyone can build and upload a demo page. Do not enter personal data or sensitive material.
:::

## Activity 2: running a small model yourself (20 min)

You do not write new code. You only **paste the two cells below as they are and run them in order**.

```python
# Cell 1: download the model
from transformers import pipeline
pipe = pipeline("text-generation", model="HuggingFaceTB/SmolLM2-360M-Instruct")
```

```python
# Cell 2: feed in a sentence and get an answer
messages = [{"role": "user", "content": "Explain what a neuron is in two sentences."}]
out = pipe(messages, max_new_tokens=100)
print(out[0]["generated_text"][-1]["content"])
```

1. Create a new notebook in Google Colab and paste the two cells above, one per cell.
2. Run the first cell. It **downloads** the model. Note the size of the downloaded file.
3. Run the second cell. It feeds a sentence to the model and gets the result.
4. **Edit the input sentence yourself** and run again. Test three inputs. Make one of them **Korean**.
5. Write down the following.
   - How large is the downloaded model? Does it match Tuesday's calculation (parameters × bits ÷ 8)?
   - How long did an answer take?
   - How does the quality compare with the answer of a conversational AI service?

::: tip What just happened
This model ran not as a company's service but **inside a computer you borrowed**. The sentence you entered did not go to the company that made the model. This is what "not sending my data out" from Tuesday means.
:::

- If it does not run: **copy the error message exactly** and show it to the teaching assistant or instructor. As you learned in Week 10, say what you did, what you expected, and what actually happened.

## Activity 3: reading and summarizing a model card (15 min)

1. Open the **model card** of the model you ran in Activity 2.
2. Fill in the table below. For items the card does not state, write **"not stated"**.

| Item | What the card says (one or two sentences) |
| --- | --- |
| Intended use | |
| Out of scope | |
| Training data | |
| Evaluation | |
| Limitations and bias | |
| License | |

3. Answer the following two questions.
   - May this model be used in the team project (a class assignment)? Which item supports your answer?
   - What information is **missing from this card that you wish were there**?
4. You may have AI translate or summarize the card. But **check the license item in the original text yourself**.

## Activity 4: testing and choosing project tools (20 min)

Meet in project teams and apply the method of Think about it 11-3 from Tuesday to your own project.

1. Decide on **one** job that AI will do in your project (for example, making quizzes from lecture notes).
2. Prepare **three test inputs** for that job, chosen from the material you will actually use.
3. Test **two** candidate tools with the same prompt. Run each twice.
4. Check the results against the source material and fill in the table.

| Test input | Tool A: wrong / ambiguous | Tool B: wrong / ambiguous |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |

5. Decide which tool to use and write the reason in one sentence. Check the free tier and terms of use as well.
6. Put this table into the project's **verification record**.

## What to submit

1. **Demo record**: one thing done well and one thing wrong for each of the three demos, one per pair
2. **Model card summary table** and the answers to the two questions, one per pair
3. **Tool comparison table** and the reason for your choice, one per project team
4. **AI use statement**: tool, purpose, what I did, errors found

## Looking back

- Where did you feel the difference most between the small model you ran yourself and a conversational AI service?
- Did your view of the model change between before and after reading its model card?
- Does our project really need the largest model?
