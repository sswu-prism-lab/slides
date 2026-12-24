---
title: "Chapter 31 Flow Matching and Rectified Flow"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 31</span> Flow Matching and Rectified Flow {#top}

<span class="dl-lettrine">C</span>ontinuous normalizing flows were beautiful but slow. To learn the vector field $f_\theta(x,t)$, one had to solve an ODE and estimate a log-determinant at every step ([Section 27.4](../ch27/27-4.md)). The diffusion of [Chapter 29](../ch29/index.md) was fast but roundabout: instead of specifying the vector field directly, it defined it indirectly through a noise schedule and a score, and in exchange came devices such as the SNR, the parameterization, and the loss weighting.

This chapter takes only the good parts of both routes: <strong>learn the vector field directly, but never solve an ODE.</strong>

The idea takes two steps. First, <em>we choose</em> a probability path $p_t$ from noise to data. Second, we regress onto the vector field $u_t$ that produces that path. The problem is that $u_t$ cannot be computed ([Section 31.1.5](./31-1.md#subsec-31-1-5)), but the theorem of [Section 31.2](./31-2.md) removes that difficulty: <strong>regression onto an incomputable target and regression onto a computable target give the same gradient.</strong> This one sentence is the heart of this chapter.

Then what remains? The choice of path. Choosing straight paths makes the trajectories straight, and straight trajectories are integrated in few steps ([Section 31.3](./31-3.md)). Pairing noise and data by optimal transport makes them straighter still ([Section 31.4](./31-4.md)). And the last section shows that diffusion is one instance of this framework: <strong>all of Chapters&nbsp;[29](../ch29/index.md)–[30](../ch30/index.md) was a particular choice of path</strong> ([Section 31.5](./31-5.md)).

In [Section 27.5.6](../ch27/27-5.md#subsec-27-5-6) we announced that “[Chapter 31](#top) revives flows,” and in [Section 28.5.8](../ch28/28-5.md#subsec-28-5-8) we said that “optimal transport turns from a distance into a design principle.” This chapter makes good on both promises.

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[31.1 Probability Paths and Vector Fields](./31-1.md)

<ul>
<li>

[31.1.1 What Is Chosen and What Is Learned](./31-1.md#subsec-31-1-1)

</li>
<li>

[31.1.2 The Continuity Equation](./31-1.md#subsec-31-1-2)

</li>
<li>

[31.1.3 What It Fixes in Chapter&nbsp;27](./31-1.md#subsec-31-1-3)

</li>
<li>

[31.1.4 Computing the Path Between Two Gaussians](./31-1.md#subsec-31-1-4)

</li>
<li>

[31.1.5 The Marginal Vector Field Cannot Be Computed](./31-1.md#subsec-31-1-5)

</li>
</ul>
</li>
<li>

[31.2 Conditional Flow Matching](./31-2.md)

<ul>
<li>

[31.2.1 The Key Theorem](./31-2.md#subsec-31-2-1)

</li>
<li>

[31.2.2 Choosing the Conditional Path](./31-2.md#subsec-31-2-2)

</li>
<li>

[31.2.3 Diffusion Is a Special Case of a Particular Path](./31-2.md#subsec-31-2-3)

</li>
<li>

[31.2.4 The Vector Field of the Linear Path](./31-2.md#subsec-31-2-4)

</li>
<li>

[31.2.5 Implementing Simple Flow Matching](./31-2.md#subsec-31-2-5)

</li>
<li>

[31.2.6 Equal Gradients Are Not Equal Values](./31-2.md#subsec-31-2-6)

</li>
</ul>
</li>
<li>

[31.3 Rectified Flow and Trajectory Straightening](./31-3.md)

<ul>
<li>

[31.3.1 Reflow](./31-3.md#subsec-31-3-1)

</li>
<li>

[31.3.2 If It Is Straight, One Step Is Enough](./31-3.md#subsec-31-3-2)

</li>
<li>

[31.3.3 The Transport Cost Does Not Increase](./31-3.md#subsec-31-3-3)

</li>
<li>

[31.3.4 Computing the Straightness Measure](./31-3.md#subsec-31-3-4)

</li>
<li>

[31.3.5 The Gains and Costs of Reflow](./31-3.md#subsec-31-3-5)

</li>
<li>

[31.3.6 Reflow Changes the Distribution](./31-3.md#subsec-31-3-6)

</li>
<li>

[31.3.7 Straightness and Quality Do Not Always Go Together](./31-3.md#subsec-31-3-7)

</li>
</ul>
</li>
<li>

[31.4 Optimal Transport and Minibatch OT-CFM](./31-4.md)

<ul>
<li>

[31.4.1 Pairing Within the Batch](./31-4.md#subsec-31-4-1)

</li>
<li>

[31.4.2 Why It Becomes Straighter](./31-4.md#subsec-31-4-2)

</li>
<li>

[31.4.3 The Bias of Minibatch OT](./31-4.md#subsec-31-4-3)

</li>
<li>

[31.4.4 Computing a Four-Point Minibatch](./31-4.md#subsec-31-4-4)

</li>
<li>

[31.4.5 The Effect of Batch Size](./31-4.md#subsec-31-4-5)

</li>
<li>

[31.4.6 The Cost Is Cubic in the Batch Size](./31-4.md#subsec-31-4-6)

</li>
<li>

[31.4.7 Minibatch OT Is Not Global OT](./31-4.md#subsec-31-4-7)

</li>
</ul>
</li>
<li>

[31.5 A Unified View of Flow Matching, Diffusion, and Normalizing Flows](./31-5.md)

<ul>
<li>

[31.5.1 The Three Families in One Table](./31-5.md#subsec-31-5-1)

</li>
<li>

[31.5.2 Converting Between the Two Parameterizations](./31-5.md#subsec-31-5-2)

</li>
<li>

[31.5.3 Only Three Things Actually Differ](./31-5.md#subsec-31-5-3)

</li>
<li>

[31.5.4 Deriving the Conversion Formula](./31-5.md#subsec-31-5-4)

</li>
<li>

[31.5.5 A Controlled Comparison](./31-5.md#subsec-31-5-5)

</li>
<li>

[31.5.6 Most Comparisons Are Differences in Recipe](./31-5.md#subsec-31-5-6)

</li>
<li>

[31.5.7 The Unified View Does Not Settle the Choice](./31-5.md#subsec-31-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[conditional flow matching](./31-2.md#idx-4)

</li>
<li>

[continuity equation](./31-1.md#idx-3)

</li>
<li>

[flow matching](./31-1.md#idx-2)

</li>
<li>

[probability path](./31-1.md#idx-1)

</li>
</ul>

</div>
