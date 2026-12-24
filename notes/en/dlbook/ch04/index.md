---
title: "Chapter 4 The Optimization Landscape and Diagnostics"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 4</span> The Optimization Landscape and Diagnostics {#top}

<span class="dl-lettrine">S</span>tochastic gradient descent, which relies on gradients, has proved its worth in many areas. But the gradient is only first-order information. This chapter goes two steps further. The first two sections are about methods that use <em>more information</em>: second-order methods that read curvature ([Section 4.1](./4-1.md)), and proximal operations that handle nondifferentiable penalties and constraints ([Section 4.2](./4-2.md)). The last three sections are about <em>the landscape itself</em>: the structure that remains where convexity has vanished ([Section 4.3](./4-3.md)), the actual frequency of saddle points and valleys ([Section 4.4](./4-4.md)), and how to diagnose training when it fails on that landscape ([Section 4.5](./4-5.md)).<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup> Since this chapter closes Part&nbsp;1, the diagnostic-order table of the last section is a page that the experiments of every later part will return to.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> Notation continues from [Chapter 3](../ch03/index.md): the objective function $f(\theta)$, the smoothness constant $L$, the strong convexity and PL constant $\mu$, and the Hessian $H=\nabla^2 f$. In this chapter, $J$ is the Jacobian of the outputs with respect to the parameters (outputs$\times$parameters), and $F$ is the Fisher information matrix.

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[4.1 Methods That Use Curvature](./4-1.md)

<ul>
<li>

[4.1.1 Deriving the Newton Update and the Uphill Problem at Saddle Points](./4-1.md#subsec-4-1-1)

</li>
<li>

[4.1.2 When the Gauss–Newton Approximation Coincides with the Fisher Information Matrix](./4-1.md#subsec-4-1-2)

</li>
<li>

[4.1.3 The Natural Gradient and Reparameterization Invariance](./4-1.md#subsec-4-1-3)

</li>
<li>

[4.1.4 Hessian–Vector Products from Two Backpropagation Passes](./4-1.md#subsec-4-1-4)

</li>
<li>

[4.1.5 Hessian Eigenvalue Distributions and the Sign of the Newton Direction in a Small Network](./4-1.md#subsec-4-1-5)

</li>
<li>

[4.1.6 The Kronecker Factorization Assumption behind K-FAC](./4-1.md#subsec-4-1-6)

</li>
<li>

[4.1.7 The Gap between Gain per Step and Wall-Clock Time](./4-1.md#subsec-4-1-7)

</li>
<li>

[4.1.8 Calculating the Newton Step and the Damping Constant at a Saddle Point](./4-1.md#subsec-4-1-8)

</li>
</ul>
</li>
<li>

[4.2 Proximal Gradient Methods and Constrained Optimization](./4-2.md)

<ul>
<li>

[4.2.1 The Definition of the Proximal Operator and Soft-Thresholding](./4-2.md#subsec-4-2-1)

</li>
<li>

[4.2.2 Projected Gradient Methods and Projection onto Convex Sets](./4-2.md#subsec-4-2-2)

</li>
<li>

[4.2.3 Why Subgradients Cannot Reach Exact Zeros](./4-2.md#subsec-4-2-3)

</li>
<li>

[4.2.4 A Quantitative Comparison of the Sparsity the Two Methods Produce](./4-2.md#subsec-4-2-4)

</li>
<li>

[4.2.5 Weight Decay Read as a Proximal Operation](./4-2.md#subsec-4-2-5)

</li>
<li>

[4.2.6 Calculating Soft-Thresholding and Shrinkage](./4-2.md#subsec-4-2-6)

</li>
</ul>
</li>
<li>

[4.3 What Remains Where Convexity Has Vanished](./4-3.md)

<ul>
<li>

[4.3.1 Three Things Convexity Provided and the Consequences of Losing Them](./4-3.md#subsec-4-3-1)

</li>
<li>

[4.3.2 Linear Convergence Restored under the PL Condition](./4-3.md#subsec-4-3-2)

</li>
<li>

[4.3.3 The Special Structure Created by Overparameterization and the Interpolation Condition](./4-3.md#subsec-4-3-3)

</li>
<li>

[4.3.4 The Loss along Linear Interpolation between Two Solutions and Mode Connectivity](./4-3.md#subsec-4-3-4)

</li>
<li>

[4.3.5 The Nonuniqueness of Optima Created by Symmetry](./4-3.md#subsec-4-3-5)

</li>
<li>

[4.3.6 Calculating the Solution Sets Left by the PL Condition and Symmetry](./4-3.md#subsec-4-3-6)

</li>
</ul>
</li>
<li>

[4.4 The Actual Frequency of Saddle Points, Plateaus, and Narrow Valleys](./4-4.md)

<ul>
<li>

[4.4.1 The Distribution of Critical-Point Indices on High-Dimensional Landscapes](./4-4.md#subsec-4-4-1)

</li>
<li>

[4.4.2 The Strict Saddle Property and Escape Guarantees for Perturbed Gradient Descent](./4-4.md#subsec-4-4-2)

</li>
<li>

[4.4.3 The Bulk and Outliers of the Hessian Spectrum](./4-4.md#subsec-4-4-3)

</li>
<li>

[4.4.4 Observing the Fraction of Negative Eigenvalues by Stage of Training](./4-4.md#subsec-4-4-4)

</li>
<li>

[4.4.5 The Weak Grounds of the Bad-Local-Minimum Explanation and Its Replacement](./4-4.md#subsec-4-4-5)

</li>
<li>

[4.4.6 Hand Calculations of Saddle Escape Times and Index Distributions](./4-4.md#subsec-4-4-6)

</li>
</ul>
</li>
<li>

[4.5 Hyperparameter Search and the Diagnosis of Training Failures](./4-5.md)

<ul>
<li>

[4.5.1 Four Search Strategies and the Assumptions Each Presupposes](./4-5.md#subsec-4-5-1)

</li>
<li>

[4.5.2 The Advantage of Random Search Seen through the Effective-Dimension Argument](./4-5.md#subsec-4-5-2)

</li>
<li>

[4.5.3 The Diagnostic-Order Table for Training Failures](./4-5.md#subsec-4-5-3)

</li>
<li>

[4.5.4 Distributions of Best Performance by Search Strategy at an Equal Budget](./4-5.md#subsec-4-5-4)

</li>
<li>

[4.5.5 The Error of Comparing Two Methods with Different Budgets](./4-5.md#subsec-4-5-5)

</li>
<li>

[4.5.6 Overfitting Created by Repeated Use of the Validation Set](./4-5.md#subsec-4-5-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[generalized Gauss–Newton (GGN)](./4-1.md#idx-3)

</li>
<li>

[Newton update](./4-1.md#idx-1)

</li>
<li>

[PL condition](./4-3.md#idx-7)

</li>
<li>

[proximal operator](./4-2.md#idx-5)

</li>
<li>

[reparameterization](./4-1.md#idx-4)

</li>
<li>

[saddle point](./4-1.md#idx-2)

</li>
<li>

[soft-thresholding](./4-2.md#idx-6)

</li>
<li>

[strict saddle](./4-4.md#idx-8)

</li>
</ul>

</div>
