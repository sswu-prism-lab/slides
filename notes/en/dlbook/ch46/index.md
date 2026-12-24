---
title: "Chapter 46 Attribution and Explanation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 46</span> Attribution and Explanation {#top}

<span class="dl-lettrine">W</span>hen a model gets something right, the question that follows is almost always the same: <em>why did it answer that way?</em> This chapter deals with the tools that try to answer that question, and at the same time measures <strong>the gap between what those tools claim to answer and what they actually answer</strong>.

Here we set down the sentence that runs through all of Part&nbsp;8.

<div class="dl-box dl-kaobox">
<div class="dl-box-title">What Part 8 sets up</div>

<strong>Trustworthiness is not a single metric but a set of goals, and stating the trade-offs among them is the minimum requirement.</strong> Interpretation, robustness, uncertainty, fairness, and privacy each measure something different, and places where raising one lowers another appear again and again. This part is a discipline of writing those trade-offs down instead of hiding them. [Section 52.5.7](../ch52/52-5.md#subsec-52-5-7) returns to this sentence.

</div>

This part has one more reporting discipline. <strong>Technical facts and normative judgments are written in separate paragraphs.</strong> This book says “what can be done” and “what is traded off,” and leaves “what ought to be done” to the reader and the reader’s community.

<div class="dl-table" id="tab-46-1-1-grade">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 46.1</span> The reporting grades of Part&nbsp;8: what must come with a claim before it can be made. The three markers recur throughout Part&nbsp;8.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Marker</strong>

</th><th style="text-align:left">

<strong>Meaning</strong>

</th><th style="text-align:left">

<strong>Where in this chapter</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

<span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:left">

a claim does not stand unless compared with random and trivial baselines

</td><td style="text-align:left">

[Section 46.7](./46-7.md) faithfulness curves

</td></tr>
<tr><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:left">

without stating the choices (baseline, quadrature rule, removal scheme), the result does not reproduce

</td><td style="text-align:left">

[Section 46.2](./46-2.md), [Section 46.3](./46-3.md), [Section 46.4](./46-4.md)

</td></tr>
<tr><td style="text-align:left">

<span style="color:#D55E00"><strong>&#91;Intervention&#93;</strong></span>

</td><td style="text-align:left">

observation alone does not support the claim; an intervention is needed

</td><td style="text-align:left">

[Section 46.4.7](./46-4.md#subsec-46-4-7)

</td></tr>
</tbody>
</table>
</div>

The exposition of this chapter rests on one device: <strong>we build a task whose answer we know.</strong> We place a 3$\times$&#8203;3 blob in each of the four quadrants of a 16$\times$&#8203;16 image and set the label <em>by the sign of the blob in quadrant&nbsp;0 alone</em> (the quadrants are numbered Q0–Q3). The other three are distractors. Then the “correct attribution” is defined exactly by nine pixels, and attribution methods can be scored not by plausibility but by <em>hit rate</em>. Most of the numbers in this chapter come from that task. [Section 46.4.4](./46-4.md#subsec-46-4-4), [Section 46.4.5](./46-4.md#subsec-46-4-5), and [Section 46.6.5](./46-6.md#subsec-46-6-5) use other tasks.

The steps are as follows. We start from the simplest family, the gradients ([Section 46.1](./46-1.md)), repair it with axioms ([Section 46.2](./46-2.md)), expose the choice those axioms were hiding ([Section 46.3](./46-3.md)), look at the problem from the viewpoint of allocation theory ([Section 46.4](./46-4.md)), compare tools that differ from architecture to architecture ([Section 46.5](./46-5.md)), treat counterfactuals as another form of explanation ([Section 46.6](./46-6.md)), and in the last two sections set up <strong>how all of this is to be scored</strong> ([Section 46.7](./46-7.md), [Section 46.8](./46-8.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[46.1 Gradients and Gradient$\times$Input](./46-1.md)

<ul>
<li>

[46.1.1 Distinguishing Attribution, Explanation, and Interpretation](./46-1.md#subsec-46-1-1)

</li>
<li>

[46.1.2 Gradient Attribution as the Coefficients of a Local Linear Approximation](./46-1.md#subsec-46-1-2)

</li>
<li>

[46.1.3 The Condition under Which Gradient Times Input Satisfies Completeness](./46-1.md#subsec-46-1-3)

</li>
<li>

[46.1.4 The Saturation Problem: An Important Feature with Zero Gradient](./46-1.md#subsec-46-1-4)

</li>
<li>

[46.1.5 Checking That the Attribution Vanishes for a One-Dimensional Saturating Function](./46-1.md#subsec-46-1-5)

</li>
<li>

[46.1.6 Five Methods Compared on the Same Prediction](./46-1.md#subsec-46-1-6)

</li>
<li>

[46.1.7 Distinguishing the Visually Plausible from the Correct](./46-1.md#subsec-46-1-7)

</li>
</ul>
</li>
<li>

[46.2 Integrated Gradients and the Axioms It Satisfies](./46-2.md)

<ul>
<li>

[46.2.1 Definition and Proof of the Completeness Axiom](./46-2.md#subsec-46-2-1)

</li>
<li>

[46.2.2 Precise Statements of the Remaining Axioms](./46-2.md#subsec-46-2-2)

</li>
<li>

[46.2.3 The Value and Limits of the Axiomatic Approach](./46-2.md#subsec-46-2-3)

</li>
<li>

[46.2.4 Computing the Values This Method Gives on a Linear Model](./46-2.md#subsec-46-2-4)

</li>
<li>

[46.2.5 Measuring the Completeness Error against the Number of Integration Steps](./46-2.md#subsec-46-2-5)

</li>
<li>

[46.2.6 An Attribution Relative to the Baseline](./46-2.md#subsec-46-2-6)

</li>
<li>

[46.2.7 Methods That Satisfy the Same Axioms and Give Different Answers](./46-2.md#subsec-46-2-7)

</li>
</ul>
</li>
<li>

[46.3 The Choice of Baseline Changes the Result](./46-3.md)

<ul>
<li>

[46.3.1 Formalizing the Counterfactual Question “What Is the Absent State?”](./46-3.md#subsec-46-3-1)

</li>
<li>

[46.3.2 The Common Choices and the Different Questions Each Answers](./46-3.md#subsec-46-3-2)

</li>
<li>

[46.3.3 Reducing Arbitrariness by Averaging over a Distribution of Baselines](./46-3.md#subsec-46-3-3)

</li>
<li>

[46.3.4 An Argument That a Particular Baseline Cannot Explain a Particular Object](./46-3.md#subsec-46-3-4)

</li>
<li>

[46.3.5 Measuring How the Attribution Map Changes with the Baseline](./46-3.md#subsec-46-3-5)

</li>
<li>

[46.3.6 The Irreproducibility of Results That Do Not Report the Baseline](./46-3.md#subsec-46-3-6)

</li>
<li>

[46.3.7 That There Is No Neutral Baseline](./46-3.md#subsec-46-3-7)

</li>
</ul>
</li>
<li>

[46.4 SHAP and Shapley Values](./46-4.md)

<ul>
<li>

[46.4.1 The Axiomatic Definition and the Uniqueness Theorem](./46-4.md#subsec-46-4-1)

</li>
<li>

[46.4.2 Exponential Computational Cost and the Different Assumptions of the Approximations](./46-4.md#subsec-46-4-2)

</li>
<li>

[46.4.3 Two Definitions of Feature Removal and the Difference the Choice Makes](./46-4.md#subsec-46-4-3)

</li>
<li>

[46.4.4 Computing Shapley Values by Hand in a Small Problem](./46-4.md#subsec-46-4-4)

</li>
<li>

[46.4.5 Two Removal Schemes Giving Opposite Answers on Correlated Features](./46-4.md#subsec-46-4-5)

</li>
<li>

[46.4.6 Counterintuitive Values on Correlated Features](./46-4.md#subsec-46-4-6)

</li>
<li>

[46.4.7 Distinguishing Fairness of Allocation from Causal Truth](./46-4.md#subsec-46-4-7)

</li>
</ul>
</li>
<li>

[46.5 LRP, Grad-CAM, and Attention Rollout](./46-5.md)

<ul>
<li>

[46.5.1 Definitions of the Three Methods and What Each Presupposes](./46-5.md#subsec-46-5-1)

</li>
<li>

[46.5.2 The Limit of Spatial Resolution and Its Cause](./46-5.md#subsec-46-5-2)

</li>
<li>

[46.5.3 A Warning That Carries Over to Attention-Based Attribution](./46-5.md#subsec-46-5-3)

</li>
<li>

[46.5.4 Finding Where Conservation Breaks Depending on the Choice of Rule](./46-5.md#subsec-46-5-4)

</li>
<li>

[46.5.5 Comparing the Attribution Maps of the Three Methods on the Same Input](./46-5.md#subsec-46-5-5)

</li>
<li>

[46.5.6 Hyperparameters That Change the Result Substantially](./46-5.md#subsec-46-5-6)

</li>
<li>

[46.5.7 Distinguishing Pretty Maps from Correct Maps](./46-5.md#subsec-46-5-7)

</li>
</ul>
</li>
<li>

[46.6 Counterfactual Explanations](./46-6.md)

<ul>
<li>

[46.6.1 Formalizing the Input That Changes the Prediction with Minimal Change](./46-6.md#subsec-46-6-1)

</li>
<li>

[46.6.2 Formal Identity with Adversarial Examples, and the Difference in Intent](./46-6.md#subsec-46-6-2)

</li>
<li>

[46.6.3 Actionability and Plausibility Constraints, and Their Implementation](./46-6.md#subsec-46-6-3)

</li>
<li>

[46.6.4 The Closed Form of the Nearest Counterfactual for a Linear Model](./46-6.md#subsec-46-6-4)

</li>
<li>

[46.6.5 Verifying That a Generated Counterfactual Lies on the Data Manifold](./46-6.md#subsec-46-6-5)

</li>
<li>

[46.6.6 What Separates Off-Manifold Counterfactuals from Adversarial Examples](./46-6.md#subsec-46-6-6)

</li>
<li>

[46.6.7 Choosing Which Counterfactual to Show Is Already an Act of Interpretation](./46-6.md#subsec-46-6-7)

</li>
</ul>
</li>
<li>

[46.7 Faithfulness Tests: Deletion and Insertion Curves](./46-7.md)

<ul>
<li>

[46.7.1 Definitions of the Deletion and Insertion Curves and Computing the Metrics](./46-7.md#subsec-46-7-1)

</li>
<li>

[46.7.2 The Problem That Removing Input Takes It off the Distribution](./46-7.md#subsec-46-7-2)

</li>
<li>

[46.7.3 Retraining-Based Evaluation: Its Cost, and What It Fixes](./46-7.md#subsec-46-7-3)

</li>
<li>

[46.7.4 Constructing Cases Where Even a Random Attribution Gives a Plausible Curve](./46-7.md#subsec-46-7-4)

</li>
<li>

[46.7.5 Comparing the Curves of Several Attribution Methods with a Random Baseline](./46-7.md#subsec-46-7-5)

</li>
<li>

[46.7.6 The Meaninglessness of Faithfulness Evaluation without a Random Baseline](./46-7.md#subsec-46-7-6)

</li>
<li>

[46.7.7 Faithfulness Metrics That Disagree with One Another](./46-7.md#subsec-46-7-7)

</li>
</ul>
</li>
<li>

[46.8 Sanity Checks and Catching Fabricated Explanations](./46-8.md)

<ul>
<li>

[46.8.1 Procedures of the Model Randomization Test and the Data Randomization Test](./46-8.md#subsec-46-8-1)

</li>
<li>

[46.8.2 Methods That Produce the Same Map Even with Random Weights](./46-8.md#subsec-46-8-2)

</li>
<li>

[46.8.3 A Minimum Requirement, Not a Sufficient Condition](./46-8.md#subsec-46-8-3)

</li>
<li>

[46.8.4 Why Some Methods Are Insensitive to Weight Randomization](./46-8.md#subsec-46-8-4)

</li>
<li>

[46.8.5 Measuring the Change in the Attribution Map as Layers Are Randomized One by One](./46-8.md#subsec-46-8-5)

</li>
<li>

[46.8.6 When Widely Used Methods Failed the Sanity Checks](./46-8.md#subsec-46-8-6)

</li>
<li>

[46.8.7 The Protocol: Sanity Checks before Any Attribution Method](./46-8.md#subsec-46-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[attention rollout](./46-5.md#idx-11)

</li>
<li>

[attribution](./46-1.md#idx-1)

</li>
<li>

[baseline](./46-3.md#idx-5)

</li>
<li>

[completeness](./46-2.md#idx-4)

</li>
<li>

[conditional value function](./46-4.md#idx-8)

</li>
<li>

[counterfactual explanation](./46-6.md#idx-12)

</li>
<li>

[deletion curve](./46-7.md#idx-13)

</li>
<li>

[Grad-CAM](./46-5.md#idx-10)

</li>
<li>

[guided backpropagation](./46-8.md#idx-15)

</li>
<li>

[integrated gradients](./46-2.md#idx-3)

</li>
<li>

[LRP](./46-5.md#idx-9)

</li>
<li>

[marginal value function](./46-4.md#idx-7)

</li>
<li>

[model randomization test](./46-8.md#idx-14)

</li>
<li>

[saturation problem](./46-1.md#idx-2)

</li>
<li>

[Shapley value](./46-4.md#idx-6)

</li>
</ul>

</div>
