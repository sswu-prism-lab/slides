---
title: "Chapter 23 The Geometry of Representations"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 23</span> The Geometry of Representations {#top}

<span class="dl-lettrine">V</span>iew representations as a point cloud, and there is something to ask: <strong>what shape is that cloud?</strong> If [Chapter 19](../ch19/index.md) dealt with the tools for extracting information from representations, [Chapter 20](../ch20/index.md) with distances on them, and Chapters&nbsp;[21](../ch21/index.md) and&nbsp;[22](../ch22/index.md) with methods for making them, this chapter deals with tools that measure the <em>form</em> of the representations once they are made.

This chapter has one character that sets it apart from the others: some of the phenomena it treats <strong>have surprisingly precise theoretical predictions.</strong> In the last layer of supervised classification, the arrangement formed by the class means converges to a specific structure called the simplex equiangular tight frame; the pairwise cosine of that arrangement is exactly $-1/(K-1)$; and for the structure to exist, $K\leq d+1$ must hold. Predictions of this kind are rare in deep learning.

But the same chapter also covers tools of the opposite character. Three estimators of intrinsic dimension give different answers ([Section 23.4](./23-4.md)), topological metrics change with the subsample size ([Section 23.5](./23-5.md)), and the manifold hypothesis is widely cited but has never been rigorously verified ([Section 23.6](./23-6.md)). <strong>The first half of this chapter is where the theory is strong; the second half is where the tools are weak.</strong> Reading the two characters apart is the biggest gain to take from this chapter.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[23.1 Neural Collapse NC1–NC4](./23-1.md)

<ul>
<li>

[23.1.1 Precise Definitions of the Four Properties](./23-1.md#subsec-23-1-1)

</li>
<li>

[23.1.2 The Optimal Solution in the Unconstrained Features Model (Layer-Peeled Model)](./23-1.md#subsec-23-1-2)

</li>
<li>

[23.1.3 Constructing the ETF Structure Directly for Three Classes in Two Dimensions](./23-1.md#subsec-23-1-3)

</li>
<li>

[23.1.4 Tracking the Four Metrics Late in Training](./23-1.md#subsec-23-1-4)

</li>
<li>

[23.1.5 Do Not Cite It without the Conditions](./23-1.md#subsec-23-1-5)

</li>
<li>

[23.1.6 The Simplification Called the Layer-Peeled Model](./23-1.md#subsec-23-1-6)

</li>
</ul>
</li>
<li>

[23.2 The Simplex Equiangular Tight Frame](./23-2.md)

<ul>
<li>

[23.2.1 The Definition of the ETF and the Condition for Its Existence](./23-2.md#subsec-23-2-1)

</li>
<li>

[23.2.2 Deriving That the Pairwise Cosine Is $-1/(K-1)$](./23-2.md#subsec-23-2-2)

</li>
<li>

[23.2.3 What Happens When $K>d+1$](./23-2.md#subsec-23-2-3)

</li>
<li>

[23.2.4 An Explicit Construction for $K=3$, $d=2$](./23-2.md#subsec-23-2-4)

</li>
<li>

[23.2.5 Measuring Closeness to the ETF While Varying the Number of Classes and the Feature Dimension](./23-2.md#subsec-23-2-5)

</li>
<li>

[23.2.6 Implications When the Number of Classes Exceeds the Feature Dimension](./23-2.md#subsec-23-2-6)

</li>
<li>

[23.2.7 The Structure of the Optimal Solution and Its Reachability](./23-2.md#subsec-23-2-7)

</li>
</ul>
</li>
<li>

[23.3 Is Collapse Good or Bad?](./23-3.md)

<ul>
<li>

[23.3.1 What Collapse Discards Is Within-Class Structure](./23-3.md#subsec-23-3-1)

</li>
<li>

[23.3.2 Minority Collapse on Imbalanced Data](./23-3.md#subsec-23-3-2)

</li>
<li>

[23.3.3 Why Intermediate-Layer Representations Are Better for Transfer](./23-3.md#subsec-23-3-3)

</li>
<li>

[23.3.4 The Effect of Label Smoothing on Collapse](./23-3.md#subsec-23-3-4)

</li>
<li>

[23.3.5 Plotting Layerwise Transfer Performance Together with the NC Metrics](./23-3.md#subsec-23-3-5)

</li>
<li>

[23.3.6 Having Converged and Being a Good Representation Are Different](./23-3.md#subsec-23-3-6)

</li>
<li>

[23.3.7 When Mitigating Collapse Becomes the Goal](./23-3.md#subsec-23-3-7)

</li>
</ul>
</li>
<li>

[23.4 Estimating Intrinsic Dimension](./23-4.md)

<ul>
<li>

[23.4.1 The Definitions and Assumptions of the Three Estimators](./23-4.md#subsec-23-4-1)

</li>
<li>

[23.4.2 Each Estimator Measures Something Different](./23-4.md#subsec-23-4-2)

</li>
<li>

[23.4.3 Checking on Known Manifolds](./23-4.md#subsec-23-4-3)

</li>
<li>

[23.4.4 Layerwise Curves of Intrinsic Dimension](./23-4.md#subsec-23-4-4)

</li>
<li>

[23.4.5 Do Not Report Absolute Values](./23-4.md#subsec-23-4-5)

</li>
<li>

[23.4.6 Underestimation with Finite Samples](./23-4.md#subsec-23-4-6)

</li>
</ul>
</li>
<li>

[23.5 Seeing Representations through Topology](./23-5.md)

<ul>
<li>

[23.5.1 Simplicial Complexes, Filtrations, and Persistence Diagrams](./23-5.md#subsec-23-5-1)

</li>
<li>

[23.5.2 The Stability Theorem](./23-5.md#subsec-23-5-2)

</li>
<li>

[23.5.3 One-Dimensional Homology of a Circular Arrangement](./23-5.md#subsec-23-5-3)

</li>
<li>

[23.5.4 Computing Layerwise Persistence Diagrams](./23-5.md#subsec-23-5-4)

</li>
<li>

[23.5.5 Subsampling Changes the Result](./23-5.md#subsec-23-5-5)

</li>
<li>

[23.5.6 The Link between Topological Metrics and Performance Is Still Weak](./23-5.md#subsec-23-5-6)

</li>
</ul>
</li>
<li>

[23.6 How Should the Manifold Hypothesis Be Verified?](./23-6.md)

<ul>
<li>

[23.6.1 The Precise Statement and the Difference between the Two Versions](./23-6.md#subsec-23-6-1)

</li>
<li>

[23.6.2 Attempts at Verification](./23-6.md#subsec-23-6-2)

</li>
<li>

[23.6.3 Writing the Refutation Conditions Explicitly](./23-6.md#subsec-23-6-3)

</li>
<li>

[23.6.4 Translating the Two Statements into Verifiable Propositions](./23-6.md#subsec-23-6-4)

</li>
<li>

[23.6.5 Computing the Same Metrics on Real and Random Data](./23-6.md#subsec-23-6-5)

</li>
<li>

[23.6.6 Widely Cited but Never Rigorously Verified](./23-6.md#subsec-23-6-6)

</li>
<li>

[23.6.7 Successful Applications Are Not Evidence for the Premise](./23-6.md#subsec-23-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[equiangular tight frame](./23-2.md#idx-3)

</li>
<li>

[manifold hypothesis](./23-6.md#idx-4)

</li>
<li>

[neural collapse](./23-1.md#idx-1)

</li>
<li>

[simplex ETF](./23-2.md#idx-2)

</li>
</ul>

</div>
