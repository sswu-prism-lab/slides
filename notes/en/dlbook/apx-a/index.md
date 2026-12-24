---
title: "Appendix A Linear Algebra"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Appendix A</span> Linear Algebra {#top}

This appendix gathers in one place the linear algebra that the main text presupposes. Proofs are attached only to results the main text actually leans on; results that are easy to find in standard textbooks are stated without proof and marked <strong>&#91;Proof in the literature&#93;</strong>. The <em>Where it is used</em> passage at the end of most sections says which part of the main text each result supports.

<div class="dl-table" id="tab-A-1">
<div class="dl-table-cap">

<span class="dl-cap-label">Table A.1</span> Places in the Main Text That Presuppose This Appendix

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Appendix item</strong>

</th><th style="text-align:left">

<strong>Where it is presupposed</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

A.1 Vector spaces, subspaces, rank

</td><td style="text-align:left">

[Section 2.4.2](../ch02/2-4.md#subsec-2-4-2) (rank of the softmax Jacobian), [Section 5.3](../ch05/5-3.md)

</td></tr>
<tr><td style="text-align:left">

A.2 Eigenvalue decomposition

</td><td style="text-align:left">

[Section 3.2](../ch03/3-2.md) (convergence rates), [Chapter 4](../ch04/index.md) (optimization landscape), [Section 7.5](../ch07/7-5.md), [Section 15.5](../ch15/15-5.md)

</td></tr>
<tr><td style="text-align:left">

A.3 Singular value decomposition

</td><td style="text-align:left">

Part&nbsp;4 (representation), [Section 44.3](../ch44/44-3.md) (weight spectra), [Chapter 54](../ch54/index.md) (low-rank adaptation)

</td></tr>
<tr><td style="text-align:left">

A.4 Norms

</td><td style="text-align:left">

[Chapter 10](../ch10/index.md) (regularization), [Section 12.3](../ch12/12-3.md) (vanishing and exploding), [Chapter 48](../ch48/index.md)

</td></tr>
<tr><td style="text-align:left">

A.5 Condition number

</td><td style="text-align:left">

[Section 3.2.2](../ch03/3-2.md#subsec-3-2-2), [Section 3.3.1](../ch03/3-3.md#subsec-3-3-1), [Chapter 8](../ch08/index.md) (motivation for normalization layers)

</td></tr>
<tr><td style="text-align:left">

A.6 Frequently used matrix identities

</td><td style="text-align:left">

[Appendix B.4](../apx-b/b-4.md) (Gaussian conditioning), [Section 4.1](../ch04/4-1.md) (natural gradient)

</td></tr>
<tr><td style="text-align:left">

A.7 Projection, least squares, ridge regression

</td><td style="text-align:left">

[Section 2.11](../ch02/2-11.md) (MAP and ridge regression), [Chapter 34](../ch34/index.md) (implicit regularization)

</td></tr>
</tbody>
</table>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[A.1 Vector Spaces, Subspaces, and Rank](./a-1.md)

<ul>
</ul>
</li>
<li>

[A.2 Eigenvalue Decomposition](./a-2.md)

<ul>
</ul>
</li>
<li>

[A.3 Singular Value Decomposition](./a-3.md)

<ul>
</ul>
</li>
<li>

[A.4 Norms](./a-4.md)

<ul>
</ul>
</li>
<li>

[A.5 Condition Number](./a-5.md)

<ul>
</ul>
</li>
<li>

[A.6 Frequently Used Matrix Identities](./a-6.md)

<ul>
</ul>
</li>
<li>

[A.7 Projection, Least Squares, and Ridge Regression](./a-7.md)

<ul>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[Cauchy–Schwarz inequality](./a-4.md#idx-26)

</li>
<li>

[column space](./a-1.md#idx-1)

</li>
<li>

[condition number](./a-5.md#idx-29)

</li>
<li>

[Courant–Fischer theorem](./a-2.md#idx-13)

</li>
<li>

[dual norm](./a-4.md#idx-24)

</li>
<li>

[Eckart–Young–Mirsky theorem](./a-3.md#idx-18)

</li>
<li>

[eigenvalue](./a-2.md#idx-6)

</li>
<li>

[eigenvector](./a-2.md#idx-7)

</li>
<li>

[Frobenius norm](./a-4.md#idx-22)

</li>
<li>

[Gelfand’s formula](./a-4.md#idx-28)

</li>
<li>

[Hölder’s inequality](./a-4.md#idx-25)

</li>
<li>

[Kronecker product](./a-6.md#idx-33)

</li>
<li>

[norm](./a-4.md#idx-20)

</li>
<li>

[nuclear norm](./a-4.md#idx-23)

</li>
<li>

[null space](./a-1.md#idx-2)

</li>
<li>

[Perron–Frobenius theorem](./a-2.md#idx-15)

</li>
<li>

[positive definite](./a-2.md#idx-10)

</li>
<li>

[positive semidefinite](./a-2.md#idx-11)

</li>
<li>

[power iteration](./a-2.md#idx-14)

</li>
<li>

[pseudoinverse](./a-3.md#idx-19)

</li>
<li>

[rank](./a-1.md#idx-4)

</li>
<li>

[rank–nullity theorem](./a-1.md#idx-5)

</li>
<li>

[Rayleigh quotient](./a-2.md#idx-12)

</li>
<li>

[row space](./a-1.md#idx-3)

</li>
<li>

[Schur complement](./a-6.md#idx-32)

</li>
<li>

[Sherman–Morrison formula](./a-6.md#idx-31)

</li>
<li>

[singular value](./a-3.md#idx-17)

</li>
<li>

[singular value decomposition](./a-3.md#idx-16)

</li>
<li>

[spectral norm](./a-4.md#idx-21)

</li>
<li>

[spectral radius](./a-4.md#idx-27)

</li>
<li>

[spectral theorem](./a-2.md#idx-9)

</li>
<li>

[spectrum](./a-2.md#idx-8)

</li>
<li>

[Woodbury identity](./a-6.md#idx-30)

</li>
</ul>

</div>
