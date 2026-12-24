---
title: "Chapter 33 What Classical Theory Cannot Explain"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 33</span> What Classical Theory Cannot Explain {#top}

<span class="dl-lettrine">W</span>hat should we do when practice achieves what theory failed to predict? [Part 6](../index.md#part6) starts from that question.

The situation is this. Statistical learning theory was beautifully completed in the late twentieth century. It measures the capacity of a model family, uses that capacity to bound the gap between training error and test error, and says that a large capacity leads to overfitting. This theory was not wrong. <strong>Its theorems are still true today.</strong> The problem lies elsewhere. When those theorems are applied to today’s neural networks, <strong>the bound exceeds 1.</strong> Since the generalization gap of the 0-1 loss is at most 1 by definition, such a bound says nothing at all.

This chapter describes that gap honestly. It treats four things in turn: what the bias–variance decomposition was assuming ([Section 33.1](./33-1.md)), why uniform convergence bounds become vacuous ([Section 33.2](./33-2.md)), what exactly the random-label experiment brought down ([Section 33.3](./33-3.md)), and where the counterexample called double descent stands ([Section 33.4](./33-4.md)). The second half is about the alternatives: conditions under which a model interpolates and still generalizes ([Section 33.5](./33-5.md)), bounds that actually give values below 1 ([Section 33.6](./33-6.md)), approaches that bypass uniform convergence ([Section 33.7](./33-7.md)), and how to compare all of these with measurements ([Section 33.8](./33-8.md)).

Let us settle one thing in advance. <strong>This chapter does not claim that “deep learning has no theory.”</strong> That conclusion does not follow from the evidence this chapter presents, and this book explicitly blocks that leap in [Section 33.3.6](./33-3.md#subsec-33-3-6). What collapsed is <em>a particular kind of explanation</em>, namely the attempt to explain generalization by the capacity of the model family alone. Sorting out what did not collapse is the real content of this chapter, and the clues that survive become the starting point of [Chapter 34](../ch34/index.md).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[33.1 The Bias–Variance Decomposition and Its Premises](./33-1.md)

<ul>
<li>

[33.1.1 Deriving the Squared-Error Decomposition and What the Expectation Is Over](./33-1.md#subsec-33-1-1)

</li>
<li>

[33.1.2 The Decomposition Fails for the 0-1 Loss](./33-1.md#subsec-33-1-2)

</li>
<li>

[33.1.3 Three Meanings of “Bias”](./33-1.md#subsec-33-1-3)

</li>
<li>

[33.1.4 Computing the Two Terms for Polynomial Regression](./33-1.md#subsec-33-1-4)

</li>
<li>

[33.1.5 Reproducing the U-Shaped Curve, and Following It to Where It Breaks](./33-1.md#subsec-33-1-5)

</li>
<li>

[33.1.6 The U-Shaped Curve as a Product of the Classical Setting](./33-1.md#subsec-33-1-6)

</li>
<li>

[33.1.7 Variance over Data Draws and Variance over Seeds](./33-1.md#subsec-33-1-7)

</li>
</ul>
</li>
<li>

[33.2 The Vacuous Bounds of VC Dimension and Rademacher Complexity](./33-2.md)

<ul>
<li>

[33.2.1 The General Form of the Uniform Convergence Bound and the Definitions of Two Complexities](./33-2.md#subsec-33-2-1)

</li>
<li>

[33.2.2 Computing Directly That the Bound for Deep Networks Exceeds 1](./33-2.md#subsec-33-2-2)

</li>
<li>

[33.2.3 Norm-Based Bounds and Why They Are Still Loose](./33-2.md#subsec-33-2-3)

</li>
<li>

[33.2.4 Bound Values with Actual Model Sizes and Sample Counts](./33-2.md#subsec-33-2-4)

</li>
<li>

[33.2.5 Comparing Several Bounds with the Measured Generalization Gap](./33-2.md#subsec-33-2-5)

</li>
<li>

[33.2.6 Distinguishing Worst-Case Guarantees from Explanations of Actual Cases](./33-2.md#subsec-33-2-6)

</li>
<li>

[33.2.7 The Possibility That the Uniform Convergence Approach Itself Fails](./33-2.md#subsec-33-2-7)

</li>
</ul>
</li>
<li>

[33.3 What the Random-Label Memorization Experiment Brought Down](./33-3.md)

<ul>
<li>

[33.3.1 The Experimental Design and a Precise Statement of the Conclusion](./33-3.md#subsec-33-3-1)

</li>
<li>

[33.3.2 Separating the Explanations That Were Hit from Those That Survived](./33-3.md#subsec-33-3-2)

</li>
<li>

[33.3.3 The Difference in Training Time as the First Evidence of Implicit Bias](./33-3.md#subsec-33-3-3)

</li>
<li>

[33.3.4 A Logical Statement of the Propositions This Experiment Refutes](./33-3.md#subsec-33-3-4)

</li>
<li>

[33.3.5 Time to Reach Zero Error and Test Accuracy versus the Randomization Fraction](./33-3.md#subsec-33-3-5)

</li>
<li>

[33.3.6 Blocking the Leap to “Deep Learning Has No Theory”](./33-3.md#subsec-33-3-6)

</li>
<li>

[33.3.7 Three Places That Use the Same Experiment from Different Angles](./33-3.md#subsec-33-3-7)

</li>
</ul>
</li>
<li>

[33.4 Double Descent—Three Axes of Model Size, Epochs, and Data Size](./33-4.md)

<ul>
<li>

[33.4.1 Double Descent on Three Axes and the Location of the Interpolation Threshold](./33-4.md#subsec-33-4-1)

</li>
<li>

[33.4.2 Why Noise Is Amplified in the Minimum-Norm Solution](./33-4.md#subsec-33-4-2)

</li>
<li>

[33.4.3 The Pathology at the Threshold, Explained by the Condition Number and the Smallest Singular Value](./33-4.md#subsec-33-4-3)

</li>
<li>

[33.4.4 Computing the Variance near the Threshold](./33-4.md#subsec-33-4-4)

</li>
<li>

[33.4.5 Reproducing Double Descent on Each of the Three Axes](./33-4.md#subsec-33-4-5)

</li>
<li>

[33.4.6 Double Descent Disappears with Proper Regularization](./33-4.md#subsec-33-4-6)

</li>
<li>

[33.4.7 Stating the Conditions Required for Claims of Data-Size Double Descent](./33-4.md#subsec-33-4-7)

</li>
</ul>
</li>
<li>

[33.5 Why Generalization Happens Even in the Interpolation Regime](./33-5.md)

<ul>
<li>

[33.5.1 Formalizing Benign Overfitting and the Spectral Conditions for It to Hold](./33-5.md#subsec-33-5-1)

</li>
<li>

[33.5.2 The Risk Decomposition of the Minimum-Norm Interpolator and the Mechanism of Noise Absorption](./33-5.md#subsec-33-5-2)

</li>
<li>

[33.5.3 Why the Dimension Must Be High While the Effective Dimension Is Low](./33-5.md#subsec-33-5-3)

</li>
<li>

[33.5.4 The Risk Expressed through the Feature Covariance Spectrum](./33-5.md#subsec-33-5-4)

</li>
<li>

[33.5.5 The Boundary between Benign and Harmful as a Function of the Spectral Decay Rate](./33-5.md#subsec-33-5-5)

</li>
<li>

[33.5.6 Benign Overfitting Holds Only under Specific Conditions](./33-5.md#subsec-33-5-6)

</li>
<li>

[33.5.7 The Scope of Results Obtained in Linear and Kernel Settings](./33-5.md#subsec-33-5-7)

</li>
</ul>
</li>
<li>

[33.6 PAC-Bayes Bounds and Nonvacuous Bounds](./33-6.md)

<ul>
<li>

[33.6.1 Statement and Proof of the Theorem](./33-6.md#subsec-33-6-1)

</li>
<li>

[33.6.2 Narrowing the Posterior and Exploiting Compressibility](./33-6.md#subsec-33-6-2)

</li>
<li>

[33.6.3 The Correspondence between Compression-Based Bounds and Minimum Description Length](./33-6.md#subsec-33-6-3)

</li>
<li>

[33.6.4 Obtaining Actual Bound Values with a Gaussian Prior and Posterior](./33-6.md#subsec-33-6-4)

</li>
<li>

[33.6.5 Actually Computing a Nonvacuous Bound for a Small Network](./33-6.md#subsec-33-6-5)

</li>
<li>

[33.6.6 Distinguishing Nonvacuousness from the Ability to Predict Rankings](./33-6.md#subsec-33-6-6)

</li>
<li>

[33.6.7 Choosing the Prior from the Data Invalidates the Bound](./33-6.md#subsec-33-6-7)

</li>
</ul>
</li>
<li>

[33.7 Bounds Based on Algorithmic Stability](./33-7.md)

<ul>
<li>

[33.7.1 The Definition of Uniform Stability and a Proof That It Implies Generalization](./33-7.md#subsec-33-7-1)

</li>
<li>

[33.7.2 Stability Constants of SGD in the Convex and Nonconvex Cases](./33-7.md#subsec-33-7-2)

</li>
<li>

[33.7.3 A Route That Bypasses Uniform Convergence](./33-7.md#subsec-33-7-3)

</li>
<li>

[33.7.4 Computing the Stability Constant in the Strongly Convex Setting](./33-7.md#subsec-33-7-4)

</li>
<li>

[33.7.5 The Fundamental Limit of Bounds That Grow with the Number of Steps](./33-7.md#subsec-33-7-5)

</li>
<li>

[33.7.6 The Problem That the Stability Assumption Itself Is Hard to Verify](./33-7.md#subsec-33-7-6)

</li>
</ul>
</li>
<li>

[33.8 How to Compare Generalization Bounds with Measurements](./33-8.md)

<ul>
<li>

[33.8.1 Designing the Comparison Protocol and the Perspective of Rank Correlation](./33-8.md#subsec-33-8-1)

</li>
<li>

[33.8.2 Measures That Did and Did Not Correlate in a Large-Scale Empirical Study](./33-8.md#subsec-33-8-2)

</li>
<li>

[33.8.3 Correlation versus Causation, and the Need for Interventional Experiments](./33-8.md#subsec-33-8-3)

</li>
<li>

[33.8.4 Constructing a Measure with High Correlation but No Causal Role](./33-8.md#subsec-33-8-4)

</li>
<li>

[33.8.5 Rank Correlations between Several Complexity Measures and the Generalization Gap](./33-8.md#subsec-33-8-5)

</li>
<li>

[33.8.6 The Trap of Correlations That Do Not Control for Confounders](./33-8.md#subsec-33-8-6)

</li>
<li>

[33.8.7 Goodhart’s Law When a Complexity Measure Is Used as a Regularizer](./33-8.md#subsec-33-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[benign overfitting](./33-5.md#idx-7)

</li>
<li>

[bias–variance decomposition](./33-1.md#idx-1)

</li>
<li>

[bias–variance decomposition](./33-1.md#idx-2)

</li>
<li>

[double descent](./33-4.md#idx-5)

</li>
<li>

[interpolation threshold](./33-4.md#idx-6)

</li>
<li>

[PAC-Bayes bound](./33-6.md#idx-8)

</li>
<li>

[Rademacher complexity](./33-2.md#idx-3)

</li>
<li>

[uniform stability](./33-7.md#idx-9)

</li>
<li>

[VC dimension](./33-2.md#idx-4)

</li>
</ul>

</div>
