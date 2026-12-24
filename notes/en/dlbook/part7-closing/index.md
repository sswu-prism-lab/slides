---
title: "Part 7 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 7 Closing {#top}

Over six chapters, Part&nbsp;7 trained a single discipline: <strong>grade every correspondence.</strong> The language of physics is so powerful and beautiful that it is easy to mistake an analogy for a derivation, and the reason this part exists was precisely to prevent that mistake.

First, the report card. <strong>Eight correspondences were established at grade <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span> across the six chapters.</strong> The dictionary tables of the individual chapters contain more <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span> rows, but correspondences of names that merely transcribe definitions, such as states and parameters or couplings and weights, were not counted. Only correspondences in which a theorem or algorithm on one side becomes a formula on the other side without additional assumptions were counted: free energy and the negative log evidence ([Section 40.4.1](../ch40/40-4.md#subsec-40-4-1)), Gibbs–Bogoliubov and the ELBO ([Section 40.3.2](../ch40/40-3.md#subsec-40-3-2)), maximum entropy and exponential families ([Section 41.2.1](../ch41/41-2.md#subsec-41-2-1)), the duality of maximum entropy and maximum likelihood ([Section 41.3.1](../ch41/41-3.md#subsec-41-3-1)), Boltzmann learning and EBM training ([Section 42.3.2](../ch42/42-3.md#subsec-42-3-2)), modern Hopfield networks and softmax attention ([Section 42.6.3](../ch42/42-6.md#subsec-42-6-3)), the cavity equations and belief propagation ([Section 43.5.2](../ch43/43-5.md#subsec-43-5-2)), and the spectrum of initialization weights and the Marchenko–Pastur law ([Section 44.3.1](../ch44/44-3.md#subsec-44-3-1)). <strong>These eight are mathematically the same thing, and so they can be carried across safely.</strong>

The rest are all <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> or <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>. And what this part actually did was not to assign those grades but <strong>to write out every assumption each grade requires and to measure where those assumptions break</strong>. Mean field is exact only in the coordination-number limit ([Proposition&nbsp;43.1.2](../ch43/43-1.md#prop-43-1-3-limit)), signal propagation theory holds only at initialization ([Section 43.4.6](../ch43/43-4.md#subsec-43-4-6)), the stationary distribution of SGD is Gibbs only for isotropic noise ([Theorem&nbsp;45.2.2](../ch45/45-2.md#thm-45-2-3-stat)), and the renormalization group correspondence fails from the first condition ([Section 45.5.6](../ch45/45-5.md#subsec-45-5-6)).

This part left one more habit behind: <strong>the easier a metric is to measure, the more a verification procedure must be set up alongside it.</strong> The power-law test, begun in [Algorithm&nbsp;44.1](../ch44/44-3.md#alg-44-3-2-plfit) and completed in [Algorithm&nbsp;45.1](../ch45/45-4.md#alg-45-4-1-plfit), is that procedure, and it is used outside Part&nbsp;7 too ([Table 45.4](../ch45/45-4.md#tab-45-4-6-apply)).

This closing has six parts: the correspondence grade table, six misconceptions, five computations that must be done by hand, sixteen self-check questions, a list of open problems, and a connection map of the six chapters.

## Correspondence Grade Table {#s-1}

This is the core output of this part. <strong>The reader should be able to cover this table and assign the grades unaided.</strong> That is also the final assessment item of this part ([Judgment: Four Questions](#p7-judge)).

<div class="dl-table" id="tab-p7-grades">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 45.6</span> The correspondence grade table of Part&nbsp;7. <strong>Without the third column this table is useless</strong> — a grade has meaning only together with its conditions. The five in the last group are the ones this part warned about most strongly.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Correspondence</strong>

</th><th style="text-align:center">

<strong>Grade</strong>

</th><th style="text-align:left">

<strong>Basis and conditions</strong>

</th></tr>
</thead>
<tbody>
<tr><td colspan="3" style="text-align:left">

<em>Mathematically the same</em>

</td></tr>
<tr><td style="text-align:left">

free energy $\leftrightarrow$ negative log evidence

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 40.4.1](../ch40/40-4.md#subsec-40-4-1). No conditions

</td></tr>
<tr><td style="text-align:left">

Gibbs–Bogoliubov $\leftrightarrow$ ELBO

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 40.3.2](../ch40/40-3.md#subsec-40-3-2). The same inequality

</td></tr>
<tr><td style="text-align:left">

maximum entropy $\leftrightarrow$ exponential family

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 41.2.1](../ch41/41-2.md#subsec-41-2-1). Explains the loss table of Part&nbsp;1

</td></tr>
<tr><td style="text-align:left">

maximum entropy $\leftrightarrow$ maximum likelihood

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 41.3.1](../ch41/41-3.md#subsec-41-3-1). Convex duality

</td></tr>
<tr><td style="text-align:left">

Boltzmann learning $\leftrightarrow$ EBM training

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 42.3.2](../ch42/42-3.md#subsec-42-3-2). The same gradient

</td></tr>
<tr><td style="text-align:left">

cavity equations $\leftrightarrow$ belief propagation (sum–product)

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 43.5.2](../ch43/43-5.md#subsec-43-5-2). The same recursion

</td></tr>
<tr><td style="text-align:left">

MP bulk $\leftrightarrow$ initialization spectrum

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.3.1](../ch44/44-3.md#subsec-44-3-1). When the entries are independent

</td></tr>
<tr><td style="text-align:left">

modern Hopfield $\leftrightarrow$ attention

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 42.6.3](../ch42/42-6.md#subsec-42-6-3). $W_Q=W_K=W_V=I$, a single head

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>Derived under stated assumptions</em>

</td></tr>
<tr><td style="text-align:left">

Gardner capacity $\leftrightarrow$ storage limit

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 42.5](../ch42/42-5.md). Random patterns, replica method

</td></tr>
<tr><td style="text-align:left">

mean-field signal propagation $\leftrightarrow$ depth budget

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 43.4](../ch43/43-4.md). Infinite width, at initialization

</td></tr>
<tr><td style="text-align:left">

cavity/AMP $\leftrightarrow$ sparse recovery

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 43.5.3](../ch43/43-5.md#subsec-43-5-3). i.i.d. Gaussian matrices

</td></tr>
<tr><td style="text-align:left">

Gauss–Newton rank $\leftrightarrow$ Hessian bulk

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Theorem&nbsp;44.4.1](../ch44/44-4.md#thm-44-4-1-rank). The upper bound saturates

</td></tr>
<tr><td style="text-align:left">

free product $\leftrightarrow$ stacking layers

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.5.1](../ch44/44-5.md#subsec-44-5-1). Free independence between layers

</td></tr>
<tr><td style="text-align:left">

SGD $\leftrightarrow$ Langevin equation

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 45.2](../ch45/45-2.md). Small $\eta$, Gaussian noise, independent steps

</td></tr>
<tr><td style="text-align:left">

$\eta/B$ $\leftrightarrow$ width of the stationary distribution

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Proposition&nbsp;45.3.1](../ch45/45-3.md#prop-45-3-1-temp). Noise structure fixed

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>Similar in form but unverified</em>

</td></tr>
<tr><td style="text-align:left">

loss landscape $\leftrightarrow$ spin glass

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>

</td><td style="text-align:left">

[Section 42.4.6](../ch42/42-4.md#subsec-42-4-6). Assumptions fail in actual networks

</td></tr>
<tr><td style="text-align:left">

heavy tails $\leftrightarrow$ implicit regularization

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.3.7](../ch44/44-3.md#subsec-44-3-7). Correlation only; causation not established

</td></tr>
<tr><td style="text-align:left">

$\eta/B$ $\leftrightarrow$ Gibbs temperature

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>

</td><td style="text-align:left">

[Section 45.3.6](../ch45/45-3.md#subsec-45-3-6). The isotropic-noise condition fails

</td></tr>
<tr><td style="text-align:left">

layers $\leftrightarrow$ renormalization group

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>

</td><td style="text-align:left">

[Section 45.5.7](../ch45/45-5.md#subsec-45-5-7). Fails from (P1) on

</td></tr>
<tr><td style="text-align:left">

emergence $\leftrightarrow$ phase transition

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>

</td><td style="text-align:left">

[Section 36.5.6](../ch36/36-5.md#subsec-36-5-6). No thermodynamic limit

</td></tr>
</tbody>
</table>
</div>

<strong>Building the table taught one lesson</strong>: the boundary between <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> and <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span> is not fixed. “$\eta/B$ is a temperature” is <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> or <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span> depending on what the statement is about ([Section 45.3.6](../ch45/45-3.md#subsec-45-3-6)). <strong>Grades attach to sentences, not to concepts.</strong>

## Six Misconceptions {#s-2}

<strong class="dl-para">Misconception 1: the stationary distribution of SGD is the Gibbs distribution.</strong>  This is the most widespread misconception, and this part cut it off by calculation. [Theorem&nbsp;45.2.2](../ch45/45-2.md#thm-45-2-3-stat) gives the condition: for the stationary covariance to be $\Sigma=TH^{-1}$, the Lyapunov equation requires $\frac{\eta}{B}C=2TI$, that is, <strong>the noise covariance must be isotropic</strong>. But near a minimum the noise of actual SGD is close to the Fisher information and hence proportional to the Hessian. In measurement, when the condition number of the Hessian is $20$, the mismatch with the Gibbs prediction is also a factor of $21.5$, and it is especially large in the flat directions<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>. <strong>The right sentence goes only as far as “$\eta/B$ sets the width of the stationary distribution” and says nothing about the <em>shape</em> of that distribution.</strong>

<strong class="dl-para">Misconception 2: the loss landscape is a spin glass.</strong>  Of the five assumptions the analogy requires, almost none hold in actual networks ([Section 42.4.3](../ch42/42-4.md#subsec-42-4-3)). And carrying the general picture of spin glasses over to the loss landscape as is collides head-on with [Section 4.4.5](../ch04/4-4.md#subsec-4-4-5): one says “bad local minima are not a problem in high dimensions,” and the other says “valleys are exponentially many, and one gets trapped in them.” We also note that the correspondence paper itself concluded that the low minima are similarly good, that is, the former conclusion. In measurement, the number of local minima of the SK system grew as $3\to56$ for $n=10\to30$<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>. <strong>Three attempts at reconciliation were set side by side and left unresolved.</strong>

<strong class="dl-para">Misconception 3: the “mean-field limit” of deep learning and the mean field of physics are the same thing.</strong>  They are different limits with the same name. Physics sends the <em>coordination number</em> to infinity, while deep learning sends the <em>width</em> to infinity. Moreover, even within deep learning, the “mean-field limit” and the “mean-field parameterization” refer to different scalings ([Table 43.1](../ch43/43-1.md#tab-43-1-7-two)). In measurement, the slopes of fluctuation decay for the two knobs are $-0.73$ and $-0.42$, of the same order, but <strong>that similarity is no ground for saying that the two limits are the same</strong>, because what shrinks is itself different<sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: attention is a Hopfield network.</strong>  It is true that the update of the modern Hopfield network and softmax attention are the same <em>as formulas</em>, and in measurement their outputs differ by $5.6\times10^{-16}$. But that identity holds only when $W_Q=W_K=W_V=I$ and there is a single head. <strong>Adding just one projection drops the restoration rate from $1.000$ to $0.000$</strong>, whereas using several heads without projections keeps it at $1.000$<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>. That is, what breaks retrieval is not the number of heads but the projections, and <strong>actual transformers use projections.</strong>

<strong class="dl-para">Misconception 5: a straight line on a log–log plot is evidence of a power law.</strong>  The log density of a log-normal is quadratic in $\log x$, with quadratic coefficient $-1/(2\sigma^2)$. When $\sigma$ is large, the curvature is small, and over a wide range it cannot be told apart from a straight line ([Eq.&nbsp;(45.15)](../ch45/45-4.md#eq-45-4-2-ln)). In measurement, log-normal samples give a plausible exponent, $\alpha=2.21$, and a plausible fit, KS $0.045$. <strong>The quality of a fit is only its quality within that model, and it says nothing about whether another model is better</strong><sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

<strong class="dl-para">Misconception 6: layers are coarse-graining steps of the renormalization group.</strong>  This is the most attractive analogy in Part&nbsp;7, and experiments at this scale do not support it. Translating it into testable propositions yields five ([Section 45.5.2](../ch45/45-5.md#subsec-45-5-2)), and <strong>it fails from the first condition</strong>. The renormalization group by definition repeats <em>one</em> transformation, yet in a trained network the kernel cosine similarity between neighboring layers averages $0.024$: they are nearly orthogonal. The shrink ratio of the correlation length also differs by layer ($0.29$–$1.51$), and repeating one layer yields no fixed point<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>. <strong>And every established correspondence was “a system designed to perform the renormalization group”</strong> ([Section 45.5.4](../ch45/45-5.md#subsec-45-5-4)).

## Five Computations of This Part {#s-3}

These are derivations that must be carried all the way through by hand. Others may be skipped, but not these five.

<strong class="dl-para">One—free energy = negative log evidence.</strong>  Derive $-\log p(D)=F$ ([Section 40.4.1](../ch40/40-4.md#subsec-40-4-1)). <strong>This is the most valuable <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span> correspondence in Part&nbsp;7</strong>, and it shows that Bayesian inference and statistical mechanics are the same computation in different notation. This one result connects the ELBO of Part&nbsp;5 with the variational principle of Part&nbsp;7.

<strong class="dl-para">Two—maximum entropy $\to$ exponential family.</strong>  Putting Lagrange multipliers into constrained entropy maximization gives the solution $p\propto\exp(\sum\lambda_kf_k)$ ([Section 41.2.1](../ch41/41-2.md#subsec-41-2-1)). <strong>The whole table of loss functions in Part&nbsp;1 is explained by this one computation</strong> — which constraint is imposed decides which loss is used.

<strong class="dl-para">Three—modern Hopfield = softmax attention.</strong>  Decomposing the energy and applying the concave-convex procedure turns the update into $\Xi^\top\mathrm{softmax}(\beta\Xi x)$ ([Section 42.6.3](../ch42/42-6.md#subsec-42-6-3)). It takes three steps, each of them short. <strong>And at the last step one must see that the conditions the derivation required are exactly the boundary of the analogy.</strong>

<strong class="dl-para">Four—mean-field $\chi$ and the correlation length.</strong>  Derive $\chi=\sigma_w^2\mathbb{E}[\phi'^2]$ and $\xi=-1/\log\chi$ ([Section 43.3.1](../ch43/43-3.md#subsec-43-3-1), [Section 43.3.4](../ch43/43-3.md#subsec-43-3-4)). <strong>It is literally the same computation as in [Section 7.4](../ch07/7-4.md)</strong>, and the experience of meeting the same formula twice in different languages is part of the design of this book. One also learns that in the chaotic phase this formula gives a negative number — that is, one must check which fixed point it is about.

<strong class="dl-para">Five—the actual renormalization group transformation of the one-dimensional Ising model.</strong>  Summing out the odd sites gives $\tanh K'=\tanh^2K$ ([Theorem&nbsp;45.5.1](../ch45/45-5.md#thm-45-5-5-rg1d)). <strong>It is the reference point for judging the analogy</strong>, and without doing this computation one cannot ask “are layers coarse-graining steps?” As a bonus it reproves [Theorem&nbsp;42.1.1](../ch42/42-1.md#thm-42-1-1-1d) — that there is no fixed point at finite temperature means exactly that there is no phase transition.

## Sixteen Self-Check Questions {#s-4}

### Derivation: Six Questions {#s-5}

<ol class="dl-list">
<li>

Derive the Boltzmann distribution from maximum entropy under a constraint on the expected energy. Why is the multiplier $\beta$ interpreted as the inverse temperature ([Section 40.1.1](../ch40/40-1.md#subsec-40-1-1))?

</li>
<li>

Derive the Gibbs–Bogoliubov inequality, and state when equality holds. Which term of the ELBO does that correspond to ([Section 40.3.2](../ch40/40-3.md#subsec-40-3-2))?

</li>
<li>

Derive that the maximum entropy solution is an exponential family, and give an example of how the loss function changes when one more constraint is added ([Section 41.2.1](../ch41/41-2.md#subsec-41-2-1)).

</li>
<li>

Derive the mean-field self-consistency equation by minimizing the free energy over product-form trial distributions. <strong>At which step of the derivation was what discarded</strong> ([Section 43.1.1](../ch43/43-1.md#subsec-43-1-1))?

</li>
<li>

Prove that the rank of the Gauss–Newton term of the cross-entropy is at most $\min(P,n(C-1))$. Why do the vectors contributed by a single sample span only $C-1$ dimensions ([Theorem&nbsp;44.4.1](../ch44/44-4.md#thm-44-4-1-rank))?

</li>
<li>

Show that for a quadratic loss the stationary covariance of SGD is the solution of the Lyapunov equation, and find the condition under which it becomes $TH^{-1}$ ([Theorem&nbsp;45.2.2](../ch45/45-2.md#thm-45-2-3-stat)).

</li>
</ol>

### Computation: Four Questions {#s-6}

<ol class="dl-list">
<li>

Find the eigenvalues of the transfer matrix of the one-dimensional Ising model, and show that the two eigenvalues do not meet at finite temperature ([Theorem&nbsp;42.1.1](../ch42/42-1.md#thm-42-1-1-1d)).

</li>
<li>

Compute the error probability of a single bit by the signal-to-noise argument, and show how the capacity estimate moves when the tolerated error probability is changed. Also state why this argument alone does not give $0.138N$ ([Proposition&nbsp;42.7.1](../ch42/42-7.md#prop-42-7-1-cap)).

</li>
<li>

For $W\in\mathbb{R}^{512\times512}$ with He initialization, compute the upper edge of the MP bulk, and set an outlier threshold that also accounts for finite-size fluctuations ([Exercise&nbsp;44.3.1](../ch44/44-3.md#exercise-44-3-4)).

</li>
<li>

Compute the Kramers escape time for the double well $U=a(x^2-1)^2$, and find by what factor that time changes when the batch size is doubled ([Exercise&nbsp;45.3.1](../ch45/45-3.md#exercise-45-3-4)).

</li>
</ol>

### Judgment: Four Questions {#s-7}

<span id="p7-judge"></span>

<ol class="dl-list">
<li>

Assign a grade, <span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span> / <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> / <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>, to each of the following four claims, and justify each in one sentence: (a) “attention is a Hopfield network”; (b) “the ratio of learning rate to batch size is a temperature”; (c) “layers are coarse-graining steps”; (d) “variational inference is mean field.”

</li>
<li>

Pick one item classified as <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> in [Table 45.6](#tab-p7-grades), and write concretely <strong>how the conclusion changes if its assumption breaks</strong>.

</li>
<li>

A paper claims that “the loss landscape is the same as a spin glass.” Name three things <strong>one would have to measure to refute that claim</strong> (use the list of assumptions in [Figure 42.10](../ch42/42-4.md#fig-42-4-3-assume)).

</li>
<li>

The criterion that separates <span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span> from <span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span> is “is there a derivation?” If there is a derivation but its assumptions do not actually hold, which side does it fall on? <strong>Answer using the temperature correspondence for $\eta/B$ as an example</strong> ([Section 45.3.6](../ch45/45-3.md#subsec-45-3-6)).

</li>
</ol>

### Falsification: Two Questions {#s-8}

<ol class="dl-list">
<li>

Draw samples from a log-normal and “discover” a power law. What comes out if one does only Step 1 of [Algorithm&nbsp;45.1](../ch45/45-4.md#alg-45-4-1-plfit), and which of Steps 2 and 3 catches this data ([Exercise&nbsp;45.4.1](../ch45/45-4.md#exercise-45-4-4))?

</li>
<li>

Construct a setting in which mean field breaks. Use the Ginzburg criterion to predict in which dimension and at which temperature it breaks, and state <strong>what must be rescaled</strong> to confirm that prediction ([Section 43.7.2](../ch43/43-7.md#subsec-43-7-2), [Section 43.7.5](../ch43/43-7.md#subsec-43-7-5)).

</li>
</ol>

## Eight Open Problems {#s-9}

<ol class="dl-list">
<li>

<strong>Why does the replica method give the right answer?</strong> The Gardner capacity $\alpha_c=2$ matches measurement exactly ([Section 42.5.6](../ch42/42-5.md#subsec-42-5-6)), but its derivation uses the unjustified manipulation $n\to0$. It has been made rigorous only for some models.

</li>
<li>

<strong>Reconciling the loss landscape conflict.</strong> [Section 4.4.5](../ch04/4-4.md#subsec-4-4-5) and the general picture of spin glasses ([Section 42.4.7](../ch42/42-4.md#subsec-42-4-7)) collide head-on. “The valleys are connected” is the most promising reconciliation, and it ties in with [Section 40.5.6](../ch40/40-5.md#subsec-40-5-6).

</li>
<li>

<strong>Do universality classes exist in deep learning?</strong> Whether the phenomenon of critical exponents becoming independent of microscopic details also occurs in learning ([Section 42.2.6](../ch42/42-2.md#subsec-42-2-6)), and if so, what determines the class.

</li>
<li>

<strong>A Ginzburg criterion for deep learning.</strong> Setting up the criterion requires an order parameter, a correlation length, and a susceptibility, but it is unclear what response function corresponds to the third ([Section 43.7.2](../ch43/43-7.md#subsec-43-7-2)).

</li>
<li>

<strong>Can dynamical mean-field theory be extended to actual architectures?</strong> What is established now is only the narrow setting of [Table 43.4](../ch43/43-6.md#tab-43-6-8-cond).

</li>
<li>

<strong>The effect of the tails of SGD noise on escape dynamics.</strong> With heavy tails, the Arrhenius relation turns into a power law ([Section 45.3.5](../ch45/45-3.md#subsec-45-3-5)) and the basis of annealing is shaken. Which case holds in actual training is disputed ([Section 45.2.6](../ch45/45-2.md#subsec-45-2-6)).

</li>
<li>

<strong>Can the renormalization group correspondence yield testable predictions?</strong> For now it is a metaphor ([Section 45.5.7](../ch45/45-5.md#subsec-45-5-7)), and there is no case in which it made <strong>a prediction one would not have made without the analogy</strong> and that prediction was confirmed.

</li>
<li>

<strong>Causation between spectral metrics and performance.</strong> Correlations have been reported, but the intervention experiment itself is not well defined ([Section 44.3.7](../ch44/44-3.md#subsec-44-3-7)). This open problem has the same structure as [Section 33.8.3](../ch33/33-8.md#subsec-33-8-3) and [Section 34.4](../ch34/34-4.md), and <strong>it is the third of its kind in this book.</strong>

</li>
</ol>

## Connection Map of Part 7 {#s-10}

<figure class="dl-fig dl-fig-wide" id="fig-p7-map">
<img src="./img/tikz_part7-closing_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">Figure 45.15</span> The relations among the six chapters, and the three threads running through the part. The top four chapters build the tools and the language, and the bottom two take on the <em>computational tools</em> ([Chapter 44](../ch44/index.md)) and the <em>judgment</em> ([Chapter 45](../ch45/index.md)), respectively. <strong>The arrows are not dependencies but repayments</strong> — [Chapter 45](../ch45/index.md) pays back the temperature that [Chapter 40](../ch40/index.md) deferred, and [Chapter 44](../ch44/index.md) rewrites in the language of spectra the mean field that [Chapter 43](../ch43/index.md) set up.

</figcaption>
</figure>

Finally, we write down in one sentence the attitude this part has tried to leave behind.

<blockquote class="dl-quote">

<strong>A good analogy leaves good questions behind even when it is wrong. So there is no need to throw analogies away; it is enough to write down that they are analogies.</strong>

</blockquote>

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See [Section 45.2.3](../ch45/45-2.md#subsec-45-2-3), [Section 45.3.2](../ch45/45-3.md#subsec-45-3-2), [Section 34.8.2](../ch34/34-8.md#subsec-34-8-2).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 42.4.3](../ch42/42-4.md#subsec-42-4-3), [Section 42.4.5](../ch42/42-4.md#subsec-42-4-5), [Section 42.4.7](../ch42/42-4.md#subsec-42-4-7).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 43.1.7](../ch43/43-1.md#subsec-43-1-7), [Section 43.7.7](../ch43/43-7.md#subsec-43-7-7), [Section 43.7.5](../ch43/43-7.md#subsec-43-7-5).

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 42.6.3](../ch42/42-6.md#subsec-42-6-3), [Section 42.6.5](../ch42/42-6.md#subsec-42-6-5), [Section 42.6.6](../ch42/42-6.md#subsec-42-6-6).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 45.4.2](../ch45/45-4.md#subsec-45-4-2), [Section 45.4.5](../ch45/45-4.md#subsec-45-4-5), [Section 44.3.6](../ch44/44-3.md#subsec-44-3-6).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> See [Section 45.5.3](../ch45/45-5.md#subsec-45-5-3), [Section 45.5.6](../ch45/45-5.md#subsec-45-5-6), [Section 45.5.7](../ch45/45-5.md#subsec-45-5-7).

</div>
</div>

</div>
