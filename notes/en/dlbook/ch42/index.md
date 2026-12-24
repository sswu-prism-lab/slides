---
title: "Chapter 42 The Ising Model and Spin Glasses"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 42</span> The Ising Model and Spin Glasses {#top}

<span class="dl-lettrine">T</span>he previous two chapters dealt with distributions. Given an energy, the Boltzmann distribution comes out ([Chapter 40](../ch40/index.md)); given constraints, the exponential family comes out ([Chapter 41](../ch41/index.md)). Neither chapter asked <em>which</em> energy.

This chapter fixes one energy, the simplest form, in which discrete variables interact in pairs. From that one energy, several chapters of this book reappear: the Boltzmann machine, the Hopfield network, combinatorial optimization, and, surprisingly, softmax attention all derive from here.

This is the longest chapter in Part&nbsp;7, and for good reason. The <strong>first quantitative result</strong> that statistical physics gave to learning theory is here ([Section 42.5](./42-5.md)); the <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span> correspondence cited most often in this part is here ([Section 42.4](./42-4.md)); and a <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span> correspondence that is one of the five computations of this part is here as well ([Section 42.6](./42-6.md)). <strong>Having all three grades in one chapter makes this chapter the training ground of Part&nbsp;7.</strong>

The order is as follows. We define the model and prove that the dimension decides the phase transition ([Section 42.1](./42-1.md)). We set up the quantities near the critical point and the procedure for extracting them from finite computations ([Section 42.2](./42-2.md)). We solve the inverse problem of recovering the couplings from observed correlations and confirm that it is the same thing as training an energy-based model ([Section 42.3](./42-3.md)). We see how the landscape changes when the couplings are made random, and dissect, one by one, the attempts to carry that picture over to deep learning ([Section 42.4](./42-4.md)). We introduce Gardner’s computation, which measures storage capacity as a volume ([Section 42.5](./42-5.md)), and the last two sections deal with the Hopfield network and its modern descendants ([Section 42.6](./42-6.md), [Section 42.7](./42-7.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[42.1 The Ising Model and Phase Transitions](./42-1.md)

<ul>
<li>

[42.1.1 Definition of the Model and the One-Dimensional Transfer Matrix](./42-1.md#subsec-42-1-1)

</li>
<li>

[42.1.2 The Two-Dimensional Onsager Solution and the Critical Temperature](./42-1.md#subsec-42-1-2)

</li>
<li>

[42.1.3 Why This Model Matters for Machine Learning](./42-1.md#subsec-42-1-3)

</li>
<li>

[42.1.4 Exercise: Computing the One-Dimensional Transfer Matrix by Hand](./42-1.md#subsec-42-1-4)

</li>
<li>

[42.1.5 Simulating the Two-Dimensional Ising Model to Observe the Critical Temperature](./42-1.md#subsec-42-1-5)

</li>
<li>

[42.1.6 Dimension Decides Whether a Phase Transition Exists](./42-1.md#subsec-42-1-6)

</li>
<li>

[42.1.7 Phase Transitions Are Not Sharp in Finite-Size Simulations](./42-1.md#subsec-42-1-7)

</li>
</ul>
</li>
<li>

[42.2 Critical Temperature and Critical Exponents](./42-2.md)

<ul>
<li>

[42.2.1 Order Parameter, Susceptibility, and Correlation Length](./42-2.md#subsec-42-2-1)

</li>
<li>

[42.2.2 Universality](./42-2.md#subsec-42-2-2)

</li>
<li>

[42.2.3 Finite-Size Scaling and Critical Slowing Down](./42-2.md#subsec-42-2-3)

</li>
<li>

[42.2.4 Exercise: Deriving the Mean-Field Exponents from the Self-Consistency Equation](./42-2.md#subsec-42-2-4)

</li>
<li>

[42.2.5 Estimating Critical Exponents While Varying the Lattice Size](./42-2.md#subsec-42-2-5)

</li>
<li>

[42.2.6 There Are Virtually No Established Universality Classes in Deep Learning](./42-2.md#subsec-42-2-6)

</li>
<li>

[42.2.7 Fits of Power-Law Exponents Are Sensitive to the Choice of Window](./42-2.md#subsec-42-2-7)

</li>
</ul>
</li>
<li>

[42.3 The Inverse Ising Problem and Boltzmann Learning](./42-3.md)

<ul>
<li>

[42.3.1 Formulating the Inverse Problem and Its Gradient](./42-3.md#subsec-42-3-1)

</li>
<li>

[42.3.2 This Is the Same Structure as Training an Energy-Based Model](./42-3.md#subsec-42-3-2)

</li>
<li>

[42.3.3 Methods for Approximating the Negative Phase](./42-3.md#subsec-42-3-3)

</li>
<li>

[42.3.4 Exercise: Solving the Inverse Problem in Closed Form for a Two-Spin System](./42-3.md#subsec-42-3-4)

</li>
<li>

[42.3.5 Training a Boltzmann Machine to Recover the Coupling Constants](./42-3.md#subsec-42-3-5)

</li>
<li>

[42.3.6 Computing the Negative Phase Is Expensive](./42-3.md#subsec-42-3-6)

</li>
<li>

[42.3.7 The Historical Significance and Current Standing of RBMs](./42-3.md#subsec-42-3-7)

</li>
</ul>
</li>
<li>

[42.4 Spin Glasses and Multi-Valley Landscapes](./42-4.md)

<ul>
<li>

[42.4.1 The SK Model and Frustration](./42-4.md#subsec-42-4-1)

</li>
<li>

[42.4.2 Replica Symmetry Breaking and Ultrametric Structure](./42-4.md#subsec-42-4-2)

</li>
<li>

[42.4.3 The Claimed Correspondence with the Loss Landscape, and the Assumptions It Rests On](./42-4.md#subsec-42-4-3)

</li>
<li>

[42.4.4 Exercise: Checking Frustration Directly on a Triangular Lattice](./42-4.md#subsec-42-4-4)

</li>
<li>

[42.4.5 Measuring the Number of Local Minima and the Overlap Distribution in Random-Coupling Systems](./42-4.md#subsec-42-4-5)

</li>
<li>

[42.4.6 “The Loss Landscape Is a Spin Glass” Is Graded <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>](./42-4.md#subsec-42-4-6)

</li>
<li>

[42.4.7 Not Glossing Over the Conflict with Section 4.4.5](./42-4.md#subsec-42-4-7)

</li>
</ul>
</li>
<li>

[42.5 Gardner Capacity and the Replica Method](./42-5.md)

<ul>
<li>

[42.5.1 Formulating Storage as the Volume of the Solution Space](./42-5.md#subsec-42-5-1)

</li>
<li>

[42.5.2 The Replica Trick](./42-5.md#subsec-42-5-2)

</li>
<li>

[42.5.3 The Gardner Capacity $\alpha_c=2$](./42-5.md#subsec-42-5-3)

</li>
<li>

[42.5.4 Requiring a Margin Reduces the Capacity](./42-5.md#subsec-42-5-4)

</li>
<li>

[42.5.5 Exercise: Formulating the Storage Problem as a Volume Computation](./42-5.md#subsec-42-5-5)

</li>
<li>

[42.5.6 Measuring the Capacity at Finite $N$ and Confirming Convergence to $\alpha_c=2$](./42-5.md#subsec-42-5-6)

</li>
<li>

[42.5.7 The Replica Method Is a Nonrigorous Calculus](./42-5.md#subsec-42-5-7)

</li>
<li>

[42.5.8 The Random-Pattern Assumption Decides the Result](./42-5.md#subsec-42-5-8)

</li>
</ul>
</li>
<li>

[42.6 The Hopfield Network and Associative Memory — The Modern Hopfield Network Is Attention](./42-6.md)

<ul>
<li>

[42.6.1 Definition, Energy, and the Hebb Rule](./42-6.md#subsec-42-6-1)

</li>
<li>

[42.6.2 Asynchronous Updates Decrease the Energy Monotonically](./42-6.md#subsec-42-6-2)

</li>
<li>

[42.6.3 The Modern Hopfield Update Is Softmax Attention](./42-6.md#subsec-42-6-3)

</li>
<li>

[42.6.4 Exercise: Tracing Energy and Convergence by Hand in a Three-Pattern Hopfield Network](./42-6.md#subsec-42-6-4)

</li>
<li>

[42.6.5 Storing Patterns, Restoring Them from Noise, and Checking the Identity with Attention](./42-6.md#subsec-42-6-5)

</li>
<li>

[42.6.6 Agreement in Form Is Not Identity in Function](./42-6.md#subsec-42-6-6)

</li>
<li>

[42.6.7 Without Symmetric Couplings There Is No Energy Function](./42-6.md#subsec-42-6-7)

</li>
</ul>
</li>
<li>

[42.7 Capacity and Spurious Memories](./42-7.md)

<ul>
<li>

[42.7.1 The Capacity of the Classical Hopfield Network, $\approx0.138N$](./42-7.md#subsec-42-7-1)

</li>
<li>

[42.7.2 Spurious Memories Are Inevitable](./42-7.md#subsec-42-7-2)

</li>
<li>

[42.7.3 The Exponential Capacity of the Modern Hopfield Network and Its Price](./42-7.md#subsec-42-7-3)

</li>
<li>

[42.7.4 Exercise: Checking by Hand That a Three-Pattern Mixture State Is Stable](./42-7.md#subsec-42-7-4)

</li>
<li>

[42.7.5 Measuring Restoration Success and the Frequency of Spurious Memories as the Number of Stored Patterns Grows](./42-7.md#subsec-42-7-5)

</li>
<li>

[42.7.6 Capacity Figures Depend on Assumptions](./42-7.md#subsec-42-7-6)

</li>
<li>

[42.7.7 The Same Discussion of Capacity Recurs in Three Places](./42-7.md#subsec-42-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[Boltzmann machine learning](./42-3.md#idx-4)

</li>
<li>

[frustration](./42-4.md#idx-6)

</li>
<li>

[Gardner capacity](./42-5.md#idx-10)

</li>
<li>

[Hebb rule](./42-6.md#idx-12)

</li>
<li>

[Hopfield network](./42-6.md#idx-11)

</li>
<li>

[Ising model](./42-1.md#idx-1)

</li>
<li>

[mixture state](./42-7.md#idx-14)

</li>
<li>

[modern Hopfield network](./42-6.md#idx-13)

</li>
<li>

[Onsager solution](./42-1.md#idx-3)

</li>
<li>

[overlap distribution](./42-4.md#idx-7)

</li>
<li>

[replica symmetry breaking](./42-4.md#idx-8)

</li>
<li>

[replica trick](./42-5.md#idx-9)

</li>
<li>

[Sherrington–Kirkpatrick model](./42-4.md#idx-5)

</li>
<li>

[spurious memories](./42-7.md#idx-15)

</li>
<li>

[transfer matrix](./42-1.md#idx-2)

</li>
</ul>

</div>
