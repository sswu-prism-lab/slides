---
title: "Theoretical Foundations of Deep Learning"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

# Theoretical Foundations of Deep Learning

<p class="dl-subtitle">How It Is Built · Why It Works · Whether It Can Be Trusted</p>

> By Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

This English edition is being translated chapter by chapter from the [Korean edition](../../dlbook/index.md).
Chapters that are not translated yet are listed without links; references to them lead to the Korean pages.
Chapter, section, equation, figure, and theorem numbers are the same in both editions.

## Contents

### Part 1 · The Problem of Learning <span class="dl-vol">Vol. 1</span> {#part1}

- <span class="dl-todo">Chapter 1 · Formalizing Learning and Function Approximation</span>
- <span class="dl-todo">Chapter 2 · Where Loss Functions Come From</span>
- <span class="dl-todo">Chapter 3 · Gradient-Based Optimization</span>
- <span class="dl-todo">Chapter 4 · The Optimization Landscape and Diagnostics</span>
- <span class="dl-todo">Part 1 Closing</span>

### Part 2 · How Signals Flow <span class="dl-vol">Vol. 1</span> {#part2}

- <span class="dl-todo">Chapter 5 · Forward and Backward Propagation</span>
- **[Chapter 6 · Activation Functions and Nonlinearity](./ch06/index.md)**
- <span class="dl-todo">Chapter 7 · Initialization and Signal Propagation</span>
- <span class="dl-todo">Chapter 8 · Normalization Layers</span>
- <span class="dl-todo">Chapter 9 · Residuals and Depth</span>
- <span class="dl-todo">Chapter 10 · Regularization</span>
- <span class="dl-todo">Part 2 Closing</span>

### Part 3 · Inductive Biases from Architecture <span class="dl-vol">Vol. 2</span> {#part3}

- <span class="dl-todo">Chapter 11 · Convolution</span>
- <span class="dl-todo">Chapter 12 · Recurrence and State</span>
- <span class="dl-todo">Chapter 13 · Attention and Transformers</span>
- <span class="dl-todo">Chapter 14 · State Space Models</span>
- <span class="dl-todo">Chapter 15 · Graphs</span>
- <span class="dl-todo">Chapter 16 · Coordinate-Based Representations and Spectral Bias</span>
- <span class="dl-todo">Chapter 17 · Conditional Computation</span>
- <span class="dl-todo">Chapter 18 · Symmetry and Equivariant Networks</span>
- <span class="dl-todo">Part 3 Closing</span>

### Part 4 · Representation <span class="dl-vol">Vol. 3</span> {#part4}

- <span class="dl-todo">Chapter 19 · What Is Representation Learning?</span>
- <span class="dl-todo">Chapter 20 · Embeddings and Distances</span>
- <span class="dl-todo">Chapter 21 · Self-Supervised Learning</span>
- <span class="dl-todo">Chapter 22 · Multimodality</span>
- <span class="dl-todo">Chapter 23 · The Geometry of Representations</span>
- <span class="dl-todo">Chapter 24 · Transfer, Continual, and Meta-Learning</span>
- <span class="dl-todo">Part 4 Closing</span>

### Part 5 · Generative Models <span class="dl-vol">Vol. 3</span> {#part5}

- <span class="dl-todo">Chapter 25 · A Map of Generative Models</span>
- <span class="dl-todo">Chapter 26 · Latent Variables and Variational Inference</span>
- <span class="dl-todo">Chapter 27 · Normalizing Flows</span>
- <span class="dl-todo">Chapter 28 · Adversarial Learning</span>
- <span class="dl-todo">Chapter 29 · Score-Based Models and the Principles of Diffusion</span>
- <span class="dl-todo">Chapter 30 · Diffusion Sampling and Conditional Generation</span>
- <span class="dl-todo">Chapter 31 · Flow Matching and Rectified Flow</span>
- <span class="dl-todo">Chapter 32 · Autoregressive Generation</span>
- <span class="dl-todo">Part 5 Closing</span>

### Part 6 · Generalization and Learning Dynamics <span class="dl-vol">Vol. 4</span> {#part6}

- <span class="dl-todo">Chapter 33 · What Classical Theory Cannot Explain</span>
- <span class="dl-todo">Chapter 34 · Implicit Regularization</span>
- <span class="dl-todo">Chapter 35 · Lazy Training and Feature Learning</span>
- <span class="dl-todo">Chapter 36 · Phase Transitions in Learning</span>
- <span class="dl-todo">Chapter 37 · The Information Perspective</span>
- <span class="dl-todo">Chapter 38 · Scaling</span>
- <span class="dl-todo">Chapter 39 · Memorization and Data Attribution</span>
- <span class="dl-todo">Part 6 Closing</span>

### Part 7 · The Lens of Statistical Physics <span class="dl-vol">Vol. 4</span> {#part7}

- <span class="dl-todo">Chapter 40 · Ensembles and Free Energy</span>
- <span class="dl-todo">Chapter 41 · Maximum Entropy</span>
- <span class="dl-todo">Chapter 42 · The Ising Model and Spin Glasses</span>
- <span class="dl-todo">Chapter 43 · Mean Field and Criticality</span>
- <span class="dl-todo">Chapter 44 · Random Matrices</span>
- <span class="dl-todo">Chapter 45 · Stochastic Processes</span>
- <span class="dl-todo">Part 7 Closing</span>

### Part 8 · Can We Trust It? <span class="dl-vol">Vol. 5</span> {#part8}

- <span class="dl-todo">Chapter 46 · Attribution and Explanation</span>
- <span class="dl-todo">Chapter 47 · Mechanistic Interpretability</span>
- <span class="dl-todo">Chapter 48 · Adversarial Robustness</span>
- <span class="dl-todo">Chapter 49 · Distribution Shift and Generalization Failure</span>
- <span class="dl-todo">Chapter 50 · Uncertainty</span>
- <span class="dl-todo">Chapter 51 · Fairness and Bias</span>
- <span class="dl-todo">Chapter 52 · Privacy and Memorization</span>
- <span class="dl-todo">Part 8 Closing</span>

### Part 9 · Scale, Systems, and Alignment <span class="dl-vol">Vol. 5</span> {#part9}

- <span class="dl-todo">Chapter 53 · The Engineering of Large-Scale Training</span>
- <span class="dl-todo">Chapter 54 · Efficiency</span>
- <span class="dl-todo">Chapter 55 · Adaptation and Alignment</span>
- <span class="dl-todo">Chapter 56 · Evaluation</span>
- <span class="dl-todo">Chapter 57 · Deployment, Risk, and Documentation</span>
- <span class="dl-todo">Part 9 Closing</span>

### Appendices

- <span class="dl-todo">Appendix A · Linear Algebra</span>
- <span class="dl-todo">Appendix B · Probability and Information Theory</span>
- <span class="dl-todo">Appendix C · Optimization</span>
- <span class="dl-todo">Appendix D · Differentiation</span>
- <span class="dl-todo">Appendix E · Probability Inequalities</span>
- <span class="dl-todo">Appendix F · Frequently Used Closed Forms</span>
- <span class="dl-todo">Appendix G · Reproducibility Casebook</span>
- <span class="dl-todo">Appendix H · Power-Law Fitting and Validation Procedures</span>
- <span class="dl-todo">Appendix I · Notation</span>

## Lab notebooks

The code for the experiments in each chapter is available in the [sswu-prism-lab/TB-of-DL](https://github.com/sswu-prism-lab/TB-of-DL) repository.

## About This Book

This book was written for the deep learning courses at Sungshin Women's University. It is designed to help students and researchers who want to study deep learning on the basis of rigorous mathematical theory to understand its theoretical foundations from a mathematical point of view.

Please send reports of typos and errors, and any other inquiries, to <a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>.

## Copyright

<a class="dl-cc-badge" href="https://creativecommons.org/licenses/by-nc-nd/4.0/" target="_blank" rel="license noopener"><img src="https://licensebuttons.net/l/by-nc-nd/4.0/88x31.png" alt="CC BY-NC-ND 4.0" width="88" height="31"></a>

**CC BY-NC-ND** You may copy, distribute, transmit, display, perform, and broadcast this work, provided that you credit the original author, use it only for noncommercial purposes, and do not alter it. If you reuse or distribute this work, you must make these license terms clear. These conditions do not apply where separate permission has been obtained from the copyright holder.

Your rights under copyright law are not affected by the above.

The full terms of the CC BY-NC-ND 4.0 license are available at <https://creativecommons.org/licenses/by-nc-nd/4.0/>.

## How This Book Was Made

The manuscript is written in [LaTeX](https://www.latex-project.org/) with [KOMA-Script](https://sourceforge.net/projects/koma-script/) and the [kaobook](https://github.com/fmarotta/kaobook/) class. The English edition is a paragraph-by-paragraph translation of the Korean manuscript.

The web edition is produced from that manuscript by a dedicated converter and [VitePress](https://vitepress.dev/). Mathematics is typeset with [MathJax](https://www.mathjax.org/), and the figures and TikZ diagrams of the manuscript are converted to SVG. Chapter, section, equation, figure, and theorem numbers are the same as in the typeset book and in the Korean edition.

## Versions

- December 14, 2026: translation of the English edition begun, from the Korean edition `TBofDLBook-Neumann`.

</div>
