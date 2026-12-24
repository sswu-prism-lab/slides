---
title: "Chapter 35 Lazy Training and Feature Learning"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 35</span> Lazy Training and Feature Learning {#top}

<span class="dl-lettrine">T</span>hat the algorithm chooses the solution has been confirmed from several angles. But one question remains: <strong>how does a neural network differ from a kernel machine?</strong> If, when there are very many parameters, the training of a neural network reduces to linear regression on fixed features, then the ‘choice made by the algorithm’ that [Chapter 34](../ch34/index.md) talked about would in the end also be summed up by a single kernel.

This chapter deals with when that reduction holds and when it breaks. The answer is surprisingly clear. <strong>The reduction holds exactly in a particular limit, and in that limit feature learning disappears by definition.</strong> So the question becomes not “is a neural network a kernel?” but <strong>“how far is this training from that limit?”</strong> Half of this chapter is about how to measure that distance, and the other half is about what that distance changes.

The order is as follows. We first define the tangent kernel and derive the reduction to kernel regression ([Section 35.1](./35-1.md)). We then deal with linearization, the exact condition for the reduction ([Section 35.2](./35-2.md)), and read from the spectrum what is learned first when the kernel is fixed ([Section 35.3](./35-3.md)). The second half turns to practice: indicators for identifying the lazy regime ([Section 35.4](./35-4.md)), $\mu$P, the most useful tool this theory has produced ([Section 35.5](./35-5.md)), and tasks that can be solved only with feature learning ([Section 35.6](./35-6.md)).

One thing should be noted in advance. <strong>The theory of this chapter contains an unusually large number of results that would be classified as ‘theorems’ in [Table 34.2](../ch34/34-8.md#tab-34-8-7-status) of [Chapter 34](../ch34/index.md).</strong> The results about the infinite-width limit are proved theorems, and their conditions are stated explicitly. The problem lies elsewhere. <strong>Those conditions do not hold in practical training.</strong> How to handle a situation in which a theorem is true but does not apply is the skill this chapter practices.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[35.1 Definition of the Neural Tangent Kernel](./35-1.md)

<ul>
<li>

[35.1.1 Definition and Derivation of the Reduction to Kernel Regression](./35-1.md#subsec-35-1-1)

</li>
<li>

[35.1.2 Determinism in the Infinite-Width Limit and Invariance during Training](./35-1.md#subsec-35-1-2)

</li>
<li>

[35.1.3 Computing the Kernel of a Two-Layer Network by Hand](./35-1.md#subsec-35-1-3)

</li>
<li>

[35.1.4 Measuring How the Kernel Varies with Width at Finite Width](./35-1.md#subsec-35-1-4)

</li>
<li>

[35.1.5 There Is No Such Thing as “the” Kernel](./35-1.md#subsec-35-1-5)

</li>
<li>

[35.1.6 Feature Learning Disappears the Moment Training Reduces to Kernel Regression](./35-1.md#subsec-35-1-6)

</li>
</ul>
</li>
<li>

[35.2 Linearization in the Infinite-Width Limit](./35-2.md)

<ul>
<li>

[35.2.1 When the First-Order Expansion Is Valid, and How Fast Its Error Vanishes](./35-2.md#subsec-35-2-1)

</li>
<li>

[35.2.2 The Difference between the Initialization Limit and the Training Limit](./35-2.md#subsec-35-2-2)

</li>
<li>

[35.2.3 The Parameterization Changes the Limit Itself](./35-2.md#subsec-35-2-3)

</li>
<li>

[35.2.4 Computing the Relative Parameter Shift as a Function of Width](./35-2.md#subsec-35-2-4)

</li>
<li>

[35.2.5 Comparing the Linearization Error at Each Width with the Theoretical Convergence Rate](./35-2.md#subsec-35-2-5)

</li>
<li>

[35.2.6 What the Gap between the Linearized Model and the Actual Network Means](./35-2.md#subsec-35-2-6)

</li>
<li>

[35.2.7 The Limited Implications of Infinite-Width Theory for Finite-Width Practice](./35-2.md#subsec-35-2-7)

</li>
</ul>
</li>
<li>

[35.3 The Order of Learning Set by the NTK Spectrum](./35-3.md)

<ul>
<li>

[35.3.1 In Kernel Regression, Components with Large Eigenvalues Are Learned First](./35-3.md#subsec-35-3-1)

</li>
<li>

[35.3.2 The Theoretical Basis of Spectral Bias and the Frequency Principle](./35-3.md#subsec-35-3-2)

</li>
<li>

[35.3.3 The Relation between Kernel Eigenfunctions and the Data Distribution](./35-3.md#subsec-35-3-3)

</li>
<li>

[35.3.4 Confirming That the Eigenfunctions Are Fourier Modes under the Uniform Distribution](./35-3.md#subsec-35-3-4)

</li>
<li>

[35.3.5 Comparing the Learning Speed of Each Frequency Component with the Spectral Prediction](./35-3.md#subsec-35-3-5)

</li>
<li>

[35.3.6 Spectral Bias Depends on the Data Distribution](./35-3.md#subsec-35-3-6)

</li>
<li>

[35.3.7 Order Predictions Are Valid Only in the Lazy Regime](./35-3.md#subsec-35-3-7)

</li>
</ul>
</li>
<li>

[35.4 Criteria for Identifying the Lazy Regime—Parameter Shift and Its Limits](./35-4.md)

<ul>
<li>

[35.4.1 Relative Shift and Kernel Change: Why the Two Indicators Must Be Read Together](./35-4.md#subsec-35-4-1)

</li>
<li>

[35.4.2 Formalizing the Factors That Create Laziness](./35-4.md#subsec-35-4-2)

</li>
<li>

[35.4.3 Laziness Indicators and Final Performance](./35-4.md#subsec-35-4-3)

</li>
<li>

[35.4.4 Computing How the Shift Scales with Width](./35-4.md#subsec-35-4-4)

</li>
<li>

[35.4.5 A Map of Regimes on the Width–Learning-Rate Plane](./35-4.md#subsec-35-4-5)

</li>
<li>

[35.4.6 The Kernel Can Change Even When the Shift Is Small](./35-4.md#subsec-35-4-6)

</li>
<li>

[35.4.7 Where Actual Large-Scale Training Lies](./35-4.md#subsec-35-4-7)

</li>
</ul>
</li>
<li>

[35.5 $\mu$P and Hyperparameter Transfer across Widths](./35-5.md)

<ul>
<li>

[35.5.1 Definition and Derivation of the Maximal Update Parameterization](./35-5.md#subsec-35-5-1)

</li>
<li>

[35.5.2 The Calculation Showing Why Transfer Fails in the Standard Parameterization](./35-5.md#subsec-35-5-2)

</li>
<li>

[35.5.3 The Transfer Procedure and Quantifying the Search Cost Saved](./35-5.md#subsec-35-5-3)

</li>
<li>

[35.5.4 Deriving the Proper Per-Layer Learning-Rate Scale with Width](./35-5.md#subsec-35-5-4)

</li>
<li>

[35.5.5 Checking Whether the Optimal Learning Rate Moves as the Width Grows](./35-5.md#subsec-35-5-5)

</li>
<li>

[35.5.6 It Concerns Width, and Other Axes Are Separate Problems](./35-5.md#subsec-35-5-6)

</li>
<li>

[35.5.7 Getting the Implementation Details Wrong Makes the Effect Disappear Entirely](./35-5.md#subsec-35-5-7)

</li>
</ul>
</li>
<li>

[35.6 The Conditions for Crossing into the Feature-Learning Regime](./35-6.md)

<ul>
<li>

[35.6.1 The Scale Parameter That Separates the Two Regimes, and Its Interactions](./35-6.md#subsec-35-6-1)

</li>
<li>

[35.6.2 Sample-Complexity Lower Bounds for Kernel Methods and a Theoretical Separation](./35-6.md#subsec-35-6-2)

</li>
<li>

[35.6.3 The Dynamics of Feature Learning Seen through the Information Exponent and Stepwise Learning](./35-6.md#subsec-35-6-3)

</li>
<li>

[35.6.4 Estimating the Sample Complexity of Kernel Methods for Single-Index Models](./35-6.md#subsec-35-6-4)

</li>
<li>

[35.6.5 Confirming a Task That Is Solved Only in the Feature-Learning Regime](./35-6.md#subsec-35-6-5)

</li>
<li>

[35.6.6 Distinguishing “Cannot Explain” from “Useless”](./35-6.md#subsec-35-6-6)

</li>
<li>

[35.6.7 A Continuous Boundary between Regimes, Not a Dichotomy](./35-6.md#subsec-35-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[frequency principle](./35-3.md#idx-7)

</li>
<li>

[infinite-width limit](./35-1.md#idx-2)

</li>
<li>

[information exponent](./35-6.md#idx-15)

</li>
<li>

[kernel change](./35-4.md#idx-9)

</li>
<li>

[laziness constant](./35-4.md#idx-10)

</li>
<li>

[lazy regime](./35-4.md#idx-11)

</li>
<li>

[linearized model](./35-2.md#idx-3)

</li>
<li>

[maximal update parameterization](./35-5.md#idx-13)

</li>
<li>

[Mercer decomposition](./35-3.md#idx-8)

</li>
<li>

[neural tangent kernel](./35-1.md#idx-1)

</li>
<li>

[NTK parameterization](./35-2.md#idx-4)

</li>
<li>

[rich regime](./35-4.md#idx-12)

</li>
<li>

[sample complexity lower bound](./35-6.md#idx-14)

</li>
<li>

[single-index model](./35-6.md#idx-16)

</li>
<li>

[spectral bias](./35-3.md#idx-6)

</li>
<li>

[standard parameterization](./35-2.md#idx-5)

</li>
</ul>

</div>
