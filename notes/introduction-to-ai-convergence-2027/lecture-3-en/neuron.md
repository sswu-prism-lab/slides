# 1. Neurons and Synapses

> 🌐 [한국어판](../lecture-3/neuron)

To imitate the brain, we first need to know what it is made of and what its parts do. The goal of this section is to reduce the complicated biology of a neuron to one line: **"add, compare, send"**.

## 1.1 The brain is made of cells

- Until the late 19th century, what the brain is made of was an open dispute.
  - Camillo Golgi: the brain is one continuous web.
  - Santiago Ramón y Cajal: the brain is made of separate, individual cells.
- Cajal supported his claim by observing brain tissue with a staining method that Golgi had developed. The two shared the 1906 Nobel Prize in Physiology or Medicine.
- These individual cells are **neurons**.
  - The human brain has about 86 billion neurons (Azevedo et al., 2009).
  - One neuron connects to thousands of others. The number of connection points in the whole brain is estimated to be on the order of 100 trillion.

::: tip Intuition
If the brain is made of separate cells rather than one web, we can understand it by splitting the problem in two: **how one part behaves** and **how the parts are connected**. Artificial neural networks stand on exactly this idea.
:::

## 1.2 Structure of a neuron

<div class="fig">
<svg viewBox="0 0 560 190" style="width:100%;max-width:36rem;color:var(--vp-c-text-1);" role="img" aria-label="Structure of a neuron: dendrites, soma, axon, axon terminals">
<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<path d="M150 95 L95 50 M120 70 L85 78 M150 95 L80 105 M150 95 L100 150 M118 126 L88 128 M108 60 L112 32" />
<circle cx="170" cy="95" r="28" fill="var(--vp-c-bg-soft)" />
<path d="M198 95 L420 95" stroke-width="4" />
<path d="M420 95 L470 55 M420 95 L478 95 M420 95 L470 135" />
</g>
<g fill="currentColor"><circle cx="472" cy="53" r="5" /><circle cx="482" cy="95" r="5" /><circle cx="472" cy="137" r="5" /></g>
<g font-size="13" fill="currentColor" text-anchor="middle">
<text x="80" y="178">dendrites (input)</text>
<text x="190" y="178">soma (sum)</text>
<text x="310" y="80">axon (carry)</text>
<text x="470" y="178">axon terminals (output)</text>
</g>
<g fill="none" stroke="var(--vp-c-brand-1)" stroke-width="2"><path d="M30 120 L62 120 M54 114 L62 120 L54 126" /><path d="M500 120 L532 120 M524 114 L532 120 L524 126" /></g>
</svg>
<div class="cap">

Figure 3.1 · Structure of a neuron. The signal flows from left to right.

</div>
</div>

| Part | What it does | Analogy |
| --- | --- | --- |
| **Dendrite** | Receives signals sent by other neurons | Input terminal |
| **Soma** (cell body) | Gathers the received signals | Adder |
| **Axon** | Carries the signal over a distance | Wire |
| **Axon terminal** | Hands the signal to the next neuron | Output terminal |

- A neuron sends signals in **one direction**: dendrite → soma → axon → next neuron.

## 1.3 The action potential: all or none

- The inside of a neuron is at a lower voltage than the outside. At rest it is about −70 mV; this is the **resting potential**.
- When signals arrive from other neurons, this voltage moves up and down a little.
- If the voltage crosses a **threshold** (about −55 mV), the neuron produces a signal in which the voltage shoots up and falls back within about a thousandth of a second. This is the **action potential**, or **spike**.
- Two properties of the action potential
  - **All or none**: above threshold, a spike of the same size always comes out; below threshold, nothing comes out. There is no half spike.
  - **Strength is coded by rate**: a stronger stimulus does not make the spike bigger; it makes spikes come **more often**.
- In 1952 Hodgkin and Huxley measured the voltage in the giant axon of the squid and described with equations how the action potential arises. They received the Nobel Prize in 1963.

::: tip Intuition
Think of the flush handle on a toilet. Press it lightly and nothing happens. Press it past a certain point and the water flushes, but pressing harder does not flush more water. And until the tank refills, you cannot flush again for a moment. A neuron likewise cannot fire again for a short time right after a spike.
:::

::: info ✏️ Think about it 3-1 (3 min)
A neuron receives a stimulus just above threshold and produces 10 spikes per second. If the stimulus is made much stronger, which of the following changes? Give a reason.

(a) Each spike gets larger.
(b) The number of spikes increases.
(c) Both change.
:::

::: details Solution
- The answer is **(b)**.
- The action potential is all or none, so its size does not change. The strength of the stimulus is expressed by **how many times per second the neuron fires**.
- This resembles a digital signal. Each signal is only "present (1) / absent (0)", and the information is carried by the **pattern** of those signals. This is the basis for the model in Section 2 treating a neuron's output as 0 or 1.
:::

## 1.4 The synapse: between neuron and neuron

- The axon terminal of one neuron and the dendrite of the next do not touch. There is a very narrow gap between them, and this junction is called a **synapse**.
- How a signal crosses a synapse
  1. An action potential arrives at the axon terminal.
  2. The terminal releases a chemical called a **neurotransmitter** into the gap.
  3. Receptors on the next neuron take up the chemical, and that neuron's voltage changes.
- Two kinds of synapse
  - **Excitatory**: raises the next neuron's voltage and promotes firing.
  - **Inhibitory**: lowers the next neuron's voltage and prevents firing.
- Synapses **differ in strength.** Some have a large effect on the next neuron; others have almost none.
- And this strength **changes with experience.** That is the physical basis of learning and memory. We return to it in Week 5.

## 1.5 What a neuron does, in one line

From the point of view of computation, everything above reduces to this.

| Step | Biology | Computation |
| :---: | --- | --- |
| 1 | Signals arrive at many synapses; each has its own strength and is excitatory or inhibitory | Multiply each input by a **weight** (positive or negative) |
| 2 | The signals gather in the soma | **Add** them all |
| 3 | Whether the voltage crosses threshold decides firing | **Compare** with the threshold |
| 4 | Spike if it does, silence if not | Output **1 or 0** |

- These four steps are the whole of the model that McCulloch and Pitts built in 1943.
- A real neuron is of course far more complex. The timing of incoming signals, their position on the dendrite, and many chemicals all matter. The model keeps **only what was judged essential for computation**.

## Summary

- The brain consists of about 86 billion **neurons**, connected by **synapses**.
- A neuron gathers incoming signals and produces an **action potential** when the threshold is crossed.
- The action potential is **all or none**. Strength is coded by rate, not size.
- Synapses are excitatory or inhibitory, differ in strength, and change with experience.
- As a computing device, a neuron **multiplies by weights and adds, compares with a threshold, and outputs 1 or 0**.

## References

- Azevedo, F. A. C., et al. (2009). Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain. *Journal of Comparative Neurology*, 513(5), 532–541.
- Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology*, 117(4), 500–544.

Next: [2. The McCulloch–Pitts neuron](./mcculloch-pitts)
