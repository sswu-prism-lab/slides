---
title: "Chapter 56 Evaluation"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 56</span> Evaluation {#top}

<span class="dl-lettrine">T</span>he previous two chapters were the story of <em>making</em> models. This chapter is the story of <em>measuring</em> what was made. Coming later in order does not make it less important; quite the opposite. Every time we said “it got better” in the preceding fifty-five chapters of this book, the basis of that judgment was some measurement, and <strong>if that measurement was wrong, everything built on it is shaken.</strong>

The casebook of [Appendix G](../apx-g/index.md) showed this thirteen times. An explanation cited for nearly a decade as the reason batch normalization works was refuted ([Section 8.2](../ch08/8-2.md)); much of the accuracy a new architecture supposedly gained came from its training recipe ([Section 11.9.5](../ch11/11-9.md#subsec-11-9-5)); a link-prediction leaderboard was effectively a contest in memorizing inverse relations ([Section 15.7.7](../ch15/15-7.md#subsec-15-7-7)); and a large share of the famous embedding-analogy result was produced by a single line of evaluation code ([Section 20.6.5](../ch20/20-6.md#subsec-20-6-5)). In none of the thirteen cases was the model badly built. <strong>Six were directly problems of comparison and evaluation methodology, and most of the remaining seven came from the same root: no control was included.</strong>

The seven sections of this chapter open, one at a time, the seven places where methods of measurement break down: where test items leak into the training data ([Section 56.1](./56-1.md)), where people are asked ([Section 56.2](./56-2.md)), where not being able to is confused with not doing ([Section 56.3](./56-3.md)), where a model is asked in place of people ([Section 56.4](./56-4.md)), where two numbers are compared ([Section 56.5](./56-5.md)), where the individual items are examined ([Section 56.6](./56-6.md)), and where all of this is handed over to others ([Section 56.7](./56-7.md)).

The experiments in this chapter rest on the same principle as those of the previous chapter: <strong>we measure only where the true value is known.</strong> Which items were contaminated, what bias was planted in the annotators, which family the judge belongs to, what the model’s true capability is — we set all of these ourselves. In real evaluation all four are invisible. To check whether a procedure for measuring the invisible is correct, there is no other way than to grade it first where things are visible.

One thing should be said in advance. The conclusion that recurs in this chapter is not “do not use that metric.” It is <em>write down what that metric measures and what it cannot</em>. Mean accuracy, human win rates, and judge-model verdicts each have a range in which they hold. The problem is that this range does not get written in papers. The checklist of [Section 56.7](./56-7.md) is a device for getting that range written down, and this whole chapter is an explanation of why its eight lines are written the way they are.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[56.1 Benchmark Contamination and Overfitting](./56-1.md)

<ul>
<li>

[56.1.1 Three Types of Contamination](./56-1.md#subsec-56-1-1)

</li>
<li>

[56.1.2 Detection Methods and Applications of Membership Inference](./56-1.md#subsec-56-1-2)

</li>
<li>

[56.1.3 The Statistical Cost of Reusing the Same Test Set](./56-1.md#subsec-56-1-3)

</li>
<li>

[56.1.4 Computing an Upper Bound on the Optimism Bias as a Function of the Number of Reuses](./56-1.md#subsec-56-1-4)

</li>
<li>

[56.1.5 Measuring the Overlap in Public Benchmarks with Contamination Detection Tools](./56-1.md#subsec-56-1-5)

</li>
<li>

[56.1.6 The Absence of Contamination Cannot Be Proved](./56-1.md#subsec-56-1-6)

</li>
<li>

[56.1.7 Dynamic and Private Evaluation Sets and the Trade-off with Reproducibility](./56-1.md#subsec-56-1-7)

</li>
<li>

[56.1.8 Holding the Two Bounds on the Optimism Bias of Reuse Up against a Real Budget](./56-1.md#subsec-56-1-8)

</li>
</ul>
</li>
<li>

[56.2 Biases and Reliability of Human Evaluation](./56-2.md)

<ul>
<li>

[56.2.1 The Statistical Properties of the Three Protocols](./56-2.md#subsec-56-2-1)

</li>
<li>

[56.2.2 Inter-Annotator Reliability and What Can Be Interpreted When It Is Low](./56-2.md#subsec-56-2-2)

</li>
<li>

[56.2.3 Five Biases and How to Control Each](./56-2.md#subsec-56-2-3)

</li>
<li>

[56.2.4 Computing the Number of Annotations Needed from the Effect Size](./56-2.md#subsec-56-2-4)

</li>
<li>

[56.2.5 Measuring the Size of Order Bias by Swapping Only the Presentation Order](./56-2.md#subsec-56-2-5)

</li>
<li>

[56.2.6 When Agreement Is Low, Differences between Models Cannot Be Discussed](./56-2.md#subsec-56-2-6)

</li>
<li>

[56.2.7 The Annotator Pool Determines the Result](./56-2.md#subsec-56-2-7)

</li>
<li>

[56.2.8 Revisiting the Minimum Detectable Effect Size under an Annotation Budget](./56-2.md#subsec-56-2-8)

</li>
</ul>
</li>
<li>

[56.3 Distinguishing Capability from Propensity](./56-3.md)

<ul>
<li>

[56.3.1 Operational Definitions of Whether It Can and Whether It Will](./56-3.md#subsec-56-3-1)

</li>
<li>

[56.3.2 The Elicitation Gap: Performance That Varies with Prompt and Format](./56-3.md#subsec-56-3-2)

</li>
<li>

[56.3.3 The Asymmetry That Capability Evaluation Gives Only a Lower Bound](./56-3.md#subsec-56-3-3)

</li>
<li>

[56.3.4 Constructing Prompt Pairs That Give Different Performance for the Same Capability](./56-3.md#subsec-56-3-4)

</li>
<li>

[56.3.5 Measuring the Variance of Performance across Prompt Formats](./56-3.md#subsec-56-3-5)

</li>
<li>

[56.3.6 A Fair Comparison Uses Each Model’s Best Elicitation](./56-3.md#subsec-56-3-6)

</li>
<li>

[56.3.7 Three Places of the Same Problem: What Aggregate Metrics Hide](./56-3.md#subsec-56-3-7)

</li>
</ul>
</li>
<li>

[56.4 Biases and Validation of LLM Judges](./56-4.md)

<ul>
<li>

[56.4.1 The Reasons of Cost and Scale, and the Implicit Assumptions](./56-4.md#subsec-56-4-1)

</li>
<li>

[56.4.2 Five Known Biases](./56-4.md#subsec-56-4-2)

</li>
<li>

[56.4.3 Three Validation Procedures as a Minimum Requirement](./56-4.md#subsec-56-4-3)

</li>
<li>

[56.4.4 Estimating Position Bias from the Difference between Two Experiments with Swapped Order](./56-4.md#subsec-56-4-4)

</li>
<li>

[56.4.5 Checking Whether the Conclusion Changes before and after Bias Control](./56-4.md#subsec-56-4-5)

</li>
<li>

[56.4.6 The Most Widely Used and Least Validated Evaluation Method](./56-4.md#subsec-56-4-6)

</li>
<li>

[56.4.7 Contamination When the Judge and the Judged Belong to the Same Family](./56-4.md#subsec-56-4-7)

</li>
</ul>
</li>
<li>

[56.5 Statistically Honest Comparison](./56-5.md)

<ul>
<li>

[56.5.1 The Meaning of an Error Bar Depends on What Is Random](./56-5.md#subsec-56-5-1)

</li>
<li>

[56.5.2 Reporting When Between-Seed Variance Exceeds Between-Method Differences](./56-5.md#subsec-56-5-2)

</li>
<li>

[56.5.3 Multiple-Comparison Correction and the Winner’s Curse on Leaderboards](./56-5.md#subsec-56-5-3)

</li>
<li>

[56.5.4 Bootstrap Confidence Intervals and Paired Tests](./56-5.md#subsec-56-5-4)

</li>
<li>

[56.5.5 Computing a Confidence Interval for the Difference in Accuracy between Two Models](./56-5.md#subsec-56-5-5)

</li>
<li>

[56.5.6 Counting How Often Single-Seed Comparisons Flip](./56-5.md#subsec-56-5-6)

</li>
<li>

[56.5.7 An Improvement within the Confidence Interval Is Not a Claim](./56-5.md#subsec-56-5-7)

</li>
<li>

[56.5.8 Disclosing the Number of Benchmarks](./56-5.md#subsec-56-5-8)

</li>
<li>

[56.5.9 Combining the Three Layers of Error and Counting the Gain from Pairing](./56-5.md#subsec-56-5-9)

</li>
</ul>
</li>
<li>

[56.6 Reading Benchmarks with Item Response Theory](./56-6.md)

<ul>
<li>

[56.6.1 The Basic Model and the Definitions of Item Difficulty and Discrimination](./56-6.md#subsec-56-6-1)

</li>
<li>

[56.6.2 The Limits of Mean Accuracy Seen through the Item Information Function](./56-6.md#subsec-56-6-2)

</li>
<li>

[56.6.3 Identifying Informative Items and Saturated Benchmarks](./56-6.md#subsec-56-6-3)

</li>
<li>

[56.6.4 Adaptive Evaluation: The Same Information from Fewer Items](./56-6.md#subsec-56-6-4)

</li>
<li>

[56.6.5 Computing the Item Information Function to See the Useful Ability Range](./56-6.md#subsec-56-6-5)

</li>
<li>

[56.6.6 Diagnosing a Benchmark by Estimating Parameters from the Item Correctness Matrix](./56-6.md#subsec-56-6-6)

</li>
<li>

[56.6.7 The Unidimensional Ability Assumption and Its Limits](./56-6.md#subsec-56-6-7)

</li>
<li>

[56.6.8 Difficulty Is Relative to the Set of Models Used in Evaluation](./56-6.md#subsec-56-6-8)

</li>
<li>

[56.6.9 Writing a Benchmark’s Specification Sheet with the Item Information Function](./56-6.md#subsec-56-6-9)

</li>
</ul>
</li>
<li>

[56.7 A Reproducibility Checklist](./56-7.md)

<ul>
<li>

[56.7.1 The Eight Items of the Checklist](./56-7.md#subsec-56-7-1)

</li>
<li>

[56.7.2 Report the Normal Range of Nondeterminism First](./56-7.md#subsec-56-7-2)

</li>
<li>

[56.7.3 Levels of Disclosure and the Reproduction Each Makes Possible](./56-7.md#subsec-56-7-3)

</li>
<li>

[56.7.4 Practicing on One’s Own Work with the Checklist](./56-7.md#subsec-56-7-4)

</li>
<li>

[56.7.5 Writing a Script That Checks the Checklist Automatically](./56-7.md#subsec-56-7-5)

</li>
<li>

[56.7.6 Filling In the Checklist Does Not Guarantee Reproduction](./56-7.md#subsec-56-7-6)

</li>
<li>

[56.7.7 Mapping This Book’s Reproducibility Cases to the Checklist Items](./56-7.md#subsec-56-7-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[asymmetry of capability estimation](./56-3.md#idx-5)

</li>
<li>

[elicitation gap](./56-3.md#idx-4)

</li>
<li>

[evaluation contamination](./56-1.md#idx-1)

</li>
<li>

[inter-annotator agreement](./56-2.md#idx-3)

</li>
<li>

[item discrimination](./56-6.md#idx-12)

</li>
<li>

[item information function](./56-6.md#idx-14)

</li>
<li>

[item response theory](./56-6.md#idx-10)

</li>
<li>

[judge model](./56-4.md#idx-6)

</li>
<li>

[paired test](./56-5.md#idx-9)

</li>
<li>

[position bias](./56-4.md#idx-7)

</li>
<li>

[protocol contamination](./56-1.md#idx-2)

</li>
<li>

[Rasch model](./56-6.md#idx-13)

</li>
<li>

[reproducibility checklist](./56-7.md#idx-15)

</li>
<li>

[two-parameter logistic model](./56-6.md#idx-11)

</li>
<li>

[winner’s curse](./56-5.md#idx-8)

</li>
</ul>

</div>
