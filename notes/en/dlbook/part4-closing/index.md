---
title: "Part 4 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 4 Closing {#top}

Throughout its six chapters, Part&nbsp;4 faced a single danger: the danger that <strong>the measurement makes the conclusion</strong>. We defined what a representation is ([Chapter 19](../ch19/index.md)), set up tools to measure distances on it ([Chapter 20](../ch20/index.md)), dealt with two ways of making representations ([Chapter 21](../ch21/index.md), [Chapter 22](../ch22/index.md)), measured the geometry of the representations so made ([Chapter 23](../ch23/index.md)), and examined carrying them over to new uses ([Chapter 24](../ch24/index.md)). Many of the experiments of the six chapters gave values at odds with the conventional wisdom of the literature, and the reason was almost always the same: the point of comparison was chosen wrongly or was missing altogether.

That is why this closing contains a table of controls and a connection map, which the other parts did not have. It has five parts. First, we picked the six misconceptions that arise most often in this part. Second, we gathered into a single table the six <strong>required controls</strong> that various chapters promoted. Third, there are eighteen self-check questions to confirm that the six chapters have been digested. Fourth, we leave six questions that we could not answer honestly. Fifth, we drew in a single map how the tools of the six chapters use one another.

## Six Misconceptions {#s-1}

<strong class="dl-para">Misconception 1: high probe accuracy means that the model uses the information.</strong>  A probe is a tool for measuring whether information <em>can be extracted</em> from a representation, not whether the model <em>uses</em> it. The two are different questions, and it is common for the former to be true while the latter is false. The evidence is the counterexample in which an attribute that is never used becomes linearly readable merely because a layer passes the information straight through ([Section 19.2.4](../ch19/19-2.md#subsec-19-2-4)). The measurement in which, even for a randomly initialized encoder, accuracy rose from $0.710$ to $0.787$ just by enlarging the probe capacity ([Section 19.3.5](../ch19/19-3.md#subsec-19-3-5)) is a separate warning that the probe can end up doing the computation itself. To claim that information is present, one must show an advantage over a control task; to claim that it is used, one needs an intervention experiment in which performance drops when that direction is removed<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

<strong class="dl-para">Misconception 2: if the CKA of two models is high, they learned the same representation.</strong>  CKA is a similarity under a particular set of invariances, and it is blind to differences outside that set. Failure in the opposite direction also occurs. A representation given a gain of $100$ by an invertible linear transformation lost no information at all, yet its CKA dropped to $0.025$, while the CCA of the same pair was $1.000$ ([Section 19.4.5](../ch19/19-4.md#subsec-19-4-5)). A representation that kept only two principal components saw its probe accuracy drop from $0.987$ to $0.746$, while its CKA stayed at $0.939$. <strong>A similarity metric can be read only when what it is blind to is written down alongside it</strong><sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<strong class="dl-para">Misconception 3: disentangled representations are better downstream.</strong>  The evidence for this is weak. A representation of the true generative factors and a randomly rotated version of it had <em>identical</em> downstream performance of $0.984$, but their MIG split completely, $0.993$ versus $0.172$ ([Section 19.5.5](../ch19/19-5.md#subsec-19-5-5)). In the same experiment the correlation between the modularity metric and downstream performance was $-0.54$, that is, negative. Add to this the impossibility of unsupervised disentanglement ([Theorem&nbsp;19.5.1](../ch19/19-5.md#thm-19-5-2-imposs)), and disentanglement metrics turn out to be statements about the coordinate system of a representation, not about its usefulness<sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: contrastive learning works because it maximizes mutual information.</strong>  InfoNCE is a lower bound on mutual information, but a rising bound does not mean rising mutual information, and rising mutual information does not mean a better representation. In a measurement sweeping the batch size, the bound rose monotonically from $0.462$ to $2.592$, but the downstream probe accuracy went $0.821$, $0.777$, $0.911$, $0.960$, $0.948$, $0.955$, which is not monotonic ([Section 21.1.5](../ch21/21-1.md#subsec-21-1-5)). An invertible transformation preserves mutual information exactly, yet it lowered the probe accuracy from $0.961$ to $0.879$. The real reason it works lies closer to the geometric properties of alignment and uniformity<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>.

<strong class="dl-para">Misconception 5: multimodal models use both modalities.</strong>  Without verification, this does not hold. In four settings, the performance of the fusion model never once exceeded that of the <em>best single modality</em> (net gains of $-0.2$ to $-1.0$ percentage points). With text noise as the knob, which side dominated flipped, and over a wide range removing one side left performance almost unchanged ([Section 22.7.5](../ch22/22-7.md#subsec-22-7-5)). A claim that multimodality helped must always have the performance of each single modality beside it on the same axis<sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

<strong class="dl-para">Misconception 6: the last-layer representation is the best.</strong>  It depends on the task. On a task of discriminating classes not used in training, the best layer was conv2 ($0.611$), and the logits were $20.6$ percentage points lower at $0.405$ ([Section 19.2.5](../ch19/19-2.md#subsec-19-2-5)). From the viewpoint of neural collapse, the reason is clear. The last layer is optimized to keep only the class information of the training task and to actively discard the rest (NC1 decreases along the layers, $1.196 \to 0.180$), and the discarded information is what other tasks need. The correlation between NC1 and transfer performance on unseen tasks was $+0.688$<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>.

## Six Controls This Part Requires {#s-2}

Because Part&nbsp;4 is the part in which measurement makes the conclusion, we codify here the six <strong>required baselines</strong> promoted in various chapters (two in [Chapter 19](../ch19/index.md), one each in [Chapter 21](../ch21/index.md) and [Chapter 22](../ch22/index.md), and two in [Chapter 24](../ch24/index.md)). To make a claim in the left column, the middle column must appear in the same figure or the same table. Without it, the claim cannot be interpreted.

<div class="dl-table" id="tab-p4-controls">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 24.4</span> The six required controls that [Part 4](../index.md#part4) demands.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Type of claim</strong>

</th><th style="text-align:left">

<strong>Required control</strong>

</th><th style="text-align:left">

<strong>Basis</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

“Layer $L$ contains information $X$”

</td><td style="text-align:left">

Random representation + control task

</td><td style="text-align:left">

[Section 19.3.6](../ch19/19-3.md#subsec-19-3-6)

</td></tr>
<tr><td style="text-align:left">

“The two models learned the same representation”

</td><td style="text-align:left">

Similarity of random model pairs

</td><td style="text-align:left">

[Section 19.4.5](../ch19/19-4.md#subsec-19-4-5)

</td></tr>
<tr><td style="text-align:left">

“This self-supervised method is better”

</td><td style="text-align:left">

At least two evaluation protocols

</td><td style="text-align:left">

[Section 21.10.6](../ch21/21-10.md#subsec-21-10-6)

</td></tr>
<tr><td style="text-align:left">

“Multimodality helps”

</td><td style="text-align:left">

Performance of each single modality

</td><td style="text-align:left">

[Section 22.7.6](../ch22/22-7.md#subsec-22-7-6)

</td></tr>
<tr><td style="text-align:left">

“Transfer helps”

</td><td style="text-align:left">

Training from scratch with the same budget

</td><td style="text-align:left">

[Section 24.1.5](../ch24/24-1.md#subsec-24-1-5)

</td></tr>
<tr><td style="text-align:left">

“This continual learning method is better”

</td><td style="text-align:left">

Simple replay with the same memory budget

</td><td style="text-align:left">

[Section 24.4.5](../ch24/24-4.md#subsec-24-4-5)

</td></tr>
</tbody>
</table>
</div>

The six rows share a common structure. All of them ask <strong>“what does the metric show when there is no effect?”</strong> A random representation gives the probe value when there is no information, a random model pair gives the similarity value when the models are unrelated, and training from scratch gives the performance when there is no transfer. Without knowing these values, one cannot say whether an observed value is large or small.

It is also worth remembering that controls are cheap to build. The two destruction controls of [Section 24.1.3](../ch24/24-1.md#subsec-24-1-3) were eight lines each, and the control task of [Section 19.3.6](../ch19/19-3.md#subsec-19-3-6) was also just a few lines reassigning the labels as a deterministic function of the input. <strong>If a cheap procedure flips the sign of a conclusion, there is no reason to leave it out.</strong>

## Eighteen Self-Check Questions {#s-3}

### Derivation: Seven Questions {#s-4}

<ol class="dl-list">
<li>

Derive that InfoNCE is a lower bound on mutual information, and explain why the bound is capped at $\log N$. Confirm by calculation how close it gets to the true mutual information of $1.959$ when the batch size $N$ is $4$ and when it is $256$ ([Theorem&nbsp;21.1.1](../ch21/21-1.md#thm-21-1-1-bound)).

</li>
<li>

Decompose the contrastive loss into an alignment term and a uniformity term, and show what each term optimizes. What collapse occurs when only alignment is optimized, and what when only uniformity is optimized ([Theorem&nbsp;21.3.1](../ch21/21-3.md#thm-21-3-1-decomp))?

</li>
<li>

Show that Sinkhorn iterations converge to the solution of entropy-regularized optimal transport. Explain what numerical problem arises when the temperature is lowered ([Theorem&nbsp;21.6.1](../ch21/21-6.md#thm-21-6-2-ot), [Section 21.6.4](../ch21/21-6.md#subsec-21-6-4)).

</li>
<li>

Derive that the pairwise cosine in a simplex equiangular tight frame is exactly $-1/(K-1)$, and show that the structure can exist only if $K\leq d+1$ ([Theorem&nbsp;23.2.1](../ch23/23-2.md#thm-23-2-1-etf)).

</li>
<li>

Show that in high dimensions the ratio of the nearest-neighbor distance to the farthest-neighbor distance converges to $1$, and explain from the viewpoint of the participation ratio why this concentration is relieved in learned representations ([Theorem&nbsp;20.3.1](../ch20/20-3.md#thm-20-3-1-conc)).

</li>
<li>

Derive the quadratic penalty of EWC from the Laplace approximation, and state the conditions under which the Hessian may be replaced by the Fisher information. Confirm that, with the per-sample average Fisher, the coefficient that comes out of the derivation is $\lambda=\lvert D_A\rvert$, and discuss what it means that the values used in practice differ from it as much as they do ([Theorem&nbsp;24.4.1](../ch24/24-4.md#thm-24-4-1-ewc)).

</li>
<li>

Unroll by hand the outer gradient of MAML up to two inner steps, and show that with $J$ steps the Jacobian takes the form $\prod_{j}(I-\alpha H_j)$. Explain why this product has the same structure as backpropagation through time in recurrent networks ([Section 24.5.4](../ch24/24-5.md#subsec-24-5-4)).

</li>
</ol>

### Falsification: Four Questions {#s-5}

<ol class="dl-list" start="8">
<li>

Construct the rotation counterexample of the impossibility theorem for unsupervised disentanglement yourself. Write down a pair of generative models that produce the same observation distribution while their factors are completely mixed, and compute the MIG of each ([Theorem&nbsp;19.5.1](../ch19/19-5.md#thm-19-5-2-imposs)).

</li>
<li>

Build pairs of representations on which CKA fails, in both directions: (i) a pair that preserves information but has low CKA, and (ii) a pair that has lost information but has high CKA. For each, report also what CCA and probe accuracy give ([Section 19.4.5](../ch19/19-4.md#subsec-19-4-5)).

</li>
<li>

Design a control task for probes. It must give “the value when there is no information” with the same inputs, the same probe capacity, and the same amount of data. Compare by measurement which correction, selectivity or minimum description length, is more stable as the probe capacity changes ([Section 19.3.6](../ch19/19-3.md#subsec-19-3-6)).

</li>
<li>

Construct an invertible transformation that preserves mutual information exactly while lowering the usefulness of the representation. Discuss why that construction refutes the explanation that “contrastive learning works because it maximizes mutual information” ([Section 21.1.5](../ch21/21-1.md#subsec-21-1-5)).

</li>
</ol>

### Diagnosis: Four Questions {#s-6}

<ol class="dl-list" start="12">
<li>

Give two metrics that distinguish dimensional collapse from complete collapse, and explain why looking at only one of them leads to misdiagnosis. What do the two metrics give when the variance term of VICReg is removed and when the standard coefficients are used ([Section 21.5.5](../ch21/21-5.md#subsec-21-5-5))?

</li>
<li>

For a model whose performance dropped after sequential training, write down a procedure that tells whether the representation was erased or only the readout was overwritten. How are the two numbers measured, and what is needed as a control ([Remark&nbsp;24.3.1](../ch24/24-3.md#remark-24-3-5-probe))?

</li>
<li>

Distinguish anisotropy from neural collapse. Both are described as “the representation crowds into a narrow region,” but what is measured and what causes it differ. Discuss the metric that measures each, and how a treatment that fixes one affects the other ([Section 20.4.5](../ch20/20-4.md#subsec-20-4-5), [Section 23.1.4](../ch23/23-1.md#subsec-23-1-4)).

</li>
<li>

Diagnose modality collapse. Explain together the measurement that the model trained with the alignment loss alone had an effective dimension of $1.09$ and a zero-shot accuracy of $0.127$, and the point that a large modality gap is not in itself collapse ([Section 22.1.4](../ch22/22-1.md#subsec-22-1-4), [Section 22.3.5](../ch22/22-3.md#subsec-22-3-5)).

</li>
</ol>

### Design: Three Questions {#s-7}

<ol class="dl-list" start="16">
<li>

Choose one operational definition of a ‘good representation,’ and discuss what that definition makes measurable and what it excludes. Design an experiment that compares two representations under that definition, satisfying the corresponding row of [Table 24.4](#tab-p4-controls).

</li>
<li>

Design an experiment that splits the transfer gain into the share of the representation and the share of optimization. State the four conditions explicitly, and list what “the same budget” must include ([Algorithm&nbsp;24.1](../ch24/24-1.md#alg-24-1-decomp)).

</li>
<li>

State the conditions under which the manifold hypothesis could be falsified. Which observation should make us abandon the hypothesis? Explain what the shuffle control and the Gaussian control each control for, and discuss why it is a problem that the thickness knob inflates all four metrics ([Section 23.6.5](../ch23/23-6.md#subsec-23-6-5)).

</li>
</ol>

## Six Open Problems {#s-8}

<strong class="dl-para">Can neural collapse be derived for real deep networks?</strong>  For the layer-peeled model there is a complete proof ([Theorem&nbsp;23.1.1](../ch23/23-1.md#thm-23-1-2-nc)). But that model is a simplification that treats the last-layer features as free variables, and whether the same conclusion follows under the parameterization of real networks is open. Whether the manipulations used in real networks behave as this simplification predicts belongs to the same question. In our measurements label smoothing <em>lowered</em> NC1 from $0.087$ to $0.005$, which was in the same direction as the reports in the literature cited in [Section 2.8.3](../ch02/2-8.md#subsec-2-8-3) ([Section 23.3.5](../ch23/23-3.md#subsec-23-3-5)).

<strong class="dl-para">What is the “right” invariance requirement for representational similarity?</strong>  CKA is invariant to orthogonal transformations and isotropic scaling, and CCA is invariant to all invertible linear transformations. Which is right depends on what we are to regard as “the same representation,” and that question has no principled answer. What remains is a structure in which choosing the metric settles the conclusion ([Section 19.4.7](../ch19/19-4.md#subsec-19-4-7)).

<strong class="dl-para">Can the gap between self-supervised theory and actual performance be narrowed?</strong>  The relation between the spectral gap predicted by augmentation-graph-based theory and actual performance has been confirmed only in toy models ([Section 21.9.5](../ch21/21-9.md#subsec-21-9-5)). At real scale, there is no way even to measure the quantities that the theory predicts.

<strong class="dl-para">Should the modality gap be removed?</strong>  Even closing the gap artificially barely changed zero-shot performance, from $0.628$ to $0.645$ ([Section 22.3.5](../ch22/22-3.md#subsec-22-3-5)). It has not been settled whether the gap is a defect or a beneficial structure reflecting the different statistics of the two modalities.

<strong class="dl-para">Is there a fundamental lower bound on the stability–plasticity dilemma?</strong>  Sweeping $\lambda$, a gain in stability of $0.462 \to 0.756$ was paid for with plasticity going $0.963 \to 0.595$ ([Section 24.4.7](../ch24/24-4.md#subsec-24-4-7)). It is not known whether this trade-off is a limitation of particular algorithms or an information-theoretic lower bound. If there is a bound, what form does it take?

<strong class="dl-para">Is in-context learning learning, or task specification?</strong>  What is agreed upon goes only this far: both happen, and their proportion depends on the task ([Section 24.6.7](../ch24/24-6.md#subsec-24-6-7)). There is no general way to measure that proportion. Our experiment could draw the distinction only on synthetic tasks, where the pretraining distribution could be controlled completely.

## Connection Map of Part 4 {#s-9}

We draw in a single picture how the six chapters use one another. An arrow means “the earlier one is used as a measuring instrument in the later one.” The design of this part is that the two tools made in [Chapter 19](../ch19/index.md) (probes and similarity) keep being used all the way to its last chapter.

<figure class="dl-fig" id="fig-p4-map">
<img src="./img/tikz_part4-closing_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">Figure 24.14</span> The flow of tools in [Part 4](../index.md#part4). The left column holds the measuring instruments of [Chapter 19](../ch19/index.md) and [Chapter 20](../ch20/index.md), the middle the chapters that make and measure representations, and the right [Chapter 24](../ch24/index.md), which uses them all. The dashed lines point to the two places where the two tools of [Chapter 19](../ch19/index.md) are used directly as measuring instruments in [Chapter 24](../ch24/index.md).

</figcaption>
</figure>

Reduced to one sentence, the map says this: <strong>[Part 4](../index.md#part4) was not a part about how to make representations but a part about how to verify claims about representations.</strong> [Part 5](../index.md#part5) moves from the problem of using representations to the problem of making distributions. But the form of the question is the same: compared with what?

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See [Section 19.3.4](../ch19/19-3.md#subsec-19-3-4) (the design of control tasks). Intervention-based diagnosis is in [Section 19.3.7](../ch19/19-3.md#subsec-19-3-7).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 19.4.7](../ch19/19-4.md#subsec-19-4-7). The baseline of random model pairs is in [Section 19.4.5](../ch19/19-4.md#subsec-19-4-5).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 19.5.6](../ch19/19-5.md#subsec-19-5-6). The impossibility theorem is in [Section 19.5.2](../ch19/19-5.md#subsec-19-5-2).

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 21.1.6](../ch21/21-1.md#subsec-21-1-6); for the alignment–uniformity decomposition, see [Theorem&nbsp;21.3.1](../ch21/21-3.md#thm-21-3-1-decomp).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 22.7.6](../ch22/22-7.md#subsec-22-7-6). The effect of modality dropout is in the same subsection.

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> See [Section 19.2.7](../ch19/19-2.md#subsec-19-2-7) and [Section 23.3](../ch23/23-3.md). Layer-wise collapse measurements are in [Section 23.1.4](../ch23/23-1.md#subsec-23-1-4).

</div>
</div>

</div>
