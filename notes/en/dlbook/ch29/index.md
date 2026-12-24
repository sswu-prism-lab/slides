---
title: "Chapter 29 Score-Based Models and the Principles of Diffusion"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 29</span> Score-Based Models and the Principles of Diffusion {#top}

<span class="dl-lettrine">W</span>e have already seen three ways of dealing with the density. [Chapter 26](../ch26/index.md) went around it with latent variables, [Chapter 27](../ch27/index.md) broke through it head-on with invertible transformations, and [Chapter 28](../ch28/index.md) gave it up altogether. This chapter opens a fourth road: <strong>it handles not the density but only its gradient.</strong>

Why is this one step so large? To use a density, one must know the normalizing constant $Z=\int\tilde p$ of $p(x)=\tilde p(x)/Z$, and in high dimensions this integral cannot be computed. But taking the logarithm and differentiating gives

<div class="dl-eq">

$$
\nabla_x\log p(x)=\nabla_x\log\tilde p(x)-\underbrace{\nabla_x\log Z}_{= 0}
$$

</div>

$Z$ does not depend on $x$, so it vanishes under differentiation. <strong>The score $\nabla_x\log p(x)$ does not see the normalizing constant</strong>—the whole chapter follows the consequences of this one line.

Two questions follow at once, however. First, how is the score learned? The data contain no ground truth for the score. Second, given the score, how are samples drawn? Remarkably, the answers to the two questions meet in the same place. The answer to the first is <strong>a regression that removes noise</strong> ([Section 29.3](./29-3.md)), and this is the training of diffusion models. The answer to the second is <strong>to climb along the score while mixing in noise</strong> ([Section 29.6](./29-6.md)), and this is Langevin dynamics.

This chapter is the most computation-dense in [Part 5](../index.md#part5). It contains four complete proofs: the closed-form marginalization ([Theorem&nbsp;29.2.1](./29-2.md#thm-29-2-1-marg)), Tweedie’s formula ([Theorem&nbsp;29.3.1](./29-3.md#thm-29-3-1-tweedie)), the integration by parts of score matching ([Theorem&nbsp;29.4.1](./29-4.md#thm-29-4-2-sm)), and the stationary distribution of Langevin dynamics ([Theorem&nbsp;29.6.1](./29-6.md#thm-29-6-1-stat)). Following these four by hand shows why the code of diffusion models is so short.

The chapter is organized as follows. [Section 29.1](./29-1.md) sets up the forward process and the noise schedule, and [Section 29.2](./29-2.md) the closed form for jumping to an arbitrary time in one step. [Section 29.3](./29-3.md) proves the heart of this chapter (denoising is score estimation). [Section 29.4](./29-4.md) and [Section 29.5](./29-5.md) widen the view to energy-based models and three ways of avoiding the partition function, and [Section 29.6](./29-6.md) returns to sampling.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[29.1 The Forward Diffusion Process and the Noise Schedule](./29-1.md)

<ul>
<li>

[29.1.1 Two Notations, One Process](./29-1.md#subsec-29-1-1)

</li>
<li>

[29.1.2 The Only Axis for Comparing Schedules](./29-1.md#subsec-29-1-2)

</li>
<li>

[29.1.3 Diffusion Is a Hierarchical VAE with a Frozen Encoder](./29-1.md#subsec-29-1-3)

</li>
<li>

[29.1.4 Computing the SNR Curve of a Schedule](./29-1.md#subsec-29-1-4)

</li>
<li>

[29.1.5 Schedules and Resolution](./29-1.md#subsec-29-1-5)

</li>
<li>

[29.1.6 The Same Schedule Behaves Differently at Each Resolution](./29-1.md#subsec-29-1-6)

</li>
<li>

[29.1.7 Fixing One Notation](./29-1.md#subsec-29-1-7)

</li>
</ul>
</li>
<li>

[29.2 Jumping to an Arbitrary Time in One Step](./29-2.md)

<ul>
<li>

[29.2.1 Closed-Form Marginalization](./29-2.md#subsec-29-2-1)

</li>
<li>

[29.2.2 This One Line Made Diffusion Practical](./29-2.md#subsec-29-2-2)

</li>
<li>

[29.2.3 Computing a Two-Step Composition](./29-2.md#subsec-29-2-3)

</li>
<li>

[29.2.4 The Closed Form and Sequential Simulation](./29-2.md#subsec-29-2-4)

</li>
<li>

[29.2.5 The Closed Form Is a Privilege of the Gaussian](./29-2.md#subsec-29-2-5)

</li>
<li>

[29.2.6 Sampling $t$ and Weighting the Loss Are Not Separable](./29-2.md#subsec-29-2-6)

</li>
</ul>
</li>
<li>

[29.3 Denoising Is Score Estimation](./29-3.md)

<ul>
<li>

[29.3.1 Tweedie’s Formula](./29-3.md#subsec-29-3-1)

</li>
<li>

[29.3.2 Three Parameterizations](./29-3.md#subsec-29-3-2)

</li>
<li>

[29.3.3 The ELBO and the Simple Loss Differ Only in Weighting](./29-3.md#subsec-29-3-3)

</li>
<li>

[29.3.4 Checking Tweedie’s Formula in One Dimension](./29-3.md#subsec-29-3-4)

</li>
<li>

[29.3.5 Parameterization and Weighting](./29-3.md#subsec-29-3-5)

</li>
<li>

[29.3.6 The Weighting Decides “Which Noise Levels Matter”](./29-3.md#subsec-29-3-6)

</li>
<li>

[29.3.7 What Is Unstable at the Two Ends](./29-3.md#subsec-29-3-7)

</li>
</ul>
</li>
<li>

[29.4 Energy-Based Models and Score Matching](./29-4.md)

<ul>
<li>

[29.4.1 Energy-Based Models and the Partition Function](./29-4.md#subsec-29-4-1)

</li>
<li>

[29.4.2 Score Matching—One Integration by Parts](./29-4.md#subsec-29-4-2)

</li>
<li>

[29.4.3 Two Detours—and a Reunion with Diffusion](./29-4.md#subsec-29-4-3)

</li>
<li>

[29.4.4 Score Matching for a One-Dimensional Gaussian](./29-4.md#subsec-29-4-4)

</li>
<li>

[29.4.5 Recovering a Density by Score Matching](./29-4.md#subsec-29-4-5)

</li>
<li>

[29.4.6 Score Matching Breaks Down on Manifolds](./29-4.md#subsec-29-4-6)

</li>
<li>

[29.4.7 Knowing the Score Does Not Give the Normalizing Constant](./29-4.md#subsec-29-4-7)

</li>
</ul>
</li>
<li>

[29.5 Three Ways Around the Partition Function](./29-5.md)

<ul>
<li>

[29.5.1 The Trade-offs of the Three Methods](./29-5.md#subsec-29-5-1)

</li>
<li>

[29.5.2 Contrastive Divergence and Its Bias](./29-5.md#subsec-29-5-2)

</li>
<li>

[29.5.3 Noise-Contrastive Estimation—Obtaining a Density from a Discrimination Problem](./29-5.md#subsec-29-5-3)

</li>
<li>

[29.5.4 The Optimal Discriminator and the Density Ratio](./29-5.md#subsec-29-5-4)

</li>
<li>

[29.5.5 The Three Methods on the Same Data](./29-5.md#subsec-29-5-5)

</li>
<li>

[29.5.6 NCE Is Sensitive to the Noise Distribution](./29-5.md#subsec-29-5-6)

</li>
<li>

[29.5.7 The Bias of Contrastive Divergence Is Hard to Diagnose](./29-5.md#subsec-29-5-7)

</li>
</ul>
</li>
<li>

[29.6 Langevin Dynamics and Sampling](./29-6.md)

<ul>
<li>

[29.6.1 The Langevin SDE and Its Stationary Distribution](./29-6.md#subsec-29-6-1)

</li>
<li>

[29.6.2 Discretization Error and the Metropolis Correction](./29-6.md#subsec-29-6-2)

</li>
<li>

[29.6.3 Annealing—Lowering the Barrier](./29-6.md#subsec-29-6-3)

</li>
<li>

[29.6.4 The Mixing Time of a Double Well](./29-6.md#subsec-29-6-4)

</li>
<li>

[29.6.5 With and Without Annealing](./29-6.md#subsec-29-6-5)

</li>
<li>

[29.6.6 The Score Is Inaccurate in Low-Density Regions](./29-6.md#subsec-29-6-6)

</li>
<li>

[29.6.7 With a Large Step Size, the Stationary Distribution Is Not $p$](./29-6.md#subsec-29-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[closed-form marginalization](./29-2.md#idx-4)

</li>
<li>

[diffusion model](./29-1.md#idx-2)

</li>
<li>

[energy-based model](./29-4.md#idx-8)

</li>
<li>

[forward diffusion process](./29-1.md#idx-1)

</li>
<li>

[Langevin dynamics](./29-6.md#idx-12)

</li>
<li>

[noise-contrastive estimation](./29-5.md#idx-11)

</li>
<li>

[partition function](./29-4.md#idx-9)

</li>
<li>

[score](./29-3.md#idx-6)

</li>
<li>

[score matching](./29-4.md#idx-10)

</li>
<li>

[signal-to-noise ratio](./29-1.md#idx-3)

</li>
<li>

[Tweedie’s formula](./29-3.md#idx-5)

</li>
<li>

[v-prediction](./29-3.md#idx-7)

</li>
</ul>

</div>
