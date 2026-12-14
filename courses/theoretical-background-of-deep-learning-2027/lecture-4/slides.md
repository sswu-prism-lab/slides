---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 4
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">4주차: 자동미분과 초기화</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span class="text-gray-900 dark:text-gray-100">자동미분과 초기화</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">역모드가 싼 이유 (5.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">벡터–야코비안 곱 (5.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">헤시안–벡터 곱 (5.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">활성의 이득과 He 상수 (6.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">층별 분산 재귀 (7.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">Xavier와 He 초기화 (7.2절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 지난주(3.1절): 경사하강은 기울기 $\nabla f(\theta)$를 싸게 얻을 수 있다는 전제 위에 서 있었습니다. 이번 주 A회차가 그 전제를 다룹니다.

- 지난주(3.6절): 학습 초반에 곡률이 크고 스텝이 불안정했습니다. 그 초기 상태를 정하는 것이 초기화이고, B회차의 주제입니다.

- 지난주(4.4절): 헤시안의 최대 고윳값이 $2/\eta$ 근처에서 맴돌았습니다. 행렬을 만들지 않고 그 고윳값을 재는 방법이 A회차의 끝에 나옵니다.

<div class="sub-item">

이번 주부터 2막 "신호는 어떻게 흐르는가"입니다. 뒤로 흐르는 신호(기울기)의 계산법에서 시작해, 앞뒤로 흐르는 신호의 크기를 층마다 보존하는 조건으로 갑니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 파라미터가 $10^9$개일 때 기울기 하나를 얻는 비용이 왜 순전파 몇 번어치뿐입니까?

- 역전파에서 각 층이 실제로 계산하는 것은 무엇입니까?

- 헤시안을 만들지 않고 헤시안의 고윳값을 어떻게 잽니까?

- He 초기화의 상수 2는 어디서 옵니까?

- 전방 신호와 역방 기울기를 동시에 보존하는 초기화가 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">역모드가 싼 이유</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">벡터–야코비안 곱</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">헤시안–벡터 곱</span></p>
</div>
</div>

---
layout: prism
heading: 역모드가 싼 이유 (1/3)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 합성 함수 $f=f_K\circ\cdots\circ f_1:\mathbb{R}^n\to\mathbb{R}^m$의 야코비안은 연쇄법칙으로 행렬 곱입니다. 식 (5.3):

$$
J=J_KJ_{K-1}\cdots J_1
$$

- [전방 모드(forward mode)]{.hl}: 시드 $s\in\mathbb{R}^n$을 오른쪽에 붙여 $J_1s$, $J_2(J_1s)$, … 순으로 밉니다. 한 번의 스윕이 야코비안–벡터 곱 $Js$, 곧 $J$의 한 방향 성분을 줍니다.

- [역방향 모드(reverse mode)]{.hl}: 벡터 $\delta\in\mathbb{R}^m$을 왼쪽에 붙여 $\delta^\top J_K$, … 순으로 당깁니다. 한 번의 스윕이 $J^\top\delta$를 줍니다.

- 어느 쪽이든 $J$ 전체를 만들지 않습니다. 중간 결과가 행렬이 아니라 벡터로 유지됩니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch05-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 96%;" />

</div>
</div>

---
layout: prism
heading: 역모드가 싼 이유 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.7rem; }
</style>

- (정리 5.2.1) $f$의 평가 비용이 $C$이면 스윕 한 번은 어느 모드든 $O(C)$이고, 야코비안 전체는 전방 $n$회, 역방 $m$회입니다.

<div style="margin: 0.3rem auto 0 auto; width: 74%; font-size: 0.86em;">

| | 전방 모드 | 역방향 모드 |
|---|---|---|
| 한 스윕이 주는 것 | $Js$ (열 방향) | $J^\top\delta$ (행 방향) |
| 야코비안 전체 | $n$회 스윕 | $m$회 스윕 |
| 메모리 | 그래프의 폭 규모 | 순전파의 중간값 전부 |

</div>

- 딥러닝에서는 $n$이 파라미터 수, $m=1$(손실)입니다. 전방 모드로는 순전파 $10^6$번 이상, 역방 모드로는 한 번입니다.

- (명제 5.2.2, 값싼 기울기 원리) 스칼라 출력의 기울기 전체는 $cC$, $c\leq4$ 수준입니다. 입력 차원과 무관합니다.

- 대가는 메모리입니다. 역스윕이 끝날 때까지 $L$층어치의 활성을 붙잡고 있어야 합니다. 학습 중 메모리의 지배 항은 대개 이 활성 저장입니다.

---
layout: prism
heading: 역모드가 싼 이유 (3/3)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch05-fig-2-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 5.5): 역방 스윕 1회의 시간은 입력 차원 $n$과 거의 무관하고, 전방 $n$회와 유한차분 $n+1$회는 $n$에 선형으로 자랍니다.

- 역방 스윕 하나의 비용은 평가의 서너 배 안쪽입니다. 명제 5.2.2의 상수 $c$의 실측입니다.

- 출력 차원 $m$을 키우면 이점이 $m$배로 희석되고, $m>n$부터는 전방이 이깁니다.

- "역전파가 싸다"는 $m=1$이라는 특수 사정에 대한 진술입니다. 야코비안 전체가 필요하면 어느 모드든 $\min(n,m)$회 스윕입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 어느 모드가 싼가"
---

<ModeCostPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역모드가 싼 이유</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">벡터–야코비안 곱</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">헤시안–벡터 곱</span></p>
</div>
</div>

---
layout: prism
heading: 벡터–야코비안 곱 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정의 5.3.1) 점 $x$에서 $f:\mathbb{R}^n\to\mathbb{R}^m$의 두 곱:

$$
\mathrm{JVP}_f(x)[s]=J_f(x)\,s\quad(s\in\mathbb{R}^n),\qquad \mathrm{VJP}_f(x)[\delta]=J_f(x)^\top\delta\quad(\delta\in\mathbb{R}^m)
$$

- [VJP]{.hl}는 출력 쪽 어드조인트 $\delta=\partial L/\partial(\text{출력})$을 입력 쪽 어드조인트로 되돌리는 사상입니다.

- 층 $h=f(x;W)$에서 역전파가 하는 일의 전부는 도착한 $\delta_h$로 VJP 둘을 계산하는 것입니다.

$$
\delta_x=\Big(\frac{\partial h}{\partial x}\Big)^{\!\top}\delta_h\ \ (\text{아래층으로 넘김}),\qquad \delta_W=\Big(\frac{\partial h}{\partial W}\Big)^{\!\top}\delta_h\ \ (\text{파라미터 기울기})
$$

- 프레임워크에 새 연산을 추가한다는 것은 이 사상 하나를 등록한다는 뜻입니다.

- (예제 5.3.1) $h=Wx$이면 $(\delta_x)_j=\sum_i\delta_iW_{ij}$, $(\delta_W)_{kj}=\delta_kx_j$입니다. 곧 $\delta_x=W^\top\delta$, $\delta_W=\delta x^\top$. 기울기의 모양은 언제나 그 변수의 모양과 같습니다.

---
layout: prism
heading: 벡터–야코비안 곱 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| 층 | 순전파 | VJP ($\delta$가 출력 어드조인트) |
|---|---|---|
| 선형 | $h=Wx+b$ | $\delta_x=W^\top\delta$, $\ \delta_W=\delta x^\top$, $\ \delta_b=\delta$ |
| 원소별 | $h=\phi(x)$ | $\delta_x=\phi'(x)\odot\delta$ |
| 소프트맥스 | $p=\mathrm{softmax}(z)$ | $\delta_z=p\odot(\delta-(p^\top\delta)\mathbf{1})$ |
| 합성곱 | $h=x\star K$ | $\delta_x=\delta\star\mathrm{rot}(K)$, $\ \delta_K=x\star\delta$ |

</div>

- (표 5.1) 모든 행이 곱의 결과만 계산하고 야코비안은 만들지 않습니다.

- 소프트맥스: $J=\mathrm{diag}(p)-pp^\top$(2주차)이므로 $J^\top\delta=p\odot\delta-p\,(p^\top\delta)$입니다. 벡터 연산 두 번입니다. 어휘 $K=50{,}000$의 야코비안을 만들면 표본 하나에 10 GB입니다.

- 손으로 유도한 VJP는 부호 하나, 전치 하나가 틀리기 쉽고, 틀린 기울기는 예외를 던지지 않습니다. 무작위 입력과 무작위 어드조인트에서 수치 미분과 대조합니다(gradcheck).

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역모드가 싼 이유</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">벡터–야코비안 곱</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">헤시안–벡터 곱</span></p>
</div>
</div>

---
layout: prism
heading: 헤시안–벡터 곱 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.06rem 0.7rem; }
</style>

- (명제 5.4.1, 이중 역전파) 고정 벡터 $v$에 대해 스칼라 함수 $g(\theta)=\nabla f(\theta)^\top v$를 두면

$$
\nabla g(\theta)=H(\theta)\,v
$$

- $\partial_ig=\sum_j\partial_i\partial_jf\,v_j=(Hv)_i$입니다. 기울기와 $v$의 내적을 다시 미분합니다. 비용은 $O(C)$이고 헤시안을 저장하지 않습니다.

- (예제 5.4.1) $f(\theta)=\frac12\theta^\top A\theta$, $A=\begin{pmatrix}3&1\\1&2\end{pmatrix}$, $v=(1,0)^\top$: $\nabla f=A\theta$, $g=3\theta_1+\theta_2$, $\nabla g=(3,1)^\top=Av$.

- 거듭제곱법과 란초스 반복은 [헤시안–벡터 곱(HVP)]{.hl}만 씁니다. 수십 번으로 상위 고윳값이 잡힙니다(지난주의 $\lambda_{\max}$).

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.78em;">

| | 역방–위–역방 (이중 역전파) | 전방–위–역방 (R-연산자) |
|---|---|---|
| 구성 | $\nabla(\nabla f^\top v)$ | $\mathrm{JVP}_{\nabla f}[v]$ |
| 시간 | 약 $4C$ | 약 $4C$ |
| 추가 메모리 | 첫 역전파의 그래프 | 접선 변수 |

</div>

---
layout: prism
heading: 헤시안–벡터 곱 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch05-fig-4-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 손실 $L=\ell(f(\theta))$의 헤시안은 두 항입니다. 식 (5.5):

$$
H=\underbrace{J_f^\top(\nabla^2\ell)J_f}_{G\ (\text{가우스–뉴턴})}+\sum_k(\nabla\ell)_k\nabla^2f_k
$$

- 통설: "ReLU이면 둘째 항이 사라져 $H=G$". 실습(그림 5.7)은 이것을 기각합니다. 초기화에서 $\|H-G\|/\|H\|$가 tanh 0.27, ReLU 0.39입니다.

- 사라지는 것은 같은 층 안의 블록뿐입니다. 층을 가로지르는 교차 블록은 남고, 학습이 잔차를 줄이면 함께 줄어듭니다.

</div>
</div>

---
layout: prism
heading: "실험: 야코비안 없이, 헤시안 없이"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
z = rng.normal(size=6); delta = rng.normal(size=6)
p = np.exp(z - z.max()); p /= p.sum()
vjp = p * (delta - p @ delta)                            # 표 5.1: 야코비안을 만들지 않는다
J = np.diag(p) - np.outer(p, p)                          # 대조용으로만 만든다
print("소프트맥스 VJP 와 J^T delta 의 최대 차:", f"{np.abs(vjp - J.T @ delta).max():.1e}")

W1 = rng.normal(size=(8, 4)) / 2; W2 = rng.normal(size=(1, 8)) / 2; x = rng.normal(size=4); y = 0.3
def unpack(t): return t[:32].reshape(8, 4), t[32:].reshape(1, 8)
def loss(t):
    A, B = unpack(t); return 0.5 * float((B @ np.tanh(A @ x))[0] - y) ** 2
def grad(t):                                             # 손으로 쓴 역전파: 층마다 VJP 하나씩
    A, B = unpack(t); h = np.tanh(A @ x); r = (B @ h)[0] - y
    dB = r * h[None, :]; dh = r * B[0]; dA = np.outer(dh * (1 - h ** 2), x)
    return np.concatenate([dA.ravel(), dB.ravel()])
t0 = np.concatenate([W1.ravel(), W2.ravel()]); e = 1e-5
num = np.array([(loss(t0 + e * u) - loss(t0 - e * u)) / (2 * e) for u in np.eye(40)])
print("gradcheck (수치 미분과의 최대 차):", f"{np.abs(num - grad(t0)).max():.1e}")
hvp = lambda v: (grad(t0 + e * v) - grad(t0 - e * v)) / (2 * e)   # 기울기의 방향 도함수 = Hv
v = rng.normal(size=40)
for k in range(200): v = hvp(v); lam = np.linalg.norm(v); v /= lam
H = np.array([hvp(u) for u in np.eye(40)])               # 대조용: 40번의 HVP로 전체 헤시안
print(f"거듭제곱법의 |lambda|_max = {lam:.5f},  전체 헤시안의 값 = {np.abs(np.linalg.eigvalsh((H + H.T) / 2)).max():.5f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 모드 선택과 VJP"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 평가 비용이 $C$입니다. 다음 세 경우에 야코비안 전체(또는 기울기)를 얻는 가장 싼 방법과 스윕 횟수를 적으세요. $(n,m)=(10^6,1)$, $(3,1000)$, $(500,500)$.

- (b) $p=\mathrm{softmax}(z)=(0.5,0.3,0.2)$이고 출력 어드조인트가 $\delta=(1,0,0)$입니다. 야코비안을 만들지 않고 $\delta_z$를 구하세요.

- (c&#41; $h=Wx$, $W\in\mathbb{R}^{3\times5}$입니다. $\delta_x$와 $\delta_W$의 모양을 적고 식으로 쓰세요.

- (d) 예제 5.4.1의 $A$에서 $v=(0,1)^\top$일 때 이중 역전파의 세 단계를 밟아 $Hv$를 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 모드 선택과 VJP"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 차례로 역방 1회, 전방 3회, 어느 쪽이든 500회입니다. 스윕 수는 $\min(n,m)$입니다.

- (b) $p^\top\delta=0.5$이므로 $\delta_z=p\odot(\delta-0.5\cdot\mathbf{1})=(0.5\cdot0.5,\ 0.3\cdot(-0.5),\ 0.2\cdot(-0.5))=(0.25,-0.15,-0.10)$입니다. 성분의 합이 0입니다.

- (c&#41; $\delta_x=W^\top\delta\in\mathbb{R}^5$, $\delta_W=\delta x^\top\in\mathbb{R}^{3\times5}$입니다. 각각 $x$, $W$와 모양이 같습니다.

- (d) $\nabla f=A\theta=(3\theta_1+\theta_2,\ \theta_1+2\theta_2)$, $g=\nabla f^\top v=\theta_1+2\theta_2$, $\nabla g=(1,2)^\top$입니다. $A$의 둘째 열과 같습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 야코비안은 행렬 곱이고, 두 모드는 그 곱에 벡터를 어느 끝에서 붙이느냐의 차이입니다. 스윕 수는 전방 $n$회, 역방 $m$회입니다.

- 손실이 스칼라이므로 역방 한 번이면 됩니다. 비용은 평가의 상수배이고, 대가는 활성을 저장하는 메모리입니다.

- 층이 하는 일은 VJP 하나입니다. 야코비안은 만들지 않습니다.

- 기울기를 한 번 더 미분하면 헤시안–벡터 곱입니다. 헤시안 없이 곡률을 잽니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">4주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">분산 전파와 초기화: 이득, 분산 재귀, Xavier와 He</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">활성의 이득과 He 상수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">층별 분산 재귀</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Xavier와 He 초기화</span></p>
</div>
</div>

---
layout: prism
heading: 활성의 이득과 He 상수 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 사전활성 $z\sim\mathcal{N}(0,\nu)$가 활성 $\phi$를 지나면 다음 층 입력의 2차 모멘트는 $\mathbb{E}[\phi(z)^2]$입니다. 이 값과 $\nu$의 비가 그 활성의 [이득(gain)]{.hl}입니다.

- (명제 6.6.1) $z\sim\mathcal{N}(0,\nu)$이면

$$
\mathbb{E}[\mathrm{ReLU}(z)^2]=\mathbb{E}\big[z^2\,\mathbb{1}[z>0]\big]=\tfrac12\mathbb{E}[z^2]=\frac\nu2
$$

- 팬인 $n$의 층에서 분산을 보존하려면 $\mathrm{Var}[w]=2/n$입니다. He의 상수 2는 ReLU가 2차 모멘트를 반으로 줄이는 것의 보상입니다.

- 양의 동차 활성($\phi(cz)=c\phi(z)$, $c>0$)에서는 전방 이득과 역방 이득이 같습니다:

$$
\frac{\mathbb{E}[\phi(z)^2]}{\nu}=\mathbb{E}[\phi'(z)^2]
$$

- ReLU는 양변이 $\frac12$, Leaky ReLU는 $\frac{1+\alpha^2}{2}$, 항등은 1입니다. 프레임워크 초기화 함수의 gain 인자가 이 표입니다.

---
layout: prism
heading: 활성의 이득과 He 상수 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch06-fig-6-3.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 6.10): 같은 ReLU 망에서 초기화 눈금 $s^2$($\mathrm{Var}[w]=s^2/n$)만 $1$, $2$, $2.6$으로 옮기면 깊이 40의 활성 분산이 $3\times10^{-12}$배, 보존, $4.6\times10^4$배가 됩니다.

- 밑이 $n\,\mathrm{Var}[w]\cdot$이득이고 지수가 깊이입니다. 눈금 한 칸의 어긋남이 깊이의 지수로 증폭됩니다.

- SELU는 활성 자신이 (평균, 분산)을 $(0,1)$로 되돌리게 만든 설계입니다. 잔차 연결 하나를 끼우면 고정점이 사라집니다.

- 활성과 초기화는 쌍으로 바꾸는 한 개의 결정입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">활성의 이득과 He 상수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">층별 분산 재귀</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">Xavier와 He 초기화</span></p>
</div>
</div>

---
layout: prism
heading: 층별 분산 재귀 (1/2)
---

<div style="display:grid; grid-template-columns: 1.75fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- $z^{(l)}=W^{(l)}h^{(l-1)}$, $h^{(l)}=\phi(z^{(l)})$, $W^{(l)}\in\mathbb{R}^{n_l\times n_{l-1}}$의 성분은 평균 0, 분산 $v_l$로 독립입니다.

$$
\mathrm{Var}[z_i^{(l)}]=\sum_{j,k}\mathbb{E}[W_{ij}W_{ik}]\,\mathbb{E}[h_jh_k]=n_{l-1}v_l\,\mathbb{E}[(h^{(l-1)})^2]
$$

- 교차항은 $\mathbb{E}[W_{ij}W_{ik}]=0$으로 사라집니다. $h$의 성분끼리 독립일 필요는 없습니다.

- 이득 $g(\nu)=\mathbb{E}_{z\sim\mathcal{N}(0,\nu)}[\phi(z)^2]/\nu$로 닫으면 전방 재귀. 식 (7.2):

$$
\nu_l=n_{l-1}\,v_l\,g(\nu_{l-1})\,\nu_{l-1}
$$

- 역방은 $\delta^{(l)}=\partial L/\partial z^{(l)}$에 대해 식 (7.3):

$$
\mathrm{Var}[\delta^{(l-1)}]=n_l\,v_l\,\mathbb{E}[\phi'^2]\,\mathrm{Var}[\delta^{(l)}]
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch07-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: 층별 분산 재귀 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.08rem 0.7rem; }
</style>

- (명제 7.1.1) 전방은 팬인을, 역방은 팬아웃을 상대합니다. 양의 동차 활성에서 두 보존 조건 $n_\mathrm{in}vg=1$, $n_\mathrm{out}vg=1$이 함께 성립할 필요충분조건은 $n_\mathrm{in}=n_\mathrm{out}$입니다.

- (예제 7.1.1) 폭 $64\to128\to32\to10$의 ReLU 망에 팬인 He $v_l=2/n_{l-1}$:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.85em;">

| 층 | 전방: $\nu_l$ | 전방: $\mathbb{E}[(h^{(l)})^2]$ | 역방 증폭률 $n_l/n_{l-1}$ |
|---|---|---|---|
| 1 | 2 | 1 | $128/64=2$ |
| 2 | 2 | 1 | $32/128=0.25$ |
| 3 | 2 | (출력) | $10/32\approx0.31$ |

</div>

- 역방은 세 층을 거슬러 $2\times0.25\times0.31\approx0.156=n_L/n_0$배입니다. He가 보존하는 것은 활성의 2차 모멘트이고 $\nu_l$은 2에 머뭅니다.

- 실습(그림 7.2): 눈금이 20% 벗어난 $s^2=2.4$가 60층에서 $10^4$배로 뜹니다. 유한 폭의 요동은 $n^{-1/2}$로 줍니다.

---
layout: prism
heading: "플레이그라운드: 깊이에 따른 분산의 운명"
---

<VarPropPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">활성의 이득과 He 상수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">층별 분산 재귀</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">Xavier와 He 초기화</span></p>
</div>
</div>

---
layout: prism
heading: Xavier와 He 초기화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- [Xavier 초기화]{.hl}는 원점 근방에서 선형인 활성을 가정합니다($g\approx\bar g\approx1$). 두 조건 $n_\mathrm{in}v=1$, $n_\mathrm{out}v=1$의 조화평균을 택합니다. 식 (7.4):

$$
\frac1v=\frac{n_\mathrm{in}+n_\mathrm{out}}{2}\ \Longrightarrow\ v=\frac{2}{n_\mathrm{in}+n_\mathrm{out}}
$$

- [He 초기화]{.hl}는 ReLU의 $g=\bar g=\frac12$을 넣습니다. 식 (7.5):

$$
v=\frac{2}{n_\mathrm{in}}\ (\text{전방 보존}),\qquad v=\frac{2}{n_\mathrm{out}}\ (\text{역방 보존})
$$

- He는 절충 대신 한쪽을 고릅니다. 팬인을 고르면 역방의 어긋남이 $\prod_ln_l/n_{l-1}=n_L/n_0$로 접혀 중간 폭이 상쇄됩니다.

- 균등분포 $U(-a,a)$로 뽑으면 $a=\sqrt{3v}$입니다. tanh의 이득은 상수가 아닙니다. $\nu=1$에서 이득 인자가 $1.592$인데 프레임워크의 값은 $5/3$입니다.

---
layout: prism
heading: Xavier와 He 초기화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch07-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 7.3): 같은 깊은 ReLU 망. $\mathcal{N}(0,1)$은 깊이 8에서 NaN, Xavier는 16까지 버티다 24에서 무작위 추측 수준, He는 24까지 만점이다가 32에서 무너집니다.

- 깊이 4에서 40으로 갈 때 초기 기울기 노름: He는 평평, Xavier는 $0.65\to7.4\times10^{-6}$, $\mathcal{N}(0,1)$은 $3.8\times10^2\to1.2\times10^{30}$.

- 실패는 학습 전에 예고되어 있습니다. 학습을 돌리기 전에 초기 기울기 노름을 한 번 찍어 봅니다.

- 이론은 밑이 1에서 벗어난다는 것까지 말합니다. 실패하는 깊이는 최적화기, 학습률, 과제가 함께 정합니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 팬인, 팬아웃, Xavier"
---

<FanRulePlay />

---
layout: prism
heading: "실험: 분산 재귀를 직접 재기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, L = 256, 40
print("눈금 s^2   실측 밑(층당 배율, 시드 5개)   이론 s^2/2   깊이 40 뒤의 배율(시드별)")
for s2 in [1.0, 2.0, 2.6]:
    bases, finals = [], []
    for seed in range(5):
        h = rng.normal(size=(64, n)); logs = []
        for l in range(L):
            z = h @ rng.normal(size=(n, n)) * np.sqrt(s2 / n); logs.append(np.log((z ** 2).mean()))
            h = np.maximum(z, 0)
        bases.append(np.exp((logs[-1] - logs[0]) / (L - 1))); finals.append(np.exp(logs[-1] - logs[0]))
    print(f"  {s2:3.1f}      {np.mean(bases):6.3f} ± {np.std(bases):.3f}            {s2 / 2:5.2f}",
          "      ", " ".join(f"{v:.0e}" for v in finals))
zs = rng.normal(size=1_000_000); t2 = np.mean(np.tanh(zs) ** 2)
print(f"E[ReLU(z)^2] = {np.mean(np.maximum(zs, 0) ** 2):.4f} (이론 0.5),  E[tanh(z)^2] = {t2:.4f}",
      f"→ 이득 인자 {1 / np.sqrt(t2):.3f}")
widths = [64, 128, 32, 10]                               # 예제 7.1.1, 팬인 He
W = [rng.normal(size=(widths[i + 1], widths[i])) * np.sqrt(2 / widths[i]) for i in range(3)]
x = rng.normal(size=(20000, 64)); hs = [x]; zs_ = []
for Wl in W: zs_.append(hs[-1] @ Wl.T); hs.append(np.maximum(zs_[-1], 0))
print("사전활성 분산 nu_l:", [round(float((zl ** 2).mean()), 2) for zl in zs_], " (이론 2, 2, 2. 폭이 좁은 층은 흔들린다)")
dl = rng.normal(size=(20000, 10)); back = [(dl ** 2).mean()]
for l in [2, 1]: dl = (dl @ W[l]) * (zs_[l - 1] > 0); back.append((dl ** 2).mean())
print(f"역방 분산의 배율: 층 3→2 {back[1] / back[0]:.3f} (이론 10/32 = 0.3125),  층 2→1 {back[2] / back[1]:.3f} (이론 0.25)")
```

</PyRunner>

---
layout: prism
heading: "연습: 분산 재귀와 초기화 눈금"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) Leaky ReLU($z\leq0$에서 기울기 $\alpha=0.1$)의 이득을 구하고, 팬인 $n$인 층의 분산 보존 눈금 $\mathrm{Var}[w]$를 적으세요.

- (b) 폭이 $32\to96\to96\to24$인 ReLU 망에 팬인 He를 주고 $\mathbb{E}[x^2]=1$입니다. 층별 $\nu_l$과, 역방 분산이 세 층을 거슬러 몇 배가 되는지 구하세요.

- (c&#41; $n_\mathrm{in}=256$, $n_\mathrm{out}=64$인 층에서 Xavier, 팬인 He, 팬아웃 He의 분산 $v$를 구하세요. Xavier를 균등분포로 뽑을 때의 한계 $a$는 얼마입니까?

- (d) ReLU 망을 $s^2=2.4$로 초기화했습니다. 층당 분산 배율은 얼마이고, 60층 뒤에는 대략 몇 배입니까? $1.2^{60}\approx5.6\times10^4$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 분산 재귀와 초기화 눈금"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\frac12\nu+\frac12\alpha^2\nu$에서 이득은 $\frac{1+\alpha^2}{2}=0.505$이고, $\mathrm{Var}[w]=\frac{2}{1.01\,n}$입니다. He에서 1% 벗어납니다.

- (b) $\nu_1=\nu_2=\nu_3=2$입니다. 역방 증폭률은 $96/32=3$, $96/96=1$, $24/96=0.25$이고 곱은 $0.75=n_L/n_0$입니다.

- (c&#41; Xavier $\frac{2}{320}=0.00625$, 팬인 He $\frac{2}{256}\approx0.0078$, 팬아웃 He $\frac{2}{64}\approx0.031$입니다. $a=\sqrt{6/320}\approx0.137$입니다. 팬인과 팬아웃이 4배 다릅니다.

- (d) 배율은 $s^2/2=1.2$이고 60층 뒤에는 수만 배입니다. 실습의 $10^4$배 규모와 맞습니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 층을 지날 때 분산은 (팬인 또는 팬아웃) × 가중치 분산 × 이득만큼 곱해집니다. 그 밑이 1에서 벗어나면 깊이의 지수로 증폭됩니다.

- He의 2는 ReLU의 이득 $\frac12$의 보상입니다. 폭이 바뀌는 층에서는 전방과 역방을 동시에 보존할 수 없고, Xavier는 절충을, He는 한쪽을 택합니다.

- 분산 재귀가 붙잡는 것은 2차 모멘트 하나입니다. 야코비안 특잇값의 퍼짐은 붙잡지 못합니다.

- 강의 뒤 읽기: 5.2–5.4절, 6.6절, 7.1–7.2절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

5.1절(계산 그래프), 5.5–5.8절, 6.1–6.5절(활성 함수), 6.7절은 읽기로 넘깁니다.

</div>

- 다음 주: 신호 전파, 정규화, 잔차. 야코비안의 스펙트럼과 혼돈의 가장자리, 정규화가 만드는 유효 학습률, 잔차 연결을 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
