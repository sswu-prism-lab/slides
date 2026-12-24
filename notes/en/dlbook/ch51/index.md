---
title: "Chapter 51 Fairness and Bias"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 51</span> Fairness and Bias {#top}

<span class="dl-lettrine">T</span>his chapter is the only one in this book that confronts head-on <strong>a question that technology cannot answer</strong>. The five preceding chapters asked “what is true?” Here “what is right?” mixes in, and the moment the two are confused, the discussion collapses.

So this chapter keeps one discipline to the end. <strong>It separates technical facts from normative judgments, paragraph by paragraph.</strong> What a metric means, which metrics cannot hold at the same time, and what an intervention changes are answered by computation. <em>Which metric should be chosen</em> is not answered by computation, and this chapter does not answer that question.

The principle of measurement is the same as in [Chapter 50](../ch50/index.md): <strong>we measure only where the true value is known.</strong> Because we generate the data ourselves, we know the true qualification $U$, we know how the observed label $Y$ departs from $U$, and we know the true posterior probability $P(Y=1\mid x,a)$ analytically. On that basis we decide whether “the metrics disagreeing” is a defect of the model or a property of the problem setting.

The order is as follows. We define the metrics ([Section 51.1](./51-1.md)), prove that they cannot hold simultaneously ([Section 51.2](./51-2.md)), trace where bias comes in ([Section 51.3](./51-3.md)), divide mitigation techniques into three stages ([Section 51.4](./51-4.md)), deal with the worst group ([Section 51.5](./51-5.md)), and finally look at where fairness collides with other goals ([Section 51.6](./51-6.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that runs through this chapter</div>

<strong>Fairness is not a single property but several mutually exclusive demands, and which of them to choose is decided not by technology but by policy.</strong> What this chapter provides is <em>a tool for measuring the price of that choice precisely</em>, not the choice itself.

</div>

## A Map of This Chapter {#s-1}

<figure class="dl-fig dl-fig-wide" id="fig-51-0-map">
<img src="./img/tikz_ch51_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">Figure 51.1</span> The four questions that the single word “fairness” points to, and the section that deals with each.

</figcaption>
</figure>

<div class="dl-table" id="tab-51-0-master">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 51.1</span> The three families covered in this chapter. The measured values come from the notebooks in the text.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Family</strong>

</th><th style="text-align:left">

<strong>Condition</strong>

</th><th style="text-align:left">

<strong>Other names</strong>

</th><th style="text-align:left">

<strong>Value</strong>

</th><th style="text-align:left">

<strong>Premise</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

independence

</td><td style="text-align:left">

$\hat Y\mathrel{\perp\mkern-10mu\perp} A$

</td><td style="text-align:left">

demographic parity

</td><td style="text-align:left">

$0.2772$

</td><td style="text-align:left">

base-rate differences are unjust

</td></tr>
<tr><td style="text-align:left">

separation

</td><td style="text-align:left">

$\hat Y\mathrel{\perp\mkern-10mu\perp} A\mid Y$

</td><td style="text-align:left">

equalized odds, equal opportunity

</td><td style="text-align:left">

$0.0089$

</td><td style="text-align:left">

the label $Y$ is legitimate

</td></tr>
<tr><td style="text-align:left">

sufficiency

</td><td style="text-align:left">

$Y\mathrel{\perp\mkern-10mu\perp} A\mid\hat Y$

</td><td style="text-align:left">

predictive parity, calibration

</td><td style="text-align:left">

$0.0584$

</td><td style="text-align:left">

a score must mean the same in every group

</td></tr>
<tr><td style="text-align:left">

individual

</td><td style="text-align:left">

$|f(x)-f(x')|\leq L\,d(x,x')$

</td><td style="text-align:left">

Lipschitz fairness

</td><td style="text-align:left">

varies with the metric

</td><td style="text-align:left">

a similarity metric is given

</td></tr>
</tbody>
</table>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[51.1 What Should We Call Fair?](./51-1.md)

<ul>
<li>

[51.1.1 Precise Definitions of the Three Families](./51-1.md#subsec-51-1-1)

</li>
<li>

[51.1.2 The Normative Position Each Metric Presupposes](./51-1.md#subsec-51-1-2)

</li>
<li>

[51.1.3 Individual Fairness and the Similarity Metric It Requires](./51-1.md#subsec-51-1-3)

</li>
<li>

[51.1.4 Computing Each Metric from the Confusion Matrix](./51-1.md#subsec-51-1-4)

</li>
<li>

[51.1.5 Evaluating the Same Model with the Three Metrics Splits the Verdict](./51-1.md#subsec-51-1-5)

</li>
<li>

[51.1.6 The Definition of the Protected Attribute Is Itself a Social Construct](./51-1.md#subsec-51-1-6)

</li>
<li>

[51.1.7 What This Chapter Provides and What It Does Not](./51-1.md#subsec-51-1-7)

</li>
</ul>
</li>
<li>

[51.2 The Incompatibility Theorem](./51-2.md)

<ul>
<li>

[51.2.1 Statement and Proof of the Theorem](./51-2.md#subsec-51-2-1)

</li>
<li>

[51.2.2 Exceptional Conditions](./51-2.md#subsec-51-2-2)

</li>
<li>

[51.2.3 The Practical Implication That a Choice Is Unavoidable](./51-2.md#subsec-51-2-3)

</li>
<li>

[51.2.4 Checking the Theorem Directly When Base Rates Differ](./51-2.md#subsec-51-2-4)

</li>
<li>

[51.2.5 Sweeping the Base-Rate Difference to Confirm It Numerically](./51-2.md#subsec-51-2-5)

</li>
<li>

[51.2.6 The Theorem Is Not a Failure of Mitigation Techniques](./51-2.md#subsec-51-2-6)

</li>
<li>

[51.2.7 The Structure of the Recidivism-Prediction Debate](./51-2.md#subsec-51-2-7)

</li>
</ul>
</li>
<li>

[51.3 Tracing the Sources of Bias](./51-3.md)

<ul>
<li>

[51.3.1 A Classification of Sources](./51-3.md#subsec-51-3-1)

</li>
<li>

[51.3.2 At Which Stage Can One Intervene?](./51-3.md#subsec-51-3-2)

</li>
<li>

[51.3.3 When the Labels Themselves Are Biased](./51-3.md#subsec-51-3-3)

</li>
<li>

[51.3.4 The Order for Pinning Down the Source from How the Metrics Move](./51-3.md#subsec-51-3-4)

</li>
<li>

[51.3.5 Injecting Each Source and Measuring the Downstream Metrics Separately](./51-3.md#subsec-51-3-5)

</li>
<li>

[51.3.6 Fixing the Model Cannot Fix Bias in the Data](./51-3.md#subsec-51-3-6)

</li>
<li>

[51.3.7 The Tension That Measuring Bias Requires Collecting Protected Attributes](./51-3.md#subsec-51-3-7)

</li>
</ul>
</li>
<li>

[51.4 Three Stages of Mitigation](./51-4.md)

<ul>
<li>

[51.4.1 The Three Stages and the Access They Require](./51-4.md#subsec-51-4-1)

</li>
<li>

[51.4.2 The Optimality of Post-Processing](./51-4.md#subsec-51-4-2)

</li>
<li>

[51.4.3 Practical Constraints of Each Stage](./51-4.md#subsec-51-4-3)

</li>
<li>

[51.4.4 Achieving Equal Opportunity with Group-Specific Thresholds](./51-4.md#subsec-51-4-4)

</li>
<li>

[51.4.5 Drawing Fairness–Accuracy Curves with the Three Stages](./51-4.md#subsec-51-4-5)

</li>
<li>

[51.4.6 Some Jurisdictions Prohibit Group-Specific Thresholds](./51-4.md#subsec-51-4-6)

</li>
<li>

[51.4.7 Mitigating One Metric Worsens Others](./51-4.md#subsec-51-4-7)

</li>
</ul>
</li>
<li>

[51.5 Subgroup Performance and Worst-Group Optimization](./51-5.md)

<ul>
<li>

[51.5.1 Formulating Group DRO](./51-5.md#subsec-51-5-1)

</li>
<li>

[51.5.2 When Groups Are Not Given](./51-5.md#subsec-51-5-2)

</li>
<li>

[51.5.3 The Same Problem as Shortcut Learning](./51-5.md#subsec-51-5-3)

</li>
<li>

[51.5.4 Confirming That the Objective Is a Minimax Problem](./51-5.md#subsec-51-5-4)

</li>
<li>

[51.5.5 Comparing the Worst-Group Performance of ERM and Group DRO](./51-5.md#subsec-51-5-5)

</li>
<li>

[51.5.6 Worst-Group Optimization Sacrifices the Average](./51-5.md#subsec-51-5-6)

</li>
<li>

[51.5.7 How the Groups Are Split Decides the Conclusion](./51-5.md#subsec-51-5-7)

</li>
</ul>
</li>
<li>

[51.6 When Fairness Collides with Other Goals](./51-6.md)

<ul>
<li>

[51.6.1 Trade-Offs among Three Axes](./51-6.md#subsec-51-6-1)

</li>
<li>

[51.6.2 DP Lowers Minority-Group Performance Disproportionately](./51-6.md#subsec-51-6-2)

</li>
<li>

[51.6.3 Causal Fairness — Which Path Is Discrimination?](./51-6.md#subsec-51-6-3)

</li>
<li>

[51.6.4 Designing Experiments That Quantify the Trade-Offs among Three Goals](./51-6.md#subsec-51-6-4)

</li>
<li>

[51.6.5 A Dashboard That Measures the Three Metrics Together](./51-6.md#subsec-51-6-5)

</li>
<li>

[51.6.6 Laying Out the Technical Trade-Offs Does Not Settle the Normative Choice](./51-6.md#subsec-51-6-6)

</li>
<li>

[51.6.7 Documentation Is the Minimum Requirement](./51-6.md#subsec-51-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[adversarial removal](./51-4.md#idx-10)

</li>
<li>

[base rate](./51-1.md#idx-4)

</li>
<li>

[causal fairness](./51-6.md#idx-14)

</li>
<li>

[Chouldechova’s identity](./51-2.md#idx-5)

</li>
<li>

[equal opportunity](./51-3.md#idx-9)

</li>
<li>

[equalized odds](./51-2.md#idx-7)

</li>
<li>

[group DRO](./51-5.md#idx-12)

</li>
<li>

[group-specific thresholds](./51-4.md#idx-11)

</li>
<li>

[incompatibility of fairness criteria](./51-2.md#idx-8)

</li>
<li>

[individual fairness](./51-1.md#idx-3)

</li>
<li>

[Lipschitz fairness](./51-1.md#idx-2)

</li>
<li>

[predictive parity](./51-2.md#idx-6)

</li>
<li>

[protected attribute](./51-1.md#idx-1)

</li>
<li>

[worst-group performance](./51-5.md#idx-13)

</li>
</ul>

</div>
