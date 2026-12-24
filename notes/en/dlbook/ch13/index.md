---
title: "Chapter 13 Attention and Transformers"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 13</span> Attention and Transformers {#top}

<span class="dl-lettrine">W</span>e saw attention being born in the bottleneck of recurrence. This chapter promotes that first aid to the leading role. The claim of 2017 was simple: <strong>clear away recurrence altogether; a single operation that at every time step looks up the entire past by content is enough</strong>. The work of this chapter is to dissect that claim component by component: exactly what operation attention is (a relaxation of dictionary lookup), why we divide by $\sqrt{d}$ (one variance calculation), what multiple heads divide (a rearrangement of dimensions), where order information comes from (positional encoding), and why the transformer block assembled from these parts looks the way it does today. The last three sections are the shadows of this structure: the structural pathology of softmax (attention sinks), the temptation to read attention weights as explanations, and the habit of computing parameters, computation, and memory by hand<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup><sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> This chapter draws on [Section 2.3](../ch02/2-3.md) (cross-entropy and log-sum-exp), [Section 2.4](../ch02/2-4.md) (softmax and temperature), [Section 12.6](../ch12/12-6.md) (the origin of attention), and [Section 12.7](../ch12/12-7.md) (the asymmetry of parallelization). The notation follows [Appendix I](../apx-i/index.md), and in this chapter $T$ is the sequence length, $d$ the model width (the embedding dimension), and $h$ the number of heads. Temperature is not written as $T$, so there is no clash over $T$ ([Appendix I.10](../apx-i/i-10.md)).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> In this chapter ‘token’ is used as the customary word for an element of a sequence. For text a subword, for images a patch ([Section 11.8.6](../ch11/11-8.md#subsec-11-8-6)) is a token. Tokenization itself is the subject of [Chapter 19](../ch19/index.md).

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[13.1 Query, Key, Value: Differentiable Soft Retrieval](./13-1.md)

<ul>
<li>

[13.1.1 Attention Read as a Relaxation of Dictionary Lookup](./13-1.md#subsec-13-1-1)

</li>
<li>

[13.1.2 Proof of the Permutation Equivariance of Self-Attention](./13-1.md#subsec-13-1-2)

</li>
<li>

[13.1.3 Attention as Kernel Smoothing](./13-1.md#subsec-13-1-3)

</li>
<li>

[13.1.4 Hand Computation of the Attention Output in a Three-Token Example](./13-1.md#subsec-13-1-4)

</li>
<li>

[13.1.5 Minimal Implementation and Numerical Verification of Permutation Equivariance](./13-1.md#subsec-13-1-5)

</li>
<li>

[13.1.6 The Asymmetric Roles of the Three Projections](./13-1.md#subsec-13-1-6)

</li>
<li>

[13.1.7 Attention as a Set Operation and the Source of Order Information](./13-1.md#subsec-13-1-7)

</li>
<li>

[13.1.8 Hand Computation of Three-Token Attention with Asymmetric Projections](./13-1.md#subsec-13-1-8)

</li>
</ul>
</li>
<li>

[13.2 The Identity of the Scale Factor $\sqrt{d}$: Logit Variance and Softmax Saturation](./13-2.md)

<ul>
<li>

[13.2.1 Computing That the Variance of the Dot Product Is Proportional to the Dimension](./13-2.md#subsec-13-2-1)

</li>
<li>

[13.2.2 Logit Saturation and the Collapse of the Softmax Jacobian](./13-2.md#subsec-13-2-2)

</li>
<li>

[13.2.3 Hand Computation of the Logit Standard Deviation by Dimension](./13-2.md#subsec-13-2-3)

</li>
<li>

[13.2.4 Reproducing the Collapse of Attention Entropy When the Scale Is Removed](./13-2.md#subsec-13-2-4)

</li>
<li>

[13.2.5 The Initialization-Time Assumption on Which the Derivation Depends](./13-2.md#subsec-13-2-5)

</li>
<li>

[13.2.6 Norm Growth during Training and the Motivation for Query and Key Normalization](./13-2.md#subsec-13-2-6)

</li>
<li>

[13.2.7 Numerical Comparison of the Saturation Threshold and the Normalization Prescriptions](./13-2.md#subsec-13-2-7)

</li>
</ul>
</li>
<li>

[13.3 What Do Multiple Heads Divide?](./13-3.md)

<ul>
<li>

[13.3.1 Dimension Splitting and the Invariance of the Total Parameter Count](./13-3.md#subsec-13-3-1)

</li>
<li>

[13.3.2 Reading It as a Low-Rank Constraint per Head](./13-3.md#subsec-13-3-2)

</li>
<li>

[13.3.3 How to Verify the Interpretation of Distinct Subspaces](./13-3.md#subsec-13-3-3)

</li>
<li>

[13.3.4 Dimension per Head and the Rank Upper Bound as a Function of the Number of Heads](./13-3.md#subsec-13-3-4)

</li>
<li>

[13.3.5 The Redundancy Revealed by Head Pruning](./13-3.md#subsec-13-3-5)

</li>
<li>

[13.3.6 Overinterpretation of the Roles of Heads](./13-3.md#subsec-13-3-6)

</li>
<li>

[13.3.7 Variants That Reduce Only the Key and Value Heads, and Their Trade-Off](./13-3.md#subsec-13-3-7)

</li>
</ul>
</li>
<li>

[13.4 Position Information: Absolute, Relative, RoPE, and ALiBi](./13-4.md)

<ul>
<li>

[13.4.1 Unified Notation for the Four Schemes and the Axes of Classification](./13-4.md#subsec-13-4-1)

</li>
<li>

[13.4.2 The Linear Representation of Relative Shifts in Sinusoidal Encoding](./13-4.md#subsec-13-4-2)

</li>
<li>

[13.4.3 The Dot Product of Rotary Encoding Becomes a Function of Relative Position Alone](./13-4.md#subsec-13-4-3)

</li>
<li>

[13.4.4 The Extrapolation Property of Linear Biases and a Parameter-Free Design](./13-4.md#subsec-13-4-4)

</li>
<li>

[13.4.5 The Frequency Spectrum Seen through Rotation Angles and Wavelengths](./13-4.md#subsec-13-4-5)

</li>
<li>

[13.4.6 Comparing Extrapolation Performance beyond the Training Length](./13-4.md#subsec-13-4-6)

</li>
<li>

[13.4.7 Factors That Act Together on Extrapolation Performance](./13-4.md#subsec-13-4-7)

</li>
<li>

[13.4.8 What Context Extension by Base Adjustment Requires](./13-4.md#subsec-13-4-8)

</li>
<li>

[13.4.9 Extrapolation Seen through the Calculation of Rotation Angles and Distance Penalties](./13-4.md#subsec-13-4-9)

</li>
</ul>
</li>
<li>

[13.5 Causal Masking and Autoregressive Generation](./13-5.md)

<ul>
<li>

[13.5.1 The Definition of the Mask and the Pitfalls of Its Numerical Implementation](./13-5.md#subsec-13-5-1)

</li>
<li>

[13.5.2 Why a Single Forward Pass Gives the Loss at Every Position](./13-5.md#subsec-13-5-2)

</li>
<li>

[13.5.3 The Mask Matrix and the Visible Range of Each Position](./13-5.md#subsec-13-5-3)

</li>
<li>

[13.5.4 Reproducing How Omitting the Mask Lowers the Loss](./13-5.md#subsec-13-5-4)

</li>
<li>

[13.5.5 Diagnosing Bugs That Improve the Loss, and Sanity Checks](./13-5.md#subsec-13-5-5)

</li>
<li>

[13.5.6 The Problems Left by the Asymmetry between Training and Inference](./13-5.md#subsec-13-5-6)

</li>
</ul>
</li>
<li>

[13.6 Cross-Attention and Conditional Injection](./13-6.md)

<ul>
<li>

[13.6.1 Only the Source of the Query Differs](./13-6.md#subsec-13-6-1)

</li>
<li>

[13.6.2 The Cost and Expressive Power of Four Ways of Injecting Conditions](./13-6.md#subsec-13-6-2)

</li>
<li>

[13.6.3 The Masks of the Three Attentions in the Encoder–Decoder Structure](./13-6.md#subsec-13-6-3)

</li>
<li>

[13.6.4 Solving the Same Conditional Task in Three Ways](./13-6.md#subsec-13-6-4)

</li>
<li>

[13.6.5 Cost Linear in the Condition Length](./13-6.md#subsec-13-6-5)

</li>
<li>

[13.6.6 Where Later Parts Apply This Section](./13-6.md#subsec-13-6-6)

</li>
</ul>
</li>
<li>

[13.7 The Wall of Quadratic Complexity](./13-7.md)

<ul>
<li>

[13.7.1 Exact Calculation of Time and Memory Complexity](./13-7.md#subsec-13-7-1)

</li>
<li>

[13.7.2 Kernel Feature Substitution and Reordering by the Associative Law](./13-7.md#subsec-13-7-2)

</li>
<li>

[13.7.3 Exact Computation by Tiling and Online Softmax](./13-7.md#subsec-13-7-3)

</li>
<li>

[13.7.4 Sparse Patterns and the Information Each Preserves](./13-7.md#subsec-13-7-4)

</li>
<li>

[13.7.5 Derivation of the Numerically Stable Online Softmax Update](./13-7.md#subsec-13-7-5)

</li>
<li>

[13.7.6 Measuring Memory and Time as a Function of Length](./13-7.md#subsec-13-7-6)

</li>
<li>

[13.7.7 The Misconception That Lumps Approximate and Exact into One Category](./13-7.md#subsec-13-7-7)

</li>
<li>

[13.7.8 The Gap between Theoretical Complexity and Measured Speed](./13-7.md#subsec-13-7-8)

</li>
<li>

[13.7.9 Computing the Quadratic Cost and the Fixed-State Budget](./13-7.md#subsec-13-7-9)

</li>
</ul>
</li>
<li>

[13.8 Anatomy of the Transformer Block](./13-8.md)

<ul>
<li>

[13.8.1 The Complete Formulation of the Block and a Table of Sources by Part](./13-8.md#subsec-13-8-1)

</li>
<li>

[13.8.2 Decomposition into Token Mixing and Channel Mixing](./13-8.md#subsec-13-8-2)

</li>
<li>

[13.8.3 Computing the Expansion Ratio and the Allocation of Parameters](./13-8.md#subsec-13-8-3)

</li>
<li>

[13.8.4 Deriving the Total Parameter Count of a Given Configuration](./13-8.md#subsec-13-8-4)

</li>
<li>

[13.8.5 Contributions Measured by Removing Parts Layer by Layer](./13-8.md#subsec-13-8-5)

</li>
<li>

[13.8.6 The Status of the Residual Stream Metaphor](./13-8.md#subsec-13-8-6)

</li>
<li>

[13.8.7 How Block Details Change Stability](./13-8.md#subsec-13-8-7)

</li>
</ul>
</li>
<li>

[13.9 Attention Sinks and the Pathology of Softmax](./13-9.md)

<ul>
<li>

[13.9.1 The Structural Cause Created by the Sum-to-One Constraint](./13-9.md#subsec-13-9-1)

</li>
<li>

[13.9.2 The Concentration of Attention Mass and Its Functional Interpretation](./13-9.md#subsec-13-9-2)

</li>
<li>

[13.9.3 What Each of the Three Remedies Fixes](./13-9.md#subsec-13-9-3)

</li>
<li>

[13.9.4 Observing Attention Sinks and an Experiment Evicting the First Token](./13-9.md#subsec-13-9-4)

</li>
<li>

[13.9.5 Real Constraints Appearing in Quantization and Cache Eviction](./13-9.md#subsec-13-9-5)

</li>
<li>

[13.9.6 Why Sinks Should Not Be Interpreted as Attention](./13-9.md#subsec-13-9-6)

</li>
</ul>
</li>
<li>

[13.10 Reading the MLP Layer as Key–Value Memory](./13-10.md)

<ul>
<li>

[13.10.1 The Rows of the Input Weights and the Columns of the Output Weights](./13-10.md#subsec-13-10-1)

</li>
<li>

[13.10.2 The Correspondence with Linear Associative Memory, and the Capacity Limit](./13-10.md#subsec-13-10-2)

</li>
<li>

[13.10.3 Calculating the Orthogonality of Keys and Interference](./13-10.md#subsec-13-10-3)

</li>
<li>

[13.10.4 Finding Inputs That Maximally Activate a Particular Neuron](./13-10.md#subsec-13-10-4)

</li>
<li>

[13.10.5 The Tidy Key–Value Picture That Superposition Breaks](./13-10.md#subsec-13-10-5)

</li>
<li>

[13.10.6 The Basis of Model Editing and the Flaws of Its Evaluation](./13-10.md#subsec-13-10-6)

</li>
</ul>
</li>
<li>

[13.11 Attention Weights Are Not Explanations](./13-11.md)

<ul>
<li>

[13.11.1 The Existence of Alternative Attention Distributions That Preserve the Prediction](./13-11.md#subsec-13-11-1)

</li>
<li>

[13.11.2 The Low Correlation between Attention Weights and Gradient-Based Attribution](./13-11.md#subsec-13-11-2)

</li>
<li>

[13.11.3 The Simplest Rebuttal: The Size of the Value Vectors Is Ignored](./13-11.md#subsec-13-11-3)

</li>
<li>

[13.11.4 Conditions under Which They Are of Limited Use](./13-11.md#subsec-13-11-4)

</li>
<li>

[13.11.5 Reproducing the Optimization That Changes the Distribution While Keeping the Prediction Fixed](./13-11.md#subsec-13-11-5)

</li>
<li>

[13.11.6 The Two Sides of the Debate and the Range of Agreement](./13-11.md#subsec-13-11-6)

</li>
<li>

[13.11.7 Sanity Checks and the Bridge to Mechanistic Interpretation](./13-11.md#subsec-13-11-7)

</li>
</ul>
</li>
<li>

[13.12 Computing Parameters, Computation, and the Key–Value Cache](./13-12.md)

<ul>
<li>

[13.12.1 Deriving the Parameter-Count Formula and the Discarded Terms](./13-12.md#subsec-13-12-1)

</li>
<li>

[13.12.2 The Training-Computation Formula and the Multiple for Forward and Backward Passes](./13-12.md#subsec-13-12-2)

</li>
<li>

[13.12.3 Deriving the Size of the Key–Value Cache and the Effect of Head Sharing](./13-12.md#subsec-13-12-3)

</li>
<li>

[13.12.4 Reproducing the Parameter Counts of Public Models with the Formula](./13-12.md#subsec-13-12-4)

</li>
<li>

[13.12.5 A Calculator That Outputs the Budget When the Architecture Is Input](./13-12.md#subsec-13-12-5)

</li>
<li>

[13.12.6 When the Small Terms Are Not Small](./13-12.md#subsec-13-12-6)

</li>
<li>

[13.12.7 The Later Parts Built on These Calculations](./13-12.md#subsec-13-12-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[attention](./13-1.md#idx-1)

</li>
<li>

[causal mask](./13-5.md#idx-5)

</li>
<li>

[cross-attention](./13-6.md#idx-6)

</li>
<li>

[multi-head attention](./13-3.md#idx-3)

</li>
<li>

[relative shift](./13-4.md#idx-4)

</li>
<li>

[self-attention](./13-1.md#idx-2)

</li>
</ul>

</div>
