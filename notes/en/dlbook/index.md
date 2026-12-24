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

<p class="dl-bookpdf"><a :href="withBase('/en/dlbook/pdf/DLBook-en.pdf')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a> <span class="dl-bookpdf-note">(2,767 pages, about 34 MB)</span></p>

This English edition is a complete translation of the [Korean edition](../../dlbook/index.md).
Chapter, section, equation, figure, and theorem numbers are the same in both editions.

## Contents
- **[Preface](./preface.md)**

### Part 1 · The Problem of Learning <span class="dl-vol">Vol. 1</span> {#part1}

- **[Chapter 1 · Formalizing Learning and Function Approximation](./ch01/index.md)**
- **[Chapter 2 · Where Loss Functions Come From](./ch02/index.md)**
- **[Chapter 3 · Gradient-Based Optimization](./ch03/index.md)**
- **[Chapter 4 · The Optimization Landscape and Diagnostics](./ch04/index.md)**
- **[Part 1 Closing](./part1-closing/index.md)**

### Part 2 · How Signals Flow <span class="dl-vol">Vol. 1</span> {#part2}

- **[Chapter 5 · Forward and Backward Propagation](./ch05/index.md)**
- **[Chapter 6 · Activation Functions and Nonlinearity](./ch06/index.md)**
- **[Chapter 7 · Initialization and Signal Propagation](./ch07/index.md)**
- **[Chapter 8 · Normalization Layers](./ch08/index.md)**
- **[Chapter 9 · Residuals and Depth](./ch09/index.md)**
- **[Chapter 10 · Regularization](./ch10/index.md)**
- **[Part 2 Closing](./part2-closing/index.md)**

### Part 3 · Inductive Biases from Architecture <span class="dl-vol">Vol. 2</span> {#part3}

- **[Chapter 11 · Convolution](./ch11/index.md)**
- **[Chapter 12 · Recurrence and State](./ch12/index.md)**
- **[Chapter 13 · Attention and Transformers](./ch13/index.md)**
- **[Chapter 14 · State Space Models](./ch14/index.md)**
- **[Chapter 15 · Graphs](./ch15/index.md)**
- **[Chapter 16 · Coordinate-Based Representations and Spectral Bias](./ch16/index.md)**
- **[Chapter 17 · Conditional Computation](./ch17/index.md)**
- **[Chapter 18 · Symmetry and Equivariant Neural Networks](./ch18/index.md)**
- **[Part 3 Closing](./part3-closing/index.md)**

### Part 4 · Representation <span class="dl-vol">Vol. 3</span> {#part4}

- **[Chapter 19 · What Is Representation Learning?](./ch19/index.md)**
- **[Chapter 20 · Embeddings and Distances](./ch20/index.md)**
- **[Chapter 21 · Self-Supervised Learning](./ch21/index.md)**
- **[Chapter 22 · Multimodality](./ch22/index.md)**
- **[Chapter 23 · The Geometry of Representations](./ch23/index.md)**
- **[Chapter 24 · Transfer, Continual, and Meta-Learning](./ch24/index.md)**
- **[Part 4 Closing](./part4-closing/index.md)**

### Part 5 · Generative Models <span class="dl-vol">Vol. 3</span> {#part5}

- **[Chapter 25 · A Map of Generative Models](./ch25/index.md)**
- **[Chapter 26 · Latent Variables and Variational Inference](./ch26/index.md)**
- **[Chapter 27 · Normalizing Flows](./ch27/index.md)**
- **[Chapter 28 · Adversarial Learning](./ch28/index.md)**
- **[Chapter 29 · Score-Based Models and the Principles of Diffusion](./ch29/index.md)**
- **[Chapter 30 · Diffusion Sampling and Conditional Generation](./ch30/index.md)**
- **[Chapter 31 · Flow Matching and Rectified Flow](./ch31/index.md)**
- **[Chapter 32 · Autoregressive Generation](./ch32/index.md)**
- **[Part 5 Closing](./part5-closing/index.md)**

### Part 6 · Generalization and Learning Dynamics <span class="dl-vol">Vol. 4</span> {#part6}

- **[Chapter 33 · What Classical Theory Cannot Explain](./ch33/index.md)**
- **[Chapter 34 · Implicit Regularization](./ch34/index.md)**
- **[Chapter 35 · Lazy Training and Feature Learning](./ch35/index.md)**
- **[Chapter 36 · Phase Transitions in Learning](./ch36/index.md)**
- **[Chapter 37 · The Information Perspective](./ch37/index.md)**
- **[Chapter 38 · Scaling](./ch38/index.md)**
- **[Chapter 39 · Memorization and Data Attribution](./ch39/index.md)**
- **[Part 6 Closing](./part6-closing/index.md)**

### Part 7 · The Lens of Statistical Physics <span class="dl-vol">Vol. 4</span> {#part7}

- **[Chapter 40 · Ensembles and Free Energy](./ch40/index.md)**
- **[Chapter 41 · Maximum Entropy](./ch41/index.md)**
- **[Chapter 42 · The Ising Model and Spin Glasses](./ch42/index.md)**
- **[Chapter 43 · Mean Field and Criticality](./ch43/index.md)**
- **[Chapter 44 · Random Matrices](./ch44/index.md)**
- **[Chapter 45 · Stochastic Processes](./ch45/index.md)**
- **[Part 7 Closing](./part7-closing/index.md)**

### Part 8 · Can We Trust It? <span class="dl-vol">Vol. 5</span> {#part8}

- **[Chapter 46 · Attribution and Explanation](./ch46/index.md)**
- **[Chapter 47 · Mechanistic Interpretability](./ch47/index.md)**
- **[Chapter 48 · Adversarial Robustness](./ch48/index.md)**
- **[Chapter 49 · Distribution Shift and Generalization Failure](./ch49/index.md)**
- **[Chapter 50 · Uncertainty](./ch50/index.md)**
- **[Chapter 51 · Fairness and Bias](./ch51/index.md)**
- **[Chapter 52 · Privacy and Memorization](./ch52/index.md)**
- **[Part 8 Closing](./part8-closing/index.md)**

### Part 9 · Scale, Systems, and Alignment <span class="dl-vol">Vol. 5</span> {#part9}

- **[Chapter 53 · The Engineering of Large-Scale Training](./ch53/index.md)**
- **[Chapter 54 · Efficiency](./ch54/index.md)**
- **[Chapter 55 · Adaptation and Alignment](./ch55/index.md)**
- **[Chapter 56 · Evaluation](./ch56/index.md)**
- **[Chapter 57 · Deployment, Risk, and Documentation](./ch57/index.md)**
- **[Part 9 Closing](./part9-closing/index.md)**

### Appendices

- **[Appendix A · Linear Algebra](./apx-a/index.md)**
- **[Appendix B · Probability and Information Theory](./apx-b/index.md)**
- **[Appendix C · Optimization](./apx-c/index.md)**
- **[Appendix D · Differentiation](./apx-d/index.md)**
- **[Appendix E · Probability Inequalities](./apx-e/index.md)**
- **[Appendix F · Frequently Used Closed Forms](./apx-f/index.md)**
- **[Appendix G · Reproducibility Casebook](./apx-g/index.md)**
- **[Appendix H · Power-Law Fitting and Validation Procedures](./apx-h/index.md)**
- **[Appendix I · Notation](./apx-i/index.md)**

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
- December 24, 2026: first complete English edition.

</div>
