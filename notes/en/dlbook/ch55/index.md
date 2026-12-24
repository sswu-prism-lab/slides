---
title: "Chapter 55 Adaptation and Alignment"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 55</span> Adaptation and Alignment {#top}

<span class="dl-lettrine">C</span>hapter&nbsp;53 and [Chapter 54](../ch54/index.md) dealt with <em>how to finish the computation</em>. This chapter changes the axis once more. What it asks is <em>what to make the model do</em>, and this question has a property absent from the previous two chapters: <strong>we cannot write down the goal.</strong>

In problems where a loss function can be written down, optimization is the solution. Lowering the cross-entropy improves classification, and lowering the perplexity improves a language model. But the demand “answer helpfully, honestly, and harmlessly” cannot be written as a loss function. The detour this field has taken instead is the subject of this chapter: <em>ask people which of two is better, learn a function that predicts their answers, and optimize that function.</em>

This detour contains three translations, and something is lost at each one. Something is lost when human judgment is turned into pairwise comparisons, when the pairwise comparisons are turned into a reward function, and when the reward function is turned into a policy. The eleven sections of this chapter open those three translations one at a time and measure what remains and what disappears at each stage.

One thing should be said in advance. Every experiment in this chapter takes place in <em>a world where we set the true goal</em>: a contextual bandit with thirty-two responses and a toy language with seventeen tokens. They are laughably small compared with real models, but they have one thing real models lack: <strong>we know what the true reward is.</strong> Whether reward hacking happened, how large the alignment tax is, where the judge’s bias went — values that are all invisible in practice are visible here. In this chapter’s figures, one solid line is always <em>an axis that is invisible in practice</em>, and the very fact that this axis is invisible is the conclusion of [Section 55.8](./55-8.md).

This chapter also pays some debts. Goodhart’s law, met twice in [Section 20.4.6](../ch20/20-4.md#subsec-20-4-6) and [Section 33.8.7](../ch33/33-8.md#subsec-33-8-7), appears for the third time in [Section 55.8](./55-8.md). Since this is the third time, here we <em>promote it to a principle</em>. The inference-time scaling of [Section 38.6](../ch38/38-6.md) is rewritten in the language of alignment in [Section 55.10](./55-10.md), and the forgetting of [Section 24.3](../ch24/24-3.md) acquires a practical name, the alignment tax, in [Section 55.11](./55-11.md). The difference between forward and reverse KL learned in [Section 25.5](../ch25/25-5.md) explains in [Section 55.6](./55-6.md) why generation diversity shrinks.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[55.1 The Pretraining–Fine-Tuning Paradigm](./55-1.md)

<ul>
<li>

[55.1.1 Why the Division of Labor between Pretraining and Fine-Tuning Works](./55-1.md#subsec-55-1-1)

</li>
<li>

[55.1.2 The Four Stages and the Scale, Cost, and Purpose of Each](./55-1.md#subsec-55-1-2)

</li>
<li>

[55.1.3 Designing the Pretraining Data Mixture and Its Downstream Effects](./55-1.md#subsec-55-1-3)

</li>
<li>

[55.1.4 Estimating the Ratio of Computational Costs across Stages](./55-1.md#subsec-55-1-4)

</li>
<li>

[55.1.5 Ablating the Stages One at a Time to See What Gets Worse](./55-1.md#subsec-55-1-5)

</li>
<li>

[55.1.6 Interference: Later Stages Damaging Earlier Capabilities](./55-1.md#subsec-55-1-6)

</li>
<li>

[55.1.7 This Pipeline Is a Convention, Not a Principle](./55-1.md#subsec-55-1-7)

</li>
<li>

[55.1.8 Recounting the Four-Stage Ledger to Pair Costs with Changes in the Metrics](./55-1.md#subsec-55-1-8)

</li>
</ul>
</li>
<li>

[55.2 Instruction Tuning and Data Quality](./55-2.md)

<ul>
<li>

[55.2.1 Hypotheses about What Instruction Tuning Changes and the Evidence for Them](./55-2.md#subsec-55-2-1)

</li>
<li>

[55.2.2 The Observation That Small High-Quality Data Wins and the Conditions under Which It Holds](./55-2.md#subsec-55-2-2)

</li>
<li>

[55.2.3 The Data Generation and Filtering Pipeline and the Bias of Each Stage](./55-2.md#subsec-55-2-3)

</li>
<li>

[55.2.4 Writing the Claim That It Adds No Capability as a Testable Proposition](./55-2.md#subsec-55-2-4)

</li>
<li>

[55.2.5 Mapping Performance on a Grid of Data Quantity and Quality](./55-2.md#subsec-55-2-5)

</li>
<li>

[55.2.6 Separating Evaluations Biased toward Format Preference from Capability Evaluations](./55-2.md#subsec-55-2-6)

</li>
<li>

[55.2.7 Diversity Collapse in Synthetic Instruction Data](./55-2.md#subsec-55-2-7)

</li>
</ul>
</li>
<li>

[55.3 Preference Learning and RLHF](./55-3.md)

<ul>
<li>

[55.3.1 Formalizing the Three-Stage Pipeline and the Inputs and Outputs of Each Stage](./55-3.md#subsec-55-3-1)

</li>
<li>

[55.3.2 Why Pairwise Comparisons Rather Than Absolute Scores](./55-3.md#subsec-55-3-2)

</li>
<li>

[55.3.3 A Failure Map of What Can Go Wrong at Each Stage](./55-3.md#subsec-55-3-3)

</li>
<li>

[55.3.4 Inter-Annotator Agreement Sets the Upper Bound on Reward Model Accuracy](./55-3.md#subsec-55-3-4)

</li>
<li>

[55.3.5 Reproducing the Whole Pipeline with Small-Scale Preference Data](./55-3.md#subsec-55-3-5)

</li>
<li>

[55.3.6 The Composition of the Annotator Pool Determines the Outcome](./55-3.md#subsec-55-3-6)

</li>
<li>

[55.3.7 The Aggregation Method Is Itself Already a Value Judgment](./55-3.md#subsec-55-3-7)

</li>
</ul>
</li>
<li>

[55.4 The Bradley–Terry Model and Reward Model Training](./55-4.md)

<ul>
<li>

[55.4.1 The Definition of the Bradley–Terry Model and the Maximum Likelihood Derivation](./55-4.md#subsec-55-4-1)

</li>
<li>

[55.4.2 The Translation Invariance of the Reward and the Non-Identifiability of the Absolute Reward](./55-4.md#subsec-55-4-2)

</li>
<li>

[55.4.3 Calibration of Reward Models and Ensembles](./55-4.md#subsec-55-4-3)

</li>
<li>

[55.4.4 Estimating the Parameters by Hand from Three-Item Ranking Data](./55-4.md#subsec-55-4-4)

</li>
<li>

[55.4.5 Measuring the Correlation between Reward Model Accuracy and Final Policy Performance](./55-4.md#subsec-55-4-5)

</li>
<li>

[55.4.6 The Transitivity Assumption of Preferences and Cycles in Real Preferences](./55-4.md#subsec-55-4-6)

</li>
<li>

[55.4.7 Reward Models Cannot Be Trusted Out of Distribution](./55-4.md#subsec-55-4-7)

</li>
<li>

[55.4.8 Recovering Reward Differences from Comparison Data with All Three Pairs Observed](./55-4.md#subsec-55-4-8)

</li>
</ul>
</li>
<li>

[55.5 The Algorithms of RLHF: PPO and Its Variants](./55-5.md)

<ul>
<li>

[55.5.1 The Basic Form of the Policy Gradient and Why It Cannot Be Used as Is](./55-5.md#subsec-55-5-1)

</li>
<li>

[55.5.2 Deriving the Clipped Surrogate Objective and the Trust-Region Approximation](./55-5.md#subsec-55-5-2)

</li>
<li>

[55.5.3 Value Functions, Advantage Estimation, and What Is Special about Language Models](./55-5.md#subsec-55-5-3)

</li>
<li>

[55.5.4 What the Variants without a Value Function Simplified and What They Lost](./55-5.md#subsec-55-5-4)

</li>
<li>

[55.5.5 A One-Dimensional Check That Clipping Limits the Update Size](./55-5.md#subsec-55-5-5)

</li>
<li>

[55.5.6 Comparing the Variance of the Two Methods in a Toy Environment](./55-5.md#subsec-55-5-6)

</li>
<li>

[55.5.7 Implementation Details Dominate the Results](./55-5.md#subsec-55-5-7)

</li>
<li>

[55.5.8 A Statement of Scope: Only the Minimal Concepts Needed](./55-5.md#subsec-55-5-8)

</li>
</ul>
</li>
<li>

[55.6 What the KL Constraint Actually Does](./55-6.md)

<ul>
<li>

[55.6.1 Deriving the Closed-Form Optimal Solution of the Objective Function with a KL Penalty](./55-6.md#subsec-55-6-1)

</li>
<li>

[55.6.2 The Exploration Range Set by the Coefficient and the Room for Reward Hacking](./55-6.md#subsec-55-6-2)

</li>
<li>

[55.6.3 How the Choice of KL Direction Affects Generation Diversity](./55-6.md#subsec-55-6-3)

</li>
<li>

[55.6.4 Checking the Two Limits of the Closed-Form Optimal Policy](./55-6.md#subsec-55-6-4)

</li>
<li>

[55.6.5 Measuring Reward, KL, and Diversity Together across the Coefficient](./55-6.md#subsec-55-6-5)

</li>
<li>

[55.6.6 The KL Constraint Only Delays Reward Hacking](./55-6.md#subsec-55-6-6)

</li>
<li>

[55.6.7 With a Bad Reference Policy, the Constraint Ties the Policy to a Bad Place](./55-6.md#subsec-55-6-7)

</li>
<li>

[55.6.8 Sweeping the Closed-Form Optimal Policy and the KL Budget in a Four-Response Bandit](./55-6.md#subsec-55-6-8)

</li>
</ul>
</li>
<li>

[55.7 AI Feedback and Constitutional Methods](./55-7.md)

<ul>
<li>

[55.7.1 Replacing Human Labels with AI Judgments and Writing the Principles Down as a Document](./55-7.md#subsec-55-7-1)

</li>
<li>

[55.7.2 The Trade-off between Scale and Bias Amplification](./55-7.md#subsec-55-7-2)

</li>
<li>

[55.7.3 The Advantage of Having Value Judgments in a Document, Where They Can Be Audited and Revised](./55-7.md#subsec-55-7-3)

</li>
<li>

[55.7.4 Designing the Problem of Stating Priorities When Principles Conflict](./55-7.md#subsec-55-7-4)

</li>
<li>

[55.7.5 Measuring the Agreement of AI and Human Judgments by Task](./55-7.md#subsec-55-7-5)

</li>
<li>

[55.7.6 The Judge Model’s Bias Gets Amplified](./55-7.md#subsec-55-7-6)

</li>
<li>

[55.7.7 The Risk of Collapse in Self-Improvement Loops](./55-7.md#subsec-55-7-7)

</li>
</ul>
</li>
<li>

[55.8 The Goodhart Problem of Reward Models and Reward Hacking](./55-8.md)

<ul>
<li>

[55.8.1 Formalizing the Conditions under Which Optimizing a Proxy Metric Departs from the True Goal](./55-8.md#subsec-55-8-1)

</li>
<li>

[55.8.2 The Gap between the Two Rewards Widening with Optimization Strength](./55-8.md#subsec-55-8-2)

</li>
<li>

[55.8.3 Mitigation Techniques and the Assumptions Each Presupposes](./55-8.md#subsec-55-8-3)

</li>
<li>

[55.8.4 The Exploitation of Noise Seen through Extreme-Value Statistics](./55-8.md#subsec-55-8-4)

</li>
<li>

[55.8.5 Producing a Curve in Which the Proxy Reward Rises While the True Goal Falls](./55-8.md#subsec-55-8-5)

</li>
<li>

[55.8.6 If the True Goal Cannot Be Measured, Hacking Cannot Be Detected](./55-8.md#subsec-55-8-6)

</li>
<li>

[55.8.7 Goodhart’s Law, Promoted to a Principle on Its Third Appearance](./55-8.md#subsec-55-8-7)

</li>
</ul>
</li>
<li>

[55.9 DPO and Direct Preference Optimization](./55-9.md)

<ul>
<li>

[55.9.1 Deriving the Loss by Eliminating the Reward from the Closed-Form Optimal Policy](./55-9.md#subsec-55-9-1)

</li>
<li>

[55.9.2 What Disappeared and What Remained](./55-9.md#subsec-55-9-2)

</li>
<li>

[55.9.3 What Each Variant Tries to Fix](./55-9.md#subsec-55-9-3)

</li>
<li>

[55.9.4 Confirming That the Two Paths Meet at the Same Loss](./55-9.md#subsec-55-9-4)

</li>
<li>

[55.9.5 Comparing the Two Methods on the Same Preference Data](./55-9.md#subsec-55-9-5)

</li>
<li>

[55.9.6 Being Offline Makes It Vulnerable to Distribution Shift](./55-9.md#subsec-55-9-6)

</li>
<li>

[55.9.7 Checking Whether a Comparison Controlled the Data and the Tuning Budget](./55-9.md#subsec-55-9-7)

</li>
</ul>
</li>
<li>

[55.10 Inference-Time Alignment — Best-of-n, Reranking, and Verifiers](./55-10.md)

<ul>
<li>

[55.10.1 Four Axes of Aligning without Training](./55-10.md#subsec-55-10-1)

</li>
<li>

[55.10.2 Deriving the KL of the Distribution Induced by Best-of-n](./55-10.md#subsec-55-10-2)

</li>
<li>

[55.10.3 The Compute–Performance Curve and a Return to Inference-Time Scaling](./55-10.md#subsec-55-10-3)

</li>
<li>

[55.10.4 Computing the Relation between KL and Expected Reward as a Function of the Number of Samples](./55-10.md#subsec-55-10-4)

</li>
<li>

[55.10.5 Confirming That the True Reward Passes Its Peak and Declines](./55-10.md#subsec-55-10-5)

</li>
<li>

[55.10.6 The Cost Paid on Every Request and the Total-Cost-of-Ownership View](./55-10.md#subsec-55-10-6)

</li>
<li>

[55.10.7 A Verifier Is Just a New Proxy Metric](./55-10.md#subsec-55-10-7)

</li>
<li>

[55.10.8 Counting the KL Ledger of Best-of-$n$ and the Break-Even Number of Requests](./55-10.md#subsec-55-10-8)

</li>
</ul>
</li>
<li>

[55.11 The Alignment Tax and Capability Regression](./55-11.md)

<ul>
<li>

[55.11.1 The Definition of the Alignment Tax and a Measurement Protocol](./55-11.md#subsec-55-11-1)

</li>
<li>

[55.11.2 Four Causal Hypotheses](./55-11.md#subsec-55-11-2)

</li>
<li>

[55.11.3 Mitigations and Weight Averaging as a Practical Tool](./55-11.md#subsec-55-11-3)

</li>
<li>

[55.11.4 The Control Design Needed to Measure the Alignment Tax](./55-11.md#subsec-55-11-4)

</li>
<li>

[55.11.5 Detecting Regression by Tracking Capability Benchmarks Step by Step](./55-11.md#subsec-55-11-5)

</li>
<li>

[55.11.6 The Alignment Tax Depends on How It Is Evaluated](./55-11.md#subsec-55-11-6)

</li>
<li>

[55.11.7 The Loss of Generation Diversity Must Be Measured Separately](./55-11.md#subsec-55-11-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[alignment tax](./55-11.md#idx-15)

</li>
<li>

[Bradley–Terry model](./55-4.md#idx-5)

</li>
<li>

[clipped surrogate objective](./55-5.md#idx-8)

</li>
<li>

[constitutional method](./55-7.md#idx-12)

</li>
<li>

[diversity collapse](./55-2.md#idx-3)

</li>
<li>

[DPO](./55-9.md#idx-14)

</li>
<li>

[Goodhart principle](./55-8.md#idx-13)

</li>
<li>

[instruction tuning](./55-2.md#idx-2)

</li>
<li>

[KL-constrained optimal policy](./55-6.md#idx-10)

</li>
<li>

[policy gradient](./55-5.md#idx-7)

</li>
<li>

[PPO](./55-5.md#idx-9)

</li>
<li>

[reward hacking](./55-6.md#idx-11)

</li>
<li>

[reward model](./55-4.md#idx-6)

</li>
<li>

[RLHF](./55-3.md#idx-4)

</li>
<li>

[superficial alignment hypothesis](./55-2.md#idx-1)

</li>
</ul>

</div>
