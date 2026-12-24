---
title: "Chapter 19 What Is Representation Learning?"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 19</span> What Is Representation Learning? {#top}

<span class="dl-lettrine">E</span>very neural architecture assumes something about the data. Convolution assumed translation, attention permutation, and equivariant networks a group; when the assumption was right, sample efficiency rose, and when it was wrong, it collapsed. Part&nbsp;4 moves the question one step. <strong>After training is over, what is in the intermediate layers of that network?</strong> This question differs in character from the earlier one. Architecture is something we wrote in, so it can be read, but a representation is something learning made, so it can be known only by <em>measuring</em> it. And measuring needs tools.

This chapter builds those tools and, as soon as it builds each one, doubts it, because tools creating the conclusion happens unusually often in this field. Enlarge the capacity of a probe and the answer to ‘which layer holds the information’ changes ([Section 19.3](./19-3.md)); change the similarity measure and the answer to ‘did the two models learn the same thing’ changes ([Section 19.4](./19-4.md)); change the disentanglement metric and the ranking of models flips wholesale ([Section 19.5](./19-5.md)). <strong>The danger running through Part&nbsp;4 is measuring without knowing what we are measuring.</strong> So every section of this chapter treats as one bundle the definition of a tool, what that tool actually measures, and the ways that tool is fooled<span class="dl-cite" tabindex="0"><a href="#ref-bengio2013representation">&#91;261&#93;</a><span class="dl-cite-pop">&#91;261&#93; Bengio et al. (2013), <em>Representation learning: A review and new perspectives</em></span></span>.

The setup is as follows. [Section 19.1](./19-1.md) formalizes what a representation is and why its goodness can only be relative to a task family, and then measures what hand-crafted and learned features actually trade off. [Section 19.2](./19-2.md) defines the most widely used tool, the linear probe, protocol included, and [Section 19.3](./19-3.md) gives the ways that tool breaks down and three corrections that prevent the breakdown (control tasks, selectivity, minimum description length). [Section 19.4](./19-4.md) moves to the problem of comparing two representations and shows, with proofs and counterexamples, that the invariance requirement itself determines the measure, and [Section 19.5](./19-5.md) sorts out, together with an impossibility theorem, why the word ‘disentanglement’ was several different concepts. Finally, [Section 19.6](./19-6.md) formalizes transferability and builds a bridge to [Chapter 24](../ch24/index.md), which develops the answer in full.

<div class="dl-refs">
<div class="dl-tail-title">References</div>
<ul>
<li id="ref-bengio2013representation">

<span class="dl-ref-num">&#91;261&#93;</span> Yoshua Bengio, Aaron Courville, Pascal Vincent. <em>Representation learning: A review and new perspectives</em>. IEEE Transactions on Pattern Analysis and Machine Intelligence 35(8), 1798–1828, 2013.

</li>
</ul>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[19.1 From Feature Engineering to Representation Learning](./19-1.md)

<ul>
<li>

[19.1.1 The Definition of a Representation and Goodness Relative to a Task Family](./19-1.md#subsec-19-1-1)

</li>
<li>

[19.1.2 Feature Engineering and the Trade between Degrees of Freedom and Sample Complexity](./19-1.md#subsec-19-1-2)

</li>
<li>

[19.1.3 Three Factors That Made the Historical Shift](./19-1.md#subsec-19-1-3)

</li>
<li>

[19.1.4 Designing an Experiment Comparing Hand-Crafted and Learned Features](./19-1.md#subsec-19-1-4)

</li>
<li>

[19.1.5 Running a Small Comparison Experiment](./19-1.md#subsec-19-1-5)

</li>
<li>

[19.1.6 Where Feature Engineering Still Remains](./19-1.md#subsec-19-1-6)

</li>
<li>

[19.1.7 The Goodness of a Representation Is Undefined without a Downstream](./19-1.md#subsec-19-1-7)

</li>
</ul>
</li>
<li>

[19.2 What Changes along the Layers](./19-2.md)

<ul>
<li>

[19.2.1 The Definition of the Linear Probe and the Specification of Its Protocol](./19-2.md#subsec-19-2-1)

</li>
<li>

[19.2.2 The Probe as a Lower Bound on Linearly Accessible Information](./19-2.md#subsec-19-2-2)

</li>
<li>

[19.2.3 The Shape of Per-Layer Probe Curves by Task Level](./19-2.md#subsec-19-2-3)

</li>
<li>

[19.2.4 Distinguishing the Presence of Information from the Model’s Use of It](./19-2.md#subsec-19-2-4)

</li>
<li>

[19.2.5 The Crossing of Probe Curves for Low-Level and High-Level Task Groups](./19-2.md#subsec-19-2-5)

</li>
<li>

[19.2.6 What Is Not Frozen Is Not a Probe](./19-2.md#subsec-19-2-6)

</li>
<li>

[19.2.7 When the Last Layer Is Not the Best](./19-2.md#subsec-19-2-7)

</li>
</ul>
</li>
<li>

[19.3 The Pitfalls of Probes: When the Probe Does the Computation Instead](./19-3.md)

<ul>
<li>

[19.3.1 The Accuracy That Comes Out of Random Representations as Probe Capacity Grows](./19-3.md#subsec-19-3-1)

</li>
<li>

[19.3.2 Control Tasks and the Definition of the Selectivity Metric](./19-3.md#subsec-19-3-2)

</li>
<li>

[19.3.3 Minimum Description Length Probing and the Calculation of Learning Cost](./19-3.md#subsec-19-3-3)

</li>
<li>

[19.3.4 Designing a Random-Label Control Task](./19-3.md#subsec-19-3-4)

</li>
<li>

[19.3.5 Two Accuracy Curves and Selectivity versus Probe Capacity](./19-3.md#subsec-19-3-5)

</li>
<li>

[19.3.6 The Meaninglessness of Results without a Random-Representation Baseline](./19-3.md#subsec-19-3-6)

</li>
<li>

[19.3.7 The Need for Intervention to Separate Correlation from Causation](./19-3.md#subsec-19-3-7)

</li>
</ul>
</li>
<li>

[19.4 Measuring Representation Similarity — CKA, SVCCA, and Their Pitfalls](./19-4.md)

<ul>
<li>

[19.4.1 The List of Invariance Requirements Determines the Measure](./19-4.md#subsec-19-4-1)

</li>
<li>

[19.4.2 The Definition of CKA, Its Invariances, and How It Differs from Correlation-Based Measures](./19-4.md#subsec-19-4-2)

</li>
<li>

[19.4.3 Misjudgments Made by Excessive Invariance](./19-4.md#subsec-19-4-3)

</li>
<li>

[19.4.4 Constructing Opposite Verdicts from the Two Measures](./19-4.md#subsec-19-4-4)

</li>
<li>

[19.4.5 Layer-by-Layer Similarity Matrices across Seeds, Architectures, and Random Models](./19-4.md#subsec-19-4-5)

</li>
<li>

[19.4.6 The Representation Convergence Hypothesis and the Limits of Its Evidence](./19-4.md#subsec-19-4-6)

</li>
<li>

[19.4.7 The Weakness of Measures Governed by Dominant Principal Components](./19-4.md#subsec-19-4-7)

</li>
<li>

[19.4.8 The Problem That the Choice of Measure Determines the Conclusion](./19-4.md#subsec-19-4-8)

</li>
</ul>
</li>
<li>

[19.5 Entanglement, Disentanglement, and the Ambiguity of the Definition](./19-5.md)

<ul>
<li>

[19.5.1 The Several Definitions of Disentanglement and the Disagreement of Its Metrics](./19-5.md#subsec-19-5-1)

</li>
<li>

[19.5.2 The Impossibility of Unsupervised Disentanglement without Inductive Bias](./19-5.md#subsec-19-5-2)

</li>
<li>

[19.5.3 Conditions That Restore Identifiability](./19-5.md#subsec-19-5-3)

</li>
<li>

[19.5.4 Completing the Impossibility Argument with a Rotation-Invariant Counterexample](./19-5.md#subsec-19-5-4)

</li>
<li>

[19.5.5 Model Rankings That Flip with the Metric](./19-5.md#subsec-19-5-5)

</li>
<li>

[19.5.6 The Fragility of the Evidence Linking Disentanglement and Downstream Performance](./19-5.md#subsec-19-5-6)

</li>
<li>

[19.5.7 The Constraint of Metrics Computable Only with Known True Generative Factors](./19-5.md#subsec-19-5-7)

</li>
</ul>
</li>
<li>

[19.6 Conditions for Transferable Representations](./19-6.md)

<ul>
<li>

[19.6.1 Transfer Settings Divided into Covariate, Label, and Task Shift](./19-6.md#subsec-19-6-1)

</li>
<li>

[19.6.2 The Generality–Specificity Trade-Off and Its Measurement](./19-6.md#subsec-19-6-2)

</li>
<li>

[19.6.3 Conditions under Which Negative Transfer Occurs](./19-6.md#subsec-19-6-3)

</li>
<li>

[19.6.4 Estimating the Trade between Pretraining Scale and Fine-Tuning Scale](./19-6.md#subsec-19-6-4)

</li>
<li>

[19.6.5 Transfer Gain Curves versus Task Similarity](./19-6.md#subsec-19-6-5)

</li>
<li>

[19.6.6 Transfer Gain That Vanishes When Target Data Are Sufficient](./19-6.md#subsec-19-6-6)

</li>
<li>

[19.6.7 Questions to Be Developed in Full Later](./19-6.md#subsec-19-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[centered kernel alignment](./19-4.md#idx-7)

</li>
<li>

[CKA](./19-4.md#idx-6)

</li>
<li>

[control task](./19-3.md#idx-4)

</li>
<li>

[covariate shift](./19-6.md#idx-8)

</li>
<li>

[label shift](./19-6.md#idx-9)

</li>
<li>

[linear probe](./19-2.md#idx-3)

</li>
<li>

[representation](./19-1.md#idx-1)

</li>
<li>

[selectivity](./19-3.md#idx-5)

</li>
<li>

[task family](./19-1.md#idx-2)

</li>
<li>

[task shift](./19-6.md#idx-10)

</li>
</ul>

</div>
