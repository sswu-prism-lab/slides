---
title: "Chapter 44 Random Matrices"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 44</span> Random Matrices {#top}

<span class="dl-lettrine">D</span>eep learning is the business of handling large matrices. The weights are matrices, the covariance of the data is a matrix, and the curvature of the loss is a matrix. And these matrices almost always <strong>start out random.</strong> So one question must be asked: <em>what does the spectrum of a matrix that has learned nothing look like?</em>

This chapter’s answer is surprisingly concrete. <strong>Even without knowing the distribution of the entries, we know the shape of the spectrum exactly.</strong> If the mean is 0, the variance and the aspect ratio alone fix a single curve, and the same curve comes out whether the entries are Gaussian, $\pm1$, or sparse. That is the universality of random matrix theory, and it is what this chapter is about.

There is one reason this fact is practical: <strong>it provides an exact null model.</strong> Subtract this curve from the spectrum of trained weights, and what remains is signal. Subtract it from the spectrum of a Hessian, and what remains is structure. While the other chapters of Part&nbsp;7 argue over the grades of analogies, this chapter deals with <strong>a place where computation turns directly into a tool</strong>.

At the same time, this chapter is the place in Part&nbsp;7 that calls for the most care. Spectral metrics are easy to measure and look plausible, so <em>unvalidated metrics</em> have piled up in the literature. This chapter does not stop at introducing metrics; it also sets up <strong>how to falsify them</strong>. [Section 44.3.6](./44-3.md#subsec-44-3-6) is the first application of that procedure, and [Section 45.4](../ch45/45-4.md) turns it into a general tool.

The order is as follows. We establish two basic laws, the Marchenko–Pastur law for rectangular matrices ([Section 44.1](./44-1.md)) and the semicircle law for symmetric matrices ([Section 44.2](./44-2.md)), and the later sections apply them in three places: weight matrices ([Section 44.3](./44-3.md)), Hessians ([Section 44.4](./44-4.md)), and the Jacobians that pass through the layers ([Section 44.5](./44-5.md)).

<div class="dl-table" id="tab-44-1-3-dict">
<div class="dl-table-cap">

<span class="dl-cap-label">Table 44.1</span> The correspondence table of this chapter: to which objects of deep learning random matrix theory applies, and with what grade.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>Random matrix side</strong>

</th><th style="text-align:left">

<strong>Deep learning side</strong>

</th><th style="text-align:left">

<strong>Grade</strong>

</th><th style="text-align:left">

<strong>Place in this book</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

MP bulk

</td><td style="text-align:left">

spectrum of initialized weights

</td><td style="text-align:left">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.3.1](./44-3.md#subsec-44-3-1)

</td></tr>
<tr><td style="text-align:left">

spiked model

</td><td style="text-align:left">

outliers created by training

</td><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.3.1](./44-3.md#subsec-44-3-1)

</td></tr>
<tr><td style="text-align:left">

semicircle law

</td><td style="text-align:left">

symmetric random matrices

</td><td style="text-align:left">

<span style="color:#0072B2"><strong>&#91;Identical&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.2.1](./44-2.md#subsec-44-2-1)

</td></tr>
<tr><td style="text-align:left">

free product

</td><td style="text-align:left">

stacking layers

</td><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.5.1](./44-5.md#subsec-44-5-1)

</td></tr>
<tr><td style="text-align:left">

heavy tails

</td><td style="text-align:left">

implicit regularization

</td><td style="text-align:left">

<span style="color:#D55E00"><strong>&#91;Analogy&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.3.7](./44-3.md#subsec-44-3-7)

</td></tr>
<tr><td style="text-align:left">

Gauss–Newton rank

</td><td style="text-align:left">

zero bulk of the Hessian

</td><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;Derived&#93;</strong></span>

</td><td style="text-align:left">

[Section 44.4.1](./44-4.md#subsec-44-4-1)

</td></tr>
</tbody>
</table>
</div>

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[44.1 The Marchenko–Pastur Law](./44-1.md)

<ul>
<li>

[44.1.1 Definition and Statement, and the Role of the Aspect Ratio](./44-1.md#subsec-44-1-1)

</li>
<li>

[44.1.2 An Outline of the Derivation by the Stieltjes Transform and a Self-Consistency Equation](./44-1.md#subsec-44-1-2)

</li>
<li>

[44.1.3 Use as a Baseline for When There Is No Signal](./44-1.md#subsec-44-1-3)

</li>
<li>

[44.1.4 Checking That the Distribution Diverges at a Particular Aspect Ratio](./44-1.md#subsec-44-1-4)

</li>
<li>

[44.1.5 Overlaying Random Matrix Spectra on the Theoretical Curve](./44-1.md#subsec-44-1-5)

</li>
<li>

[44.1.6 How to Use It as a Null Model](./44-1.md#subsec-44-1-6)

</li>
<li>

[44.1.7 The General Form When the i.i.d. Assumption Breaks](./44-1.md#subsec-44-1-7)

</li>
</ul>
</li>
<li>

[44.2 The Semicircle Law and Spectral Density](./44-2.md)

<ul>
<li>

[44.2.1 Statement of the Semicircle Law and the Conditions for It](./44-2.md#subsec-44-2-1)

</li>
<li>

[44.2.2 The Minimal Notions of Free Independence and Free Convolution](./44-2.md#subsec-44-2-2)

</li>
<li>

[44.2.3 The Relation between the Two Laws for Symmetric and Rectangular Matrices](./44-2.md#subsec-44-2-3)

</li>
<li>

[44.2.4 Computing the Eigenvalue Distribution of a Small Random Symmetric Matrix Directly](./44-2.md#subsec-44-2-4)

</li>
<li>

[44.2.5 Observing the Convergence as the Size Grows, and Its Rate](./44-2.md#subsec-44-2-5)

</li>
<li>

[44.2.6 Large Finite-Size Corrections at Practical Matrix Sizes](./44-2.md#subsec-44-2-6)

</li>
<li>

[44.2.7 Extreme Eigenvalues Need a Theory Different from That of the Bulk](./44-2.md#subsec-44-2-7)

</li>
</ul>
</li>
<li>

[44.3 Diagnosing the State of Training from the Spectra of Weight Matrices](./44-3.md)

<ul>
<li>

[44.3.1 How Trained Spectra Depart from the Theoretical Curve](./44-3.md#subsec-44-3-1)

</li>
<li>

[44.3.2 Using the Power-Law Exponent as a Diagnostic Metric, and Its Validation Procedure](./44-3.md#subsec-44-3-2)

</li>
<li>

[44.3.3 Finding Under- and Overtrained Layers by Comparing Spectra across Layers](./44-3.md#subsec-44-3-3)

</li>
<li>

[44.3.4 Setting an Outlier Criterion from the Expected Width of the Bulk](./44-3.md#subsec-44-3-4)

</li>
<li>

[44.3.5 Tracking Layer Spectra as Training Proceeds](./44-3.md#subsec-44-3-5)

</li>
<li>

[44.3.6 Always Validating the Reliability of a Power-Law Fit](./44-3.md#subsec-44-3-6)

</li>
<li>

[44.3.7 Correlation Has Been Reported, but Causation Is Not Established](./44-3.md#subsec-44-3-7)

</li>
</ul>
</li>
<li>

[44.4 The Hessian Spectrum](./44-4.md)

<ul>
<li>

[44.4.1 The Structure of the Bulk and the Outliers, and Their Origin](./44-4.md#subsec-44-4-1)

</li>
<li>

[44.4.2 Connecting the Outliers to Class Structure](./44-4.md#subsec-44-4-2)

</li>
<li>

[44.4.3 How the Fraction of Negative Eigenvalues Changes over the Course of Training](./44-4.md#subsec-44-4-3)

</li>
<li>

[44.4.4 Computing the Upper Bound on the Number of Outliers from the Numbers of Classes and Samples](./44-4.md#subsec-44-4-4)

</li>
<li>

[44.4.5 Estimating Both Ends of the Spectrum and Measuring the Width of the Bulk](./44-4.md#subsec-44-4-5)

</li>
<li>

[44.4.6 Estimation Bias That Comes from the Full Hessian Being Uncomputable](./44-4.md#subsec-44-4-6)

</li>
<li>

[44.4.7 Spectra That Depend on the Parameterization, and the Ban on Direct Comparison](./44-4.md#subsec-44-4-7)

</li>
</ul>
</li>
<li>

[44.5 Initialization and Isometry Seen through Random Matrices](./44-5.md)

<ul>
<li>

[44.5.1 The Spectrum of a Product Matrix Widens through the Layers](./44-5.md#subsec-44-5-1)

</li>
<li>

[44.5.2 Reconfirming the Isometry of Orthogonal Initialization in the Language of Spectra](./44-5.md#subsec-44-5-2)

</li>
<li>

[44.5.3 Spectral Grounds for Why Isometry Is Impossible for Certain Combinations](./44-5.md#subsec-44-5-3)

</li>
<li>

[44.5.4 Computing the Singular Value Distribution of a Product of Two Random Matrices on a Small Scale](./44-5.md#subsec-44-5-4)

</li>
<li>

[44.5.5 Comparing Jacobian Spectra across Depths and Initializations](./44-5.md#subsec-44-5-5)

</li>
<li>

[44.5.6 The Infinite-Width and Independence Assumptions, and the Size of the Finite-Width Correction](./44-5.md#subsec-44-5-6)

</li>
<li>

[44.5.7 It Does Not Apply Once Training Breaks the Independence between Layers](./44-5.md#subsec-44-5-7)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[free independence](./44-2.md#idx-4)

</li>
<li>

[Gauss–Newton matrix](./44-4.md#idx-5)

</li>
<li>

[Marchenko–Pastur distribution](./44-1.md#idx-1)

</li>
<li>

[Marchenko–Pastur law](./44-1.md#idx-2)

</li>
<li>

[Wigner semicircle law](./44-2.md#idx-3)

</li>
</ul>

</div>
