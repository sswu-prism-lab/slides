---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module C1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 C · 1주차: 정규화 흐름</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C1</span> <span class="text-gray-900 dark:text-gray-100">정규화 흐름</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C2</span> <span style="color:#9aa0a6;">적대적 학습과 최적 수송</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C3</span> <span style="color:#9aa0a6;">확산 표본화와 조건부 생성</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">변수 변환 공식 (27.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 요구조건과 차원 (27.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">결합 흐름 (27.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자기회귀 흐름의 비대칭 (27.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">순간 변수 변환 (27.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">하친슨 추정량 (27.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">궤적의 정칙화 (27.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">흐름이 이기지 못한 이유 (27.5절)</p>
  </div>
</div>

---
layout: prism
heading: 모듈 C에서 다루는 것
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 본 과정 19–22회에서 5부의 뼈대를 다뤘습니다: 생성 모델 지형도와 ELBO(25–26장), 확산과 점수(29장), 확률 흐름 ODE(30.1절).

- 모듈 C는 5부의 나머지 다섯 장입니다. 다섯 주 동안 한 주에 한 장씩 다룹니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.8em;">

| 주 | 장 | 분포를 다루는 방식 |
|---|---|---|
| C1 | 27장 정규화 흐름 | 가역 변환의 사슬로 밀도를 정확히 추적합니다 |
| C2 | 28장 적대적 학습 | 밀도를 포기하고 표본만 만듭니다 |
| C3 | 30장 확산 표본화와 조건부 생성 | 학습된 점수로 적은 걸음에, 조건에 맞게 뽑습니다 |
| C4 | 31장 흐름 정합과 정류 흐름 | 미리 정한 확률 경로의 벡터장에 회귀합니다 |
| C5 | 32장 자기회귀 생성 | 연쇄 법칙으로 한 토큰씩 만듭니다 |

</div>

- 25.2절의 세 축이 다섯 주의 공통 눈금입니다: 표본화 비용(NFE), 우도를 얻는 비용과 정확성, 잠재 표현의 유용성.

<div class="sub-item">

NFE는 표본 하나를 만드는 데 드는 순차적 신경망 평가 횟수입니다(정의 25.2.1). 밀도의 NFE와 표본화의 NFE는 따로 셉니다.

</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 26장: 잠재변수를 도입하면 주변우도가 적분이 되고, 그 적분을 ELBO로 아래에서 묶었습니다.

- 29장: 잡음을 더하는 전방 과정을 정하고, 잡음 제거(점수 추정)를 학습해 거꾸로 걸었습니다.

- 30.1절: 같은 주변분포를 갖는 결정론적 ODE가 있고, 그 ODE를 적분하면 표본이 나옵니다.

- 9.5절: 신경 ODE는 층을 연속 시간으로 보낸 것입니다.

<div class="sub-item">

오늘은 적분을 만들지 않는 길을 갑니다. 단순한 분포에 미분 가능하고 되돌릴 수 있는 변환을 여러 번 적용하고, 단계마다 밀도가 어떻게 변하는지를 정확히 추적합니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 변수 변환 공식의 로그 행렬식 항은 무엇을 뜻합니까?

- 흐름의 층은 어떤 조건을 만족해야 하고, 그 조건을 사는 값은 무엇입니까?

- 층을 무한히 많이 쌓아 연속 시간으로 보내면 무엇이 풀리고 무엇이 새로 생깁니까?

- 흐름은 이미지 생성 벤치마크에서 졌습니다. 정확히 어느 축에서 졌고, 왜 여전히 배웁니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">변수 변환 공식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 요구조건과 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결합 흐름</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기회귀 흐름의 비대칭</span></p>
</div>
</div>

---
layout: prism
heading: 변수 변환 공식 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 27.1.1) $f:\mathbb{R}^d\to\mathbb{R}^d$가 미분 가능한 전단사이고 $z=f(x)$, $z$의 밀도가 $p_Z$이면 식 (27.2):

$$
\log p_X(x)=\log p_Z(f(x))+\log\left|\det\frac{\partial f}{\partial x}(x)\right|
$$

- 증명은 확률의 보존입니다. $x$ 근방의 작은 영역 $A$에 대해 $\Pr[X\in A]=\Pr[Z\in f(A)]$이고, 오른쪽 적분을 $z=f(x)$로 치환하면 $\mathrm{d}z=|\det(\partial f/\partial x)|\,\mathrm{d}x$입니다.

- $|\det(\partial f/\partial x)|$는 $x$ 근방의 작은 부피가 $f$에 의해 몇 배로 늘어나는지를 잽니다.

<div class="sub-item">

부피가 늘어나면 같은 확률 질량이 더 넓게 퍼지므로 밀도가 낮아집니다. 둘째 항이 그 보정입니다.

</div>

- 여러 층을 합성하면 야코비안이 곱해지고 로그는 더해집니다. 식 (27.3):

$$
\log p_X(x)=\log p_Z(z_L)+\sum_{k=1}^{L}\log|\det J_k|,\qquad z_k=f_k(z_{k-1}),\ z_0=x
$$

---
layout: prism
heading: 변수 변환 공식 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch27-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 27.1: 2차원 흐름의 실습입니다.

- 층별로 더한 로그 행렬식과 자동미분으로 만든 야코비안의 행렬식이 $10^{-7}$ 안에서 일치합니다.

- 넓이 0.0025의 작은 정사각형이 0.002696이 되어 비가 1.0783이고, $\exp(\log|\det J|)=1.0798$입니다.

- 역방향으로 보냈다가 정방향으로 되돌린 최대 오차가 $1.17\times10^{-5}$입니다.

- 데이터를 얇은 다양체로 만들수록 로그밀도가 발산합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">변수 변환 공식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">세 요구조건과 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결합 흐름</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기회귀 흐름의 비대칭</span></p>
</div>
</div>

---
layout: prism
heading: 세 요구조건과 차원 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.75rem; }
</style>

- (정의 27.1.1) 흐름의 각 층 $f_k$는 셋을 만족해야 합니다.

<div class="sub-item">

가역성: 전단사이고 역함수가 존재해야 표본을 뽑을 수 있습니다.

</div>

<div class="sub-item">

효율적 역함수: $f_k^{-1}$을 실제로 계산할 수 있어야 합니다. 존재하는 것과 계산되는 것은 다릅니다.

</div>

<div class="sub-item">

계산 가능한 행렬식: $\log|\det J_k|$를 $O(d^3)$보다 싸게 계산해야 합니다.

</div>

<div style="margin: 0.3rem auto 0 auto; width: 82%; font-size: 0.8em;">

| 아키텍처 | 가역성 | 역함수 비용 | 행렬식 비용 |
|---|---|---|---|
| 일반 신경망 | 보장 없음 | — | $O(d^3)$ |
| 아핀 결합 (RealNVP) | 구조적으로 보장 | $O(1)$회 | $O(d)$ (삼각) |
| MAF | 구조적으로 보장 | 순차 $d$회 | $O(d)$ (삼각) |
| IAF | 구조적으로 보장 | $O(1)$회 | $O(d)$ (삼각) |
| 연속 흐름 (CNF) | ODE의 유일성 | 시간 역적분 | 하친슨 $O(d)$ |

</div>

- $32\times32$ 컬러 이미지는 $d=3072$이고 $d^3\approx2.9\times10^{10}$입니다. 실용적인 흐름은 모두 행렬식이 쉬운 구조(삼각, 대각, 저계수 갱신, 대각합)를 강제합니다.

---
layout: prism
heading: 세 요구조건과 차원 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 전단사 사상은 정의역과 공역의 차원이 같습니다. 잠재 차원이 데이터 차원과 정확히 같습니다.

<div class="sub-item">

VAE는 64차원 데이터를 8차원 잠재로 압축할 수 있습니다. 흐름은 그럴 수 없습니다. 25.2.4항에서 선형 프로브가 VAE의 8차원 잠재 0.952, 흐름의 64차원 잠재 0.835였습니다.

</div>

- 데이터가 $\mathbb{R}^d$ 안의 $k$차원 다양체($k<d$) 위에 정확히 놓여 있으면 그 분포는 르베그 측도에 대해 절대연속이 아닙니다. 밀도 함수가 존재하지 않습니다.

<div class="sub-item">

최대우도는 다양체에 수직인 방향의 부피를 계속 줄이며 로그우도를 무한히 올리려 합니다. 실습에서 다양체의 두께를 0.30에서 0.003으로 줄이면 평균 로그밀도가 $-1.887$에서 $+1.438$로, 평균 로그 행렬식이 $+0.985$에서 $+4.497$로 올랐습니다.

</div>

- 그래서 흐름 문헌은 데이터에 잡음을 더하는 [역양자화(dequantisation)]{.hl}를 표준 전처리로 씁니다.

<div class="sub-item">

잡음을 더하면 지지집합이 $d$차원 전체로 퍼져 밀도가 정의됩니다. 그 잡음의 크기가 보고되는 bits/dim의 일부가 됩니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">변수 변환 공식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 요구조건과 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">결합 흐름</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기회귀 흐름의 비대칭</span></p>
</div>
</div>

---
layout: prism
heading: 결합 흐름 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 27.2.1) [아핀 결합층]{.hl}: 좌표를 $x=(x_A,x_B)$로 나누고 한쪽은 그대로 통과시킵니다. 식 (27.4):

$$
y_A=x_A,\qquad y_B=x_B\odot\exp\big(s(x_A)\big)+t(x_A)
$$

- (정리 27.2.1) 야코비안이 하삼각이므로 행렬식이 대각 원소의 곱입니다. 식 (27.5):

$$
\frac{\partial y}{\partial x}=\begin{pmatrix}I & 0\\ \frac{\partial y_B}{\partial x_A} & \mathrm{diag}\big(e^{s(x_A)}\big)\end{pmatrix},\qquad \log\Big|\det\frac{\partial y}{\partial x}\Big|=\sum_{j\in B}s_j(x_A)
$$

- 역함수는 $x_A=y_A$, $x_B=(y_B-t(y_A))\odot\exp(-s(y_A))$입니다(식 27.6).

<div class="sub-item">

$y_A=x_A$이므로 $s(x_A)$와 $t(x_A)$를 그대로 다시 계산할 수 있습니다. $s$와 $t$는 가역일 필요가 없는 임의의 신경망입니다.

</div>

- 왼쪽 아래 블록이 아무리 복잡해도 행렬식에 들어가지 않습니다.

---
layout: prism
heading: "플레이그라운드: 결합층이 격자를 옮기는 방식"
---

<CouplingPlay />

---
layout: prism
heading: 결합 흐름 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- 한 층은 $x_A$를 전혀 바꾸지 않습니다. 같은 분할을 계속 쓰면 절반의 좌표가 영원히 변하지 않으므로 층마다 분할을 바꿉니다.

<div class="sub-item">

고정된 순열: 순열 행렬의 행렬식은 $\pm1$이라 로그 행렬식에 기여가 없습니다.

</div>

<div class="sub-item">

Glow의 $1\times1$ 가역 합성곱: 채널 수 $c$의 $c\times c$ 행렬 $W$를 곱합니다. 픽셀 수 $h\cdot w$에 대해 $\log|\det J|=h\cdot w\cdot\log|\det W|$입니다(식 27.7).

</div>

- 결합층 하나는 좌표 절반의 주변분포를 바꿀 수 없습니다. 깊이가 필요한 이유입니다.

- 실습(27.2.5항):

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.85em;">

| 결합층 수 $L$ | 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| 시험 로그밀도, ring8 | $-3.793$ | $-3.799$ | $-2.941$ | $-2.466$ |
| 시험 로그밀도, spiral | $-2.101$ | $-2.007$ | $-0.690$ | $-0.654$ |

</div>

<div class="sub-item">

1층 흐름의 출력을 표준정규와 비교한 KS 통계량이 두 좌표에서 0.1555와 0.2602이고, 2층에서는 0.0727과 0.0450입니다.

</div>

---
layout: prism
heading: 결합 흐름 (3/3)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch27-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 27.2입니다.

- $\exp(s)$가 수치 불안정의 근원입니다. 표준 처방은 $s\leftarrow c\tanh(\tilde s)$로 배율을 $[e^{-c},e^{c}]$에 가두는 것입니다.

- 제한 폭 $c$를 1.0, 2.0, 5.0으로 풀면 시험 로그밀도가 $-0.633$, $-0.654$, $-0.849$로 나빠졌습니다.

- ActNorm 초기화에 쓰는 첫 배치만 바꿔도 시험 로그밀도가 $-0.5914$, $-0.9652$, $-0.8080$입니다. 재현 정보에 초기화 배치의 시드가 들어가야 합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">변수 변환 공식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 요구조건과 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결합 흐름</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">자기회귀 흐름의 비대칭</span></p>
</div>
</div>

---
layout: prism
heading: 자기회귀 흐름의 비대칭 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.75rem; }
</style>

- 결합층은 좌표를 두 덩어리로 나눴습니다. 좌표 하나씩 나누면 자기회귀 흐름입니다.

- (정의 27.3.1) 둘 다 야코비안이 삼각이고 $\log|\det|=\mp\sum_j\alpha_j$입니다.

$$
\text{MAF: } u_j=\big(x_j-\mu_j(x_{<j})\big)\exp\big(-\alpha_j(x_{<j})\big),\qquad \text{IAF: } x_j=u_j\exp\big(\alpha_j(u_{<j})\big)+\mu_j(u_{<j})
$$

- (정리 27.3.1) MAF에서 $x\to u$는 $x$ 전체가 주어져 있으므로 마스킹된 망의 순전파 한 번입니다. $u\to x$는 $x_j$를 계산하려면 $x_{<j}$가 이미 있어야 하므로 순차 평가 $d$번입니다. IAF는 정확히 반대입니다.

<div style="margin: 0.3rem auto 0 auto; width: 52%; font-size: 0.82em;">

| 아키텍처 | 밀도 NFE | 표본화 NFE |
|---|---|---|
| MAF | $L$ | $L\cdot d$ |
| IAF | $L\cdot d$ | $L$ |
| 결합 흐름 | $L$ | $L$ |

</div>

- 결합층은 표현력을 값으로 두 방향의 대칭을 삽니다. 자기회귀 흐름은 표현력을 사고 대칭을 팝니다.

---
layout: prism
heading: 자기회귀 흐름의 비대칭 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch27-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.89em; }
</style>

- 그림 27.4입니다.

- $d=64$에서 MAF는 밀도 0.86ms, 표본화 33.67ms이고 IAF는 밀도 36.35ms, 표본화 0.85ms입니다.

- MAF의 표본화/밀도 시간 비가 $d=4$에서 3.4배, $d=64$에서 38.9배입니다.

- 좌표 순서만 바꿔도 시험 bits/dim이 래스터 $-0.6993$, 역순 $-2.5819$, 열 우선 $-0.1074$입니다.

- 밀도 증류: MAF 교사의 밀도를 IAF 학생에게 역방향 KL로 옮깁니다. 학생이 교사의 모드 일부를 버릴 수 있습니다.

</div>
</div>

---
layout: prism
heading: "실험: 결합 흐름의 행렬식과 가역성"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d, h, L = 4, 16, 4
nets = [[rng.normal(size=sh) * c for sh, c in [((h, 2), 1), ((2, h), 0.3), ((2, h), 0.3)]] for _ in range(L)]
def st(xa, k):                                         # 작은 망: s는 tanh로 제한한다
    W, Ws, Wt = nets[k]; hid = np.tanh(W @ xa)
    return np.tanh(Ws @ hid), Wt @ hid
def parts(k): return (slice(0, 2), slice(2, 4)) if k % 2 == 0 else (slice(2, 4), slice(0, 2))
def forward(x):
    x = x.copy(); logdet = 0.0
    for k in range(L):
        a, b = parts(k)                                # 층마다 역할을 바꾼다
        s, t = st(x[a], k); x[b] = x[b] * np.exp(s) + t; logdet += s.sum()      # 식 (27.4), (27.5)
    return x, logdet
def inverse(y):
    y = y.copy()
    for k in reversed(range(L)):
        a, b = parts(k)
        s, t = st(y[a], k); y[b] = (y[b] - t) * np.exp(-s)                       # 식 (27.6)
    return y
x = rng.normal(size=d); y, logdet = forward(x); eps = 1e-6
J = np.stack([(forward(x + eps * e)[0] - forward(x - eps * e)[0]) / (2 * eps) for e in np.eye(d)], axis=1)
print(f"s의 합 = {logdet:.6f},  수치 야코비안의 log|det| = {np.log(abs(np.linalg.det(J))):.6f}")
print(f"되돌린 오차 = {np.abs(inverse(y) - x).max():.1e}")
```

</PyRunner>

---
layout: prism
heading: "연습: 변수 변환과 비용 세기"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $z=f(x)=\tanh(x)$이고 $z\sim\mathrm{Uniform}(-1,1)$입니다. $p_X(x)$를 구하고 적분이 1인지 확인하세요.

- (b) $d=2$의 결합층 $y_1=x_1$, $y_2=x_2e^{s(x_1)}+t(x_1)$의 야코비안과 행렬식을 적으세요.

- (c&#41; (b)의 층 다음에 역할을 바꾼 층($y_1$을 $y_2$로 변환)을 합성합니다. $x_1$의 주변분포는 언제 처음 바뀝니까?

- (d) $d=3072$, $L=8$인 MAF의 표본화 NFE는 얼마입니까? 같은 크기의 결합 흐름은 얼마입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 변수 변환과 비용 세기"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $f'(x)=1-\tanh^2x$이므로 $p_X(x)=\frac12\,\mathrm{sech}^2x$입니다. $\int\frac12\mathrm{sech}^2x\,dx=\frac12\tanh x$이고 $(-\infty,\infty)$에서 1입니다.

- (b) $J=\begin{pmatrix}1&0\\ x_2s'(x_1)e^{s(x_1)}+t'(x_1)&e^{s(x_1)}\end{pmatrix}$, $\det J=e^{s(x_1)}$입니다.

- (c&#41; 둘째 층에서입니다. 첫 층은 $y_1=x_1$로 통과시키고, 둘째 층이 처음으로 그 좌표를 변환합니다. 합성의 로그 행렬식은 두 층의 $s$의 합입니다.

- (d) MAF는 $L\cdot d=24{,}576$회, 결합 흐름은 $L=8$회입니다.

<div class="sub-item">

"흐름은 정확한 우도를 준다"는 참이지만, 물어야 할 것은 어느 방향의 계산이 얼마나 자주 필요한가입니다. 학습에는 밀도가 매 걸음 필요하고 표본화에는 필요 없습니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 로그 행렬식은 국소 부피 변화입니다. 층을 합성하면 로그 행렬식이 더해집니다.

- 흐름의 층은 가역성, 효율적 역함수, 계산 가능한 행렬식을 만족해야 합니다. 전단사이므로 차원을 바꿀 수 없고, 저차원 다양체 위에서는 밀도가 정의되지 않습니다.

- 결합층은 좌표의 절반을 통과시켜 삼각 야코비안을 얻습니다. 절반의 주변분포는 그 층에서 바뀌지 않습니다.

- 자기회귀 흐름은 한 방향이 순전파 한 번, 다른 방향이 순차 $d$번입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 C · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">연속 정규화 흐름, 흐름이 남은 자리</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">순간 변수 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">하친슨 추정량</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">궤적의 정칙화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">흐름이 이기지 못한 이유</span></p>
</div>
</div>

---
layout: prism
heading: 순간 변수 변환
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 27.4.1) $\dfrac{dx(t)}{dt}=f_\theta(x(t),t)$가 립시츠 연속이면 그 해를 따라 식 (27.8), (27.9):

$$
\frac{d\log p(x(t))}{dt}=-\operatorname{tr}\Big(\frac{\partial f_\theta}{\partial x}\Big),\qquad \log p(x(t_1))=\log p(x(t_0))-\int_{t_0}^{t_1}\operatorname{tr}\Big(\frac{\partial f_\theta}{\partial x}\Big)dt
$$

- 증명 스케치: 오일러 걸음 $x_{k+1}=x_k+hf(x_k)$의 야코비안은 $I+h\,\partial f/\partial x$이고

$$
\log\big|\det(I+hA)\big|=\sum_i\log(1+h\lambda_i)=h\operatorname{tr}(A)+O(h^2)
$$

<div class="sub-item">

식 (27.3)에 넣고 $h\to0$의 극한을 취합니다. 엄밀한 증명은 리우빌 정리입니다.

</div>

- 행렬식이 대각합으로 바뀌었습니다. $f_\theta$가 아무 신경망이어도 됩니다.

<div class="sub-item">

세 조건 가운데 셋째가 사라지고, 첫째와 둘째는 ODE 해의 유일성과 시간 역적분이 보장합니다. 9.5절의 신경 ODE가 생성 모델로 쓰입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순간 변수 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">하친슨 추정량</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">궤적의 정칙화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">흐름이 이기지 못한 이유</span></p>
</div>
</div>

---
layout: prism
heading: 하친슨 추정량 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 대각합을 정확히 계산하려면 야코비안의 대각 성분 $d$개, 곧 역전파 $d$번이 필요합니다.

- (정리 27.4.2) $\mathbb{E}[vv^\top]=I$인 확률벡터 $v$에 대해 식 (27.10):

$$
\operatorname{tr}(A)=\mathbb{E}_v\big[v^\top Av\big]
$$

<div class="sub-item">

증명: $\mathbb{E}[v^\top Av]=\sum_{i,j}A_{ij}\mathbb{E}[v_iv_j]=\sum_{i,j}A_{ij}\delta_{ij}$. 라데마허($\pm1$)와 표준정규가 대표적입니다.

</div>

- $v^\top(\partial f/\partial x)$는 벡터–야코비안 곱이므로 역전파 한 번입니다(5장). 대각합 추정이 역전파 $O(1)$번이 됩니다.

- 값은 분산으로 치릅니다. 라데마허 $v$에서 식 (27.12):

$$
\operatorname{Var}\big[v^\top Av\big]=\sum_{i<j}\big(A_{ij}+A_{ji}\big)^2
$$

<div class="sub-item">

대각 성분은 $v_i^2=1$이라 기여하지 않습니다. 표준정규 $v$에서는 $\lVert A\rVert_F^2+\operatorname{tr}(A^2)$로 대각 성분도 기여합니다. $k$개를 평균하면 $1/k$로 줍니다.

</div>

---
layout: prism
heading: "플레이그라운드: 하친슨 추정량의 흩어짐"
---

<HutchinsonPlay />

---
layout: prism
heading: 하친슨 추정량 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 실습(27.4.5항): $d=64$ 행렬에서 표본 수 $k=1,2,4,8,16,32$의 분산이 60.60, 29.39, 15.52, 7.51, 3.68, 1.83입니다. 편향은 $10^{-2}$ 수준이고, 라데마허의 분산이 표준정규보다 작았습니다.

- 추정량이 손실 안에 들어가므로 그 분산이 기울기의 분산이 됩니다. 미니배치 잡음과 달리 같은 배치를 두 번 평가해도 값이 다릅니다.

<div class="sub-item">

같은 모델, 같은 데이터, 같은 솔버에서 하친슨 시드만 바꾸면 로그밀도 추정의 표준편차가 0.0077나트, 폭이 0.0315나트였습니다.

</div>

- 처방은 셋입니다.

<div class="sub-item">

평가할 때는 $k$를 키웁니다. 학습 중에는 표본마다 새 $v$를 뽑되 한 표본의 ODE 적분 동안에는 그 $v$를 고정합니다. 보고에 $k$와 솔버 설정을 적습니다.

</div>

- 적응 솔버는 오차 추정에 따라 걸음 크기를 바꾸므로 실행마다 걸음 수와 결과가 미세하게 다릅니다. 솔버 종류, 허용 오차, 관측된 NFE의 분포를 함께 적습니다.

---
layout: prism
heading: "실험: 하친슨 추정량의 분산"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d = 32
A = rng.normal(size=(d, d)) / np.sqrt(d) + np.diag(rng.normal(size=d))       # 대각이 큰 비대칭 행렬
var_rad = sum((A[i, j] + A[j, i])**2 for i in range(d) for j in range(i + 1, d))   # 식 (27.12)
var_gau = (A**2).sum() + np.trace(A @ A)
print(f"tr(A) = {np.trace(A):.4f},  이론 분산: 라데마허 {var_rad:.2f}, 표준정규 {var_gau:.2f}")
def estimate(k, kind, reps=20000):
    v = rng.choice([-1.0, 1.0], size=(reps, k, d)) if kind == "rad" else rng.normal(size=(reps, k, d))
    return np.einsum('rki,ij,rkj->rk', v, A, v).mean(1)                      # v^T A v 를 k개 평균
for k in [1, 4, 16]:
    r, g = estimate(k, "rad"), estimate(k, "gau")
    print(f"k = {k:2d}   라데마허: 평균 {r.mean():.3f}, 분산 {r.var():6.2f}   정규: 평균 {g.mean():.3f}, 분산 {g.var():6.2f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순간 변수 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">하친슨 추정량</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">궤적의 정칙화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">흐름이 이기지 못한 이유</span></p>
</div>
</div>

---
layout: prism
heading: 궤적의 정칙화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 식 (27.9)의 적분은 수치 솔버로 계산하고, 그 비용이 NFE입니다. 적응 솔버는 궤적이 복잡할수록 걸음을 잘게 쪼갭니다.

- 최대우도는 궤적의 복잡도를 벌하지 않습니다. 같은 밀도를 만드는 벡터장이 무수히 많고, 최적화가 고르는 것이 곧게 갈 이유가 없습니다.

- 처방은 궤적을 벌하는 항을 더하는 것입니다. 식 (27.11):

$$
\mathcal{R}_{\text{운동}}=\int_{t_0}^{t_1}\lVert f_\theta(x(t),t)\rVert^2dt,\qquad \mathcal{R}_{\text{야코비안}}=\int_{t_0}^{t_1}\Big\lVert\frac{\partial f_\theta}{\partial x}\Big\rVert_F^2dt
$$

<div class="sub-item">

앞은 궤적의 운동 에너지, 뒤는 벡터장의 국소 변화량입니다. 둘 다 궤적을 곧게 만듭니다.

</div>

- 이 아이디어가 31장의 씨앗입니다. 정칙화로 궤적을 곧게 만드는 대신, 처음부터 곧은 궤적을 목표로 정합니다.

---
layout: prism
heading: 궤적의 정칙화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch27-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 27.5입니다.

- 벌점 계수 $\lambda$를 0에서 0.2까지 키우면 궤적의 운동 에너지가 12.842, 5.172, 3.988, 2.470으로 줄었습니다.

- 예상과 어긋난 자리: 필요 NFE는 줄지 않았습니다. 오차 0.05나트에 필요한 걸음 수가 $\lambda=0$에서 8로 가장 적었습니다.

- 2차원, 1,000걸음이라는 규모가 작아 NFE 폭증이 일어나지 않았을 수 있고, 정칙화가 안정화 장치로 작동했을 수 있습니다. 이 실험으로는 가릴 수 없습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순간 변수 변환</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">하친슨 추정량</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">궤적의 정칙화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">흐름이 이기지 못한 이유</span></p>
</div>
</div>

---
layout: prism
heading: 흐름이 이기지 못한 이유 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 세 요구조건이 그대로 세 제약입니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.85em;">

| 제약 | 내용 |
|---|---|
| 가역성이 아키텍처를 제한한다 | 결합층은 좌표의 절반을 손대지 못하고, 자기회귀 흐름은 한 방향이 순차입니다. 같은 파라미터 수의 제약 없는 망보다 함수족이 좁습니다. |
| 차원을 바꿀 수 없다 | 파라미터 수가 데이터 차원에 묶이고, 저차원 다양체 데이터에서 밀도가 잘 정의되지 않습니다. |
| 행렬식 계산 비용 | 층마다 로그 행렬식을 추적합니다. 연속 흐름은 대각합으로 완화했지만 솔버 비용과 추정 분산을 새로 얻었습니다. |

</div>

- 이 장에서 되풀이된 구조: 계산 가능성을 사려면 구조를 팔아야 합니다.

<div class="sub-item">

결합층은 행렬식을 싸게 만들려고 좌표의 절반을 통과시켰고, 자기회귀 흐름은 표현력을 사고 두 방향의 대칭을 팔았으며, 연속 흐름은 아키텍처 자유를 사고 솔버 비용과 추정 분산을 샀습니다.

</div>

---
layout: prism
heading: 흐름이 이기지 못한 이유 (2/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch27-fig-5-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
td, th { padding: 0.2rem 0.5rem !important; }
</style>

- 그림 27.6, 표 27.3: 파라미터 수, 데이터, 걸음 수를 맞췄습니다.

| 계열 | bits/dim | 표본 NFE | FID |
|---|---|---|---|
| 흐름 | $-2.204$ | 1 | 20.70 |
| 자기회귀 | $3.760$ | 64 | 35.58 |
| 확산 | ODE 필요 | 100 | 17.64 |

- 학습 시간은 흐름 64.7초, 자기회귀 22.7초, 확산 15.6초입니다.

- 잡음을 더한 쉬운 분포 밖 탐지의 AUROC는 흐름 1.000, 자기회귀 0.998입니다.

</div>
</div>

---
layout: prism
heading: 흐름이 이기지 못한 이유 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- "흐름이 졌다"는 절반만 맞습니다. 표본 품질 축에서 졌고, 우도 축에서는 이겼습니다.

<div class="sub-item">

한 지표로 순위를 매기면 그 지표가 못 보는 축이 사라집니다. 계열을 고를 때의 첫 질문은 "내 응용의 산출물이 표본인가 밀도인가"입니다.

</div>

- 밀도가 산출물인 세 응용에서 흐름은 여전히 경쟁력이 있습니다.

<div class="sub-item">

변분 추론의 사후 근사: 대각 가우시안 $q_\phi(z\mid x)$ 대신 흐름을 씁니다. IAF는 표본화가 싸고 자기가 뽑은 표본의 밀도가 공짜입니다.

</div>

<div class="sub-item">

볼츠만 생성기: 볼츠만 분포 $p(x)\propto e^{-U(x)/(k_BT)}$에서 표본을 뽑을 때, 정확한 밀도가 있으면 중요도 가중으로 편향을 정확히 보정할 수 있습니다.

</div>

<div class="sub-item">

시뮬레이션 기반 추론: 우도를 계산할 수 없는 시뮬레이터의 사후분포를 흐름으로 근사합니다.

</div>

- 31장이 흐름을 되살렸습니다. 연속 시간 벡터장 $f_\theta(x,t)$를 최대우도 대신 미리 정한 확률 경로의 벡터장에 회귀시킵니다. 로그 행렬식이 학습에서 사라집니다.

---
layout: prism
heading: "연습: 대각합과 분산"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $A=\mathrm{diag}(1,-2)$, $h=0.1$입니다. $\log|\det(I+hA)|$와 $h\operatorname{tr}(A)$를 비교하세요. $\ln1.1\approx0.0953$, $\ln0.8\approx-0.2231$입니다.

- (b) $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$입니다. 라데마허 $v$와 표준정규 $v$에서 $v^\top Av$의 분산을 각각 구하세요. $A^2=\begin{pmatrix}1&8\\0&9\end{pmatrix}$입니다.

- (c&#41; (b)의 라데마허 추정량으로 표준편차를 0.5 아래로 낮추려면 표본이 몇 개 필요합니까?

- (d) 어떤 벡터장의 발산 $\operatorname{tr}(\partial f/\partial x)$가 어디서나 0이면 그 흐름을 따라 로그밀도는 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 대각합과 분산"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- (a) $\log(1.1)+\log(0.8)\approx-0.128$이고 $h\operatorname{tr}(A)=-0.1$입니다. 차이는 $O(h^2)$ 항입니다.

- (b) 라데마허: $(A_{12}+A_{21})^2=4$. 표준정규: $\lVert A\rVert_F^2+\operatorname{tr}(A^2)=14+10=24$. 대각 성분이 클수록 두 값의 차이가 벌어집니다.

- (c&#41; 분산이 $4/k\leq0.25$이어야 하므로 $k\geq16$입니다.

- (d) 변하지 않습니다. 해밀턴 흐름이 위상 공간의 밀도를 보존하는 리우빌 정리가 이 경우입니다. 연속 정규화 흐름은 발산이 0이 아닌 벡터장으로 밀도를 고쳐 나갑니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 연속 시간에서는 로그밀도의 변화율이 벡터장의 음의 발산입니다. 행렬식이 대각합이 되어 아키텍처 제약이 사라집니다.

- 대각합은 하친슨 추정량으로 역전파 한 번에 추정합니다. 분산이 기울기에 들어갑니다.

- 최대우도는 궤적을 곧게 만들지 않습니다. 운동 에너지 벌점이 그 시도였고, 31장이 처음부터 곧은 경로를 목표로 삼습니다.

- 흐름은 표본 품질 축에서 졌고, 밀도가 산출물인 응용에서는 남아 있습니다.

- 강의 뒤 읽기: 27.1–27.5절.

- 다음 주: 최소최대 게임, 판별자가 추정하는 것, 모드 붕괴(28.1–28.3절), 바서슈타인 GAN, 최적 수송, 안정화, 평가(28.4–28.7절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
