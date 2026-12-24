---
title: "Chapter 12 Recurrence and State"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 12</span> Recurrence and State {#top}

<span class="dl-lettrine">C</span>onvolution shared weights along the spatial axis. This chapter applies the same principle to the time axis. Instead of learning a separate rule for processing a sequence at each time step, <strong>one update rule is applied repeatedly at every time step</strong>: that is the recurrent neural network (RNN). The prior knowledge this architecture asserts can also be written in one sentence. <strong>All that is needed to summarize a sequence is a state of fixed size and a single update rule independent of time.</strong> And this claim comes with a price that weight sharing in space did not have. In space the same kernel is applied <em>in parallel</em> to different positions, but in time the same matrix is multiplied <em>repeatedly</em> into a single state. The exponential vanishing and explosion that repeated multiplication creates, the gating that circumvents it, and the sequentiality that repetition itself enforces are all there is to this chapter<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

At the end of this chapter we reach the fundamental limit of recurrence, the impossibility of parallelizing along the sequence, and see how that limit prepares the arrival of attention ([Chapter 13](../ch13/index.md)) and, unexpectedly, even the revival of recurrence ([Chapter 14](../ch14/index.md)).

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> This chapter draws on [Section 5.1](../ch05/5-1.md) (the chain rule and unrolling in time), [Section 7.6](../ch07/7-6.md) (spectral analysis of signal propagation), and [Section 9.2](../ch09/9-2.md) (residual connections). The notation follows [Appendix I](../apx-i/index.md), and in this chapter $T$ is not a temperature but the sequence length.

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[12.1 The State Update and Unrolling in Time](./12-1.md)

<ul>
<li>

[12.1.1 The State Update and Depth with Shared Weights](./12-1.md#subsec-12-1-1)

</li>
<li>

[12.1.2 Translation Equivariance in Time Compared with Causal Convolution](./12-1.md#subsec-12-1-2)

</li>
<li>

[12.1.3 The Turing Completeness of Recurrent Networks and Its Practical Significance](./12-1.md#subsec-12-1-3)

</li>
<li>

[12.1.4 Checking Parameter Sharing in a Three-Step Unrolling](./12-1.md#subsec-12-1-4)

</li>
<li>

[12.1.5 Implementing Padding and Masking for Variable-Length Sequences](./12-1.md#subsec-12-1-5)

</li>
<li>

[12.1.6 The Effect of the Choice of Initial State on Short Sequences](./12-1.md#subsec-12-1-6)

</li>
<li>

[12.1.7 The Silent Bug Made by Padding without Masking](./12-1.md#subsec-12-1-7)

</li>
</ul>
</li>
<li>

[12.2 Backpropagation through Time and Truncation](./12-2.md)

<ul>
<li>

[12.2.1 Deriving Backpropagation through Time and Its Memory Cost](./12-2.md#subsec-12-2-1)

</li>
<li>

[12.2.2 The Gradient Bias That Truncation Creates](./12-2.md#subsec-12-2-2)

</li>
<li>

[12.2.3 Keeping the State While Cutting Only the Gradient](./12-2.md#subsec-12-2-3)

</li>
<li>

[12.2.4 Checking the Contribution of Each Time Step in a Three-Step Unrolling](./12-2.md#subsec-12-2-4)

</li>
<li>

[12.2.5 Long-Range Dependency Task Performance as a Function of Truncation Length](./12-2.md#subsec-12-2-5)

</li>
<li>

[12.2.6 The Truncation Length Is a Structural Upper Bound on Dependency Length](./12-2.md#subsec-12-2-6)

</li>
<li>

[12.2.7 The Independence of Keeping State and Passing Gradients](./12-2.md#subsec-12-2-7)

</li>
</ul>
</li>
<li>

[12.3 The Linear Algebra of Vanishing Gradients](./12-3.md)

<ul>
<li>

[12.3.1 The Spectral Problem Created by Repeated Products of the Same Matrix](./12-3.md#subsec-12-3-1)

</li>
<li>

[12.3.2 Necessary and Sufficient Conditions for Exponential Vanishing and Exponential Explosion](./12-3.md#subsec-12-3-2)

</li>
<li>

[12.3.3 Lyapunov Exponents and the Information-Theoretic Limits of Long-Range Dependency](./12-3.md#subsec-12-3-3)

</li>
<li>

[12.3.4 Hand Calculation of the Boundary between Vanishing and Explosion in a Two-Dimensional Example](./12-3.md#subsec-12-3-4)

</li>
<li>

[12.3.5 The Learnable Dependency Length as a Function of Spectral Radius Control](./12-3.md#subsec-12-3-5)

</li>
<li>

[12.3.6 Vanishing Is a Matter Not of Absolute Size but of Relative Proportion](./12-3.md#subsec-12-3-6)

</li>
<li>

[12.3.7 Why the Remedies for Explosion and Vanishing Are Asymmetric](./12-3.md#subsec-12-3-7)

</li>
</ul>
</li>
<li>

[12.4 Gating Mechanisms](./12-4.md)

<ul>
<li>

[12.4.1 The Structure in Which the Jacobian of the Cell State Is the Forget Gate Itself](./12-4.md#subsec-12-4-1)

</li>
<li>

[12.4.2 Gating Read as the Time Version of Residual Connections](./12-4.md#subsec-12-4-2)

</li>
<li>

[12.4.3 The Update of GRU and What Large-Scale Comparisons Tell Us](./12-4.md#subsec-12-4-3)

</li>
<li>

[12.4.4 Computing the Decay When the Forget Gate Is Constant](./12-4.md#subsec-12-4-4)

</li>
<li>

[12.4.5 The Distribution of Forget Gates by Task and Position](./12-4.md#subsec-12-4-5)

</li>
<li>

[12.4.6 Gating Does Not Remove Vanishing](./12-4.md#subsec-12-4-6)

</li>
<li>

[12.4.7 The Practice of Initializing the Gate Bias and the Risk of Saturation](./12-4.md#subsec-12-4-7)

</li>
</ul>
</li>
<li>

[12.5 What Gradient Clipping Actually Does](./12-5.md)

<ul>
<li>

[12.5.1 Clipping That Preserves Direction and Clipping That Does Not](./12-5.md#subsec-12-5-1)

</li>
<li>

[12.5.2 Convergence Guarantees for Unbounded Gradients](./12-5.md#subsec-12-5-2)

</li>
<li>

[12.5.3 Reading Clipping as a Trust Region](./12-5.md#subsec-12-5-3)

</li>
<li>

[12.5.4 The Relation between the Clipping Threshold and the Effective Learning Rate](./12-5.md#subsec-12-5-4)

</li>
<li>

[12.5.5 Setting the Threshold from the Distribution of Gradient Norms](./12-5.md#subsec-12-5-5)

</li>
<li>

[12.5.6 Clipping Relieves Symptoms and Does Not Remove the Cause](./12-5.md#subsec-12-5-6)

</li>
<li>

[12.5.7 Using the Clipping Trigger Frequency as a Diagnostic Indicator](./12-5.md#subsec-12-5-7)

</li>
<li>

[12.5.8 Places Where the Same Operation Appears for Entirely Different Purposes](./12-5.md#subsec-12-5-8)

</li>
</ul>
</li>
<li>

[12.6 Encoder–Decoder and the Origin of Attention](./12-6.md)

<ul>
<li>

[12.6.1 The Information Bottleneck of the Fixed-Length Context Vector](./12-6.md#subsec-12-6-1)

</li>
<li>

[12.6.2 Additive and Multiplicative Attention, and the Roots of Query, Key, and Value](./12-6.md#subsec-12-6-2)

</li>
<li>

[12.6.3 Reading It as a Soft Search over the Set of Encoder States](./12-6.md#subsec-12-6-3)

</li>
<li>

[12.6.4 An Exercise in Interpreting Alignment Matrices](./12-6.md#subsec-12-6-4)

</li>
<li>

[12.6.5 The Bottleneck Confirmed by Performance as a Function of Sequence Length](./12-6.md#subsec-12-6-5)

</li>
<li>

[12.6.6 The Historical Origin of Attention and the Contribution of the Transformer](./12-6.md#subsec-12-6-6)

</li>
<li>

[12.6.7 The Difference between Looking Interpretable and Being an Explanation](./12-6.md#subsec-12-6-7)

</li>
</ul>
</li>
<li>

[12.7 The Fundamental Limit of Recurrence: No Parallelization along the Sequence](./12-7.md)

<ul>
<li>

[12.7.1 The Parallel Time Complexity of Sequential Dependence](./12-7.md#subsec-12-7-1)

</li>
<li>

[12.7.2 Why Linear Recurrences Are Parallelized by the Associative Law](./12-7.md#subsec-12-7-2)

</li>
<li>

[12.7.3 The Asymmetry between Parallel Training and Sequential Inference](./12-7.md#subsec-12-7-3)

</li>
<li>

[12.7.4 Measuring Training and Inference Time and Memory as a Function of Length](./12-7.md#subsec-12-7-4)

</li>
<li>

[12.7.5 The Advantage of the Recurrent Structure in Inference](./12-7.md#subsec-12-7-5)

</li>
<li>

[12.7.6 The Impossibility of Parallelization Is a Problem Not of Hardware but of Computational Structure](./12-7.md#subsec-12-7-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[additive attention](./12-6.md#idx-15)

</li>
<li>

[backpropagation through time](./12-2.md#idx-4)

</li>
<li>

[exploding gradients](./12-3.md#idx-7)

</li>
<li>

[forget gate](./12-4.md#idx-9)

</li>
<li>

[gradient clipping](./12-5.md#idx-11)

</li>
<li>

[GRU](./12-4.md#idx-10)

</li>
<li>

[LSTM](./12-4.md#idx-8)

</li>
<li>

[multiplicative attention](./12-6.md#idx-16)

</li>
<li>

[norm clipping](./12-5.md#idx-12)

</li>
<li>

[parallel scan](./12-7.md#idx-17)

</li>
<li>

[recurrent neural network](./12-1.md#idx-1)

</li>
<li>

[seq2seq](./12-6.md#idx-14)

</li>
<li>

[state update equation](./12-1.md#idx-2)

</li>
<li>

[truncated backpropagation through time](./12-2.md#idx-5)

</li>
<li>

[unrolling in time](./12-1.md#idx-3)

</li>
<li>

[value clipping](./12-5.md#idx-13)

</li>
<li>

[vanishing gradients](./12-3.md#idx-6)

</li>
</ul>

</div>
