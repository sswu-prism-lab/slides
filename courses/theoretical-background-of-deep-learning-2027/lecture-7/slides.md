---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 7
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">7주차: 어텐션과 트랜스포머</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span class="text-gray-900 dark:text-gray-100">어텐션과 트랜스포머</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">질의·키·값: 미분 가능한 소프트 검색 (13.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스케일 인자 √d의 정체 (13.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">다중 헤드는 무엇을 나누는가 (13.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위치 정보 (13.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">인과 마스킹 (13.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">트랜스포머 블록 해부 (13.8절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">어텐션 가중치는 설명이 아니다 (13.11절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 지난주(11.8절): 가중치가 상대 위치만의 함수로 고정된 어텐션이 합성곱이었습니다. 오늘은 그 가중치를 내용에서 계산합니다.

- 지난주(12.3절): 순환망에서는 먼 과거의 기여가 같은 행렬의 반복 곱에 묻혔습니다. 어텐션은 모든 위치를 한 걸음에 봅니다.

- 2주차(2.4절): 소프트맥스의 야코비안은 $\mathrm{diag}(p)-pp^\top$이고, 온도가 낮으면 원-핫으로 갔습니다. $\sqrt d$ 스케일이 이 야코비안을 지킵니다.

- 5주차(9.2절): 항등 경로에 아무것도 두지 않아야 했습니다. 트랜스포머 블록의 배선이 그 규칙을 따릅니다.

<div class="sub-item">

오늘의 블록에는 새 부품이 어텐션 하나뿐입니다. 나머지는 2부에서 만난 것들입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 어텐션이 "검색"이라면 무엇을 무엇으로 찾고 무엇을 돌려줍니까?

- $\sqrt d$로 나누지 않으면 무엇이 잘못됩니까?

- 헤드를 늘리면 무엇이 늘어나고 무엇이 줄어듭니까?

- 순서를 모르는 연산에 순서를 어떻게 알려 줍니까?

- 어텐션 지도를 보고 "모델이 이 단어를 보고 예측했다"고 말할 수 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">질의·키·값: 소프트 검색</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스케일 인자 √d</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">다중 헤드</span></p>
</div>
</div>

---
layout: prism
heading: 질의·키·값 (1/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 딕셔너리 검색은 질의 $q$와 일치하는 키의 값을 돌려줍니다. 일치를 유사도의 최댓값으로 느슨하게 하면 $v_{j^*}$, $j^*=\arg\max_jq^\top k_j$인데 미분할 수 없습니다. 소프트맥스로 완화합니다.

- (정의 13.1.1) [스케일 내적 어텐션]{.hl}. 식 (13.1):

$$
\mathrm{Attn}=\sum_{j=1}^T\alpha_jv_j,\qquad \alpha_j=\frac{\exp(q^\top k_j/\sqrt d)}{\sum_{j'}\exp(q^\top k_{j'}/\sqrt d)}
$$

- [자기 어텐션]{.hl}은 셋을 같은 입력 $X\in\mathbb{R}^{T\times d}$에서 얻습니다. 식 (13.2):

$$
Q=XW_Q,\ K=XW_K,\ V=XW_V,\quad Y=\mathrm{softmax}\Big(\frac{QK^\top}{\sqrt d}\Big)V
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 질의·키·값 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정리 13.1.1, 순열 등변성) 임의의 순열 행렬 $P$에 대해 $\mathrm{SA}(PX)=P\,\mathrm{SA}(X)$.

- 증명: $Q'=PQ$, $K'=PK$, $V'=PV$이므로 점수 행렬은 $E'=PEP^\top$입니다. 행 소프트맥스는 행과 열의 재배열과 교환되므로

$$
Y'=\mathrm{softmax}(PEP^\top)\,PV=P\,\mathrm{softmax}(E)\,P^\top PV=PY
$$

- 자기 어텐션은 입력을 열이 아니라 집합으로 다룹니다. "세 번째 토큰"이라는 개념이 연산에 없습니다. 순서 정보는 전부 위치 부호화에서 옵니다.

- 커널 회귀의 나다라야–왓슨 추정량 $\hat m(x)=\sum_j\frac{\mathcal{K}(x,x_j)}{\sum_{j'}\mathcal{K}(x,x_{j'})}y_j$와 같은 꼴입니다. 표본 위치가 키, 표본 값이 값입니다. 어텐션은 커널을 학습하고, $W_Q\neq W_K$로 비대칭이 된 평활기입니다.

- 세 사영의 분업: $W_Q$와 $W_K$는 소프트맥스 안에만 나옵니다(어디를 볼지). $W_V$는 밖에만 나옵니다(무엇을 가져올지).

---
layout: prism
heading: "질의·키·값 (3/3): 손계산"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.9rem; }
</style>

- (예제 13.1.1) $d=2$, $T=3$, 사영은 항등, $x_1=(1,0)$, $x_2=(0,1)$, $x_3=(1,1)$. 위치 3의 질의 $q_3=(1,1)$:

<div style="margin: 0.3rem auto 0 auto; width: 62%; font-size: 0.88em;">

| | $j=1$ | $j=2$ | $j=3$ |
|---|---|---|---|
| 내적 $q_3^\top k_j$ | 1 | 1 | 2 |
| 점수 (÷$\sqrt2$) | 0.707 | 0.707 | 1.414 |
| 지수 | 2.028 | 2.028 | 4.113 |
| 가중치 $\alpha_{3j}$ | 0.248 | 0.248 | 0.503 |

</div>

- 출력은 $y_3=0.248\,(1,0)+0.248\,(0,1)+0.503\,(1,1)\approx(0.752,\ 0.752)$입니다.

- $x_3$은 $x_1$, $x_2$와 내적이 같으므로 두 가중치가 같습니다. 어텐션은 내용의 유사도만 봅니다.

- $x_1$과 $x_2$의 순서를 바꿔도 $y_3$은 그대로입니다. 순열 등변성의 숫자판입니다.

---
layout: prism
heading: "플레이그라운드: 질의를 돌리면 가중치가 움직인다"
---

<SoftLookupPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질의·키·값: 소프트 검색</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">스케일 인자 √d</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">다중 헤드</span></p>
</div>
</div>

---
layout: prism
heading: 스케일 인자 √d (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (명제 13.2.1) $q,k\in\mathbb{R}^d$의 성분이 독립이고 평균 0, 분산 1이면

$$
\mathbb{E}[q^\top k]=0,\qquad \mathrm{Var}[q^\top k]=\sum_{i=1}^d\mathbb{E}[q_i^2]\,\mathbb{E}[k_i^2]=d
$$

- $\sqrt d$로 나누면 로짓의 분산이 1입니다. 4주차의 초기화와 같은 종류의 분산 관리입니다.

- 나누지 않으면 소프트맥스가 포화합니다. $p$가 원-핫이면 야코비안 $\mathrm{diag}(p)-pp^\top$이 0 행렬이고 기울기가 사라집니다.

- (예제 13.2.1) $d=64$이면 $\sigma=8$. 로짓 둘이 $+8$과 $-8$이면 $\alpha_1\approx1-1.1\times10^{-7}$이고 야코비안의 크기는 $\alpha_1(1-\alpha_1)\approx1.1\times10^{-7}$입니다. $\sqrt{64}$로 나누면 로짓이 $\pm1$, $\alpha_1\approx0.881$, 야코비안 크기 $0.105$입니다.

- 가정은 초기화 시점의 것입니다. 학습 중 $\|q\|\|k\|$가 자라면 다시 포화합니다(질의·키 정규화의 동기).

---
layout: prism
heading: 스케일 인자 √d (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-fig-2-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 13.3): 스케일 없는 어텐션의 초기 엔트로피는 $d$가 커질수록 0으로 붕괴합니다($d=1024$에서 0.02). 스케일이 있으면 $d$와 무관합니다.

- 야코비안의 학습 가능 질량 $\sum_j\alpha_j(1-\alpha_j)$가 0.8대에서 $10^{-2}$로 무너집니다.

- 파라미터 기울기의 원시 노름은 진단 지표가 못 됩니다. $1/\sqrt d$가 노름에 섞여 포화로 죽어 가는 쪽이 오히려 커 보일 수 있습니다. 야코비안 질량을 봅니다.

- 문맥 길이 $T$가 늘어도 같은 일이 반대로 일어납니다. 후보가 늘면 같은 로짓 분포에서 질량이 옅어집니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 차원이 커지면 소프트맥스가 포화한다"
---

<LogitScalePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질의·키·값: 소프트 검색</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스케일 인자 √d</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">다중 헤드</span></p>
</div>
</div>

---
layout: prism
heading: 다중 헤드 (1/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 13.3.1) $d_h=d/h$. 헤드 $i$마다 사영 $W_Q^{(i)},W_K^{(i)},W_V^{(i)}\in\mathbb{R}^{d\times d_h}$로

$$
Z^{(i)}=\mathrm{softmax}\Big(\frac{(XW_Q^{(i)})(XW_K^{(i)})^\top}{\sqrt{d_h}}\Big)XW_V^{(i)}
$$

- 이어 붙여 $W_O\in\mathbb{R}^{d\times d}$를 지납니다: $\mathrm{MHA}(X)=[Z^{(1)};\cdots;Z^{(h)}]W_O$.

- 파라미터: 헤드마다 $3dd_h$, 합쳐 $3d^2$, 출력 사영 $d^2$. 총 $4d^2$으로 헤드 수와 무관합니다.

- 대가: 헤드의 주소 규칙 $A^{(i)}=W_Q^{(i)}W_K^{(i)\top}$의 계수가 $d_h$를 넘지 못합니다. 헤드를 늘리면 검색의 수가 늘고 검색 하나의 계수가 줄어듭니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 다중 헤드 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (예제 13.3.1) $d=512$: $h=1,8,64,512$이면 $d_h$와 계수 상한이 $512,64,8,1$. 총 파라미터는 $4d^2\approx1.05\times10^6$으로 같습니다.

- 실습(그림 13.5): 헤드의 한계 기여는 극단적으로 불균등합니다. 여덟 가운데 셋을 지울 때까지 정확도가 $1.00\to0.93$이고, 그 뒤는 절벽입니다.

- 패턴 상관이 높은, 서로를 대체할 수 있는 헤드 무리가 있습니다.

- "헤드 7은 구문을 담당한다"는 식의 서술은 대개 과잉 해석입니다. 제거하면 그 기능이 선택적으로 무너지는지, 시드를 바꿔도 재현되는지를 확인해야 합니다.

</div>
</div>

---
layout: prism
heading: "실험: 등변성, 로짓의 분산, 주소 규칙의 계수"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def softmax(E):
    P = np.exp(E - E.max(axis=-1, keepdims=True)); return P / P.sum(axis=-1, keepdims=True)
def sa(X, WQ, WK, WV): return softmax((X @ WQ) @ (X @ WK).T / np.sqrt(WQ.shape[1])) @ (X @ WV)
X = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]); I = np.eye(2)
a3 = softmax(X @ X.T / np.sqrt(2))[2]
print("예제 13.1.1  alpha_3 =", np.round(a3, 3), "  y_3 =", np.round(sa(X, I, I, I)[2], 3))
T, d = 10, 16; X = rng.normal(size=(T, d))
WQ, WK, WV = (rng.normal(size=(d, d)) / np.sqrt(d) for _ in range(3))
perm = rng.permutation(T); pos = rng.normal(size=(T, d))
e1 = np.abs(sa(X[perm], WQ, WK, WV) - sa(X, WQ, WK, WV)[perm]).max()
e2 = np.abs(sa(X[perm] + pos, WQ, WK, WV) - sa(X + pos, WQ, WK, WV)[perm]).max()
print(f"|SA(PX) - P SA(X)| 의 최댓값: {e1:.1e}   위치 부호화를 더하면: {e2:.2f}")
print("d      로짓 표준편차   엔트로피(스케일 없음 / 있음)   야코비안 질량(없음 / 있음)   [T = 32]")
for d in [16, 64, 256, 1024]:
    q = rng.normal(size=(400, d)); k = rng.normal(size=(32, d)); E = q @ k.T; out = []
    for sc in [1.0, np.sqrt(d)]:
        a = softmax(E / sc); out += [-(a * np.log(a + 1e-300)).sum(1).mean(), (a * (1 - a)).sum(1).mean()]
    h0, j0, h1, j1 = out
    print(f"{d:5d}     {E.std():6.2f}          {h0:5.2f} / {h1:5.2f}                  {j0:6.3f} / {j1:5.3f}")
d, h = 64, 8; dh = d // h
A = rng.normal(size=(d, dh)) @ rng.normal(size=(d, dh)).T
print(f"d = {d}, h = {h}: 헤드 하나의 주소 규칙 W_Q W_K^T 의 계수 = {np.linalg.matrix_rank(A)} (상한 d_h = {dh}),",
      f"총 파라미터 4 d^2 = {h * 3 * d * dh + d * d}")
```

</PyRunner>

---
layout: prism
heading: "연습: 어텐션을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 예제 13.1.1의 입력에서 사영을 $W_Q=I$, $W_K=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $W_V=2I$로 바꿉니다(행벡터에 오른쪽에서 곱합니다). 키 $k_j=x_jW_K$와 위치 3의 내적 $q_3^\top k_j$를 구하세요. 어느 위치가 가장 큰 가중치를 받습니까?

- (b) 위 내적을 $\sqrt2$로 나눈 점수의 지수가 $4.113$, $2.028$, $8.342$입니다. 가중치와 출력 $y_3$을 구하세요.

- (c&#41; 성분 분산이 1일 때 $d=256$과 $d=1024$에서 스케일하지 않은 로짓의 표준편차는 얼마입니까?

- (d) $d=768$, $h=12$입니다. 헤드당 차원, 주소 규칙의 계수 상한, 어텐션 층의 총 파라미터 수를 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 어텐션을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $k_1=(1,1)$, $k_2=(0,1)$, $k_3=(1,2)$이고 내적은 $2,\ 1,\ 3$입니다. 위치 3이 가장 크고, $x_1$과 $x_2$가 이제 다른 가중치를 받습니다. $W_Q\neq W_K$가 대칭을 깼습니다.

- (b) 합이 $14.483$이므로 $\alpha\approx(0.284,\ 0.140,\ 0.576)$입니다. $y_3=2\,[0.284\,(1,0)+0.140\,(0,1)+0.576\,(1,1)]\approx(1.72,\ 1.43)$입니다.

- (c&#41; $\sqrt{256}=16$과 $\sqrt{1024}=32$입니다. $\pm16$의 두 로짓이면 $\alpha(1-\alpha)\approx e^{-32}$입니다.

- (d) $d_h=64$, 계수 상한 64, $4d^2\approx2.36\times10^6$개입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 어텐션은 $\arg\max$ 검색의 소프트맥스 완화입니다. 질의와 키가 어디를 볼지, 값이 무엇을 가져올지를 정합니다.

- 자기 어텐션은 순열 등변입니다. 순서를 모릅니다.

- $\sqrt d$는 로짓의 분산을 1로 맞추는 초기화 시점의 분산 관리입니다. 없으면 소프트맥스의 야코비안이 무너집니다.

- 다중 헤드는 같은 $4d^2$ 예산을 계수 $d/h$짜리 검색 $h$개로 나눕니다. 헤드의 역할은 제거 실험으로 확인합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">7주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">트랜스포머: 위치, 마스크, 블록, 어텐션 지도의 해석</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">위치 정보</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인과 마스킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">트랜스포머 블록 해부</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">어텐션 가중치는 설명이 아니다</span></p>
</div>
</div>

---
layout: prism
heading: 위치 정보 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 설계의 두 축: 어디에 개입하는가(입력 임베딩, 어텐션 로짓), 무엇의 함수인가(절대 위치 $t$, 상대 변위 $t-s$).

- [사인 부호화]{.hl}: $p_t[2l]=\sin(\omega_lt)$, $p_t[2l+1]=\cos(\omega_lt)$, $\omega_l=10000^{-2l/d}$. (정리 13.4.1) $t$와 무관한 $M_\Delta$가 있어 $p_{t+\Delta}=M_\Delta p_t$입니다. 덧셈 정리에서 블록마다 회전 $R_l(\Delta)$입니다.

- [회전 부호화(RoPE)]{.hl}는 더하지 않고 돌립니다. $R(t)=\mathrm{diag}(R_0(t),\ldots,R_{d/2-1}(t))$로

$$
\tilde q_t=R(t)\,q_t,\qquad \tilde k_s=R(s)\,k_s
$$

- (정리 13.4.2) 회전 행렬은 직교이고 각도가 더해지므로

$$
\tilde q_t^\top\tilde k_s=q^\top R(t)^\top R(s)\,k=q^\top R(s-t)\,k
$$

- 로짓은 상대 변위만의 함수입니다. 근사가 아니라 항등식이고, 각 토큰의 $\tilde q,\tilde k$는 자기 위치만 알면 만들 수 있습니다.

- [ALiBi]{.hl}는 로짓에 거리 벌점을 더합니다: $e_{ts}=q_t^\top k_s/\sqrt{d_h}-m_i(t-s)$. 헤드별 $m_i$는 고정된 기하수열입니다.

---
layout: prism
heading: 위치 정보 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-fig-4-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (예제 13.4.1) $d=8$이면 블록 넷의 파장 $2\pi/\omega_l$이 $6.28$, $62.8$, $628$, $6283$입니다. 기하급수로 벌어지는 다중 해상도 자입니다.

- 실습(그림 13.6): 길이 48에서 학습하고 8배 길이까지 평가. 절대 손실은 RoPE가 전 구간 최저, 열화 배율은 ALiBi가 최소($\times1.1$), 사인 부호화는 $\times6.6$입니다.

- 순위가 잣대에 따라 다릅니다.

- 예비 실험의 과제는 고정 오프셋 복사라는 위치 지름길을 허용해 네 방식이 모두 무너졌습니다. 외삽 실험은 과제부터 검사합니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 회전하면 상대 위치만 남는다"
---

<RopePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위치 정보</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">인과 마스킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">트랜스포머 블록 해부</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">어텐션 가중치는 설명이 아니다</span></p>
</div>
</div>

---
layout: prism
heading: 인과 마스킹
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-fig-5-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (정의 13.5.1) 로짓에 $M_{ts}=0\ (s\leq t)$, $-\infty\ (s>t)$를 더합니다. 미래의 가중치는 정확히 0입니다.

- 위치 $t$의 출력이 $x_1,\ldots,x_t$만의 함수이므로 한 번의 순전파로 $T$개 위치의 손실을 모두 얻습니다. 하삼각은 $T$개의 접두 문제를 포갠 것입니다.

- 실습(그림 13.7): 마스크를 빠뜨리면 학습 손실이 0.001로, 데이터의 하한 1.21 아래입니다. 인과 조건으로 채점하면 6.2입니다. 손실을 낮추는 버그는 늦게 발견됩니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위치 정보</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인과 마스킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">트랜스포머 블록 해부</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">어텐션 가중치는 설명이 아니다</span></p>
</div>
</div>

---
layout: prism
heading: 트랜스포머 블록 해부 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- Pre-LN 블록. 식 (13.11):

$$
\begin{aligned}
x&\leftarrow x+\mathrm{MHA}(\mathrm{LN}(x))\\
x&\leftarrow x+W_2\,\phi(W_1\mathrm{LN}(x)+b_1)+b_2
\end{aligned}
$$

- 새 부품이 없습니다. 잔차 연결(9장)이 항등 통로를, 층 정규화(8장)가 부품 입력의 스케일을 맡습니다. 정규화가 가지 안쪽에 있어 통로는 항등으로 남습니다.

- 어텐션은 토큰 사이를 섞고, MLP는 채널 사이를 섞습니다. MLP는 위치마다 독립이고 동일하게 적용됩니다.

- 파라미터: 어텐션 $4d^2$, MLP는 $d_\mathrm{ff}=4d$에서 $8d^2$. 블록 하나가 $12d^2$이고 MLP가 3분의 2입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 86%;" />

</div>
</div>

---
layout: prism
heading: 트랜스포머 블록 해부 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (예제 13.8.1) $d=512$, $L=6$, 어휘 32,000: 블록 $6\times12\times512^2\approx18.9$M, 임베딩 $16.4$M. $d=4096$, $L=32$이면 블록 6.4B 대 임베딩 0.13B입니다.

- 실습(그림 13.12): 층의 어텐션이나 MLP를 항등으로 바꾸고 손실 증가를 잽니다. 0층 어텐션 하나가 지배적($+5.5$)입니다.

- 어텐션을 전부 지우면 단어 주머니가 되어 6.2, MLP를 전부 지우면 1.9입니다. 두 혼합은 대체할 수 없는 서로 다른 축입니다.

- "표준 트랜스포머"는 하나가 아닙니다. 정규화의 위치와 종류, 편향, 활성, 확장 비율이 구현마다 다릅니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위치 정보</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인과 마스킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">트랜스포머 블록 해부</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">어텐션 가중치는 설명이 아니다</span></p>
</div>
</div>

---
layout: prism
heading: 어텐션 가중치는 설명이 아니다
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch13-fig-11-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 반증 1: 예측을 고정한 채 어텐션 분포를 크게 바꿀 수 있습니다. 실습(그림 13.15)에서 예측 유지 100%로 질량의 절반을 옮기는 분포가 대부분의 사례에서 나옵니다.

- 반증 2: 기울기 기반 귀속과의 상관이 낮습니다. 풀링뿐인 얕은 모델은 0.99, 혼합 층 하나를 얹으면 0.3대.

- 반증 3: 출력은 $\sum_j\alpha_{ij}v_j$입니다. 기여는 $\alpha_{ij}\|v_j\|$ 규모이고 부호도 있습니다. 기여가 음수인 토큰이 21%입니다.

- 반론: 대안 분포는 적대적으로 만든 것입니다. 합의된 것은 "검증 없이 설명으로 제시하지 않는다"입니다. 16주차의 위생 검사로 이어집니다.

</div>
</div>

---
layout: prism
heading: "실험: 회전, 마스크, 가중치 곱하기 값"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d = 8; om = 10000.0 ** (-2 * np.arange(d // 2) / d)
def rot(x, t):                                           # 블록마다 각도 om_l * t 만큼 회전 (식 13.6)
    c, s = np.cos(om * t), np.sin(om * t); a, b = x[0::2], x[1::2]; y = np.empty_like(x)
    y[0::2] = c * a - s * b; y[1::2] = s * a + c * b; return y
q, k = rng.normal(size=d), rng.normal(size=d)
print("파장 2 pi / omega_l :", np.round(2 * np.pi / om, 1))
for t, s in [(3, 7), (103, 107), (1000, 1004), (3, 9)]:
    print(f"  t = {t:5d}, s = {s:5d} (s - t = {s - t}):  회전한 내적 = {rot(q, t) @ rot(k, s):+.6f}")
T = 5; E = rng.normal(size=(T, T)); M = np.triu(np.full((T, T), -np.inf), 1)
A = np.exp(E + M); A /= A.sum(1, keepdims=True)
print("인과 마스크 뒤의 가중치 (행 = 질의 위치):"); print(np.round(A, 2))
x1 = rng.normal(size=T); x2 = x1.copy(); x2[4] += 5.0   # 마지막 토큰만 바꾼다
print("마지막 입력을 바꿨을 때 출력의 변화 (위치별):", np.round(np.abs(A @ x2 - A @ x1), 3))
alpha = np.array([0.70, 0.20, 0.10]); w_y = np.array([1.0, 0.0])
V = np.array([[0.05, 0.0], [1.5, 0.5], [-2.0, 1.0]])
print("가중치 alpha          :", alpha)
print("기여의 크기 alpha |v| :", np.round(alpha * np.linalg.norm(V, axis=1), 3))
print("정답 로짓에 대한 기여 :", np.round(alpha * (V @ w_y), 3), " (부호가 있다)")
dm, L, voc = 512, 6, 32000
blk, mlp, emb = L * 12 * dm ** 2 / 1e6, L * 8 * dm ** 2 / 1e6, voc * dm / 1e6
print(f"예제 13.8.1: 블록 {blk:.1f}M (그 가운데 MLP {mlp:.1f}M), 임베딩 {emb:.1f}M")
```

</PyRunner>

---
layout: prism
heading: "연습: 위치, 마스크, 파라미터"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $d=8$의 RoPE에서 블록의 파장이 $6.28$, $62.8$, $628$, $6283$입니다. 학습 길이가 4096이면 학습 중에 한 바퀴를 다 돌아 본 블록은 어느 것입니까? ALiBi에서 $m=\frac12$인 헤드와 $m=\frac{1}{256}$인 헤드가 거리 10의 토큰에 곱하는 인자 $e^{-m\cdot10}$을 구하세요. $e^{-5}\approx0.0067$입니다.

- (b) $T=4$의 인과 마스크에서 살아 있는 (질의, 키) 쌍은 몇 개입니까? 한 번의 순전파가 주는 예측은 몇 개입니까?

- (c&#41; $d=768$, $L=12$, 어휘 50,000입니다. 블록과 임베딩의 파라미터 수를 구하세요. $768^2\approx5.9\times10^5$입니다.

- (d) 어텐션 가중치가 $(0.7,\ 0.3)$이고 값 벡터의 노름이 $(0.1,\ 2)$입니다. 어느 토큰의 기여가 큽니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 위치, 마스크, 파라미터"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 앞의 셋입니다. 넷째는 $4096/6283\approx0.65$바퀴입니다. ALiBi는 $0.0067$과 $e^{-0.039}\approx0.96$입니다. 가파른 헤드는 최근만 보고 완만한 헤드는 넓게 봅니다.

- (b) 하삼각의 $4+3+2+1=10$개입니다(16개 가운데). 예측은 위치마다 하나씩 4개입니다(마지막 것은 다음 토큰이 없으면 손실에서 뺍니다).

- (c&#41; 블록 $12\times12\times5.9\times10^5\approx8.5\times10^7$, 임베딩 $3.8\times10^7$입니다. 블록의 3분의 2가 MLP입니다.

- (d) $0.7\times0.1=0.07$ 대 $0.3\times2=0.6$입니다. 가중치가 작은 둘째 토큰이 아홉 배 가까이 기여합니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 순서 정보는 전부 위치 부호화에서 옵니다. RoPE에서는 회전이 내적에서 상쇄되어 상대 변위만 남습니다.

- 인과 마스크는 $T$개의 접두 문제를 한 번의 순전파에 포갭니다. 빠뜨리면 손실이 좋아집니다.

- 블록은 잔차 통로 위에서 토큰 사이를 섞는 어텐션과 채널 사이를 섞는 MLP입니다. 파라미터의 3분의 2는 MLP에 있습니다.

- 어텐션 가중치는 값 벡터의 크기와 부호를 모릅니다. 설명으로 쓰려면 반사실 검증이 필요합니다.

- 강의 뒤 읽기: 13.1–13.5절, 13.8절, 13.11절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

13.6, 13.7, 13.9, 13.10, 13.12절은 읽기로 넘깁니다.

</div>

- 다음 주: 상태공간 모델과 그래프. 선형 어텐션과 상태공간 모델의 관계, 메시지 전달의 표현력을 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
