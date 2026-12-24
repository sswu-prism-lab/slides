---
title: "Appendix G Reproducibility Casebook"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Appendix G</span> Reproducibility Casebook {#top}

In its main text this book <em>also includes explanations that have been retracted or narrowed in scope</em>. This appendix gathers that record.

The thirteen cases gathered here all have the same shape. <em>An impressive result becomes known first, the actual factor that produced it comes to light later, and that factor usually does not appear in the narrative of the original paper.</em> None of the thirteen is a fabrication, and most can hardly even be called carelessness on the authors’ part. The list of things to check simply did not exist at the time. Making that list is the purpose of this appendix.

There are two ways to use this appendix. First, when reading a paper, go over whether it passes the eight items of [Section G.2](./g-2.md). Second, when writing up one’s own results, go over one’s own manuscript against the same items. The second is harder and more valuable.

<div class="dl-box dl-kaobox">
<div class="dl-box-title">What this appendix does not do</div>

<strong>This appendix is not a trial.</strong> No case is included here in order to blame its authors. And in <em>every</em> case, without the original study there would have been no follow-up verification either. This book includes the cases for one reason—<strong>the people who will produce the next case are the readers of this book.</strong>

</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[G.1 The List of Thirteen](./g-1.md)

<ul>
</ul>
</li>
<li>

[G.2 The Eight-Item Reproducibility Checklist](./g-2.md)

<ul>
</ul>
</li>
<li>

[G.3 Records of the Thirteen Cases](./g-3.md)

<ul>
<li>

[G.3.1 Case 1—The Internal Covariate Shift Explanation of Batch Normalization](./g-3.md#subsec-app-repro-01)

</li>
<li>

[G.3.2 Case 2—Confusing Architecture Improvements with Training Recipe Improvements](./g-3.md#subsec-app-repro-02)

</li>
<li>

[G.3.3 Case 3—Inverse-Relation Leakage in Knowledge Graph Benchmarks](./g-3.md#subsec-app-repro-03)

</li>
<li>

[G.3.4 Case 4—The Practice of Excluding Query Words in Embedding Analogies](./g-3.md#subsec-app-repro-04)

</li>
<li>

[G.3.5 Case 5—The Role of Normalization in Preventing Collapse](./g-3.md#subsec-app-repro-05)

</li>
<li>

[G.3.6 Case 6—Reinterpreting the Gains of Meta-Learning](./g-3.md#subsec-app-repro-06)

</li>
<li>

[G.3.7 Case 7—Large-Scale Reevaluation of the Differences Among GAN Methods](./g-3.md#subsec-app-repro-07)

</li>
<li>

[G.3.8 Case 8—The Debate over the Compression Phase of the Information Bottleneck](./g-3.md#subsec-app-repro-08)

</li>
<li>

[G.3.9 Case 9—Retesting the Claim of “Scale-Free” Networks](./g-3.md#subsec-app-repro-09)

</li>
<li>

[G.3.10 Case 10—Attribution Methods Failing Sanity Checks](./g-3.md#subsec-app-repro-10)

</li>
<li>

[G.3.11 Case 11—Defenses That Fell to Adaptive Attacks](./g-3.md#subsec-app-repro-11)

</li>
<li>

[G.3.12 Case 12—Methods That Did Not Beat the Baseline in Domain Generalization](./g-3.md#subsec-app-repro-12)

</li>
<li>

[G.3.13 Case 13—The Rewinding Revision of the Lottery Ticket Hypothesis](./g-3.md#subsec-app-repro-13)

</li>
</ul>
</li>
<li>

[G.4 Correspondence Between Cases and Checklist Items](./g-4.md)

<ul>
</ul>
</li>
<li>

[G.5 What the Distribution of Types Says](./g-5.md)

<ul>
</ul>
</li>
<li>

[G.6 The Structure Shared by the Thirteen](./g-6.md)

<ul>
</ul>
</li>
<li>

[G.7 Distinguishing “It Was Wrong” from “Its Scope Was Narrow”](./g-7.md)

<ul>
</ul>
</li>
<li>

[G.8 This List Is a Lower Bound](./g-8.md)

<ul>
</ul>
</li>
<li>

[G.9 How to Use This Appendix](./g-9.md)

<ul>
</ul>
</li>
</ul>

</div>
