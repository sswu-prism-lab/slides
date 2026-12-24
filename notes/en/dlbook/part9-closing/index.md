---
title: "Part 9 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 9 Closing {#top}

Over five chapters, Part&nbsp;9 established a single discipline: <strong>do not forget that what one is optimizing differs from what one wants.</strong> The topics of this part stand in a different place from those of the previous eight parts. Here we dealt with situations in which the goal cannot be written as a loss function ([Chapter 55](../ch55/index.md)), can be written but cannot be measured ([Chapter 56](../ch56/index.md)), or can be measured but cannot be seen after deployment ([Chapter 57](../ch57/index.md)). [Chapter 53](../ch53/index.md) and [Chapter 54](../ch54/index.md) stand before these: the goal is clear, but <em>resources rewrite the goal</em>.

First, the list of failures. <strong>Across the five chapters we met the same form of failure five times</strong>: the moment a quantity that is easy to optimize stood in for the quantity one wanted to optimize, a gap opened between the two, and the gap was invisible. FLOPs stood in for time ([Section 53.3.6](../ch53/53-3.md#subsec-53-3-6)), perplexity for capability ([Section 54.1.7](../ch54/54-1.md#subsec-54-1-7)), the proxy reward for the true reward ([Section 55.8.5](../ch55/55-8.md#subsec-55-8-5)), benchmark scores for capability ([Section 56.3.3](../ch56/56-3.md#subsec-56-3-3)), and confidence for accuracy ([Section 57.3.3](../ch57/57-3.md#subsec-57-3-3)). In all five places a proxy metric stood in for the true value, and in three of them (perplexity, proxy reward, confidence) <em>the true value got worse while the proxy looked good</em>. The other two are a case where reducing the proxy did not make things faster (FLOPs) and a case where the proxy is only a lower bound (benchmark scores).

So what this part leaves behind is not a list of methods but <strong>a map of proxy metrics</strong>. The table below is that map, made to build the habit of asking “what is this a proxy for?” whenever one meets a new metric.

This closing has six parts: the proxy-metric map, seven misconceptions, five computations that must be done by hand, twenty self-check questions, a list of open problems, and a connection map of the five chapters.

## Proxy-Metric Map {#s-1}

This is the core output of this part. On the left is what we want, in the middle what is actually optimized or measured, and on the right the gap this book measured. <strong>The numbers in the third column are the whole of this table</strong>. Everyone says there is a gap; writing down its size is what this part has done.

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>What we want</strong>

</th><th style="text-align:left">

<strong>Proxy metric</strong>

</th><th style="text-align:left">

<strong>Measured gap</strong>

</th><th style="text-align:center">

<strong>Basis</strong>

</th></tr>
</thead>
<tbody>
<tr><td colspan="4" style="text-align:left">

<em>Resources — Chapters&nbsp;[53](../ch53/index.md) and&nbsp;[54](../ch54/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

execution time

</td><td style="text-align:left">

FLOPs

</td><td style="text-align:left">

at 90% sparsity, ideal $10$-fold vs. measured $2.33$-fold (23% attained)

</td><td style="text-align:center">

[Section 54.3.5](../ch54/54-3.md#subsec-54-3-5)

</td></tr>
<tr><td style="text-align:left">

capability

</td><td style="text-align:left">

perplexity

</td><td style="text-align:left">

at 3 bits, perplexity $+11\%$ while answer accuracy goes $1.000\to0.883$; perplexity at the answer position $47$-fold

</td><td style="text-align:center">

[Section 54.1.6](../ch54/54-1.md#subsec-54-1-6)

</td></tr>
<tr><td style="text-align:left">

the teacher’s knowledge

</td><td style="text-align:left">

distillation gain

</td><td style="text-align:left">

$37\%$ of the gain reproduced by label smoothing alone (varies by setting)

</td><td style="text-align:center">

[Section 54.4.6](../ch54/54-4.md#subsec-54-4-6)

</td></tr>
<tr><td style="text-align:left">

reproducibility

</td><td style="text-align:left">

fixed seeds

</td><td style="text-align:left">

even with data order and initialization fully fixed, parameters diverge from reduction order alone

</td><td style="text-align:center">

[Section 53.8.6](../ch53/53-8.md#subsec-53-8-6)

</td></tr>
<tr><td colspan="4" style="text-align:left">

<em>Alignment — [Chapter 55](../ch55/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

true reward

</td><td style="text-align:left">

learned reward model

</td><td style="text-align:left">

while the proxy rises $0.193\to1.610$, the true reward passes its peak of $+0.359$ and falls to $+0.240$

</td><td style="text-align:center">

[Section 55.8.5](../ch55/55-8.md#subsec-55-8-5)

</td></tr>
<tr><td style="text-align:left">

true reward

</td><td style="text-align:left">

human annotations

</td><td style="text-align:left">

at annotation noise $T=8$, a final true reward of $+0.033$ ($+0.693$ at noise $T=0.2$)

</td><td style="text-align:center">

[Section 55.3.5](../ch55/55-3.md#subsec-55-3-5)

</td></tr>
<tr><td style="text-align:left">

capability

</td><td style="text-align:left">

preference accuracy

</td><td style="text-align:left">

preference accuracy already $1.0000$ at $5$ steps, yet capability $0.1967$ at $160$ steps

</td><td style="text-align:center">

[Section 55.11.5](../ch55/55-11.md#subsec-55-11-5)

</td></tr>
<tr><td style="text-align:left">

alignment

</td><td style="text-align:left">

KL constraint

</td><td style="text-align:left">

as the budget grows, both training and inference pass the peak and Goodhart appears; the constraint does not know where the errors are

</td><td style="text-align:center">

[Section 55.6.6](../ch55/55-6.md#subsec-55-6-6)

</td></tr>
<tr><td colspan="4" style="text-align:left">

<em>Evaluation — [Chapter 56](../ch56/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

clean evaluation

</td><td style="text-align:left">

$n$-gram overlap detection

</td><td style="text-align:left">

at variation strength $0.8$, a detection rate of $0.000$ while half the performance gain remains

</td><td style="text-align:center">

[Section 56.1.5](../ch56/56-1.md#subsec-56-1-5)

</td></tr>
<tr><td style="text-align:left">

skill

</td><td style="text-align:left">

leaderboard rank

</td><td style="text-align:left">

among $100$ methods of identical skill, the winner sits $+0.0254$ above its true value

</td><td style="text-align:center">

[Section 56.5.6](../ch56/56-5.md#subsec-56-5-6)

</td></tr>
<tr><td style="text-align:left">

capability

</td><td style="text-align:left">

standard-format accuracy

</td><td style="text-align:left">

$0.607$ measured with one format, $0.917$ when six are tried

</td><td style="text-align:center">

[Section 56.3.5](../ch56/56-3.md#subsec-56-3-5)

</td></tr>
<tr><td style="text-align:left">

capability

</td><td style="text-align:left">

mean accuracy

</td><td style="text-align:left">

mixing in $100$ dead items drops the rank correlation $0.959\to0.851$ (IRT holds at $0.948$)

</td><td style="text-align:center">

[Section 56.6.6](../ch56/56-6.md#subsec-56-6-6)

</td></tr>
<tr><td style="text-align:left">

human preference

</td><td style="text-align:left">

judge-model win rate

</td><td style="text-align:left">

$0.808$ before controls, $0.392$ with all three applied, true value $0.268$

</td><td style="text-align:center">

[Section 56.4.5](../ch56/56-4.md#subsec-56-4-5)

</td></tr>
<tr><td colspan="4" style="text-align:left">

<em>Deployment — [Chapter 57](../ch57/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

safety

</td><td style="text-align:left">

nothing found by red teaming

</td><td style="text-align:left">

a failure with $\lambda=0.001$ fails to appear even at $M=1000$ with probability $37\%$

</td><td style="text-align:center">

[Section 57.1.5](../ch57/57-1.md#subsec-57-1-5)

</td></tr>
<tr><td style="text-align:left">

performance

</td><td style="text-align:left">

mean confidence

</td><td style="text-align:left">

after ten rounds of feedback, confidence $0.759\to0.913$ while accuracy $0.773\to0.758$

</td><td style="text-align:center">

[Section 57.3.3](../ch57/57-3.md#subsec-57-3-3)

</td></tr>
<tr><td style="text-align:left">

performance

</td><td style="text-align:left">

input distribution distance

</td><td style="text-align:left">

under concept shift, AUC and MMD unchanged to the fourth decimal place while accuracy moves $-0.119$

</td><td style="text-align:center">

[Section 57.3.5](../ch57/57-3.md#subsec-57-3-5)

</td></tr>
<tr><td style="text-align:left">

incident detection

</td><td style="text-align:left">

alarm sensitivity

</td><td style="text-align:left">

miss probability $0.923$ at the most sensitive threshold, $0.766$ at a middle threshold

</td><td style="text-align:center">

[Section 57.3.6](../ch57/57-3.md#subsec-57-3-6)

</td></tr>
</tbody>
</table>
</div>

Scanning the table vertically reveals two things.

<strong>First, proxy metrics are usually cheap.</strong> FLOPs are counted on paper, perplexity needs no labels, and confidence is free. Measuring the true values requires timing the wall clock, building capability tasks, and buying labels. <em>Proxy metrics are widely used not because they are good but because they are cheap</em>, and writing this fact down settles what to suspect when one meets a new metric.

<strong>Second, the gap opens only under strong optimization.</strong> In [Section 55.4.5](../ch55/55-4.md#subsec-55-4-5) differences in reward-model quality showed up only when $\beta$ was small; in [Section 55.8.5](../ch55/55-8.md#subsec-55-8-5) the decline of the Goodhart curve appeared as the KL budget grew; and in [Section 56.1.5](../ch56/56-1.md#subsec-56-1-5) the optimism bias grew with the number of candidates. Under weak optimization, proxy metrics work well. <strong>So the failure of a proxy metric always appears late, and in the place that produced the best results.</strong>

## Seven Misconceptions {#s-2}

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

reducing FLOPs makes things faster

</td><td style="text-align:left">

[Section 53.3.6](../ch53/53-3.md#subsec-53-3-6), [Section 54.3.5](../ch54/54-3.md#subsec-54-3-5)

</td></tr>
<tr><td style="text-align:center">

2

</td><td style="text-align:left">

fixing the seed makes a result reproducible

</td><td style="text-align:left">

[Section 53.8.6](../ch53/53-8.md#subsec-53-8-6)

</td></tr>
<tr><td style="text-align:center">

3

</td><td style="text-align:left">

if perplexity holds, quantization has done no damage

</td><td style="text-align:left">

[Section 54.1.7](../ch54/54-1.md#subsec-54-1-7)

</td></tr>
<tr><td style="text-align:center">

4

</td><td style="text-align:left">

distillation transfers the teacher’s “knowledge”

</td><td style="text-align:left">

[Section 54.4.6](../ch54/54-4.md#subsec-54-4-6)

</td></tr>
<tr><td style="text-align:center">

5

</td><td style="text-align:left">

a KL constraint prevents reward hacking

</td><td style="text-align:left">

[Section 55.6.6](../ch55/55-6.md#subsec-55-6-6)

</td></tr>
<tr><td style="text-align:center">

6

</td><td style="text-align:left">

a high benchmark score means high capability

</td><td style="text-align:left">

[Section 56.3.3](../ch56/56-3.md#subsec-56-3-3), [Section 56.6.2](../ch56/56-6.md#subsec-56-6-2)

</td></tr>
<tr><td style="text-align:center">

7

</td><td style="text-align:left">

if red teaming found nothing, the model is safe

</td><td style="text-align:left">

[Section 57.1.5](../ch57/57-1.md#subsec-57-1-5)

</td></tr>
</tbody>
</table>
</div>

The seven misconceptions fall into two groups. Numbers 1–4 are misconceptions about <strong>the links between resources and performance</strong>, and 5–7 are misconceptions about <strong>what a guarantee means</strong>. The last three all share the same logical form: <em>believing that a universal statement has been settled by finitely many observations</em>. Number 5 is “it blocks hacking along every optimization path,” number 6 “the capability is that much under every elicitation,” and number 7 “it is safe against every attack,” and all three are on the side that cannot be proved.

## Five Computations of This Part {#s-3}

<strong>Anyone who has not done these by hand has not read this part.</strong> Of the five computations, the fourth spans two chapters and is the most elegant connection in this part.

<ol class="dl-list">
<li>

<strong>Arithmetic intensity and the roofline test</strong> ([Section 53.3.4](../ch53/53-3.md#subsec-53-3-4)). From $T=\max(\mathrm{FLOPs}/\pi,\ \mathrm{bytes}/\beta)$ comes the critical intensity $I^{*}=\pi/\beta$; compute the intensity of a single kernel and decide whether it is compute-bound or bandwidth-bound. <em>This is the computation that pays off the debt deferred four times in Part&nbsp;3.</em>

</li>
<li>

<strong>The optimal checkpoint interval</strong> ([Section 53.9.4](../ch53/53-9.md#subsec-53-9-4)). The interval that minimizes the sum of saving cost and recomputation cost. This is where Young’s approximation appears in the form $\sqrt{2C/\lambda}$ ($C$ the saving cost, $\lambda$ the failure rate), and it shows how the fact that failures grow more frequent with scale enters the formula.

</li>
<li>

<strong>The PPO clipped objective</strong> ([Section 55.5.2](../ch55/55-5.md#subsec-55-5-2)). Why $\min(wA,\ \mathrm{clip}(w,1-\epsilon,1+\epsilon)A)$ has that shape ($w$ is the importance ratio). One has understood this formula only after also confirming that <em>with a single epoch $w\equiv1$, so clipping can never trigger</em>.

</li>
<li>

<strong>From the optimal policy under a KL constraint to the DPO loss</strong> ([Section 55.6.1](../ch55/55-6.md#subsec-55-6-1) $\to$ [Section 55.9.1](../ch55/55-9.md#subsec-55-9-1)). For the former, the single line $\mathcal F(\pi)=\operatorname{KL}(\pi\|\pi^{\star})-\log Z_\beta$ is the whole proof; for the latter, the loss comes from $\log Z_\beta(x)$ canceling in the difference of a pair. <strong>This is the most elegant connection in Part&nbsp;9.</strong>

</li>
<li>

<strong>The KL of best-of-$n$</strong> ([Section 55.10.2](../ch55/55-10.md#subsec-55-10-2)). $\operatorname{KL}=\log n-(n-1)/n$. It takes two lines, the probability integral transform and integration by parts, and this formula makes it possible to compare training-time and inference-time alignment <em>on the same axis</em>.

</li>
</ol>

To the five let us add one more. The <strong>item information function</strong> $I(\theta)=a^2P(1-P)$ ([Section 56.6.2](../ch56/56-6.md#subsec-56-6-2)) takes three lines, but they are the three lines in this part that say most precisely “what a metric measures.” The fact that even a highly discriminating item gives no information when it is far from the ability distribution is contained in this one formula.

## Twenty Self-Check Questions {#s-4}

### Derivation: Six Questions {#s-5}

<ol class="dl-list">
<li>

The five computations above.

</li>
<li>

&#91;6.&#93; Show that the maximum-likelihood problem of the Bradley–Terry model is convex and that its solution is invariant under constant shifts. Then explain, connecting to [Section 55.6.1](../ch55/55-6.md#subsec-55-6-1), why that invariance <em>does not affect the policy</em> ([Section 55.4.1](../ch55/55-4.md#subsec-55-4-1)).

</li>
</ol>

### Computation: Six Questions {#s-6}

<ol class="dl-list">
<li>

Memory budget. Count the parameters, optimizer state, activations, and gradients separately, and find the batch size that fits a given number of GPUs ([Section 53.7.4](../ch53/53-7.md#subsec-53-7-4)).

</li>
<li>

Communication volume. Count the bytes transferred per step for data, tensor, and pipeline parallelism, and decide which axis hits the communication bottleneck first as it is scaled up ([Section 53.4.2](../ch53/53-4.md#subsec-53-4-2), [Section 53.4.5](../ch53/53-4.md#subsec-53-4-5)).

</li>
<li>

The serving limit of the KV cache. Compute the cache memory from the context length and the number of concurrent requests, and find the number of concurrent requests a given memory allows ([Section 54.6.5](../ch54/54-6.md#subsec-54-6-5)).

</li>
<li>

Quantization error. Write down that the maximum error of uniform quantization is $\Delta/2$, and compute how $\Delta$ differs between per-channel and per-tensor quantization for a case with outliers ([Section 54.1.5](../ch54/54-1.md#subsec-54-1-5)).

</li>
<li>

Little’s law. Use $L=\lambda W$ to find any one of throughput, latency, and concurrency from the other two, and write down how latency moves as the batch size grows ([Section 54.8.4](../ch54/54-8.md#subsec-54-8-4)).

</li>
<li>

The item information function. Compute $I(\theta)$ for a given $(a,b)$ and find the location and size of its maximum. Then compute how much information remains when the ability distribution is far from $b$ ([Section 56.6.5](../ch56/56-6.md#subsec-56-6-5)).

</li>
</ol>

### Diagnosis: Four Questions {#s-7}

<ol class="dl-list">
<li>

Loss spikes. Write a procedure that distinguishes whether a spike comes from the data, the numerics, or the optimization. The different observations each hypothesis predicts must be written down as well ([Section 53.9.2](../ch53/53-9.md#subsec-53-9-2)).

</li>
<li>

Bottleneck diagnosis. Decide whether a given kernel is compute-bound or bandwidth-bound, and write down what must change in each case to make it faster ([Section 53.3.4](../ch53/53-3.md#subsec-53-3-4)).

</li>
<li>

Reward hacking. Write down three signals that would make one suspect hacking while the true reward is invisible, and state when each of them fails ([Section 55.8.6](../ch55/55-8.md#subsec-55-8-6)).

</li>
<li>

Judge bias. Design an experiment that separately estimates the sizes of the position, length, and self-family biases in a judge model’s win rate ([Section 56.4.5](../ch56/56-4.md#subsec-56-4-5)).

</li>
</ol>

### Design: Four Questions {#s-8}

<ol class="dl-list">
<li>

Threat model. Pick an application, fill in the four items of asset, adversary, access, and judging criterion, and derive evaluation items from each row. Write down <em>what was deliberately excluded</em> as well ([Section 57.1.4](../ch57/57-1.md#subsec-57-1-4)).

</li>
<li>

Model card. Fill in the model card of a project of your own, and at the end count how many cells are “unrecorded” and write that number at the head ([Section 57.2.4](../ch57/57-2.md#subsec-57-2-4)).

</li>
<li>

Monitoring dashboard. Design one with at most six panels, writing down for each panel which failure it catches and how its threshold was set. If no metric uses labels, redesign it ([Section 57.3.4](../ch57/57-3.md#subsec-57-3-4)).

</li>
<li>

A protocol for fair model comparison. Write a procedure for comparing two models that fixes all of the elicitation set, the search budget, the number of seeds, and the intervals to be reported ([Section 56.3.6](../ch56/56-3.md#subsec-56-3-6), [Section 56.5.5](../ch56/56-5.md#subsec-56-5-5)).

</li>
</ol>

## Open Problems {#s-9}

<ul class="dl-list">
<li>

Can the causes of loss spikes be predicted in advance? [Section 53.9](../ch53/53-9.md) dealt only with post hoc diagnosis and recovery. There is no predictive theory of which combinations of data, architecture, and learning rate produce spikes.

</li>
<li>

Can one align a model while eliminating the alignment tax? In [Section 55.11.5](../ch55/55-11.md#subsec-55-11-5) the cause was narrowed down not to the <em>content</em> of the preferences but to the <em>form of the loss</em>—the term that pushes down the likelihood of sequences the model was using (capability barely dropped when the preferences were flipped so that unused sequences were pushed down). Whether alignment still works once that form is changed remains open.

</li>
<li>

How can reward hacking be detected when the true objective cannot be measured? [Section 55.8.6](../ch55/55-8.md#subsec-55-8-6) posed this question precisely and could not answer it: the correlation between the ensemble variance and the actual error was $-0.03$, as good as none.

</li>
<li>

How can uncontaminated evaluation be kept sustainable? None of the four approaches of [Section 56.1.7](../ch56/56-1.md#subsec-56-1-7) gives contamination resistance and reproducibility at the same time. Whether this is a trade-off or a design not yet discovered exists is unknown.

</li>
<li>

How can the <em>upper bound</em> of capability be measured? This is the problem of resolving the asymmetry of [Theorem&nbsp;56.3.1](../ch56/56-3.md#thm-56-3-3-mono). <strong>It is the heaviest open item in this part</strong>, and as seen in [Section 57.1.3](../ch57/57-1.md#subsec-57-1-3), safety claims as a whole hang on it.

</li>
</ul>

The five items point in one direction. <strong>All of them are problems of showing “there is none”:</strong> conditions under which there are no spikes, a procedure with no alignment tax, confirmation that there is no hacking, a guarantee that there is no contamination, and proof that there is no capability beyond a given level. If the open problems of Part&nbsp;8 were <em>problems of trade-offs</em>, those of Part&nbsp;9 are <em>problems of absence</em>.

## Connection Map of the Five Chapters {#s-10}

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

[Section 53.3.6](../ch53/53-3.md#subsec-53-3-6) FLOPs and time

</td><td style="text-align:left">

[Section 54.3.5](../ch54/54-3.md#subsec-54-3-5) attained fraction of sparsity

</td><td style="text-align:left">

the debt deferred four times in Part&nbsp;3 is closed here with numbers

</td></tr>
<tr><td style="text-align:left">

[Section 53.8.5](../ch53/53-8.md#subsec-53-8-5) reduction order

</td><td style="text-align:left">

[Section 56.7.2](../ch56/56-7.md#subsec-56-7-2) normal range

</td><td style="text-align:left">

nondeterminism becomes the first line of a reproducibility report

</td></tr>
<tr><td style="text-align:left">

[Section 54.1.7](../ch54/54-1.md#subsec-54-1-7) dilution of perplexity

</td><td style="text-align:left">

[Section 56.3.7](../ch56/56-3.md#subsec-56-3-7) what aggregation hides

</td><td style="text-align:left">

the same disease twice, in compression and in evaluation

</td></tr>
<tr><td style="text-align:left">

[Section 55.7.6](../ch55/55-7.md#subsec-55-7-6) AI judges

</td><td style="text-align:left">

[Section 56.4.7](../ch56/56-4.md#subsec-56-4-7) the judge’s own family

</td><td style="text-align:left">

a tool of alignment becomes a tool of evaluation, biases included

</td></tr>
<tr><td style="text-align:left">

[Section 55.8.5](../ch55/55-8.md#subsec-55-8-5) Goodhart

</td><td style="text-align:left">

[Section 56.1.3](../ch56/56-1.md#subsec-56-1-3) community overfitting

</td><td style="text-align:left">

individual optimization becomes field-wide optimization; only the scale changes

</td></tr>
<tr><td style="text-align:left">

[Section 55.11.6](../ch55/55-11.md#subsec-55-11-6) evaluating the alignment tax

</td><td style="text-align:left">

[Section 56.3.5](../ch56/56-3.md#subsec-56-3-5) the elicitation gap

</td><td style="text-align:left">

“measure again in another format” reaches the same conclusion in two chapters

</td></tr>
<tr><td style="text-align:left">

[Section 56.3.3](../ch56/56-3.md#subsec-56-3-3) the lower bound of capability

</td><td style="text-align:left">

[Section 57.1.3](../ch57/57-1.md#subsec-57-1-3) safety claims

</td><td style="text-align:left">

the same theorem becomes decisive with only its direction reversed

</td></tr>
<tr><td style="text-align:left">

[Section 56.7.1](../ch56/56-7.md#subsec-56-7-1) keys of the eight items

</td><td style="text-align:left">

[Section 57.2.2](../ch57/57-2.md#subsec-57-2-2) cells of a document

</td><td style="text-align:left">

the checklist is translated into document form

</td></tr>
<tr><td style="text-align:left">

[Section 49.6](../ch49/49-6.md) label-free estimation

</td><td style="text-align:left">

[Section 57.3.1](../ch57/57-3.md#subsec-57-3-1) monitoring metrics

</td><td style="text-align:left">

the tools of Part&nbsp;8 are assembled into operating procedures

</td></tr>
<tr><td style="text-align:left">

[Section 55.2.7](../ch55/55-2.md#subsec-55-2-7) rounds of synthetic data

</td><td style="text-align:left">

[Section 57.3.3](../ch57/57-3.md#subsec-57-3-3) feedback loops

</td><td style="text-align:left">

the same structure twice, in training and in deployment

</td></tr>
</tbody>
</table>
</div>

The seventh row is the tightest knot in this part. Seen from performance comparison, [Theorem&nbsp;56.3.1](../ch56/56-3.md#thm-56-3-3-mono) is a theorem that <em>demands humility</em>: do not conclude that one’s model cannot do something. But seen from safety evaluation, the same theorem becomes an <em>alarm</em>: one cannot conclude that a dangerous capability is absent. <strong>The same mathematics is a caution against underestimation on one side and the ground for a safety margin on the other.</strong> Two of the five chapters of this part stand on that one sentence.

The last row is also worth pointing out. In [Section 55.2.7](../ch55/55-2.md#subsec-55-2-7), retraining on data the model had made shrank the covered combinations from $100$ to $43$. In [Section 57.3.3](../ch57/57-3.md#subsec-57-3-3), when a deployed model consumed its own outputs, confidence inflated from $0.759$ to $0.913$. The scale and the situation differ, but the structure is the same: <strong>metrics seen from the inside look good.</strong>

<div class="dl-box dl-kaobox">
<div class="dl-box-title">The sentence that closes Part&nbsp;9</div>

<strong>Every metric is a proxy for something, and writing down that it is a proxy is what qualifies one to use it.</strong><br>  From the FLOPs of [Chapter 53](../ch53/index.md) to the confidence of [Chapter 57](../ch57/index.md), five chapters confirmed the same thing, each in its own language. And it matters that this sentence does not say to <em>discard</em> metrics. Without proxies, nothing can be optimized. What is demanded is not to avoid proxies but to write down together <em>what they are proxies for</em> and <em>how far they serve as proxies</em>.

</div>

With this, the nine parts come to an end. Part&nbsp;1 set up learning as a single problem, Part&nbsp;2 looked at how signals flow, Part&nbsp;3 at the biases that architecture creates, Part&nbsp;4 at representation, Part&nbsp;5 at generation, Part&nbsp;6 at generalization, Part&nbsp;7 at the lens of statistical physics, Part&nbsp;8 at trustworthiness, and Part&nbsp;9 at scale and alignment.

</div>
