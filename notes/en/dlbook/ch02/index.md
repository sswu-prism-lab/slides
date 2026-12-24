---
title: "Chapter 2 Where Loss Functions Come From"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 2</span> Where Loss Functions Come From {#top}

<span class="dl-lettrine">C</span>hoosing a loss is not a trivial choice. The loss often decides the answer. How, then, is the loss determined? Most losses are the negative log-likelihood of a probabilistic model. Choosing a loss is making a claim about what the noise in the data looks like. Once we can derive losses, we no longer have to choose them arbitrarily, and we can say what we are assuming when we choose one. In this chapter we set up the correspondence between each loss and its assumptions, and we also look at the cases where that correspondence breaks.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[2.1 Maximum Likelihood Estimation and the Negative Log-Likelihood](./2-1.md)

<ul>
<li>

[2.1.1 Decomposing the Log-Likelihood into a Sum](./2-1.md#subsec-2-1-1)

</li>
<li>

[2.1.2 Maximum Likelihood Estimation](./2-1.md#subsec-2-1-2)

</li>
<li>

[2.1.3 Consistency, Asymptotic Normality, and the Cramér–Rao Lower Bound](./2-1.md#subsec-2-1-3)

</li>
<li>

[2.1.4 Measuring the Sampling Distribution of the MLE](./2-1.md#subsec-2-1-4)

</li>
<li>

[2.1.5 The Bias of the MLE](./2-1.md#subsec-2-1-5)

</li>
<li>

[2.1.6 When the Likelihood Diverges to Infinity](./2-1.md#subsec-2-1-6)

</li>
</ul>
</li>
<li>

[2.2 Squared Error](./2-2.md)

<ul>
<li>

[2.2.1 The Relation between the NLL and the Squared Error](./2-2.md#subsec-2-2-1)

</li>
<li>

[2.2.2 The Appearance of the Log-Variance Term](./2-2.md#subsec-2-2-2)

</li>
<li>

[2.2.3 The Difference between Squared and Absolute Error](./2-2.md#subsec-2-2-3)

</li>
<li>

[2.2.4 Training Heteroscedastic Regression and Its Failure Modes](./2-2.md#subsec-2-2-4)

</li>
<li>

[2.2.5 Vulnerability to Outliers and the Influence Function](./2-2.md#subsec-2-2-5)

</li>
<li>

[2.2.6 The Effect of Output Standardization](./2-2.md#subsec-2-2-6)

</li>
</ul>
</li>
<li>

[2.3 Cross-Entropy](./2-3.md)

<ul>
<li>

[2.3.1 A Unified Notation for Binary and Multi-Class Classification](./2-3.md#subsec-2-3-1)

</li>
<li>

[2.3.2 The Gradient with Respect to the Logits](./2-3.md#subsec-2-3-2)

</li>
<li>

[2.3.3 Distinguishing Multi-Label from Multi-Class](./2-3.md#subsec-2-3-3)

</li>
<li>

[2.3.4 Numerical Stability of Cross-Entropy Implementations](./2-3.md#subsec-2-3-4)

</li>
<li>

[2.3.5 The Log-Sum-Exp Trick](./2-3.md#subsec-2-3-5)

</li>
<li>

[2.3.6 Diagnosing the Convergence of the Cross-Entropy](./2-3.md#subsec-2-3-6)

</li>
</ul>
</li>
<li>

[2.4 Softmax and Temperature](./2-4.md)

<ul>
<li>

[2.4.1 Translation Invariance](./2-4.md#subsec-2-4-1)

</li>
<li>

[2.4.2 Deriving the Jacobian](./2-4.md#subsec-2-4-2)

</li>
<li>

[2.4.3 Temperature Limits of the Softmax](./2-4.md#subsec-2-4-3)

</li>
<li>

[2.4.4 Measuring What Temperature Does and Does Not Change](./2-4.md#subsec-2-4-4)

</li>
<li>

[2.4.5 Softmax Outputs and Uncalibrated Probabilities](./2-4.md#subsec-2-4-5)

</li>
<li>

[2.4.6 Overconfidence and Logit Scale](./2-4.md#subsec-2-4-6)

</li>
</ul>
</li>
<li>

[2.5 The Triangle of KL Divergence, Cross-Entropy, and Entropy](./2-5.md)

<ul>
<li>

[2.5.1 Cross-Entropy and KL Divergence](./2-5.md#subsec-2-5-1)

</li>
<li>

[2.5.2 Proof of Gibbs’ Inequality](./2-5.md#subsec-2-5-2)

</li>
<li>

[2.5.3 Deriving the Closed Form of the KL between Two Gaussians](./2-5.md#subsec-2-5-3)

</li>
<li>

[2.5.4 Bias and Variance of Monte Carlo KL Estimation](./2-5.md#subsec-2-5-4)

</li>
<li>

[2.5.5 The KL Divergence Is Not a Distance](./2-5.md#subsec-2-5-5)

</li>
<li>

[2.5.6 Support and the KL Divergence](./2-5.md#subsec-2-5-6)

</li>
<li>

[2.5.7 The Place of KL among $f$-Divergences](./2-5.md#subsec-2-5-7)

</li>
</ul>
</li>
<li>

[2.6 Exponential Families and Canonical Link Functions](./2-6.md)

<ul>
<li>

[2.6.1 The Standard Form of the Exponential Family](./2-6.md#subsec-2-6-1)

</li>
<li>

[2.6.2 The Canonical Link and the Gradient of the NLL](./2-6.md#subsec-2-6-2)

</li>
<li>

[2.6.3 The Gaussian, Bernoulli, Categorical, and Poisson Distributions](./2-6.md#subsec-2-6-3)

</li>
<li>

[2.6.4 Count Data and the Poisson Loss](./2-6.md#subsec-2-6-4)

</li>
<li>

[2.6.5 When a Noncanonical Link Is Needed](./2-6.md#subsec-2-6-5)

</li>
</ul>
</li>
<li>

[2.7 Proper Scoring Rules](./2-7.md)

<ul>
<li>

[2.7.1 Definition of Proper Scoring Rules](./2-7.md#subsec-2-7-1)

</li>
<li>

[2.7.2 Strict Propriety of the Log Score and the Brier Score](./2-7.md#subsec-2-7-2)

</li>
<li>

[2.7.3 The Reliability–Resolution–Uncertainty Decomposition](./2-7.md#subsec-2-7-3)

</li>
<li>

[2.7.4 Model Rankings Split by Scoring Rules](./2-7.md#subsec-2-7-4)

</li>
<li>

[2.7.5 Proper Scoring Rules and Accuracy](./2-7.md#subsec-2-7-5)

</li>
<li>

[2.7.6 The Limits of Propriety](./2-7.md#subsec-2-7-6)

</li>
</ul>
</li>
<li>

[2.8 Label Smoothing, Focal Loss, and Class Imbalance](./2-8.md)

<ul>
<li>

[2.8.1 The Optimal Solution of Label Smoothing](./2-8.md#subsec-2-8-1)

</li>
<li>

[2.8.2 Definition of the Focal Loss](./2-8.md#subsec-2-8-2)

</li>
<li>

[2.8.3 Label Smoothing and Representation Geometry](./2-8.md#subsec-2-8-3)

</li>
<li>

[2.8.4 Reweighting, Resampling, and Threshold Adjustment](./2-8.md#subsec-2-8-4)

</li>
<li>

[2.8.5 Imbalance Metrics That Disagree](./2-8.md#subsec-2-8-5)

</li>
<li>

[2.8.6 Label Smoothing for Calibration](./2-8.md#subsec-2-8-6)

</li>
<li>

[2.8.7 The Order of Dealing with Imbalance](./2-8.md#subsec-2-8-7)

</li>
</ul>
</li>
<li>

[2.9 Robust Losses and Noisy Labels](./2-9.md)

<ul>
<li>

[2.9.1 The Huber Loss](./2-9.md#subsec-2-9-1)

</li>
<li>

[2.9.2 Symmetric Losses and Uniform Label Noise](./2-9.md#subsec-2-9-2)

</li>
<li>

[2.9.3 Three Approaches to Noisy Labels](./2-9.md#subsec-2-9-3)

</li>
<li>

[2.9.4 Learning Curves by Loss across Noise Rates](./2-9.md#subsec-2-9-4)

</li>
<li>

[2.9.5 The Bill for Robustness](./2-9.md#subsec-2-9-5)

</li>
<li>

[2.9.6 Networks Eventually Memorize the Noise Too](./2-9.md#subsec-2-9-6)

</li>
</ul>
</li>
<li>

[2.10 Ranking, Contrastive, and Distance-Based Losses](./2-10.md)

<ul>
<li>

[2.10.1 Hinge, Triplet, and InfoNCE Losses](./2-10.md#subsec-2-10-1)

</li>
<li>

[2.10.2 InfoNCE and Mutual Information](./2-10.md#subsec-2-10-2)

</li>
<li>

[2.10.3 Constructing Sample Pairs and the Loss](./2-10.md#subsec-2-10-3)

</li>
<li>

[2.10.4 The Embedding Landscape Drawn by Margin and Mining](./2-10.md#subsec-2-10-4)

</li>
<li>

[2.10.5 Losses with Collapsed Solutions](./2-10.md#subsec-2-10-5)

</li>
<li>

[2.10.6 Batch Size and the Meaning of Loss Values](./2-10.md#subsec-2-10-6)

</li>
</ul>
</li>
<li>

[2.11 MAP Estimation and the Correspondence with Regularization Terms](./2-11.md)

<ul>
<li>

[2.11.1 The Correspondence between Priors and Penalty Terms](./2-11.md#subsec-2-11-1)

</li>
<li>

[2.11.2 The Closed-Form Solution of Ridge Regression](./2-11.md#subsec-2-11-2)

</li>
<li>

[2.11.3 MAP Estimation](./2-11.md#subsec-2-11-3)

</li>
<li>

[2.11.4 MAP and Reparameterization](./2-11.md#subsec-2-11-4)

</li>
<li>

[2.11.5 Extensions of MAP](./2-11.md#subsec-2-11-5)

</li>
</ul>
</li>
<li>

[2.12 A Map for Choosing Losses](./2-12.md)

<ul>
<li>

[2.12.1 Summary](./2-12.md#subsec-2-12-1)

</li>
<li>

[2.12.2 Classification Consistency of Surrogate Losses](./2-12.md#subsec-2-12-2)

</li>
<li>

[2.12.3 Mismatch between Evaluation Metrics and Training Losses](./2-12.md#subsec-2-12-3)

</li>
<li>

[2.12.4 Choosing Losses and Designing Noise-Model Assumptions](./2-12.md#subsec-2-12-4)

</li>
<li>

[2.12.5 Checking the Noise Structure of the Data](./2-12.md#subsec-2-12-5)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[canonical link function](./2-6.md#idx-26)

</li>
<li>

[cross-entropy](./2-3.md#idx-10)

</li>
<li>

[cross-entropy](./2-5.md#idx-16)

</li>
<li>

[empirical distribution](./2-1.md#idx-6)

</li>
<li>

[entropy](./2-5.md#idx-15)

</li>
<li>

[exponential family](./2-6.md#idx-23)

</li>
<li>

[$f$-divergence](./2-5.md#idx-22)

</li>
<li>

[Fisher information](./2-1.md#idx-8)

</li>
<li>

[focal loss](./2-8.md#idx-30)

</li>
<li>

[Gibbs’ inequality](./2-5.md#idx-20)

</li>
<li>

[Huber loss](./2-9.md#idx-31)

</li>
<li>

[influence function](./2-2.md#idx-9)

</li>
<li>

[Jensen’s inequality](./2-5.md#idx-19)

</li>
<li>

[KL divergence](./2-5.md#idx-17)

</li>
<li>

[Kullback–Leibler divergence](./2-1.md#idx-7)

</li>
<li>

[likelihood](./2-1.md#idx-3)

</li>
<li>

[log-sum-exp trick](./2-3.md#idx-11)

</li>
<li>

[maximum likelihood estimator](./2-1.md#idx-4)

</li>
<li>

[mean parameter](./2-6.md#idx-24)

</li>
<li>

[Murphy decomposition](./2-7.md#idx-28)

</li>
<li>

[negative log-likelihood](./2-1.md#idx-5)

</li>
<li>

[noise robustness](./2-9.md#idx-32)

</li>
<li>

[optimal logit](./2-8.md#idx-29)

</li>
<li>

[parametric family](./2-1.md#idx-2)

</li>
<li>

[penalty term](./2-11.md#idx-33)

</li>
<li>

[perfect calibration](./2-4.md#idx-14)

</li>
<li>

[population mean](./2-6.md#idx-25)

</li>
<li>

[proper scoring rule](./2-7.md#idx-27)

</li>
<li>

[softmax](./2-4.md#idx-12)

</li>
<li>

[softmax with temperature](./2-4.md#idx-13)

</li>
<li>

[statistical model](./2-1.md#idx-1)

</li>
<li>

[support](./2-5.md#idx-21)

</li>
<li>

[triangle identity](./2-5.md#idx-18)

</li>
</ul>

</div>
