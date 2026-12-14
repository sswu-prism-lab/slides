---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 5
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">5주차: 신호 전파, 정규화, 잔차</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span class="text-gray-900 dark:text-gray-100">신호 전파, 정규화, 잔차</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">야코비안 스펙트럼과 등거리성 (7.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">혼돈의 가장자리와 최대 깊이 (7.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기울기 소실과 폭발 (7.6절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">배치 정규화는 왜 듣는가 (8.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정규화와 유효 학습률 (8.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">항등 경로와 기울기 (9.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">깊이의 연속 극한 (9.5절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 지난주(7.1절): 층을 지날 때 분산은 $n\,v\,g$배가 되고, 그 밑이 1에서 벗어나면 깊이의 지수로 증폭되었습니다.

- 지난주(7.2절): He 초기화는 2차 모멘트 하나를 보존했습니다. 야코비안 특잇값의 퍼짐은 붙잡지 못했습니다. A회차가 여기서 시작합니다.

- 지난주(5.3절): 역전파는 층마다 VJP 하나였습니다. 입력에서 출력까지의 야코비안 $J$가 순전파와 역전파를 함께 정합니다.

<div class="sub-item">

A회차는 초기화만으로 어디까지 갈 수 있는지를 끝까지 따라갑니다. B회차는 그 한계를 우회하는 두 부품, 정규화와 잔차 연결을 다룹니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 분산을 보존하는 초기화와 모든 방향을 보존하는 초기화는 어떻게 다릅니까?

- 초기화만으로 학습할 수 있는 깊이에 한계가 있습니까?

- 기울기 소실의 원인이 둘이라면 어떻게 구분합니까?

- 정규화 층 앞의 가중치에 가중치 감쇠를 걸면 무슨 일이 일어납니까?

- 잔차 연결은 기울기 문제의 어느 쪽을 풀고 어느 쪽을 남깁니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">야코비안 스펙트럼과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">혼돈의 가장자리와 최대 깊이</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 소실과 폭발</span></p>
</div>
</div>

---
layout: prism
heading: 야코비안 스펙트럼과 등거리성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 입력에서 출력까지의 야코비안. 식 (7.6):

$$
J=\frac{\partial h^{(L)}}{\partial h^{(0)}}=\prod_{l=1}^LD^{(l)}W^{(l)},\qquad D^{(l)}=\mathrm{diag}\big(\phi'(z^{(l)})\big)
$$

- [동역학적 등거리성(dynamical isometry)]{.hl}: $J$의 특잇값이 전부 1 근처에 모여 있는 상태.

- 분산 보존이 보장하는 것은 특잇값 제곱의 평균뿐입니다. 식 (7.7):

$$
\frac1n\mathbb{E}\big[\mathrm{tr}(J^\top J)\big]=\frac1n\mathbb{E}\Big[\sum_{i=1}^ns_i^2\Big]=1
$$

- 특잇값 하나가 $\sqrt n$이고 나머지가 0이어도 이 조건을 만족합니다. 그런 $J$는 방향 하나만 전달합니다.

- 가우시안 초기화에서는 $\log s$가 대략 $L$개 독립 항의 합이라 표준편차가 $\sqrt L$에 비례해 자랍니다.

---
layout: prism
heading: 야코비안 스펙트럼과 등거리성 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch07-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 7.4): 같은 보존 조건의 두 망. 가우시안 초기화는 깊이 64에서 특잇값이 여섯 자릿수에 걸쳐 퍼지고, 직교 초기화는 1 근처의 봉우리를 유지합니다.

- $\log s$의 표준편차: 가우시안 $2.33\to6.66$, 직교 + tanh $1.28\to2.62$.

- ReLU에서는 직교 초기화로도 안 됩니다. $D^{(l)}$이 좌표의 절반을 지우기 때문입니다. 살아남은 차원이 깊이 2에서 44%, 깊이 64에서 31%입니다.

- 이 계산은 모두 초기화 시점의 $J$에 대한 것입니다. 학습이 시작되면 무작위 행렬 가정이 무너집니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">야코비안 스펙트럼과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">혼돈의 가장자리와 최대 깊이</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 소실과 폭발</span></p>
</div>
</div>

---
layout: prism
heading: 혼돈의 가장자리 (1/3)
---

<div style="display:grid; grid-template-columns: 1.7fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 입력 둘을 넣고 그 관계를 따라갑니다. 평균장 극한(가중치 분산 $\sigma_w^2/n$, 편향 분산 $\sigma_b^2$)에서 상태는 길이 $q^{(l)}=\mathbb{E}[(z^{(l)})^2]$와 상관 $c^{(l)}$입니다.

$$
q^{(l+1)}=\sigma_w^2\,\mathbb{E}_{z\sim\mathcal{N}(0,1)}\big[\phi(\sqrt{q^{(l)}}z)^2\big]+\sigma_b^2
$$

$$
c^{(l+1)}=\frac{\sigma_w^2\,\mathbb{E}[\phi(u_a)\phi(u_b)]+\sigma_b^2}{q^{(l+1)}}
$$

- $c=1$은 언제나 고정점입니다. 그 안정성은 기울기가 정합니다. 식 (7.10):

$$
\chi=\frac{\partial c^{(l+1)}}{\partial c^{(l)}}\Big|_{c=1}=\sigma_w^2\,\mathbb{E}\big[\phi'(\sqrt{q^*}z)^2\big]
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch07-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 98%;" />

</div>
</div>

---
layout: prism
heading: 혼돈의 가장자리 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- $\chi<1$: [질서 상]{.hl}. $c=1$이 끌개라서 어떤 두 입력도 깊이가 쌓이면 같은 표현이 됩니다.

- $\chi>1$: [혼돈 상]{.hl}. 가까운 두 입력도 갈라집니다. 정보를 나르는 것은 경계 $\chi=1$, [혼돈의 가장자리]{.hl}뿐입니다.

- $\chi$는 지난주의 역방 증폭률 $n\,v\,\mathbb{E}[\phi'^2]$과 같은 양입니다. 기울기의 보존과 상관의 보존이 같은 조건입니다.

- (명제 7.4.1, 상관 길이) 질서 상에서 $\epsilon^{(l)}=c^{(l)}-1$은 $\epsilon^{(l+1)}\approx\chi\,\epsilon^{(l)}$이므로

$$
\epsilon^{(l)}\approx e^{-l/\xi}\,\epsilon^{(0)},\qquad \xi=-\frac{1}{\log\chi}
$$

- 깊이 $L\gg\xi$인 망은 입력쌍을 구분하는 정보를 잃습니다. 학습 가능한 최대 깊이 $\approx$ 상수 $\times\ \xi$. ReLU에서는 $\chi=\sigma_w^2/2$이고 $\chi=1$이 He 눈금입니다.

---
layout: prism
heading: 혼돈의 가장자리 (3/3)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch07-fig-4-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 7.6): 계산으로 그린 $\chi=1$ 곡선과, 폭 64 tanh 망의 깊이 50에서 잰 표현 상관의 전이 위치가 겹칩니다. 곡선의 한쪽은 $c^{(50)}=1.00$, 반대쪽은 0 근방입니다.

- 질서 상($\xi=2.7$)은 깊이 10에서 학습이 끊깁니다. 혼돈 쪽의 한계는 이 실험의 분해능으로 판정하지 못했습니다.

- 전제: 무한 폭, 정규화 층 없음, 잔차 없음. 현대 구조는 이것을 모두 어깁니다.

- 그래도 배우는 이유: 정규화와 잔차는 이 이론이 예측한 실패를 우회하려고 만든 부품입니다. 모듈 A에서 통계물리의 언어로 다시 나옵니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 상관 사상과 상관 길이"
---

<CorrMapPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">야코비안 스펙트럼과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">혼돈의 가장자리와 최대 깊이</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기울기 소실과 폭발</span></p>
</div>
</div>

---
layout: prism
heading: 기울기 소실과 폭발 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.08rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.85em;">

| | 원인 1: 활성 포화 | 원인 2: 가중치 스펙트럼 |
|---|---|---|
| 인자 | $D^{(l)}$의 $\phi'(z)<1$ | $W^{(l)}$의 특잇값이 1에서 벗어남 |
| 대표 | 시그모이드 $\phi'\leq\frac14$ | 초기화 눈금의 어긋남 |
| 진단 | 활성 히스토그램이 양 끝에 몰림 | 층별 기울기 노름의 로그가 직선 |
| 듣는 처방 | 활성 교체, 정규화 층 | 초기화, 정규화 |
| 안 듣는 처방 | 초기화 | 활성 교체 |

</div>

- 하나의 숫자로 읽으면 [리아푸노프 지수]{.hl}입니다. 식 (7.13):

$$
\lambda=\frac1L\log\Big\|\prod_{l=1}^LD^{(l)}W^{(l)}\Big\|\ \leq\ \frac1L\sum_{l=1}^L\log\big\|D^{(l)}W^{(l)}\big\|
$$

- $\lambda<0$이면 소실, $\lambda>0$이면 폭발입니다. 원인은 층별 항을 $\log\|D^{(l)}\|$과 $\log\|W^{(l)}\|$로 쪼개야 드러납니다.

---
layout: prism
heading: 기울기 소실과 폭발 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch07-fig-6-3.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 7.9): 포화만 있는 무대(시그모이드 + 보정된 초기화)와 스케일만 어긋난 무대(선형 활성)의 층별 기울기 노름 곡선은 거의 구분되지 않습니다.

- 분해하면 즉시 갈립니다. 교차 처방의 $2\times2$ 표에서 원인에 맞는 처방만 듣습니다.

- 기울기 클리핑은 증상을 다룹니다. 스펙트럼이 만든 큰 기울기를 매 걸음 잘라 낼 뿐 스펙트럼을 고치지 않습니다.

- 순환망에서는 같은 행렬이 반복 곱해져 상쇄가 없습니다. 다음 주에 다시 봅니다.

</div>
</div>

---
layout: prism
heading: "실험: 평균은 같고 폭이 다르다"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 128
def orth(n): q, r = np.linalg.qr(rng.normal(size=(n, n))); return q * np.sign(np.diag(r))
def logs_std(L, kind, act):
    J = np.eye(n); h = rng.normal(size=n)
    for l in range(L):
        W = orth(n) if kind == "orth" else rng.normal(size=(n, n)) / np.sqrt(n)
        if act == "relu": W = W * np.sqrt(2); z = W @ h; D = (z > 0).astype(float); h = z * D
        else: z = W @ h; D = np.ones(n); h = z
        J = (D[:, None] * W) @ J
    s = np.linalg.svd(J, compute_uv=False)
    return np.mean(s ** 2), np.std(np.log(np.maximum(s, 1e-12 * s.max())))
print("초기화 / 활성         깊이   특잇값 제곱의 평균   log s 의 표준편차")
for kind, act in [("gauss", "linear"), ("orth", "linear"), ("gauss", "relu"), ("orth", "relu")]:
    for L in [4, 16, 64]:
        m, sd = logs_std(L, kind, act)
        print(f"{kind:5s} / {act:6s}       {L:4d}      {m:10.3f}          {sd:8.2f}")
gh_x, gh_w = np.polynomial.hermite_e.hermegauss(80); gh_w = gh_w / gh_w.sum()
def chi_tanh(sw, sb):
    q = 1.0
    for _ in range(500): q = sw ** 2 * (gh_w @ np.tanh(np.sqrt(q) * gh_x) ** 2) + sb ** 2
    return sw ** 2 * (gh_w @ (1 - np.tanh(np.sqrt(q) * gh_x) ** 2) ** 2)
lo, hi = 0.8, 2.0
for _ in range(50): mid = (lo + hi) / 2; lo, hi = (mid, hi) if chi_tanh(mid, 0.05) < 1 else (lo, mid)
print(f"tanh, sigma_b = 0.05 에서 chi = 1 이 되는 sigma_w = {lo:.4f}  (책 7.3.4항의 값 1.1225)")
```

</PyRunner>

---
layout: prism
heading: "연습: 스펙트럼과 상관 길이"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $n=4$이고 특잇값이 $(2,0,0,0)$인 $J$와 $(1,1,1,1)$인 $J$가 있습니다. 식 (7.7)의 값을 각각 구하세요. 분산 보존은 두 경우를 구분합니까?

- (b) ReLU에서 $\chi$를 $\sigma_w$로 적고, $\chi=1$이 되는 $\sigma_w^2$을 구하세요. 지난주의 어느 초기화와 같습니까?

- (c&#41; $\chi=0.85$와 $\chi=0.95$에서 상관 길이 $\xi$를 구하세요. $\ln0.85\approx-0.163$, $\ln0.95\approx-0.051$입니다. 학습 가능 깊이를 $\xi$의 2–6배로 어림하면 각각 어떤 깊이 예산이 나옵니까?

- (d) 깊은 시그모이드 망에서 기울기가 층마다 약 $\frac14$배로 줄어듭니다. 초기화 눈금을 조정하면 고쳐집니까? 무엇을 먼저 확인합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 스펙트럼과 상관 길이"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 둘 다 $\frac14\sum s_i^2=1$입니다. 구분하지 못합니다. 앞의 것은 방향 셋을 지웁니다.

- (b) $\mathbb{E}[\phi'^2]=\frac12$이므로 $\chi=\sigma_w^2/2$이고 $\sigma_w^2=2$입니다. 팬인 He와 같은 눈금입니다.

- (c&#41; $\xi=1/0.163\approx6.1$과 $1/0.051\approx19.5$입니다. 깊이 예산은 약 12–37층과 39–117층입니다. $\chi$가 0.1 다를 뿐인데 세 배 차이입니다.

- (d) 원인 1(포화)이면 초기화로 고쳐지지 않습니다. 활성 히스토그램을 먼저 봅니다. 양 끝에 몰려 있으면 활성을 바꾸거나 정규화 층을 넣습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 분산 보존은 특잇값 제곱의 평균만 붙잡습니다. 가우시안 초기화의 특잇값은 깊이와 함께 퍼지고, ReLU에서는 직교 초기화로도 등거리성에 이르지 못합니다.

- 초기화 평면에는 $\chi=1$이라는 경계가 있고, 경계에서 멀수록 상관 길이 $\xi$가 짧아 깊이 예산이 줄어듭니다.

- 기울기 소실의 원인은 포화와 스펙트럼 둘이고 처방이 다릅니다. 증상만으로는 구분되지 않습니다.

- 여기까지가 초기화만으로 할 수 있는 일입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">5주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">정규화와 잔차: 유효 학습률, 항등 경로, 연속 극한</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">배치 정규화는 왜 듣는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화와 유효 학습률</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">항등 경로와 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">깊이의 연속 극한</span></p>
</div>
</div>

---
layout: prism
heading: 배치 정규화는 왜 듣는가
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch08-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 원 논문의 설명은 [내부 공변량 변화]{.hl}였습니다. 앞 층이 바뀌면 뒤 층의 입력 분포가 움직이고, 정규화가 그것을 고정한다는 것입니다.

- 반증 실험: 정규화 뒤에 스텝마다 새로 뽑은 이동과 스케일을 주입해 분포를 다시 흔듭니다. 실습(그림 8.3)에서 150스텝 손실은 정규화 없음 0.552, 정규화 0.063, 정규화 + 잡음 0.105입니다.

- 분포 변화 지표는 잡음 판이 가장 큰데(0.547) 속도는 유지됩니다. 원인으로 지목된 양만 되살리고 결과는 유지한 개입입니다.

- 대안: 손실 지형의 평활화, 유효 학습률의 조절. 합의된 단일 설명은 아직 없습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 정규화는 왜 듣는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정규화와 유효 학습률</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">항등 경로와 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">깊이의 연속 극한</span></p>
</div>
</div>

---
layout: prism
heading: 정규화와 유효 학습률 (1/3)
---

<div style="display:grid; grid-template-columns: 1.7fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (명제 8.5.1) $\mathrm{N}(u)=(u-\mu(u))/\sigma(u)$이면 임의의 $c>0$에 대해 $\mathrm{N}(cWx)=\mathrm{N}(Wx)$입니다. 정규화 앞 가중치는 방향만 함수를 정합니다.

- (명제 8.5.2) $f(cw)=f(w)$이면. 식 (8.7):

$$
\langle\nabla f(w),w\rangle=0,\qquad \nabla f(cw)=\frac1c\nabla f(w)
$$

- $f(cw)=f(w)$를 $c$로 미분하면 첫째, $w$로 미분하면 둘째입니다. 기울기는 언제나 가중치에 수직이고, 크기는 노름에 반비례합니다.

- (명제 8.5.3) 한 스텝이 한 일은 방향이 돈 각도입니다. 식 (8.8):

$$
\angle(w,w')\approx\frac{\eta\,\|\nabla f(w)\|}{\|w\|}=\frac{\eta}{\|w\|^2}\,\|\nabla f(\hat w)\|
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch08-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: 정규화와 유효 학습률 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- 스케일 불변 파라미터의 [유효 학습률(effective learning rate)]{.hl}은 $\eta/\|w\|^2$입니다. 학습은 $\mathbb{R}^d$가 아니라 단위 구면 위의 최적화이고, 노름은 보폭만 정하는 잉여 좌표입니다.

- 함의 셋:

    - 갱신이 수직이므로 $\|w'\|^2=\|w\|^2+\eta^2\|\nabla f\|^2$입니다. 노름은 자라기만 하고 실제 보폭은 줄어듭니다. 아무도 설정하지 않은 학습률 감쇠입니다.

    - 초기화를 두 배로 키우면 초기 유효 학습률이 4분의 1입니다. 정규화가 들어오면 초기화 눈금이 학습률을 정합니다.

    - 가중치 감쇠는 $\|w\|$를 줄여 유효 학습률을 올립니다. 이 파라미터에 대한 L2는 정칙화가 아니라 학습률 손잡이입니다.

- (예제 8.5.1) $\|w\|=2$, $\|\nabla f(\hat w)\|=1$, $\eta=0.1$이면 한 스텝의 각도는 $0.1/4=0.025$ 라디안(약 $1.43^\circ$)입니다. $\|w\|=8$에서 같은 각도를 얻으려면 $\eta=1.6$입니다.

- 분류 머리, $\gamma$와 $\beta$, 정규화가 없는 층에서는 L2가 여전히 통상의 정칙화입니다.

---
layout: prism
heading: 정규화와 유효 학습률 (3/3)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch08-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 8.9): 항등식의 수치 확인. 직교성의 코사인 $3\times10^{-12}$, 스케일 법칙은 네 값 모두 $1.000000$입니다.

- 감쇠가 0이면 노름이 $1.78$에서 $5.57$로 단조 증가하고, $\eta$를 고정했는데도 유효 학습률이 열 배 가까이 줄어듭니다.

- $\eta$와 $\lambda$를 따로 훑은 열두 판을 $\sqrt{\eta\lambda}$에 대해 찍으면 한 줄에 모입니다(로그–로그 상관 0.914, 기울기 1.147, 이론 1). 두 손잡이는 곱으로 작용합니다.

- 감쇠 없이 학습이 멈추는 것은 수렴처럼 보입니다. 구분하려면 $\|\nabla f(\hat w)\|$를 봅니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 노름이 정하는 보폭"
---

<EffLrPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 정규화는 왜 듣는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화와 유효 학습률</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">항등 경로와 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">깊이의 연속 극한</span></p>
</div>
</div>

---
layout: prism
heading: 항등 경로와 기울기 (1/2)
---

<div style="display:grid; grid-template-columns: 1.7fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (명제 9.2.1, 항등 항의 생존) 잔차 블록 $x_{\ell+1}=x_\ell+f_\ell(x_\ell)$, $J_\ell=\partial f_\ell/\partial x_\ell$이면. 식 (9.2):

$$
\frac{\partial x_L}{\partial x_0}=\prod_{\ell=L-1}^{0}(I+J_\ell)=I+\sum_\ell J_\ell+\sum_{\ell<m}J_mJ_\ell+\cdots
$$

- 모든 $J_\ell$이 0이어도 기울기는 죽지 않습니다. 평범한 망은 $\prod J_\ell$이고 $\|J_\ell\|\leq\sigma<1$이면 $\sigma^L$으로 사라집니다.

- 전개의 각 항이 [경로]{.hl}입니다. 블록마다 $I$ 또는 $J_\ell$을 고르므로 $2^L$개, 길이 $k$인 것이 $\binom Lk$개이고 총 기여는 $\binom Lk\sigma^k$ 규모입니다.

- 경로 수는 늘고 경로의 크기는 줄어듭니다. 기여의 최대는 $k^*\approx L\sigma/(1+\sigma)$ 근처입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch09-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 94%;" />

</div>
</div>

---
layout: prism
heading: 항등 경로와 기울기 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch09-fig-2-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 항등 항은 하한을 주고 상한은 주지 않습니다. 무작위 야코비안에서 $\mathbb{E}\|(I+J)v\|^2=(1+\sigma^2)\|v\|^2$이므로 증폭률은 $(1+\sigma^2)^{L/2}$입니다.

- 실습(그림 9.4): $\sigma=0.3$, $L=64$에서 잔차 사슬 14.9(이론 15.8), 평범한 사슬 $1.87\times10^{-34}$. 깊이 24에서 기여 가중 평균 경로 길이는 7.83입니다.

- 잔차 연결은 소실을 구조적으로 막고, 폭발은 막지 못하며 오히려 조장합니다. 분기에 $\alpha$를 곱해 $x+\alpha f(x)$, $\alpha\sim1/\sqrt L$로 둡니다.

- Pre-LN에서는 이 분석이 그대로 유효합니다. Post-LN은 항등 경로에 정규화가 끼어 논증이 성립하지 않습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 경로의 수와 경로의 크기"
---

<ResPathPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배치 정규화는 왜 듣는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화와 유효 학습률</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">항등 경로와 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">깊이의 연속 극한</span></p>
</div>
</div>

---
layout: prism
heading: 깊이의 연속 극한
---

<div style="display:grid; grid-template-columns: 2.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- $x_{\ell+1}=x_\ell+h\,f(x_\ell,\theta_\ell)$는 오일러 방법의 한 스텝이고, $h\to0$의 극한이 [신경 상미분방정식]{.hl}입니다. 식 (9.4):

$$
\frac{\mathrm{d}x(t)}{\mathrm{d}t}=f\big(x(t),t,\theta\big),\qquad x(0)=x_\text{입력}
$$

- 조건: 파라미터가 층을 따라 매끄럽고 $f$가 립시츠 연속.

- (명제 9.5.1) 해가 유일하므로 서로 다른 궤적은 만나지 않습니다. 흐름 $x(0)\mapsto x(T)$는 위상동형입니다.

- 1차원 흐름은 $x\mapsto-x$를 만들 수 없고, 한 차원을 더 주면 회전으로 가능합니다(차원 증강). 잔차망에는 이 제약이 없습니다.

- 실습(그림 9.8): 적응 솔버의 함수 평가 횟수가 학습 중 $55.2\to114.0$으로 늡니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch09-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 74%;" />

</div>
</div>

---
layout: prism
heading: "실험: 수직인 기울기, 살아남는 항등 항"
---

<PyRunner>

```python
import numpy as np
from math import comb
rng = np.random.default_rng(0); d_ = 20; X = rng.normal(size=(256, d_)); t = np.sign(X[:, 0])
def f(w):                                                # 정규화 앞 가중치: 출력을 표준화한 뒤 손실
    u = X @ w; return np.mean((u / u.std() - t) ** 2)
def grad(w, e=1e-6): return np.array([(f(w + e * u) - f(w - e * u)) / (2 * e) for u in np.eye(d_)])
w = rng.normal(size=d_); g = grad(w)
print(f"f(w) = {f(w):.6f},  f(10 w) = {f(10 * w):.6f}")
print(f"cos(grad, w) = {g @ w / np.linalg.norm(g) / np.linalg.norm(w):.1e}")
ratios = [float(c * np.linalg.norm(grad(c * w)) / np.linalg.norm(g)) for c in [0.5, 2, 4]]
print("c ||grad f(cw)|| / ||grad f(w)|| :", [round(r, 4) for r in ratios])
for lam in [0.0, 0.05]:
    w = rng.normal(size=d_) * 0.3; norms = []
    for step in range(300): w = w - 0.3 * (grad(w) + lam * w); norms.append(np.linalg.norm(w))
    e0, e1 = 0.3 / norms[0] ** 2, 0.3 / norms[-1] ** 2
    print(f"감쇠 {lam}: ||w|| 는 {norms[0]:.2f} → {norms[-1]:.2f},  유효 학습률 eta/||w||^2 는 {e0:.3f} → {e1:.3f}")
n, L, sig = 200, 64, 0.3; v = rng.normal(size=n); v /= np.linalg.norm(v); a, b = v.copy(), v.copy()
for l in range(L):
    Jl = rng.normal(size=(n, n)) * sig / np.sqrt(n); a = a + Jl @ a; b = Jl @ b
th = (1 + sig ** 2) ** (L / 2)
print(f"깊이 64, sigma 0.3: 잔차 사슬 {np.linalg.norm(a):.1f} (이론 {th:.1f}),  평범한 사슬 {np.linalg.norm(b):.1e}")
paths = [round(comb(6, k) * 0.4 ** k, 3) for k in range(7)]
print("L = 6, sigma = 0.4 의 길이별 기여:", paths, " 합", round(1.4 ** 6, 2))
```

</PyRunner>

---
layout: prism
heading: "연습: 유효 학습률과 경로"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 스케일 불변 파라미터가 $\|w\|=2$, $\|\nabla f(\hat w)\|=1$, $\eta=0.1$입니다. 한 스텝의 각도는 얼마입니까? 초기화를 두 배($\|w\|=4$)로 했다면 같은 각도를 위해 $\eta$를 얼마로 해야 합니까?

- (b) 위 설정에서 감쇠 없이 한 스텝 뒤의 $\|w'\|$을 구하세요. 노름은 줄어들 수 있습니까?

- (c&#41; $L=6$인 잔차 사슬에서 $\|J_\ell\|=\sigma=0.4$입니다. 길이 $k=0,1,2,3$인 경로의 총 기여 $\binom6k\sigma^k$를 구하고, 가장 긴 경로 하나의 크기와 견주세요.

- (d) 무작위 야코비안이면 위 사슬의 증폭률 $(1+\sigma^2)^{L/2}$는 얼마입니까? 분기에 $\alpha=1/\sqrt L$을 곱하면 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 유효 학습률과 경로"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $0.1/2^2=0.025$ 라디안입니다. $\eta/\|w\|^2$가 같아야 하므로 $\eta=0.4$입니다. 노름 2배에 학습률 4배입니다.

- (b) 기울기 크기는 $\|\nabla f(w)\|=\frac12$이고 갱신이 수직이므로 $\|w'\|=\sqrt{4+0.05^2}\approx2.0006$입니다. 감쇠가 없으면 노름은 줄어들 수 없습니다.

- (c&#41; $1,\ 2.4,\ 2.4,\ 1.28$입니다. 길이 1과 2가 지배합니다. 길이 6인 경로는 $0.4^6\approx0.004$로, 평범한 망에 남는 전부입니다.

- (d) $1.16^3\approx1.56$입니다. $\alpha^2\sigma^2=0.16/6\approx0.027$이므로 $1.027^3\approx1.08$입니다. 깊이가 커져도 $(1+\sigma^2/L)^{L/2}\to e^{\sigma^2/2}$로 유계입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 배치 정규화의 원래 설명은 개입 실험으로 반증되었습니다. 성능 주장과 설명 주장을 분리해 읽습니다.

- 정규화 앞 가중치는 스케일 불변이고, 유효 학습률은 $\eta/\|w\|^2$입니다. 이 파라미터에서 가중치 감쇠는 학습률 손잡이입니다.

- 잔차 연결은 항등 경로로 소실을 막고 폭발은 남깁니다. 스케일링이 상한을 정합니다. 연속 극한은 가역성을 주고 궤적의 교차를 금합니다.

- 강의 뒤 읽기: 7.3, 7.4, 7.6절, 8.2, 8.5절, 9.2, 9.5절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

7.5, 7.7절, 8.1, 8.3, 8.4, 8.6–8.8절, 9.1, 9.3, 9.4, 9.6, 9.7절은 읽기로 넘깁니다. 8.6절(가중치 정규화와 노름 성장)은 오늘의 8.5절과 바로 이어집니다.

</div>

- 다음 주: 정칙화, 합성곱과 순환. 드롭아웃과 AdamW, 평행이동 등변, 순환망의 기울기를 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
