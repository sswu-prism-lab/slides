---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">3주차: 경사 기반 최적화와 지형</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span class="text-gray-900 dark:text-gray-100">경사 기반 최적화와 지형</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">경사하강과 미니배치 (3.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">수렴 보장의 기초 (3.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모멘텀과 가속 (3.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">적응적 방법과 Adam의 분산 추정 (3.4, 3.6절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">배치 크기와 학습률의 스케일링 (3.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임계 배치 크기 (3.8절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">볼록성 없는 지형 (4.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임계점과 안장점 (4.4절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 1주차(1.6절): 초과 위험은 근사 오차, 추정 오차, 최적화 오차로 나뉘었습니다. 이번 주는 셋째 항입니다.

- 지난주(2.1절): 로그우도가 표본별 합으로 쪼개지므로 미니배치의 평균 기울기가 전체 기울기의 불편 추정량이 됩니다.

- 지난주(2.3절): 소프트맥스 교차엔트로피의 기울기는 $q-\mathbf{y}$였습니다. 기울기를 싸게 얻을 수 있다는 것이 이번 주의 전제입니다.

<div class="sub-item">

손실이 정해졌으니 그것을 줄이는 방법을 다룹니다. 이번 주의 보장은 대부분 볼록하거나 평활한 함수에 대한 것이고, 그것이 신경망에서 어디까지 통하는지가 B회차의 주제입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 학습률은 얼마까지 키울 수 있고, 그 한계는 무엇이 정합니까?

- 조건수가 나쁘면 경사하강은 얼마나 느려지고, 모멘텀은 그것을 얼마나 고칩니까?

- Adam에 warmup이 필요한 이유는 무엇입니까?

- 배치를 $k$배로 키울 때 학습률을 $k$배로 올리는 규칙은 언제 성립하고 언제 깨집니까?

- 볼록하지 않은 손실에서 경사하강이 왜 작동합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">경사하강과 미니배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">수렴 보장의 기초</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모멘텀과 가속</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적응적 방법과 Adam의 분산 추정</span></p>
</div>
</div>

---
layout: prism
heading: 경사하강과 미니배치 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 목적함수 $f(\theta)=\frac1n\sum_{i=1}^n\ell_i(\theta)$에 대해 인덱스 집합 $\mathcal{B}_t$로 $\theta_{t+1}=\theta_t-\eta\hat g_t$, $\hat g_t=\frac{1}{|\mathcal{B}_t|}\sum_{i\in\mathcal{B}_t}\nabla\ell_i(\theta_t)$를 반복합니다. $|\mathcal{B}|=n$이면 [배치 경사하강]{.hl}, $1$이면 [확률적 경사하강(SGD)]{.hl}, 그 사이가 [미니배치]{.hl}입니다.

- (명제 3.1.1) 균등 복원추출이면 $\mathbb{E}[\hat g]=\nabla f(\theta)$입니다. 기댓값의 선형성 한 줄입니다.

- (명제 3.1.2) 표본별 기울기의 공분산을 $\Sigma(\theta)$라 하면

$$
\mathrm{Cov}[\hat g]=\frac{\Sigma(\theta)}{B},\qquad \mathbb{E}\|\hat g-\nabla f(\theta)\|^2=\frac{\mathrm{tr}\,\Sigma(\theta)}{B}
$$

- 잡음의 표준편차는 $\sqrt B$로만 줄어듭니다. 배치를 4배로 키워 4배의 계산을 써도 잡음은 절반입니다. 큰 배치의 수확 체감이 여기서 시작합니다.

<div class="sub-item">

실제 구현은 에폭마다 섞어 비복원으로 훑습니다. 한 에폭 안의 배치들이 독립이 아니지만 잡음 규모에 대한 결론은 유지됩니다.

</div>

---
layout: prism
heading: "경사하강과 미니배치 (2/2): 하강 보조정리"
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch03-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- [$L$-평활]{.hl}: $\|\nabla f(\theta)-\nabla f(\theta')\|\leq L\|\theta-\theta'\|$. 두 번 미분 가능하면 헤시안의 최대 고윳값이 $L$ 이하입니다.

- (정리 3.1.3) $\theta'=\theta-\eta\nabla f(\theta)$이면

$$
f(\theta')\leq f(\theta)-\eta\Big(1-\frac{L\eta}{2}\Big)\|\nabla f(\theta)\|^2
$$

- $0<\eta<2/L$이면 한 스텝마다 손실이 줄어듭니다. 볼록성은 쓰지 않았습니다. 평활성만으로 얻는 보장입니다.

- 학습률의 상한은 가장 가파른 방향의 곡률이 정합니다. 그 값에서 완만한 방향은 느리게 갑니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">경사하강과 미니배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">수렴 보장의 기초</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모멘텀과 가속</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적응적 방법과 Adam의 분산 추정</span></p>
</div>
</div>

---
layout: prism
heading: 수렴 보장의 기초 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- [$\mu$-강볼록]{.hl}: $f(\theta')\geq f(\theta)+\nabla f(\theta)^\top(\theta'-\theta)+\frac\mu2\|\theta'-\theta\|^2$. 평활성이 위쪽 이차 한계라면 강볼록성은 아래쪽 이차 한계입니다. [조건수]{.hl}는 $\kappa\triangleq L/\mu$입니다.

- (명제 3.2.1) 강볼록이면 $\|\nabla f(\theta)\|^2\geq2\mu(f(\theta)-f^*)$입니다. 기울기가 작으면 최솟값에 가깝다는 것을 보증합니다.

- (정리 3.2.2) $\eta=1/L$이면 하강 보조정리가 $f(\theta_{t+1})\leq f(\theta_t)-\frac{1}{2L}\|\nabla f(\theta_t)\|^2$이고, 위 부등식을 넣으면

$$
f(\theta_t)-f^*\leq\Big(1-\frac\mu L\Big)^t\big(f(\theta_0)-f^*\big)
$$

- 스텝마다 오차가 일정 비율로 줄어듭니다(선형 수렴). $\varepsilon$까지 필요한 스텝 수는 $t\geq\kappa\log\frac{f(\theta_0)-f^*}{\varepsilon}$입니다. 조건수에 비례합니다.

- 이차 함수에서 최적 학습률은 $\eta^*=\frac{2}{\mu+L}$이고 수축 인자는 $\frac{\kappa-1}{\kappa+1}$입니다.

---
layout: prism
heading: 수렴 보장의 기초 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.08rem 0.7rem; }
</style>

- (정리 3.2.3, 비볼록) $L$-평활이고 아래로 유계이면 $\eta=1/L$에서

$$
\min_{0\leq t<T}\|\nabla f(\theta_t)\|^2\leq\frac{2L(f(\theta_0)-f^*)}{T}
$$

- 하강 보조정리를 $t$에 대해 더하는 망원 합입니다. 보장의 목적어는 기울기의 크기입니다. 정류점에 가까워질 뿐, 그 점이 최솟값이라는 말은 없습니다.

- 확률적 기울기에서는 고정 학습률로 수렴하지 않습니다. 로빈스–먼로 조건 $\sum_t\eta_t=\infty$, $\sum_t\eta_t^2<\infty$가 필요합니다.

- 이 보장들과 신경망 사이의 간극은 셋입니다.

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.8em;">

| 간극 | 이론의 가정 | 신경망에서 |
|---|---|---|
| 볼록성 | 강볼록 또는 볼록 | 성립하지 않음 (B회차) |
| 평활 상수 | 전역 상수 $L$ | 위치마다, 학습 중에도 변함 |
| 보장의 목적어 | 학습 손실 또는 기울기 | 관심은 시험 성능 |

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">경사하강과 미니배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">수렴 보장의 기초</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">모멘텀과 가속</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적응적 방법과 Adam의 분산 추정</span></p>
</div>
</div>

---
layout: prism
heading: 모멘텀과 가속 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- [무거운 공(heavy ball)]{.hl} 방법. 식 (3.11):

$$
v_{t+1}=\beta v_t+\nabla f(\theta_t),\qquad \theta_{t+1}=\theta_t-\eta v_{t+1}
$$

- 가파른 방향에서는 부호가 번갈아 바뀌는 기울기가 상쇄되고, 완만한 방향에서는 같은 부호가 쌓입니다.

- (정리 3.3.1) 고윳값이 $[\mu,L]$에 있는 이차 함수에서

$$
\eta^*=\Big(\frac{2}{\sqrt L+\sqrt\mu}\Big)^2,\quad \beta^*=\Big(\frac{\sqrt\kappa-1}{\sqrt\kappa+1}\Big)^2\ \Rightarrow\ \text{수축 인자 }\frac{\sqrt\kappa-1}{\sqrt\kappa+1}
$$

- 증명의 골격: 고유방향마다 2계 점화식 $\theta_{t+1}=(1+\beta-\eta\lambda)\theta_t-\beta\theta_{t-1}$을 얻습니다. 특성방정식의 근이 복소수이면 크기가 $\sqrt\beta$입니다. 모든 $\lambda\in[\mu,L]$이 그 영역 $(1-\sqrt\beta)^2\leq\eta\lambda\leq(1+\sqrt\beta)^2$에 들어오도록 맞춥니다.

- 조건수 의존성이 $\kappa$에서 $\sqrt\kappa$로 바뀝니다. $\kappa=10^4$이면 필요한 스텝이 만 단위에서 백 단위로 줄어듭니다.

---
layout: prism
heading: 모멘텀과 가속 (2/2)
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch03-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 일정한 기울기 $g$ 아래에서 속도는 $g/(1-\beta)$로 수렴합니다. [유효 학습률]{.hl}은 $\eta/(1-\beta)$입니다. $\beta=0.9$는 학습률을 10배로 올리는 것과 같은 효과를 포함합니다.

- 실습: 같은 유효 학습률로 맞추면 모멘텀의 이득 대부분이 사라집니다. 비교할 때 무엇을 고정했는지 확인해야 합니다.

- 네스테로프 가속은 앞을 내다본 지점에서 기울기를 평가합니다. 볼록 평활 함수에서 $O(1/T^2)$이고, 1차 방법으로는 이보다 빠를 수 없습니다.

- 기울기에 잡음이 있으면 가속의 이점은 사라집니다. 병목이 곡률이 아니라 잡음이기 때문입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 조건수, 학습률, 모멘텀"
---

<MomentumPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">경사하강과 미니배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">수렴 보장의 기초</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모멘텀과 가속</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">적응적 방법과 Adam의 분산 추정</span></p>
</div>
</div>

---
layout: prism
heading: 적응적 방법 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.7rem; }
</style>

- 좌표별로 기울기 제곱의 통계를 모아 스텝을 나눕니다(표 3.1).

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.78em;">

| 방법 | 둘째 모멘트 | 갱신 |
|---|---|---|
| AdaGrad | $s_t=s_{t-1}+g_t^2$ | $\theta_t-\eta\,g_t/(\sqrt{s_t}+\epsilon)$ |
| RMSProp | $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$ | $\theta_t-\eta\,g_t/(\sqrt{v_t}+\epsilon)$ |
| Adam | 위와 같음, $m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$ | $\theta_t-\eta\,\hat m_t/(\sqrt{\hat v_t}+\epsilon)$ |
| AdamW | Adam과 같음 | Adam 갱신 $-\,\eta\lambda\theta_t$ (분리된 감쇠) |

</div>

- AdaGrad는 제곱을 누적하므로 유효 학습률이 단조 감소합니다. RMSProp과 Adam은 지수이동평균으로 오래된 기울기를 잊습니다.

- (명제 3.4.1) 0에서 시작한 지수이동평균은 $\mathbb{E}[m_t]=(1-\beta_1^t)\mathbb{E}[g]$로 편향됩니다. [편향 보정]{.hl} $\hat m_t=m_t/(1-\beta_1^t)$, $\hat v_t=v_t/(1-\beta_2^t)$가 이것을 고칩니다.

- $\epsilon$은 하이퍼파라미터입니다. $\epsilon\gg\sqrt{\hat v}$이면 SGD처럼, $\epsilon\to0$이면 부호 하강처럼 움직입니다.

---
layout: prism
heading: 적응적 방법 (2/2)
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch03-fig-4-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 층마다 기울기의 RMS가 자릿수 단위로 다릅니다. Adam의 갱신 크기는 층에 걸쳐 평탄해집니다.

- AdaGrad의 유효 학습률은 학습이 진행되며 무너집니다.

- Adam 원 논문의 수렴 증명에는 결함이 있었고, 정리 자체가 거짓임이 뒤에 밝혀졌습니다(3.4.5항). 잘 작동하는 것과 보장이 있는 것은 다른 문제입니다.

- Adam과 SGD의 일반화 격차는 상당 부분 튜닝 예산의 비대칭에서 옵니다. 양쪽을 같은 예산으로 튜닝하면 격차가 줄어듭니다.

</div>
</div>

---
layout: prism
heading: Adam의 분산 추정과 warmup
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch03-fig-6-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 3.6.1) 편향 보정된 $\hat v_t$가 평균 내는 유효 표본 수는

$$
N_\mathrm{eff}(t)=\frac{1+\beta_2}{1-\beta_2}\cdot\frac{1-\beta_2^t}{1+\beta_2^t}
$$

- $\beta_2=0.999$이면 $N_\mathrm{eff}(\infty)\approx1999$이지만 $N_\mathrm{eff}(1)=1$, $N_\mathrm{eff}(10)\approx10$입니다. 초반의 분모는 표본 몇 개로 잡은 추정치입니다.

- 편향 보정은 평균을 맞추고 분산은 고치지 못합니다. 초반에 분모가 우연히 작으면 스텝이 커집니다.

- warmup의 근거 넷: Adam의 초기 분산, 초기 곡률($2/L_t$가 초반에 좁음), 큰 배치, 구조의 병리(Post-LN).

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 둘째 모멘트는 표본 몇 개의 평균인가"
---

<AdamNeffPlay />

---
layout: prism
heading: "실험: 수축 인자와 유효 표본 수"
---

<PyRunner>

```python
import numpy as np
def steps_gd(kappa, tol=1e-6):
    lam = np.array([1.0, kappa]); eta = 2 / (1 + kappa); th = np.ones(2); t = 0
    while np.abs(th).max() > tol: th = th - eta * lam * th; t += 1
    return t
def steps_hb(kappa, tol=1e-6):
    lam = np.array([1.0, kappa]); r = np.sqrt(kappa)
    eta, beta = (2 / (r + 1)) ** 2, ((r - 1) / (r + 1)) ** 2
    th = np.ones(2); prev = th.copy(); t = 0
    while np.abs(th).max() > tol: th, prev = (1 + beta - eta * lam) * th - beta * prev, th; t += 1
    return t
print("kappa   GD 인자   GD 스텝   무거운 공 인자   무거운 공 스텝")
for k in [10, 100, 1000]:
    r = np.sqrt(k)
    a, b = (k - 1) / (k + 1), (r - 1) / (r + 1)
    print(f"{k:5d}   {a:.4f}   {steps_gd(k):7d}   {b:12.4f}   {steps_hb(k):12d}")
neff = lambda t, b: (1 + b) / (1 - b) * (1 - b ** t) / (1 + b ** t)
print("beta2 = 0.999:", {t: round(neff(t, 0.999), 1) for t in [1, 10, 100, 1000, 10000]})
rng = np.random.default_rng(0); b2 = 0.999; g = rng.normal(size=(20000, 10)); v = np.zeros(20000)
for t in range(1, 11): v = b2 * v + (1 - b2) * g[:, t - 1] ** 2
vhat = v / (1 - b2 ** 10)
print(f"t = 10: 보정된 v의 평균 {vhat.mean():.3f} (참값 1),  1/sqrt(v) 의 5%–95% 범위 "
      f"{np.percentile(1 / np.sqrt(vhat), 5):.2f} – {np.percentile(1 / np.sqrt(vhat), 95):.2f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 학습률과 조건수"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $f(\theta)=\frac12(\theta_1^2+100\,\theta_2^2)$입니다. $L$, $\mu$, $\kappa$를 구하세요. 경사하강이 발산하지 않는 학습률의 범위는 무엇입니까?

- (b) 최적 학습률 $\eta^*$와 그때의 수축 인자를 구하세요. 오차를 $10^{-3}$배로 줄이는 데 대략 몇 스텝이 필요합니까? $\ln10^3\approx6.9$, $\ln(99/101)\approx-0.02$입니다.

- (c&#41; 무거운 공 방법의 최적 $\beta^*$와 수축 인자를 구하고, 같은 정밀도에 필요한 스텝 수를 구하세요. $\ln(9/11)\approx-0.2$입니다.

- (d) $\beta_2=0.999$인 Adam의 10번째 스텝에서 둘째 모멘트 추정은 표본 몇 개의 평균에 해당합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 학습률과 조건수"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $L=100$, $\mu=1$, $\kappa=100$입니다. 범위는 $0<\eta<2/L=0.02$입니다. 가파른 방향이 상한을 정합니다.

- (b) $\eta^*=\frac{2}{101}\approx0.0198$, 인자는 $\frac{99}{101}\approx0.980$입니다. 스텝 수는 $6.9/0.02\approx345$입니다.

- (c&#41; $\sqrt\kappa=10$이므로 $\beta^*=(9/11)^2\approx0.669$, 인자는 $9/11\approx0.818$입니다. 스텝 수는 $6.9/0.2\approx35$입니다. 열 배 차이이고, $\sqrt\kappa$배입니다.

- (d) $N_\mathrm{eff}(10)\approx10$입니다. 충분히 지난 뒤의 약 2000개에 견주면 200분의 1입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 평활성만으로 $\eta<2/L$에서 손실 감소가 보장됩니다. 학습률의 상한은 가장 큰 곡률이 정합니다.

- 강볼록에서는 선형 수렴하고 스텝 수는 $\kappa$에 비례합니다. 비볼록에서는 기울기가 작아진다는 보장만 남습니다.

- 모멘텀은 $\kappa$를 $\sqrt\kappa$로 바꿉니다. 유효 학습률 $\eta/(1-\beta)$를 맞추고 비교해야 합니다.

- Adam은 좌표별 규모를 맞춥니다. 초반의 둘째 모멘트 추정은 표본 몇 개짜리이고, warmup이 그 구간을 넘깁니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">잡음과 지형: 배치 크기, 임계 배치, 볼록성 없는 지형</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">배치 크기와 학습률의 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 배치 크기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">볼록성 없는 지형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계점과 안장점</span></p>
</div>
</div>

---
layout: prism
heading: 배치 크기와 학습률의 스케일링
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch03-fig-7-3.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 3.7.1, 선형 규칙) $k$스텝 동안 기울기가 거의 변하지 않으면, 배치 $B$·학습률 $\eta$의 $k$스텝과 배치 $kB$·학습률 $k\eta$의 한 스텝은 같은 이동을 줍니다.

- (명제 3.7.2, 제곱근 규칙) 스텝 수를 고정하고 잡음 규모 $\eta^2/B$를 보존하려면 $\eta\propto\sqrt B$입니다.

- 실습: 실측 지수는 약 0.9로 선형에 가깝다가, $B\approx512$부터 $\eta^*(B)$가 평평해집니다.

- 규칙이 깨지는 자리: 병목이 잡음에서 곡률로 넘어가는 지점입니다. $\eta<2/L$은 배치를 아무리 키워도 풀리지 않습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 크기와 학습률의 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임계 배치 크기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">볼록성 없는 지형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계점과 안장점</span></p>
</div>
</div>

---
layout: prism
heading: 임계 배치 크기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (정리 3.8.1) 손실을 2차까지 전개하고 미니배치 기울기의 기댓값을 취하면, 한 스텝의 기대 손실 감소는 식 (3.19):

$$
\mathbb{E}[\Delta f]=\eta\|g\|^2-\frac{\eta^2}{2}\Big(g^\top Hg+\frac{\mathrm{tr}(H\Sigma)}{B}\Big)
$$

- 첫 항은 기울기 방향의 이득, 괄호의 첫 항은 곡률의 비용, 둘째 항은 잡음의 비용입니다. $\eta$에 대해 최적화하면 식 (3.20):

$$
\mathbb{E}[\Delta f]^*=\frac{\Delta f_{\max}}{1+B_\mathrm{noise}/B},\qquad B_\mathrm{noise}\triangleq\frac{\mathrm{tr}(H\Sigma)}{g^\top Hg}\approx\frac{\mathrm{tr}\,\Sigma}{\|g\|^2}
$$

- $B\ll B_\mathrm{noise}$이면 스텝당 진전이 $B$에 비례합니다. 표본 하나하나가 제 몫을 합니다. $B\gg B_\mathrm{noise}$이면 진전이 $\Delta f_{\max}$에서 포화하고 추가 표본은 낭비입니다.

- [임계 배치 크기]{.hl} $B_\mathrm{noise}$는 잡음 대 신호의 비입니다. 전체 기울기가 작아지는 학습 후반으로 갈수록 커집니다.

---
layout: prism
heading: 임계 배치 크기 (2/2)
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch03-fig-8-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 같은 손실에 도달하는 데 드는 스텝 수 $S$와 표본 수 $E$의 교환. 식 (3.21):

$$
\Big(\frac{S}{S_{\min}}-1\Big)\Big(\frac{E}{E_{\min}}-1\Big)=1
$$

- $B=B_\mathrm{noise}$에서 스텝과 표본이 각각 최소의 2배입니다. 시간과 계산의 균형점입니다.

- 추정: $\mathbb{E}\|\hat g_B\|^2=\|g\|^2+\mathrm{tr}\,\Sigma/B$이므로 크기가 다른 두 배치의 기울기 제곱 노름으로 $\|g\|^2$과 $\mathrm{tr}\,\Sigma$를 풉니다.

- 임계 배치는 학습이 진행되며 커집니다. 배치 크기를 학습 중에 키우는 일정의 근거입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 배치를 키우면 무엇을 얻는가"
---

<CriticalBatchPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 크기와 학습률의 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 배치 크기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">볼록성 없는 지형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계점과 안장점</span></p>
</div>
</div>

---
layout: prism
heading: 볼록성 없는 지형 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 볼록성이 주던 것은 셋입니다. 국소 = 전역, 기울기 0이라는 최적성 인증서, 수렴률입니다. 신경망은 셋을 모두 잃습니다.

- (정의 4.3.1) [폴랴크–워야시에비치(PL) 조건]{.hl}. 식 (4.9):

$$
\tfrac12\|\nabla f(\theta)\|^2\geq\mu\big(f(\theta)-f^*\big)
$$

- A회차의 명제 3.2.1 그대로입니다. 선형 수렴의 증명이 쓴 것은 볼록성이 아니라 이 부등식뿐이었습니다.

- (정리 4.3.1) $L$-평활이고 PL 조건을 만족하면 $\eta=1/L$의 경사하강이 $f(\theta_t)-f^*\leq(1-\mu/L)^t(f(\theta_0)-f^*)$로 수렴합니다. $f(\theta)=\theta^2+3\sin^2\theta$는 볼록하지 않지만 PL을 만족합니다.

- PL 아래에서는 정류점이 모두 전역 최솟값입니다. 최솟값이 하나일 필요는 없습니다.

- 보간 조건(모든 표본을 맞히는 $\theta^*$가 존재)에서는 $\Sigma(\theta^*)=0$이라서 고정 학습률의 SGD도 선형 수렴합니다.

---
layout: prism
heading: "볼록성 없는 지형 (2/2): 모드 연결성"
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch04-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 신경망의 손실에는 대칭이 있습니다. 은닉 유닛 $m$개를 순열하면 같은 함수이므로 최솟값의 사본이 $m!$개입니다. ReLU에는 층 사이의 스케일 대칭도 있습니다.

- 따라서 두 해를 직선으로 이으면 그 사이에 손실 장벽이 있는 것이 보통입니다.

- 실습: 순열을 맞춰 정렬한 뒤에 이으면 장벽이 줄어들고, 폭이 넓을수록 0에 가까워집니다.

- 서로 다른 시드의 해들이 대칭을 걷어 내면 같은 골짜기에 있다는 관찰입니다. 정리가 아니라 경험적 사실입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 크기와 학습률의 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 배치 크기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">볼록성 없는 지형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임계점과 안장점</span></p>
</div>
</div>

---
layout: prism
heading: 임계점과 안장점 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 기울기가 0인 점을 헤시안의 음의 고윳값 수(지표)로 분류합니다. 지표가 0이면 국소 최솟값, 그 밖은 안장점입니다.

- 발견법: $d$개 고윳값의 부호가 독립이고 대칭이라면 모두 양일 확률은 $2^{-d}$입니다. 고차원의 임계점은 거의 모두 안장점입니다. 독립 가정은 성립하지 않으므로 숫자가 아니라 방향만 받아들입니다.

- (정의 4.4.1) [엄격 안장(strict saddle)]{.hl}은 음의 고윳값을 적어도 하나 가진 안장점입니다. 그 방향의 성분은 경사하강 아래에서 $(1+\eta|\lambda|)^t$로 자랍니다.

- 탈출은 보장되지만 시간이 문제입니다. 음의 곡률 방향의 초기 성분이 0에 가까우면 오래 머뭅니다. 섭동을 넣은 경사하강(또는 SGD의 잡음)이 이것을 다항 시간으로 줄입니다.

- 헤시안 스펙트럼의 전형적인 모양: 0 주변의 벌크, 클래스 수 규모의 큰 이상치 몇 개, 학습 초반의 음의 꼬리입니다.

---
layout: prism
heading: "임계점과 안장점 (2/2): 안정성의 가장자리"
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch04-fig-4-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 전체 배치 경사하강에서 헤시안의 최대 고윳값 $\lambda_{\max}$가 학습 중에 올라가 $2/\eta$ 근처에서 멈추고, 그 경계를 15–20% 웃돌며 맴돕니다.

- A회차의 $\eta<2/L$은 $L$이 상수라는 전제였습니다. 실제로는 곡률이 학습률에 맞춰 움직입니다. 손실은 단조 감소하지 않으면서도 장기적으로 내려갑니다.

- "나쁜 국소 최솟값에 빠졌다"는 설명은 근거가 약합니다. 학습 실패의 원인은 대개 발산과 불안정 쪽에 있습니다.

- 깊은 망에서 신호와 기울기가 어떻게 전파되는지는 다음 주에 다룹니다.

</div>
</div>

---
layout: prism
heading: "실험: 볼록하지 않아도 선형 수렴"
---

<PyRunner>

```python
import numpy as np
f = lambda th: th ** 2 + 3 * np.sin(th) ** 2            # 볼록하지 않지만 PL 조건을 만족 (4.3절)
df = lambda th: 2 * th + 3 * np.sin(2 * th)
grid = np.linspace(-6, 6, 200001); grid = grid[np.abs(grid) > 1e-3]
print(f"f'' 의 최솟값 {(2 + 6 * np.cos(2 * grid)).min():.2f} (음수이므로 볼록이 아님)")
mu = (0.5 * df(grid) ** 2 / f(grid)).min(); L = 8.0
print(f"PL 상수 mu = {mu:.3f},  평활 상수 L = {L},  보장된 수축 인자 1 - mu/L = {1 - mu / L:.4f}")
th = 5.0; vals = [f(th)]
for t in range(30): th -= df(th) / L; vals.append(f(th))
vals = np.array(vals); ok = vals[:-1] > 1e-12; ratio = vals[1:][ok] / vals[:-1][ok]
print("f(theta_t), t = 0, 1, ..., 7:", " ".join(f"{v:.1e}" for v in vals[:8]))
print(f"스텝별 수축비의 최댓값 {ratio.max():.4f}  (보장 {1 - mu / L:.4f} 이하)")
g2, trS = 4.0, 400.0                                    # ||g||^2 과 tr(Sigma): 임계 배치는 그 비
est = lambda B: g2 + trS / B                            # E||g_B||^2 = ||g||^2 + tr(Sigma)/B
B1, B2 = 8, 64; trS_hat = (est(B1) - est(B2)) / (1 / B1 - 1 / B2); g2_hat = est(B2) - trS_hat / B2
print(f"두 배치로 푼 값: ||g||^2 = {g2_hat:.2f}, tr Sigma = {trS_hat:.1f}, 임계 배치 = {trS_hat / g2_hat:.0f}")
for B in [10, 100, 1000]: print(f"  B = {B:5d}: 스텝당 진전은 최대의 {1 / (1 + 100 / B):.0%}")
```

</PyRunner>

---
layout: prism
heading: "연습: 배치와 지형"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 배치 256, 학습률 0.1로 잘 되는 설정이 있습니다. 배치를 1024로 키울 때 선형 규칙과 제곱근 규칙이 권하는 학습률은 각각 얼마입니까?

- (b) $\mathrm{tr}\,\Sigma=400$, $\|g\|^2=4$입니다. 임계 배치 크기는 얼마입니까? $B=10$, $100$, $1000$에서 스텝당 진전은 최대치의 몇 배입니까?

- (c&#41; 위 설정에서 배치를 100에서 1000으로 키우면 스텝당 진전은 몇 배가 됩니까? 표본당 효율은 어떻게 됩니까?

- (d) 임계점에서 헤시안의 고윳값이 $(3,\ 0.5,\ -0.1)$입니다. 이 점의 종류는 무엇입니까? $\eta=0.1$의 경사하강에서 음의 곡률 방향 성분이 100배가 되는 데 몇 스텝이 걸립니까? $\ln100\approx4.6$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 배치와 지형"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 선형 규칙은 $0.1\times4=0.4$, 제곱근 규칙은 $0.1\times2=0.2$입니다. 어느 쪽이든 $2/L$을 넘으면 쓸 수 없습니다.

- (b) $B_\mathrm{noise}\approx400/4=100$입니다. 진전은 $\frac{1}{1+100/B}$이므로 차례로 $0.09$, $0.5$, $0.91$배입니다.

- (c&#41; $0.91/0.5\approx1.8$배입니다. 표본을 10배 쓰고 진전은 1.8배이므로 표본당 효율은 약 5.5분의 1로 떨어집니다.

- (d) 음의 고윳값이 하나 있으므로 엄격 안장입니다. 한 스텝에 $1+0.1\times0.1=1.01$배이므로 $4.6/\ln1.01\approx460$스텝입니다. 탈출은 되지만 느립니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 선형 규칙은 잡음이 병목일 때의 규칙입니다. 임계 배치 $B_\mathrm{noise}\approx\mathrm{tr}\,\Sigma/\|g\|^2$를 넘으면 배치를 키워도 스텝당 진전이 늘지 않습니다.

- 선형 수렴에 필요한 것은 볼록성이 아니라 PL 부등식입니다. 과매개변수화와 보간이 그 조건을 그럴듯하게 만듭니다.

- 고차원의 임계점은 대부분 안장점이고 엄격 안장은 탈출됩니다. 곡률은 고정된 상수가 아니라 학습률에 맞춰 움직입니다.

- 강의 뒤 읽기: 3.1–3.4, 3.6–3.8절, 4.3–4.4절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

3.5절(학습률 스케줄), 4.1–4.2절(곡률을 쓰는 방법, 근접 경사법), 4.5절(하이퍼파라미터 탐색)은 읽기로 넘깁니다.

</div>

- 다음 주: 자동미분과 초기화. 기울기를 어떻게 계산하고, 깊은 망에서 신호가 어떻게 전파되는지를 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
