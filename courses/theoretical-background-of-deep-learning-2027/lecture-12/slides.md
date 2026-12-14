---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 12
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">12주차: 고전 이론의 한계</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span class="text-gray-900 dark:text-gray-100">고전 이론의 한계</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">편향–분산 분해와 U자 곡선 (33.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">균등 수렴 경계와 공허함 (33.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">무작위 레이블 실험 (33.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이중 하강 (33.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">양성 과적합 (33.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">PAC-Bayes 경계 (33.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">알고리즘 안정성 (33.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">복잡도 지표의 평가 (33.8절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 1주차(1.4절): 일반화 격차와 귀납 편향. 모델족이 클수록 격차가 커진다는 그림에서 출발했습니다. 오늘 그 그림이 어디까지 맞는지 계산합니다.

- 6주차(10장): 능형 회귀는 작은 특잇값 방향을 줄였습니다. 오늘 그 축소가 봉우리 하나를 통째로 없앱니다.

- 3주차(3.2절): 조건수가 수렴 속도를 정했습니다. 같은 양이 오늘은 시험 오류의 봉우리를 정합니다.

- 10주차(26.2절): $\mathrm{KL}(q\Vert p)$가 하한의 격차였습니다. 오늘은 같은 KL이 일반화 격차의 상한에 들어갑니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 편향과 분산의 기댓값은 무엇에 대한 것입니까? U자 곡선은 정리입니까?

- 일반화 경계에 실제 숫자를 넣으면 얼마가 나옵니까?

- 무작위 레이블을 외우는 망은 어떤 설명을 지우고 어떤 설명을 남깁니까?

- 모델을 키웠는데 시험 오류가 올랐다가 다시 내려가는 이유는 무엇입니까?

- 학습 데이터를 완벽히 맞히고도 괜찮은 조건, 1보다 작은 경계를 얻는 조건은 무엇입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">편향–분산 분해와 U자 곡선</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">균등 수렴 경계와 공허함</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무작위 레이블 실험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이중 하강</span></p>
</div>
</div>

---
layout: prism
heading: 편향–분산 분해와 U자 곡선 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정리 33.1.1) $y=f^\star(x)+\varepsilon$, $\operatorname{Var}(\varepsilon)=\sigma^2$, $\bar f(x)=\mathbb{E}_S[\hat f_S(x)]$이면 식 (33.1):

$$
\mathbb{E}_{S,\varepsilon}\big[(y-\hat f_S(x))^2\big]=\underbrace{(\bar f(x)-f^\star(x))^2}_{\text{편향}^2}+\underbrace{\mathbb{E}_S\big[(\hat f_S(x)-\bar f(x))^2\big]}_{\text{분산}}+\sigma^2
$$

- 증명은 $\bar f$를 더하고 빼는 것이 전부입니다. 교차항은 $\bar f$의 정의로 0입니다.

- $\mathbb{E}_S$는 [학습 집합을 다시 뽑는 것]{.hl}에 대한 기댓값입니다. 학습된 모델 하나를 두고 "분산이 크다"고 말하는 것은 엄밀히는 뜻이 없습니다.

- 제곱오차의 성질입니다. 0-1 손실에서는 항등식이 아니고, 주 예측이 틀린 점에서는 흔들림이 오류를 줄입니다. 식 (33.4).

---
layout: prism
heading: 편향–분산 분해와 U자 곡선 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 정리 33.1.1은 언제나 참입니다. "복잡도가 오르면 분산이 단조 증가한다"는 정리가 아니라 $P\ll n$에서의 관찰입니다.

- (비고 33.1.1) 색칠된 구간만 그리면 U자이고, 그 밖까지 그리면 U자가 아닙니다. 가로축의 범위가 결론을 만듭니다.

- "편향"의 세 뜻: 근사 편향(오늘), 추정량의 편향, [귀납 편향(inductive bias)]{.hl}(다음 주).

- 데이터를 다시 뽑은 분산과 시드를 바꾼 분산은 다른 양입니다. 보고할 때 어느 쪽인지 적습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">편향–분산 분해와 U자 곡선</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">균등 수렴 경계와 공허함</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무작위 레이블 실험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이중 하강</span></p>
</div>
</div>

---
layout: prism
heading: 균등 수렴 경계와 공허함 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 33.2.1) [라데마허 복잡도(Rademacher complexity)]{.hl}. $\varsigma_i=\pm1$을 반반의 확률로 뽑습니다. 식 (33.5):

$$
\hat{\mathfrak{R}}_S(\mathcal{F})=\mathbb{E}_{\varsigma}\Big[\sup_{f\in\mathcal{F}}\frac1n\sum_{i=1}^{n}\varsigma_if(x_i)\Big]
$$

- 함수족이 무작위 부호를 얼마나 잘 맞히는가를 잽니다. 다음 절의 무작위 레이블 실험이 같은 것을 잽니다.

- (정리 33.2.1) 손실이 $[0,1]$에 있으면 확률 $1-\delta$ 이상으로 모든 $f\in\mathcal{F}$에 대해 식 (33.6):

$$
\mathcal{L}(f)\leq\hat{\mathcal{L}}_S(f)+2\hat{\mathfrak{R}}_S(\ell\circ\mathcal{F})+3\sqrt{\frac{\log(2/\delta)}{2n}}
$$

- "모든 $f$에 대해"가 강점이자 약점입니다. 어느 알고리즘에나 유효하고, 그래서 알고리즘이 실제로 고르는 해를 구별하지 못합니다.

---
layout: prism
heading: 균등 수렴 경계와 공허함 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- $P=10^7$, $n=10^6$이면 $\sqrt{d_\mathrm{VC}\log n/n}\approx\sqrt{2240}\approx47$입니다. 식 (33.7). 1 이상인 경계는 [공허(vacuous)]{.hl}합니다.

- (정리 33.2.2) 노름 기반 경계에는 파라미터 수가 없습니다. 대신 $\prod_i\lVert W_i\rVert_2$가 들어갑니다. 층마다 2이면 10층에서 1024입니다.

- 공허한 것은 정리가 아니라 오늘의 규모를 넣은 값입니다. 최악의 경우 보장과 실제 경우의 설명은 용도가 다릅니다.

- 균등 수렴이라는 접근 자체가 실패하는 설정도 구성되어 있습니다(33.2.7항).

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">편향–분산 분해와 U자 곡선</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">균등 수렴 경계와 공허함</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">무작위 레이블 실험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이중 하강</span></p>
</div>
</div>

---
layout: prism
heading: 무작위 레이블 실험 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.8rem; }
</style>

- 설계: 레이블을 비율 $\rho$만큼 무작위로 바꾸고 같은 모델을 같은 최적화기로 학습합니다. 관찰: $\rho=1$에서도 학습 오류가 0이 됩니다.

- 결론: 유효 용량이 학습 집합을 암기하기에 충분합니다. "모델족의 표현력이 제한되어서 일반화한다"는 설명은 이 모델족에 성립하지 않습니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.82em;">

| 설명 | 이 실험 이후 | 이유 |
|---|---|---|
| 모델족의 용량이 작아서 | 반증 | 무작위 레이블을 암기한다 |
| 명시적 정칙화가 막아서 | 반증 | 정칙화를 켜도 암기한다 |
| VC·라데마허 경계로 설명 | 무력 | 경계가 공허하다 |
| 데이터의 구조가 학습을 쉽게 해서 | 무사 | 도달 시간이 다르다 |
| 알고리즘이 특정 해를 선호해서 | 무사 | 다음 주의 주제 |

</div>

- (표 33.1) 아래 두 줄이 남았습니다.

---
layout: prism
heading: 무작위 레이블 실험 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 무작위 레이블도 결국 완전히 맞힙니다. 다만 더 오래 걸립니다. 같은 모델, 같은 최적화기에서 다른 것은 데이터의 구조뿐입니다.

- 참 레이블과 무작위 레이블이 섞이면 쉬운 패턴을 먼저 배우고 잡음을 나중에 외웁니다. 조기 종료가 방어가 되는 이유입니다.

- 가중치 감쇠와 증강을 켜도 암기는 막히지 않습니다. 정칙화가 쓸모없다는 뜻은 아닙니다.

- "딥러닝에는 이론이 없다"는 따라 나오지 않습니다. 한 종류의 설명이 실패했습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">편향–분산 분해와 U자 곡선</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">균등 수렴 경계와 공허함</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무작위 레이블 실험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">이중 하강</span></p>
</div>
</div>

---
layout: prism
heading: 이중 하강 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 33.4.1) [보간 임계점(interpolation threshold)]{.hl}: 학습 데이터를 정확히 맞힐 수 있게 되는 최소 규모. 선형 모델에서는 $P=n$입니다.

- (명제 33.4.1) $y=Z\beta^\star+\varepsilon$의 최소 노름 해 $\hat\beta=Z^+y$에서 잡음 성분의 크기는 식 (33.9):

$$
\mathbb{E}\big[\lVert Z^+\varepsilon\rVert^2\big]=\sigma^2\sum_{j=1}^{\min(n,P)}\frac{1}{s_j^2}
$$

- 성분이 독립 등방이면 $\gamma=P/n$에 대해 $s_{\min}\approx\sqrt n\,\lvert1-\sqrt\gamma\rvert$입니다. 식 (33.10). $\gamma\to1$에서 0으로 갑니다.

- 봉우리의 위치와 모양은 통계가 아니라 선형대수에서 나옵니다. $P\gg n$에서는 특잇값이 함께 커져 조건수가 좋아집니다. 이것이 둘째 하강입니다.

---
layout: prism
heading: 이중 하강 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 세 축에서 나타납니다. 모델 크기, 에폭, 데이터양. 묶는 개념은 유효 모델 복잡도입니다.

- 능형을 넣으면 $s_j^{-2}$가 $s_j^2/(s_j^2+\lambda)^2$로 바뀝니다. $s_j\to0$에서 발산하지 않고 0으로 갑니다. 봉우리가 사라집니다.

- 이중 하강을 근거로 "큰 모델이 언제나 낫다"고 말할 수 없습니다. 정칙화한 작은 모델이 나을 수 있습니다.

- "데이터를 늘렸더니 나빠졌다"는 모델 크기를 고정했다는 조건이 있어야 성립합니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 봉우리와 최소 특잇값"
---

<DoubleDescentPlay />

---
layout: prism
heading: "실험: 봉우리는 선형대수에서 나온다"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, d0, sig = 40, 10, 0.5
W = rng.normal(size=(400, d0)) / np.sqrt(d0); beta = rng.normal(size=d0)       # 무작위 ReLU 특징 400개의 풀
def data(m):
    X = rng.normal(size=(m, d0)); return X, X @ beta + sig * rng.normal(size=m)
Xte, yte = data(2000); feat = lambda X, P: np.maximum(X @ W[:P].T, 0)
print(" P    P/n   최소 노름 해의 시험 MSE   최소 특잇값   능형(0.1)의 시험 MSE")
for P in [5, 10, 20, 30, 36, 40, 44, 60, 100, 200, 400]:
    r, s, rr = [], [], []
    for rep in range(30):
        X, y = data(n); Z, Zt = feat(X, P), feat(Xte, P)
        r.append(np.mean((Zt @ (np.linalg.pinv(Z) @ y) - yte) ** 2))
        s.append(np.linalg.svd(Z, compute_uv=False)[min(n, P) - 1])
        br = np.linalg.solve(Z.T @ Z + 0.1 * np.eye(P), Z.T @ y); rr.append(np.mean((Zt @ br - yte) ** 2))
    print(f"{P:4d}  {P / n:5.2f}   {np.median(r):12.3f}         {np.median(s):8.4f}      {np.median(rr):8.3f}")
print("\n식 (33.10)의 최소 특잇값 (n = 100):")
for g in [0.5, 0.9, 0.99, 1.5, 4.0]:
    Z = rng.normal(size=(100, int(100 * g))); sm = np.linalg.svd(Z, compute_uv=False).min()
    print(f"  gamma = {g:4.2f}: 식 {10 * abs(1 - np.sqrt(g)):6.3f}   실측 {sm:6.3f}")
vc = np.sqrt(1e7 * 16 * 14 / 1e6)
print(f"\n식 (33.7): P = 1e7, n = 1e6 의 VC 경계 = {vc:.1f}  (0-1 손실의 격차는 1 이하)")
```

</PyRunner>

---
layout: prism
heading: "연습: 경계와 봉우리"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 파라미터 $P=10^6$개의 망을 $n=5\times10^4$개로 학습합니다. $d_\mathrm{VC}\approx P\log_2P$로 두고 $\sqrt{d_\mathrm{VC}\ln n/n}$을 계산하세요. $\log_210^6\approx20$, $\ln(5\times10^4)\approx10.8$입니다.

- (b) $n=100$에서 식 (33.10)으로 $\gamma=0.9$와 $\gamma=4$의 $s_{\min}$을 구하세요. $\sqrt{0.9}\approx0.949$입니다. 가장 약한 방향의 잡음 증폭 $1/s_{\min}^2$은 몇 배 차이입니까?

- (c&#41; 특잇값 $s=0.5$인 방향의 증폭 인자를 능형 $\lambda=0.25$가 있을 때와 없을 때 구하세요. $s=10$에서는 어떻습니까?

- (d) 다음 가운데 무작위 레이블 실험이 반증하는 것을 고르세요. ㄱ. 이 망은 무작위 레이블을 외울 수 없다. ㄴ. 참 레이블이 더 빨리 학습된다. ㄷ. 가중치 감쇠가 암기를 막는다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 경계와 봉우리"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $d_\mathrm{VC}\approx2\times10^7$, $\sqrt{2\times10^7\times10.8/(5\times10^4)}=\sqrt{4320}\approx66$입니다. 공허합니다.

- (b) $\gamma=0.9$: $10\times0.051=0.51$. $\gamma=4$: $10\times1=10$. 증폭은 $(10/0.51)^2\approx380$배 차이입니다.

- (c&#41; 능형이 없으면 $1/s^2=4$, 있으면 $s^2/(s^2+\lambda)^2=0.25/0.25=1$입니다. $s=10$에서는 $0.0100$과 $0.00995$로 거의 같습니다. 능형은 약한 방향만 건드립니다.

- (d) ㄱ과 ㄷ입니다. ㄴ은 실험이 확인한 관찰이고 남은 설명의 실마리입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 편향–분산 분해는 항등식이고, U자 곡선은 $P\ll n$에서의 관찰입니다. 기댓값은 학습 집합의 재추출에 대한 것입니다.

- 균등 수렴 경계는 참이지만 오늘의 규모를 넣으면 1을 넘습니다. 숫자를 넣어 보지 않은 경계는 인용하지 않습니다.

- 무작위 레이블 실험은 용량과 명시적 정칙화에 의한 설명을 지웠고, 데이터의 구조와 알고리즘의 선호를 남겼습니다.

- 이중 하강의 봉우리는 최소 특잇값이 0에 가까워지는 자리이고, 능형을 넣으면 사라집니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">12주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">남은 길: 양성 과적합, PAC-Bayes, 안정성, 그리고 지표를 평가하는 법</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">양성 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">PAC-Bayes 경계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">알고리즘 안정성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">복잡도 지표의 평가</span></p>
</div>
</div>

---
layout: prism
heading: 양성 과적합 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 33.5.1) 최소 노름 보간자의 초과 위험이 $n\to\infty$에서 0으로 가면 과적합이 [양성(benign)]{.hl}입니다.

- (정리 33.5.1) 특징 공분산의 고윳값 $\lambda_1\geq\lambda_2\geq\cdots$로 두 유효 계수를 정의합니다. 식 (33.11):

$$
r_k(\Sigma)=\frac{\sum_{j>k}\lambda_j}{\lambda_{k+1}},\qquad R_k(\Sigma)=\frac{\big(\sum_{j>k}\lambda_j\big)^2}{\sum_{j>k}\lambda_j^2}
$$

- $k^\ast=\min\{k:r_k\geq bn\}$에 대해 $r_0/n\to0$, $k^\ast/n\to0$, $n/R_{k^\ast}\to0$이면 초과 위험이 0으로 갑니다. 식 (33.12).

- 첫 조건은 신호를 배울 수 있다는 것, 뒤의 둘은 잡음을 흘려보낼 꼬리 방향이 충분하다는 것입니다. 두 요구가 서로를 밀어냅니다.

---
layout: prism
heading: 양성 과적합 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 33.5.2) 위험은 잘려 나간 신호(편향)와 흡수된 잡음(분산)으로 갈립니다. 최소 노름 해는 잡음을 꼬리 방향에 조금씩 나누어 담습니다.

- 실습(33.5.5항): $d=1200$, $n=100$에서 모두 보간자인데 시험 위험이 $\alpha=1.5$의 0.19에서 $\alpha=0.5$의 2.92까지 갈립니다.

- $\alpha=1$에서 차원을 밀면 $d=400$에서 0.29로 가장 낮고 $d=3200$에서 2.74입니다. 과다 매개변수화는 조건입니다.

- 선형 회귀의 정리입니다. 특징이 학습되는 심층망에서는 증명되지 않았습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 보간자의 두 항"
---

<BenignPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">양성 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">PAC-Bayes 경계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">알고리즘 안정성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">복잡도 지표의 평가</span></p>
</div>
</div>

---
layout: prism
heading: PAC-Bayes 경계 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정리 33.6.1) 사전분포 $\pi$를 데이터를 보기 전에 정합니다. 임의의 사후분포 $Q$에 대해 확률 $1-\delta$ 이상으로 식 (33.14):

$$
\mathrm{kl}\big(\hat{\mathcal{L}}_Q\,\big\Vert\,\mathcal{L}_Q\big)\leq\frac{\mathrm{KL}(Q\Vert\pi)+\log\frac{2\sqrt n}{\delta}}{n}
$$

- 증명은 세 걸음입니다. 변분 표현 $\mathbb{E}_Q[\phi]\leq\mathrm{KL}(Q\Vert\pi)+\log\mathbb{E}_\pi[e^\phi]$, 지수 적률 $\mathbb{E}_S\mathbb{E}_\pi[e^{n\,\mathrm{kl}}]\leq2\sqrt n$, 마르코프 부등식.

- 둘째 걸음이 두 기댓값의 순서를 바꿉니다. $\pi$가 데이터에 의존하면 그 교환이 성립하지 않습니다.

- 균등 수렴과 다른 점: 경계가 모델족 전체가 아니라 $Q$에만 의존합니다. $Q$를 좁히면 KL이 커지고 넓히면 $\hat{\mathcal{L}}_Q$가 커집니다.

- 압축은 같은 생각의 다른 얼굴입니다. $b$비트로 적히면 격차는 $\sqrt{(b\log2+\log(1/\delta))/2n}$ 이하입니다. 식 (33.17).

---
layout: prism
heading: PAC-Bayes 경계 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 학습된 가중치를 중심에 두고 폭만 훑으면 손글씨 숫자($n=1500$)에서 최선이 1.0000입니다. $\mathrm{KL}/n\approx14.8$입니다.

- 파라미터 548개를 고정하고 $n$만 늘리면 0.6284($n=500$), 0.2423($n=128000$). 실제 시험 오류는 0.0707입니다.

- 비공허함은 망의 성질이 아니라 $\mathrm{KL}/n$의 성질입니다. 사전분포의 중심을 초깃값에 두면 KL이 563.7, 원점에 두면 607.8입니다.

- 상한을 받은 대상은 원래의 $w$가 아니라 확률적 망 $Q$입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 경계가 1 아래로 내려오는 조건"
---

<PacBayesPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">양성 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">PAC-Bayes 경계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">알고리즘 안정성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">복잡도 지표의 평가</span></p>
</div>
</div>

---
layout: prism
heading: 알고리즘 안정성
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 33.7.1) 한 표본만 다른 $S$, $S^{(i)}$에 대해 모든 $z$에서 $\lvert\ell(\mathcal{A}(S),z)-\ell(\mathcal{A}(S^{(i)}),z)\rvert\leq\epsilon$이면 [$\epsilon$-균등 안정(uniformly stable)]{.hl}입니다.

- (정리 33.7.1) 그러면 기대 일반화 격차가 $\epsilon$ 이하입니다. 증명은 표본 하나를 바꿔 넣는 논법이고, 모델족이 한 번도 등장하지 않습니다.

- (정리 33.7.2) 손실이 $l$-립시츠이고 볼록·매끄러우면 $T$걸음의 SGD는 식 (33.22):

$$
\epsilon\leq\frac{2l^2}{n}\sum_{t=1}^{T}\eta_t
$$

- $T$에 대해 단조 증가합니다. $l=1$, $\eta=10^{-3}$, $n=10^4$에서 $T=10^5$이면 0.02이고 $T=10^7$이면 2입니다.

- 모든 $z$에 대한 조건이라 실제 망에서 상수를 재기 어렵습니다. 남은 것은 방향입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">양성 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">PAC-Bayes 경계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">알고리즘 안정성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">복잡도 지표의 평가</span></p>
</div>
</div>

---
layout: prism
heading: 복잡도 지표의 평가
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch33-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 프로토콜: 하이퍼파라미터를 훑어 모델을 여럿 만들고, 지표마다 실측 격차와의 순위 상관(켄달 $\tau$)을 잽니다.

- (표 33.2) 첨예도 계열은 상대적으로 높고, 가중치 노름은 낮거나 부호가 반대이며, 파라미터 수는 부호가 반대였습니다.

- 표본 수 $n$은 격차와 거의 모든 지표를 함께 움직입니다. $n$을 고정하면 여러 상관이 줄거나 뒤집힙니다.

- 상관이 있다고 그 지표를 벌점으로 넣으면 격차가 줄어드는 것은 아닙니다. 굿하트의 법칙입니다.

</div>
</div>

---
layout: prism
heading: "실험: 스펙트럼, kl의 역함수, 안정성"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, dd, sig = 60, 600, 0.5
print("최소 노름 보간자 (n = 60, d = 600, 신호는 앞의 다섯 방향):")
print(" alpha   학습 잔차    편향     분산    초과 위험   r_0")
for al in [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]:
    lam = np.arange(1, dd + 1.0) ** (-al); bs = np.zeros(dd); bs[:5] = 1.0; out = []
    for rep in range(20):
        Z = rng.normal(size=(n, dd)) * np.sqrt(lam); e = sig * rng.normal(size=n); Zp = np.linalg.pinv(Z)
        b1, b2 = Zp @ (Z @ bs), Zp @ e
        res = np.abs(Z @ (b1 + b2) - Z @ bs - e).max()
        out.append([res, lam @ (b1 - bs) ** 2, lam @ b2 ** 2])
    r, bi, va = np.mean(out, axis=0)
    print(f"  {al:3.1f}   {r:9.1e}  {bi:6.3f}  {va:7.3f}   {bi + va:7.3f}   {lam.sum() / lam[0]:6.1f}")
kl = lambda q, p: q * np.log(q / p) + (1 - q) * np.log((1 - q) / (1 - p))
def klinv(q, c):                                   # kl(q || p) <= c 를 만족하는 가장 큰 p
    lo, hi = q, 1 - 1e-12
    for _ in range(60):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if kl(q, mid) < c else (lo, mid)
    return lo
print("\nPAC-Bayes (확률적 학습 오류 0.05, delta = 0.05):")
for KL, m in [(14.8 * 1500, 1500), (563.7, 500), (563.7, 2000), (563.7, 32000), (563.7, 128000)]:
    c = (KL + np.log(2 * np.sqrt(m) / 0.05)) / m
    print(f"  KL = {KL:8.1f}, n = {m:6d}: KL/n = {KL / m:7.4f}  경계 {klinv(0.05, c):.4f}")
for T in [1e5, 1e6, 1e7]: print(f"안정성 (l = 1, eta = 1e-3, n = 1e4), T = {T:.0e}: 경계 {2 * 1e-3 * T / 1e4:.2f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 숫자를 넣은 경계"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) kl을 풀면 $\mathcal{L}_Q\leq\hat{\mathcal{L}}_Q+\sqrt{c/2}$이고 $c$는 식 (33.14)의 우변입니다. $\mathrm{KL}=563.7$, $n=128000$, $\delta=0.05$에서 $c$와 $\sqrt{c/2}$를 구하세요. $\log(2\sqrt n/\delta)\approx9.6$입니다.

- (b) 같은 식에 $\mathrm{KL}/n=14.8$을 넣으면 어떻게 됩니까?

- (c&#41; 파라미터 548개를 각각 8비트로 적으면 $b=4384$입니다. $n=128000$, $\delta=0.05$에서 식 (33.17)의 격차 상한을 구하세요. $\log(1/\delta)\approx3$입니다.

- (d) $d=1200$, $n=100$입니다. 등방 스펙트럼의 $r_0$는 얼마이고 어느 조건이 깨집니까? $\lambda_j=j^{-3}$이면 어느 쪽이 문제입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 숫자를 넣은 경계"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $c=573.3/128000\approx0.0045$, $\sqrt{c/2}\approx0.047$입니다. 확률적 학습 오류에 0.05쯤을 더한 값이 상한입니다.

- (b) $\sqrt{14.8/2}\approx2.7$로 1을 넘습니다. kl 꼴로 풀어도 1에 붙습니다. 책의 소박한 계산이 1.0000이었던 이유입니다.

- (c&#41; $\sqrt{(4384\times0.693+3)/256000}=\sqrt{0.0119}\approx0.11$입니다. 적는 길이가 짧으면 경계가 비공허합니다.

- (d) 등방이면 $r_0=d=1200>n$이라 첫 조건(신호를 배울 수 있음)이 깨집니다. $j^{-3}$은 $r_0\approx1.2$로 신호는 배우지만 꼬리가 가벼워 잡음을 흘려보낼 방향이 없습니다. 최적은 가운데입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 보간해도 괜찮은지는 스펙트럼이 정합니다. 신호를 담을 앞쪽 방향과 잡음을 흘려보낼 꼬리 방향이 둘 다 필요합니다.

- PAC-Bayes 경계는 $\mathrm{KL}/n$이 작으면 1 아래로 내려옵니다. 사전분포는 데이터를 보기 전에 정해야 합니다.

- 안정성은 모델족을 보지 않고 알고리즘만으로 격차를 묶습니다. 걸음 수에 따라 커지는 것이 한계입니다.

- 지표는 순위 상관으로 평가하고, 교란 변수를 고정하고, 개입으로 인과를 확인합니다.

- 다음 주(34장): 남은 두 설명 가운데 하나, 알고리즘이 어느 해를 고르는가를 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
