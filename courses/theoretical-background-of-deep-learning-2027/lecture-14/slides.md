---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 14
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">14주차: 게으른 학습과 특징 학습</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">암묵적 정칙화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span class="text-gray-900 dark:text-gray-100">게으른 학습과 특징 학습</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">신경 접선 커널 (35.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">선형화 근사와 무한 폭 극한 (35.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스펙트럼 편향 (35.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">게으름의 진단 (35.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최대 갱신 파라미터화 (35.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">커널이 못 하고 특징 학습이 하는 일 (35.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 지난주(34.1절): 선형 모델에서 경사하강은 초기점에서 가장 가까운 보간 해에 섰습니다. 오늘은 신경망이 그 선형 모델처럼 행동하는 조건을 묻습니다.

- 12주차(33.5절): 최소 노름 보간자의 위험은 특징 공분산의 스펙트럼이 정했습니다. 그 특징은 고정되어 있었습니다.

- 4주차(8장): 초기화 분산을 $1/\text{fan-in}$으로 잡아 순전파의 크기를 맞췄습니다. 오늘은 갱신의 크기까지 맞춥니다.

- 9주차(19장): 좋은 표현을 배우는 것이 목표였습니다. 오늘의 한쪽 극한에서는 표현이 전혀 움직이지 않습니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 파라미터가 아니라 함수가 움직이는 방정식을 쓰면 무엇이 나옵니까?

- 폭을 무한히 키우면 학습이 커널 회귀가 된다는 말은 어떤 조건에서 참입니까?

- 낮은 주파수를 먼저 배운다는 관찰은 어디에서 나옵니까?

- 이 학습이 얼마나 게으른지를 어떻게 잽니까?

- 작은 모델에서 고른 학습률을 큰 모델에 그대로 쓸 수 있습니까?

- 특징이 움직여야만 풀리는 과제가 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">신경 접선 커널</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형화 근사와 무한 폭 극한</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스펙트럼 편향</span></p>
</div>
</div>

---
layout: prism
heading: 신경 접선 커널 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

- (정의 35.1.1) [신경 접선 커널(neural tangent kernel)]{.hl}. 식 (35.1):

$$
\hat K_\theta(x,x')=\langle\nabla_\theta f_\theta(x),\ \nabla_\theta f_\theta(x')\rangle
$$

- (정리 35.1.1) 제곱 손실의 기울기 흐름 아래에서 학습점의 잔차 $r_t=f_{\theta_t}(X)-y$는 식 (35.3):

$$
\dot r_t=-\hat K_{\theta_t}(X,X)\,r_t
$$

- 연쇄 법칙 한 번입니다. $\dot f=\nabla_\theta f^\top\dot\theta$이고 $\dot\theta=-\sum_i\nabla_\theta f(x_i)\,r_i$입니다.

- (명제 35.1.2) 커널이 학습 내내 $K$로 고정이면 $r_t=e^{-K(X,X)t}r_0$이고 식 (35.4):

$$
f_{\theta_t}(x)=f_{\theta_0}(x)-K(x,X)K(X,X)^{-1}\big(I-e^{-K(X,X)t}\big)r_0
$$

- $t\to\infty$에서 잔차 $r_0$에 대한 커널 회귀입니다. 지난주의 "초기점에서 가장 가까운 해"가 함수 공간에서 다시 나옵니다.

---
layout: prism
heading: 신경 접선 커널 (2/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 35.1.3) NTK 파라미터화에서 폭 $m\to\infty$이면 초기 커널이 결정론적 극한 $K$로 수렴하고, 유한 시간의 학습 동안 커널이 움직이지 않습니다. 둘 다 $O(m^{-1/2})$.

- 2층 ReLU 망의 극한은 코사인 $u$의 닫힌 식입니다. 식 (35.5):

$$
K(u)=\tfrac12\big[\kappa_1(u)+u\,\kappa_0(u)\big],\quad\kappa_0(u)=\tfrac{\pi-\arccos u}{\pi}
$$

- 실습(35.1.4항): 식과의 최대 차이가 폭 16에서 0.396, 폭 2048에서 0.035. 학습 중 변화는 0.307에서 0.0067. 어느 폭에서도 0은 아닙니다.

- "그 커널"은 없습니다. 구조, 파라미터화, 초기화, 폭마다 다른 커널입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch35-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 폭을 키우면 커널이 정해진다"
---

<NtkWidthPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경 접선 커널</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">선형화 근사와 무한 폭 극한</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스펙트럼 편향</span></p>
</div>
</div>

---
layout: prism
heading: 선형화 근사와 무한 폭 극한 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 35.2.1) [선형화된 모델]{.hl}. $\theta$에 대해 선형이므로 그 학습은 정확히 커널 회귀입니다. 식 (35.6):

$$
f^{\mathrm{lin}}_\theta(x)=f_{\theta_0}(x)+\langle\nabla_\theta f_{\theta_0}(x),\ \theta-\theta_0\rangle
$$

- (정리 35.2.1) NTK 파라미터화에서 유한 시간 동안 식 (35.7):

$$
\sup_{t\leq T}\sup_x\big\lvert f_{\theta_t}(x)-f^{\mathrm{lin}}_{\theta_t}(x)\big\rvert=O\big(m^{-1/2}\big),\qquad\frac{\lVert\theta_t-\theta_0\rVert}{\lVert\theta_0\rVert}=O\big(m^{-1/2}\big)
$$

- 두 극한은 다른 대상입니다. 초기화 극한은 무작위 함수의 가우시안 과정이고, 학습 극한은 결정론적인 접선 커널입니다.

- $\lVert f-f^{\mathrm{lin}}\rVert\to0$은 좋은 소식이 아닙니다. 그 격차가 특징 학습입니다. 격차가 사라진 극한은 표현을 배우지 않는 극한입니다.

---
layout: prism
heading: 선형화 근사와 무한 폭 극한 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch35-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 100%; font-size: 0.76em;">

| 초기화 분산 | 입력층 | 은닉층 | 출력층 |
|---|---|---|---|
| 표준 (SP) | $1/d$ | $1/m$ | $1/m$ |
| NTK | $1$ | $1$ | $1$ |
| $\mu$P | $1/d$ | $1/m$ | $1/m^2$ |

</div>

- (표 35.1) 같은 함수족인데 무한 폭 극한이 다릅니다. 극한은 망이 아니라 파라미터화의 성질입니다.

- 실습(35.2.5항): 이동량의 기울기 $-0.50$, 선형화 오차 $-0.62$.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경 접선 커널</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형화 근사와 무한 폭 극한</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">스펙트럼 편향</span></p>
</div>
</div>

---
layout: prism
heading: 스펙트럼 편향 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (명제 35.3.1) $K(X,X)=\sum_k\lambda_k\phi_k\phi_k^\top$로 고유분해하고 잔차를 $r_t=\sum_kr_{t,k}\phi_k$로 전개하면 식 (35.8):

$$
r_{t,k}=r_{0,k}\,e^{-\lambda_kt}
$$

- 이산 갱신에서는 $r_{t,k}=(1-\eta\lambda_k)^tr_{0,k}$입니다. 큰 고윳값의 성분이 먼저 사라집니다.

- 조기 종료를 하면 작은 고윳값 방향의 잔차가 남습니다. 6주차의 조기 종료와 능형의 대응이 함수 공간에서 다시 나옵니다.

- [스펙트럼 편향(spectral bias)]{.hl}: 신경망은 낮은 주파수를 먼저 배웁니다. 구 위의 균등 데이터에서 ReLU 접선 커널의 고윳값이 차수에 대해 다항적으로 감쇠하기 때문입니다.

- (정의 35.3.1) 고유함수는 입력 분포 $\rho$에 대한 적분작용소의 것입니다. 같은 커널이라도 데이터 분포가 다르면 고유함수와 고윳값이 다릅니다.

---
layout: prism
heading: 스펙트럼 편향 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch35-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(35.3.5항): 원 위에서 2층 ReLU 커널의 $k=3,5,7,9$ 고윳값은 수치 오차 안에서 0입니다. 그 주파수는 이 커널로 배울 수 없습니다.

- 주파수 1, 2, 4, 6, 8의 감쇠율이 0.0257에서 0.000057까지 450배에 걸쳐 퍼지고 $\eta\lambda_k$와 맞습니다.

- 점을 한쪽에 몰면 같은 주파수의 감쇠율이 0.64–0.90배로 바뀝니다. "낮은 주파수 먼저"는 커널과 분포가 함께 만듭니다.

- 학습률을 0.02에서 1.5로 키우면 측정/이론의 흩어짐이 1.63배에서 4.55배로. 순서 예측은 게으른 영역에서만 유효합니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 성분마다 다른 속도"
---

<SpectralBiasPlay />

---
layout: prism
heading: "실험: 커널의 수렴과 고윳값"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); dd, n = 8, 48
X = rng.normal(size=(n, dd)); X /= np.linalg.norm(X, axis=1, keepdims=True); U = np.clip(X @ X.T, -1, 1)
k0 = (np.pi - np.arccos(U)) / np.pi; k1 = (U * (np.pi - np.arccos(U)) + np.sqrt(1 - U ** 2)) / np.pi
Kinf = 0.5 * (k1 + U * k0)                                # 식 (35.5), 입력의 노름은 1
def ntk(W, a):                                            # f = a^T relu(W x) / sqrt(m) 의 경험적 접선 커널
    pre = X @ W.T; act = np.maximum(pre, 0); der = (pre > 0) * a
    return (act @ act.T + (der @ der.T) * U) / len(a)
print("폭     식과의 최대 차이   학습 300걸음 뒤 커널의 상대 변화")
y = np.sin(3 * X[:, 0]); ws, e1, e2 = [16, 64, 256, 1024], [], []
for m in ws:
    W = rng.normal(size=(m, dd)); a = rng.normal(size=m); K0 = ntk(W, a); e1.append(np.abs(K0 - Kinf).max())
    for _ in range(300):
        pre = X @ W.T; act = np.maximum(pre, 0); r = act @ a / np.sqrt(m) - y
        ga = act.T @ r / np.sqrt(m); gW = ((r[:, None] * (pre > 0)) * a).T @ X / np.sqrt(m)
        a -= ga / n; W -= gW / n
    e2.append(np.linalg.norm(ntk(W, a) - K0) / np.linalg.norm(K0))
    print(f"{m:5d}   {e1[-1]:8.4f}          {e2[-1]:8.5f}")
s1, s2 = np.polyfit(np.log(ws), np.log(e1), 1)[0], np.polyfit(np.log(ws), np.log(e2), 1)[0]
print(f"로그-로그 기울기: 초기 커널 {s1:.2f}, 학습 중 변화 {s2:.2f}  (이론의 상한은 -0.5)")
N = 256; th = 2 * np.pi * np.arange(N) / N; u = np.cos(th)
ac = np.pi - np.arccos(u); row = 0.5 * ((u * ac + np.sqrt(np.maximum(1 - u ** 2, 0))) / np.pi + u * ac / np.pi)
lam = np.fft.fft(row).real / N                           # 원 위에서는 커널 행렬이 순환 행렬이다
print("\n원 위의 고윳값 (주파수 k):")
print("  " + "  ".join(f"k={k}: {lam[k]:.5f}" for k in range(0, 5)))
print("  " + "  ".join(f"k={k}: {lam[k]:.5f}" for k in range(5, 10)))
print(f"  k = 1 과 k = 8 의 비: {lam[1] / lam[8]:.0f}배.  걸음 수의 비가 그만큼입니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 커널과 감쇠"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 식 (35.5)에서 $K(1)$, $K(0)$, $K(-1)$을 구하세요. $\kappa_1(u)=\frac{u(\pi-\arccos u)+\sqrt{1-u^2}}{\pi}$입니다.

- (b) NTK 파라미터화에서 폭을 100에서 10000으로 키우면 파라미터의 상대 이동량과 선형화 오차는 몇 배가 됩니까?

- (c&#41; 책의 측정에서 주파수 1의 감쇠율은 0.0257, 주파수 8은 0.000057입니다. 잔차가 절반이 되는 걸음 수를 각각 구하세요. $\ln2\approx0.693$입니다.

- (d) 고윳값이 $1$, $0.1$, $0.001$인 세 성분을 $t=50$에서 멈추면 각 성분의 잔차는 처음의 몇 배입니까? $e^{-5}\approx0.0067$, $e^{-0.05}\approx0.95$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 커널과 감쇠"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $K(1)=\frac12[1+1]=1$. $K(0)=\frac12[\frac1\pi+0]\approx0.159$. $K(-1)=\frac12[0+0]=0$입니다.

- (b) 둘 다 $m^{-1/2}$이므로 10분의 1입니다. 폭 100배에 한 자릿수입니다. 느린 수렴입니다.

- (c&#41; $0.693/0.0257\approx27$걸음과 $0.693/0.000057\approx12000$걸음입니다. 450배입니다.

- (d) $e^{-50}\approx0$, $0.0067$, $0.95$입니다. 셋째 성분은 거의 배우지 못했습니다. 조기 종료는 작은 고윳값의 성분을 잘라내는 필터입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 함수 공간에서 기울기 흐름은 접선 커널이 이끄는 선형 방정식입니다. 커널이 고정이면 학습 전체가 닫힌 식으로 쓰입니다.

- 무한 폭에서 커널이 결정론적이고 고정이 되는 것은 NTK 파라미터화의 성질입니다. 수렴은 $m^{-1/2}$로 느립니다.

- 선형화가 잘 맞는다는 것은 그 설정에서 표현을 배우지 않았다는 뜻이기도 합니다.

- 큰 고윳값의 성분이 먼저 학습됩니다. 그 순서는 커널과 데이터 분포가 함께 정하고, 게으른 영역에서만 정량적으로 맞습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">14주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">얼마나 게으른가, 폭에 대한 이전, 그리고 특징이 움직여야 풀리는 과제</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">게으름의 진단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대 갱신 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">커널이 못 하고 특징 학습이 하는 일</span></p>
</div>
</div>

---
layout: prism
heading: 게으름의 진단 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 35.4.1) 두 지표를 함께 봅니다. 식 (35.9):

$$
\delta_\theta=\frac{\lVert\theta_T-\theta_0\rVert}{\lVert\theta_0\rVert},\qquad\delta_K=\frac{\lVert\hat K_T-\hat K_0\rVert_F}{\lVert\hat K_0\rVert_F}
$$

- 중심화된 모델 $f_\alpha(x)=\alpha\,(f_\theta(x)-f_{\theta_0}(x))$를 학습률 $\eta/\alpha^2$로 학습합니다. 식 (35.10).

- (명제 35.4.1) 학습 전체의 이동량은 식 (35.11):

$$
\lVert\theta_T-\theta_0\rVert=O\Big(\frac{\lVert r_0\rVert}{\alpha\,\lVert\nabla_\theta f_{\theta_0}\rVert}\Big)
$$

- [게으른 학습(lazy training)]{.hl}을 만드는 손잡이는 넷입니다. 폭을 키운다, 출력 스케일 $\alpha$를 키운다, 학습률을 줄인다, 파라미터화를 바꾼다. 결국 같은 양, 손실을 내리는 데 필요한 상대 이동량을 조절합니다.

---
layout: prism
heading: 게으름의 진단 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch35-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(35.4.5항): 30개 설정에서 커널 변화의 기울기가 폭에 대해 $-0.75$, 학습률에 대해 $+0.18$.

- 이동량이 같은데 커널 변화가 2.8배 다른 짝이 있습니다. 두 지표는 서로를 대신하지 못합니다.

- 커널은 학습시키는 파라미터에 대해 정의됩니다. 마지막 층만 학습하는 선형 프로빙은 정의상 커널 회귀입니다.

- 지표는 어느 이론이 적용되는지를 말합니다. 좋고 나쁨은 말하지 않습니다. 커널 변화와 시험 손실의 켄달 $\tau$가 $+0.297$이었습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 출력 스케일이 영역을 가른다"
---

<LazyScalePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">게으름의 진단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최대 갱신 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">커널이 못 하고 특징 학습이 하는 일</span></p>
</div>
</div>

---
layout: prism
heading: 최대 갱신 파라미터화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 설계 목표: 폭을 키울 때 셋이 모두 $\Theta(1)$. 초기화에서 각 층의 전활성, 한 걸음의 갱신이 만드는 전활성의 변화, 갱신 뒤의 출력.

- (정의 35.5.1) 셋을 모두 만족하는 초기화 분산과 학습률의 조합이 [최대 갱신 파라미터화($\mu$P)]{.hl}입니다.

- 표준 파라미터화에서 어긋나는 곳은 출력층입니다. $f=a^\top h$, $\Delta a=-\eta rh$이므로 식 (35.12):

$$
\Delta f=\Delta a^\top h=-\eta\,r\,\lVert h\rVert^2=-\eta\,r\,\Theta(m)
$$

- 한 걸음의 출력 변화가 폭에 비례합니다. 안정한 학습률이 $\Theta(1/m)$로 줄어듭니다. 작은 모델에서 고른 학습률을 큰 모델에 쓰면 발산합니다.

- $\mu$P는 출력층의 초기화 분산을 $1/m^2$, 학습률을 $m_0/m$으로 두어 이 인자를 상쇄합니다.

---
layout: prism
heading: 최대 갱신 파라미터화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch35-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 이전 절차: 폭 $m_0$에서 격자를 훑고, 고른 설정으로 폭 $m^\ast$에서 한 번 학습합니다. 비용이 $\lvert\mathcal{H}\rvert m^\ast$에서 $\lvert\mathcal{H}\rvert m_0+m^\ast$로.

- 실습(35.5.5항): 폭 48에서 768까지 최적 학습률의 기울기가 표준 $-0.90$, $\mu$P $-0.50$. 표준은 폭 192부터 발산하고 $\mu$P는 최적의 1.0–2.3배 안에 머뭅니다.

- 출력층 학습률 규칙 하나만 빼면 기울기가 $-1.60$입니다. 묶음이라서 하나를 빠뜨리면 통째로 사라집니다.

- 보장하는 것은 폭에 대한 이전입니다. 깊이, 데이터양, 배치 크기는 별개의 문제입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">게으름의 진단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대 갱신 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">커널이 못 하고 특징 학습이 하는 일</span></p>
</div>
</div>

---
layout: prism
heading: 커널이 못 하고 특징 학습이 하는 일 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 단일 인덱스 목표 $y=g(\langle u,x\rangle)$, $x$는 $d$차원 등방 가우시안. $g$의 에르미트 전개에서 처음으로 0이 아닌 차수가 [정보 지수(information exponent)]{.hl} $k$입니다.

- (정리 35.6.1, 요지) 회전 불변 커널의 어떤 방법도 오차를 상수 이하로 만들려면 $n=\Omega(d^k)$개가 필요합니다. 기울기 하강으로 학습된 2층 망은 $k\geq2$에서 $n=\tilde O(d^{k-1})$입니다.

- (명제 35.6.2) 온라인 SGD가 참 방향과 정렬하는 데 필요한 표본 수는 $k=1$에서 $\Theta(d)$, $k=2$에서 $\Theta(d\log d)$, $k\geq3$에서 $\Theta(d^{k-1})$.

- 이유는 기하입니다. 무작위 방향과 참 방향의 내적이 $\Theta(d^{-1/2})$이고 기울기 신호가 그 $k-1$제곱에 비례합니다.

- 방향을 찾는 국면이 함수를 맞추는 국면보다 앞섭니다. 여러 방향이 있으면 계단식으로 배웁니다.

---
layout: prism
heading: 커널이 못 하고 특징 학습이 하는 일 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch35-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(35.6.5항): $k=2$, $n=10d$에서 $d$를 8에서 64로 키우면 커널 회귀의 상대 오차가 0.452에서 0.937로, 학습된 망은 0.470에서 0.276으로.

- 첫 층과 참 방향의 정렬도가 무작위 기준의 1.08배에서 1.98배로. 커널 회귀에서는 정의상 일어나지 않습니다.

- $\alpha$를 1에서 64로 키우면 커널 변화가 0.14에서 0.0004로 줄고 정렬이 사라집니다. 전이는 매끄럽습니다.

- "설명하지 못한다"와 "쓸모없다"는 다릅니다. 접선 커널 회귀는 계산 가능한 기준선입니다.

</div>
</div>

---
layout: prism
heading: "실험: 한 걸음의 출력 변화와 출력 스케일"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); dd = 16; x = rng.normal(size=dd)
print("한 걸음(학습률 0.1, 목표 1) 뒤 출력의 변화.  폭 / 표준 파라미터화 / muP (기준 폭 64)")
for m in [64, 256, 1024, 4096]:
    out = np.zeros(2)
    for rep in range(20):
        for j, kind in enumerate(["sp", "mup"]):
            W = rng.normal(size=(m, dd)) / np.sqrt(dd); va = 1 / m if kind == "sp" else 1 / m ** 2
            a = rng.normal(size=m) * np.sqrt(va); la, lw = (1.0, 1.0) if kind == "sp" else (64 / m, m / 64)
            h = np.maximum(W @ x, 0); f0 = a @ h; r = f0 - 1.0
            a2 = a - 0.1 * la * r * h; W2 = W - 0.1 * lw * r * np.outer(a * (W @ x > 0), x)
            out[j] += abs(a2 @ np.maximum(W2 @ x, 0) - f0) / 20
    print(f"{m:5d}   {out[0]:10.3f}        {out[1]:10.3f}")
print("\n출력 스케일 alpha (폭 64, 중심화된 모델, 학습률 1 / alpha^2, 400걸음)")
n, m = 12, 64; X = rng.normal(size=(n, 2)); X /= np.hypot(*X.T)[:, None]; y = np.sign(X[:, 0] * X[:, 1])
def kern(W, a):
    pre = X @ W.T; der = (pre > 0) * a; act = np.maximum(pre, 0)
    return (act @ act.T + (der @ der.T) * (X @ X.T)) / m
for al in [1, 4, 16, 64]:
    g = np.random.default_rng(1); W0 = g.normal(size=(m, 2)); a0 = g.normal(size=m); W, a = W0.copy(), a0.copy()
    f_init = np.maximum(X @ W0.T, 0) @ a0 / np.sqrt(m)
    for _ in range(400):
        pre = X @ W.T; act = np.maximum(pre, 0); r = al * (act @ a / np.sqrt(m) - f_init) - y
        ga = al * act.T @ r / np.sqrt(m); gW = al * ((r[:, None] * (pre > 0)) * a).T @ X / np.sqrt(m)
        a -= ga / (n * al ** 2); W -= gW / (n * al ** 2)
    dth = np.sqrt(((W - W0) ** 2).sum() + ((a - a0) ** 2).sum()) / np.sqrt((W0 ** 2).sum() + (a0 ** 2).sum())
    dK = np.linalg.norm(kern(W, a) - kern(W0, a0)) / np.linalg.norm(kern(W0, a0))
    print(f"  alpha = {al:2d}: 학습 손실 {np.mean(r ** 2) / 2:.4f}   상대 이동량 {dth:.4f}   커널 변화 {dK:.4f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 이전과 분리"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 식 (35.11)에서 $\alpha$를 1에서 64로 키우면 이동량은 몇 배가 됩니까? 책의 측정에서 커널 변화는 0.14에서 0.0004로 줄었습니다. 몇 배입니까?

- (b) 표준 파라미터화에서 폭을 48에서 768로 키웁니다. 식 (35.12)가 예측하는 안정 학습률의 변화는 몇 배입니까? 책의 실측 기울기 $-0.90$으로는 몇 배입니까? $16^{0.9}\approx12$입니다.

- (c&#41; 하이퍼파라미터 조합 50개를 폭 4096에서 고르려 합니다. 학습 비용이 폭에 비례한다면, 폭 64에서 고르고 한 번 옮기는 것은 몇 배 쌉니까?

- (d) 정보 지수 $k=3$, 차원 $d=100$입니다. 커널 방법과 학습된 2층 망에 필요한 표본 수의 규모를 비교하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 이전과 분리"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 이동량은 64분의 1입니다. 커널 변화는 350분의 1로 더 빨리 줄었습니다. 커널의 변화는 이동량과 헤시안의 곱에 비례합니다.

- (b) 예측은 16분의 1, 실측의 기울기로는 12분의 1입니다. 어느 쪽이든 작은 폭의 학습률을 그대로 쓸 수 없습니다.

- (c&#41; $50\times4096=204800$과 $50\times64+4096=7296$입니다. 약 28배입니다.

- (d) 커널은 $d^3=10^6$, 망은 $d^2=10^4$ 규모입니다. 차원의 한 거듭제곱만큼, 여기서는 100배입니다. 절대적 무능이 아니라 필요한 양의 차이입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- "게으른가"가 아니라 "얼마나 게으른가"를 묻고, 상대 이동량과 커널 변화 두 수로 답합니다. 어느 파라미터에 대한 커널인지 함께 적습니다.

- 표준 파라미터화에서는 한 걸음의 출력 변화가 폭에 비례합니다. $\mu$P는 그것을 상쇄해 폭에 대한 학습률의 이전을 줍니다.

- 정보 지수가 2 이상인 단일 인덱스 목표에서 커널 방법과 학습된 망의 표본 복잡도가 차원의 한 거듭제곱만큼 갈립니다.

- 특징 학습의 이득을 주장할 때는 같은 구조의 접선 커널 회귀를 기준선으로 함께 보고합니다.

- 다음 주: 자유 에너지와 확률 과정(40장, 45장), 그리고 불확실성의 정량화(50장).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
