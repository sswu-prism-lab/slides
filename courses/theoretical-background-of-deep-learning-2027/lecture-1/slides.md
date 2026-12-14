---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 1
download: true
info: |
  ## 딥러닝의 이론적 배경 특강 슬라이드
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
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
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">딥러닝의 이론적 배경</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">1주차: 학습의 정식화와 함수 근사</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">AI융합학과</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">대학원 특강</p>
</div>

---
layout: prism
heading: 특강 일정
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">학습의 정식화와 함수 근사</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">손실 함수의 기원</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">경사 기반 최적화와 지형</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">자동미분과 초기화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">신호 전파, 정규화, 잔차</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">정칙화, 합성곱과 순환</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">어텐션과 트랜스포머</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">상태공간 모델과 그래프</span></p>
  </div>
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">표현과 자기지도 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">잠재변수와 변분 추론</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">점수 기반 모델과 확산</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">고전 이론의 한계</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">암묵적 정칙화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">게으른 학습과 특징 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">자유 에너지, 확률 과정, 불확실성</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W16</span> <span style="color:#9aa0a6;">귀속과 강건성, 종합</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위험과 경험적 위험 (1.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">베이즈 최적 예측기 (1.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가설 공간과 귀납 편향 (1.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">공짜 점심은 없다 (1.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">오차의 삼분할 (1.6절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">보편 근사 정리 (1.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정리가 말하지 않는 것 (1.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">깊이가 주는 표현 효율 (1.8절)</p>
  </div>
</div>

---
layout: prism
heading: 특강 운영
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 교재는 『딥러닝의 이론적 배경』입니다. 주 2회, 회당 75분, 16주 동안 32회를 진행합니다.

- 한 회는 다음 순서로 진행합니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.82em;">

| 시간 | 내용 |
|---|---|
| 5분 | 미리 받은 질문에 답합니다. |
| 50분 | 강의: 문제 설정과 유도 한두 개 |
| 15분 | 문제 풀이: 한 문항을 그 자리에서 풀고 한 명이 설명합니다. |
| 5분 | 정리와 다음 회 예고 (B회차에는 실험 보고 한 건) |

</div>

- 강의 전에는 장의 도입부만 읽습니다. 강의 뒤에 필수 절을 정독하고 질문 하나를 제출합니다.

---
layout: prism
heading: 책의 세 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- [어떻게 만드는가]{.hl} (1–5부): 학습이라는 문제, 신호의 흐름, 구조, 표현, 생성 모델

- [왜 작동하는가]{.hl} (6–7부): 일반화와 학습 동역학, 통계물리의 렌즈

- [믿을 수 있는가]{.hl} (8–9부): 신뢰성, 규모와 시스템, 정렬

<div class="sub-item">

이번 주는 1부의 첫 장입니다. 학습을 최적화 문제로 적고, 그 문제에서 줄일 수 있는 것과 줄일 수 없는 것을 나눕니다.

</div>

- 강의에서는 주장마다 [정리]{.hl}인지 [경험칙]{.hl}인지를 구분해서 말합니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 위험과 경험적 위험은 무엇이 다르며, 독립항등분포 가정은 무엇을 보장합니까?

- 가설 공간에 제약이 없고 데이터가 무한하며 최적화가 완벽해도 위험이 $0$이 되지 않는 이유는 무엇입니까?

- 데이터가 정하지 못하는 선택은 무엇이 정합니까?

- 초과 위험의 세 항은 각각 어떤 자원에 반응합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">데이터 생성 분포와 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 최적 예측기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가설 공간과 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">공짜 점심은 없다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오차의 삼분할</span></p>
</div>
</div>

---
layout: prism
heading: 데이터 생성 분포와 위험 (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- [데이터 생성 분포(data-generating distribution)]{.hl}는 $\mathcal{X}\times\mathcal{Y}$ 위의 확률 측도 $p$이며, 관측은 모두 $(x_i,y_i)\sim p(x,y)$입니다.

<div class="sub-item">

$p(x,y)=p(x)\,p(y|x)$입니다. $y$가 $x$의 함수일 필요는 없습니다. $p$는 관측 대상이 아니라 가정입니다.

</div>

- [손실 함수(loss function)]{.hl} $\ell:\mathcal{A}\times\mathcal{Y}\to\mathbb{R}_{\geq 0}$는 정답이 $y$일 때 $a$를 예측한 벌점입니다.

- [위험(risk)]{.hl}은 예측기 $f:\mathcal{X}\to\mathcal{A}$의 기대 손실입니다:

$$
R(f)\triangleq \mathbb{E}_{(x,y)\sim p}[\ell(f(x),y)]
$$

<div class="sub-item">

$R$은 함수 $f$를 받아 실수를 내는 범함수이며, $f$뿐 아니라 $(p,\ell)$에도 의존합니다.

</div>

---
layout: prism
heading: 데이터 생성 분포와 위험 (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

- $p$를 모르므로 표본 $S_n$으로 [경험적 위험(empirical risk)]{.hl}을 계산합니다:

$$
\hat{R}_n(f)\triangleq \frac{1}{n}\sum_{i=1}^{n}\ell(f(x_i),y_i)
$$

- [독립항등분포(i.i.d.) 가정]{.hl}은 세 명제를 담고 있습니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.76em;">

| | 주장 | 담당 | 깨지면 |
|---|---|---|---|
| (A) | 항등분포 | 불편성 | $\hat{R}$이 엉뚱한 값을 겨냥합니다. |
| (B) | 독립성 | 분산 $1/n$ | 겨냥은 맞으나 폭이 줄지 않습니다. |
| (C&#41; | 시험 분포 $\sim p$ | 유효 범위 | 미래에 대한 진술이 아니게 됩니다. |

</div>

- 학습이란 $\min_{f\in\mathcal{H}}\hat{R}_n(f)$을 풀고서 $R(f)$가 작기를 바라는 것입니다.

---
layout: prism
heading: 데이터 생성 분포와 위험 (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (정리 1.1.1) $f$가 $S_n$과 무관하게 정해져 있으면 $\mathbb{E}[\hat{R}_n(f)]=R(f)$입니다.

<div class="sub-item">

증명은 기댓값의 선형성만 씁니다. 독립성은 분산 $\operatorname{Var}[\hat{R}_n(f)]=\sigma^2(f)/n$에서 처음 필요합니다.

</div>

- (정리 1.1.2) 같은 표본으로 고른 $\hat f_n\in\arg\min_{f\in\mathcal{H}}\hat{R}_n(f)$에 대해서는 [낙관 편향]{.hl}이 생깁니다:

$$
\mathbb{E}[\hat{R}_n(\hat f_n)]=\mathbb{E}\big[\min_{f\in \mathcal{H}}\hat{R}_n(f)\big]\leq\min_{f\in \mathcal{H}} R(f)\leq\mathbb{E}[R(\hat f_n)]
$$

<div class="sub-item">

기댓값과 최소화는 교환되지 않습니다.

</div>

- 참 위험이 모두 $r$인 후보 $M$개 가운데 고르면 편향은 대략 $\sigma\sqrt{2\log M/n}$ 이하입니다.

<div class="sub-item">

$r=0.5$, $\sigma=0.5$, $M=1000$, $n=100$이면 약 $0.186$입니다. 정보가 없는 후보에서 골랐는데 학습 정확도가 $69\%$까지 나올 수 있습니다.

</div>

---
layout: prism
heading: 데이터 생성 분포와 위험 (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 어느 $f$가 뽑힐지 모르므로 $\mathcal{H}$의 모든 $f$에 대해 동시에 성립하는 [균등 보장(uniform guarantee)]{.hl}이 필요합니다.

- (명제 1.1.3) $|\mathcal{H}|=M$이고 $\ell\in[0,1]$이며 표본이 i.i.d.이면

$$
\mathbb{P}\Big(\sup_{f\in \mathcal{H}}|\hat{R}_n(f) - R(f)| \geq t\Big)\leq 2M e^{-2nt^2}
$$

<div class="sub-item">

각 $f$에 호에프딩 부등식을 쓰고 합집합 경계로 묶습니다.

</div>

- 따라서 확률 $1-\delta$ 이상으로

$$
R(\hat{f}_n)-\min_{f\in \mathcal{H}}R(f)\leq 2\sqrt{\frac{\log(2M/\delta)}{2n}}
$$

<div class="sub-item">

표본이 상관되어 있으면 $n$ 대신 유효 표본 수 $n_\mathrm{eff}=n/(1+(n-1)\bar\rho)$로 읽습니다. 이것은 정리가 아니라 경험칙입니다.

</div>

---
layout: prism
heading: "실험: 선택이 만드는 낙관 편향"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
n, trials = 100, 200          # 표본 수, 반복 횟수
print("참 위험은 모든 후보에서 0.500")
for M in [1, 10, 100, 1000]:  # 후보 수 (예측이 레이블과 무관)
    err = rng.binomial(n, 0.5, size=(trials, M)) / n  # 후보별 학습 오차
    best = err.min(axis=1).mean()             # 고른 후보의 학습 오차
    bound = 0.5 * np.sqrt(2 * np.log(M) / n)  # 편향의 상한
    print(f"M={M:5d}  고른 후보의 학습 오차 = {best:.3f}  편향 상한 = {bound:.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 생성 분포와 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">베이즈 최적 예측기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가설 공간과 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">공짜 점심은 없다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오차의 삼분할</span></p>
</div>
</div>

---
layout: prism
heading: 베이즈 최적 예측기 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 탑 성질로 위험을 입력별로 나눕니다. [조건부 위험(conditional risk)]{.hl}은 $r(a; x)\triangleq\mathbb{E}_{y\sim p(\cdot\mid x)}[\ell(a, y)]$입니다:

$$
R(f)=\mathbb{E}_x[r(f(x);x)],\qquad \inf_{f\in\mathcal{F}} R(f) = \mathbb{E}_x\big[\inf_{a\in\mathcal{A}} r(a; x)\big]
$$

<div class="sub-item">

둘째 식이 정리 1.2.1입니다. $\mathcal{F}$는 모든 가측 함수의 집합이므로 입력마다 따로 최소화할 수 있습니다.

</div>

- [베이즈 최적 예측기]{.hl} $f^*(x)\in\arg\min_{a} \mathbb{E}[\ell(a, y)|x]$의 위험 $R^*\triangleq R(f^*)$가 [베이즈 위험(Bayes risk)]{.hl}입니다.

<div class="sub-item">

$f^*$와 $R^*$는 $p$와 $\ell$만의 함수입니다. 가설 공간, 데이터 수, 최적화 알고리즘과 무관합니다.

</div>

- [초과 위험(excess risk)]{.hl} $\mathcal{E}(f)\triangleq R(f)-R^*$로 모든 위험을 하한으로부터의 거리로 잽니다.

---
layout: prism
heading: 베이즈 최적 예측기 (2/3)
---

<div style="display:grid; grid-template-columns: 1.7fr 1fr; gap: 1.5rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 제곱오차 (정리 1.2.2): $f^*(x)=\mathbb{E}[y|x]$이고 $R^*=\mathbb{E}_x[\operatorname{Var}[y|x]]$입니다.

- 절대오차 (정리 1.2.3): $f^*(x)$는 조건부 중앙값입니다.

- 0-1 손실 (정리 1.2.4): $\eta_k(x)\triangleq p(y=k|x)$일 때 $f^*(x)\in\arg\max_k\eta_k(x)$이고 $R^*=1-\mathbb{E}_x[\max_k\eta_k(x)]$입니다.

<div class="sub-item">

손실을 고르는 것은 $p(y|x)$의 어느 요약을 예측할지 고르는 것입니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch01-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 13rem;" />

</div>
</div>

---
layout: prism
heading: 베이즈 최적 예측기 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 사전확률이 같고 $x|y=k\sim\mathcal{N}(\mu_k,\sigma^2)$이면 로그우도비가 $x$의 일차식이 됩니다:

$$
\log\frac{p(x|y=1)}{p(x|y=0)}=\frac{\mu_1-\mu_0}{\sigma^2}\Big(x-\frac{\mu_0+\mu_1}{2}\Big)
$$

- 따라서 $f^*(x)=\mathbb{1}\{x>(\mu_0+\mu_1)/2\}$이고, 분리도 $d\triangleq(\mu_1-\mu_0)/\sigma$에 대해

$$
R^*=\Phi(-d/2)
$$

<div class="sub-item">

$R^*=0$은 $y$가 $x$의 결정론적 함수일 때뿐입니다. 그 밖에는 조건부 분포의 퍼짐만큼 남습니다.

</div>

- (정리 1.2.6) 입력에서 정보를 버리면 $R^*$는 작아지지 않습니다. 하한은 표현 $\mathcal{X}$를 고정한 뒤에야 정의됩니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 생성 분포와 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 최적 예측기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가설 공간과 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">공짜 점심은 없다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오차의 삼분할</span></p>
</div>
</div>

---
layout: prism
heading: 가설 공간과 귀납 편향 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- [가설 공간(hypothesis space)]{.hl} $\mathcal{H}=\{f_\theta:\theta\in\Theta\}\subseteq\mathcal{F}$ 안에서 함수를 고릅니다.

<div class="sub-item">

$\theta\mapsto f_\theta$는 단사가 아닐 수 있습니다(치환 대칭, 척도 대칭). $\Theta$의 크기로 $\mathcal{H}$의 크기를 재면 안 됩니다.

</div>

- [도달 가능 집합(reachable set)]{.hl} $\mathcal{H}_\mathrm{reach}(A,p,n)$은 알고리즘 $A$의 출력이 놓일 수 있는 함수들입니다. $\mathcal{H}_\mathrm{reach}\subseteq\mathcal{H}$입니다.

- 선형 모델, 제곱오차, $w_0=0$에서 출발한 경사하강의 경우:

<div class="sub-item">

(명제 1.4.1) 모든 $t$에 대해 $w_t\in\operatorname{row}(X)$입니다.

</div>

<div class="sub-item">

(명제 1.4.2) 보간해로 수렴하면 그 해는 최소 $\ell_2$ 노름 보간해입니다.

</div>

- $n<d$이면 $\mathcal{H}$에는 보간해가 무한히 많지만 알고리즘은 그 가운데 하나만 줍니다.

---
layout: prism
heading: 가설 공간과 귀납 편향 (2/3)
---

<div style="display:grid; grid-template-columns: 1fr 1.1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- $f_\mathcal{H}$는 $\mathcal{H}$의 최선, $f_\mathrm{re}$는 도달 가능 집합의 최선입니다. 식 (1.4):

$$
\begin{aligned}
R(\hat{f}_n)-R^*=&\underbrace{[R(\hat{f}_n)-R(f_\mathrm{re})]}_{\text{추정 오차}}\\
&+\underbrace{[R(f_\mathrm{re})-R(f_\mathcal{H})]}_{\text{최적화 오차}}\\
&+\underbrace{[R(f_\mathcal{H})-R^*]}_{\text{근사 오차}}
\end{aligned}
$$

- (정리 1.4.3) 이 기준점에서는 세 항이 모두 비음입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch01-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 19rem;" />

</div>
</div>

---
layout: prism
heading: 가설 공간과 귀납 편향 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- [귀납 편향(inductive bias)]{.hl}은 학습 절차 $(\mathcal{H},\ell,A)$에서 데이터가 정하지 못하는 선택을 정하는 설계 요소입니다.

- 세 점 $(-1,0)$, $(0,1)$, $(1,3)$을 제곱오차로 맞춥니다.

<div class="sub-item">

차수 2: $\hat f_2(x)=1+\tfrac{3}{2}x+\tfrac{1}{2}x^2$로 유일합니다.

</div>

<div class="sub-item">

차수 3: $\hat f_3^{(t)}(x)=1+(\tfrac{3}{2}-t)x+\tfrac{1}{2}x^2+tx^3$가 모든 $t$에서 $\hat R_3=0$입니다. 데이터는 $t$를 정하지 못합니다.

</div>

- $w_0=0$에서 출발한 경사하강은 최소 노름 해 $t=\tfrac{3}{4}$을 고릅니다. 같은 공간을 체비셰프 기저로 적으면 $\hat{f}_3^\mathrm{Cheb}(x)=1-\tfrac{3}{2}x+\tfrac{1}{2}x^2+3x^3$이 됩니다.

<div class="sub-item">

$\mathcal{H}$, $\ell$, 데이터, 알고리즘이 같아도 좌표가 다르면 답이 다릅니다. 편향을 넣을지는 선택이 아니고, 어느 편향을 넣을지만 선택합니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 생성 분포와 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 최적 예측기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가설 공간과 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">공짜 점심은 없다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오차의 삼분할</span></p>
</div>
</div>

---
layout: prism
heading: 공짜 점심은 없다
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정리 1.5.1) $\mathcal{X}$, $\mathcal{Y}$가 유한하고 $K=|\mathcal{Y}|$일 때, 임의의 학습 알고리즘 $A$의 표본 외 오차를 모든 목표 함수에 대해 균등 평균하면

$$
\frac{1}{|\mathcal{F}|}\sum_{f\in\mathcal{F}}E_\mathrm{ots}(A,f)=\frac{K-1}{K}
$$

<div class="sub-item">

특정 $f$에서 두 알고리즘이 같다는 뜻이 아닙니다. $\mathcal{F}$ 전체에 대한 균등 평균이 같다는 뜻입니다.

</div>

- 다섯 가정: $\mathcal{X}$가 유한, $\mathcal{F}$ 위의 균등 평균, 표본 외 측정, 결정론적 목표, 0-1 손실.

- $|\mathcal{X}|=3$에서 목표를 $000$, $111$로 좁히면 알고리즘 사이에 순위가 생기고, $011$, $100$으로 바꾸면 순위가 뒤집힙니다.

<div class="sub-item">

균등 가정이 깨지는 순간 결론도 깨집니다. 실제 문제의 목표는 균등하지 않습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 생성 분포와 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 최적 예측기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가설 공간과 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">공짜 점심은 없다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">오차의 삼분할</span></p>
</div>
</div>

---
layout: prism
heading: 오차의 삼분할
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.74em;">

| | 근사 오차 | 추정 오차 | 최적화 오차 |
|---|---|---|---|
| 무엇의 차이인가 | $R(f_H)-R^*$ | $R(f_S)-R(f_H)$ | $R(\hat{f}_T)-R(f_S)$ |
| 무엇으로 줄이는가 | 용량 | 데이터 | 계산량 |
| 데이터를 늘리면 | 변하지 않음 | 감소 | 간접적으로 변함 |
| 모델 용량을 키우면 | 감소 | 증가 | 대개 커짐 |
| 더 오래 돌리면 | 변하지 않음 | 변하지 않음 | $0$으로 수렴 |
| 부호 | $\geq0$ | $\geq0$ | 정해져 있지 않음 |

</div>

- 기준점을 경험적 위험 최소해 $f_S$로 옮기고 $T$걸음에서 멈춘 출력을 $\hat f_T$로 적으면, 최적화 오차의 부호가 열립니다.

- 세 축은 얽혀 있습니다. 데이터를 늘렸으면 모델 크기를 다시 골라야 합니다.

---
layout: prism
heading: "연습: 데이터가 정하지 못하는 것"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 세 점 $(-1,0)$, $(0,1)$, $(1,3)$과 제곱오차를 씁니다.

- (a) 차수 3 다항식 가운데 세 점을 지나는 것은 $\hat f_3^{(t)}(x)=1+(\tfrac{3}{2}-t)x+\tfrac{1}{2}x^2+tx^3$입니다. 표준 기저에서 계수의 $\ell_2$ 노름이 최소인 $t$를 구하세요.

- (b) 차수 2 해와 (a)의 해는 세 점에서 값이 같습니다. 두 해의 $f(2)$를 계산하세요.

- (c&#41; 두 값이 다른 이유를 한 문장으로 설명하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 데이터가 정하지 못하는 것"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- (a) $t$에 의존하는 부분은 $(\tfrac{3}{2}-t)^2+t^2$입니다. 미분하면 $-2(\tfrac{3}{2}-t)+2t=0$이므로 $t=\tfrac{3}{4}$입니다.

- (b) 차수 2: $\hat f_2(2)=1+3+2=6$. 차수 3: $\hat f_3(2)=1+\tfrac{3}{2}+2+6=10.5$.

- (c&#41; 데이터는 세 점에서의 값만 정하고, 세 점 밖의 값은 가설 공간과 알고리즘이 정하기 때문입니다.

<div class="sub-item">

체비셰프 기저에서 같은 계산을 하면 $\hat{f}_3^\mathrm{Cheb}(2)=1-3+2+24=24$가 됩니다. 학습 오차는 세 경우 모두 $0$입니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 학습은 계산할 수 없는 $R$을 계산할 수 있는 $\hat R_n$으로 대신 줄이는 일입니다. 그 대체는 i.i.d. 가정과 $f$의 독립성 위에서만 정당합니다.

- 베이즈 위험 $R^*$는 $(p,\ell)$과 표현이 정하며, 학습으로는 줄일 수 없습니다.

- 데이터가 정하지 못하는 선택은 $\mathcal{H}$, $\ell$, $A$가 정합니다. 균등 평균에서는 어떤 알고리즘도 다른 알고리즘보다 낫지 않습니다.

- 초과 위험은 근사, 추정, 최적화 오차로 나뉘고 각각 용량, 데이터, 계산량에 반응합니다.

<div class="sub-item">

B회차에서는 이 가운데 근사 오차를 다룹니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">함수 근사와 깊이</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">보편 근사 정리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정리가 말하지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">깊이가 주는 표현 효율</span></p>
</div>
</div>

---
layout: prism
heading: 보편 근사 정리 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- (정리 1.7.1, 폭 무한) $\rho$가 연속이고 다항식이 아니면, 임의의 콤팩트 $\mathcal{K}\subset\mathbb{R}^d$에 대해 은닉층 하나짜리 망의 집합 $\mathcal{N}_\rho$는 $C(\mathcal{K})$에서 상한 노름에 대해 조밀합니다:

$$
\forall h\in C(\mathcal{K}),\ \forall\varepsilon>0,\ \exists f\in\mathcal{N}_\rho:\ \sup_{x\in\mathcal{K}}|f(x)-h(x)|<\varepsilon
$$

- 양화사의 순서가 핵심입니다. $\forall h\,\forall\varepsilon\,\exists f$는 참이지만 $\exists f\,\forall h\,\forall\varepsilon$은 거짓입니다.

- $\rho$가 차수 $p$인 다항식이면 $\mathcal{N}_\rho$는 차수 $p$ 이하 다항식 안에 갇힙니다.

<div class="sub-item">

유한차원 부분공간은 무한차원 공간에서 조밀할 수 없습니다.

</div>

---
layout: prism
heading: 보편 근사 정리 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- $[0,1]$ 위의 ReLU 망에 대한 증명은 두 단계입니다.

- (보조정리 1.7.2) 연속함수 $h$는 조각선형 연속함수 $g$로 $\varepsilon$ 이내로 근사됩니다.

<div class="sub-item">

$h$가 콤팩트 집합 위에서 균등연속이므로 격자를 충분히 촘촘히 잡으면 됩니다.

</div>

- (보조정리 1.7.3) 꺾인 점이 $t_1<\cdots<t_{M-1}$이고 구간별 기울기가 $s_0,\ldots,s_{M-1}$인 조각선형 $g$는

$$
g(x)=g(0)+s_0x+\sum_{j=1}^{M-1}(s_j-s_{j-1})\operatorname{ReLU}(x-t_j)
$$

<div class="sub-item">

$x$가 $t_j$를 지날 때마다 기울기가 $s_j-s_{j-1}$만큼 더해집니다. 근사가 아니라 항등식입니다.

</div>

- 은닉 유닛 하나가 꺾임 하나에 대응하며, 필요한 유닛 수는 꺾인 점의 수보다 하나 많습니다.

---
layout: prism
heading: 보편 근사 정리 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 실제 망은 폭을 고정하고 층을 쌓습니다. 폭이 유계이고 깊이가 무한한 망의 집합을 $\mathcal{N}_\infty^w$로 적습니다.

- (정리 1.7.4, 폭 유계) ReLU 활성에 대해 임계 폭 $w^\dagger$가 존재하여, $w\geq w^\dagger$이면 $\mathcal{N}_\infty^w$는 콤팩트 집합 위의 연속함수 공간에서 조밀하고, 그보다 좁으면 조밀하지 않습니다.

<div class="sub-item">

입력 차원 $d$, 출력 차원 $1$이면 $w^\dagger=d+1$입니다.

</div>

- $d+1$인 이유: 통로 $d$개는 입력 좌표를 그대로 나르는 데, 나머지 하나는 계산 결과를 누적하는 데 씁니다.

<div class="sub-item">

입력 좌표를 하나라도 잃으면 뒤에서 복구할 수 없습니다. 증명은 책의 범위를 넘어 문헌으로 돌립니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보편 근사 정리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정리가 말하지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">깊이가 주는 표현 효율</span></p>
</div>
</div>

---
layout: prism
heading: 정리가 말하지 않는 것 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 보편 근사 정리는 $f$의 존재만 말합니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.85em;">

| 침묵 | 무엇을 말하지 않는가 | 삼분할에서의 자리 |
|---|---|---|
| 폭 | $f$가 얼마나 커야 하는가 | 근사 오차 |
| 학습 가능성 | 데이터와 알고리즘으로 $f$에 도달할 수 있는가 | 최적화 오차 |
| 데이터 복잡도 | 데이터가 얼마나 필요한가 | 추정 오차 |

</div>

- 정리가 실제로 하는 일은 세 가지입니다.

<div class="sub-item">

근사 오차는 원리적 장벽이 아님을 보입니다.

</div>

<div class="sub-item">

표현할 수 있는가라는 물음을 닫고, 얼마나 싸게 표현하고 찾을 수 있는가로 물음을 좁힙니다.

</div>

<div class="sub-item">

성능이 나쁠 때 표현력부터 의심하는 것이 잘못된 진단 순서임을 보입니다.

</div>

---
layout: prism
heading: 정리가 말하지 않는 것 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- [표현 가능]{.hl} $g\in\mathcal{H}$과 [도달 가능]{.hl} $g\in\mathcal{H}_\mathrm{reach}$은 다른 주장입니다.

- "학습이 어렵다"는 말은 세 가지를 지정해야 진술이 됩니다: 무엇을 학습하는가, 어떤 자원을 세는가, 어떤 알고리즘족에 대한 주장인가.

- 패리티 $\pi(x)=x_1\oplus x_2\oplus\cdots\oplus x_d$는 신경망으로 쉽게 표현되지만 경사 기반 학습에는 어렵습니다.

<div class="sub-item">

입력의 어느 진부분집합을 보아도 출력에 대한 정보가 $0$입니다. 초기 기울기가 사실상 $0$이어서 방향이 잡히지 않습니다.

</div>

- 톱니 함수 $T_L$도 같은 예입니다. 깊이 $L$인 망이 정확히 표현하지만, $T_L$이 만든 데이터로 그 망을 학습시키면 실패합니다(1.8.3항의 실습).

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보편 근사 정리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정리가 말하지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">깊이가 주는 표현 효율</span></p>
</div>
</div>

---
layout: prism
heading: 깊이가 주는 표현 효율 (1/3)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 0.5rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- [톱니 함수]{.hl}는 $[0,1]$에서 은닉 유닛 2개로 표현됩니다. 식 (1.6):

$$
T(x)=2\operatorname{ReLU}(x)-4\operatorname{ReLU}(x-\tfrac12)
$$

- $T_L\triangleq T\circ\cdots\circ T$ ($L$번)는 깊이 $L$, 폭 $2$인 ReLU 망입니다.

- (정리 1.8.1) 선형 조각 수는 $P(T_L)=2^L$입니다.

<div class="sub-item">

각 조각은 길이 $2^{-L}$인 구간에서 $[0,1]$ 위로 가는 전단사 선형 함수이고, 기울기의 절댓값은 $2^L$입니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch01-tikz-09.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 22rem;" />

</div>
</div>

---
layout: prism
heading: 깊이가 주는 표현 효율 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 증명은 귀납법입니다. $T_L$이 구간 $I_i$를 $[0,1]$ 전체로 한 번 훑으면, 그 위에 씌운 $T$는 꺾인 점 $\tfrac12$을 정확히 한 번 지납니다.

<div class="sub-item">

각 구간이 둘로 갈라지고, 이웃한 조각의 기울기 부호가 반대여서 병합되지 않습니다. 따라서 $P(T_{L+1})=2\,P(T_L)$입니다.

</div>

- 유닛이 $m$개인 한 층 망은 꺾인 점이 많아야 $m$개이므로 조각이 $m+1$개를 넘지 못합니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.85em;">

| | 얕은 망 (은닉층 하나) | 깊은 망 (폭 2, 깊이 $L$) |
|---|---|---|
| $T_L$을 표현하는 데 필요한 은닉 유닛 | $m\geq 2^L-1$ | $2L$ |
| $L$에 대한 증가 | 지수적 | 선형 |

</div>

- (정리 1.8.2) 근사를 허용해도 같은 형태의 분리가 성립하는 함수족이 존재합니다. 책은 진술의 형태만 싣습니다.

---
layout: prism
heading: 깊이가 주는 표현 효율 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 조각이 적으면 근사할 수 없습니다. 그러나 역은 성립하지 않습니다. 조각이 많다고 좋은 함수가 되지는 않습니다.

- 폭 16, 깊이 8인 망의 조각 수는 이론 상한이 약 70억이지만 실측은 49개였고, 학습 뒤에도 61개였습니다(그림 1.13).

<div class="sub-item">

표현력 지표는 무엇이 가능한지를 말하고, 무엇이 일어나는지는 말하지 않습니다.

</div>

- 조각 수를 늘리면 근사 오차는 줄지만 추정 오차와 최적화 오차는 늘 수 있습니다. 조각 수는 용량의 척도이지 성능의 척도가 아닙니다.

- 분리 정리는 특정 함수족에 대한 것입니다. 선형 함수나 매끄러운 저주파 함수에는 얕은 망으로 충분합니다.

---
layout: prism
heading: "플레이그라운드: 톱니 함수와 선형 조각 수"
---

<SawtoothPlay />

---
layout: prism
heading: "연습: 톱니 함수 손계산"
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- $T(x)=2\operatorname{ReLU}(x)-4\operatorname{ReLU}(x-\tfrac12)$이고 $T_3=T\circ T\circ T$입니다.

- (a) $T_3$의 꺾인 점 7개를 모두 구하세요.

- (b) 꺾인 점 사이의 각 구간에서 $T_3$의 기울기를 적으세요. 절댓값에서 어떤 규칙이 보입니까?

- (c&#41; 은닉층 하나짜리 ReLU 망으로 $T_3$을 표현하려면 유닛이 최소 몇 개 필요합니까? 깊은 망은 몇 개를 씁니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 톱니 함수 손계산"
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- (a) $T_3$은 $k/8$에서 $0$과 $1$을 번갈아 찍습니다. 꺾인 점은 $x=\tfrac18,\tfrac28,\ldots,\tfrac78$입니다.

- (b) 기울기는 차례로 $+8,-8,+8,-8,+8,-8,+8,-8$입니다. 절댓값은 모두 $2^3=8$이고 부호만 번갈아 바뀝니다.

<div class="sub-item">

합성할 때마다 기울기가 $\pm2$배가 되기 때문입니다(정리 1.8.1).

</div>

- (c&#41; 조각이 $8$개이므로 얕은 망은 $m\geq 2^3-1=7$개가 필요합니다. 깊은 망은 폭 $2$ × 깊이 $3$으로 $6$개를 씁니다.

<div class="sub-item">

$L=3$에서는 차이가 한 개뿐이지만 $L=10$이면 $1023$개 대 $20$개입니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 보편 근사 정리는 근사 오차가 원리적 장벽이 아님을 말합니다. 폭, 학습 가능성, 데이터 복잡도에 대해서는 말하지 않습니다.

- 깊이는 특정 함수족에서 지수적인 표현 효율을 줍니다. 그러나 표현 가능한 것과 도달 가능한 것은 다릅니다.

- 강의 뒤 읽기: 1.1, 1.2, 1.4–1.8절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

문제 풀이 재료는 1부 마무리의 자기 점검 열두 문항에서 고릅니다.

</div>

- 다음 주(2장): 손실 함수는 어디서 오는가. 최대우도, 교차엔트로피, 지수족, 적정 채점 규칙을 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
