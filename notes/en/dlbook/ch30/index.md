---
title: "Chapter 30 Diffusion Sampling and Conditional Generation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 30</span> Diffusion Sampling and Conditional Generation {#top}

<span class="dl-lettrine">L</span>earning the score and drawing samples with Langevin dynamics is a powerful approach. But it left three problems: the sampler is slow, it has a discretization bias, and no Metropolis correction can be attached ([Section 29.6.2](../ch29/29-6.md#subsec-29-6-2), [Section 29.6.7](../ch29/29-6.md#subsec-29-6-7)). This chapter starts by bypassing all three at once.

The way around is unexpected: <strong>remove the noise.</strong> There exists a deterministic ordinary differential equation with exactly the same marginals as the reverse SDE ([Section 30.1](./30-1.md)), and solving it yields samples without randomness. With no noise, the nature of the discretization bias changes, higher-order ODE solvers can be used, and since the trajectories are invertible, even the likelihood can be computed.

From here the rest of the chapter opens up. If the trajectories are deterministic, they can be <strong>compressed</strong>: many steps distilled into one ([Section 30.2](./30-2.md)). If the score is a vector field, another vector field can be <strong>added</strong> to it: guidance, which injects a condition ([Section 30.3](./30-3.md)). If the data space is too large, diffusion can run in a compressed space ([Section 30.4](./30-4.md)); if the data are discrete, a different forward process can be used ([Section 30.5](./30-5.md)). Finally, a diffusion model can serve as a prior for solving inverse problems ([Section 30.6](./30-6.md)).

This chapter contains one section of a different character from the others. [Section 30.6](./30-6.md) is <strong>the section with the greatest ethical weight in this book</strong>. In medical image restoration, the details produced by a diffusion model are designed to look plausible, and plausibility cannot serve as verification. Not glossing over that distinction is the purpose of that section, and all of [Part 5](../index.md#part5) finds its center of gravity there.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[30.1 The Probability Flow ODE and Deterministic Sampling](./30-1.md)

<ul>
<li>

[30.1.1 The Equation Without the Noise](./30-1.md#subsec-30-1-1)

</li>
<li>

[30.1.2 Three Things Determinism Opens Up](./30-1.md#subsec-30-1-2)

</li>
<li>

[30.1.3 Then What Does Stochasticity Do?](./30-1.md#subsec-30-1-3)

</li>
<li>

[30.1.4 Exercise: The Two Equations in One Dimension](./30-1.md#subsec-30-1-4)

</li>
<li>

[30.1.5 Quality Versus NFE](./30-1.md#subsec-30-1-5)

</li>
<li>

[30.1.6 The ODE Is Not Always Better](./30-1.md#subsec-30-1-6)

</li>
</ul>
</li>
<li>

[30.2 Accelerating Sampling: DDIM, Distillation, and Consistency Models](./30-2.md)

<ul>
<li>

[30.2.1 DDIM—Dropping the Markov Assumption](./30-2.md#subsec-30-2-1)

</li>
<li>

[30.2.2 Three Lineages of Distillation](./30-2.md#subsec-30-2-2)

</li>
<li>

[30.2.3 The Consistency Condition](./30-2.md#subsec-30-2-3)

</li>
<li>

[30.2.4 Exercise: Which Error Dominates?](./30-2.md#subsec-30-2-4)

</li>
<li>

[30.2.5 Experiment: Quality and Diversity at Few Steps](./30-2.md#subsec-30-2-5)

</li>
<li>

[30.2.6 A Distilled Model Does Not Reproduce the Original Distribution](./30-2.md#subsec-30-2-6)

</li>
<li>

[30.2.7 Few-Step Models Cannot Be Evaluated by FID Alone](./30-2.md#subsec-30-2-7)

</li>
</ul>
</li>
<li>

[30.3 Guidance: Classifier-Based and Classifier-Free](./30-3.md)

<ul>
<li>

[30.3.1 Classifier Guidance](./30-3.md#subsec-30-3-1)

</li>
<li>

[30.3.2 Classifier-Free Guidance](./30-3.md#subsec-30-3-2)

</li>
<li>

[30.3.3 What Guidance Trades Off](./30-3.md#subsec-30-3-3)

</li>
<li>

[30.3.4 Computing the Extrapolated Distribution](./30-3.md#subsec-30-3-4)

</li>
<li>

[30.3.5 Sweeping $w$ to See How Precision and Recall Change](./30-3.md#subsec-30-3-5)

</li>
<li>

[30.3.6 CFG Does Not Sample from Any Natural Distribution](./30-3.md#subsec-30-3-6)

</li>
<li>

[30.3.7 Artifacts at Large $w$](./30-3.md#subsec-30-3-7)

</li>
</ul>
</li>
<li>

[30.4 Latent Diffusion and Conditional Generation](./30-4.md)

<ul>
<li>

[30.4.1 Separating the Two Compressions](./30-4.md#subsec-30-4-1)

</li>
<li>

[30.4.2 Regularization and Latent Scaling](./30-4.md#subsec-30-4-2)

</li>
<li>

[30.4.3 Three Ways of Injecting a Condition](./30-4.md#subsec-30-4-3)

</li>
<li>

[30.4.4 Computational Savings](./30-4.md#subsec-30-4-4)

</li>
<li>

[30.4.5 Trading Off the Latent Dimension](./30-4.md#subsec-30-4-5)

</li>
<li>

[30.4.6 The Autoencoder’s Limit Is the Ceiling on Final Quality](./30-4.md#subsec-30-4-6)

</li>
<li>

[30.4.7 The Latent Statistics Must Match the Schedule’s Assumption](./30-4.md#subsec-30-4-7)

</li>
</ul>
</li>
<li>

[30.5 Discrete Diffusion and Masked Diffusion](./30-5.md)

<ul>
<li>

[30.5.1 Two Families of Forward Processes](./30-5.md#subsec-30-5-1)

</li>
<li>

[30.5.2 Masked Diffusion Is Any-Order Autoregression](./30-5.md#subsec-30-5-2)

</li>
<li>

[30.5.3 Another Route: Continuous Relaxation](./30-5.md#subsec-30-5-3)

</li>
<li>

[30.5.4 Computing Two-State Discrete Diffusion](./30-5.md#subsec-30-5-4)

</li>
<li>

[30.5.5 Masked Diffusion and Autoregression](./30-5.md#subsec-30-5-5)

</li>
<li>

[30.5.6 What Takes the Place of the Gaussian Closed Form?](./30-5.md#subsec-30-5-6)

</li>
<li>

[30.5.7 The Gain from Parallel Decoding Is Realized Only When Dependence Is Weak](./30-5.md#subsec-30-5-7)

</li>
</ul>
</li>
<li>

[30.6 Conditional Generation as an Inverse Problem](./30-6.md)

<ul>
<li>

[30.6.1 One Framework](./30-6.md#subsec-30-6-1)

</li>
<li>

[30.6.2 Using Diffusion as a Prior](./30-6.md#subsec-30-6-2)

</li>
<li>

[30.6.3 Reprojection and Stochastic Approximation](./30-6.md#subsec-30-6-3)

</li>
<li>

[30.6.4 Approximating the Conditional Score](./30-6.md#subsec-30-6-4)

</li>
<li>

[30.6.5 Two Ways of Inpainting](./30-6.md#subsec-30-6-5)

</li>
<li>

[30.6.6 Most Methods Do Not Sample from the True Posterior](./30-6.md#subsec-30-6-6)

</li>
<li>

[30.6.7 In Medicine and Science, This Distinction Is Decisive](./30-6.md#subsec-30-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[any-order autoregression](./30-5.md#idx-4)

</li>
<li>

[consistency model](./30-2.md#idx-2)

</li>
<li>

[inverse problem](./30-6.md#idx-5)

</li>
<li>

[masked diffusion](./30-5.md#idx-3)

</li>
<li>

[probability flow ODE](./30-1.md#idx-1)

</li>
</ul>

</div>
