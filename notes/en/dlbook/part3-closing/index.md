---
title: "Part 3 Closing"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# Part 3 Closing {#top}

Part&nbsp;3 was the story of absorbing the properties of data and the demands of computation into eight structures. We organized the translation of a grid into convolution ([Chapter 11](../ch11/index.md)), the flow of time into recurrence and gates ([Chapter 12](../ch12/index.md)), orderless interaction into attention ([Chapter 13](../ch13/index.md)), the compression of long sequences into state spaces ([Chapter 14](../ch14/index.md)), relations into graph message passing ([Chapter 15](../ch15/index.md)), the coordinates of continuous space into implicit neural representations ([Chapter 16](../ch16/index.md)), an amount of computation that differs from input to input into mixtures of experts and early exiting ([Chapter 17](../ch17/index.md)), and the grammar running through all of them into groups and equivariance ([Chapter 18](../ch18/index.md)). This closing is the settling of accounts before we close the eight chapters, and it has five parts. First, we picked the ten misunderstandings that arise most often in this part and wrote down why they are wrong and where to look again. Second, we explicitly promoted four principles that appeared repeatedly across several chapters. Third, we provide twenty-four self-check questions to confirm that the eight chapters have really been digested. Fourth, we leave six questions that this part could not honestly answer, unresolved as they stand. Fifth, we set three estimation exercises that measure by hand how context length, the number of experts, and equivariance constraints change the cost ledger.

## Ten Misconceptions {#s-1}

From among the warnings of the eight chapters, we picked the ten that one meets again most often in exam answers, practical code, and paper abstracts. The format is the same as in the Part&nbsp;1 closing: we first state the common misunderstanding, say why it is wrong, and then point to the place in the text that answers it.

<strong class="dl-para">Misconception 1: convolution in deep learning is the convolution of signal processing.</strong>  Open an implementation and you find correlation, which does not flip the kernel. The flip is absorbed into the learned kernel, so it does not matter for performance, but carrying over the theorems of signal processing as they are (commutativity, the sign conventions of associativity, the conjugate in the Fourier correspondence) gets signs and directions wrong. On top of this comes the channel axis, so the actual operation is a composite, “spatial correlation $\times$ linear combination of channels,” and the one-dimensional intuition of signal processing alone is only half right<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

<strong class="dl-para">Misconception 2: pooling provides translation invariance.</strong>  What pooling over a small window gives is only a local insensitivity as large as the window, and strided downsampling, the moment it violates the sampling theorem, instead becomes a device that <em>breaks</em> equivariance. The measurement in which the output fluctuates under a one-pixel shift is the evidence. The invariance of the whole pipeline is a property made jointly by the final global pooling and the whole structure, not the achievement of one pooling layer<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>.

<strong class="dl-para">Misconception 3: gating solves vanishing gradients.</strong>  That the Jacobian of the cell state is the forget gate itself ([Section 12.4.1](../ch12/12-4.md#subsec-12-4-1)) is all there is to gating. That is, a gate only turns the decay rate of the gradient into <em>a learnable knob</em>; when the gate closes, vanishing happens just the same. It is not a solution but “the choice of what to forget,” and so in tasks that really need long dependencies, gate initialization (the forget bias) and separate devices still remain problems<sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">Misconception 4: FlashAttention is an approximation of attention.</strong>  It is an exact rearrangement that computes <strong>the same formula to the same values</strong> with tiling and the online softmax (apart from differences due to floating-point reassociation, it agrees even numerically). It is faster not because it reduces computation but because it reduces round trips to slow memory. Remembering it as “fast because approximate” means having learned the distinction between theoretical complexity and wall clock (Principle 2 below) exactly backwards<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>.

<strong class="dl-para">Misconception 5: attention weights show where the model looked.</strong>  Weights are not contributions. The magnitudes of the value vectors multiply in, residual paths bypass, layers and heads compose, and a sink token on which large weights pile up is not attention but the drain of the softmax ([Section 13.9.6](../ch13/13-9.md#subsec-13-9-6)). Intervention experiments, in which the output does not change when the weights are erased or altered, are the standard form of the counterexample, and a paper figure that equates “weight visualization = explanation” is not evidence by itself<sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

<strong class="dl-para">Misconception 6: the selection of Mamba is the same thing as attention.</strong>  The “selection” of selective SSMs is gating that adjusts the pass rate of the state depending on the input, not attention, which computes pairwise similarities and looks up the whole past by content. The bottleneck of a fixed-size state ([Section 14.7.2](../ch14/14-7.md#subsec-14-7-2)) does not disappear even with selection, and measurements on recall tasks reveal the difference between the two machines. The sentence “both are input-dependent weights” is true, but identifying the two machines through that sentence loses the difference in capacity<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>.

<strong class="dl-para">Misconception 7: the experts of an MoE have interpretable expertise.</strong>  What the router learns is a token-level statistical division of labor that trades off load and loss, not topical expertise that people can read. Experts split by punctuation, position, and surface statistics are common. The narrative “expert number 7 is the chemistry expert” is the trap of post hoc interpretation (the same disease as Misconception 5)<sup class="dl-fnref"><a href="#fn-7" id="fnref-7">&#42;&#42;</a></sup>.

<strong class="dl-para">Misconception 8: sparse activation means fast inference.</strong>  The FLOPs ledger and the wall-clock ledger are different ledgers. Splitting the same total computation into fine pieces lets the overhead of small matrix multiplications and cache behavior widen the wall clock several-fold, and in a distributed setting all-to-all communication enters as a new cost term. In our measurement the same FLOPs swung more than 3-fold in wall clock. There is no bridge from the sentence “few active parameters” to “fast”; speed claims are verified only by the wall clock on your own hardware<sup class="dl-fnref"><a href="#fn-8" id="fnref-8">††</a></sup>.

<strong class="dl-para">Misconception 9: an invariant model is a safer choice than an equivariant one.</strong>  Invariantization is an irreversible operation that erases the position and orientation information within an orbit, and if it comes too early, later layers cannot recover it. In segmentation the mask must shift along, and in pose estimation the rotation itself is the output, so a network that keeps only invariant features cannot, by definition, solve those tasks. The safe default is “equivariant layers, invariant readout,” and the first thing to ask is the output representation $\Gamma$ of the task<sup class="dl-fnref"><a href="#fn-9" id="fnref-9">‡‡</a></sup>.

<strong class="dl-para">Misconception 10: equivariant structure is always better than general models.</strong>  The gain of equivariance is conditional on the amount of data and the exactness of the symmetry. With enough data, unconstrained models learn the symmetry from the data and catch up; for small finite groups, full augmentation buys the same knowledge cheaply and ties from the start (the measurement of [Section 18.4.5](../ch18/18-4.md#subsec-18-4-5)); and in tasks where the symmetry holds only approximately (photos with a direction of gravity), exact equivariance becomes a shackle that rules out the true function. That the value of structure is always conditional on the properties of the data is the conclusion of all of Part&nbsp;3<sup class="dl-fnref"><a href="#fn-10" id="fnref-10">10</a></sup>.

## Four Principles Running through Part 3 {#s-2}

While we wrote the eight chapters, the same sentences appeared again and again on different stages. Repetition signals not a coincidence but a principle, so we explicitly promote four of them.

<strong class="dl-para">Principle 1: representability and learnability are different.</strong>  Starting from universal approximation ([Section 1.7.6](../ch01/1-7.md#subsec-1-7-6)), we met this twice more, in the theorem that attention can represent convolution ([Section 11.8.5](../ch11/11-8.md#subsec-11-8-5)) and in the universality of DeepSets ([Section 18.3.7](../ch18/18-3.md#subsec-18-3-7)). All three are existence statements, not statements that gradient learning reaches what exists. By now you should have the reflex for reading a paper’s “our architecture can represent X”: is it a proof of existence or a proof of reachability? How large are the required width and precision?

<strong class="dl-para">Principle 2: theoretical complexity is only a proxy for speed.</strong>  The wall clock of depthwise separable convolution ([Section 11.5.5](../ch11/11-5.md#subsec-11-5-5)), the subquadratic alternatives to attention ([Section 13.7.8](../ch13/13-7.md#subsec-13-7-8)), the $O(\log L)$ depth of the scan ([Section 14.5.7](../ch14/14-5.md#subsec-14-5-7)), the sparse computation of MoE ([Section 17.6.7](../ch17/17-6.md#subsec-17-6-7)): in all four appearances the conclusion was the same. Asymptotic notation erases constants, memory movement, and parallelism, and what it erases sets the wall clock on real hardware. The final court of appeal for speed claims is always measurement on your own hardware, and this principle takes center stage in Part&nbsp;9, which deals with systems.

<strong class="dl-para">Principle 3: the value of an inductive bias is a function of the amount of data.</strong>  This is the curve first drawn with convolution versus ViT ([Section 11.8.6](../ch11/11-8.md#subsec-11-8-6)) and drawn again for equivariance in general ([Section 18.6.6](../ch18/18-6.md#subsec-18-6-6)). Structure is knowledge prepaid before data can buy it, so the smaller the balance, the more prepaying pays, and the larger the balance, the smaller the gap. To be accurate, one must also take in the footnote that the measurements of [Chapter 18](../ch18/index.md) attached: when the symmetry is a small finite group, augmentation buys the same knowledge cheaply, and if the prepaid knowledge is inaccurate (an approximate symmetry), prepaying is actually a loss. This curve is the bridge to the scaling laws of Part&nbsp;6.

<strong class="dl-para">Principle 4: choosing a structure is choosing what to discard.</strong>  Strides discard position ([Section 11.3.5](../ch11/11-3.md#subsec-11-3-5)), graph bottlenecks discard distant interactions ([Section 15.4](../ch15/15-4.md)), and distance invariants discard chirality ([Section 18.7.6](../ch18/18-7.md#subsec-18-7-6)). It is the “normalization discards information” of [Section 8.3.5](../ch08/8-3.md#subsec-8-3-5) extended to structure in general. Discarding itself is the essence of design; the sin is not knowing what you discarded. The inspection procedure was the same on all three stages: construct one pair of inputs that your structure cannot distinguish, and ask whether the task requires distinguishing that pair.

## Twenty-Four Self-Check Questions {#s-3}

There are ten derivation, six computation, four diagnosis, and four design questions. The derivation questions ask not whether you have memorized the results but whether your hand can go all the way. The reference at the end of each question is where its answer is.

### Derivation {#s-4}

<ol class="dl-list">
<li>

Derive the recursive formula for the theoretical receptive field, given the per-layer kernel sizes $k_l$ and strides $s_l$.  ([Section 11.2.1](../ch11/11-2.md#subsec-11-2-1))

</li>
<li>

Prove from $\Gamma_k(t)^{\top}\Gamma_k(s)=\Gamma_k(s-t)$ that the query–key dot product in RoPE is a function of relative position alone.  ([Section 13.4.3](../ch13/13-4.md#subsec-13-4-3), [Section 18.5.2](../ch18/18-5.md#subsec-18-5-2))

</li>
<li>

Derive that replacing the softmax with kernel features turns attention into an $O(L)$ recursion by associativity.  ([Section 13.7.2](../ch13/13-7.md#subsec-13-7-2))

</li>
<li>

Show by calculation that the Jacobian $\partial c_t/\partial c_{t-1}$ of the LSTM cell state is the forget gate.  ([Section 12.4.1](../ch12/12-4.md#subsec-12-4-1))

</li>
<li>

Prove by induction that the distinguishing power of message passing neural networks cannot exceed 1-WL color refinement.  ([Section 15.3.2](../ch15/15-3.md#subsec-15-3-2))

</li>
<li>

Carry the derivation of the GCN propagation rule through from the first-order truncation of the Chebyshev expansion and the renormalization trick.  ([Section 15.5.3](../ch15/15-5.md#subsec-15-5-3))

</li>
<li>

Derive the zero-order-hold discretization $\bar A=e^{A\Delta}$, $\bar B=A^{-1}(e^{A\Delta}-I)B$ of the continuous SSM $\dot x=Ax+Bu$ (the notation of [Chapter 14](../ch14/index.md)).  ([Section 14.1.2](../ch14/14-1.md#subsec-14-1-2))

</li>
<li>

Define the associative binary operation of a linear recursion, and derive why the Blelloch scan gives depth $O(\log L)$.  ([Section 14.5.2](../ch14/14-5.md#subsec-14-5-2))

</li>
<li>

Prove, as a necessary and sufficient condition, that the permutation-equivariant linear layers are exactly $\alpha I+\beta\mathbf{1}\mathbf{1}^{\top}$.  ([Section 18.3.2](../ch18/18-3.md#subsec-18-3-2))

</li>
<li>

Derive the transmittance term $T_i=\prod_{j<i}(1-\alpha_j)$ in volume rendering, and state its probabilistic meaning.  ([Section 16.5.2](../ch16/16-5.md#subsec-16-5-2))

</li>
</ol>

### Computation {#s-5}

<ol class="dl-list" start="11">
<li>

Count the parameters of a transformer with $n_l=24$ layers, width $d=1024$, and $d_{\mathrm{ff}}=4d$, to two significant figures.  ([Section 13.12](../ch13/13-12.md))

</li>
<li>

For the same model at context $L=4096$, compute the forward FLOPs per token, split into the linear term and the quadratic term.  ([Section 13.12](../ch13/13-12.md))

</li>
<li>

Compute the KV cache size of the same model in FP16. How many GB is it with a batch of 8?  ([Section 13.12](../ch13/13-12.md))

</li>
<li>

For a transposed convolution with kernel 4 and stride 2, count the contributions to each output pixel and predict the checkerboard period.  ([Section 11.6.3](../ch11/11-6.md#subsec-11-6-3))

</li>
<li>

Compute the all-to-all communication volume of dispatch$+$combine in an MoE layer with $T$ tokens, width $d$, and $D$ devices.  ([Section 17.6.1](../ch17/17-6.md#subsec-17-6-1))

</li>
<li>

Count the degrees of freedom of an $SO(2)$ steerable layer whose input and output each have one channel for each of $k=0,1$ and whose filters are truncated at $|k|\leq2$.  ([Section 18.6.4](../ch18/18-6.md#subsec-18-6-4))

</li>
</ol>

### Diagnosis {#s-6}

To pass, you must write down, in order, the checking procedure that narrows down the candidate causes of each symptom.

<ol class="dl-list" start="17">
<li>

The validation loss of a language model is abnormally low, and the generation quality is terrible. What do you suspect first, and how do you confirm it?  ([Section 13.5.4](../ch13/13-5.md#subsec-13-5-4))

</li>
<li>

In MoE training the loss plateaus and the throughput is erratic. What do you look at in the routing statistics to diagnose collapse?  ([Section 17.2](../ch17/17-2.md))

</li>
<li>

Stacking a graph network deeper lowered its performance. With what experiment do you tell oversmoothing from over-squashing (and for which of the two are residual connections a remedy)?  ([Section 15.4](../ch15/15-4.md))

</li>
<li>

SIREN diverges early in training or learns nothing. Which condition of the initialization do you check, and how?  ([Section 16.4.5](../ch16/16-4.md#subsec-16-4-5), [Section 16.4.6](../ch16/16-4.md#subsec-16-4-6))

</li>
</ol>

### Design {#s-7}

For all four questions, apply the recipe of [Section 18.8.2](../ch18/18-8.md#subsec-18-8-2) (state the symmetry group $\to$ equivariant layers $\to$ invariant readout $\to$ cost review), and write down the grounds for the choice at each step.

<ol class="dl-list" start="21">
<li>

Predicting molecular properties: atoms have no order, and the coordinates are subject to rotation and translation. How does the design differ when the output is a scalar (energy) and when it is a vector (forces)?  ([Section 18.7](../ch18/18-7.md))

</li>
<li>

Classifying a multivariate time series from ten sensors: start by judging which of time shift and sensor permutation is a symmetry of the task and which is a symmetry of the data.  ([Section 18.1.6](../ch18/18-1.md#subsec-18-1-6))

</li>
<li>

Segmenting omnidirectional (panoramic) images: what breaks if planar grid convolution is used as is? What is the symmetry group of the sphere, and where does the cost grow?  ([Section 18.6.2](../ch18/18-6.md#subsec-18-6-2))

</li>
<li>

Tabular data (rows are samples, columns are features): design a layer that must be equivariant to row permutations and to column permutations. How do the two degrees of freedom of [Section 18.3.2](../ch18/18-3.md#subsec-18-3-2) extend?  ([Section 18.3](../ch18/18-3.md))

</li>
</ol>

## Six Open Problems {#s-8}

We leave six questions that the tools of Part&nbsp;3 can describe but cannot answer. The reference in each item is the place in the text where that gap was honestly marked.

<strong class="dl-para">The relation between theoretical expressivity and actual performance.</strong>  The 1-WL upper bound ([Section 15.3.2](../ch15/15-3.md#subsec-15-3-2)) and theorems of the universal-approximation kind rank architectures, but that ranking often disagrees with the ranking by benchmark performance. No theory separates in advance the cases in which an architecture loses for lack of expressivity from those in which it has expressivity to spare yet loses on optimization and generalization, and so the paper phrase “a more expressive architecture” is not yet a prediction of performance.

<strong class="dl-para">A theory that predicts the extrapolation of positional encodings in advance.</strong>  Extrapolation performance beyond the training length diverges dramatically depending on the encoding scheme ([Section 13.4.6](../ch13/13-4.md#subsec-13-4-6)), but which properties determine extrapolation we know only from measurement after the fact. There is no criterion that can judge, without training, whether each newly proposed encoding will extrapolate, and there are counterexamples showing that the property of being relative alone is not enough.

<strong class="dl-para">Principles for exploiting structure in heterogeneous graphs.</strong>  In graphs with several types of nodes and edges (knowledge graphs are the typical case, [Section 15.7](../ch15/15-7.md)), when and how it is right to use type information has a wide design space but no principle. Per-type parameters invite overfitting and data sparsity, and sharing discards type information. We do not know what quantity governs this trade-off.

<strong class="dl-para">Is the attention sink a necessity of the softmax?</strong>  The observation that the constraint that the weights sum to 1 creates drain tokens ([Section 13.9.6](../ch13/13-9.md#subsec-13-9-6)) is robust, but there is no conclusion on whether the sink is a pathology to remove or a buffer to exploit, or on whether it disappears when the softmax is changed. The measurement that performance collapses when the sink tokens are deleted in streaming inference makes the problem more interesting.

<strong class="dl-para">The recall capacity of a fixed-size state: the gap between the bound and measurements.</strong>  Information theory says that the state size limits the number of associative pairs that can be recalled ([Section 14.7.2](../ch14/14-7.md#subsec-14-7-2)), but how close actually trained SSMs come to that upper bound, and, if they do not, what stops them (optimization or parameterization), is open. How many attention layers a hybrid architecture should have, and where to put them, is the practical version of the same question.

<strong class="dl-para">Can the framework of geometric deep learning predict new architectures?</strong>  The map of the five geometric principles ([Section 18.8](../ch18/18-8.md)) organizes existing architectures beautifully, but new architectures <em>deduced</em> from this framework that went on to succeed are rare ([Section 18.8.5](../ch18/18-8.md#subsec-18-8-5)). Whether the unified view can go beyond retrospective organization and become a predictive theory, or stays a museum taxonomy of successful architectures, is the big question left in this field.

## Estimation Exercises: Measuring Costs by Hand {#s-9}

We extend the habit begun in the Part&nbsp;1 closing to the structures of Part&nbsp;3. Two significant figures without a calculator are enough, and all three return as real budget problems in [Chapter 53](../ch53/index.md).

### Exercise 1: Quadrupling the Context Length {#s-10}

<blockquote class="dl-quote">

A transformer with $n_l=24$ layers, width $d=1024$, $d_{\mathrm{ff}}=4d$, and 16 heads runs at context $L=4096$. If $L$ is quadrupled to $16384$, by what factor do the training FLOPs per sequence, the attention activation memory, and the inference KV cache each grow?  ([Section 13.12](../ch13/13-12.md))

</blockquote>

<strong class="dl-para">Solution.</strong>  The multiply–add pairs of the forward pass per token are $4d^2+8d^2=12d^2$ per layer for the linear part (projections and FFN) and $2Ld$ per layer for the score and value part of attention. At $d=1024$ the per-layer linear term $12d^2\approx1.26\times10^7$ does not depend on $L$, and the quadratic term $2Ld$ is $8.4\times10^6$ at $L=4096$ and $3.4\times10^7$ at $L=16384$. The cost per token goes $2.1\times10^7\to4.6\times10^7$, about $2.2$ times, and per sequence, multiplied by the 4 times as many tokens, it is about $\mathbf{8.8}$&nbsp;<strong>times</strong> (between the 4 times of an all-linear model and the 16 times of an all-quadratic one). The attention activation depends on the implementation. If the score matrix is materialized, it is $L^2$ per layer and head, so <strong>16 times</strong> (in FP16, $16\times L^2\times2$ bytes per layer, which at $L=16384$ is 8.6&nbsp;GB per layer, practically impossible); with FlashAttention it is $O(L)$, so only 4 times. As Misconception 4 said, this is the gain of a rearrangement, not of an approximation. The KV cache is $2\,n_l\,L\,d$ components at 2 bytes each in FP16, $2\times24\times16384\times1024\times2\approx1.6$&nbsp;GB per sequence at $L=16384$, exactly <strong>4 times</strong>. That the three quantities grow by different factors is the answer to this exercise.

### Exercise 2: A Dense Model and an MoE with the Same Active Parameters {#s-11}

<blockquote class="dl-quote">

Replace the FFN of the model above with an MoE of $E=64$ experts with $k=2$ active (each expert is the size of the original FFN, and two experts are computed per token). With the active parameters roughly maintained, how do the total parameter memory (FP16) and the all-to-all communication volume per token change?  ([Section 17.1.2](../ch17/17-1.md#subsec-17-1-2), [Section 17.6.1](../ch17/17-6.md#subsec-17-6-1))

</blockquote>

<strong class="dl-para">Solution.</strong>  The parameters of the dense model are $n_l$ times the per-layer linear $12d^2$, about $3.0\times10^8$, or $0.6$&nbsp;GB in FP16. In the MoE version the FFN part ($8d^2\times n_l\approx2.0\times10^8$) swells $E=64$-fold to $1.3\times10^{10}$; adding the attention part, $1.0\times10^8$, gives a total of $1.3\times10^{10}$, about <strong>26&nbsp;GB</strong> in FP16. The active parameters, with $k=2$ experts per token, are at the level of $5.0\times10^8$, more than the dense model’s by only one $8d^2$, yet the total memory jumped $40$-fold. These two numbers are what the separation of “active” and “total” ([Section 17.1.2](../ch17/17-1.md#subsec-17-1-2)) means on the bill. As for communication, when the experts are distributed over $D$ devices, dispatch$+$combine per token makes two round trips of the hidden vector, that is, $4d$ components $\times$ $(D-1)/D$. In FP16 with $d=1024$ that is about $8$&nbsp;KB per token, and with a batch of $65536$ tokens, $0.5$&nbsp;GB per layer crosses the network at every step. This term, absent from the FLOPs ledger, is the substance of Misconception 8.

### Exercise 3: The Parameters That Equivariance Constraints Cut {#s-12}

<blockquote class="dl-quote">

Compare the learnable parameters of a convolution layer with a $3\times3$ kernel and 64 input and output channels with those of a $C_4$ group convolution layer that produces the same effective features (4 orientations $\times$ 64 channels). Is it the same kind of reduction as the $n^2\to2$ of permutation-equivariant linear layers?  ([Section 18.3.2](../ch18/18-3.md#subsec-18-3-2), [Section 18.4.2](../ch18/18-4.md#subsec-18-4-2))

</blockquote>

<strong class="dl-para">Solution.</strong>  If an ordinary convolution makes the $4\times64=256$ orientation channels with independent filters, it has $256\times64\times9\approx1.5\times10^5$ parameters. A $C_4$ group convolution uses one base filter <em>rotated and copied</em> into four orientations, so what is learned is $64\times64\times9\approx3.7\times10^4$, smaller by exactly a factor of $|G|=4$. The larger the group, the larger the saving: one-eighth for $D_4$, and the $n^2\to2$ of the permutation group ([Section 18.3.2](../ch18/18-3.md#subsec-18-3-2)) is the extreme of the same principle (one parameter per orbit). It is not free. An orientation axis is attached to the feature maps, so activation memory and computation grow $|G|$-fold, and the equivariance constraint is also a trade that “turns parameters into computation.” This exercise shows, in a single layer, even this: fewer parameters raise sample efficiency (Principle 3), while the wall clock can actually become more expensive (Principle 2).

<div class="dl-center">

<hr class="dl-decorule">

</div>

This is the end of Part&nbsp;3. We learned how to prepay the regularities of data as structure, and the price tag of doing so. But what structure provides is a vessel, not its contents. What are the representations actually learned inside that vessel, what is a good representation, and how do we measure it? Part&nbsp;4 is representation learning, a dangerous field in which the measuring tool can end up creating the conclusion.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> See [Section 11.1.1](../ch11/11-1.md#subsec-11-1-1).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> See [Section 11.3.6](../ch11/11-3.md#subsec-11-3-6), and the measurements in [Section 11.7](../ch11/11-7.md).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> See [Section 12.4.6](../ch12/12-4.md#subsec-12-4-6).

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> See [Section 13.7.7](../ch13/13-7.md#subsec-13-7-7).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> See [Section 13.11.3](../ch13/13-11.md#subsec-13-11-3).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> See [Section 14.4.7](../ch14/14-4.md#subsec-14-4-7).

</div>
<div class="dl-fn" id="fn-7">

<a class="dl-fn-num" href="#fnref-7">&#42;&#42;</a> See [Section 17.1.6](../ch17/17-1.md#subsec-17-1-6).

</div>
<div class="dl-fn" id="fn-8">

<a class="dl-fn-num" href="#fnref-8">††</a> See [Section 17.6.6](../ch17/17-6.md#subsec-17-6-6); the measurement is in [Section 17.6.5](../ch17/17-6.md#subsec-17-6-5).

</div>
<div class="dl-fn" id="fn-9">

<a class="dl-fn-num" href="#fnref-9">‡‡</a> See [Section 18.2.3](../ch18/18-2.md#subsec-18-2-3); the design principle is in [Section 18.2.2](../ch18/18-2.md#subsec-18-2-2).

</div>
<div class="dl-fn" id="fn-10">

<a class="dl-fn-num" href="#fnref-10">10</a> See [Section 18.6.6](../ch18/18-6.md#subsec-18-6-6).

</div>
</div>

</div>
