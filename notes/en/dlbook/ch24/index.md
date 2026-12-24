---
title: "Chapter 24 Transfer, Continual, and Meta-Learning"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 24</span> Transfer, Continual, and Meta-Learning {#top}

<span class="dl-lettrine">T</span>his chapter is about reusing what has already been learned. Having made representations (Chapters&nbsp;[21](../ch21/index.md) and&nbsp;[22](../ch22/index.md)), we now carry them over to new uses, and having built the tools to measure them (Chapters&nbsp;[19](../ch19/index.md), [20](../ch20/index.md), and&nbsp;[23](../ch23/index.md)), we must measure what remains and what is erased in the carrying. <strong>The tools made in the first chapter of [Part 4](../index.md#part4) become measuring instruments in the last chapter of [Part 4](../index.md#part4)</strong>: that is the design of this part, and this chapter is where it pays off.

This chapter carries one methodological demand stronger than those of the other chapters. The four topics treated here, transfer, fine-tuning, continual learning, and meta-learning, all take <strong>the form of a claim that “it helped”</strong>: pretraining helped, this continual learning technique is better, this meta-learner is strong with few samples. But such claims are overturned wholesale depending on how the baseline is set. Three of the six experiments in this chapter produced results at odds with the common belief in the literature, and in all three the cause was the <em>baseline</em>.

So this chapter sets up the last two control requirements of [Part 4](../index.md#part4). [Section 24.1.5](./24-1.md#subsec-24-1-5) requires that a claim of transfer report <strong>training from scratch with the same budget</strong> alongside, and [Section 24.4.5](./24-4.md#subsec-24-4-5) requires that a claim for a continual learning technique report <strong>simple replay with the same memory budget</strong> alongside. The closing of [Part 4](../index.md#part4) gathers the six requirements into one table.

The chapter is organized as follows. [Section 24.1](./24-1.md) decomposes the transfer gain into the share of the representation and the share of optimization, and [Section 24.2](./24-2.md) traces with CKA the marks that fine-tuning leaves on the representation. [Section 24.3](./24-3.md) quantifies catastrophic forgetting while distinguishing the representation level from the readout level, and [Section 24.4](./24-4.md) puts the three families of methods that mitigate it on the same scale. [Section 24.5](./24-5.md) covers meta-learning, and [Section 24.6](./24-6.md) phenomena that look like learning but occur without changing any parameters.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[24.1 What Is Transferred](./24-1.md)

<ul>
<li>

[24.1.1 A Classification by What Shifts](./24-1.md#subsec-24-1-1)

</li>
<li>

[24.1.2 Decomposing the Transfer Gain into Two Components](./24-1.md#subsec-24-1-2)

</li>
<li>

[24.1.3 Building the Controls in Code](./24-1.md#subsec-24-1-3)

</li>
<li>

[24.1.4 The Gain Map and the Measured Decomposition](./24-1.md#subsec-24-1-4)

</li>
<li>

[24.1.5 What Must Be Reported Together to Claim Transfer](./24-1.md#subsec-24-1-5)

</li>
<li>

[24.1.6 When Is It Better to Train from Scratch?](./24-1.md#subsec-24-1-6)

</li>
</ul>
</li>
<li>

[24.2 What Fine-Tuning Turns the Representation Into](./24-2.md)

<ul>
<li>

[24.2.1 Feature Distortion](./24-2.md#subsec-24-2-1)

</li>
<li>

[24.2.2 The Spectrum of Adaptation Strength](./24-2.md#subsec-24-2-2)

</li>
<li>

[24.2.3 Why LP-FT Works](./24-2.md#subsec-24-2-3)

</li>
<li>

[24.2.4 Following the Distortion by Hand in a Linear Model](./24-2.md#subsec-24-2-4)

</li>
<li>

[24.2.5 Which Layers Actually Change](./24-2.md#subsec-24-2-5)

</li>
<li>

[24.2.6 Out-of-Distribution Degradation Happens Quietly](./24-2.md#subsec-24-2-6)

</li>
<li>

[24.2.7 The Trap in the Name ‘Fine’-Tuning](./24-2.md#subsec-24-2-7)

</li>
</ul>
</li>
<li>

[24.3 Catastrophic Forgetting and Its Quantification](./24-3.md)

<ul>
<li>

[24.3.1 The Performance Matrix and Three Metrics](./24-3.md#subsec-24-3-1)

</li>
<li>

[24.3.2 Overwriting and Two Kinds of Forgetting](./24-3.md#subsec-24-3-2)

</li>
<li>

[24.3.3 How the Solution Moves in a Two-Task Linear Model](./24-3.md#subsec-24-3-3)

</li>
<li>

[24.3.4 What Changes When the Order Changes](./24-3.md#subsec-24-3-4)

</li>
<li>

[24.3.5 Forgetting or Overwriting?](./24-3.md#subsec-24-3-5)

</li>
<li>

[24.3.6 The Protocol Changes the Conclusion](./24-3.md#subsec-24-3-6)

</li>
</ul>
</li>
<li>

[24.4 The Three Families of Continual Learning: Regularization, Replay, and Architecture](./24-4.md)

<ul>
<li>

[24.4.1 The Regularization Family: Deriving EWC from the Laplace Approximation](./24-4.md#subsec-24-4-1)

</li>
<li>

[24.4.2 The Replay Family](./24-4.md#subsec-24-4-2)

</li>
<li>

[24.4.3 The Architectural Family](./24-4.md#subsec-24-4-3)

</li>
<li>

[24.4.4 Checking the EWC Penalty Again from the Posterior](./24-4.md#subsec-24-4-4)

</li>
<li>

[24.4.5 Putting Them on the Same Scale](./24-4.md#subsec-24-4-5)

</li>
<li>

[24.4.6 The Limits of a Small Benchmark](./24-4.md#subsec-24-4-6)

</li>
<li>

[24.4.7 The Stability–Plasticity Dilemma](./24-4.md#subsec-24-4-7)

</li>
</ul>
</li>
<li>

[24.5 Meta-Learning: MAML and Prototypical Networks](./24-5.md)

<ul>
<li>

[24.5.1 Expected Loss over a Distribution of Tasks](./24-5.md#subsec-24-5-1)

</li>
<li>

[24.5.2 The Bilevel Optimization of MAML](./24-5.md#subsec-24-5-2)

</li>
<li>

[24.5.3 Prototypical Networks and NC4](./24-5.md#subsec-24-5-3)

</li>
<li>

[24.5.4 Unrolling the Double Differentiation over Two Steps](./24-5.md#subsec-24-5-4)

</li>
<li>

[24.5.5 Putting the Three on the Same Benchmark](./24-5.md#subsec-24-5-5)

</li>
<li>

[24.5.6 What MAML Learned Is a Representation](./24-5.md#subsec-24-5-6)

</li>
<li>

[24.5.7 Define the Task Distribution First](./24-5.md#subsec-24-5-7)

</li>
</ul>
</li>
<li>

[24.6 Reading In-Context Learning as Meta-Learning](./24-6.md)

<ul>
<li>

[24.6.1 The Inner Loop Is Inside the Forward Pass](./24-6.md#subsec-24-6-1)

</li>
<li>

[24.6.2 Which Algorithm Runs in the Context?](./24-6.md#subsec-24-6-2)

</li>
<li>

[24.6.3 What Produces This Ability](./24-6.md#subsec-24-6-3)

</li>
<li>

[24.6.4 Predicting the Curve over Context Length from Theory](./24-6.md#subsec-24-6-4)

</li>
<li>

[24.6.5 Reproducing Emergence at CPU Scale](./24-6.md#subsec-24-6-5)

</li>
<li>

[24.6.6 The Danger of Writing “the Model Learns”](./24-6.md#subsec-24-6-6)

</li>
<li>

[24.6.7 Learning or Task Specification?](./24-6.md#subsec-24-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[backward transfer](./24-3.md#idx-7)

</li>
<li>

[catastrophic forgetting](./24-3.md#idx-6)

</li>
<li>

[covariate shift](./24-1.md#idx-1)

</li>
<li>

[elastic weight consolidation](./24-4.md#idx-11)

</li>
<li>

[EWC penalty](./24-4.md#idx-10)

</li>
<li>

[feature distortion](./24-2.md#idx-5)

</li>
<li>

[in-context learning](./24-6.md#idx-14)

</li>
<li>

[label shift](./24-1.md#idx-3)

</li>
<li>

[meta-learning](./24-5.md#idx-12)

</li>
<li>

[prototypical networks](./24-5.md#idx-13)

</li>
<li>

[readout forgetting](./24-3.md#idx-9)

</li>
<li>

[representation forgetting](./24-3.md#idx-8)

</li>
<li>

[task shift](./24-1.md#idx-2)

</li>
<li>

[transfer gain](./24-1.md#idx-4)

</li>
</ul>

</div>
