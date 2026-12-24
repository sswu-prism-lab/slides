---
title: "Chapter 43 Mean Field and Criticality"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 43</span> Mean Field and Criticality {#top}

<span class="dl-lettrine">T</span>he previous chapter set up a model of interacting discrete variables and dealt with its phase transitions. Yet the only phase transition solved by hand was the one-dimensional case of [Theorem&nbsp;42.1.1](../ch42/42-1.md#thm-42-1-1-1d). For the two-dimensional Onsager solution we only quoted the statement, and the remaining computations near the critical point were Monte Carlo.

This chapter is about <strong>how to solve</strong>. The method is called mean field, and its content is a single sentence: <strong>assume that each variable feels all the others only through their average.</strong> Then the coupled problem of $N$ variables becomes a single scalar equation.

There are three reasons this approximation holds a special place in this part. First, <strong>there is a limit in which it becomes exact</strong>. It is not a groundless rough estimate but a computation that becomes true under stated conditions. Second, that computation has already appeared in this book: the signal propagation theory of [Section 7.4](../ch07/7-4.md) is mean field, and this chapter puts the physics labels on it. Third, <strong>the terminology collides</strong>. In deep learning, the “mean-field limit” means taking the width to infinity, while in physics it means taking the coordination number to infinity. The two limits are different, and drawing that distinction is the job of [Section 43.1.7](./43-1.md#subsec-43-1-7) and [Section 43.7.7](./43-7.md#subsec-43-7-7).

The order is as follows. We derive mean field from a variational principle and state the conditions under which it becomes exact ([Section 43.1](./43-1.md)). We see how the solutions of the resulting self-consistency equation branch ([Section 43.2](./43-2.md)). We apply the same computation to signal propagation in neural networks, rereading [Section 7.4](../ch07/7-4.md) in the language of physics ([Section 43.3](./43-3.md)), and test what it predicts about the depth budget ([Section 43.4](./43-4.md)). The next two sections deal with two extensions of mean field, the cavity method with approximate message passing ([Section 43.5](./43-5.md)) and dynamical mean field ([Section 43.6](./43-6.md)), and the last section lists the places where this approximation breaks ([Section 43.7](./43-7.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[43.1 Deriving the Mean-Field Approximation](./43-1.md)

<ul>
<li>

[43.1.1 Derivation by Minimizing the Free Energy over Product-Form Trial Distributions](./43-1.md#subsec-43-1-1)

</li>
<li>

[43.1.2 The Effective Field and the Emergence of the Self-Consistency Condition](./43-1.md#subsec-43-1-2)

</li>
<li>

[43.1.3 What Becomes Exact in the Infinite-Coordination-Number Limit](./43-1.md#subsec-43-1-3)

</li>
<li>

[43.1.4 Deriving the Mean-Field Equation Directly for the Ising Model](./43-1.md#subsec-43-1-4)

</li>
<li>

[43.1.5 Comparing Mean-Field Predictions with Monte Carlo Results Dimension by Dimension](./43-1.md#subsec-43-1-5)

</li>
<li>

[43.1.6 The Contradiction of Ignoring the Fluctuations That Dominate near the Critical Point](./43-1.md#subsec-43-1-6)

</li>
<li>

[43.1.7 A Warning That “Mean Field” Means Different Limits in the Two Fields](./43-1.md#subsec-43-1-7)

</li>
</ul>
</li>
<li>

[43.2 The Self-Consistency Equation and the Branching of Its Solutions](./43-2.md)

<ul>
<li>

[43.2.1 The Form of the Self-Consistency Equation and Fixed-Point Analysis](./43-2.md#subsec-43-2-1)

</li>
<li>

[43.2.2 Bifurcation as Phase Transition, and Determining the Critical Temperature](./43-2.md#subsec-43-2-2)

</li>
<li>

[43.2.3 Stability of Fixed Points and the Solutions Actually Observed](./43-2.md#subsec-43-2-3)

</li>
<li>

[43.2.4 Checking Graphically That the Number of Solutions Changes with Temperature](./43-2.md#subsec-43-2-4)

</li>
<li>

[43.2.5 Drawing the Fixed-Point Diagram While Sweeping the Inverse Temperature](./43-2.md#subsec-43-2-5)

</li>
<li>

[43.2.6 Dependence on Initial Conditions and Hysteresis with Multiple Fixed Points](./43-2.md#subsec-43-2-6)

</li>
<li>

[43.2.7 Self-Consistency of an Approximation and Its Accuracy Are Different Matters](./43-2.md#subsec-43-2-7)

</li>
</ul>
</li>
<li>

[43.3 The Edge of Chaos](./43-3.md)

<ul>
<li>

[43.3.1 Restating the Fixed Point and the Coefficient of Signal Propagation in the Language of Physics](./43-3.md#subsec-43-3-1)

</li>
<li>

[43.3.2 The Ordered and Chaotic Phases, and the Correlation Length That Diverges at Their Boundary](./43-3.md#subsec-43-3-2)

</li>
<li>

[43.3.3 Balancing Information Propagation Distance and Expressivity](./43-3.md#subsec-43-3-3)

</li>
<li>

[43.3.4 Deriving the Critical Condition for tanh Networks](./43-3.md#subsec-43-3-4)

</li>
<li>

[43.3.5 Reading the Same Experiment Twice, in Two Languages](./43-3.md#subsec-43-3-5)

</li>
<li>

[43.3.6 Not Promoting the Result of a Specific Setting to a Universal Principle](./43-3.md#subsec-43-3-6)

</li>
<li>

[43.3.7 It Does Not Apply Directly to Modern Architectures](./43-3.md#subsec-43-3-7)

</li>
</ul>
</li>
<li>

[43.4 Correlation Length along Depth and Trainability](./43-4.md)

<ul>
<li>

[43.4.1 Quantifying the Relation between Correlation Length and Trainable Depth](./43-4.md#subsec-43-4-1)

</li>
<li>

[43.4.2 Computing the Correlation Lengths of the Forward and Backward Passes Separately](./43-4.md#subsec-43-4-2)

</li>
<li>

[43.4.3 Translating into Architecture Design Guidelines](./43-4.md#subsec-43-4-3)

</li>
<li>

[43.4.4 Putting the Hypothesis about the Ratio of Depth to Correlation Length in Testable Form](./43-4.md#subsec-43-4-4)

</li>
<li>

[43.4.5 Overlaying Training Success and the Prediction Line on a Grid of Initializations and Depths](./43-4.md#subsec-43-4-5)

</li>
<li>

[43.4.6 A Property of Initialization That Does Not Hold after Training](./43-4.md#subsec-43-4-6)

</li>
<li>

[43.4.7 Delimiting by Experiment Where the Prediction Holds, and Stating the Boundary](./43-4.md#subsec-43-4-7)

</li>
</ul>
</li>
<li>

[43.5 The Cavity Method and Approximate Message Passing](./43-5.md)

<ul>
<li>

[43.5.1 Setting Up the Self-Consistency Equations with One Variable Removed](./43-5.md#subsec-43-5-1)

</li>
<li>

[43.5.2 The Relation to Belief Propagation, and Exactness on Trees](./43-5.md#subsec-43-5-2)

</li>
<li>

[43.5.3 State Evolution: Predicting High-Dimensional Algorithm Performance with a Scalar Recursion](./43-5.md#subsec-43-5-3)

</li>
<li>

[43.5.4 The Gap between the Algorithmic and Information-Theoretic Thresholds](./43-5.md#subsec-43-5-4)

</li>
<li>

[43.5.5 Checking the Exactness of Belief Propagation on Trees](./43-5.md#subsec-43-5-5)

</li>
<li>

[43.5.6 Comparing State Evolution Predictions with Measurements](./43-5.md#subsec-43-5-6)

</li>
<li>

[43.5.7 Sensitive to the Random-Matrix Assumption, and Divergent on Real Data](./43-5.md#subsec-43-5-7)

</li>
<li>

[43.5.8 The Implication That Computationally Impossible Regions Can Be Information-Theoretically Possible](./43-5.md#subsec-43-5-8)

</li>
</ul>
</li>
<li>

[43.6 Dynamical Mean-Field Theory — Reducing Learning Trajectories](./43-6.md)

<ul>
<li>

[43.6.1 Reducing High-Dimensional Coupled Dynamics to a Few Scalar Equations](./43-6.md#subsec-43-6-1)

</li>
<li>

[43.6.2 Why a Memory Kernel and Effective Noise Appear](./43-6.md#subsec-43-6-2)

</li>
<li>

[43.6.3 Application to SGD Trajectory Analysis, and What It Predicts](./43-6.md#subsec-43-6-3)

</li>
<li>

[43.6.4 Distinguishing Linearization in Function Space from Reduction of the Dynamics](./43-6.md#subsec-43-6-4)

</li>
<li>

[43.6.5 Deriving the Form of the Reduced Equations for a Simple Model](./43-6.md#subsec-43-6-5)

</li>
<li>

[43.6.6 Comparing the Numerical Solution of the Reduced Equations with the Statistics of Actual Trajectories](./43-6.md#subsec-43-6-6)

</li>
<li>

[43.6.7 Declaring the Scope: This Book Presents Only Results and Pictures](./43-6.md#subsec-43-6-7)

</li>
<li>

[43.6.8 A Table of the Narrow Settings in Which the Predictions Hold](./43-6.md#subsec-43-6-8)

</li>
</ul>
</li>
<li>

[43.7 When Mean Field Is Wrong](./43-7.md)

<ul>
<li>

[43.7.1 The Upper Critical Dimension and the Critical Exponents That Change above and below It](./43-7.md#subsec-43-7-1)

</li>
<li>

[43.7.2 Deciding Whether Fluctuations Are Negligible](./43-7.md#subsec-43-7-2)

</li>
<li>

[43.7.3 A List of Situations in Which Mean Field Breaks in Deep Learning](./43-7.md#subsec-43-7-3)

</li>
<li>

[43.7.4 Computing the Criterion for the Ising Model](./43-7.md#subsec-43-7-4)

</li>
<li>

[43.7.5 Measuring the Error of Mean-Field Predictions While Varying the Dimension or the Width](./43-7.md#subsec-43-7-5)

</li>
<li>

[43.7.6 A Citation Rule: Always State Which Limit a Result Comes From](./43-7.md#subsec-43-7-6)

</li>
<li>

[43.7.7 Reconfirming That the Two Limits Are Different](./43-7.md#subsec-43-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[approximate message passing](./43-5.md#idx-10)

</li>
<li>

[belief propagation](./43-5.md#idx-9)

</li>
<li>

[cavity method](./43-5.md#idx-8)

</li>
<li>

[chaotic phase](./43-3.md#idx-7)

</li>
<li>

[dynamical mean-field theory](./43-6.md#idx-13)

</li>
<li>

[effective field](./43-1.md#idx-3)

</li>
<li>

[Ginzburg criterion](./43-7.md#idx-15)

</li>
<li>

[infinite-coordination-number limit](./43-1.md#idx-4)

</li>
<li>

[mean-field approximation](./43-1.md#idx-1)

</li>
<li>

[ordered phase](./43-3.md#idx-6)

</li>
<li>

[pitchfork bifurcation](./43-2.md#idx-5)

</li>
<li>

[self-consistency equation](./43-1.md#idx-2)

</li>
<li>

[state evolution](./43-5.md#idx-11)

</li>
<li>

[statistical–computational gap](./43-5.md#idx-12)

</li>
<li>

[upper critical dimension](./43-7.md#idx-14)

</li>
</ul>

</div>
