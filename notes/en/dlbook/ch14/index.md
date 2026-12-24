---
title: "Chapter 14 State Space Models"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 14</span> State Space Models {#top}

<span class="dl-lettrine">T</span>he recent history of sequence modeling can be summarized as follows. Recurrence did not parallelize, so people chose parallelization for performance, and for parallelization they abandoned the state. Attention rereads the entire past at every time step and so has no summary bottleneck, but in return its state at inference (the KV cache) grows in proportion to the sequence length. The protagonist of this chapter, the state space model, gives a third answer: <strong>keep a state but restrict its update to be linear, and you get a recurrence that also trains in parallel.</strong> Linearity was a lack of expressive power in [Chapter 12](../ch12/index.md), but here it becomes the key that unlocks the computational structure. That a single linear system has three faces, the recurrent form (inference, state $O(1)$), the convolutional form (training, fully parallel), and the spectral form (FFT), is the fact that supports this whole chapter<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

The first half ([Section 14.1](./14-1.md)–[Section 14.3](./14-3.md)) deals with how the classical theory of linear time-invariant systems becomes a sequence layer: the discretization of continuous systems, the HiPPO initialization that compresses the past into polynomials, and the diagonal structure that makes the computation feasible come in turn. The second half ([Section 14.4](./14-4.md)–[Section 14.7](./14-7.md)) is the story of abandoning time invariance. The selective SSM, whose coefficients change with the input, loses the convolutional representation but gains content-dependent memory, and the parallel prefix scan is what rescues its computation. The last two sections place this chapter and [Chapter 13](../ch13/index.md) in a single coordinate system: the equivalence that linear attention is a state update, and the fundamental trade-off between a fixed-size state and a length-proportional state.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> This chapter draws on [Section 12.3](../ch12/12-3.md) (the spectrum of repeated products), [Section 12.4](../ch12/12-4.md) (gating), [Section 12.7](../ch12/12-7.md) (the asymmetry of parallelization), and [Section 13.7.2](../ch13/13-7.md#subsec-13-7-2) (linear attention). In this chapter $L$ is the sequence length (the same role as $T$ in [Chapter 13](../ch13/index.md)), $N$ the state dimension, and $\Delta$ the discretization step. The input is written $u$ and the state $x$ (corresponding to the input $x$ and state $h$ of Chapters&nbsp;[12](../ch12/index.md) and&nbsp;[13](../ch13/index.md), following the convention of control theory). This clashes with $L$ being the number of layers in [Chapter 13](../ch13/index.md), so in this chapter the number of layers is either not used or distinguished explicitly.

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[14.1 Continuous-Time SSMs and Discretization](./14-1.md)

<ul>
<li>

[14.1.1 Definition of the Continuous-Time SSM and Its Correspondence with Control Theory](./14-1.md#subsec-14-1-1)

</li>
<li>

[14.1.2 Derivation of the Zero-Order Hold Discretization](./14-1.md#subsec-14-1-2)

</li>
<li>

[14.1.3 Three Equivalent Representations](./14-1.md#subsec-14-1-3)

</li>
<li>

[14.1.4 Computing a Scalar System: Exponentially Decaying Memory](./14-1.md#subsec-14-1-4)

</li>
<li>

[14.1.5 Checking the Numerical Agreement of the Three Representations](./14-1.md#subsec-14-1-5)

</li>
<li>

[14.1.6 $\Delta$ Is a Learned Parameter](./14-1.md#subsec-14-1-6)

</li>
<li>

[14.1.7 The Discretization Scheme Decides Stability](./14-1.md#subsec-14-1-7)

</li>
<li>

[14.1.8 Discretizing a Scalar SSM and Computing Its Three Representations](./14-1.md#subsec-14-1-8)

</li>
</ul>
</li>
<li>

[14.2 HiPPO: Compressing the Past into Polynomials](./14-2.md)

<ul>
<li>

[14.2.1 Formulating the Problem: The Measure Comes First](./14-2.md#subsec-14-2-1)

</li>
<li>

[14.2.2 The Time Derivative of the Coefficients Becomes a Linear ODE](./14-2.md#subsec-14-2-2)

</li>
<li>

[14.2.3 The Choice of Measure Is the Character of the Memory](./14-2.md#subsec-14-2-3)

</li>
<li>

[14.2.4 A Hand Calculation Compressing a Signal with a Low-Order Basis](./14-2.md#subsec-14-2-4)

</li>
<li>

[14.2.5 One Initialization Decides Success or Failure](./14-2.md#subsec-14-2-5)

</li>
<li>

[14.2.6 HiPPO Is a Theory of Initialization](./14-2.md#subsec-14-2-6)

</li>
<li>

[14.2.7 This Derivation Holds Only for Time-Invariant Systems](./14-2.md#subsec-14-2-7)

</li>
<li>

[14.2.8 Low-Order Entries of the HiPPO Matrix and a Check of the Derivation’s Premises](./14-2.md#subsec-14-2-8)

</li>
</ul>
</li>
<li>

[14.3 Diagonal and Low-Rank Structure and Computable Kernels](./14-3.md)

<ul>
<li>

[14.3.1 Why Computing the Kernel of a General Matrix Is the Bottleneck](./14-3.md#subsec-14-3-1)

</li>
<li>

[14.3.2 Diagonalization Turns the Kernel into a Vandermonde Product](./14-3.md#subsec-14-3-2)

</li>
<li>

[14.3.3 DPLR and S4, and the Observation That Diagonal Alone Suffices](./14-3.md#subsec-14-3-3)

</li>
<li>

[14.3.4 Hand Calculation of a Diagonal Kernel](./14-3.md#subsec-14-3-4)

</li>
<li>

[14.3.5 Measuring FFT Convolution](./14-3.md#subsec-14-3-5)

</li>
<li>

[14.3.6 Real Matrices May Not Be Diagonalizable](./14-3.md#subsec-14-3-6)

</li>
<li>

[14.3.7 Enforcing Stability Structurally](./14-3.md#subsec-14-3-7)

</li>
</ul>
</li>
<li>

[14.4 The Selective Scan](./14-4.md)

<ul>
<li>

[14.4.1 Definition: The Coefficients Move with the Input](./14-4.md#subsec-14-4-1)

</li>
<li>

[14.4.2 The Loss of the Convolutional Representation and the Necessity of the Scan](./14-4.md#subsec-14-4-2)

</li>
<li>

[14.4.3 Reading It as the Continuous-Time Version of Gating](./14-4.md#subsec-14-4-3)

</li>
<li>

[14.4.4 Why a Time-Invariant System Cannot Solve Selective Copying](./14-4.md#subsec-14-4-4)

</li>
<li>

[14.4.5 Measuring Time-Invariant versus Selective](./14-4.md#subsec-14-4-5)

</li>
<li>

[14.4.6 Without a Hardware-Aware Implementation It Is Slow](./14-4.md#subsec-14-4-6)

</li>
<li>

[14.4.7 Selection Is Not Attention](./14-4.md#subsec-14-4-7)

</li>
</ul>
</li>
<li>

[14.5 The Parallel Prefix Scan](./14-5.md)

<ul>
<li>

[14.5.1 Turning a Linear Recurrence into a Binary Operation](./14-5.md#subsec-14-5-1)

</li>
<li>

[14.5.2 The Blelloch Scan: Deriving Depth $O(\log L)$](./14-5.md#subsec-14-5-2)

</li>
<li>

[14.5.3 Quantifying the Work–Depth Trade-Off](./14-5.md#subsec-14-5-3)

</li>
<li>

[14.5.4 Tracing the $L=8$ Tree by Hand](./14-5.md#subsec-14-5-4)

</li>
<li>

[14.5.5 Measuring Sequential versus Scan](./14-5.md#subsec-14-5-5)

</li>
<li>

[14.5.6 A Numerical Pitfall: Accumulation in Log Space](./14-5.md#subsec-14-5-6)

</li>
<li>

[14.5.7 Theoretical Depth Does Not Guarantee Measured Speed](./14-5.md#subsec-14-5-7)

</li>
<li>

[14.5.8 Algebraic Properties of the Scan Operator and the Numerical Budget](./14-5.md#subsec-14-5-8)

</li>
</ul>
</li>
<li>

[14.6 The Equivalence of Linear Attention and SSMs](./14-6.md)

<ul>
<li>

[14.6.1 Linear Attention Is a Linear Recurrence with a Matrix State](./14-6.md#subsec-14-6-1)

</li>
<li>

[14.6.2 Adding Decay Puts It in the Lineage of SSMs](./14-6.md#subsec-14-6-2)

</li>
<li>

[14.6.3 One Table: The Design Space of Sequence Layers](./14-6.md#subsec-14-6-3)

</li>
<li>

[14.6.4 Numerical Check of the Recurrent and Parallel Forms](./14-6.md#subsec-14-6-4)

</li>
<li>

[14.6.5 Measuring What the State Size Determines](./14-6.md#subsec-14-6-5)

</li>
<li>

[14.6.6 Softmax Attention Does Not Fit in This Frame](./14-6.md#subsec-14-6-6)

</li>
<li>

[14.6.7 Formal Equivalence Is Not Equivalence of Performance](./14-6.md#subsec-14-6-7)

</li>
<li>

[14.6.8 Computing the Capacity of the Linear Attention State and Its Decay](./14-6.md#subsec-14-6-8)

</li>
</ul>
</li>
<li>

[14.7 Attention versus SSMs](./14-7.md)

<ul>
<li>

[14.7.1 Formulating the Fundamental Opposition: A Cost Table](./14-7.md#subsec-14-7-1)

</li>
<li>

[14.7.2 The Upper Bound on the Recall Capacity of a Fixed State](./14-7.md#subsec-14-7-2)

</li>
<li>

[14.7.3 The Logic of Hybrid Structures](./14-7.md#subsec-14-7-3)

</li>
<li>

[14.7.4 Computing the Number of Pairs That Fit in a State](./14-7.md#subsec-14-7-4)

</li>
<li>

[14.7.5 A Map of Recall Success and Failure](./14-7.md#subsec-14-7-5)

</li>
<li>

[14.7.6 Equal Perplexity Does Not Mean Equal Recall](./14-7.md#subsec-14-7-6)

</li>
<li>

[14.7.7 The Choice of Benchmark Decides the Conclusion](./14-7.md#subsec-14-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[associative operator](./14-5.md#idx-8)

</li>
<li>

[HiPPO](./14-2.md#idx-5)

</li>
<li>

[Mamba](./14-4.md#idx-7)

</li>
<li>

[optimal polynomial projection](./14-2.md#idx-4)

</li>
<li>

[selective SSM](./14-4.md#idx-6)

</li>
<li>

[SSM](./14-1.md#idx-2)

</li>
<li>

[state space model](./14-1.md#idx-1)

</li>
<li>

[zero-order hold](./14-1.md#idx-3)

</li>
</ul>

</div>
