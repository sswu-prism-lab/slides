---
title: "Appendix E Probability Inequalities"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Appendix E</span> Probability Inequalities {#top}

This appendix answers one question. <strong>How far can a sample mean stray from the true mean?</strong> The whole generalization theory of Part&nbsp;6 is a variation on this question, and it is also the first computation the reader meets in [Section 1.1.3](../ch01/1-1.md#subsec-1-1-3).

The inequalities form a single chain in which the assumptions grow stronger and, in return, the bounds improve. From Markov (nonnegativity only) to Chebyshev (variance), Chernoff (moment generating function), Hoeffding (boundedness), and Bernstein (boundedness + variance), the decay of the tail probability changes from polynomial to exponential. <strong>Look at this chain first, then read the individual inequalities.</strong>

<div class="dl-table" id="tab-E-1">
<div class="dl-table-cap">

<span class="dl-cap-label">Table E.1</span> A Map of This Appendix

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Inequality</strong>

</th><th style="text-align:left">

<strong>What it requires</strong>

</th><th style="text-align:left">

<strong>Tail decay</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

Markov

</td><td style="text-align:left">

$Z\geq0$

</td><td style="text-align:left">

$1/t$

</td></tr>
<tr><td style="text-align:left">

Chebyshev

</td><td style="text-align:left">

$\operatorname{Var}[Z]<\infty$

</td><td style="text-align:left">

$1/t^{2}$

</td></tr>
<tr><td style="text-align:left">

Chernoff

</td><td style="text-align:left">

Existence of the MGF

</td><td style="text-align:left">

Exponential

</td></tr>
<tr><td style="text-align:left">

Hoeffding

</td><td style="text-align:left">

Independent, bounded

</td><td style="text-align:left">

$e^{-2nt^{2}/B^{2}}$

</td></tr>
<tr><td style="text-align:left">

Bernstein

</td><td style="text-align:left">

Independent, bounded, variance (the smaller, the better)

</td><td style="text-align:left">

$e^{-nt^{2}/(2\sigma^{2}+2bt/3)}$

</td></tr>
<tr><td style="text-align:left">

McDiarmid

</td><td style="text-align:left">

Independent, bounded differences ($g$ need not be a sum)

</td><td style="text-align:left">

$e^{-2t^{2}/\sum c_{i}^{2}}$

</td></tr>
<tr><td style="text-align:left">

Azuma–Hoeffding

</td><td style="text-align:left">

Martingale, bounded increments (independence not needed)

</td><td style="text-align:left">

$e^{-t^{2}/2\sum c_{k}^{2}}$

</td></tr>
<tr><td style="text-align:left">

Sub-Gaussian

</td><td style="text-align:left">

Tails no heavier than Gaussian

</td><td style="text-align:left">

$e^{-t^{2}/2\sigma^{2}}$

</td></tr>
<tr><td style="text-align:left">

Matrix Bernstein

</td><td style="text-align:left">

Independent, bounded, matrix-valued

</td><td style="text-align:left">

$(d_{1}+d_{2})e^{-t^{2}/(2\bar\nu+2bt/3)}$

</td></tr>
</tbody>
</table>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[E.1 Jensen’s Inequality](./e-1.md)

<ul>
</ul>
</li>
<li>

[E.2 Markov’s Inequality](./e-2.md)

<ul>
</ul>
</li>
<li>

[E.3 Chebyshev’s Inequality](./e-3.md)

<ul>
</ul>
</li>
<li>

[E.4 The Chernoff Method](./e-4.md)

<ul>
</ul>
</li>
<li>

[E.5 Hoeffding’s Inequality](./e-5.md)

<ul>
</ul>
</li>
<li>

[E.6 Bernstein’s Inequality](./e-6.md)

<ul>
</ul>
</li>
<li>

[E.7 McDiarmid’s Inequality](./e-7.md)

<ul>
</ul>
</li>
<li>

[E.8 Sub-Gaussian and Sub-Exponential Variables](./e-8.md)

<ul>
</ul>
</li>
<li>

[E.9 Matrix Concentration](./e-9.md)

<ul>
</ul>
</li>
<li>

[E.10 Summary and Usage Guide](./e-10.md)

<ul>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[Azuma–Hoeffding inequality](./e-7.md#idx-8)

</li>
<li>

[Bernstein’s inequality](./e-6.md#idx-7)

</li>
<li>

[Chebyshev’s inequality](./e-3.md#idx-3)

</li>
<li>

[Chernoff bound](./e-4.md#idx-4)

</li>
<li>

[Hoeffding’s inequality](./e-5.md#idx-5)

</li>
<li>

[Jensen’s inequality](./e-1.md#idx-1)

</li>
<li>

[Markov’s inequality](./e-2.md#idx-2)

</li>
<li>

[matrix Bernstein inequality](./e-9.md#idx-13)

</li>
<li>

[McDiarmid’s inequality](./e-7.md#idx-9)

</li>
<li>

[sub-exponential](./e-8.md#idx-12)

</li>
<li>

[sub-Gaussian](./e-8.md#idx-11)

</li>
<li>

[symmetrization](./e-7.md#idx-10)

</li>
<li>

[union bound](./e-5.md#idx-6)

</li>
</ul>

</div>
