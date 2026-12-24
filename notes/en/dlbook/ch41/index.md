---
title: "Chapter 41 Maximum Entropy"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 41</span> Maximum Entropy {#top}

<span class="dl-lettrine">T</span>he previous chapter solved the case with a single constraint. Knowing the average energy gave the Boltzmann distribution, and the Lagrange multiplier was the inverse temperature. This chapter generalizes that computation. <strong>It does not matter what the constraints are.</strong>

What comes out as the price of the generalization is the content of this chapter. The answer is the <em>exponential family</em>. And that fact explains the whole table of loss functions in [Part 1](../index.md#part1): why squared error, cross-entropy, and the Poisson loss have the forms they do is settled here. The final justification of the sentence written in [Section 2.12](../ch02/2-12.md), “a loss is the shadow of a noise model,” is [Section 41.2](./41-2.md).

The order is as follows. We state the principle of maximum entropy and solve it with multipliers ([Section 41.1](./41-1.md)), prove that the solution is necessarily an exponential family ([Section 41.2](./41-2.md)), and show that the convex dual of the problem is maximum likelihood ([Section 41.3](./41-3.md)). The last section deals with what happens when the constraints cannot be satisfied, which is the failure most often met in practice ([Section 41.4](./41-4.md)).

Most of the correspondences in this chapter are <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>. That is because it is not that a concept from physics was applied to statistics; the two fields wrote the same convex optimization problem in different languages.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[41.1 Constraints and Lagrange Multipliers](./41-1.md)

<ul>
<li>

[41.1.1 Statement of the Principle of Maximum Entropy and Its Solution by Multipliers](./41-1.md#subsec-41-1-1)

</li>
<li>

[41.1.2 Interpreting the Multipliers and Closing the Derivation of the Previous Chapter](./41-1.md#subsec-41-1-2)

</li>
<li>

[41.1.3 Attempts to Justify the Principle, and the Limits of Each](./41-1.md#subsec-41-1-3)

</li>
<li>

[41.1.4 Deriving Maximum Entropy Distributions for Combinations of Constraints](./41-1.md#subsec-41-1-4)

</li>
<li>

[41.1.5 Computing Distributions Numerically for Several Combinations of Constraints](./41-1.md#subsec-41-1-5)

</li>
<li>

[41.1.6 Maximum Entropy’s Dependence on the Choice of Base Measure](./41-1.md#subsec-41-1-6)

</li>
<li>

[41.1.7 The Prior Knowledge That Enters the Choice of Constraints](./41-1.md#subsec-41-1-7)

</li>
</ul>
</li>
<li>

[41.2 The Inevitability of the Exponential Family](./41-2.md)

<ul>
<li>

[41.2.1 Proof That the Maximum Entropy Solution under Expectation Constraints Is an Exponential Family](./41-2.md#subsec-41-2-1)

</li>
<li>

[41.2.2 The One-to-One Correspondence between Sufficient Statistics and Constraints](./41-2.md#subsec-41-2-2)

</li>
<li>

[41.2.3 The Final Justification of the Table of Loss Functions](./41-2.md#subsec-41-2-3)

</li>
<li>

[41.2.4 A Table of the Distributions Obtained for Each Constraint](./41-2.md#subsec-41-2-4)

</li>
<li>

[41.2.5 When a Distribution Outside the Exponential Family Is Needed](./41-2.md#subsec-41-2-5)

</li>
<li>

[41.2.6 Natural Constraints Are Themselves Prior Knowledge](./41-2.md#subsec-41-2-6)

</li>
</ul>
</li>
<li>

[41.3 The Duality of Maximum Entropy and Maximum Likelihood](./41-3.md)

<ul>
<li>

[41.3.1 Proof That the Convex Dual of the Maximum Entropy Problem Is Maximum Likelihood in the Exponential Family](./41-3.md#subsec-41-3-1)

</li>
<li>

[41.3.2 The Identity of Multiplier Estimation and Parameter Estimation](./41-3.md#subsec-41-3-2)

</li>
<li>

[41.3.3 Convexity and the Uniqueness of the Solution](./41-3.md#subsec-41-3-3)

</li>
<li>

[41.3.4 Checking the Duality Directly on a Discrete Distribution](./41-3.md#subsec-41-3-4)

</li>
<li>

[41.3.5 Confirming That the Two Optimizations Reach the Same Solution](./41-3.md#subsec-41-3-5)

</li>
<li>

[41.3.6 Duality Holds Only When the Constraints Are Feasible](./41-3.md#subsec-41-3-6)

</li>
<li>

[41.3.7 The Difference in Computational Cost between the Two Forms, and the Practical Choice](./41-3.md#subsec-41-3-7)

</li>
</ul>
</li>
<li>

[41.4 When Imposed Constraints Cannot Be Satisfied](./41-4.md)

<ul>
<li>

[41.4.1 Infeasible Constraints and the Divergence of the Optimization](./41-4.md#subsec-41-4-1)

</li>
<li>

[41.4.2 Relaxation When the Empirical Distribution Lies Outside the Model Family](./41-4.md#subsec-41-4-2)

</li>
<li>

[41.4.3 The Danger of Matching Constraints Exactly with Finite Samples](./41-4.md#subsec-41-4-3)

</li>
<li>

[41.4.4 Constructing Contradictory Pairs of Constraints Directly](./41-4.md#subsec-41-4-4)

</li>
<li>

[41.4.5 Constraint Satisfaction Becomes Unstable as the Number of Samples Shrinks](./41-4.md#subsec-41-4-5)

</li>
<li>

[41.4.6 Relaxing with Inequalities and Penalties in Practice](./41-4.md#subsec-41-4-6)

</li>
<li>

[41.4.7 Not Misdiagnosing a Problem of Problem Setup as a Convergence Failure](./41-4.md#subsec-41-4-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[base measure](./41-1.md#idx-6)

</li>
<li>

[feasible set](./41-4.md#idx-8)

</li>
<li>

[Lagrange dual problem](./41-3.md#idx-7)

</li>
<li>

[Lagrange multiplier](./41-1.md#idx-3)

</li>
<li>

[maximum entropy distribution](./41-1.md#idx-2)

</li>
<li>

[multiplier penalty](./41-4.md#idx-9)

</li>
<li>

[principle of indifference](./41-1.md#idx-4)

</li>
<li>

[principle of maximum entropy](./41-1.md#idx-1)

</li>
<li>

[Sanov’s theorem](./41-1.md#idx-5)

</li>
</ul>

</div>
