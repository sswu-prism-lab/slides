---
title: "Chapter 34 Implicit Regularization"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 34</span> Implicit Regularization {#top}

<span class="dl-lettrine">O</span>ne clue survived at the end of the previous chapter: that the time it takes to memorize random labels is much longer than the time it takes to learn the true structure, and that the quantity the nonvacuous bounds were actually measuring was not “how complex the model is” but “how far training went from the initialization.” The two observations point to the same place. <strong>What explains generalization may be not the model family but the algorithm.</strong>

This chapter pushes that possibility all the way. When there are countless solutions that the loss alone cannot tell apart, stochastic gradient descent chooses one of them. What makes that choice? What properties does the chosen solution have? And do those properties really explain generalization?

We start where the answer is known exactly. For linear models, the point that gradient descent reaches can be written in closed form ([Section 34.1](./34-1.md)). We then derive what a finite learning rate additionally penalizes ([Section 34.2](./34-2.md)), formalize the widely told ‘flat minima’ story in terms of free energy ([Section 34.3](./34-3.md)), and see how that story collapses in the face of reparameterization ([Section 34.4](./34-4.md)). The second half covers the practical consequences of each: methods that minimize sharpness directly ([Section 34.5](./34-5.md)), the bias read through margins ([Section 34.6](./34-6.md)), the shape of the solution space ([Section 34.7](./34-7.md)), and the view that reads the learning rate and batch size as a temperature ([Section 34.8](./34-8.md)).

Throughout this chapter, the reader is asked to keep one distinction in mind. <strong>Some statements are theorems, some are derivations of approximations, some are observations, and some are metaphors.</strong> The mixing of all four within a single sentence is the most common confusion in this field, and [Table 34.2](./34-8.md#tab-34-8-7-status) sorts the claims of this chapter into those four grades.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[34.1 Which of Many Solutions Does SGD Choose?](./34-1.md)

<ul>
<li>

[34.1.1 The Manifold of Solutions and Selection by the Algorithm](./34-1.md#subsec-34-1-1)

</li>
<li>

[34.1.2 Convergence to the Minimum-Norm Solution in Underdetermined Linear Regression](./34-1.md#subsec-34-1-2)

</li>
<li>

[34.1.3 Reading the Limit as the Solution Closest to the Initial Point](./34-1.md#subsec-34-1-3)

</li>
<li>

[34.1.4 Computing the Limit in an Underdetermined Linear System](./34-1.md#subsec-34-1-4)

</li>
<li>

[34.1.5 The Solution Reached When Only the Initialization and the Learning Rate Are Changed](./34-1.md#subsec-34-1-5)

</li>
<li>

[34.1.6 One Name for Four Different Phenomena](./34-1.md#subsec-34-1-6)

</li>
<li>

[34.1.7 The Danger of Extrapolating What Is Proved for Linear Models to Deep Networks](./34-1.md#subsec-34-1-7)

</li>
</ul>
</li>
<li>

[34.2 The Continuous Limit of SGD and Implicit Gradient Regularization](./34-2.md)

<ul>
<li>

[34.2.1 Backward Error Analysis and the Derivation of the Modified Loss](./34-2.md#subsec-34-2-1)

</li>
<li>

[34.2.2 Reading a Large Learning Rate as a Gradient-Norm Penalty](./34-2.md#subsec-34-2-2)

</li>
<li>

[34.2.3 When the Stochastic Differential Equation Approximation Holds, and the Role of the Noise Covariance](./34-2.md#subsec-34-2-3)

</li>
<li>

[34.2.4 Computing the Modified Loss Directly for a Quadratic Function](./34-2.md#subsec-34-2-4)

</li>
<li>

[34.2.5 Overlaying Large-Learning-Rate Trajectories on the Modified-Loss Flow](./34-2.md#subsec-34-2-5)

</li>
<li>

[34.2.6 An Approximation Valid Only for Small Learning Rates](./34-2.md#subsec-34-2-6)

</li>
<li>

[34.2.7 The Edge-of-Stability Phenomenon, Beyond the Approximation](./34-2.md#subsec-34-2-7)

</li>
</ul>
</li>
<li>

[34.3 Flat Minima and Free Energy](./34-3.md)

<ul>
<li>

[34.3.1 The Various Definitions of Flatness and the Different Things They Measure](./34-3.md#subsec-34-3-1)

</li>
<li>

[34.3.2 Posterior Mass from the Viewpoints of Minimum Description Length and Bayesian Evidence](./34-3.md#subsec-34-3-2)

</li>
<li>

[34.3.3 The Entropic Gain of Wide Valleys Read through Free Energy](./34-3.md#subsec-34-3-3)

</li>
<li>

[34.3.4 The Temperature Condition under Which the Wide Well Is Selected in a Double Well](./34-3.md#subsec-34-3-4)

</li>
<li>

[34.3.5 Comparing the Flatness of Several Solutions through the Hessian Spectrum](./34-3.md#subsec-34-3-5)

</li>
<li>

[34.3.6 The Flatness–Generalization Correlation Is an Observation, Not a Theorem](./34-3.md#subsec-34-3-6)

</li>
<li>

[34.3.7 Stating Whether the Temperature Interpretation Is a Metaphor or a Derivation](./34-3.md#subsec-34-3-7)

</li>
</ul>
</li>
<li>

[34.4 The Reparameterization Problem in Measuring Flatness](./34-4.md)

<ul>
<li>

[34.4.1 Increasing the Hessian Eigenvalues Arbitrarily through Scale Symmetry](./34-4.md#subsec-34-4-1)

</li>
<li>

[34.4.2 Measures That Depend on the Parameterization Cannot Be Predictors](./34-4.md#subsec-34-4-2)

</li>
<li>

[34.4.3 Attempts at Invariant Flatness Measures and What Each Is Invariant To](./34-4.md#subsec-34-4-3)

</li>
<li>

[34.4.4 Changing the Eigenvalues by Scale Transformations in a Two-Layer Network](./34-4.md#subsec-34-4-4)

</li>
<li>

[34.4.5 Measures That Come Out Differently for Two Parameter Settings of the Same Function](./34-4.md#subsec-34-4-5)

</li>
<li>

[34.4.6 Not Abandoning the Concept but Reformulating It as a Demand for Invariance](./34-4.md#subsec-34-4-6)

</li>
<li>

[34.4.7 Interaction with Normalization Layers](./34-4.md#subsec-34-4-7)

</li>
</ul>
</li>
<li>

[34.5 Sharpness-Aware Minimization](./34-5.md)

<ul>
<li>

[34.5.1 Definition of the Min-Max Form and Derivation of a First-Order Implementation](./34-5.md#subsec-34-5-1)

</li>
<li>

[34.5.2 Why Double Backpropagation Is Needed, and the Doubled Cost](./34-5.md#subsec-34-5-2)

</li>
<li>

[34.5.3 Follow-Up Analyses of the Quantity Actually Minimized](./34-5.md#subsec-34-5-3)

</li>
<li>

[34.5.4 How the Update Differs for a Quadratic Function](./34-5.md#subsec-34-5-4)

</li>
<li>

[34.5.5 The Hessian Spectrum and Test Performance with and without SAM](./34-5.md#subsec-34-5-5)

</li>
<li>

[34.5.6 The Source of the Gain Is Not Yet Settled](./34-5.md#subsec-34-5-6)

</li>
<li>

[34.5.7 Why Comparisons Must Be Made against Same-Budget Baselines](./34-5.md#subsec-34-5-7)

</li>
</ul>
</li>
<li>

[34.6 Minimum-Norm Bias and Margin Maximization](./34-6.md)

<ul>
<li>

[34.6.1 The Maximum-Margin Convergence Theorem on Separable Data](./34-6.md#subsec-34-6-1)

</li>
<li>

[34.6.2 Extremely Slow Convergence and Its Practical Implications](./34-6.md#subsec-34-6-2)

</li>
<li>

[34.6.3 The Direction of the Bias Depends on the Loss and the Optimizer](./34-6.md#subsec-34-6-3)

</li>
<li>

[34.6.4 Checking Directional Convergence by Hand on Two-Dimensional Data](./34-6.md#subsec-34-6-4)

</li>
<li>

[34.6.5 Measuring the Implicit Bias of Two Optimizers through the Margin](./34-6.md#subsec-34-6-5)

</li>
<li>

[34.6.6 The Scope of the Results Proved for Linear Models](./34-6.md#subsec-34-6-6)

</li>
<li>

[34.6.7 The Direction of the Bias Is Not Always Advantageous](./34-6.md#subsec-34-6-7)

</li>
</ul>
</li>
<li>

[34.7 What Does the Solution Space Look Like?—Mode Connectivity and Permutation Symmetry](./34-7.md)

<ul>
<li>

[34.7.1 Definition and Observation of Mode Connectivity](./34-7.md#subsec-34-7-1)

</li>
<li>

[34.7.2 Linear Mode Connectivity and the Path Opened by Permutation Alignment](./34-7.md#subsec-34-7-2)

</li>
<li>

[34.7.3 The Difference between Weight Averaging and Ensembling, and When Each Wins](./34-7.md#subsec-34-7-3)

</li>
<li>

[34.7.4 The Number of Permutation Symmetries and the Inflation of Apparent Complexity](./34-7.md#subsec-34-7-4)

</li>
<li>

[34.7.5 Comparing the Loss along Linear Interpolation before and after Permutation Alignment](./34-7.md#subsec-34-7-5)

</li>
<li>

[34.7.6 Distinguishing the Existence of a Path from the Trajectory Passing along It](./34-7.md#subsec-34-7-6)

</li>
<li>

[34.7.7 Approximate Alignment Algorithms and Caution in Interpreting Negative Results](./34-7.md#subsec-34-7-7)

</li>
</ul>
</li>
<li>

[34.8 The Temperature Interpretation of the Learning Rate and Batch Size](./34-8.md)

<ul>
<li>

[34.8.1 Deriving the Effective Temperature from the Stochastic Differential Equation Approximation](./34-8.md#subsec-34-8-1)

</li>
<li>

[34.8.2 Anisotropic Noise Covariance and a Stationary Distribution That Is Not Gibbs](./34-8.md#subsec-34-8-2)

</li>
<li>

[34.8.3 The Effect of Temperature on Solution Selection, and Schedules as Annealing](./34-8.md#subsec-34-8-3)

</li>
<li>

[34.8.4 Predicting the Results of Changing Each While Holding the Ratio Fixed](./34-8.md#subsec-34-8-4)

</li>
<li>

[34.8.5 Comparing the Final Solutions of Several Combinations with the Same Ratio](./34-8.md#subsec-34-8-5)

</li>
<li>

[34.8.6 An Approximate Invariance and the Extreme Where It Breaks](./34-8.md#subsec-34-8-6)

</li>
<li>

[34.8.7 A Preview of the Temperature Interpretation to Be Revisited in the Language of Physics](./34-8.md#subsec-34-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[adaptive sharpness](./34-4.md#idx-11)

</li>
<li>

[backward error analysis](./34-2.md#idx-4)

</li>
<li>

[convergence to the maximum margin](./34-6.md#idx-13)

</li>
<li>

[edge of stability](./34-2.md#idx-7)

</li>
<li>

[effective temperature](./34-8.md#idx-17)

</li>
<li>

[flat minima](./34-3.md#idx-8)

</li>
<li>

[free energy](./34-3.md#idx-9)

</li>
<li>

[implicit gradient regularization](./34-2.md#idx-5)

</li>
<li>

[implicit regularization](./34-1.md#idx-2)

</li>
<li>

[linear mode connectivity](./34-7.md#idx-15)

</li>
<li>

[manifold of interpolating solutions](./34-1.md#idx-1)

</li>
<li>

[minimum-norm solution](./34-1.md#idx-3)

</li>
<li>

[mode connectivity](./34-7.md#idx-14)

</li>
<li>

[modified loss](./34-2.md#idx-6)

</li>
<li>

[permutation alignment](./34-7.md#idx-16)

</li>
<li>

[scale symmetry](./34-4.md#idx-10)

</li>
<li>

[sharpness-aware minimization](./34-5.md#idx-12)

</li>
</ul>

</div>
