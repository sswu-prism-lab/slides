---
title: "Chapter 36 Phase Transitions in Learning"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 36</span> Phase Transitions in Learning {#top}

<span class="dl-lettrine">L</span>earning curves are usually smooth. But sometimes they are not. Test accuracy may rise only ten thousand steps after training accuracy has reached $1$, and as a model is scaled up, at some point it may seem to acquire an ability it did not have. Seeing such curves, people naturally read them as “something happened suddenly.”

This chapter examines that reading. It deals with three things: <strong>whether the phenomenon is real, where its shape comes from, and whether it can be called a phase transition.</strong> What this chapter shows is that the three questions have different answers.

The order is as follows. We first reproduce and quantify the clearest case, grokking ([Section 36.1](./36-1.md)). We then set the competing explanations of its mechanism side by side and sort out how much has been settled ([Section 36.2](./36-2.md)). Next we move to the “emergent abilities” of large models and test the claim that much of the staircase comes from the <em>metric</em> ([Section 36.3](./36-3.md)). The fourth section deals with cases in which the steps are real: in deep linear networks, the stage structure comes out in closed form ([Section 36.4](./36-4.md)). Finally, we set all of this beside the critical phenomena of physics and see where the analogy becomes a derivation and where it stops ([Section 36.5](./36-5.md)).

The four grades of [Table 34.2](../ch34/34-8.md#tab-34-8-7-status) in [Chapter 34](../ch34/index.md) (theorem, derivation, observation, and metaphor) are especially useful in this chapter. Most of the phenomena this chapter deals with are <strong>observations</strong>, only one of them is a <strong>theorem</strong>, and most of the last section is <strong>metaphor</strong>. Marking that boundary every time is the discipline of this chapter.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[36.1 Grokking—Generalization That Comes after Memorization](./36-1.md)

<ul>
<li>

[36.1.1 Definition of the Phenomenon and a List of Conditions for Reproducing It](./36-1.md#subsec-36-1-1)

</li>
<li>

[36.1.2 Quantifying the Separation of Time Scales between the Training and Test Curves](./36-1.md#subsec-36-1-2)

</li>
<li>

[36.1.3 Predicting and Testing the Relation between Data Fraction and Delay](./36-1.md#subsec-36-1-3)

</li>
<li>

[36.1.4 Reproducing Grokking on Modular Addition](./36-1.md#subsec-36-1-4)

</li>
<li>

[36.1.5 A Phenomenon That Appears Readily in Particular Settings](./36-1.md#subsec-36-1-5)

</li>
<li>

[36.1.6 The Danger of Saying “It Suddenly Understood”](./36-1.md#subsec-36-1-6)

</li>
</ul>
</li>
<li>

[36.2 The Mechanism of Grokking: Weight Decay, Representation Reorganization, and Circuit Formation](./36-2.md)

<ul>
<li>

[36.2.1 Setting Three Competing Explanations Side by Side](./36-2.md#subsec-36-2-1)

</li>
<li>

[36.2.2 Fourier Features That Appear in Modular Arithmetic](./36-2.md#subsec-36-2-2)

</li>
<li>

[36.2.3 The Efficiency Argument That the Generalizing Circuit Has a Smaller Norm](./36-2.md#subsec-36-2-3)

</li>
<li>

[36.2.4 Estimating and Comparing the Norms of the Memorizing and Generalizing Solutions](./36-2.md#subsec-36-2-4)

</li>
<li>

[36.2.5 Checking the Temporal Order of the Norm, the Representational Structure, and the Accuracy](./36-2.md#subsec-36-2-5)

</li>
<li>

[36.2.6 Several Explanations, Not Yet Unified](./36-2.md#subsec-36-2-6)

</li>
<li>

[36.2.7 The Observation of Dependence on Regularization Is Not the Whole Explanation](./36-2.md#subsec-36-2-7)

</li>
</ul>
</li>
<li>

[36.3 Are Emergent Abilities Real?—An Illusion Created by the Metric](./36-3.md)

<ul>
<li>

[36.3.1 An Operational Definition of Emergence and the Staircase Created by Discontinuous Metrics](./36-3.md#subsec-36-3-1)

</li>
<li>

[36.3.2 Cases That Become Smooth When Switched to a Continuous Metric](./36-3.md#subsec-36-3-2)

</li>
<li>

[36.3.3 The Questions That Remain Nonetheless, and Both Sides of the Debate](./36-3.md#subsec-36-3-3)

</li>
<li>

[36.3.4 The Shape of the Overall Curve Produced by a Product of Per-Step Accuracies](./36-3.md#subsec-36-3-4)

</li>
<li>

[36.3.5 Evaluating the Same Model Family with Two Kinds of Metrics](./36-3.md#subsec-36-3-5)

</li>
<li>

[36.3.6 What Aggregate Metrics Hide: Three Appearances of the Same Problem](./36-3.md#subsec-36-3-6)

</li>
<li>

[36.3.7 The Illusion Claim Does Not Mean the Absence of Emergence](./36-3.md#subsec-36-3-7)

</li>
</ul>
</li>
<li>

[36.4 The Stage Structure of Learning Curves and Its Predictability](./36-4.md)

<ul>
<li>

[36.4.1 Cases of Stagewise Learning and Their Common Structure](./36-4.md#subsec-36-4-1)

</li>
<li>

[36.4.2 A Closed-Form Derivation of Stepwise Learning in Deep Linear Networks](./36-4.md#subsec-36-4-2)

</li>
<li>

[36.4.3 The Limits of Predictability](./36-4.md#subsec-36-4-3)

</li>
<li>

[36.4.4 Deriving the Relation between Singular-Value Size and the Time of Learning](./36-4.md#subsec-36-4-4)

</li>
<li>

[36.4.5 Overlaying the Theoretical Prediction on the Actual Curves](./36-4.md#subsec-36-4-5)

</li>
<li>

[36.4.6 Stage Structure That Is Invisible in the Total Loss Curve](./36-4.md#subsec-36-4-6)

</li>
<li>

[36.4.7 The Danger of Extrapolating Small-Scale Stage Structure to Large Scale](./36-4.md#subsec-36-4-7)

</li>
</ul>
</li>
<li>

[36.5 Setting Phase Transitions beside Critical Phenomena in Physics](./36-5.md)

<ul>
<li>

[36.5.1 Order Parameters, Critical Exponents, Finite-Size Scaling, and Attempts to Find Their Counterparts](./36-5.md#subsec-36-5-1)

</li>
<li>

[36.5.2 The Biggest Problem: The Absence of a Thermodynamic Limit](./36-5.md#subsec-36-5-2)

</li>
<li>

[36.5.3 The Actual Procedure for Applying Finite-Size Scaling](./36-5.md#subsec-36-5-3)

</li>
<li>

[36.5.4 Defining Order-Parameter Candidates and Checking the Requirements](./36-5.md#subsec-36-5-4)

</li>
<li>

[36.5.5 Measuring the Delay as a Function of Data Size and Fitting the Exponent](./36-5.md#subsec-36-5-5)

</li>
<li>

[36.5.6 Distinguishing Analogy from Derivation](./36-5.md#subsec-36-5-6)

</li>
<li>

[36.5.7 Similarity of Curves Is Not Identity of Mechanisms](./36-5.md#subsec-36-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[critical exponent](./36-5.md#idx-10)

</li>
<li>

[emergent abilities](./36-3.md#idx-6)

</li>
<li>

[finite-size scaling](./36-5.md#idx-12)

</li>
<li>

[generalizing solution](./36-2.md#idx-5)

</li>
<li>

[grokking](./36-1.md#idx-1)

</li>
<li>

[memorizing solution](./36-2.md#idx-4)

</li>
<li>

[order parameter](./36-5.md#idx-9)

</li>
<li>

[progress measure](./36-2.md#idx-2)

</li>
<li>

[representation structure measure](./36-2.md#idx-3)

</li>
<li>

[sparse parity](./36-4.md#idx-7)

</li>
<li>

[stepwise learning](./36-4.md#idx-8)

</li>
<li>

[universality](./36-5.md#idx-11)

</li>
</ul>

</div>
