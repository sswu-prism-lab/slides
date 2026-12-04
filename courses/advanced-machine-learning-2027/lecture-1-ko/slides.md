---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AML - Lecture 1 (KO)
download: true
info: |
  ## Advanced Machine Learning Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/advanced-machine-learning-2027/lecture-1/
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
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">고급 기계학습</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">1주차: 강좌 소개</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">인공지능융합학부</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">2027년 봄학기</p>
</div>

---
layout: prism
heading: 강좌 일정
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">강좌 소개</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">예비 지식</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">확률 분포</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">선형 회귀 모델</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">선형 분류 모델</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">커널 방법론</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">중간고사 복습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">중간고사</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">그래프 모델</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">혼합 모델</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">근사 추론</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">샘플링 기법</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">연속 잠재 변수</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">기말고사 복습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">기말고사</span></p>
  </div>
</div>

---
layout: prism
heading: 강의자 소개
---

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig_01_01.JPG" style="height: 11rem; border-radius: 4px;" />
</div>

- 학력
  - 뇌인지공학 박사 (2017. 9 ~ 2022. 8)
    - 박사 학위 논문: Deep Representation Learning in Biomedicine
  - 물리학 학사 (2013. 3 ~ 2017. 2)

- 경력
  - 데이터 사이언티스트 (2022. 8 ~ 2023. 8)
    - 선임연구원, R&D/M&T Data Analytics, Data Intelligence, SK hynix Inc.
  - 조교수 (2023. 9 ~ 현재)
    - 성신여자대학교 인공지능융합학부
    - 수정관 A-704; [이메일](mailto:wjko@sungshin.ac.kr){style="color:#c2410c;"} | [웹사이트](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline;"}
  
- 연구 관심사
  - 위상 딥러닝(topological deep learning), 베이지안 딥러닝
  - 생의학 관련 분야 논문 28편 (주저자 16편)
    - [Google Scholar](https://scholar.google.com/citations?user=mzssJTUAAAAJ&hl=ko&oi=ao){style="color:#4285F4;"} | [ORCiD](https://orcid.org/0000-0001-7496-9007){style="color:#A6CE39;"}
  - 과학기술정보통신부·한국연구재단 우수신진연구 사업 (3년간 약 40만 달러)

---
layout: prism
heading: 연구 분야 - 뇌 신호 표현 학습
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
heading: 연구 분야 - 뇌영상 분석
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
heading: 연구 분야 - 생의학 데이터 마이닝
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
heading: 강좌 개요
---

<div style="margin-top: 1rem;">

- 과목명: 고급 기계학습

<div style="height: 2rem;"></div>

- 이 강좌를 마치면 기계학습 알고리즘에 대한 탄탄한 고급 수준의 기초를 갖추게 됩니다.

<div style="height: 2rem;"></div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aml/aml-2027/PRML_bookcover.jpg" style="float: right; width: 10rem; margin: 0 2rem 0 1.5rem;" />

- 성적은 주로 다음을 기준으로 평가합니다:
  - 시험 2회 (중간고사 35%, 기말고사 45%)
  - 과제 4회 (각 5%)
  - 출석 (0%, 단 4회 이상 결석하면 자동으로 F 학점 처리)
  - 교재: Bishop, Christoper. _Pattern Recognition and Machine Learning_, 2008. 
    - [무료 온라인 PDF 제공](https://www.microsoft.com/en-us/research/wp-content/uploads/2006/01/Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf)
    - 번역서: 크리스토퍼 비숍. _패턴 인식과 머신 러닝_, 제이펍, 2018.
  - 시험에 지참할 수 있는 강의노트를 제공합니다.

<div style="clear: both;"></div>

</div>

---
layout: prism
heading: "강좌 일정: 주 2회 수업"
---

<div class="absolute left-10 right-10" style="top: 0; bottom: 0rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: start;">
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W01</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 강좌 소개</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 진단 퀴즈와 수학 복습</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W02</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 곡선 피팅, 확률론</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 모델 선택, 결정 이론, 정보 이론</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W03</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 이산 변수와 다항 변수</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 가우시안 분포</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W04</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 최소제곱과 정규화</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 편향–분산, 베이지안 회귀, 증거 근사</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W05</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 판별 함수</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 확률적 모델, 라플라스 근사</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W06</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 듀얼 표현, 커널, 가우시안 과정 회귀</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 최대 마진 분류기, SVR</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W07</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 중간고사 복습 I</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 중간고사 복습 II</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W08</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 중간고사</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 시험 해설과 피드백</span></span></div>
  </div>
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W09</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 베이지안 네트워크, 조건부 독립</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 마르코프 무작위장, 합-곱 알고리즘</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W10</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; K-평균, 가우시안 혼합</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 일반적인 EM, K-평균 극한, 베르누이 혼합</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W11</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 변분 추론</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 변분 회귀, 기대 전파</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W12</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 기본 샘플링, MCMC</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 상세 균형, 기브스, 조각 샘플링, HMC</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W13</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; PCA, 확률적 PCA</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 커널 PCA, ICA, 오토인코더</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W14</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 기말고사 복습 I</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 기말고사 복습 II</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W15</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 기말고사</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 시험 해설과 피드백</span></span></div>
    <p style="margin: 1.2rem 0 0 0; font-size: 0.85rem; color:#9aa0a6;">매주 90분 수업이 두 번(A, B) 있습니다.</p>
  </div>
</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">1주차 · 둘째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">진단 퀴즈 · 수학 복습</p>
</div>

---
layout: prism
heading: 진단 퀴즈
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 이 강좌에서 매주 쓰는 수학에 대한 짧은 문제 10개입니다: 선형대수, 확률, 미적분.

- 시간은 [15분]{.hl}입니다. 자료 없이 혼자 종이에 풀어 보세요. 성적에는 반영되지 않습니다.

- 풀이 시간이 끝나면 모든 문항을 함께 풀면서 그 뒤에 있는 개념을 복습합니다.

- 문항마다 "풀었음, 확실하지 않음, 못 풀었음"을 표시해 두세요. 마지막 슬라이드에 각 주제가 다시 나오는 주차가 있으니, 그 전에 무엇을 복습할지 알 수 있습니다.

---
layout: prism
heading: "퀴즈 (1/3): 선형대수"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- [Q1]{.hl} 다음 행렬의 고윳값과 정규화된 고유벡터를 구하세요.

$$
\mathbf{A}=\begin{pmatrix}2&1\\1&2\end{pmatrix}
$$

- [Q2]{.hl} $\mathbf{x}=(1,-1)^{\top}$에 대해 $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}$를 계산하세요. $\mathbf{A}$는 양의 정부호입니까? 이유를 쓰세요.

- [Q3]{.hl} 행렬 $\mathbf{X}$와 벡터 $\mathbf{t}$에 대해 $E(\mathbf{w})=\|\mathbf{X}\mathbf{w}-\mathbf{t}\|^2$라 할 때, 기울기 $\nabla_{\mathbf{w}}E$와 그것이 0이 되는 $\mathbf{w}$를 구하세요.

---
layout: prism
heading: "퀴즈 (2/3): 확률"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- [Q4]{.hl} 어떤 질병의 유병률이 1%입니다. 검사는 환자를 0.9의 확률로 찾아내고, 건강한 사람을 0.05의 확률로 양성으로 판정합니다. 어떤 사람이 양성 판정을 받았을 때 실제로 질병이 있을 확률은 얼마입니까?

- [Q5]{.hl} 변수 $x$가 값 $0,1,2$를 확률 $0.5,\,0.3,\,0.2$로 가집니다. $\mathbb{E}[x]$와 $\mathrm{var}[x]$를 구하세요.

- [Q6]{.hl} 이진 변수의 결합 분포가 $p(x{=}0,y{=}0)=0.3$, $p(0,1)=0.2$, $p(1,0)=0.3$, $p(1,1)=0.2$입니다. $x$와 $y$는 독립입니까?

- [Q7]{.hl} $x\sim\mathcal{N}(1,4)$일 때 $y=3x+2$의 평균과 분산은 얼마입니까?

---
layout: prism
heading: "퀴즈 (3/3): 미적분과 최적화"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- [Q8]{.hl} 로지스틱 시그모이드는 $\sigma(a)=\dfrac{1}{1+e^{-a}}$입니다. 도함수 $\dfrac{d\sigma}{da}$를 $\sigma$ 자신으로 표현하세요.

- [Q9]{.hl} 제약 조건 $x+y=2$ 아래에서 $f(x,y)=xy$를 라그랑주 승수를 이용해 최대화하세요.

- [Q10]{.hl} 동전의 앞면이 나올 확률 $\mu$를 모릅니다. 독립적으로 10번 던져 앞면이 7번 나왔습니다. 가능도 $p(\mathcal{D}|\mu)$를 쓰고, 이를 최대화하는 $\mu_{\mathrm{ML}}$을 구하세요.

---
layout: prism
heading: "복습: 고유분해 (Q1, Q2)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 고유벡터는 $\mathbf{A}$를 곱해도 방향이 유지됩니다: $\mathbf{A}\mathbf{u}_i=\lambda_i\mathbf{u}_i$. 실수 대칭 행렬은 고윳값이 실수이고 고유벡터가 정규직교하므로 $\mathbf{A}=\sum_i\lambda_i\mathbf{u}_i\mathbf{u}_i^{\top}$입니다.

- [Q1]{.hl} $\det(\mathbf{A}-\lambda\mathbf{I})=(2-\lambda)^2-1=0$에서 $\lambda=3$, $\lambda=1$이고, 고유벡터는 $\frac{1}{\sqrt{2}}(1,1)^{\top}$, $\frac{1}{\sqrt{2}}(1,-1)^{\top}$입니다.

- 모든 $\mathbf{x}\neq\mathbf{0}$에 대해 $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}>0$이면 $\mathbf{A}$는 [양의 정부호(positive definite)]{.hl}입니다. 고유기저에서 $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}=\sum_i\lambda_i(\mathbf{u}_i^{\top}\mathbf{x})^2$이므로, 모든 $\lambda_i>0$일 때에만 성립합니다.

- [Q2]{.hl} $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}=2-1-1+2=2$. 한 벡터에서 양수라는 것만으로는 증명이 되지 않습니다. 두 고윳값이 모두 양수이므로 $\mathbf{A}$는 양의 정부호입니다.

<div class="sub-item">

기하학적 그림: 등위선 $\mathbf{x}^{\top}\mathbf{A}\mathbf{x}=1$은 축이 $\mathbf{u}_i$ 방향이고 반축 길이가 $\lambda_i^{-1/2}$인 타원입니다. 이번 학기 내내 공분산 행렬을 이렇게 읽습니다.

</div>

---
layout: prism
heading: "복습: 기울기와 최소제곱 (Q3)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 기울기 $\nabla_{\mathbf{w}}E$는 편도함수 $\partial E/\partial w_j$를 모은 벡터입니다. 이 강좌의 대부분은 두 가지 규칙으로 해결됩니다:

$$
\nabla_{\mathbf{w}}(\mathbf{a}^{\top}\mathbf{w})=\mathbf{a},\qquad \nabla_{\mathbf{w}}(\mathbf{w}^{\top}\mathbf{B}\mathbf{w})=2\mathbf{B}\mathbf{w}\quad(\mathbf{B}\text{: 대칭})
$$

- [Q3]{.hl} $E(\mathbf{w})=\mathbf{w}^{\top}\mathbf{X}^{\top}\mathbf{X}\mathbf{w}-2\mathbf{t}^{\top}\mathbf{X}\mathbf{w}+\mathbf{t}^{\top}\mathbf{t}$로 전개하고 규칙을 적용합니다:

$$
\nabla_{\mathbf{w}}E=2\mathbf{X}^{\top}(\mathbf{X}\mathbf{w}-\mathbf{t})=\mathbf{0}\quad\Longrightarrow\quad\mathbf{w}=(\mathbf{X}^{\top}\mathbf{X})^{-1}\mathbf{X}^{\top}\mathbf{t}
$$

<div class="sub-item">

이것이 정규 방정식입니다. 잔차 $\mathbf{X}\mathbf{w}-\mathbf{t}$는 $\mathbf{X}$의 모든 열과 직교합니다. 즉 적합값은 $\mathbf{t}$를 열공간에 정사영한 것입니다.

</div>

---
layout: prism
heading: "복습: 베이즈 정리 (Q4)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 확률의 모든 계산은 두 가지 법칙에서 나옵니다:

$$
\text{합의 법칙: }\;p(X)=\sum_Y p(X,Y)\qquad\qquad\text{곱의 법칙: }\;p(X,Y)=p(Y|X)\,p(X)
$$

- 둘을 결합하면 [베이즈 정리(Bayes' theorem)]{.hl}가 됩니다: $p(Y|X)=\dfrac{p(X|Y)\,p(Y)}{\sum_{Y'}p(X|Y')\,p(Y')}$. 즉 사후 확률 $\propto$ 가능도 $\times$ 사전 확률입니다.

- [Q4]{.hl} 질병을 $D$, 양성 판정을 $+$라 하면:

$$
p(D|+)=\frac{0.9\times 0.01}{0.9\times 0.01+0.05\times 0.99}=\frac{0.009}{0.0585}\approx 0.154
$$

<div class="sub-item">

답이 0.9보다 훨씬 작은 이유는 사전 확률이 작기 때문입니다. 양성 판정의 대부분은 수가 많은 건강한 집단에서 나옵니다.

</div>

---
layout: prism
heading: "복습: 기댓값 (Q5, Q6)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 기댓값은 확률로 가중한 평균이고, 분산은 그 주변으로 퍼진 정도입니다:

$$
\mathbb{E}[x]=\sum_x p(x)\,x,\qquad \mathrm{var}[x]=\mathbb{E}[(x-\mathbb{E}[x])^2]=\mathbb{E}[x^2]-\mathbb{E}[x]^2
$$

- [Q5]{.hl} $\mathbb{E}[x]=0.3+0.4=0.7$, $\mathbb{E}[x^2]=0.3+0.8=1.1$이므로 $\mathrm{var}[x]=1.1-0.49=0.61$입니다.

- 모든 값의 쌍에 대해 $p(x,y)=p(x)\,p(y)$이면 $x$와 $y$는 [독립(independent)]{.hl}입니다.

- [Q6]{.hl} 주변 확률은 $p(x{=}0)=0.5$, $p(y{=}0)=0.6$입니다. $0.5\times 0.6=0.3$, $0.5\times 0.4=0.2$처럼 모든 항이 인수분해되므로 독립입니다.

<div class="sub-item">

같은 확인 방법: $p(y|x)$가 $x$의 두 값에서 같습니다. $x$를 알아도 $y$에 대해 알게 되는 것이 없습니다.

</div>

---
layout: prism
heading: "복습: 가우시안 분포 (Q7)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 가우시안은 평균 $\mu$와 분산 $\sigma^2$으로 정해집니다:

$$
\mathcal{N}(x|\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\Big\{-\frac{(x-\mu)^2}{2\sigma^2}\Big\}
$$

- 가우시안 변수의 선형 함수도 가우시안입니다. $y=ax+b$이면 $\;\mathbb{E}[y]=a\mu+b$, $\mathrm{var}[y]=a^2\sigma^2$입니다.

- [Q7]{.hl} $\mathbb{E}[y]=3\times 1+2=5$, $\mathrm{var}[y]=3^2\times 4=36$이므로 $y\sim\mathcal{N}(5,36)$입니다.

<div class="sub-item">

흔한 실수는 $\mathrm{var}[y]=3\times 4=12$입니다. 이동 $b$는 퍼진 정도를 바꾸지 않고, 배율 $a$는 제곱으로 들어갑니다.

</div>

---
layout: prism
heading: "복습: 연쇄 법칙과 시그모이드 (Q8)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 연쇄 법칙: $y=f(u)$, $u=g(a)$이면 $\dfrac{dy}{da}=\dfrac{dy}{du}\,\dfrac{du}{da}$입니다.

- [Q8]{.hl} $u=1+e^{-a}$로 두고 $\sigma=u^{-1}$로 쓰면:

$$
\frac{d\sigma}{da}=-u^{-2}\cdot(-e^{-a})=\frac{1}{1+e^{-a}}\cdot\frac{e^{-a}}{1+e^{-a}}=\sigma(a)\,\{1-\sigma(a)\}
$$

- 도함수는 $a=0$에서 $\tfrac{1}{4}$로 가장 크고, $|a|$가 크면 0에 가까워집니다.

<div class="sub-item">

이 항등식 덕분에 5주차의 로지스틱 회귀 오차의 기울기가 $\sum_n(y_n-t_n)\boldsymbol{\phi}_n$이라는 간단한 형태가 됩니다.

</div>

---
layout: prism
heading: "복습: 라그랑주 승수 (Q9)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- $g(\mathbf{x})=0$이라는 제약 아래에서 $f(\mathbf{x})$를 최대화하려면, [라그랑주 함수(Lagrangian)]{.hl} $L(\mathbf{x},\lambda)=f(\mathbf{x})+\lambda\,g(\mathbf{x})$의 $\mathbf{x}$와 $\lambda$ 모두에 대한 정류점을 찾습니다.

<div class="sub-item">

해에서는 $\nabla f$가 $\nabla g$와 평행합니다. 제약 곡면을 따라 움직여서는 $f$를 더 키울 수 없다는 뜻입니다.

</div>

- [Q9]{.hl} $L=xy+\lambda(x+y-2)$. 정류 조건은 다음과 같습니다:

$$
\frac{\partial L}{\partial x}=y+\lambda=0,\qquad \frac{\partial L}{\partial y}=x+\lambda=0,\qquad \frac{\partial L}{\partial\lambda}=x+y-2=0
$$

- 따라서 $x=y=1$, $\lambda=-1$이고 최댓값은 $f=1$입니다.

---
layout: prism
heading: "복습: 최대 가능도 (Q10)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- [가능도(likelihood)]{.hl}는 관측된 데이터의 확률을 매개변수의 함수로 본 것입니다. 최대 가능도는 데이터가 나올 확률을 가장 크게 하는 매개변수를 고릅니다.

- [Q10]{.hl} 독립적인 시행에서 앞면 7번, 뒷면 3번이므로 $p(\mathcal{D}|\mu)=\mu^{7}(1-\mu)^{3}$입니다.

- 최대점이 같은 로그를 최대화하는 편이 쉽습니다:

$$
\frac{d}{d\mu}\big\{7\ln\mu+3\ln(1-\mu)\big\}=\frac{7}{\mu}-\frac{3}{1-\mu}=0\quad\Longrightarrow\quad\mu_{\mathrm{ML}}=\frac{7}{10}
$$

<div class="sub-item">

3번 던져 3번 모두 앞면이면 같은 규칙으로 $\mu_{\mathrm{ML}}=1$이 됩니다. 뒷면이 절대 나오지 않는다는 결론입니다. 이 과적합 때문에 3주차에 베이지안 접근을 다룹니다.

</div>

---
layout: prism
heading: NumPy로 답 확인하기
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
heading: 각 주제가 다시 나오는 주차
---

<div style="margin: 1.2rem 0 0 2rem; display: grid; grid-template-columns: 6rem 1fr 1fr; row-gap: 0.75rem; column-gap: 1.5rem; font-size: 1rem;">
  <span style="color:#4a6fa5; font-weight:bold;">문항</span><span style="color:#4a6fa5; font-weight:bold;">주제</span><span style="color:#4a6fa5; font-weight:bold;">다시 나오는 주차</span>
  <span>Q1–Q2</span><span>고유분해, 양의 정부호</span><span style="color:#9aa0a6;">W03 가우시안, W06 커널, W13 PCA</span>
  <span>Q3</span><span>벡터 함수의 기울기</span><span style="color:#9aa0a6;">W04 최소제곱, W05 로지스틱 회귀</span>
  <span>Q4</span><span>합의 법칙, 곱의 법칙, 베이즈 정리</span><span style="color:#9aa0a6;">W02부터 매주</span>
  <span>Q5–Q6</span><span>기댓값, 분산, 독립</span><span style="color:#9aa0a6;">W02 확률론, W09 그래프 모델</span>
  <span>Q7</span><span>가우시안 분포</span><span style="color:#9aa0a6;">W03, W04, W06, W11</span>
  <span>Q8</span><span>연쇄 법칙, 로지스틱 시그모이드</span><span style="color:#9aa0a6;">W05 분류</span>
  <span>Q9</span><span>라그랑주 승수</span><span style="color:#9aa0a6;">W06 SVM, W13 PCA</span>
  <span>Q10</span><span>최대 가능도</span><span style="color:#9aa0a6;">W02, W03, W10 EM</span>
</div>

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
