---
title: "Chapter 11 Convolution"
pdf: false
---

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md)

</div>

# <span class="dl-chnum">Chapter 11</span> Convolution {#top}

<span class="dl-lettrine">C</span>hoosing an architecture means believing something before seeing the data, and each chapter of Part&nbsp;3 deals with what one architecture believes, by what computation that belief is implemented, and <em>where that belief goes wrong</em>. The first architecture is convolution. The prior knowledge that convolution asserts can be written in one sentence. <strong>The same feature is useful anywhere.</strong> An edge detector that is useful in the upper-left corner is also useful in the lower right. The first half of this chapter translates this belief into three mathematical properties, locality, weight sharing, and translation equivariance, and the second half examines exactly how far this belief holds<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>.

Before we start, let us settle one term. In this book the word <em>kernel</em> is already reserved for two meanings. One is the kernel function $\kappa(x,x')$ of kernel methods, and the other is the convolution kernel of this chapter, that is, the learned filter<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>. In this chapter, kernel refers to the latter without exception.

<div class="dl-footnotes">
<div class="dl-tail-title">Notes</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> This chapter presupposes [Appendix A](../../../dlbook/apx-a/index.md "Korean edition (not yet translated)") (linear algebra) and [Appendix D](../../../dlbook/apx-d/index.md "Korean edition (not yet translated)") (differentiation), and frequently draws on the VJP of [Section 5.3.2](../ch05/5-3.md#subsec-5-3-2) and the discussion of inductive bias in [Section 1.4](../ch01/1-4.md).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> The $\ker(A)$ of linear algebra is not called a kernel in this book; it is fixed as the null space ([Appendix I](../../../dlbook/apx-i/index.md "Korean edition (not yet translated)")). This chapter is the only place where the kernel function $\kappa$ and the convolution kernel appear together, so the distinction is made here once and for all. The kernel of [Chapter 35](../../../dlbook/ch35/index.md "Korean edition (not yet translated)") (NTK) belongs to the lineage of the kernel function $\kappa$ and has nothing to do with the convolution kernel.

</div>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[11.1 Locality, Weight Sharing, and Translation Equivariance](./11-1.md)

<ul>
<li>

[11.1.1 The Definition of Discrete Convolution and the Fact That It Is Cross-Correlation](./11-1.md#subsec-11-1-1)

</li>
<li>

[11.1.2 A Proof of Translation Equivariance](./11-1.md#subsec-11-1-2)

</li>
<li>

[11.1.3 The Toeplitz Structure Created by Weight Sharing and Sparse Connectivity](./11-1.md#subsec-11-1-3)

</li>
<li>

[11.1.4 Writing One-Dimensional Convolution as a Matrix and Counting Degrees of Freedom](./11-1.md#subsec-11-1-4)

</li>
<li>

[11.1.5 Comparing Sample Efficiency at the Same Parameter Budget](./11-1.md#subsec-11-1-5)

</li>
<li>

[11.1.6 Where Padding and Boundary Handling Break Equivariance](./11-1.md#subsec-11-1-6)

</li>
<li>

[11.1.7 Data on Which the Weight-Sharing Assumption Fails, and the Alternatives](./11-1.md#subsec-11-1-7)

</li>
</ul>
</li>
<li>

[11.2 The Growth of the Receptive Field and Dilated Convolution](./11-2.md)

<ul>
<li>

[11.2.1 The Recursive Formula for the Theoretical Receptive Field](./11-2.md#subsec-11-2-1)

</li>
<li>

[11.2.2 Dilated Convolution and Exponential Growth in Depth](./11-2.md#subsec-11-2-2)

</li>
<li>

[11.2.3 The Gaussian Shape of the Effective Receptive Field](./11-2.md#subsec-11-2-3)

</li>
<li>

[11.2.4 Computing the Theoretical Receptive Field and Estimating the Effective Receptive Field](./11-2.md#subsec-11-2-4)

</li>
<li>

[11.2.5 Measuring the Effective Receptive Field with Input Gradients](./11-2.md#subsec-11-2-5)

</li>
<li>

[11.2.6 Gridding Artifacts and the Practice of Making Dilation Rates Coprime](./11-2.md#subsec-11-2-6)

</li>
<li>

[11.2.7 The Size of the Receptive Field and the Actual Use of Information](./11-2.md#subsec-11-2-7)

</li>
</ul>
</li>
<li>

[11.3 What Stride, Pooling, and Downsampling Discard](./11-3.md)

<ul>
<li>

[11.3.1 The Sampling Theorem and the Conditions under Which Aliasing Occurs](./11-3.md#subsec-11-3-1)

</li>
<li>

[11.3.2 Comparing the Three Downsampling Operations from the Viewpoint of Signal Processing](./11-3.md#subsec-11-3-2)

</li>
<li>

[11.3.3 Where Frequencies Fold in Twofold Downsampling](./11-3.md#subsec-11-3-3)

</li>
<li>

[11.3.4 Measuring Output Consistency under a One-Pixel Shift](./11-3.md#subsec-11-3-4)

</li>
<li>

[11.3.5 The Trade of Gaining Local Invariance and Losing Positional Information](./11-3.md#subsec-11-3-5)

</li>
<li>

[11.3.6 The Locality and Approximateness of the Invariance That Pooling Provides](./11-3.md#subsec-11-3-6)

</li>
</ul>
</li>
<li>

[11.4 $1\times1$ Convolution and Channel Mixing](./11-4.md)

<ul>
<li>

[11.4.1 $1\times1$ Convolution as a Per-Pixel Linear Transformation](./11-4.md#subsec-11-4-1)

</li>
<li>

[11.4.2 Analyzing the Computation of the Bottleneck Structure](./11-4.md#subsec-11-4-2)

</li>
<li>

[11.4.3 An Exercise in Counting Parameters and Operations](./11-4.md#subsec-11-4-3)

</li>
<li>

[11.4.4 The Computation–Performance Curve as a Function of the Number of Bottleneck Channels](./11-4.md#subsec-11-4-4)

</li>
<li>

[11.4.5 Cases in Which a Name Makes One Misunderstand the Structure](./11-4.md#subsec-11-4-5)

</li>
<li>

[11.4.6 The Lineage of the Viewpoint That Separates Space and Channels](./11-4.md#subsec-11-4-6)

</li>
</ul>
</li>
<li>

[11.5 Separable Convolution and Computational Efficiency](./11-5.md)

<ul>
<li>

[11.5.1 The Reduction Ratio of the Depthwise Separable Convolution](./11-5.md#subsec-11-5-1)

</li>
<li>

[11.5.2 Reading Spatial Separation as a Low-Rank Approximation of the Kernel](./11-5.md#subsec-11-5-2)

</li>
<li>

[11.5.3 Comparing Operation and Parameter Counts with the Standard Convolution](./11-5.md#subsec-11-5-3)

</li>
<li>

[11.5.4 The Mismatch between Reductions in Operations and in Wall-Clock Time](./11-5.md#subsec-11-5-4)

</li>
<li>

[11.5.5 Operation Counts Are Only a Proxy for Speed](./11-5.md#subsec-11-5-5)

</li>
<li>

[11.5.6 The Spatial Interactions across Channels That Separation Loses](./11-5.md#subsec-11-5-6)

</li>
</ul>
</li>
<li>

[11.6 Transposed Convolution and Upsampling](./11-6.md)

<ul>
<li>

[11.6.1 A Backpropagation Operation Promoted to a Forward Operation](./11-6.md#subsec-11-6-1)

</li>
<li>

[11.6.2 Why the Name Deconvolution Is Wrong](./11-6.md#subsec-11-6-2)

</li>
<li>

[11.6.3 Checkerboard Artifacts from Uneven Contribution Counts](./11-6.md#subsec-11-6-3)

</li>
<li>

[11.6.4 Counting Contributions as a Function of Kernel Size and Stride](./11-6.md#subsec-11-6-4)

</li>
<li>

[11.6.5 Comparing the Results of Transposed Convolution and Upsample-Convolution](./11-6.md#subsec-11-6-5)

</li>
<li>

[11.6.6 A Structural Defect That the Discriminator Catches at Once](./11-6.md#subsec-11-6-6)

</li>
<li>

[11.6.7 Alternative Upsampling Techniques and Their Side Effects](./11-6.md#subsec-11-6-7)

</li>
</ul>
</li>
<li>

[11.7 How Far Does Translation Equivariance Hold?](./11-7.md)

<ul>
<li>

[11.7.1 Separating the Three Causes That Break Equivariance](./11-7.md#subsec-11-7-1)

</li>
<li>

[11.7.2 Partially Restoring Equivariance with Low-Pass Filters](./11-7.md#subsec-11-7-2)

</li>
<li>

[11.7.3 Confirming That Nonlinearities Create Harmonics](./11-7.md#subsec-11-7-3)

</li>
<li>

[11.7.4 Measuring the Rate of Prediction Change under Input Shifts](./11-7.md#subsec-11-7-4)

</li>
<li>

[11.7.5 Absolute Position Information Leaked by Zero Padding](./11-7.md#subsec-11-7-5)

</li>
<li>

[11.7.6 The Difference between Approximate and Structural Equivariance](./11-7.md#subsec-11-7-6)

</li>
</ul>
</li>
<li>

[11.8 Seeing Convolution as a Special Case of Attention](./11-8.md)

<ul>
<li>

[11.8.1 Attention Fixed as a Function of Relative Position Alone](./11-8.md#subsec-11-8-1)

</li>
<li>

[11.8.2 Conditions under Which Multi-Head Attention Represents Convolution](./11-8.md#subsec-11-8-2)

</li>
<li>

[11.8.3 The Constraint That Content-Dependent Weights Cannot Be Made](./11-8.md#subsec-11-8-3)

</li>
<li>

[11.8.4 Observing Whether Learned Attention Converges to Local Patterns](./11-8.md#subsec-11-8-4)

</li>
<li>

[11.8.5 The Third Encounter between Representability and Learnability](./11-8.md#subsec-11-8-5)

</li>
<li>

[11.8.6 A Spectrum of Inductive Bias along the Axis of Data Quantity](./11-8.md#subsec-11-8-6)

</li>
</ul>
</li>
<li>

[11.9 The Lineage of CNN Design and the Principles within It](./11-9.md)

<ul>
<li>

[11.9.1 Reading the Lineage Not as a Catalog but as Repeated Principles](./11-9.md#subsec-11-9-1)

</li>
<li>

[11.9.2 Compound Scaling of Depth, Width, and Resolution](./11-9.md#subsec-11-9-2)

</li>
<li>

[11.9.3 Allocating the Three Axes under a Given Compute Budget](./11-9.md#subsec-11-9-3)

</li>
<li>

[11.9.4 Re-Comparing Architectures with the Training Recipe Controlled](./11-9.md#subsec-11-9-4)

</li>
<li>

[11.9.5 Confusing Architecture Improvements with Training Recipe Improvements](./11-9.md#subsec-11-9-5)

</li>
<li>

[11.9.6 Principles in the Text, Numbers in the Notebooks](./11-9.md#subsec-11-9-6)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[$1\times1$ convolution](./11-4.md#idx-12)

</li>
<li>

[aliasing](./11-3.md#idx-11)

</li>
<li>

[checkerboard artifact](./11-6.md#idx-18)

</li>
<li>

[cross-correlation](./11-1.md#idx-2)

</li>
<li>

[depthwise convolution](./11-5.md#idx-15)

</li>
<li>

[depthwise separable convolution](./11-5.md#idx-13)

</li>
<li>

[dilated convolution](./11-2.md#idx-7)

</li>
<li>

[discrete convolution](./11-1.md#idx-1)

</li>
<li>

[effective receptive field](./11-2.md#idx-8)

</li>
<li>

[gridding artifact](./11-2.md#idx-9)

</li>
<li>

[Nyquist–Shannon sampling theorem](./11-3.md#idx-10)

</li>
<li>

[pointwise convolution](./11-5.md#idx-14)

</li>
<li>

[receptive field](./11-2.md#idx-6)

</li>
<li>

[Toeplitz matrix](./11-1.md#idx-5)

</li>
<li>

[translation equivariance](./11-1.md#idx-4)

</li>
<li>

[translation operator](./11-1.md#idx-3)

</li>
<li>

[transposed convolution](./11-6.md#idx-16)

</li>
<li>

[transposed convolution](./11-6.md#idx-17)

</li>
</ul>

</div>
