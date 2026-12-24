---
title: "Appendix B Probability and Information Theory"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Appendix B</span> Probability and Information Theory {#top}

This appendix does two things. The first two sections set out the minimum of measure-theoretic vocabulary that the main text uses implicitly, and the later six collect the distributions and divergences that actually appear in deep learning computations. The aim is to write <strong>so that the main text can be read without knowing measure theory</strong>, so B.1 first says “why such vocabulary is needed” and leaves the definitions for afterward.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[B.1 Measure](./b-1.md)

<ul>
</ul>
</li>
<li>

[B.2 Expectation](./b-2.md)

<ul>
</ul>
</li>
<li>

[B.3 Common Distributions and the Exponential Family](./b-3.md)

<ul>
</ul>
</li>
<li>

[B.4 The Multivariate Gaussian](./b-4.md)

<ul>
</ul>
</li>
<li>

[B.5 Entropy and Mutual Information](./b-5.md)

<ul>
</ul>
</li>
<li>

[B.6 Divergences](./b-6.md)

<ul>
</ul>
</li>
<li>

[B.7 Modes of Convergence and Limit Theorems](./b-7.md)

<ul>
</ul>
</li>
<li>

[B.8 Monte Carlo Estimation](./b-8.md)

<ul>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[Bregman divergence](./b-6.md#idx-33)

</li>
<li>

[canonical link function](./b-3.md#idx-18)

</li>
<li>

[central limit theorem](./b-7.md#idx-36)

</li>
<li>

[conditional entropy](./b-5.md#idx-22)

</li>
<li>

[conditional expectation](./b-2.md#idx-10)

</li>
<li>

[conditional independence](./b-1.md#idx-8)

</li>
<li>

[data processing inequality](./b-5.md#idx-25)

</li>
<li>

[data processing inequality](./b-6.md#idx-29)

</li>
<li>

[delta method](./b-7.md#idx-37)

</li>
<li>

[density](./b-1.md#idx-5)

</li>
<li>

[differential entropy](./b-5.md#idx-23)

</li>
<li>

[distribution](./b-1.md#idx-4)

</li>
<li>

[dominated convergence theorem](./b-2.md#idx-9)

</li>
<li>

[effective sample size](./b-8.md#idx-39)

</li>
<li>

[entropy](./b-5.md#idx-21)

</li>
<li>

[exponential family](./b-3.md#idx-14)

</li>
<li>

[$f$-divergence](./b-6.md#idx-28)

</li>
<li>

[Fisher information](./b-6.md#idx-32)

</li>
<li>

[Gibbs’ inequality](./b-6.md#idx-27)

</li>
<li>

[Hilbert projection theorem](./b-2.md#idx-11)

</li>
<li>

[importance sampling](./b-8.md#idx-38)

</li>
<li>

[independence](./b-1.md#idx-7)

</li>
<li>

[Kullback–Leibler divergence](./b-6.md#idx-26)

</li>
<li>

[law of large numbers](./b-7.md#idx-35)

</li>
<li>

[law of total variance](./b-2.md#idx-13)

</li>
<li>

[log-partition function](./b-3.md#idx-17)

</li>
<li>

[multivariate Gaussian](./b-4.md#idx-19)

</li>
<li>

[mutual information](./b-5.md#idx-24)

</li>
<li>

[natural parameter](./b-3.md#idx-15)

</li>
<li>

[Pinsker’s inequality](./b-6.md#idx-30)

</li>
<li>

[precision matrix](./b-4.md#idx-20)

</li>
<li>

[probability space](./b-1.md#idx-1)

</li>
<li>

[Radon–Nikodym derivative](./b-1.md#idx-6)

</li>
<li>

[random variable](./b-1.md#idx-3)

</li>
<li>

[score function](./b-6.md#idx-31)

</li>
<li>

[sigma-algebra](./b-1.md#idx-2)

</li>
<li>

[sufficient statistic](./b-3.md#idx-16)

</li>
<li>

[tower rule](./b-2.md#idx-12)

</li>
<li>

[Wasserstein distance](./b-6.md#idx-34)

</li>
</ul>

</div>
