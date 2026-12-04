---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 11 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-11/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">11주차: 예제로부터의 학습</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span class="text-gray-900 dark:text-gray-100">예제로부터의 학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">비모수 모델과 신경망</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">예제로부터의 학습</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">결정 트리</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">일반화</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모델 선택</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">선형 회귀</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">선형 분류</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">예제로부터의 학습</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">학습의 형태</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">지도 학습</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결정 트리</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">일반화</span></p>
  </div>

</div>

---
layout: prism
heading: 학습의 형태
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.832em;">

- 지금까지는 설계자가 에이전트에게 모든 것을 주었습니다. 휴리스틱, 지식 베이스의 규칙, 네트워크의 확률. 에이전트가 세계를 관찰해서 성능을 높인다면 <span class="hl">학습</span>하고 있는 것입니다.

- 왜 에이전트가 학습하게 할까요?
  - 설계자는 에이전트가 만날 모든 상황을 예상할 수 없습니다.
  - 세계는 시간에 따라 변합니다.
  - 프로그램을 어떻게 써야 할지 아무도 모르는 경우가 많습니다. 우리는 얼굴을 쉽게 알아보지만 어떻게 하는지는 말하지 못합니다.

- 에이전트의 어느 부분이든 학습할 수 있습니다. 전이 모형, 효용 함수, 지각에서 행동으로의 대응.

- 세 가지 <span class="hl">피드백</span>이 세 가지 학습을 만듭니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| 종류 | 에이전트가 받는 것 | 예 |
|---|---|---|
| <span class="hl">지도 학습</span>(supervised) | 올바른 출력(레이블)이 붙은 입력–출력 쌍 | "고양이" 또는 "개"로 표시된 사진 |
| <span class="hl">비지도 학습</span>(unsupervised) | 레이블 없이 입력만 | 고객을 군집으로 묶기 |
| <span class="hl">강화학습</span>(reinforcement) | 행동 뒤의 보상과 벌 | 게임의 승패 (13주차) |

</div>

- 이번 주와 다음 두 주는 가장 널리 쓰이는 형태인 지도 학습을 다룹니다.

</div>

---
layout: prism
heading: 지도 학습
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.914em;">

- $N$개의 예제 $(x_1, y_1), \ldots, (x_N, y_N)$으로 이루어진 <span class="hl">훈련 집합</span>(training set)이 주어집니다. 각 $y_j = f(x_j)$는 알려지지 않은 함수 $f$에서 나왔습니다. $f$를 근사하는 함수 $h$를 찾습니다.

- $h$는 <span class="hl">가설</span>(hypothesis)이며 <span class="hl">가설 공간</span>(hypothesis space) $\mathcal{H}$에서 고릅니다. 모든 결정 트리, 모든 직선, 정해진 모양의 모든 신경망.

- 두 종류의 문제
  - <span class="hl">분류</span>(classification): 출력이 유한한 값의 집합 중 하나입니다. 통과 또는 실패, 스팸 여부, 0에서 9까지의 숫자.
  - <span class="hl">회귀</span>(regression): 출력이 수입니다. 점수, 가격, 내일의 기온.

- 중요한 것은 훈련 집합이 아닙니다. 가설은 <span class="hl">일반화</span>(generalization)할 때 좋은 것입니다. 본 적 없는 예제의 출력을 예측해야 합니다. 이것은 별도의 <span class="hl">시험 집합</span>(test set)에서 측정합니다.

- 모든 훈련 예제와 일치하는 가설을 <span class="hl">일관된</span> 가설이라고 합니다. 대개 일관된 가설이 여럿이어서 그중에서 골라야 합니다.
  - <span class="hl">오컴의 면도날</span>(Ockham's razor): 데이터와 일치하는 가장 단순한 가설을 고릅니다.
  - 가설 공간이 클수록 더 많은 함수를 맞출 수 있지만, 잡음까지 맞추기도 쉬워집니다. 이 절충이 이번 주 전체의 주제입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예제로부터의 학습</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">결정 트리</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">가설로서의 트리</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">엔트로피와 정보 이득</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">일반화</span></p>
  </div>

</div>

---
layout: prism
heading: 결정 트리
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.844em;">

<div style="display: grid; grid-template-columns: 1.25fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 문제: 학생이 다음 퀴즈를 통과할까요? 지난 학생 12명의 기록이 훈련 집합입니다.

- 속성 네 개
  - 공부 시간: 적음, 보통, 많음
  - 출석: 지난 수업에 왔는가
  - 숙면: 전날 잘 잤는가
  - 커피: 퀴즈 전에 커피를 마셨는가

- 출력: 통과(6명) 또는 실패(6명).

- <span class="hl">결정 트리</span>(decision tree)는 속성을 차례로 검사해서 결정에 이릅니다.
  - 내부 노드: 속성 하나에 대한 검사
  - 가지: 그 속성의 값
  - 잎: 출력

- 결정 트리는 사람이 읽을 수 있는 가설입니다. 루트에서 잎까지의 경로 하나가 "만약 ~이면" 규칙 하나입니다.

</div>
<div>

<div style="font-size: 0.74em; width: 100%; margin: 0 auto;">

| # | 공부 시간 | 출석 | 숙면 | 커피 | 통과 |
|---|---|---|---|---|---|
| 1 | 많음 | 예 | 예 | 아니오 | <span class="hl">예</span> |
| 2 | 많음 | 아니오 | 예 | 예 | <span class="hl">예</span> |
| 3 | 많음 | 예 | 아니오 | 예 | <span class="hl">예</span> |
| 4 | 많음 | 아니오 | 아니오 | 아니오 | <span class="hl">예</span> |
| 5 | 보통 | 예 | 예 | 예 | <span class="hl">예</span> |
| 6 | 보통 | 예 | 아니오 | 아니오 | <span class="hl">예</span> |
| 7 | 보통 | 아니오 | 예 | 아니오 | 아니오 |
| 8 | 보통 | 아니오 | 아니오 | 예 | 아니오 |
| 9 | 적음 | 예 | 예 | 아니오 | 아니오 |
| 10 | 적음 | 아니오 | 예 | 예 | 아니오 |
| 11 | 적음 | 예 | 아니오 | 예 | 아니오 |
| 12 | 적음 | 아니오 | 아니오 | 아니오 | 아니오 |

</div>

</div>
</div>

</div>

---
layout: prism
heading: 결정 트리의 학습
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 12개의 예제와 일치하는 트리는 많습니다. 가장 작은 트리를 찾는 것은 계산상 어려우므로 <span class="hl">탐욕적</span>으로 만듭니다.

- 알고리즘: 예제를 가장 잘 나누는 속성을 골라 검사합니다. 값마다 예제의 부분집합이 생기고, 각 부분집합에 대해 재귀적으로 반복합니다.

- 재귀가 멈추는 네 가지 경우
  - 남은 예제가 모두 같은 출력: 그 출력을 잎으로 합니다.
  - 예제가 없음: 부모 노드의 다수 출력을 씁니다.
  - 속성이 남지 않았는데 출력이 섞여 있음(잡음): 다수 출력을 씁니다.
  - 그 밖에는: 가장 좋은 속성을 골라 계속 나눕니다.

- 오른쪽이 이 데이터에서 학습된 트리입니다. 12개의 예제를 모두 맞히고, 숙면과 커피는 <span class="hl">쓰지 않습니다</span>. 무관한 속성을 알아서 무시합니다.

</div>
<div>

<svg viewBox="0 0 330 230" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M165 40 L55 96" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="100.0" y="72.0" text-anchor="end" style="font-size: 10.5px; fill: #6b7280;">적음</text>
  <path d="M165 40 L165 96" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="175.0" y="72.0" text-anchor="start" style="font-size: 10.5px; fill: #6b7280;">보통</text>
  <path d="M165 40 L275 96" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="230.0" y="72.0" text-anchor="start" style="font-size: 10.5px; fill: #6b7280;">많음</text>
  <path d="M165 124 L110 186" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="127.5" y="159.0" text-anchor="end" style="font-size: 10.5px; fill: #6b7280;">아니오</text>
  <path d="M165 124 L220 186" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="202.5" y="159.0" text-anchor="start" style="font-size: 10.5px; fill: #6b7280;">예</text>
  <rect x="121" y="12" width="88" height="28" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="165" y="30.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">공부 시간?</text>
  <rect x="11" y="96" width="88" height="28" rx="14" style="fill: #fef2f2; stroke: #dc2626; stroke-width: 1.5;"/>
  <text x="55" y="114.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">실패</text>
  <rect x="121" y="96" width="88" height="28" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="165" y="114.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">출석?</text>
  <rect x="231" y="96" width="88" height="28" rx="14" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="275" y="114.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">통과</text>
  <rect x="66" y="186" width="88" height="28" rx="14" style="fill: #fef2f2; stroke: #dc2626; stroke-width: 1.5;"/>
  <text x="110" y="204.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">실패</text>
  <rect x="176" y="186" width="88" height="28" rx="14" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="220" y="204.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">통과</text>
</svg>

</div>
</div>

---
layout: prism
heading: 엔트로피와 정보 이득
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.906em;">

- 좋은 속성은 예제를 가능한 한 <span class="hl">순수한</span> 부분집합으로 나눕니다. 모두 통과이거나 모두 실패입니다.

- <span class="hl">엔트로피</span>(entropy)는 확률 변수의 불확실성을 비트 단위로 잽니다. 확률 $q$로 참인 부울 변수에 대해:

$$B(q) = -\big(q \log_2 q + (1 - q) \log_2 (1 - q)\big), \qquad B(0.5) = 1, \quad B(1) = B(0) = 0, \quad B(2/3) = 0.918$$

- 훈련 집합에는 통과 6개와 실패 6개가 있습니다: $B(6/12) = 1$비트. 속성 $A$를 검사하면 <span class="hl">나머지</span>(remainder)가 남습니다. 부분집합들의 엔트로피를 가중 평균한 것입니다. <span class="hl">정보 이득</span>(information gain)은 엔트로피가 줄어든 양입니다.

$$\textit{Gain}(A) = B\Big(\frac{p}{p + n}\Big) - \sum_{k} \frac{p_k + n_k}{p + n}\, B\Big(\frac{p_k}{p_k + n_k}\Big)$$

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.86em;">

| 속성 | 부분집합 (통과, 실패) | 나머지 | 이득 |
|---|---|---|---|
| 공부 시간 | 적음 (0, 4), 보통 (2, 2), 많음 (4, 0) | $\frac{4}{12} \times 0 + \frac{4}{12} \times 1 + \frac{4}{12} \times 0 = 0.333$ | <span class="hl">0.667</span> |
| 숙면, 커피 | 예 (3, 3), 아니오 (3, 3) | $\frac{6}{12} \times 1 + \frac{6}{12} \times 1 = 1$ | 0 |

</div>

- 알고리즘은 이득이 가장 큰 속성을 고릅니다: <span class="hl">공부 시간</span>. 출석은 연습 문제로 남겨 둡니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 정보 이득"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.35fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 오른쪽의 훈련 집합을 사용합니다. $B(1/2) = 1$, $B(1/3) = B(2/3) = 0.918$, $B(0) = B(1) = 0$.

- (a) 루트에서 속성 "출석"의 정보 이득을 구하세요. 출석한 학생과 하지 않은 학생 중 통과와 실패가 각각 몇 명인지 먼저 세세요.

- (b) 루트에서 공부 시간으로 나눈 뒤, "보통"인 예제 4개(5~8번)만 봅니다. 이 부분집합에서 출석, 숙면, 커피의 이득을 구하세요. 어느 속성을 고르나요?

- &#40;c&#41; 완성된 트리로 두 학생을 분류하세요.
  - 공부 시간 보통, 출석함, 잠을 못 잠, 커피 마심
  - 공부 시간 적음, 출석함, 잘 잠, 커피 안 마심

</div>
<div>

<div style="font-size: 0.7em; width: 100%; margin: 0 auto;">

| # | 공부 시간 | 출석 | 숙면 | 커피 | 통과 |
|---|---|---|---|---|---|
| 1 | 많음 | 예 | 예 | 아니오 | <span class="hl">예</span> |
| 2 | 많음 | 아니오 | 예 | 예 | <span class="hl">예</span> |
| 3 | 많음 | 예 | 아니오 | 예 | <span class="hl">예</span> |
| 4 | 많음 | 아니오 | 아니오 | 아니오 | <span class="hl">예</span> |
| 5 | 보통 | 예 | 예 | 예 | <span class="hl">예</span> |
| 6 | 보통 | 예 | 아니오 | 아니오 | <span class="hl">예</span> |
| 7 | 보통 | 아니오 | 예 | 아니오 | 아니오 |
| 8 | 보통 | 아니오 | 아니오 | 예 | 아니오 |
| 9 | 적음 | 예 | 예 | 아니오 | 아니오 |
| 10 | 적음 | 아니오 | 예 | 예 | 아니오 |
| 11 | 적음 | 예 | 아니오 | 예 | 아니오 |
| 12 | 적음 | 아니오 | 아니오 | 아니오 | 아니오 |

</div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 정보 이득"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 출석 = 예: 예제 1, 3, 5, 6, 9, 11번으로 통과 4개, 실패 2개. 출석 = 아니오: 통과 2개, 실패 4개.

$$\textit{Gain}(\textit{Attended}) = 1 - \Big( \frac{6}{12} B(4/6) + \frac{6}{12} B(2/6) \Big) = 1 - 0.918 = 0.082$$

- 출석은 조금 도움이 되지만 공부 시간(0.667)보다 훨씬 작습니다. 루트는 그대로 공부 시간입니다.

- (b) 이 부분집합에는 통과 2개와 실패 2개가 있으므로 엔트로피는 1비트입니다.
  - 출석: 예 (통과 2, 실패 0), 아니오 (통과 0, 실패 2). 두 부분집합 모두 순수하므로 나머지는 0이고 이득은 <span class="hl">1</span>입니다.
  - 숙면: 예 (1, 1), 아니오 (1, 1). 이득 0. 커피: 예 (1, 1), 아니오 (1, 1). 이득 0.
  - 출석을 고르고, 두 가지 모두 잎이 됩니다.

- &#40;c&#41; 첫째 학생: 공부 시간 보통, 그다음 출석 = 예: <span class="hl">통과</span>. 둘째 학생: 공부 시간 적음: <span class="hl">실패</span>. 숙면과 커피는 보지 않습니다.

- 같은 속성이 어떤 노드에서는 거의 쓸모없고(루트에서 0.082) 다른 노드에서는 결정적일 수 있습니다(부분집합에서 1). 정보 이득은 언제나 그 노드에 도달한 예제로 잽니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예제로부터의 학습</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">결정 트리</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">일반화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">과적합</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">가지치기</span></p>
  </div>

</div>

---
layout: prism
heading: 과적합과 가지치기
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.891em;">

- 우리 트리는 훈련 집합에서 완벽합니다. 좋은 소식일까요? 기록 하나가 틀렸다고 합시다. 9번 학생(공부 시간 적음)이 실수로 "통과"로 표시되었습니다.
  - 알고리즘은 이 예제 하나를 맞추려고 "적음" 아래에 출석과 숙면을 검사하는 새 가지를 키웁니다.
  - 트리는 다시 훈련 집합에서 완벽해지고, 새 학생에 대해서는 더 나빠집니다.

- <span class="hl">과적합</span>(overfitting): 가설이 일반적으로는 성립하지 않는 훈련 집합의 특이한 점(잡음, 우연)까지 맞추는 것입니다.
  - 속성이 많고 가설 공간이 클수록 일어나기 쉽고, 훈련 예제가 많을수록 덜 일어납니다.

- <span class="hl">가지치기</span>(pruning)는 결정 트리의 과적합을 막습니다.
  - 트리를 끝까지 키웁니다. 그다음 아래에 잎만 있는 검사 노드를 하나씩 봅니다.
  - 그 검사가 우연보다 분명히 낫지 않으면(정보 이득에 대한 통계적 유의성 검정), 그 노드를 다수 출력의 잎으로 바꿉니다.
  - 남은 검사가 모두 유의할 때까지 반복합니다.

- 대안: 일찍 멈춥니다(깊이를 제한하거나, 잎마다 최소 예제 수를 요구). 이런 한도는 초매개변수이며 검증 집합으로 고릅니다 (두 번째 회차).

- 트리 하나는 읽기 쉽고 빠르지만 불안정합니다. 데이터가 조금만 바뀌어도 완전히 달라질 수 있습니다. 다음 주: 여러 트리를 함께 쓰기.

</div>

---
layout: prism
heading: "Playground: 결정 트리 키우기"
---

<TreePlayground lang="ko" />

---
layout: prism
heading: "실습: 결정 트리 학습"
---

<div style="font-size: 0.859em;">

<PyRunner>

```python
from math import log2
from collections import Counter
attributes = ["Hours", "Attended", "Slept", "Coffee"]
data = [("high", "yes", "yes", "no", "pass"), ("high", "no", "yes", "yes", "pass"), ("high", "yes", "no", "yes", "pass"),
        ("high", "no", "no", "no", "pass"), ("med", "yes", "yes", "yes", "pass"), ("med", "yes", "no", "no", "pass"),
        ("med", "no", "yes", "no", "fail"), ("med", "no", "no", "yes", "fail"), ("low", "yes", "yes", "no", "fail"),
        ("low", "no", "yes", "yes", "fail"), ("low", "yes", "no", "yes", "fail"), ("low", "no", "no", "no", "fail")]
def entropy(examples):
    counts = Counter(e[-1] for e in examples)
    return -sum(c / len(examples) * log2(c / len(examples)) for c in counts.values())
def gain(examples, i):                                      # information gain of attribute number i
    remainder = 0.0
    for value, count in Counter(e[i] for e in examples).items():
        remainder += count / len(examples) * entropy([e for e in examples if e[i] == value])
    return entropy(examples) - remainder
def learn(examples, available, parent_majority=None):
    if not examples:
        return parent_majority
    majority = Counter(e[-1] for e in examples).most_common(1)[0][0]
    if len({e[-1] for e in examples}) == 1 or not available:
        return majority
    best = max(available, key=lambda i: gain(examples, i))  # the attribute with the largest gain
    rest = [i for i in available if i != best]
    values = sorted({e[best] for e in data})
    return (best, {v: learn([e for e in examples if e[best] == v], rest, majority) for v in values})
def show(tree, indent="  "):
    if isinstance(tree, str):
        print(indent + "-> " + tree); return
    for value, subtree in tree[1].items():
        print(f"{indent}{attributes[tree[0]]} = {value}"); show(subtree, indent + "    ")
for i, name in enumerate(attributes):
    print(f"gain({name}) = {gain(data, i):.3f}")
show(learn(data, [0, 1, 2, 3]))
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

- 에이전트가 관찰에서 성능을 높이면 <span class="hl">학습</span>하는 것입니다. 피드백의 종류에 따라 지도 학습, 비지도 학습, 강화학습으로 나뉩니다.

- <span class="hl">지도 학습</span>은 레이블이 붙은 예제에서, 알려지지 않은 함수를 근사하는 가설 $h$를 가설 공간에서 찾습니다. 분류는 이산적인 출력을, 회귀는 수치 출력을 가집니다.

- <span class="hl">결정 트리</span>는 속성을 차례로 검사합니다. 노드마다 <span class="hl">정보 이득</span>이 가장 큰 속성을 골라 탐욕적으로 학습합니다.

- <span class="hl">엔트로피</span>는 예제의 집합이 얼마나 섞여 있는지를 잽니다. 좋은 검사는 순수한 부분집합을 만듭니다.

- 훈련 집합을 완벽하게 맞추는 가설도 나쁠 수 있습니다: <span class="hl">과적합</span>. <span class="hl">가지치기</span>와 일찍 멈추기가 트리를 작게 유지합니다.

- 목표는 새 예제에 대한 <span class="hl">일반화</span>입니다. 두 번째 회차에서는 그것을 재는 방법과 모델을 고르는 방법을 다룹니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">11주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">모델 선택 · 선형 회귀 · 선형 분류</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">모델 선택</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">과소적합과 과적합</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">검증과 교차 검증</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 회귀</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 분류</span></p>
  </div>

</div>

---
layout: prism
heading: 과소적합과 과적합
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.973em;">

- 예: 잡음이 섞인, 알려지지 않은 곡선에서 나온 훈련 점 10개. 1차에서 9차까지의 다항식을 최소 제곱으로 맞추고, 훈련 점과 다른 점 10개에서 평균 제곱 오차를 잽니다.

<div style="margin: 0.4rem auto 0 auto; width: 80%; font-size: 0.88em;">

| 차수 | 1 | 2 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|---|
| 훈련 오차 | 0.328 | 0.322 | 0.040 | 0.030 | 0.024 | 0.000 |
| 새 점에서의 오차 | 0.208 | 0.217 | <span class="hl">0.015</span> | 0.027 | 0.055 | 0.510 |

</div>

- 훈련 오차는 모델이 복잡해질수록 <span class="hl">언제나 내려갑니다</span>. 9차에서는 곡선이 10개의 점을 모두 정확히 지납니다.

- 새 점에서의 오차는 처음에는 내려가다가 <span class="hl">다시 올라갑니다</span>.
  - 1차나 2차: <span class="hl">과소적합</span>(underfitting). 모델이 너무 단순해서 패턴을 따라가지 못합니다. 두 오차 모두 높습니다.
  - 9차: <span class="hl">과적합</span>(overfitting). 모델이 잡음을 따라갑니다. 훈련 오차는 0이고, 새 점에서의 오차는 가장 나쁩니다.
  - 여기서는 3차가 가장 좋은 균형입니다.

- <span class="hl">모델 선택</span>(model selection): 새 데이터에서의 오차가 가장 작아지도록 가설 공간의 복잡도(차수, 트리의 깊이, 신경망의 크기)를 고릅니다. 이 선택에 훈련 오차는 쓸 수 없습니다.

</div>

---
layout: prism
heading: 검증과 교차 검증
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.864em;">

- 데이터를 서로 다른 일을 하는 세 부분으로 나눕니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.88em;">

| 집합 | 쓰는 곳 | 횟수 |
|---|---|---|
| <span class="hl">훈련 집합</span> | 후보 모델 각각의 매개변수 맞추기 | 여러 번 |
| <span class="hl">검증 집합</span>(validation set) | 후보를 비교하고 초매개변수 고르기 | 여러 번 |
| <span class="hl">시험 집합</span> | 고른 모델에 대한 마지막의 편향 없는 추정 | <span class="hl">한 번</span> |

</div>

- <span class="hl">초매개변수</span>(hyperparameter)는 훈련 집합에서 학습되지 않는 학습 알고리즘의 설정입니다. 다항식의 차수, 트리의 최대 깊이, 학습률.

- 시험 집합을 어떤 선택에든 쓰면 더 이상 공정한 추정이 아닙니다. 미리 들여다보는 것을 <span class="hl">엿보기</span>(peeking)라고 합니다. 기계학습에서 가장 흔한 실수입니다.

- 데이터가 적을 때 <span class="hl">$k$-겹 교차 검증</span>($k$-fold cross-validation)은 모든 예제를 훈련과 검증에 다 씁니다.
  - 데이터를 같은 크기의 $k$개 부분으로 나눕니다 (보통 $k = 5$ 또는 10).
  - $k$번 훈련합니다. 매번 $k - 1$개 부분으로 훈련하고 남은 한 부분으로 검증합니다.
  - $k$개의 검증 오차를 평균합니다.

</div>

---
layout: prism
heading: "Playground: 모델 선택"
---

<FitPlayground lang="ko" />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모델 선택</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">선형 회귀</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">손실 함수와 정칙화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">경사 하강법</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 분류</span></p>
  </div>

</div>

---
layout: prism
heading: 손실 함수와 정칙화
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.849em;">

- <span class="hl">손실 함수</span>(loss function) $L(y, \hat{y})$는 정답이 $y$일 때 $\hat{y}$를 예측한 비용을 줍니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| 손실 | 정의 | 주된 용도 |
|---|---|---|
| 절댓값 손실 $L_1$ | $\lvert y - \hat{y} \rvert$ | 회귀, 이상값에 강함 |
| 제곱 손실 $L_2$ | $(y - \hat{y})^2$ | 회귀 |
| 0/1 손실 | $y = \hat{y}$이면 0, 아니면 1 | 분류 (오류율) |

</div>

- 학습은 <span class="hl">경험적 손실</span>(empirical loss), 즉 훈련 예제에 대한 평균 손실을 최소화합니다.

$$h^* = \arg\min_{h \in \mathcal{H}} \frac{1}{N} \sum_{j=1}^{N} L(y_j, h(x_j))$$

- <span class="hl">정칙화</span>(regularization)는 복잡도에 벌점을 더해서, 데이터가 분명히 더 요구하지 않는 한 단순한 가설을 선호하게 합니다.

$$\textit{Cost}(h) = \textit{EmpLoss}(h) + \lambda\, \textit{Complexity}(h)$$

- 선형 모델에서 복잡도는 대개 가중치의 크기 $\sum_i w_i^2$입니다. 초매개변수 $\lambda$가 균형을 조절하며 검증 집합으로 고릅니다.

</div>

---
layout: prism
heading: 선형 회귀
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">선형 회귀</span>(linear regression): 가설은 직선 $h_{\mathbf{w}}(x) = w_1 x + w_0$이고 $w_0$과 $w_1$이 <span class="hl">가중치</span>(weight)입니다. 학습은 제곱 손실의 합을 최소화하는 가중치를 찾습니다.

$$\textit{Loss}(\mathbf{w}) = \sum_{j=1}^{N} (y_j - (w_1 x_j + w_0))^2$$

- 이 손실은 가중치에 대한 볼록한 그릇 모양이어서 최솟값이 하나뿐입니다. 두 편미분을 0으로 놓으면 닫힌 형태의 해가 나옵니다.

$$w_1 = \frac{N \sum x_j y_j - \sum x_j \sum y_j}{N \sum x_j^2 - (\sum x_j)^2}, \qquad w_0 = \frac{\sum y_j - w_1 \sum x_j}{N}$$

- 오른쪽: 학생 8명의 공부 시간과 점수. $w_1 = 6.0$, $w_0 = 40.5$: 한 시간 더 공부하면 6점이 오릅니다.

</div>
<div>

<svg viewBox="0 0 310 230" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M40 20 L40 190 L295 190" style="stroke: currentColor; stroke-opacity: 0.5; fill: none;"/>
  <text x="34" y="194" text-anchor="end" style="font-size: 10px; fill: currentColor;">40</text>
  <text x="34" y="134" text-anchor="end" style="font-size: 10px; fill: currentColor;">60</text>
  <text x="34" y="74" text-anchor="end" style="font-size: 10px; fill: currentColor;">80</text>
  <text x="34" y="14" text-anchor="end" style="font-size: 10px; fill: currentColor;">100</text>
  <text x="100" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="160" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="220" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <text x="280" y="204" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M55.0 179.5 L295.0 35.5" style="stroke: #c2410c; stroke-width: 2; fill: none;"/>
  <path d="M70 166 L70 170.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="70" cy="166" r="4" style="fill: #5c60a8;"/>
  <path d="M100 160 L100 152.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="100" cy="160" r="4" style="fill: #5c60a8;"/>
  <path d="M130 127 L130 134.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="130" cy="127" r="4" style="fill: #5c60a8;"/>
  <path d="M160 124 L160 116.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="160" cy="124" r="4" style="fill: #5c60a8;"/>
  <path d="M190 94 L190 98.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="190" cy="94" r="4" style="fill: #5c60a8;"/>
  <path d="M220 88 L220 80.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="220" cy="88" r="4" style="fill: #5c60a8;"/>
  <path d="M250 55 L250 62.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="250" cy="55" r="4" style="fill: #5c60a8;"/>
  <path d="M280 46 L280 44.5" style="stroke: #5c60a8; stroke-width: 1; stroke-dasharray: 3 2; fill: none;"/>
  <circle cx="280" cy="46" r="4" style="fill: #5c60a8;"/>
  <text x="168" y="222" text-anchor="middle" style="font-size: 11px; fill: currentColor;">공부한 시간</text>
  <text x="48" y="16" style="font-size: 11px; fill: currentColor;">점수</text>
  <text x="170" y="172" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">y = 6.0x + 40.5</text>
</svg>

</div>
</div>

---
layout: prism
heading: 경사 하강법
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.949em;">

- 대부분의 모델에는 닫힌 형태의 해가 없습니다. <span class="hl">경사 하강법</span>(gradient descent)은 손실을 미분할 수 있으면 언제나 쓸 수 있습니다. 임의의 가중치에서 시작해서, 손실이 가장 빨리 줄어드는 방향, 즉 기울기의 반대 방향으로 작은 걸음을 반복해서 옮깁니다.

$$w_i \leftarrow w_i - \alpha\, \frac{\partial}{\partial w_i} \textit{Loss}(\mathbf{w})$$

- 제곱 손실을 쓰는 선형 회귀에서는 (인수 2는 $\alpha$에 흡수):

$$w_0 \leftarrow w_0 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j)), \qquad w_1 \leftarrow w_1 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j))\, x_j$$

- $\alpha$는 <span class="hl">학습률</span>(learning rate, 걸음 크기)입니다.
  - 너무 작으면: 아주 많은 걸음이 필요합니다.
  - 너무 크면: 걸음이 최솟값을 지나치고, 손실이 한없이 커질 수 있습니다.

- <span class="hl">배치</span>(batch) 경사 하강법은 걸음마다 모든 예제를 씁니다. <span class="hl">확률적</span> 경사 하강법(SGD)은 걸음마다 예제 하나 또는 작은 미니배치를 씁니다. 잡음이 있지만 훨씬 싸며, 신경망에서 표준적인 방법입니다.

</div>

---
layout: prism
heading: "연습: 경사 하강법 한 걸음"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 훈련 예제 세 개: $(x, y) = (1, 2)$, $(2, 3)$, $(3, 5)$. 모델은 $h_{\mathbf{w}}(x) = w_1 x + w_0$이고 손실은 제곱 오차의 합입니다.

- $w_0 = 0$, $w_1 = 0$에서 시작합니다.

- (a) 시작할 때의 손실을 구하세요.

- (b) 다음 갱신 규칙으로 $\alpha = 0.1$인 배치 경사 하강법을 한 걸음 실행하세요.

$$w_0 \leftarrow w_0 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j)), \qquad w_1 \leftarrow w_1 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j))\, x_j$$

- &#40;c&#41; 한 걸음 뒤의 손실을 구하세요. 줄어들었나요?

- (d) $\alpha = 0.05$로 (b)와 &#40;c&#41;를 다시 하세요. 이 첫걸음에는 어느 학습률이 더 좋고, 왜 그런가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 경사 하강법 한 걸음"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.973em;">

- (a) 두 가중치가 모두 0이면 예측은 전부 0이므로 오차는 2, 3, 5입니다: $\textit{Loss} = 4 + 9 + 25 = 38$.

- (b) $\sum (y_j - h) = 2 + 3 + 5 = 10$, $\;\sum (y_j - h)\, x_j = 2 \times 1 + 3 \times 2 + 5 \times 3 = 23$.

$$w_0 = 0 + 0.1 \times 10 = 1.0, \qquad w_1 = 0 + 0.1 \times 23 = 2.3$$

- &#40;c&#41; 예측은 3.3, 5.6, 7.9이고 오차는 −1.3, −2.6, −2.9입니다.

$$\textit{Loss} = 1.69 + 6.76 + 8.41 = 16.86$$

- 손실은 38에서 16.86으로 줄었지만, 이제 모든 예측이 너무 <span class="hl">큽니다</span>. 걸음이 최솟값을 지나쳤습니다.

- (d) $\alpha = 0.05$일 때: $w_0 = 0.5$, $w_1 = 1.15$. 예측 1.65, 2.8, 3.95, 오차 0.35, 0.2, 1.05.

$$\textit{Loss} = 0.12 + 0.04 + 1.10 = 1.27$$

- 여기서는 작은 걸음이 훨씬 낫습니다. 가장 좋은 직선은 $w_1 = 1.5$, $w_0 = 0.33$이고 손실은 0.17입니다. 학습률이 너무 크면 골짜기를 건너뛰고, 더 크면 손실이 오히려 늘어납니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모델 선택</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 회귀</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">선형 분류</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">결정 경계</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">로지스틱 회귀</span></p>
  </div>

</div>

---
layout: prism
heading: 선형 분류
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- 선형 함수로 분류도 할 수 있습니다. <span class="hl">결정 경계</span>(decision boundary) $\mathbf{w} \cdot \mathbf{x} = 0$은 두 클래스를 나누는 직선(차원이 높으면 평면)입니다. $\mathbf{w} \cdot \mathbf{x} \ge 0$이면 1, 아니면 0을 출력합니다.

- 직선으로 완벽하게 나눌 수 있는 데이터를 <span class="hl">선형 분리 가능</span>(linearly separable)하다고 합니다. 딱딱한 문턱은 거의 모든 곳에서 기울기가 0이어서 경사 하강법이 통하지 않고, 확신의 정도도 알려 주지 않습니다.

- <span class="hl">로지스틱 회귀</span>(logistic regression)는 문턱을 매끄러운 <span class="hl">로지스틱 함수</span>(시그모이드)로 바꿉니다.

$$h_{\mathbf{w}}(\mathbf{x}) = \frac{1}{1 + e^{-\mathbf{w} \cdot \mathbf{x}}}$$

- 출력은 0과 1 사이의 수이며 클래스 1일 확률로 읽을 수 있습니다.

- 가중치는 경사 하강법으로 학습합니다. 로그 손실을 쓰면 갱신은 선형 회귀와 같은 형태입니다.

$$w_i \leftarrow w_i + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(\mathbf{x}_j))\, x_{j,i}$$

- 이런 모델 하나가 신경망의 <span class="hl">유닛</span> 하나입니다. 다음 주에는 이것을 여러 개 연결합니다.

</div>

---
layout: prism
heading: "실습: 선형 회귀와 로지스틱 회귀"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
from math import exp
hours = [1, 2, 3, 4, 5, 6, 7, 8]
score = [48, 50, 61, 62, 72, 74, 85, 88]
n = len(hours)
# 1) linear regression: closed form
sx, sy = sum(hours), sum(score)
sxy, sxx = sum(x * y for x, y in zip(hours, score)), sum(x * x for x in hours)
w1 = (n * sxy - sx * sy) / (n * sxx - sx * sx); w0 = (sy - w1 * sx) / n
print(f"closed form:       w1 = {w1:.3f}  w0 = {w0:.3f}")
# 2) linear regression: batch gradient descent on the mean squared error
def descend(alpha, steps):
    a = b = 0.0                                             # a = w0, b = w1
    for _ in range(steps):
        errors = [y - (b * x + a) for x, y in zip(hours, score)]
        a += alpha * sum(errors) / n
        b += alpha * sum(e * x for e, x in zip(errors, hours)) / n
    loss = sum((y - (b * x + a)) ** 2 for x, y in zip(hours, score)) / n
    return a, b, loss
for steps in (1, 10, 100, 1000, 3000):
    a, b, loss = descend(0.04, steps)
    print(f"alpha 0.04, {steps:4d} steps: w1 = {b:6.3f}  w0 = {a:6.3f}  loss = {loss:8.3f}")
a, b, loss = descend(0.1, 20)
print(f"alpha 0.10,   20 steps: loss = {loss:.3g}   (too large: the loss explodes)")
# 3) logistic regression: pass = score of at least 70
passed = [1 if s >= 70 else 0 for s in score]
a = b = 0.0
for _ in range(5000):
    errors = [y - 1 / (1 + exp(-(b * x + a))) for x, y in zip(hours, passed)]
    a += 0.1 * sum(errors); b += 0.1 * sum(e * x for e, x in zip(errors, hours))
print(f"logistic regression: decision boundary at {-a / b:.2f} hours")
print("P(pass) for 3, 4, 5, 6 hours:", [round(1 / (1 + exp(-(b * x + a))), 2) for x in (3, 4, 5, 6)])
```

</PyRunner>

</div>

---
layout: prism
heading: 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 훈련 오차는 모델이 복잡해질수록 언제나 줄어듭니다. 새 데이터에서의 오차는 <span class="hl">과소적합</span>과 <span class="hl">과적합</span> 사이에서 최소가 됩니다.

- 초매개변수는 <span class="hl">검증 집합</span>이나 <span class="hl">교차 검증</span>으로 고릅니다. 시험 집합은 맨 마지막에 한 번만 씁니다.

- 학습은 훈련 집합에 대한 <span class="hl">손실 함수</span>를 최소화하고, <span class="hl">정칙화</span>는 복잡도에 벌점을 줍니다.

- <span class="hl">선형 회귀</span>에는 닫힌 형태의 해가 있습니다. <span class="hl">경사 하강법</span>은 미분 가능한 손실이면 어디에나 쓸 수 있고, 학습률을 주의해서 골라야 합니다.

- <span class="hl">로지스틱 회귀</span>는 선형 함수를 확률을 출력하는 분류기로 바꿉니다.

- <span class="hl">다음 주 (W12)</span>: 더 많은 모델
  - A회차: 최근접 이웃, 서포트 벡터 머신, 앙상블
  - B회차: 신경망과 역전파
  - 읽을거리: 교과서 19.7–19.8절, 21.1–21.2절, 21.4절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
