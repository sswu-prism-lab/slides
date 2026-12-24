---
title: "Chapter 53 The Engineering of Large-Scale Training"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 53</span> The Engineering of Large-Scale Training {#top}

<span class="dl-lettrine">M</span>ost of this book has dealt with <em>what to compute</em>. Defining the loss, choosing the architecture, applying regularization, and measuring representations all lie along that axis. This chapter changes the axis. What we deal with here is <em>how to actually finish that computation on real hardware</em>, and the answer to that question is not mathematics but accounting.

The accounting has four items: <strong>bits</strong> (at what precision we store and compute), <strong>bytes</strong> (what we move, and how much), <strong>time</strong> (how computation and communication overlap), and <strong>risk</strong> (what we lose when something fails). The nine sections of this chapter take these four in turn and close with failure and recovery.

In the Part&nbsp;2 closing we did the exercise of counting activation memory by hand. That was the warm-up for this chapter; here we check that calculation against the behavior of real frameworks. The principle repeated four times in Part&nbsp;3, “theoretical complexity is only a proxy for speed,” also gets its grounds here. The roofline model of [Section 53.3](./53-3.md) is the explanation of that principle, and why asymptotic notation cannot predict wall-clock time is summed up in a single figure.

One thing should be said in advance. Every experiment in this chapter ran on <em>a single CPU</em>. Items that need multiple devices were replaced by discrete-event simulation and accounting calculators, and each time we marked what is measurement and what is model. Absolute values change with the hardware, but <em>the ratios between configurations</em> and <em>the points where the bottleneck moves</em> do not. Those two are what this chapter teaches.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[53.1 Floating Point and Numerical Stability](./53-1.md)

<ul>
<li>

[53.1.1 The Principle That Exponent Bits Set the Range and Mantissa Bits Set the Precision](./53-1.md#subsec-53-1-1)

</li>
<li>

[53.1.2 Machine Epsilon, Accumulated Error, and the Principle of Compensated Summation](./53-1.md#subsec-53-1-2)

</li>
<li>

[53.1.3 Why bf16 Is Better Suited to Training](./53-1.md#subsec-53-1-3)

</li>
<li>

[53.1.4 Hand Calculation of the Information Lost When a Small Number Is Added to a Large One](./53-1.md#subsec-53-1-4)

</li>
<li>

[53.1.5 Error Accumulation by Precision and a Comparison of Stable and Unstable Implementations](./53-1.md#subsec-53-1-5)

</li>
<li>

[53.1.6 Addition Is Not Associative](./53-1.md#subsec-53-1-6)

</li>
<li>

[53.1.7 Where Attention Logits Exceed the Representable Range](./53-1.md#subsec-53-1-7)

</li>
<li>

[53.1.8 Hand Calculation of Where the Running Sum Stops in bf16 and of the Overflow Threshold](./53-1.md#subsec-53-1-8)

</li>
</ul>
</li>
<li>

[53.2 Mixed Precision, Loss Scaling, and bf16](./53-2.md)

<ul>
<li>

[53.2.1 Which Operations at Which Precision, and the Master-Weight Principle](./53-2.md#subsec-53-2-1)

</li>
<li>

[53.2.2 Deriving Loss Scaling and the Structure of Dynamic Scaling](./53-2.md#subsec-53-2-2)

</li>
<li>

[53.2.3 fp8 Training and Managing Per-Tensor Scale Factors](./53-2.md#subsec-53-2-3)

</li>
<li>

[53.2.4 Estimating the Required Scale Factor from the Distribution of Gradient Magnitudes](./53-2.md#subsec-53-2-4)

</li>
<li>

[53.2.5 Reproducing Training That Stalls without Scaling](./53-2.md#subsec-53-2-5)

</li>
<li>

[53.2.6 Precision Problems That Show Up Late in the Loss Curve, and Diagnostic Metrics](./53-2.md#subsec-53-2-6)

</li>
<li>

[53.2.7 Small Updates Lost in Low-Precision Optimizer State](./53-2.md#subsec-53-2-7)

</li>
</ul>
</li>
<li>

[53.3 Arithmetic Intensity and the Roofline Model](./53-3.md)

<ul>
<li>

[53.3.1 The Definition of Arithmetic Intensity and the Boundary between the Two Bottlenecks](./53-3.md#subsec-53-3-1)

</li>
<li>

[53.3.2 Computing the Arithmetic Intensity of the Main Operations](./53-3.md#subsec-53-3-2)

</li>
<li>

[53.3.3 Why Kernel Fusion Is Effective, and Its Representative Case Completed](./53-3.md#subsec-53-3-3)

</li>
<li>

[53.3.4 Determining the Bottleneck by Computing Arithmetic Intensity](./53-3.md#subsec-53-3-4)

</li>
<li>

[53.3.5 Placing Measured Throughput on the Roofline to Determine the Bottleneck](./53-3.md#subsec-53-3-5)

</li>
<li>

[53.3.6 The Grounds for Calling Theoretical Complexity Only a Proxy for Speed](./53-3.md#subsec-53-3-6)

</li>
<li>

[53.3.7 A Simple Model That Ignores the Cache Hierarchy and Kernel Overhead](./53-3.md#subsec-53-3-7)

</li>
<li>

[53.3.8 Determining Bottlenecks by Counting Arithmetic Intensity under a Given Roof](./53-3.md#subsec-53-3-8)

</li>
</ul>
</li>
<li>

[53.4 Data, Tensor, and Pipeline Parallelism](./53-4.md)

<ul>
<li>

[53.4.1 The Definitions of the Three Kinds of Parallelism and Their Communication Patterns](./53-4.md#subsec-53-4-1)

</li>
<li>

[53.4.2 3D Parallel Combinations and Computing the Total Communication Volume of Each Configuration](./53-4.md#subsec-53-4-2)

</li>
<li>

[53.4.3 Quantifying the Pipeline Bubble and Comparing Schedules](./53-4.md#subsec-53-4-3)

</li>
<li>

[53.4.4 Axes for Partitioning Activation Memory in Long Contexts](./53-4.md#subsec-53-4-4)

</li>
<li>

[53.4.5 Finding the Optimal Combination by Computing the Communication Volume of a Given Configuration](./53-4.md#subsec-53-4-5)

</li>
<li>

[53.4.6 Comparing Measured Throughput across Parallel Configurations](./53-4.md#subsec-53-4-6)

</li>
<li>

[53.4.7 Hardware Topology Determines Software Design](./53-4.md#subsec-53-4-7)

</li>
<li>

[53.4.8 Changing the Parallel Configuration Changes the Effective Batch Size](./53-4.md#subsec-53-4-8)

</li>
</ul>
</li>
<li>

[53.5 ZeRO and Partitioning the Optimizer State](./53-5.md)

<ul>
<li>

[53.5.1 Accounting for the Four Memory Components](./53-5.md#subsec-53-5-1)

</li>
<li>

[53.5.2 What Each Stage Partitions and How Much the Communication Grows](./53-5.md#subsec-53-5-2)

</li>
<li>

[53.5.3 Offloading and Its Bandwidth Limit](./53-5.md#subsec-53-5-3)

</li>
<li>

[53.5.4 Computing the Memory Savings of Each Stage](./53-5.md#subsec-53-5-4)

</li>
<li>

[53.5.5 Measuring the Largest Model Size and the Throughput of Each Stage](./53-5.md#subsec-53-5-5)

</li>
<li>

[53.5.6 Where the Growth in Communication Cancels the Memory Savings](./53-5.md#subsec-53-5-6)

</li>
<li>

[53.5.7 When Sensitivity to Latency Makes It Counterproductive for Small Models](./53-5.md#subsec-53-5-7)

</li>
<li>

[53.5.8 Refilling the Memory and Communication Ledger of the ZeRO Stages](./53-5.md#subsec-53-5-8)

</li>
</ul>
</li>
<li>

[53.6 Overlapping Communication and Computation](./53-6.md)

<ul>
<li>

[53.6.1 The Principle of Overlapping and the Condition for Complete Hiding](./53-6.md#subsec-53-6-1)

</li>
<li>

[53.6.2 Gradient Bucketing and Asynchronous Reduction during Backpropagation](./53-6.md#subsec-53-6-2)

</li>
<li>

[53.6.3 Three Branches of Communication Compression and Their Effect on Convergence](./53-6.md#subsec-53-6-3)

</li>
<li>

[53.6.4 Computing the Upper Limit of the Communication That Overlapping Can Hide](./53-6.md#subsec-53-6-4)

</li>
<li>

[53.6.5 Measuring Overlap Efficiency as a Function of Bucket Size](./53-6.md#subsec-53-6-5)

</li>
<li>

[53.6.6 Latency Can Be Hidden, but a Lack of Bandwidth Cannot](./53-6.md#subsec-53-6-6)

</li>
<li>

[53.6.7 Reporting against an Uncompressed Baseline](./53-6.md#subsec-53-6-7)

</li>
</ul>
</li>
<li>

[53.7 Activation Recomputation and Designing the Memory Budget](./53-7.md)

<ul>
<li>

[53.7.1 The Full Accounting of the Memory Budget and How Each Component Scales](./53-7.md#subsec-53-7-1)

</li>
<li>

[53.7.2 The Cost–Savings Curve of Selective Recomputation](./53-7.md#subsec-53-7-2)

</li>
<li>

[53.7.3 The Three-Way Trade-off among Batch Size, Sequence Length, and Model Size](./53-7.md#subsec-53-7-3)

</li>
<li>

[53.7.4 Computing the Largest Feasible Configuration for a Given Memory](./53-7.md#subsec-53-7-4)

</li>
<li>

[53.7.5 Checking the Memory-Budget Calculator against Measurement](./53-7.md#subsec-53-7-5)

</li>
<li>

[53.7.6 The Gap between Theory and Measurement Created by Fragmentation and Allocator Overhead](./53-7.md#subsec-53-7-6)

</li>
<li>

[53.7.7 The Requirement That Recomputation Be Deterministic](./53-7.md#subsec-53-7-7)

</li>
<li>

[53.7.8 Working Back from the Activation Accounting to the Largest Batch and Context](./53-7.md#subsec-53-7-8)

</li>
</ul>
</li>
<li>

[53.8 Reproducibility and Nondeterministic Kernels](./53-8.md)

<ul>
<li>

[53.8.1 Four Sources of Nondeterminism](./53-8.md#subsec-53-8-1)

</li>
<li>

[53.8.2 The Cost of Deterministic Mode and the Scope of What It Guarantees](./53-8.md#subsec-53-8-2)

</li>
<li>

[53.8.3 Distinguishing Bitwise Reproduction from Statistical Reproduction](./53-8.md#subsec-53-8-3)

</li>
<li>

[53.8.4 Confirming the Non-associativity of Floating-Point Addition with a Counterexample](./53-8.md#subsec-53-8-4)

</li>
<li>

[53.8.5 Measuring the Size of Normal Nondeterminism First](./53-8.md#subsec-53-8-5)

</li>
<li>

[53.8.6 The False Reassurance That a Fixed Seed Means Reproducibility](./53-8.md#subsec-53-8-6)

</li>
<li>

[53.8.7 An Order of Steps That Keeps a Failure to Reproduce from Being Misdiagnosed as a Bug](./53-8.md#subsec-53-8-7)

</li>
</ul>
</li>
<li>

[53.9 Training Failure and Recovery](./53-9.md)

<ul>
<li>

[53.9.1 Four Typical Failure Modes of Large-Scale Training](./53-9.md#subsec-53-9-1)

</li>
<li>

[53.9.2 Hypotheses for the Causes of Loss Spikes and the Diagnostic Signal of Each](./53-9.md#subsec-53-9-2)

</li>
<li>

[53.9.3 A List of Mitigations](./53-9.md#subsec-53-9-3)

</li>
<li>

[53.9.4 Deriving the Optimal Checkpoint Interval for a Given Failure Rate](./53-9.md#subsec-53-9-4)

</li>
<li>

[53.9.5 Computing the Optimal Interval from the Failure Rate and the Cost](./53-9.md#subsec-53-9-5)

</li>
<li>

[53.9.6 Reproducing a Spike with an Artificial Outlier Batch and Comparing Mitigations](./53-9.md#subsec-53-9-6)

</li>
<li>

[53.9.7 The Peculiar Difficulty That Recovery Is Known Only Days Later](./53-9.md#subsec-53-9-7)

</li>
<li>

[53.9.8 Rollback Must Roll Back the Data Order Too](./53-9.md#subsec-53-9-8)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[arithmetic intensity](./53-3.md#idx-3)

</li>
<li>

[kernel fusion](./53-3.md#idx-5)

</li>
<li>

[loss scaling](./53-2.md#idx-2)

</li>
<li>

[loss spike](./53-9.md#idx-8)

</li>
<li>

[mixed precision](./53-2.md#idx-1)

</li>
<li>

[pipeline bubble](./53-4.md#idx-6)

</li>
<li>

[roofline model](./53-3.md#idx-4)

</li>
<li>

[ZeRO](./53-5.md#idx-7)

</li>
</ul>

</div>
