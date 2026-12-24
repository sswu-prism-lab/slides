---
title: "Chapter 18 Symmetry and Equivariant Neural Networks"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 18</span> Symmetry and Equivariant Neural Networks {#top}

<span class="dl-lettrine">I</span>f data have regularities, those regularities can be absorbed into architecture. Convolution handled translation ([Chapter 11](../ch11/index.md)), recurrence and state handled time shift (Chapters&nbsp;[12](../ch12/index.md) and&nbsp;[14](../ch14/index.md)), attention and graph networks handled permutation (Chapters&nbsp;[13](../ch13/index.md) and&nbsp;[15](../ch15/index.md)), and coordinate networks handled the geometry of continuous space ([Chapter 16](../ch16/index.md)), and each time the starting point of design was what the ‘transformations to be treated the same’ were. This last chapter brings out the common grammar of all those stories. <strong>The set of transformations to be treated the same is a group, that an architecture respects those transformations is equivariance, and the form of equivariant layers is determined by group representation theory.</strong> The work of this chapter is to show that the facts we proved separately chapter by chapter (the translation equivariance of convolution, the permutation invariance of aggregation, the rotation structure of RoPE) were special cases of one family of theorems.

The organization climbs from tools to design. [Section 18.1](./18-1.md) sets up the minimal language of groups, actions, and orbits, and [Section 18.2](./18-2.md) distinguishes invariance from equivariance and argues for the design principle ‘layers equivariant, readout invariant.’ [Section 18.3](./18-3.md) sees, in the smallest complete case (sets), the universal representation theorem and the complete classification of equivariant layers <em>down to the proofs</em>, and [Section 18.4](./18-4.md) treats two general-purpose means that work for any group (group averaging and group convolution). Once [Section 18.5](./18-5.md) supplies the minimal knowledge of group representation theory (irreducible representations), a confluence occurs in which the RoPE of [Chapter 13](../ch13/index.md) turns out to have been an irreducible representation of the rotation group itself; [Section 18.6](./18-6.md) and [Section 18.7](./18-7.md) treat the implementation of continuous symmetries like rotations and rigid motions and its approximation error, and the unified map of [Section 18.8](./18-8.md) (five geometric principles) closes the whole of Part&nbsp;3.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[18.1 Groups, Actions, Orbits, and Stabilizers](./18-1.md)

<ul>
<li>

[18.1.1 The Definition of a Group and the List of Groups Used in This Book](./18-1.md#subsec-18-1-1)

</li>
<li>

[18.1.2 Orbits and Stabilizers, and the Orbit–Stabilizer Theorem](./18-1.md#subsec-18-1-2)

</li>
<li>

[18.1.3 Distinguishing Actions from Representations](./18-1.md#subsec-18-1-3)

</li>
<li>

[18.1.4 Listing Orbits and Stabilizers in the Symmetry Group of the Square](./18-1.md#subsec-18-1-4)

</li>
<li>

[18.1.5 Numerically Verifying the Group Axioms](./18-1.md#subsec-18-1-5)

</li>
<li>

[18.1.6 Distinguishing the Symmetries of Data from the Symmetries of Tasks](./18-1.md#subsec-18-1-6)

</li>
<li>

[18.1.7 The Implementational Difference between Discrete and Continuous Groups](./18-1.md#subsec-18-1-7)

</li>
<li>

[18.1.8 Counting Orbits and Stabilizers in the Symmetry Group of the Regular Hexagon](./18-1.md#subsec-18-1-8)

</li>
</ul>
</li>
<li>

[18.2 Not Confusing Invariance with Equivariance](./18-2.md)

<ul>
<li>

[18.2.1 The Two Definitions and the Action on the Output Space](./18-2.md#subsec-18-2-1)

</li>
<li>

[18.2.2 Stacking Equivariant Layers and Reading Out Invariantly at the End](./18-2.md#subsec-18-2-2)

</li>
<li>

[18.2.3 Tasks That Need Positional and Orientational Information](./18-2.md#subsec-18-2-3)

</li>
<li>

[18.2.4 Setting Up the Same Task with an Invariant Design and an Equivariant Design](./18-2.md#subsec-18-2-4)

</li>
<li>

[18.2.5 A Unit Test That Verifies Equivariance Numerically](./18-2.md#subsec-18-2-5)

</li>
<li>

[18.2.6 The Problem of the Two Terms Being Mixed Up in the Literature](./18-2.md#subsec-18-2-6)

</li>
<li>

[18.2.7 Distinguishing Approximate from Exact Equivariance in Notation](./18-2.md#subsec-18-2-7)

</li>
</ul>
</li>
<li>

[18.3 Neural Networks on Sets and Permutation-Invariant Universal Representation](./18-3.md)

<ul>
<li>

[18.3.1 The Representation Theorem for Permutation-Invariant Functions and Its Proof](./18-3.md#subsec-18-3-1)

</li>
<li>

[18.3.2 The Complete Classification of Permutation-Equivariant Linear Layers](./18-3.md#subsec-18-3-2)

</li>
<li>

[18.3.3 Set Transformers and Attention-Based Aggregation](./18-3.md#subsec-18-3-3)

</li>
<li>

[18.3.4 Checking the Number of Free Parameters Directly on a Small Set](./18-3.md#subsec-18-3-4)

</li>
<li>

[18.3.5 Experimentally Separating the Differences in Expressive Power among Aggregation Functions](./18-3.md#subsec-18-3-5)

</li>
<li>

[18.3.6 The Width the Constructive Proof Requires](./18-3.md#subsec-18-3-6)

</li>
<li>

[18.3.7 The Familiar Trap of Universal Representation](./18-3.md#subsec-18-3-7)

</li>
<li>

[18.3.8 Hand Calculations of Multiset Encodings and the Degrees of Freedom of Equivariant Linear Layers](./18-3.md#subsec-18-3-8)

</li>
</ul>
</li>
<li>

[18.4 Group Averaging and Pooling](./18-4.md)

<ul>
<li>

[18.4.1 How Group Averaging Produces Invariance, and the Condition for Preserving Expressive Power](./18-4.md#subsec-18-4-1)

</li>
<li>

[18.4.2 Convolution on Functions on the Group, and Its Reduction to Ordinary Convolution](./18-4.md#subsec-18-4-2)

</li>
<li>

[18.4.3 Cost Reduction by Frame Averaging and Canonicalization](./18-4.md#subsec-18-4-3)

</li>
<li>

[18.4.4 Computing the Group Average over Four Rotations](./18-4.md#subsec-18-4-4)

</li>
<li>

[18.4.5 A Three-Way Comparison of Group Averaging, Group Convolution, and Data Augmentation](./18-4.md#subsec-18-4-5)

</li>
<li>

[18.4.6 Computational Cost Proportional to the Size of the Group](./18-4.md#subsec-18-4-6)

</li>
<li>

[18.4.7 Approximate Equivariance That Breaks Out of Distribution](./18-4.md#subsec-18-4-7)

</li>
<li>

[18.4.8 The Group Average of a Quadratic and the Cost Ledger of the Three Routes](./18-4.md#subsec-18-4-8)

</li>
</ul>
</li>
<li>

[18.5 The Minimal Knowledge of Group Representation Theory](./18-5.md)

<ul>
<li>

[18.5.1 Group Representations, Irreducible Representations, and Schur’s Lemma](./18-5.md#subsec-18-5-1)

</li>
<li>

[18.5.2 The Irreducible Representations of the Planar Rotation Group and the True Identity of Rotary Position Embedding](./18-5.md#subsec-18-5-2)

</li>
<li>

[18.5.3 The Irreducible Representations of the Spatial Rotation Group and Spherical Harmonics](./18-5.md#subsec-18-5-3)

</li>
<li>

[18.5.4 Tensor-Product Decomposition and the Constraints on Equivariant Linear Maps](./18-5.md#subsec-18-5-4)

</li>
<li>

[18.5.5 How Representations of Each Frequency Respond to Rotation](./18-5.md#subsec-18-5-5)

</li>
<li>

[18.5.6 Visualizing Spherical Harmonics and Verifying Their Transformations](./18-5.md#subsec-18-5-6)

</li>
<li>

[18.5.7 Declaring the Scope of This Section](./18-5.md#subsec-18-5-7)

</li>
<li>

[18.5.8 The Expressive Power and Cost Determined by Degree Truncation](./18-5.md#subsec-18-5-8)

</li>
<li>

[18.5.9 Computing Per-Frequency Invariants and the Cost of Degree Truncation](./18-5.md#subsec-18-5-9)

</li>
</ul>
</li>
<li>

[18.6 Steerable CNNs and Spherical CNNs](./18-6.md)

<ul>
<li>

[18.6.1 Filters Expanded in a Basis of Irreducible Representations, and Linear Transformations of Their Coefficients](./18-6.md#subsec-18-6-1)

</li>
<li>

[18.6.2 Convolution on the Sphere and Its Computational Complexity](./18-6.md#subsec-18-6-2)

</li>
<li>

[18.6.3 Why Rotation Equivariance on a Grid Can Only Be Approximate](./18-6.md#subsec-18-6-3)

</li>
<li>

[18.6.4 Counting Filter Degrees of Freedom under Degree Truncation](./18-6.md#subsec-18-6-4)

</li>
<li>

[18.6.5 Comparing Equivariance Errors on Rotated Inputs](./18-6.md#subsec-18-6-5)

</li>
<li>

[18.6.6 The Value of an Inductive Bias Is a Function of the Amount of Data](./18-6.md#subsec-18-6-6)

</li>
<li>

[18.6.7 Silently Wrong Equivariant Implementations and the Need for Unit Tests](./18-6.md#subsec-18-6-7)

</li>
</ul>
</li>
<li>

[18.7 Approximation for Continuous Groups](./18-7.md)

<ul>
<li>

[18.7.1 Three Causes That Prevent Exact Equivariance](./18-7.md#subsec-18-7-1)

</li>
<li>

[18.7.2 Defining the Equivariance Error and Tracking It as a Training Metric](./18-7.md#subsec-18-7-2)

</li>
<li>

[18.7.3 Building Equivariant Networks for Point Clouds](./18-7.md#subsec-18-7-3)

</li>
<li>

[18.7.4 Finding Cases Where the Distance Matrix Alone Is Not Enough](./18-7.md#subsec-18-7-4)

</li>
<li>

[18.7.5 Equivariance Error Curves versus Rotation Angle](./18-7.md#subsec-18-7-5)

</li>
<li>

[18.7.6 Choosing Invariants Is Choosing to Discard Information](./18-7.md#subsec-18-7-6)

</li>
<li>

[18.7.7 Reporting the Error of Approximately Equivariant Models](./18-7.md#subsec-18-7-7)

</li>
</ul>
</li>
<li>

[18.8 The Unified View of Geometric Deep Learning](./18-8.md)

<ul>
<li>

[18.8.1 Matching the Five Geometric Principles to the Chapters of Part&nbsp;3](./18-8.md#subsec-18-8-1)

</li>
<li>

[18.8.2 A Recipe from Symmetry through Equivariant Layers to Invariant Readout](./18-8.md#subsec-18-8-2)

</li>
<li>

[18.8.3 What This Framework Does Not Explain](./18-8.md#subsec-18-8-3)

</li>
<li>

[18.8.4 Applying the Recipe to New Data Types](./18-8.md#subsec-18-8-4)

</li>
<li>

[18.8.5 A Retrospective Organization, Not a Predictive Theory](./18-8.md#subsec-18-8-5)

</li>
<li>

[18.8.6 The Gap between Theoretical Elegance and Practical Performance](./18-8.md#subsec-18-8-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[DeepSets](./18-3.md#idx-4)

</li>
<li>

[equivariance](./18-2.md#idx-3)

</li>
<li>

[group](./18-1.md#idx-1)

</li>
<li>

[invariance](./18-2.md#idx-2)

</li>
<li>

[Reynolds operator](./18-4.md#idx-5)

</li>
</ul>

</div>
