---
title: "Chapter 3 Gradient-Based Optimization"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 3</span> Gradient-Based Optimization {#top}

<span class="dl-lettrine">I</span>f training ultimately means lowering the loss, how is the loss lowered? The ingredients are surprisingly simple: a single gradient, and decisions about how far to trust it and how far to step. Yet each of these decisions (learning rate, batch size, momentum, adaptivity, schedule, warmup) decides the success or failure of training, and these decisions are also what consume the most time in practice. The goal of this chapter is to carry out the calculation behind each decision, turning the memorization of recipes into an understanding of principles.<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup> We treat the convergence theorems with modesty: we prove exactly what they guarantee, and at the same time we nail down the fact that those guarantees do not explain the actual success of deep learning ([Section 3.2.6](./3-2.md#subsec-3-2-6)). The story of landscapes and diagnostics continues in [Chapter 4](../ch04/index.md).

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> Notation in this chapter: the objective function is written $f(\theta)$ (because the loss symbol $L$ is used in this chapter for the <em>smoothness constant</em>). $\eta$ is the learning rate, $B$ the batch size, $t$ the step, and $\kappa=L/\mu$ the condition number.

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[3.1 Gradient Descent and Stochastic Approximation](./3-1.md)

<ul>
<li>

[3.1.1 Proof That the Minibatch Gradient Estimator Is Unbiased](./3-1.md#subsec-3-1-1)

</li>
<li>

[3.1.2 The Variance of Gradient Estimates and the Batch Size](./3-1.md#subsec-3-1-2)

</li>
<li>

[3.1.3 The Descent Lemma](./3-1.md#subsec-3-1-3)

</li>
<li>

[3.1.4 Comparing Trajectories by Batch Size and Learning Rate on a Two-Dimensional Function](./3-1.md#subsec-3-1-4)

</li>
<li>

[3.1.5 Gradient Directions under Different Norms](./3-1.md#subsec-3-1-5)

</li>
<li>

[3.1.6 The Principle of Watching Training and Validation Curves Together](./3-1.md#subsec-3-1-6)

</li>
<li>

[3.1.7 Hand Calculations of Minibatch Variance and Safe Learning Rates](./3-1.md#subsec-3-1-7)

</li>
</ul>
</li>
<li>

[3.2 Foundations of Convergence Guarantees](./3-2.md)

<ul>
<li>

[3.2.1 Definitions of Smoothness and Strong Convexity](./3-2.md#subsec-3-2-1)

</li>
<li>

[3.2.2 Linear Convergence Rates and the Condition Number for Strongly Convex Functions](./3-2.md#subsec-3-2-2)

</li>
<li>

[3.2.3 How Fast the Gradient Norm Shrinks for Nonconvex Smooth Functions](./3-2.md#subsec-3-2-3)

</li>
<li>

[3.2.4 The Robbins–Monro Conditions and Guidelines for Schedule Design](./3-2.md#subsec-3-2-4)

</li>
<li>

[3.2.5 Deriving the Optimal Learning Rate for a Quadratic Function](./3-2.md#subsec-3-2-5)

</li>
<li>

[3.2.6 Three Gaps between Convergence Guarantees and Actual Training](./3-2.md#subsec-3-2-6)

</li>
<li>

[3.2.7 Calculating How the Condition Number Translates into Steps](./3-2.md#subsec-3-2-7)

</li>
</ul>
</li>
<li>

[3.3 Momentum and Nesterov](./3-3.md)

<ul>
<li>

[3.3.1 Optimal Coefficients and Convergence Rate of the Heavy-Ball Method](./3-3.md#subsec-3-3-1)

</li>
<li>

[3.3.2 Nesterov Acceleration and the Lower Bound for First-Order Methods](./3-3.md#subsec-3-3-2)

</li>
<li>

[3.3.3 Momentum and the Effective Learning Rate Read as an Exponential Moving Average](./3-3.md#subsec-3-3-3)

</li>
<li>

[3.3.4 Oscillation and Overshoot by Inertia Coefficient in a Narrow Valley](./3-3.md#subsec-3-3-4)

</li>
<li>

[3.3.5 Momentum Definitions That Differ across Implementations](./3-3.md#subsec-3-3-5)

</li>
<li>

[3.3.6 The Advantage of Acceleration Vanishes in the Stochastic Setting](./3-3.md#subsec-3-3-6)

</li>
<li>

[3.3.7 Calculating Inertia Coefficients and Effective Learning Rates](./3-3.md#subsec-3-3-7)

</li>
</ul>
</li>
<li>

[3.4 Adaptive Methods](./3-4.md)

<ul>
<li>

[3.4.1 Comparing Four Update Rules in a Single Notation](./3-4.md#subsec-3-4-1)

</li>
<li>

[3.4.2 The Regret Bound of AdaGrad and Its Advantage with Sparse Gradients](./3-4.md#subsec-3-4-2)

</li>
<li>

[3.4.3 Deriving the Bias-Correction Term](./3-4.md#subsec-3-4-3)

</li>
<li>

[3.4.4 Visualizing the Distribution of Effective Learning Rates by Layer](./3-4.md#subsec-3-4-4)

</li>
<li>

[3.4.5 The Flaw in the Convergence Proof of the Original Adam Paper](./3-4.md#subsec-3-4-5)

</li>
<li>

[3.4.6 How the Placement of $\varepsilon$ Changes the Algorithm](./3-4.md#subsec-3-4-6)

</li>
<li>

[3.4.7 The Debate over the Generalization Gap between Adam and SGD](./3-4.md#subsec-3-4-7)

</li>
<li>

[3.4.8 Calculating Bias Corrections and Adaptive Step Sizes](./3-4.md#subsec-3-4-8)

</li>
</ul>
</li>
<li>

[3.5 Learning-Rate Schedules](./3-5.md)

<ul>
<li>

[3.5.1 Exact Formulas and Boundary Conditions for Three Schedules](./3-5.md#subsec-3-5-1)

</li>
<li>

[3.5.2 Schedules as Annealing](./3-5.md#subsec-3-5-2)

</li>
<li>

[3.5.3 Where Restarts and Cyclical Learning Rates Meet Ensembles](./3-5.md#subsec-3-5-3)

</li>
<li>

[3.5.4 Final Loss Distributions by Schedule at an Equal Compute Budget](./3-5.md#subsec-3-5-4)

</li>
<li>

[3.5.5 Why Changing the Total Number of Steps Makes a Cosine Schedule Different](./3-5.md#subsec-3-5-5)

</li>
<li>

[3.5.6 The Danger of Single-Seed Comparisons](./3-5.md#subsec-3-5-6)

</li>
</ul>
</li>
<li>

[3.6 Early Curvature and Adam’s Variance Estimate](./3-6.md)

<ul>
<li>

[3.6.1 Calculating the Variance of the Early Second-Moment Estimate](./3-6.md#subsec-3-6-1)

</li>
<li>

[3.6.2 The Early Curvature Surge and the Time Variation of the Stable Learning-Rate Bound](./3-6.md#subsec-3-6-2)

</li>
<li>

[3.6.3 The Logic and Limits of Warmup-Free Alternatives](./3-6.md#subsec-3-6-3)

</li>
<li>

[3.6.4 Early Gradient Norms and Divergence by Warmup Length](./3-6.md#subsec-3-6-4)

</li>
<li>

[3.6.5 Four Distinct Grounds That Call for Warmup](./3-6.md#subsec-3-6-5)

</li>
</ul>
</li>
<li>

[3.7 The Linear Scaling Rule for Batch Size and Learning Rate](./3-7.md)

<ul>
<li>

[3.7.1 The Total-Update Conservation Argument and the Derivation of the Linear Scaling Rule](./3-7.md#subsec-3-7-1)

</li>
<li>

[3.7.2 The Square-Root Scaling Rule Born of Noise-Scale Conservation](./3-7.md#subsec-3-7-2)

</li>
<li>

[3.7.3 Iso-Loss Contours in the Batch-Size and Learning-Rate Plane](./3-7.md#subsec-3-7-3)

</li>
<li>

[3.7.4 The Debate over the Generalization Gap of Large Batches](./3-7.md#subsec-3-7-4)

</li>
<li>

[3.7.5 The Range Where the Rule Holds and Its Breakdown Point](./3-7.md#subsec-3-7-5)

</li>
</ul>
</li>
<li>

[3.8 The Gradient Noise Scale and the Critical Batch Size](./3-8.md)

<ul>
<li>

[3.8.1 The Noise Scale Defined by the Gradient Covariance](./3-8.md#subsec-3-8-1)

</li>
<li>

[3.8.2 The Pareto Curve of Step Count and Batch Size](./3-8.md#subsec-3-8-2)

</li>
<li>

[3.8.3 An Estimator Using Gradient Norms at Two Batch Sizes](./3-8.md#subsec-3-8-3)

</li>
<li>

[3.8.4 Tracking the Noise Scale during Training and Deciding When to Enlarge the Batch](./3-8.md#subsec-3-8-4)

</li>
<li>

[3.8.5 The Critical Batch Size Grows as Training Proceeds](./3-8.md#subsec-3-8-5)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[$\mu$-strong convexity](./3-2.md#idx-9)

</li>
<li>

[$L$-smoothness](./3-1.md#idx-7)

</li>
<li>

[batch](./3-1.md#idx-2)

</li>
<li>

[descent lemma](./3-1.md#idx-8)

</li>
<li>

[EMA](./3-4.md#idx-12)

</li>
<li>

[full batch](./3-1.md#idx-3)

</li>
<li>

[gradient descent](./3-1.md#idx-1)

</li>
<li>

[linear convergence](./3-2.md#idx-11)

</li>
<li>

[linear scaling rule](./3-7.md#idx-13)

</li>
<li>

[minibatch](./3-1.md#idx-4)

</li>
<li>

[minibatches sampled with replacement](./3-1.md#idx-6)

</li>
<li>

[online](./3-1.md#idx-5)

</li>
<li>

[PL inequality](./3-2.md#idx-10)

</li>
<li>

[square-root scaling rule](./3-7.md#idx-14)

</li>
</ul>

</div>
