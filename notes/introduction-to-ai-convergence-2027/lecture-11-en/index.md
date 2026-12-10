# W11 · Open Models and the Ecosystem

> 🌐 [한국어판](../lecture-11/) · Slides: [W11 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-11/) · [W11 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-11-ko/)

So far we have used conversational AI services run by companies. But many AI models are released so that anyone can download them and run them on their own computer. This week we learn what it means for a model to be "open", what to read when choosing an open model, and how to read the leaderboards that claim to tell us "which model is best". It is a week for developing an eye for choosing the tools for your project.

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- When a model is **open**, what exactly has been made open?
- **What do you read** to judge whether a model you have never seen is fit to use?
- Is the model at the top of a leaderboard the best model **for me**?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Week 10 review, today's questions | 5 min |
| 1 | [Open and closed models](./open-closed) | What is released, gains and losses of openness, licenses | 20 min |
| 2 | [Model hubs and model cards](./hub) | Model hubs, reading a model's name, model cards | 20 min |
| 3 | [Size, cost, and leaderboards](./size-and-benchmarks) | Size and memory, large and small models, reading benchmarks | 25 min |
| - | Wrap-up | Preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: trying open models](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: experiment with the buttons and sliders.
- **✏️ Think about it**: write your own answer first, then open "Solution" to check.
:::

## Team project

- This week you **finalize the proposal** and build **the smallest working version**. ([Week 10, Section 3](../lecture-10-en/project))
- This week's lecture can be applied directly when choosing the models and tools for your project.

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| open model | 공개 모델 | A model whose weights anyone can download |
| closed (proprietary) model | 비공개 모델 | A model whose weights are not released and that can be used only as a service |
| open source | 오픈소스 | Released so that anyone can inspect, modify, and redistribute it |
| license | 라이선스 | The terms of permission that say what you may and may not do |
| API | API | The channel through which a program sends requests to another company's model and gets answers |
| model hub | 모델 허브 | A place where released models, data, and demos are gathered |
| model card | 모델 카드 | A document describing a model's intended use, training data, limitations, and so on |
| running locally | 로컬 실행 | Downloading a model and running it yourself on your own computer |
| quantization | 양자화 | Making a model smaller by representing each weight with fewer bits |
| benchmark | 벤치마크 | A standard test made to compare the abilities of models |
| leaderboard | 순위표 | A table ranking models by benchmark scores |
| data contamination | 데이터 오염 | Test questions ending up in the training data |
