---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module B1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 B · 1주차: 학습의 상전이</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B1</span> <span class="text-gray-900 dark:text-gray-100">그로킹 · 창발과 단계 구조</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B2</span> <span style="color:#9aa0a6;">상호정보 · 정보 병목 · 최소 기술 길이</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">그로킹의 정의와 재현 조건 (36.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지연의 정량화 (36.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 가지 설명 (36.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">사건의 시간 순서 (36.2절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지표가 만드는 계단 (36.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">심층 선형망의 계단식 학습 (36.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임계 현상과 나란히 놓기 (36.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">곡선과 기제 (36.5절)</p>
  </div>
</div>

---
layout: prism
heading: "모듈 B의 규율: 주장에 등급을 붙인다"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 6부는 "왜 작동하는가"를 다룹니다. 34장의 표 34.2가 주장을 네 등급으로 나누었고, 모듈 B는 그 등급을 계속 씁니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 등급 | 뜻 | 34장의 예 |
|---|---|---|
| <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span> | 명시된 조건 아래 증명된 것 | 경사하강은 최소 노름 보간해에 선다 (선형, 정리 34.1.1) |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | 근사와 가정을 밝히고 유도한 것 | 유효 온도가 $\eta/B$에 비례한다 (연속 극한, 가우시안 잡음) |
| <span style="color:#B07D00; font-weight:bold;">&#91;관찰&#93;</span> | 실험에서 반복해 본 것 | 평평한 최솟값이 잘 일반화한다 (교란 변수 통제 필요) |
| <span style="color:#D55E00; font-weight:bold;">&#91;은유&#93;</span> | 예측은 만들되 유도는 아닌 것 | 학습률 감쇠는 담금질이다 |

</div>

- 같은 문장 안에서 등급이 다른 주장을 섞는 것이 이 분야의 가장 흔한 혼란입니다.

- 36장이 다루는 현상은 대부분 관찰이고, 정리는 하나이며, 마지막 절의 대부분은 은유입니다.

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 33장: 고전적 경계는 보간 영역에서 공허해집니다. 경곗값은 실제로 계산해 보아야 합니다.

- 34장: 알고리즘이 해를 고릅니다. 선형 모델에서는 최소 노름 보간해와 최대 마진이 정리로 나옵니다.

- 35장: 폭과 규격이 학습의 영역(게으른 학습, 특징 학습)을 정합니다. 어느 영역에 있는지 재야 합니다.

- 세 장 모두 학습이 끝난 뒤의 해, 또는 매끄러운 궤적을 다루었습니다.

<div class="sub-item">

모듈 B의 첫 주는 매끄럽지 않은 학습 곡선을 다룹니다. 학습 정확도가 1에 닿고 한참 뒤에 시험 정확도가 오르는 경우, 규모를 키우다 어느 지점에서 능력이 생긴 것처럼 보이는 경우입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 그로킹은 어떤 조건에서 재현됩니까? "지연"은 어떻게 재야 비교할 수 있습니까?

- "가중치 감쇠를 끄면 사라진다"는 관찰은 "가중치 감쇠가 원인이다"와 어떻게 다릅니까?

- 규모 축에서 보이는 계단은 모델의 성질입니까, 지표의 성질입니까?

- 학습 곡선의 급격한 변화를 상전이라고 불러도 됩니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">그로킹의 정의와 재현 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지연의 정량화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 설명</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사건의 시간 순서</span></p>
</div>
</div>

---
layout: prism
heading: 그로킹의 정의와 재현 조건 (1/2)
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.5rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정의 36.1.1) 임곗값 $p$에 대한 지연, 식 (36.1):

$$
\tau_p=t_{\mathrm{test}}(p)-t_{\mathrm{train}}(p)
$$

<div class="sub-item">

$t_\bullet(p)=\min\{t:\text{정확도}_\bullet(t)\geq p\}$입니다.

</div>

- $\tau_p$가 $t_{\mathrm{train}}(p)$보다 자릿수로 클 때 [그로킹(grokking)]{.hl}이라 합니다.

- 정의에 임곗값 $p$가 들어 있습니다. $p$를 바꾸면 지연의 배수가 크게 달라지므로, 임곗값을 적지 않은 지연 보고는 재현할 수 없습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch36-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

<p style="font-size:0.75em; color:#9aa0a6; text-align:center; margin-top:0.4rem;">그림 36.1. 가로축이 로그입니다.</p>

</div>
</div>

---
layout: prism
heading: 그로킹의 정의와 재현 조건 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 재현 조건은 넷입니다. 어느 하나만 어긋나도 현상이 흐려집니다.

<div class="sub-item">

대수적 구조를 갖는 과제: 모듈러 산술, 순열 합성, 유한군 연산. 자연 데이터에서도 관찰되지만 훨씬 미묘합니다.

</div>

<div class="sub-item">

데이터의 일부만 보여 줄 것: 덧셈표 전체를 보여 주면 일반화할 것이 없습니다. 보여 주는 비율이 임계 근처여야 지연이 깁니다.

</div>

<div class="sub-item">

정칙화: 가중치 감쇠가 대표적이고, 끄면 시험 성능이 아예 오르지 않는 경우가 많습니다.

</div>

<div class="sub-item">

충분한 예산: 지연이 학습 포화의 수십 배이므로, 학습 손실이 0이 되었다고 멈추면 현상을 볼 수 없습니다.

</div>

- 그로킹은 학습의 보편 법칙이 아니라 특정 조건에서 잘 나타나는 현상입니다. <span style="color:#B07D00; font-weight:bold;">&#91;관찰&#93;</span>

<div class="sub-item">

조건을 하나씩 켜고 끌 수 있다는 점이 이 현상의 가치입니다. 기제를 가릴 수 있기 때문입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">그로킹의 정의와 재현 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지연의 정량화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 설명</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사건의 시간 순서</span></p>
</div>
</div>

---
layout: prism
heading: 지연의 정량화 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- "갑자기"를 수로 바꾸려면 어떤 임곗값을, 어느 곡선에서, 무엇으로 나눌지를 정해야 합니다. 관행이 셋이고 값이 서로 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 관행 | 정의 | 쓰임새와 약점 |
|---|---|---|
| 비율 | $\tau_p/t_{\mathrm{train}}(p)$ | 규모에 무관해 비교하기 좋지만 $t_{\mathrm{train}}$이 작으면 발산합니다 |
| 절대 지연 | $\tau_p$ | 예산 계획에 필요하지만 설정 간 비교에는 맞지 않습니다 |
| 구간 길이 | 학습 정확도 99% 위, 시험 정확도 20% 아래인 걸음 수 | 외웠지만 일반화하지 못한 시간을 직접 잽니다 |

</div>

- 실습(36.1.4항): 법 $m=31$, 덧셈표의 절반(480칸), 파라미터 13,311개.

<div class="sub-item">

학습 정확도는 250걸음에, 시험 정확도는 34,000걸음에 99%를 넘습니다. 지연 배수 135배, 절대 지연 33,750걸음, 구간 길이 9,500걸음입니다.

</div>

<div class="sub-item">

같은 학습에서 임곗값을 50%로 바꾸면 배수가 135배에서 60배로 떨어집니다.

</div>

---
layout: prism
heading: 지연의 정량화 (2/3)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch36-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 그림 36.2입니다.

- (a) 암기가 먼저이고 일반화는 한참 뒤입니다.

- (b) 가중치 노름은 시험 정확도가 오르기 전에 이미 내려갑니다.

- (c&#41; 학습칸이 많을수록 지연이 짧습니다.

- (d) 가중치 감쇠를 끄면 현상이 사라집니다.

</div>
</div>

---
layout: prism
heading: 지연의 정량화 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 데이터 비율: 보여 주는 칸이 많을수록 일반화 해를 뒷받침하는 제약이 많아져 지연이 짧아집니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.85em;">

| 학습칸 (비율) | 288 (30%) | 480 (50%) | 577 (60%) | 721 (75%) |
|---|---|---|---|---|
| 지연 배수 ($p=0.99$) | 40,000걸음 안에 일반화 없음 | 135배 | 45배 | 16배 |

</div>

<div class="sub-item">

지연을 학습칸 수의 거듭제곱으로 적합하면 지수 $-4.64$입니다. 이 지수를 예측하는 이론은 없습니다.

</div>

- 개입: 가중치 감쇠를 끄면 학습 정확도는 1인데 시험 정확도가 0에 머물고, 노름이 38.97 대신 255.83까지 자랍니다. 학습률을 10배 키우면 지연이 24,000걸음에서 1,250걸음으로 줄어듭니다.

- "갑자기 이해했다"는 곡선에서 따라 나오지 않습니다.

<div class="sub-item">

지표의 도약과 내부 상태의 도약은 다릅니다. 가로축이 로그라서 절벽의 상당 부분은 축이 만든 것입니다. "이해"는 설명이 아니라 이름입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">그로킹의 정의와 재현 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지연의 정량화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">세 가지 설명</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사건의 시간 순서</span></p>
</div>
</div>

---
layout: prism
heading: 세 가지 설명 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 세 설명은 서로 배타적이지 않지만 주인공으로 삼는 양이 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 설명 | 주장 | 주인공 |
|---|---|---|
| 효율성 | 암기 회로와 일반화 회로가 있고, 일반화 회로의 노름이 작습니다. 가중치 감쇠가 붙은 목적함수는 그쪽을 선호합니다. 최적화는 먼저 닿기 쉬운 암기 회로를 찾고 천천히 옮겨 갑니다. | 노름 |
| 표현 재조직 | 임베딩이 무작위 상태에서 구조화된 상태로 재조직됩니다. 모듈러 산술에서 그 구조는 삼각함수 특징입니다. | 표현 구조 |
| 회로 형성 | 부분회로가 완성되기 전까지 부분적 진전이 성능으로 나타나지 않습니다. [진행 지표(progress measure)]{.hl}를 잘 고르면 진전이 매끄럽게 보입니다. | 회로 완성도 |

</div>

- 세 양을 한 학습 안에서 함께 기록하면 적어도 순서는 확정할 수 있습니다.

---
layout: prism
heading: 세 가지 설명 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 왜 삼각함수입니까? 각 토큰을 각도 $2\pi ka/m$으로 놓으면 식 (36.2)에 따라 덧셈이 곱과 합만으로 계산됩니다:

$$
\cos\frac{2\pi k(a+b)}{m}=\cos\frac{2\pi ka}{m}\cos\frac{2\pi kb}{m}-\sin\frac{2\pi ka}{m}\sin\frac{2\pi kb}{m}
$$

<div class="sub-item">

여러 주파수 $k$의 결과를 모으면 $(a+b)\bmod m$이 유일하게 복원됩니다.

</div>

- (정의 36.2.1) [표현 구조 지표]{.hl}: 임베딩 행렬의 토큰 축을 이산 푸리에 변환하고, 직류 성분을 뺀 전력 $P_k$로 식 (36.3)을 계산합니다:

$$
S=\frac{\sum_{k\in\mathcal{T}}P_k}{\sum_{k\geq1}P_k},\qquad \mathcal{T}=\text{전력 상위 5개 주파수}
$$

<div class="sub-item">

균등하게 퍼져 있으면 $5/\lfloor m/2\rfloor$ 근처이고, 삼각함수 알고리즘을 찾았으면 1에 가깝습니다.

</div>

---
layout: prism
heading: 세 가지 설명 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (명제 36.2.1, 요지) 학습 데이터를 완전히 맞히는 두 해가 있습니다.

<div class="sub-item">

[암기 해]{.hl}는 $n_{\mathrm{train}}$개의 입력–출력 쌍을 개별적으로 저장하므로 필요한 가중치 크기가 표본 수와 함께 자랍니다.

</div>

<div class="sub-item">

[일반화 해]{.hl}는 식 (36.2)의 소수 주파수만 표현하면 되므로 표본 수와 무관합니다.

</div>

<div class="sub-item">

따라서 충분히 큰 $n_{\mathrm{train}}$에서 일반화 해의 노름이 더 작습니다.

</div>

- 가중치 감쇠가 붙은 목적함수는 일반화 해를 선호합니다. 실습에서 감쇠를 끄고 얻은 암기 해와 켜고 얻은 일반화 해는 학습 정확도가 똑같이 1이고 노름이 크게 다릅니다.

- (비고 36.2.1) 이 명제는 어느 해의 목적함수 값이 더 낮은가를 말합니다. 최적화가 그 해에 닿는 데 왜 만 걸음이 걸리는가는 말하지 않습니다.

<div class="sub-item">

두 질문은 다르고, 뒤쪽에 대한 정량적 답은 아직 없습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">그로킹의 정의와 재현 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지연의 정량화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 설명</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">사건의 시간 순서</span></p>
</div>
</div>

---
layout: prism
heading: 사건의 시간 순서 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch36-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 그림 36.3입니다.

- (a) 노름 하강은 시험 정확도보다 앞서고, 표현 구조 지표는 그렇지 않습니다.

- (b) 임베딩의 푸리에 전력이 소수의 주파수로 몰립니다.

- (c&#41; 시드별 사건 시점입니다.

- (d) 학습 정확도는 같고 노름은 다릅니다.

</div>
</div>

---
layout: prism
heading: 사건의 시간 순서 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 측정의 함정: 가중치 노름은 단조롭지 않습니다. 암기하는 동안 오르고 그 뒤에 내려갑니다.

<div class="sub-item">

"시작 대비 절반"으로 재면 상승 국면을 재게 됩니다. 책은 최댓값에서 절반을 되돌린 지점을 씁니다.

</div>

- 맞은 절반: 노름이 최댓값 48.40(걸음 2,000)에서 절반을 되돌린 지점이 걸음 7,250이고, 시험 정확도가 절반을 지나는 지점이 15,000입니다. 시드 넷 모두 같은 방향입니다.

<div class="sub-item">

"정확도가 먼저 오르고 노름이 따라 내려갔다"는 서술은 배제됩니다.

</div>

- 어긋난 절반: 표현 구조 지표가 절반을 지나는 지점은 걸음 18,000으로 정확도보다 늦습니다(시드 넷 중 셋).

<div class="sub-item">

상위 5개 주파수의 전력 비중이 $0.41\to0.48\to0.57\to0.69$로, 시험 정확도가 포화한 뒤에도 계속 오릅니다. 최종값 69.2%의 균등 기준은 $5/15=33.3\%$입니다.

</div>

- "표현이 정리되어서 일반화가 되었다"는 이 지표로는 뒷받침되지 않습니다.

---
layout: prism
heading: 순서는 인과가 아니다
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 세 설명 가운데 어느 것도 왜 그렇게 오래 걸리는가를 정량적으로 설명하지 않습니다.

<div class="sub-item">

지연이 데이터양, 가중치 감쇠, 학습률에 어떻게 의존하는지에 대한 정량 예측이 없습니다.

</div>

<div class="sub-item">

노름이 줄어서 구조가 생겼는지, 구조가 생겨서 노름이 줄었는지는 순서만으로 가려지지 않습니다. "구조"를 어떤 지표로 재느냐에 따라 순서 자체가 뒤집힙니다.

</div>

- 진행 지표를 고르는 일이 결론을 고르는 일이 되어서는 안 됩니다.

- "가중치 감쇠를 끄면 사라진다"만으로 "가중치 감쇠가 원인이다"가 되지는 않습니다.

<div class="sub-item">

인과 주장에는 개입이 필요합니다. 노름을 강제로 낮추면 일반화가 앞당겨집니까? 구조를 강제로 심으면 어떻습니까? 노름과 구조를 독립적으로 조작하기가 쉽지 않습니다.

</div>

<div class="sub-item">

가중치 감쇠 없이 초기화 스케일을 조절해 그로킹을 만들었다는 보고도 있습니다. 그렇다면 정칙화는 여러 경로 중 하나입니다.

</div>

---
layout: prism
heading: "연습: 지연과 지표 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 법 $m=31$의 모듈러 덧셈, 학습칸 480개인 실습입니다.

- (a) $t_{\mathrm{train}}(0.99)=250$, $t_{\mathrm{test}}(0.99)=34{,}000$입니다. 절대 지연과 지연 배수를 구하세요.

- (b) 무작위 임베딩에서 표현 구조 지표 $S$의 기준값은 얼마입니까? 최종 모델의 $S=0.692$는 기준값의 몇 배입니까?

- (c&#41; 가중치 노름의 사건 시점을 "시작값의 절반에 닿는 걸음"으로 정의하면 무엇이 잘못됩니까?

- (d) 어떤 논문이 "지연 60배"를, 다른 논문이 "지연 135배"를 보고했습니다. 둘이 같은 학습일 수 있습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 지연과 지표 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) $\tau=34{,}000-250=33{,}750$걸음이고, 배수는 $33{,}750/250=135$배입니다.

- (b) $\lfloor31/2\rfloor=15$이므로 기준값은 $5/15\approx0.333$입니다. $0.692/0.333\approx2.1$배입니다.

- (c&#41; 노름은 암기하는 동안 먼저 오릅니다. 시작값 기준으로 재면 상승 국면에서 값을 읽게 되거나, 하강이 시작값의 절반까지 가지 않으면 사건이 정의되지 않습니다. 최댓값에서 절반을 되돌린 지점으로 재야 합니다.

- (d) 그럴 수 있습니다. 실습의 같은 학습이 $p=0.5$에서 60배, $p=0.99$에서 135배입니다.

<div class="sub-item">

지연을 보고할 때는 임곗값과 나눗셈 방식을 함께 적습니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 그로킹은 학습 성능이 포화한 뒤 한참 지나 시험 성능이 오르는 현상입니다. 네 조건(대수적 과제, 부분 데이터, 정칙화, 충분한 예산)에서 재현됩니다.

- 지연은 임곗값과 나눗셈 방식에 따라 값이 달라집니다.

- 효율성, 표현 재조직, 회로 형성의 세 설명이 있고 주인공이 각각 노름, 표현 구조, 회로 완성도입니다.

- 확정된 것은 노름 하강이 시험 정확도 상승보다 앞선다는 순서입니다. 왜 그렇게 오래 걸리는가는 설명되지 않았습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 B · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">창발, 단계 구조, 임계 현상</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지표가 만드는 계단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">심층 선형망의 계단식 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 현상과 나란히 놓기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">곡선과 기제</span></p>
</div>
</div>

---
layout: prism
heading: 지표가 만드는 계단 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 그로킹이 시간 축의 계단이라면 창발 능력은 규모 축의 계단입니다.

- (정의 36.3.1) 규모 $N$에 대한 성능 $A(N)$이 작은 규모에서 무작위 수준에 머물다가 어떤 규모 위에서 급격히 오를 때 그 능력을 [창발적(emergent)]{.hl}이라 합니다.

<div class="sub-item">

"급격히"는 대개 로그 규모 축에서 눈으로 판정됩니다. 널리 쓰이는 지표(완전 일치, 정확도, 통과/실패)는 모두 불연속입니다.

</div>

- 과제가 $k$개의 부분으로 이루어지고 각 부분의 정확도가 $q(N)$이면 완전 일치 확률은 식 (36.4):

$$
A(N)\approx q(N)^k
$$

<div class="sub-item">

$k=5$일 때 $q=0.6$이면 $A=0.078$, $q=0.9$이면 $A=0.59$입니다. 부분별로 1.5배 오른 것이 완전 일치로는 7.6배 오른 것으로 보입니다.

</div>

- 이 곱의 법칙은 산수입니다. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

---
layout: prism
heading: "플레이그라운드: 곱의 법칙이 만드는 계단"
---

<ProductLawPlay />

---
layout: prism
heading: 지표가 만드는 계단 (2/3)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch36-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 그림 36.4: 독립인 부분 과제 $k$개를 한 입력에 담고, 같은 모델 계열을 두 지표로 평가했습니다.

- 전이 폭(10%에서 90%까지, 배가 단위): 완전 일치 0.65, 부분별 정확도 2.27, 평균 로그우도 2.25.

- 두 지표의 전이 폭 비는 $k=1$에서 정확히 1.00이고, $k=2,3,5$에서 0.98, 1.60, 1.83입니다.

</div>
</div>

---
layout: prism
heading: 지표가 만드는 계단 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 급격함은 과제가 아니라 집계 방식에서 옵니다. 다만 부분별 정확도에도 가장 빠르게 오르는 구간이 있습니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| | 주장 |
|---|---|
| 착시 쪽 | 보고된 창발 사례의 상당수가 불연속 지표를 씁니다. 연속 지표로 다시 그리면 매끄러워집니다. |
| 반대쪽 | 매끄러운 곡선에도 변곡점이 있고, 왜 거기인가는 설명되지 않았습니다. 실무에서 중요한 것이 불연속 지표인 경우도 많습니다. |
| 양쪽의 합의 | 지표를 명시하지 않은 창발 주장은 검증할 수 없습니다. 곡선의 모양은 집계 방식에 크게 의존합니다. |

</div>

- 착시 주장이 반박한 것은 "$N^\ast$ 아래에서는 능력이 전혀 없고 위에서는 있다"는 이산적 그림입니다.

<div class="sub-item">

"$q(N)$이 규모와 함께 오른다", "어떤 구간에서 가장 빠르게 오른다"는 반박되지 않았습니다. 뒤의 것은 설명이 필요한 사실이고 그 설명은 아직 없습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지표가 만드는 계단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">심층 선형망의 계단식 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 현상과 나란히 놓기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">곡선과 기제</span></p>
</div>
</div>

---
layout: prism
heading: 심층 선형망의 계단식 학습 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 앞의 두 절은 계단이 지표나 조건에서 온다는 쪽이었습니다. 이번에는 계단이 실제로 있고 그 위치가 폐형식으로 나옵니다.

- 서로 다른 자리에서 같은 모양이 나옵니다.

<div class="sub-item">

심층 선형망: 입력–출력 상관의 특이 모드가 순서대로 학습됩니다.

</div>

<div class="sub-item">

단일 인덱스 모델(35.6.3항): 방향을 찾는 국면과 함수를 맞추는 국면이 나뉩니다.

</div>

<div class="sub-item">

희소 패리티: 관련 좌표를 찾기까지 오래 걸리고, 찾은 뒤에는 빠릅니다.

</div>

<div class="sub-item">

문맥 내 학습: 유도 회로가 형성되는 시점에 손실 곡선에 굴곡이 생깁니다.

</div>

- 공통 구조는 세 조건입니다. 학습할 것이 여러 성분으로 쪼개지고, 각 성분이 지수적으로 자라되 속도가 성분의 크기에 비례하며, 크기가 자릿수로 다릅니다.

<div class="sub-item">

셋이 모두 있어야 계단이 생깁니다.

</div>

---
layout: prism
heading: 심층 선형망의 계단식 학습 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정리 36.4.1) 백색화된 입력, $\Sigma^{yx}=USV^\top$, 초기화 $W_1=a_0V^\top$, $W_2=a_0U$인 두 층 선형망을 제곱 손실의 기울기 흐름으로 학습시킵니다. 모드 크기 $a_i=u_i^\top W_2W_1v_i$는 식 (36.5)를 따릅니다: <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
\dot a_i=2a_i(s_i-a_i),\qquad a_i(t)=\frac{s_i\,e^{2s_it}}{e^{2s_it}-1+s_i/a_i(0)},\qquad a_i(0)=a_0^2
$$

- 증명의 뼈대: $W_1=BV^\top$, $W_2=UC$ ($B$, $C$는 대각)로 두면 $U$, $V$가 직교이므로 대각 성분끼리만 결합합니다.

$$
\dot b_i=-c_i(a_i-s_i),\quad \dot c_i=-(a_i-s_i)b_i\quad\Longrightarrow\quad \dot a_i=(s_i-a_i)(b_i^2+c_i^2)
$$

<div class="sub-item">

균형 초기화($b_i=c_i$)이면 $b_i^2=c_i^2=a_i$이므로 로지스틱 방정식이 됩니다.

</div>

- 모드들이 서로 독립이라는 것이 핵심입니다. 그 독립성은 정렬된 초기화에서 옵니다.

---
layout: prism
heading: 심층 선형망의 계단식 학습 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (따름정리 36.4.2) 모드 $i$가 최종값의 비율 $\varepsilon$에 도달하는 시각은 식 (36.8):

$$
t_i(\varepsilon)=\frac{1}{2s_i}\log\left(\frac{\varepsilon}{1-\varepsilon}\Big(\frac{s_i}{a_0^2}-1\Big)\right)\approx\frac{1}{2s_i}\log\frac{s_i}{a_0^2}
$$

<div class="sub-item">

큰 모드가 먼저 옵니다. 초기화가 작을수록 모든 모드가 늦어지고 간격이 벌어집니다.

</div>

- 실습(36.4.5항): 특잇값 $(3.0,1.6,0.9,0.5,0.3)$의 다섯 모드에서 예측한 시작 걸음과 측정값의 최대 차이가 9.2걸음입니다(기록 간격 10걸음).

<div class="sub-item">

균형·정렬 초기화를 작은 무작위 초기화로 바꾸면 모드가 섞이고 같은 공식의 오차가 자릿수로 커집니다.

</div>

- 식 (36.8)만으로는 예측이 되지 않습니다. $s_i$를 안다는 것은 데이터를 이미 분석했다는 뜻입니다.

<div class="sub-item">

앞의 두 모드로 시간 상수를 보정하면 나머지 세 모드의 시작 시각을 몇 퍼센트 안에서 맞힙니다. 조건부 예측 가능성입니다.

</div>

---
layout: prism
heading: "플레이그라운드: 모드별 계단과 총 손실"
---

<LinearModesPlay />

---
layout: prism
heading: "실험: 폐형식과 경사하강 비교하기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); s = np.array([3.0, 1.6, 0.9, 0.5, 0.3]); eta, a0 = 0.01, 0.01
U, _ = np.linalg.qr(rng.normal(size=(5, 5))); V, _ = np.linalg.qr(rng.normal(size=(5, 5)))
Sig = U @ np.diag(s) @ V.T
def onset(W1, W2, steps=3000):                      # 각 모드가 s_i / 2에 처음 닿는 걸음
    hit = np.full(5, -1)
    for t in range(steps):
        a = np.diag(U.T @ W2 @ W1 @ V)
        hit[(a >= s / 2) & (hit < 0)] = t
        E = W2 @ W1 - Sig
        W1, W2 = W1 - eta * W2.T @ E, W2 - eta * E @ W1.T    # 식 (36.6)
    return hit
pred = np.log(s / a0**2 - 1) / (2 * s) / eta          # 식 (36.8), epsilon = 1/2
print("예측 걸음        ", np.round(pred, 1))
print("정렬·균형 초기화 ", onset(a0 * V.T, a0 * U))
print("작은 무작위 초기화", onset(a0 * rng.normal(size=(5, 5)), a0 * rng.normal(size=(5, 5))))
```

</PyRunner>

---
layout: prism
heading: 총 손실 곡선에서는 보이지 않는 단계
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch36-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 그림 36.5: 모드별로는 계단이 다섯인데 총 손실 곡선에서는 대부분 보이지 않습니다.

- 모드 $i$가 총 손실에서 차지하는 비중은 $s_i^2/\sum_js_j^2$입니다.

- 비중 70.8%인 모드가 시작될 때 로그 손실의 하강률이 중앙값의 5.56배이고, 비중 2.0%인 모드에서는 1.06배입니다.

</div>
</div>

---
layout: prism
heading: 집계가 만드는 계단, 집계가 지우는 계단
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 손실 곡선이 매끄럽다는 사실은 내부에서 아무 일도 없었다는 증거가 아닙니다.

- 집계된 하나의 수는 성분의 구조를 감춥니다. 방향은 두 가지입니다.

<div class="sub-item">

36.3절: 완전 일치라는 집계가 없던 계단을 만들었습니다.

</div>

<div class="sub-item">

36.4절: 총 손실이라는 집계가 있는 계단을 지웠습니다.

</div>

- 책의 규약: 집계 지표로 곡선을 보고할 때 그 지표를 분해한 성분 곡선을 함께 싣습니다.

<div class="sub-item">

완전 일치라면 부분별 정확도를, 정확도라면 로그우도를 나란히 놓습니다. 두 곡선의 모양이 다르면 그 차이가 결과입니다.

</div>

- 정리 36.4.1은 선형망의 정리입니다. 비선형망에서는 성분이 특이 모드로 깔끔히 쪼개지지 않고 서로 결합합니다.

<div class="sub-item">

세 조건(성분으로 쪼개짐, 지수적 속도 의존, 크기의 자릿수 차이)을 확인하는 것은 어떤 규모에서도 할 수 있는 검사입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지표가 만드는 계단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">심층 선형망의 계단식 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임계 현상과 나란히 놓기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">곡선과 기제</span></p>
</div>
</div>

---
layout: prism
heading: 임계 현상과 나란히 놓기 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 물리에서 연속 상전이를 말하려면 셋이 필요합니다(42.2절).

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 물리의 요소 | 내용 | 학습에서의 대응 시도 |
|---|---|---|
| [질서 변수(order parameter)]{.hl} | 한쪽 상에서 0이고 다른 쪽에서 0이 아닌 양. 대칭의 깨짐과 연결됩니다. | 시험 정확도, 표현 구조 지표 |
| [임계 지수(critical exponent)]{.hl} | 임계점 근처의 거듭제곱 지수. 계의 세부에 무관합니다([보편성(universality)]{.hl}). | 지연이 데이터양을 따르는 지수 |
| [유한 크기 스케일링]{.hl} | 계 크기 $L$로 축을 다시 재면 여러 $L$의 곡선이 하나의 모곡선으로 겹칩니다. | 계 크기 후보: 데이터양, 파라미터 수, 법 $m$ |

</div>

- 가장 큰 문제는 열역학적 극한입니다. 물리의 상전이는 $L\to\infty$ 극한이 존재하고 그 극한에서 특이점이 생긴다는 전제 위에 있습니다.

<div class="sub-item">

법 $m$을 키우면 출력 클래스 수, 무작위 추측의 정확도, 필요한 주파수 개수가 함께 바뀝니다. 같은 계를 크게 만든 것이 아니라 다른 계를 만든 것입니다. 폭을 키우면 학습의 영역이 이동합니다(35.2절).

</div>

---
layout: prism
heading: 임계 현상과 나란히 놓기 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 질서 변수 후보를 요구 조건에 대어 봅니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.85em;">

| 후보 | 어긋나는 점 |
|---|---|
| 시험 정확도 | 한쪽 상에서 0이 아니라 무작위 추측 수준이고, 그 값이 $m$에 의존합니다 |
| 표현 구조 지표, 식 (36.3) | 무작위 임베딩에서도 0이 아니고, 균등 기준값이 $m$에 의존합니다 |
| 초깃값에서의 이동 거리 | 0에서 시작하지만 상과 무관하게 자랍니다 |

</div>

- 세 후보 중 어느 것도 "한쪽 상에서 정확히 0"을 만족하지 않습니다.

<div class="sub-item">

질서 변수가 없으면 대칭 깨짐도 정의되지 않고, 상전이라는 말의 물리적 내용이 대부분 사라집니다.

</div>

- 알고리즘 36.2(유한 크기 스케일링 붕괴의 시도): 곡선마다 특성 시간 $\tau_j$를 재고, $\tau_j\sim n_j^{-\alpha}$로 적합하고, $x=t/\tau_j$로 다시 그려 겹침의 흩어짐을 잰 뒤, 모양 $(t_{80}-t_{10})/\tau_j$가 $j$에 무관한지 확인합니다.

---
layout: prism
heading: 임계 현상과 나란히 놓기 (3/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch36-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 1em; }
.slidev-layout { font-size: 0.95em; }
</style>

- 그림 36.6: 지연의 거듭제곱 적합은 지수 $-5.28$, $R^2=0.957$입니다(시험 50% 기준).

- 함정 1: 임계점 $n_c$를 자유 파라미터로 넣으면 $n_c=280$에서 지수 $-2.64$, $R^2=0.975$가 됩니다. 지수가 절반이 되었는데 적합은 더 좋아졌습니다.

- 함정 2: 시간축을 지연으로 나누면 흩어짐이 0.447에서 0.018로 줄지만, 50% 지점은 정의상 겹칩니다. 모양 $(t_{80}-t_{10})/\tau$는 0.583에서 0.827까지 흩어집니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지표가 만드는 계단</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">심층 선형망의 계단식 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 현상과 나란히 놓기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">곡선과 기제</span></p>
</div>
</div>

---
layout: prism
heading: 곡선과 기제 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 두 곡선이 비슷하다는 것은 두 기제가 같다는 뜻이 아닙니다. 이 장에서 같은 모양의 곡선이 네 가지 기제에서 나왔습니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.85em;">

| 기제 | 이 장의 자리 | 그 기제가 예측하는 다른 것 |
|---|---|---|
| 로지스틱 동역학 | 식 (36.5) | 성분별로 분해하면 계단이 또렷해집니다 |
| 곱의 법칙 | 식 (36.4) | $k$를 바꾸면 급격함이 따라 움직입니다 |
| 목적함수의 두 최소점 사이 이동 | 36.2절의 효율성 설명 | 두 해의 노름이 다릅니다 (36.2.5항) |
| 임계 근처의 발산 | 물리적 상전이 | 지수가 계에 무관합니다 |

</div>

- 곡선만으로는 넷이 구별되지 않습니다. 구별하려면 각 기제가 예측하는 다른 것을 재야 합니다.

- 같은 모양의 곡선을 보았을 때, 그 모양을 만들 수 있는 기제를 모두 적고 각각이 예측하는 다른 것을 잽니다.

---
layout: prism
heading: 곡선과 기제 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 36장의 성과를 등급으로 적으면 다음과 같습니다(36.5.6항).

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.85em;">

| 등급 | 이 장의 내용 |
|---|---|
| <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span> | 정리 36.4.1 하나 (두 층 선형망의 모드별 해) |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | 식 (36.4)의 곱의 법칙. 산수이고 검증되었습니다. |
| <span style="color:#B07D00; font-weight:bold;">&#91;관찰&#93;</span> | 지연이 데이터양의 거듭제곱을 따른다는 것, 곡선들이 시간축 재조정으로 상당히 겹친다는 것 |
| <span style="color:#D55E00; font-weight:bold;">&#91;은유&#93;</span> | 질서 변수, 임계 지수, 보편성, 상전이 |

</div>

- "임계 지수"는 보편성이 확인되기 전까지 은유이고, "유한 크기 스케일링"은 열역학적 극한이 정의되기 전까지 절차의 이름입니다.

<div class="sub-item">

임계 지수에 뜻이 있는 이유는 서로 다른 계에서 같은 값이 나오기 때문입니다. 한 계에서 잘 맞는다는 것은 근거가 되지 않습니다.

</div>

---
layout: prism
heading: "연습: 곱의 법칙과 계단의 위치"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $A=q^k$에서 $A$가 0.1에서 0.9까지 가는 데 필요한 $q$의 구간을 $k=1$과 $k=5$에 대해 구하세요. $0.1^{1/5}\approx0.631$, $0.9^{1/5}\approx0.979$입니다.

- (b) $\mathrm{d}\log A/\mathrm{d}\log N$을 $q$의 로그 미분으로 적으세요.

- (c&#41; $a_0^2=10^{-4}$인 두 층 선형망에서 $s_1=3.0$, $s_2=1.6$인 모드의 시작 시각을 $t_i\approx\frac{1}{2s_i}\log\frac{s_i}{a_0^2}$로 구하세요. $\ln(3\times10^4)\approx10.31$, $\ln(1.6\times10^4)\approx9.68$입니다.

- (d) $a_0^2$을 $10^{-8}$로 줄이면 두 시각의 차이는 어떻게 됩니까? $\ln10^4\approx9.21$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 곱의 법칙과 계단의 위치"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $k=1$: $q\in[0.1,\,0.9]$. $k=5$: $q\in[0.631,\,0.979]$. $q$가 이미 0.63에 이른 뒤에야 완전 일치가 0.1을 넘습니다.

- (b) $\log A=k\log q$이므로 $\dfrac{\mathrm{d}\log A}{\mathrm{d}\log N}=k\,\dfrac{\mathrm{d}\log q}{\mathrm{d}\log N}$입니다. 로그 기울기가 $k$배입니다.

- (c&#41; $t_1\approx10.31/6.0\approx1.72$, $t_2\approx9.68/3.2\approx3.03$입니다. 차이는 약 1.31입니다.

- (d) 두 로그에 각각 9.21이 더해집니다. $t_1\approx19.52/6.0\approx3.25$, $t_2\approx18.89/3.2\approx5.90$이고 차이는 약 2.65입니다.

<div class="sub-item">

차이 $t_2-t_1$에는 $\frac{1}{2}\big(\frac{1}{s_2}-\frac{1}{s_1}\big)\log\frac{1}{a_0^2}$ 항이 있습니다. 초기화를 작게 하면 계단 사이가 벌어집니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 규모 축의 계단 가운데 상당 부분은 곱의 법칙 $A\approx q^k$에서 옵니다. 반박된 것은 계단 모양이고, 능력이 규모와 함께 오른다는 사실은 남습니다.

- 두 층 선형망에서는 계단이 정리로 나옵니다. 시작 시각은 $\frac{1}{2s_i}\log\frac{s_i}{a_0^2}$이고, 정렬·균형 초기화가 조건입니다.

- 집계는 없던 계단을 만들기도 하고 있는 계단을 지우기도 합니다.

- 질서 변수 후보가 요구 조건을 만족하지 않으므로 "상전이"는 은유 등급입니다.

- 강의 뒤 읽기: 36.1–36.5절.

- 다음 주: 결정론적 망의 상호정보, 상호정보 추정, 정보 병목(37.1–37.3절), 압축 단계 논쟁, 최소 기술 길이(37.4–37.5절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
