---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module C3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 C · 3주차: 확산 표본화와 조건부 생성</p>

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
heading: "모듈 C 일정: 생성 모델 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C1</span> <span style="color:#9aa0a6;">정규화 흐름</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C2</span> <span style="color:#9aa0a6;">적대적 학습과 최적 수송</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C3</span> <span class="text-gray-900 dark:text-gray-100">확산 표본화와 조건부 생성</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C4</span> <span style="color:#9aa0a6;">흐름 정합과 정류 흐름</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C5</span> <span style="color:#9aa0a6;">자기회귀 생성</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">확률 흐름 ODE 다시 보기 (30.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">DDIM (30.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">증류와 일관성 모델 (30.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">안내 (30.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">잠재 확산 (30.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">마스크 확산 (30.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">역문제로서의 조건부 생성 (30.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">근사가 빼앗아 가는 것 (30.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.3em; }
</style>

- 28장: 밀도를 포기하고 게임을 얻었습니다. 이론이 성립하는 조건과 실무의 조건이 달랐고, 평가에는 절차 전체의 보고가 필요했습니다.

- 본 과정 21–22회(29장, 30.1절): 전방 과정이 잡음을 더하고, 잡음 제거가 점수 추정과 같으며, 같은 주변분포를 갖는 결정론적 ODE가 있습니다.

- 27.4절: 연속 정규화 흐름에서는 로그밀도의 변화율이 벡터장의 음의 발산이었습니다.

<div class="sub-item">

오늘은 학습된 확산 모델을 빠르게, 조종 가능하게, 다른 자료형과 다른 문제에 쓰는 법입니다. 그때마다 분포에서 무엇이 빠져나가는지를 함께 잽니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 수십 번의 신경망 호출을 한 자리 수로 줄이면 무엇을 잃습니까?

- "고양이를 그려라"는 어떻게 명령합니까? 안내로 얻은 표본은 어떤 분포에서 나옵니까?

- 문자열 같은 이산 데이터에서는 가우시안 폐형식의 자리를 무엇이 대신합니까?

- 손상된 관측에서 원본을 복원할 때 "그럴듯한 그림"과 "올바른 추론"은 어떻게 다릅니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">확률 흐름 ODE 다시 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">DDIM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">증류와 일관성 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안내</span></p>
</div>
</div>

---
layout: prism
heading: 확률 흐름 ODE 다시 보기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정리 30.1.1) 역방향 SDE (30.1)과 같은 주변분포 $\{p_t\}$를 갖는 결정론적 ODE가 있습니다. 식 (30.2):

$$
\mathrm{d}x=\Big[-\tfrac12\beta(t)x-\beta(t)\nabla_x\log p_t(x)\Big]\mathrm{d}t+\sqrt{\beta(t)}\,\mathrm{d}\bar w\quad\longleftrightarrow\quad \frac{\mathrm{d}x}{\mathrm{d}t}=-\tfrac12\beta(t)\Big[x+\nabla_x\log p_t(x)\Big]
$$

- 증명의 한 줄은 포커–플랑크 방정식의 확산항을 발산의 형태로 다시 쓰는 것입니다. 식 (30.4), (30.5):

$$
\tfrac12g^2\Delta p_t=\nabla\cdot\Big(\tfrac12g^2\,p_t\,\nabla\log p_t\Big)\ \Longrightarrow\ \partial_tp_t=-\nabla\cdot\Big(\big[f-\tfrac12g^2\nabla\log p_t\big]\,p_t\Big)
$$

<div class="sub-item">

오른쪽은 확산항이 없는 연속 방정식입니다. 속도장 $\tilde f=f-\frac12g^2\nabla\log p_t$를 따르는 결정론적 흐름의 밀도 방정식입니다. 확산 전류 $-\frac12g^2\nabla p_t$(픽의 법칙)를 속도 곱하기 밀도로 다시 적은 것입니다.

</div>

- 같은 것은 각 시각의 분포뿐입니다. 개별 궤적은 전혀 다릅니다(비고 30.1.1).

---
layout: prism
heading: 확률 흐름 ODE 다시 보기 (2/2)
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 식 (30.2)는 연속 정규화 흐름입니다. 27.4절의 도구가 따라옵니다: 정확한 우도(식 30.6), 가역 잠재, 적은 스텝.

- 확률성이 하는 일은 오차의 교정입니다. ODE에서는 생긴 오차가 궤적을 따라 그대로 실려 내려갑니다. SDE는 매 걸음 새 잡음을 주입해 올바른 분포로 이완할 기회를 줍니다.

- 스텝이 적으면 이산화 오차가 지배해 ODE가 유리하고, 많으면 모델 오차가 지배해 SDE의 교정이 값을 합니다.

- "ODE 표본화가 더 좋다"는 지표를 포함해야 참입니다. 실습(그림 30.2)에서 에너지 거리와 정밀도가 다른 순서를 줍니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

<p style="font-size:0.75em; color:#9aa0a6; text-align:center; margin-top:0.4rem;">그림 30.1</p>

</div>
</div>

---
layout: prism
heading: "실험: 같은 점수, 두 표본화기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); beta, T, s0, n = 2.0, 3.0, 0.5, 200000      # 데이터 N(0, s0^2), VP 확산
var = lambda t: s0**2 * np.exp(-beta * t) + 1 - np.exp(-beta * t)           # p_t의 분산 (폐형식)
score = lambda x, t: -x / var(t)                                            # 정확한 점수
def sample(N, sde):
    h = T / N; x = rng.normal(size=n) * np.sqrt(var(T))
    for i in range(N):
        t = T - i * h
        if sde: x += h * beta * (0.5 * x + score(x, t)) + np.sqrt(beta * h) * rng.normal(size=n)   # 식 (30.1)
        else:   x += h * 0.5 * beta * (x + score(x, t))                                           # 식 (30.2)
    return x.std()
print(f"참 표준편차 = {s0}")
for N in [4, 8, 16, 64, 256]:
    print(f"스텝 {N:3d}:   ODE {sample(N, False):.4f}    SDE {sample(N, True):.4f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 흐름 ODE 다시 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">DDIM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">증류와 일관성 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안내</span></p>
</div>
</div>

---
layout: prism
heading: DDIM
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 학습에 쓰인 것은 주변분포 $q(x_t\mid x_0)$(식 29.7)뿐입니다. 주변분포를 두고 결합 분포만 바꾸면 같은 모델로 다른 표본화기를 얻습니다.

- (명제 30.2.1) $\sigma\geq0$를 자유 모수로 둔 식 (30.7)은 어떤 $\sigma$에서도 같은 주변분포를 줍니다. $\sigma=0$이면 결정론적이고, 그 갱신이 식 (30.8)입니다:

$$
x_s=\sqrt{\bar\alpha_s}\,\underbrace{\Big(\frac{x_t-\sqrt{1-\bar\alpha_t}\,\hat\epsilon}{\sqrt{\bar\alpha_t}}\Big)}_{\hat x_0}+\sqrt{1-\bar\alpha_s}\,\hat\epsilon
$$

- 식 (30.8)은 확률 흐름 ODE의 한 이산화입니다. $x_t/\sqrt{\bar\alpha_t}$를 상태로, $\sqrt{1/\bar\alpha_t-1}$을 시간으로 두면 정확히 오일러 한 걸음입니다.

- 시각의 부분열이 자유롭습니다. 학습은 $T=1000$으로 했어도 표본화는 20개 시각만 골라 씁니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 흐름 ODE 다시 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">DDIM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">증류와 일관성 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안내</span></p>
</div>
</div>

---
layout: prism
heading: 증류와 일관성 모델 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.95em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.75rem; }
</style>

- DDIM으로도 20–50번은 필요합니다. 그 아래로 내려가는 세 계보는 무엇을 회귀 대상으로 삼는지가 다릅니다(표 30.1).

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.8em;">

| 계보 | 학습 목표 | 필요한 것 | 대표적인 값 |
|---|---|---|---|
| 점진적 증류 | 교사의 두 걸음 | 교사 모델 | 라운드마다 오차가 누적됩니다 |
| 일관성 모델 | 같은 궤적의 같은 끝점 | 궤적(또는 ODE) | 궤적 계산 비용 |
| 적대적 증류 | 판별자를 속이기 | 판별자 | 28장의 불안정성 |

</div>

- 점진적 증류는 교사의 두 걸음을 학생의 한 걸음으로 압축합니다. $v$ 예측을 사실상 요구합니다.

- 일관성 모델은 같은 궤적 위의 모든 점이 같은 끝점으로 가야 한다는 제약을 직접 강제합니다.

- 적대적 증류는 소수 스텝에서 선명도가 좋고, GAN의 불안정성과 모드 붕괴 위험을 함께 들여옵니다.

---
layout: prism
heading: 점진적 증류
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 30rem;" />

- 매 라운드 교사의 두 걸음이 학생의 한 걸음이 되어 걸음 수가 절반으로 줍니다(그림 30.3). 학생이 다음 라운드의 교사가 되므로 $N$스텝을 1스텝까지 줄이는 데 $\log_2N$ 라운드가 듭니다.

<div class="sub-item">

학생은 교사에서 출발하고, 손실은 교사의 두 걸음 결과와 학생의 한 걸음 결과 사이의 제곱 오차입니다. 라운드마다 오차가 누적됩니다.

</div>

---
layout: prism
heading: 증류와 일관성 모델 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정의 30.2.1) 확률 흐름 ODE의 궤적 $\{x_t\}$ 위에서 식 (30.9)를 만족하는 함수가 [일관성 함수]{.hl}입니다:

$$
F_\theta(x_t,t)=x_0,\qquad \forall t\in[0,T]
$$

<div class="sub-item">

만족되면 $t=T$에서 한 번 평가하는 것으로 표본이 나옵니다.

</div>

- 학습은 궤적 전체가 아니라 인접한 두 점으로 합니다. 식 (30.10):

$$
\mathcal{L}_{\text{CM}}=\mathbb{E}\Big[d\big(F_\theta(x_{t_{i+1}},t_{i+1}),\,F_{\theta^-}(\hat x_{t_i},t_i)\big)\Big]
$$

<div class="sub-item">

$\hat x_{t_i}$는 ODE 풀개로 한 걸음 간 점이고, $\theta^-$는 지수 이동 평균으로 갱신되는 목표 신경망입니다.

</div>

- 경계 조건 $F_\theta(x_0,0)=x_0$을 아키텍처로 강제하면 상수 출력 같은 자명해가 배제됩니다.

- 자기 자신을 목표로 삼는 구조는 21.4.3항의 BYOL과 같고, 해법도 같습니다. 목표를 느리게 움직이는 사본으로 두고 기울기를 막습니다.

---
layout: prism
heading: 증류와 일관성 모델 (3/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 30.4: 8개 가우시안에서 NFE를 1, 2, 4, 8로 줄였습니다.

- 증류는 소수 스텝의 품질을 되찾습니다. 정밀도는 지키고 재현율을 잃습니다.

- 봉우리 엔트로피가 에너지 거리보다 먼저, 더 크게 나빠집니다.

- 증류의 목표는 교사의 궤적을 따라가는 것입니다. 궤적별로 정의되고 분포 수준의 제약이 아닙니다.

- 소수 스텝 모델의 보고에는 정밀도–재현율을 함께 적습니다. FID는 평균과 공분산만 비교합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 흐름 ODE 다시 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">DDIM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">증류와 일관성 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">안내</span></p>
</div>
</div>

---
layout: prism
heading: 안내 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 30.3.1) 조건부 점수는 두 점수의 합입니다. 식 (30.11):

$$
\nabla_x\log p(x\mid y)=\nabla_x\log p(x)+\nabla_x\log p(y\mid x)
$$

<div class="sub-item">

베이즈 정리의 로그를 $x$로 미분하면 $\log p(y)$가 사라집니다. 29장에서 $\nabla\log Z=0$이 밀도를 다루기 쉽게 만든 것과 같은 이유입니다. 미분이 정규화 항을 지웁니다.

</div>

- 분류기 안내는 강도 $w$를 붙입니다. 잡음 섞인 입력에서 작동하는 분류기가 따로 필요합니다. 식 (30.12):

$$
\tilde s(x)=\nabla_x\log p_t(x)+(1+w)\nabla_x\log p_t(y\mid x)
$$

- [분류기 없는 안내(CFG)]{.hl}: 식 (30.11)을 반대로 풉니다. 학습 중에 조건을 확률 $p_{\text{uncond}}$로 지우면 한 신경망이 조건부와 무조건부를 모두 배웁니다. 식 (30.14):

$$
\tilde\epsilon_\theta(x,t,y)=\hat\epsilon_\theta(x,t,\varnothing)+(1+w)\big[\hat\epsilon_\theta(x,t,y)-\hat\epsilon_\theta(x,t,\varnothing)\big]
$$

<div class="sub-item">

무조건부 예측에서 출발해 "조건이 만드는 차이"를 $1+w$배 합니다. $w>0$은 외삽입니다. 걸음마다 호출이 두 번입니다.

</div>

---
layout: prism
heading: 안내 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
</style>

- 점수로 되돌려 쓰면 안내가 겨냥하는 분포가 보입니다. 식 (30.15):

$$
\tilde s=(1+w)\nabla\log p_t(x\mid y)-w\nabla\log p_t(x)=\nabla\log\Big[\frac{p_t(x\mid y)^{1+w}}{p_t(x)^{w}}\Big]
$$

- 지수 $1+w>1$은 분포를 뾰족하게 만듭니다. 볼츠만 분포의 온도를 낮추는 것과 같은 조작입니다.

<div class="sub-item">

조건에 잘 맞는 표본이 더 자주 나오고(품질 상승), 조건에 맞지만 드문 표본은 사라집니다(다양성 하락).

</div>

- $p(x\mid y)\approx\mathcal{N}(\mu_y,s^2I)$이고 $p(x)$가 그 근방에서 완만하면 표준편차가 줄어듭니다. 식 (30.16):

$$
s_{\text{eff}}\approx\frac{s}{\sqrt{1+w}}
$$

- $w>0$인 안내로 얻은 표본은 모델이 학습한 어떤 분포에서도 나오지 않습니다. 식 (30.15)는 정당화가 아니라 서술입니다.

<div class="sub-item">

그 서술조차 근사입니다. 각 시각에서 섞인 점수를 따라 흐른 결과의 분포는 $t=0$에서 식 (30.15)를 취한 것과 일치할 이유가 없습니다(비고 30.3.1).

</div>

---
layout: prism
heading: "플레이그라운드: 안내가 겨냥하는 분포"
---

<GuidancePlay />

---
layout: prism
heading: 안내 (3/3)
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-fig-3-5.png" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 30.5: 8개 가우시안의 조건부 확산에서 $w$를 훑었습니다.

- 정밀도는 오르고 재현율은 떨어집니다. 클래스 내 표준편차가 $s/\sqrt{1+w}$를 따릅니다.

- 큰 $w$에서 데이터가 없는 곳으로 밀려나는 표본이 생깁니다. 그림에서는 색 과포화와 격자 모양의 인공물입니다.

- 실무에서는 보통 $w\in[1,8]$을 씁니다. 문헌의 안내 강도로는 $1+w$, 곧 2에서 9입니다.

- CFG는 이론적 정당화 없이 압도적으로 잘 작동하는 기법입니다. 외삽이 왜 잘 작동하는지에 대한 만족스러운 이론은 아직 없습니다.

</div>
</div>

---
layout: prism
heading: "연습: 호출 수와 안내"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $T=1000$으로 학습한 모델에서 DDIM으로 시각 20개를 골라 분류기 없는 안내와 함께 표본화합니다. NFE는 얼마입니까?

- (b) 32스텝 교사를 점진적 증류로 1스텝까지 줄이려면 몇 라운드가 필요합니까?

- (c&#41; 클래스 내 표준편차가 $s$인 조건부 분포에 $w=3$의 안내를 걸면 표준편차는 대략 얼마가 됩니까?

- (d) 어떤 논문이 "안내 강도 7.5"를 썼다고 적었습니다. 식 (30.14)의 규약으로는 $w$가 얼마입니까?

- (e) 식 (30.15)의 분포는 $p(x\mid y)=\mathcal{N}(\mu,s^2)$, $p(x)=\mathcal{N}(0,\tau^2)$일 때 언제 정규화할 수 없게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 호출 수와 안내"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (a) 걸음마다 조건부와 무조건부를 한 번씩 부르므로 $20\times2=40$입니다. 학습의 $T$는 표본화 비용과 무관합니다.

- (b) $\log_232=5$ 라운드입니다.

- (c&#41; $s/\sqrt{1+3}=s/2$입니다.

- (d) $1+w=7.5$이므로 $w=6.5$입니다.

- (e) 로그밀도의 이차항 계수가 $-\frac12\big[\frac{1+w}{s^2}-\frac{w}{\tau^2}\big]$입니다. 대괄호가 양수여야 하므로 $\tau^2\leq\frac{w}{1+w}s^2$이면 정규화할 수 없습니다. 무조건부 분포가 조건부 분포보다 충분히 넓으면 문제가 없습니다.

<div class="sub-item">

같은 계산에서 평균은 $\mu\cdot\frac{(1+w)/s^2}{(1+w)/s^2-w/\tau^2}$로 $\mu$보다 바깥입니다. 안내는 분포를 좁히면서 무조건부 분포의 중심에서 멀어지는 쪽으로 밉니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.3em; }
</style>

- 확률 흐름 ODE는 확산항을 표류로 다시 쓴 것입니다. 주변분포는 같고 궤적은 다릅니다.

- DDIM은 주변분포를 지키면서 결합 분포를 바꿉니다. 학습과 표본화의 스텝 수가 분리됩니다.

- 증류는 궤적을 따라가도록 학습하므로 다양성을 먼저 잃습니다.

- 분류기 없는 안내는 $p(x\mid y)^{1+w}p(x)^{-w}$ 쪽을 겨냥하는 외삽입니다. 정밀도를 얻고 재현율을 잃습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 C · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">잠재 확산, 마스크 확산, 역문제</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">잠재 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마스크 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역문제로서의 조건부 생성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사가 빼앗아 가는 것</span></p>
</div>
</div>

---
layout: prism
heading: 잠재 확산 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 33rem;" />

- 지각적 압축은 오토인코더에게 맡기고, 확산은 의미적 구조만 배웁니다(그림 30.6). 공간 해상도를 $r$배 줄이면 화소 수가 $r^2$배, 어텐션 비용이 $r^4$배까지 줄어듭니다.

<div class="sub-item">

조건은 교차 어텐션(가변 길이·구조적 조건), AdaLN(소수의 스칼라), 접두사(이미 트랜스포머일 때)로 주입합니다.

</div>

---
layout: prism
heading: 잠재 확산 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 30.7입니다.

- 잠재 확산의 생성 품질은 오토인코더의 재구성 품질보다 좋아질 수 없습니다. 재구성 FID가 생성 FID의 바닥이고, 격차만이 확산의 책임입니다.

- 재구성이 가장 좋은 잠재 차원은 32, 생성이 가장 좋은 것은 8이었습니다.

- 확산 스케줄은 데이터가 단위 분산이라고 가정합니다. 잠재의 표준편차가 $\hat\sigma$이면 SNR이 $\hat\sigma^2$배가 되어 스케줄 전체가 $2\log\hat\sigma$만큼 평행이동합니다.

- 표준편차 2.886인 잠재에서 정규화를 생략하면 FID가 10.30에서 15.64로 나빠졌습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">잠재 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">마스크 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역문제로서의 조건부 생성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사가 빼앗아 가는 것</span></p>
</div>
</div>

---
layout: prism
heading: 마스크 확산 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 이산 상태 공간 $\{1,\dots,K\}$에서 전방 과정은 전이 행렬입니다. $t$단계 뒤의 주변분포는 행렬 곱입니다. 식 (30.17):

$$
q(x_t=j\mid x_{t-1}=i)=[Q_t]_{ij},\qquad \bar Q_t=Q_1Q_2\cdots Q_t
$$

<div class="sub-item">

가우시안 확산에서 폐형식을 준 것은 "가우시안 족이 합성에 닫혀 있다"는 성질이었습니다. 여기서는 "확률 행렬의 곱이 확률 행렬이다"가 그 자리를 대신합니다.

</div>

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.85em;">

| 계열 | 전방 과정 | 역방향 |
|---|---|---|
| 균등 전이 | 확률 $\beta_t$로 균등분포에서 새 값을 뽑습니다 | 모든 후보에 대해 "원래 무엇이었나"를 따집니다 |
| 흡수 상태 (마스크) | 확률 $\beta_t$로 &#91;MASK&#93;가 되고 되돌아오지 않습니다 | 마스크된 자리를 채웁니다 |

</div>

- 흡수 상태 계열에서는 $K\times K$ 행렬 곱이 스칼라 $\bar\alpha_t=\prod(1-\beta_s)$ 하나로 줄어듭니다. 각 위치가 독립적으로 확률 $1-\bar\alpha_t$로 마스크되어 있습니다.

---
layout: prism
heading: 마스크 확산 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 30.5.1) 길이 $L$의 수열에서 마스킹 비율 $t\sim U[0,1]$로 각 위치를 독립적으로 마스크하는 전방 과정의 연속시간 ELBO는 식 (30.18): 

$$
-\log p_\theta(x)\leq\mathbb{E}_{t\sim U[0,1]}\,\mathbb{E}_{M_t}\Big[\frac1t\sum_{i\in M_t}-\log p_\theta(x_i\mid x_{\setminus M_t})\Big]
$$

- 우변은 임의 순서 자기회귀 분해의 기댓값과 같습니다. 식 (30.19):

$$
\log p_\pi(x)=\sum_{k=1}^{L}\log p\big(x_{\pi(k)}\mid x_{\pi(1)},\dots,x_{\pi(k-1)}\big)
$$

<div class="sub-item">

순열 $\pi$를 균등하게 뽑으면 $k$번째 항의 조건은 크기 $k-1$의 임의 부분집합입니다. $t$에 대한 적분을 $k=(1-t)L$로 치환하면 두 식이 만납니다. 가중 $1/t$는 마스크된 항들을 평균이 아니라 합으로 세게 합니다.

</div>

- 마스크 확산은 순서를 고정하지 않은 자기회귀 모델입니다. 하나의 신경망이 모든 순서의 조건부를 감당하므로, 같은 예산에서 우도는 고정 순서 자기회귀보다 나쁘기 쉽습니다.

---
layout: prism
heading: 마스크 확산 (3/3)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 한 걸음에 $k$개의 토큰을 뽑으면 그 $k$개는 서로를 조건화하지 못합니다. 표본화되는 것은 주변분포의 곱입니다(식 30.21).

- 그 차이는 뽑히는 토큰들 사이의 총 상관입니다.

- 그림 30.8: 이징 사슬의 결합 $J$를 손잡이로 두었습니다. $J=0$이면 $k=1$과 $k=L$의 KL이 0.183으로 같습니다. $J=1$에서는 0.879와 4.939입니다.

- "확산 언어 모델은 병렬이라 빠르다"는 데이터의 의존성 구조를 밝혀야 뜻이 있습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 병렬 디코딩이 잃는 상관"
---

<ParallelDecodePlay />

---
layout: prism
heading: "실험: 이징 사슬을 세 가지 방식으로 뽑기"
---

<PyRunner>

```python
import numpy as np
from itertools import product
L, states = 8, np.array(list(product([-1, 1], repeat=8)))
def kl_table(J):
    w = np.exp(J * (states[:, :-1] * states[:, 1:]).sum(1)); p = w / w.sum()     # 참 분포 (열린 사슬)
    marg = lambda idx: {k: p[(states[:, idx] == k).all(1)].sum() for k in product([-1, 1], repeat=len(idx))}
    q_par = np.ones(len(p))                                          # 한 걸음: 주변분포의 곱
    for i in range(L): m = marg([i]); q_par *= [m[(s,)] for s in states[:, i]]
    ev, od = list(range(0, L, 2)), list(range(1, L, 2))
    q_two = np.ones(len(p))                                          # 두 걸음: 짝수 자리는 독립, 홀수 자리는 정확히
    for i in ev: m = marg([i]); q_two *= [m[(s,)] for s in states[:, i]]
    me = marg(ev); q_two *= p / np.array([me[tuple(s)] for s in states[:, ev]])  # p(홀수 | 짝수)
    kl = lambda q: float((p * np.log(p / q)).sum())
    return kl(q_par), kl(q_two)
print("   J     한 걸음(k = L)   두 걸음    L걸음(k = 1)")
for J in [0.0, 0.25, 0.5, 1.0]:
    a, b = kl_table(J); print(f"{J:5.2f}      {a:.4f}        {b:.4f}      0.0000")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">잠재 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마스크 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">역문제로서의 조건부 생성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사가 빼앗아 가는 것</span></p>
</div>
</div>

---
layout: prism
heading: 역문제로서의 조건부 생성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 31rem;" />

- (정의 30.6.1) 미지의 $x$와 관측 $y=Ax+n$, $n\sim\mathcal{N}(0,\sigma_y^2I)$에서 $p(x\mid y)$를 추론합니다. $A$가 마스킹이면 인페인팅, 다운샘플링이면 초해상, 흐림 커널이면 디블러, 라돈 변환이면 CT 재구성입니다(그림 30.9).

<div class="sub-item">

$A$가 정보를 잃으므로 답은 그림 한 장이 아니라 분포입니다. 잃어버린 정보를 메우는 것이 사전분포이고, 확산 모델이 강력한 사전분포입니다.

</div>

---
layout: prism
heading: 역문제로서의 조건부 생성 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.75rem; }
</style>

- 조건부 점수의 분해에서 첫 항은 이미 있습니다. 문제는 둘째 항입니다. 식 (30.23), (30.24):

$$
\nabla_{x_t}\log p_t(x_t\mid y)=\nabla_{x_t}\log p_t(x_t)+\nabla_{x_t}\log p_t(y\mid x_t),\qquad p_t(y\mid x_t)=\int p(y\mid x_0)\,p(x_0\mid x_t)\,\mathrm{d}x_0
$$

<div class="sub-item">

$p(x_0\mid x_t)$는 폐형식이 아닙니다. 모든 방법의 차이는 이 적분을 어떻게 근사하는가에 있습니다.

</div>

- 가장 널리 쓰이는 근사는 사후분포를 그 평균의 점질량으로 두는 것입니다. 평균은 트위디 항등식(정리 29.3.1)이 줍니다. 식 (30.25):

$$
\nabla_{x_t}\log p_t(y\mid x_t)\approx-\frac{1}{2\sigma_y^2}\nabla_{x_t}\big\lVert y-A\hat x_0(x_t)\big\rVert^2
$$

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.8em;">

| 방식 | 하는 일 | 들어오는 오차 |
|---|---|---|
| 재투영 | 매 걸음 관측 부분공간을 덮어씁니다 | 덮어쓴 부분과 생성한 부분이 경계에서 어긋납니다 |
| 확률적 근사 | 식 (30.25)의 기울기를 매 걸음 더합니다 | 점질량 근사의 오차. 잡음이 클수록 큽니다. 계수 $\zeta$를 조율해야 합니다. |

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">잠재 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마스크 확산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역문제로서의 조건부 생성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">근사가 빼앗아 가는 것</span></p>
</div>
</div>

---
layout: prism
heading: 근사가 빼앗아 가는 것 (1/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch30-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 30.10: 참 사후분포를 폐형식으로 아는 최소 모델의 인페인팅입니다.

- 두 방식의 표본은 눈으로 구별되지 않습니다.

- 재투영은 관측 잔차가 0.0074로 사실상 완벽합니다. 그런데 참 사후분포가 두 봉우리에 0.50씩 주는 곳에서 세 번째 봉우리에 0.174를 흘렸습니다.

- 확률적 근사는 $\zeta=0.05$에서 잔차가 1.23으로 훨씬 나쁩니다.

- 관측을 잘 지키는 것과 사후분포를 맞추는 것은 다른 축이고, 이 실습에서는 반대를 가리켰습니다.

</div>
</div>

---
layout: prism
heading: 근사가 빼앗아 가는 것 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 대부분의 방법은 참 사후분포에서 표본화하지 않습니다. 얼마나 벗어났는지를 재는 것은 대개 불가능합니다.

<div class="sub-item">

관측 일관성은 "이 답이 관측과 모순되지 않는다"를 말합니다. "이 답이 나올 법한 빈도로 나왔다"는 말하지 않습니다.

</div>

- 환각된 세부는 그럴듯해 보이도록 만들어진 것입니다. 그래서 "그럴듯하다"는 검증이 될 수 없습니다. 방법의 정의에서 따라 나오는 성질입니다.

<div class="sub-item">

존재하지 않는 병변: 가속 MRI 재구성에서 사전분포가 만든 구조가 병변처럼 보일 수 있습니다. 반대로 실제 병변이 전형적이지 않다는 이유로 지워질 수 있고, 이쪽이 더 위험합니다. 지워진 것은 아무도 찾지 않습니다.

</div>

<div class="sub-item">

사전분포의 편향: 학습 데이터에 드문 해부학적 변이, 인구 집단, 장비 설정은 사후분포에서 과소 대표됩니다.

</div>

<div class="sub-item">

보이지 않는 불확실성: 그림 한 장은 사후분포에서 뽑은 표본 하나입니다. 다시 뽑으면 다른 그림이 나옵니다.

</div>

- 책의 규약: 역문제 해법에는 어떤 근사가 어디서 들어갔는지, 산출물이 사후분포의 표본인지 점추정인지, 불확실성을 어떻게 제시하는지를 함께 씁니다.

---
layout: prism
heading: 근사가 빼앗아 가는 것 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout td, .slidev-layout th { padding: 0.38rem 0.75rem; }
</style>

- 30장에서 되풀이해 확인한 것: 가속과 조종은 언제나 분포에서 무언가를 빼앗아 갑니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.84em;">

| 기법 | 얻는 것 | 분포에서 빠져나가는 것 | 함께 재야 할 것 |
|---|---|---|---|
| 증류, 소수 스텝 | 한 자리 수의 NFE | 다양성 | 재현율, 봉우리 엔트로피 |
| 안내 | 조건에 맞는 선명한 표본 | 분포의 꼬리 | 정밀도와 재현율을 쌍으로 |
| 잠재 확산 | 화소 수 $r^2$배의 절감 | 오토인코더가 못 살리는 세부 | 재구성 품질(바닥)과 격차 |
| 병렬 디코딩 | 적은 걸음 | 토큰 사이의 상관 | 의존성의 세기에 따른 KL |
| 역문제 해법 | 사전학습된 모델의 재사용 | 사후분포의 정확성 | 사후 정확도, 불확실성 |

</div>

- 품질 지표와 다양성 지표를 쌍으로 제시합니다. 하나만 제시된 비교는 결론을 내리기에 불충분합니다.

---
layout: prism
heading: "연습: 절감과 대가"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) $1024\times1024$ 입력을 8배 축소한 잠재로 옮기면 화소 수와 어텐션 비용이 각각 몇 배 줄어듭니까?

- (b) 잠재의 표준편차가 2.886인데 정규화를 생략했습니다. 실제 SNR은 스케줄이 가정한 값의 몇 배입니까? 로그 SNR은 얼마나 이동합니까? $\ln2.886\approx1.06$입니다.

- (c&#41; 두 토큰이 언제나 같은 값을 갖고 그 값은 0과 1이 반반입니다. 두 토큰을 한 걸음에 병렬로 뽑으면 두 토큰이 일치할 확률은 얼마입니까? 참 분포에서 병렬 표본 분포로의 KL은 얼마입니까?

- (d) 어떤 복원 결과의 관측 잔차가 0입니다. 그것만으로 보장되지 않는 것을 하나 말해 보세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 절감과 대가"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) 화소 수는 $8^2=64$배, 어텐션 비용은 $8^4=4096$배까지 줄어듭니다.

- (b) SNR은 $2.886^2\approx8.3$배이고, 로그 SNR이 $2\ln2.886\approx2.1$만큼 이동합니다. 스케줄이 "거의 잡음"이라고 여기는 시각에 신호가 아직 많이 남아 있습니다.

- (c&#41; 각 토큰의 주변분포는 반반이므로 독립으로 뽑으면 일치 확률이 $\frac12$입니다. 참 분포는 두 상태에 $\frac12$씩, 병렬 표본은 네 상태에 $\frac14$씩이므로 KL은 $\log2$입니다. 두 토큰 사이의 상호정보와 같습니다.

- (d) 관측되지 않은 성분이 사후분포의 빈도대로 채워졌다는 것이 보장되지 않습니다. 실습의 재투영은 잔차 0.0074에서 없는 봉우리에 0.174의 질량을 두었습니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 잠재 확산은 지각적 압축과 의미적 구조를 분리합니다. 오토인코더의 재구성 품질이 바닥이고, 잠재의 통계가 스케줄의 가정과 맞아야 합니다.

- 마스크 확산은 임의 순서 자기회귀입니다. 병렬 디코딩의 값은 뽑히는 토큰들 사이의 총 상관입니다.

- 역문제는 $p(x\mid y)$의 추론이고, 널리 쓰이는 방법은 모두 근사입니다. 관측 일관성과 사후 정확도는 다른 축입니다.

- 강의 뒤 읽기: 30.1–30.6절.

- 다음 주: 확률 경로와 벡터장, 조건부 흐름 정합, 정류 흐름(31.1–31.3절), 미니배치 OT-CFM, 흐름 정합·확산·정규화 흐름의 통일 관점(31.4–31.5절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
