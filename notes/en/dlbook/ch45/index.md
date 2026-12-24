---
title: "Chapter 45 Stochastic Processes"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 45</span> Stochastic Processes {#top}

<span class="dl-lettrine">T</span>he previous five chapters dealt almost entirely with stationary distributions. A distribution was given, and its properties were computed ([Section 43.6](../ch43/43-6.md) was the exception). This chapter <strong>brings in time.</strong> Learning is not a stationary distribution but a moving trajectory, and that trajectory has noise mixed into it.

There is a reason this chapter is the last of Part&nbsp;7: two things are completed here.

<strong>First, the temperature that we put off is settled.</strong> In [Section 40.1.3](../ch40/40-1.md#subsec-40-1-3), while setting up <em>energy $\leftrightarrow$ loss</em> and <em>state $\leftrightarrow$ parameters</em>, we left only the temperature undetermined. [Section 45.3](./45-3.md) settles it as $\eta/B$, and at the same time cuts out by computation <strong>how far that correspondence holds</strong>.

<strong>Second, the training in judging analogies is completed.</strong> [Section 45.4](./45-4.md) completes the procedure for testing the claim “it is a power law,” and [Section 45.5](./45-5.md) judges head-on the most attractive and most dangerous analogy of this part (<em>layers are the coarse-graining steps of the renormalization group</em>). <strong>It is no exaggeration to say that all of Part&nbsp;7 was preparation for that one section.</strong>

The order is as follows. We set up the minimal tools of stochastic differential equations ([Section 45.1](./45-1.md)), read SGD with them ([Section 45.2](./45-2.md)), settle the temperature correspondence ([Section 45.3](./45-3.md)), complete the procedure for testing power-law claims ([Section 45.4](./45-4.md)), and finally judge the renormalization group analogy ([Section 45.5](./45-5.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[45.1 Brownian Motion and the Langevin Equation](./45-1.md)

<ul>
<li>

[45.1.1 Definition of the Wiener Process and the Minimal Notion of a Stochastic Integral](./45-1.md#subsec-45-1-1)

</li>
<li>

[45.1.2 Deriving the Fokker–Planck Equation from the Langevin Equation](./45-1.md#subsec-45-1-2)

</li>
<li>

[45.1.3 The Fluctuation–Dissipation Relation and What It Means](./45-1.md#subsec-45-1-3)

</li>
<li>

[45.1.4 The Closed-Form Stationary Distribution of the Ornstein–Uhlenbeck Process](./45-1.md#subsec-45-1-4)

</li>
<li>

[45.1.5 Simulating Langevin Trajectories and Their Convergence to the Stationary Distribution](./45-1.md#subsec-45-1-5)

</li>
<li>

[45.1.6 Two Interpretations That Part Ways under State-Dependent Noise](./45-1.md#subsec-45-1-6)

</li>
<li>

[45.1.7 Two Chapters That Use the Same Tool for Different Purposes](./45-1.md#subsec-45-1-7)

</li>
</ul>
</li>
<li>

[45.2 Reading SGD as a Stochastic Differential Equation](./45-2.md)

<ul>
<li>

[45.2.1 The Covariance of Minibatch Gradient Noise and the Derivation of the Approximation](./45-2.md#subsec-45-2-1)

</li>
<li>

[45.2.2 Three Conditions for the Approximation to Be Valid](./45-2.md#subsec-45-2-2)

</li>
<li>

[45.2.3 The Stationary Distribution Produced by Anisotropic Noise, and Why It Is Not Gibbs](./45-2.md#subsec-45-2-3)

</li>
<li>

[45.2.4 The Closed-Form Stationary Distribution for a Quadratic Loss](./45-2.md#subsec-45-2-4)

</li>
<li>

[45.2.5 Comparing Actual Trajectories with Simulated Statistics](./45-2.md#subsec-45-2-5)

</li>
<li>

[45.2.6 Heavy-Tailed Noise Changes the Scaling of Escape Times](./45-2.md#subsec-45-2-6)

</li>
<li>

[45.2.7 The Approximation Breaks at Large Learning Rates](./45-2.md#subsec-45-2-7)

</li>
</ul>
</li>
<li>

[45.3 The Stationary Distribution and the Temperature Correspondence for Learning Rate and Batch Size](./45-3.md)

<ul>
<li>

[45.3.1 Deriving the Effective Temperature, with Notation Aligned to Earlier Chapters](./45-3.md#subsec-45-3-1)

</li>
<li>

[45.3.2 The Condition for an Exponential Form, and the Fact That It Does Not Hold](./45-3.md#subsec-45-3-2)

</li>
<li>

[45.3.3 Arrhenius Escape Times and the Theoretical Basis of Annealing Schedules](./45-3.md#subsec-45-3-3)

</li>
<li>

[45.3.4 Computing the Temperature Dependence of Escape Times in a Double Well](./45-3.md#subsec-45-3-4)

</li>
<li>

[45.3.5 Measuring the Frequency of Transitions between Valleys as a Function of Temperature](./45-3.md#subsec-45-3-5)

</li>
<li>

[45.3.6 The Imprecision of Unqualified Statements about “the Temperature of SGD”](./45-3.md#subsec-45-3-6)

</li>
<li>

[45.3.7 Nonequilibrium Steady States with Nonzero Probability Current](./45-3.md#subsec-45-3-7)

</li>
</ul>
</li>
<li>

[45.4 Criticality and Power Laws — How Much Is Real?](./45-4.md)

<ul>
<li>

[45.4.1 The Correct Procedure for Power-Law Fitting, Presented as an Algorithm](./45-4.md#subsec-45-4-1)

</li>
<li>

[45.4.2 A Counterexample Showing Why a Straight Line on a Log–Log Plot Is Not Evidence](./45-4.md#subsec-45-4-2)

</li>
<li>

[45.4.3 Criteria for Verifying Claims of Self-Organized Criticality](./45-4.md#subsec-45-4-3)

</li>
<li>

[45.4.4 Trying to Discover a Power Law in Lognormal Samples](./45-4.md#subsec-45-4-4)

</li>
<li>

[45.4.5 Fitting Several Distributions and Rejecting by Test](./45-4.md#subsec-45-4-5)

</li>
<li>

[45.4.6 A Common Verification Tool for Every Place That Claims a Power Law](./45-4.md#subsec-45-4-6)

</li>
<li>

[45.4.7 Separating the Accuracy of a Description from the Importance of a Phenomenon](./45-4.md#subsec-45-4-7)

</li>
<li>

[45.4.8 A Large-Scale Re-examination of Scale-Free Network Claims](./45-4.md#subsec-45-4-8)

</li>
</ul>
</li>
<li>

[45.5 The Renormalization Group and Deep Learning — How Much Is Metaphor?](./45-5.md)

<ul>
<li>

[45.5.1 Precise Definitions of Coarse-Graining and Rescaling, Flows and Fixed Points](./45-5.md#subsec-45-5-1)

</li>
<li>

[45.5.2 Translating the Claim That Layers Are Coarse-Graining Steps into Testable Propositions](./45-5.md#subsec-45-5-2)

</li>
<li>

[45.5.3 A List of What the Correspondence Requires, Checked Item by Item](./45-5.md#subsec-45-5-3)

</li>
<li>

[45.5.4 Cases Where an Exact Correspondence Has Been Established, and Their Narrow Scope](./45-5.md#subsec-45-5-4)

</li>
<li>

[45.5.5 Carrying Out the Actual Transformation by Hand in the One-Dimensional Ising Model](./45-5.md#subsec-45-5-5)

</li>
<li>

[45.5.6 Contrasting the Correlation Structure of Layerwise Representations with the Coarse-Graining Hypothesis](./45-5.md#subsec-45-5-6)

</li>
<li>

[45.5.7 Widely Cited, but Mostly Metaphor](./45-5.md#subsec-45-5-7)

</li>
<li>

[45.5.8 Promoting the Handling of Attractive Analogies to a Methodology of This Book](./45-5.md#subsec-45-5-8)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[coarse-graining](./45-5.md#idx-14)

</li>
<li>

[fluctuation–dissipation relation](./45-1.md#idx-3)

</li>
<li>

[Fokker–Planck equation](./45-1.md#idx-2)

</li>
<li>

[heavy-tailed noise](./45-2.md#idx-9)

</li>
<li>

[Itô interpretation](./45-1.md#idx-4)

</li>
<li>

[Kramers escape time](./45-3.md#idx-10)

</li>
<li>

[Lyapunov equation](./45-2.md#idx-8)

</li>
<li>

[noise-induced drift](./45-1.md#idx-6)

</li>
<li>

[nonequilibrium steady state](./45-3.md#idx-11)

</li>
<li>

[renormalization group transformation](./45-5.md#idx-13)

</li>
<li>

[self-organized criticality](./45-4.md#idx-12)

</li>
<li>

[stochastic differential equation](./45-2.md#idx-7)

</li>
<li>

[Stratonovich interpretation](./45-1.md#idx-5)

</li>
<li>

[Wiener process](./45-1.md#idx-1)

</li>
</ul>

</div>
