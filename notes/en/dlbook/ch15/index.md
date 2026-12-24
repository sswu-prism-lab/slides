---
title: "Chapter 15 Graphs"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 15</span> Graphs {#top}

<span class="dl-lettrine">U</span>ntil now our data has always had an axis. Images are born with a grid, sequences with an order, and the structures from [Chapter 11](../ch11/index.md) to [Chapter 14](../ch14/index.md) translated the symmetries those axes provide (translation, time shift) into parameter sharing. The subject of this chapter is data without an axis. Molecules, social networks, knowledge bases, and the syntax trees of programs consist only of <strong>entities and relations</strong>, and numbering the nodes from 1 is merely an arbitrary coordinate we impose. Then the assumptions that a structure must carry change as well. In the place of the translation equivariance of the grid comes <strong>equivariance to the renumbering of nodes</strong>, and the minimal computational framework satisfying that requirement is message passing. This chapter sets up that framework ([Section 15.1](./15-1.md)–[Section 15.2](./15-2.md)), proves its principled limits ([Section 15.3](./15-3.md)–[Section 15.4](./15-4.md)), deals with the two branches that bypass those limits (spectral, global attention) ([Section 15.5](./15-5.md)–[Section 15.6](./15-6.md)), and closes with knowledge graphs, which learn the relations themselves, and graph-level readout ([Section 15.7](./15-7.md)–[Section 15.8](./15-8.md))<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

One honest forewarning must be placed at the outset. The implicit assumption on which the methods of this chapter lean, namely that <em>neighbors resemble each other</em> (homophily), is true or false depending on the data. Where the assumption holds, message passing is powerful; where it fails, it loses even to an MLP that ignores the graph altogether ([Section 15.2.6](./15-2.md#subsec-15-2-6)). The sentence of Part&nbsp;3, that the choice of a structure is the choice of an assumption, works especially sharply in this chapter.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> Notation of this chapter: graph $G=(\mathcal{V},\mathcal{E})$, number of nodes $n=|\mathcal{V}|$, adjacency matrix $A\in\{0,1\}^{n\times n}$, degree matrix $D=\operatorname{diag}(A\mathbf{1})$, neighbors of node $v$ $\mathcal{N}(v)$, and the representation of node $v$ at layer $l$ $h_v^{(l)}\in\mathbb{R}^{d}$. Undirected graphs are the default, and directed or weighted extensions are stated as they arise. This chapter draws on [Section 11.1](../ch11/11-1.md) (weight sharing), [Section 13.1.2](../ch13/13-1.md#subsec-13-1-2) (permutation equivariance), and [Appendix A.2](../apx-a/a-2.md) (eigenvalues).

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[15.1 The General Form of Message Passing](./15-1.md)

<ul>
<li>

[15.1.1 The Three Parts of an MPNN](./15-1.md#subsec-15-1-1)

</li>
<li>

[15.1.2 Permutation Equivariance and the Invariance of Readout](./15-1.md#subsec-15-1-2)

</li>
<li>

[15.1.3 CNNs and Transformers Are Special Graphs](./15-1.md#subsec-15-1-3)

</li>
<li>

[15.1.4 Computing on a Triangle Graph](./15-1.md#subsec-15-1-4)

</li>
<li>

[15.1.5 Measuring Dense versus Sparse Implementations](./15-1.md#subsec-15-1-5)

</li>
<li>

[15.1.6 The Choice of Aggregation Function Sets the Expressivity](./15-1.md#subsec-15-1-6)

</li>
<li>

[15.1.7 Self-Loops and Normalization, the Uncontrolled Variables](./15-1.md#subsec-15-1-7)

</li>
<li>

[15.1.8 A Calculation Telling the Three Aggregation Functions Apart on a Star Graph](./15-1.md#subsec-15-1-8)

</li>
</ul>
</li>
<li>

[15.2 Three Answers for the Aggregation Weights](./15-2.md)

<ul>
<li>

[15.2.1 The Three Update Equations in a Unified Notation](./15-2.md#subsec-15-2-1)

</li>
<li>

[15.2.2 Preview: Symmetric Normalization Is Derived](./15-2.md#subsec-15-2-2)

</li>
<li>

[15.2.3 GAT Is Attention Restricted to Neighbors](./15-2.md#subsec-15-2-3)

</li>
<li>

[15.2.4 Comparing Hand Calculations on a Small Graph](./15-2.md#subsec-15-2-4)

</li>
<li>

[15.2.5 Measuring the Ranking Flip between Homophily and Heterophily](./15-2.md#subsec-15-2-5)

</li>
<li>

[15.2.6 The Homophily Assumption Is Not Free](./15-2.md#subsec-15-2-6)

</li>
<li>

[15.2.7 Sampling Is an Approximation and Creates Variance](./15-2.md#subsec-15-2-7)

</li>
</ul>
</li>
<li>

[15.3 The Upper Bound on Expressivity](./15-3.md)

<ul>
<li>

[15.3.1 1-WL Color Refinement](./15-3.md#subsec-15-3-1)

</li>
<li>

[15.3.2 Message Passing Cannot Exceed 1-WL](./15-3.md#subsec-15-3-2)

</li>
<li>

[15.3.3 Attaining the Upper Bound: Injective Aggregation](./15-3.md#subsec-15-3-3)

</li>
<li>

[15.3.4 Four Detours](./15-3.md#subsec-15-3-4)

</li>
<li>

[15.3.5 Constructing a Pair That 1-WL Cannot Separate](./15-3.md#subsec-15-3-5)

</li>
<li>

[15.3.6 Measurement: The Same Output, and Checking the Detours](./15-3.md#subsec-15-3-6)

</li>
<li>

[15.3.7 The Upper Bound Is a Worst-Case Result](./15-3.md#subsec-15-3-7)

</li>
<li>

[15.3.8 Computing 1-WL on a Pair of 3-Regular Graphs](./15-3.md#subsec-15-3-8)

</li>
</ul>
</li>
<li>

[15.4 Oversmoothing and Over-Squashing](./15-4.md)

<ul>
<li>

[15.4.1 Oversmoothing: Repeated Averaging Converges to the Dominant Eigenvector](./15-4.md#subsec-15-4-1)

</li>
<li>

[15.4.2 Over-Squashing: Exponential Information through a Bottleneck](./15-4.md#subsec-15-4-2)

</li>
<li>

[15.4.3 The Two Diseases Are Different Diseases](./15-4.md#subsec-15-4-3)

</li>
<li>

[15.4.4 Hand Calculation of the Rate of Convergence](./15-4.md#subsec-15-4-4)

</li>
<li>

[15.4.5 Measuring the Two Diseases Separately](./15-4.md#subsec-15-4-5)

</li>
<li>

[15.4.6 Residuals Are a Cure for Oversmoothing, Not for Over-Squashing](./15-4.md#subsec-15-4-6)

</li>
<li>

[15.4.7 Do Not State ‘Why Deep GNNs Fail’ as One Thing](./15-4.md#subsec-15-4-7)

</li>
<li>

[15.4.8 A Calculation Reading the Number of Layers from the Spectral Gap](./15-4.md#subsec-15-4-8)

</li>
</ul>
</li>
<li>

[15.5 Spectral GNNs and the Graph Fourier Transform](./15-5.md)

<ul>
<li>

[15.5.1 The Laplacian and the Graph Fourier Basis](./15-5.md#subsec-15-5-1)

</li>
<li>

[15.5.2 Spectral Convolution and Its Defects](./15-5.md#subsec-15-5-2)

</li>
<li>

[15.5.3 From Chebyshev to GCN: Running the Whole Course](./15-5.md#subsec-15-5-3)

</li>
<li>

[15.5.4 The Eigenvectors of a Path Graph Are Cosines](./15-5.md#subsec-15-5-4)

</li>
<li>

[15.5.5 Measuring the Match between Band and Data](./15-5.md#subsec-15-5-5)

</li>
<li>

[15.5.6 The Basis Is Tied to the Graph](./15-5.md#subsec-15-5-6)

</li>
<li>

[15.5.7 Eigendecomposition Is $O(n^3)$](./15-5.md#subsec-15-5-7)

</li>
<li>

[15.5.8 Computing the Laplacian Quadratic Form and Polynomial Filters](./15-5.md#subsec-15-5-8)

</li>
</ul>
</li>
<li>

[15.6 Graph Transformers and Positional and Structural Encodings](./15-6.md)

<ul>
<li>

[15.6.1 The Balance Sheet of Global Attention](./15-6.md#subsec-15-6-1)

</li>
<li>

[15.6.2 Three Families of Structural Encodings](./15-6.md#subsec-15-6-2)

</li>
<li>

[15.6.3 The Two Ambiguities of Eigenvectors](./15-6.md#subsec-15-6-3)

</li>
<li>

[15.6.4 A Hand Calculation Unfolding a Small Graph with Eigenvectors](./15-6.md#subsec-15-6-4)

</li>
<li>

[15.6.5 Measuring Encodings That Exceed the 1-WL Limit](./15-6.md#subsec-15-6-5)

</li>
<li>

[15.6.6 The $O(n^2)$ Wall](./15-6.md#subsec-15-6-6)

</li>
<li>

[15.6.7 Encodings Touch Equivariance](./15-6.md#subsec-15-6-7)

</li>
</ul>
</li>
<li>

[15.7 Knowledge Graphs and Relation Embeddings](./15-7.md)

<ul>
<li>

[15.7.1 Triples and Four Score Functions](./15-7.md#subsec-15-7-1)

</li>
<li>

[15.7.2 The Relation Types a Score Function Can Represent](./15-7.md#subsec-15-7-2)

</li>
<li>

[15.7.3 Conventions of Training and Evaluation](./15-7.md#subsec-15-7-3)

</li>
<li>

[15.7.4 A Hand Calculation of TransE and One-to-Many Relations](./15-7.md#subsec-15-7-4)

</li>
<li>

[15.7.5 Measurements in Which Theory Predicts Experiment](./15-7.md#subsec-15-7-5)

</li>
<li>

[15.7.6 The Price of the Closed-World Assumption](./15-7.md#subsec-15-7-6)

</li>
<li>

[15.7.7 Inverse-Relation Leakage: A Record of a Benchmark Incident](./15-7.md#subsec-15-7-7)

</li>
</ul>
</li>
<li>

[15.8 Graph Pooling and Hierarchical Representations](./15-8.md)

<ul>
<li>

[15.8.1 The Information Preserved by the Three Global Poolings](./15-8.md#subsec-15-8-1)

</li>
<li>

[15.8.2 Only Sum Counts Size](./15-8.md#subsec-15-8-2)

</li>
<li>

[15.8.3 Hierarchical Pooling: Clustering and Shrinking](./15-8.md#subsec-15-8-3)

</li>
<li>

[15.8.4 A Hand Calculation on Two Graphs of Different Sizes](./15-8.md#subsec-15-8-4)

</li>
<li>

[15.8.5 Measuring the Three Readouts Task by Task](./15-8.md#subsec-15-8-5)

</li>
<li>

[15.8.6 The Trivial-Solution Collapse of Learned Pooling](./15-8.md#subsec-15-8-6)

</li>
<li>

[15.8.7 The Gains of Complex Pooling Must Be Measured](./15-8.md#subsec-15-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[1-WL test](./15-3.md#idx-4)

</li>
<li>

[color refinement](./15-3.md#idx-5)

</li>
<li>

[ComplEx](./15-7.md#idx-13)

</li>
<li>

[DistMult](./15-7.md#idx-12)

</li>
<li>

[graph Laplacian](./15-5.md#idx-8)

</li>
<li>

[knowledge graph](./15-7.md#idx-9)

</li>
<li>

[message passing](./15-1.md#idx-1)

</li>
<li>

[MPNN](./15-1.md#idx-2)

</li>
<li>

[oversmoothing](./15-4.md#idx-7)

</li>
<li>

[permutation equivariance](./15-1.md#idx-3)

</li>
<li>

[representability](./15-7.md#idx-14)

</li>
<li>

[RotatE](./15-7.md#idx-11)

</li>
<li>

[TransE](./15-7.md#idx-10)

</li>
<li>

[upper bound on expressivity](./15-3.md#idx-6)

</li>
</ul>

</div>
