---
title: "Part 8 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 8 Closing {#top}

Over seven chapters, Part&nbsp;8 established a single discipline: <strong>attach to every trustworthiness claim the information that must come with it.</strong> The topics of this part are all easy to call “good” and hard to verify, so without discipline the discussion ends as an exchange of adjectives.

First, the list of failures. <strong>Across the seven chapters we met the same form of failure seven times</strong>: the moment something was summarized in a single number, different failures folded into the same value. Attribution mass and hits reversed the ranking ([Section 46.1.6](../ch46/46-1.md#subsec-46-1-6)), complete ablation made two layers look alike ([Section 47.4.7](../ch47/47-4.md#subsec-47-4-7)), a weak attack made a defense look strong ([Section 48.3.5](../ch48/48-3.md#subsec-48-3-5)), a distance between input distributions did not respond to concept shift ([Section 49.1.5](../ch49/49-1.md#subsec-49-1-5)), a single ECE could not tell a constant predictor from a good model ([Section 50.6.1](../ch50/50-6.md#subsec-50-6-1)), marginal fairness metrics hid subgroup gaps ([Section 51.5.5](../ch51/51-5.md#subsec-51-5-5)), and average attack accuracy hid concentrated privacy risk ([Section 52.1.3](../ch52/52-1.md#subsec-52-1-3)).

So what this part leaves behind is not a list of methods but <strong>a form of reporting</strong>. The table below is that form, made to be taken out and used every time one reads a paper.

This closing has six parts: the reporting protocol table, eight misconceptions, five computations that must be done by hand, twenty-two self-check questions, a list of open problems, and a connection map of the seven chapters.

## Reporting Protocol Table {#s-1}

This is the core output of this part. When reading or writing a claim in the left column, check that the right column comes with it. The three markers mean: <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span> a claim that does not hold unless compared with random or trivial baselines, <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span> a claim that cannot be reproduced unless its choices are stated, and <span style="color:#D55E00"><strong>&#91;Intervention&#93;</strong></span> a claim that observation alone does not support.

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Type of claim</strong>

</th><th style="text-align:left">

<strong>Information that must accompany it</strong>

</th><th style="text-align:center">

<strong>Basis</strong>

</th></tr>
</thead>
<tbody>
<tr><td colspan="3" style="text-align:left">

<em>Interpretation — Chapters&nbsp;[46](../ch46/index.md) and&nbsp;[47](../ch47/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“this attribution method is better”

</td><td style="text-align:left">

a random baseline, whether it passes the sanity checks, and the two scoring criteria (mass and hits) reported separately <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 46.7.6](../ch46/46-7.md#subsec-46-7-6)

</td></tr>
<tr><td style="text-align:left">

“this attribution explains X”

</td><td style="text-align:left">

the baseline and the grounds for choosing it <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 46.3.6](../ch46/46-3.md#subsec-46-3-6)

</td></tr>
<tr><td style="text-align:left">

“this circuit computes Y”

</td><td style="text-align:left">

intervention experiments, falsifiable predictions, a sweep of ablation strength <span style="color:#D55E00"><strong>&#91;Intervention&#93;</strong></span>

</td><td style="text-align:center">

[Section 47.6.1](../ch47/47-6.md#subsec-47-6-1)

</td></tr>
<tr><td style="text-align:left">

“this direction carries a feature”

</td><td style="text-align:left">

the intervention effect of a random-direction control <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 47.3.6](../ch47/47-3.md#subsec-47-3-6)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>Robustness — Chapters&nbsp;[48](../ch48/index.md) and&nbsp;[49](../ch49/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“this defense is robust”

</td><td style="text-align:left">

the threat model, the attack strength (steps and restarts), the results of adaptive attacks <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 48.6.7](../ch48/48-6.md#subsec-48-6-7)

</td></tr>
<tr><td style="text-align:left">

“the certified radius is R”

</td><td style="text-align:left">

$\sigma$, the number of samples $n$, the radius ceiling, what was attacked <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 48.5.7](../ch48/48-5.md#subsec-48-5-7)

</td></tr>
<tr><td style="text-align:left">

“it is robust to distribution shift”

</td><td style="text-align:left">

which type (covariate, label, or concept) and the grounds <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 49.1.7](../ch49/49-1.md#subsec-49-1-7)

</td></tr>
<tr><td style="text-align:left">

“corrected by importance weighting”

</td><td style="text-align:left">

ESS, maximum weight, truncation threshold, support overlap <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 49.2.7](../ch49/49-2.md#subsec-49-2-7)

</td></tr>
<tr><td style="text-align:left">

“domain generalization improved”

</td><td style="text-align:left">

the model-selection protocol, and an ERM baseline under the same protocol <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 49.5.6](../ch49/49-5.md#subsec-49-5-6)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>Uncertainty — [Chapter 50](../ch50/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“the uncertainty estimate is good”

</td><td style="text-align:left">

the same computational budget ($M$), two criteria (does it shrink as the data grows / does it grow outside the data) <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 50.5.6](../ch50/50-5.md#subsec-50-5-6)

</td></tr>
<tr><td style="text-align:left">

“it is well calibrated”

</td><td style="text-align:left">

the number and scheme of the ECE bins, a proper scoring rule, ECE by subgroup <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 50.6.4](../ch50/50-6.md#subsec-50-6-4)

</td></tr>
<tr><td style="text-align:left">

“it guarantees $90\%$”

</td><td style="text-align:left">

$\alpha$, the nonconformity score, $n_\mathrm{cal}$, set size, empty-set rate, coverage by group <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 50.7.4](../ch50/50-7.md#subsec-50-7-4)

</td></tr>
<tr><td style="text-align:left">

“rejection raised accuracy”

</td><td style="text-align:left">

coverage, the change in the remaining distribution, the handling path for rejected samples <span style="color:#D55E00"><strong>&#91;Intervention&#93;</strong></span>

</td><td style="text-align:center">

[Section 50.8.6](../ch50/50-8.md#subsec-50-8-6)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>Fairness — [Chapter 51](../ch51/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“this model is fair”

</td><td style="text-align:left">

which family, the values of the other two families, the grounds for choosing that family <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 51.1.5](../ch51/51-1.md#subsec-51-1-5)

</td></tr>
<tr><td style="text-align:left">

“we did not use the protected attribute”

</td><td style="text-align:left">

the accuracy of predicting $A$ from the features alone <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 51.4.5](../ch51/51-4.md#subsec-51-4-5)

</td></tr>
<tr><td style="text-align:left">

“we improved the worst group”

</td><td style="text-align:left">

the group definition and its grounds, the evaluation distribution, the loss in average performance <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 51.5.7](../ch51/51-5.md#subsec-51-5-7)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>Privacy — [Chapter 52](../ch52/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“privacy is protected”

</td><td style="text-align:left">

the threat model and the quantitative values under it, TPR@low-FPR <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 52.1.3](../ch52/52-1.md#subsec-52-1-3)

</td></tr>
<tr><td style="text-align:left">

“it was not memorized”

</td><td style="text-align:left">

the exposure and the size of the candidate space (not whether extraction succeeded) <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 52.2.7](../ch52/52-2.md#subsec-52-2-7)

</td></tr>
<tr><td style="text-align:left">

“DP was applied”

</td><td style="text-align:left">

$(\nu,c,B,T,q)$, the accounting method, performance by group <span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span>

</td><td style="text-align:center">

[Section 52.4.7](../ch52/52-4.md#subsec-52-4-7)

</td></tr>
<tr><td style="text-align:left">

“it is safe because the data is synthetic”

</td><td style="text-align:left">

attack results on the original samples <span style="color:#0072B2"><strong>&#91;Control&#93;</strong></span>

</td><td style="text-align:center">

[Section 52.5.3](../ch52/52-5.md#subsec-52-5-3)

</td></tr>
</tbody>
</table>
</div>

Scanning the table vertically reveals one rule: <strong><span style="color:#009E73"><strong>&#91;Specification&#93;</strong></span> appears eleven times, the most of any marker.</strong> In the topics of this part, the most common failure is not a wrong calculation but <em>an unstated choice</em>, and that is why results do not reproduce.

## Eight Misconceptions {#s-2}

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:center">

<strong>&#35;</strong>

</th><th style="text-align:left">

<strong>Misconception</strong>

</th><th style="text-align:left">

<strong>Where to look</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:center">

1

</td><td style="text-align:left">

a pretty attribution map means an accurate explanation

</td><td style="text-align:left">

[Section 46.5.7](../ch46/46-5.md#subsec-46-5-7), [Section 46.8](../ch46/46-8.md)

</td></tr>
<tr><td style="text-align:center">

2

</td><td style="text-align:left">

integrated gradients give an objective attribution independent of the baseline

</td><td style="text-align:left">

[Section 46.3.7](../ch46/46-3.md#subsec-46-3-7)

</td></tr>
<tr><td style="text-align:center">

3

</td><td style="text-align:left">

Shapley values reveal causal contributions

</td><td style="text-align:left">

[Section 46.4.6](../ch46/46-4.md#subsec-46-4-6)

</td></tr>
<tr><td style="text-align:center">

4

</td><td style="text-align:left">

raising adversarial robustness also improves natural robustness

</td><td style="text-align:left">

[Section 48.8.6](../ch48/48-8.md#subsec-48-8-6)

</td></tr>
<tr><td style="text-align:center">

5

</td><td style="text-align:left">

conformal prediction gives guarantees about individual predictions

</td><td style="text-align:left">

[Section 50.7.6](../ch50/50-7.md#subsec-50-7-6)

</td></tr>
<tr><td style="text-align:center">

6

</td><td style="text-align:left">

one just needs an algorithm that satisfies all three fairness metrics

</td><td style="text-align:left">

[Section 51.2.6](../ch51/51-2.md#subsec-51-2-6)

</td></tr>
<tr><td style="text-align:center">

7

</td><td style="text-align:left">

a membership inference accuracy of $51\%$ means safety

</td><td style="text-align:left">

[Section 52.1.6](../ch52/52-1.md#subsec-52-1-6)

</td></tr>
<tr><td style="text-align:center">

8

</td><td style="text-align:left">

using synthetic data guarantees privacy

</td><td style="text-align:left">

[Section 52.5.3](../ch52/52-5.md#subsec-52-5-3)

</td></tr>
</tbody>
</table>
</div>

The eight misconceptions fall into two groups. Numbers 1–3 are misconceptions about <strong>what an explanation means</strong>, and 4–8 are misconceptions about <strong>what a guarantee means</strong>. Among the last five, 5 and 7 share the same structure: <em>reading a statement about an average as a statement about an individual</em>.

## Five Computations of This Part {#s-3}

<strong>Anyone who has not done these by hand has not read this part.</strong> The five computations are independent of one another, and each sits at the center of a chapter.

<ol class="dl-list">
<li>

<strong>The completeness axiom of integrated gradients</strong> ([Section 46.2.1](../ch46/46-2.md#subsec-46-2-1)). Why the path integral sums exactly to $f(x)-f(x')$, and how much discretization breaks that equality ($O(1/m)$, not the theoretically predicted $O(1/m^2)$).

</li>
<li>

<strong>The certified radius of randomized smoothing</strong> ([Section 48.5.2](../ch48/48-5.md#subsec-48-5-2)). How $R=\tfrac{\sigma}{2}(\Phi^{-1}(\underline{p_A})-\Phi^{-1}(\overline{p_B}))$ comes out of Neyman–Pearson, and the ceiling $R_{\max}\approx\sigma\sqrt{2\ln n}$ imposed by the number of samples.

</li>
<li>

<strong>The uncertainty decomposition</strong> ([Section 50.1.1](../ch50/50-1.md#subsec-50-1-1)). Predictive entropy $=$ aleatoric $+$ epistemic. It follows in two lines from the definition of mutual information, but it is a formula that is hard <em>to read</em>.

</li>
<li>

<strong>The finite-sample coverage guarantee of conformal prediction</strong> ([Section 50.7.1](../ch50/50-7.md#subsec-50-7-1)). A proof that uses only exchangeability: from the uniformity of the $n+1$ ranks, the arithmetic $k/(n{+}1)$ follows.

</li>
<li>

<strong>The incompatibility of fairness criteria</strong> ([Section 51.2.1](../ch51/51-2.md#subsec-51-2-1)). Two lines from Chouldechova’s identity $\mathrm{FPR}=\tfrac{p}{1-p}\cdot\tfrac{1-\mathrm{PPV}}{\mathrm{PPV}}(1-\mathrm{FNR})$. And with the separate proof for independence $\wedge$ separation, the point of this computation extends to <strong>the two theorems having different escape routes</strong>.

</li>
</ol>

Two more are worth adding to the five. <strong>That temperature scaling does not change accuracy</strong> ([Section 50.6.2](../ch50/50-6.md#subsec-50-6-2)) and <strong>the sensitivity derivation of DP noise</strong> ([Section 52.3.4](../ch52/52-3.md#subsec-52-3-4)) take three lines each, but they are the three lines used most often in this part.

## Twenty-Two Self-Check Questions {#s-4}

### Derivation: Seven Questions {#s-5}

<ol class="dl-list">
<li>

The five computations above.

</li>
<li>

&#91;6.&#93; Show that temperature scaling preserves the $\arg\max$, that in the binary case it preserves even the ranking, and, with a counterexample, that for $K>2$ preservation of the ranking is <em>not guaranteed</em> ([Section 50.6.2](../ch50/50-6.md#subsec-50-6-2)).

</li>
<li>

&#91;7.&#93; Show that clipping per-sample gradients at $c$ makes the $\ell_2$ sensitivity $c$, and derive that the noise carried by the batch mean is $\nu c/B$. Then explain why $c$ does not enter $\varepsilon$ ([Section 52.4.4](../ch52/52-4.md#subsec-52-4-4)).

</li>
</ol>

### Computation: Five Questions {#s-6}

<ol class="dl-list">
<li>

Bin dependence of ECE. How much the ECE of the same predictions varies with the number of bins, and why that bias is $O(\sqrt{B/n})$ ([Section 50.6.4](../ch50/50-6.md#subsec-50-6-4)).

</li>
<li>

Effective sample size. Derive $\mathrm{ESS}/n\approx e^{-\delta^2 d}$ and compute it at $d=10,\delta=0.5$ ([Section 49.2.2](../ch49/49-2.md#subsec-49-2-2)).

</li>
<li>

Certified radius. Given $\sigma$ and $n$, compute $R_{\max}$ ([Section 48.5.7](../ch48/48-5.md#subsec-48-5-7)).

</li>
<li>

Rejection threshold. Derive the rejection band from the cost matrix $(C_\mathrm{FP},C_\mathrm{FN},C_\mathrm{rej})$ ([Section 50.8.4](../ch50/50-8.md#subsec-50-8-4)).

</li>
<li>

Base-rate differences and metric conflict. Compute the PPV gap for $p_0=0.3$, $p_1=0.7$ under equalized odds ([Section 51.2.4](../ch51/51-2.md#subsec-51-2-4)).

</li>
</ol>

### Diagnosis: Five Questions {#s-7}

<ol class="dl-list">
<li>

Detecting gradient masking. Write down the three signals, and a procedure for confirming with BPDA ([Section 48.6.2](../ch48/48-6.md#subsec-48-6-2)).

</li>
<li>

Telling types of distribution shift apart. Which of the three types <em>cannot be verified</em>, and why ([Section 49.1.3](../ch49/49-1.md#subsec-49-1-3))?

</li>
<li>

Detecting shortcuts. When worst-group performance collapses, design a control that confirms the shortcut is the cause ([Section 51.5.5](../ch51/51-5.md#subsec-51-5-5)).

</li>
<li>

Subgroup calibration failure. Construct a case where the overall ECE is small but a subgroup’s is large, and explain why temperature scaling does not fix it ([Section 50.6.6](../ch50/50-6.md#subsec-50-6-6)).

</li>
<li>

Feature splitting. When the SAE dictionary is enlarged, design a test that tells whether a new element is a split of an existing element or a new feature ([Section 47.3.5](../ch47/47-3.md#subsec-47-3-5)).

</li>
</ol>

### Design: Five Questions {#s-8}

<ol class="dl-list">
<li>

A sanity-check protocol. Two randomization tests to apply to an attribution method, and the criteria for passing ([Section 46.8](../ch46/46-8.md)).

</li>
<li>

Adaptive attacks. Against a given defense, what to change before attacking again ([Section 48.6.3](../ch48/48-6.md#subsec-48-6-3)).

</li>
<li>

Falsifiable interpretability claims. A procedure for extracting predictions from a circuit hypothesis so that it can fail ([Section 47.6.1](../ch47/47-6.md#subsec-47-6-1)).

</li>
<li>

Grounds for choosing a fairness metric. Pick one application, and write on one page which of the three families to give up and on what grounds ([Section 51.2.3](../ch51/51-2.md#subsec-51-2-3)).

</li>
<li>

Specifying the threat model. The four items to write down before choosing a privacy defense ([Section 52.5.4](../ch52/52-5.md#subsec-52-5-4)).

</li>
</ol>

## Open Problems {#s-9}

<ul class="dl-list">
<li>

How should a ground truth for evaluating attribution methods be defined? This part detoured through <em>toy tasks with known answers</em>, and that detour does not carry over to real data.

</li>
<li>

Can mechanistic interpretability be scaled up to large models? There is as yet no evidence that the procedures that held in the three toy systems of [Chapter 47](../ch47/index.md) also hold at scale.

</li>
<li>

Is the robustness–accuracy trade-off fundamental, or a matter of insufficient data? In [Section 48.4.5](../ch48/48-4.md#subsec-48-4-5) the trade-off <em>did not appear</em>, while in [Section 48.7.5](../ch48/48-7.md#subsec-48-7-5) the gap in sample complexity was real. There is no theory connecting the two observations.

</li>
<li>

Can calibration be maintained under distribution shift? No known technique closes the circle of [Section 50.6.7](../ch50/50-6.md#subsec-50-6-7) (checking calibration requires labels, and calibration was assumed because there were no labels).

</li>
<li>

Which of the three fairness metrics should be used, and when? <strong>This is a question technology cannot answer.</strong> It is the only item this part chose not to answer, and that fact itself is a conclusion.

</li>
<li>

Can privacy, fairness, and utility be improved at the same time? In [Section 52.5.5](../ch52/52-5.md#subsec-52-5-5), none of the four settings won on all three axes at once, and the result of a combination could not be predicted from its parts either.

</li>
</ul>

## Connection Map of the Seven Chapters {#s-10}

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Planted here</strong>

</th><th style="text-align:left">

<strong>Paid off there</strong>

</th><th style="text-align:left">

<strong>What it reveals</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

[Section 46.8](../ch46/46-8.md) sanity checks

</td><td style="text-align:left">

[Section 48.6.7](../ch48/48-6.md#subsec-48-6-7) adaptive attacks

</td><td style="text-align:left">

both are devices that block <em>claims without controls</em>

</td></tr>
<tr><td style="text-align:left">

[Section 48.8.2](../ch48/48-8.md#subsec-48-8-2) texture–shape cues

</td><td style="text-align:left">

[Section 49.3.1](../ch49/49-3.md#subsec-49-3-1) shortcuts

</td><td style="text-align:left">

two names for the same phenomenon

</td></tr>
<tr><td style="text-align:left">

[Section 49.3.5](../ch49/49-3.md#subsec-49-3-5) artificial shortcuts

</td><td style="text-align:left">

[Section 51.5.1](../ch51/51-5.md#subsec-51-5-1) group DRO

</td><td style="text-align:left">

a robustness problem becomes a fairness problem

</td></tr>
<tr><td style="text-align:left">

[Section 49.6.6](../ch49/49-6.md#subsec-49-6-6) the circularity of calibration

</td><td style="text-align:left">

[Section 50.6.7](../ch50/50-6.md#subsec-50-6-7) distribution shift and calibration

</td><td style="text-align:left">

monitoring and uncertainty presuppose each other

</td></tr>
<tr><td style="text-align:left">

[Section 50.6.6](../ch50/50-6.md#subsec-50-6-6) subgroup calibration

</td><td style="text-align:left">

[Section 51.1.5](../ch51/51-1.md#subsec-51-1-5) the three families

</td><td style="text-align:left">

the limits of marginal metrics recur in fairness

</td></tr>
<tr><td style="text-align:left">

[Section 50.8.7](../ch50/50-8.md#subsec-50-8-7) rejected samples

</td><td style="text-align:left">

[Section 51.5.7](../ch51/51-5.md#subsec-51-5-7) group definitions

</td><td style="text-align:left">

rejection can concentrate on particular groups

</td></tr>
<tr><td style="text-align:left">

[Section 51.3.7](../ch51/51-3.md#subsec-51-3-7) collecting protected attributes

</td><td style="text-align:left">

[Section 52.5.6](../ch52/52-5.md#subsec-52-5-6) anonymization

</td><td style="text-align:left">

a direct collision of fairness and privacy

</td></tr>
<tr><td style="text-align:left">

[Section 51.6.2](../ch51/51-6.md#subsec-51-6-2) DP and minority groups

</td><td style="text-align:left">

[Section 52.4.6](../ch52/52-4.md#subsec-52-4-6) the long tail

</td><td style="text-align:left">

where [Section 39.1.2](../ch39/39-1.md#subsec-39-1-2) collides head-on

</td></tr>
</tbody>
</table>
</div>

The last two rows are the tightest knot in this part. <strong>Measuring fairness requires collecting protected attributes, protecting privacy requires erasing what is rare, and what is rare is precisely the minority group.</strong> The three demands interfere with one another on the same data, and none of them translates into the language of the others.

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that closes Part&nbsp;8</div>

<strong>Trustworthiness is not a single metric but a set of goals, and stating the trade-offs among them is the minimum requirement.</strong><br>  This sentence was staked at the beginning of [Chapter 46](../ch46/index.md) and gathered back in [Section 52.5.7](../ch52/52-5.md#subsec-52-5-7). The seven chapters confirmed the same thing, each in its own language, so compressing this part into one sentence leaves exactly this. And it must be remembered that this sentence is a <em>minimum</em> requirement: stating the trade-offs is the beginning, not the end.

</div>

The next part turns to scale. Everything treated here was confirmed by choosing <em>settings where it could be measured precisely in small models</em>; Part&nbsp;9 asks what becomes of those confirmations at scale, and what new problems scale itself creates.

</div>
