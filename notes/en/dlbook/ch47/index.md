---
title: "Chapter 47 Mechanistic Interpretability"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 47</span> Mechanistic Interpretability {#top}

<span class="dl-lettrine">T</span>he previous chapter allocated the prediction among the inputs. An allocation says “where it looked” but not “what it computed.” This chapter goes on to the next question: <em>can the weights be read as an algorithm?</em>

The ambition is large, and so is the risk. <strong>Interpretability research easily produces plausible stories.</strong> Find a pattern inside a network and give it a name, and at that moment it sounds like an explanation, while showing that the story is wrong is hard. So this chapter does not stop at introducing tools; in its last section it sets up <strong>a procedure that makes interpretive claims falsifiable</strong>. It does for interpretation once more what [Section 46.8](../ch46/46-8.md) did for attribution.

This chapter has one advantage that no other chapter has: <strong>there is a task whose circuit can be dissected completely.</strong> Modular addition $(a,b)\mapsto(a+b)\bmod p$ is a problem whose answer is known, and a single Fourier transform lets us look into what the trained model computes ([Section 36.2.2](../ch36/36-2.md#subsec-36-2-2) wrote the same modulus as $m$, but in this chapter $m$ is the representation dimension of [Section 47.2](./47-2.md), so the modulus is $p$). [Section 47.1](./47-1.md) and [Section 47.6](./47-6.md) use that task, and the four sections between them deal with tools for going to larger models.

The order is as follows. We state the circuit hypothesis and carry out an actual dissection on top of it ([Section 47.1](./47-1.md)), deal with the fundamental fact that makes dissection hard, namely that there are more features than neurons ([Section 47.2](./47-2.md)), look at the tool that resolves it ([Section 47.3](./47-3.md)), move from observation to intervention ([Section 47.4](./47-4.md)), examine one of the most widely cited circuits ([Section 47.5](./47-5.md)), and finally set up <strong>the discipline of treating interpretations as hypotheses</strong> ([Section 47.6](./47-6.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[47.1 The Circuit View — Reading Weights as Algorithms](./47-1.md)

<ul>
<li>

[47.1.1 Statement of the Circuit Hypothesis](./47-1.md#subsec-47-1-1)

</li>
<li>

[47.1.2 Operational Definitions of Features and Circuits, and the Conditions for Testability](./47-1.md#subsec-47-1-2)

</li>
<li>

[47.1.3 Successful Cases and Their Scale](./47-1.md#subsec-47-1-3)

</li>
<li>

[47.1.4 Reading a Circuit by Hand in a Small Network](./47-1.md#subsec-47-1-4)

</li>
<li>

[47.1.5 Actually Dissecting the Circuit Learned by a Grokking Model](./47-1.md#subsec-47-1-5)

</li>
<li>

[47.1.6 Successful Cases That Stay with Small Models and Simple Tasks](./47-1.md#subsec-47-1-6)

</li>
<li>

[47.1.7 Being Readable as an Algorithm Is the Researcher’s Interpretation](./47-1.md#subsec-47-1-7)

</li>
</ul>
</li>
<li>

[47.2 Superposition and Polysemantic Neurons](./47-2.md)

<ul>
<li>

[47.2.1 Statement of the Superposition Hypothesis](./47-2.md#subsec-47-2-1)

</li>
<li>

[47.2.2 The Toy Model, and How Sparsity Promotes Superposition](./47-2.md#subsec-47-2-2)

</li>
<li>

[47.2.3 Relation to Johnson–Lindenstrauss](./47-2.md#subsec-47-2-3)

</li>
<li>

[47.2.4 The Optimal Arrangement for Putting 3 Features in 2 Dimensions](./47-2.md#subsec-47-2-4)

</li>
<li>

[47.2.5 Observing the Phase Transition of Superposition by Sweeping the Sparsity](./47-2.md#subsec-47-2-5)

</li>
<li>

[47.2.6 Where It Conflicts with the Key–Value Interpretation](./47-2.md#subsec-47-2-6)

</li>
<li>

[47.2.7 The Danger of Extrapolating Toy-Model Results](./47-2.md#subsec-47-2-7)

</li>
</ul>
</li>
<li>

[47.3 Sparse Autoencoders and Feature Dictionaries](./47-3.md)

<ul>
<li>

[47.3.1 Definition and the Logic of Undoing Superposition](./47-3.md#subsec-47-3-1)

</li>
<li>

[47.3.2 Choosing the Dictionary Size and the Sparsity Coefficient](./47-3.md#subsec-47-3-2)

</li>
<li>

[47.3.3 Evaluation Metrics and the Limits of Each](./47-3.md#subsec-47-3-3)

</li>
<li>

[47.3.4 How the L1 Penalty Produces Sparse Solutions](./47-3.md#subsec-47-3-4)

</li>
<li>

[47.3.5 Training an SAE on a Small Model to Obtain a Feature Dictionary](./47-3.md#subsec-47-3-5)

</li>
<li>

[47.3.6 Good Reconstruction Need Not Be Causal](./47-3.md#subsec-47-3-6)

</li>
<li>

[47.3.7 Feature Splitting, and Why the Number of True Features Is Undefined](./47-3.md#subsec-47-3-7)

</li>
</ul>
</li>
<li>

[47.4 Causal Intervention — Activation Patching and Path Patching](./47-4.md)

<ul>
<li>

[47.4.1 The Definition of Activation Patching and Why It Makes Causal Claims Possible](./47-4.md#subsec-47-4-1)

</li>
<li>

[47.4.2 Path Patching and Mediation Analysis](./47-4.md#subsec-47-4-2)

</li>
<li>

[47.4.3 The Design of the Intervention Determines the Conclusion](./47-4.md#subsec-47-4-3)

</li>
<li>

[47.4.4 Designing an Intervention Experiment on a Simple Circuit](./47-4.md#subsec-47-4-4)

</li>
<li>

[47.4.5 Pinpointing the Circuit by Activation Patching on the Induction-Head Task](./47-4.md#subsec-47-4-5)

</li>
<li>

[47.4.6 Out-of-Distribution Activations Created by Intervention](./47-4.md#subsec-47-4-6)

</li>
<li>

[47.4.7 A Large Intervention Effect Does Not Make It the Circuit’s Function](./47-4.md#subsec-47-4-7)

</li>
</ul>
</li>
<li>

[47.5 Induction Heads and the Mechanism of In-Context Learning](./47-5.md)

<ul>
<li>

[47.5.1 The Definition of Induction Heads and How They Work](./47-5.md#subsec-47-5-1)

</li>
<li>

[47.5.2 Formation during Training and the Co-Emergence of In-Context Learning](./47-5.md#subsec-47-5-2)

</li>
<li>

[47.5.3 Causal Evidence — Does It Collapse under Ablation?](./47-5.md#subsec-47-5-3)

</li>
<li>

[47.5.4 Building an Induction Circuit by Hand in a Two-Layer Attention-Only Model](./47-5.md#subsec-47-5-4)

</li>
<li>

[47.5.5 Observing the Formation Point and the Phase Transition Together](./47-5.md#subsec-47-5-5)

</li>
<li>

[47.5.6 Induction Heads Are Not All of In-Context Learning](./47-5.md#subsec-47-5-6)

</li>
<li>

[47.5.7 Co-Emergence Is Not Evidence of Causation](./47-5.md#subsec-47-5-7)

</li>
</ul>
</li>
<li>

[47.6 How to Make Interpretive Results Falsifiable](./47-6.md)

<ul>
<li>

[47.6.1 Formalizing Interpretive Claims](./47-6.md#subsec-47-6-1)

</li>
<li>

[47.6.2 The Prediction–Verification Loop](./47-6.md#subsec-47-6-2)

</li>
<li>

[47.6.3 Quantitative Metrics — Causal Mediation Effect, Surrogate Loss, and Completeness](./47-6.md#subsec-47-6-3)

</li>
<li>

[47.6.4 Rewriting an Interpretive Claim as a Falsifiable Proposition](./47-6.md#subsec-47-6-4)

</li>
<li>

[47.6.5 Deriving Predictions from an Interpretation and Verifying Them on New Data](./47-6.md#subsec-47-6-5)

</li>
<li>

[47.6.6 Plausible Stories Are Easy to Make](./47-6.md#subsec-47-6-6)

</li>
<li>

[47.6.7 An Interpretation Is a Hypothesis and Must Come with a Verification Procedure](./47-6.md#subsec-47-6-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[activation patching](./47-4.md#idx-8)

</li>
<li>

[circuit hypothesis](./47-1.md#idx-1)

</li>
<li>

[dimensions per feature](./47-2.md#idx-3)

</li>
<li>

[feature dictionary](./47-3.md#idx-6)

</li>
<li>

[feature splitting](./47-3.md#idx-7)

</li>
<li>

[induction circuit](./47-5.md#idx-12)

</li>
<li>

[induction head](./47-5.md#idx-13)

</li>
<li>

[induction score](./47-5.md#idx-14)

</li>
<li>

[mediation analysis](./47-4.md#idx-11)

</li>
<li>

[path ablation](./47-4.md#idx-10)

</li>
<li>

[polysemantic neuron](./47-2.md#idx-4)

</li>
<li>

[recovery rate](./47-4.md#idx-9)

</li>
<li>

[sparse autoencoder](./47-3.md#idx-5)

</li>
<li>

[superposition](./47-2.md#idx-2)

</li>
<li>

[surrogate loss](./47-6.md#idx-15)

</li>
</ul>

</div>
