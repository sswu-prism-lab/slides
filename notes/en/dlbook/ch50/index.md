---
title: "Chapter 50 Uncertainty"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 50</span> Uncertainty {#top}

<span class="dl-lettrine">T</span>he four preceding chapters asked when a model is wrong. This chapter asks something else: <em>does a model know when it will be wrong?</em>

This chapter is the most conceptually dense in Part&nbsp;8, and also the place where readers get stuck most often. The sticking points are usually predictable, so we list them in advance. <strong>First, why the two kinds of uncertainty differ does not sink in from reading the definitions alone.</strong> Second, how the Bayesian methods differ from one another cannot be told from their names. Third, the fact that calibration, conformal prediction, and selective prediction <em>measure different things</em> is easily blurred. Fourth, obtaining good probabilities and making good decisions are not the same thing.

So this chapter keeps one principle to the end: <strong>we measure only where the true value is known.</strong> Since we set the noise $\sigma(x)$ ourselves, we know the true value of the aleatoric uncertainty, and since the posterior of Bayesian linear regression on an RBF basis is exactly Gaussian, the epistemic uncertainty, too, is computed without approximation. On top of that, we compare what mean-field, Laplace, ensembles, and dropout each lose <em>against the exact answer rather than against one another</em>.

The order is as follows. We separate the two uncertainties ([Section 50.1](./50-1.md)), look at the method that is right in principle and at its approximations ([Section 50.2](./50-2.md), [Section 50.3](./50-3.md)), examine the strongest method in practice and the most common one ([Section 50.4](./50-4.md), [Section 50.5](./50-5.md)), align the scale of probabilities ([Section 50.6](./50-6.md)), move on to guarantees without distributional assumptions ([Section 50.7](./50-7.md)), deal with the freedom not to answer ([Section 50.8](./50-8.md)), and finally connect all of this to decisions ([Section 50.9](./50-9.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that runs through this chapter</div>

<strong>Uncertainty is not a single number but different answers to different questions, and those answers cannot stand in for one another.</strong> Which method is good can be asked only after deciding <em>what it will be used for</em>.

</div>

## A Map of This Chapter {#s-1}

Before entering the main text, we put the whole on a single page. Coming back to this table and figure keeps one from losing track of where each section sits.

<figure class="dl-fig dl-fig-wide" id="fig-50-0-map">
<img src="./img/tikz_ch50_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">Figure 50.1</span> The four questions that the single word uncertainty points to, and the sections that deal with each.

</figcaption>
</figure>

<div class="dl-table" id="tab-50-0-master">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 50.1</span> The methods dealt with in this chapter. Costs are multiples of $1$ standard training run, and the measured values come from the notebooks in the text.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Method</strong>

</th><th style="text-align:left">

<strong>What it approximates</strong>

</th><th style="text-align:left">

<strong>Training cost</strong>

</th><th style="text-align:left">

<strong>Inference cost</strong>

</th><th style="text-align:left">

<strong>What it captures</strong>

</th><th style="text-align:left">

<strong>What it misses</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

mean-field VI

</td><td style="text-align:left">

the posterior as a diagonal Gaussian

</td><td style="text-align:left">

$1$–$3\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

per-coordinate variance

</td><td style="text-align:left">

correlation, multimodality

</td></tr>
<tr><td style="text-align:left">

Laplace

</td><td style="text-align:left">

quadratic expansion around the mode

</td><td style="text-align:left">

$1\times{+}H$

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

curvature

</td><td style="text-align:left">

other modes

</td></tr>
<tr><td style="text-align:left">

SWAG

</td><td style="text-align:left">

first- and second-order statistics of the SGD trajectory

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

width of the trajectory

</td><td style="text-align:left">

what lies off the trajectory

</td></tr>
<tr><td style="text-align:left">

deep ensembles

</td><td style="text-align:left">

a mixture of several modes

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

distinct solutions

</td><td style="text-align:left">

the shape of the posterior

</td></tr>
<tr><td style="text-align:left">

MC dropout

</td><td style="text-align:left">

the variance of injected noise

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

almost nothing

</td><td style="text-align:left">

data dependence

</td></tr>
<tr><td style="text-align:left">

temperature scaling

</td><td style="text-align:left">

— (post hoc calibration)

</td><td style="text-align:left">

$0$

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

the probability scale

</td><td style="text-align:left">

ranking, subgroups

</td></tr>
<tr><td style="text-align:left">

conformal prediction

</td><td style="text-align:left">

— (distribution-free)

</td><td style="text-align:left">

$0$

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

marginal coverage

</td><td style="text-align:left">

conditional coverage

</td></tr>
</tbody>
</table>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[50.1 Epistemic and Aleatoric Uncertainty](./50-1.md)

<ul>
<li>

[50.1.1 Decomposing the Total Predictive Entropy into Two Components](./50-1.md#subsec-50-1-1)

</li>
<li>

[50.1.2 What Shrinks as Data Grow and What Does Not](./50-1.md#subsec-50-1-2)

</li>
<li>

[50.1.3 Confirming That the Bayes Risk Is a Lower Bound on Aleatoric Uncertainty](./50-1.md#subsec-50-1-3)

</li>
<li>

[50.1.4 Computing the Two Components for a Gaussian Mixture](./50-1.md#subsec-50-1-4)

</li>
<li>

[50.1.5 Measuring the Change in the Two Components as the Amount of Data Grows](./50-1.md#subsec-50-1-5)

</li>
<li>

[50.1.6 A Distinction That Depends on the Model and the Representation](./50-1.md#subsec-50-1-6)

</li>
<li>

[50.1.7 One Decomposition, Based on a Particular Information-Theoretic Definition](./50-1.md#subsec-50-1-7)

</li>
</ul>
</li>
<li>

[50.2 Bayesian Neural Networks and Variational Approximation](./50-2.md)

<ul>
<li>

[50.2.1 The Formulation and the Intractability of the Posterior](./50-2.md#subsec-50-2-1)

</li>
<li>

[50.2.2 The Mean-Field Variational Approximation and the Loss of Correlations between Parameters](./50-2.md#subsec-50-2-2)

</li>
<li>

[50.2.3 Interpreting Weight-Space Priors in Function Space](./50-2.md#subsec-50-2-3)

</li>
<li>

[50.2.4 Computing the Function Prior Induced by a Weight Prior in a One-Layer Network](./50-2.md#subsec-50-2-4)

</li>
<li>

[50.2.5 Comparing the Mean-Field Approximation with Exact Sampling](./50-2.md#subsec-50-2-5)

</li>
<li>

[50.2.6 The Observation That Lowering the Temperature Improves Performance](./50-2.md#subsec-50-2-6)

</li>
<li>

[50.2.7 Balancing Computational Cost and Benefit](./50-2.md#subsec-50-2-7)

</li>
</ul>
</li>
<li>

[50.3 The Laplace Approximation and SWAG](./50-3.md)

<ul>
<li>

[50.3.1 Quadratic Expansion around the Maximum and the Hessian as a Precision Matrix](./50-3.md#subsec-50-3-1)

</li>
<li>

[50.3.2 Hessian Approximations and Linearizing the Posterior Predictive](./50-3.md#subsec-50-3-2)

</li>
<li>

[50.3.3 A Low-Cost Method That Approximates the Posterior with Trajectory Statistics](./50-3.md#subsec-50-3-3)

</li>
<li>

[50.3.4 Confirming That the Approximation Is Exact for Linear Regression](./50-3.md#subsec-50-3-4)

</li>
<li>

[50.3.5 Applying It Post Hoc and Measuring the Improvement in Calibration](./50-3.md#subsec-50-3-5)

</li>
<li>

[50.3.6 The Problem of Underestimating Uncertainty by Capturing a Single Mode](./50-3.md#subsec-50-3-6)

</li>
<li>

[50.3.7 Places Where the Same Hessian Serves Three Purposes](./50-3.md#subsec-50-3-7)

</li>
</ul>
</li>
<li>

[50.4 Why Deep Ensembles Are Strong](./50-4.md)

<ul>
<li>

[50.4.1 The Variance-Reduction Effect, and Mode Exploration beyond It](./50-4.md#subsec-50-4-1)

</li>
<li>

[50.4.2 The Debate over Whether They Can Be Read from a Bayesian Viewpoint](./50-4.md#subsec-50-4-2)

</li>
<li>

[50.4.3 Trading Ensemble Size against Individual Model Size](./50-4.md#subsec-50-4-3)

</li>
<li>

[50.4.4 Computing the Variance Reduction as a Function of Ensemble Size](./50-4.md#subsec-50-4-4)

</li>
<li>

[50.4.5 Comparison with a Single Large Model under the Same Total Parameter Budget](./50-4.md#subsec-50-4-5)

</li>
<li>

[50.4.6 The Gain That Shrinks When Starting from the Same Initialization](./50-4.md#subsec-50-4-6)

</li>
<li>

[50.4.7 Inference Cost, and What Is Lost in Recovering It by Distillation](./50-4.md#subsec-50-4-7)

</li>
</ul>
</li>
<li>

[50.5 What MC Dropout Really Is](./50-5.md)

<ul>
<li>

[50.5.1 Empirical Evidence That the Posterior Width Is Determined by the Rate, Not by the Data](./50-5.md#subsec-50-5-1)

</li>
<li>

[50.5.2 Its Place on Real Benchmarks Compared with Other Methods](./50-5.md#subsec-50-5-2)

</li>
<li>

[50.5.3 Cost and Ease of Implementation as Reasons for Its Survival](./50-5.md#subsec-50-5-3)

</li>
<li>

[50.5.4 Computing the Relation between the Rate and the Predictive Variance](./50-5.md#subsec-50-5-4)

</li>
<li>

[50.5.5 Confirming That Epistemic Uncertainty Does Not Shrink as Data Grow](./50-5.md#subsec-50-5-5)

</li>
<li>

[50.5.6 Matching the Computational Budget When Comparing Uncertainty Methods](./50-5.md#subsec-50-5-6)

</li>
<li>

[50.5.7 Reporting the Variance of the Estimate with the Number of Forward Passes](./50-5.md#subsec-50-5-7)

</li>
</ul>
</li>
<li>

[50.6 Calibration and Temperature Scaling](./50-6.md)

<ul>
<li>

[50.6.1 The Definition of Calibration, the Computation of ECE, and the Problems of ECE Itself](./50-6.md#subsec-50-6-1)

</li>
<li>

[50.6.2 Deriving Temperature Scaling and Proving That It Does Not Change Accuracy](./50-6.md#subsec-50-6-2)

</li>
<li>

[50.6.3 The Relation to Proper Scoring Rules — Decomposing into Calibration and Sharpness](./50-6.md#subsec-50-6-3)

</li>
<li>

[50.6.4 Computing How the Value Changes with the Number of Bins](./50-6.md#subsec-50-6-4)

</li>
<li>

[50.6.5 Fitting the Temperature and Drawing a Reliability Diagram](./50-6.md#subsec-50-6-5)

</li>
<li>

[50.6.6 Calibrated Overall, Yet Possibly Not in Subgroups](./50-6.md#subsec-50-6-6)

</li>
<li>

[50.6.7 The Circularity That Calibration Breaks When the Distribution Shifts](./50-6.md#subsec-50-6-7)

</li>
</ul>
</li>
<li>

[50.7 Conformal Prediction](./50-7.md)

<ul>
<li>

[50.7.1 Split Conformal Prediction and the Proof of Marginal Coverage](./50-7.md#subsec-50-7-1)

</li>
<li>

[50.7.2 The Choice of Nonconformity Score Determines Set Size and Conditional Properties](./50-7.md#subsec-50-7-2)

</li>
<li>

[50.7.3 The Impossibility of Conditional Coverage and Approximate Alternatives](./50-7.md#subsec-50-7-3)

</li>
<li>

[50.7.4 Deriving the Exact Form of the Finite-Sample Guarantee](./50-7.md#subsec-50-7-4)

</li>
<li>

[50.7.5 Building Prediction Sets and Verifying Coverage](./50-7.md#subsec-50-7-5)

</li>
<li>

[50.7.6 A Marginal Guarantee Is Not a Guarantee about Individual Predictions](./50-7.md#subsec-50-7-6)

</li>
<li>

[50.7.7 When Exchangeability Breaks, the Guarantee Disappears](./50-7.md#subsec-50-7-7)

</li>
</ul>
</li>
<li>

[50.8 Selective Prediction and Risk–Coverage Curves](./50-8.md)

<ul>
<li>

[50.8.1 Formulating Classification with a Reject Option, and the Optimal Rejection Rule](./50-8.md#subsec-50-8-1)

</li>
<li>

[50.8.2 The Risk–Coverage Curve and AURC, and Why They Measure Something Other Than Calibration](./50-8.md#subsec-50-8-2)

</li>
<li>

[50.8.3 Integrating into Training versus Post Hoc Thresholds](./50-8.md#subsec-50-8-3)

</li>
<li>

[50.8.4 Deriving the Rejection Threshold from the Cost Matrix in a Two-Class Problem](./50-8.md#subsec-50-8-4)

</li>
<li>

[50.8.5 Comparing Risk–Coverage Curves across Several Uncertainty Measures](./50-8.md#subsec-50-8-5)

</li>
<li>

[50.8.6 A High Rejection Rate Changes the Distribution of the Remaining Samples](./50-8.md#subsec-50-8-6)

</li>
<li>

[50.8.7 Who Handles the Rejected Samples?](./50-8.md#subsec-50-8-7)

</li>
</ul>
</li>
<li>

[50.9 Connecting Uncertainty to Decisions](./50-9.md)

<ul>
<li>

[50.9.1 The Role of Uncertainty in the Framework of Expected-Utility Maximization](./50-9.md#subsec-50-9-1)

</li>
<li>

[50.9.2 Why Calibrated Probabilities Are Essential for Decisions with Asymmetric Costs](./50-9.md#subsec-50-9-2)

</li>
<li>

[50.9.3 Active Learning, Human Intervention, and the Link to Sequential Decisions](./50-9.md#subsec-50-9-3)

</li>
<li>

[50.9.4 Deriving the Optimal Decision Rule from a Given Cost Matrix](./50-9.md#subsec-50-9-4)

</li>
<li>

[50.9.5 Measuring How the Expected Cost Changes before and after Calibration](./50-9.md#subsec-50-9-5)

</li>
<li>

[50.9.6 Good Uncertainty Estimates Are of No Use if the Decision Rule Is Wrong](./50-9.md#subsec-50-9-6)

</li>
<li>

[50.9.7 A View That Ties Interpretation, Robustness, and Uncertainty Together](./50-9.md#subsec-50-9-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[aleatoric uncertainty](./50-1.md#idx-1)

</li>
<li>

[Chow’s rejection rule](./50-8.md#idx-14)

</li>
<li>

[cold posterior](./50-2.md#idx-3)

</li>
<li>

[deep ensembles](./50-4.md#idx-5)

</li>
<li>

[epistemic uncertainty](./50-1.md#idx-2)

</li>
<li>

[error–diversity decomposition](./50-4.md#idx-6)

</li>
<li>

[exchangeability](./50-7.md#idx-11)

</li>
<li>

[expected calibration error](./50-6.md#idx-8)

</li>
<li>

[MC dropout](./50-5.md#idx-7)

</li>
<li>

[nonconformity score](./50-7.md#idx-12)

</li>
<li>

[risk–coverage curve](./50-8.md#idx-15)

</li>
<li>

[selective predictor](./50-8.md#idx-13)

</li>
<li>

[split conformal prediction](./50-7.md#idx-10)

</li>
<li>

[SWAG](./50-3.md#idx-4)

</li>
<li>

[temperature scaling](./50-6.md#idx-9)

</li>
</ul>

</div>
