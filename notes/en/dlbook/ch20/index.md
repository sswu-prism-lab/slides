---
title: "Chapter 20 Embeddings and Distances"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 20</span> Embeddings and Distances {#top}

<span class="dl-lettrine">O</span>nce a representation has been made into a vector, one thing always follows: <strong>we measure how close two vectors are.</strong> Retrieval does so, the loss of contrastive learning does so, and the nearest-neighbor rules of clustering and classification do so. If [Chapter 19](../ch19/index.md) built tools for measuring representations, this chapter treats the floor those tools stand on, namely <em>distance itself</em>.

This chapter confirms one thing again and again: <strong>distance is not a neutral observation tool but a design decision.</strong> Whether one uses the inner product or the cosine changes the nearest-neighbor lists wholesale ([Section 20.1](./20-1.md)); whether one normalizes decides what is preserved and what is discarded ([Section 20.2](./20-2.md)); and there is a theorem that distance itself loses information as the dimension grows, but its premise does not hold well for real representations ([Section 20.3](./20-3.md)). [Section 20.4](./20-4.md) treats the phenomenon of real representations crowding into a narrow cone and the problem of mitigation techniques that fix only the metric, [Section 20.5](./20-5.md) the constraints of systems that must actually compute distances (approximate nearest neighbor search), and [Section 20.6](./20-6.md) how much a famous claim about the linear structure of embedding spaces depended on a single evaluation rule.

The last section is the <strong>fourth reproducibility case</strong> of this book. Following the internal covariate shift of [Section 8.2](../ch08/8-2.md), the confusion of architecture with recipe in [Section 11.9.5](../ch11/11-9.md#subsec-11-9-5), and the inverse-relation leakage of [Section 15.7.7](../ch15/15-7.md#subsec-15-7-7), we meet once more a case in which a seemingly trivial protocol rule produced a famous conclusion. Set the four cases side by side, and a common structure appears. The full list is in [Appendix G](../apx-g/index.md).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[20.1 The Relationship among the Inner Product, Cosine, and Euclidean Distance](./20-1.md)

<ul>
<li>

[20.1.1 The Definitions of the Three Measures and Their Monotone Equivalence under Unit Norm](./20-1.md#subsec-20-1-1)

</li>
<li>

[20.1.2 Popularity Bias When the Norm Governs the Ranking](./20-1.md#subsec-20-1-2)

</li>
<li>

[20.1.3 Comparing the Contours of the Three Measures in Two Dimensions](./20-1.md#subsec-20-1-3)

</li>
<li>

[20.1.4 Measuring the Overlap of Nearest-Neighbor Lists across Measures](./20-1.md#subsec-20-1-4)

</li>
<li>

[20.1.5 The Mistake of a Loss Measure That Disagrees with the Index Measure](./20-1.md#subsec-20-1-5)

</li>
<li>

[20.1.6 Choosing a Distance When Coordinates Are Not Independent and Homoscedastic](./20-1.md#subsec-20-1-6)

</li>
</ul>
</li>
<li>

[20.2 The Geometry That Normalization Changes](./20-2.md)

<ul>
<li>

[20.2.1 The Geometry of L2 Normalization and Properties of the Uniform Distribution on the Sphere](./20-2.md#subsec-20-2-1)

</li>
<li>

[20.2.2 The Correspondence between a Softmax with Temperature and Distributions on the Sphere](./20-2.md#subsec-20-2-2)

</li>
<li>

[20.2.3 The Effect of Normalization on Optimization](./20-2.md#subsec-20-2-3)

</li>
<li>

[20.2.4 The Relation between Geodesic and Chordal Distance](./20-2.md#subsec-20-2-4)

</li>
<li>

[20.2.5 Representation Distributions and Retrieval Performance with and without Normalization](./20-2.md#subsec-20-2-5)

</li>
<li>

[20.2.6 The Price of Discarding the Information in the Norm](./20-2.md#subsec-20-2-6)

</li>
<li>

[20.2.7 Norm-Based Detection That Becomes Impossible after Normalization](./20-2.md#subsec-20-2-7)

</li>
</ul>
</li>
<li>

[20.3 The Curse of Dimensionality and Effective Dimension](./20-3.md)

<ul>
<li>

[20.3.1 A Proof of Distance Concentration under Independent Coordinates](./20-3.md#subsec-20-3-1)

</li>
<li>

[20.3.2 The Shell Concentration of High-Dimensional Volume and the Typical Set](./20-3.md#subsec-20-3-2)

</li>
<li>

[20.3.3 The Several Definitions of Effective Dimension](./20-3.md#subsec-20-3-3)

</li>
<li>

[20.3.4 The Expected Ratio of Nearest to Farthest Distance as a Function of Dimension](./20-3.md#subsec-20-3-4)

</li>
<li>

[20.3.5 Comparing Distance Concentration in Random Data and Real Embeddings](./20-3.md#subsec-20-3-5)

</li>
<li>

[20.3.6 The Premise That Fails for Real Representations](./20-3.md#subsec-20-3-6)

</li>
<li>

[20.3.7 The Counterexample Offered by the Manifold Hypothesis](./20-3.md#subsec-20-3-7)

</li>
</ul>
</li>
<li>

[20.4 Anisotropy and Embedding Collapse](./20-4.md)

<ul>
<li>

[20.4.1 The Definition of Anisotropy and Two Ways to Measure It](./20-4.md#subsec-20-4-1)

</li>
<li>

[20.4.2 Three Causes: Frequency Bias, the Softmax Bottleneck, and the Training Objective](./20-4.md#subsec-20-4-2)

</li>
<li>

[20.4.3 Mitigation Techniques and the Assumptions Each One Makes](./20-4.md#subsec-20-4-3)

</li>
<li>

[20.4.4 Per-Axis Variance Imbalance and the Mean Cosine](./20-4.md#subsec-20-4-4)

</li>
<li>

[20.4.5 Anisotropy by Layer and by Model, and Performance before and after Whitening](./20-4.md#subsec-20-4-5)

</li>
<li>

[20.4.6 The Weak Correlation between Anisotropy and Downstream Performance](./20-4.md#subsec-20-4-6)

</li>
<li>

[20.4.7 Not Confusing Anisotropy with Neural Collapse](./20-4.md#subsec-20-4-7)

</li>
</ul>
</li>
<li>

[20.5 Approximate Nearest Neighbor Search and Vector Search](./20-5.md)

<ul>
<li>

[20.5.1 The Cost of Exact Search and a Formalization of the Recall–Latency Trade-Off](./20-5.md#subsec-20-5-1)

</li>
<li>

[20.5.2 The Principles of Four Families and Their Limits in High Dimensions](./20-5.md#subsec-20-5-2)

</li>
<li>

[20.5.3 Collision Probabilities and Recall Guarantees of Hashing Methods](./20-5.md#subsec-20-5-3)

</li>
<li>

[20.5.4 Computing the Compression Ratio and Quantization Distortion of Product Quantization](./20-5.md#subsec-20-5-4)

</li>
<li>

[20.5.5 Comparing the Recall–Throughput Curves of Three Methods](./20-5.md#subsec-20-5-5)

</li>
<li>

[20.5.6 What Approximation Error Leaves on Downstream Metrics](./20-5.md#subsec-20-5-6)

</li>
<li>

[20.5.7 Separating Index Problems from Representation Problems](./20-5.md#subsec-20-5-7)

</li>
</ul>
</li>
<li>

[20.6 Embedding Arithmetic and Its Reproducibility Problem](./20-6.md)

<ul>
<li>

[20.6.1 Formalizing Analogy Relations and the Assumption of Linear Structure](./20-6.md#subsec-20-6-1)

</li>
<li>

[20.6.2 The Exclusion Practice, Candidate Selection Bias, and Frequency Effects](./20-6.md#subsec-20-6-2)

</li>
<li>

[20.6.3 Predicting the Result with the Exclusion Rule Turned Off](./20-6.md#subsec-20-6-3)

</li>
<li>

[20.6.4 The Difference in Analogy Accuracy between Two Protocols](./20-6.md#subsec-20-6-4)

</li>
<li>

[20.6.5 A Case Where One Evaluation Rule Made a Famous Conclusion](./20-6.md#subsec-20-6-5)

</li>
<li>

[20.6.6 Relations That Work, Relations That Do Not, and Selection Bias](./20-6.md#subsec-20-6-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[anisotropy](./20-4.md#idx-1)

</li>
<li>

[embedding arithmetic](./20-6.md#idx-3)

</li>
<li>

[recall](./20-5.md#idx-2)

</li>
</ul>

</div>
