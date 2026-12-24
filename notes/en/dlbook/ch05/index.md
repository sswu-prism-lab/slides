---
title: "Chapter 5 Forward and Backward Propagation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 5</span> Forward and Backward Propagation {#top}

<span class="dl-lettrine">H</span>ow can one obtain the gradient of a function with millions of parameters or more? Backpropagation is the procedure that mechanically produces $\nabla L$ for a function as complex as a neural network, and without it the rest of this book would not exist. On the surface, backpropagation is just the repeated application of the chain rule. That impression is not wrong, but it is dangerously incomplete. The direction in which the chain rule is applied changes the cost by a factor of the number of parameters ([Section 5.2](./5-2.md)); what is stored decides, through memory, whether training is possible at all ([Section 5.6](./5-6.md)); what is returned at points where the derivative is undefined is a matter of convention, not of mathematics ([Section 5.5](./5-5.md)); and operations that deliberately cut the gradient change the objective function itself ([Section 5.8](./5-8.md)). The goal of this chapter is to take automatic differentiation out of the black box, so that the reader can reconstruct its internals by hand and can say exactly what its output is the derivative of. From the viewpoint of Part&nbsp;2 as a whole, this chapter is the stage machinery. Only after first laying down the path along which signals flow forward (the forward pass) and the path along which the learning signal flows backward (backpropagation) can the following chapters ask how the signals on those paths live and die.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[5.1 Computational Graphs and the Chain Rule](./5-1.md)

<ul>
<li>

[5.1.1 Definition of the Computational Graph and Topological Sort](./5-1.md#subsec-5-1-1)

</li>
<li>

[5.1.2 The Multivariate Chain Rule and the Sum of Path Contributions](./5-1.md#subsec-5-1-2)

</li>
<li>

[5.1.3 Full Expansion of the Partial Derivatives on a Small Graph](./5-1.md#subsec-5-1-3)

</li>
<li>

[5.1.4 Implementing a Scalar Automatic Differentiation Engine from Scratch](./5-1.md#subsec-5-1-4)

</li>
<li>

[5.1.5 Accumulating Gradients When the Same Tensor Is Used More Than Once](./5-1.md#subsec-5-1-5)

</li>
<li>

[5.1.6 Why Recurrent Structures Are Unrolled along the Time Axis](./5-1.md#subsec-5-1-6)

</li>
<li>

[5.1.7 Hand Computation of Adjoints on a Graph Where Two Paths Overlap](./5-1.md#subsec-5-1-7)

</li>
</ul>
</li>
<li>

[5.2 Why Reverse-Mode Automatic Differentiation Is Cheaper than Forward Mode](./5-2.md)

<ul>
<li>

[5.2.1 Definition of Forward Mode and Reverse Mode](./5-2.md#subsec-5-2-1)

</li>
<li>

[5.2.2 Cost Analysis of the Number of Sweeps by Input and Output Dimension](./5-2.md#subsec-5-2-2)

</li>
<li>

[5.2.3 The Constant-Factor Theorem for the Cost of Gradient Computation](./5-2.md#subsec-5-2-3)

</li>
<li>

[5.2.4 Measuring the Running Times of JVP and VJP](./5-2.md#subsec-5-2-4)

</li>
<li>

[5.2.5 The Gain in Time and the Price in Memory](./5-2.md#subsec-5-2-5)

</li>
<li>

[5.2.6 The Exception When the Full Jacobian Is Needed](./5-2.md#subsec-5-2-6)

</li>
<li>

[5.2.7 Mixed Modes and the Hardness of the Optimal Order of Operations](./5-2.md#subsec-5-2-7)

</li>
<li>

[5.2.8 Computing the Choice of Mode from the Input and Output Dimensions](./5-2.md#subsec-5-2-8)

</li>
</ul>
</li>
<li>

[5.3 Rewriting in Terms of Vector-Jacobian Products](./5-3.md)

<ul>
<li>

[5.3.1 Definitions of the VJP and the JVP, and a Unified Notation](./5-3.md#subsec-5-3-1)

</li>
<li>

[5.3.2 Closed-Form VJPs of the Main Layers](./5-3.md#subsec-5-3-2)

</li>
<li>

[5.3.3 Hand Computation of the Linear-Layer VJP and a Dimension Check](./5-3.md#subsec-5-3-3)

</li>
<li>

[5.3.4 Writing and Verifying User-Defined Automatic Differentiation Functions](./5-3.md#subsec-5-3-4)

</li>
<li>

[5.3.5 The Memory Explosion of Building the Jacobian Explicitly](./5-3.md#subsec-5-3-5)

</li>
<li>

[5.3.6 Block-Diagonal Structure in the Batch Dimension](./5-3.md#subsec-5-3-6)

</li>
</ul>
</li>
<li>

[5.4 Hessian-Vector Products and Double Backpropagation](./5-4.md)

<ul>
<li>

[5.4.1 Hessian-Vector Products from Two Backpropagations](./5-4.md#subsec-5-4-1)

</li>
<li>

[5.4.2 The R-Operator and a Comparison of Costs](./5-4.md#subsec-5-4-2)

</li>
<li>

[5.4.3 Hand Computation of a Hessian-Vector Product for a Quadratic Function](./5-4.md#subsec-5-4-3)

</li>
<li>

[5.4.4 Implementing Double Backpropagation and Estimating the Top Eigenvalues](./5-4.md#subsec-5-4-4)

</li>
<li>

[5.4.5 The Curvature Term That Vanishes for Piecewise Linear Activations](./5-4.md#subsec-5-4-5)

</li>
<li>

[5.4.6 The Time and Memory Cost of Double Backpropagation](./5-4.md#subsec-5-4-6)

</li>
<li>

[5.4.7 A List of Places Where Higher-Order Derivatives Are Needed](./5-4.md#subsec-5-4-7)

</li>
</ul>
</li>
<li>

[5.5 Nondifferentiable Points and Subgradients](./5-5.md)

<ul>
<li>

[5.5.1 Definitions of the Subgradient and the Clarke Generalized Gradient](./5-5.md#subsec-5-5-1)

</li>
<li>

[5.5.2 The Value a Framework Takes at the Origin Is a Convention](./5-5.md#subsec-5-5-2)

</li>
<li>

[5.5.3 Counterexamples in Which Identical Expressions Give Different Gradients](./5-5.md#subsec-5-5-3)

</li>
<li>

[5.5.4 A Table of Gradient Flow for Piecewise-Defined Operations](./5-5.md#subsec-5-5-4)

</li>
<li>

[5.5.5 Comparing Gradients near the Origin across Frameworks](./5-5.md#subsec-5-5-5)

</li>
<li>

[5.5.6 What Automatic Differentiation Gives Is the Derivative of the Chosen Branch](./5-5.md#subsec-5-5-6)

</li>
<li>

[5.5.7 Working around Operations That Cut the Gradient, and the Straight-Through Estimator](./5-5.md#subsec-5-5-7)

</li>
</ul>
</li>
<li>

[5.6 The Memory–Computation Trade-off and Gradient Checkpointing](./5-6.md)

<ul>
<li>

[5.6.1 A Cost Model of Storage and Recomputation, and the Optimal Number of Segments](./5-6.md#subsec-5-6-1)

</li>
<li>

[5.6.2 Optimal Checkpoint Placement by Dynamic Programming](./5-6.md#subsec-5-6-2)

</li>
<li>

[5.6.3 Batch Size and Step Time before and after Checkpointing](./5-6.md#subsec-5-6-3)

</li>
<li>

[5.6.4 Why the Random-Number State Must Be Stored as Well](./5-6.md#subsec-5-6-4)

</li>
<li>

[5.6.5 Distinguishing Activation, Parameter, and Optimizer-State Memory](./5-6.md#subsec-5-6-5)

</li>
<li>

[5.6.6 Comparing the Costs of Selective Recomputation and Offloading](./5-6.md#subsec-5-6-6)

</li>
<li>

[5.6.7 Computing the Number of Checkpointing Segments and the Memory Budget](./5-6.md#subsec-5-6-7)

</li>
</ul>
</li>
<li>

[5.7 Checking with Numerical Differentiation](./5-7.md)

<ul>
<li>

[5.7.1 Truncation Errors of the Forward and Central Differences](./5-7.md#subsec-5-7-1)

</li>
<li>

[5.7.2 The Trade-off between Truncation and Rounding Errors, and the Optimal Step](./5-7.md#subsec-5-7-2)

</li>
<li>

[5.7.3 Optimal Steps and the Smallest Achievable Errors by Precision](./5-7.md#subsec-5-7-3)

</li>
<li>

[5.7.4 The V-Shaped Error Curve as a Function of the Step Size](./5-7.md#subsec-5-7-4)

</li>
<li>

[5.7.5 Why Gradient Checks Are Meaningless in Single Precision](./5-7.md#subsec-5-7-5)

</li>
<li>

[5.7.6 A Failed Check near a Nonsmooth Point Is Not a Bug](./5-7.md#subsec-5-7-6)

</li>
<li>

[5.7.7 Complex-Step Differentiation and the Avoidance of Catastrophic Cancellation](./5-7.md#subsec-5-7-7)

</li>
<li>

[5.7.8 Computing Optimal Steps and Check Thresholds by Precision](./5-7.md#subsec-5-7-8)

</li>
</ul>
</li>
<li>

[5.8 Where Stop-Gradients Appear](./5-8.md)

<ul>
<li>

[5.8.1 Definition of the Stop-Gradient and the Change of the Objective](./5-8.md#subsec-5-8-1)

</li>
<li>

[5.8.2 A List of Places Where Stop-Gradients Appear](./5-8.md#subsec-5-8-2)

</li>
<li>

[5.8.3 The Straight-Through Estimator Idiom and Its Bias](./5-8.md#subsec-5-8-3)

</li>
<li>

[5.8.4 Gradient Flow in a Codebook Loss Depending on Where the Stop-Gradient Is Placed](./5-8.md#subsec-5-8-4)

</li>
<li>

[5.8.5 Comparing Codebook Usage Depending on Where the Stop-Gradient Is Placed](./5-8.md#subsec-5-8-5)

</li>
<li>

[5.8.6 Updates That Become Nonconservative Vector Fields and the Loss of Convergence Guarantees](./5-8.md#subsec-5-8-6)

</li>
<li>

[5.8.7 Silent Bugs from Missing or Excess Gradient Detachment](./5-8.md#subsec-5-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[central difference](./5-7.md#idx-4)

</li>
<li>

[Clarke generalized gradient](./5-5.md#idx-3)

</li>
<li>

[stop-gradient](./5-8.md#idx-5)

</li>
<li>

[subdifferential](./5-5.md#idx-2)

</li>
<li>

[subgradient](./5-5.md#idx-1)

</li>
</ul>

</div>
