---
title: "Part 6 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 6 Closing {#top}

Over seven chapters, Part&nbsp;6 answered a single question in three strands: <strong>why do models generalize?</strong> The three are the complexity of the hypothesis space ([Chapter 33](../ch33/index.md)), the bias of the algorithm (Chapters&nbsp;[34](../ch34/index.md)–[36](../ch36/index.md)), and empirical regularities (Chapters&nbsp;[37](../ch37/index.md)–[38](../ch38/index.md)), and the last chapter dealt with what all three strands missed ([Chapter 39](../ch39/index.md)).

First, the report card of the three strands. <strong>Uniform convergence has been badly damaged</strong>: the random-label experiment broke the premise of the hypothesis-space argument ([Section 33.3](../ch33/33-3.md)), and most of the computed bound values exceed $1$ ([Section 33.2.2](../ch33/33-2.md#subsec-33-2-2)). <strong>The bias of the algorithm has theorems only in linear settings</strong>: convergence to the minimum norm solution and to the maximum margin direction is proved ([Theorem&nbsp;34.1.1](../ch34/34-1.md#thm-34-1-2-gd), [Theorem&nbsp;34.6.1](../ch34/34-6.md#thm-34-6-1-margin)), but the extrapolation to deep networks is unfinished. <strong>Scaling has the highest predictive power and the lowest explanatory power</strong>: it predicts the loss of the next model to within a few percent without saying why ([Section 38.7](../ch38/38-7.md)).

And there is one more thing this part confirmed again and again: <strong>the correlation is high, but it is not causation.</strong> Flatness and generalization correlate, yet flatness alone can be changed by reparameterization ([Theorem&nbsp;34.4.2](../ch34/34-4.md#thm-34-4-1-manip)); complexity measures give rankings that differ from one another ([Section 33.8.5](../ch33/33-8.md#subsec-33-8-5)); there is no evidence that the compression phase explains generalization ([Section 37.4](../ch37/37-4.md)); extrapolation breaks outside the range where the scaling curves fit well ([Section 38.5](../ch38/38-5.md)); and data attribution measures do not agree with one another ([Section 39.3.7](../ch39/39-3.md#subsec-39-3-7)). The five cases have the same form.

This closing has six parts: seven misconceptions, five computations that must be done by hand, twenty self-check questions, a list of six open problems, two estimation exercises, and a connection map of the seven chapters.

## Seven Misconceptions {#s-1}

<strong class="dl-para">Misconception 1: the bias–variance U-shaped curve is a universal law.</strong>  The U-shaped curve is a product of the <em>classical setting</em>. It holds only on two premises, squared error and the regime before interpolation, and under the 0-1 loss the decomposition itself does not hold ([Section 33.1.2](../ch33/33-1.md#subsec-33-1-2)). Increasing the capacity beyond the interpolation threshold makes the test error go down again ([Section 33.4](../ch33/33-4.md)), and one can confirm by hand in a linear model that the peak comes from the noise amplification of the minimum norm solution. There is one more confusion, and a worse one. The variance here is over <strong>data sampling</strong>, but in practice it gets mixed up with the variance over <strong>seeds</strong><sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

<strong class="dl-para">Misconception 2: the random-label experiment showed that deep learning has no theory.</strong>  What it showed is narrower and more precise: <strong>the size of the hypothesis space alone cannot explain generalization</strong>. This means not that there is no theory but that <em>that</em> theory is insufficient, and in fact the same experiment spurred theories on the side of the algorithm’s bias. Moreover, the very fact that learning curves on random labels differ in shape from those on true labels (training takes much longer, and early stopping still works) is evidence that something outside uniform convergence is at work<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<strong class="dl-para">Misconception 3: that flat minima generalize well is a theorem.</strong>  It is not a theorem but an <em>observation</em>, and [Theorem&nbsp;34.4.2](../ch34/34-4.md#thm-34-4-1-manip) is decisive. The layerwise rescaling $W_1\to\alpha W_1$, $W_2\to W_2/\alpha$ makes the Hessian eigenvalues arbitrarily large or small without changing the function at all. <strong>If the function is the same but the flatness differs, flatness is not a property of the function.</strong> That the correlation is observed is a fact, but explaining that correlation is different from claiming causation<sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: the NTK explains deep learning / the NTK is useless.</strong>  Both are wrong. The NTK gives <em>proved</em> results in a <em>precisely defined limit</em> ([Theorem&nbsp;35.1.3](../ch35/35-1.md#thm-35-1-2-limit)), and that limit is the regime of infinite width, small learning rates, and features that do not move. That actual training does not lie in that regime can also be measured: measuring the feature movement gives $\Theta(1)$ at finite width ([Section 35.4.2](../ch35/35-4.md#subsec-35-4-2)). <strong>What the NTK gives is not an explanation but a baseline.</strong> Only by knowing what is already achieved in the kernel regime can one ask what feature learning adds<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>.

<strong class="dl-para">Misconception 5: emergent abilities are merely a metric illusion.</strong>  Neither side is right here either. That metrics create illusions is a fact, and [Section 36.3](../ch36/36-3.md) shows the mechanism precisely: an exact-match metric is a product of probabilities, so it turns smooth improvement into steps. But there are steps that do not disappear even when the same data is examined again with a continuous metric, and those are what the sequential feature learning of [Section 36.4](../ch36/36-4.md) predicts. <strong>“Does it disappear when the metric is changed?” is the test that separates the two cases, and a claim that has not been put to that test supports neither side</strong><sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

<strong class="dl-para">Misconception 6: the information bottleneck explains compression in deep learning.</strong>  It collapses at two levels. <strong>First, in a deterministic network, $I(X;T)$ diverges</strong> ([Theorem&nbsp;37.1.1](../ch37/37-1.md#thm-37-1-1-inf)). The finite values observed are created by discretization, and they depend on the discretization scheme. Second, even if a compression phase is observed, there is no evidence that it explains generalization. In the measurements, switching to equal-probability discretization shrank the compression to between about half and three-quarters but did not make it disappear, and the relation between compression and generalization remained without consensus ([Section 37.4](../ch37/37-4.md)). <strong>The phenomenon is real, and the explanation does not hold</strong><sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>.

<strong class="dl-para">Misconception 7: memorization is always bad.</strong>  [Theorem&nbsp;39.1.1](../ch39/39-1.md#thm-39-1-2-longtail) says the exact opposite. If the data is long-tailed, <strong>memorizing some samples is necessary for optimal generalization</strong>. In the measurements, deleting the $400$ samples with the highest memorization scores lowers the test accuracy ($0.8075\to0.7675$), whereas deleting the same number at random leaves it at $0.7943$, and the damage concentrates on the rare clusters ($0.4083\to0.2664$; [Section 39.1.5](../ch39/39-1.md#subsec-39-1-5)). The exaggeration in the opposite direction is wrong too, however: mislabeled samples are memorized just the same. <strong>The right question is not “was it memorized?” but “what kind of memorization is it?”, and asking it requires measuring the sign of the influence as well</strong><sup class="dl-fnref"><a href="#fn-7" id="fnref-7">&#42;&#42;</a></sup>.

## Five Computations of This Part {#s-2}

These are the derivations the reader must work through to the end by hand. The rest may be skipped, but not these five.

<strong class="dl-para">One—the peak of double descent.</strong>  Putting the smallest singular value given by the Marchenko–Pastur law ([Eq.&nbsp;(33.10)](../ch33/33-4.md#eq-33-4-3-mp)) into the noise term of the minimum norm solution ([Proposition&nbsp;33.4.1](../ch33/33-4.md#prop-33-4-2-minnorm)) shows <em>by calculation</em> that the noise amplification diverges at the interpolation threshold $\gamma=1$ and decreases again beyond it. It is the only way to confirm by hand why the U-shaped curve is not universal.

<strong class="dl-para">Two—the PAC-Bayes bound and its nonvacuous values.</strong>  Starting from the Donsker–Varadhan variational formula, one goes all the way to $\mathrm{kl}\bigl(\hat{\mathcal{L}}_Q\,\|\,\mathcal{L}_Q\bigr)\leq\bigl(\operatorname{KL}(Q\|\pi)+\log\frac{2\sqrt n}{\delta}\bigr)/n$ ([Theorem&nbsp;33.6.1](../ch33/33-6.md#thm-33-6-1-pb)). <strong>It is the only bound in Part&nbsp;6 that actually yields nonvacuous values</strong>, and the derivation should show why its values become nonvacuous: because $Q$ can be optimized.

<strong class="dl-para">Three—implicit gradient regularization.</strong>  This is the backward error analysis showing that one step of discrete gradient descent follows the gradient flow of the modified loss $L+\tfrac{\eta}{4}\|\nabla L\|^2$ ([Eq.&nbsp;(34.7)](../ch34/34-2.md#eq-34-2-1-mod)). <strong>It is the heart of Part&nbsp;6.</strong> It turns the sentence “the learning rate regularizes” into a formula for the first time and shows exactly where $\eta$ enters the objective.

<strong class="dl-para">Four—the NTK spectrum sets the order of learning.</strong>  In linearized training, each eigencomponent of the error decays as $e^{-\eta\lambda_kt}$ ([Proposition&nbsp;35.3.1](../ch35/35-3.md#prop-35-3-1-decay)). This is <strong>the same calculation</strong> as the condition number discussion of [Section 10.7.2](../ch10/10-7.md#subsec-10-7-2) and the spectral bias of [Section 16.2](../ch16/16-2.md), and meeting the same formula in three places is part of the design of this book.

<strong class="dl-para">Five—Chinchilla constrained optimization.</strong>  Minimizing $L=A/N^\alpha+B/D^\beta+L_\infty$ under $C=6ND$ gives $N^\star\propto C^{\beta/(\alpha+\beta)}$ and $D^\star\propto C^{\alpha/(\alpha+\beta)}$ ([Theorem&nbsp;38.2.1](../ch38/38-2.md#thm-38-2-1-opt)). It takes a single Lagrange multiplier, and the conclusion that <strong>if $\alpha=\beta$, both exponents are $1/2$</strong> is the basis of the practical rule “scale the model and the data in the same proportion.”

## Twenty Self-Check Questions {#s-3}

### Derivation: Seven Questions {#s-4}

<ol class="dl-list">
<li>

Derive the noise term of the minimum norm solution, and point out which term the divergence at the interpolation threshold comes from ([Section 33.4.2](../ch33/33-4.md#subsec-33-4-2), [Section 33.4.3](../ch33/33-4.md#subsec-33-4-3)).

</li>
<li>

Derive the PAC-Bayes bound from the Donsker–Varadhan formula. Where does it break if the prior $\pi$ depends on the data ([Section 33.6.1](../ch33/33-6.md#subsec-33-6-1))?

</li>
<li>

Derive the modified loss $L+\tfrac{\eta}{4}\|\nabla L\|^2$ by backward error analysis, and state the conditions under which the $\eta^2$ term can be dropped ([Section 34.2.1](../ch34/34-2.md#subsec-34-2-1)).

</li>
<li>

Derive the spectral decomposition of the error in linearized training, and show that the order of learning is the same as the order of the eigenvalues ([Section 35.2.1](../ch35/35-2.md#subsec-35-2-1)).

</li>
<li>

Solve the Chinchilla constrained optimization with a Lagrange multiplier. Why does $L_\infty$ not enter the solution ([Section 38.2.1](../ch38/38-2.md#subsec-38-2-1))?

</li>
<li>

Show that gradient descent on logistic regression with separable data converges to the maximum margin direction, and confirm that the rate of convergence is $O(1/\log t)$ ([Section 34.6.1](../ch34/34-6.md#subsec-34-6-1)).

</li>
<li>

Compute how the layerwise rescaling $W_1\to\alpha W_1$, $W_2\to W_2/\alpha$ preserves the function while changing the Hessian eigenvalues as a function of $\alpha$ ([Section 34.4.1](../ch34/34-4.md#subsec-34-4-1)).

</li>
</ol>

### Computation: Five Questions {#s-5}

<ol class="dl-list">
<li>

Plug in an actual model size and amount of data to compute the value of the VC bound, and confirm that it exceeds $1$ ([Section 33.2.2](../ch33/33-2.md#subsec-33-2-2), [Section 33.2.4](../ch33/33-2.md#subsec-33-2-4)).

</li>
<li>

Compute the effective temperature $\eta/B$ by its definition, and find how the learning rate must be adjusted when the batch size is doubled in order to obtain the same stationary distribution ([Proposition&nbsp;34.8.1](../ch34/34-8.md#prop-34-8-1-temp)).

</li>
<li>

Find the optimal $(N^\star,D^\star)$ for a given compute budget, and calculate in which direction the answer moves when the inference cost $2NT$ is included ([Section 38.2.1](../ch38/38-2.md#subsec-38-2-1), [Section 38.2.3](../ch38/38-2.md#subsec-38-2-3)).

</li>
<li>

Find the expected performance $1-(1-p)^n$ when a perfect verifier picks among $n$ samples, each correct with probability $p$, and extend the result to show how that value saturates when the verifier’s accuracy is $q<1$ ([Theorem&nbsp;38.6.1](../ch38/38-6.md#thm-38-6-3-pass)).

</li>
<li>

Estimate the effective data size for a given duplication rate ([Definition&nbsp;38.3.1](../ch38/38-3.md#def-38-3-2-deff)). How does the answer differ between near-duplicates and exact duplicates?

</li>
</ol>

### Falsification: Four Questions {#s-6}

<ol class="dl-list">
<li>

Refute “this minimum is flatter, so it generalizes better.” You must explicitly construct a function-preserving transformation ([Theorem&nbsp;34.4.2](../ch34/34-4.md#thm-34-4-1-manip)).

</li>
<li>

Refute “this complexity measure has a correlation of $0.9$ with the generalization gap, so it explains generalization.” Construct a measure that is highly correlated but not causal ([Section 33.8.5](../ch33/33-8.md#subsec-33-8-5)).

</li>
<li>

Refute “an ability that was absent at $8$B emerged at $70$B.” With what metric must it be remeasured, and what do the steps that remain even after remeasuring mean ([Section 36.3.5](../ch36/36-3.md#subsec-36-3-5), [Section 36.3.7](../ch36/36-3.md#subsec-36-3-7))?

</li>
<li>

Refute “a compression phase is visible in the information plane, so the information bottleneck is right.” Use [Theorem&nbsp;37.1.1](../ch37/37-1.md#thm-37-1-1-inf), and also write down what the measurements with a different discretization showed ([Section 37.4](../ch37/37-4.md)).

</li>
</ol>

### Design: Four Questions {#s-7}

<ol class="dl-list">
<li>

Design a protocol that compares a generalization bound with the measured gap. How do you check the assumptions the bound requires, and what must be reported alongside it ([Section 33.8](../ch33/33-8.md))?

</li>
<li>

Design a procedure for deciding on a large scale from small-scale experiments, and write down the failure modes of each step in advance ([Algorithm&nbsp;38.2](../ch38/38-7.md#alg-38-7-decide), [Section 38.7.4](../ch38/38-7.md#subsec-38-7-4)).

</li>
<li>

Design an experiment that tests whether a data attribution is causal. How many control groups should there be, and in which direction should the removal go ([Section 39.3.5](../ch39/39-3.md#subsec-39-3-5))?

</li>
<li>

Design an experiment that measures the cost of differential privacy group by group. Specify what to treat as groups, how to separate clipping from noise, and with what metrics to report ([Section 39.5.5](../ch39/39-5.md#subsec-39-5-5)).

</li>
</ol>

## Six Open Problems {#s-8}

<strong class="dl-para">One.</strong>  We cannot characterize the implicit bias of deep networks outside linear settings. The minimum norm and the maximum margin are theorems of linear and kernel settings ([Theorem&nbsp;34.1.1](../ch34/34-1.md#thm-34-1-2-gd), [Theorem&nbsp;34.6.1](../ch34/34-6.md#thm-34-6-1-margin)), and there is no general statement about what is selected in deep networks.

<strong class="dl-para">Two.</strong>  There is no theory of the edge-of-stability phenomenon ([Section 34.2.7](../ch34/34-2.md#subsec-34-2-7)). That the curvature rises by itself to near $2/\eta$ and stays there is observed repeatedly, but derivations of why this happens go no further than local models.

<strong class="dl-para">Three.</strong>  We do not know whether a flatness measure invariant to parameterization exists. [Theorem&nbsp;34.4.2](../ch34/34-4.md#thm-34-4-1-manip) rules out the naive measures, and adaptive measures ([Definition&nbsp;34.4.1](../ch34/34-4.md#def-34-4-3-adaptive)) fix some of them, but there is no general answer.

<strong class="dl-para">Four.</strong>  There is no general theory of feature learning dynamics. $\mu$P ([Definition&nbsp;35.5.1](../ch35/35-5.md#def-35-5-1-mup)) defines the scale at which features move and shows that the limit exists, but a description of <em>what</em> is learned in that limit remains open beyond two layers.

<strong class="dl-para">Five.</strong>  Scaling exponents cannot be predicted from the architecture and the data. The manifold-dimension argument foreshadows $\beta\cdot d\approx2$, and measurements support it ([Section 38.1.3](../ch38/38-1.md#subsec-38-1-3)), but on the $\alpha$ side the same form was merely written down and not separately checked, and the actual exponents are always fitted after the fact.

<strong class="dl-para">Six.</strong>  No conditions are known under which memorization, generalization, and privacy can be improved simultaneously ([Section 39.5.3](../ch39/39-5.md#subsec-39-5-3)). Increasing the data, removing duplicates, and giving different budgets to different groups: there are three partial answers, none of them is complete, and the last is normatively troubling.

## Two Estimation Exercises {#s-9}

<strong class="dl-para">Exercise 1—compute the value of extrapolation.</strong>  Put the cost of fitting a scaling law and the cost that it saves in the same units. Let the target scale be $C_{\mathrm{big}}$, the small-scale experiments used for fitting be $\{C_i\}$, and the misallocation loss when deciding without a fit be $\Delta L$. Using [Theorem&nbsp;38.2.1](../ch38/38-2.md#thm-38-2-1-opt), write the increase in loss when $N$ is set to $\kappa$ times its optimal value as a quadratic approximation, and find the threshold of $\kappa$ beyond which that increase justifies $\sum_iC_i$. Then show where the reporting items required by [Section 38.1.6](../ch38/38-1.md#subsec-38-1-6) (the fitting range, the extrapolation factor, and the residuals) enter this calculation.

<strong class="dl-para">Exercise 2—compute the price of privacy in the tail.</strong>  Carry the framework of [Section 39.5.4](../ch39/39-5.md#subsec-39-5-4) over to real data. Assuming that the distribution of subpopulation sizes follows a Zipf exponent $a$, estimate the total mass $\tau_n$ of the subpopulations that appear exactly once among $n$ training samples as a function of $a$ and $n$. Put that value into [Eq.&nbsp;(39.34)](../ch39/39-5.md#eq-39-5-4-cost) to find the lower bound on the tail error at $\varepsilon\in\{0.5,1,2,8\}$, and calculate how large the same value looks when converted into a loss of <em>overall</em> accuracy. The difference between the two numbers measures the size of what [Section 39.5.6](../ch39/39-5.md#subsec-39-5-6) describes as “choosing an aggregate metric is itself a normative choice.”

## Connection Map of Part 6 {#s-10}

<figure class="dl-fig dl-fig-wide" id="fig-p6-map">
<img src="./img/tikz_part6-closing_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">Figure 39.9</span> How the seven chapters use one another, and the one trap that recurred across all seven.

</figcaption>
</figure>

Here is how to read the map. [Chapter 33](../ch33/index.md) separates the three strands, Chapters&nbsp;[34](../ch34/index.md)–[36](../ch36/index.md) cover the second strand (the bias of the algorithm), and Chapters&nbsp;[37](../ch37/index.md)–[38](../ch38/index.md) cover the third strand (empirical regularities). The arrows that cut across are the real content of this part. The MDL discussion of [Chapter 33](../ch33/index.md) leads to the minimum description length of [Chapter 37](../ch37/index.md) ([Definition&nbsp;37.5.1](../ch37/37-5.md#def-37-5-1-mdl)); like the kernel spectrum of [Chapter 35](../ch35/index.md), the Gaussian information bottleneck of [Chapter 37](../ch37/index.md) also splits into components (canonical directions) that switch on one after another ([Section 37.3.4](../ch37/37-3.md#subsec-37-3-4)); and the steps of [Chapter 36](../ch36/index.md) are the same phenomenon as the places where the scaling curves of [Chapter 38](../ch38/index.md) break ([Section 38.5](../ch38/38-5.md)). Finally, the three arrows from the data quality of [Chapter 38](../ch38/index.md), the description length of [Chapter 37](../ch37/index.md), and the PAC-Bayes bounds of [Chapter 33](../ch33/index.md) converge on [Chapter 39](../ch39/index.md). This is the structure of this part.

The band at the bottom is the lesson that ran through this part. All five cases have the same form, and the remedy is also one and the same: <strong>to intervene</strong>. Flatness is tested by function-preserving transformations, complexity measures by controlled interventions, compression by changing the discretization, scaling by actually extrapolating, and attribution by actually deleting. That is the habit Part&nbsp;6 demands: <strong>before reporting a correlation coefficient, first ask what can be changed</strong>.

Finally, here is the report card of the three strands once more. Uniform convergence deals with the worst case and so cannot explain actual cases; the bias of the algorithm points in the right direction but is still confined to linear settings; and scaling predicts but does not explain. And [Chapter 39](../ch39/index.md) pointed out what all three missed. <strong>A large part of generalization comes from memorizing individual samples, and none of the three strands deals with it.</strong>

[Chapter 38](../ch38/index.md) has already written the sentence that closes Part&nbsp;6: <em>“predictable” does not mean “understood.”</em> We add one line to it. <strong>A large part of the performance that cannot be explained bears the names of individual samples.</strong>

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See [Section 33.1.6](../ch33/33-1.md#subsec-33-1-6), [Section 33.1.7](../ch33/33-1.md#subsec-33-1-7), and [Section 33.4](../ch33/33-4.md).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 33.3.6](../ch33/33-3.md#subsec-33-3-6) and [Section 33.7](../ch33/33-7.md).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 34.3.6](../ch34/34-3.md#subsec-34-3-6) and [Section 34.4](../ch34/34-4.md).

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 35.6.6](../ch35/35-6.md#subsec-35-6-6) and [Section 35.4](../ch35/35-4.md).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 36.3.7](../ch36/36-3.md#subsec-36-3-7) and [Section 36.4](../ch36/36-4.md).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> See [Section 37.1.1](../ch37/37-1.md#subsec-37-1-1) and [Section 37.4](../ch37/37-4.md).

</div>
<div class="dl-fn" id="fn-7">

<a class="dl-fn-num" href="#fnref-7">&#42;&#42;</a> See [Section 39.1.6](../ch39/39-1.md#subsec-39-1-6) and [Section 39.1.3](../ch39/39-1.md#subsec-39-1-3).

</div>
</div>

</div>
