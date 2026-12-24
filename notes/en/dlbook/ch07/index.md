---
title: "Chapter 7 Initialization and Signal Propagation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 7</span> Initialization and Signal Propagation {#top}

<span class="dl-lettrine">T</span>he choice of activation function goes on to determine the initialization as well. [Proposition&nbsp;6.6.1](../ch06/6-6.md#prop-6-6-1-gain) was the one-layer version of that coupling, and the map of [Section 6.6.3](../ch06/6-6.md#subsec-6-6-3) showed a misalignment of one notch in scale amplified to twelve orders of magnitude at depth 40. This chapter extends that one-layer computation to the whole depth $L$. What recursion does the variance follow from layer to layer? Can preservation in the forward and in the backward direction be satisfied at the same time, and if not, what must be traded off? And it goes as far as what the variance, a <em>single number</em>, does not control: the whole <em>distribution</em> of the singular values of the Jacobian, the fixed point that the correlation of two inputs forms as it passes through the layers, and the <em>maximum trainable depth</em> set by the speed of convergence to that fixed point.

One feature of this chapter is worth stating in advance. The theories here are among the most beautiful in this book and at the same time among those with <strong>the most demanding premises</strong>: infinite width, no normalization, no residuals, the moment of initialization. Modern architectures violate all four. This chapter therefore takes as much care in writing down the <em>scope</em> of each result as in its derivation. Learning a beautiful theory and knowing how far it applies are two sides of the same study, and [Chapter 8](../ch08/index.md) and [Chapter 9](../ch09/index.md) begin exactly where this theory breaks.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[7.1 How Does the Variance Change from Layer to Layer?](./7-1.md)

<ul>
<li>

[7.1.1 The Forward Variance Recursion and Its Premises](./7-1.md#subsec-7-1-1)

</li>
<li>

[7.1.2 The Backward Variance Recursion and the Incompatibility of the Two Conditions](./7-1.md#subsec-7-1-2)

</li>
<li>

[7.1.3 Variance Computation in a Three-Layer Network](./7-1.md#subsec-7-1-3)

</li>
<li>

[7.1.4 Measuring the Explosion and Vanishing of Activation Variance with Depth](./7-1.md#subsec-7-1-4)

</li>
<li>

[7.1.5 Where the Derivation Breaks Down at Finite Width and with Correlated Inputs](./7-1.md#subsec-7-1-5)

</li>
<li>

[7.1.6 Preserving the Variance versus Preserving the Shape of the Distribution](./7-1.md#subsec-7-1-6)

</li>
<li>

[7.1.7 Computing the Two Variance Recursions in a Network with Changing Widths](./7-1.md#subsec-7-1-7)

</li>
</ul>
</li>
<li>

[7.2 Xavier and He Initialization](./7-2.md)

<ul>
<li>

[7.2.1 Deriving the Forward–Backward Compromise of Xavier Initialization](./7-2.md#subsec-7-2-1)

</li>
<li>

[7.2.2 He Initialization and the Halving of Variance by Rectifying Activations](./7-2.md#subsec-7-2-2)

</li>
<li>

[7.2.3 Conversion to the Uniform Distribution and the Gain Factors of Frameworks](./7-2.md#subsec-7-2-3)

</li>
<li>

[7.2.4 Deriving the Gains of Leaky ReLU and tanh Directly](./7-2.md#subsec-7-2-4)

</li>
<li>

[7.2.5 The Success–Failure Boundary of Deep Networks under Different Initializations](./7-2.md#subsec-7-2-5)

</li>
<li>

[7.2.6 Why There Is No Universal Answer to the Choice between Fan-In and Fan-Out](./7-2.md#subsec-7-2-6)

</li>
<li>

[7.2.7 Why the Biases May Be Set to 0](./7-2.md#subsec-7-2-7)

</li>
<li>

[7.2.8 Computing Gain Factors and the Uniform-Distribution Conversion](./7-2.md#subsec-7-2-8)

</li>
</ul>
</li>
<li>

[7.3 The Jacobian Spectrum and Dynamical Isometry](./7-3.md)

<ul>
<li>

[7.3.1 The Singular-Value Distribution of the Input-Output Jacobian and the Definition of Isometry](./7-3.md#subsec-7-3-1)

</li>
<li>

[7.3.2 A Condition That Matches Only the Mean versus the Whole Spectrum](./7-3.md#subsec-7-3-2)

</li>
<li>

[7.3.3 A Framework for Computing the Spectrum with Free Probability](./7-3.md#subsec-7-3-3)

</li>
<li>

[7.3.4 Comparing the Singular-Value Distributions of Gaussian and Orthogonal Initialization](./7-3.md#subsec-7-3-4)

</li>
<li>

[7.3.5 Why Isometry Is Impossible with Rectifying Activations and Gaussian Initialization](./7-3.md#subsec-7-3-5)

</li>
<li>

[7.3.6 Isometry as an Initial Condition and Its Scope](./7-3.md#subsec-7-3-6)

</li>
</ul>
</li>
<li>

[7.4 The Edge of Chaos and the Maximum Trainable Depth](./7-4.md)

<ul>
<li>

[7.4.1 The Fixed Point of the Correlation Map and Its Derivative](./7-4.md#subsec-7-4-1)

</li>
<li>

[7.4.2 Deriving the Correlation Length and the Claim about Trainable Depth](./7-4.md#subsec-7-4-2)

</li>
<li>

[7.4.3 Gaussian-Integral Expressions of the Coefficients for tanh](./7-4.md#subsec-7-4-3)

</li>
<li>

[7.4.4 The Phase-Transition Curve on the Initialization Plane against the Success or Failure of Training](./7-4.md#subsec-7-4-4)

</li>
<li>

[7.4.5 The Premises of Infinite Width, No Normalization, and No Residuals](./7-4.md#subsec-7-4-5)

</li>
<li>

[7.4.6 The Same Phenomenon We Will Meet Again in Mean-Field Theory](./7-4.md#subsec-7-4-6)

</li>
<li>

[7.4.7 Computing the Coefficients of the Correlation Map and the Correlation Length](./7-4.md#subsec-7-4-7)

</li>
</ul>
</li>
<li>

[7.5 Orthogonal Initialization and Spectral Normalization](./7-5.md)

<ul>
<li>

[7.5.1 The Singular Values of Orthogonal Matrices and How to Generate Them](./7-5.md#subsec-7-5-1)

</li>
<li>

[7.5.2 Semi-Orthogonality and the Delta-Orthogonal Construction of Convolution Kernels](./7-5.md#subsec-7-5-2)

</li>
<li>

[7.5.3 Spectral Normalization and the Convergence of Power Iteration](./7-5.md#subsec-7-5-3)

</li>
<li>

[7.5.4 Comparing the Two Initializations in a Deep tanh Network](./7-5.md#subsec-7-5-4)

</li>
<li>

[7.5.5 The Problem That Orthogonality Is Not Maintained during Training](./7-5.md#subsec-7-5-5)

</li>
<li>

[7.5.6 The Trade-off between Controlling the Lipschitz Constant and Limiting Expressivity](./7-5.md#subsec-7-5-6)

</li>
<li>

[7.5.7 Computing the Convergence Speed of Power Iteration and the Lipschitz Bound](./7-5.md#subsec-7-5-7)

</li>
</ul>
</li>
<li>

[7.6 Vanishing and Exploding Gradients](./7-6.md)

<ul>
<li>

[7.6.1 Two Causes: Activation Saturation and the Weight Spectrum](./7-6.md#subsec-7-6-1)

</li>
<li>

[7.6.2 A Unified Reading through the Lyapunov Exponent](./7-6.md#subsec-7-6-2)

</li>
<li>

[7.6.3 Reproducing the Two Causes Separately](./7-6.md#subsec-7-6-3)

</li>
<li>

[7.6.4 Prescriptions That Depend on the Cause, and the Order of Diagnosis](./7-6.md#subsec-7-6-4)

</li>
<li>

[7.6.5 What Gradient Clipping Treats Is the Symptom](./7-6.md#subsec-7-6-5)

</li>
<li>

[7.6.6 The Aggravation That Repeated Products of the Same Matrix Cause in Recurrent Networks](./7-6.md#subsec-7-6-6)

</li>
</ul>
</li>
<li>

[7.7 Scaling of Residual Branches and Deep Transformers](./7-7.md)

<ul>
<li>

[7.7.1 The Growth of Variance with Accumulated Residual Blocks](./7-7.md#subsec-7-7-1)

</li>
<li>

[7.7.2 Deriving $1/\sqrt{L}$ Scaling and the Zero-Initialization Family](./7-7.md#subsec-7-7-2)

</li>
<li>

[7.7.3 Learnable Scalar Coefficients and the Safety of Zero Initialization](./7-7.md#subsec-7-7-3)

</li>
<li>

[7.7.4 The Stability of Deep Transformers with and without Scaling](./7-7.md#subsec-7-7-4)

</li>
<li>

[7.7.5 The Triangle of Post-LN Instability and Warmup Dependence](./7-7.md#subsec-7-7-5)

</li>
<li>

[7.7.6 Scaling Constants That Must Be Rederived for Each Architecture](./7-7.md#subsec-7-7-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[correlation length](./7-4.md#idx-1)

</li>
</ul>

</div>
