---
title: "Appendix C Optimization"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Appendix C</span> Optimization {#top}

This appendix collects the optimization vocabulary used in [Chapter 3](../ch03/index.md) and [Chapter 4](../ch04/index.md). Only the last section (the Laplace approximation) is different in character: it is a tool that converts the single minimum found by optimization into the value of an integral, and Part&nbsp;7 and [Section 50.3](../ch50/50-3.md) call on this appendix again for it. Deep learning losses are not convex, yet <em>convex theory is still needed</em>, for two reasons. First, most nonconvex results are obtained by localizing the proof of the convex case. Second, one has to know exactly where the guarantees break in order to give grounds for the statement in [Section 3.2.6](../ch03/3-2.md#subsec-3-2-6) that “these guarantees do not explain deep learning.”

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[C.1 Convexity](./c-1.md)

<ul>
</ul>
</li>
<li>

[C.2 Lagrange Duality](./c-2.md)

<ul>
</ul>
</li>
<li>

[C.3 KKT](./c-3.md)

<ul>
</ul>
</li>
<li>

[C.4 Summary of Convergence Rates](./c-4.md)

<ul>
</ul>
</li>
<li>

[C.5 Proximal Operators and Separable Penalties](./c-5.md)

<ul>
</ul>
</li>
<li>

[C.6 Laplace Approximation](./c-6.md)

<ul>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[complementary slackness](./c-3.md#idx-13)

</li>
<li>

[convex function](./c-1.md#idx-2)

</li>
<li>

[convex set](./c-1.md#idx-1)

</li>
<li>

[descent lemma](./c-1.md#idx-5)

</li>
<li>

[dual function](./c-2.md#idx-8)

</li>
<li>

[duality gap](./c-2.md#idx-9)

</li>
<li>

[KKT conditions](./c-3.md#idx-12)

</li>
<li>

[Lagrangian](./c-2.md#idx-7)

</li>
<li>

[Laplace approximation](./c-6.md#idx-17)

</li>
<li>

[PL condition](./c-1.md#idx-6)

</li>
<li>

[proximal operator](./c-5.md#idx-15)

</li>
<li>

[Slater’s condition](./c-2.md#idx-11)

</li>
<li>

[smoothness](./c-1.md#idx-4)

</li>
<li>

[soft thresholding](./c-5.md#idx-16)

</li>
<li>

[strong convexity](./c-1.md#idx-3)

</li>
<li>

[strong duality](./c-2.md#idx-10)

</li>
<li>

[subdifferential optimality condition](./c-5.md#idx-14)

</li>
</ul>

</div>
