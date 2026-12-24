---
title: "Appendix H Power-Law Fitting and Validation Procedures"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Appendix H</span> Power-Law Fitting and Validation Procedures {#top}

This appendix collects the procedures announced in [Section 45.4.6](../ch45/45-4.md#subsec-45-4-6). It is the common validation tool for every place where this book claims a power law: the exponents of scaling laws ([Section 38.1](../ch38/38-1.md)), the heavy tails of weight spectra ([Section 44.3](../ch44/44-3.md)), the critical exponents of phase transitions in learning ([Section 36.5](../ch36/36-5.md)), the claim of scale-free networks ([Section 45.4.8](../ch45/45-4.md#subsec-45-4-8)), and the tail index of SGD noise ([Section 45.2](../ch45/45-2.md)).

<div class="dl-thm dl-remark" id="remark-H-0-1-index">

<span class="dl-thm-head">Remark H.0.1</span> <span class="dl-thm-title">(<strong>Distinguish first—two different problems</strong>)</span> The single phrase “power law” refers to two problems that are statistically quite different. This appendix treats them separately, in H.2–H.4 and H.5, and <strong>the procedures must not be mixed.</strong>

<ul class="dl-list">
<li>

<strong>Problem 1 (fitting a distribution)</strong>: did the observed <em>sample</em> come from a distribution with $p(x)\propto x^{-\alpha}$? Degree distributions, singular value distributions, and avalanche sizes belong here. The sample is the data, and a density is estimated.

</li>
<li>

<strong>Problem 2 (fitting a relation)</strong>: is there a relation $L\approx AN^{-\alpha}$ between two <em>quantities</em>? Scaling laws belong here. The observations are pairs $(N_{i},L_{i})$, and a regression is performed.

</li>
</ul>

Regression must not be used for Problem 1, and the Clauset procedure (H.3) cannot be used for Problem 2. [Chapter 38](../ch38/index.md) and [Section 45.4](../ch45/45-4.md) use the same words but call for different procedures.

</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[H.1 Why a Log–Log Straight Line Is Not Evidence](./h-1.md)

<ul>
</ul>
</li>
<li>

[H.2 Definition and Basic Properties](./h-2.md)

<ul>
</ul>
</li>
<li>

[H.3 The Procedure (Problem 1: Fitting a Distribution)](./h-3.md)

<ul>
</ul>
</li>
<li>

[H.4 Reporting Protocol](./h-4.md)

<ul>
</ul>
</li>
<li>

[H.5 Problem 2: Regression Fitting of Scaling Laws](./h-5.md)

<ul>
</ul>
</li>
<li>

[H.6 Checklist of Applications](./h-6.md)

<ul>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[power law](./h-2.md#idx-1)

</li>
</ul>

</div>
