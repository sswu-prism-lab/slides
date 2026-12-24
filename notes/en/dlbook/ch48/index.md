---
title: "Chapter 48 Adversarial Robustness"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 48</span> Adversarial Robustness {#top}

<span class="dl-lettrine">T</span>he two preceding chapters asked what a model looks at and what it computes. This chapter changes direction: <em>when does a model break down?</em>

Breaking it is astonishingly cheap. Adding to each pixel a value smaller than a third of the standard deviation is enough. Yet scattering the same magnitude at random does nothing. This chapter starts from that gap. <strong>Vulnerability is not “weakness to noise” but a problem of particular directions.</strong>

This chapter carries one risk that no other chapter does: <strong>robustness is a field in which the measurement is the claim.</strong> With a fixed test set anyone gets the same accuracy, but robust accuracy depends on <em>who attacked, and how hard</em>. Measured with a weak attack, any model looks strong, and defenses that were actually published that way later collapsed. So this chapter does not stop at listing methods; in every section it also sets up <strong>the form that a robustness claim must take</strong>.

The order is as follows. We confirm the phenomenon and set up the vocabulary of threat models ([Section 48.1](./48-1.md)), lay out two hypotheses about why this happens ([Section 48.2](./48-2.md)), define attacks ([Section 48.3](./48-3.md)), look at the defense that works best and at its cost ([Section 48.4](./48-4.md)), move on to defenses that come with proofs ([Section 48.5](./48-5.md)), build for ourselves the ways in which evaluation fails ([Section 48.6](./48-6.md)), confirm the theoretical limits ([Section 48.7](./48-7.md)), and finally see how all of this differs from robustness under natural distributions ([Section 48.8](./48-8.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that runs through this chapter</div>

<strong>Robustness is not a single metric but a value relative to a threat model, and a robustness number that does not state the threat model and the strength of the attack cannot be interpreted.</strong>

</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[48.1 The Existence of Adversarial Examples](./48-1.md)

<ul>
<li>

[48.1.1 The Definitions, and the Declaration That They Mean Nothing without a Threat Model](./48-1.md#subsec-48-1-1)

</li>
<li>

[48.1.2 The Universality of Their Existence across Models and Modalities](./48-1.md#subsec-48-1-2)

</li>
<li>

[48.1.3 Transferability and the Possibility of Black-Box Attacks](./48-1.md#subsec-48-1-3)

</li>
<li>

[48.1.4 The Closed Form of the Optimal Perturbation for Linear Models](./48-1.md#subsec-48-1-4)

</li>
<li>

[48.1.5 Accuracy Curves as a Function of Perturbation Size](./48-1.md#subsec-48-1-5)

</li>
<li>

[48.1.6 Bug or Feature?](./48-1.md#subsec-48-1-6)

</li>
<li>

[48.1.7 Where the Baseline Lies, Given That Human Perception Can Also Be Manipulated](./48-1.md#subsec-48-1-7)

</li>
</ul>
</li>
<li>

[48.2 The High-Dimensional Linearity Hypothesis](./48-2.md)

<ul>
<li>

[48.2.1 Computing the Change in the Logit, and Vulnerability in High Dimensions](./48-2.md#subsec-48-2-1)

</li>
<li>

[48.2.2 What This Hypothesis Explains and What It Does Not](./48-2.md#subsec-48-2-2)

</li>
<li>

[48.2.3 The Competing Hypothesis That Adversarial Directions Are Useful Signals, and Its Experimental Design](./48-2.md#subsec-48-2-3)

</li>
<li>

[48.2.4 Computing How the Perturbation Size Scales with Dimension](./48-2.md#subsec-48-2-4)

</li>
<li>

[48.2.5 A Scaled-Down Reproduction of the Non-Robust Features Experiment](./48-2.md#subsec-48-2-5)

</li>
<li>

[48.2.6 The Strong Claim That Vulnerability Is a Property of the Data, and the Evidence for It](./48-2.md#subsec-48-2-6)

</li>
<li>

[48.2.7 Not Presenting the Two Hypotheses as an Either-Or](./48-2.md#subsec-48-2-7)

</li>
</ul>
</li>
<li>

[48.3 FGSM, PGD, and the Definition of Threat Models](./48-3.md)

<ul>
<li>

[48.3.1 The Five Components of a Threat Model](./48-3.md#subsec-48-3-1)

</li>
<li>

[48.3.2 Definitions of the Two Attacks and Their Place as Baselines](./48-3.md#subsec-48-3-2)

</li>
<li>

[48.3.3 Other Threat Models](./48-3.md#subsec-48-3-3)

</li>
<li>

[48.3.4 Deriving How the Shape of the Optimal Perturbation Differs by Norm](./48-3.md#subsec-48-3-4)

</li>
<li>

[48.3.5 Attack Success Rate as a Function of the Numbers of Steps and Restarts](./48-3.md#subsec-48-3-5)

</li>
<li>

[48.3.6 The Norm Ball Is a Crude Proxy for Perceptual Similarity](./48-3.md#subsec-48-3-6)

</li>
<li>

[48.3.7 The Meaninglessness of Robustness Claims That Do Not State a Threat Model](./48-3.md#subsec-48-3-7)

</li>
</ul>
</li>
<li>

[48.4 Adversarial Training and the Robustness–Accuracy Trade-off](./48-4.md)

<ul>
<li>

[48.4.1 The Minimax Formulation and Approximating the Inner Maximization](./48-4.md#subsec-48-4-1)

</li>
<li>

[48.4.2 A Toy Construction Showing When the Trade-off Is Inevitable](./48-4.md#subsec-48-4-2)

</li>
<li>

[48.4.3 The Objection That It Eases with Enough Data](./48-4.md#subsec-48-4-3)

</li>
<li>

[48.4.4 Robust and Accurate Classifiers in the Two-Gaussian Example](./48-4.md#subsec-48-4-4)

</li>
<li>

[48.4.5 Drawing the Robustness–Accuracy Curve with Adversarial Training](./48-4.md#subsec-48-4-5)

</li>
<li>

[48.4.6 Why the Comparison Must Be with a Baseline of Equal Budget](./48-4.md#subsec-48-4-6)

</li>
<li>

[48.4.7 Overfitting to a Particular Threat Model](./48-4.md#subsec-48-4-7)

</li>
</ul>
</li>
<li>

[48.5 Certified Defenses and Randomized Smoothing](./48-5.md)

<ul>
<li>

[48.5.1 The Definition of Certification and Its Fundamental Difference from Empirical Defenses](./48-5.md#subsec-48-5-1)

</li>
<li>

[48.5.2 Deriving the Certified Radius of Randomized Smoothing](./48-5.md#subsec-48-5-2)

</li>
<li>

[48.5.3 Interval Bound Propagation and Its Looseness](./48-5.md#subsec-48-5-3)

</li>
<li>

[48.5.4 Computing the Relation between the Smoothing Noise Level and the Certified Radius](./48-5.md#subsec-48-5-4)

</li>
<li>

[48.5.5 The Trade-off between Certified Radius and Accuracy as a Function of the Smoothing Noise Level](./48-5.md#subsec-48-5-5)

</li>
<li>

[48.5.6 Quantifying the Conservativeness of the Guarantee](./48-5.md#subsec-48-5-6)

</li>
<li>

[48.5.7 The Practical Limit of an Inference Cost Proportional to the Number of Samples](./48-5.md#subsec-48-5-7)

</li>
</ul>
</li>
<li>

[48.6 The Illusion of Gradient Masking — Pitfalls in Evaluating Defenses](./48-6.md)

<ul>
<li>

[48.6.1 The Definition of Gradient Masking and Why It Looks Like a Defense](./48-6.md#subsec-48-6-1)

</li>
<li>

[48.6.2 Three Diagnostic Signals as a Checklist](./48-6.md#subsec-48-6-2)

</li>
<li>

[48.6.3 The Principle That Only Attacks Designed with Knowledge of the Defense Count as Evaluation](./48-6.md#subsec-48-6-3)

</li>
<li>

[48.6.4 Arguing Why Defenses That Obfuscate Gradients Are Fake](./48-6.md#subsec-48-6-4)

</li>
<li>

[48.6.5 Building and Defeating a Gradient-Masking Defense](./48-6.md#subsec-48-6-5)

</li>
<li>

[48.6.6 When Many Published Defenses Collapsed before Adaptive Attacks](./48-6.md#subsec-48-6-6)

</li>
<li>

[48.6.7 The Establishment of the Norm of Designing and Reporting One’s Own Adaptive Attacks](./48-6.md#subsec-48-6-7)

</li>
</ul>
</li>
<li>

[48.7 The Sample Complexity of Robustness and Theoretical Limits](./48-7.md)

<ul>
<li>

[48.7.1 The Result That Robust Learning Requires More Samples](./48-7.md#subsec-48-7-1)

</li>
<li>

[48.7.2 Hardness from the Viewpoint of Computational Complexity](./48-7.md#subsec-48-7-2)

</li>
<li>

[48.7.3 Inevitability in High Dimensions Seen through the Isoperimetric Inequality](./48-7.md#subsec-48-7-3)

</li>
<li>

[48.7.4 Computing the Ratio of the Two Sample Complexities in the Gaussian Model](./48-7.md#subsec-48-7-4)

</li>
<li>

[48.7.5 Convergence Rates of Robust and Standard Accuracy as a Function of the Number of Samples](./48-7.md#subsec-48-7-5)

</li>
<li>

[48.7.6 A Lower Bound for Particular Data Models](./48-7.md#subsec-48-7-6)

</li>
<li>

[48.7.7 A Matter of Cost, Not Impossibility in Principle](./48-7.md#subsec-48-7-7)

</li>
</ul>
</li>
<li>

[48.8 Robustness under Natural Distributions](./48-8.md)

<ul>
<li>

[48.8.1 The Low Correlation between Common-Corruption Robustness and Adversarial Robustness](./48-8.md#subsec-48-8-1)

</li>
<li>

[48.8.2 Formalizing Texture Bias and Designing a Cue-Conflict Experiment](./48-8.md#subsec-48-8-2)

</li>
<li>

[48.8.3 Augmentation-Based Mitigation and Its Limits](./48-8.md#subsec-48-8-3)

</li>
<li>

[48.8.4 Predicting and Verifying Which Augmentation Helps against Which Corruption](./48-8.md#subsec-48-8-4)

</li>
<li>

[48.8.5 Accuracy Loss by Corruption Type and Its Correlation with Adversarial Robustness](./48-8.md#subsec-48-8-5)

</li>
<li>

[48.8.6 Not Treating the Two Goals as One](./48-8.md#subsec-48-8-6)

</li>
<li>

[48.8.7 How Putting a Benchmark’s Corruption Types into Augmentation Invalidates the Evaluation](./48-8.md#subsec-48-8-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[adaptive attack](./48-6.md#idx-11)

</li>
<li>

[adversarial example](./48-1.md#idx-1)

</li>
<li>

[adversarial training](./48-4.md#idx-7)

</li>
<li>

[certified robustness](./48-5.md#idx-8)

</li>
<li>

[common corruptions](./48-8.md#idx-13)

</li>
<li>

[cue-conflict stimulus](./48-8.md#idx-14)

</li>
<li>

[fast gradient sign method](./48-3.md#idx-5)

</li>
<li>

[gradient masking](./48-6.md#idx-10)

</li>
<li>

[high-dimensional linearity hypothesis](./48-2.md#idx-3)

</li>
<li>

[non-robust features](./48-2.md#idx-4)

</li>
<li>

[projected gradient descent](./48-3.md#idx-6)

</li>
<li>

[randomized smoothing](./48-5.md#idx-9)

</li>
<li>

[robust sample complexity](./48-7.md#idx-12)

</li>
<li>

[shape-following rate](./48-8.md#idx-15)

</li>
<li>

[threat model](./48-1.md#idx-2)

</li>
</ul>

</div>
