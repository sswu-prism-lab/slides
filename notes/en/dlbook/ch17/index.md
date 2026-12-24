---
title: "Chapter 17 Conditional Computation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 17</span> Conditional Computation {#top}

<span class="dl-lettrine">T</span>hat <strong>every parameter takes part in the computation</strong> for every input seems an obvious premise. Whether in convolution, attention, or graph neural networks, easy inputs and hard inputs, prose tokens and formula tokens use exactly the same amount of computation along exactly the same path. This chapter treats designs that break that premise. The motivation is the simple arithmetic of scaling. The knowledge of a model grows with the number of parameters, but the cost grows with the number of parameters <em>that take part in computation</em>, so if the two can be separated, capacity alone can be increased while computation stays the same.

There are two axes of separation. The first axis is <strong>which parameters to use</strong>. Its implementation is the mixture of experts, which places several copies of a subnetwork (experts) in a layer and selects only a few of them for each input; we define it in [Section 17.1](./17-1.md), and in [Section 17.2](./17-2.md), [Section 17.3](./17-3.md), and [Section 17.4](./17-4.md) we dissect in turn the three diseases peculiar to this design (routing collapse, the nondifferentiability of selection, and dropped tokens). The second axis is <strong>how long to compute</strong>, implemented by the early exiting and adaptive computation time of [Section 17.5](./17-5.md). The last section, [Section 17.6](./17-6.md), is the bill. The conditions under which the reduction in operations that conditional computation promises turns into a real reduction in time are narrower than one would think, and by computing that gap we promote to a principle a lesson repeated throughout Part&nbsp;3. Part of the fun of this chapter is meeting other places of this book (the straight-through estimator of [Section 5.5.7](../ch05/5-5.md#subsec-5-5-7), the discrete latent variables of [Chapter 26](../ch26/index.md)) in the problem of reconciling the discrete operation of selection with gradient learning ([Section 17.3](./17-3.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[17.1 Mixture of Experts and Routing](./17-1.md)

<ul>
<li>

[17.1.1 Definition of a Layer Made of a Router and Experts](./17-1.md#subsec-17-1-1)

</li>
<li>

[17.1.2 Separating Total and Active Parameters](./17-1.md#subsec-17-1-2)

</li>
<li>

[17.1.3 The Choice of Routing Unit and Load-Balancing Properties](./17-1.md#subsec-17-1-3)

</li>
<li>

[17.1.4 Computing Routing Probabilities and Outputs in a Small Example](./17-1.md#subsec-17-1-4)

</li>
<li>

[17.1.5 Comparison with Dense Models Matched in Active Parameters](./17-1.md#subsec-17-1-5)

</li>
<li>

[17.1.6 The Expectations the Name “Expert” Creates](./17-1.md#subsec-17-1-6)

</li>
<li>

[17.1.7 The Problem That the Axis of Comparison Decides the Conclusion](./17-1.md#subsec-17-1-7)

</li>
<li>

[17.1.8 Computing Top-$k$ Routing and Filling In the Two Parameter Ledgers](./17-1.md#subsec-17-1-8)

</li>
</ul>
</li>
<li>

[17.2 Routing Collapse and the Load-Balancing Loss](./17-2.md)

<ul>
<li>

[17.2.1 The Feedback in Which Selection and Learning Reinforce Each Other](./17-2.md#subsec-17-2-1)

</li>
<li>

[17.2.2 What the Load-Balancing Loss Actually Minimizes](./17-2.md#subsec-17-2-2)

</li>
<li>

[17.2.3 Suppressing the Size of Router Logits, and Its Numerical Motivation](./17-2.md#subsec-17-2-3)

</li>
<li>

[17.2.4 Collapse Fixed Points and Stability in a Two-Expert Model](./17-2.md#subsec-17-2-4)

</li>
<li>

[17.2.5 Usage Distribution and Performance versus the Balance-Loss Coefficient](./17-2.md#subsec-17-2-5)

</li>
<li>

[17.2.6 The Conflict between the Auxiliary Loss and the Main Objective](./17-2.md#subsec-17-2-6)

</li>
<li>

[17.2.7 Imbalance Is Not in Itself Pathology](./17-2.md#subsec-17-2-7)

</li>
<li>

[17.2.8 The Value of the Balance Loss and Judging the Stability of Collapse Dynamics](./17-2.md#subsec-17-2-8)

</li>
</ul>
</li>
<li>

[17.3 Circumventing the Nondifferentiability of Top-$k$ Routing](./17-3.md)

<ul>
<li>

[17.3.1 The Standard Workaround: Letting Gradients Flow by Multiplying by Gate Values](./17-3.md#subsec-17-3-1)

</li>
<li>

[17.3.2 The Relation to the Straight-Through Estimator, and Its Bias](./17-3.md#subsec-17-3-2)

</li>
<li>

[17.3.3 Three Alternatives and What Each Gives Up](./17-3.md#subsec-17-3-3)

</li>
<li>

[17.3.4 Checking That No Gradient Goes to Unselected Experts](./17-3.md#subsec-17-3-4)

</li>
<li>

[17.3.5 Degree of Discretization and Training Stability versus Temperature](./17-3.md#subsec-17-3-5)

</li>
<li>

[17.3.6 The Structure by Which Initial Bias Becomes Entrenched](./17-3.md#subsec-17-3-6)

</li>
<li>

[17.3.7 The Training–Inference Mismatch Created by Noise Injection](./17-3.md#subsec-17-3-7)

</li>
</ul>
</li>
<li>

[17.4 Capacity Factors and Dropped Tokens](./17-4.md)

<ul>
<li>

[17.4.1 Fixed Buffers Arising from the Requirement of Static Tensor Shapes](./17-4.md#subsec-17-4-1)

</li>
<li>

[17.4.2 Three Ways to Handle Excess Tokens](./17-4.md#subsec-17-4-2)

</li>
<li>

[17.4.3 Computing Capacity and Wasted Memory](./17-4.md#subsec-17-4-3)

</li>
<li>

[17.4.4 Drop Rate, Memory, and Performance versus the Capacity Factor](./17-4.md#subsec-17-4-4)

</li>
<li>

[17.4.5 Dropped Tokens Skipping Layers, and Reproducibility](./17-4.md#subsec-17-4-5)

</li>
<li>

[17.4.6 The Return of the Pathology in Which Batch Composition Changes Individual Predictions](./17-4.md#subsec-17-4-6)

</li>
<li>

[17.4.7 Filling In the Ledgers of Dropping and Waste by Sweeping the Capacity Factor](./17-4.md#subsec-17-4-7)

</li>
</ul>
</li>
<li>

[17.5 Early Exiting and Adaptive Computation Time](./17-5.md)

<ul>
<li>

[17.5.1 Which Parameters to Use, and How Long to Compute](./17-5.md#subsec-17-5-1)

</li>
<li>

[17.5.2 Formulating Halting Probabilities and a Differentiable Expectation](./17-5.md#subsec-17-5-2)

</li>
<li>

[17.5.3 The Risk of Deciding to Exit by Uncalibrated Confidence](./17-5.md#subsec-17-5-3)

</li>
<li>

[17.5.4 Expected Computation and Its Variance from Per-Layer Exit Probabilities](./17-5.md#subsec-17-5-4)

</li>
<li>

[17.5.5 The Pareto Curve of Computation versus Accuracy across Thresholds](./17-5.md#subsec-17-5-5)

</li>
<li>

[17.5.6 Per-Sample Variation in Computation and Batch Processing Efficiency](./17-5.md#subsec-17-5-6)

</li>
<li>

[17.5.7 Intermediate-Layer Representations and Optimization for the Final Prediction](./17-5.md#subsec-17-5-7)

</li>
<li>

[17.5.8 The Architectural Version of Inference-Time Compute Scaling](./17-5.md#subsec-17-5-8)

</li>
<li>

[17.5.9 Computing Expected Computation and the Batch Maximum from Halting Probabilities](./17-5.md#subsec-17-5-9)

</li>
</ul>
</li>
<li>

[17.6 The Gap between Sparse Activation and Actual Throughput](./17-6.md)

<ul>
<li>

[17.6.1 Computing the Communication Cost of Expert Parallelism](./17-6.md#subsec-17-6-1)

</li>
<li>

[17.6.2 The Memory-Bandwidth Cost of Reading Expert Weights](./17-6.md#subsec-17-6-2)

</li>
<li>

[17.6.3 The Problem That Weight Reuse Becomes Impossible in Inference](./17-6.md#subsec-17-6-3)

</li>
<li>

[17.6.4 Judging the Bottleneck by the Ratio of Communication to Computation](./17-6.md#subsec-17-6-4)

</li>
<li>

[17.6.5 Three Curves That Diverge with the Number of Experts](./17-6.md#subsec-17-6-5)

</li>
<li>

[17.6.6 Doubting Speed Claims That Do Not State Their Conditions](./17-6.md#subsec-17-6-6)

</li>
<li>

[17.6.7 The Principle That Theoretical Complexity Is Only a Proxy for Speed](./17-6.md#subsec-17-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[balance loss](./17-2.md#idx-3)

</li>
<li>

[mixture of experts](./17-1.md#idx-1)

</li>
<li>

[MoE](./17-1.md#idx-2)

</li>
</ul>

</div>
