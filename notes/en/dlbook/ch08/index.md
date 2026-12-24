---
title: "Chapter 8 Normalization Layers"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 8</span> Normalization Layers {#top}

<span class="dl-lettrine">T</span>he chapter on initialization, [Chapter 7](../ch07/index.md), was a list of beautiful theories and, at the same time, a list of the premises those theories stand on: infinite width, no normalization, no residuals, the moment of initialization. This chapter removes one of them. A normalization layer readjusts, <em>at every step</em>, the variance that initialization worked so hard to set. Since it is a device that does at every layer, all the time, what initialization did once at the starting line, it fixes as a constant the very quantity that the theory of [Chapter 7](../ch07/index.md) tried to control. Does [Chapter 7](../ch07/index.md) then become useless? No. As [Section 8.8](./8-8.md) shows, training with normalization removed requires redoing the analysis of [Chapter 7](../ch07/index.md) by hand, and what is needed then is exactly the language of variance budgets and signal propagation.

Let us state the character of this chapter in advance. The subject treated here is <strong>the area where theory lags furthest behind</strong>. Batch normalization was proposed in 2015 and immediately became a standard; the explanation attached by the proposing paper (internal covariate shift) was refuted experimentally in 2018; and among the alternative explanations that have appeared since, none is yet agreed upon. So this chapter does not give a single answer to why it works. Instead it teaches how to distinguish <em>what has been refuted from what is still circumstantial</em>, and how to separate, even amid that uncertainty, what can be said with certainty (the identities that follow from the definitions). [Section 8.5](./8-5.md) and [Section 8.6](./8-6.md) belong to the latter, and these two sections are the most solid part of this chapter.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[8.1 The Definition of Batch Normalization and the Asymmetry between Training and Inference](./8-1.md)

<ul>
<li>

[8.1.1 Standardization with Batch Statistics and the Asymmetry of Training and Inference Statistics](./8-1.md#subsec-8-1-1)

</li>
<li>

[8.1.2 A Complete Derivation of Backpropagation through Batch Normalization](./8-1.md#subsec-8-1-2)

</li>
<li>

[8.1.3 Computing the Outputs and Gradients at Batch Size 2](./8-1.md#subsec-8-1-3)

</li>
<li>

[8.1.4 The Training–Inference Performance Gap as a Function of the Running-Average Momentum](./8-1.md#subsec-8-1-4)

</li>
<li>

[8.1.5 Where the Independence between Samples Breaks](./8-1.md#subsec-8-1-5)

</li>
<li>

[8.1.6 Symptoms and Diagnosis of a Missed Mode Switch](./8-1.md#subsec-8-1-6)

</li>
<li>

[8.1.7 Why the Bias of the Layer Right before Normalization Is Meaningless](./8-1.md#subsec-8-1-7)

</li>
<li>

[8.1.8 A Computation Reading Backpropagation at Batch Size 4 as a Projection](./8-1.md#subsec-8-1-8)

</li>
</ul>
</li>
<li>

[8.2 Why Batch Normalization Works — The Refutation of the Internal Covariate Shift Explanation](./8-2.md)

<ul>
<li>

[8.2.1 The Internal Covariate Shift Claim and the Difficulty of Formalizing It](./8-2.md#subsec-8-2-1)

</li>
<li>

[8.2.2 Designing the Noise-Injection Refutation Experiment](./8-2.md#subsec-8-2-2)

</li>
<li>

[8.2.3 Alternative Explanation One: Smoothing of the Loss Landscape](./8-2.md#subsec-8-2-3)

</li>
<li>

[8.2.4 Alternative Explanation Two: Adjusting the Effective Learning Rate](./8-2.md#subsec-8-2-4)

</li>
<li>

[8.2.5 A Scaled-Down Reproduction of the Refutation Experiment](./8-2.md#subsec-8-2-5)

</li>
<li>

[8.2.6 The Fact That There Is Still No Agreed Single Explanation](./8-2.md#subsec-8-2-6)

</li>
<li>

[8.2.7 The Persistence of Refuted Explanations and How to Read the Literature](./8-2.md#subsec-8-2-7)

</li>
</ul>
</li>
<li>

[8.3 Layer Normalization, Group Normalization, and Instance Normalization](./8-3.md)

<ul>
<li>

[8.3.1 Unifying by the Axes along Which the Mean Is Taken](./8-3.md#subsec-8-3-1)

</li>
<li>

[8.3.2 Whether Normalization Is Batch-Independent, and Its Practical Consequences](./8-3.md#subsec-8-3-2)

</li>
<li>

[8.3.3 A Numerical Comparison of Four Normalizations Applied to the Same Tensor](./8-3.md#subsec-8-3-3)

</li>
<li>

[8.3.4 Performance Curves as a Function of Batch Size and the Point of Collapse](./8-3.md#subsec-8-3-4)

</li>
<li>

[8.3.5 The Information Normalization Discards and Its Gains and Losses by Task](./8-3.md#subsec-8-3-5)

</li>
<li>

[8.3.6 Why Layer Normalization Is Hard to Use As It Is in Convolutional Networks](./8-3.md#subsec-8-3-6)

</li>
<li>

[8.3.7 Computing the Size of the Averaging Set and the Number of Statistics](./8-3.md#subsec-8-3-7)

</li>
</ul>
</li>
<li>

[8.4 RMSNorm, and Pre-LN versus Post-LN](./8-4.md)

<ul>
<li>

[8.4.1 The Definition of RMSNorm and the Ground for Omitting Recentering](./8-4.md#subsec-8-4-1)

</li>
<li>

[8.4.2 Comparing the Residual Paths of Pre-LN and Post-LN](./8-4.md#subsec-8-4-2)

</li>
<li>

[8.4.3 The Scale of Initial Gradients in Post-LN and Pre-LN](./8-4.md#subsec-8-4-3)

</li>
<li>

[8.4.4 Initial Gradient Norms by Depth and the Success or Failure of Warmup](./8-4.md#subsec-8-4-4)

</li>
<li>

[8.4.5 Compromises between Stability and Final Performance](./8-4.md#subsec-8-4-5)

</li>
<li>

[8.4.6 Output-Scale Divergence Caused by a Missing Final Normalization Layer](./8-4.md#subsec-8-4-6)

</li>
</ul>
</li>
<li>

[8.5 The Effective Learning Rate Created by Normalization and Weight Decay](./8-5.md)

<ul>
<li>

[8.5.1 Scale Invariance of the Weights before Normalization](./8-5.md#subsec-8-5-1)

</li>
<li>

[8.5.2 How the Size of the Gradient Changes under Rescaling](./8-5.md#subsec-8-5-2)

</li>
<li>

[8.5.3 The Effective Learning Rate Determined by the Weight Norm](./8-5.md#subsec-8-5-3)

</li>
<li>

[8.5.4 Separating Norm and Direction, and Optimization on the Sphere](./8-5.md#subsec-8-5-4)

</li>
<li>

[8.5.5 Tracking the Weight Norm and the Effective Learning Rate during Training](./8-5.md#subsec-8-5-5)

</li>
<li>

[8.5.6 What L2 on Scale-Invariant Parameters Really Is](./8-5.md#subsec-8-5-6)

</li>
<li>

[8.5.7 How Training Stops When Trained without Decay](./8-5.md#subsec-8-5-7)

</li>
<li>

[8.5.8 Computing the Three Scale-Invariance Identities and the Effective Learning Rate](./8-5.md#subsec-8-5-8)

</li>
</ul>
</li>
<li>

[8.6 Weight Normalization and Norm Growth](./8-6.md)

<ul>
<li>

[8.6.1 The Definition of Weight Normalization and Its Relation to Batch Normalization](./8-6.md#subsec-8-6-1)

</li>
<li>

[8.6.2 Monotone Norm Growth from the Orthogonality of the Gradient](./8-6.md#subsec-8-6-2)

</li>
<li>

[8.6.3 Per-Layer Norm Growth and Its Relation to the Learning Rate and Decay](./8-6.md#subsec-8-6-3)

</li>
<li>

[8.6.4 The Problem of Misdiagnosing Norm Growth as Weight Explosion](./8-6.md#subsec-8-6-4)

</li>
<li>

[8.6.5 The Effect of Norm Growth on Logit Scale and Calibration](./8-6.md#subsec-8-6-5)

</li>
<li>

[8.6.6 A Bridge to Spectral Control Techniques](./8-6.md#subsec-8-6-6)

</li>
<li>

[8.6.7 Computing the Norm-Growth Trajectory and the Equilibrium Norm](./8-6.md#subsec-8-6-7)

</li>
</ul>
</li>
<li>

[8.7 The Price of Relying on Batch Statistics](./8-7.md)

<ul>
<li>

[8.7.1 The Estimation Variance of Small Batches and the Duality of Noise](./8-7.md#subsec-8-7-1)

</li>
<li>

[8.7.2 The Cost of Synchronizing Batch Statistics in Distributed Training](./8-7.md#subsec-8-7-2)

</li>
<li>

[8.7.3 The Claim of Information Leakage within a Batch and the Experiment That Refutes It](./8-7.md#subsec-8-7-3)

</li>
<li>

[8.7.4 Measuring the Training–Inference Gap at Small Batch Sizes](./8-7.md#subsec-8-7-4)

</li>
<li>

[8.7.5 Adjudicating When Evaluation Results Depend on the Batch Composition](./8-7.md#subsec-8-7-5)

</li>
<li>

[8.7.6 Typical Situations in Which Batch Normalization Causes Problems](./8-7.md#subsec-8-7-6)

</li>
</ul>
</li>
<li>

[8.8 Training without Normalization](./8-8.md)

<ul>
<li>

[8.8.1 Designing the Variance Budget by Hand with Signal Propagation Analysis](./8-8.md#subsec-8-8-1)

</li>
<li>

[8.8.2 The Difference between Adaptive Gradient Clipping and Absolute Norm Clipping](./8-8.md#subsec-8-8-2)

</li>
<li>

[8.8.3 Designing and Training a Network without Normalization Yourself](./8-8.md#subsec-8-8-3)

</li>
<li>

[8.8.4 The Problem of Mistaking Performance for the Purpose of Removing Normalization](./8-8.md#subsec-8-8-4)

</li>
<li>

[8.8.5 Increased Hyperparameter Sensitivity and Distinguishing Two Claims](./8-8.md#subsec-8-8-5)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[batch normalization](./8-1.md#idx-1)

</li>
<li>

[effective learning rate](./8-5.md#idx-8)

</li>
<li>

[group normalization](./8-3.md#idx-4)

</li>
<li>

[instance normalization](./8-3.md#idx-5)

</li>
<li>

[internal covariate shift](./8-2.md#idx-2)

</li>
<li>

[layer normalization](./8-3.md#idx-3)

</li>
<li>

[RMSNorm](./8-4.md#idx-6)

</li>
<li>

[scale invariance](./8-5.md#idx-7)

</li>
</ul>

</div>
