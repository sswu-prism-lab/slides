---
title: "Chapter 6 Activation Functions and Nonlinearity"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 6</span> Activation Functions and Nonlinearity {#top}

<span class="dl-lettrine">B</span>ackpropagation carries the learning signal by multiplying local derivatives layer by layer. If we look back at what those local derivatives actually were, everything that remains once the $W^{\top}$ of the linear layers is set aside is the derivative $\phi'$ of a nonlinear function that we <em>chose to insert</em>. This chapter is about that choice. Starting from why nonlinearity must be there at all (without it, depth cannot increase expressivity), we follow, through the lens of derivatives, why the sigmoid and tanh withdrew from hidden layers, what ReLU solved and what it newly broke (dead neurons), and by what logic modern standards such as GELU and SwiGLU came to take their place. Two honest conclusions of this chapter are worth stating in advance. First, the activation function is a component <strong>designed as a single unit with</strong> initialization and normalization, not an independent hyperparameter ([Section 6.6](./6-6.md); all of [Chapter 7](../ch07/index.md) unfolds this sentence). Second, the performance differences among hidden activations are smaller than the literature suggests, whereas the choice of output activation is far more critical than its reputation ([Section 6.4](./6-4.md) and [Section 6.7](./6-7.md)). Where to spend one’s effort follows from this contrast.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[6.1 Why Nonlinearity Is Needed](./6-1.md)

<ul>
<li>

[6.1.1 The Equivalence of Composed Linear Layers and the Nature of Expressivity](./6-1.md#subsec-6-1-1)

</li>
<li>

[6.1.2 The Nonconvex Landscape of Deep Linear Networks and Stepwise Learning Curves](./6-1.md#subsec-6-1-2)

</li>
<li>

[6.1.3 Saddle Points Created by the Rank Constraint in a Two-Layer Linear Network](./6-1.md#subsec-6-1-3)

</li>
<li>

[6.1.4 Observing That Directions with Larger Singular Values Are Learned First](./6-1.md#subsec-6-1-4)

</li>
<li>

[6.1.5 Why Polynomial Activations Are Excluded from Universal Approximation](./6-1.md#subsec-6-1-5)

</li>
<li>

[6.1.6 Distinguishing Statements of Expressivity from Statements of Learnability](./6-1.md#subsec-6-1-6)

</li>
</ul>
</li>
<li>

[6.2 Saturating Activations: The Sigmoid and tanh](./6-2.md)

<ul>
<li>

[6.2.1 Closed-Form Derivatives and Maximum Slopes of the Two Activations](./6-2.md#subsec-6-2-1)

</li>
<li>

[6.2.2 Vanishing Gradients from the Repeated Product of Derivatives](./6-2.md#subsec-6-2-2)

</li>
<li>

[6.2.3 Zero-Centeredness and the Coupling of Gradient Signs](./6-2.md#subsec-6-2-3)

</li>
<li>

[6.2.4 Zigzag Update Trajectories Caused by Sign Coupling](./6-2.md#subsec-6-2-4)

</li>
<li>

[6.2.5 Comparing Layerwise Gradient Norms Across Activations](./6-2.md#subsec-6-2-5)

</li>
<li>

[6.2.6 Where the Sigmoid Is Still the Standard](./6-2.md#subsec-6-2-6)

</li>
<li>

[6.2.7 Why Losses Should Take Logits Directly](./6-2.md#subsec-6-2-7)

</li>
<li>

[6.2.8 Computing the Attenuation Factor and Sign Coupling of Saturating Activations](./6-2.md#subsec-6-2-8)

</li>
</ul>
</li>
<li>

[6.3 ReLU and Its Family—The Dead Neuron Problem](./6-3.md)

<ul>
<li>

[6.3.1 Scale Symmetry from Piecewise Linearity and Positive Homogeneity](./6-3.md#subsec-6-3-1)

</li>
<li>

[6.3.2 Conditions for Dead Neurons and the Impossibility of Recovery](./6-3.md#subsec-6-3-2)

</li>
<li>

[6.3.3 What Leaky ReLU, PReLU, and ELU Each Aimed At](./6-3.md#subsec-6-3-3)

</li>
<li>

[6.3.4 Initialization Variance and the Fraction of Dead Neurons](./6-3.md#subsec-6-3-4)

</li>
<li>

[6.3.5 Tracking the Fraction of Dead Neurons Across Learning Rates](./6-3.md#subsec-6-3-5)

</li>
<li>

[6.3.6 Why Unstructured Sparsity Is Not a Computational Gain](./6-3.md#subsec-6-3-6)

</li>
<li>

[6.3.7 The Vanishing Second Derivative of Piecewise Linear Functions](./6-3.md#subsec-6-3-7)

</li>
<li>

[6.3.8 Hand Calculations of Scale Symmetry and the Probability of Death](./6-3.md#subsec-6-3-8)

</li>
</ul>
</li>
<li>

[6.4 Smooth Gating Activations: GELU, SiLU, and Swish](./6-4.md)

<ul>
<li>

[6.4.1 The Stochastic-Gate Interpretation and Derivation of GELU](./6-4.md#subsec-6-4-1)

</li>
<li>

[6.4.2 The Approximate Relation Between SiLU and GELU, and the ReLU Limit](./6-4.md#subsec-6-4-2)

</li>
<li>

[6.4.3 What Non-Monotonicity in the Negative Region Does](./6-4.md#subsec-6-4-3)

</li>
<li>

[6.4.4 Results of a Controlled Experiment That Changes Only the Activation](./6-4.md#subsec-6-4-4)

</li>
<li>

[6.4.5 Confusing the Gain from Swapping Activations with the Tuning Budget](./6-4.md#subsec-6-4-5)

</li>
<li>

[6.4.6 Accidents Born of Mismatched Approximate and Exact Implementations](./6-4.md#subsec-6-4-6)

</li>
<li>

[6.4.7 Situations That Actually Require Smoothness](./6-4.md#subsec-6-4-7)

</li>
</ul>
</li>
<li>

[6.5 Gating Units: GLU, SwiGLU, and GeGLU](./6-5.md)

<ul>
<li>

[6.5.1 Definition of the GLU and the Second-Order Terms of Multiplicative Interaction](./6-5.md#subsec-6-5-1)

</li>
<li>

[6.5.2 Calculating the Hidden-Dimension Adjustment That Matches the Parameter Budget](./6-5.md#subsec-6-5-2)

</li>
<li>

[6.5.3 Decision Boundaries of Multiplicative Gating Versus Additive Units](./6-5.md#subsec-6-5-3)

</li>
<li>

[6.5.4 Comparing an MLP and a Gating Unit at the Same Parameter Budget](./6-5.md#subsec-6-5-4)

</li>
<li>

[6.5.5 The Meaninglessness of Comparisons That Do Not Match Parameter Counts](./6-5.md#subsec-6-5-5)

</li>
<li>

[6.5.6 The Lineage of Gating: From Recurrent Gates to Routing](./6-5.md#subsec-6-5-6)

</li>
<li>

[6.5.7 Calculations for Budget-Matched Gating Units](./6-5.md#subsec-6-5-7)

</li>
</ul>
</li>
<li>

[6.6 Coupling the Activation Function with Initialization and Normalization](./6-6.md)

<ul>
<li>

[6.6.1 The Gain of an Activation and the Origin of the He Initialization Constant](./6-6.md#subsec-6-6-1)

</li>
<li>

[6.6.2 The Fixed Point of Self-Normalization and Its Conditions](./6-6.md#subsec-6-6-2)

</li>
<li>

[6.6.3 Tracking Activation Variance and Gradient Variance Together](./6-6.md#subsec-6-6-3)

</li>
<li>

[6.6.4 When Self-Normalization Breaks and What It Teaches](./6-6.md#subsec-6-6-4)

</li>
<li>

[6.6.5 Why the Activation and the Initialization Must Change Together](./6-6.md#subsec-6-6-5)

</li>
<li>

[6.6.6 Hand Calculations of Activation Gains and Initialization Constants](./6-6.md#subsec-6-6-6)

</li>
</ul>
</li>
<li>

[6.7 Pairing Output-Layer Activations with Losses](./6-7.md)

<ul>
<li>

[6.7.1 The Three-Way Correspondence of Output Activation, Distributional Assumption, and Loss](./6-7.md#subsec-6-7-1)

</li>
<li>

[6.7.2 Positive Parameter Outputs and Numerical Safeguards](./6-7.md#subsec-6-7-2)

</li>
<li>

[6.7.3 Designing the Output Layer of a Mixture Density Network](./6-7.md#subsec-6-7-3)

</li>
<li>

[6.7.4 When Output-Layer Saturation Actually Becomes a Disease](./6-7.md#subsec-6-7-4)

</li>
<li>

[6.7.5 The Common Bug of Applying the Activation Twice](./6-7.md#subsec-6-7-5)

</li>
<li>

[6.7.6 Why Leave a Margin in the Target Normalization Range](./6-7.md#subsec-6-7-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[activation gain](./6-6.md#idx-9)

</li>
<li>

[dead neurons](./6-3.md#idx-6)

</li>
<li>

[deep linear network](./6-1.md#idx-1)

</li>
<li>

[double-application bug](./6-7.md#idx-12)

</li>
<li>

[gated linear unit](./6-5.md#idx-8)

</li>
<li>

[mixture density network](./6-7.md#idx-11)

</li>
<li>

[piecewise linearity](./6-3.md#idx-4)

</li>
<li>

[positive homogeneity](./6-3.md#idx-5)

</li>
<li>

[self-normalization](./6-6.md#idx-10)

</li>
<li>

[sign coupling](./6-2.md#idx-3)

</li>
<li>

[unstructured sparsity](./6-3.md#idx-7)

</li>
<li>

[zero-centeredness](./6-2.md#idx-2)

</li>
</ul>

</div>
