---
title: "Chapter 25 A Map of Generative Models"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 25</span> A Map of Generative Models {#top}

<span class="dl-lettrine">E</span>very generative model is a different answer to a single question: <strong>how should an intractable distribution be broken into a chain of tractable ones?</strong> Autoregression breaks it by position, diffusion by noise level, flows by a chain of invertible transformations, VAEs by latent variables, and GANs indirectly, through a discriminator. We place this sentence on the first page of [Part 5](../index.md#part5) and collect it again in [Section 32.7](../ch32/32-7.md).

This chapter is a map that sets those five answers side by side. We derive the individual families one at a time from [Chapter 26](../ch26/index.md) on; here we first settle <em>what can be compared and what cannot</em>. There is a reason for this order. Generative models are <strong>harder to evaluate</strong> than the objects of any other field, and if one learns the families without understanding the evaluation tools, one cannot use what one has learned.

If [Part 4](../index.md#part4) contended with “the measurement makes the conclusion,” the first chapter of [Part 5](../index.md#part5) contends with the generative-model version of that problem. There is one difference. In [Part 4](../index.md#part4), running one more control settled most cases. Here it does not. <strong>The practice of ranking by FID alone has no single metric to replace it.</strong> All we can do is unfold the one number into several axes and state explicitly what each axis sees and what it does not.

The chapter is organized as follows. [Section 25.1](./25-1.md) divides the families by whether the density can be computed, and [Section 25.2](./25-2.md) measures the three axes of sampling cost, likelihood, and latent representation. [Section 25.3](./25-3.md) treats what FID and IS each miss, and [Section 25.4](./25-4.md) how to unfold that into precision and recall. [Section 25.5](./25-5.md) treats the two directions of KL behind the objective of every generative model, and [Section 25.6](./25-6.md) the phenomenon of generative models memorizing their training data.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[25.1 Explicit and Implicit Densities](./25-1.md)

<ul>
<li>

[25.1.1 Three Classes](./25-1.md#subsec-25-1-1)

</li>
<li>

[25.1.2 What Becomes Possible When the Density Is Known](./25-1.md#subsec-25-1-2)

</li>
<li>

[25.1.3 What Each Family Needs, in a Table](./25-1.md#subsec-25-1-3)

</li>
<li>

[25.1.4 In High Dimensions, Likelihood Disagrees with Perceptual Quality](./25-1.md#subsec-25-1-4)

</li>
<li>

[25.1.5 The Classification Is Blurring](./25-1.md#subsec-25-1-5)

</li>
</ul>
</li>
<li>

[25.2 The Three-Way Trade-Off among Sampling, Likelihood, and Latent Representation](./25-2.md)

<ul>
<li>

[25.2.1 The Three Axes and the Placement on Them](./25-2.md#subsec-25-2-1)

</li>
<li>

[25.2.2 NFE—The Cost Unit Shared by All of Part 5](./25-2.md#subsec-25-2-2)

</li>
<li>

[25.2.3 Counting the Cost of Each Family](./25-2.md#subsec-25-2-3)

</li>
<li>

[25.2.4 Four Families on the Same Data](./25-2.md#subsec-25-2-4)

</li>
<li>

[25.2.5 The Triangle Is Not a Necessity](./25-2.md#subsec-25-2-5)

</li>
<li>

[25.2.6 Having a Latent and Having a Useful One](./25-2.md#subsec-25-2-6)

</li>
</ul>
</li>
<li>

[25.3 The Pitfalls of Evaluation Metrics](./25-3.md)

<ul>
<li>

[25.3.1 The Definitions of the Two Metrics and Their Hidden Assumptions](./25-3.md#subsec-25-3-1)

</li>
<li>

[25.3.2 A Systematic Bias That Depends on the Number of Samples](./25-3.md#subsec-25-3-2)

</li>
<li>

[25.3.3 Why Likelihood Disagrees with Perceptual Quality](./25-3.md#subsec-25-3-3)

</li>
<li>

[25.3.4 FID between Two Gaussians](./25-3.md#subsec-25-3-4)

</li>
<li>

[25.3.5 Measuring the Three Pitfalls at Once](./25-3.md#subsec-25-3-5)

</li>
<li>

[25.3.6 The Practice of Ranking by One Number](./25-3.md#subsec-25-3-6)

</li>
<li>

[25.3.7 The Choice of Feature Extractor Changes the Value](./25-3.md#subsec-25-3-7)

</li>
</ul>
</li>
<li>

[25.4 Decomposing Generative Quality into Precision and Recall](./25-4.md)

<ul>
<li>

[25.4.1 The Definitions of the Two Axes](./25-4.md#subsec-25-4-1)

</li>
<li>

[25.4.2 Density and Coverage](./25-4.md#subsec-25-4-2)

</li>
<li>

[25.4.3 FID Is a Mixture of Two Axes](./25-4.md#subsec-25-4-3)

</li>
<li>

[25.4.4 Constructing a Pair with High Precision and Low Recall](./25-4.md#subsec-25-4-4)

</li>
<li>

[25.4.5 Checking That the Diagnoses Split](./25-4.md#subsec-25-4-5)

</li>
<li>

[25.4.6 These Metrics Also Depend on the Feature Space](./25-4.md#subsec-25-4-6)

</li>
<li>

[25.4.7 Diversity Is Not Always Good](./25-4.md#subsec-25-4-7)

</li>
</ul>
</li>
<li>

[25.5 Mass Covering and Mode Seeking](./25-5.md)

<ul>
<li>

[25.5.1 The Two Optima](./25-5.md#subsec-25-5-1)

</li>
<li>

[25.5.2 Maximum Likelihood Is Forward, Variational Inference Is Reverse](./25-5.md#subsec-25-5-2)

</li>
<li>

[25.5.3 Which Side Is the GAN On?](./25-5.md#subsec-25-5-3)

</li>
<li>

[25.5.4 Approximating a Bimodal Mixture with a Unimodal Distribution](./25-5.md#subsec-25-5-4)

</li>
<li>

[25.5.5 Drawing the Landscape Directly](./25-5.md#subsec-25-5-5)

</li>
<li>

[25.5.6 ‘Mode Collapse Comes from the Reverse KL’ Is a Simplification](./25-5.md#subsec-25-5-6)

</li>
<li>

[25.5.7 When the Supports Do Not Match](./25-5.md#subsec-25-5-7)

</li>
</ul>
</li>
<li>

[25.6 Memorization and Training Data Extraction](./25-6.md)

<ul>
<li>

[25.6.1 The Definition Contains a Threshold](./25-6.md#subsec-25-6-1)

</li>
<li>

[25.6.2 Measurement Methods and Their Pitfalls](./25-6.md#subsec-25-6-2)

</li>
<li>

[25.6.3 The Principle of Extraction Attacks and the Conditions for Their Success](./25-6.md#subsec-25-6-3)

</li>
<li>

[25.6.4 Duplication and the Probability of Memorization](./25-6.md#subsec-25-6-4)

</li>
<li>

[25.6.5 Confirming That Duplication Creates Memorization](./25-6.md#subsec-25-6-5)

</li>
<li>

[25.6.6 Memorization Is Not Another Name for Overfitting](./25-6.md#subsec-25-6-6)

</li>
<li>

[25.6.7 Separating Technical Facts from Normative Judgments](./25-6.md#subsec-25-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[bits per dimension](./25-3.md#idx-6)

</li>
<li>

[density and coverage](./25-4.md#idx-8)

</li>
<li>

[explicit density](./25-1.md#idx-1)

</li>
<li>

[FID](./25-3.md#idx-5)

</li>
<li>

[forward KL](./25-5.md#idx-9)

</li>
<li>

[implicit density](./25-1.md#idx-2)

</li>
<li>

[Inception Score](./25-3.md#idx-4)

</li>
<li>

[memorization (generative models)](./25-6.md#idx-11)

</li>
<li>

[NFE](./25-2.md#idx-3)

</li>
<li>

[precision and recall (generative)](./25-4.md#idx-7)

</li>
<li>

[reverse KL](./25-5.md#idx-10)

</li>
</ul>

</div>
