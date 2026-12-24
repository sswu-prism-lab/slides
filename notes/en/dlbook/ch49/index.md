---
title: "Chapter 49 Distribution Shift and Generalization Failure"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 49</span> Distribution Shift and Generalization Failure {#top}

<span class="dl-lettrine">T</span>he attacker of the previous chapter chose inputs to create the worst case. What a deployed system meets more often is not such an enemy. A different camera, a different season, a different hospital, a different user: <em>no one has attacked, yet the distribution has changed.</em>

This chapter starts from a single distinction. <strong>“The distribution has changed” refers to at least three different events, and the three differ in the information needed to fix them.</strong> One can be fixed without target labels, one can be fixed conditionally, and one cannot be fixed in principle. Without this distinction, the sentence “robust to distribution shift” has no content.

This chapter carries one difficulty that no other chapter does: <strong>after deployment, the correct answers cannot be seen.</strong> The experiments of Chapters&nbsp;[46](../ch46/index.md), [47](../ch47/index.md), and&nbsp;[48](../ch48/index.md) were all done where we knew the answers, but real distribution shift happens precisely after those answers have disappeared. So the last section of this chapter measures <strong>what can and cannot be known without labels</strong>.

The order is as follows. We separate the three types and confirm what each requires ([Section 49.1](./49-1.md)), see when the most standard response, importance weighting, breaks down ([Section 49.2](./49-2.md)), deal with shortcuts, which are a problem even without any shift ([Section 49.3](./49-3.md)), examine attempts to detect shift ([Section 49.4](./49-4.md)), put methods that learn from multiple environments into a controlled comparison ([Section 49.5](./49-5.md)), and finally close with the problem of monitoring performance without labels ([Section 49.6](./49-6.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that runs through this chapter</div>

<strong>The response to distribution shift depends on “what has changed,” and a robustness claim that does not specify the type cannot be verified.</strong> And the information needed to specify the type is usually absent after deployment.

</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[49.1 Distinguishing Covariate, Label, and Concept Shift](./49-1.md)

<ul>
<li>

[49.1.1 Precise Definitions of the Three Shifts and What Is Invariant in Each](./49-1.md#subsec-49-1-1)

</li>
<li>

[49.1.2 The Type That Cannot in Principle Be Handled without Target Labels](./49-1.md#subsec-49-1-2)

</li>
<li>

[49.1.3 A Testing Procedure for Determining the Type](./49-1.md#subsec-49-1-3)

</li>
<li>

[49.1.4 Examples of the Three Types and a Summary of the Information Needed to Fix Them](./49-1.md#subsec-49-1-4)

</li>
<li>

[49.1.5 Creating the Three Types Artificially and Comparing How Performance Degrades](./49-1.md#subsec-49-1-5)

</li>
<li>

[49.1.6 Real Shifts Mix the Three Types](./49-1.md#subsec-49-1-6)

</li>
<li>

[49.1.7 Robustness Claims Mean Something Only When They State Which Shift](./49-1.md#subsec-49-1-7)

</li>
</ul>
</li>
<li>

[49.2 Importance Weighting and Its Variance Explosion](./49-2.md)

<ul>
<li>

[49.2.1 The Unbiasedness of Importance Weighting and the Definition of Effective Sample Size](./49-2.md#subsec-49-2-1)

</li>
<li>

[49.2.2 Variance That Explodes under Support Mismatch](./49-2.md#subsec-49-2-2)

</li>
<li>

[49.2.3 Classifier-Based Density-Ratio Estimation, the Same Tool Met Earlier](./49-2.md#subsec-49-2-3)

</li>
<li>

[49.2.4 Computing the Effective Sample Size for Two Gaussians](./49-2.md#subsec-49-2-4)

</li>
<li>

[49.2.5 The Collapse of the Effective Sample Size with the Distance between Distributions](./49-2.md#subsec-49-2-5)

</li>
<li>

[49.2.6 The Bias Introduced by Weight Truncation](./49-2.md#subsec-49-2-6)

</li>
<li>

[49.2.7 It Is Undefined When the Supports Do Not Overlap](./49-2.md#subsec-49-2-7)

</li>
</ul>
</li>
<li>

[49.3 Shortcut Learning and Spurious Correlations](./49-3.md)

<ul>
<li>

[49.3.1 The Definition of Shortcuts and Their Rationality from the Viewpoint of Optimization](./49-3.md#subsec-49-3-1)

</li>
<li>

[49.3.2 A List of Cases and How Each Was Found](./49-3.md#subsec-49-3-2)

</li>
<li>

[49.3.3 Four Lines of Mitigation](./49-3.md#subsec-49-3-3)

</li>
<li>

[49.3.4 Arguing for the Solution of Empirical Risk Minimization When a Shortcut Is Present](./49-3.md#subsec-49-3-4)

</li>
<li>

[49.3.5 Planting an Artificial Shortcut and Checking Whether the Model Uses It](./49-3.md#subsec-49-3-5)

</li>
<li>

[49.3.6 The Fundamental Problem That Shortcuts Are Found Only after the Fact](./49-3.md#subsec-49-3-6)

</li>
<li>

[49.3.7 The Limit of Mitigation: Block One, and the Model Finds Another](./49-3.md#subsec-49-3-7)

</li>
</ul>
</li>
<li>

[49.4 Methods and Evaluation of Out-of-Distribution Detection](./49-4.md)

<ul>
<li>

[49.4.1 Five Families of Methods](./49-4.md#subsec-49-4-1)

</li>
<li>

[49.4.2 The Fundamental Problem That the Application Decides What Is Outside](./49-4.md#subsec-49-4-2)

</li>
<li>

[49.4.3 How the Evaluation Protocol and the Choice of Dataset Pairs Decide the Conclusion](./49-4.md#subsec-49-4-3)

</li>
<li>

[49.4.4 Generative Models Assigning Higher Likelihood to Out-of-Distribution Data](./49-4.md#subsec-49-4-4)

</li>
<li>

[49.4.5 Confirming That the Ranking of Methods Flips between Near and Far](./49-4.md#subsec-49-4-5)

</li>
<li>

[49.4.6 The Result That Likelihood-Based Detection Fails](./49-4.md#subsec-49-4-6)

</li>
<li>

[49.4.7 How the Choice of Benchmark Changes the Ranking of Methods](./49-4.md#subsec-49-4-7)

</li>
</ul>
</li>
<li>

[49.5 Domain Adaptation, Domain Generalization, and Invariant Risk Minimization](./49-5.md)

<ul>
<li>

[49.5.1 Three Settings by the Availability of Target-Domain Data and Labels](./49-5.md#subsec-49-5-1)

</li>
<li>

[49.5.2 The Formulation of Invariant Risk Minimization and Its Causal Motivation](./49-5.md#subsec-49-5-2)

</li>
<li>

[49.5.3 Follow-Up Studies Showing That the Promise Is Not Kept](./49-5.md#subsec-49-5-3)

</li>
<li>

[49.5.4 Checking in a Linear Model What the Penalty Enforces](./49-5.md#subsec-49-5-4)

</li>
<li>

[49.5.5 Comparing Several Methods with a Baseline under the Same Protocol](./49-5.md#subsec-49-5-5)

</li>
<li>

[49.5.6 The Model-Selection Protocol Dominates the Result](./49-5.md#subsec-49-5-6)

</li>
<li>

[49.5.7 The Result of Failing to Beat the Baseline in a Controlled Comparison](./49-5.md#subsec-49-5-7)

</li>
</ul>
</li>
<li>

[49.6 Detecting Performance Degradation without Labels](./49-6.md)

<ul>
<li>

[49.6.1 The Problem of Estimating Performance without Labels after Deployment](./49-6.md#subsec-49-6-1)

</li>
<li>

[49.6.2 Three Families: Confidence-Based, Distribution-Distance-Based, and Disagreement-Based](./49-6.md#subsec-49-6-2)

</li>
<li>

[49.6.3 The Theoretical Basis for Disagreement as an Error Estimate, and Its Conditions](./49-6.md#subsec-49-6-3)

</li>
<li>

[49.6.4 Confirming That Mean Confidence Is an Unbiased Estimator under Perfect Calibration](./49-6.md#subsec-49-6-4)

</li>
<li>

[49.6.5 Correlation of Each Estimator with the Actual Accuracy under Distribution Shift](./49-6.md#subsec-49-6-5)

</li>
<li>

[49.6.6 The Circular Problem of Calibration Deteriorating under Distribution Shift](./49-6.md#subsec-49-6-6)

</li>
<li>

[49.6.7 Monitoring Cannot Replace Diagnosis](./49-6.md#subsec-49-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[concept shift](./49-1.md#idx-1)

</li>
<li>

[density-ratio estimation](./49-2.md#idx-2)

</li>
<li>

[disagreement-based estimation](./49-6.md#idx-13)

</li>
<li>

[domain adaptation](./49-5.md#idx-9)

</li>
<li>

[domain generalization](./49-5.md#idx-10)

</li>
<li>

[invariant predictor](./49-5.md#idx-11)

</li>
<li>

[invariant risk minimization](./49-5.md#idx-12)

</li>
<li>

[likelihood-based detection](./49-4.md#idx-8)

</li>
<li>

[out-of-distribution detection](./49-4.md#idx-7)

</li>
<li>

[shortcut learning](./49-3.md#idx-5)

</li>
<li>

[spurious correlation](./49-3.md#idx-6)

</li>
<li>

[support mismatch](./49-2.md#idx-4)

</li>
<li>

[weight truncation](./49-2.md#idx-3)

</li>
</ul>

</div>
