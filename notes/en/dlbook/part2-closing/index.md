---
title: "Part 2 Closing"
pdf: false
---

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md)

</div>

# Part 2 Closing {#top}

Part&nbsp;2 was the story of making signals flow. We opened up the machine that obtains gradients automatically and counted the memory that machine demands ([Chapter 5](../ch05/index.md)). We clarified what choosing a nonlinearity really chooses ([Chapter 6](../ch06/index.md)), and wrote down as a recursion how the variance changes through the layers ([Chapter 7](../ch07/index.md)). We dissected the devices that continually readjust that variance ([Chapter 8](../ch08/index.md)), and opened identity paths to make depth actually trainable ([Chapter 9](../ch09/index.md)). Finally, we dealt with how to limit the capacity thus obtained ([Chapter 10](../ch10/index.md)). This closing is the reckoning done before we close the six chapters, and it has six parts:

<ol class="dl-list">
<li>

We picked the five misconceptions that arise most often in this part and wrote down why they are wrong and where to look again.

</li>
<li>

We set apart as principles four ideas that appeared repeatedly across several chapters.

</li>
<li>

We provide eighteen self-check questions to confirm that the six chapters have really been digested.

</li>
<li>

We leave three questions that this part could not honestly answer, unresolved as they stand.

</li>
<li>

We set an estimation exercise that measures activation memory by hand and computes the savings of checkpointing.

</li>
<li>

We drew, in one map, where each chapter of Part&nbsp;2 leads in Parts&nbsp;6, 7, and 9.

</li>
</ol>

## Five Misconceptions {#s-1}

From among the warnings of the six chapters, we picked the five that come up again most often in exam answers, in practical code, and in paper abstracts. The format is the same as in the Part&nbsp;1 closing (the Part&nbsp;3 closing follows the same format too): the common misconception first, then why it is wrong, then a pointer to the place in the text that holds the answer.

<strong class="dl-para">Misconception 1: batch normalization works by reducing internal covariate shift.</strong>  This is the original paper’s explanation, but there is a refuting experiment. Even when noise is deliberately injected after normalization to <em>shake the distribution of layer inputs strongly again</em>, training is as fast as with normalization. In our scaled-down reproduction too, the noise version was <em>the largest on both</em> the distribution-shift metric and the gradient-shift metric (0.547 and 1.732, larger than the 0.476 and 0.623 of the unnormalized version), yet its loss at step 150, 0.105, stayed close to the normalized version’s 0.063. More troubling is that the formalization itself wavers. Depending on what is used to measure “the change in the distribution of layer inputs,” the metrics give different rankings, and under no definition is the correlation with speed stable. The two alternative explanations (landscape smoothing and adjustment of the effective learning rate) each have partial evidence, but neither explains everything on its own. <strong>The exact statement is “there is still no agreed single explanation of why it works”</strong><sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

<strong class="dl-para">Misconception 2: residual connections came out to solve gradient vanishing.</strong>  What the original paper targeted was <strong>degradation</strong>, not vanishing. Degradation is the phenomenon in which stacking more layers lowers even the <em>training</em> accuracy, and it happens even with the gradients brought under control by normalization and clipping. Our reproduction shows this distinction as it is. Even with batch normalization and gradient clipping on, the plain network of depth 56 stayed at training accuracy 0.205, while the residual network of the same depth reached 1.000. And the initial gradients measured in the same version leaned not toward vanishing but toward <em>explosion</em>: 14612 at the first block versus 0.55 at the last, a factor of 26657, against 11.5 for the residual network. Since there was degradation without vanishing, degradation cannot be explained by vanishing. But the imbalance on the explosion side remained, so this experiment alone does not allow us to go so far as to say that degradation is entirely unrelated to gradient problems. It is true that residual connections also improve gradient flow, but that is a consequence, not the motivation<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<strong class="dl-para">Misconception 3: the sparsity of ReLU saves computation.</strong>  That half the activations are 0 is true, but the problem is that <em>one does not know in advance where those 0s will fall</em>. Dense matrix multiplication is fast thanks to regular memory access and vectorization, and with unstructured sparsity, whose positions change from input to input, the cost of carrying indices around and irregular access eats up the savings. For a real gain, the sparsity must be <em>structured</em>: block-wise, channel-wise, or a fixed pattern supported by hardware such as 2:4, and even then the gain is much smaller than the theoretical FLOPs savings. This misconception is the same disease as “sparse activation means fast inference,” to be treated in the Part&nbsp;3 closing, and in both places the prescription is one: <strong>keep the FLOPs ledger and the wall-clock ledger separately, and make speed claims only from measurements on your own hardware</strong><sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: weight decay on the weights before a normalization layer is regularization.</strong>  The weights right before a normalization layer are <em>scale-invariant</em>. Multiplying $w$ by $c$ leaves the function the network computes entirely unchanged, because normalization undoes that factor. Then $\|w\|$ is a quantity unrelated to the complexity of the function, and penalizing it is not penalizing complexity. What decay actually does is reduce the norm and raise the <strong>effective learning rate</strong> $\eta/\|w\|^2$, so $\lambda$ is not a regularization knob but a <em>learning rate knob</em>. This fact is also confirmed by measurement: across 12 settings, $\sqrt{\eta\lambda}$ and $\eta/\|w\|^2$ folded onto one curve with correlation 0.914 and slope 1.147 (theoretical value 1), but <em>accuracy did not fold</em>. The practical consequence is also clear: when carrying over a decay coefficient, one must match not $\lambda$ alone but a combined quantity such as $\sqrt{\eta\lambda}$<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>.

<strong class="dl-para">Misconception 5: automatic differentiation always gives the exact derivative.</strong>  Automatic differentiation is exact with respect to <em>the computational graph that was executed</em>. If a program has branches, it is a different function for each input, and automatic differentiation gives the derivative of <em>the branch selected</em> this time. There is no guarantee that the result is the derivative (or a subgradient) of the original function. Three things are involved together. First, the value a framework takes at a nonsmooth point is not a theorem but a <em>convention</em> (whether $\mathrm{ReLU}'(0)$ is 0, 1, or 0.5 is decided by the implementation). Second, writing mathematically identical expressions differently can change the gradient. Third, when we use idioms that <em>deliberately</em> cut gradients, such as stop-gradient and the straight-through estimator, the very objective being minimized differs from what we wrote. This last item is a favorite spot for silent bugs<sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

## Four Principles Running through Part 2 {#s-2}

While writing the six chapters, the same sentences appeared again and again on different stages. Repetition is a signal not of chance but of a principle, so we write those four down separately as principles.

<strong class="dl-para">Principle 1: create an invariance, and the parameters along that axis start doing a different job.</strong>  Normalization creates scale invariance, and at that moment the <em>magnitude</em> of the weights withdraws from determining the function and moves to determining the <em>step size</em>. That is why decay becomes a learning rate (Misconception 4), the gradient is orthogonal to the weights so that the norm grows monotonically ([Section 8.6.2](../ch08/8-6.md#subsec-8-6-2); relative error between the Pythagorean prediction and the measurement below $10^{-5}$), and the stage of optimization changes to a sphere ([Section 8.5.4](../ch08/8-5.md#subsec-8-5-4)). The same story repeats in the positive homogeneity of [Chapter 6](../ch06/index.md) ([Section 6.3.1](../ch06/6-3.md#subsec-6-3-1)), the weight normalization of [Chapter 8](../ch08/index.md), and the separation of parameter groups in [Chapter 10](../ch10/index.md) ([Section 10.3.5](../ch10/10-3.md#subsec-10-3-5)). <strong>When some symmetry is built into the structure, the parameters in the direction of that symmetry do not lose their meaning but change it.</strong> When designing a new layer, there are two things to ask: “what does this layer make invariant?” and “then which parameters become free?”

<strong class="dl-para">Principle 2: that a mechanism exists and that the mechanism dominates are different claims.</strong>  We wrote this sentence four times in Part&nbsp;2. The observation that batch normalization reduces distribution shift is true, but the claim that it is the cause of the speed was refuted (Misconception 1). The derivation that dropout creates a variance shift behind normalization is exact, but in the measurements the combination of the two was rather slightly better (0.990 versus 0.976). The derivation that Mixup enforces linearity along straight lines is right, but the nonlinear deviation measured on pairs of test samples actually grew as $\alpha$ increased ($0.104\to0.264$). The logic that adaptive gradient clipping handles differences in per-layer scale is correct, but in a network with uniformly shaped layers it had the same number of safe cells as absolute clipping (6/8 versus 6/8). <strong>The existence of a mechanism is shown by derivation; its dominance is shown only by measurement.</strong> Both when reading papers and when writing up one’s own results, the two sentences must be written separately.

<strong class="dl-para">Principle 3: what is held fixed in the measurement changes the conclusion.</strong>  The most dramatic case is in [Chapter 8](../ch08/index.md). The well-known claim that “batch normalization is the first to collapse at small batch sizes” comes from comparisons with <em>epochs</em> fixed; with <em>steps</em> fixed, at batch size 2 batch normalization reaches 0.825 and layer normalization 0.101, completely reversing the order. The same disease repeats in [Chapter 6](../ch06/index.md) (a gating comparison that does not match parameter budgets gives $+18\%$, a matched one $-9\%$), [Chapter 9](../ch09/index.md) (why the word “efficiency” must be used with its axis), and [Chapter 10](../ch10/index.md) (a noise comparison not normalized by natural scales compares things of different orders of magnitude). Written as a procedure: <strong>when reading a comparison, first find what was held fixed, and when designing your own experiment, first declare what you will hold fixed.</strong> If what was held fixed differs, it is a different experiment, not a failure to reproduce.

<strong class="dl-para">Principle 4: the problem of depth is not one but three.</strong>  The single symptom “deep networks do not train” has at least three causes, and Part&nbsp;2 placed each of the three in a different chapter. If the <em>size</em> of the signal is the problem, initialization and scaling are the answer ([Chapter 7](../ch07/index.md); read in unified form through a single Lyapunov exponent, the logarithm of the average factor by which the signal size changes through one layer); if the <em>statistics</em> of the signal drift from layer to layer, normalization is the answer ([Chapter 8](../ch08/index.md)); and if there is no <em>path</em> for the signal to pass through, the identity path is the answer ([Chapter 9](../ch09/index.md)). Lumping the three together tangles the prescriptions. In fact, residual connections alone could not prevent variance accumulation, so scaling was needed separately ([Section 9.2.5](../ch09/9-2.md#subsec-9-2-5)), and normalization alone could not prevent degradation (Misconception 2). <strong>The first step of diagnosis is to separate which of the three axes hurts</strong>, and the experiments that separate them are in [Section 7.6.3](../ch07/7-6.md#subsec-7-6-3), [Section 8.8.3](../ch08/8-8.md#subsec-8-8-3), and [Section 9.1.4](../ch09/9-1.md#subsec-9-1-4), respectively. The experiment for the statistics axis places side by side a version with normalization simply removed and a version with the per-layer variance budget set by hand, to see whether matching the statistics alone wins back the place of normalization.

## Eighteen Self-Check Questions {#s-3}

Six derivations, six diagnoses, and six designs. The derivation questions ask not whether the results were memorized but whether the hand goes all the way through. A diagnosis question is passed not by getting the answer but by writing down, in order, <em>a procedure that narrows the candidate causes</em>. The reference at the end of each question is where the answer is.

### Derivation {#s-4}

<ol class="dl-list">
<li>

Derive the backpropagation of batch normalization completely. Do not leave out that there are three paths, since both the mean and the variance depend on $x$.  ([Section 8.1.2](../ch08/8-1.md#subsec-8-1-2))

</li>
<li>

Derive the constant 2 of He initialization from the fact that a rectifying activation halves the variance, and say where it parts from Xavier.  ([Section 7.2.2](../ch07/7-2.md#subsec-7-2-2), [Section 6.6.1](../ch06/6-6.md#subsec-6-6-1))

</li>
<li>

Show that the effective learning rate of a scale-invariant parameter is $\eta/\|w\|^2$, and derive the monotone growth of the norm from the fact that the gradient is orthogonal to $w$.  ([Section 8.5.3](../ch08/8-5.md#subsec-8-5-3), [Section 8.6.2](../ch08/8-6.md#subsec-8-6-2))

</li>
<li>

Derive the adjoint equation of the neural ODE, $\dot a=-a^{\top}\partial f/\partial x$, and explain why it gives constant-memory backpropagation.  ([Section 9.6.1](../ch09/9-6.md#subsec-9-6-1), [Section 9.6.2](../ch09/9-6.md#subsec-9-6-2))

</li>
<li>

Derive that in linear regression the expected loss of dropout over masks becomes L2 weighted by the second moments of the features, down to the penalty strength $\frac{1-q}{q}$.  ([Section 10.1.2](../ch10/10-1.md#subsec-10-1-2))

</li>
<li>

Find the shrinkage factors of $t$ steps of gradient descent on least squares in singular-value coordinates, and show that they approximate the shrinkage factors of ridge regression at $\lambda\approx1/(\eta t)$.  ([Section 10.7.1](../ch10/10-7.md#subsec-10-7-1))

</li>
</ol>

### Diagnosis {#s-5}

<ol class="dl-list" start="7">
<li>

Accuracy during training is good, yet only the deployed model’s accuracy is low. What should be suspected first, and how is it settled with a determinism check?  ([Section 8.1.6](../ch08/8-1.md#subsec-8-1-6), [Section 8.1.4](../ch08/8-1.md#subsec-8-1-4))

</li>
<li>

The evaluation score of the same model differs depending on how batches are grouped. With what experiment does one separate whether this is a bug or a property?  ([Section 8.7.5](../ch08/8-7.md#subsec-8-7-5), [Section 8.7.4](../ch08/8-7.md#subsec-8-7-4))

</li>
<li>

Adding layers lowered not only the test accuracy but also the <em>training</em> accuracy. What should be measured to separate a gradient problem from degradation?  ([Section 9.1.5](../ch09/9-1.md#subsec-9-1-5), [Section 9.1.4](../ch09/9-1.md#subsec-9-1-4))

</li>
<li>

The weight norm keeps growing as training proceeds. In what cases is it normal and in what cases a disease?  ([Section 8.6.4](../ch08/8-6.md#subsec-8-6-4), [Section 8.6.3](../ch08/8-6.md#subsec-8-6-3))

</li>
<li>

Without warmup training diverges, and with it training works. What are the candidate causes, and in which structure does this dependence disappear?  ([Section 8.4.4](../ch08/8-4.md#subsec-8-4-4), [Section 7.7.5](../ch07/7-7.md#subsec-7-7-5))

</li>
<li>

The gradient measured by finite differences does not match the result of automatic differentiation. How does one separate a precision problem, a nonsmoothness problem, and a bug?  ([Section 5.7.5](../ch05/5-7.md#subsec-5-7-5), [Section 5.7.6](../ch05/5-7.md#subsec-5-7-6))

</li>
</ol>

### Design {#s-6}

For all six questions, first declare what is held fixed and what is measured (Principle 3), and write down the grounds for each choice at each stage.

<ol class="dl-list" start="13">
<li>

A system must run inference with batch size 1 and is updated online. Which normalization should it use, and why? If none, what replaces it?  ([Section 8.3.2](../ch08/8-3.md#subsec-8-3-2), [Section 8.8](../ch08/8-8.md))

</li>
<li>

Design an experiment that compares two activation functions fairly. How are the parameter budget and the tuning budget each controlled?  ([Section 6.5.5](../ch06/6-5.md#subsec-6-5-5), [Section 6.4.5](../ch06/6-4.md#subsec-6-4-5))

</li>
<li>

Design an experiment that measures the <em>effective</em> depth of a trained residual network. How is a plain network used as a control?  ([Section 9.3.2](../ch09/9-3.md#subsec-9-3-2), [Section 9.3.3](../ch09/9-3.md#subsec-9-3-3))

</li>
<li>

Maximize the batch size within a fixed memory budget. In what order are the costs of checkpointing, selective recomputation, and offloading examined?  ([Section 5.6.3](../ch05/5-6.md#subsec-5-6-3), [Section 5.6.6](../ch05/5-6.md#subsec-5-6-6))

</li>
<li>

You want to compare two regularization techniques “at the same strength.” What do you take as a common scale for measuring strength, and how do you justify that choice?  ([Section 10.6.5](../ch10/10-6.md#subsec-10-6-5), [Section 10.8.5](../ch10/10-8.md#subsec-10-8-5))

</li>
<li>

A network of depth 100 must be trained without normalization layers. How do you design the variance budget by hand, and what do you set as the criterion for success?  ([Section 8.8.1](../ch08/8-8.md#subsec-8-8-1), [Section 7.7.3](../ch07/7-7.md#subsec-7-7-3))

</li>
</ol>

## Three Open Problems {#s-7}

We leave three questions that the tools of Part&nbsp;2 can describe but cannot answer. The reference of each item is the place in the text where that gap was honestly marked.

<strong class="dl-para">A unified explanation of why batch normalization works.</strong>  As seen in Misconception 1, the state of affairs is one refuted explanation and two only partly supported ones. The landscape-smoothing explanation has the evidence that the loss rise under enlarged steps differs 30-fold, but the stability of the gradient direction failed to separate the presence and absence of normalization (0.605 versus 0.599). The effective learning rate explanation has the solid mathematics of scale invariance, but that alone does not explain why layer normalization works in a different way. And no explanation answers the quantitative question <em>why exactly this much speed-up</em>. That several mechanisms work at once and the dominant one changes with the conditions is the most honest statement for now, and there is no theory characterizing those conditions<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>.

<strong class="dl-para">How to reconcile short effective path lengths with the expressivity results on depth.</strong>  Path expansion says that a residual network of depth $L$ has $2^L$ paths but that the contributions are concentrated on short paths. In our measurements the mean effective length at depth 24 was 7.83, with 90% within length 11. Deleting one block left the accuracy unmoved from 0.951 at 0.951, and deleting eight still gave 0.940. Is this network, then, in effect an ensemble of shallow networks? Yet theoretical results that depth increases expressivity exponentially exist separately, and in practice increasing depth raises performance. The two facts are not contradictory, but there is no explanation of <em>how they are compatible</em>. There is not even a standard experimental design for separately measuring what short paths do and what long paths do<sup class="dl-fnref"><a href="#fn-7" id="fnref-7">&#42;&#42;</a></sup>.

<strong class="dl-para">A theory predicting the hyperparameter sensitivity of training without normalization.</strong>  In [Chapter 8](../ch08/index.md) we confirmed directly that designing the variance budget by hand lets a deep network train without normalization layers (0.115 for the naive design, whose per-layer activation variance collapses by five orders of magnitude, versus 0.990 for the designed version). But the same experiment also revealed learning rate sensitivity. Looking only at the best accuracy, the difference is small, 0.997 versus 0.985, but <em>the number of learning rate cells with good performance</em> was 8/8 versus 4/8, half. That is, the price of removing normalization is not performance but <strong>width</strong>. There is no theory predicting in advance what determines this width and how much it narrows as a function of depth, width, and activation. The current practice of rederiving scaling constants for every new architecture ([Section 7.7.6](../ch07/7-7.md#subsec-7-7-6)) is the practical face of this gap<sup class="dl-fnref"><a href="#fn-8" id="fnref-8">††</a></sup>.

## Estimation Exercise: Measuring Activation Memory by Hand {#s-8}

In the Part&nbsp;1 closing we counted parameters, FLOPs, and optimizer states. What was put off then is activation memory, and Part&nbsp;2 has given all the tools for counting it. Two significant figures without a calculator are enough, and both exercises lead straight into the budget problems of [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)").

### Exercise 1: The Activation Memory Needed to Survive One Step {#s-9}

<blockquote class="dl-quote">

A Pre-LN transformer with $n_l=24$ layers, width $d=1024$, $d_{\mathrm{ff}}=4d$, $h=16$ heads, context $L=4096$, and batch $B=8$ is trained in FP16. Count how many activations per layer per token must be stored for backpropagation, and estimate the total activation memory in GiB. Compute separately for an implementation that materializes the attention score matrix and one that does not.  ([Section 5.6.5](../ch05/5-6.md#subsec-5-6-5), [Section 13.12](../../../dlbook/ch13/13-12.md "Korean edition (not yet translated)"))

</blockquote>

<strong class="dl-para">Solution.</strong>  What to count are <em>the tensors the backward pass must read again</em>. In the attention block: the normalization input $d$; $Q$, $K$, and $V$, $3d$ together; the softmax output $P$, $h\cdot L$ per token; the weighted-sum result $d$; and the output after projection $d$, for $6d+hL$ (the output after projection, $d$, and the output of the second linear layer below, $d$, pass only through a residual addition, so real implementations sometimes discard them; this count is therefore a slightly generous upper bound). In the FFN block: the normalization input $d$, the first linear output $4d$, the activation output $4d$, and the second linear output $d$, for $10d$. Altogether, per layer per token,

<div class="dl-eq">

$$
16d+hL\ \text{entries}
\quad\longrightarrow\quad
16\times1024+16\times4096=16{,}384+65{,}536=81{,}920\ \text{entries}
$$

</div>

and the single score term is four times all the rest. Multiplying by the 2 bytes of FP16 gives 160KiB per token per layer, 640MiB per layer for one sequence ($L=4096$), 15GiB for 24 layers, and <strong>about 120GiB</strong> for batch 8. It does not fit on one 80GB (about 75GiB) accelerator. In an implementation that does not materialize the score matrix (as we will see again in Misconception 4 of the Part&nbsp;3 closing, this is <em>not an approximation but a rearrangement</em>), the $hL$ term disappears, leaving $16d=16{,}384$ entries per layer per token, that is, 32KiB. That is 128MiB per layer per sequence, 3.0GiB for 24 layers, and <strong>about 24GiB</strong> for batch 8. The formula computed and the result are the same, yet the memory is five times smaller.

Let us now set this beside the numbers of the Part&nbsp;1 closing. The parameters are $12d^2\approx1.26\times10^7$ per layer, $3.0\times10^8$ for 24 layers. FP16 weights take 0.56GiB, FP32 master weights 1.12GiB, and Adam’s two states 2.24GiB, for a standing occupancy of about 3.9GiB. <strong>Activations 24GiB versus states 3.9GiB</strong> — at this scale what dominates memory is not the parameters but the activations, and since activations are proportional to batch and context, they are <em>a quantity we can choose</em>. That is the starting point of the next exercise.

### Exercise 2: What Checkpointing Buys and What It Sells {#s-10}

<blockquote class="dl-quote">

Apply activation checkpointing to the setting above (the implementation that does not materialize the score matrix, activations 24GiB). Compute both the conventional scheme of storing only layer boundaries and recomputing the inside of each layer, and the optimal segment placement of [Section 5.6.2](../ch05/5-6.md#subsec-5-6-2) ($k=\sqrt{n_l}$), and compare the savings and the additional computation. Which one wins, and why?  ([Section 5.6.1](../ch05/5-6.md#subsec-5-6-1), [Section 5.6.2](../ch05/5-6.md#subsec-5-6-2), [Section 5.6.3](../ch05/5-6.md#subsec-5-6-3))

</blockquote>

<strong class="dl-para">Solution.</strong>  <em>Layer level.</em> What is stored is only the layer input $d$, so it is 2KiB per token per layer, 8MiB per layer per sequence, 192MiB for 24 layers, and 1.5GiB for batch 8. Add to this 1.0GiB at batch 8, since the activations $16d$ of a layer stay resident while backpropagation revives that layer. Altogether it is <strong>about 2.5GiB, about 10 times less than 24GiB.</strong> The price is running the forward pass once more, so the computation of one training step is roughly $4/3$ times (taking backpropagation as twice the forward pass, the original $1+2=3$ gets one more forward pass added).

<em>Segment level.</em> Dividing $n_l=24$ into $k$ segments, the storage is $k$ boundaries, and the residents during recomputation are one segment’s worth of $n_l/k$ layers. Since the total is proportional to $k+n_l/k$, it is minimized at $k=\sqrt{24}\approx4.9$, that is, 5 segments, where its value is $2\sqrt{24}\approx9.8$. Putting in numbers, the 5 boundaries are small, 40MiB per sequence, but reviving one segment requires about 5 layers’ worth ($5\times128$MiB $=640$MiB) to be alive at once, so it is 680MiB per sequence and <strong>about 5.3GiB</strong> at batch 8. That is more than twice as bad as the 2.5GiB of the layer level.

<em>Why did it reverse?</em> The $\sqrt{n}$ rule is the optimum under the premise that “the inside of a segment must be revived wholesale.” But a single transformer layer provides <em>16-fold internal compression</em>, reducing $16d$ to $d$ within itself. When the unit of storage becomes this cheap, splitting into finer segments always wins, and the optimal $k$ is pushed not to $\sqrt{n}$ but toward $n$. <strong>Check not the formula but the premises the formula stands on</strong>; that is the answer to this exercise, and putting the unit of storage and the unit of recomputation separately into the cost model of [Section 5.6.1](../ch05/5-6.md#subsec-5-6-1) shows that shift as it is. Practical judgment parts here. After reducing to 2.5GiB, the states of 3.9GiB become dominant again, so the next place to touch is not the activations but the optimizer states (the distributed state partitioning of [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)") is that place). And the $4/3$ times computation bought with the savings is <em>sold back by enlarging the batch</em>: if the batch can be raised fourfold, throughput rises even though the computation per step increases<sup class="dl-fnref"><a href="#fn-9" id="fnref-9">‡‡</a></sup>.

## Connection Map: Where Part 2 Leads {#s-11}

Each of the six chapters of Part&nbsp;2 reopens in some later chapter. The colors indicate the part to which the destination belongs: green is Part&nbsp;6 (generalization and training dynamics), orange is Part&nbsp;7 (the lens of statistical physics), and purple is Part&nbsp;9 (systems).

<div class="dl-center">

<div class="dl-fig"><img src="./img/tikz_part2-closing_01.svg" alt="" loading="lazy"></div>

</div>

Put in sentences, the map says this. The memory ledger counted in [Chapter 5](../ch05/index.md) and the activation storage problem of [Chapter 9](../ch09/index.md) return as real budgets in [Chapter 53](../../../dlbook/ch53/index.md "Korean edition (not yet translated)"); the two estimation exercises above are their trailer. The order–chaos phase transition of [Chapter 7](../ch07/index.md) is rederived in Part&nbsp;7 in the language of mean-field theory, and the effective learning rate of [Chapter 8](../ch08/index.md) meets it in the same place. The order “directions with large singular values are learned first,” seen in the deep linear network experiment of [Chapter 6](../ch06/index.md), reappeared in the early stopping of [Chapter 10](../ch10/index.md) and is formalized in [Chapter 35](../../../dlbook/ch35/index.md "Korean edition (not yet translated)") as the spectrum of the neural tangent kernel. And the last two sections of [Chapter 10](../ch10/index.md) — the valid range of early stopping and the regularization made by trajectories — lead straight into [Chapter 33](../../../dlbook/ch33/index.md "Korean edition (not yet translated)") and [Chapter 34](../../../dlbook/ch34/index.md "Korean edition (not yet translated)") of Part&nbsp;6. The question raised in this part, “why does it generalize even with all regularization switched off?”, was not answered here, and [Chapter 34](../../../dlbook/ch34/index.md "Korean edition (not yet translated)") is where an answer is attempted.

<div class="dl-center">

<hr class="dl-decorule">

</div>

This is the end of Part&nbsp;2. We learned how to make signals flow, obtained the devices that continually adjust that flow and the identity paths that let us actually use depth, and finally measured exactly, one by one, the tools that limit the capacity thus obtained. But what the experiment of the last section left was not an answer but a question: if generalization does not collapse even with all explicit regularization switched off, what creates generalization? Answering this question requires looking not at structures and losses but at <em>the trajectory that training has traveled</em>, and that is the subject of Part&nbsp;6. But before that, there is something to ask first: what on earth do the outputs of the layers, which we have been calling “signals,” represent? Part&nbsp;3, which prepays the regularities of data as structure, and Part&nbsp;4, which measures the representations thus obtained, are the two faces of that question.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See the whole of [Section 8.2](../ch08/8-2.md), in particular [Section 8.2.2](../ch08/8-2.md#subsec-8-2-2) and [Section 8.2.5](../ch08/8-2.md#subsec-8-2-5) for the refuting experiment and [Section 8.2.6](../ch08/8-2.md#subsec-8-2-6) for the confirmation that there is no consensus.

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 9.1.2](../ch09/9-1.md#subsec-9-1-2) (the real motivation) and [Section 9.1.5](../ch09/9-1.md#subsec-9-1-5) (distinguishing the two phenomena); the reproduction is in [Section 9.1.4](../ch09/9-1.md#subsec-9-1-4).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 6.3.6](../ch06/6-3.md#subsec-6-3-6). The large-scale version of the same pitfall is in [Section 17.6.6](../../../dlbook/ch17/17-6.md#subsec-17-6-6 "Korean edition (not yet translated)").

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 8.5.6](../ch08/8-5.md#subsec-8-5-6) (what it really is), [Section 8.5.3](../ch08/8-5.md#subsec-8-5-3) (the effective learning rate), and [Section 8.5.5](../ch08/8-5.md#subsec-8-5-5) for the measurements. For the separation by optimizer, see [Section 10.3.5](../ch10/10-3.md#subsec-10-3-5).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 5.5.6](../ch05/5-5.md#subsec-5-5-6) (the selected branch), [Section 5.5.2](../ch05/5-5.md#subsec-5-5-2) (the convention at the origin), [Section 5.5.3](../ch05/5-5.md#subsec-5-5-3) (same formula, different gradients), and [Section 5.8.7](../ch05/5-8.md#subsec-5-8-7) (missing and excessive gradient detachment).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> See [Section 8.2.6](../ch08/8-2.md#subsec-8-2-6), and [Section 8.2.7](../ch08/8-2.md#subsec-8-2-7) on the phenomenon of refuted explanations persisting in the literature.

</div>
<div class="dl-fn" id="fn-7">

<a class="dl-fn-num" href="#fnref-7">&#42;&#42;</a> [Section 9.3.5](../ch09/9-3.md#subsec-9-3-5) explicitly left this gap open. The path distribution is in [Section 9.3.1](../ch09/9-3.md#subsec-9-3-1) and the deletion experiments in [Section 9.3.3](../ch09/9-3.md#subsec-9-3-3).

</div>
<div class="dl-fn" id="fn-8">

<a class="dl-fn-num" href="#fnref-8">††</a> [Section 8.8.5](../ch08/8-8.md#subsec-8-8-5) distinguished the two claims (peak and width). The hand design is in [Section 8.8.1](../ch08/8-8.md#subsec-8-8-1) and the measurements in [Section 8.8.3](../ch08/8-8.md#subsec-8-8-3).

</div>
<div class="dl-fn" id="fn-9">

<a class="dl-fn-num" href="#fnref-9">‡‡</a> The same scale was measured in actual step time in [Section 5.6.3](../ch05/5-6.md#subsec-5-6-3). And the fact that activations are memory also puts a price on architectural choices: dense connections ([Section 9.4.3](../ch09/9-4.md#subsec-9-4-3)) have good parameter efficiency but blow up activations, while reversible blocks ([Section 9.7.2](../ch09/9-7.md#subsec-9-7-2)) and the adjoint method ([Section 9.6.2](../ch09/9-6.md#subsec-9-6-2)) eliminate activation storage altogether at the price of recomputation and numerical error. All three options sit on the scale of this section.

</div>
</div>

</div>
