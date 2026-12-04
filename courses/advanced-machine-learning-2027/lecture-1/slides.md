---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AML - Lecture 1
download: true
info: |
  ## Advanced Machine Learning Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/advanced-machine-learning-2027/lecture-1-ko/
---

<style>
.dark .slidev-page,
.dark .slidev-layout,
.dark .slide-container,
.dark #slide-content,
.dark .slidev-nav-go-container {
  background: #000000 !important;
}
</style>

<div class="absolute top-0 left-0 right-0 border-t border-gray-300"></div>

<div class="absolute top-4 left-6 flex items-center gap-3">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo.png" class="dark:hidden" style="height: 4rem;" />
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo_dark.png" class="hidden dark:block" style="height: 4rem;" />
</div>

<div class="h-full flex flex-col items-center justify-center text-center px-10" style="padding-top: 4rem;">
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">Advanced Machine Learning</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">Week 01: Course Introduction</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">Wonjun Ko, Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">Assistant Professor</p>
    <p style="margin: 0;">School of AI Convergence</p>
    <p style="margin: 0;">Sungshin Women's University</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">Spring 2027</p>
</div>

---
layout: prism
heading: Course Schedule
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">Course Introduction</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">Preliminaries</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">Probabilistic Distributions</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">Linear Regression Models</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">Linear Classification Models</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">Kernel Methods</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">Midterm Review</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">Midterm Exam</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">Graphical Models</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">Mixture Models</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">Approximate Inference</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">Sampling Methods</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">Continuous Latent Variables</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">Final Review</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">Final Exam</span></p>
  </div>
</div>

---
layout: prism
heading: Who am I?
---

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig_01_01.JPG" style="height: 11rem; border-radius: 4px;" />
</div>

- Education
  - Ph.D. in Brain and Cognitive Engineering (Sep. 2017 ~ Aug. 2022)
    - Ph.D. Dissertation Title: Deep Representation Learning in Biomedicine
  - B.Sc. in Physics (Mar. 2013 ~ Feb. 2017)

- Work Experience
  - Data Scientist (Aug. 2022 ~ Aug. 2023)
    - Senior researcher, R&D/M&T Data Analytics, Data Intelligence, SK hynix Inc.
  - Assistant Professor (Sep. 2023 ~ Current)
    - School of AI Convergence, Sungshin Women's University
    - 수정관 A-704; [e-mail](mailto:wjko@sungshin.ac.kr){style="color:#c2410c;"} | [Website](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline;"}
  
- Research Interests
  - Topological deep learning; Bayesian deep learning
  - 28 papers (16 papers as the main author) in biomedicine-related fields
    - [Google Scholar](https://scholar.google.com/citations?user=mzssJTUAAAAJ&hl=ko&oi=ao){style="color:#4285F4;"} | [ORCiD](https://orcid.org/0000-0001-7496-9007){style="color:#A6CE39;"}
  - New Basic Research Project (Outstanding Young Scientist) Program, National Research Foundation, Ministry of Science and ICT, Korea Government (about $400,000 over three years)

---
layout: prism
heading: What I Studied - Brain Signal Representation
---

<div class="absolute top-0 left-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig0.png" style="height: 23rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig1.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig2.png" style="height: 8rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: What I Studied - Neuroimaging Analysis
---

<div class="absolute top-0 left-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig3.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig5.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-15">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig9.png" style="height: 11.5rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-15">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig4.png" style="height: 11.5rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: What I Studied - Biomedical Data Mining
---

<div class="absolute top-0 left-10">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig6.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-10">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig7.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig8.png" style="height: 12rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-53">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig10.png" style="height: 12rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig12.png" style="height: 12rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: The Course in a Nutshell
---

<div style="margin-top: 1rem;">

- Title: Advanced Machine Learning

<div style="height: 2rem;"></div>

- After finishing this course, students will establish a solid, advanced-level foundation in machine learning algorithms.

<div style="height: 2rem;"></div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aml/aml-2027/PRML_bookcover.jpg" style="float: right; width: 10rem; margin: 0 2rem 0 1.5rem;" />

- Grading will be mainly based on:
  - Two exams (35% for the midterm and 45% for the final exam)
  - Four homeworks (5% for each)
  - Attendance (0%, Note that four or more times absence will automatically result in the F grade)
  - Text: Bishop, Christoper. _Pattern Recognition and Machine Learning_, 2008. 
    - [Free Online PDF Available](https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf)
    - 번역서: 크리스토퍼 비숍. _패턴 인식과 머신 러닝_, 제이펍, 2018.
  - Lecture notes that can be brought to the exam will be provided.

<div style="clear: both;"></div>

</div>

---
layout: prism
heading: "Course Schedule: Two Sessions per Week"
---

<div class="absolute left-10 right-10" style="top: 0; bottom: 0rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: start;">
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W01</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Course Introduction</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Diagnostic Quiz & Math Review</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W02</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Curve Fitting, Probability Theory</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Model Selection, Decision & Information Theory</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W03</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Discrete & Multinomial Variables</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Gaussian Distribution</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W04</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Least Squares & Regularization</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Bias–Variance, Bayesian Regression, Evidence</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W05</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Discriminant Functions</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Probabilistic Models, Laplace Approximation</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W06</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Dual Representation, Kernels, GP Regression</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Maximum Margin Classifiers, SVR</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W07</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Midterm Review I</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Midterm Review II</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W08</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Midterm Exam</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Exam Solutions & Feedback</span></span></div>
  </div>
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W09</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Bayesian Networks, Conditional Independence</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Markov Random Fields, Sum-Product</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W10</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; K-Means, Mixture of Gaussians</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; General EM, K-Means Limit, Bernoulli Mixtures</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W11</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Variational Inference</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Variational Regression, Expectation Propagation</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W12</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Basic Sampling, MCMC</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Detailed Balance, Gibbs, Slice, HMC</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W13</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; PCA, Probabilistic PCA</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Kernel PCA, ICA, Autoencoders</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W14</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Final Review I</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Final Review II</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W15</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; Final Exam</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; Exam Solutions & Feedback</span></span></div>
    <p style="margin: 1.2rem 0 0 0; font-size: 0.85rem; color:#9aa0a6;">Each week has two 90-minute sessions (A and B).</p>
  </div>
</div>

---
layout: prism
heading: Session B
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">Week 01 · Second session (90 min)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">Diagnostic Quiz · Math Review</p>
</div>

---
layout: prism
heading: Diagnostic Quiz
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- Ten short questions on the mathematics this course uses every week: linear algebra, probability, and calculus.

- You have [15 minutes]{.hl}. Work alone, on paper, without notes. The quiz is not graded.

- Afterwards we solve every question together and review the concept behind it.

- Mark each question as solved, unsure, or not solved. The last slide shows where each topic returns, so you know what to review before that week.

---
layout: prism
heading: "Quiz (1/3): Linear Algebra"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- [Q1]{.hl} Find the eigenvalues and normalized eigenvectors of

$$
\mathbf{A}=\begin{pmatrix}2&1\\1&2\end{pmatrix}
$$

- [Q2]{.hl} Compute $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}$ for $\mathbf{x}=(1,-1)^{\top}$. Is $\mathbf{A}$ positive definite? Give a reason.

- [Q3]{.hl} Let $E(\mathbf{w})=\|\mathbf{X}\mathbf{w}-\mathbf{t}\|^2$ for a matrix $\mathbf{X}$ and a vector $\mathbf{t}$. Find the gradient $\nabla_{\mathbf{w}}E$ and the $\mathbf{w}$ at which it vanishes.

---
layout: prism
heading: "Quiz (2/3): Probability"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- [Q4]{.hl} A disease affects 1% of a population. A test detects it with probability 0.9 and gives a false positive with probability 0.05. A person tests positive. What is the probability that they have the disease?

- [Q5]{.hl} A variable $x$ takes the values $0,1,2$ with probabilities $0.5,\,0.3,\,0.2$. Find $\mathbb{E}[x]$ and $\mathrm{var}[x]$.

- [Q6]{.hl} Binary variables have the joint distribution $p(x{=}0,y{=}0)=0.3$, $p(0,1)=0.2$, $p(1,0)=0.3$, $p(1,1)=0.2$. Are $x$ and $y$ independent?

- [Q7]{.hl} If $x\sim\mathcal{N}(1,4)$, what are the mean and the variance of $y=3x+2$?

---
layout: prism
heading: "Quiz (3/3): Calculus and Optimization"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- [Q8]{.hl} The logistic sigmoid is $\sigma(a)=\dfrac{1}{1+e^{-a}}$. Express its derivative $\dfrac{d\sigma}{da}$ in terms of $\sigma$ itself.

- [Q9]{.hl} Maximize $f(x,y)=xy$ subject to the constraint $x+y=2$, using a Lagrange multiplier.

- [Q10]{.hl} A coin lands heads with unknown probability $\mu$. In 10 independent tosses it shows 7 heads. Write the likelihood $p(\mathcal{D}|\mu)$ and find the value $\mu_{\mathrm{ML}}$ that maximizes it.

---
layout: prism
heading: "Review: Eigendecomposition (Q1, Q2)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- An eigenvector keeps its direction under $\mathbf{A}$: $\mathbf{A}\mathbf{u}_i=\lambda_i\mathbf{u}_i$. A real symmetric matrix has real eigenvalues and orthonormal eigenvectors, so $\mathbf{A}=\sum_i\lambda_i\mathbf{u}_i\mathbf{u}_i^{\top}$.

- [Q1]{.hl} $\det(\mathbf{A}-\lambda\mathbf{I})=(2-\lambda)^2-1=0$ gives $\lambda=3$ and $\lambda=1$, with $\mathbf{u}=\frac{1}{\sqrt{2}}(1,1)^{\top}$ and $\frac{1}{\sqrt{2}}(1,-1)^{\top}$.

- $\mathbf{A}$ is [positive definite]{.hl} if $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}>0$ for every $\mathbf{x}\neq\mathbf{0}$. In the eigenbasis $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}=\sum_i\lambda_i(\mathbf{u}_i^{\top}\mathbf{x})^2$, so this holds exactly when all $\lambda_i>0$.

- [Q2]{.hl} $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}=2-1-1+2=2$. One positive value proves nothing by itself; $\mathbf{A}$ is positive definite because both eigenvalues are positive.

<div class="sub-item">

Geometric picture: the level set $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}=1$ is an ellipse whose axes point along $\mathbf{u}_i$ with half-lengths $\lambda_i^{-1/2}$. Covariance matrices are read this way all semester.

</div>

---
layout: prism
heading: "Review: Gradients and Least Squares (Q3)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- The gradient $\nabla_{\mathbf{w}}E$ collects the partial derivatives $\partial E/\partial w_j$. Two rules cover most of this course:

$$
\nabla_{\mathbf{w}}(\mathbf{a}^{\top}\mathbf{w})=\mathbf{a},\qquad \nabla_{\mathbf{w}}(\mathbf{w}^{\top}\mathbf{B}\mathbf{w})=2\mathbf{B}\mathbf{w}\quad(\mathbf{B}\text{ symmetric})
$$

- [Q3]{.hl} Expand $E(\mathbf{w})=\mathbf{w}^{\top}\mathbf{X}^{\top}\mathbf{X}\mathbf{w}-2\mathbf{t}^{\top}\mathbf{X}\mathbf{w}+\mathbf{t}^{\top}\mathbf{t}$ and apply the rules:

$$
\nabla_{\mathbf{w}}E=2\mathbf{X}^{\top}(\mathbf{X}\mathbf{w}-\mathbf{t})=\mathbf{0}\quad\Longrightarrow\quad\mathbf{w}=(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\mathbf{t}
$$

<div class="sub-item">

These are the normal equations. The residual $\mathbf{X}\mathbf{w}-\mathbf{t}$ is orthogonal to every column of $\mathbf{X}$: the fit is the orthogonal projection of $\mathbf{t}$ onto the column space.

</div>

---
layout: prism
heading: "Review: Bayes' Theorem (Q4)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- Everything in probability follows from two rules:

$$
\text{sum rule: }\;p(X)=\sum_Y p(X,Y)\qquad\qquad\text{product rule: }\;p(X,Y)=p(Y|X)\,p(X)
$$

- Combining them gives [Bayes' theorem]{.hl}: $p(Y|X)=\dfrac{p(X|Y)\,p(Y)}{\sum_{Y'}p(X|Y')\,p(Y')}$, that is, posterior $\propto$ likelihood $\times$ prior.

- [Q4]{.hl} With $D$ for the disease and $+$ for a positive test:

$$
p(D|+)=\frac{0.9\times 0.01}{0.9\times 0.01+0.05\times 0.99}=\frac{0.009}{0.0585}\approx 0.154
$$

<div class="sub-item">

The answer is far below 0.9 because the prior is small: most positive tests come from the large healthy group.

</div>

---
layout: prism
heading: "Review: Expectation (Q5, Q6)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- The expectation is the probability-weighted average, and the variance measures the spread around it:

$$
\mathbb{E}[x]=\sum_x p(x)\,x,\qquad \mathrm{var}[x]=\mathbb{E}[(x-\mathbb{E}[x])^2]=\mathbb{E}[x^2]-\mathbb{E}[x]^2
$$

- [Q5]{.hl} $\mathbb{E}[x]=0.3+0.4=0.7$ and $\mathbb{E}[x^2]=0.3+0.8=1.1$, so $\mathrm{var}[x]=1.1-0.49=0.61$.

- $x$ and $y$ are [independent]{.hl} if $p(x,y)=p(x)\,p(y)$ for every pair of values.

- [Q6]{.hl} The marginals are $p(x{=}0)=0.5$ and $p(y{=}0)=0.6$. Every entry factorizes, for example $0.5\times 0.6=0.3$ and $0.5\times 0.4=0.2$, so they are independent.

<div class="sub-item">

Equivalent check: $p(y|x)$ is the same for both values of $x$. Knowing $x$ tells us nothing about $y$.

</div>

---
layout: prism
heading: "Review: The Gaussian Distribution (Q7)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- The Gaussian is fixed by its mean $\mu$ and variance $\sigma^2$:

$$
\mathcal{N}(x|\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\Big\{-\frac{(x-\mu)^2}{2\sigma^2}\Big\}
$$

- A linear function of a Gaussian variable is Gaussian. For $y=ax+b$: $\;\mathbb{E}[y]=a\mu+b$ and $\mathrm{var}[y]=a^2\sigma^2$.

- [Q7]{.hl} $\mathbb{E}[y]=3\times 1+2=5$ and $\mathrm{var}[y]=3^2\times 4=36$, so $y\sim\mathcal{N}(5,36)$.

<div class="sub-item">

A common slip is $\mathrm{var}[y]=3\times 4=12$. The shift $b$ does not change the spread, and the scale $a$ enters squared.

</div>

---
layout: prism
heading: "Review: Chain Rule and the Sigmoid (Q8)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- Chain rule: if $y=f(u)$ and $u=g(a)$, then $\dfrac{dy}{da}=\dfrac{dy}{du}\,\dfrac{du}{da}$.

- [Q8]{.hl} Write $\sigma=u^{-1}$ with $u=1+e^{-a}$:

$$
\frac{d\sigma}{da}=-u^{-2}\cdot(-e^{-a})=\frac{1}{1+e^{-a}}\cdot\frac{e^{-a}}{1+e^{-a}}=\sigma(a)\,\{1-\sigma(a)\}
$$

- The derivative is largest at $a=0$, where it equals $\tfrac{1}{4}$, and vanishes for large $|a|$.

<div class="sub-item">

This identity is why the gradient of the logistic regression error takes the simple form $\sum_n(y_n-t_n)\boldsymbol{\phi}_n$ in Week 5.

</div>

---
layout: prism
heading: "Review: Lagrange Multipliers (Q9)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- To maximize $f(\mathbf{x})$ subject to $g(\mathbf{x})=0$, look for stationary points of the [Lagrangian]{.hl} $L(\mathbf{x},\lambda)=f(\mathbf{x})+\lambda\,g(\mathbf{x})$ with respect to both $\mathbf{x}$ and $\lambda$.

<div class="sub-item">

At the solution $\nabla f$ is parallel to $\nabla g$: moving along the constraint surface cannot increase $f$ any further.

</div>

- [Q9]{.hl} $L=xy+\lambda(x+y-2)$. The stationarity conditions are

$$
\frac{\partial L}{\partial x}=y+\lambda=0,\qquad \frac{\partial L}{\partial y}=x+\lambda=0,\qquad \frac{\partial L}{\partial\lambda}=x+y-2=0
$$

- Hence $x=y=1$, $\lambda=-1$, and the maximum is $f=1$.

---
layout: prism
heading: "Review: Maximum Likelihood (Q10)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- The [likelihood]{.hl} is the probability of the observed data, viewed as a function of the parameter. Maximum likelihood chooses the parameter that makes the data most probable.

- [Q10]{.hl} For independent tosses with 7 heads and 3 tails, $p(\mathcal{D}|\mu)=\mu^{7}(1-\mu)^{3}$.

- It is easier to maximize the logarithm, which has the same maximizer:

$$
\frac{d}{d\mu}\big\{7\ln\mu+3\ln(1-\mu)\big\}=\frac{7}{\mu}-\frac{3}{1-\mu}=0\quad\Longrightarrow\quad\mu_{\mathrm{ML}}=\frac{7}{10}
$$

<div class="sub-item">

With 3 heads in 3 tosses the same rule gives $\mu_{\mathrm{ML}}=1$: the coin would never show tails. This overfitting is the reason we turn to the Bayesian treatment in Week 3.

</div>

---
layout: prism
heading: Check Your Answers with NumPy
---

<PyRunner>

```python
import numpy as np
A = np.array([[2.0, 1.0], [1.0, 2.0]])
lam, U = np.linalg.eigh(A)                                       # Q1: eigenvalues and eigenvectors
print("Q1  eigenvalues:", lam.tolist(), " eigenvectors (columns):", np.round(U, 3).tolist())
x = np.array([1.0, -1.0]); print("Q2  x^T A x =", x @ A @ x, " positive definite:", bool(np.all(lam > 0)))
X = np.array([[1.0, 0.0], [1.0, 1.0], [1.0, 2.0]]); t = np.array([1.0, 2.0, 4.0])
w = np.linalg.solve(X.T @ X, X.T @ t)                            # Q3: normal equations
print("Q3  w =", np.round(w, 3).tolist(), " gradient at w:", np.round(2*X.T @ (X @ w - t), 6).tolist())
pD, sens, fp = 0.01, 0.90, 0.05                                  # Q4: Bayes' theorem
print(f"Q4  p(D|+) = {sens*pD/(sens*pD + fp*(1-pD)):.3f}")
v = np.array([0, 1, 2]); p = np.array([0.5, 0.3, 0.2]); m = p @ v # Q5: mean and variance
print(f"Q5  E[x] = {m:.2f}, var[x] = {p @ v**2 - m**2:.2f}")
P = np.array([[0.3, 0.2], [0.3, 0.2]])                           # Q6: joint table p(x, y)
print("Q6  independent:", bool(np.allclose(P, np.outer(P.sum(1), P.sum(0)))))
s = lambda a: 1/(1 + np.exp(-a)); h = 1e-6                       # Q8: numerical derivative of the sigmoid
print(f"Q8  numerical {(s(0.5+h)-s(0.5-h))/(2*h):.6f}  vs  sigma(1-sigma) {s(0.5)*(1-s(0.5)):.6f}")
```

</PyRunner>

---
layout: prism
heading: Where Each Topic Returns
---

<div style="margin: 1.2rem 0 0 2rem; display: grid; grid-template-columns: 7rem 1fr 1fr; row-gap: 0.75rem; column-gap: 1.5rem; font-size: 1rem;">
  <span style="color:#4a6fa5; font-weight:bold;">Questions</span><span style="color:#4a6fa5; font-weight:bold;">Topic</span><span style="color:#4a6fa5; font-weight:bold;">Where it returns</span>
  <span>Q1–Q2</span><span>Eigendecomposition, positive definiteness</span><span style="color:#9aa0a6;">W03 Gaussian, W06 kernels, W13 PCA</span>
  <span>Q3</span><span>Gradients of vector functions</span><span style="color:#9aa0a6;">W04 least squares, W05 logistic regression</span>
  <span>Q4</span><span>Sum rule, product rule, Bayes' theorem</span><span style="color:#9aa0a6;">Every week from W02</span>
  <span>Q5–Q6</span><span>Expectation, variance, independence</span><span style="color:#9aa0a6;">W02 probability, W09 graphical models</span>
  <span>Q7</span><span>Gaussian distribution</span><span style="color:#9aa0a6;">W03, W04, W06, W11</span>
  <span>Q8</span><span>Chain rule, logistic sigmoid</span><span style="color:#9aa0a6;">W05 classification</span>
  <span>Q9</span><span>Lagrange multipliers</span><span style="color:#9aa0a6;">W06 SVM, W13 PCA</span>
  <span>Q10</span><span>Maximum likelihood</span><span style="color:#9aa0a6;">W02, W03, W10 EM</span>
</div>

---
layout: center
class: text-center
---

# ***Thank you!***
<br></br>

_Contact:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_Website:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
