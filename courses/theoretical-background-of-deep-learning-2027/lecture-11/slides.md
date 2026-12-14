---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 11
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">11주차: 점수 기반 모델과 확산</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span class="text-gray-900 dark:text-gray-100">점수 기반 모델과 확산</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">전방 확산 과정과 잡음 스케줄 (29.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임의 시각으로 한 번에 뛰기 (29.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">잡음 제거가 곧 점수 추정이다 (29.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">에너지 기반 모델과 점수 정합 (29.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">분배함수를 피하는 세 가지 길 (29.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">랑주뱅 동역학과 표본화 (29.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">확률 흐름 ODE (30.1절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 지난주(26.2절): $\log p=\mathrm{ELBO}+$격차였고, 인코더 $q_\phi(z|x)$를 학습했습니다. 확산은 그 인코더를 고정된 잡음 주입으로 바꾼 계층 VAE입니다.

- 지난주(25.2절): 확산은 우도가 가장 나빴고 표본이 가장 좋았으며, NFE를 손잡이로 가졌습니다. 오늘 그 이유를 봅니다.

- 5주차(9.5절): 잔차 갱신의 연속 극한이 상미분방정식이었습니다. 표본화가 방정식의 적분이 됩니다.

- 3주차(3.1절): 기울기에 잡음을 더한 갱신. 랑주뱅 동역학은 잡음의 크기를 정확히 맞춘 경사 상승입니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 데이터에 잡음을 조금씩 더하는 과정을 왜 한 번에 건너뛸 수 있습니까?

- 잡음을 맞히는 회귀가 어떻게 밀도의 기울기를 줍니까?

- 정규화 상수를 모르는 모델을 어떻게 학습합니까?

- 점수만 알면 표본을 뽑을 수 있습니까? 무엇이 방해합니까?

- 잡음 없이 표본을 뽑는 방정식이 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">전방 확산 과정과 잡음 스케줄</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임의 시각으로 한 번에 뛰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">잡음 제거가 곧 점수 추정이다</span></p>
</div>
</div>

---
layout: prism
heading: 전방 확산 과정과 잡음 스케줄 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 34rem;" />

- (정의 29.1.1) $\beta_1,\ldots,\beta_T\in(0,1)$에 대해 [전방 확산]{.hl}. 식 (29.1):

$$
q(x_t|x_{t-1})=\mathcal{N}\big(x_t;\ \sqrt{1-\beta_t}\,x_{t-1},\ \beta_tI\big),\qquad t=1,\ldots,T
$$

- 학습되는 것이 없습니다. 신호를 조금 줄이고 잡음을 조금 더합니다. 계층 VAE에서 학습되는 추론 분포를 고정된 잡음 주입으로 바꾸고 잠재 차원을 데이터 차원에 맞춘 것입니다.

- 연속 시간으로 쓰면 $\mathrm{d}x=-\frac12\beta(t)\,x\,\mathrm{d}t+\sqrt{\beta(t)}\,\mathrm{d}w$입니다. 식 (29.4).

---
layout: prism
heading: 전방 확산 과정과 잡음 스케줄 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 같은 과정에 표기가 여럿입니다. 분산 보존형(위의 식), 분산 폭발형 $x_t=x_0+\sigma_t\epsilon$, 연속 시간 SDE. 대응은 $\bar\alpha_t=\frac{1}{1+\sigma_t^2}$입니다. 논문을 읽다 막히는 곳의 상당수가 이 대응입니다.

- [잡음 스케줄]{.hl}은 $\beta_t$ 수열을 고르는 일입니다. 선형 스케줄은 $\beta_t$를 $10^{-4}$에서 $0.02$까지 등간격으로, 코사인 스케줄은 $\bar\alpha_t$를 코사인 제곱 곡선으로 줍니다.

- 스케줄을 비교하는 공통 축은 로그 신호 대 잡음 비입니다. 식 (29.5):

$$
\lambda_t=\log\frac{\bar\alpha_t}{1-\bar\alpha_t},\qquad \bar\alpha_t=\prod_{s\leq t}(1-\beta_s)
$$

- 같은 스케줄이 해상도마다 다르게 작동합니다. 해상도 $r$에서 이웃 픽셀의 평균이 잡음을 줄이므로 유효한 $\lambda$가 $2\log(r/r_0)$만큼 옮겨 갑니다. 식 (29.6). 고해상도에서는 같은 $t$에서 신호가 더 많이 남습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">전방 확산 과정과 잡음 스케줄</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임의 시각으로 한 번에 뛰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">잡음 제거가 곧 점수 추정이다</span></p>
</div>
</div>

---
layout: prism
heading: 임의 시각으로 한 번에 뛰기
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정리 29.2.1) $\bar\alpha_t=\prod_{s\leq t}(1-\beta_s)$이면. 식 (29.7):

$$
q(x_t|x_0)=\mathcal{N}\big(x_t;\ \sqrt{\bar\alpha_t}\,x_0,\ (1-\bar\alpha_t)I\big),\qquad x_t=\sqrt{\bar\alpha_t}\,x_0+\sqrt{1-\bar\alpha_t}\,\epsilon
$$

- 귀납입니다. 가우시안의 합은 가우시안이고 분산이 $\alpha_t(1-\bar\alpha_{t-1})+(1-\alpha_t)=1-\bar\alpha_t$로 닫힙니다($\alpha_t=1-\beta_t$).

- 이 한 줄이 확산을 실용적으로 만들었습니다. 없으면 $x_t$를 얻으려고 연쇄를 $t$번 돌려야 합니다. 있으면 $t$를 무작위로 뽑아 한 번에 $x_t$를 만들고 그 시각의 손실만 계산합니다.

- $q(x_s|x_t,x_0)$도 폐형식의 가우시안입니다. $x_0$만 알면 어느 두 시각 사이든 건너뜁니다. 가우시안의 특권입니다.

- $t$를 어떤 분포에서 뽑는가와 손실에 어떤 가중을 주는가는 분리되지 않습니다. 둘의 곱만 의미가 있습니다.

---
layout: prism
heading: "플레이그라운드: 스케줄과 한 번에 뛰기"
---

<ForwardPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">전방 확산 과정과 잡음 스케줄</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임의 시각으로 한 번에 뛰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">잡음 제거가 곧 점수 추정이다</span></p>
</div>
</div>

---
layout: prism
heading: 잡음 제거가 곧 점수 추정이다 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 29.3.1, 트위디 항등식) $x_t=a\,x_0+\sigma\epsilon$, $p_t$를 $x_t$의 주변 밀도라 하면. 식 (29.11), (29.12):

$$
\mathbb{E}[x_0|x_t]=\frac{x_t+\sigma^2\nabla_{x_t}\log p_t(x_t)}{a},\qquad \mathbb{E}[\epsilon|x_t]=-\sigma\,\nabla_{x_t}\log p_t(x_t)
$$

- 증명: $p_t(x_t)=\int p_0(x_0)\,\phi_\sigma(x_t-ax_0)\,\mathrm{d}x_0$를 미분하고 $p_t$로 나누면 베이즈 정리로 사후가 나타납니다:

$$
\nabla_{x_t}\log p_t(x_t)=-\frac{1}{\sigma^2}\,\mathbb{E}\big[x_t-a\,x_0\,\big|\,x_t\big]
$$

- 학습이 최소화하는 것은 $\mathbb{E}\|\epsilon-\hat\epsilon_\theta(x_t,t)\|^2$이고, 이차 손실의 최소해는 조건부 기댓값 $\mathbb{E}[\epsilon|x_t]$입니다. 따라서 식 (29.19):

$$
\nabla_x\log p_t(x)=-\frac{\hat\epsilon_\theta(x,t)}{\sqrt{1-\bar\alpha_t}}
$$

- [점수(score)]{.hl}를 밀도를 언급하지 않는 회귀 문제의 해로 얻습니다.

---
layout: prism
heading: 잡음 제거가 곧 점수 추정이다 (2/3)
---

<div style="display:grid; grid-template-columns: 2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 세 가지 파라미터화. $a=\sqrt{\bar\alpha_t}$, $s=\sqrt{1-\bar\alpha_t}$로 두면 $\hat\epsilon$-예측, $\hat x_0$-예측, $\hat v$-예측($v=a\,\epsilon-s\,x_0$)은 서로 선형 변환입니다. 식 (29.21):

$$
x_0=\frac{x_t-s\,\epsilon}{a},\qquad \epsilon=\frac{x_t-a\,x_0}{s}
$$

- $(x_t,v)$는 $(x_0,\epsilon)$을 각도 $\arctan(s/a)$만큼 돌린 좌표입니다.

- 정보는 같고 오차의 증폭이 다릅니다. $\epsilon$의 오차를 $x_0$의 오차로 옮기는 증폭률이 $s/a=e^{-\lambda/2}$입니다. 잡음이 큰 끝에서는 $\epsilon$-예측이, 작은 끝에서는 $x_0$-예측이 불안정합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 86%;" />

</div>
</div>

---
layout: prism
heading: 잡음 제거가 곧 점수 추정이다 (3/3)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- ELBO와 단순 손실 $L_\mathrm{simple}$은 잡음 수준별 가중만 다릅니다. $\lambda$를 균등하게 뽑고 가중 없이 학습하는 것이 ELBO의 최적화입니다(명제 29.3.2).

- 실습(29.3.5항): 64차원에서 가중 $w\equiv1$(ELBO)은 비트/차원이 가장 좋고(5.45 대 실무 가중 6.02) FID는 가장 나쁩니다(29.5 대 9.1).

- 가중은 "어느 잡음 수준이 중요한가"를 정합니다. 우도는 잡음이 작은 쪽의 세부에, 지각 품질은 중간 잡음 수준의 구조에 민감합니다.

- 지난주의 표에서 확산의 우도가 나빴던 이유가 이것입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 사후 평균과 점수"
---

<TweediePlay />

---
layout: prism
heading: "실험: 폐형식, 스케줄, 트위디"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); T = 1000; beta = np.linspace(1e-4, 0.02, T); ab = np.cumprod(1 - beta)
x0 = rng.choice([-1.0, 1.0], size=20000); t = 300
x = x0.copy()
for s in range(t): x = np.sqrt(1 - beta[s]) * x + np.sqrt(beta[s]) * rng.normal(size=x.size)   # 연쇄를 t 번
xc = np.sqrt(ab[t - 1]) * x0 + np.sqrt(1 - ab[t - 1]) * rng.normal(size=x0.size)                 # 한 번에
print(f"t = {t}: 순차  평균 {x.mean():+.3f} 분산 {x.var():.4f}   폐형식  평균 {xc.mean():+.3f} 분산 {xc.var():.4f}")
lam = lambda al: np.log(al / (1 - al))
print(f"선형 스케줄: alpha_bar_T = {ab[-1]:.2e},  log SNR 은 {lam(ab[0]):.1f} 에서 {lam(ab[-1]):.1f}")
tt = np.arange(1, T + 1) / T
abc = np.cos((tt + 0.008) / 1.008 * np.pi / 2) ** 2 / np.cos(0.008 / 1.008 * np.pi / 2) ** 2
for frac in [0.25, 0.5, 0.75]:
    i = int(frac * T) - 1
    l1, l2 = lam(ab[i]), lam(abc[i])
    print(f"  t/T = {frac}: 선형 {ab[i]:.3f} (lambda {l1:+.2f})   코사인 {abc[i]:.3f} (lambda {l2:+.2f})")
a, sg = np.sqrt(ab[t - 1]), np.sqrt(1 - ab[t - 1])       # 데이터가 +-1 이면 사후 평균은 tanh(a x_t / sigma^2)
grid = np.linspace(-2, 2, 9); g1 = lambda u, m: np.exp(-(u - m) ** 2 / (2 * sg ** 2))
dens = lambda u: 0.5 * g1(u, a) + 0.5 * g1(u, -a)
score = (np.log(dens(grid + 1e-4)) - np.log(dens(grid - 1e-4))) / 2e-4
print("x_t                 :", np.round(grid, 2))
print("E[x0 | x_t] (정확)  :", np.round(np.tanh(a * grid / sg ** 2), 3))
print("트위디 (x_t + s^2 score)/a :", np.round((grid + sg ** 2 * score) / a, 3))
xb = rng.choice([-1.0, 1.0], size=2_000_000); eb = rng.normal(size=xb.size); xtb = a * xb + sg * eb
sel = np.abs(xtb - 0.5) < 0.02; i5 = np.argmin(np.abs(grid - 0.5))
print(f"x_t 가 0.5 근처인 표본들: x0 의 평균 {xb[sel].mean():+.3f},  잡음의 평균 {eb[sel].mean():+.3f},",
      f" -sigma * score = {-sg * score[i5]:+.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 전방 과정과 점수"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $T=1000$, $\beta_t$가 $10^{-4}$에서 $0.02$까지 선형입니다. $\bar\alpha_T\approx\exp(-\sum_t\beta_t)$로 어림하세요. 마지막 시각에 신호의 계수 $\sqrt{\bar\alpha_T}$는 얼마입니까? $e^{-10.05}\approx4.3\times10^{-5}$입니다.

- (b) $\bar\alpha_t=0.25$인 시각에서 $x_t$를 $x_0$와 $\epsilon$으로 적으세요. 신호 대 잡음 비와 $\lambda_t$를 구하세요. $\ln3\approx1.10$입니다.

- (c&#41; 데이터가 $\pm1$에 반씩 있고 $x_t=x_0+\epsilon$($a=\sigma=1$)입니다. $\mathbb{E}[x_0|x_t]=\tanh(x_t)$입니다. $x_t=0.5$에서 사후 평균과 점수를 구하세요. $\tanh0.5\approx0.462$입니다.

- (d) $\bar\alpha_t=0.64$에서 망이 $\hat\epsilon=0.6$을 냈습니다. 점수와 $\hat x_0$를 $x_t=1$에 대해 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 전방 과정과 점수"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\sum_t\beta_t=1000\times\frac{10^{-4}+0.02}{2}=10.05$이므로 $\bar\alpha_T\approx4.3\times10^{-5}$, $\sqrt{\bar\alpha_T}\approx0.0066$입니다. 신호가 거의 남지 않습니다.

- (b) $x_t=0.5\,x_0+0.866\,\epsilon$입니다. 신호 대 잡음 비는 $0.25/0.75=\frac13$, $\lambda_t=-\ln3\approx-1.10$입니다.

- (c&#41; 사후 평균 0.462. 트위디에서 점수는 $(a\,\mathbb{E}[x_0|x_t]-x_t)/\sigma^2=0.462-0.5=-0.038$입니다. 음수입니다. 잡음이 커서 두 봉우리가 하나로 합쳐졌고, 점수는 그 꼭대기인 0 쪽을 가리킵니다.

- (d) $s=\sqrt{0.36}=0.6$, $a=0.8$입니다. 점수는 $-\hat\epsilon/s=-1.0$, $\hat x_0=(x_t-s\hat\epsilon)/a=(1-0.36)/0.8=0.8$입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 전방 과정은 학습되지 않는 잡음 주입이고, 스케줄은 로그 신호 대 잡음 비의 축 위에서 비교합니다.

- 가우시안이라서 임의의 시각으로 한 번에 뛸 수 있습니다. 학습이 시각 하나의 회귀가 됩니다.

- 잡음을 맞히는 회귀의 최소해가 점수입니다. 트위디 항등식이 사후 평균과 점수를 잇습니다.

- $\epsilon$, $x_0$, $v$ 예측은 같은 정보의 다른 좌표이고, 손실의 가중이 우도와 지각 품질 사이의 자리를 정합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">11주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">점수 정합과 표본화: 에너지 기반 모델, 랑주뱅 동역학, 확률 흐름 ODE</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">에너지 기반 모델과 점수 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분배함수를 피하는 세 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">랑주뱅 동역학과 표본화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 흐름 ODE</span></p>
</div>
</div>

---
layout: prism
heading: 에너지 기반 모델과 점수 정합 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정의 29.4.1) [에너지 기반 모델]{.hl}. 식 (29.24):

$$
p_\theta(x)=\frac{\exp(-E_\theta(x))}{Z(\theta)},\qquad Z(\theta)=\int\exp(-E_\theta(x))\,\mathrm{d}x
$$

- 대가는 분배함수 $Z(\theta)$입니다. 최대우도의 기울기에 모델에서 뽑은 표본의 기댓값이 들어옵니다. 식 (29.25):

$$
\nabla_\theta\log p_\theta(x)=-\nabla_\theta E_\theta(x)+\mathbb{E}_{x'\sim p_\theta}\big[\nabla_\theta E_\theta(x')\big]
$$

- 점수 $s_\theta(x)=\nabla_x\log p_\theta(x)=-\nabla_xE_\theta(x)$에는 $Z$가 없습니다. $x$로 미분하면 상수가 사라집니다.

- (정리 29.4.1, 점수 정합) 데이터 밀도가 경계에서 충분히 빨리 감쇠하면

$$
\tfrac12\,\mathbb{E}\big\|s_\theta-\nabla\log p_\mathrm{data}\big\|^2=\mathbb{E}\Big[\tfrac12\|s_\theta(x)\|^2+\mathrm{tr}\,\nabla_xs_\theta(x)\Big]+\text{상수}
$$

- 부분적분 한 번으로 데이터의 점수가 사라집니다. 우변은 데이터 표본만으로 계산됩니다.

---
layout: prism
heading: 에너지 기반 모델과 점수 정합 (2/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 대각합 $\mathrm{tr}\,\nabla_xs_\theta$는 차원만큼의 역전파가 듭니다. 우회가 둘입니다.

- 슬라이스 점수 정합: 무작위 방향 $v$로 사영해 $v^\top\nabla_x(s_\theta^\top v)$만 계산합니다.

- (명제 29.4.2, 잡음 제거 점수 정합) $\tilde x=x+\sigma\epsilon$이면 식 (29.32):

$$
\mathbb{E}\big\|s_\theta(\tilde x)-\nabla\log p_\sigma(\tilde x)\big\|^2=\mathbb{E}\Big\|s_\theta(\tilde x)+\frac\epsilon\sigma\Big\|^2+C
$$

- 트위디의 둘째 형태에서 바로 나옵니다. $s_\theta=-\hat\epsilon_\theta/\sigma$로 두면 A회차의 확산 손실과 가중만 다른 같은 식입니다.

- 점수 정합은 데이터가 저차원 다양체 위에 있으면 무너집니다. 잡음을 더하는 것이 그 처방이기도 합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 88%;" />

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에너지 기반 모델과 점수 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">분배함수를 피하는 세 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">랑주뱅 동역학과 표본화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 흐름 ODE</span></p>
</div>
</div>

---
layout: prism
heading: 분배함수를 피하는 세 가지 길
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-fig-5-5.png" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 100%; font-size: 0.8em;">

| 길 | 하는 일 | 포기하는 것 |
|---|---|---|
| 대조 발산 | 데이터에서 MCMC $k$걸음 | 유한한 $k$의 편향 |
| 점수 정합 | 점수를 맞춤 | 정규화 상수 |
| 잡음 대조 추정 | 데이터 대 잡음의 분류 | 잡음 분포에 민감 |

</div>

- 대조 발산의 편향은 진단하기 어렵습니다. 참 밀도와의 오차는 $k=1$에서 0.89, $k=60$에서 0.70으로 줄지만 실전에서는 볼 수 없는 양입니다.

- (명제 29.5.1) NCE의 최적 로짓은 $\log\frac{p_\mathrm{data}(x)}{\nu\,q(x)}$입니다. GAN의 판별자와 같은 것, 두 밀도의 비를 배웁니다. NCE만 정규화 상수를 줍니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에너지 기반 모델과 점수 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분배함수를 피하는 세 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">랑주뱅 동역학과 표본화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 흐름 ODE</span></p>
</div>
</div>

---
layout: prism
heading: 랑주뱅 동역학과 표본화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- [랑주뱅 SDE]{.hl} $\mathrm{d}x=\frac12\nabla_x\log p(x)\,\mathrm{d}t+\mathrm{d}w$의 정상 분포는 $p$입니다(정리 29.6.1). 포커–플랑크 방정식에서 표류항 $-\frac12\Delta p$와 확산항 $\frac12\Delta p$가 정확히 상쇄됩니다. 필요한 것은 점수뿐입니다.

- 이산화. 식 (29.39): $x_{k+1}=x_k+\frac\eta2\nabla\log p(x_k)+\sqrt\eta\,z_k$. (명제 29.6.2) $p=\mathcal{N}(0,1)$이면 정상 분포가 $\mathcal{N}(0,(1-\eta/4)^{-1})$입니다. 스텝이 크면 $p$가 아닙니다.

- (명제 29.6.3) 이중 우물 $E(x)=h(x^2-1)^2$에서 한 우물에서 다른 우물로 넘어가는 평균 시간은 $\exp(h)$에 비례합니다. 오래 돌리는 것은 해법이 아닙니다. 담금질은 걸어야 할 지형을 바꿉니다.

---
layout: prism
heading: 랑주뱅 동역학과 표본화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch29-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 29.10): $\eta=1$에서 실측 정상 분산이 1.337, 이론값 $4/3$.

- 한 봉우리에서 출발한 단일 잡음 랑주뱅은 1.000 / 0.000 / 0.000으로 완전히 갇힙니다. 담금질은 0.503 / 0.294 / 0.203으로 출발점을 잊습니다(참 가중 0.50 / 0.30 / 0.20).

- 넓게 출발해도 단일 잡음 랑주뱅은 봉우리를 찾되 비율을 틀립니다.

- 저밀도 영역에서는 점수가 부정확합니다. 데이터가 거의 없어 학습 신호가 없기 때문입니다. 큰 잡음 수준에서 시작하는 것이 이 문제도 함께 풉니다. 확산 모델의 역과정이 담금질 랑주뱅입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 스텝 크기와 장벽"
---

<LangevinPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에너지 기반 모델과 점수 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분배함수를 피하는 세 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">랑주뱅 동역학과 표본화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">확률 흐름 ODE</span></p>
</div>
</div>

---
layout: prism
heading: 확률 흐름 ODE
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 30.1.1) SDE $\mathrm{d}x=f\,\mathrm{d}t+g\,\mathrm{d}w$의 밀도 방정식에서 $\frac12g^2\Delta p_t=\nabla\cdot(\frac12g^2\,p_t\,\nabla\log p_t)$이므로 확산항을 표류항에 넣을 수 있습니다:

$$
\partial_tp_t=-\nabla\cdot\Big(\big[f-\tfrac12g^2\nabla\log p_t\big]\,p_t\Big)
$$

- 같은 주변분포 $\{p_t\}$를 갖는 결정론적 방정식이 있습니다. 식 (30.2):

$$
\frac{\mathrm{d}x}{\mathrm{d}t}=-\tfrac12\beta(t)\big[x+\nabla_x\log p_t(x)\big]
$$

- 결정론은 적은 스텝, 가역성, 정확한 로그우도를 줍니다. 스텝이 많으면 오차를 교정하는 SDE가 유리합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 96%;" />

</div>
</div>

---
layout: prism
heading: "실험: 이산화 편향, 갇힘, 확률 흐름"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
print("eta     실측 정상 분산    이론 1/(1 - eta/4)")
for eta in [0.1, 0.5, 1.0, 2.0]:
    x = np.zeros(100000)
    for k in range(400): x = x + eta / 2 * (-x) + np.sqrt(eta) * rng.normal(size=x.size)   # p = N(0,1), 점수 = -x
    print(f"{eta:4.1f}      {x.var():7.3f}           {1 / (1 - eta / 4):7.3f}")
def langevin(h, steps, eta=0.01, n=4000):                # 이중 우물 E = h (x^2 - 1)^2, 왼쪽 우물에서 출발
    x = -np.ones(n)
    for k in range(steps): x = x - eta / 2 * 4 * h * x * (x * x - 1) + np.sqrt(eta) * rng.normal(size=n)
    return np.mean(x > 0)
print("장벽 h    오른쪽 우물로 넘어간 비율 (2000 스텝, 평형이면 0.5)")
for h in [1, 2, 4, 8]: print(f"  {h:2d}        {langevin(h, 2000):.3f}")
# 확률 흐름 ODE: 데이터 N(0, s0^2), beta 일정. p_t = N(0, v_t), v_t = 1 + (s0^2 - 1) exp(-beta t)
s0, beta, Tend, n = 0.3, 1.0, 8.0, 800
v = lambda t: 1 + (s0 ** 2 - 1) * np.exp(-beta * t)
xT = rng.normal(size=20000) * np.sqrt(v(Tend)); x_ode, x_sde = xT.copy(), xT.copy(); dt = Tend / n
for i in range(n):
    t = Tend - i * dt; sc = lambda x: -x / v(t)
    x_ode = x_ode + dt * 0.5 * beta * (x_ode + sc(x_ode))                                  # 식 (30.2) 를 거꾸로
    x_sde = x_sde + dt * beta * (0.5 * x_sde + sc(x_sde)) + np.sqrt(beta * dt) * rng.normal(size=x_sde.size)
print(f"t = 0 의 표준편차: ODE {x_ode.std():.4f}   SDE {x_sde.std():.4f}   참값 {s0}")
print(f"ODE 는 결정론: 출발점과 도착점의 상관 {np.corrcoef(xT, x_ode)[0, 1]:.4f},  SDE 는 {np.corrcoef(xT, x_sde)[0, 1]:.4f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 점수 정합과 표본화"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 모델이 $\mathcal{N}(0,v)$이고 데이터의 분산이 $s^2$(평균 0)입니다. 점수 $s_\theta(x)=-x/v$로 점수 정합의 목적함수 $\mathbb{E}[\frac12s_\theta^2+s_\theta']$를 구하고 최소가 $v=s^2$임을 보이세요.

- (b) $p=\mathcal{N}(0,1)$에 스텝 $\eta=1$의 랑주뱅을 돌리면 정상 분산은 얼마입니까? $\eta=0.1$에서는?

- (c&#41; 이중 우물의 장벽을 $h=4$에서 $h=8$로 올리면 우물 사이를 넘어가는 시간은 대략 몇 배입니까? $e^4\approx55$입니다.

- (d) 대조 발산, 점수 정합, 잡음 대조 추정 가운데 학습이 끝난 뒤 두 점의 밀도비 $p(x)/p(x')$를 줄 수 있는 것과 정규화된 밀도 $p(x)$를 줄 수 있는 것을 고르세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 점수 정합과 표본화"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\frac12\cdot\frac{s^2}{v^2}-\frac1v$입니다. $v$로 미분하면 $-\frac{s^2}{v^3}+\frac{1}{v^2}=0$에서 $v=s^2$입니다. 분배함수를 쓰지 않았습니다.

- (b) $(1-\frac14)^{-1}=\frac43$과 $(1-0.025)^{-1}\approx1.026$입니다. 스텝을 줄이면 편향이 줄지만 걸음이 더 필요합니다.

- (c&#41; $e^{8-4}\approx55$배입니다. 장벽이 두 배가 되면 시간은 지수로 늡니다.

- (d) 밀도비는 에너지를 배우는 셋 모두 줄 수 있습니다(점수만 배우는 망이면 적분이 필요합니다). 정규화된 밀도는 잡음 대조 추정만 줍니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 에너지 기반 모델의 어려움은 분배함수이고, 점수에는 분배함수가 없습니다. 점수 정합은 부분적분으로 데이터의 점수 없이 학습합니다.

- 잡음 제거 점수 정합이 확산의 손실과 같은 식입니다. 두 갈래가 같은 자리에서 만납니다.

- 랑주뱅 동역학은 점수만으로 표본을 뽑습니다. 스텝이 크면 분포가 틀리고, 장벽이 높으면 갇힙니다. 큰 잡음에서 시작하는 담금질이 둘째 문제를 풉니다.

- 같은 주변분포를 갖는 결정론적 방정식이 있습니다. 적은 스텝, 가역성, 정확한 우도를 줍니다.

- 강의 뒤 읽기: 29.1–29.6절, 30.1절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

30.2–30.6절(표본화 가속, 안내, 잠재 확산)과 31장은 모듈 C에서 다룹니다.

</div>

- 다음 주부터 6부 "왜 작동하는가"입니다. 고전 일반화 이론의 한계, 이중 하강, PAC-Bayes 경계를 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
