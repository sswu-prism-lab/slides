---
title: "Chapter 9 Residuals and Depth"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 9</span> Residuals and Depth {#top}

<span class="dl-lettrine">E</span>ven with all the <em>devices that withstand depth (activation functions, initialization, normalization)</em> in place, a problem remains. As the experiment of [Section 9.1.4](./9-1.md#subsec-9-1-4) shows, even with normalization keeping the gradients alive and clipping preventing explosion, a plain network of 56 blocks cannot fit <em>even the training data</em>. Training accuracy goes from 0.993 at 16 blocks down to 0.205 at 56. It is not overfitting, and it is not gradient vanishing. This chapter starts from that remaining problem and the one-line structural change that removed it.

The one line is $y=x+f(x)$. This chapter follows how far that one line goes: an identity is added to the Jacobian ([Section 9.2](./9-2.md)); the network then unfolds into $2^L$ paths ([Section 9.3](./9-3.md)); blocks can be skipped stochastically ([Section 9.4](./9-4.md)); sending the block spacing to 0 gives a differential equation ([Section 9.5](./9-5.md)); backpropagation can then be replaced by integration ([Section 9.6](./9-6.md)); and the whole network can be viewed as a dynamical system ([Section 9.7](./9-7.md)). The further we go, the more beautiful the theory becomes and the less practical, and recording that exchange accurately is another goal of this chapter.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[9.1 The Definition of Residual Connections and the Identity Path](./9-1.md)

<ul>
<li>

[9.1.1 The Definition of Residual Connections and Handling Dimension Mismatch](./9-1.md#subsec-9-1-1)

</li>
<li>

[9.1.2 The Degradation Problem and the Real Motivation of Residual Connections](./9-1.md#subsec-9-1-2)

</li>
<li>

[9.1.3 The Optimization Difficulty of Representing the Identity Map](./9-1.md#subsec-9-1-3)

</li>
<li>

[9.1.4 Reproducing Degradation as a Function of Depth](./9-1.md#subsec-9-1-4)

</li>
<li>

[9.1.5 Distinguishing the Degradation Problem from Gradient Vanishing](./9-1.md#subsec-9-1-5)

</li>
<li>

[9.1.6 The Order of Activation Placement and the Principle of Preserving the Identity Path](./9-1.md#subsec-9-1-6)

</li>
<li>

[9.1.7 Computing the Distance to the Identity and Handling Dimension Mismatch](./9-1.md#subsec-9-1-7)

</li>
</ul>
</li>
<li>

[9.2 What the Identity Path Does to Gradient Flow](./9-2.md)

<ul>
<li>

[9.2.1 Survival of the Identity Term in the Cumulative Product of Jacobians](./9-2.md#subsec-9-2-1)

</li>
<li>

[9.2.2 Path Expansion and the Binomial Distribution of Path Lengths](./9-2.md#subsec-9-2-2)

</li>
<li>

[9.2.3 Listing All Paths at a Small Depth](./9-2.md#subsec-9-2-3)

</li>
<li>

[9.2.4 Gradient Norms by Depth with and without Residuals](./9-2.md#subsec-9-2-4)

</li>
<li>

[9.2.5 Divergence That Residuals Alone Cannot Prevent, and the Need for Scaling](./9-2.md#subsec-9-2-5)

</li>
<li>

[9.2.6 How the Analysis Changes with the Placement Order of Residuals and Normalization](./9-2.md#subsec-9-2-6)

</li>
<li>

[9.2.7 Computing Path Contributions by Length and the Effect of Scaling](./9-2.md#subsec-9-2-7)

</li>
</ul>
</li>
<li>

[9.3 Reading Residual Networks as Ensembles of Shallow Networks](./9-3.md)

<ul>
<li>

[9.3.1 The Effective Path Length Distribution and Gradient Contributions](./9-3.md#subsec-9-3-1)

</li>
<li>

[9.3.2 Block-Deletion Experiments and the Contrast with Plain Networks](./9-3.md#subsec-9-3-2)

</li>
<li>

[9.3.3 Block-Removal Experiments on Trained Residual Networks](./9-3.md#subsec-9-3-3)

</li>
<li>

[9.3.4 Paths That Share Parameters versus Independent Ensembles](./9-3.md#subsec-9-3-4)

</li>
<li>

[9.3.5 How to Reconcile Short Effective Depth with the Expressivity Results on Depth](./9-3.md#subsec-9-3-5)

</li>
</ul>
</li>
<li>

[9.4 Stochastic Depth, Highway Networks, and DenseNet](./9-4.md)

<ul>
<li>

[9.4.1 The Definition of Stochastic Depth and the Expected Effective Depth](./9-4.md#subsec-9-4-1)

</li>
<li>

[9.4.2 The Gates of Highway Networks and Residuals as a Specialization](./9-4.md#subsec-9-4-2)

</li>
<li>

[9.4.3 The Parameter Efficiency of Dense Connections and the Explosion of Activation Memory](./9-4.md#subsec-9-4-3)

</li>
<li>

[9.4.4 Computing the Expected Effective Depth under Linearly Decaying Survival Probabilities](./9-4.md#subsec-9-4-4)

</li>
<li>

[9.4.5 The Trade-off between Accuracy and Training Time as a Function of the Survival Probability](./9-4.md#subsec-9-4-5)

</li>
<li>

[9.4.6 The Need for Expectation Correction at Inference](./9-4.md#subsec-9-4-6)

</li>
<li>

[9.4.7 Why the Word “Efficiency” Must Be Used with Its Axis](./9-4.md#subsec-9-4-7)

</li>
<li>

[9.4.8 Computing Survival Probability Rules and the Memory of Dense Connections](./9-4.md#subsec-9-4-8)

</li>
</ul>
</li>
<li>

[9.5 The Continuous Limit of Depth](./9-5.md)

<ul>
<li>

[9.5.1 The Continuous Limit of the Residual Update and the Conditions for Its Justification](./9-5.md#subsec-9-5-1)

</li>
<li>

[9.5.2 The Existence and Uniqueness Theorem and the Consequences of the Non-Crossing of Trajectories](./9-5.md#subsec-9-5-2)

</li>
<li>

[9.5.3 Maps a Flow Cannot Make in Low Dimensions](./9-5.md#subsec-9-5-3)

</li>
<li>

[9.5.4 Solver Choice and Tracking the Number of Function Evaluations](./9-5.md#subsec-9-5-4)

</li>
<li>

[9.5.5 Gains That Come from Structure, Not Speed](./9-5.md#subsec-9-5-5)

</li>
<li>

[9.5.6 Circumventing the Non-Crossing Constraint by Dimension Augmentation](./9-5.md#subsec-9-5-6)

</li>
<li>

[9.5.7 Where Continuous Flows Are Presupposed Later](./9-5.md#subsec-9-5-7)

</li>
<li>

[9.5.8 Computing the Constraints on One-Dimensional Flows and Dimension Augmentation](./9-5.md#subsec-9-5-8)

</li>
</ul>
</li>
<li>

[9.6 The Adjoint Method and Constant-Memory Backpropagation](./9-6.md)

<ul>
<li>

[9.6.1 The Definition of the Adjoint State and the Derivation of the Backward Equation](./9-6.md#subsec-9-6-1)

</li>
<li>

[9.6.2 The Integral Representation of the Parameter Gradient and the Augmented State](./9-6.md#subsec-9-6-2)

</li>
<li>

[9.6.3 The Exchange between Memory and Recomputation Cost](./9-6.md#subsec-9-6-3)

</li>
<li>

[9.6.4 A Numerical Comparison of the Gradients from the Adjoint Method and Direct Backpropagation](./9-6.md#subsec-9-6-4)

</li>
<li>

[9.6.5 Numerical Error Accumulated by Backward Reintegration](./9-6.md#subsec-9-6-5)

</li>
<li>

[9.6.6 The Failure Mode of Exploding Function Evaluations on Stiff Problems](./9-6.md#subsec-9-6-6)

</li>
</ul>
</li>
<li>

[9.7 Architecture Design from the Viewpoint of Stability](./9-7.md)

<ul>
<li>

[9.7.1 Three Regimes of Deep Networks Viewed as Discrete Dynamical Systems](./9-7.md#subsec-9-7-1)

</li>
<li>

[9.7.2 Invertible Structures and Backpropagation without Storing Activations](./9-7.md#subsec-9-7-2)

</li>
<li>

[9.7.3 Lipschitz-Constrained Architectures and Their Applications](./9-7.md#subsec-9-7-3)

</li>
<li>

[9.7.4 Sensitivity to Input Perturbations as a Function of the Spectral Radius](./9-7.md#subsec-9-7-4)

</li>
<li>

[9.7.5 The Trade-off between Stability and Expressivity](./9-7.md#subsec-9-7-5)

</li>
<li>

[9.7.6 Distinguishing the Dynamical-System Metaphor from Empirical Questions](./9-7.md#subsec-9-7-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[adjoint method](./9-6.md#idx-5)

</li>
<li>

[degradation problem](./9-1.md#idx-2)

</li>
<li>

[neural ODE](./9-5.md#idx-4)

</li>
<li>

[residual connection](./9-1.md#idx-1)

</li>
<li>

[stochastic depth](./9-4.md#idx-3)

</li>
</ul>

</div>
