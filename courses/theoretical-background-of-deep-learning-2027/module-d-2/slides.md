---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module D2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 D · 2주차: 조건부 계산</p>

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
heading: "모듈 D 일정: 구조 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D1</span> <span style="color:#9aa0a6;">좌표 기반 표현과 스펙트럼 편향</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D2</span> <span class="text-gray-900 dark:text-gray-100">조건부 계산</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D3</span> <span style="color:#9aa0a6;">대칭과 등변 신경망</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">전문가 혼합 (17.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">라우팅 붕괴와 균형 손실 (17.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">상위 k 라우팅의 기울기 (17.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">용량 계수와 토큰 낙오 (17.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">조기 종료 (17.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">처리량의 괴리 (17.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 16장: 망이 신호 하나를 담는 그릇이었습니다. 투과율 $T_i=\prod_{j<i}(1-\alpha_j)$는 광자가 살아남을 확률이었습니다. 오늘 같은 대수를 다시 만납니다.

- 13.12.2항: 트랜스포머 블록에서 FFN의 비용은 토큰당 $4dd_{\mathrm{ff}}$ FLOPs였습니다.

- 8.7.5항: 배치 정규화에서는 한 표본의 출력이 배치의 다른 표본들에 의존했습니다.

- 9장: 잔차 연결은 층을 건너뛰어도 값이 남게 합니다.

<div class="sub-item">

지금까지 모든 입력은 같은 파라미터를 같은 깊이로 지나갔습니다. 오늘은 입력마다 쓰는 파라미터와 계산량이 달라집니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 파라미터를 늘리면서 토큰당 계산은 그대로 둘 수 있습니까?

- 고르는 일은 이산적입니다. 기울기는 어디로 흐르고 어디로 흐르지 않습니까?

- 쉬운 입력에서 일찍 멈추면 누가 손해를 봅니까?

- FLOPs가 줄면 시간도 그만큼 줄어듭니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">전문가 혼합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">라우팅 붕괴와 균형 손실</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상위 k 라우팅의 기울기</span></p>
</div>
</div>

---
layout: prism
heading: 전문가 혼합 (1/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 17.1.1) 전문가 $f_1,\dots,f_E$와 라우터 $g(\mathbf{x})=\operatorname{softmax}(W_r\mathbf{x})$가 있을 때 조밀 혼합은 $\mathbf{y}=\sum_eg_e(\mathbf{x})f_e(\mathbf{x})$입니다.

- 희소 상위 $k$ 판은 라우팅 확률이 큰 $k$개의 집합 $\mathcal{T}(\mathbf{x})$만 남깁니다. 식 (17.1):

$$
\mathbf{y}=\sum_{e\in\mathcal{T}(\mathbf{x})}\tilde g_e(\mathbf{x})f_e(\mathbf{x}),\qquad\tilde g_e=\frac{g_e}{\sum_{e'\in\mathcal{T}}g_{e'}}
$$

- 선택되지 않은 전문가는 그 입력에 대해 계산 자체를 하지 않습니다.

- 조밀 혼합은 미분에 문제가 없지만 모든 전문가를 계산합니다. 이 장이 다루는 것은 희소 판입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 전문가 혼합 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 전문가 하나의 파라미터가 $P_f$, 공유 부분이 $P_s$이면

$$
P_{\text{총}}=P_s+EP_f,\qquad P_{\text{활성}}=P_s+kP_f,\qquad\text{FLOPs}\propto P_{\text{활성}}
$$

<div class="sub-item">

$E$를 키우면 모델이 담을 수 있는 양은 선형으로 늘고 토큰당 계산은 $k$에 묶여 그대로입니다. 용량과 계산의 분리가 전문가 혼합이 존재하는 이유입니다.

</div>

- (예제 17.1.1) 로짓 $\mathbf{z}=(1.2,0.3,-0.5,0.8)$이면 $g=(0.44,0.18,0.08,0.30)$입니다. 전문가 출력이 $(2.0,-1.0,0.5,1.0)$일 때 $k=1$이면 $y=2.0$, $k=2$이면 전문가 1과 4가 $\tilde g\approx(0.60,0.40)$으로 섞여 $y\approx1.60$입니다.

- 라우팅 단위: 토큰별 라우팅이 표준입니다. 토큰마다 독립적으로 고릅니다.

- 비교 축이 결론을 정합니다. 활성 파라미터(FLOPs)를 맞추면 전문가 혼합이 유리하고, 총 파라미터(메모리)를 맞추면 그렇지 않습니다.

---
layout: prism
heading: 전문가 혼합 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 17.2: 입력 영역마다 다른 규칙을 따르는 합성 회귀에서 세 모델을 비교했습니다.

- 전문가 혼합($E=4$, $k=1$)의 계산량은 작은 조밀 모델과 같고 파라미터는 큰 조밀 모델과 같습니다.

- 시험 손실은 큰 조밀 모델의 곡선에 붙습니다. 라우터가 입력 영역을 나누는 데 성공하면 성능은 총 파라미터를 따라갑니다.

- "전문가"라는 이름은 주제별 분업을 연상시키지만, 대규모 모델의 라우팅에서 관찰되는 것은 대체로 표면 통계 수준의 분업입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">전문가 혼합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">라우팅 붕괴와 균형 손실</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상위 k 라우팅의 기울기</span></p>
</div>
</div>

---
layout: prism
heading: 라우팅 붕괴와 균형 손실 (1/3)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 전문가는 자기가 선택된 토큰에서만 기울기를 받습니다. 선택 비율 $p_e$가 크면 학습량이 늘고, 품질이 오르고, 다시 $p_e$가 오릅니다.

- 초기의 작은 비대칭이 증폭되어 소수 전문가가 모든 토큰을 받고 나머지는 죽은 전문가가 됩니다. 라우팅 붕괴입니다.

- (예제 17.2.1) 전문가 둘, 선택 확률 $p=\sigma(z)$, 품질 격차 $\dot q=\eta(2p-1)$, 라우터 $\dot z=q$로 두고 균형점에서 선형화하면

$$
\begin{pmatrix}\dot q\\\dot z\end{pmatrix}=\begin{pmatrix}0&\eta/2\\1&0\end{pmatrix}\begin{pmatrix}q\\z\end{pmatrix},\qquad\lambda=\pm\sqrt{\eta/2}
$$

- 양의 고윳값이 있으므로 균형은 안장점입니다. 균형은 밖에서 넣어 주어야 합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 라우팅 붕괴와 균형 손실 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 전문가 $e$에 배정된 토큰의 비율을 $\rho_e$, 라우팅 확률의 배치 평균을 $P_e=\frac1T\sum_tg_e(\mathbf{x}_t)$라 하면 균형 손실은 식 (17.2):

$$
\mathcal{L}_{\text{균형}}=\alpha E\sum_{e=1}^{E}\rho_eP_e
$$

- (명제 17.2.1) (i) $\rho=P$이면 $E\sum_eP_e^2\geq1$이고 등호는 균등분포에서만 성립합니다. 코시–슈바르츠입니다.

<div class="sub-item">

(ii) $\rho$를 상수로 두면 기울기는 $\frac{\alpha E}{T}g_e(\mathbf{x}_t)\big(\rho_e-\sum_{e\'}\rho_{e\'}g_{e\'}(\mathbf{x}_t)\big)$입니다. 배정을 많이 받은 전문가의 확률을 낮춥니다.

</div>

- 균등하게 만들고 싶은 것은 이산 배정 $\rho$이지만 $\rho$로는 미분할 수 없습니다. $\rho$는 어느 전문가를 누를지의 표지로 쓰고 기울기는 연속 대리 $P$로 흘립니다.

- 라우터 z-손실 $\frac{\beta}{T}\sum_t\big(\log\sum_e\exp z_e(\mathbf{x}_t)\big)^2$은 로짓의 크기를 누릅니다. 동기는 통계가 아니라 수치입니다.

---
layout: prism
heading: "플레이그라운드: 쏠림과 균형 손실"
---

<BalanceLossPlay />

---
layout: prism
heading: 라우팅 붕괴와 균형 손실 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 17.4: 균형 계수 $\alpha$를 0부터 1까지 훑었습니다(시드 3개).

- $\alpha=0$: 평균 1.7개의 전문가가 죽고 시험 손실이 0.039입니다.

- $\alpha=0.03$: 넷이 모두 살아 있고 영역의 면적을 따라 비균등하게 나뉜 배정이 최적입니다(0.027).

- $\alpha$가 과도하면 라우터가 입력을 무시한 균등 배정으로 가서 0.037입니다. 엔트로피는 최대인데 손실은 붕괴 수준입니다.

- 불균형이 곧 병리는 아닙니다. 데이터가 균등하지 않으면 최적 배정도 균등하지 않습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">전문가 혼합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">라우팅 붕괴와 균형 손실</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">상위 k 라우팅의 기울기</span></p>
</div>
</div>

---
layout: prism
heading: 상위 k 라우팅의 기울기 (1/2)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 선택 집합 $\mathcal{T}(\mathbf{x})$는 로짓이 연속적으로 변해도 상수로 있다가 두 로짓이 같아지는 경계에서 점프합니다.

- 표준 우회: 이산 선택은 역전파에서 상수로 두고, 학습 신호는 연속 게이트 $\tilde g_e$를 통해서만 라우터로 돌아갑니다(그림 17.5). 선택은 이산, 세기는 연속입니다.

- 이 수법의 일반명이 직통 추정기입니다(5.5.7항). 편향이 있습니다.

- (예제 17.3.1) $k=1$에서 선택되지 않은 전문가의 파라미터에 대한 기울기는 정확히 0입니다. $\mathbf{y}$에 그 파라미터가 등장하지 않습니다.

- 17.2.1항의 되먹임과 합치면 고착입니다. 안 뽑힌 전문가는 초기 상태에 동결됩니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 상위 k 라우팅의 기울기 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 대안 | 하는 일 | 포기하는 것 |
|---|---|---|
| 굼벨-소프트맥스 | 로짓에 굼벨 잡음을 더하고 argmax를 온도 $\tau$의 소프트맥스로 완화합니다 | 학습 중의 희소성. 온도를 내리면 기울기 분산이 발산합니다 |
| 최적 수송 배정 | 토큰–전문가 배정을 균형 제약이 있는 수송 문제로 놓고 싱크혼 반복으로 풉니다 | 반복 계산의 비용과 근사 오차 |
| 소프트 MoE | 이산 선택을 버리고 전문가가 토큰들의 가중 평균(슬롯)을 처리합니다 | 자기회귀 생성의 인과성. 미래 토큰이 슬롯에 섞입니다 |

</div>

- 실습(17.3.5항): 온도를 5에서 0.2로 내리면 라우터 기울기의 표준편차가 55배가 됩니다. 고정 고온은 학습(조밀)과 평가(희소)의 간극 때문에 17.3배 나쁘게 수렴합니다(0.121 대 0.007). 고정 저온은 담금질과 동급이었습니다. Adam이 분산을 감당했습니다.

- 잡음 상위 $k$: 학습 중 로짓에 잡음을 더해 고착을 풉니다. 추론에서는 잡음을 빼므로 학습이 본 계와 추론이 쓰는 계가 달라집니다. 드롭아웃과 같은 구조인데 기대를 맞추는 보정이 없습니다.

---
layout: prism
heading: "실험: 온도와 기울기의 분산"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
z = np.array([1.2, 0.3, -0.5, 0.8]); f = np.array([2.0, -1.0, 0.5, 1.0]); n = 20000   # 예제 17.1.1의 로짓과 출력
def grad_z1(tau):                                                # 완화된 출력 y = sum_e s_e f_e 의 dy/dz_1
    g = -np.log(-np.log(rng.random((n, 4))))                     # 굼벨 잡음
    u = (z + g) / tau; s = np.exp(u - u.max(1, keepdims=True)); s /= s.sum(1, keepdims=True)
    y = s @ f; return s[:, 0] * (f[0] - y) / tau, s
print("온도    기울기의 평균   표준편차    가장 큰 게이트의 평균")
base = None
for tau in [5.0, 2.0, 1.0, 0.5, 0.2]:
    gr, s = grad_z1(tau); base = base or gr.std()
    print(f"{tau:4.1f}   {gr.mean():10.4f}   {gr.std():9.4f}  ({gr.std() / base:5.1f}배)   {s.max(1).mean():.3f}")
print("온도를 내리면 게이트가 원-핫에 가까워지고(희소 라우팅과 같아지고) 기울기의 분산이 커집니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 라우팅과 두 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (a) $E=4$, 로짓 $\mathbf{z}=(2.0,0.6,0.5,-1.0)$, 전문가 출력 $f=(1.0,-2.0,3.0,0.5)$입니다. $k=2$의 출력을 구하세요. 둘째 로짓이 0.4로 내려가 전문가 3이 대신 뽑히면 출력은 얼마입니까? $e^{2}\approx7.39$, $e^{0.6}\approx1.82$, $e^{0.5}\approx1.65$입니다.

- (b) 배정 비율이 $\rho=(0.70,0.20,0.06,0.04)$, 라우팅 확률의 평균이 $P=(0.60,0.25,0.10,0.05)$입니다. $\alpha=1$에서 식 (17.2)의 값을 구하고 최솟값과 비교하세요.

- (c&#41; 공유 부분이 2천만, 전문가 하나가 8백만 파라미터입니다. $E=8$, $k=2$에서 총 파라미터와 활성 파라미터를 구하세요.

- (d) 예제 17.2.1에서 $\eta=0.02$이면 불안정 방향의 고윳값은 얼마이고, 작은 비대칭이 $e$배가 되는 데 걸리는 시간은 얼마입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 라우팅과 두 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 전문가 1과 2가 뽑히고 $\tilde g=(7.39,1.82)/9.21\approx(0.80,0.20)$이라 $y\approx0.80-0.40=0.41$입니다. 전문가 3이 뽑히면 $\tilde g\approx(0.82,0.18)$이고 $y\approx0.82+0.55=1.37$입니다. 로짓 0.1의 차이로 출력이 뛰었습니다.

- (b) $4\times(0.42+0.05+0.006+0.002)=4\times0.478\approx1.91$입니다. 최솟값은 균등 배정의 1입니다.

- (c&#41; 총 $20+8\times8=84$백만, 활성 $20+2\times8=36$백만입니다. 메모리는 84, 토큰당 계산은 36의 몫입니다.

- (d) $\lambda=\sqrt{0.02/2}=0.1$이고 $e$배가 되는 시간은 $1/\lambda=10$입니다. $\eta$를 줄여도 0이 되지 않으므로 붕괴는 늦어질 뿐 사라지지 않습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 희소 전문가 혼합은 총 파라미터와 활성 파라미터를 분리합니다. 용량은 $E$의 몫, 비용은 $k$의 몫입니다.

- 선택과 학습이 서로를 강화하는 되먹임 때문에 균형은 불안정합니다. 균형 손실은 이산 배정을 표지로 쓰고 연속 확률로 기울기를 흘립니다.

- 균형 손실의 계수에는 양쪽 끝의 실패가 있습니다. 불균형이 곧 병리는 아닙니다.

- 선택되지 않은 전문가에게는 기울기가 가지 않습니다. 이산성과 미분의 화해에는 공짜가 없습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 D · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">토큰 낙오, 조기 종료, 처리량</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">용량 계수와 토큰 낙오</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">처리량의 괴리</span></p>
</div>
</div>

---
layout: prism
heading: 용량 계수와 토큰 낙오 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 가속기는 정해진 형상의 텐서를 요구합니다. 전문가마다 고정 버퍼를 잡습니다.

$$
C=\Big\lceil\phi\,\frac{kT}{E}\Big\rceil
$$

- $\phi$는 불균형을 얼마나 참을지의 손잡이입니다.

- 넘친 토큰: 낙오(층을 건너뛰어 $\mathbf{y}=\mathbf{x}$), 2순위 재라우팅, 확률적 우선순위. 손실 함수에 없는 결정이 모델의 함수를 바꿉니다.

- (예제 17.4.1) $T=1024$, $E=8$, $k=1$, $\phi=1.25$이면 $C=160$입니다. 예제의 배정에서 낙오 230토큰(22%), 낭비 486슬롯(38%)입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 74%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 용량 계수, 낙오, 낭비"
---

<CapacityPlay />

---
layout: prism
heading: 용량 계수와 토큰 낙오 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-fig-4-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 17.8: 낙오율과 버퍼 낭비율은 $\phi$에 대해 반대로 움직입니다. 시험 손실은 낙오가 사라지는 무릎 이후 평평합니다.

- 어떤 토큰이 낙오되는가는 그 토큰만의 함수가 아니라 배치 전체의 함수입니다. 버퍼는 배치 안의 경쟁으로 찹니다.

- 같은 토큰이 한 배치에서는 통과하고 다른 배치에서는 건너뜁니다. 같은 입력의 출력이 배치 구성에 따라 달라집니다.

- 배치 정규화(8.7.5항)에서 본 병리의 재등장입니다. 원인은 다릅니다. 그쪽은 통계의 공유, 이쪽은 고정 버퍼의 경쟁입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">용량 계수와 토큰 낙오</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">처리량의 괴리</span></p>
</div>
</div>

---
layout: prism
heading: 조기 종료 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 지금까지는 폭 방향의 선택(어느 파라미터를 쓸까)이었습니다. 이제 깊이 방향의 선택(층을 몇 개 지날까)입니다.

- 층 $l$이 정지 신호 $h_l=\sigma(\mathbf{w}_h^\top\mathbf{s}_l)\in(0,1)$을 함께 냅니다. $h_L=1$로 강제합니다.

- (정리 17.5.1) 층 $l$에서 처음 멈출 확률을 식 (17.3)으로 정의하면 $\{p_l\}$은 확률분포입니다.

$$
p_l=h_l\prod_{j<l}(1-h_j),\qquad\bar{\mathbf{y}}=\sum_lp_l\mathbf{y}_l,\qquad\mathbb{E}[C]=\sum_{l=1}^{L}l\,p_l=\sum_{l=1}^{L}T_l
$$

<div class="sub-item">

$T_l=\prod_{j<l}(1-h_j)$는 층 $l$까지 멈추지 않았을 확률입니다. 기댓값이 생존 확률의 합이라는 것이 식 (17.4)입니다.

</div>

- $\bar{\mathbf{y}}$와 $\mathbb{E}[C]$는 $h$의 매끄러운 함수입니다. 손실에 $\lambda\,\mathbb{E}[C]$를 더하면 계산량 자체가 학습 목표가 됩니다.

- 16.5.2항과 같은 대수입니다. $p_l$은 광자의 첫 충돌 위치 분포 $w_i=\alpha_i\prod_{j<i}(1-\alpha_j)$였고 $T_l$은 투과율이었습니다.

---
layout: prism
heading: 조기 종료 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (예제 17.5.1) $h=(0.3,0.5,0.8,1)$이면 $p=(0.3,0.35,0.28,0.07)$, $T=(1,0.7,0.35,0.07)$입니다. $\mathbb{E}[C]=2.12$층으로 4층 고정 대비 47% 절감입니다. 표준편차는 0.92층입니다.

- 실무에서 더 흔한 구현은 중간 층에 가벼운 예측 머리를 달고, 머리의 확신이 임계 $\tau$를 넘으면 거기서 답을 내는 것입니다.

<div class="sub-item">

확신을 정지 신호로 재활용하는 설계입니다. 확신이 정답률을 말해 준다는 전제, 곧 보정이 숨어 있습니다(50.6절).

</div>

- 쉬운 표본이 일찍 나가면 깊은 층에는 어려운 표본만 남습니다. 머리마다 보정을 그 머리에 도달한 표본 위에서 따로 재야 하고, 그 분포는 $\tau$에 따라 움직입니다.

- 자신 있게 틀리는 표본은 이 시스템에서 가장 빨리, 가장 싸게, 가장 조용히 틀립니다. 더 깊은 층에서 다시 볼 기회가 없습니다.

- 고정 깊이로 학습된 망의 중간 표현은 다음 층의 재료로 최적화된 것입니다(17.5.7항).

---
layout: prism
heading: "플레이그라운드: 정지 신호와 배치의 최댓값"
---

<HaltingPlay />

---
layout: prism
heading: 조기 종료 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 17.9: 난이도가 섞인 분류에서 임계 $\tau$를 훑어 (평균 층수, 정확도)의 파레토 곡선을 그렸습니다.

- 쉬운 표본은 일찍, 어려운 표본은 늦게 나갑니다. 적응은 실제로 일어납니다.

- 볼 것은 곡선의 왼쪽 끝이 얼마나 싼가보다 그 끝에서 누가 희생되는가입니다.

- 배치가 걸음을 맞추면 벽시계는 $\mathbb{E}[C]$가 아니라 $\mathbb{E}[\max_iC_i]$가 정합니다. 배치가 클수록 최댓값은 $L$에 붙습니다.

- "기대 계산량 47% 절감"은 하드웨어 문장이 아니라 통계 문장입니다.

</div>
</div>

---
layout: prism
heading: "실험: 평균 층수와 배치의 최댓값"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
h = np.array([0.3, 0.5, 0.8, 1.0]); L = len(h)                   # 예제 17.5.1의 정지 신호
T = np.concatenate([[1.0], np.cumprod(1 - h)[:-1]]); p = h * T   # 생존 확률, 정지 분포 (식 17.3)
EC = T.sum(); var = (np.arange(1, L + 1) ** 2 * p).sum() - EC ** 2
print("정지 분포 p =", np.round(p, 3), f"  기대 계산량 = {EC:.2f}층 (식 17.4)   표준편차 = {np.sqrt(var):.2f}")
C = rng.choice(np.arange(1, L + 1), size=(200000, 64), p=p)      # 표본마다 멈추는 층
F = np.cumsum(p)
for B in [1, 4, 16, 64]:
    sim = C[:, :B].max(1).mean(); exact = L - (F[:-1] ** B).sum()
    print(f"배치 {B:2d}: 가장 늦게 멈추는 표본의 층수 = {sim:.3f} (식 {exact:.3f})   고정 깊이 대비 절감 {100 * (1 - sim / L):4.1f}%")
print("배치가 걸음을 맞추면 벽시계는 평균이 아니라 최댓값이 정합니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">용량 계수와 토큰 낙오</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">처리량의 괴리</span></p>
</div>
</div>

---
layout: prism
heading: 처리량의 괴리 (1/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 통신: 전문가를 장치에 흩어 놓으면 라우팅은 네트워크 이벤트가 됩니다. 층마다 디스패치와 컴바인, 두 번의 all-to-all이 있습니다(그림 17.10).

$$
\text{바이트}\approx4Bkd\,\frac{D-1}{D}
$$

<div class="sub-item">

전문가 연산은 $4Bkdd_{\mathrm{ff}}$ FLOPs이므로 연산 대 통신의 비는 약 $d_{\mathrm{ff}}$ FLOPs/바이트입니다.

</div>

- 메모리 대역폭: 전문가 하나의 가중치를 읽어 토큰 $n_e$개를 처리하면 연산 강도는 약 $2n_e$ FLOPs/원소입니다. 희소 라우팅은 $n_e\approx Bk/E$로 만듭니다.

- 추론: 자기회귀 생성은 한 걸음에 시퀀스당 토큰 하나입니다. $B\ll E$이면 활성 전문가 대부분이 토큰 한두 개를 위해 가중치 전체를 읽습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 처리량의 괴리 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch17-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 17.11: 토큰 배치를 고정하고 전문가 수 $E$를 1에서 1024까지 늘렸습니다. $k=1$이라 FLOPs는 상수입니다.

- 실측 벽시계는 5배 안팎의 폭을 비단조로 오갑니다. $E=1024$에서 유효 속도가 5분의 1로 무너지고, $E=1$도 가장 빠르지 않습니다.

- 유효 속도 대 전문가당 일감은 역U자입니다. 왼쪽 벽은 연산 강도, 오른쪽 벽은 캐시 초과입니다. 어느 쪽도 FLOPs 장부에 없습니다.

- (비고 17.6.1) 이론 복잡도는 속도의 대리 지표입니다. "희소하니까 빠르다"는 조건부 참입니다.

</div>
</div>

---
layout: prism
heading: "연습: 낙오, 정지, 병목"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (a) $T=1024$, $E=8$, $k=2$, $\phi=1.25$이고 배정이 $(520,430,300,250,200,160,120,68)$입니다. 용량, 낙오율, 버퍼 낭비율을 구하세요. 총 배정은 $2T$입니다.

- (b) $L=5$층의 정지 신호가 $h=(0.2,0.3,0.4,0.5,1)$입니다. 생존 확률 $T_l$과 기대 계산량을 구하세요.

- (c&#41; $d_{\mathrm{ff}}=4096$인 층의 연산 대 통신의 비는 약 4096 FLOPs/바이트입니다. 장치의 연산 성능이 $2\times10^{14}$ FLOPs/초, all-to-all 대역폭이 $5\times10^{10}$바이트/초이면 어느 쪽이 병목입니까?

- (d) 토큰 4096개를 $k=1$로 전문가 64개에 고르게 나누면 전문가당 토큰은 몇 개이고, 연산 강도는 조밀 FFN의 몇 분의 1입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 낙오, 정지, 병목"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $C=\lceil1.25\times2048/8\rceil=320$입니다. 낙오는 $200+110=310$으로 15%, 낭비는 $20+70+120+160+200+252=822$슬롯으로 버퍼 2560의 32%입니다.

- (b) $T=(1,0.8,0.56,0.336,0.168)$이고 $\mathbb{E}[C]=\sum_lT_l\approx2.86$층입니다. 5층 고정 대비 43% 절감입니다.

- (c&#41; 하드웨어의 균형점은 $2\times10^{14}/5\times10^{10}=4000$ FLOPs/바이트입니다. 층의 비 4096과 거의 같아 연산과 통신이 비슷한 시간을 씁니다(예제 17.6.1에서 0.69 ms와 0.59 ms). $d_{\mathrm{ff}}$가 작으면 통신이 병목입니다.

- (d) 전문가당 64개입니다. 강도는 $n_e$에 비례하므로 조밀 FFN(4096개가 가중치를 공유)의 64분의 1입니다. FLOPs는 같습니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 고정 버퍼 $C=\lceil\phi kT/E\rceil$ 때문에 낙오와 낭비가 생깁니다. 낙오는 배치 전체의 함수라 같은 입력의 출력이 배치에 따라 달라집니다.

- 정지 분포 $p_l=h_l\prod_{j<l}(1-h_j)$로 기대 출력과 기대 계산량이 미분 가능해집니다. 부피 렌더링과 같은 대수입니다.

- 확신으로 멈추는 조기 종료는 보정을 전제합니다. 자신 있게 틀리는 표본이 가장 먼저 나갑니다.

- FLOPs가 줄어도 통신, 메모리 대역폭, 배치의 최댓값이 벽시계를 정합니다.

- 강의 뒤 읽기: 17.1–17.6절.

- 다음 주: 군과 작용, 불변과 등변, 집합 위의 망, 군 평균(18.1–18.4절), 표현론의 최소 지식, 스티어러블 CNN, 연속군의 근사, 통합 관점(18.5–18.8절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
