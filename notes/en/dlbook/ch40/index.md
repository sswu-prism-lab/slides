---
title: "Chapter 40 Ensembles and Free Energy"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 40</span> Ensembles and Free Energy {#top}

<span class="dl-lettrine">P</span>hysics used almost every word that deep learning uses before deep learning did: energy, temperature, state, entropy, phase transition, landscape. It is not by chance that the words are the same. Some of them are literally the same mathematics, some can be derived once assumptions are added, and some merely look alike.

[Part 7](../index.md#part7) has one discipline: <strong>every correspondence gets a grade.</strong> <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span> marks what is mathematically the same, <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> what is derived under stated assumptions, and <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span> what is alike in form but unverified. A sentence written without a grade cannot appear in this part. Without this discipline, the language of physics turns into metaphor that sounds like explanation, and metaphor cannot be tested.

This chapter builds the dictionary of that language. The order is as follows. We derive the Boltzmann distribution and the partition function from maximum entropy ([Section 40.1](./40-1.md)) and see how temperature changes the distribution ([Section 40.2](./40-2.md)). We then define the free energy and confirm that its variational principle is the same thing as the ELBO ([Section 40.3](./40-3.md)), and derive the most valuable correspondence in this part, between the free energy and the Bayesian evidence ([Section 40.4](./40-4.md)). The last section settles how far it is legitimate to read a loss landscape as an energy landscape ([Section 40.5](./40-5.md)).

<div class="dl-box dl-dlconvention">
<div class="dl-box-title">Convention</div>

This part assumes a reader with no background in physics. All that is needed is conditional expectation and the law of large numbers, Gaussian integrals ([Section F.1](../apx-f/f-1.md)), eigendecomposition ([Appendix A](../apx-a/index.md)), and Lagrange multipliers and the Laplace approximation ([Appendix C](../apx-c/index.md)). <strong>No knowledge of physics is required; every concept needed is defined within this part.</strong> For units, we set the Boltzmann constant to $1$, so that temperature and energy are measured in the same units.

</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[40.1 The Boltzmann Distribution and the Partition Function](./40-1.md)

<ul>
<li>

[40.1.1 The Canonical Ensemble Derived from Maximum Entropy under an Energy Constraint](./40-1.md#subsec-40-1-1)

</li>
<li>

[40.1.2 The Partition Function and the Observables Its Derivatives Give](./40-1.md#subsec-40-1-2)

</li>
<li>

[40.1.3 Declaring the Correspondence Table for Deep Learning, with the Temperature Left Undetermined](./40-1.md#subsec-40-1-3)

</li>
<li>

[40.1.4 Computing the Partition Function and the Mean Energy by Hand for a Two-State System](./40-1.md#subsec-40-1-4)

</li>
<li>

[40.1.5 Visualizing How the Boltzmann Distribution Changes with Temperature](./40-1.md#subsec-40-1-5)

</li>
<li>

[40.1.6 The Asymmetry That Temperature Is Not Given from Outside](./40-1.md#subsec-40-1-6)

</li>
<li>

[40.1.7 Computing the Partition Function Is the Same Problem as in Energy-Based Models](./40-1.md#subsec-40-1-7)

</li>
</ul>
</li>
<li>

[40.2 How Temperature Changes the Distribution](./40-2.md)

<ul>
<li>

[40.2.1 The Two Limits, the Change in Between, and the Identity with the Softmax Temperature](./40-2.md#subsec-40-2-1)

</li>
<li>

[40.2.2 The Definition of the Heat Capacity, and Detecting Phase Transitions from Energy Fluctuations](./40-2.md#subsec-40-2-2)

</li>
<li>

[40.2.3 Computing Occupation Probabilities as a Function of Temperature in a Double Well](./40-2.md#subsec-40-2-3)

</li>
<li>

[40.2.4 Concentration as the Temperature Is Lowered, and the Principle of Annealing](./40-2.md#subsec-40-2-4)

</li>
<li>

[40.2.5 Sampling Becomes Hard at Low Temperature](./40-2.md#subsec-40-2-5)

</li>
<li>

[40.2.6 A Unified Notation for the Temperatures Used in Several Places, and a Comparison Table](./40-2.md#subsec-40-2-6)

</li>
</ul>
</li>
<li>

[40.3 Free Energy $=$ Energy $-$ Temperature$\cdot$Entropy](./40-3.md)

<ul>
<li>

[40.3.1 The Definition of the Free Energy and Its Decomposition into Two Terms](./40-3.md#subsec-40-3-1)

</li>
<li>

[40.3.2 The Variational Principle and the ELBO as the Same Thing](./40-3.md#subsec-40-3-2)

</li>
<li>

[40.3.3 The Mechanism by Which the Entropy Term Favors Wide Valleys](./40-3.md#subsec-40-3-3)

</li>
<li>

[40.3.4 The Temperature Condition under Which the Wider of Two Wells Is Selected](./40-3.md#subsec-40-3-4)

</li>
<li>

[40.3.5 Comparing the Minima of the Free Energy Landscape and the Energy Landscape](./40-3.md#subsec-40-3-5)

</li>
<li>

[40.3.6 Distinguishing Properties of the Ensemble from Properties of a Single Training Trajectory](./40-3.md#subsec-40-3-6)

</li>
<li>

[40.3.7 The Measure on Parameter Space Needed to Compute the Entropy](./40-3.md#subsec-40-3-7)

</li>
</ul>
</li>
<li>

[40.4 The Correspondence between the Free Energy and the Bayesian Evidence](./40-4.md)

<ul>
<li>

[40.4.1 Deriving the Explicit Correspondence by Taking the Posterior as a Boltzmann Distribution](./40-4.md#subsec-40-4-1)

</li>
<li>

[40.4.2 Confirming That the ELBO Is the Negative Variational Free Energy](./40-4.md#subsec-40-4-2)

</li>
<li>

[40.4.3 Quantifying Occam’s Razor with Two Terms](./40-4.md#subsec-40-4-3)

</li>
<li>

[40.4.4 Completing the Posterior Mass Argument for Flat Solutions with the Free Energy](./40-4.md#subsec-40-4-4)

</li>
<li>

[40.4.5 Computing the Evidence in Closed Form for Linear Regression, and Choosing the Degree](./40-4.md#subsec-40-4-5)

</li>
<li>

[40.4.6 Where the Evidence Peaks as Model Complexity Varies](./40-4.md#subsec-40-4-6)

</li>
<li>

[40.4.7 A Place Where the Correspondence Is Exact, Not an Analogy](./40-4.md#subsec-40-4-7)

</li>
<li>

[40.4.8 Where a Tempered Posterior Departs from Bayes’ Theorem](./40-4.md#subsec-40-4-8)

</li>
</ul>
</li>
<li>

[40.5 Reading the Loss Landscape as an Energy Landscape](./40-5.md)

<ul>
<li>

[40.5.1 Item by Item: What Corresponds and What Does Not](./40-5.md#subsec-40-5-1)

</li>
<li>

[40.5.2 A Dictionary of Landscape Descriptors and Their Counterparts in Training](./40-5.md#subsec-40-5-2)

</li>
<li>

[40.5.3 The Arrhenius Relation between Barrier Height and Escape Time](./40-5.md#subsec-40-5-3)

</li>
<li>

[40.5.4 Estimating the Escape Time in a One-Dimensional Double Well](./40-5.md#subsec-40-5-4)

</li>
<li>

[40.5.5 Visualizing the Loss Landscape and the Illusions Its Projections Create](./40-5.md#subsec-40-5-5)

</li>
<li>

[40.5.6 The High-Dimensional Structure That Two-Dimensional Projections Hide](./40-5.md#subsec-40-5-6)

</li>
<li>

[40.5.7 The Limit: The Stationary Distribution of SGD Is Not a Gibbs Distribution](./40-5.md#subsec-40-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[Arrhenius relation](./40-5.md#idx-11)

</li>
<li>

[Bayesian evidence](./40-4.md#idx-9)

</li>
<li>

[Boltzmann distribution](./40-1.md#idx-2)

</li>
<li>

[canonical ensemble](./40-1.md#idx-1)

</li>
<li>

[crossover temperature](./40-3.md#idx-8)

</li>
<li>

[Gibbs–Bogoliubov variational principle](./40-3.md#idx-6)

</li>
<li>

[heat capacity](./40-2.md#idx-3)

</li>
<li>

[Helmholtz free energy](./40-3.md#idx-5)

</li>
<li>

[Occam factor](./40-4.md#idx-10)

</li>
<li>

[simulated annealing](./40-2.md#idx-4)

</li>
<li>

[variational free energy](./40-3.md#idx-7)

</li>
</ul>

</div>
