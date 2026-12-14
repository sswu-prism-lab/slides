---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 13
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">13주차: 암묵적 정칙화</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">학습의 정식화와 함수 근사</span></p>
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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">암묵적 정칙화</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">해의 다양체와 최소 노름 해 (34.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">유한한 학습률이 벌하는 것 (34.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">평평한 최솟값 가설 (34.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">재매개변수화 반론 (34.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">첨예도 인식 최소화 (34.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최대 마진으로의 수렴 (34.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모드 연결성과 순열 대칭 (34.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">유효 온도와 $\eta/B$ (34.8절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 지난주(33.3절): 무작위 레이블 실험이 남긴 설명은 둘이었습니다. 데이터의 구조, 그리고 알고리즘이 특정 해를 선호한다는 것. 오늘은 둘째입니다.

- 지난주(33.4절): 최소 노름 해가 $P>n$에서 위험을 정했습니다. 그 해를 누가 고르는지는 묻지 않았습니다.

- 3주차(3.1절, 3.3절): 학습률의 안정 조건 $\eta\lambda_{\max}<2$와 미니배치 잡음. 오늘 둘 다 해의 선택에 관여합니다.

- 11주차(29.6절): 랑주뱅 동역학의 정상 분포는 $e^{-E}$였고, 장벽이 높으면 갇혔습니다. 같은 문제가 SGD의 온도 해석에 붙습니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 손실이 0인 해가 무한히 많을 때 학습이 멈추는 자리는 무엇이 정합니까?

- 학습률이 0이 아니라는 사실은 무엇을 벌합니까?

- 평평한 최솟값이 잘 일반화한다는 말은 정리입니까, 관찰입니까?

- 분류에서는 최솟값이 없습니다. 그러면 경사하강은 어디로 갑니까?

- 학습률과 배치 크기를 온도 하나로 묶는 것은 어디까지 정당합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">해의 다양체와 최소 노름 해</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한한 학습률이 벌하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평평한 최솟값 가설</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재매개변수화 반론</span></p>
</div>
</div>

---
layout: prism
heading: 해의 다양체와 최소 노름 해 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- $L(w)=\frac{1}{2n}\lVert Aw-b\rVert^2$, $d>n$. 보간 해 전체는 아핀 부분공간 $\mathcal{S}=w_p+\ker(A)$이고 차원이 $d-n$입니다. 식 (34.2).

- $\mathcal{S}$의 모든 점에서 학습 손실이 같습니다. 시험 오류는 점마다 다릅니다. 고르는 것은 알고리즘입니다.

- (정리 34.1.1) $0<\eta<2/\lambda_{\max}$의 경사하강은 식 (34.4):

$$
\lim_{t\to\infty}w_t=w_0+A^{+}(b-Aw_0)
$$

- 갱신량 $A^\top(\cdot)$이 행공간에 있으므로 영공간 성분은 움직이지 않습니다. 학습률은 수렴 여부에만 쓰이고 극한값에는 쓰이지 않습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 해의 다양체와 최소 노름 해 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (명제 34.1.2) 도달 해는 [초기점에서 가장 가까운 보간 해]{.hl}입니다. 경사하강이 벌하는 것은 $\lVert w\rVert$가 아니라 $\lVert w-w_0\rVert$입니다.

- 실습(34.1.5항): $n=20$, $d=60$에서 예측식과의 차이가 $10^{-14}$. 학습률을 19배, 배치를 2에서 20까지 바꿔도 같은 해입니다. 이 모델에서 배치 잡음은 해를 고르지 않습니다.

- 편향을 바꾸는 것은 파라미터화입니다. $w=u\odot u-v\odot v$로 쓰면 초기 스케일이 작을 때 희소한 해(참여비 2.25), 1일 때 최소 $\ell_2$ 해(27.8)로 갑니다.

- [암묵적 정칙화(implicit regularization)]{.hl}라는 이름은 넷을 가리킵니다. 초기점 의존성, 파라미터화의 기하, 유한한 학습률의 벌점, 배치 잡음의 선택. 어느 것인지 밝힙니다.

- 선형 모델의 정리입니다. 비선형에서는 야코비안의 행공간이 $w$에 따라 변하므로 증명의 첫 단계가 깨집니다.

---
layout: prism
heading: "플레이그라운드: 초기점에서 수직으로"
---

<MinNormPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">해의 다양체와 최소 노름 해</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">유한한 학습률이 벌하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평평한 최솟값 가설</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재매개변수화 반론</span></p>
</div>
</div>

---
layout: prism
heading: 유한한 학습률이 벌하는 것 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- [후방 오차 해석(backward error analysis)]{.hl}: 이산 갱신이 근사하는 방정식이 아니라, 이산 갱신이 정확히 푸는 다른 방정식을 찾습니다.

- (정리 34.2.1) 학습률 $\eta$의 경사하강 한 걸음은 수정 손실의 기울기 흐름과 $O(\eta^3)$까지 일치합니다. 식 (34.7):

$$
\tilde L(w)=L(w)+\frac{\eta}{4}\lVert\nabla L(w)\rVert^2
$$

- 유도: $\tilde L=L+\eta L_1$의 흐름을 $\eta$로 전개하고 $\eta^2$의 계수를 0으로 두면 $\nabla L_1=\frac12\nabla^2L\,\nabla L=\frac14\nabla\lVert\nabla L\rVert^2$입니다.

- 이차 손실에서는 $\nabla\tilde L=(H+\frac{\eta}{2}H^2)w$입니다. 곡률이 큰 방향에 $\eta\lambda^2/2$의 감쇠가 더 붙습니다.

- 골짜기 $L=\frac12\kappa(w_1)w_2^2$에서는 $w_2\neq0$인 동안 $\kappa$가 작은 쪽으로 $w_1$을 밉니다. 큰 학습률은 평평한 쪽으로 흘러갑니다.

---
layout: prism
heading: 유한한 학습률이 벌하는 것 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(34.2.5항): 경사하강과 원래 흐름의 차이는 $\eta$의 1.03제곱, 수정 흐름과는 2.21제곱. 골짜기에서 $\eta$를 0.05에서 0.45로 키우면 도달 곡률이 5.40에서 1.31.

- 전체 배치 경사하강에서 $\lambda_{\max}$는 오르다가 $2/\eta$에서 멈춥니다. [안정성 가장자리(edge of stability)]{.hl}. $\eta\lambda_{\max}/2$가 0.96, 1.04, 1.05.

- 그 자리는 $\eta\lambda_{\max}\ll2$라는 전개의 가정 바깥입니다. 작은 $\eta$에서 정확하고 큰 $\eta$에서는 방향만 맞습니다.

- SGD의 연속 근사 $\mathrm{d}w=-\nabla L\,\mathrm{d}t+\sqrt{\frac{\eta}{B}\Sigma}\,\mathrm{d}W$도 근사입니다. 식 (34.13).

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 골짜기를 따라 평평한 쪽으로"
---

<ValleyPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">해의 다양체와 최소 노름 해</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한한 학습률이 벌하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">평평한 최솟값 가설</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재매개변수화 반론</span></p>
</div>
</div>

---
layout: prism
heading: 평평한 최솟값 가설 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정의 34.3.1) "평평하다"는 최소 네 가지 양입니다. 최대 곡률 $\lambda_{\max}(\nabla^2L)$, 평균 곡률 $\operatorname{tr}\nabla^2L$, [$\rho$-첨예도(sharpness)]{.hl} $\max_{\lVert\epsilon\rVert\leq\rho}L(w^\ast+\epsilon)-L(w^\ast)$, 부분수위집합의 부피. 넷은 같은 순위를 주지 않습니다.

- 깁스 분포 $p\propto e^{-L/T}$를 가정하면 골짜기 $i$의 질량은 $Z_i\approx e^{-L_i/T}(2\pi T/\kappa_i)^{d/2}$이고 식 (34.20):

$$
-T\log Z_i=L_i-\frac{dT}{2}\log\frac{2\pi T}{\kappa_i}
$$

- 깊이는 에너지에, 넓이는 엔트로피에 들어갑니다. (명제 34.3.1) 1차원에서 두 골짜기의 질량이 같아지는 온도는 식 (34.21):

$$
T^\ast=\frac{\Delta L}{\frac12\log(\kappa_n/\kappa_w)}
$$

- $T>T^\ast$에서 넓은 쪽이 우세합니다. 부호화 길이와 베이지안 증거의 논증도 같은 항 $-\frac12\log\det\nabla^2L$을 줍니다.

---
layout: prism
heading: 평평한 최솟값 가설 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(34.3.5항): $T^\ast=0.0619$. 수치 적분으로 넓은 우물의 질량이 $T=0.02$에서 0.1031, $T^\ast$에서 0.4996.

- 같은 손실에 랑주뱅을 돌리면 $T=0.02$에서 0.5000이 나옵니다. 장벽을 한 번 넘었습니다. 측정값은 평형이 아니라 초깃값의 기록입니다.

- 실제 망 여섯 개에서 $\lambda_{\max}$가 23배 갈리는데 시험 정확도와의 켄달 $\tau$가 $+0.276$입니다. 부호가 반대입니다.

- "평평한 최솟값이 잘 일반화한다"는 정리가 아니라 관찰입니다. 평형, 등방 잡음, 파라미터화 불변성, 교란 변수의 통제가 빠져 있습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">해의 다양체와 최소 노름 해</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한한 학습률이 벌하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평평한 최솟값 가설</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">재매개변수화 반론</span></p>
</div>
</div>

---
layout: prism
heading: 재매개변수화 반론 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (명제 34.4.1) $f(x)=W_2\,\mathrm{ReLU}(W_1x+b_1)+b_2$에서 $\alpha>0$에 대해 식 (34.22):

$$
T_\alpha:(W_1,b_1,W_2,b_2)\mapsto(\alpha W_1,\ \alpha b_1,\ \alpha^{-1}W_2,\ b_2)
$$

  는 모든 입력에서 $f$를 바꾸지 않습니다. ReLU가 1차 동차이기 때문입니다. 유닛마다 다른 $c_j$를 써도 같습니다.

- (정리 34.4.2) 헤시안은 $\nabla^2L(T_\alpha w)=D_\alpha^{-\top}\nabla^2L(w)D_\alpha^{-1}$로 변합니다. 임의의 $M$에 대해 $\lambda_{\max}>M$인 $\alpha$가 있습니다.

- 시험 오류는 함수의 성질이라 $T_\alpha$에 불변이고 $\lambda_{\max}$는 그렇지 않습니다. 파라미터화에 의존하는 지표는 예측자가 될 수 없습니다.

- 반론이 보이는 것은 "평평함은 뜻이 없다"가 아니라 "파라미터화를 고정하지 않은 평평함은 뜻이 없다"입니다.

---
layout: prism
heading: 재매개변수화 반론 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.7rem; }
</style>

- (정의 34.4.1) [적응 첨예도(adaptive sharpness)]{.hl}: 섭동 반지름을 층의 파라미터 노름에 비례시킵니다. 식 (34.26).

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.8em;">

| 지표 | 층 단위 스케일 | 유닛 단위 스케일 | 순열 | 손실 상수배 |
|---|---|---|---|---|
| $\lambda_{\max}$, 대각합 | 아니오 | 아니오 | 예 | 아니오 |
| 고정 반지름 $\rho$-첨예도 | 아니오 | 아니오 | 예 | 아니오 |
| 적응 첨예도 (층 단위) | 예 | 아니오 | 예 | 아니오 |
| 상대 첨예도 $S_\rho/L$ | 아니오 | 아니오 | 예 | 예 |

</div>

- 실습(34.4.5항): $\alpha$를 0.25에서 8까지 훑으면 출력의 변화가 정확히 0인데 $\lambda_{\max}$가 19배, 고정 반지름 첨예도가 7548배 움직입니다. 적응 첨예도는 1.0배입니다.

- 옳은 결론: 평평함은 대칭군을 밝힌 뒤에만 뜻이 있습니다. 어느 지표를, 어느 반지름으로, 어느 변환을 고정하고 쟀는지 적습니다.

- 정규화 층이 있으면 스케일 대칭이 정확해지고, 대신 유효 학습률이 노름의 제곱에 반비례합니다(5주차).

---
layout: prism
heading: "플레이그라운드: 같은 함수, 다른 첨예도"
---

<RescalePlay />

---
layout: prism
heading: "실험: 도달 해, 전개의 차수, 재스케일"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, dd = 20, 60
A = rng.normal(size=(n, dd)); b = rng.normal(size=n); Ap = np.linalg.pinv(A)
lmax = np.linalg.eigvalsh(A.T @ A / n).max()
for name, w0 in [("원점", np.zeros(dd)), ("큰 무작위", 2.5 * rng.normal(size=dd))]:      # 정리 34.1.1
    for frac in [0.1, 1.9]:
        w = w0.copy()
        for t in range(6000): w -= frac / lmax / n * A.T @ (A @ w - b)
        pred = w0 + Ap @ (b - A @ w0); k = (np.eye(dd) - Ap @ A) @ (w - w0)
        e, m, nw = np.abs(w - pred).max(), np.abs(k).max(), np.linalg.norm(w)
        print(f"{name:6s} eta = {frac:.1f}/lmax: 예측과의 차이 {e:.1e}  영공간 이동 {m:.1e}  노름 {nw:6.2f}")
lam = np.array([1.0, 0.25]); w0 = np.array([1.0, 1.0]); etas = np.array([0.02, 0.05, 0.1, 0.2]); e1, e2 = [], []
for eta in etas:                                   # 시각 t = 2 에서 경사하강, 원래 흐름, 수정 흐름을 비교
    gd = (1 - eta * lam) ** int(round(2 / eta)) * w0
    f1, f2 = np.exp(-lam * 2) * w0, np.exp(-(lam + eta * lam ** 2 / 2) * 2) * w0
    e1.append(np.linalg.norm(gd - f1)); e2.append(np.linalg.norm(gd - f2))
s1, s2 = np.polyfit(np.log(etas), np.log(e1), 1)[0], np.polyfit(np.log(etas), np.log(e2), 1)[0]
print(f"정리 34.2.1: 원래 흐름과의 차이는 eta 의 {s1:.2f} 제곱, 수정 흐름과는 {s2:.2f} 제곱")
X = rng.normal(size=(30, 2)); y = np.sin(X[:, 0])
W1 = rng.normal(size=(4, 2)); b1 = rng.normal(size=4); W2 = rng.normal(size=4)
def loss(v): return np.mean((np.maximum(X @ v[:8].reshape(4, 2).T + v[8:12], 0) @ v[12:] - y) ** 2) / 2
def hess(v, h=1e-4):
    m = len(v); E = np.eye(m) * h; f = loss; h2 = 4 * h * h
    return np.array([[(f(v + E[i] + E[j]) - f(v + E[i] - E[j]) - f(v - E[i] + E[j]) + f(v - E[i] - E[j])) / h2
                      for j in range(m)] for i in range(m)])
for al in [0.25, 1.0, 4.0]:
    v = np.concatenate([al * W1.ravel(), al * b1, W2 / al]); ev = np.linalg.eigvalsh(hess(v))
    print(f"명제 34.4.1, alpha = {al:4.2f}: 손실 {loss(v):.6f}   lambda_max {ev.max():9.3f}   대각합 {ev.sum():9.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 도달 해와 곡률"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) (연습 34.1.1) $A=(1\ 1\ 0)$, $b=2$입니다. $w_0=(0,0,0)$과 $w_0=(1,-1,3)$에서 경사하강의 도달 해를 구하세요. 둘째 해의 노름은 최소 노름의 몇 배입니까?

- (b) $L=\frac12\lambda w^2$, $\lambda=4$, $\eta=0.1$입니다. 경사하강 한 걸음의 축소 인자, 원래 흐름의 $e^{-\eta\lambda}$, 수정 흐름의 축소 인자를 비교하세요. $e^{-0.4}\approx0.670$, $e^{-0.48}\approx0.619$입니다.

- (c&#41; 좁은 우물의 곡률이 넓은 우물의 $e^2$배이고 좁은 쪽이 0.05만큼 깊습니다. 교차 온도를 구하세요.

- (d) $f(x)=w_2\,\mathrm{ReLU}(w_1x)$, 표본 $(1,1)$의 제곱오차에서 최솟값 위의 헤시안 고윳값은 $w_1^2+w_2^2$과 0입니다. $(1,1)$과 $T_4(1,1)=(4,0.25)$의 $\lambda_{\max}$를 비교하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 도달 해와 곡률"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $A^+=\frac12(1,1,0)^\top$. 원점에서는 $(1,1,0)$. $w_0=(1,-1,3)$은 $Aw_0=0$이므로 $(1,-1,3)+(1,1,0)=(2,0,3)$입니다. 노름은 $\sqrt{13}\approx3.6$과 $\sqrt2\approx1.41$, 2.5배입니다.

- (b) 경사하강 $1-0.4=0.600$, 원래 흐름 0.670, 수정 흐름은 감쇠율이 $\lambda+\eta\lambda^2/2=4.8$이므로 0.619. 수정 흐름이 훨씬 가깝습니다.

- (c&#41; $T^\ast=0.05/(\frac12\times2)=0.05$입니다. 이보다 높은 온도에서 넓은 우물의 질량이 큽니다.

- (d) 2와 $16+0.0625\approx16.06$입니다. 같은 함수인데 8배입니다. $\alpha\to\infty$로 얼마든지 키울 수 있습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 보간 해가 무한히 많을 때 경사하강은 초기점에서 가장 가까운 해에 섭니다. 선형 모델의 정리이고, 학습률과 배치 잡음은 그 자리를 바꾸지 않습니다.

- 유한한 학습률은 $\frac{\eta}{4}\lVert\nabla L\rVert^2$을 벌합니다. 작은 학습률에서의 전개이고, 실제 학습은 그 바깥인 안정성 가장자리에서 시간을 보냅니다.

- 넓은 골짜기의 우세는 깁스 분포를 가정한 유도입니다. 유한 시간의 동역학이 평형에 닿는다는 보장은 없습니다.

- 평평함 지표는 함수를 바꾸지 않는 재스케일로 임의로 바뀝니다. 대칭군을 밝힌 뒤에만 뜻이 있습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">13주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">평평함을 목적으로 삼기, 분류에서의 편향, 해들의 기하, 그리고 온도라는 말</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">첨예도 인식 최소화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대 마진으로의 수렴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모드 연결성과 순열 대칭</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유효 온도와 η/B</span></p>
</div>
</div>

---
layout: prism
heading: 첨예도 인식 최소화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- [첨예도 인식 최소화(SAM)]{.hl}: $\min_w\max_{\lVert\epsilon\rVert\leq\rho}L(w+\epsilon)$. 식 (34.27).

- 안쪽 최대화를 1차로 전개하면 $L(w)+\rho\lVert\nabla L(w)\rVert$이고 최대점은 식 (34.29):

$$
\hat\epsilon(w)=\rho\,\frac{\nabla L(w)}{\lVert\nabla L(w)\rVert},\qquad w\leftarrow w-\eta\,\nabla L\big(w+\hat\epsilon(w)\big)
$$

- 한 걸음 올라간 자리의 기울기로 내려갑니다. 걸음마다 역전파가 두 번이라 비용이 2배입니다. $\hat\epsilon$의 $w$ 의존성(헤시안 항)은 버립니다.

- 1차 근사에서 최소화되는 것은 $L+\rho\lVert\nabla L\rVert$입니다. 34.2절의 벌점과 같은 계열이고, 최솟값에서는 사라지는 항입니다.

- 실제로 최소화되는 것은 전체 손실의 첨예도가 아니라 미니배치마다의 첨예도 평균입니다.

---
layout: prism
heading: 첨예도 인식 최소화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(34.5.5항): $\rho$를 0에서 0.2로 키우면 $\lambda_{\max}$가 0.22에서 0.02로, 시험 정확도가 0.9769에서 0.9829로.

- 같은 예산의 기준선: 걸음 2배 0.9769, 배치 2배 0.9749, 두 시드의 앙상블 0.9759. 이득 $+0.0060$이 남습니다.

- 흔들리는 것은 설명입니다. 학습률을 3배로 키워 비슷하게 평평한 해는 0.9799, 첨예도를 6배 키운 가중치 감쇠는 0.9809입니다.

- 비용이 $k$배인 방법은 비용을 $k$배 쓴 기준선과 비교합니다. 걸음, 배치, 앙상블 셋입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">첨예도 인식 최소화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최대 마진으로의 수렴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모드 연결성과 순열 대칭</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유효 온도와 η/B</span></p>
</div>
</div>

---
layout: prism
heading: 최대 마진으로의 수렴 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 분리 가능한 데이터의 로지스틱 손실에는 최솟값이 없습니다. $\lVert w\rVert\to\infty$에서 $L\to0$입니다. 옳은 질문은 $w_t/\lVert w_t\rVert$가 어디로 가는가입니다.

- (정리 34.6.1) 학습률이 충분히 작으면 경사하강의 방향은 하드 마진 SVM의 해로 수렴합니다. 식 (34.33):

$$
\frac{w_t}{\lVert w_t\rVert}\to\frac{\hat w}{\lVert\hat w\rVert},\qquad \hat w=\arg\min_w\lVert w\rVert\ \ \text{s.t.}\ \ y_i\langle w,x_i\rangle\geq1
$$

- 속도는 $\lVert w_t\rVert=\lVert\hat w\rVert\log t+O(\log\log t)$, 방향의 오차는 $O(\log\log t/\log t)$입니다. 식 (34.34). 오차를 절반으로 줄이려면 걸음 수를 제곱해야 합니다.

- (정리 34.6.2) $\ell_2$는 갱신 규칙에서 왔습니다. 노름 $\lVert\cdot\rVert$의 최속강하는 같은 노름의 [최대 마진(max margin)]{.hl}으로 갑니다. 경사하강은 $\ell_2$, 부호하강은 $\ell_\infty$, 좌표하강은 $\ell_1$.

---
layout: prism
heading: 최대 마진으로의 수렴 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(34.6.5항): 정규화 마진이 $t=335$에서 최대의 90%에 닿고, 99.5%까지는 $3\times10^6$걸음이 더 듭니다.

- 12차원에서 경사하강은 $\ell_2$ 방향과 코사인 0.987, 부호하강은 $\ell_\infty$ 방향과 0.999996, Adam은 0.952와 0.983으로 부호하강 쪽입니다.

- 신호가 한 좌표에만 있는 40차원에서 시험 오류는 경사하강 0.0165, Adam 0.0645, 부호하강 0.1855. 어느 편향이 이로운지는 데이터가 정합니다.

- 심층망에서 안전하게 말할 수 있는 것은 "마진이 커지는 경향"까지입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 방향은 수렴하고 노름은 발산한다"
---

<MarginPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">첨예도 인식 최소화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대 마진으로의 수렴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">모드 연결성과 순열 대칭</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유효 온도와 η/B</span></p>
</div>
</div>

---
layout: prism
heading: 모드 연결성과 순열 대칭
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (정의 34.7.1) 두 해를 잇는 경로 위에서 손실이 끝점보다 크게 오르지 않으면 [모드 연결(mode connectivity)]{.hl}입니다. 곡선은 거의 언제나 있고, 직선에는 장벽이 있습니다.

- 장벽의 원인은 순열 대칭입니다. 유닛을 정렬하면 폭 64에서 장벽이 0.0956에서 0.0078로 91.8% 줄어듭니다.

- 가중치 평균(추론 1배)은 정렬 전 0.9531, 정렬 후 0.9732. 앙상블(추론 2배)은 0.9765로 정렬과 무관합니다.

- 경로가 있다는 것과 학습이 그 경로를 지난다는 것은 다릅니다. 궤적은 직선에서 끝점 간 거리만큼 떨어져 있었습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">첨예도 인식 최소화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대 마진으로의 수렴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모드 연결성과 순열 대칭</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">유효 온도와 η/B</span></p>
</div>
</div>

---
layout: prism
heading: 유효 온도와 η/B (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 미니배치 기울기는 $\hat g=\nabla L+\xi$, $\operatorname{Cov}(\xi)=\Sigma(w)/B$입니다. 한 걸음의 요동은 공분산 $\eta^2\Sigma/B$이고 확산 계수는 $D=\frac{\eta}{2B}\Sigma$입니다. 식 (34.38).

- (명제 34.8.1) $\Sigma=\sigma^2I$를 가정하면 온도

$$
T=\frac{\eta\sigma^2}{2B}
$$

  의 과감쇠 랑주뱅 방정식이고 정상 분포가 $e^{-L/T}$입니다. 식 (34.39).

- 예측: $\eta$와 $B$는 비 $\eta/B$로만 들어갑니다. 둘을 함께 $k$배 해도 최종 해의 통계가 같아야 합니다.

- 등방 가정이 깨지면 정상 분포는 깁스 분포가 아닙니다. 상세 균형이 깨지고 순환 흐름이 있는 비평형 정상 상태입니다. 신경망에서는 $\Sigma\approx H$에 가깝습니다.

---
layout: prism
heading: 유효 온도와 η/B (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch34-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(34.8.5항): $\eta/B$를 고정하고 $(0.0125,8)$에서 $(0.20,128)$까지 바꾸면 $\lambda_{\max}$가 2.42–2.53. 비를 바꾸면 0.09–3.67로 40.8배.

- 깨지는 자리는 전체 배치뿐입니다. $B=1$에서도 유지됩니다.

- 잡음은 등방이 아닙니다. 상위 10개 고윳값이 에너지의 86.8%, 유효 계수 3.69. 헤시안 최대 방향의 분산이 평균의 943배.

- 담금질의 이득은 방향은 맞고 크기는 작습니다(시험 정확도 $+0.0017$).

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 같은 비, 같은 분포"
---

<TempPlay />

---
layout: prism
heading: "실험: 마진, SAM, 온도"
---

<PyRunner>

```python
import numpy as np
X = np.array([[1.0, 2.0], [2.5, 0.6], [3.0, 3.0], [-1.0, 0.0], [-2.0, 1.5], [-3.0, -1.0]])
y = np.array([1, 1, 1, -1, -1, -1.0])
Z = X * y[:, None]; th = np.linspace(0, 2 * np.pi, 72001); U = np.c_[np.cos(th), np.sin(th)]
mar = (Z @ U.T).min(axis=0); ub = U[mar.argmax()]; gmax = mar.max()
print(f"최대 마진 방향 {np.degrees(np.arctan2(ub[1], ub[0])):.2f}도, 마진 {gmax:.4f}")
w = np.zeros(2); t = 0
for T in [10, 100, 1000, 10000, 100000]:
    while t < T:
        w += 0.1 * (Z / (1 + np.exp(Z @ w))[:, None]).mean(axis=0); t += 1
    u = w / np.linalg.norm(w)
    print(f"  t = {T:6d}: |w| = {np.linalg.norm(w):6.2f}  방향 {np.degrees(np.arctan2(u[1], u[0])):6.2f}도"
          f"  정규화 마진 / 최대 = {(Z @ u).min() / gmax:.4f}")
print("\nSAM (L = k w^2 / 2, eta = 0.05, rho = 0.1): 2주기의 진폭 = eta k rho / (2 - eta k)")
for k in [1.0, 10.0, 30.0]:
    w1 = 1.0
    for _ in range(4000): w1 -= 0.05 * k * (w1 + 0.1 * np.sign(w1))
    print(f"  곡률 {k:4.0f}: 실측 |w| = {abs(w1):.4f}   식 {0.05 * k * 0.1 / (2 - 0.05 * k):.4f}")
rng = np.random.default_rng(0); kap, s = 2.5, 1.0
print("\nSGD (L = 2.5 w^2 / 2, 표본별 기울기 잡음의 분산 1): 정상 분산")
for eta, B in [(0.0125, 8), (0.05, 32), (0.2, 128), (0.7, 448), (0.05, 8), (0.05, 128)]:
    w2 = np.zeros(4000)
    for _ in range(1500): w2 -= eta * (kap * w2 + s * rng.normal(size=4000) / np.sqrt(B))
    Tk = eta * s * s / (2 * B * kap)
    print(f"  eta = {eta:6.4f}, B = {B:3d}, eta/B = {eta / B:.5f}: 실측 {w2.var():.6f}  연속 근사 T/k = {Tk:.6f}"
          f"  eta k / 2 = {eta * kap / 2:.2f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 편향의 방향과 온도"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $L=\frac12\kappa w^2$에 SAM을 쓰면 갱신은 $w\leftarrow w-\eta\kappa(w+\rho\,\mathrm{sign}\,w)$입니다. $w\to-w$가 되는 진폭을 구하고 $\eta=0.05$, $\rho=0.1$에서 $\kappa=1$과 $\kappa=10$을 비교하세요.

- (b) 편향 항이 없는 선형 분류기, 양성 $(1,2)$와 음성 $(-1,0)$입니다. 하드 마진 해 $\hat w$를 구하세요. $t=10^3$과 $t=10^6$에서 $\lVert w_t\rVert$는 대략 얼마입니까? $\ln10\approx2.3$입니다.

- (c&#41; $(\eta,B)=(0.1,32)$로 잘 되던 학습을 $B=256$으로 옮깁니다. 비를 유지하는 $\eta$는 얼마입니까? $\lambda_{\max}=2.5$이면 무엇이 문제입니까?

- (d) 폭 64인 은닉층 하나의 유닛 순서를 바꾸는 방법은 몇 가지입니까? $\log_{10}64!\approx89$입니다. 이것은 서로 다른 함수의 수입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 편향의 방향과 온도"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $w-\eta\kappa(w+\rho)=-w$에서 $w=\eta\kappa\rho/(2-\eta\kappa)$입니다. $\kappa=1$이면 0.0026, $\kappa=10$이면 0.033. 곡률이 클수록 바닥에 가만히 있지 못합니다.

- (b) 조건은 $w_1+2w_2\geq1$과 $w_1\geq1$입니다. $\hat w=(1,0)$, 노름 1입니다. $\lVert w_t\rVert\approx\log t$이므로 6.9와 13.8입니다. 걸음을 천 배 늘려 노름이 두 배입니다.

- (c&#41; $\eta=0.8$입니다. $\eta\lambda_{\max}=2$로 안정 조건의 경계입니다. 연속 근사의 가정 $\eta\lambda_{\max}\ll2$가 먼저 깨집니다.

- (d) $64!\approx10^{89}$가지입니다. 모두 같은 함수입니다. 파라미터 공간의 최솟값 개수는 함수의 개수를 그만큼 부풀려 셉니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.1rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.78em;">

| 주장 | 지위 | 성립 조건 |
|---|---|---|
| 경사하강은 $w_0+A^+(b-Aw_0)$에 선다 | 정리 | 선형, 안정 학습률 |
| 분리 가능 데이터에서 최대 마진으로 | 정리 | 선형, 지수 꼬리 손실 |
| 평평함은 재매개변수화로 조작된다 | 정리 | ReLU 동차성 |
| 유한 학습률이 $\lVert\nabla L\rVert^2$을 벌한다 | 유도 | $\eta\lambda_{\max}\ll2$ |
| 유효 온도가 $\eta/B$에 비례 | 유도 | 연속 극한, 가우시안 잡음 |
| 곡률이 $2/\eta$에서 멈춘다 | 관찰 | 전체 배치 |
| 평평한 최솟값이 잘 일반화한다 | 관찰 | 교란 변수 통제 필요 |
| SGD가 자유 에너지를 최소화한다 | 은유 | 등방 잡음 가정이 거짓 |

</div>

- (표 34.2에서) 같은 문장 안에서 등급이 다른 주장을 섞지 않습니다.

- 다음 주(35장): 특징이 움직이지 않는 학습과 움직이는 학습. 게으른 학습과 특징 학습.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
