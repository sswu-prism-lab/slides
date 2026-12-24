---
title: "Chapter 27 Normalizing Flows"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 27</span> Normalizing Flows {#top}

<span class="dl-lettrine">A</span> chain of invertible transformations splits the distribution. Starting from a simple distribution and applying differentiable, invertible transformations several times, one can track exactly how the density changes at each step. If [Chapter 26](../ch26/index.md) introduced latent variables and so created an integral, this chapter takes <strong>the road that creates no integral</strong>.

The price appears at once. Since the transformations must be invertible, the dimension cannot change, and since a determinant must be computed, the structure is restricted. These two constraints fix the place of flows in the triangle of [Section 25.2](../ch25/25-2.md)—they give the exact likelihood cheaply but pay in expressiveness.

This chapter has one character that the other chapters lack: <strong>flows lost on image generation benchmarks.</strong> Without hiding that fact, we must explain why they are still worth learning. There are two reasons. First, in applications that need an exact density they are still the best. Second—and more importantly—<strong>the flow matching of Chapter&nbsp;31 revived the ideas of this chapter.</strong> The concept of the vector field of a continuous-time flow meets diffusion and forms the final narrative of [Part 5](../index.md#part5).

The chapter is organized as follows. [Section 27.1](./27-1.md) sets up the change-of-variables formula and three requirements, and [Section 27.2](./27-2.md) covers how coupling layers satisfy all three. [Section 27.3](./27-3.md) covers the asymmetry of autoregressive flows, [Section 27.4](./27-4.md) the road to continuous time, and [Section 27.5](./27-5.md) why flows lost and where they remain.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[27.1 The Change-of-Variables Formula and the Jacobian Determinant](./27-1.md)

<ul>
<li>

[27.1.1 The Formula and Its Geometry](./27-1.md#subsec-27-1-1)

</li>
<li>

[27.1.2 Three Requirements](./27-1.md#subsec-27-1-2)

</li>
<li>

[27.1.3 Why a General Determinant Cannot Be Used](./27-1.md#subsec-27-1-3)

</li>
<li>

[27.1.4 By Hand in One Dimension](./27-1.md#subsec-27-1-4)

</li>
<li>

[27.1.5 Seeing the Change of Volume](./27-1.md#subsec-27-1-5)

</li>
<li>

[27.1.6 A Flow Cannot Change the Dimension](./27-1.md#subsec-27-1-6)

</li>
<li>

[27.1.7 On a Low-Dimensional Manifold the Density Is Undefined](./27-1.md#subsec-27-1-7)

</li>
</ul>
</li>
<li>

[27.2 Coupling Flows: RealNVP and Glow](./27-2.md)

<ul>
<li>

[27.2.1 The Affine Coupling Layer and the Triangular Jacobian](./27-2.md#subsec-27-2-1)

</li>
<li>

[27.2.2 Permutations and Invertible $1\times1$ Convolutions](./27-2.md#subsec-27-2-2)

</li>
<li>

[27.2.3 The Limits of a Single Coupling Layer](./27-2.md#subsec-27-2-3)

</li>
<li>

[27.2.4 The Jacobian of a Two-Dimensional Coupling Layer](./27-2.md#subsec-27-2-4)

</li>
<li>

[27.2.5 Measuring Depth, Permutations, and Stability Together](./27-2.md#subsec-27-2-5)

</li>
<li>

[27.2.6 Numerical Instability of the Scale Term](./27-2.md#subsec-27-2-6)

</li>
<li>

[27.2.7 Data-Dependent Initialization and Reproducibility](./27-2.md#subsec-27-2-7)

</li>
</ul>
</li>
<li>

[27.3 Autoregressive Flows—The Asymmetry Between Sampling and Density Evaluation](./27-3.md)

<ul>
<li>

[27.3.1 Two Directions and Their Asymmetry](./27-3.md#subsec-27-3-1)

</li>
<li>

[27.3.2 Density Distillation](./27-3.md#subsec-27-3-2)

</li>
<li>

[27.3.3 Counting Sequential Operations](./27-3.md#subsec-27-3-3)

</li>
<li>

[27.3.4 Measuring the Asymmetry and the Order Dependence](./27-3.md#subsec-27-3-4)

</li>
<li>

[27.3.5 An Exact Likelihood Does Not Mean a Cheap One](./27-3.md#subsec-27-3-5)

</li>
<li>

[27.3.6 The Choice of Autoregressive Order Changes Performance](./27-3.md#subsec-27-3-6)

</li>
</ul>
</li>
<li>

[27.4 Continuous Normalizing Flows and FFJORD](./27-4.md)

<ul>
<li>

[27.4.1 The Instantaneous Change-of-Variables Formula](./27-4.md#subsec-27-4-1)

</li>
<li>

[27.4.2 The Hutchinson Trace Estimator](./27-4.md#subsec-27-4-2)

</li>
<li>

[27.4.3 Why Regularization Is Needed](./27-4.md#subsec-27-4-3)

</li>
<li>

[27.4.4 The Variance of the Hutchinson Estimator and the Number of Samples](./27-4.md#subsec-27-4-4)

</li>
<li>

[27.4.5 Measuring NFE and Regularization](./27-4.md#subsec-27-4-5)

</li>
<li>

[27.4.6 The Variance of the Trace Estimate Shakes Training](./27-4.md#subsec-27-4-6)

</li>
<li>

[27.4.7 The Nondeterminism of Adaptive Solvers](./27-4.md#subsec-27-4-7)

</li>
</ul>
</li>
<li>

[27.5 Why Flows Did Not Win](./27-5.md)

<ul>
<li>

[27.5.1 Three Constraints](./27-5.md#subsec-27-5-1)

</li>
<li>

[27.5.2 Quantifying the Loss of Expressiveness](./27-5.md#subsec-27-5-2)

</li>
<li>

[27.5.3 Where Flows Nevertheless Remain](./27-5.md#subsec-27-5-3)

</li>
<li>

[27.5.4 Competing on the Same Budget](./27-5.md#subsec-27-5-4)

</li>
<li>

[27.5.5 “Lost” on Which Benchmark?](./27-5.md#subsec-27-5-5)

</li>
<li>

[27.5.6 Chapter&nbsp;31 Revived Flows](./27-5.md#subsec-27-5-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[change-of-variables formula](./27-1.md#idx-1)

</li>
<li>

[continuous normalizing flow](./27-4.md#idx-7)

</li>
<li>

[coupling layer](./27-2.md#idx-3)

</li>
<li>

[Hutchinson estimator](./27-4.md#idx-8)

</li>
<li>

[IAF](./27-3.md#idx-6)

</li>
<li>

[MAF](./27-3.md#idx-5)

</li>
<li>

[normalizing flow](./27-1.md#idx-2)

</li>
<li>

[RealNVP](./27-2.md#idx-4)

</li>
</ul>

</div>
