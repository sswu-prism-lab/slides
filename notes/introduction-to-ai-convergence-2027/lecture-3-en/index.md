# W3 · Brain and Computer

> 🌐 [한국어판](../lecture-3/) · Slides: [W3 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-3/) · [W3 (Korean)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-3-ko/)

The history of artificial intelligence does not begin with computers. It begins with **attempts to understand the brain**. This week we look at what a neuron, the cell the brain is made of, actually does; we play with the first mathematical model of a neuron, from 1943; and we follow the story to the birth of the computer and the moment the name "artificial intelligence" appeared.

> Prepared by Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## Today's questions

- What does a single neuron **compute**?
- If we imitate a neuron with mathematics, what can we build, and what can we not build?
- Are the brain and the computer the same kind of machine?

## Schedule

### Session A (Tue, 75 min): lecture

| # | Topic | Key ideas | Time |
| :---: | --- | --- | :---: |
| 0 | Opening | Week 2 review, today's questions | 5 min |
| 1 | [Neurons and synapses](./neuron) | Structure of a neuron, action potential, synapse | 20 min |
| 2 | [The McCulloch–Pitts neuron](./mcculloch-pitts) | Threshold neuron, logic gates, the XOR limit | 25 min |
| 3 | [Turing, computers, and the birth of AI](./turing-and-ai) | Computation, brain vs. computer, Turing test, Dartmouth | 20 min |
| - | Wrap-up | Preview of Thursday's lab | 5 min |

### Session B (Thu, 75 min): lab

| # | Topic | Time |
| :---: | --- | :---: |
| 1 | [Lab: studying with AI](./lab) | 75 min |

::: tip How to use these notes
- **Playground**: change values with the sliders and buttons and experiment.
- **✏️ Think about it**: write your own answer first, then open "Solution" to check.
- **Run it**: press `▶ Run` to execute Python code in your browser (the first run takes a few seconds). You do not need to write code; change a number and run it again.
:::

## Timeline at a glance

| Year | Event | Where this week |
| :---: | --- | --- |
| 1890s | Cajal argues that the brain is made of separate cells (neurons) | Section 1 |
| 1936 | Turing defines the concept of a computing machine | Section 3 |
| 1943 | McCulloch and Pitts publish a mathematical model of the neuron | Section 2 |
| 1945 | Von Neumann writes the design report for a stored-program computer | Section 3 |
| 1949 | Hebb proposes that synapses change with learning | Preview of Week 5 |
| 1950 | Turing publishes a paper asking "Can machines think?" | Section 3 |
| 1952 | Hodgkin and Huxley describe the action potential with equations | Section 1 |
| 1956 | Dartmouth workshop: the field gets the name "artificial intelligence" | Section 3 |
| 1958 | Rosenblatt presents the perceptron, a neuron model that learns | Preview of Week 6 |

## Terms this week

| English | 한국어 | Meaning |
| --- | --- | --- |
| neuron | 뉴런(신경세포) | A brain cell that receives, processes, and passes on signals |
| dendrite | 가지돌기 | A branch that receives signals from other neurons |
| soma (cell body) | 세포체 | The body of the neuron, where incoming signals gather |
| axon | 축삭 | The long fiber that carries the signal away |
| synapse | 시냅스 | The junction where one neuron passes a signal to another |
| action potential (spike) | 활동전위 | The brief, fixed-size electrical signal a neuron sends |
| threshold | 문턱값 | The level at which firing occurs |
| excitatory / inhibitory | 흥분성 / 억제성 | Promoting / preventing firing of the next neuron |
| weight | 가중치 | A number saying how strongly one input counts |
| logic gate | 논리 게이트 | A basic device that takes 0s and 1s and outputs 0 or 1 |
| truth table | 진리표 | A table listing the output for every combination of inputs |
| Turing machine | 튜링 기계 | An imaginary machine devised to define what computation is |
| Turing test | 튜링 테스트 | A test asking whether conversation alone can tell a machine from a person |
| symbolic AI / connectionism | 기호주의 / 연결주의 | Building intelligence from rules and logic / from connections between neurons |
