---
title: "Chapter 38 Scaling"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 38</span> Scaling {#top}

<span class="dl-lettrine">E</span>fforts to explain generalization fall into three strands: the complexity of the hypothesis space, the bias of the algorithm, and empirical regularities. The first two were covered from [Chapter 33](../ch33/index.md) through [Chapter 37](../ch37/index.md), and this chapter takes up the third.

The third strand differs in character from the first two. <strong>Its explanatory power is the lowest and its predictive power the highest.</strong> Scaling laws predict the loss of the next model to within a few percent without saying why. That is why they are used most in practice, and that is why they are most often misused.

This chapter deals with how to use that tool correctly. The order is as follows. We first look at the functional form and the <strong>fitting methodology</strong>; since the method changes the conclusion, it belongs in the main text ([Section 38.1](./38-1.md)). We then solve the constrained optimization of how to divide a compute budget, and apply three estimation procedures to the same data to see their answers diverge ([Section 38.2](./38-2.md)). Next we turn to scaling and repeated training when data is finite ([Section 38.3](./38-3.md)), and to data quality and duplication ([Section 38.4](./38-4.md)). The fifth section collects the places where the laws break ([Section 38.5](./38-5.md)), and the sixth changes axes to deal with inference-time compute ([Section 38.6](./38-6.md)). The last section wraps up the discussion of generalization that has run since [Chapter 33](../ch33/index.md) ([Section 38.7](./38-7.md)).

The experiments in this chapter are all carried out on <strong>small model families whose true values are known</strong>. That is, we start from a known true value of the irreducible loss $L_\infty$, a condition impossible in the actual literature. That difference shows up again and again in this chapter.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[38.1 The Functional Form of Scaling Laws and Their Fitting](./38-1.md)

<ul>
<li>

[38.1.1 Definition of the Power-Law Form and Interpretation of Each Term](./38-1.md#subsec-38-1-1)

</li>
<li>

[38.1.2 The Fitting Methodology Changes the Conclusion](./38-1.md#subsec-38-1-2)

</li>
<li>

[38.1.3 Theoretical Attempts to Explain Why Power Laws Arise](./38-1.md#subsec-38-1-3)

</li>
<li>

[38.1.4 Fitting an Exponent by Hand from Given Data Points](./38-1.md#subsec-38-1-4)

</li>
<li>

[38.1.5 Fitting a Small Model Family and Validating the Extrapolation Error](./38-1.md#subsec-38-1-5)

</li>
<li>

[38.1.6 Reporting Confidence Intervals for Extrapolation outside the Fitting Range](./38-1.md#subsec-38-1-6)

</li>
<li>

[38.1.7 The Identification Problem in Estimating the Irreducible Loss](./38-1.md#subsec-38-1-7)

</li>
</ul>
</li>
<li>

[38.2 Chinchilla and Compute-Optimal Allocation](./38-2.md)

<ul>
<li>

[38.2.1 The Solution of the Loss Minimization Problem under a Compute Budget Constraint](./38-2.md#subsec-38-2-1)

</li>
<li>

[38.2.2 Three Estimation Methods and Their Differing Results](./38-2.md#subsec-38-2-2)

</li>
<li>

[38.2.3 The Difference between the Training Optimum and the Optimum That Includes Inference](./38-2.md#subsec-38-2-3)

</li>
<li>

[38.2.4 Computing the Optimal Allocation for a Given Budget](./38-2.md#subsec-38-2-4)

</li>
<li>

[38.2.5 Loss Contours over Allocations at a Fixed Budget](./38-2.md#subsec-38-2-5)

</li>
<li>

[38.2.6 A Case in Which the Fitting Methodology Changed the Conclusion](./38-2.md#subsec-38-2-6)

</li>
<li>

[38.2.7 The Optimal Allocation Depends on Architecture, Data, and Objective](./38-2.md#subsec-38-2-7)

</li>
</ul>
</li>
<li>

[38.3 The Data-Constrained Regime and Repeated Training](./38-3.md)

<ul>
<li>

[38.3.1 Scaling with Finite Data and the Diminishing Returns of Repetition](./38-3.md#subsec-38-3-1)

</li>
<li>

[38.3.2 The Concept of Effective Data Size and Its Decay with Repetition](./38-3.md#subsec-38-3-2)

</li>
<li>

[38.3.3 Where Augmentation and Synthetic Data Sit in This Framework](./38-3.md#subsec-38-3-3)

</li>
<li>

[38.3.4 Computing the Effective Data Size as a Function of the Number of Repetitions](./38-3.md#subsec-38-3-4)

</li>
<li>

[38.3.5 Measuring the Decay of Effective Data with the Number of Epochs](./38-3.md#subsec-38-3-5)

</li>
<li>

[38.3.6 Conditions for Collapse under Recursive Training on Synthetic Data, and Its Mitigation](./38-3.md#subsec-38-3-6)

</li>
<li>

[38.3.7 Examining the Premises of the Data Exhaustion Claim](./38-3.md#subsec-38-3-7)

</li>
</ul>
</li>
<li>

[38.4 The Scaling Effects of Data Quality and Deduplication](./38-4.md)

<ul>
<li>

[38.4.1 An Improvement of the Constant or of the Exponent?](./38-4.md#subsec-38-4-1)

</li>
<li>

[38.4.2 The Mechanism by Which Near-Duplicates Inflate the Effective Data Size](./38-4.md#subsec-38-4-2)

</li>
<li>

[38.4.3 Data Selection Methods and the Biases Each Brings In](./38-4.md#subsec-38-4-3)

</li>
<li>

[38.4.4 Estimating the Effective Data Size from the Duplication Rate](./38-4.md#subsec-38-4-4)

</li>
<li>

[38.4.5 The Shift of the Scaling Curve before and after Deduplication](./38-4.md#subsec-38-4-5)

</li>
<li>

[38.4.6 Distinguishing Improvements That Change Only the Constant from Those That Change the Exponent](./38-4.md#subsec-38-4-6)

</li>
<li>

[38.4.7 Four Different Goals Support the Same Measure](./38-4.md#subsec-38-4-7)

</li>
</ul>
</li>
<li>

[38.5 Where Scaling Laws Break](./38-5.md)

<ul>
<li>

[38.5.1 Four Types of Breakdown](./38-5.md#subsec-38-5-1)

</li>
<li>

[38.5.2 Cases in Which Pretraining Loss and Downstream Performance Are Not Monotonically Related](./38-5.md#subsec-38-5-2)

</li>
<li>

[38.5.3 The Inverse Scaling Phenomenon and an Analysis of Its Causes](./38-5.md#subsec-38-5-3)

</li>
<li>

[38.5.4 Computing How Metric Saturation Distorts Curves](./38-5.md#subsec-38-5-4)

</li>
<li>

[38.5.5 Reproducing Worsening Counterexample Performance While the Loss Goes Down](./38-5.md#subsec-38-5-5)

</li>
<li>

[38.5.6 Pretraining Loss as a Proxy Metric](./38-5.md#subsec-38-5-6)

</li>
<li>

[38.5.7 Explaining After the Fact Is Easy; Predicting in Advance Is Hard](./38-5.md#subsec-38-5-7)

</li>
</ul>
</li>
<li>

[38.6 Scaling Inference-Time Compute](./38-6.md)

<ul>
<li>

[38.6.1 Four Ways of Increasing Inference Compute](./38-6.md#subsec-38-6-1)

</li>
<li>

[38.6.2 The Pareto Curve of Training Compute and Inference Compute](./38-6.md#subsec-38-6-2)

</li>
<li>

[38.6.3 The Theoretical Gain of Best-of-n and Its Saturation with Verifier Quality](./38-6.md#subsec-38-6-3)

</li>
<li>

[38.6.4 Computing Expected Performance with Perfect and Imperfect Verifiers](./38-6.md#subsec-38-6-4)

</li>
<li>

[38.6.5 Observing the Gap between the Two Curves as a Function of the Number of Samples](./38-6.md#subsec-38-6-5)

</li>
<li>

[38.6.6 Saturation and Reversal with Imperfect Verifiers](./38-6.md#subsec-38-6-6)

</li>
<li>

[38.6.7 Distinguishing an Upper-Bound Metric from Attainable Performance](./38-6.md#subsec-38-6-7)

</li>
</ul>
</li>
<li>

[38.7 What Predictability Gives and What It Does Not](./38-7.md)

<ul>
<li>

[38.7.1 Pinning Down What Is Predicted and What Is Not](./38-7.md#subsec-38-7-1)

</li>
<li>

[38.7.2 A Procedure for Use as a Decision Tool, and the Risks of Each Step](./38-7.md#subsec-38-7-2)

</li>
<li>

[38.7.3 Pinning Down the Current Position of the Three Strands of Explanation](./38-7.md#subsec-38-7-3)

</li>
<li>

[38.7.4 The Procedure for Making Large-Scale Decisions from Small-Scale Experiments, and Its Failure Modes](./38-7.md#subsec-38-7-4)

</li>
<li>

[38.7.5 Distinguishing Predictability from Understanding](./38-7.md#subsec-38-7-5)

</li>
<li>

[38.7.6 An Empirical Rule That Must Be Remeasured When the Method Changes](./38-7.md#subsec-38-7-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[best-of-n](./38-6.md#idx-11)

</li>
<li>

[collapse under feedback training](./38-3.md#idx-5)

</li>
<li>

[compute-optimal allocation](./38-2.md#idx-3)

</li>
<li>

[deduplication](./38-4.md#idx-7)

</li>
<li>

[effective data size](./38-3.md#idx-4)

</li>
<li>

[inverse scaling](./38-5.md#idx-9)

</li>
<li>

[irreducible loss](./38-1.md#idx-2)

</li>
<li>

[metric saturation](./38-5.md#idx-8)

</li>
<li>

[near-duplicates](./38-4.md#idx-6)

</li>
<li>

[scaling law](./38-1.md#idx-1)

</li>
<li>

[verifier reranking](./38-6.md#idx-10)

</li>
</ul>

</div>
