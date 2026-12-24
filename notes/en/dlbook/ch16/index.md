---
title: "Chapter 16 Coordinate-Based Representations and Spectral Bias"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[Theoretical Foundations of Deep Learning](../index.md) · <a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>

</div>

# <span class="dl-chnum">Chapter 16</span> Coordinate-Based Representations and Spectral Bias {#top}

<span class="dl-lettrine">D</span>ata on discrete structures, pixels on a grid ([Chapter 11](../ch11/index.md)), tokens on a chain (Chapters&nbsp;[12](../ch12/index.md), [13](../ch13/index.md), and&nbsp;[14](../ch14/index.md)), nodes on a graph ([Chapter 15](../ch15/index.md)), were lists of values at finitely many sites, and the network was a device for reading those lists. This chapter starts from a question that overturns that premise. <strong>What happens if a signal is represented not as a list of values but as the function itself that takes a coordinate and returns a value?</strong> An image becomes not an $H\times W$ array but a function $f_\theta:[0,1]^2\to \mathbb{R}^3$, and a three-dimensional scene not a voxel grid but a function $f_\theta:\mathbb{R}^5\to \mathbb{R}^4$. It is not that the network processes the data; <em>the network is the data</em>.

This idea immediately runs into a wall. A neural network that takes the coordinates as they are learns only the broad outline of a signal and fails to learn the details. The name of this failure is <strong>spectral bias</strong>, and this property, that neural networks learn from low frequencies first, is not peculiar to coordinate-based representations but a phenomenon that runs through all of deep learning (it even explains why early stopping works as regularization). The skeleton of this chapter is the structure of disease and prescription. After defining the representation and experiencing the failure in [Section 16.1](./16-1.md), we diagnose the failure in the language of kernels in [Section 16.2](./16-2.md), derive two branches of prescription in [Section 16.3](./16-3.md) (Fourier features) and [Section 16.4](./16-4.md) (periodic activations), and finish in [Section 16.5](./16-5.md) with the neural radiance field, in which all these parts are assembled. The positional encoding of [Chapter 13](../ch13/index.md) reappears here as a kernel theorem ([Section 16.3.3](./16-3.md#subsec-16-3-3)), and the neural tangent kernel that appears in this chapter is a preview of Part&nbsp;6 ([Chapter 35](../ch35/index.md)).

## Contents of this chapter {#contents}

<ul class="dl-chtoc">
<li>

[16.1 Networks That Take Coordinates as Input: Implicit Neural Representations](./16-1.md)

<ul>
<li>

[16.1.1 Representing a Signal as a Function Rather Than an Array](./16-1.md#subsec-16-1-1)

</li>
<li>

[16.1.2 Comparison with Discrete Representations: Storage, Querying, Editing, and Generalization](./16-1.md#subsec-16-1-2)

</li>
<li>

[16.1.3 A Reconstruction Experiment at Coordinates off the Training Grid](./16-1.md#subsec-16-1-3)

</li>
<li>

[16.1.4 The Blurry Result of Fitting without Any Processing](./16-1.md#subsec-16-1-4)

</li>
<li>

[16.1.5 One Network per Signal](./16-1.md#subsec-16-1-5)

</li>
<li>

[16.1.6 How the Coordinate Normalization Range Changes the Result](./16-1.md#subsec-16-1-6)

</li>
<li>

[16.1.7 Checking the Reversal of Storage and Query Costs in Numbers](./16-1.md#subsec-16-1-7)

</li>
</ul>
</li>
<li>

[16.2 Spectral Bias and the Frequency Principle](./16-2.md)

<ul>
<li>

[16.2.1 Formalizing and Measuring the Phenomenon of Learning Low Frequencies First](./16-2.md#subsec-16-2-1)

</li>
<li>

[16.2.2 The Order of Convergence Explained by the Kernel Spectrum](./16-2.md#subsec-16-2-2)

</li>
<li>

[16.2.3 Why This Bias Is Fatal in Coordinate-Based Networks](./16-2.md#subsec-16-2-3)

</li>
<li>

[16.2.4 Computing the Ratio of Convergence Speeds of Two Frequency Components](./16-2.md#subsec-16-2-4)

</li>
<li>

[16.2.5 Tracking the Prediction Spectrum during Training](./16-2.md#subsec-16-2-5)

</li>
<li>

[16.2.6 Spectral Bias as Regularization Too](./16-2.md#subsec-16-2-6)

</li>
<li>

[16.2.7 Recovering the View That Bias Is Not Always Bad](./16-2.md#subsec-16-2-7)

</li>
<li>

[16.2.8 Reading a Training Timetable off the Kernel Eigenvalues](./16-2.md#subsec-16-2-8)

</li>
</ul>
</li>
<li>

[16.3 Fourier Features and the Unification of Positional Encodings](./16-3.md)

<ul>
<li>

[16.3.1 Random Fourier Features and the Conversion to a Stationary Kernel](./16-3.md#subsec-16-3-1)

</li>
<li>

[16.3.2 The Range of Learnable Frequencies Set by the Bandwidth](./16-3.md#subsec-16-3-2)

</li>
<li>

[16.3.3 The Fact That It Is the Same Mathematics as Positional Encoding](./16-3.md#subsec-16-3-3)

</li>
<li>

[16.3.4 Computing the Bandwidth Dependence of the Induced Kernel in One Dimension](./16-3.md#subsec-16-3-4)

</li>
<li>

[16.3.5 The U-Shaped Curve of Fit Quality versus Bandwidth](./16-3.md#subsec-16-3-5)

</li>
<li>

[16.3.6 A Data-Dependent Hyperparameter with No Automatic Selection Method](./16-3.md#subsec-16-3-6)

</li>
<li>

[16.3.7 How Injecting High Frequencies Worsens Extrapolation](./16-3.md#subsec-16-3-7)

</li>
<li>

[16.3.8 Converting Bandwidth into Kernel Correlation Length](./16-3.md#subsec-16-3-8)

</li>
</ul>
</li>
<li>

[16.4 Periodic Activations and SIREN](./16-4.md)

<ul>
<li>

[16.4.1 The Property That Derivatives Are Again Periodic Functions](./16-4.md#subsec-16-4-1)

</li>
<li>

[16.4.2 Deriving the Initialization That Preserves the Activation Distribution](./16-4.md#subsec-16-4-2)

</li>
<li>

[16.4.3 Similarities and Differences with the Fourier-Feature Approach](./16-4.md#subsec-16-4-3)

</li>
<li>

[16.4.4 Obtaining the Initialization Constant Directly by Variance Propagation](./16-4.md#subsec-16-4-4)

</li>
<li>

[16.4.5 Reproducing the Training Failure When the Initialization Constant Is Changed](./16-4.md#subsec-16-4-5)

</li>
<li>

[16.4.6 The Fragility of Architectures That Require Exact Initialization](./16-4.md#subsec-16-4-6)

</li>
<li>

[16.4.7 Multiple Optima and Aliasing Created by Periodic Activations](./16-4.md#subsec-16-4-7)

</li>
<li>

[16.4.8 Iterating the Sine-Layer Variance Recursion by Hand, and Effective Frequency](./16-4.md#subsec-16-4-8)

</li>
</ul>
</li>
<li>

[16.5 Application: Neural Radiance Fields and Coordinate-Based Generation](./16-5.md)

<ul>
<li>

[16.5.1 From Coordinates to Density and Color: Deriving Volume Rendering](./16-5.md#subsec-16-5-1)

</li>
<li>

[16.5.2 Deriving the Transmittance Term and Its Probabilistic Meaning](./16-5.md#subsec-16-5-2)

</li>
<li>

[16.5.3 Hierarchical Sampling That Does Not Waste Samples on Empty Space](./16-5.md#subsec-16-5-3)

</li>
<li>

[16.5.4 Encodings That Move Capacity from the Network to a Data Structure](./16-5.md#subsec-16-5-4)

</li>
<li>

[16.5.5 Discretizing the Rendering Equation for a Single Ray](./16-5.md#subsec-16-5-5)

</li>
<li>

[16.5.6 Checking Only the Principle with a Miniature Implementation](./16-5.md#subsec-16-5-6)

</li>
<li>

[16.5.7 Collapsing at Unobserved Angles](./16-5.md#subsec-16-5-7)

</li>
<li>

[16.5.8 Keeping the Principles, Not a Catalog of Methods](./16-5.md#subsec-16-5-8)

</li>
</ul>
</li>
</ul>

## Index terms in this chapter {#index-terms}

<ul class="dl-index-list">
<li>

[rendering integral](./16-5.md#idx-3)

</li>
<li>

[residual dynamics](./16-2.md#idx-1)

</li>
<li>

[transmittance](./16-5.md#idx-2)

</li>
</ul>

</div>
