---
title: "Chapter 37 The Information Perspective"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 37</span> The Information Perspective {#top}

<span class="dl-lettrine">A</span>ttempts to describe learning as a flow of information are old and attractive. The picture in which, with each layer passed, information about the input shrinks while information about the label remains is simple; because it has no units, it seems to make even models with different architectures comparable; and it seems to let one write ‘good representations’ down as an objective function.

This chapter examines that picture, but in the reverse of the usual order. Usually the information bottleneck objective is introduced first, experiments are shown, and criticism is appended; this chapter instead <strong>first asks when that language is defined.</strong> The reason is simple. In a deterministic network $I(X;T)$ is not a finite value, and with an information plane drawn in ignorance of that fact, there is no telling what has been plotted.

The order is as follows. We first prove that mutual information diverges for deterministic maps and, given that, pin down what the figures in the literature actually measured ([Section 37.1](./37-1.md)). We then see why estimating mutual information from samples is fundamentally hard ([Section 37.2](./37-2.md)). Next we define the information bottleneck objective and measure how far what the variational approximation actually optimizes is from the original objective ([Section 37.3](./37-3.md)). The fourth section reproduces the debate over the compression phase; it is the eighth reproducibility case in this book ([Section 37.4](./37-4.md)). Finally, changing direction, we look in minimum description length for what information theory has actually given deep learning ([Section 37.5](./37-5.md)).

The four grades of [Table 34.2](../ch34/34-8.md#tab-34-8-7-status) in [Chapter 34](../ch34/index.md) are useful in this chapter too. [Section 37.1](./37-1.md) and [Section 37.5](./37-5.md) contain <strong>theorems</strong>, and there is one more in the Gaussian case of [Section 37.3](./37-3.md). Most of the rest are <strong>observations</strong>, and the statement “the layers compress information” is still a <strong>metaphor</strong>.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[37.1 The Problem That Mutual Information Is Infinite in Deterministic Networks](./37-1.md)

<ul>
<li>

[37.1.1 Showing That Mutual Information Diverges for Deterministic Maps](./37-1.md#subsec-37-1-1)

</li>
<li>

[37.1.2 The Different Quantities Created by Discretization and Added Noise](./37-1.md#subsec-37-1-2)

</li>
<li>

[37.1.3 Alternatives: Stochastic Networks, Noise Injection, and Other Information Quantities](./37-1.md#subsec-37-1-3)

</li>
<li>

[37.1.4 Mutual Information under Invertible Maps and the Entropy of the Input](./37-1.md#subsec-37-1-4)

</li>
<li>

[37.1.5 The Rest of This Chapter Stands on This Problem](./37-1.md#subsec-37-1-5)

</li>
<li>

[37.1.6 Always Checking What the Amount of Information Is About](./37-1.md#subsec-37-1-6)

</li>
</ul>
</li>
<li>

[37.2 The Fundamental Difficulty of Estimating Mutual Information](./37-2.md)

<ul>
<li>

[37.2.1 Lower Bounds on Sample-Based Estimation and the Exponential Demand for Samples](./37-2.md#subsec-37-2-1)

</li>
<li>

[37.2.2 Bias–Variance and Saturation of Variational Estimators](./37-2.md#subsec-37-2-2)

</li>
<li>

[37.2.3 Practical Guidelines for Reading Estimates in High Dimensions](./37-2.md#subsec-37-2-3)

</li>
<li>

[37.2.4 Computing the Gap between the True Value and the Estimate for Correlated Gaussians](./37-2.md#subsec-37-2-4)

</li>
<li>

[37.2.5 Measuring the Bias of Each Estimator as a Function of Dimension and Sample Size](./37-2.md#subsec-37-2-5)

</li>
<li>

[37.2.6 The Ban on Interpreting Absolute Values and the Validity of Relative Comparisons](./37-2.md#subsec-37-2-6)

</li>
<li>

[37.2.7 The Possibility That an Estimator Measures Something Other Than Mutual Information](./37-2.md#subsec-37-2-7)

</li>
</ul>
</li>
<li>

[37.3 The Information Bottleneck Objective](./37-3.md)

<ul>
<li>

[37.3.1 The Lagrangian Form of the Definition and the Interpretation of Its Two Terms](./37-3.md#subsec-37-3-1)

</li>
<li>

[37.3.2 The Relation to Rate–Distortion Theory](./37-3.md#subsec-37-3-2)

</li>
<li>

[37.3.3 What the Variational Approximation Actually Optimizes](./37-3.md#subsec-37-3-3)

</li>
<li>

[37.3.4 Checking the Closed-Form Solution in the Gaussian Case](./37-3.md#subsec-37-3-4)

</li>
<li>

[37.3.5 Information-Plane Trajectories as a Function of the Coefficient](./37-3.md#subsec-37-3-5)

</li>
<li>

[37.3.6 It Defines the Goal of the Representation, Not an Algorithm](./37-3.md#subsec-37-3-6)

</li>
<li>

[37.3.7 When the Bounds Are Loose, Optimization Becomes Unrelated to the Original Objective](./37-3.md#subsec-37-3-7)

</li>
</ul>
</li>
<li>

[37.4 The Compression Phase Debate—Is It Reproducible?](./37-4.md)

<ul>
<li>

[37.4.1 A Precise Statement of the Original Claim and Its Experimental Design](./37-4.md#subsec-37-4-1)

</li>
<li>

[37.4.2 The Refutation That It Depends on the Activation Function](./37-4.md#subsec-37-4-2)

</li>
<li>

[37.4.3 The Point That the Choice of Discretization Creates the Result](./37-4.md#subsec-37-4-3)

</li>
<li>

[37.4.4 Computing the Effect of Bin Width on Mutual Information Estimates](./37-4.md#subsec-37-4-4)

</li>
<li>

[37.4.5 Checking That the Conclusion Flips as the Conditions Change](./37-4.md#subsec-37-4-5)

</li>
<li>

[37.4.6 Adding to This Book’s List of Reproducibility Cases](./37-4.md#subsec-37-4-6)

</li>
<li>

[37.4.7 Distinguishing the Unsettled Debate from the Parts on Which There Is Agreement](./37-4.md#subsec-37-4-7)

</li>
</ul>
</li>
<li>

[37.5 Minimum Description Length and Generalization](./37-5.md)

<ul>
<li>

[37.5.1 Definition of the Principle and Construction of the Two-Part Code](./37-5.md#subsec-37-5-1)

</li>
<li>

[37.5.2 Showing That Prequential Coding Is the Same as Online Learning](./37-5.md#subsec-37-5-2)

</li>
<li>

[37.5.3 The Correspondence with PAC-Bayes, and How Compression Implies Generalization](./37-5.md#subsec-37-5-3)

</li>
<li>

[37.5.4 Computing Code Lengths and Selecting Models in a Simple Model Family](./37-5.md#subsec-37-5-4)

</li>
<li>

[37.5.5 Using Prequential Code Length as a Model Selection Criterion](./37-5.md#subsec-37-5-5)

</li>
<li>

[37.5.6 The Choice of Coding Scheme Changes the Conclusion](./37-5.md#subsec-37-5-6)

</li>
<li>

[37.5.7 Why Counting Parameters Is Not Description Length](./37-5.md#subsec-37-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[$\mathcal{V}$-information](./37-1.md#idx-2)

</li>
<li>

[compression phase](./37-4.md#idx-7)

</li>
<li>

[divergence of mutual information](./37-1.md#idx-1)

</li>
<li>

[high-confidence lower bound](./37-2.md#idx-3)

</li>
<li>

[information bottleneck](./37-3.md#idx-4)

</li>
<li>

[information plane](./37-3.md#idx-5)

</li>
<li>

[marginal likelihood](./37-5.md#idx-11)

</li>
<li>

[minimum description length](./37-5.md#idx-8)

</li>
<li>

[prequential code length](./37-5.md#idx-10)

</li>
<li>

[two-part code](./37-5.md#idx-9)

</li>
<li>

[variational information bottleneck](./37-3.md#idx-6)

</li>
</ul>

</div>
