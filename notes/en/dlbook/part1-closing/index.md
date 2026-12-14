---
title: "Part 1 Closing"
pdf: false
---

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md)

</div>

# Part 1 Closing {#top}

Part&nbsp;1 defined learning as a risk minimization problem ([Chapter 1](../ch01/index.md)), unified losses as negative log-likelihoods of probabilistic models ([Chapter 2](../ch02/index.md)), established the principles and limits of the first-order methods that lower those losses ([Chapter 3](../ch03/index.md)), and dealt with what remains on nonconvex landscapes and how to diagnose failures ([Chapter 4](../ch04/index.md)). This closing is the reckoning done before we close the four chapters. It has four parts. First, we picked the five misconceptions that arise most often in this part and wrote down why they are wrong and where to look again. Second, we provide twelve self-check questions to confirm that the content of the four chapters has really been digested. Third, we leave three questions that this part could not honestly answer, unresolved as they stand. Fourth, we set an estimation exercise that measures the number of parameters, the amount of computation, and the memory by hand. The last is not a hobby but a warm-up for [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)") (systems).

## Five Misconceptions {#s-1}

From among the warnings of the four chapters, we picked the five that come up again most often in exam answers and in practical code. The format is the same for each: the common misconception first, then why it is wrong, then a pointer to the place in the text that holds the answer.

<strong class="dl-para">Misconception 1: the choice of loss function is a matter of taste.</strong>  Wrong. The loss determines the very target to which training converges. The Bayes-optimal predictor for the squared error is the conditional mean; for the absolute error, the conditional median; for the 0-1 loss, the conditional mode. Changing only the loss on the same data changes the function the model tries to reach, and the more asymmetric the noise, the farther apart the three targets are. Choosing a loss is not an expression of taste but a declaration of <em>what we will call a prediction</em><sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

<strong class="dl-para">Misconception 2: the MAP is the parameter the posterior regards as most plausible.</strong>  This is a low-dimensional intuition. In high dimensions the mode does not represent the distribution. In a $d$-dimensional standard Gaussian the density is largest at the origin, but the mass is concentrated in a thin shell near radius $\sqrt{d}$, and for $d=100$ the mass inside the ball of radius $1$ around the mode is on the order of $1.8\times10^{-80}$. The MAP point can be an atypical location with almost no probability mass, and if prediction is the goal, the right object is not a single point but the expectation over the whole posterior, that is, the posterior predictive distribution. The MAP should be read in its proper status as a cheap substitute for it<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<strong class="dl-para">Misconception 3: if an estimator is unbiased, each individual estimate inherits the properties of the true value.</strong>  That the expectation of an estimator equals the true value and that a single estimate has the properties of the true value are entirely different statements. The KL divergence is always nonnegative, but its unbiased Monte Carlo estimate can be negative, and it is so more often the fewer the samples. Moreover, unbiasedness is separate from variance. We even saw a pointwise nonnegative estimator whose variance becomes infinite when the distributions are far apart, so that increasing the samples does not reduce the error. This is why, when reporting an estimate, one must report not the number of samples but the variance (or the effective sample size) alongside it<sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: when the batch is enlarged, it suffices to enlarge the learning rate by the same factor.</strong>  The linear scaling rule holds only as far as its derivation does. The total-update conservation argument assumes a regime in which the gradient noise is small relative to the mean and the curvature term does not touch the stability limit, and outside that regime the rule breaks down. In our measurements too, the optimal learning rate was proportional to $B$ with exponent $0.90$, and then, from $B\approx512$ on, the optimal learning rate $\eta^*(B)$ flattened. Up to the critical batch size, enlarging the batch buys wall-clock time, but beyond it the progress per step saturates, and one spends more computation without even buying time<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>.

<strong class="dl-para">Misconception 5: training fails because it has fallen into a bad local minimum.</strong>  A classic fear, but weakly grounded. That on high-dimensional random landscapes the high-loss critical points are overwhelmingly saddle points, and that the low-loss local minima have values similar to the global minimum, is the shared conclusion of theory and measurement. The actual list of causes of training failure is different: data and implementation defects (leakage, label errors, distribution mismatch), divergence (a clash between the learning rate and the curvature), stagnation (vanishing gradients or wrong scales), and overfitting come first. Before writing down “a bad local minimum” as the cause, one must walk through the diagnostic-order table<sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

## Twelve Self-Check Questions {#s-2}

Three computations, five true-or-false judgments, and four designs. A true-or-false item counts as passed only if the reasoning can be written out in a paragraph, not just the answer chosen. The reference at the end of each item is where the answer lies.

### Computation {#s-3}

<ol class="dl-list">
<li>

Compute the softmax of the logits $z=(2,0,-2)$ at temperatures $T=1$ and $T=\tfrac12$. Confirm that the argmax is invariant, and compare the entropies in the two cases. In which direction does lowering the temperature move it?  ([Section 2.4](../ch02/2-4.md))

</li>
<li>

For a quadratic loss with condition number $\kappa=100$, estimate the number of iterations gradient descent and Nesterov acceleration each need to reduce the initial error by a factor of $10^{-2}$. With the convergence factors $1-1/\kappa$ and $1-1/\sqrt{\kappa}$, it is two lines of logarithms. Confirm that the ratio of the two answers is roughly $\sqrt{\kappa}$.  ([Section 3.2.2](../ch03/3-2.md#subsec-3-2-2), [Section 3.3](../ch03/3-3.md))

</li>
<li>

Compute the memory needed to store the Hessian of a model with $10^{6}$ parameters in FP32. Then explain in one sentence why the cost of obtaining one Hessian–vector product without the full Hessian is a constant multiple of a gradient computation.  ([Section 4.1.4](../ch04/4-1.md#subsec-4-1-4))

</li>
</ol>

### True or False {#s-4}

<ol class="dl-list" start="4">
<li>

By making the hypothesis space large enough, the Bayes risk can also be made $0$.  ([Section 1.2](../ch01/1-2.md))

</li>
<li>

Minimizing the cross-entropy with respect to the empirical distribution is the same problem as minimizing the KL divergence from the empirical distribution to the model.  ([Section 2.1](../ch02/2-1.md), [Section 2.5](../ch02/2-5.md))

</li>
<li>

Adam’s bias correction makes a substantive difference only in the first few steps of training.  ([Section 3.4.3](../ch03/3-4.md#subsec-3-4-3))

</li>
<li>

A cosine schedule is always better than a step schedule.  ([Section 3.5](../ch03/3-5.md))

</li>
<li>

A function satisfying the PL condition is convex.  ([Section 4.3](../ch04/4-3.md))

</li>
</ol>

### Design {#s-5}

<ol class="dl-list" start="9">
<li>

You are given a binary classification problem with a positive rate of $1\%$. Design the loss (whether to include weights), the evaluation metrics (what to look at and what to discard), and the validation split (whether to stratify), and write down the grounds for each choice. If accuracy must be excluded from the metrics, why?  ([Section 2.8](../ch02/2-8.md))

</li>
<li>

In a regression task, the size of the residuals appears to vary with the input. How would you change the likelihood model? What term does that change add to the loss function, and without that term, which input regions are overweighted?  ([Section 2.2](../ch02/2-2.md))

</li>
<li>

On a new dataset, you must set the learning rate, the schedule, and the batch size within a budget of 20 training runs in total. Design the search space, the search strategy, whether to include warmup, and the rule for stopping runs, and write down the grounds for each. If you decided not to use grid search, why?  ([Section 3.5](../ch03/3-5.md)–[Section 3.7](../ch03/3-7.md), [Section 4.5.2](../ch04/4-5.md#subsec-4-5-2))

</li>
<li>

The loss does not go down at all after the start. Which signals (loss curve, gradient norms, activation statistics, data checks) would you check, and in what order, and what is the first-line action when each signal is abnormal? Draw the order table yourself.  ([Section 4.5.3](../ch04/4-5.md#subsec-4-5-3))

</li>
</ol>

## Three Open Problems {#s-6}

A textbook organizes what is known, but hiding what is not known would be dishonest. We leave three questions that the tools of Part&nbsp;1 can describe but cannot answer. All three are active research topics today, and for a reader starting research, this list can be the starting point of a research proposal.

<strong class="dl-para">Why does Adam beat SGD on transformers?</strong>  That SGD is generally on par or better on convolutional networks while the Adam family is consistently superior on transformers is an extensively measured fact. Several candidate explanations compete: that the curvature heterogeneity across layers and parameter blocks is large, making per-coordinate preconditioning essential; that the gradient noise is heavy-tailed, so that the bounded-variance assumption on which SGD’s guarantees rely effectively breaks; and that the sparse, large gradients created by rare tokens are the problem. Experiments supporting and refuting each explanation coexist, and none has completed the decisive intervention experiment showing that “removing this property makes the gap disappear” ([Section 3.4.7](../ch03/3-4.md#subsec-3-4-7)).

<strong class="dl-para">A theory that predicts the critical batch size.</strong>  The noise scale $B_{\mathrm{noise}}$ correlates with the critical batch size, and our small-scale measurements even reproduced its tendency to grow as training proceeds ([Section 3.8.4](../ch03/3-8.md#subsec-3-8-4)). But this is measurement after the fact, not prediction in advance. There is no theory that, given a problem, a model size, and a stage of training, produces the critical batch size by calculation; practice still relies on sweeps. The connection with scaling laws ([Chapter 38](../../../dlbook/ch38/index.md "Korean edition (not yet translated)")), that is, how the critical batch size moves as a function of the loss level, is currently the most promising lead.

<strong class="dl-para">Which solution does SGD choose on nonconvex landscapes?</strong>  An overparameterized network has countless solutions that lower the training loss to the same level, and their test performance differs ([Section 4.3](../ch04/4-3.md)). Which of them SGD reaches is decided jointly by the initialization, the learning rate, the batch size, and the noise structure, and the principle of this selection is only partly understood. The hypothesis that flat minima favor generalization has counterexamples based on reparameterization, and the theorems of implicit regularization are tied to the linear or kernel regime. This question is addressed head-on in Part&nbsp;6 ([Chapter 34](../../../dlbook/ch34/index.md "Korean edition (not yet translated)"), [Chapter 35](../../../dlbook/ch35/index.md "Korean edition (not yet translated)")), but it is not settled there either.

## Estimation Exercise: Costs Measured by Hand {#s-7}

For the following model, compute three quantities by hand. Two significant figures without a calculator are enough. Once such estimates become a habit, GPU memory budgets and throughput will not feel foreign when [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)") (systems) deals with them.

<blockquote class="dl-quote">

A fully connected classifier with $784$-dimensional input, two hidden layers of width $1024$ (ReLU), and $10$ output classes. Minibatch $B=128$, training in FP32 (4 bytes per entry).

</blockquote>

<ol class="dl-list">
<li>

<strong>Number of parameters:</strong> count all weights and biases.

</li>
<li>

<strong>FLOPs per training step:</strong> count the matrix-multiplication operations of the forward pass, explain why the backward pass is about twice that (two matrix multiplications, for the weight gradients and the input gradients), and add them up.

</li>
<li>

<strong>Optimizer state memory:</strong> for momentum SGD and for Adam, compute the training memory summing parameters, gradients, and state. Exclude activation memory.

</li>
</ol>

<strong class="dl-para">Solution.</strong>  The parameters per layer are $784\times1024+1024$, $1024\times1024+1024$, and $1024\times10+10$, so

<div class="dl-eq">

$$
803{,}840+1{,}049{,}600+10{,}250=1{,}863{,}690\approx1.9\times10^{6}.
$$

</div>

The matrix multiplications of the forward pass involve $784\cdot1024+1024\cdot1024+1024\cdot10=1{,}861{,}632$ multiply–add pairs per sample, that is, about $2N$ FLOPs ($N$ is the number of parameters excluding biases). The backward pass performs two matrix multiplications at each layer, for the weight gradient (of the form $\delta h^{\top}$) and for the input gradient sent downward (of the form $W^{\top}\delta$), so it costs about twice the forward pass (slightly less in reality, since the first layer needs no input gradient). Hence one training step costs about $6N$ per sample, and for the batch

<div class="dl-eq">

$$
6NB\approx6\times(1.86\times10^{6})\times128\approx1.4\times10^{9}\ \text{FLOPs}
$$

</div>

Memory: taking the parameters, $4N\approx7.5$MB, as the base, the gradients take the same $7.5$MB, the state of momentum SGD (the velocity buffer) $7.5$MB, and the state of Adam ($m$ and $v$) $14.9$MB. In total that is about $22$MB for momentum SGD and about $30$MB for Adam, and the hand calculation shows right away that <em>Adam is an optimizer that constantly carries around three times the parameters</em>. Activation memory comes on top of this, in proportion to the batch and the width, and that calculation is done in [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)")<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>.

<div class="dl-center">

<hr class="dl-decorule">

</div>

This is the end of Part&nbsp;1. We have defined the loss, learned how to lower it, and become able to diagnose failures. But the models so far were effectively black boxes. Part&nbsp;2 asks how signals are actually transformed as they pass through layers, and why depth is both a blessing and a curse.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See [Section 1.2](../ch01/1-2.md), and for the correspondence between losses and likelihoods, [Section 2.6](../ch02/2-6.md).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 2.11.3](../ch02/2-11.md#subsec-2-11-3). For non-invariance under reparameterization, see [Section 2.11.4](../ch02/2-11.md#subsec-2-11-4).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 2.5.4](../ch02/2-5.md#subsec-2-5-4), and for the same pitfall in importance sampling, [Appendix B.8](../../../dlbook/apx-b/b-8.md "Korean edition (not yet translated)").

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 3.7](../ch03/3-7.md) and [Section 3.8](../ch03/3-8.md). For how to estimate the noise scale $B_{\mathrm{noise}}$, see [Section 3.8.3](../ch03/3-8.md#subsec-3-8-3); for the tracking experiment, [Section 3.8.4](../ch03/3-8.md#subsec-3-8-4).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 4.4.1](../ch04/4-4.md#subsec-4-4-1) and [Section 4.4.5](../ch04/4-4.md#subsec-4-4-5). The diagnostic-order table is in [Section 4.5.3](../ch04/4-5.md#subsec-4-5-3).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> Scale up to a billion-parameter model. Using Adam in 32-bit floating point (FP32), the state alone is 8GB, and 16GB including parameters and gradients. Why the mixed precision and distributed optimizer states of [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)") came about is in these two lines.

</div>
</div>

</div>
