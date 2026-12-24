---
title: "Chapter 26 Latent Variables and Variational Inference"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 26</span> Latent Variables and Variational Inference {#top}

<span class="dl-lettrine">I</span>ntroduce one unobserved variable, and a hard distribution becomes a mixture of easy ones. This is the idea of latent variable models, and the first concrete answer to what [Chapter 25](../ch25/index.md) called “breaking an intractable distribution into a chain of tractable ones.” The axis of the breaking is the <strong>latent variable</strong>.

The cost soon shows itself. The integral $p(x)=\int p(x| z)p(z)\mathrm{d} z$ is intractable, so the likelihood cannot be computed exactly. Variational inference is the method that turns that integral into an optimization problem, and its product is the ELBO. Half of this chapter consists of results that come out of that one inequality.

This chapter has one character that sets it apart from the others. <strong>Most of the pathologies treated here are made by the objective itself.</strong> Posterior collapse is not a failure of optimization but the optimum of the ELBO; codebook collapse is a self-reinforcement created by a structure through which no gradient flows; and the death of the upper layers is a prediction of the hierarchical ELBO. So the mitigations all <em>change</em> something: the objective, the model, or the update rule. Writing down what was changed, without hiding it, is the descriptive principle of this chapter.

The chapter is organized as follows. [Section 26.1](./26-1.md) shows why a deterministic autoencoder is not a generative model and builds up the VAE by way of probabilistic PCA. [Section 26.2](./26-2.md) derives the ELBO along two paths and shows that it leaves an unobservable gap, and [Section 26.3](./26-3.md) treats the gradient estimators that actually optimize that objective. [Section 26.4](./26-4.md) treats posterior collapse, [Section 26.5](./26-5.md) the $\beta$-VAE and the price of disentanglement, [Section 26.6](./26-6.md) discrete latents, and [Section 26.7](./26-7.md) hierarchical structure.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[26.1 From Autoencoders to VAEs](./26-1.md)

<ul>
<li>

[26.1.1 The Latent Space Has No Probabilistic Structure](./26-1.md#subsec-26-1-1)

</li>
<li>

[26.1.2 Latent Variable Models and the Intractable Integral](./26-1.md#subsec-26-1-2)

</li>
<li>

[26.1.3 Probabilistic PCA—Placing the VAE inside Classical Statistics](./26-1.md#subsec-26-1-3)

</li>
<li>

[26.1.4 Checking the pPCA Solution Directly](./26-1.md#subsec-26-1-4)

</li>
<li>

[26.1.5 Measuring the Holes in the Latent Space Directly](./26-1.md#subsec-26-1-5)

</li>
<li>

[26.1.6 Plausible Interpolations versus Having a Density](./26-1.md#subsec-26-1-6)

</li>
<li>

[26.1.7 The Summary ‘Regularized Autoencoder’](./26-1.md#subsec-26-1-7)

</li>
</ul>
</li>
<li>

[26.2 Deriving the ELBO and the Tug-of-War between Its Two Terms](./26-2.md)

<ul>
<li>

[26.2.1 Derivation along Two Paths](./26-2.md#subsec-26-2-1)

</li>
<li>

[26.2.2 Reading the Two Terms and Their Contest](./26-2.md#subsec-26-2-2)

</li>
<li>

[26.2.3 The Joint-Distribution View](./26-2.md#subsec-26-2-3)

</li>
<li>

[26.2.4 The Closed Form of the Gaussian KL](./26-2.md#subsec-26-2-4)

</li>
<li>

[26.2.5 Tracking the Two Terms Separately throughout Training](./26-2.md#subsec-26-2-5)

</li>
<li>

[26.2.6 Do Not Compare Models by Their ELBO](./26-2.md#subsec-26-2-6)

</li>
<li>

[26.2.7 The Gaussian Reconstruction Term and Blurriness](./26-2.md#subsec-26-2-7)

</li>
</ul>
</li>
<li>

[26.3 The Reparameterization Trick and Low-Variance Gradients](./26-3.md)

<ul>
<li>

[26.3.1 Reparameterization and Its Variance](./26-3.md#subsec-26-3-1)

</li>
<li>

[26.3.2 The Score-Function Estimator](./26-3.md#subsec-26-3-2)

</li>
<li>

[26.3.3 Which Distributions Can Be Reparameterized](./26-3.md#subsec-26-3-3)

</li>
<li>

[26.3.4 Computing the Two Variances Directly for a Gaussian](./26-3.md#subsec-26-3-4)

</li>
<li>

[26.3.5 Measuring the Variances](./26-3.md#subsec-26-3-5)

</li>
<li>

[26.3.6 Discrete Latents, a Common Wall](./26-3.md#subsec-26-3-6)

</li>
<li>

[26.3.7 Reparameterization Is Not Always Low-Variance](./26-3.md#subsec-26-3-7)

</li>
</ul>
</li>
<li>

[26.4 Posterior Collapse and KL Vanishing](./26-4.md)

<ul>
<li>

[26.4.1 The Definition of Collapse](./26-4.md#subsec-26-4-1)

</li>
<li>

[26.4.2 The Cause Is Structure, Not Capacity](./26-4.md#subsec-26-4-2)

</li>
<li>

[26.4.3 Mitigations and What Each Gives Up](./26-4.md#subsec-26-4-3)

</li>
<li>

[26.4.4 Showing That the KL Is 0 with a Perfect Decoder](./26-4.md#subsec-26-4-4)

</li>
<li>

[26.4.5 Producing Collapse by Changing the Structure](./26-4.md#subsec-26-4-5)

</li>
<li>

[26.4.6 A KL of 0 Is Not Always Bad](./26-4.md#subsec-26-4-6)

</li>
<li>

[26.4.7 Mitigations No Longer Optimize the ELBO](./26-4.md#subsec-26-4-7)

</li>
</ul>
</li>
<li>

[26.5 The $\beta$-VAE and the Price of Disentanglement](./26-5.md)

<ul>
<li>

[26.5.1 The Lagrangian Form of a Constrained Optimization](./26-5.md#subsec-26-5-1)

</li>
<li>

[26.5.2 The Rate–Distortion View](./26-5.md#subsec-26-5-2)

</li>
<li>

[26.5.3 The Explanation That $\beta>1$ Promotes Disentanglement, and Its Limits](./26-5.md#subsec-26-5-3)

</li>
<li>

[26.5.4 The Rate–Distortion Curve and Its Tangent](./26-5.md#subsec-26-5-4)

</li>
<li>

[26.5.5 Separating What Produced the Disentanglement](./26-5.md#subsec-26-5-5)

</li>
<li>

[26.5.6 Disentanglement Is the Share of Inductive Bias](./26-5.md#subsec-26-5-6)

</li>
<li>

[26.5.7 Choosing $\beta$ by a Disentanglement Metric Is Circular](./26-5.md#subsec-26-5-7)

</li>
</ul>
</li>
<li>

[26.6 Discrete Latents: VQ-VAE and Codebook Collapse](./26-6.md)

<ul>
<li>

[26.6.1 Vector Quantization and the Straight-Through Estimator](./26-6.md#subsec-26-6-1)

</li>
<li>

[26.6.2 Codebook Collapse and Its Diagnosis](./26-6.md#subsec-26-6-2)

</li>
<li>

[26.6.3 Three Mitigations](./26-6.md#subsec-26-6-3)

</li>
<li>

[26.6.4 Codebook Size and Expected Utilization](./26-6.md#subsec-26-6-4)

</li>
<li>

[26.6.5 Tracking Utilization Throughout Training](./26-6.md#subsec-26-6-5)

</li>
<li>

[26.6.6 A Discrete Latent Needs a Separately Learned Prior](./26-6.md#subsec-26-6-6)

</li>
<li>

[26.6.7 Enlarging the Codebook Does Not Always Help](./26-6.md#subsec-26-6-7)

</li>
</ul>
</li>
<li>

[26.7 Hierarchical Latents and Deep VAEs](./26-7.md)

<ul>
<li>

[26.7.1 Decomposing the Hierarchical ELBO](./26-7.md#subsec-26-7-1)

</li>
<li>

[26.7.2 Why the Upper Layers Die First](./26-7.md#subsec-26-7-2)

</li>
<li>

[26.7.3 Stabilization Techniques](./26-7.md#subsec-26-7-3)

</li>
<li>

[26.7.4 Deriving the Two-Layer ELBO by Hand](./26-7.md#subsec-26-7-4)

</li>
<li>

[26.7.5 Watching the Per-Layer KL as the Hierarchy Grows](./26-7.md#subsec-26-7-5)

</li>
<li>

[26.7.6 The Closeness of Deep VAEs and Diffusion](./26-7.md#subsec-26-7-6)

</li>
<li>

[26.7.7 The Warning That Deeper Means More Sensitive, and This Experiment](./26-7.md#subsec-26-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[codebook collapse](./26-6.md#idx-11)

</li>
<li>

[ELBO](./26-2.md#idx-3)

</li>
<li>

[latent variable model](./26-1.md#idx-1)

</li>
<li>

[posterior collapse](./26-4.md#idx-7)

</li>
<li>

[probabilistic PCA](./26-1.md#idx-2)

</li>
<li>

[rate–distortion](./26-5.md#idx-8)

</li>
<li>

[reparameterization](./26-3.md#idx-5)

</li>
<li>

[score-function estimator](./26-3.md#idx-6)

</li>
<li>

[variational inference](./26-2.md#idx-4)

</li>
<li>

[vector quantization](./26-6.md#idx-9)

</li>
<li>

[VQ-VAE](./26-6.md#idx-10)

</li>
</ul>

</div>
