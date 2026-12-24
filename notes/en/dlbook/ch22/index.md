---
title: "Chapter 22 Multimodality"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 22</span> Multimodality {#top}

<span class="dl-lettrine">S</span>o far, our representations have stayed within a single modality. This chapter deals with placing two signals of different nature, such as images and text, in a single space. The promise is attractive: once the two signals sit in the same coordinate system, images can be searched with text, and a classifier is made simply by writing the class names as sentences.

But what this chapter will confirm again and again is the exact size of that promise. <strong>The ‘shared space’ is a metaphor; what the outputs of the two encoders actually share is only as much as the objective enforces.</strong> With the alignment term alone, the space itself collapses to a point ([Section 22.1](./22-1.md)); the standard recipe of enlarging the batch works in exactly the opposite way in domains with few concepts ([Section 22.2](./22-2.md)); and the two modalities are already apart before training even begins ([Section 22.3](./22-3.md)). And in the last section, we show by measurement that <em>the assumption that a multimodal model uses both modalities</em> does not hold without verification.

The chapter is organized as follows. [Section 22.1](./22-1.md) formalizes the alignment objective and confirms collapse, and [Section 22.2](./22-2.md) covers the contrastive objective and batch composition of CLIP. [Section 22.3](./22-3.md) defines the phenomenon of the modality gap and asks what must be checked before declaring it a defect. [Section 22.4](./22-4.md) covers the discretization strategies that differ by modality and how that choice is itself an inductive bias, [Section 22.5](./22-5.md) the protocol problems of zero-shot evaluation, and [Section 22.6](./22-6.md) the trade-offs of when to fuse. [Section 22.7](./22-7.md) sets up the fourth control requirement of this part.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[22.1 The Objective of Shared-Space Alignment](./22-1.md)

<ul>
<li>

[22.1.1 Formalizing the Alignment Problem, and Three Approaches](./22-1.md#subsec-22-1-1)

</li>
<li>

[22.1.2 The Alignment Term Alone Collapses](./22-1.md#subsec-22-1-2)

</li>
<li>

[22.1.3 Confirming the Trivial Solution on Two-Modality Toy Data](./22-1.md#subsec-22-1-3)

</li>
<li>

[22.1.4 Reproducing the Collapse That Occurs with the Alignment Term Alone](./22-1.md#subsec-22-1-4)

</li>
<li>

[22.1.5 The Limits of the Shared-Space Metaphor](./22-1.md#subsec-22-1-5)

</li>
<li>

[22.1.6 Why the Noise Ratio of Paired Data Is Decisive](./22-1.md#subsec-22-1-6)

</li>
</ul>
</li>
<li>

[22.2 CLIP’s Contrastive Objective and Batch Composition](./22-2.md)

<ul>
<li>

[22.2.1 Symmetric InfoNCE and the Composition of In-Batch Negatives](./22-2.md#subsec-22-2-1)

</li>
<li>

[22.2.2 The Effect of Batch Size on Performance, and Why](./22-2.md#subsec-22-2-2)

</li>
<li>

[22.2.3 Where a Learnable Temperature Converges](./22-2.md#subsec-22-2-3)

</li>
<li>

[22.2.4 Computing the Minimum of the Loss under Perfect Alignment](./22-2.md#subsec-22-2-4)

</li>
<li>

[22.2.5 Sweeping the Batch Size to Draw the Zero-Shot Performance Curve](./22-2.md#subsec-22-2-5)

</li>
<li>

[22.2.6 False Negatives That Become Serious in Large Batches](./22-2.md#subsec-22-2-6)

</li>
<li>

[22.2.7 The Communication Cost That Large Batches Demand](./22-2.md#subsec-22-2-7)

</li>
</ul>
</li>
<li>

[22.3 The Modality Gap](./22-3.md)

<ul>
<li>

[22.3.1 The Definition of the Gap and Two Ways to Measure It](./22-3.md#subsec-22-3-1)

</li>
<li>

[22.3.2 A Gap That Already Exists at Random Initialization](./22-3.md#subsec-22-3-2)

</li>
<li>

[22.3.3 Why Retrieval Works Well Despite the Gap](./22-3.md#subsec-22-3-3)

</li>
<li>

[22.3.4 Estimating the Centroid Distance of the Outputs of Two Randomly Initialized Encoders](./22-3.md#subsec-22-3-4)

</li>
<li>

[22.3.5 How Performance Changes When the Gap Is Artificially Reduced](./22-3.md#subsec-22-3-5)

</li>
<li>

[22.3.6 Not Declaring the Gap a Defect](./22-3.md#subsec-22-3-6)

</li>
<li>

[22.3.7 Why the Gains of Gap-Mitigation Techniques Are Inconsistent](./22-3.md#subsec-22-3-7)

</li>
</ul>
</li>
<li>

[22.4 Audio, Video, and Tabular Modalities, and Tokenization](./22-4.md)

<ul>
<li>

[22.4.1 Discretization Strategies by Modality](./22-4.md#subsec-22-4-1)

</li>
<li>

[22.4.2 Tokenization Is an Inductive Bias](./22-4.md#subsec-22-4-2)

</li>
<li>

[22.4.3 The Trade-Off between Temporal Resolution and Computation](./22-4.md#subsec-22-4-3)

</li>
<li>

[22.4.4 Comparing Dimension and Information Content for Three Representations of the Same Data](./22-4.md#subsec-22-4-4)

</li>
<li>

[22.4.5 Comparing the Performance and Cost of Processing with Two Tokenizations](./22-4.md#subsec-22-4-5)

</li>
<li>

[22.4.6 Realistic Expectations for Tabular Data](./22-4.md#subsec-22-4-6)

</li>
<li>

[22.4.7 The Need for Normalization That Differs by Modality](./22-4.md#subsec-22-4-7)

</li>
</ul>
</li>
<li>

[22.5 Zero-Shot Classification, Retrieval, and Captioning](./22-5.md)

<ul>
<li>

[22.5.1 Constructing Classifier Weights from Text Prompts](./22-5.md#subsec-22-5-1)

</li>
<li>

[22.5.2 The Effect of Prompt Template Ensembles and Their Statistical Nature](./22-5.md#subsec-22-5-2)

</li>
<li>

[22.5.3 The Asymmetry between Retrieval and Classification](./22-5.md#subsec-22-5-3)

</li>
<li>

[22.5.4 An Example Where the Choice of Class Names Changes the Result](./22-5.md#subsec-22-5-4)

</li>
<li>

[22.5.5 The Variance of Zero-Shot Accuracy across Prompt Templates](./22-5.md#subsec-22-5-5)

</li>
<li>

[22.5.6 The Word Zero-Shot and Data Contamination](./22-5.md#subsec-22-5-6)

</li>
<li>

[22.5.7 If the Prompt Was Tuned, It Is Not Zero-Shot](./22-5.md#subsec-22-5-7)

</li>
</ul>
</li>
<li>

[22.6 When to Fuse: Early, Intermediate, and Late](./22-6.md)

<ul>
<li>

[22.6.1 The Definitions and Costs of the Three Points, and Their Correspondence with Condition Injection](./22-6.md#subsec-22-6-1)

</li>
<li>

[22.6.2 What the Timing of Mixing Determines](./22-6.md#subsec-22-6-2)

</li>
<li>

[22.6.3 Counting the Parameters of the Three Schemes](./22-6.md#subsec-22-6-3)

</li>
<li>

[22.6.4 The Performance and Missing-Modality Robustness of the Three Fusions](./22-6.md#subsec-22-6-4)

</li>
<li>

[22.6.5 The Explicit Trade-Off of Late Fusion](./22-6.md#subsec-22-6-5)

</li>
<li>

[22.6.6 Fusion Comparisons Must Match Parameters](./22-6.md#subsec-22-6-6)

</li>
</ul>
</li>
<li>

[22.7 When One Modality Dominates](./22-7.md)

<ul>
<li>

[22.7.1 The Definition of Collapse and the Diagnostic Procedure](./22-7.md#subsec-22-7-1)

</li>
<li>

[22.7.2 Three Causes](./22-7.md#subsec-22-7-2)

</li>
<li>

[22.7.3 Mitigation Techniques and the Assumptions of Each](./22-7.md#subsec-22-7-3)

</li>
<li>

[22.7.4 Designing a Protocol with Single-Modality Upper Bounds as Baselines](./22-7.md#subsec-22-7-4)

</li>
<li>

[22.7.5 Measuring the Actual Contribution by Ablations That Remove One Modality at a Time](./22-7.md#subsec-22-7-5)

</li>
<li>

[22.7.6 Verifying the Assumption That Both Modalities Are Used](./22-7.md#subsec-22-7-6)

</li>
<li>

[22.7.7 The Dataset Decides Which Modality Dominates](./22-7.md#subsec-22-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[linear separability](./22-3.md#idx-4)

</li>
<li>

[modality alignment](./22-1.md#idx-2)

</li>
<li>

[modality collapse](./22-7.md#idx-5)

</li>
<li>

[modality gap](./22-3.md#idx-3)

</li>
<li>

[multimodality](./22-1.md#idx-1)

</li>
</ul>

</div>
