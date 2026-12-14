---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module C4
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 C · 4주차: 흐름 정합과 정류 흐름</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C3</span> <span style="color:#9aa0a6;">확산 표본화와 조건부 생성</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C4</span> <span class="text-gray-900 dark:text-gray-100">흐름 정합과 정류 흐름</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">확률 경로와 벡터장 (31.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">조건부 흐름 정합 (31.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">경로의 선택 (31.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정류 흐름 (31.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">배치 안에서 짝 맞추기 (31.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">미니배치 OT의 한계 (31.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">두 파라미터화의 변환 (31.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">통제된 비교 (31.5절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 27.4절: 연속 정규화 흐름은 벡터장 $f_\theta(x,t)$를 최대우도로 배웠습니다. 학습 한 걸음마다 ODE 적분과 발산 추정이 필요했고, 궤적이 곧게 갈 이유가 없었습니다.

- 28.5절: 최적 수송은 두 분포 사이의 거리였습니다. 미니배치로 계산하면 위로 편향되었습니다.

- 30장: 확률 흐름 ODE는 확산항을 표류로 다시 쓴 연속 방정식이었습니다. 가속과 조종은 분포에서 무언가를 빼앗아 갔습니다.

<div class="sub-item">

오늘은 확산을 거치지 않고 속도장을 직접 배웁니다. 27장의 연속 시간 벡터장, 28장의 최적 수송, 29–30장의 확산이 한 틀에서 만납니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 무엇을 정하고 무엇을 배웁니까? 계산할 수 없는 주변 벡터장을 어떻게 회귀 대상으로 삼습니까?

- 조건부 경로는 직선인데 표본화 궤적은 왜 휩니까? 곧게 펴면 무엇을 얻고 무엇을 잃습니까?

- 잡음과 데이터를 어떻게 짝지어야 합니까?

- 확산과 흐름 정합은 정확히 무엇이 다릅니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">확률 경로와 벡터장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조건부 흐름 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">경로의 선택</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정류 흐름</span></p>
</div>
</div>

---
layout: prism
heading: 확률 경로와 벡터장 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
</style>

- (정의 31.1.1) $t\in[0,1]$의 밀도의 족 $\{p_t\}$로 $p_0=p_{\text{noise}}$, $p_1=p_{\text{data}}$인 것이 [확률 경로]{.hl}입니다. 벡터장 $u_t$의 흐름 $\psi_t$가 $p_0$를 $p_t$로 밀어낼 때 $u_t$가 $p_t$를 생성한다고 합니다. 식 (31.1):

$$
\frac{\mathrm{d}}{\mathrm{d}t}\psi_t(x)=u_t(\psi_t(x)),\qquad \psi_0=\mathrm{id}
$$

<div class="sub-item">

이 장은 $t=0$이 잡음, $t=1$이 데이터입니다. 29–30장의 확산과 방향이 반대이므로 $t\leftrightarrow1-t$로 바꿔 읽습니다.

</div>

- $p_t$는 우리가 설계하고 $u_t$는 신경망이 배웁니다. $u_t$를 안다면 회귀 문제 하나입니다. 식 (31.2):

$$
\mathcal{L}_{\text{FM}}(\theta)=\mathbb{E}_{t\sim U[0,1],\ x\sim p_t}\big\lVert v_\theta(x,t)-u_t(x)\big\rVert^2
$$

- (정리 31.1.1) $u_t$가 $p_t$를 생성할 필요충분조건은 연속 방정식입니다. 식 (31.3):

$$
\partial_tp_t(x)+\nabla\cdot\big(p_t(x)\,u_t(x)\big)=0
$$

<div class="sub-item">

유체역학의 질량 보존 법칙입니다. 밀도가 흐름을 따라 옮겨질 뿐 생기거나 사라지지 않습니다. 식 (30.5)가 이미 이 꼴이었습니다.

</div>

---
layout: prism
heading: 확률 경로와 벡터장 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout td, .slidev-layout th { padding: 0.14rem 0.75rem; }
</style>

- 같은 대상 $v_\theta$를 배우는 두 방식입니다(표 31.1).

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.78em;">

| | 연속 정규화 흐름 (27.4절) | 흐름 정합 (31장) |
|---|---|---|
| 학습 목표 | $\max\log p_\theta(x)$ | $\min\lVert v_\theta-u_t\rVert^2$ |
| 한 걸음의 비용 | ODE 적분 + 발산 추정 | 순전파 한 번 |
| $p_t$의 통제 | 불가능 (결과로 정해짐) | 설계 대상 |
| 기울기 분산 | 하친슨 추정에서 발생 | 회귀 잡음뿐 |

</div>

- 학습 중에 ODE를 한 번도 풀지 않습니다. 표본화할 때만 풉니다. [시뮬레이션 없는 학습(simulation-free)]{.hl}입니다.

- 그런데 목표 $u_t(x)$를 모릅니다. 조건부 경로와 벡터장은 폐형식으로 설계할 수 있지만 필요한 것은 주변 벡터장입니다. 식 (31.7):

$$
u_t(x)=\int u_t(x\mid x_1)\,\frac{p_t(x\mid x_1)\,p_{\text{data}}(x_1)}{p_t(x)}\,\mathrm{d}x_1
$$

<div class="sub-item">

분모의 $p_t(x)$가 데이터 전체에 대한 적분입니다. 학습 한 걸음마다 계산할 수 없습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 경로와 벡터장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">조건부 흐름 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">경로의 선택</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정류 흐름</span></p>
</div>
</div>

---
layout: prism
heading: 조건부 흐름 정합 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 31.2.1) 조건부 경로 $p_t(x\mid x_1)$와 그것을 생성하는 $u_t(x\mid x_1)$이 주어지고 주변 경로를 식 (31.7)로 정의하면, 두 손실의 기울기가 같습니다. 식 (31.8), (31.9):

$$
\mathcal{L}_{\text{CFM}}(\theta)=\mathbb{E}_{t,\ x_1\sim p_{\text{data}},\ x\sim p_t(\cdot\mid x_1)}\big\lVert v_\theta(x,t)-u_t(x\mid x_1)\big\rVert^2,\qquad \nabla_\theta\mathcal{L}_{\text{FM}}=\nabla_\theta\mathcal{L}_{\text{CFM}}
$$

- 증명: $\lVert a-b\rVert^2=\lVert a\rVert^2-2a^\top b+\lVert b\rVert^2$로 전개합니다. 마지막 항은 양쪽 다 $\theta$에 무관합니다.

<div class="sub-item">

첫째 항: $x_1$을 주변화하면 $\int p_t(x\mid x_1)p_{\text{data}}(x_1)\mathrm{d}x_1=p_t(x)$이므로 같습니다.

</div>

<div class="sub-item">

둘째 항: 교차항에 나타나는 적분이 주변 벡터장의 정의 그대로입니다. 식 (31.14):

</div>

$$
u_t(x)\,p_t(x)=\int u_t(x\mid x_1)\,p_t(x\mid x_1)\,p_{\text{data}}(x_1)\,\mathrm{d}x_1
$$

- 계산할 수 없는 양을 계산한 것이 아니라 계산할 필요가 없음을 보인 것입니다. 잡음 제거 점수 정합(명제 29.4.2)과 같은 논법입니다. 이차 손실의 최소해가 조건부 기댓값입니다.

---
layout: prism
heading: 조건부 흐름 정합 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch31-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 기울기가 같다는 것과 값이 같다는 것은 다릅니다. 식 (31.19):

$$
\mathcal{L}_{\text{CFM}}-\mathcal{L}_{\text{FM}}=\mathbb{E}_{t,x}\big[\operatorname{Var}(u_t(x\mid x_1)\mid x)\big]
$$

- 같은 $x_t$를 만들 수 있는 여러 짝의 목표가 서로 다른 데서 오는 분산입니다.

- 그림 31.2: 두 손실의 평균 기울기가 코사인 유사도 0.9999로 일치하고, 값은 1.551 대 0.484입니다. 차이 1.067이 식 (31.19)의 직접 계산 1.065와 맞습니다.

- CFM 손실은 0으로 수렴하지 않습니다. 경로나 결합이 다른 모델 사이에서 손실값을 비교하면 안 됩니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 경로와 벡터장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조건부 흐름 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">경로의 선택</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정류 흐름</span></p>
</div>
</div>

---
layout: prism
heading: 경로의 선택 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 정리 31.2.1은 조건부 경로가 무엇이든 성립합니다. 가우시안 경로의 일반형, 식 (31.16):

$$
p_t(x\mid x_1)=\mathcal{N}\big(x;\ \alpha_tx_1,\ \sigma_t^2I\big),\qquad x_t=\alpha_tx_1+\sigma_tx_0,\quad x_0\sim\mathcal{N}(0,I)
$$

- (명제 31.2.2) 양변을 $t$로 미분하면 조건부 벡터장입니다. 식 (31.17):

$$
u_t(x\mid x_1)=\dot\alpha_tx_1+\dot\sigma_tx_0=\frac{\dot\sigma_t}{\sigma_t}\,x+\Big(\dot\alpha_t-\frac{\dot\sigma_t\alpha_t}{\sigma_t}\Big)x_1
$$

- 선형 보간 경로 $\alpha_t=t$, $\sigma_t=1-t$에서는 식 (31.18):

$$
u_t(x\mid x_1)=x_1-x_0
$$

<div class="sub-item">

시간에도 위치에도 의존하지 않습니다. 출발점에서 도착점을 향한 벡터입니다.

</div>

- 학습은 다섯 줄입니다. $x_1\sim\mathcal{D}$, $x_0\sim\mathcal{N}(0,I)$, $t\sim U[0,1]$을 뽑고, $x_t=\alpha_tx_1+\sigma_tx_0$에서 $\lVert v_\theta(x_t,t)-(\dot\alpha_tx_1+\dot\sigma_tx_0)\rVert^2$을 줄입니다.

---
layout: prism
heading: 경로의 선택 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.5rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (명제 31.2.3) $\alpha_t^2+\sigma_t^2=1$인 경로를 고르면 29장의 VP 확산입니다. $\alpha_t=\sqrt{\bar\alpha_{1-t}}$로 두면 식 (29.7)과 정확히 일치합니다.

- 29–30장 전체가 이 틀에서 "$\alpha^2+\sigma^2=1$인 경로를 고른 경우"입니다.

- $(\alpha_t,\sigma_t)$ 평면에서 확산 경로는 원호를, 선형 경로는 직선을 따라 같은 두 끝점을 잇습니다(그림 31.1). 원호가 더 깁니다.

- 조건부 경로가 직선이라는 것과 주변 벡터장의 궤적이 직선이라는 것은 다릅니다. 다음 절의 주제입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch31-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "실험: 주변 벡터장을 폐형식으로 적분하기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); data = np.array([-2.0, 0.5, 2.0]); n = 100000    # 데이터는 세 점에 1/3씩
def u(x, t):                                    # 선형 경로의 주변 벡터장, 식 (31.7): E[x1 - x0 | x_t = x]
    x0 = (x[:, None] - t * data[None, :]) / (1 - t)           # 각 x1 후보에 대응하는 x0
    logw = -0.5 * x0**2; w = np.exp(logw - logw.max(1, keepdims=True)); w /= w.sum(1, keepdims=True)
    return (w * (data[None, :] - x0)).sum(1)
def sample(N):
    x = rng.normal(size=n); h = 1 / N
    for i in range(N): x = x + h * u(x, i * h)                # 오일러. 마지막 걸음의 t는 1 - h
    return x
for N in [1, 2, 4, 16, 64]:
    x = sample(N); near = np.abs(x[:, None] - data[None, :]).argmin(1)
    frac = np.bincount(near, minlength=3) / n; err = np.abs(x - data[near]).mean()
    print(f"NFE {N:2d}:  가장 가까운 점의 비율 {np.round(frac, 3)}   그 점까지의 평균 거리 {err:.4f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 경로와 벡터장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조건부 흐름 정합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">경로의 선택</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정류 흐름</span></p>
</div>
</div>

---
layout: prism
heading: 정류 흐름 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 학습에서 $x_0$와 $x_1$은 독립으로 뽑힙니다. 서로 다른 짝의 직선 경로가 교차하고, 교차점에서 주변 벡터장은 두 방향의 평균이 되어 휩니다.

- [리플로우]{.hl}는 학습된 흐름 자신이 만든 짝을 씁니다.

<div class="sub-item">

$z_m\sim\mathcal{N}(0,I)$를 뽑고 이전 흐름으로 $y_m=\mathrm{ODESolve}(v^{(r-1)},z_m,0\to1)$을 만든 뒤, 쌍 $(z_m,y_m)$으로 다시 학습합니다.

</div>

<div class="sub-item">

$z_m$과 $y_m$은 같은 궤적의 양 끝이므로 직선으로 이으면 원래 궤적에 가깝습니다. 교차가 줄어듭니다.

</div>

- (정리 31.3.1) 모든 궤적이 등속 직선이면, 곧 $v_t(\psi_t(x))=\psi_1(x)-\psi_0(x)$이면 한 걸음 오일러 갱신 $x\mapsto x+v_0(x)$가 $\psi_1(x)$를 정확히 줍니다.

<div class="sub-item">

오일러 방식의 국소 오차는 $\frac{h^2}{2}\ddot\psi$에 비례하는데 $\ddot\psi=0$입니다. 스텝 수를 줄여도 되는 이유는 적분할 곡선이 직선이기 때문입니다.

</div>

- (명제 31.3.2) 볼록한 비용에 대해 리플로우가 만든 결합의 기대 수송 비용은 늘지 않습니다.

---
layout: prism
heading: "플레이그라운드: 조건부 직선과 주변 벡터장의 궤적"
---

<MarginalFlowPlay />

---
layout: prism
heading: 정류 흐름 (2/3)
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch31-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 31.3입니다.

- 리플로우 한 번으로 직선성 결손이 1.951에서 0.0029로 663배 줄고, NFE 1의 에너지 거리가 0.983에서 0.0015로 좋아집니다.

- 같은 구간에서 NFE 50의 에너지 거리는 0.00099에서 세 번 반복 뒤 0.00122로 나빠집니다.

- 리플로우는 이전 모델이 만든 표본을 데이터로 삼습니다. 그 모델의 오차가 다음 라운드의 데이터에 굳어집니다.

- 리플로우 횟수는 교환의 좌표입니다. 몇 걸음으로 표본화할지를 먼저 정합니다.

</div>
</div>

---
layout: prism
heading: 정류 흐름 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 직선성 결손 $\mathrm{S}=\mathbb{E}_t\lVert\dot x_t-(x_1-x_0)\rVert^2/\lVert x_1-x_0\rVert^2$는 적분하기 쉬운 정도를 잽니다. 옳은 분포인 정도를 재지 않습니다.

<div class="sub-item">

모든 잡음을 데이터의 한 점으로 보내는 흐름은 완벽하게 직선이고 $\mathrm{S}=0$입니다. 그리고 완전히 붕괴한 생성 모델입니다.

</div>

- 일관성 모델은 곡선 궤적을 그대로 두고 끝점을 맞히도록 학습시킵니다. 정류 흐름은 궤적 자체를 곧게 만듭니다. 직선성은 수단이고, NFE가 충분한 조건의 품질을 함께 보고해야 합니다.

- 모델이 만든 데이터로 모델을 학습시키는 모든 절차가 같은 구조입니다(비고 31.3.1).

<div class="sub-item">

자기 증류, 합성 데이터 증강, 30.2절의 증류입니다. 오차가 데이터가 되고 그 데이터가 다시 오차를 낳습니다. 38.3.6항이 일반적으로 다룹니다.

</div>

- 27.4.3항의 운동 에너지 벌점은 궤적을 곧게 만들려는 정칙화였습니다. 정류 흐름은 같은 목표를 결합의 선택으로 이룹니다.

---
layout: prism
heading: "연습: 경로와 손실 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 식 (31.17)의 둘째 형태에 $\alpha_t=t$, $\sigma_t=1-t$를 넣어 $u_t(x\mid x_1)$을 $x$와 $x_1$로 적으세요. 그것이 $x_1-x_0$와 같습니까?

- (b) 어떤 학습에서 CFM 손실이 1.551에서 더 내려가지 않습니다. 학습이 실패한 것입니까?

- (c&#41; 1차원에서 데이터가 $\pm1$의 두 점이고 선형 경로를 씁니다. $t=0$에서 주변 벡터장 $u_0(x)$는 얼마입니까?

- (d) (c&#41;의 답으로 한 걸음 오일러($x\mapsto x+u_0(x)$)를 하면 표본은 어디에 놓입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 경로와 손실 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) $\frac{\dot\sigma}{\sigma}=-\frac{1}{1-t}$, $\dot\alpha-\frac{\dot\sigma\alpha}{\sigma}=1+\frac{t}{1-t}=\frac{1}{1-t}$이므로 $u_t=\frac{x_1-x}{1-t}$입니다. $x=tx_1+(1-t)x_0$를 넣으면 $x_1-x_0$입니다.

- (b) 아닙니다. CFM 손실은 식 (31.19)의 분산만큼의 양수로 수렴합니다. 실습에서 그 상수가 1.065였습니다. 품질은 표본이나 우도로 따로 잽니다.

- (c&#41; $t=0$에서는 $x_t=x_0$이고 $x_1$과 독립이므로 $u_0(x)=\mathbb{E}[x_1]-x=-x$입니다.

- (d) 모든 표본이 $x+(-x)=0$, 곧 데이터의 평균에 놓입니다. 두 점 어느 쪽도 아닙니다.

<div class="sub-item">

독립 결합에서 한 걸음 표본화가 흐릿한 평균을 내는 이유입니다. 짝을 바꾸면(리플로우, OT 결합) 같은 $x_0$의 목표가 한쪽으로 정해져 이 평균이 사라집니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 확률 경로를 설계하고 그 경로를 생성하는 벡터장에 회귀합니다. 둘을 잇는 것은 연속 방정식입니다.

- 조건부 흐름 정합은 주변 벡터장 대신 조건부 벡터장에 회귀해도 기울기가 같음을 보입니다. 손실 값은 분산만큼 다릅니다.

- 선형 경로의 조건부 벡터장은 $x_1-x_0$이고, 확산은 $\alpha^2+\sigma^2=1$인 경로를 고른 경우입니다.

- 궤적이 휘는 원인은 짝의 교차입니다. 리플로우는 궤적을 곧게 만들고 그 값으로 분포가 조금씩 어긋납니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 C · 4주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">최적 수송 결합과 통일 관점</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">배치 안에서 짝 맞추기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">미니배치 OT의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">두 파라미터화의 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통제된 비교</span></p>
</div>
</div>

---
layout: prism
heading: 배치 안에서 짝 맞추기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 리플로우는 학습을 반복해 교차를 없앴습니다. 더 직접적인 길은 처음부터 짝을 잘 맞추는 것입니다.

- 배치 $\{x_0^{(i)}\}$와 $\{x_1^{(j)}\}$를 뽑은 뒤, 독립으로 짝짓는 대신 최적 배정을 풉니다. 식 (31.22):

$$
\pi^\star=\arg\min_{\pi\in S_B}\sum_{i=1}^{B}\big\lVert x_0^{(i)}-x_1^{(\pi(i))}\big\rVert^2
$$

<div class="sub-item">

28.5절의 최적 수송 문제의 이산·균등 판본입니다. 헝가리안 알고리즘이 $O(B^3)$에 정확히 풉니다.

</div>

- 바뀐 것은 결합뿐입니다. 손실도 신경망도 표본화기도 그대로입니다.

<div class="sub-item">

정리 31.2.1은 $x_0$가 $x_1$과 독립이라고 두었으므로 그대로 쓸 수 없습니다. 조건을 짝 $z=(x_0,x_1)$으로 바꾼 판본이 필요합니다.

</div>

- 식 (31.19)의 상수, 곧 같은 $x_t$에서 목표가 갈리는 분산이 벡터장이 휘는 원인입니다. OT 결합이 그 분산을 줄입니다. 28장에서 거리였던 최적 수송이 여기서는 경로의 설계 원리입니다.

---
layout: prism
heading: 배치 안에서 짝 맞추기 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch31-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 23rem;" />

- 교차는 수송이 낭비되고 있다는 신호입니다. 교차하는 두 짝의 끝점을 맞바꾸면 삼각 부등식에 의해 총 이동 거리가 줄어듭니다(그림 31.4, 이 배치에서는 6.11이 5.20).

<div class="sub-item">

거리의 합을 비용으로 쓰는 최적 배정에는 교차가 없습니다. 제곱 비용에서는 같은 시각의 만남이 배제됩니다.

</div>

---
layout: prism
heading: "플레이그라운드: 독립 결합과 최적 배정"
---

<PairingPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 안에서 짝 맞추기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">미니배치 OT의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">두 파라미터화의 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통제된 비교</span></p>
</div>
</div>

---
layout: prism
heading: 미니배치 OT의 한계
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch31-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 31.5: OT 결합은 궤적을 곧게 만듭니다. 이득은 소수 스텝에서 크고 충분 스텝에서는 사라집니다.

- $B$개짜리 부분 문제의 최적 배정은 전체 문제의 최적 배정의 제한이 아닙니다. 유한한 $B$에서는 언제나 전역 비용을 초과합니다(28.5.7항).

- 헝가리안 알고리즘의 비용이 $O(B^3)$입니다. 편향은 큰 $B$를, 비용은 작은 $B$를 요구합니다. 실무는 $B$를 수백으로 둡니다.

- 정확한 서술은 "$B$개짜리 부분 문제에서 최적 배정을 쓴다"입니다.

</div>
</div>

---
layout: prism
heading: "실험: 미니배치 최적 배정의 비용"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 4096
z = rng.normal(size=n)                                                     # 잡음
y = np.where(rng.random(n) < 0.5, -2.0, 2.0) + 0.3 * rng.normal(size=n)    # 두 봉우리 데이터
cost = lambda a, b: ((a - b)**2).mean()
print(f"독립 결합의 비용      = {cost(z, rng.permutation(y)):.4f}")
print(f"전역 최적 수송의 비용 = {cost(np.sort(z), np.sort(y)):.4f}   (1차원에서는 정렬이 최적)")
for B in [2, 4, 16, 64, 256, 1024]:
    c = []
    for _ in range(400):
        i, j = rng.choice(n, B, replace=False), rng.choice(n, B, replace=False)
        c.append(cost(np.sort(z[i]), np.sort(y[j])))                      # 배치 안의 최적 배정
    print(f"B = {B:4d}:  미니배치 최적 배정의 평균 비용 = {np.mean(c):.4f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 안에서 짝 맞추기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">미니배치 OT의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">두 파라미터화의 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통제된 비교</span></p>
</div>
</div>

---
layout: prism
heading: 두 파라미터화의 변환 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- 5부의 세 계열이 같은 대상을 세 방식으로 다룹니다(표 31.2). 실질적 차이는 경로를 누가 정하는가입니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.85em;">

| | 경로 정의 | 학습 목적 | 표본화 | 우도 |
|---|---|---|---|---|
| 정규화 흐름 (27장) | 흐름의 결과 | 최대우도 | 역변환 1회 | 정확 |
| 확산 (29–30장) | 잡음 스케줄 | 점수 회귀 | SDE 또는 ODE | ELBO 또는 ODE |
| 흐름 정합 (31장) | 자유 설계 | 속도 회귀 | ODE | ODE |

</div>

- (정리 31.5.1) 경로 $x_t=\alpha_tx_1+\sigma_tx_0$에서 최적 $\epsilon$ 예측기 $\hat\epsilon^\star=\mathbb{E}[x_0\mid x_t=x]$와 최적 속도 예측기 $v^\star=\mathbb{E}[\dot x_t\mid x_t=x]$는 서로 결정됩니다. 식 (31.23):

$$
v^\star(x,t)=\frac{\dot\alpha_t}{\alpha_t}\,x+\Big(\dot\sigma_t-\frac{\dot\alpha_t\sigma_t}{\alpha_t}\Big)\hat\epsilon^\star(x,t)
$$

<div class="sub-item">

증명: $\dot x_t=\dot\alpha_tx_1+\dot\sigma_tx_0$에 $x_1=(x_t-\sigma_tx_0)/\alpha_t$를 넣고 $x_t=x$를 조건으로 기댓값을 취합니다.

</div>

---
layout: prism
heading: 두 파라미터화의 변환 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- $\epsilon$ 예측기와 속도 예측기는 서로의 아핀 변환이고 정보량이 같습니다. "어느 것을 예측하는가"는 표현력의 문제가 아니라 수치적 조건수의 문제입니다(29.3.7항).

<div class="sub-item">

선형 경로를 넣으면 $v^\star=(x_t-\hat\epsilon^\star)/t$입니다. $t\to0$에서 계수가 발산합니다. 확산 경로를 넣으면 식 (30.2)의 확률 흐름 ODE가 나옵니다.

</div>

- 확산과 흐름 정합의 차이는 세 손잡이로 환원됩니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.85em;">

| 손잡이 | 선택지 |
|---|---|
| 경로 | $\alpha^2+\sigma^2=1$인 원호인가, $\alpha+\sigma=1$인 직선인가 |
| 파라미터화 | $\epsilon$을 예측하는가, $x_1$을 예측하는가, $v$를 예측하는가 |
| 손실 가중 | $t$를 어떤 분포에서 뽑고 어떤 가중을 곱하는가 (29.3.6항) |

</div>

- 세 손잡이는 독립적으로 고를 수 있습니다. 확산 경로에 속도 예측을, 선형 경로에 $\epsilon$ 예측을 쓸 수 있습니다.

<div class="sub-item">

"확산 대 흐름 정합"이라는 대립은 이 세 손잡이의 특정 조합 둘을 비교한 것입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 안에서 짝 맞추기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">미니배치 OT의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">두 파라미터화의 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">통제된 비교</span></p>
</div>
</div>

---
layout: prism
heading: 통제된 비교 (1/2)
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch31-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 31.6: 같은 데이터, 신경망, 예산에서 손잡이를 하나씩 통제했습니다.

- NFE 2의 정밀도: 관행끼리는 흐름 정합이 1.09배 앞섭니다. 파라미터화만 통제하면 확산 경로 쪽이 2.08배 앞서고, 경로까지 통제하면 1.07배로 사실상 같습니다.

- 파라미터화의 효과와 경로의 효과가 반대 방향이었습니다.

- 이 2차원 문제에서는 확산 경로의 직선성 결손이 1.148로 선형 경로의 1.857보다 작았습니다.

- 널 기준선 없이는 소수 스텝 비교를 읽을 수 없습니다.

</div>
</div>

---
layout: prism
heading: 통제된 비교 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- "흐름 정합이 확산보다 낫다"는 보고의 상당 부분은 경로, 파라미터화, 가중의 차이입니다. 학습 원리의 차이가 아닙니다.

<div class="sub-item">

11.9.5항에서는 아키텍처의 이득으로 보고된 것이 상당 부분 학습 레시피의 차이였고, 28.7.7항에서는 GAN 변종의 차이가 탐색 예산이었습니다.

</div>

- 책의 규약: 두 생성 방법을 비교할 때 다섯 가지를 모두 명시합니다.

<div class="sub-item">

경로, 파라미터화, 손실 가중, 표본화기와 NFE, 신경망과 학습 예산. 다섯 가지가 명시되지 않은 비교는 레시피의 비교로 읽습니다.

</div>

- "셋이 같은 틀이다"와 "무엇을 써도 된다"는 다른 말입니다. 통일 관점이 주는 것은 선택지의 목록과 각 선택이 무엇을 바꾸는지에 대한 이해입니다.

<div class="sub-item">

소수 스텝 생성이 목표이면 선형 경로와 속도 예측이 유리합니다. 고차원 이미지 규모에서의 경험칙이고 정리가 아닙니다.

</div>

- 표본 품질, 다양성, 표본화 속도는 서로 부딪힙니다. 그 부딪힘이 경로 설계라는 하나의 손잡이로 상당 부분 조율됩니다.

---
layout: prism
heading: "연습: 짝과 변환"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 1차원에서 $z=(0,1)$, $y=(0.4,0.6)$입니다. 두 가지 배정의 이차 비용(합)을 각각 구하고, 무작위 배정의 기대 비용을 구하세요.

- (b) $z=(0,1,2,3)$, $y=(0.5,1.5,2.5,3.5)$에서 최적 배정과 그 비용을 구하세요.

- (c&#41; 선형 경로에서 식 (31.23)의 두 계수 $\dot\alpha_t/\alpha_t$와 $\dot\sigma_t-\dot\alpha_t\sigma_t/\alpha_t$를 구하세요. $t\to0$에서 어떻게 됩니까?

- (d) 헝가리안 알고리즘으로 배치를 256에서 512로 키우면 결합을 푸는 비용은 몇 배가 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 짝과 변환"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- (a) 순서를 지키는 배정: $0.4^2+0.4^2=0.32$. 교차하는 배정: $0.6^2+0.6^2=0.72$. 무작위 배정의 기대 비용은 $0.52$입니다.

- (b) 순서를 지키는 배정이 최적이고 비용은 $4\times0.5^2=1$입니다. 1차원에서 볼록 비용의 최적 수송은 정렬입니다.

- (c&#41; $\dot\alpha/\alpha=1/t$, $\dot\sigma-\dot\alpha\sigma/\alpha=-1-\frac{1-t}{t}=-\frac1t$입니다. $v^\star=(x_t-\hat\epsilon^\star)/t$이고 두 계수 모두 $t\to0$에서 발산합니다. $\epsilon$ 예측을 속도로 옮기면 잡음 쪽 끝에서 오차가 증폭됩니다.

- (d) $2^3=8$배입니다. 편향을 줄이려고 $B$를 키우는 값입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 배치 안의 최적 배정으로 짝을 맞추면 교차가 줄고 궤적이 곧아집니다. 그것은 전역 최적 수송이 아니고, 비용은 $B^3$입니다.

- $\epsilon$ 예측과 속도 예측은 서로의 아핀 변환입니다. 확산과 흐름 정합의 차이는 경로, 파라미터화, 손실 가중으로 환원됩니다.

- 두 방법의 비교에서 손잡이를 통제하면 격차의 상당 부분이 설명됩니다.

- 강의 뒤 읽기: 31.1–31.5절.

- 다음 주: 연쇄 법칙 분해와 순서, 토크나이저, 디코딩 전략, 노출 편향(32.1–32.4절), 추측 디코딩, 제약 디코딩, 자기회귀와 확산을 한 틀에서 보기(32.5–32.7절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
