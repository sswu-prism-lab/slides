---
title: "Chapter 54 Efficiency"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 54</span> Efficiency {#top}

<span class="dl-lettrine">I</span>f Chapter&nbsp;53 was the engineering of <em>finishing</em> training, this chapter is the engineering of what comes after training. The model already exists; now it must be run smaller, cheaper, and faster. There are four tools: <strong>lowering the precision</strong> ([Section 54.1](./54-1.md)), <strong>deleting connections</strong> ([Section 54.2](./54-2.md), [Section 54.3](./54-3.md)), <strong>transferring into a smaller model</strong> ([Section 54.4](./54-4.md)), and <strong>retraining only a part</strong> ([Section 54.5](./54-5.md)). The next three sections move on to inference systems: caching ([Section 54.6](./54-6.md)), speculative decoding ([Section 54.7](./54-7.md)), and the balance between batching and latency ([Section 54.8](./54-8.md)).

Two disciplines that have run through this whole book are applied here for the last time. One is that <em>the FLOPs ledger and the wall-clock ledger are different</em>. We said it four times in Part&nbsp;3 and once in [Chapter 53](../ch53/index.md), and we measure it for the last time in [Section 54.3.5](./54-3.md#subsec-54-3-5). The other is that <em>we do not trust speed claims that do not state their conditions</em>. [Section 54.7.6](./54-7.md#subsec-54-7-6) is the last case, and there we settle which conditions must accompany the sentence “it became $n$ times faster.”

One thing should be said in advance. The compression techniques of this chapter all <strong>throw something away</strong>. Principle 4 of the Part&nbsp;3 closing (choosing an architecture is choosing what to give up) returns here as post hoc compression. So every section of this chapter repeats the same question: <em>what was thrown away, and by what metric can one notice that it is gone?</em> The experiment of the first section shows the answer to that question most sharply.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[54.1 Quantization: Post-Training Quantization and Quantization-Aware Training](./54-1.md)

<ul>
<li>

[54.1.1 The Definition of Integer Quantization and the Trade-off in Choosing the Granularity](./54-1.md#subsec-54-1-1)

</li>
<li>

[54.1.2 The Outlier-Channel Problem and Its Causes](./54-1.md#subsec-54-1-2)

</li>
<li>

[54.1.3 Three Techniques for Handling Outliers](./54-1.md#subsec-54-1-3)

</li>
<li>

[54.1.4 Quantization-Aware Training and the Fourth Appearance of the Straight-Through Estimator](./54-1.md#subsec-54-1-4)

</li>
<li>

[54.1.5 Computing the Theoretical Uniform-Quantization Error for a Given Number of Bits](./54-1.md#subsec-54-1-5)

</li>
<li>

[54.1.6 Measuring Perplexity and Downstream Ability Together across Bit Widths](./54-1.md#subsec-54-1-6)

</li>
<li>

[54.1.7 Perplexity Is Insensitive to Quantization Damage](./54-1.md#subsec-54-1-7)

</li>
<li>

[54.1.8 Quantization Gains Depend on Hardware Support](./54-1.md#subsec-54-1-8)

</li>
<li>

[54.1.9 Computing the Storage Overhead and Noise Budget of Each Quantization Granularity](./54-1.md#subsec-54-1-9)

</li>
</ul>
</li>
<li>

[54.2 Pruning and the Lottery Ticket Hypothesis](./54-2.md)

<ul>
<li>

[54.2.1 The Definitions and Criteria of Two Kinds of Pruning](./54-2.md#subsec-54-2-1)

</li>
<li>

[54.2.2 The Statement of the Lottery Ticket Hypothesis and the Iterative Magnitude Pruning Procedure](./54-2.md#subsec-54-2-2)

</li>
<li>

[54.2.3 The Later Finding That Rewinding Is Necessary](./54-2.md#subsec-54-2-3)

</li>
<li>

[54.2.4 Computing the Relationship between the Pruning Ratio and the Actual Savings](./54-2.md#subsec-54-2-4)

</li>
<li>

[54.2.5 Comparison with a Random-Reinitialization Control](./54-2.md#subsec-54-2-5)

</li>
<li>

[54.2.6 Hardware Cannot Exploit Unstructured Sparsity](./54-2.md#subsec-54-2-6)

</li>
<li>

[54.2.7 A Case Where the Original Form Was Revised at Larger Scale](./54-2.md#subsec-54-2-7)

</li>
</ul>
</li>
<li>

[54.3 Structured Sparsity and Hardware Support](./54-3.md)

<ul>
<li>

[54.3.1 The Definition of 2:4 Sparsity and the Principle of Its Hardware Acceleration](./54-3.md#subsec-54-3-1)

</li>
<li>

[54.3.2 Structured Patterns and the Accuracy Loss of Each](./54-3.md#subsec-54-3-2)

</li>
<li>

[54.3.3 Comparing Sparse-from-the-Start Training with Post Hoc Sparsification](./54-3.md#subsec-54-3-3)

</li>
<li>

[54.3.4 The Optimal Mask Problem under a Constraint and the Optimality of the Greedy Solution](./54-3.md#subsec-54-3-4)

</li>
<li>

[54.3.5 Comparing the Measured Speedups of Three Kinds of Sparsity](./54-3.md#subsec-54-3-5)

</li>
<li>

[54.3.6 The Trade-off That Structural Constraints Lower Accuracy Further](./54-3.md#subsec-54-3-6)

</li>
<li>

[54.3.7 Supported Patterns Change with Hardware Generations](./54-3.md#subsec-54-3-7)

</li>
<li>

[54.3.8 The Storage Ledger of 2:4 Compression and the Error Cost of Structural Constraints](./54-3.md#subsec-54-3-8)

</li>
</ul>
</li>
<li>

[54.4 Knowledge Distillation — What Is Transferred](./54-4.md)

<ul>
<li>

[54.4.1 The Definition of the Distillation Loss and the Information Carried by Soft Targets](./54-4.md#subsec-54-4-1)

</li>
<li>

[54.4.2 The Gradient Scale as a Function of Temperature and Its Correction](./54-4.md#subsec-54-4-2)

</li>
<li>

[54.4.3 The Families of Distillation and What Each Tries to Transfer](./54-4.md#subsec-54-4-3)

</li>
<li>

[54.4.4 Computing How Much More Information Soft Targets Give](./54-4.md#subsec-54-4-4)

</li>
<li>

[54.4.5 Student Performance by Temperature and a Comparison with a Label-Smoothing Control](./54-4.md#subsec-54-4-5)

</li>
<li>

[54.4.6 Part of the Distillation Gain Is a Label-Smoothing Effect](./54-4.md#subsec-54-4-6)

</li>
<li>

[54.4.7 Failure When the Capacity Gap between Teacher and Student Is Large](./54-4.md#subsec-54-4-7)

</li>
</ul>
</li>
<li>

[54.5 Low-Rank Adaptation and the PEFT Family](./54-5.md)

<ul>
<li>

[54.5.1 The Definition of Low-Rank Updates and the Hypothesis That Adaptation Is Low-Rank](./54-5.md#subsec-54-5-1)

</li>
<li>

[54.5.2 The Effects of Choosing the Rank, Scale, and Target Layers, and the Initialization Convention](./54-5.md#subsec-54-5-2)

</li>
<li>

[54.5.3 Comparing the PEFT Family on Three Axes](./54-5.md#subsec-54-5-3)

</li>
<li>

[54.5.4 Precision Interactions in Combination with Quantization](./54-5.md#subsec-54-5-4)

</li>
<li>

[54.5.5 Computing the Number of Trained Parameters and the Rank Bound of the Update as the Rank Varies](./54-5.md#subsec-54-5-5)

</li>
<li>

[54.5.6 Measuring the Gap from Full Fine-Tuning by Sweeping the Rank](./54-5.md#subsec-54-5-6)

</li>
<li>

[54.5.7 Whether It Reduces Feature Distortion Is an Open Problem That Needs Separate Verification](./54-5.md#subsec-54-5-7)

</li>
<li>

[54.5.8 Interference When Merging Several Low-Rank Updates](./54-5.md#subsec-54-5-8)

</li>
</ul>
</li>
<li>

[54.6 The KV Cache and Inference Optimization](./54-6.md)

<ul>
<li>

[54.6.1 Computing the KV Cache Size and the Upper Bound on the Serving Batch Size](./54-6.md#subsec-54-6-1)

</li>
<li>

[54.6.2 Four Branches of Cache Reduction](./54-6.md#subsec-54-6-2)

</li>
<li>

[54.6.3 Paged Attention and Reduced Fragmentation](./54-6.md#subsec-54-6-3)

</li>
<li>

[54.6.4 Prefix Cache Reuse and the Effect of the Hit Rate on Throughput](./54-6.md#subsec-54-6-4)

</li>
<li>

[54.6.5 Estimating Serving Limits from the Context Length and Batch Size](./54-6.md#subsec-54-6-5)

</li>
<li>

[54.6.6 Quality Degradation on Long-Context Tasks as a Function of the Cache Compression Ratio](./54-6.md#subsec-54-6-6)

</li>
<li>

[54.6.7 The Quality Degradation of Eviction That Short Evaluations Do Not Show](./54-6.md#subsec-54-6-7)

</li>
<li>

[54.6.8 Generation Collapses When Certain Tokens Are Evicted](./54-6.md#subsec-54-6-8)

</li>
<li>

[54.6.9 How Grouped-Query Attention and Cache Quantization Change the Serving Limit](./54-6.md#subsec-54-6-9)

</li>
</ul>
</li>
<li>

[54.7 Speculative Decoding and Serving Systems](./54-7.md)

<ul>
<li>

[54.7.1 The Systems View: Using the Compute Left Idle by the Memory-Bandwidth Bottleneck](./54-7.md#subsec-54-7-1)

</li>
<li>

[54.7.2 Four Options for Drafting](./54-7.md#subsec-54-7-2)

</li>
<li>

[54.7.3 The Principle of Continuous Batching and the Gain in Throughput](./54-7.md#subsec-54-7-3)

</li>
<li>

[54.7.4 Deriving the Condition for a Gain from the Arithmetic Intensity](./54-7.md#subsec-54-7-4)

</li>
<li>

[54.7.5 Confirming That the Gain Disappears as the Batch Size Grows](./54-7.md#subsec-54-7-5)

</li>
<li>

[54.7.6 Caution about Speed Claims That Do Not State Their Conditions](./54-7.md#subsec-54-7-6)

</li>
<li>

[54.7.7 The Draft Model Uses Memory Too](./54-7.md#subsec-54-7-7)

</li>
<li>

[54.7.8 Speedup and the Memory Ledger While Sweeping the Acceptance Rate and Gamma](./54-7.md#subsec-54-7-8)

</li>
</ul>
</li>
<li>

[54.8 Balancing Batch, Throughput, and Latency](./54-8.md)

<ul>
<li>

[54.8.1 The Definitions of Three Metrics and the Different Arithmetic Intensities of Prefill and Decode](./54-8.md#subsec-54-8-1)

</li>
<li>

[54.8.2 Service Level Objectives and the Batch Policy They Imply](./54-8.md#subsec-54-8-2)

</li>
<li>

[54.8.3 The Logic of Splitting Resources Because the Two Stages Have Different Bottlenecks](./54-8.md#subsec-54-8-3)

</li>
<li>

[54.8.4 Computing the Maximum Throughput at a Target Latency](./54-8.md#subsec-54-8-4)

</li>
<li>

[54.8.5 The Throughput–Latency Pareto Curve as a Function of the Batch Size](./54-8.md#subsec-54-8-5)

</li>
<li>

[54.8.6 Tail Latency, Not Mean Latency, Determines the Experience](./54-8.md#subsec-54-8-6)

</li>
<li>

[54.8.7 The Load Pattern of a Benchmark Changes the Conclusion](./54-8.md#subsec-54-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[2:4 sparsity](./54-3.md#idx-5)

</li>
<li>

[knowledge distillation](./54-4.md#idx-6)

</li>
<li>

[KV cache](./54-6.md#idx-8)

</li>
<li>

[lottery ticket hypothesis](./54-2.md#idx-4)

</li>
<li>

[low-rank adaptation](./54-5.md#idx-7)

</li>
<li>

[outlier channels](./54-1.md#idx-2)

</li>
<li>

[paged attention](./54-6.md#idx-9)

</li>
<li>

[quantization](./54-1.md#idx-1)

</li>
<li>

[quantization-aware training](./54-1.md#idx-3)

</li>
<li>

[speculative decoding](./54-7.md#idx-10)

</li>
</ul>

</div>
