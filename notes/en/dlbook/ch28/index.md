---
title: "Chapter 28 Adversarial Learning"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 28</span> Adversarial Learning {#top}

<span class="dl-lettrine">W</span>hat remains if we give up the density? [Chapter 26](../ch26/index.md) and [Chapter 27](../ch27/index.md) handled the likelihood with latent variables and with invertible transformations, respectively, and in return got blurry samples and architectural constraints. This chapter’s answer is radical: <strong>do not compute the likelihood at all.</strong> Instead, set up a second network to ask “can this be told apart from the real thing?”, and train the generator not to lose on that question.

The gains are large. The generator is unconstrained, so any architecture can be used; sampling is a single forward pass; and the loss is not a pixel distance, so the cause of blurriness ([Section 26.2.7](../ch26/26-2.md#subsec-26-2-7)) disappears.

The losses are large too. Without a likelihood, <strong>there is no validation loss</strong>, so a criterion for early stopping is absent in principle ([Section 28.7](./28-7.md)). The objective is a game between two networks, so there is no guarantee that the optimization converges ([Section 28.1](./28-1.md)). And the loss can be low even when the generator covers only part of the data distribution ([Section 28.3](./28-3.md)).

This chapter needs a narrative caution stronger than other chapters do: <strong>the gap between theory and practice is larger for GANs than for anything else in this book.</strong> There is a beautiful derivation showing that substituting the optimal discriminator yields the Jensen–Shannon divergence, but practical GANs use losses to which that derivation does not apply. There are even cases where the theoretical optimum is the practical worst. Not glossing over that gap is the principle of this chapter.

The chapter is organized as follows. [Section 28.1](./28-1.md) covers the game and its equilibrium, [Section 28.2](./28-2.md) the view of the discriminator as a density-ratio estimator, and [Section 28.3](./28-3.md) mode collapse. [Section 28.4](./28-4.md) covers the Wasserstein distance and the Lipschitz constraint, [Section 28.5](./28-5.md) the optimal transport theory behind it, [Section 28.6](./28-6.md) stabilization techniques, and [Section 28.7](./28-7.md) the fundamental problem of evaluation.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[28.1 The Minimax Game and Its Equilibrium](./28-1.md)

<ul>
<li>

[28.1.1 The Optimal Discriminator](./28-1.md#subsec-28-1-1)

</li>
<li>

[28.1.2 The Jensen–Shannon Divergence](./28-1.md#subsec-28-1-2)

</li>
<li>

[28.1.3 The Equilibrium Exists but Is Not Reached](./28-1.md#subsec-28-1-3)

</li>
<li>

[28.1.4 The Bilinear Game by Hand](./28-1.md#subsec-28-1-4)

</li>
<li>

[28.1.5 Seeing the Rotational Dynamics](./28-1.md#subsec-28-1-5)

</li>
<li>

[28.1.6 The JS Derivation Does Not Apply to Practical GANs](./28-1.md#subsec-28-1-6)

</li>
<li>

[28.1.7 When the Theoretical Optimum Is the Practical Worst](./28-1.md#subsec-28-1-7)

</li>
</ul>
</li>
<li>

[28.2 What Does the Discriminator Estimate?](./28-2.md)

<ul>
<li>

[28.2.1 Reading the Discriminator as a Density-Ratio Estimator](./28-2.md#subsec-28-2-1)

</li>
<li>

[28.2.2 Density-Ratio Estimation as a Common Framework](./28-2.md#subsec-28-2-2)

</li>
<li>

[28.2.3 Correcting Samples with the Discriminator](./28-2.md#subsec-28-2-3)

</li>
<li>

[28.2.4 Closed Form for Two Gaussians](./28-2.md#subsec-28-2-4)

</li>
<li>

[28.2.5 Measuring What the Discriminator Actually Learns](./28-2.md#subsec-28-2-5)

</li>
<li>

[28.2.6 A Discriminator of the Wrong Capacity Misestimates the Density Ratio](./28-2.md#subsec-28-2-6)

</li>
<li>

[28.2.7 When the Discriminator Seizes a Shortcut, the Generator Is Distorted](./28-2.md#subsec-28-2-7)

</li>
</ul>
</li>
<li>

[28.3 Diagnosing and Mitigating Mode Collapse](./28-3.md)

<ul>
<li>

[28.3.1 Two Kinds of Collapse](./28-3.md#subsec-28-3-1)

</li>
<li>

[28.3.2 Three Diagnostic Views](./28-3.md#subsec-28-3-2)

</li>
<li>

[28.3.3 A Lineage of Mitigations](./28-3.md#subsec-28-3-3)

</li>
<li>

[28.3.4 A Collapsed Generator Can Have a Lower Loss](./28-3.md#subsec-28-3-4)

</li>
<li>

[28.3.5 Producing Collapse and Fixing It](./28-3.md#subsec-28-3-5)

</li>
<li>

[28.3.6 A Necessity of the Objective or a Failure of Optimization?](./28-3.md#subsec-28-3-6)

</li>
<li>

[28.3.7 FID Alone Cannot Tell Collapse from Blur](./28-3.md#subsec-28-3-7)

</li>
</ul>
</li>
<li>

[28.4 Wasserstein GANs and the Lipschitz Constraint](./28-4.md)

<ul>
<li>

[28.4.1 The Parallel-Lines Example](./28-4.md#subsec-28-4-1)

</li>
<li>

[28.4.2 Kantorovich–Rubinstein Duality](./28-4.md#subsec-28-4-2)

</li>
<li>

[28.4.3 Three Generations of Constraint Implementations](./28-4.md#subsec-28-4-3)

</li>
<li>

[28.4.4 A Calculation for Two Delta Distributions](./28-4.md#subsec-28-4-4)

</li>
<li>

[28.4.5 Measuring the Gradients of Four Losses](./28-4.md#subsec-28-4-5)

</li>
<li>

[28.4.6 The Gradient Penalty Requires Double Backpropagation](./28-4.md#subsec-28-4-6)

</li>
<li>

[28.4.7 Distinguish Theoretical Motivation from Empirical Effect](./28-4.md#subsec-28-4-7)

</li>
</ul>
</li>
<li>

[28.5 Optimal Transport and Duality](./28-5.md)

<ul>
<li>

[28.5.1 The Monge Problem and the Kantorovich Relaxation](./28-5.md#subsec-28-5-1)

</li>
<li>

[28.5.2 Deriving the Dual and the 1-Lipschitz Constraint](./28-5.md#subsec-28-5-2)

</li>
<li>

[28.5.3 Entropic Regularization and Sinkhorn](./28-5.md#subsec-28-5-3)

</li>
<li>

[28.5.4 By Hand on a 4$\times$&#8203;4 Cost Matrix](./28-5.md#subsec-28-5-4)

</li>
<li>

[28.5.5 Measuring the Price of Sinkhorn](./28-5.md#subsec-28-5-5)

</li>
<li>

[28.5.6 Sample-Based Estimation Suffers the Curse of Dimensionality](./28-5.md#subsec-28-5-6)

</li>
<li>

[28.5.7 Minibatch OT Is a Biased Estimate](./28-5.md#subsec-28-5-7)

</li>
<li>

[28.5.8 A Preview of Chapter&nbsp;31](./28-5.md#subsec-28-5-8)

</li>
</ul>
</li>
<li>

[28.6 Spectral Normalization, Two-Timescale Updates, and Other Stabilization Techniques](./28-6.md)

<ul>
<li>

[28.6.1 Spectral Normalization and a Loose Bound](./28-6.md#subsec-28-6-1)

</li>
<li>

[28.6.2 Two-Timescale Updates](./28-6.md#subsec-28-6-2)

</li>
<li>

[28.6.3 Other Techniques](./28-6.md#subsec-28-6-3)

</li>
<li>

[28.6.4 Quantifying the Looseness of the Layerwise Bound](./28-6.md#subsec-28-6-4)

</li>
<li>

[28.6.5 Measuring the Variance While Turning Techniques On One by One](./28-6.md#subsec-28-6-5)

</li>
<li>

[28.6.6 Combination Effects Have Not Been Well Controlled](./28-6.md#subsec-28-6-6)

</li>
<li>

[28.6.7 Without Reporting the EMA, Reproduction Is Impossible](./28-6.md#subsec-28-6-7)

</li>
</ul>
</li>
<li>

[28.7 Why Is Evaluating GANs Hard?](./28-7.md)

<ul>
<li>

[28.7.1 The Absence of an Early-Stopping Criterion](./28-7.md#subsec-28-7-1)

</li>
<li>

[28.7.2 Protocols for Human Evaluation](./28-7.md#subsec-28-7-2)

</li>
<li>

[28.7.3 Handling the Variance Across Seeds Statistically](./28-7.md#subsec-28-7-3)

</li>
<li>

[28.7.4 The Bias of Reporting the Best Checkpoint](./28-7.md#subsec-28-7-4)

</li>
<li>

[28.7.5 Measuring the Seed Distribution and the Selection Bias Together](./28-7.md#subsec-28-7-5)

</li>
<li>

[28.7.6 Picking the Best Checkpoint Is Using the Test Set](./28-7.md#subsec-28-7-6)

</li>
<li>

[28.7.7 In Large-Scale Reevaluations, the Differences Disappeared](./28-7.md#subsec-28-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[generative adversarial network](./28-1.md#idx-1)

</li>
<li>

[Jensen–Shannon divergence](./28-1.md#idx-2)

</li>
<li>

[mode collapse](./28-3.md#idx-4)

</li>
<li>

[non-saturating loss](./28-1.md#idx-3)

</li>
<li>

[optimal transport](./28-5.md#idx-6)

</li>
<li>

[Wasserstein distance](./28-4.md#idx-5)

</li>
</ul>

</div>
