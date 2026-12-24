---
title: "Chapter 32 Autoregressive Generation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 32</span> Autoregressive Generation {#top}

<span class="dl-lettrine">T</span>he oldest answer comes last. Autoregression starts from a single law, the chain rule of probability, and that law is always exact: no approximation, no lower bound, no discriminator. <strong>Even so, this chapter carries more warnings than any other in [Part 5](../index.md#part5).</strong>

The reason lies in the honesty of autoregression. Because the likelihood is exact, the training signal is clean, and so the problems are pushed outside the model: in which order to factorize ([Section 32.1](./32-1.md)), what to treat as a single token ([Section 32.2](./32-2.md)), and how to draw from the learned distribution ([Section 32.3](./32-3.md)). These three appear nowhere in the objective, yet they change the results greatly. <strong>Much of what is actually discussed when the performance of an autoregressive model is discussed is not the model.</strong>

The remaining sections follow from that observation. The problem that training and inference take place under different conditions ([Section 32.4](./32-4.md)), techniques for parallelizing sequential generation ([Section 32.5](./32-5.md)), and methods for enforcing a grammar on the output ([Section 32.6](./32-6.md)) are all work that “leaves the model as it is and fixes what surrounds it.”

And [Section 32.7](./32-7.md) closes [Part 5](../index.md#part5). It shows that autoregression and diffusion are not different families but <strong>one framework differing in the order in which information is revealed</strong>, and returns to the first sentence of [Chapter 25](../ch25/index.md).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[32.1 Chain-Rule Factorization and Order Dependence](./32-1.md)

<ul>
<li>

[32.1.1 An Exact Factorization, Different Difficulties](./32-1.md#subsec-32-1-1)

</li>
<li>

[32.1.2 Any-Order Models](./32-1.md#subsec-32-1-2)

</li>
<li>

[32.1.3 The Complexity an Order Creates](./32-1.md#subsec-32-1-3)

</li>
<li>

[32.1.4 Changing the Order in Images](./32-1.md#subsec-32-1-4)

</li>
<li>

[32.1.5 The Choice of Order Is an Inductive Bias](./32-1.md#subsec-32-1-5)

</li>
<li>

[32.1.6 An Exact Factorization Does Not Guarantee Performance](./32-1.md#subsec-32-1-6)

</li>
</ul>
</li>
<li>

[32.2 What the Tokenizer Decides in Advance](./32-2.md)

<ul>
<li>

[32.2.1 Two Algorithms and Their Objectives](./32-2.md#subsec-32-2-1)

</li>
<li>

[32.2.2 What the Tokenizer Decides](./32-2.md#subsec-32-2-2)

</li>
<li>

[32.2.3 Token Boundaries Cut Off Capabilities](./32-2.md#subsec-32-2-3)

</li>
<li>

[32.2.4 Checking Different Segmentations of the Same Sentence](./32-2.md#subsec-32-2-4)

</li>
<li>

[32.2.5 Number Tokenization and Arithmetic](./32-2.md#subsec-32-2-5)

</li>
<li>

[32.2.6 Checking the Tokenizer](./32-2.md#subsec-32-2-6)

</li>
<li>

[32.2.7 The Tokenizer and the Domain](./32-2.md#subsec-32-2-7)

</li>
</ul>
</li>
<li>

[32.3 Decoding Strategies](./32-3.md)

<ul>
<li>

[32.3.1 The Maximum Likelihood Sequence Is Not a Good Sequence](./32-3.md#subsec-32-3-1)

</li>
<li>

[32.3.2 The Geometry of Temperature, Top-$k$, and Top-$p$](./32-3.md#subsec-32-3-2)

</li>
<li>

[32.3.3 Repetition Penalties and Their Side Effects](./32-3.md#subsec-32-3-3)

</li>
<li>

[32.3.4 Tracing Decoding](./32-3.md#subsec-32-3-4)

</li>
<li>

[32.3.5 The Diversity–Quality Curve](./32-3.md#subsec-32-3-5)

</li>
<li>

[32.3.6 The Decoding Strategy Is Part of the Evaluation](./32-3.md#subsec-32-3-6)

</li>
<li>

[32.3.7 Deterministic Decoding Reduces Diversity to Zero](./32-3.md#subsec-32-3-7)

</li>
</ul>
</li>
<li>

[32.4 Exposure Bias and Teacher Forcing](./32-4.md)

<ul>
<li>

[32.4.1 The Mismatch Between Training and Inference](./32-4.md#subsec-32-4-1)

</li>
<li>

[32.4.2 Accumulation of Errors](./32-4.md#subsec-32-4-2)

</li>
<li>

[32.4.3 Mitigations](./32-4.md#subsec-32-4-3)

</li>
<li>

[32.4.4 Accumulation in a Markov Chain](./32-4.md#subsec-32-4-4)

</li>
<li>

[32.4.5 Degradation with Length](./32-4.md#subsec-32-4-5)

</li>
<li>

[32.4.6 The Debate over Its Size](./32-4.md#subsec-32-4-6)

</li>
<li>

[32.4.7 The Asymmetry Foreshadowed in Chapter&nbsp;13](./32-4.md#subsec-32-4-7)

</li>
</ul>
</li>
<li>

[32.5 Speculative Decoding and Parallel Verification](./32-5.md)

<ul>
<li>

[32.5.1 Draft and Verification](./32-5.md#subsec-32-5-1)

</li>
<li>

[32.5.2 Preserving the Distribution](./32-5.md#subsec-32-5-2)

</li>
<li>

[32.5.3 Expected Speedup](./32-5.md#subsec-32-5-3)

</li>
<li>

[32.5.4 Computing the Expected Number of Tokens](./32-5.md#subsec-32-5-4)

</li>
<li>

[32.5.5 Measuring the Actual Speedup](./32-5.md#subsec-32-5-5)

</li>
<li>

[32.5.6 The Speedup Comes from Memory Bandwidth](./32-5.md#subsec-32-5-6)

</li>
<li>

[32.5.7 Preserving the Distribution Does Not Mean Reproducibility](./32-5.md#subsec-32-5-7)

</li>
</ul>
</li>
<li>

[32.6 Constrained Decoding and Grammar Enforcement](./32-6.md)

<ul>
<li>

[32.6.1 Logit Masking](./32-6.md#subsec-32-6-1)

</li>
<li>

[32.6.2 A Constraint Is Not Conditioning](./32-6.md#subsec-32-6-2)

</li>
<li>

[32.6.3 Token Boundaries and Grammar Boundaries](./32-6.md#subsec-32-6-3)

</li>
<li>

[32.6.4 The FSM of a JSON Grammar](./32-6.md#subsec-32-6-4)

</li>
<li>

[32.6.5 Validity and Correctness](./32-6.md#subsec-32-6-5)

</li>
<li>

[32.6.6 Validity Is Guaranteed, Correctness Is Not](./32-6.md#subsec-32-6-6)

</li>
<li>

[32.6.7 Greedy Constraints Fall into Dead Ends](./32-6.md#subsec-32-6-7)

</li>
</ul>
</li>
<li>

[32.7 Autoregression and Diffusion in One Framework](./32-7.md)

<ul>
<li>

[32.7.1 The Order of Revealing Information](./32-7.md#subsec-32-7-1)

</li>
<li>

[32.7.2 Masked Diffusion Is the Bridge](./32-7.md#subsec-32-7-2)

</li>
<li>

[32.7.3 The Structure of Computation](./32-7.md#subsec-32-7-3)

</li>
<li>

[32.7.4 Finding the Crossover](./32-7.md#subsec-32-7-4)

</li>
<li>

[32.7.5 Same Data, Two Approaches](./32-7.md#subsec-32-7-5)

</li>
<li>

[32.7.6 The Unified View Is an Explanation, Not a Prescription](./32-7.md#subsec-32-7-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[autoregressive model](./32-1.md#idx-1)

</li>
<li>

[exposure bias](./32-4.md#idx-2)

</li>
<li>

[speculative decoding](./32-5.md#idx-4)

</li>
<li>

[teacher forcing](./32-4.md#idx-3)

</li>
</ul>

</div>
