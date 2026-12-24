---
title: "Chapter 21 Self-Supervised Learning"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 21</span> Self-Supervised Learning {#top}

<span class="dl-lettrine">T</span>he methods that learn representations without labels are the subject of this chapter. The motivation is cost. Labels are expensive and raw data are cheap, so if a good representation can be obtained from raw data alone, many downstream tasks can share it. But having no labels also means <strong>having no signal that decides what to learn</strong>. What fills that place instead is the design of the objective, and in particular the design of augmentations, which decides <em>what to regard as the same</em>. Let us write down in advance one proposition that this chapter will confirm again and again: <strong>not using labels and not using prior knowledge are different statements.</strong>

The chapter has three strands. The first ([Section 21.1](./21-1.md) – [Section 21.3](./21-3.md)) defines contrastive learning and explains how it works twice over. It first sets up the widely cited mutual information view and immediately shows its limits ([Section 21.1](./21-1.md)), then clarifies what is actually being tuned through the gradients with respect to temperature and the number of candidates ([Section 21.2](./21-2.md)), and finally proves a better explanation, the alignment–uniformity decomposition ([Section 21.3](./21-3.md)). The second ([Section 21.4](./21-4.md) – [Section 21.7](./21-7.md)) covers four families that use no negative samples: methods that avoid collapse with a predictor and a stop-gradient, decorrelation across dimensions, clustering methods that enforce an equal partition through optimal transport, and masked methods whose goal is reconstruction rather than discrimination. The third ([Section 21.8](./21-8.md) – [Section 21.10](./21-10.md)) is not about methods but about methodology: that the design of augmentations is itself prior knowledge, what current theory does and does not guarantee, and that the evaluation protocol changes the conclusions.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[21.1 Contrastive Learning and InfoNCE](./21-1.md)

<ul>
<li>

[21.1.1 The Definition of InfoNCE and a Proof of the Mutual Information Lower Bound](./21-1.md#subsec-21-1-1)

</li>
<li>

[21.1.2 The Ceiling of the Bound Set by the Number of Candidates](./21-1.md#subsec-21-1-2)

</li>
<li>

[21.1.3 The Limit of the Mutual Information View Revealed by Invertible Transformations](./21-1.md#subsec-21-1-3)

</li>
<li>

[21.1.4 The Gap between the Objective and the True Mutual Information in a Gaussian Example](./21-1.md#subsec-21-1-4)

</li>
<li>

[21.1.5 An Objective and a Performance That Move Differently with Batch Size](./21-1.md#subsec-21-1-5)

</li>
<li>

[21.1.6 Why the Mutual Information Explanation Alone Is Insufficient](./21-1.md#subsec-21-1-6)

</li>
<li>

[21.1.7 The Large Variance of Mutual Information Estimators](./21-1.md#subsec-21-1-7)

</li>
</ul>
</li>
<li>

[21.2 What Temperature and the Number of Candidates Do](./21-2.md)

<ul>
<li>

[21.2.1 The Role of Temperature Derived from the Gradient](./21-2.md#subsec-21-2-1)

</li>
<li>

[21.2.2 Hard Negative Mining and Uniform Repulsion at the Two Limits](./21-2.md#subsec-21-2-2)

</li>
<li>

[21.2.3 The Double Effect of the Number of Candidates on the Bound and on Gradient Variance](./21-2.md#subsec-21-2-3)

</li>
<li>

[21.2.4 Computing the Gradient Ratio by Hand in an Example with Two Negatives](./21-2.md#subsec-21-2-4)

</li>
<li>

[21.2.5 A Performance Map over the Grid of Temperature and Number of Candidates](./21-2.md#subsec-21-2-5)

</li>
<li>

[21.2.6 The Entanglement of Temperature, Learning Rate, and Batch Size](./21-2.md#subsec-21-2-6)

</li>
<li>

[21.2.7 The False Negative Problem and the Conditions That Worsen It](./21-2.md#subsec-21-2-7)

</li>
</ul>
</li>
<li>

[21.3 The Two Forces of Alignment and Uniformity](./21-3.md)

<ul>
<li>

[21.3.1 The Definitions of the Two Metrics and the Asymptotic Decomposition of the Objective](./21-3.md#subsec-21-3-1)

</li>
<li>

[21.3.2 The Two Roles of Uniformity: Preventing Collapse and Preserving Information](./21-3.md#subsec-21-3-2)

</li>
<li>

[21.3.3 Computing the Uniformity Metric on the Sphere](./21-3.md#subsec-21-3-3)

</li>
<li>

[21.3.4 Tracking the Two Metrics during Training and Their Correlation with Performance](./21-3.md#subsec-21-3-4)

</li>
<li>

[21.3.5 Excessive Uniformity That Smears Out Class Structure](./21-3.md#subsec-21-3-5)

</li>
<li>

[21.3.6 The Finite-Batch Deviation of a Decomposition Derived in the Limit of Infinitely Many Candidates](./21-3.md#subsec-21-3-6)

</li>
</ul>
</li>
<li>

[21.4 Methods without Negatives: BYOL, SimSiam, and Collapse Prevention](./21-4.md)

<ul>
<li>

[21.4.1 Decomposing the Roles of the Three Components](./21-4.md#subsec-21-4-1)

</li>
<li>

[21.4.2 Competing Explanations of Collapse Avoidance](./21-4.md#subsec-21-4-2)

</li>
<li>

[21.4.3 An Argument for Collapse Avoidance in a Linear Reduced Model](./21-4.md#subsec-21-4-3)

</li>
<li>

[21.4.4 Removing the Stop-Gradient Makes the Trivial Solution Optimal](./21-4.md#subsec-21-4-4)

</li>
<li>

[21.4.5 Ablation Experiments That Remove the Components One at a Time](./21-4.md#subsec-21-4-5)

</li>
<li>

[21.4.6 The Claim That Normalization Prevents Collapse, and Its Refutation](./21-4.md#subsec-21-4-6)

</li>
<li>

[21.4.7 Hyperparameter Sensitivity and the Difficulty of Reproduction](./21-4.md#subsec-21-4-7)

</li>
</ul>
</li>
<li>

[21.5 Redundancy Reduction: Barlow Twins and VICReg](./21-5.md)

<ul>
<li>

[21.5.1 The Cross-Correlation Matrix Objective and Its Decomposition into Two Terms](./21-5.md#subsec-21-5-1)

</li>
<li>

[21.5.2 The Roles of the Three Terms: Variance, Invariance, and Covariance](./21-5.md#subsec-21-5-2)

</li>
<li>

[21.5.3 The View That Decorrelation across Dimensions Replaces Uniformity](./21-5.md#subsec-21-5-3)

</li>
<li>

[21.5.4 Computing the Value of Each Term under Complete Collapse](./21-5.md#subsec-21-5-4)

</li>
<li>

[21.5.5 How the Spectrum of the Representation Covariance Changes with the Coefficients](./21-5.md#subsec-21-5-5)

</li>
<li>

[21.5.6 Dimensional Collapse That Performance Metrics Do Not Reveal](./21-5.md#subsec-21-5-6)

</li>
<li>

[21.5.7 Distinguishing an Explicit Objective from a Theoretical Guarantee](./21-5.md#subsec-21-5-7)

</li>
</ul>
</li>
<li>

[21.6 Clustering-Based Self-Supervised Learning — DeepCluster and SwAV](./21-6.md)

<ul>
<li>

[21.6.1 A Structure That Alternately Optimizes Representations and Assignments](./21-6.md#subsec-21-6-1)

</li>
<li>

[21.6.2 Trivial-Solution Collapse and the Equal-Partition Constraint Solved by Optimal Transport](./21-6.md#subsec-21-6-2)

</li>
<li>

[21.6.3 Online Clustering and the Multi-Crop Strategy](./21-6.md#subsec-21-6-3)

</li>
<li>

[21.6.4 Confirming That the Iterated Map Converges to a Matrix Satisfying the Marginal Constraints](./21-6.md#subsec-21-6-4)

</li>
<li>

[21.6.5 Cluster Size Distributions with and without the Equal-Size Constraint](./21-6.md#subsec-21-6-5)

</li>
<li>

[21.6.6 How the Number of Clusters, a Hyperparameter, Changes the Results](./21-6.md#subsec-21-6-6)

</li>
<li>

[21.6.7 Cluster Assignments That Are Unstable across Seeds](./21-6.md#subsec-21-6-7)

</li>
</ul>
</li>
<li>

[21.7 Masked Reconstruction: MAE and the BERT Family](./21-7.md)

<ul>
<li>

[21.7.1 Masked Reconstruction as Conditional Density Estimation](./21-7.md#subsec-21-7-1)

</li>
<li>

[21.7.2 Mask Ratios by Modality, Explained by Information Redundancy](./21-7.md#subsec-21-7-2)

</li>
<li>

[21.7.3 The Choice of Reconstruction Target and Differences in the Nature of the Representation](./21-7.md#subsec-21-7-3)

</li>
<li>

[21.7.4 An Information-Theoretic Estimate of the Mask Ratio and Reconstructability](./21-7.md#subsec-21-7-4)

</li>
<li>

[21.7.5 The Mismatch between the Probe Optimum and the Fine-Tuning Optimum](./21-7.md#subsec-21-7-5)

</li>
<li>

[21.7.6 A Representative Case Where the Evaluation Method Overturns the Conclusion](./21-7.md#subsec-21-7-6)

</li>
<li>

[21.7.7 The Input Mismatch between Pretraining and Fine-Tuning](./21-7.md#subsec-21-7-7)

</li>
</ul>
</li>
<li>

[21.8 Augmentation Design Is the Injection of Prior Knowledge](./21-8.md)

<ul>
<li>

[21.8.1 The Invariances Defined by Augmentation and Their Relation to the Contrastive Objective](./21-8.md#subsec-21-8-1)

</li>
<li>

[21.8.2 Augmentation Strength Fails in Both Directions](./21-8.md#subsec-21-8-2)

</li>
<li>

[21.8.3 Concrete Cases Where Task and Augmentation Disagree](./21-8.md#subsec-21-8-3)

</li>
<li>

[21.8.4 Predicting the Information That Removing an Augmentation Leaves in the Representation](./21-8.md#subsec-21-8-4)

</li>
<li>

[21.8.5 Ablating Augmentation Combinations, and How the Optimal Augmentation Differs by Task](./21-8.md#subsec-21-8-5)

</li>
<li>

[21.8.6 Diagnosis Comes Late Because There Are No Labels](./21-8.md#subsec-21-8-6)

</li>
<li>

[21.8.7 A Tuned List of Augmentations Is Already Supervised Information](./21-8.md#subsec-21-8-7)

</li>
</ul>
</li>
<li>

[21.9 When Does Self-Supervised Learning Work? — Conditions for Theoretical Guarantees](./21-9.md)

<ul>
<li>

[21.9.1 A Linear Separability Theorem under Conditional Independence](./21-9.md#subsec-21-9-1)

</li>
<li>

[21.9.2 Reading It as Spectral Clustering on the Augmentation Graph](./21-9.md#subsec-21-9-2)

</li>
<li>

[21.9.3 When the Assumption Breaks, and What Remains Then](./21-9.md#subsec-21-9-3)

</li>
<li>

[21.9.4 Constructing a Toy Generative Model in Which Conditional Independence Holds](./21-9.md#subsec-21-9-4)

</li>
<li>

[21.9.5 Comparing Theoretical Predictions with Training Results in the Toy Model](./21-9.md#subsec-21-9-5)

</li>
<li>

[21.9.6 Current Theory: Strong Assumptions and Loose Bounds](./21-9.md#subsec-21-9-6)

</li>
<li>

[21.9.7 Cataloging the Gap between Theory and Practice](./21-9.md#subsec-21-9-7)

</li>
</ul>
</li>
<li>

[21.10 What Should Self-Supervised Representations Be Evaluated By?](./21-10.md)

<ul>
<li>

[21.10.1 A List of Evaluation Protocols and What Each One Measures](./21-10.md#subsec-21-10-1)

</li>
<li>

[21.10.2 Quantifying the Rank Disagreement between Protocols](./21-10.md#subsec-21-10-2)

</li>
<li>

[21.10.3 How the Choice of Evaluation Dataset Changes the Conclusion](./21-10.md#subsec-21-10-3)

</li>
<li>

[21.10.4 Writing an Operational Definition of a Good Representation Yourself](./21-10.md#subsec-21-10-4)

</li>
<li>

[21.10.5 Evaluation Results under Five Protocols and Their Rank Correlations](./21-10.md#subsec-21-10-5)

</li>
<li>

[21.10.6 Not Claiming Representation Quality with a Single Protocol](./21-10.md#subsec-21-10-6)

</li>
<li>

[21.10.7 The Contribution of Pretraining and the Contribution of the Fine-Tuning Recipe](./21-10.md#subsec-21-10-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[alignment](./21-3.md#idx-4)

</li>
<li>

[contrastive learning](./21-1.md#idx-2)

</li>
<li>

[InfoNCE](./21-1.md#idx-1)

</li>
<li>

[mutual information lower bound](./21-1.md#idx-3)

</li>
<li>

[uniformity](./21-3.md#idx-5)

</li>
</ul>

</div>
