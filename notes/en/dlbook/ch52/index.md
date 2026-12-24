---
title: "Chapter 52 Privacy and Memorization"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 52</span> Privacy and Memorization {#top}

<span class="dl-lettrine">I</span>f the previous chapter asked “who bears the harm?”, this chapter asks “what leaks out?” And the two questions pull in opposite directions on the same data. <strong>Measuring fairness requires collecting protected attributes, protecting privacy requires erasing what is rare, and what is rare is precisely the minority group.</strong>

The principle of measurement is the same throughout this part: <strong>we measure only where the true value is known.</strong> Because we decide who was in the training set, we know the right answer for the attack, and because we plant the secrets to be memorized, we also know the right answer for extraction. On that basis we separate “looks safe” from “is safe.”

There is one pattern this chapter confirms again and again. <strong>In privacy, the average says almost nothing.</strong> Even when the average attack accuracy is $51\%$, a few samples are identified with certainty, and even when the average loss of accuracy is small, that loss concentrates on one group.

The order is as follows. We set up an attack that measures what leaks ([Section 52.1](./52-1.md)), look at attacks that extract whole sentences ([Section 52.2](./52-2.md)), define the language of guarantees ([Section 52.3](./52-3.md)), pay the price of putting that guarantee into training ([Section 52.4](./52-4.md)), and finally put three goals into a single design ([Section 52.5](./52-5.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that runs through this chapter</div>

<strong>Privacy risk lies not in the average but in the tail, a guarantee is about the worst case, and the moment one is restated as the other, the discussion collapses.</strong>

</div>

## A Map of This Chapter {#s-1}

<div class="dl-table" id="tab-52-0-master">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 52.1</span> Two attacks, one guarantee, one price, one design. The measured values come from the notebooks in the text.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Section</strong>

</th><th style="text-align:left">

<strong>What it asks</strong>

</th><th style="text-align:left">

<strong>Measured by</strong>

</th><th style="text-align:left">

<strong>Measured in this chapter</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

[Section 52.1](./52-1.md)

</td><td style="text-align:left">

was this sample used for training?

</td><td style="text-align:left">

TPR@low-FPR

</td><td style="text-align:left">

balanced accuracy $0.6450$, yet TPR@$0.1\%$ is $12$ times chance

</td></tr>
<tr><td style="text-align:left">

[Section 52.2](./52-2.md)

</td><td style="text-align:left">

can this sentence be extracted?

</td><td style="text-align:left">

exposure

</td><td style="text-align:left">

rank $1$ at $16$ duplicates

</td></tr>
<tr><td style="text-align:left">

[Section 52.3](./52-3.md)

</td><td style="text-align:left">

what is guaranteed?

</td><td style="text-align:left">

$(\varepsilon,\delta)$

</td><td style="text-align:left">

at $\varepsilon{=}8$, posterior bound $0.9997$

</td></tr>
<tr><td style="text-align:left">

[Section 52.4](./52-4.md)

</td><td style="text-align:left">

what does the guarantee cost?

</td><td style="text-align:left">

accuracy, per group

</td><td style="text-align:left">

at $\nu{=}15$, the rare cluster is hurt $2.2$ times as much

</td></tr>
<tr><td style="text-align:left">

[Section 52.5](./52-5.md)

</td><td style="text-align:left">

what should be chosen?

</td><td style="text-align:left">

three axes

</td><td style="text-align:left">

data minimization makes the gap $3.2$ times larger

</td></tr>
</tbody>
</table>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[52.1 Membership Inference Attacks](./52-1.md)

<ul>
<li>

[52.1.1 Formalizing the Attack](./52-1.md#subsec-52-1-1)

</li>
<li>

[52.1.2 Families of Attack Methods](./52-1.md#subsec-52-1-2)

</li>
<li>

[52.1.3 Evaluation Must Be Done at Low False Positive Rates](./52-1.md#subsec-52-1-3)

</li>
<li>

[52.1.4 Computing How Balanced Accuracy Underestimates Risk](./52-1.md#subsec-52-1-4)

</li>
<li>

[52.1.5 Implementing LiRA and Drawing the Curve](./52-1.md#subsec-52-1-5)

</li>
<li>

[52.1.6 An Average Accuracy of 51% Does Not Mean Safety](./52-1.md#subsec-52-1-6)

</li>
<li>

[52.1.7 Overfitting and Vulnerability Are Correlated but Not the Same](./52-1.md#subsec-52-1-7)

</li>
</ul>
</li>
<li>

[52.2 Extracting Training Data](./52-2.md)

<ul>
<li>

[52.2.1 Formalizing Extraction Attacks, and Exposure](./52-2.md#subsec-52-2-1)

</li>
<li>

[52.2.2 The Effects of Duplication and Model Size](./52-2.md#subsec-52-2-2)

</li>
<li>

[52.2.3 The Verification Problem — Checking Requires the Training Data](./52-2.md#subsec-52-2-3)

</li>
<li>

[52.2.4 Estimating the Relationship between Duplication and Memorization](./52-2.md#subsec-52-2-4)

</li>
<li>

[52.2.5 Planting Duplicated Data and Measuring Extractability](./52-2.md#subsec-52-2-5)

</li>
<li>

[52.2.6 Deduplication Is the Most Effective Mitigation](./52-2.md#subsec-52-2-6)

</li>
<li>

[52.2.7 Extractability Is a Lower-Bound Measurement](./52-2.md#subsec-52-2-7)

</li>
</ul>
</li>
<li>

[52.3 Differential Privacy: Definition and Interpretation](./52-3.md)

<ul>
<li>

[52.3.1 The Definition and Neighboring Datasets](./52-3.md#subsec-52-3-1)

</li>
<li>

[52.3.2 Composition and the Exhaustion of the Privacy Budget](./52-3.md#subsec-52-3-2)

</li>
<li>

[52.3.3 Interpreting the Value of $\varepsilon$](./52-3.md#subsec-52-3-3)

</li>
<li>

[52.3.4 Deriving the Noise Scale from the Sensitivity](./52-3.md#subsec-52-3-4)

</li>
<li>

[52.3.5 Measuring the Trade-Off between $\varepsilon$ and Error](./52-3.md#subsec-52-3-5)

</li>
<li>

[52.3.6 DP Does Not Mean “No One Can Be Identified”](./52-3.md#subsec-52-3-6)

</li>
<li>

[52.3.7 The Large $\varepsilon$ of Practice Carries a Weak Theoretical Guarantee](./52-3.md#subsec-52-3-7)

</li>
</ul>
</li>
<li>

[52.4 DP-SGD and Its Price](./52-4.md)

<ul>
<li>

[52.4.1 The Algorithm](./52-4.md#subsec-52-4-1)

</li>
<li>

[52.4.2 Privacy Accounting](./52-4.md#subsec-52-4-2)

</li>
<li>

[52.4.3 Computational Cost](./52-4.md#subsec-52-4-3)

</li>
<li>

[52.4.4 Deriving the Relationship between the Clipping Threshold and the Noise Scale](./52-4.md#subsec-52-4-4)

</li>
<li>

[52.4.5 Sweeping $\varepsilon$ to Measure the Overall and Minority-Group Degradation Separately](./52-4.md#subsec-52-4-5)

</li>
<li>

[52.4.6 DP-SGD Is Especially Harsh on the Long Tail](./52-4.md#subsec-52-4-6)

</li>
<li>

[52.4.7 Comparisons without Controlled Hyperparameters Are Meaningless](./52-4.md#subsec-52-4-7)

</li>
</ul>
</li>
<li>

[52.5 Privacy, Utility, and Fairness in Practical Design](./52-5.md)

<ul>
<li>

[52.5.1 Trade-Offs among the Three Goals](./52-5.md#subsec-52-5-1)

</li>
<li>

[52.5.2 Alternative Approaches and What Each Actually Guarantees](./52-5.md#subsec-52-5-2)

</li>
<li>

[52.5.3 The Privacy of Synthetic Data Is Not Automatically Guaranteed](./52-5.md#subsec-52-5-3)

</li>
<li>

[52.5.4 An Exercise in Stating the Threat Model and Choosing a Defense](./52-5.md#subsec-52-5-4)

</li>
<li>

[52.5.5 A Dashboard That Measures the Three Metrics Together](./52-5.md#subsec-52-5-5)

</li>
<li>

[52.5.6 Where the Claim “We Anonymized It” Collapses](./52-5.md#subsec-52-5-6)

</li>
<li>

[52.5.7 The Sentence That Closes Part&nbsp;8](./52-5.md#subsec-52-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[advanced composition](./52-3.md#idx-8)

</li>
<li>

[differential privacy](./52-3.md#idx-5)

</li>
<li>

[DP-SGD](./52-4.md#idx-10)

</li>
<li>

[exposure](./52-2.md#idx-4)

</li>
<li>

[federated learning](./52-5.md#idx-13)

</li>
<li>

[Laplace mechanism](./52-3.md#idx-9)

</li>
<li>

[LiRA](./52-1.md#idx-3)

</li>
<li>

[membership inference](./52-1.md#idx-1)

</li>
<li>

[neighboring datasets](./52-3.md#idx-6)

</li>
<li>

[per-sample gradient clipping](./52-4.md#idx-11)

</li>
<li>

[privacy accounting](./52-4.md#idx-12)

</li>
<li>

[privacy budget](./52-3.md#idx-7)

</li>
<li>

[shadow model](./52-1.md#idx-2)

</li>
<li>

[synthetic data](./52-5.md#idx-14)

</li>
</ul>

</div>
