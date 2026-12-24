---
title: "Chapter 10 Regularization"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 10</span> Regularization {#top}

<span class="dl-lettrine">I</span>n Part&nbsp;2 we chose activations, matched initializations, adjusted continually with normalization, and opened identity paths with residuals. As a result we enabled the training signal to flow and became able to train very deep and very large networks. Then the next question comes: <em>we can now fit the training data perfectly, but is that a good thing?</em>

The classical answer is “no,” and the prescription is regularization. Yet one experiment in this chapter shakes that answer. In [Section 10.8.4](./10-8.md#subsec-10-8-4), training a network with 376 times as many parameters as training samples with all explicit regularization switched off gave training accuracy 1.000 and test accuracy 0.989. It was the same, to the third decimal place, as the version with all regularization switched on. Since the same network also memorized random labels 100%, it did not generalize because it lacked capacity, either.

So this chapter proceeds in two strands. The first six sections treat the explicit regularizers one by one, <em>exactly</em>: they derive which penalty each technique is equivalent to, measure how far that holds, and clear away common misconceptions. The last two sections change direction and go to <em>regularization made by things that are not regularization terms</em>. Early stopping ([Section 10.7](./10-7.md)) serves as the bridge, and [Section 10.8](./10-8.md) becomes the trailer for all of Part&nbsp;6. Finishing this chapter closes Part&nbsp;2.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[10.1 Dropout and Scale Correction at Inference](./10-1.md)

<ul>
<li>

[10.1.1 The Condition of Expectation Preservation and Inverted Dropout](./10-1.md#subsec-10-1-1)

</li>
<li>

[10.1.2 The Penalty Term Induced by Dropout in Linear Regression](./10-1.md#subsec-10-1-2)

</li>
<li>

[10.1.3 Differences in Probability Conventions across Frameworks](./10-1.md#subsec-10-1-3)

</li>
<li>

[10.1.4 Reproducing a Missed Mode Switch and the Equivalence of the Two Implementations](./10-1.md#subsec-10-1-4)

</li>
<li>

[10.1.5 The Variance Shift Created Jointly by Dropout and Batch Normalization](./10-1.md#subsec-10-1-5)

</li>
<li>

[10.1.6 The Need for Regularization as a Function of the Amount of Data](./10-1.md#subsec-10-1-6)

</li>
<li>

[10.1.7 A List of Dropout Variants](./10-1.md#subsec-10-1-7)

</li>
<li>

[10.1.8 Computing Probability Conventions and Penalty Strengths](./10-1.md#subsec-10-1-8)

</li>
</ul>
</li>
<li>

[10.2 Reading Dropout as a Bayesian Approximation](./10-2.md)

<ul>
<li>

[10.2.1 The Variational Interpretation and the Form of the Approximate Posterior](./10-2.md#subsec-10-2-1)

</li>
<li>

[10.2.2 The List of Assumptions the Derivation Requires](./10-2.md#subsec-10-2-2)

</li>
<li>

[10.2.3 Comparing the Predictive Distributions of Three Uncertainty Estimation Methods](./10-2.md#subsec-10-2-3)

</li>
<li>

[10.2.4 The Problem of the Posterior Width Being Determined by a Hyperparameter](./10-2.md#subsec-10-2-4)

</li>
<li>

[10.2.5 Epistemic Uncertainty That Does Not Shrink Even as Data Grow](./10-2.md#subsec-10-2-5)

</li>
<li>

[10.2.6 Where the Verdict Is Taken Back by Empirical Performance](./10-2.md#subsec-10-2-6)

</li>
</ul>
</li>
<li>

[10.3 Weight Decay, L2, and the Decoupling of AdamW](./10-3.md)

<ul>
<li>

[10.3.1 Comparing the Update Rules Where the Two Schemes Diverge](./10-3.md#subsec-10-3-1)

</li>
<li>

[10.3.2 AdamW and the Proximal-Operator Interpretation](./10-3.md#subsec-10-3-2)

</li>
<li>

[10.3.3 Checking Whether the Second Moment Multiplies the Penalty Term](./10-3.md#subsec-10-3-3)

</li>
<li>

[10.3.4 How the Shape of the Performance Curve Changes with the Decay Coefficient](./10-3.md#subsec-10-3-4)

</li>
<li>

[10.3.5 What Decay on the Weights before Normalization Really Is](./10-3.md#subsec-10-3-5)

</li>
<li>

[10.3.6 The Entanglement of the Decay Coefficient with the Learning Rate, Batch Size, and Number of Steps](./10-3.md#subsec-10-3-6)

</li>
<li>

[10.3.7 Computing the Amount Removed per Coordinate by the Two Decay Schemes](./10-3.md#subsec-10-3-7)

</li>
</ul>
</li>
<li>

[10.4 Why Data Augmentation Is Regularization](./10-4.md)

<ul>
<li>

[10.4.1 Expanding the Expected Loss of Augmentation and the Curvature Term](./10-4.md#subsec-10-4-1)

</li>
<li>

[10.4.2 The Equivalence of Input Noise and Ridge Regression](./10-4.md#subsec-10-4-2)

</li>
<li>

[10.4.3 Augmentation and Group Averaging — Approximate Equivariance](./10-4.md#subsec-10-4-3)

</li>
<li>

[10.4.4 Generalization Gap Curves as a Function of Augmentation Strength](./10-4.md#subsec-10-4-4)

</li>
<li>

[10.4.5 The Error of Injecting an Invariance the Data Do Not Have](./10-4.md#subsec-10-4-5)

</li>
<li>

[10.4.6 Why Test-Time Augmentation Must Be Evaluated Separately](./10-4.md#subsec-10-4-6)

</li>
<li>

[10.4.7 Hand-Computing the Penalty Created by Input Noise](./10-4.md#subsec-10-4-7)

</li>
</ul>
</li>
<li>

[10.5 Mixup and CutMix, and Their Theoretical Interpretation](./10-5.md)

<ul>
<li>

[10.5.1 The Linearity in Input Space Enforced by Convex Combinations](./10-5.md#subsec-10-5-1)

</li>
<li>

[10.5.2 Reading It as a Combination of Label Smoothing and a Jacobian Penalty](./10-5.md#subsec-10-5-2)

</li>
<li>

[10.5.3 The Difference between Destroying Local Features and Enforcing Global Linearity](./10-5.md#subsec-10-5-3)

</li>
<li>

[10.5.4 Measuring Accuracy, Calibration, and Robustness Together as Functions of the Mixing Coefficient](./10-5.md#subsec-10-5-4)

</li>
<li>

[10.5.5 The Boundary between Improved Calibration and Underconfidence](./10-5.md#subsec-10-5-5)

</li>
<li>

[10.5.6 Where Mixed Labels Break the Likelihood Interpretation](./10-5.md#subsec-10-5-6)

</li>
<li>

[10.5.7 Constraints When Applied to Structured-Output Tasks](./10-5.md#subsec-10-5-7)

</li>
</ul>
</li>
<li>

[10.6 Noise Injection: Input, Weights, Gradients, and Labels](./10-6.md)

<ul>
<li>

[10.6.1 Deriving the Effect of Noise at Each of the Four Positions](./10-6.md#subsec-10-6-1)

</li>
<li>

[10.6.2 Organizing the Four Cases in One Table](./10-6.md#subsec-10-6-2)

</li>
<li>

[10.6.3 Comparing the Positions after Normalizing by Natural Scales](./10-6.md#subsec-10-6-3)

</li>
<li>

[10.6.4 Distinguishing Deliberate Label Noise from the Noisy-Label Problem](./10-6.md#subsec-10-6-4)

</li>
<li>

[10.6.5 Noise Scales That Differ by Position and the Conditions for Fair Comparison](./10-6.md#subsec-10-6-5)

</li>
</ul>
</li>
<li>

[10.7 The Implicit Regularization of Early Stopping](./10-7.md)

<ul>
<li>

[10.7.1 The Correspondence between the Number of Steps and the Ridge Coefficient in Linear Models](./10-7.md#subsec-10-7-1)

</li>
<li>

[10.7.2 The Order in Which Directions with Large Singular Values Are Learned First](./10-7.md#subsec-10-7-2)

</li>
<li>

[10.7.3 Checking the Correspondence by Computation in a Low-Dimensional Problem](./10-7.md#subsec-10-7-3)

</li>
<li>

[10.7.4 A Numerical Comparison of the Two Solutions with the Number of Steps and the Ridge Coefficient Matched](./10-7.md#subsec-10-7-4)

</li>
<li>

[10.7.5 The Price of Choosing the Stopping Point by Validation Loss](./10-7.md#subsec-10-7-5)

</li>
<li>

[10.7.6 Classical Advice That Breaks Down in the Double-Descent Regime](./10-7.md#subsec-10-7-6)

</li>
<li>

[10.7.7 Computing the Number of Steps and the Ridge Coefficient That Match Shrinkage Factors](./10-7.md#subsec-10-7-7)

</li>
</ul>
</li>
<li>

[10.8 Regularization Made Not by Regularization Terms but by Optimization Trajectories](./10-8.md)

<ul>
<li>

[10.8.1 The Definitions of Explicit and Implicit Regularization](./10-8.md#subsec-10-8-1)

</li>
<li>

[10.8.2 Why Random-Label Memorization Is Not Explained Explicitly](./10-8.md#subsec-10-8-2)

</li>
<li>

[10.8.3 Convergence to the Maximum Margin on Separable Data](./10-8.md#subsec-10-8-3)

</li>
<li>

[10.8.4 Reproducing Generalization with All Explicit Regularization Switched Off](./10-8.md#subsec-10-8-4)

</li>
<li>

[10.8.5 What a Regularization On–Off Design Fails to Control](./10-8.md#subsec-10-8-5)

</li>
<li>

[10.8.6 Caution When Extrapolating Results Proved for Simple Models](./10-8.md#subsec-10-8-6)

</li>
<li>

[10.8.7 A Bridge to the Discussion of Training Dynamics](./10-8.md#subsec-10-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[double descent](./10-7.md#idx-3)

</li>
<li>

[dropout](./10-1.md#idx-1)

</li>
<li>

[implicit margin bias](./10-8.md#idx-4)

</li>
<li>

[Mixup](./10-5.md#idx-2)

</li>
</ul>

</div>
