---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module B2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 B · 2주차: 정보 관점</p>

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
heading: "모듈 B 일정: 학습 동역학 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B1</span> <span style="color:#9aa0a6;">그로킹 · 창발과 단계 구조</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B2</span> <span class="text-gray-900 dark:text-gray-100">상호정보 · 정보 병목 · 최소 기술 길이</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B3</span> <span style="color:#9aa0a6;">스케일링 법칙과 계산 배분</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B4</span> <span style="color:#9aa0a6;">추론 시간 계산 · 암기와 영향 함수</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B5</span> <span style="color:#9aa0a6;">데이터 기여도와 망각 · 6부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">결정론적 망에서의 발산 (37.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">유한하게 만드는 네 가지 길 (37.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">상호정보 추정의 한계 (37.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정보 병목 목적함수 (37.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">압축 단계 논쟁 (37.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자가 만드는 결론 (37.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최소 기술 길이와 예측적 부호 (37.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">부호 길이와 일반화 (37.5절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 그로킹의 지연은 임곗값과 나눗셈 방식을 적어야 비교할 수 있는 수였습니다.

- 규모 축의 계단은 상당 부분 완전 일치라는 집계에서 왔습니다. 집계는 계단을 만들기도 하고 지우기도 합니다.

- "상전이"는 질서 변수가 정의되지 않아 <span style="color:#D55E00; font-weight:bold;">&#91;은유&#93;</span> 등급에 머물렀습니다.

- 36장의 방법: 같은 모양의 곡선을 만들 수 있는 기제를 모두 적고, 각각이 예측하는 다른 것을 잽니다.

<div class="sub-item">

오늘은 그 앞의 한 단계를 다룹니다. 어떤 양을 재기 전에 그 양이 정의되는지를 먼저 확인합니다. 대상은 "층이 정보를 압축한다"는 서술에 쓰이는 상호정보 $I(X;T)$입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 결정론적 망에서 층의 상호정보 $I(X;T)$는 얼마입니까?

- 문헌의 정보 평면은 무엇을 그린 것입니까?

- 상호정보를 표본에서 추정할 때 믿을 수 있는 것은 어디까지입니까?

- 정보 이론이 딥러닝에 준 것 가운데 이 문제들에서 자유로운 것은 무엇입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">결정론적 망에서의 발산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한하게 만드는 네 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상호정보 추정의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정보 병목 목적함수</span></p>
</div>
</div>

---
layout: prism
heading: 결정론적 망에서의 발산 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 설정: 입력 $X$가 연속 분포를 따르고 층의 활성이 $T=f(X)$로 결정론적으로 주어집니다. 드롭아웃과 배치 잡음을 끈 평가 시점의 망입니다.

- (정의 37.1.1) 밀도가 없을 수도 있으므로 상호정보를 유한 분할에 대한 상한으로 정의합니다. 식 (37.1):

$$
I(X;T)=\sup_{\mathcal{P},\mathcal{Q}}\sum_{i,j}P(X\in P_i,T\in Q_j)\log\frac{P(X\in P_i,T\in Q_j)}{P(X\in P_i)\,P(T\in Q_j)}
$$

<div class="sub-item">

이산 변수에서는 보통의 상호정보와, 결합 밀도가 있으면 적분 형태와 일치합니다.

</div>

- (정리 37.1.1) $X$가 $\mathbb{R}^d$ 위의 절대연속 분포를 따르고, $f$가 확률 $p>0$인 어떤 집합 $A$ 위에서 단사이면 식 (37.2): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
I(X;T)=+\infty
$$

---
layout: prism
heading: 결정론적 망에서의 발산 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 증명의 뼈대는 세 단계입니다.

<div class="sub-item">

$A$를 확률이 같은 $m$개의 조각 $A_1,\dots,A_m$으로 나눕니다. 절대연속이므로 어떤 $m$에 대해서든 가능합니다.

</div>

<div class="sub-item">

$f$가 $A$ 위에서 단사이므로 상 $Q_j=f(A_j)$는 서로 겹치지 않습니다. $X\in A_i$이면 반드시 $T\in Q_i$입니다.

</div>

<div class="sub-item">

합에서 $X\in A_i$인 행에는 $j=i$인 항만 남고, 그 값은 $\frac{p}{m}\log\frac{1}{q_i}$입니다($q_i=P(T\in Q_i)$). $\sum_iq_i\leq1$과 로그의 오목성에서 합이 $p\log m$ 이상입니다. $m$은 임의입니다.

</div>

- 좁은 층이나 ReLU는 단사가 아니어서 정리를 그대로 쓸 수 없습니다. 그래도 $T$의 분포에 연속 성분이 남아 있으면 같은 이유로 발산하고, 실제 망은 대부분 그렇습니다.

- (비고 37.1.1) $X$가 이산이면 발산하지 않습니다. $I(X;T)=H(T)\leq H(X)$이고, 서로 다른 입력이 $n$개이면 천장이 $\log n$입니다.

<div class="sub-item">

데이터셋이 유한한 실험이 이 경우입니다. 오늘 B회차의 실험에서 이 천장이 보입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결정론적 망에서의 발산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">유한하게 만드는 네 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상호정보 추정의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정보 병목 목적함수</span></p>
</div>
</div>

---
layout: prism
heading: 유한하게 만드는 네 가지 길 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 유한한 $I(X;T)$를 그린 그림들은 $I(X;T)$가 아닌 다른 양을 그렸습니다. 관행은 둘입니다.

- 이산화: 활성을 $b$개의 칸으로 나누고 이산 상호정보를 계산합니다. 사상이 결정론적이므로($H(T\mid X)=0$) 식 (37.4):

$$
I(X;\mathrm{bin}_b(T))=H(\mathrm{bin}_b(T))
$$

<div class="sub-item">

가로축은 "이 해상도에서 서로 구별되는 활성 패턴의 유효 개수"의 로그입니다. 활성이 포화해 여러 입력이 같은 칸에 들어가면 값이 내려갑니다. 표현이 정보를 버려서가 아니라 자의 눈금이 활성의 분포를 따라가지 못해서입니다.

</div>

- 잡음 추가: $\tilde T=T+\sigma\varepsilon$로 두면 $I(X;\tilde T)$가 유한합니다. $\sigma$가 새 자유 파라미터입니다.

<div class="sub-item">

$\sigma\to0$에서 다시 발산하고, $\sigma$가 크면 모든 층이 같아 보입니다. 층마다 활성의 크기가 다르므로 같은 $\sigma$가 층마다 다른 해상도입니다.

</div>

- 책의 규약: 가로축을 $I(X;T)$라 부르지 않고 $H(\mathrm{bin}_b(T))$ 또는 $I(X;T+\sigma\varepsilon)$로 적으며 $b$나 $\sigma$를 함께 씁니다.

---
layout: prism
heading: 유한하게 만드는 네 가지 길 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- 표 37.1: 발산을 피하는 네 길과 남는 자유 파라미터입니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 방법 | 유한해지는 이유 | 남는 자유 파라미터 | 대가 |
|---|---|---|---|
| 확률적 부호기 | $H(T\mid X)>0$ | 부호기 족 | 다른 모델의 정보량을 재게 됩니다 |
| 잡음 주입 | $H(T\mid X)>0$ | 잡음 크기 $\sigma$ | 값이 $\sigma$의 함수입니다 |
| 이산화 | $T$가 이산 | 칸 수 $b$와 경계 | 엔트로피를 재게 됩니다 |
| [$\mathcal{V}$-정보]{.hl} | 예측기 족을 제한 | 족 $\mathcal{V}$ | $T\to Y$ 쪽 항을 대체할 뿐입니다 |

</div>

<div class="sub-item">

$\mathcal{V}$-정보, 식 (37.5): $I_{\mathcal{V}}(T\to Y)=\inf_{g\in\mathcal{V}}\mathbb{E}[-\log g(Y\mid\varnothing)]-\inf_{g\in\mathcal{V}}\mathbb{E}[-\log g(Y\mid T)]$. 예측 손실의 차이라 추정이 쉽고, 데이터 처리 부등식이 성립하지 않습니다.

</div>

- 넷 중 어느 것도 자유 파라미터를 없애지 못합니다. 발산하는 양을 유한하게 만들려면 어딘가에서 해상도를 정해야 합니다.

- 정보 이론적 서술을 읽을 때의 질문: 무엇과 무엇 사이의, 어떤 확률측도에 대한, 어떤 해상도의 정보량입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결정론적 망에서의 발산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한하게 만드는 네 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">상호정보 추정의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정보 병목 목적함수</span></p>
</div>
</div>

---
layout: prism
heading: 상호정보 추정의 한계 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 정의가 유한하다고 해도 그 값을 표본에서 알아낼 수 있는지는 다른 문제입니다.

- (정리 37.2.1, 측정의 한계) $n$개의 독립 표본의 함수 $\hat I$가 모든 분포에 대해 확률 0.99 이상으로 $\hat I\leq I(X;Y)$를 만족하는 고신뢰 하한이라 합시다. 그러면 $n\geq50$일 때 어떤 분포에서든 확률 0.96 이상으로 식 (37.6): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
\hat I\leq2\log n+5
$$

- 논증의 뼈대는 구별 불가능성입니다.

<div class="sub-item">

참 분포 $P$에서 뽑은 표본 $n$개는, $P$를 $n$개의 원자에 집중시킨 이산 분포 $\hat P$에서 뽑은 표본과 높은 확률로 구별되지 않습니다. $\hat P$의 상호정보는 $\log n$을 넘지 못합니다.

</div>

- 이것은 하한에 대한 진술입니다. 점추정은 참값을 넘는 값을 낼 수 있습니다. 분포에 대한 가정(매끄러움, 가우시안성)을 넣으면 우회할 수 있고, 그때는 가정이 결과를 얼마나 떠받치는지 물어야 합니다.

---
layout: prism
heading: 상호정보 추정의 한계 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- 변분 추정량은 상호정보를 하한들의 최댓값으로 바꿉니다. 짝에 점수를 매기는 함수가 [비평가(critic)]{.hl} $S(x,y)$입니다.

$$
I_{\mathrm{NCE}}=\mathbb{E}\Big[\frac{1}{B}\sum_{i=1}^{B}\log\frac{e^{S(x_i,y_i)}}{\frac{1}{B}\sum_{j=1}^{B}e^{S(x_i,y_j)}}\Big]\leq\log B,\qquad I_{\mathrm{DV}}=\sup_{S\in\mathcal{S}}\ \mathbb{E}_{p(x,y)}[S]-\log\mathbb{E}_{p(x)p(y)}[e^{S}]
$$

<div class="sub-item">

InfoNCE의 천장 $\log B$(식 37.8)는 분모가 대각항을 포함하기 때문에 생깁니다. 목적함수의 정의에서 오는 상한입니다. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

</div>

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.8em;">

| 추정량 | 편향의 방향 | 천장 | 주된 가정 |
|---|---|---|---|
| 이산화 | 위 (표본이 적을 때) | $\log n$ | 칸 폭이 적절 |
| KSG | 아래 (차원이 클 때) | 없음 | 국소 균일성 |
| InfoNCE | 아래 | $\log B$ | 없음 |
| MINE | 위 (표본 추정) | 없음 | 없음 |

</div>

---
layout: prism
heading: 상호정보 추정의 한계 (3/3)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch37-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.93em; }
</style>

- 그림 37.1: 참값을 아는 상관 가우시안에서 잰 오차입니다.

- 차원 4, 참값 2.0내트, 표본 8,000개: 이산화 $+1.23$, KSG $-0.21$, InfoNCE $-0.10$, MINE $-0.10$.

- 참값 6.0내트: 배치 8–256에서 InfoNCE가 $\log B$의 0.96–0.87배에 붙고, 배치 256에서 4.83입니다.

- 확인할 수 있는 참값은 표본 250, 1,000, 4,000, 16,000개에서 1, 2, 3, 4내트입니다.

</div>
</div>

---
layout: prism
heading: "실험: InfoNCE의 천장"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d, I = 4, 6.0
rho = np.sqrt(1 - np.exp(-2 * I / d))                 # I(X;Y) = -(d/2) log(1 - rho^2)
def nce(B, reps=300):                                 # 최적 비평가 S = log p(y|x) - log p(y)를 넣은 InfoNCE
    out = []
    for _ in range(reps):
        x = rng.normal(size=(B, d)); y = rho * x + np.sqrt(1 - rho**2) * rng.normal(size=(B, d))
        D = ((y[None, :, :] - rho * x[:, None, :])**2).sum(-1)       # D[i, j] = |y_j - rho x_i|^2
        S = -D / (2 * (1 - rho**2)) + (y**2).sum(-1)[None, :] / 2 - d / 2 * np.log(1 - rho**2)
        out.append(np.mean(np.diag(S) - np.log(np.exp(S).mean(1))))
    return np.mean(out)
print(f"rho = {rho:.4f},  참값 = {I:.2f} 내트")
for B in [8, 32, 128, 512]:
    v = nce(B, 300 if B < 512 else 40)
    print(f"B = {B:4d}   log B = {np.log(B):.2f}   InfoNCE = {v:.2f}   비 = {v / np.log(B):.2f}")
```

</PyRunner>

---
layout: prism
heading: 추정치를 읽는 규칙
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 상호정보 추정치의 절댓값은 해석하지 않습니다. 유효한 것은 같은 추정량, 같은 차원, 같은 표본 수, 같은 해상도에서의 상대 비교입니다.

<div class="sub-item">

차원 2, 4, 8, 16과 참값 0.5, 1.5, 3.0의 12개 설정에서 참값과 추정치의 켄달 $\tau$는 이산화 $+0.02$, KSG $+0.68$, InfoNCE $+0.85$입니다. 차원을 2로 고정하면 이산화의 $\tau$가 $+1.00$입니다.

</div>

- "이 층의 상호정보는 12.3내트"는 쓸 수 없는 문장이고, "같은 추정량과 같은 배치에서 층 3이 층 5보다 높게 나왔다"는 쓸 수 있는 문장입니다.

- 추정량이 재는 것이 상호정보가 아닐 수 있습니다. 비용이 거의 들지 않는 검사가 셋 있습니다.

<div class="sub-item">

가역 변환: 활성에 가역인 선형 변환을 걸고 추정치가 그대로인지 봅니다. 이산화 추정량은 통과하지 못합니다.

</div>

<div class="sub-item">

배치 크기: 데이터를 바꾸지 않고 배치만 키워 값이 오르면 그 값은 데이터의 성질이 아닙니다.

</div>

<div class="sub-item">

표본 수: 표본을 절반으로 줄여 값이 크게 움직이면 아직 수렴하지 않은 것입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결정론적 망에서의 발산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한하게 만드는 네 가지 길</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상호정보 추정의 한계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정보 병목 목적함수</span></p>
</div>
</div>

---
layout: prism
heading: 정보 병목 목적함수 (1/3)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (정의 37.3.1) 마르코프 사슬 $Y\to X\to T$를 가정하고 식 (37.10)을 푸는 것이 [정보 병목(information bottleneck)]{.hl}입니다:

$$
\min_{p(t\mid x)}\ I(X;T)-\beta\,I(T;Y)
$$

- 첫 항은 입력에 대해 잊으라고, 둘째 항은 목표에 대해 기억하라고 요구합니다. $I(T;Y)\leq I(X;Y)$가 천장입니다.

- 왜곡을 $d_{\mathrm{IB}}(x,t)=\operatorname{KL}(p(y\mid x)\,\|\,p(y\mid t))$로 둔 비율–왜곡 문제입니다(식 37.12).

- 왜곡을 데이터가 정합니다. 대신 $p(y\mid x)$를 알아야 합니다. 손으로 넣는 선택이 다른 곳으로 옮겨 갔습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch37-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

<p style="font-size:0.75em; color:#9aa0a6; text-align:center; margin-top:0.4rem;">그림 37.2. 정보 평면과 정보 병목 곡선</p>

</div>
</div>

---
layout: prism
heading: 정보 병목 목적함수 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 두 항 모두 계산할 수 없으므로 [변분 정보 병목]{.hl}은 각 항을 경계로 바꿉니다.

$$
I(T;Y)\geq H(Y)-\mathbb{E}\big[-\log q(y\mid t)\big],\qquad I(X;T)\leq\mathbb{E}_{p(x)}\big[\operatorname{KL}(q(t\mid x)\,\|\,r(t))\big]
$$

- 합치면 식 (37.15)입니다. 교차엔트로피에 KL 벌점을 더한 꼴입니다:

$$
\mathcal{L}_{\mathrm{VIB}}=\mathbb{E}\big[-\log q(y\mid t)\big]+\beta\,\mathbb{E}_{p(x)}\big[\operatorname{KL}(q(t\mid x)\,\|\,r(t))\big]
$$

<div class="sub-item">

이 $\beta$는 식 (37.10)의 $\beta$의 역수에 대응합니다. 여기서는 $\beta$를 키울수록 압축이 이깁니다.

</div>

- 원래 목적과의 거리는 식 (37.16)으로 측정할 수 있습니다: <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

$$
\mathcal{L}_{\mathrm{VIB}}-\big(-I(T;Y)+\beta I(X;T)\big)=H(Y)+\mathbb{E}_{q(t)}\big[\operatorname{KL}(p(y\mid t)\,\|\,q(y\mid t))\big]+\beta\operatorname{KL}(q(t)\,\|\,r(t))
$$

---
layout: prism
heading: 정보 병목 목적함수 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (정리 37.3.1, 가우시안 정보 병목) $X$, $Y$가 결합 가우시안이고 정준상관이 $\rho_1\geq\dots\geq\rho_k$이면, 최적 표현은 정준방향마다 독립인 가우시안 채널 $T_i=X_i+N_i$입니다. <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

<div class="sub-item">

방향 $i$는 $\beta>1/\rho_i^2$일 때만 켜집니다. 그 아래에서는 정보를 전혀 싣지 않습니다.

</div>

- 연습 37.3.1의 계산: $u_i=\dfrac{1}{1+\sigma_i^2}$로 두면

$$
I(X_i;T_i)=-\tfrac12\log(1-u_i),\qquad I(T_i;Y_i)=-\tfrac12\log(1-\rho_i^2u_i),\qquad u_i=\frac{\beta\rho_i^2-1}{\rho_i^2(\beta-1)}
$$

- 실습(37.3.5항): $\rho=(0.95,0.80,0.55,0.25)$에서 전체 상호정보가 1.8872내트이고 임계 $\beta$가 1.108, 1.562, 3.306, 16.000입니다.

<div class="sub-item">

$I(T;Y)$는 $\beta=1.15$에서 전체의 7.7%, $\beta=3.5$에서 71.5%, $\beta=400$에서 99.7%입니다. 정보 평면의 꺾임은 방향이 켜지는 자리입니다.

</div>

---
layout: prism
heading: "플레이그라운드: 가우시안 정보 병목 곡선"
---

<GaussianIbPlay />

---
layout: prism
heading: 목표를 정의할 뿐 알고리즘을 정의하지 않는다
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch37-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.92em; }
</style>

- 그림 37.3: 레이블이 앞 두 좌표에만 의존하고 여섯 좌표가 방해 변수인 과제입니다.

- 변분 상한은 $\beta=0$에서 179.6이고 같은 부호기의 실제 추정치는 6.40입니다(28배). 그 6.40도 표본 600개의 천장 $\log600=6.397$입니다.

- 방해 좌표의 복원력은 33배 줄고 신호 좌표는 1.25배만 줄었습니다.

- 시험 정확도는 $\beta=0$의 0.6127에서 단조 하강했습니다.

</div>
</div>

---
layout: prism
heading: "연습: 해상도, 천장, 임계 계수"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (a) $X$가 $[0,1]$ 위의 균등분포이고 $T=X$입니다. $T$를 $b$개의 등폭 칸으로 이산화하면 $I(X;\mathrm{bin}_b(T))$는 얼마입니까? $b\to\infty$에서는 어떻게 됩니까?

- (b) $x\sim\mathcal{N}(0,I_d)$, $y=\rho x+\sqrt{1-\rho^2}\,z$이면 $I(X;Y)=-\frac{d}{2}\log(1-\rho^2)$입니다. $d=4$에서 6내트가 되는 $\rho$를 구하세요. $e^{-3}\approx0.0498$입니다.

- (c&#41; 배치 128의 InfoNCE로 (b)의 값을 잴 수 있습니까? 잴 수 있으려면 배치가 얼마여야 합니까? 20내트라면 어떻습니까? $e^6\approx403$, $e^{20}\approx4.9\times10^8$입니다.

- (d) 정준상관이 $(0.95,0.80,0.55,0.25)$일 때 가우시안 정보 병목의 네 방향이 켜지는 $\beta$를 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 해상도, 천장, 임계 계수"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) 칸마다 확률이 $1/b$이므로 $H(\mathrm{bin}_b(T))=\log b$입니다. $b\to\infty$에서 발산합니다. 값은 칸 수가 정합니다.

- (b) $1-\rho^2=e^{-2I/d}=e^{-3}$이므로 $\rho=\sqrt{0.9502}\approx0.975$입니다.

- (c&#41; $\log128\approx4.85<6$이므로 잴 수 없습니다. $B\geq e^6\approx403$이 필요합니다. 20내트이면 $B\geq4.9\times10^8$입니다.

- (d) $1/\rho^2$을 계산하면 $1.108$, $1.5625$, $3.306$, $16$입니다.

<div class="sub-item">

문헌에 보고되는 "수십 내트"의 층 상호정보는 그 값을 확인할 수 있는 배치나 표본 수와 함께 읽어야 합니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 연속 입력의 결정론적 망에서 $I(X;T)$는 무한대입니다. 정보 평면의 가로축은 $H(\mathrm{bin}_b(T))$이거나 $I(X;T+\sigma\varepsilon)$입니다.

- 발산을 피하는 네 길 모두 해상도라는 자유 파라미터를 남깁니다.

- 고신뢰 하한은 $\log n$ 근처에서 막히고 InfoNCE는 $\log B$에서 막힙니다. 절댓값은 해석하지 않고 조건을 고정한 상대 비교만 합니다.

- 정보 병목은 표현의 목표를 정의합니다. 그 목표를 이룬 표현의 성능이 좋다는 것은 매번 측정해야 하는 주장입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 B · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">압축 단계 논쟁과 최소 기술 길이</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">압축 단계 논쟁</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자가 만드는 결론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최소 기술 길이와 예측적 부호</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부호 길이와 일반화</span></p>
</div>
</div>

---
layout: prism
heading: 압축 단계 논쟁 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 원 주장: 층별로 $(I(X;T),\,I(T;Y))$를 학습 시간에 따라 그리면 궤적이 두 국면을 보입니다.

<div class="sub-item">

적합: 두 좌표가 함께 오릅니다.

</div>

<div class="sub-item">

압축: $I(T;Y)$는 유지되는데 $I(X;T)$가 내려갑니다. 표현이 레이블과 무관한 정보를 버린다는 해석입니다.

</div>

- 강한 형태는 둘을 더합니다. 압축 국면이 일반화와 인과적으로 연결된다는 것, 압축이 SGD의 잡음에서 온다는 것입니다.

- 실험 설계: 입력은 12비트 이진열 전체(4,096개), 레이블은 구면 대칭 규칙의 이진값, 망은 완전연결 다섯 층에 tanh 활성입니다.

<div class="sub-item">

층별 활성을 등폭 칸으로 이산화해 이산 상호정보를 계산하고, 로그 간격의 학습 시점마다 평면에 찍습니다.

</div>

- 반박은 주장의 논리가 아니라 이 설계의 각 선택을 겨냥합니다.

---
layout: prism
heading: 압축 단계 논쟁 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 가장 직접적인 반박: tanh를 ReLU로 바꾸면 압축 국면이 크게 약해지거나 사라집니다.

<div class="sub-item">

tanh는 포화합니다. 학습이 진행되면 활성이 $\pm1$ 근처로 몰리고, 등폭 이산화에서 많은 입력이 같은 칸에 들어갑니다. 식 (37.4)에 따라 $H(\mathrm{bin}_b(T))$가 내려갑니다.

</div>

- 반박이 보인 것은 둘입니다.

<div class="sub-item">

현상이 보편적이지 않습니다. 활성 함수를 바꾸면 사라지므로 "딥러닝 학습의 두 국면"이라 부를 수 없습니다.

</div>

<div class="sub-item">

SGD 잡음 설명이 필요 없습니다. 전체 배치 경사하강에서도 같은 모양이 나옵니다.

</div>

- 반박이 보이지 않은 것: 어떤 형태의 압축도 학습에 없다는 것.

<div class="sub-item">

잡음 주입이나 $\mathcal{V}$-정보처럼 다른 정의로 재면 다른 답이 나올 수 있습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">압축 단계 논쟁</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">자가 만드는 결론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최소 기술 길이와 예측적 부호</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부호 길이와 일반화</span></p>
</div>
</div>

---
layout: prism
heading: 자가 만드는 결론 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 활성 함수보다 근본적인 지적이 이산화입니다. 세 가지 선택이 개입합니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.85em;">

| 선택 | 영향 |
|---|---|
| 칸의 수 $b$ | 크면 활성의 미세한 차이까지 세고, 작으면 뭉갭니다 |
| 칸의 경계 | 등폭은 활성의 범위에 민감하고, 등확률은 범위에 불변입니다 |
| 정규화 여부 | 층마다 활성의 스케일이 달라 같은 $b$가 층마다 다른 해상도입니다 |

</div>

- 알고리즘 37.1(해상도를 밝히는 정보 평면 측정): 칸 수 목록과 이산화 방식 목록의 모든 조합으로 궤적을 그리고, 마지막에 두 검사를 보고합니다.

<div class="sub-item">

설정 사이 하강폭의 최대/최소 비

</div>

<div class="sub-item">

$\hat I_{XT}$와 $\log$(점유된 칸의 수)의 상관

</div>

- 책의 규약: 정보 평면을 보고할 때 칸 수, 경계 방식, 정규화 여부를 함께 적고, 적어도 두 설정에서 같은 결론이 나오는지 확인합니다.

---
layout: prism
heading: 자가 만드는 결론 (2/3)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch37-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.95em; }
</style>

- 그림 37.4: 원 실험을 그대로 만들고 활성 함수와 자만 바꿨습니다.

- (a) tanh: 다섯 층 모두 되돌아옵니다.

- (b) ReLU: 같은 학습인데 훨씬 약합니다.

- (c&#41; 같은 층을 다른 자로 재면 하강폭이 몇 배 달라집니다.

- (d) 가로축은 $\log$(점유 칸 수)와 거의 같습니다.

</div>
</div>

---
layout: prism
heading: 자가 만드는 결론 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 원 실험은 재현됩니다. 층 $[10,7,5,4,3]$, 등폭 12칸, tanh에서 다섯 층 모두 올랐다가 내려오고 하강폭의 합이 17.77내트입니다.

- ReLU에서는 하강폭의 합이 3.99내트이고 뚜렷하게 하강하는 층이 다섯 중 셋입니다. 첫 층은 천장 $\log4096=8.318$에 붙어 8.18에서 8.16으로 거의 움직이지 않습니다.

- 예상과 어긋난 자리: 등폭을 등확률로 바꿔도 압축이 사라지지 않았습니다. 하강폭의 비가 0.47–0.73입니다. 칸 수를 4에서 32로 바꾸면 등폭 하강폭이 1.64에서 5.95로 3.6배 달라집니다.

<div class="sub-item">

정확한 문장은 "압축의 크기를 정하는 것이 망이 아니라 자다"입니다.

</div>

- 같은 층의 가로축 값과 $\log$(점유된 칸의 수)의 상관이 $+0.954$입니다. 점유 칸 수가 263개에서 18개로 줄고, 같은 시점에 $|T|>0.9$인 활성의 비율이 0.00에서 0.93으로 오릅니다.

<div class="sub-item">

곡선의 되돌아옴이 잰 것은 활성이 포화해 서로 구별되지 않게 되었다는 사실입니다.

</div>

---
layout: prism
heading: "플레이그라운드: 포화와 이산화 엔트로피"
---

<BinEntropyPlay />

---
layout: prism
heading: 합의된 것과 합의되지 않은 것
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 합의된 것

<div class="sub-item">

결정론적 망에서 $I(X;T)$는 발산합니다(정리 37.1.1).

</div>

<div class="sub-item">

정보 평면의 가로축은 해상도의 함수이고, 그 오르내림은 이산화의 성질을 크게 반영합니다.

</div>

<div class="sub-item">

압축 국면의 유무와 크기가 활성 함수에 의존합니다.

</div>

- 합의되지 않은 것

<div class="sub-item">

해상도에 덜 의존하는 정의(잡음 주입, $\mathcal{V}$-정보)로 재면 어떤 형태의 압축이 남습니까?

</div>

<div class="sub-item">

남는다면 일반화와 어떤 관계입니까? 정보 병목을 명시적으로 최적화하는 것이 실무에서 이롭습니까?

</div>

- 이 책의 여덟 번째 재현성 사례입니다(부록 G). 공통 구조: 원 결과는 그 설정에서 재현되고, 무너지는 것은 설정을 벗어날 때이며, 반박도 자기 설정에 갇혀 있습니다.

<div class="sub-item">

현상을 보고할 때 그것이 어떤 축을 따라 사라지는지를 함께 보고합니다. 미해결이라는 것과 틀렸다는 것은 다릅니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">압축 단계 논쟁</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자가 만드는 결론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최소 기술 길이와 예측적 부호</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부호 길이와 일반화</span></p>
</div>
</div>

---
layout: prism
heading: 최소 기술 길이와 예측적 부호 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 정보 이론이 딥러닝에 준 가장 단단한 도구는 정보 평면이 아니라 부호 길이입니다. 이쪽에는 정리 37.1.1의 문제가 없습니다.

- (정의 37.5.1) 데이터 $\mathcal{D}$를 가장 짧게 기술하는 모델을 고르는 원리가 [최소 기술 길이(minimum description length)]{.hl}입니다. 2부 부호는 식 (37.17):

$$
L(\mathcal{D})=\underbrace{L(M)}_{\text{모델}}+\underbrace{L(\mathcal{D}\mid M)}_{\text{잔차}}
$$

<div class="sub-item">

가우시안 잔차이면 둘째 항이 음의 로그우도입니다: $\frac{1}{\log2}\big(\frac{\lVert y-\hat y\rVert^2}{2\sigma^2}+\frac{n}{2}\log(2\pi\sigma^2)\big)$비트(식 37.18).

</div>

- 첫 항은 파라미터를 몇 비트의 정밀도로 적는가에 달려 있습니다. 유한한 $n$에서 이 정밀도는 고르는 사람의 몫입니다.

<div class="sub-item">

점근적으로는 파라미터당 $\frac12\log_2n$비트가 최적이지만 $n\to\infty$의 주항입니다. 실습에서 정밀도를 2비트에서 24비트로 바꾸면 고르는 차수가 달라집니다.

</div>

---
layout: prism
heading: 최소 기술 길이와 예측적 부호 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 모델을 따로 적지 않는 길이 있습니다. 데이터를 한 점씩 보내면서 이미 보낸 점들로 다음 점을 예측합니다. 수신자도 같은 예측을 만들 수 있습니다.

- (정의 37.5.2) [예측적(prequential) 부호 길이]{.hl}, 식 (37.19):

$$
L_{\mathrm{preq}}(\mathcal{D})=\sum_{i=1}^{n}\big(-\log_2p(y_i\mid x_i,\mathcal{D}_{<i})\big)
$$

<div class="sub-item">

오른쪽은 온라인 학습의 누적 로그 손실과 같습니다. 부호 길이가 학습 곡선 아래의 넓이입니다.

</div>

- (정리 37.5.1) 예측 분포를 베이즈 예측 분포로 두면 이 값은 데이터를 받는 순서에 의존하지 않고, 음의 로그 주변우도와 같습니다(식 37.20): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
L_{\mathrm{preq}}(\mathcal{D})=-\log_2\int\prod_{i=1}^{n}p(y_i\mid x_i,\theta)\,\pi(\theta)\,\mathrm{d}\theta
$$

---
layout: prism
heading: 최소 기술 길이와 예측적 부호 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 증명은 사슬 법칙을 반대 방향으로 쓰는 것입니다. 식 (37.21):

$$
\prod_{i=1}^{n}p(y_i\mid x_i,\mathcal{D}_{<i})=p(y_1,\dots,y_n\mid x_1,\dots,x_n)=\int\prod_{i=1}^{n}p(y_i\mid x_i,\theta)\,\pi(\theta)\,\mathrm{d}\theta
$$

<div class="sub-item">

오른쪽 끝의 곱은 $i$에 대한 곱이므로 순서를 바꿔도 값이 같습니다.

</div>

- [대입형(plug-in)]{.hl} 예측에는 이 대칭이 없습니다. 앞의 점들로 최대우도 적합을 하고 그 한 점 추정으로 다음 점을 부호화하는 방식입니다.

<div class="sub-item">

실습(37.5.5항): 베이즈 예측적 부호는 정렬 순서든 무작위 순서든 소수점 여섯째 자리까지 같습니다. 대입형은 다섯 순서에서 47.4비트부터 105.6비트까지 흩어집니다.

</div>

- 같은 이름의 두 부호가 다른 양입니다. 보고 규약: 어떤 부호인지, 자유 파라미터(정밀도, 사전분포, 초기 구간의 처리), 대입형이면 순서의 평균과 흩어짐을 적습니다.

---
layout: prism
heading: "실험: 예측적 부호 길이와 순서"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(1); n, sig, deg, tau = 60, 0.3, 3, 1.0
x = rng.uniform(-1, 1, n); y = 1 - 2 * x + 0.5 * x**3 + sig * rng.normal(size=n)
Phi = np.vander(x, deg + 1, increasing=True)
def nlog2(y, m, v): return (0.5 * np.log(2 * np.pi * v) + (y - m)**2 / (2 * v)) / np.log(2)
def code(order, bayes):
    L = 0.0
    for i in range(n):
        P, t, k = Phi[order[:i]], y[order[:i]], order[i]
        if bayes:                                   # 사전분포 N(0, tau^2 I)의 베이즈 예측 분포
            A = P.T @ P / sig**2 + np.eye(deg + 1) / tau**2
            m = np.linalg.solve(A, P.T @ t / sig**2); v = sig**2 + Phi[k] @ np.linalg.solve(A, Phi[k])
        else:                                       # 대입형: 최소제곱 한 점 추정 (처음에는 0)
            m = np.linalg.lstsq(P, t, rcond=None)[0] if i > deg else np.zeros(deg + 1); v = sig**2
        L += nlog2(y[k], Phi[k] @ m, v)
    return L
orders = [np.arange(n), np.argsort(x), rng.permutation(n), rng.permutation(n)]
print("베이즈:", [round(float(code(o, True)), 6) for o in orders])
print("대입형:", [round(float(code(o, False)), 1) for o in orders])
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">압축 단계 논쟁</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자가 만드는 결론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최소 기술 길이와 예측적 부호</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">부호 길이와 일반화</span></p>
</div>
</div>

---
layout: prism
heading: 부호 길이와 일반화 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch37-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.93em; }
</style>

- 그림 37.5: 참 차수 3, $n=200$, $\sigma=0.3$의 다항 회귀입니다.

- (a) 예측적 부호와 시험 오차가 같은 차수를 고릅니다.

- (b) 정밀도를 바꾸면 2부 부호의 답이 달라집니다.

- (c&#41; 큰 모델은 초반에 값을 치릅니다. 점별 부호 길이는 $\frac12\log_2(2\pi e\sigma^2)$로 내려갑니다.

- (d) 파라미터 수와 부호 길이는 다릅니다.

</div>
</div>

---
layout: prism
heading: 부호 길이와 일반화 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 모델을 $b$비트로 기술할 수 있으면 일반화 격차가 식 (37.22)로 묶입니다(33.6.3항). PAC-Bayes는 $b\log2$ 자리에 $\operatorname{KL}(Q\,\|\,\pi)$가 들어간 연속판입니다:

$$
\mathcal{L}(h)-\hat{\mathcal{L}}_S(h)\leq\sqrt{\frac{b\log2+\log(1/\delta)}{2n}}
$$

<div class="sub-item">

압축, PAC-Bayes, 베이즈 주변우도가 같은 양의 세 이름입니다.

</div>

- 함의의 방향은 한쪽입니다. 짧게 기술되는 모델은 일반화가 보장되지만, 일반화하는 모델이 짧게 기술된다는 보장은 없습니다.

- 파라미터를 세는 것은 기술 길이가 아닙니다. 식 (37.19)에는 파라미터 수를 세는 항이 없습니다.

<div class="sub-item">

실습: 참 함수를 진동 함수로 바꾸고 무작위 특징 회귀를 후보에 넣으면, 파라미터가 수십 배 많은 모델이 더 짧은 부호를 만듭니다. 시험 오차와의 켄달 $\tau$가 부호 길이는 $+1.000$, 파라미터 수는 $-1.000$입니다.

</div>

- 데이터를 한 번만 지나는 학습이라면 학습 곡선 아래의 넓이가 예측적 부호 길이입니다. 38장으로 이어집니다.

---
layout: prism
heading: 37장의 등급
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 등급 | 이 장의 내용 |
|---|---|
| <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span> | 결정론적 사상에서의 발산(37.1.1), 측정의 한계(37.2.1), 가우시안 정보 병목의 폐형식(37.3.1), 예측적 부호의 순서 불변(37.5.1) |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | InfoNCE의 $\log B$ 천장, 변분 정보 병목과 원 목적함수의 거리(식 37.16), 결정론적 망에서 이산화한 상호정보가 엔트로피와 같다는 것(식 37.4) |
| <span style="color:#B07D00; font-weight:bold;">&#91;관찰&#93;</span> | 압축 국면이 활성 함수에 의존한다는 것, 가로축과 점유 칸 수의 상관 $+0.954$, 벌점을 키우면 방해 좌표를 먼저 버린다는 것, 예측적 부호가 파라미터 수와 반대 순서를 준다는 것 |
| <span style="color:#D55E00; font-weight:bold;">&#91;은유&#93;</span> | "층이 정보를 압축한다", "표현이 무관한 정보를 버린다", "학습에 두 국면이 있다" |

</div>

- 은유 등급의 문장들은 해상도를 명시하지 않으면 검증할 수 있는 형태가 아닙니다.

- 37장이 6부에 더하는 방법: 어떤 양을 재기 전에 그 양이 정의되는지를 먼저 확인합니다.

---
layout: prism
heading: "연습: 자의 눈금과 부호 길이"
---

<style>
.slidev-layout ul > li { margin-top: 0.95em; }
</style>

- (a) 서로 다른 입력 $n=4096$개가 결정론적 사상으로 $d=3$차원 활성에 보내집니다. 각 좌표를 $b$개의 등폭 칸으로 나눌 때, 모든 입력을 구별할 수 있는 가장 작은 $b$는 얼마입니까?

- (b) $b=4$이면 $H(\mathrm{bin}_b(T))$의 상한은 얼마입니까? $\ln64\approx4.16$, $\ln4096\approx8.32$입니다.

- (c&#41; 학습이 진행되며 활성이 좁은 구간으로 몰리면 가로축에 무엇이 나타납니까?

- (d) $\sigma=0.3$인 회귀에서 뒤쪽 점들의 점별 부호 길이는 어떤 값으로 내려갑니까? $\log_2(2\pi e\times0.09)\approx0.62$입니다.

- (e) 2부 부호가 파라미터 항으로 매기는 벌점은 예측적 부호에서 어떤 모습으로 나타납니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 자의 눈금과 부호 길이"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) 칸 조합의 수는 $b^d$입니다. $b^3\geq4096$에서 $b=16$입니다.

- (b) 조합이 $4^3=64$개이므로 상한은 $\log64\approx4.16$내트입니다. 천장 $\log4096\approx8.32$내트의 절반입니다.

- (c&#41; 점유되는 칸의 수가 줄어 $H(\mathrm{bin}_b(T))$가 내려갑니다. 정보 평면에서는 왼쪽으로 되돌아오는 궤적으로 보입니다.

- (d) 잡음의 미분 엔트로피 $\frac12\log_2(2\pi e\sigma^2)\approx0.31$비트입니다.

- (e) 초반의 나쁜 예측입니다. 큰 모델은 앞쪽 점들에서 값을 치르고, 그 뒤의 예측이 충분히 좋으면 총합이 작은 모델보다 짧아질 수 있습니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 압축 단계는 원 설정에서 재현되고, 활성 함수와 자를 바꾸면 크기가 달라집니다. 가로축은 점유된 칸의 수를 재고 있었습니다.

- 반박이 보인 것은 "이 정의로는 압축이 없다"까지입니다.

- 예측적 부호 길이는 온라인 학습의 누적 로그 손실이고, 베이즈 예측 분포에서는 음의 로그 주변우도와 같으며 순서에 불변입니다.

- 파라미터 수는 기술 길이가 아닙니다.

- 강의 뒤 읽기: 37.1–37.5절.

- 다음 주: 스케일링 법칙의 함수 형태와 적합, 최적 계산 배분(38.1–38.2절), 데이터 제약 영역, 데이터 품질, 법칙이 깨지는 곳(38.3–38.5절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
