# 1. Open and Closed Models

> 🌐 [한국어판](../lecture-11/open-closed)

We often hear "this model is open", but the phrase means more than one thing. This section starts from what a model is made of and looks at the stages of openness and the gains and losses that come with them.

## 1.1 What is a model made of?

Recalling Week 9, making a large language model takes the following.

| Component | What it is | Analogy (cooking) |
| --- | --- | --- |
| **Architecture and code** | What the network looks like and how to run it | The equipment and the outline of the recipe |
| **Training data** | The text the model read and learned from | The ingredients |
| **Training procedure** | In what order and with what settings it was trained | Heat and timing |
| **Weights** | The billions of numbers obtained as the result of training | The finished dish |

- What is needed to **use** a model is the architecture and the **weights**, just as the finished dish is all you need to eat.
- To **rebuild a model identically or verify it thoroughly**, you need the training data and procedure as well.

## 1.2 Stages of openness

| Stage | What is released | How it is used | What you can do |
| --- | --- | --- | --- |
| **Closed model** | Nothing; you receive only results | Through the company's service or **API** | Send questions and receive answers |
| **Open-weight model** | Architecture and weights | Download and run it yourself | Run it on your own computer, train it further, look inside |
| **Fully open model** | Architecture, weights, training data, training procedure | Download and run it yourself | All of the above, plus rebuilding from scratch and verifying |

- The conversational AI services we have used so far are mostly at the first stage. The model is on the company's computers; we send questions and receive answers.
- What is commonly called an "open model" or "open-source model" is mostly at **the second stage**. You can get the weights but cannot fully know what it was trained on.

::: warning Be careful with the word "open"
**Open source** was originally a term from software, meaning that anyone must be able to inspect, modify, and redistribute it. Models that release only weights and restrict how they may be used are often called "open source", but that differs from the strict meaning. Look at **what was actually released and what is actually permitted**, not at the label.
:::

## 1.3 What is good about openness, and what is worrying

| | Open model | Closed model |
| --- | --- | --- |
| **Performance** | Often below the largest closed models of the same period | The most advanced models are usually closed |
| **Cost** | Free to obtain; you need a computer to run it | Pay as you use; free tiers have limits |
| **My data** | Can be processed entirely on my own computer | What I enter goes to the company's servers |
| **Control** | The model does not change; the same model answers the same input | The company can change or discontinue the model |
| **Looking inside** | The weights can be opened up and studied | The inside cannot be seen |
| **Adapting** | Can be trained further on my own data | Only as far as the company allows |
| **Preventing misuse** | Once released, it is hard to stop anyone from using it in any way | The company can filter out dangerous requests |
| **Ease of use** | Needs installation and setup | Just sign up |

- There is no answer to which is "better". **It depends on the situation.**
  - If you handle material that cannot leave the building, such as patients' medical records, an open model that can run inside the hospital is the right choice. In medical AI, the instructor's research field, this is a very important issue.
  - If you need to solve the hardest problems and the material is not sensitive, a closed model is better.
- There is also a debate about openness itself. One view holds that safety comes from anyone being able to verify and study a model; another holds that letting anyone use a powerful model is dangerous.

## 1.4 Licenses: what is permitted

- Released models, code, and data come with a **license**: the terms that say what you may and may not do.
- "It can be downloaded" is different from "it may be used freely". Even if you can download it, you may not use it in ways the license does not permit.

What to check in a license:

| Question | Examples |
| --- | --- |
| May it be used **commercially**? | Allowed / non-commercial use only |
| May it be **modified**? | Allowed / prohibited |
| May modified versions be **redistributed**? Under what conditions? | Freely / must keep the same license |
| Must the **source be credited**? | Usually required |
| Are there **uses that are forbidden**? | Common in model-specific licenses |

Families of license you will often see:

| Family | Character | Examples |
| --- | --- | --- |
| Permissive | Commercial use and modification are largely free as long as you give credit | MIT, Apache 2.0 |
| Share-alike | If you redistribute a modified version, it must be released under the same license | GPL |
| Non-commercial | May not be used to make money | CC BY-NC |
| Model-specific | Terms written by the company itself; may include restrictions on use or scale | Differs by model |

::: info ✏️ Think about it 11-1 (4 min)
For each of the following three situations, write down whether there is a problem and, if so, what it is.

1. You used a model released under a non-commercial license in the team project (a class assignment).
2. You released an app built with the same model, with advertisements in it.
3. You used a model under a permissive license, but the model's name appears nowhere in your presentation.
:::

::: details Solution
1. **Generally no problem.** A class assignment is not a money-making use. Still, check in the license text that "research and educational purposes" are permitted, and state which model you used.
2. **There is a problem.** Earning revenue from advertisements is commercial use, even if the app itself is free.
3. **There is a problem.** Permissive licenses too mostly require **attribution**. And regardless of the license, the rules of this course (Week 2) require you to state which tools you used.

When in doubt, **read the license text itself.** Do not rely on summaries or on an AI's explanation. A license is a prime example of the content from Week 2 that "AI easily gets wrong, and that it is costly to get wrong".
:::

## Summary

- A model consists of **architecture, training data, training procedure, and weights**. Using it takes the architecture and the weights.
- Openness comes in **stages**. What is usually called an open model has mostly released only its weights.
- An open model can run **on your own computer** and does not change, but it needs installation and its misuse is hard to prevent.
- You may use a model only within what its **license** permits. Check commercial use, modification, redistribution, attribution, and restrictions on use.

Next: [2. Model hubs and model cards](./hub)
