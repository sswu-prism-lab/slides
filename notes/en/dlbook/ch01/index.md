---
title: "Chapter 1 Formalizing Learning and Function Approximation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 1</span> Formalizing Learning and Function Approximation {#top}

<span class="dl-lettrine">D</span>esigning a deep learning method divides broadly into two parts. The first is “learning,” which, put simply, means the process of fitting a model to solve a given problem. The second is “inference,” which, again put simply, means the process of using the trained model in earnest to solve new problems. In this chapter we formalize learning with mathematical rigor and examine the process of approximation, viewing a model as a function.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[1.1 The Data-Generating Distribution and Risk](./1-1.md)

<ul>
<li>

[1.1.1 Definitions](./1-1.md#subsec-1-1-1)

</li>
<li>

[1.1.2 Empirical Risk Minimization](./1-1.md#subsec-CH01-SEC1-SUBSEC2-erm)

</li>
<li>

[1.1.3 Finite Hypothesis Sets](./1-1.md#subsec-CH01-SEC1-SUBSEC3-finite-hypothesis-set)

</li>
<li>

[1.1.4 Measuring the Convergence of the Empirical Risk](./1-1.md#subsec-1-1-4)

</li>
<li>

[1.1.5 The i.i.d. Assumption](./1-1.md#subsec-CH01-SEC1-SUBSEC3-assumption-of-iid)

</li>
<li>

[1.1.6 Separating the Roles of the Training, Validation, and Test Datasets](./1-1.md#subsec-1-1-6)

</li>
</ul>
</li>
<li>

[1.2 The Bayes-Optimal Predictor and the Unreachable Lower Bound](./1-2.md)

<ul>
<li>

[1.2.1 Definitions](./1-2.md#subsec-1-2-1)

</li>
<li>

[1.2.2 Deriving the Closed Forms for Each Loss](./1-2.md#subsec-CH01-SEC2-SUBSEC2-closed-form-of-losses)

</li>
<li>

[1.2.3 Bayes Error Rate of Equal-Variance Gaussians](./1-2.md#subsec-1-2-3)

</li>
<li>

[1.2.4 Measuring the Optimal Solution Determined by the Loss](./1-2.md#subsec-1-2-4)

</li>
<li>

[1.2.5 Why the Minimum Risk Is Not $0$](./1-2.md#subsec-1-2-5)

</li>
<li>

[1.2.6 The Representation Dependence of the Bayes Risk](./1-2.md#subsec-CH01-SEC2-SUBSEC5-feature-dependency)

</li>
</ul>
</li>
<li>

[1.3 When the Boundaries between Supervised, Unsupervised, and Self-Supervised Learning Blur](./1-3.md)

<ul>
<li>

[1.3.1 The Condition and the Prediction in Each Kind of Learning](./1-3.md#subsec-1-3-1)

</li>
<li>

[1.3.2 Self-Supervised Learning Revisited](./1-3.md#subsec-1-3-2)

</li>
<li>

[1.3.3 Semi-Supervised, Weakly Supervised, and Multiple-Instance Learning](./1-3.md#subsec-1-3-3)

</li>
<li>

[1.3.4 Design Choices in Unsupervised Learning](./1-3.md#subsec-1-3-4)

</li>
</ul>
</li>
<li>

[1.4 Hypothesis Spaces and Inductive Bias](./1-4.md)

<ul>
<li>

[1.4.1 Definition of the Hypothesis Space $\mathcal{H}$](./1-4.md#subsec-1-4-1)

</li>
<li>

[1.4.2 Three Sources of Inductive Bias](./1-4.md#subsec-1-4-2)

</li>
<li>

[1.4.3 Outcomes Determined by the Bias](./1-4.md#subsec-1-4-3)

</li>
<li>

[1.4.4 Measuring Sample Efficiency Governed by the Architecture](./1-4.md#subsec-1-4-4)

</li>
<li>

[1.4.5 Three Different Meanings of Bias](./1-4.md#subsec-1-4-5)

</li>
</ul>
</li>
<li>

[1.5 The No Free Lunch Theorem](./1-5.md)

<ul>
<li>

[1.5.1 The Precise Statement and Assumptions of the Theorem](./1-5.md#subsec-1-5-1)

</li>
<li>

[1.5.2 Proof of the Theorem](./1-5.md#subsec-1-5-2)

</li>
<li>

[1.5.3 The Theorem for $|\mathcal{X}|=3$](./1-5.md#subsec-1-5-3)

</li>
<li>

[1.5.4 Application to the Real World](./1-5.md#subsec-1-5-4)

</li>
<li>

[1.5.5 Misuses of the Theorem](./1-5.md#subsec-1-5-5)

</li>
</ul>
</li>
<li>

[1.6 The Three-Way Split into Approximation, Estimation, and Optimization Errors](./1-6.md)

<ul>
<li>

[1.6.1 Separating the Three Terms Numerically](./1-6.md#subsec-1-6-1)

</li>
<li>

[1.6.2 Separating the Sizes of the Three Error Terms](./1-6.md#subsec-1-6-2)

</li>
</ul>
</li>
<li>

[1.7 The Universal Approximation Theorem](./1-7.md)

<ul>
<li>

[1.7.1 The Precise Statement of the Theorem](./1-7.md#subsec-1-7-1)

</li>
<li>

[1.7.2 Proof of the Theorem](./1-7.md#subsec-1-7-2)

</li>
<li>

[1.7.3 Bounded Width and Unbounded Depth](./1-7.md#subsec-1-7-3)

</li>
<li>

[1.7.4 Example: The One-Dimensional Sawtooth Function](./1-7.md#subsec-1-7-4)

</li>
<li>

[1.7.5 What the Theorem Cannot Tell Us](./1-7.md#subsec-1-7-5)

</li>
<li>

[1.7.6 The Gap between Representable and Computable](./1-7.md#subsec-1-7-6)

</li>
</ul>
</li>
<li>

[1.8 The Representational Efficiency of Depth](./1-8.md)

<ul>
<li>

[1.8.1 The Sawtooth Construction](./1-8.md#subsec-1-8-1)

</li>
<li>

[1.8.2 Statement of the Lower-Bound Theorem](./1-8.md#subsec-1-8-2)

</li>
<li>

[1.8.3 Measuring the Number of Linear Pieces and Reproducing a Learning Failure](./1-8.md#subsec-1-8-3)

</li>
<li>

[1.8.4 The Effect of the Number of Linear Regions](./1-8.md#subsec-1-8-4)

</li>
<li>

[1.8.5 The Separation Theorem Revisited](./1-8.md#subsec-1-8-5)

</li>
</ul>
</li>
<li>

[1.9 Problems on Which Deep Learning Often Fails](./1-9.md)

<ul>
<li>

[1.9.1 Gradient Boosting on Tabular Data](./1-9.md#subsec-1-9-1)

</li>
<li>

[1.9.2 The Geometry of Extrapolation Failure](./1-9.md#subsec-1-9-2)

</li>
<li>

[1.9.3 Prediction and Uncertainty outside the Training Interval](./1-9.md#subsec-1-9-3)

</li>
<li>

[1.9.4 Causes of Failure and the Role of the Model](./1-9.md#subsec-1-9-4)

</li>
<li>

[1.9.5 Writing a Decision Checklist](./1-9.md#subsec-1-9-5)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[Bayes risk](./1-2.md#idx-17)

</li>
<li>

[Bayes-optimal predictor](./1-2.md#idx-16)

</li>
<li>

[conditional median](./1-2.md#idx-19)

</li>
<li>

[conditional risk](./1-2.md#idx-14)

</li>
<li>

[convex hull](./1-9.md#idx-27)

</li>
<li>

[data-generating distribution](./1-1.md#idx-1)

</li>
<li>

[effective sample size](./1-1.md#idx-13)

</li>
<li>

[empirical risk](./1-1.md#idx-5)

</li>
<li>

[empirical risk minimization](./1-1.md#idx-9)

</li>
<li>

[excess risk](./1-2.md#idx-18)

</li>
<li>

[expected loss](./1-1.md#idx-4)

</li>
<li>

[hypothesis space](./1-4.md#idx-20)

</li>
<li>

[i.i.d.](./1-1.md#idx-8)

</li>
<li>

[i.i.d. assumption](./1-1.md#idx-7)

</li>
<li>

[inductive bias](./1-4.md#idx-22)

</li>
<li>

[loss function](./1-1.md#idx-2)

</li>
<li>

[NFL theorem](./1-5.md#idx-23)

</li>
<li>

[no free lunch](./1-5.md#idx-24)

</li>
<li>

[number of linear pieces](./1-8.md#idx-26)

</li>
<li>

[optimism bias](./1-1.md#idx-11)

</li>
<li>

[posterior expected loss](./1-2.md#idx-15)

</li>
<li>

[product measure](./1-1.md#idx-6)

</li>
<li>

[reachable set](./1-4.md#idx-21)

</li>
<li>

[risk](./1-1.md#idx-3)

</li>
<li>

[unbiased estimator](./1-1.md#idx-10)

</li>
<li>

[union bound](./1-1.md#idx-12)

</li>
<li>

[universal approximation theorem](./1-7.md#idx-25)

</li>
</ul>

</div>
