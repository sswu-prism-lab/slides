---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 12 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-12/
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
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">인공지능</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">12주차: 비모수 모델, 앙상블, 신경망</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">인공지능융합학부</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">2027년 봄학기</p>
</div>

---
layout: prism
heading: 과목 커리큘럼
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">서론과 지능형 에이전트</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">탐색에 의한 문제 해결</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">국소 탐색과 게임</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">게임 탐색과 제약 충족</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">CSP 탐색과 명제 논리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">논리 추론과 1차 논리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">지식 표현, 계획, 불확실성</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">중간고사</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">베이즈 네트워크</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">시간적 추론과 의사결정</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">예제로부터의 학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span class="text-gray-900 dark:text-gray-100">비모수 모델과 신경망</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">딥러닝과 강화학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">언어, 비전, AI 윤리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">기말고사</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">비모수 모델</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">서포트 벡터 머신</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">앙상블 학습</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">신경망</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">역전파</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">신경망의 훈련</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">비모수 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모수 모델과 비모수 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">k-최근접 이웃</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">서포트 벡터 머신</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">앙상블 학습</span></p>
  </div>

</div>

---
layout: prism
heading: 모수 모델과 비모수 모델
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.954em;">

- 지난주의 선형 모델은 훈련 집합을 정해진 개수의 가중치로 요약합니다. 훈련이 끝나면 데이터를 버려도 됩니다. 이런 모델을 <span class="hl">모수 모델</span>(parametric model)이라고 합니다.
  - 점 8개를 지나는 직선의 가중치는 2개입니다. 점이 800만 개여도 가중치는 2개입니다.
  - 실제 함수가 직선에 가깝지 않으면 데이터가 더 많아도 소용이 없습니다.

- <span class="hl">비모수 모델</span>(nonparametric model)은 매개변수의 개수가 정해져 있지 않고 데이터와 함께 커집니다.
  - 가장 단순한 것은 <span class="hl">모든 훈련 예제</span>를 그대로 두었다가 예측할 때 찾아보는 것입니다. 사례 기반 학습이라고 합니다.
  - 결정 트리도 비모수 모델입니다. 데이터가 많아지면 노드가 더 늘어날 수 있습니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.88em;">

| | 모수 모델 | 비모수 모델 |
|---|---|---|
| 저장하는 것 | 정해진 개수의 가중치 | 예제 (또는 예제와 함께 커지는 구조) |
| 가정 | 함수의 형태에 대한 강한 가정 | 약한 가정: 비슷한 입력은 출력도 비슷하다 |
| 데이터가 적을 때 | 가정이 맞으면 잘 작동 | 과적합하기 쉬움 |
| 데이터가 많을 때 | 정해진 형태 이상으로 좋아지지 못함 | 아주 복잡한 함수도 맞출 수 있음 |
| 예측 한 번의 비용 | 작음 | 훈련 집합과 함께 커짐 |

</div>

</div>

---
layout: prism
heading: k-최근접 이웃
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.853em;">

<div style="display: grid; grid-template-columns: 1.35fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 데이터: 학생 18명의 주당 공부 시간과 하루 수면 시간, 그리고 퀴즈 통과 여부.

- <span class="hl">$k$-최근접 이웃</span>($k$-nearest neighbors, $k$-NN): 새 입력 $\mathbf{x}_q$가 주어지면
  - 훈련 예제 중 $\mathbf{x}_q$에 가장 가까운 $k$개를 찾습니다.
  - 분류: 이웃들의 <span class="hl">다수결</span>을 출력합니다. 회귀: 이웃들의 평균을 출력합니다.

- 훈련 단계가 없습니다. 모든 일은 예측할 때 일어납니다.

- 거리는 보통 유클리드 거리입니다.

$$d(\mathbf{x}_q, \mathbf{x}_j) = \sqrt{\textstyle\sum_i (x_{q,i} - x_{j,i})^2}$$

- 새 학생 (7.5, 6.0)
  - $k = 1$: 가장 가까운 이웃은 실패한 학생입니다. 예측은 <span class="hl">실패</span>.
  - $k = 3$: 통과 2, 실패 1. 예측은 <span class="hl">통과</span>.
  - $k = 5$: 통과 4, 실패 1. 예측은 통과.

</div>
<div>

<svg viewBox="0 0 320 250" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M34 10 L34 214 L308 214" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <text x="34" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <text x="88" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="142" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="196" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="250" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <text x="304" y="228" text-anchor="middle" style="font-size: 10px; fill: currentColor;">10</text>
  <text x="28" y="217.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="28" y="177.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">5</text>
  <text x="28" y="137.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="28" y="97.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">7</text>
  <text x="28" y="57.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <text x="28" y="17.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">9</text>
  <ellipse cx="236.5" cy="134.0" rx="42.9" ry="63.7" style="fill: none; stroke: #5c60a8; stroke-width: 1.2; stroke-dasharray: 4 3;"/>
  <path d="M236.5 134.0 L225.7 134.0" style="stroke: #5c60a8; stroke-width: 1.3; fill: none;"/>
  <path d="M236.5 134.0 L250.0 174.0" style="stroke: #5c60a8; stroke-width: 1.3; fill: none;"/>
  <path d="M236.5 134.0 L204.1 102.0" style="stroke: #5c60a8; stroke-width: 1.3; fill: none;"/>
  <circle cx="255.4" cy="42.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="282.4" cy="146.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="223.0" cy="70.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="204.1" cy="34.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="250.0" cy="174.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="279.7" cy="70.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="166.3" cy="90.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="109.6" cy="158.0" r="4.6" style="fill: #4ba08f;"/>
  <circle cx="204.1" cy="102.0" r="4.6" style="fill: #4ba08f;"/>
  <rect x="48.7" y="165.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="83.8" y="85.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="105.4" y="53.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="48.7" y="41.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="129.7" y="157.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="86.5" y="189.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="175.6" y="201.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="221.5" y="129.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <rect x="140.5" y="105.8" width="8.4" height="8.4" style="fill: #e2913b;"/>
  <path d="M230.5 134.0 h12 M236.5 128.0 v12" style="stroke: #c2410c; stroke-width: 2.6; fill: none;"/>
  <text x="227.5" y="149.0" text-anchor="end" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">새 학생</text>
  <text x="308" y="244" text-anchor="end" style="font-size: 10.5px; fill: currentColor;">주당 공부 시간</text>
  <text x="40" y="18" style="font-size: 10.5px; fill: currentColor;">하루 수면 시간</text>
  <circle cx="200" cy="15" r="4.2" style="fill: #4ba08f;"/><text x="208" y="18.5" style="font-size: 10px; fill: currentColor;">통과</text>
  <rect x="246" y="11" width="8" height="8" style="fill: #e2913b;"/><text x="258" y="18.5" style="font-size: 10px; fill: currentColor;">실패</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: k의 선택과 거리의 측정
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

- $k$는 초매개변수이며 모델의 복잡도를 조절합니다.
  - $k = 1$: 모든 훈련 점이, 특이한 점까지도, 자기 주변을 결정합니다. 훈련 오차는 0입니다: <span class="hl">과적합</span>.
  - 큰 $k$: 넓은 영역에서 투표하므로 세부가 사라집니다: <span class="hl">과소적합</span>.

- $k$는 교차 검증으로 고릅니다. 학생 18명에 대한 하나 빼기 교차 검증(leave-one-out): 각 학생을 나머지 17명으로 예측합니다.

<div style="margin: 0.3rem auto 0 auto; width: 62%; font-size: 0.88em;">

| $k$ | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| 18명 중 오류 | 7 | 3 | <span class="hl">2</span> | 4 | 4 |

</div>

- 거리는 <span class="hl">단위</span>에 따라 달라집니다. 공부 시간을 분으로 적으면 수면은 거의 반영되지 않습니다. 먼저 모든 속성의 척도를 맞춥니다. 예를 들어 평균 0, 표준편차 1로 바꿉니다.

- <span class="hl">차원의 저주</span>(curse of dimensionality): 속성이 많으면 최근접 이웃이 가깝지 않습니다. 단위 입방체에 고르게 퍼진 점 1,000,000개에서 가장 가까운 이웃 10개를 담는 상자의 한 변은 2차원에서 0.003, 17차원에서 0.5, 200차원에서 0.94입니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 k-NN"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.879em;">

<div style="display: grid; grid-template-columns: 1.25fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 훈련 예제 8개(네모는 실패, 원은 통과)와 새 점 $q = (6, 4)$가 있습니다.

- (a) $q$에서 각 점까지의 유클리드 거리의 <span class="hl">제곱</span>을 구하고 가까운 순서로 늘어놓으세요. 순서만 필요하므로 제곱근은 구하지 않아도 됩니다.

- (b) $k = 1$, $k = 3$, $k = 5$일 때의 예측을 구하세요.

- &#40;c&#41; $k = 8$이면 어떻게 되나요? 이 결과에서 $k$를 고를 때의 주의점 두 가지를 말해 보세요.

- (d) 이 훈련 집합에서 $k = 1$의 훈련 오차는 얼마인가요? 그것이 좋은 모델이라는 뜻인가요?

</div>
<div>

<svg viewBox="0 0 270 225" style="width: 78%; display: block; margin: 0 auto;">
  <path d="M24 206 L24 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 206 L258 206" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M50 206 L50 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 182 L258 182" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M76 206 L76 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 158 L258 158" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M102 206 L102 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 134 L258 134" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M128 206 L128 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 110 L258 110" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M154 206 L154 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 86 L258 86" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M180 206 L180 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 62 L258 62" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M206 206 L206 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 38 L258 38" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M232 206 L232 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M24 14 L258 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M258 206 L258 14" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="24" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <text x="76" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="18" y="161.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="128" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="18" y="113.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="180" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="18" y="65.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="232" y="219" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <text x="18" y="17.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <rect x="45.5" y="153.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="58" y="153" style="font-size: 11px; font-weight: 700; fill: currentColor;">A</text>
  <rect x="71.5" y="81.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="84" y="81" style="font-size: 11px; font-weight: 700; fill: currentColor;">B</text>
  <rect x="123.5" y="177.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="136" y="177" style="font-size: 11px; font-weight: 700; fill: currentColor;">C</text>
  <rect x="149.5" y="105.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="162" y="105" style="font-size: 11px; font-weight: 700; fill: currentColor;">D</text>
  <circle cx="128" cy="62" r="5" style="fill: #4ba08f;"/>
  <text x="136" y="57" style="font-size: 11px; font-weight: 700; fill: currentColor;">E</text>
  <circle cx="206" cy="134" r="5" style="fill: #4ba08f;"/>
  <text x="214" y="129" style="font-size: 11px; font-weight: 700; fill: currentColor;">F</text>
  <circle cx="206" cy="38" r="5" style="fill: #4ba08f;"/>
  <text x="214" y="33" style="font-size: 11px; font-weight: 700; fill: currentColor;">G</text>
  <circle cx="232" cy="86" r="5" style="fill: #4ba08f;"/>
  <text x="240" y="81" style="font-size: 11px; font-weight: 700; fill: currentColor;">H</text>
  <path d="M174 110 h12 M180 104 v12" style="stroke: #c2410c; stroke-width: 2.6; fill: none;"/>
  <text x="188" y="124" style="font-size: 11px; font-weight: 700; fill: #c2410c;">q</text>
</svg>

<div style="font-size: 0.72em; margin-top: 0.3rem;">

| | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| $x_1$ | 1 | 2 | 4 | 5 | 4 | 7 | 7 | 8 |
| $x_2$ | 2 | 5 | 1 | 4 | 6 | 3 | 7 | 5 |
| 클래스 | 실패 | 실패 | 실패 | 실패 | 통과 | 통과 | 통과 | 통과 |

</div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: 손으로 하는 k-NN"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.949em;">

- (a) $q = (6, 4)$에서의 거리 제곱. 예를 들어 D: $(5 - 6)^2 + (4 - 4)^2 = 1$.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.88em;">

| 점 | D | F | H | E | G | C | B | A |
|---|---|---|---|---|---|---|---|---|
| 거리 제곱 | 1 | 2 | 5 | 8 | 10 | 13 | 17 | 29 |
| 클래스 | 실패 | 통과 | 통과 | 통과 | 통과 | 실패 | 실패 | 실패 |

</div>

- (b) $k = 1$: D 하나뿐이므로 <span class="hl">실패</span>. $k = 3$: D, F, H는 통과 2, 실패 1이므로 <span class="hl">통과</span>. $k = 5$: 통과 4, 실패 1이므로 통과.
  - D는 통과한 학생들 한가운데에 있는 실패한 학생입니다. $k = 1$이면 이 점 하나가 결정하고, $k = 3$이면 투표에서 집니다.

- &#40;c&#41; $k = 8$이면 모든 점이 투표합니다. 통과 4, 실패 4로 <span class="hl">동점</span>입니다.
  - 클래스가 둘이면 홀수 $k$를 써서 동점이 생기지 않게 합니다.
  - $k = N$이면 예측이 $q$와 무관해집니다. 훈련 집합의 다수 클래스일 뿐입니다.

- (d) 훈련 오차는 0입니다. 훈련 점의 가장 가까운 이웃은 자기 자신(거리 0)이기 때문입니다. 이것은 새 점에 대해 아무것도 말해 주지 않습니다. 오차는 교차 검증에서처럼 빼 둔 예제로 재야 합니다.

</div>

---
layout: prism
heading: "Playground: k-최근접 이웃"
---

<KnnPlayground lang="ko" />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">비모수 모델</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">서포트 벡터 머신</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">최대 마진</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">커널 트릭</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">앙상블 학습</span></p>
  </div>

</div>

---
layout: prism
heading: 서포트 벡터 머신
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.896em;">

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 선형 분리 가능한 데이터에는 분리하는 직선이 무한히 많습니다. 어느 것이 가장 좋을까요?

- <span class="hl">서포트 벡터 머신</span>(support vector machine, SVM)은 <span class="hl">마진</span>(margin), 즉 경계 주위의 빈 띠의 너비가 가장 큰 분리자를 고릅니다. 모든 점에서 먼 경계가 일반화를 잘합니다.

- 분류기는 $h(\mathbf{x}) = \operatorname{sign}(\mathbf{w} \cdot \mathbf{x} + b)$이고, 클래스는 $y = +1$ 또는 $-1$로 적습니다.

$$\text{최소화 } \tfrac{1}{2} \lVert \mathbf{w} \rVert^2 \quad \text{조건: 모든 } j \text{에 대해 } y_j (\mathbf{w} \cdot \mathbf{x}_j + b) \ge 1$$

- 마진의 너비는 $2 / \lVert \mathbf{w} \rVert$입니다. 볼록 문제이므로 최적해가 하나뿐입니다.

- 띠의 가장자리에 놓인 점이 <span class="hl">서포트 벡터</span>입니다. 경계는 이 점들만으로 정해집니다. 오른쪽: (1, 1)과 (3, 3), $\mathbf{w} = (0.5, 0.5)$, $b = -2$, 마진 2.83.

</div>
<div>

<svg viewBox="0 0 290 250" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M30 8 L30 232 L282 232" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <path d="M30.0 140.0 L134.0 232.0" style="stroke: currentColor; stroke-opacity: 0.55; stroke-width: 1; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M30.0 48.0 L238.0 232.0" style="stroke: #c2410c; stroke-width: 2.2; fill: none;"/>
  <path d="M102.8 20.4 L269.2 167.6" style="stroke: currentColor; stroke-opacity: 0.55; stroke-width: 1; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M82.0 186.0 L186.0 94.0" style="stroke: #5c60a8; stroke-width: 1.4; fill: none;"/>
  <rect x="77.5" y="181.5" width="9" height="9" style="fill: #e2913b;"/>
  <rect x="35.9" y="153.9" width="9" height="9" style="fill: #e2913b;"/>
  <rect x="103.5" y="218.3" width="9" height="9" style="fill: #e2913b;"/>
  <rect x="46.3" y="204.5" width="9" height="9" style="fill: #e2913b;"/>
  <circle cx="186.0" cy="94.0" r="5" style="fill: #4ba08f;"/>
  <circle cx="238.0" cy="117.0" r="5" style="fill: #4ba08f;"/>
  <circle cx="160.0" cy="38.8" r="5" style="fill: #4ba08f;"/>
  <circle cx="248.4" cy="48.0" r="5" style="fill: #4ba08f;"/>
  <circle cx="82.0" cy="186.0" r="10" style="fill: none; stroke: #5c60a8; stroke-width: 1.8;"/>
  <circle cx="186.0" cy="94.0" r="10" style="fill: none; stroke: #5c60a8; stroke-width: 1.8;"/>
  <text x="101.0" y="156.0" text-anchor="end" style="font-size: 10.5px; font-weight: 700; fill: #5c60a8;">마진</text>
  <text x="200.0" y="98.0" style="font-size: 10px; fill: #5c60a8;">서포트 벡터</text>
  <text x="37.8" y="36.5" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">x₁ + x₂ = 4</text>
  <text x="282" y="246" text-anchor="end" style="font-size: 10.5px; fill: currentColor;">x₁</text><text x="18" y="16" style="font-size: 10.5px; fill: currentColor;">x₂</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 소프트 마진과 커널 트릭
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.868em;">

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 데이터가 선형 분리 가능하지 않으면 두 가지 방법이 있습니다.

- <span class="hl">소프트 마진</span>(soft margin): 몇 개의 점이 띠 안이나 반대쪽에 놓이는 것을 벌점을 주고 허용합니다. 초매개변수 $C$가 넓은 마진과 적은 위반 사이의 균형을 정합니다.

- <span class="hl">새 특징</span>: 더 높은 차원에서는 분리 가능해질 수 있습니다.
  - 예: 커피를 0–1잔 마신 학생은 졸려서, 5–6잔 마신 학생은 불안해서 실패했고, 2–4잔 마신 학생은 통과했습니다. $x$의 문턱 하나로는 나눌 수 없지만, 특징 $(x - 3)^2$을 더하면 직선 하나로 나뉩니다.

- <span class="hl">커널 트릭</span>(kernel trick): SVM은 예제를 내적 $\mathbf{x}_j \cdot \mathbf{x}_k$의 형태로만 씁니다. 내적을 <span class="hl">커널 함수</span> $K(\mathbf{x}_j, \mathbf{x}_k)$로 바꾸면, 새 특징을 계산하지 않고도 높은 차원에서 분리자를 찾습니다.
  - 다항식: $K(\mathbf{x}, \mathbf{z}) = (1 + \mathbf{x} \cdot \mathbf{z})^d$. 가우스: $K(\mathbf{x}, \mathbf{z}) = e^{-\gamma \lVert \mathbf{x} - \mathbf{z} \rVert^2}$.

- 원래 공간에서 보면 경계는 곡선이 됩니다.

</div>
<div>

<svg viewBox="0 0 300 250" style="width: 100%; display: block; margin: 0 auto;">
  <text x="10" y="14" style="font-size: 10.5px; fill: currentColor;">커피 잔 수 x: 문턱 하나로는 나눌 수 없음</text>
  <path d="M30 36 L282 36" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <rect x="39.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="44" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <rect x="75.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="80" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <circle cx="116" cy="36" r="5" style="fill: #4ba08f;"/>
  <text x="116" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <circle cx="152" cy="36" r="5" style="fill: #4ba08f;"/>
  <text x="152" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
  <circle cx="188" cy="36" r="5" style="fill: #4ba08f;"/>
  <text x="188" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <rect x="219.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="224" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">5</text>
  <rect x="255.5" y="31.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="260" y="54" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="10" y="80" style="font-size: 10.5px; fill: currentColor;">새 특징 (x − 3)²을 더하면: 직선으로 나눌 수 있음</text>
  <path d="M30 88 L30 222 L282 222" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <text x="24" y="225.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">0</text>
  <text x="24" y="169.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="24" y="99.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">9</text>
  <rect x="39.5" y="91.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="44" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <rect x="75.5" y="161.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="80" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <circle cx="116" cy="208" r="5" style="fill: #4ba08f;"/>
  <text x="116" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <circle cx="152" cy="222" r="5" style="fill: #4ba08f;"/>
  <text x="152" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
  <circle cx="188" cy="208" r="5" style="fill: #4ba08f;"/>
  <text x="188" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <rect x="219.5" y="161.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="224" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">5</text>
  <rect x="255.5" y="91.5" width="9" height="9" style="fill: #e2913b;"/>
  <text x="260" y="236" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M30 187.0 L282 187.0" style="stroke: #c2410c; stroke-width: 2; fill: none;"/>
  <text x="282" y="182.0" text-anchor="end" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">(x − 3)² = 2.5</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">비모수 모델</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">서포트 벡터 머신</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">앙상블 학습</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">배깅과 랜덤 포레스트</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">부스팅</span></p>
  </div>

</div>

---
layout: prism
heading: 배깅과 랜덤 포레스트
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.867em;">

- <span class="hl">앙상블 학습</span>(ensemble learning): 여러 모델(기반 모델)을 훈련하고 예측을 합칩니다. 위원회가 가장 뛰어난 위원 한 명보다 나을 때가 많습니다.

- 투표가 왜 도움이 될까요? 각각 80% 맞히고 오류가 서로 <span class="hl">독립</span>인 분류기 5개를 생각합시다. 다수결이 틀리려면 한꺼번에 3개 이상이 틀려야 합니다.

$$P(\text{다수결이 맞음}) = \binom{5}{3} 0.8^3\, 0.2^2 + \binom{5}{4} 0.8^4\, 0.2 + 0.8^5 = 0.942$$

- 실제로는 모델들이 같은 데이터에서 배우므로 오류가 상관되어 있습니다. 과제는 모델들을 서로 <span class="hl">다르게</span> 만드는 것입니다.

- <span class="hl">배깅</span>(bagging): 원래의 $N$개에서 $N$개를 <span class="hl">복원 추출</span>해서(부트스트랩 표본) 훈련 집합 $K$개를 만듭니다. 각각에서 모델 하나씩을 훈련합니다. 분류는 투표로, 회귀는 평균으로 합칩니다.
  - 깊은 결정 트리처럼 불안정한 모델에 가장 효과적입니다.

- <span class="hl">랜덤 포레스트</span>(random forest)는 결정 트리의 배깅에 차이를 하나 더 넣습니다. 분할할 때마다 무작위로 고른 일부 속성만 쓸 수 있습니다 ($n$개 중 약 $\sqrt{n}$개).
  - 조정할 것이 적고 과적합에 강하지만, 트리 수백 개는 더 이상 읽을 수 없습니다.

</div>

---
layout: prism
heading: 부스팅
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- 배깅은 모델들을 독립적으로 훈련합니다. <span class="hl">부스팅</span>(boosting)은 하나씩 차례로 훈련하며, 새 모델은 앞의 모델들이 틀린 예제에 집중합니다.

- <span class="hl">AdaBoost</span>는 <span class="hl">가중치가 붙은</span> 훈련 예제를 씁니다.
  - 같은 가중치로 시작해서 첫 모델을 훈련합니다.
  - 틀린 예제의 가중치를 올리고 나머지는 내립니다. 가중치를 바꾼 예제로 다음 모델을 훈련합니다.
  - $K$번 반복합니다. 최종 답은 투표이며, 더 정확한 모델의 발언권이 더 큽니다.

- 기반 모델은 찍는 것보다 조금 나은 <span class="hl">약한 학습기</span>(weak learner)면 됩니다. 흔히 <span class="hl">결정 그루터기</span>(decision stump), 즉 검사가 하나뿐인 트리를 씁니다. 예: 학생 18명에 대한 그루터기 ("공부 시간 > 4.5 → 통과").

<div style="margin: 0.3rem auto 0 auto; width: 74%; font-size: 0.88em;">

| 그루터기의 수 | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| 투표의 훈련 오류 (18명 중) | 3 | 2 | 2 | 2 | 0 |

</div>

- 그루터기 9개는 특이한 두 명까지 포함해 18명을 모두 맞춥니다. 부스팅도 잡음에 과적합할 수 있으므로 반복 횟수는 검증으로 고릅니다.

- <span class="hl">그레이디언트 부스팅</span>(gradient boosting)은 새 모델을 남아 있는 오차에 맞춥니다. 표 형태의 데이터에서 가장 성공적인 방법에 속합니다.

</div>

---
layout: prism
heading: "실습: k-NN과 AdaBoost"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
from math import log, exp
# (hours of study per week, hours of sleep per night, 1 = passed)
data = [(8.2, 8.3, 1), (9.2, 5.7, 1), (7.0, 7.6, 1), (6.3, 8.5, 1), (8.0, 5.0, 1), (9.1, 7.6, 1),
        (4.9, 7.1, 1), (2.8, 5.4, 1), (6.3, 6.8, 1), (0.7, 5.1, 0), (2.0, 7.1, 0), (2.8, 7.9, 0),
        (0.7, 8.2, 0), (3.7, 5.3, 0), (2.1, 4.5, 0), (5.4, 4.2, 0), (7.1, 6.0, 0), (4.1, 6.6, 0)]
n = len(data)
# 1) k-nearest neighbors, with leave-one-out cross-validation to choose k
def knn(train, q, k):
    nearest = sorted(train, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:k]
    return 1 if 2 * sum(p[2] for p in nearest) > k else 0
print("new student (7.5, 6.0):", {k: "pass" if knn(data, (7.5, 6.0), k) else "fail" for k in (1, 3, 5)})
for k in (1, 3, 5, 7, 9, 17):
    errors = sum(knn(data[:i] + data[i + 1:], data[i], k) != data[i][2] for i in range(n))
    print(f"k = {k:2d}: {errors:2d} errors of {n} when each student is left out in turn")
# 2) AdaBoost with decision stumps: (attribute, threshold, output above the threshold)
stumps = []
for f in (0, 1):
    values = sorted({p[f] for p in data})
    for a, b in zip(values, values[1:]):
        stumps += [(f, (a + b) / 2, 1), (f, (a + b) / 2, 0)]
predict = lambda s, p: s[2] if p[s[0]] > s[1] else 1 - s[2]
w = [1 / n] * n; ensemble = []
for rnd in range(1, 10):
    error, s = min((sum(wi for wi, p in zip(w, data) if predict(s, p) != p[2]), s) for s in stumps)
    z = 0.5 * log((1 - error) / error)                      # the weight of this stump in the vote
    w = [wi * exp(z if predict(s, p) != p[2] else -z) for wi, p in zip(w, data)]  # raise the mistakes
    w = [wi / sum(w) for wi in w]; ensemble.append((z, s))
    vote = lambda p: 1 if sum(z if predict(s, p) else -z for z, s in ensemble) > 0 else 0
    wrong = sum(vote(p) != p[2] for p in data)
    rule = f"{'study' if s[0] == 0 else 'sleep'} > {s[1]:.2f} -> {'pass' if s[2] else 'fail'}"
    print(f"round {rnd}: {rule:22s} weighted error {error:.3f}  errors of the vote {wrong}")
```

</PyRunner>

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">모수 모델</span>은 데이터를 정해진 개수의 가중치로 요약합니다. <span class="hl">비모수 모델</span>은 데이터와 함께 커집니다.

- <span class="hl">$k$-최근접 이웃</span>은 가장 가까운 훈련 예제 $k$개의 투표로 예측합니다. $k$가 작으면 과적합하고 크면 과소적합합니다. 속성의 척도를 맞춰야 하고, 차원이 높으면 어려워집니다.

- <span class="hl">서포트 벡터 머신</span>은 마진이 가장 큰 분리자를 찾습니다. 서포트 벡터만 영향을 줍니다. 커널을 쓰면 경계가 곡선이 됩니다.

- <span class="hl">앙상블</span>은 여러 모델을 합칩니다. <span class="hl">배깅</span>과 랜덤 포레스트는 서로 다른 모델을 독립적으로 훈련해 투표합니다. <span class="hl">부스팅</span>은 모델을 차례로 훈련하며 각 모델이 앞 모델들의 실수에 집중합니다.

- 모든 문제에서 가장 좋은 방법은 없습니다. 검증 데이터로 하는 모델 선택이 결정합니다.

- 이 방법들은 모두 주어진 속성을 그대로 씁니다. 두 번째 회차에서는 특징을 스스로 학습하는 모델인 <span class="hl">신경망</span>을 소개합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">12주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">신경망 · 역전파 · 신경망의 훈련</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">신경망</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">유닛과 활성화 함수</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">순방향 신경망</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역전파</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경망의 훈련</span></p>
  </div>

</div>

---
layout: prism
heading: 유닛과 활성화 함수
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.881em;">

<div style="display: grid; grid-template-columns: 1.2fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 신경망은 단순한 <span class="hl">유닛</span>(unit)으로 이루어집니다. 유닛은 입력의 가중 합에 <span class="hl">활성화 함수</span>(activation function) $g$를 적용합니다. $b$는 편향입니다.

- $g$가 로지스틱 함수이면 유닛 하나는 지난주의 로지스틱 회귀입니다.

- $g$는 <span class="hl">비선형</span>이어야 합니다. 선형 함수를 아무리 겹쳐도 선형 함수이기 때문입니다.

</div>
<div>

<svg viewBox="0 0 360 150" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ua" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <circle cx="30" cy="28" r="15" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="32" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">a₁</text>
  <path d="M46 28 L126 63.2" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="80" y="40.9" text-anchor="middle" style="font-size: 11px; fill: #c2410c; font-weight: 700;">w₁</text>
  <circle cx="30" cy="75" r="15" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="79" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">a₂</text>
  <path d="M46 75 L126 75.0" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="80" y="70.0" text-anchor="middle" style="font-size: 11px; fill: #c2410c; font-weight: 700;">w₂</text>
  <circle cx="30" cy="122" r="15" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="126" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">a₃</text>
  <path d="M46 122 L126 86.8" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="80" y="99.1" text-anchor="middle" style="font-size: 11px; fill: #c2410c; font-weight: 700;">w₃</text>
  <rect x="128" y="48" width="108" height="54" rx="8" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="182" y="70" text-anchor="middle" style="font-size: 11px; fill: #374151;">가중 합</text><text x="182" y="89" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">in = Σ wᵢaᵢ + b</text>
  <path d="M236 75 L258 75" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="260" y="55" width="40" height="40" rx="8" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="280" y="80" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #374151;">g</text>
  <path d="M300 75 L332 75" marker-end="url(#ua)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="352" y="48" text-anchor="end" style="font-size: 12px; font-weight: 700; fill: currentColor;">a = g(in)</text>
</svg>

</div>
</div>

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| 활성화 함수 | $g(z)$ | 범위 | 도함수 $g'(z)$ |
|---|---|---|---|
| 로지스틱 (시그모이드) | $\sigma(z) = 1 / (1 + e^{-z})$ | 0에서 1 | $\sigma(z)(1 - \sigma(z))$, 최대 0.25 |
| tanh | $\tanh(z)$ | −1에서 1 | $1 - \tanh^2(z)$, 최대 1 |
| <span class="hl">ReLU</span> | $\max(0, z)$ | 0 이상 | $z > 0$이면 1, 아니면 0 |

</div>

- 요즘의 깊은 신경망은 은닉 유닛에 주로 ReLU를 씁니다. 계산이 싸고, 양의 구간에서 기울기가 줄어들지 않습니다.

</div>

---
layout: prism
heading: 순방향 신경망
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.901em;">

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">순방향 신경망</span>(feedforward network)에서는 연결이 유닛의 <span class="hl">층</span>(layer)을 따라 한 방향으로만 갑니다. 입력층, 하나 이상의 <span class="hl">은닉층</span>(hidden layer), 출력층.

- 유닛 하나는 직선 하나로만 나눕니다. XOR(입력 중 정확히 하나가 1)은 선형 분리 가능하지 않으므로 유닛 하나로는 계산할 수 없습니다. 은닉 유닛 두 개가 있으면 됩니다 (오른쪽).

$$h_1 = \operatorname{ReLU}(x_1 + x_2), \quad h_2 = \operatorname{ReLU}(x_1 + x_2 - 1), \quad y = h_1 - 2 h_2$$

- 확인: 입력 (0, 0)이면 $y = 0$. (0, 1)과 (1, 0)이면 $h = (1, 0)$이고 $y = 1$. (1, 1)이면 $h = (2, 1)$이고 $y = 2 - 2 = 0$.

</div>
<div>

<svg viewBox="0 0 300 170" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="na" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M47.0 45.0 L131.0 45.0" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="66.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M44.1 54.4 L134.2 114.5" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="74.0" y="71.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M44.1 115.6 L134.2 55.5" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="74.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M47.0 125.0 L131.0 125.0" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="66.0" y="139.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M166.1 50.6 L247.1 78.8" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="184.5" y="51.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M166.1 119.4 L247.1 91.2" marker-end="url(#na)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="184.5" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">−2</text>
  <circle cx="30" cy="45" r="16" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="49" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">x₁</text>
  <circle cx="30" cy="125" r="16" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="30" y="129" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">x₂</text>
  <circle cx="150" cy="45" r="16" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="150" y="49" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">h₁</text>
  <text x="150" y="23" text-anchor="middle" style="font-size: 10px; fill: currentColor;">ReLU, b = 0</text>
  <circle cx="150" cy="125" r="16" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="150" y="129" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">h₂</text>
  <text x="150" y="157" text-anchor="middle" style="font-size: 10px; fill: currentColor;">ReLU, b = −1</text>
  <circle cx="265" cy="85" r="16" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="265" y="89" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">y</text>
</svg>

</div>
</div>

- 은닉층은 입력을 <span class="hl">새 특징</span>으로 바꾸고, 출력층은 그 특징 위의 선형 모델입니다. 특징은 사람이 고르지 않고 <span class="hl">학습</span>됩니다.

- 유닛이 충분히 많은 은닉층 하나로 어떤 연속 함수든 근사할 수 있지만, 유닛이 아주 많이 필요할 수 있습니다. 층이 많은 <span class="hl">깊은</span> 신경망은 흔히 훨씬 적은 유닛으로 됩니다: 심층 학습(deep learning).

</div>

---
layout: prism
heading: 출력층과 손실 함수
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.911em;">

- 은닉층은 여러 과업에서 같을 수 있습니다. <span class="hl">출력층</span>과 <span class="hl">손실 함수</span>는 출력의 종류에 맞게 고릅니다.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.88em;">

| 과업 | 출력층 | 예제 하나의 손실 |
|---|---|---|
| 회귀 (수) | 선형 유닛 하나: $\hat{y} = in$ | 제곱 손실 $(y - \hat{y})^2$ |
| 두 클래스 | 시그모이드 유닛 하나: $\hat{y} = \sigma(in)$, $P(y = 1)$로 읽음 | $-\big(y \log \hat{y} + (1 - y) \log (1 - \hat{y})\big)$ |
| $K$개 클래스 | <span class="hl">소프트맥스</span> 유닛 $K$개: $\hat{y}_k = e^{in_k} / \sum_{m} e^{in_m}$ | 정답 클래스 $c$에 대해 $-\log \hat{y}_c$ |

</div>

- 소프트맥스 출력은 양수이고 합이 1이므로 클래스에 대한 확률 분포가 됩니다.
  - 예: $in = (2, 1, 0)$이면 $\hat{y} = (0.665, 0.245, 0.090)$입니다.

- 두 분류 손실은 <span class="hl">음의 로그 가능도</span>(교차 엔트로피라고도 함)입니다. 신경망이 정답 클래스에 높은 확률을 줄수록 손실이 작습니다.
  - 정답 클래스의 확률이 0.9이면 손실은 $-\log 0.9 = 0.105$, 0.1이면 $2.303$입니다.

- 결국 우리가 원하는 것은 0/1 손실, 즉 오류율이지만 그 기울기는 거의 모든 곳에서 0입니다. 로그 손실은 경사 하강법이 따라갈 수 있는 매끄러운 대용품입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경망</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">역전파</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">계산 그래프</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">거꾸로 가는 연쇄 법칙</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경망의 훈련</span></p>
  </div>

</div>

---
layout: prism
heading: 계산 그래프
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.936em;">

- 훈련하려면 <span class="hl">모든</span> 가중치에 대한 손실의 기울기가 필요하고, 가중치는 수백만 개일 수 있습니다. <span class="hl">계산 그래프</span>(computation graph)는 신경망을 단순한 연산(노드)과 값을 나르는 간선으로 나타냅니다.

- 예: ReLU 은닉 유닛 하나와 선형 출력 유닛 하나. 훈련 예제는 $x = 2$, $y = 1$입니다.

$$h = \operatorname{ReLU}(w_1 x + b_1), \qquad \hat{y} = w_2 h + b_2, \qquad L = (y - \hat{y})^2$$

<svg viewBox="0 0 668 118" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ga" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <text x="14" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">x</text>
  <path d="M26 58 L43.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="36" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">2</text>
  <rect x="45.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="70" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₁</text>
  <path d="M95.0 58 L138.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="118" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <rect x="140.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="165" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₁</text>
  <path d="M190.0 58 L233.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="212" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <rect x="235.0" y="42" width="50" height="32" rx="7" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="260" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">ReLU</text>
  <path d="M285.0 58 L328.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="308" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <rect x="330.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="355" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₂</text>
  <path d="M380.0 58 L423.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="402" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <rect x="425.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="450" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₂</text>
  <path d="M475.0 58 L527.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="502" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <rect x="529.0" y="42" width="62" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="560" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">(y − ŷ)²</text>
  <path d="M591.0 58 L646 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="618" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.25</text>
  <text x="651" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">L</text>
  <path d="M70 100 L70 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="70" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₁ = 0.5</text>
  <path d="M165 100 L165 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="165" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₁ = 0</text>
  <path d="M355 100 L355 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="355" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₂ = 0.5</text>
  <path d="M450 100 L450 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="450" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₂ = 0</text>
</svg>

- <span class="hl">순전파</span>(forward pass): 왼쪽에서 오른쪽으로 값을 계산합니다. 간선 위의 수가 그 값입니다.
  - $w_1 x = 1$, $\;+ b_1$을 더해도 1, $\;h = \operatorname{ReLU}(1) = 1$, $\;w_2 h = 0.5$, $\;\hat{y} = 0.5$, $\;L = (1 - 0.5)^2 = 0.25$

</div>

---
layout: prism
heading: 역전파
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.85em;">

- <span class="hl">역전파</span>(backpropagation)는 연쇄 법칙을 출력에서 입력 쪽으로 적용합니다. 간선마다 그 값에 대한 손실의 도함수를 적습니다 (아래쪽 수). 뒤로 한 번 지나가면 전부 나오고, 비용은 순전파와 같은 정도입니다.

<svg viewBox="0 0 668 118" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ga" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <text x="14" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">x</text>
  <path d="M26 58 L43.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="36" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">2</text>
  <text x="36" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;"></text>
  <rect x="45.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="70" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₁</text>
  <path d="M95.0 58 L138.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="118" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <text x="118" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <rect x="140.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="165" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₁</text>
  <path d="M190.0 58 L233.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="212" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <text x="212" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <rect x="235.0" y="42" width="50" height="32" rx="7" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="260" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">ReLU</text>
  <path d="M285.0 58 L328.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="308" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">1</text>
  <text x="308" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <rect x="330.0" y="42" width="50" height="32" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="355" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">× w₂</text>
  <path d="M380.0 58 L423.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="402" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <text x="402" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <rect x="425.0" y="42" width="50" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="450" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">+ b₂</text>
  <path d="M475.0 58 L527.0 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="502" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.5</text>
  <text x="502" y="75" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <rect x="529.0" y="42" width="62" height="32" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="560" y="62.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">(y − ŷ)²</text>
  <path d="M591.0 58 L646 58" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="618" y="50" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">0.25</text>
  <text x="651" y="62" style="font-size: 12px; font-weight: 700; fill: currentColor;">L</text>
  <path d="M70 100 L70 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="70" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₁ = 0.5</text>
  <path d="M165 100 L165 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="165" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₁ = 0</text>
  <path d="M355 100 L355 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="355" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">w₂ = 0.5</text>
  <path d="M450 100 L450 76" marker-end="url(#ga)" style="stroke: #6b7280; stroke-width: 1.2; fill: none;"/>
  <text x="450" y="113" text-anchor="middle" style="font-size: 11px; fill: currentColor;">b₂ = 0</text>
  <text x="100" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <text x="195" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−0.5</text>
  <text x="385" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
  <text x="480" y="96" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">−1</text>
</svg>

- 끝에서 시작합니다: $\partial L / \partial \hat{y} = 2(\hat{y} - y) = -1$. 그다음 노드마다 <span class="hl">들어온 기울기 × 그 노드의 국소 도함수</span>를 뒤로 넘깁니다.
  - 덧셈: 기울기를 그대로 넘깁니다: $\partial L / \partial b_2 = -1$.
  - 곱셈 $w_2 h$: $h$ 쪽으로는 $-1 \times w_2 = -0.5$, 가중치에 대해서는 $\partial L / \partial w_2 = -1 \times h = -1$.
  - ReLU: 입력이 양수이면 그대로, 아니면 0. 이어서 $\partial L / \partial b_1 = -0.5$, $\;\partial L / \partial w_1 = -0.5 \times x = -1$.

- $\alpha = 0.1$로 한 걸음: $w_1 = 0.6$, $b_1 = 0.05$, $w_2 = 0.6$, $b_2 = 0.1$. 새 예측은 $\hat{y} = 0.85$이고 손실은 0.25에서 <span class="hl">0.0225</span>로 줄어듭니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 역전파"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 같은 작은 신경망에 다른 수를 넣습니다.

$$h = \operatorname{ReLU}(w_1 x + b_1), \qquad \hat{y} = w_2 h + b_2, \qquad L = (y - \hat{y})^2$$

- 훈련 예제는 $x = 1$, $y = 2$입니다. 가중치는 $w_1 = 1$, $b_1 = 1$, $w_2 = 0.5$, $b_2 = 0$입니다.

- (a) 순전파: $h$, $\hat{y}$, $L$을 구하세요.

- (b) 역전파: $\partial L / \partial \hat{y}$를 구하고, 이어서 $w_2$, $b_2$, $w_1$, $b_1$에 대한 기울기를 구하세요.

- &#40;c&#41; $\alpha = 0.1$로 경사 하강법을 한 걸음 실행하고 새 손실을 구하세요.

- (d) 이번에는 $w_1 = -1$, $b_1 = 0$에서 시작합니다 (다른 가중치는 그대로). (a)와 (b)를 다시 하세요. 이 예제에서 어느 가중치가 학습할 수 있고 어느 가중치는 할 수 없나요? 왜 그런가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 역전파"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) $w_1 x + b_1 = 2$이므로 $h = 2$. $\hat{y} = 0.5 \times 2 + 0 = 1$. $L = (2 - 1)^2 = 1$.

- (b) $\partial L / \partial \hat{y} = 2(\hat{y} - y) = -2$.
  - 출력 유닛: $\partial L / \partial b_2 = -2$, $\;\partial L / \partial w_2 = -2 \times h = -4$.
  - $w_2$를 거쳐 뒤로: $\partial L / \partial h = -2 \times 0.5 = -1$. ReLU의 입력이 양수이므로 기울기가 그대로 지나갑니다.
  - 은닉 유닛: $\partial L / \partial b_1 = -1$, $\;\partial L / \partial w_1 = -1 \times x = -1$.

- &#40;c&#41; 모든 가중치가 기울기의 반대 방향으로 움직입니다: $w_1 = 1.1$, $b_1 = 1.1$, $w_2 = 0.9$, $b_2 = 0.2$.
  - 이제 $h = 2.2$, $\hat{y} = 0.9 \times 2.2 + 0.2 = 2.18$입니다. 손실은 $(2 - 2.18)^2 = 0.0324$로, 1에서 줄었습니다.

- (d) $w_1 x + b_1 = -1$이므로 $h = \operatorname{ReLU}(-1) = 0$, $\hat{y} = 0$, $L = 4$. $\partial L / \partial \hat{y} = -4$.
  - $\partial L / \partial b_2 = -4$이지만 $\partial L / \partial w_2 = -4 \times h = 0$입니다.
  - ReLU가 꺼져 있어 뒤로 0을 넘깁니다: $\partial L / \partial w_1 = \partial L / \partial b_1 = 0$.
  - $b_2$만 학습합니다. 입력이 음수인 ReLU 유닛은 <span class="hl">기울기를 받지 못합니다</span>. 모든 훈련 예제에서 그렇다면 그 유닛은 회복하지 못합니다("죽은" 유닛). 시작 가중치가 중요한 이유 중 하나입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경망</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역전파</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">신경망의 훈련</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">확률적 경사 하강법</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">잘못될 수 있는 것</span></p>
  </div>

</div>

---
layout: prism
heading: 신경망의 훈련
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 훈련은 역전파로 얻은 기울기를 쓰는, 손실에 대한 경사 하강법입니다. 실제로는 <span class="hl">확률적 경사 하강법</span>(SGD)을 씁니다.
  - 예제의 <span class="hl">미니배치</span>(예를 들어 32개나 256개)를 뽑아 평균 기울기를 구하고 한 걸음 옮깁니다.
  - 훈련 집합 전체를 한 번 도는 것이 <span class="hl">에폭</span>(epoch)입니다. 훈련은 여러 에폭 동안 계속됩니다.

- <span class="hl">초기화</span>: 가중치는 작은 무작위 값에서 시작합니다. 모두 같은 값에서 시작하면 한 층의 은닉 유닛이 같은 기울기를 받아 영원히 똑같이 남습니다.

- 신경망의 손실은 <span class="hl">볼록하지 않습니다</span>. 경사 하강법은 좋은 최솟값을 찾지만 가장 좋은 것이라는 보장은 없습니다.

- <span class="hl">기울기 소실</span>(vanishing gradient): 역전파는 층마다 국소 도함수를 하나씩 곱합니다. 시그모이드의 도함수는 최대 0.25이므로 10개 층을 지나면 기울기가 백만 분의 1로 줄 수 있고, 앞쪽 층은 학습을 멈춥니다. ReLU 유닛은 입력이 양수일 때 이 문제가 없습니다.

- <span class="hl">학습률</span>이 가장 중요한 초매개변수입니다. 모멘텀이나 Adam 같은 SGD의 변형은 걸음을 조절합니다.

- PyTorch 같은 소프트웨어가 계산 그래프를 만들고 역전파를 대신 해 줍니다: <span class="hl">자동 미분</span>.

---
layout: prism
heading: "Playground: 신경망 훈련"
---

<NetPlayground lang="ko" />

---
layout: prism
heading: "실습: 처음부터 만드는 역전파"
---

<PyRunner>

```python
import random
from math import exp, log
X = [(0, 0), (0, 1), (1, 0), (1, 1)]
Y = [0, 1, 1, 0]                                            # XOR: no single unit can compute it
g = lambda z: 1 / (1 + exp(-z))
def train(hidden, steps, alpha=0.5, seed=1):
    rnd = random.Random(seed)
    W1 = [[rnd.uniform(-1, 1) for _ in range(3)] for _ in range(hidden)]  # hidden unit: w for x1, w for x2, bias
    W2 = [rnd.uniform(-1, 1) for _ in range(hidden + 1)]                  # output unit: w per hidden unit, bias
    for step in range(steps + 1):
        G1 = [[0.0] * 3 for _ in range(hidden)]; G2 = [0.0] * (hidden + 1); loss = 0.0; outputs = []
        for (x1, x2), y in zip(X, Y):
            h = [g(w[0] * x1 + w[1] * x2 + w[2]) for w in W1]             # forward pass
            out = g(sum(w * a for w, a in zip(W2, h)) + W2[-1])
            loss -= y * log(out) + (1 - y) * log(1 - out); outputs.append(round(out, 2))
            d_out = out - y                                               # backward pass, from the output
            for j in range(hidden):
                d_h = d_out * W2[j] * h[j] * (1 - h[j])                   # chain rule through hidden unit j
                G1[j][0] += d_h * x1; G1[j][1] += d_h * x2; G1[j][2] += d_h
                G2[j] += d_out * h[j]
            G2[-1] += d_out
        if step in (0, 100, 1000, steps):
            print(f"  step {step:5d}: loss = {loss:.3f}  outputs = {outputs}")
        W1 = [[w - alpha * d for w, d in zip(ws, ds)] for ws, ds in zip(W1, G1)]
        W2 = [w - alpha * d for w, d in zip(W2, G2)]
for hidden in (1, 3):
    print(f"{hidden} hidden unit(s)")
    train(hidden, 3000)
```

</PyRunner>

---
layout: prism
heading: 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.968em;">

- <span class="hl">유닛</span>은 가중 합에 비선형 활성화 함수를 적용합니다. <span class="hl">순방향 신경망</span>은 유닛을 층으로 연결합니다.

- <span class="hl">은닉층</span>은 입력의 새 특징을 학습합니다. 은닉층이 있으면 XOR처럼 유닛 하나로는 계산할 수 없는 함수도 계산합니다.

- 출력층과 손실은 과업에 맞춥니다. 선형 유닛과 제곱 손실, 또는 시그모이드·소프트맥스 유닛과 로그 손실.

- <span class="hl">역전파</span>는 계산 그래프를 뒤로 한 번 지나가면서 모든 가중치의 기울기를 구합니다. 들어온 기울기에 국소 도함수를 곱합니다.

- 신경망은 무작위 시작 가중치에서 미니배치에 대한 <span class="hl">확률적 경사 하강법</span>으로 훈련합니다. 손실은 볼록하지 않고, 학습률은 주의해서 골라야 합니다.

- <span class="hl">다음 주 (W13)</span>: 심층 학습의 실제, 그리고 보상으로부터의 학습
  - A회차: 합성곱 신경망, 일반화, 순환 신경망
  - B회차: 강화학습 (시간차 학습, Q-learning)
  - 읽을거리: 교과서 21.3절, 21.5–21.6절, 22.1–22.3절

</div>

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
