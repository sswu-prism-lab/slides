---
title: "Part 5 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 5 Closing {#top}

Over eight chapters, Part&nbsp;5 answered a single question in six ways: <strong>how should an intractable distribution be broken into a chain of tractable ones?</strong> Latent variables ([Chapter 26](../ch26/index.md)), invertible transformations ([Chapter 27](../ch27/index.md)), a discriminator ([Chapter 28](../ch28/index.md)), noise levels (Chapters&nbsp;[29](../ch29/index.md)–[30](../ch30/index.md)), probability paths ([Chapter 31](../ch31/index.md)), and position ([Chapter 32](../ch32/index.md)) are those six answers.

Yet what this part confirmed again and again was not the differences among the answers but a trap they share: <strong>the quantity being optimized and the quantity of interest differ, and only the former is observed.</strong> Likelihood and perceptual quality come apart ([Section 25.3.3](../ch25/25-3.md#subsec-25-3-3)), the loss weighting controls that separation ([Section 29.3.6](../ch29/29-3.md#subsec-29-3-6)), the loss of contrastive divergence is silent about its bias ([Section 29.5.7](../ch29/29-5.md#subsec-29-5-7)), the best checkpoint creates an optimistic bias ([Section 28.7.4](../ch28/28-7.md#subsec-28-7-4)), and the decoding strategy shakes the scores ([Section 32.3.6](../ch32/32-3.md#subsec-32-3-6)). The five cases have the same form.

This closing has five parts: seven misconceptions, five computations that must be done by hand, twenty self-check questions, a list of seven open problems, and a connection map of the eight chapters.

## Seven Misconceptions {#s-1}

<strong class="dl-para">Misconception 1: high likelihood means good sample quality.</strong>  The two scales are separated in principle. As [Proposition&nbsp;25.3.2](../ch25/25-3.md#prop-25-3-3-decouple) shows, a model whose samples are $99$% garbage can differ from the optimal model by only $0.0022$ bits/dim, a size that generative modeling papers report as meaningful progress. In diffusion models this separation appears as a knob. In the 64-dimensional experiment, the ELBO weighting gave $5.45$ bits/dim with FID $29.5$, and the practical weighting gave $6.02$ bits/dim with FID $9.1$ ([Section 29.3.5](../ch29/29-3.md#subsec-29-3-5)). <strong>The practical weighting is a choice not to optimize the likelihood</strong><sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

<strong class="dl-para">Misconception 2: low FID means a good generative model.</strong>  FID compares only the means and covariances in feature space, so it is insensitive to the disappearance of several modes; it depends strongly on the number of samples ([Section 25.3.4](../ch25/25-3.md#subsec-25-3-4)); and it depends on the choice of feature extractor. For few-step models this insensitivity becomes a real problem: when the distributional distance of a distilled model grows, that one number does not tell whether precision, recall, or the within-mode spread has deteriorated ([Section 30.2.5](../ch30/30-2.md#subsec-30-2-5)). <strong>Quality metrics and diversity metrics must be reported as a pair</strong><sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<strong class="dl-para">Misconception 3: a VAE is just a regularized autoencoder.</strong>  The KL term is not a regularizer but the device that makes <em>generation</em> possible. The latents of an autoencoder differ in shape from the prior, so drawing from the prior and decoding lands where there are no data. In the measurements, the ratio of proposal-to-data nearest-neighbor distances was $2.00$ for the AE versus $1.54$ for the VAE, and the FID of AE samples drawn from a standard normal was $449.6$ ([Section 26.1.5](../ch26/26-1.md#subsec-26-1-5)). <strong>Removing the KL from a VAE does not weaken the regularization; it makes sampling impossible</strong><sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: the disentanglement of a $\beta$-VAE is produced by the objective.</strong>  The objective alone is not enough. Two encoders (a convolutional network and a multilayer perceptron) that achieved the same ELBO responded differently to a rotation of the pixels (decrease in the maximum MIG chosen by sweeping $\beta$: $0.092$ versus $0.009$; ELBO at the same $\beta$: $107.49$ versus $107.37$). <strong>This points toward the inductive bias of the architecture, not $\beta$, as what produced the disentanglement</strong>. With a single seed and results that fluctuate from one $\beta$ to the next, however, this is not settled ([Section 26.5.5](../ch26/26-5.md#subsec-26-5-5)). The impossibility theorem of [Theorem&nbsp;19.5.1](../ch19/19-5.md#thm-19-5-2-imposs) tells us why: the objective alone cannot fix the coordinate system<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>.

<strong class="dl-para">Misconception 5: it is good to train the discriminator to optimality.</strong>  The derivation of [Theorem&nbsp;28.1.1](../ch28/28-1.md#thm-28-1-1-opt) assumes an optimal discriminator, but under that assumption the generator’s gradient vanishes. In the measurements, the gradient magnitudes of the saturating and non-saturating losses differed by a factor of $5.6\times10^4$ ([Section 28.1.5](../ch28/28-1.md#subsec-28-1-5)). <strong>GANs work in practice because they do <em>not</em> keep the conditions the theory requires</strong><sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

<strong class="dl-para">Misconception 6: flow matching is an approximation of diffusion.</strong>  The inclusion goes the other way. As [Proposition&nbsp;31.2.3](../ch31/31-2.md#prop-31-2-3-diff) shows, <strong>diffusion is a special case of flow matching</strong>: the case where a path with $\alpha_t^2+\sigma_t^2=1$ is chosen. The differences between the two methods reduce to three, path, parameterization, and loss weighting, and the three can be chosen independently ([Section 31.5.3](../ch31/31-5.md#subsec-31-5-3)). Much of what is reported as “flow matching is better” is a difference in these three knobs<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>.

<strong class="dl-para">Misconception 7: constrained decoding guarantees the correctness of the output.</strong>  What it guarantees is <em>validity</em>. Parsing and having correct content are different things, and under a constraint, outputs that format errors would have filtered out survive as <strong>well-formed wrong answers</strong>. If the automatic validator checks only the format, the actual error rate can rise while the success rate becomes 100%. Moreover, since a constraint is local truncation rather than conditioning, the distribution being sampled itself differs from $p(x\mid x\in G)$<sup class="dl-fnref"><a href="#fn-7" id="fnref-7">&#42;&#42;</a></sup>.

## Five Computations of This Part {#s-2}

These are the derivations the reader must work through to the end by hand. The rest may be skipped, but not these five.

<strong class="dl-para">One—the ELBO identity.</strong>  $\log p(x)=\mathrm{ELBO}+\operatorname{KL}\bigl(q\,\|\,p(z\mid x)\bigr)$. This one line is the skeleton of all of variational inference, and it answers both “why the lower bound is a lower bound” and “what the gap is” ([Theorem&nbsp;26.2.1](../ch26/26-2.md#thm-26-2-1-elbo)).

<strong class="dl-para">Two—closed-form marginalization of the forward process.</strong>  $q(x_t\mid x_0)=\mathcal{N}(\sqrt{\bar\alpha_t}x_0,(1-\bar\alpha_t)I)$. It takes one induction and one property, “the sum of two independent Gaussians,” and this one line made diffusion models practical ([Theorem&nbsp;29.2.1](../ch29/29-2.md#thm-29-2-1-marg)).

<strong class="dl-para">Three—Tweedie’s identity.</strong>  $\mathbb{E}[\epsilon\mid x_t]=-\sigma\nabla\log p_t(x_t)$. <strong>This is the heart of [Part 5](../index.md#part5).</strong> The fact that the solution of the regression that predicts noise is the score ties diffusion and score-based models together, and both Langevin sampling and the probability flow ODE are drawn from this identity ([Theorem&nbsp;29.3.1](../ch29/29-3.md#thm-29-3-1-tweedie)).

<strong class="dl-para">Four—the optimal discriminator is a density ratio.</strong>  $\mathrm{logit}\,D^\star=\log(p_{\text{data}}/p_g)$. Derived in GANs ([Theorem&nbsp;28.1.1](../ch28/28-1.md#thm-28-1-1-opt)) and appearing again in NCE ([Proposition&nbsp;29.5.1](../ch29/29-5.md#prop-29-5-3-opt)), it reveals that the two literatures use the same mathematics.

<strong class="dl-para">Five—the gradient identity of conditional flow matching.</strong>  $\nabla_\theta\mathcal{L}_{\text{FM}}=\nabla_\theta\mathcal{L}_{\text{CFM}}$. Regression onto an incomputable target and regression onto a computable target give the same gradient, and the whole proof is one line that substitutes the definition of the marginal vector field ([Theorem&nbsp;31.2.1](../ch31/31-2.md#thm-31-2-1-cfm)).

## Twenty Self-Check Questions {#s-3}

### Derivation: Eight Questions {#s-4}

<ol class="dl-list">
<li>

Derive the ELBO identity from the definition of KL alone, without Jensen’s inequality ([Section 26.2.1](../ch26/26-2.md#subsec-26-2-1)).

</li>
<li>

Derive the closed form of $q(x_t\mid x_0)$ by induction, and point out where it breaks if the noise is Laplace ([Section 29.2.1](../ch29/29-2.md#subsec-29-2-1), [Section 29.2.5](../ch29/29-2.md#subsec-29-2-5)).

</li>
<li>

Derive Tweedie’s identity completely. Where is the fact that the gradient of a Gaussian density is the density itself times a linear function used ([Section 29.3.1](../ch29/29-3.md#subsec-29-3-1))?

</li>
<li>

Show what integration by parts removes in the score matching objective, and state the condition under which the boundary term is 0 ([Section 29.4.2](../ch29/29-4.md#subsec-29-4-2)).

</li>
<li>

Show with the Fokker–Planck equation that the stationary distribution of the Langevin SDE is $p$, and explain why the coefficient $\tfrac12$ is needed ([Section 29.6.1](../ch29/29-6.md#subsec-29-6-1)).

</li>
<li>

Derive the probability flow ODE. The key is the one line that rewrites the diffusion term as drift ([Section 30.1.1](../ch30/30-1.md#subsec-30-1-1)).

</li>
<li>

Derive the gradient identity of conditional flow matching ([Section 31.2.1](../ch31/31-2.md#subsec-31-2-1)).

</li>
<li>

Show that the acceptance–rejection rule of speculative decoding preserves the target distribution exactly ([Section 32.5.2](../ch32/32-5.md#subsec-32-5-2)).

</li>
</ol>

### Falsification: Four Questions {#s-5}

<ol class="dl-list">
<li>

Refute “low bits/dim means a good generative model” with [Proposition&nbsp;25.3.2](../ch25/25-3.md#prop-25-3-3-decouple), and give a counterexample in the opposite direction too.

</li>
<li>

Refute “the samples look diverse, so there is no mode collapse” with the experiment of [Section 29.6.5](../ch29/29-6.md#subsec-29-6-5). Even though all three modes were found, what was wrong?

</li>
<li>

Refute “the CD loss went down nicely, so training went well” ([Section 29.5.7](../ch29/29-5.md#subsec-29-5-7)).

</li>
<li>

Refute “turning on constrained decoding brought the JSON parse success rate to 100%, so the quality improved” ([Section 32.6.6](../ch32/32-6.md#subsec-32-6-6)).

</li>
</ol>

### Diagnosis: Four Questions {#s-6}

<ol class="dl-list">
<li>

The generation FID of a latent diffusion model is bad. How do you tell whether the diffusion or the autoencoder is to blame ([Section 30.4.6](../ch30/30-4.md#subsec-30-4-6))?

</li>
<li>

The samples of a diffusion model are very blurry. Which of the schedule, the parameterization, and the loss weighting do you suspect first, and how do you check ([Section 29.1](../ch29/29-1.md), [Section 29.3.6](../ch29/29-3.md#subsec-29-3-6))?

</li>
<li>

A language model often gets three-digit addition wrong. What three things should be checked before changing the architecture ([Section 32.2.6](../ch32/32-2.md#subsec-32-2-6))?

</li>
<li>

A GAN method was reported to have a better FID than another. What more must be asked to verify that claim ([Section 28.7.5](../ch28/28-7.md#subsec-28-7-5), [Section 28.7.7](../ch28/28-7.md#subsec-28-7-7))?

</li>
</ol>

### Design: Four Questions {#s-7}

<ol class="dl-list">
<li>

An application must limit sampling to four steps. Which tools of [Part 5](../index.md#part5) would you combine, and what does each cost ([Section 30.2](../ch30/30-2.md), [Section 31.3](../ch31/31-3.md))?

</li>
<li>

You are designing a medical image restoration system. How will you decide the format of the output, the presentation of uncertainty, and the validation procedure ([Section 30.6](../ch30/30-6.md))?

</li>
<li>

You are applying a generative model to a new data domain (e.g., molecular graphs). Narrow down the families with the three axes of [Section 25.2](../ch25/25-2.md) (sampling cost, likelihood, latent representation), and describe how you would decide the order or the path design.

</li>
<li>

Design an experiment comparing two generative methods. Write a protocol that specifies all five items of [Section 31.5.6](../ch31/31-5.md#subsec-31-5-6).

</li>
</ol>

## Seven Open Problems {#s-8}

These are the questions this part could not honestly answer.

<strong class="dl-para">One.</strong>  There is no single metric of generation quality. The precision–recall of [Section 25.4](../ch25/25-4.md) is an improvement, but it still depends on the feature space and the choice of $k$. <strong>There is as yet no metric of perceptual quality with a principled basis.</strong>

<strong class="dl-para">Two.</strong>  We do not know why classifier-free guidance works. [Eq.&nbsp;(30.15)](../ch30/30-3.md#eq-30-3-3-power) is a description, not a justification, and even it is an approximation ([Remark&nbsp;30.3.1](../ch30/30-3.md#remark-30-3-6-strict)). The very existence of a technique that works overwhelmingly well without theory is the current state of the field.

<strong class="dl-para">Three.</strong>  There is no principled criterion for choosing the loss weighting. [Section 29.3.6](../ch29/29-3.md#subsec-29-3-6) went as far as showing that the weighting sets the exchange rate between the two scales, but which point to choose for a given application is decided only by experiment.

<strong class="dl-para">Four.</strong>  The actual size of exposure bias is not agreed upon ([Section 32.4.6](../ch32/32-4.md#subsec-32-4-6)). There is conflicting evidence on whether it is the main bottleneck in large models.

<strong class="dl-para">Five.</strong>  We do not know when diffusion on discrete data beats autoregression. In [Section 32.7.5](../ch32/32-7.md#subsec-32-7-5) the two did not meet; if there is a meeting point, its location will depend strongly on the dependence structure of the data, and its location for natural language is not yet settled.

<strong class="dl-para">Six.</strong>  There is no way to measure how far a solver of inverse problems deviates from the true posterior ([Section 30.6.6](../ch30/30-6.md#subsec-30-6-6)). Outside toy problems where the true posterior is known, that distance cannot be measured.

<strong class="dl-para">Seven.</strong>  The boundary between memorization and generalization in generative models is unclear ([Section 25.6](../ch25/25-6.md)). Methods for measuring how much of the training data is copied, and methods for preventing it, are both still partial.

## Connection Map of Part 5 {#s-9}

<figure class="dl-fig dl-fig-wide" id="fig-p5-map">
<img src="./img/tikz_part5-closing_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">Figure 32.11</span> How the tools of the eight chapters use one another, and the one trap that recurred across all eight. The evaluation axes set up by [Chapter 25](../ch25/index.md) are not a particular arrow but the foundation of all seven other chapters.

</figcaption>
</figure>

Here is how to read the map. The upper flow is the lineage of the families: [Chapter 25](../ch25/index.md) sets up the axes of evaluation, Chapters&nbsp;[26](../ch26/index.md)–[28](../ch28/index.md) cover the three classical families, Chapters&nbsp;[29](../ch29/index.md)–[30](../ch30/index.md) cover diffusion, and Chapters&nbsp;[31](../ch31/index.md)–[32](../ch32/index.md) cover the unification and the last family. The crossing arrows are the real content of this part. The hierarchical VAE of [Chapter 26](../ch26/index.md) becomes the diffusion of [Chapter 29](../ch29/index.md) ([Section 29.1.3](../ch29/29-1.md#subsec-29-1-3)), the vector field of [Chapter 27](../ch27/index.md) and the optimal transport of [Chapter 28](../ch28/index.md) meet in [Chapter 31](../ch31/index.md) ([Section 31.1.3](../ch31/31-1.md#subsec-31-1-3), [Section 31.4.1](../ch31/31-4.md#subsec-31-4-1)), and the masked diffusion of [Chapter 30](../ch30/index.md) turns out to be the same thing as the any-order autoregression of [Chapter 32](../ch32/index.md) ([Theorem&nbsp;30.5.1](../ch30/30-5.md#thm-30-5-2-mask)).

The band at the bottom is the one lesson that ran through this part. All five cases have the same form, and so [Part 5](../index.md#part5) also demands a single habit: <strong>stating every time what is being optimized, what is being measured, and where the two can diverge</strong>.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See [Section 25.1.4](../ch25/25-1.md#subsec-25-1-4), [Section 25.3.3](../ch25/25-3.md#subsec-25-3-3), [Section 29.3.6](../ch29/29-3.md#subsec-29-3-6).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 25.3.6](../ch25/25-3.md#subsec-25-3-6), [Section 25.4.3](../ch25/25-4.md#subsec-25-4-3), [Section 30.2.7](../ch30/30-2.md#subsec-30-2-7).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 26.1.7](../ch26/26-1.md#subsec-26-1-7), [Section 26.2](../ch26/26-2.md).

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 26.5.6](../ch26/26-5.md#subsec-26-5-6), [Section 19.5.2](../ch19/19-5.md#subsec-19-5-2).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 28.1.6](../ch28/28-1.md#subsec-28-1-6), [Section 28.1.7](../ch28/28-1.md#subsec-28-1-7).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> See [Section 31.2.3](../ch31/31-2.md#subsec-31-2-3), [Section 31.5.6](../ch31/31-5.md#subsec-31-5-6).

</div>
<div class="dl-fn" id="fn-7">

<a class="dl-fn-num" href="#fnref-7">&#42;&#42;</a> See [Section 32.6.2](../ch32/32-6.md#subsec-32-6-2), [Section 32.6.6](../ch32/32-6.md#subsec-32-6-6).

</div>
</div>

</div>
