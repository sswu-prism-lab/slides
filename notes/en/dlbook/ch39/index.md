---
title: "Chapter 39 Memorization and Data Attribution"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 39</span> Memorization and Data Attribution {#top}

<span class="dl-lettrine">S</span>o far, the six chapters of Part&nbsp;6 have all dealt with <em>aggregates</em>: the size of the hypothesis space, the properties of the solution the algorithm chooses, and the curve the loss traces as the data grows. Individual samples were anonymous within them.

This chapter strips away that anonymity. The question is <strong>what a single training sample did</strong>. There are four reasons to ask it. To select data, one must know which samples help; to diagnose errors, one must point to the samples responsible; to reward contributions, one must assign values; and to honor deletion requests, one must be able to erase what a sample left behind.

All four demands hit the same wall. <strong>To measure the contribution of one sample exactly, one must retrain without that sample.</strong> With $n$ samples, that is $n$ retrainings. Half of this chapter is about approximations that try to avoid that cost, and the other half is an honest report of how wrong those approximations are.

The order is as follows. We first define memorization and see why it is <em>necessary</em> ([Section 39.1](./39-1.md)). We then deal with influence functions and their approximation error ([Section 39.2](./39-2.md)), three methods of attribution ([Section 39.3](./39-3.md)), and data deletion and machine unlearning ([Section 39.4](./39-4.md)), and in the last section we sort out the three-way tension among memorization, generalization, and privacy ([Section 39.5](./39-5.md)). The last section closes Part&nbsp;6 and at the same time is a bridge that opens Chapters&nbsp;[46](../ch46/index.md), [51](../ch51/index.md), and&nbsp;[52](../ch52/index.md) of Part&nbsp;8.

The experiments in this chapter are all carried out on <strong>synthetic long-tailed data</strong>: data in which the sizes of the subpopulations follow a Zipf distribution, and in which we know which subpopulation each sample belongs to. That is unknowable for real data, and it is what makes the measurements of this chapter possible.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[39.1 Quantifying Memorization](./39-1.md)

<ul>
<li>

[39.1.1 Three Operational Definitions of Memorization](./39-1.md#subsec-39-1-1)

</li>
<li>

[39.1.2 The Result That Memorization Is Necessary for Optimal Generalization under a Long Tail](./39-1.md#subsec-39-1-2)

</li>
<li>

[39.1.3 Distinguishing Memorization from Overfitting](./39-1.md#subsec-39-1-3)

</li>
<li>

[39.1.4 The Optimal Risk Attainable When There Are Single-Sample Classes](./39-1.md#subsec-39-1-4)

</li>
<li>

[39.1.5 The Distribution of Per-Sample Memorization Scores and the Characteristics of High-Scoring Samples](./39-1.md#subsec-39-1-5)

</li>
<li>

[39.1.6 Memorization Is Not Always Bad](./39-1.md#subsec-39-1-6)

</li>
<li>

[39.1.7 The Cost: Exact Computation Requires Repeated Retraining](./39-1.md#subsec-39-1-7)

</li>
</ul>
</li>
<li>

[39.2 Influence Functions and Their Approximation Error](./39-2.md)

<ul>
<li>

[39.2.1 How the Inverse Hessian Arises from Differentiating with Respect to a Sample Weight](./39-2.md#subsec-39-2-1)

</li>
<li>

[39.2.2 The Computational Method and the Approximations That Enter at Each Step](./39-2.md#subsec-39-2-2)

</li>
<li>

[39.2.3 The Premises That Break under Nonconvexity and Nonconvergence](./39-2.md#subsec-39-2-3)

</li>
<li>

[39.2.4 Confirming Agreement with Exact Leave-One-Out Retraining in Linear Regression](./39-2.md#subsec-39-2-4)

</li>
<li>

[39.2.5 Measuring the Correlation between Estimates and Actual Retraining](./39-2.md#subsec-39-2-5)

</li>
<li>

[39.2.6 Reports of Low Correlation in Deep Networks](./39-2.md#subsec-39-2-6)

</li>
<li>

[39.2.7 The Choice of Damping Coefficient Changes the Conclusion](./39-2.md#subsec-39-2-7)

</li>
</ul>
</li>
<li>

[39.3 Data Attribution: TracIn, Datamodels, and Shapley](./39-3.md)

<ul>
<li>

[39.3.1 Definitions of the Three Approaches](./39-3.md#subsec-39-3-1)

</li>
<li>

[39.3.2 The Trade-Off between Computational Cost and Accuracy](./39-3.md#subsec-39-3-2)

</li>
<li>

[39.3.3 The Uses: Curation, Error Diagnosis, and Credit Attribution](./39-3.md#subsec-39-3-3)

</li>
<li>

[39.3.4 Computing Cooperative Game Values by Hand for a Small Problem](./39-3.md#subsec-39-3-4)

</li>
<li>

[39.3.5 Testing Whether an Attribution Is Causal by Removal](./39-3.md#subsec-39-3-5)

</li>
<li>

[39.3.6 Context-Dependent Value That Depends on the Whole Dataset](./39-3.md#subsec-39-3-6)

</li>
<li>

[39.3.7 Results Can Differ Greatly between Approximation Methods](./39-3.md#subsec-39-3-7)

</li>
</ul>
</li>
<li>

[39.4 Data Deletion and Machine Unlearning](./39-4.md)

<ul>
<li>

[39.4.1 The Problem Setting and Two Kinds of Unlearning](./39-4.md#subsec-39-4-1)

</li>
<li>

[39.4.2 Constructing Exact Unlearning, and Its Cost and Performance Loss](./39-4.md#subsec-39-4-2)

</li>
<li>

[39.4.3 The Verification Problem of Approximate Unlearning](./39-4.md#subsec-39-4-3)

</li>
<li>

[39.4.4 The Cost of Sharded Retraining as a Function of Deletion Request Frequency](./39-4.md#subsec-39-4-4)

</li>
<li>

[39.4.5 Verifying Approximate Unlearning by Membership Inference](./39-4.md#subsec-39-4-5)

</li>
<li>

[39.4.6 Deletion Claims without a Verification Procedure Are Meaningless](./39-4.md#subsec-39-4-6)

</li>
<li>

[39.4.7 Where the Same Word Is Used with Opposite Meanings](./39-4.md#subsec-39-4-7)

</li>
</ul>
</li>
<li>

[39.5 The Three-Way Tension among Memorization, Generalization, and Privacy](./39-5.md)

<ul>
<li>

[39.5.1 Placing the Three Goals in One Picture](./39-5.md#subsec-39-5-1)

</li>
<li>

[39.5.2 Costs That Fall Unequally on the Long Tail and on Minority Groups](./39-5.md#subsec-39-5-2)

</li>
<li>

[39.5.3 When Simultaneous Improvement Is Possible: An Open Problem](./39-5.md#subsec-39-5-3)

</li>
<li>

[39.5.4 Estimating the Relation between the Long-Tail Fraction and the Cost of Privacy](./39-5.md#subsec-39-5-4)

</li>
<li>

[39.5.5 Overall and Subgroup Accuracy as a Function of the Noise Level](./39-5.md#subsec-39-5-5)

</li>
<li>

[39.5.6 Distinguishing Technical Trade-Offs from Ethical Answers](./39-5.md#subsec-39-5-6)

</li>
<li>

[39.5.7 A Bridge from Part&nbsp;6 to Part&nbsp;8](./39-5.md#subsec-39-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[approximate unlearning](./39-4.md#idx-11)

</li>
<li>

[Data Shapley value](./39-3.md#idx-8)

</li>
<li>

[datamodels](./39-3.md#idx-7)

</li>
<li>

[exact unlearning](./39-4.md#idx-9)

</li>
<li>

[extractability](./39-1.md#idx-3)

</li>
<li>

[Hessian-vector product](./39-2.md#idx-5)

</li>
<li>

[leave-one-out influence](./39-1.md#idx-2)

</li>
<li>

[long tail](./39-1.md#idx-4)

</li>
<li>

[machine unlearning](./39-4.md#idx-10)

</li>
<li>

[memorization score](./39-1.md#idx-1)

</li>
<li>

[sharded training](./39-4.md#idx-12)

</li>
<li>

[TracIn](./39-3.md#idx-6)

</li>
</ul>

</div>
