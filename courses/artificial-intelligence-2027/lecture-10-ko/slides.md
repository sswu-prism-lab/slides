---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 10 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-10/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">10주차: 시간적 추론과 의사결정</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span class="text-gray-900 dark:text-gray-100">시간적 추론과 의사결정</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">예제로부터의 학습</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">시간과 불확실성</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">필터링</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">앞과 뒤를 보기</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">효용</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">마르코프 결정 과정</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가치 반복</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">시간과 불확실성</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">시간에 따른 상태와 관측</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">마르코프 연쇄와 은닉 마르코프 모형</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">필터링</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">앞과 뒤를 보기</span></p>
  </div>

</div>

---
layout: prism
heading: 시간과 불확실성
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.949em;">

- 9주차의 네트워크는 <span class="hl">정적인</span> 세계를 기술했습니다. 환자는 독감이거나 아니고, 질문은 한 번만 했습니다.

- 많은 문제는 <span class="hl">동적</span>입니다. 상태가 시간에 따라 바뀌고, 증거가 한 단계씩 들어옵니다.
  - 지금까지의 센서 값이 주어졌을 때 로봇은 지금 어디에 있을까?
  - 소리 신호가 주어졌을 때 어떤 단어들이 말해졌을까?
  - 지난 며칠의 측정값이 주어졌을 때 환자는 나아지고 있을까?

- 시간을 이산적인 단계 $t = 0, 1, 2, \ldots$로 나누고, 단계마다 각 변수의 사본을 하나씩 씁니다.
  - $\mathbf{X}_t$: 시점 $t$의 <span class="hl">상태 변수</span>. 숨겨져 있습니다.
  - $\mathbf{E}_t$: 시점 $t$의 <span class="hl">증거 변수</span>. 관측됩니다.

- 이 회차의 예: 같은 반 친구가 오늘 피곤할까?
  - 상태 $\textit{Tired}_t$: $t$일에 피곤한지 푹 쉬었는지. 직접 볼 수 없습니다.
  - 증거 $\textit{Yawn}_t$: $t$일 수업 시간에 그 친구가 하품을 하는가?

- 날마다 변수를 하나씩 두면 네트워크가 끝없이 커지고, 각 변수가 이전의 모든 변수에 의존할 수 있습니다. 두 가지 가정이 모델을 유한하게 유지합니다.

</div>

---
layout: prism
heading: 마르코프 연쇄
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.827em;">

- <span class="hl">마르코프 가정</span>(Markov assumption): 현재 상태는 바로 이전 상태에만 의존하고, 그보다 앞선 이력에는 의존하지 않습니다.

$$\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{0:t-1}) = \mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$$

- $\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$이 <span class="hl">전이 모형</span>(transition model)입니다. 또한 과정이 <span class="hl">정상적</span>(stationary)이라고 가정합니다. 모든 $t$에서 같은 전이 모형이 성립합니다. 세계는 변하지만 그 법칙은 변하지 않습니다.

- 이런 성질을 가진 상태의 순서가 <span class="hl">마르코프 연쇄</span>(Markov chain)입니다. 우리의 전이 모형:

<div style="margin: 0.3rem auto 0 auto; width: 62%; font-size: 0.88em;">

| $\textit{Tired}_{t-1}$ | $P(\textit{tired}_t \mid \textit{Tired}_{t-1})$ | $P(\neg \textit{tired}_t \mid \textit{Tired}_{t-1})$ |
|---|---|---|
| 참 | 0.7 | 0.3 |
| 거짓 | 0.2 | 0.8 |

</div>

- 증거가 없으면 예측만 할 수 있습니다. $P(\textit{tired}_0) = 0.3$에서 시작하면:

$$P(\textit{tired}_1) = 0.7 \times 0.3 + 0.2 \times 0.7 = 0.35, \quad P(\textit{tired}_2) = 0.375, \quad P(\textit{tired}_3) = 0.3875, \;\ldots$$

- 예측은 출발점이 무엇이든 <span class="hl">정상 분포</span>(stationary distribution)로 수렴합니다. 여기서는 $P(\textit{tired}) = 0.4$이며, $p = 0.7p + 0.2(1 - p)$를 만족합니다.

</div>

---
layout: prism
heading: 은닉 마르코프 모형
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.842em;">

- <span class="hl">은닉 마르코프 모형</span>(hidden Markov model, HMM): 상태는 숨겨져 있고, 각 시점에 상태에 의존하는 증거만 봅니다.

<svg viewBox="0 0 520 150" style="width: 52%; display: block; margin: 0.2rem auto 0 auto;">
  <defs><marker id="hm-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <ellipse cx="70" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="70" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">피곤<tspan style="font-size: 9px;" dy="3">0</tspan></text>
  <path d="M111 36 L148 36" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="190" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="190" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">피곤<tspan style="font-size: 9px;" dy="3">1</tspan></text>
  <path d="M231 36 L268 36" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M190 55 L190 94" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="190" cy="114" rx="40" ry="18" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.4;"/>
  <text x="190" y="118.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">하품<tspan style="font-size: 9px;" dy="3">1</tspan></text>
  <ellipse cx="310" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="310" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">피곤<tspan style="font-size: 9px;" dy="3">2</tspan></text>
  <path d="M351 36 L388 36" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M310 55 L310 94" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="310" cy="114" rx="40" ry="18" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.4;"/>
  <text x="310" y="118.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">하품<tspan style="font-size: 9px;" dy="3">2</tspan></text>
  <ellipse cx="430" cy="36" rx="40" ry="18" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="430" y="40.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">피곤<tspan style="font-size: 9px;" dy="3">3</tspan></text>
  <path d="M430 55 L430 94" marker-end="url(#hm-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="430" cy="114" rx="40" ry="18" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.4;"/>
  <text x="430" y="118.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">하품<tspan style="font-size: 9px;" dy="3">3</tspan></text>
  <text x="510" y="40" text-anchor="end" style="font-size: 14px; fill: currentColor;">…</text>
  <text x="6" y="118" style="font-size: 10.5px; fill: #c2410c; font-weight: 700;">관측됨</text>
  <text x="6" y="14" style="font-size: 10.5px; fill: #5c60a8; font-weight: 700;">숨겨짐</text>
</svg>

- <span class="hl">센서 마르코프 가정</span>: 증거는 현재 상태에만 의존합니다. $\mathbf{P}(\mathbf{E}_t \mid \mathbf{X}_t)$가 <span class="hl">센서 모형</span>(sensor model)입니다.
  - $P(\textit{yawn}_t \mid \textit{tired}_t) = 0.8$, $\quad P(\textit{yawn}_t \mid \neg \textit{tired}_t) = 0.1$

- HMM은 사전 분포 $\mathbf{P}(\mathbf{X}_0)$, 전이 모형, 센서 모형으로 정해집니다. 여기서는 수 5개입니다. 베이즈 네트워크이므로 결합 분포는 곱입니다.

$$\mathbf{P}(\mathbf{X}_{0:t}, \mathbf{E}_{1:t}) = \mathbf{P}(\mathbf{X}_0) \prod_{i=1}^{t} \mathbf{P}(\mathbf{X}_i \mid \mathbf{X}_{i-1})\, \mathbf{P}(\mathbf{E}_i \mid \mathbf{X}_i)$$

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">시간과 불확실성</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">필터링</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">시간 모형의 추론 과제</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">전방 알고리즘</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">앞과 뒤를 보기</span></p>
  </div>

</div>

---
layout: prism
heading: 시간 모형의 추론 과제
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.892em;">

- 지금까지 관측한 증거 $\mathbf{e}_{1:t}$가 있을 때 네 가지 질문을 할 수 있습니다.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.88em;">

| 과제 | 계산하는 것 | 예제에서의 질문 |
|---|---|---|
| <span class="hl">필터링</span>(filtering) | $\mathbf{P}(\mathbf{X}_t \mid \mathbf{e}_{1:t})$ | 지금까지의 하품을 보면 그 친구는 <span class="hl">오늘</span> 피곤한가? |
| <span class="hl">예측</span>(prediction) | $k > 0$에 대한 $\mathbf{P}(\mathbf{X}_{t+k} \mid \mathbf{e}_{1:t})$ | 사흘 뒤에 그 친구는 피곤할까? |
| <span class="hl">평활화</span>(smoothing) | $k < t$에 대한 $\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t})$ | 그 뒤에 본 것까지 고려하면 <span class="hl">지난 월요일</span>에 피곤했던 것일까? |
| <span class="hl">가장 그럴듯한 설명</span> | $\arg\max_{\mathbf{x}_{1:t}} P(\mathbf{x}_{1:t} \mid \mathbf{e}_{1:t})$ | 피곤한 날과 쉰 날의 어떤 순서가 하품을 가장 잘 설명하는가? |

</div>

- 필터링은 에이전트가 행동하는 데 필요한 것, 즉 현재에 대한 <span class="hl">믿음 상태</span>(belief state)를 줍니다. 상태 추정이라고도 합니다.

- 평활화는 나중의 증거도 쓰기 때문에, 그 당시의 필터링보다 과거를 더 잘 추정합니다.

- 가장 그럴듯한 설명은 순서를 다룰 때 씁니다. 음성 인식(소리에서 단어로), 잡음 섞인 신호의 복호화, DNA의 유전자 찾기.

- 마르코프 가정 덕분에 넷 모두 $t$에 선형인 시간에 계산할 수 있습니다.

</div>

---
layout: prism
heading: "필터링: 전방 알고리즘"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.873em;">

- 필터링은 <span class="hl">재귀적으로</span> 할 수 있습니다. 새 믿음은 이전 믿음과 새 증거에서 계산됩니다. 이력을 저장할 필요가 없습니다.

$$\mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{e}_{1:t+1}) = \alpha\, \underbrace{\mathbf{P}(\mathbf{e}_{t+1} \mid \mathbf{X}_{t+1})}_{\text{갱신}} \; \underbrace{\sum_{\mathbf{x}_t} \mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{x}_t)\, P(\mathbf{x}_t \mid \mathbf{e}_{1:t})}_{\text{예측}}$$

- <span class="hl">예측</span>(predict): 현재의 믿음을 전이 모형에 통과시킵니다. 관측하기 전의, 내일에 대한 믿음이 나옵니다.

- <span class="hl">갱신</span>(update): 실제로 들어온 증거에 대한 센서 모형을 곱하고 정규화합니다.

- 1일, $P(\textit{tired}_0) = 0.3$이고 증거가 $\textit{yawn}_1$일 때:
  - 예측: $P(\textit{tired}_1) = 0.7 \times 0.3 + 0.2 \times 0.7 = 0.35$
  - 갱신: $\alpha \langle 0.8 \times 0.35,\; 0.1 \times 0.65 \rangle = \alpha \langle 0.28, 0.065 \rangle = \langle 0.812, 0.188 \rangle$

- 하품 한 번이 믿음을 0.35에서 <span class="hl">0.81</span>로 올립니다.

- 순서가 아무리 길어도 각 단계의 비용은 같습니다. 단계마다 일정한 시간과 메모리만 듭니다. 그래서 몇 시간씩 동작하는 로봇에서도 필터링을 쓸 수 있습니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 필터링"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델: $P(\textit{tired}_t \mid \textit{tired}_{t-1}) = 0.7$, $\;P(\textit{tired}_t \mid \neg \textit{tired}_{t-1}) = 0.2$, $\;P(\textit{yawn} \mid \textit{tired}) = 0.8$, $\;P(\textit{yawn} \mid \neg \textit{tired}) = 0.1$.

- 1일(하품) 이후의 믿음은 $P(\textit{tired}_1 \mid \textit{yawn}_1) = 0.812$입니다.

- (a) 2일에 그 친구가 또 하품을 합니다. $P(\textit{tired}_2 \mid \textit{yawn}_1, \textit{yawn}_2)$를 구하세요.

- (b) 대신 2일에 하품이 <span class="hl">없었다고</span> 합시다. $P(\textit{tired}_2 \mid \textit{yawn}_1, \neg \textit{yawn}_2)$를 구하세요.

- &#40;c&#41; 하품을 두 번 본 뒤, 3일에는 수업에 빠져서 아무것도 관측하지 못했습니다. 믿음 $P(\textit{tired}_3 \mid \textit{yawn}_1, \textit{yawn}_2)$는 얼마인가요?

- (d) 이 모델에서 더 강한 증거는 하품인가요, 하품이 없는 것인가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 필터링"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a)와 (b) 모두 먼저 예측합니다: $P(\textit{tired}_2 \mid \textit{yawn}_1) = 0.7 \times 0.812 + 0.2 \times 0.188 = 0.606$.

- (a) 하품으로 갱신:

$$\alpha \langle 0.8 \times 0.606,\; 0.1 \times 0.394 \rangle = \alpha \langle 0.485, 0.039 \rangle = \langle 0.925, 0.075 \rangle$$

- (b) 하품 없음으로 갱신. 센서 모형에서 $P(\neg \textit{yawn} \mid \textit{tired}) = 0.2$, $P(\neg \textit{yawn} \mid \neg \textit{tired}) = 0.9$입니다.

$$\alpha \langle 0.2 \times 0.606,\; 0.9 \times 0.394 \rangle = \alpha \langle 0.121, 0.355 \rangle = \langle 0.255, 0.745 \rangle$$

- &#40;c&#41; 증거가 없으면 예측만 합니다: $0.7 \times 0.925 + 0.2 \times 0.075 = 0.662$. 새 증거가 없으면 믿음은 정상 분포의 값 0.4 쪽으로 되돌아갑니다.

- (d) 하품은 피곤 쪽으로 오즈를 $0.8 / 0.1 = 8$배로 만듭니다. 하품이 없으면 쉰 쪽으로 $0.9 / 0.2 = 4.5$배가 됩니다. 하품이 더 강한 증거이지만, 하품 없는 하루만으로도 믿음이 0.61에서 <span class="hl">0.25</span>로 내려갑니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">시간과 불확실성</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">필터링</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">앞과 뒤를 보기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">예측과 평활화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">가장 그럴듯한 순서</span></p>
  </div>

</div>

---
layout: prism
heading: 예측과 평활화
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.853em;">

- <span class="hl">예측</span>은 갱신 단계가 없는 필터링입니다. 전이 모형을 거듭 적용합니다.
  - 하품 두 번 이후: 오늘 0.925, 그다음 0.662, 0.531, 0.466, ... 0.4를 향해 갑니다.

- <span class="hl">평활화</span>는 양쪽의 증거로 과거의 상태를 추정합니다.

$$\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t}) = \alpha\, \underbrace{\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:k})}_{\text{전방 메시지}} \; \underbrace{\mathbf{P}(\mathbf{e}_{k+1:t} \mid \mathbf{X}_k)}_{\text{후방 메시지}}$$

- 전방 메시지는 필터링된 믿음입니다. 후방 메시지는 $t$에서 $k$로 거슬러 가는 재귀로 계산합니다. 둘을 합친 것이 <span class="hl">전방–후방 알고리즘</span>입니다.

- 예: 사흘 동안 하품, 하품, 하품 없음.

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.88em;">

| 날 | 1 (하품) | 2 (하품) | 3 (하품 없음) |
|---|---|---|---|
| 필터링 $P(\textit{tired}_k \mid \mathbf{e}_{1:k})$ | 0.812 | 0.925 | 0.304 |
| 평활화 $P(\textit{tired}_k \mid \mathbf{e}_{1:3})$ | 0.896 | 0.869 | 0.304 |

</div>

- 1일은 올라가고(2일의 하품이 뒷받침), 2일은 내려갑니다(3일은 쉰 것으로 보임). 마지막 날에는 나중의 증거가 없습니다.

</div>

---
layout: prism
heading: 가장 그럴듯한 순서
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.917em;">

- <span class="hl">비터비 알고리즘</span>(Viterbi algorithm)은 증거를 가장 잘 설명하는 상태의 순서를 찾습니다. <span class="hl">합 대신 최댓값</span>을 쓰는 전방 알고리즘이며, 길이에 선형인 시간이 걸립니다.
  - $t$일의 상태마다, 그 상태에서 끝나는 가장 좋은 경로의 확률을 유지하고, 그 경로가 이전의 어느 상태에서 왔는지 기억합니다.
  - 마지막에는 가장 좋은 최종 상태에서 출발해 포인터를 거꾸로 따라갑니다.

$$m_{t+1}(\mathbf{x}_{t+1}) = P(\mathbf{e}_{t+1} \mid \mathbf{x}_{t+1}) \max_{\mathbf{x}_t} P(\mathbf{x}_{t+1} \mid \mathbf{x}_t)\, m_t(\mathbf{x}_t)$$

- 예: 닷새 동안 하품, 하품, <span class="hl">하품 없음</span>, 하품, 하품.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| 날 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 필터링 $P(\textit{tired})$ | 0.812 | 0.925 | 0.304 | 0.813 | 0.925 |
| 평활화 $P(\textit{tired})$ | 0.909 | 0.910 | 0.564 | 0.914 | 0.925 |
| 가장 그럴듯한 순서 | 피곤 | 피곤 | <span class="hl">피곤</span> | 피곤 | 피곤 |

</div>

- 3일 당일에는 필터가 "아마 쉬었을 것"이라고 했습니다. 앞뒤 날까지 보면, 가장 좋은 설명은 하품이 없던 하루가 낀 피곤한 한 주입니다. 피곤함은 이어지는 경향이 있기 때문입니다.

</div>

---
layout: prism
heading: "Playground: 은닉 마르코프 모형"
---

<HmmPlayground lang="ko" />

---
layout: prism
heading: "실습: 필터링, 평활화, 비터비"
---

<div style="font-size: 0.839em;">

<PyRunner>

```python
prior = 0.3                                    # P(tired on day 0)
trans = {True: 0.7, False: 0.2}                # P(tired today | tired yesterday?)
sensor = {True: 0.8, False: 0.1}               # P(yawn | tired?)
def likelihood(yawn, tired):
    return sensor[tired] if yawn else 1 - sensor[tired]
def forward(belief, yawn):                     # one step of filtering: predict, update, normalize
    predicted = trans[True] * belief + trans[False] * (1 - belief)
    a, b = likelihood(yawn, True) * predicted, likelihood(yawn, False) * (1 - predicted)
    return a / (a + b)
def smooth(evidence):                          # forward-backward algorithm
    f, filtered = prior, []
    for yawn in evidence: f = forward(f, yawn); filtered.append(f)
    b, smoothed = (1.0, 1.0), [0.0] * len(evidence)          # backward message for (tired, rested)
    for k in range(len(evidence) - 1, -1, -1):
        a, c = filtered[k] * b[0], (1 - filtered[k]) * b[1]
        smoothed[k] = a / (a + c)
        lt, lr = likelihood(evidence[k], True) * b[0], likelihood(evidence[k], False) * b[1]
        b = (lt * trans[True] + lr * (1 - trans[True]), lt * trans[False] + lr * (1 - trans[False]))
    return filtered, smoothed
def viterbi(evidence):
    m, pointers = {True: prior, False: 1 - prior}, []
    step = lambda prev, cur: trans[prev] if cur else 1 - trans[prev]
    for yawn in evidence:
        best = {x: max((True, False), key=lambda p: m[p] * step(p, x)) for x in (True, False)}
        m = {x: likelihood(yawn, x) * m[best[x]] * step(best[x], x) for x in (True, False)}
        pointers.append(best)
    x = max(m, key=m.get); path = [x]
    for best in reversed(pointers[1:]): x = best[x]; path.append(x)
    return path[::-1]
evidence = [True, True, False, True, True]     # yawn, yawn, no yawn, yawn, yawn
filtered, smoothed = smooth(evidence)
print("filtered:", [round(p, 3) for p in filtered])
print("smoothed:", [round(p, 3) for p in smoothed])
print("most likely sequence:", ["tired" if x else "rested" for x in viterbi(evidence)])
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

- 시간 모형은 시점마다 상태 변수와 증거 변수의 사본을 하나씩 씁니다. <span class="hl">마르코프 가정</span>과 정상적인 <span class="hl">전이 모형</span>이 모델을 유한하게 유지합니다.

- <span class="hl">은닉 마르코프 모형</span>에는 숨겨진 상태와 증거에 대한 <span class="hl">센서 모형</span>이 있습니다.

- <span class="hl">필터링</span>은 예측과 갱신을 반복해서 현재에 대한 믿음을 유지합니다. 단계마다의 비용은 일정합니다.

- <span class="hl">예측</span>은 정상 분포로 수렴합니다. <span class="hl">평활화</span>는 나중의 증거로 과거의 추정을 개선합니다(전방–후방).

- <span class="hl">비터비 알고리즘</span>은 필터링의 합을 최댓값으로 바꿔 가장 그럴듯한 상태의 순서를 찾습니다.

- 지금까지 에이전트는 지켜보기만 했습니다. 두 번째 회차에서는 행동합니다. 행동이 상태를 바꾸고, 여러 단계에 걸쳐 행동을 잘 골라야 합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">10주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">효용 · 마르코프 결정 과정 · 가치 반복</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">효용</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">선호와 기대 효용</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">순차적 결정 문제</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마르코프 결정 과정</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가치 반복</span></p>
  </div>

</div>

---
layout: prism
heading: 선호와 기대 효용
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.891em;">

- 7주차: 결과가 불확실한 에이전트는 <span class="hl">기대 효용이 최대</span>(MEU)인 행동을 골라야 합니다.

$$EU(a) = \sum_{s'} P(\text{RESULT}(a) = s')\, U(s'), \qquad a^* = \arg\max_a EU(a)$$

- 효용 함수 $U$는 어디에서 올까요? 에이전트의 <span class="hl">선호</span>(preference)에서 옵니다.
  - <span class="hl">복권</span>(lottery)은 확률이 붙은 결과들의 집합입니다: $[0.8, A;\; 0.2, B]$.
  - 복권 사이의 선호가 몇 가지 일관성 규칙을 따르면(예를 들어 이행성: $A$를 $B$보다, $B$를 $C$보다 선호하면 $A$를 $C$보다 선호한다), 에이전트가 기대 효용을 최대화하는 것처럼 행동하게 되는 함수 $U$가 존재합니다.
  - 규칙을 어기는 에이전트는 이용당할 수 있습니다. 선호가 이행적이지 않으면 돈을 내면서 제자리를 맴돌게 됩니다.

- 효용은 돈이 아닙니다. 대부분의 사람은 동전을 던져 100만 원을 받는 것보다 확실한 50만 원을 선호합니다. 두 번째 50만 원이 첫 번째보다 효용을 덜 더하기 때문입니다. 이것이 <span class="hl">위험 회피</span>(risk aversion)입니다.

- 효용은 양의 선형 변환까지만 정해집니다. $a > 0$인 $U' = aU + b$는 같은 결정으로 이어집니다.

- 결정 하나는 평가하기 쉽습니다. 어려운 경우는 결정의 <span class="hl">순서</span>입니다. 보상은 늦게 오고, 모든 행동이 이후에 가능한 것을 바꿉니다.

</div>

---
layout: prism
heading: 순차적 결정 문제
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.883em;">

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 4 × 3 격자의 로봇. (4,3)에 도착하면 +1, (2,3)에 들어가면 −1을 받고 끝납니다. (3,2)는 벽입니다.

- 행동은 <span class="hl">확률적</span>입니다. 의도한 방향으로 갈 확률이 0.8이고, 왼쪽이나 오른쪽으로 미끄러질 확률이 각각 0.1입니다. 벽에 부딪히면 제자리에 있습니다.

- <span class="hl">마르코프 결정 과정</span>(Markov decision process, MDP)
  - 상태의 집합 $S$와 초기 상태 $s_0$
  - 각 상태의 행동 $\text{ACTIONS}(s)$
  - 전이 모형 $P(s' \mid s, a)$
  - 보상 함수 $R(s, a, s')$

- 여기서는 종료 상태가 아닌 곳에서의 모든 전이에 보상 −0.04가 있습니다. 빨리 끝낼 이유가 됩니다.

- 고정된 행동 순서로는 풀 수 없습니다. 미끄러지면 다른 곳에 가 있기 때문입니다.

</div>
<div>

<svg viewBox="0 0 278 216" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="163.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">출발</text>
  <rect x="24" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="24" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="86" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="86" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="86" y="4" width="62" height="62" style="fill: #fef2f2; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #dc2626;">−1</text>
  <rect x="148" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="148" y="66" width="62" height="62" style="fill: #6b7280; stroke: #374151; stroke-width: 1;"/>
  <rect x="148" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="210" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="210" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="210" y="4" width="62" height="62" style="fill: #ecfdf5; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #4ba08f;">+1</text>
  <text x="55.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="117.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="179.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="241.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="163.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="101.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="39.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">효용</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">마르코프 결정 과정</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">정책과 할인된 보상</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">벨만 방정식</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가치 반복</span></p>
  </div>

</div>

---
layout: prism
heading: 정책과 할인된 보상
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.858em;">

- MDP의 해는 <span class="hl">정책</span>(policy) $\pi$입니다. <span class="hl">모든</span> 상태에 대해 행동 $\pi(s)$를 주는 함수입니다. 무슨 일이 일어나든 에이전트는 다음에 무엇을 할지 압니다.
  - 고정된 경로 하나가 해였던 탐색(2주차)과 비교해 보세요.

- 정책을 따르면 상태와 보상의 무작위 순서가 나옵니다. 정책의 좋고 나쁨은 그 <span class="hl">기대 효용</span>이며, <span class="hl">최적 정책</span> $\pi^*$는 기대 효용이 가장 높은 정책입니다.

- 순서의 효용은 보상의 합이며 <span class="hl">할인</span>(discounting)을 적용합니다. $t$단계 뒤에 오는 보상은 $\gamma^t$배로 칩니다. 할인 인자는 $0 \le \gamma \le 1$입니다.

$$U(s_0, a_0, s_1, a_1, s_2, \ldots) = R(s_0, a_0, s_1) + \gamma R(s_1, a_1, s_2) + \gamma^2 R(s_2, a_2, s_3) + \cdots$$

- 왜 할인할까요?
  - 대개 빠른 것이 늦은 것보다 낫습니다. 사람에게도, 돈(이자)에도, 고장 날 수 있는 로봇에게도 그렇습니다.
  - $\gamma < 1$이고 보상이 유계이면 무한한 순서에서도 합이 유한합니다. 많아야 $R_{\max} / (1 - \gamma)$입니다.

- <span class="hl">상태의 효용</span> $U(s)$는 에이전트가 $s$에서 출발해 최적으로 행동할 때 받는 할인된 보상 합의 기댓값입니다. 단기적인 보상과 달리, $s$에 있다는 것의 장기적인 가치입니다.

</div>

---
layout: prism
heading: 벨만 방정식
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.921em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 상태의 효용은 이웃 상태의 효용과 연결됩니다. 가장 좋은 행동을 고르면, 지금의 보상에 다음 상태의 할인된 효용을 더한 것의 기댓값이 됩니다.

$$U(s) = \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U(s') \big]$$

- 이것이 <span class="hl">벨만 방정식</span>(Bellman equation)입니다. 상태마다 방정식이 하나씩 있습니다.

- 효용을 알면 최적 정책은 한 단계만 내다보면 됩니다.

$$\pi^*(s) = \arg\max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U(s') \big]$$

- 오른쪽: $\gamma = 0.9$, 보상 −0.04일 때 격자의 효용과 최적 정책.
  - (2,2)에서는 아래로 갑니다. 위로 가면 −1에 들어가기 때문입니다.
  - (3,3)에서 +1까지는 한 걸음이지만 효용은 0.83입니다. 미끄러질 수 있고, 한 걸음마다 비용이 듭니다.

</div>
<div>

<svg viewBox="0 0 278 216" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <text x="55.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="24" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="94.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.225</text>
  <text x="55.0" y="113.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↓</text>
  <rect x="24" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="32.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.035</text>
  <text x="55.0" y="51.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↓</text>
  <rect x="86" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.409</text>
  <text x="117.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="86" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="94.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <text x="117.0" y="113.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↓</text>
  <rect x="86" y="4" width="62" height="62" style="fill: #fef2f2; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #dc2626;">−1</text>
  <rect x="148" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.535</text>
  <text x="179.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="148" y="66" width="62" height="62" style="fill: #6b7280; stroke: #374151; stroke-width: 1;"/>
  <rect x="148" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="32.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <text x="179.0" y="51.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">→</text>
  <rect x="210" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="156.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.665</text>
  <text x="241.0" y="175.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↑</text>
  <rect x="210" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="94.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <text x="241.0" y="113.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">↑</text>
  <rect x="210" y="4" width="62" height="62" style="fill: #ecfdf5; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #4ba08f;">+1</text>
  <text x="55.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="117.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="179.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="241.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="163.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="101.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="39.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: "연습: 손으로 하는 벨만 갱신"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.978em;">

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 오른쪽은 격자의 효용입니다. $\gamma = 0.9$, 모든 전이의 보상은 −0.04, 미끄러질 확률은 양옆으로 각각 0.1입니다.

- 상태 <span class="hl">(1,3)</span>, 즉 왼쪽 위 칸을 봅니다. 오른쪽 이웃은 −1 상태이고, 위와 왼쪽은 벽입니다.

- (a) 행동 "아래"에 대해 $\sum_{s'} P(s' \mid s, a)\, [R + \gamma U(s')]$를 구하세요. 가능한 결과는 세 가지입니다.

- (b) 행동 "위"에 대해서도 구하세요.

- &#40;c&#41; "왼쪽"의 값은 0.009, "오른쪽"의 값은 −0.737입니다. 최적 행동은 무엇이고, 벨만 방정식에 따르면 $U(1,3)$은 얼마인가요?

- (d) 벽 쪽으로 가는 "왼쪽"이 "위"보다 나은 이유는 무엇인가요?

</div>
<div>

<svg viewBox="0 0 278 216" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <rect x="24" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="101.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.225</text>
  <rect x="24" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="55.0" y="39.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.035</text>
  <rect x="86" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.409</text>
  <rect x="86" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="101.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.302</text>
  <rect x="86" y="4" width="62" height="62" style="fill: #fef2f2; stroke: #6b7280; stroke-width: 1;"/>
  <text x="117.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #dc2626;">−1</text>
  <rect x="148" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.535</text>
  <rect x="148" y="66" width="62" height="62" style="fill: #6b7280; stroke: #374151; stroke-width: 1;"/>
  <rect x="148" y="4" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="179.0" y="39.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <rect x="210" y="128" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="163.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.665</text>
  <rect x="210" y="66" width="62" height="62" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="101.0" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">0.829</text>
  <rect x="210" y="4" width="62" height="62" style="fill: #ecfdf5; stroke: #6b7280; stroke-width: 1;"/>
  <text x="241.0" y="40.0" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #4ba08f;">+1</text>
  <text x="55.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="117.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="179.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="241.0" y="206" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="163.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="101.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="39.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
</svg>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: 손으로 하는 벨만 갱신"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.839em;">

- 결과마다의 $R + \gamma U(s')$:
  - (1,2)로 이동: $-0.04 + 0.9 \times 0.225 = 0.1625$
  - 벽에 부딪혀 (1,3)에 머묾: $-0.04 + 0.9 \times 0.035 = -0.0085$
  - (2,3)에 들어감: $-0.04 + 0.9 \times (-1) = -0.94$

- (a) "아래": 0.8로 아래 (1,2), 0.1로 왼쪽(벽, 제자리), 0.1로 오른쪽 −1.

$$0.8 \times 0.1625 + 0.1 \times (-0.0085) + 0.1 \times (-0.94) = 0.130 - 0.001 - 0.094 = 0.035$$

- (b) "위": 0.8로 위(벽, 제자리), 0.1로 왼쪽(벽, 제자리), 0.1로 오른쪽 −1.

$$0.9 \times (-0.0085) + 0.1 \times (-0.94) = -0.008 - 0.094 = -0.102$$

- &#40;c&#41; 값은 아래 0.035, 왼쪽 0.009, 위 −0.102, 오른쪽 −0.737입니다. 최적 행동은 <span class="hl">아래</span>이고 $U(1,3) = 0.035$로, 그림과 일치합니다.

- (d) 둘 다 대부분 벽에 부딪힙니다. 그러나 "위"에서 미끄러지면 오른쪽의 −1로 들어갈 수 있고, "왼쪽"에서 미끄러지면 위(벽)나 아래(좋은 칸)로 갑니다. "왼쪽"에는 −1에 들어갈 <span class="hl">위험이 없습니다</span>.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">효용</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마르코프 결정 과정</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가치 반복</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">벨만 갱신의 반복</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">효용에서 정책으로</span></p>
  </div>

</div>

---
layout: prism
heading: 가치 반복
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- 벨만 방정식은 max 때문에 선형이 아니므로 반복으로 풉니다. <span class="hl">가치 반복</span>(value iteration): 모든 상태에서 $U_0(s) = 0$으로 시작합니다. 모든 상태에 <span class="hl">벨만 갱신</span>(Bellman update)을 한꺼번에 적용하고, 반복합니다.

$$U_{i+1}(s) \leftarrow \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U_i(s') \big]$$

- 정보는 보상에서 바깥쪽으로, 반복마다 한 걸음씩 퍼집니다.

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.88em;">

| 반복 | (3,3) | (4,2) | (3,1) | (1,1) |
|---|---|---|---|---|
| 1 | −0.040 | −0.040 | −0.040 | −0.040 |
| 2 | 0.673 | 0.673 | −0.076 | −0.076 |
| 5 | 0.828 | 0.828 | 0.412 | −0.164 |
| 26 (수렴) | 0.829 | 0.829 | 0.535 | 0.302 |

</div>

- $\gamma < 1$이면 갱신은 <span class="hl">축약</span>(contraction)입니다. 반복마다 가장 큰 오차가 $\gamma$배로 줄어듭니다. 가치 반복은 언제나 벨만 방정식의 유일한 해로 수렴합니다.

</div>

---
layout: prism
heading: 효용에서 정책으로
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.848em;">

- 최적 정책은 위험과 보상 사이의 균형에 달려 있습니다. 걸음마다의 보상을 바꾸면 행동이 달라집니다 (다음 슬라이드의 playground로 측정).

<div style="margin: 0.4rem auto 0 auto; width: 92%; font-size: 0.88em;">

| 걸음마다의 보상 | −1 상태 옆 (1,3)에서의 정책 | 행동 |
|---|---|---|
| 0 | 아래, $U = 0.254$ | 서두를 이유가 없음: 멀지만 안전한 길로 돌아감 |
| −0.04 | 아래, $U = 0.035$ | 같은 경로, 효용만 낮아짐 |
| −0.5 | <span class="hl">오른쪽</span>, −1로 들어감, $U = -1.53$ | 사는 비용이 너무 커서, +1까지 멀리 걷는 것보다 당장 끝내는 편이 나음 |

</div>

- <span class="hl">정책 반복</span>(policy iteration)은 가치 반복의 대안입니다. 정책이 더 바뀌지 않을 때까지 두 단계를 번갈아 합니다.
  - 정책 평가: 현재 정책의 효용을 계산합니다. max가 없으므로 선형 방정식입니다.
  - 정책 개선: 모든 상태에서 이 효용으로 볼 때 가장 좋은 행동을 고릅니다.

- 두 알고리즘 모두 <span class="hl">모델</span>, 즉 전이 확률과 보상이 필요합니다. 에이전트가 그것을 모르면 경험에서 배워야 합니다. <span class="hl">강화학습</span>입니다 (13주차).

- 상태를 완전히 관측할 수 없으면 에이전트는 A회차에서처럼 믿음 상태에 따라 행동해야 합니다. 이 조합이 부분 관측 MDP(POMDP)이며 훨씬 어렵습니다.

</div>

---
layout: prism
heading: "Playground: 가치 반복"
---

<MdpPlayground lang="ko" />

---
layout: prism
heading: "실습: 파이썬으로 만든 가치 반복"
---

<div style="font-size: 0.967em;">

<PyRunner>

```python
W, H, WALL = 4, 3, {(3, 2)}
TERMINAL = {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
def go(s, direction):                                     # deterministic move; bumping into a wall stays
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def q_value(s, a, U, reward, gamma, slip=0.1):            # sum over s' of P(s' | s, a) [R + gamma U(s')]
    outcomes = [(a, 1 - 2 * slip), (SIDES[a][0], slip), (SIDES[a][1], slip)]
    return sum(p * (reward + gamma * U[go(s, d)]) for d, p in outcomes)
def value_iteration(reward=-0.04, gamma=0.9, eps=1e-6):
    U, iterations = {s: 0.0 for s in states}, 0
    while True:
        best = lambda s: max(q_value(s, a, U, reward, gamma) for a in MOVE)       # the Bellman update
        new = {s: TERMINAL[s] if s in TERMINAL else best(s) for s in states}
        iterations += 1
        if max(abs(new[s] - U[s]) for s in states) < eps:
            return new, iterations
        U = new
def show(reward):
    U, n = value_iteration(reward)
    policy = {s: max(MOVE, key=lambda a: q_value(s, a, U, reward, 0.9)) for s in states if s not in TERMINAL}
    print(f"reward per step {reward}: converged after {n} iterations")
    for y in (3, 2, 1):
        cell = lambda x: f"{U[(x, y)]:6.3f} {policy.get((x, y), ''):5s}" if (x, y) in states else "   wall     "
        print("   " + " | ".join(cell(x) for x in range(1, W + 1)))
show(-0.04)
show(-0.5)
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

- 합리적인 에이전트는 <span class="hl">기대 효용</span>을 최대화합니다. 효용은 위험에 대한 태도를 포함한 선호를 나타냅니다.

- <span class="hl">마르코프 결정 과정</span>에는 상태, 행동, 전이 모형 $P(s' \mid s, a)$, 보상이 있습니다. 그 해는 <span class="hl">정책</span>, 즉 모든 상태에 대한 행동입니다.

- <span class="hl">벨만 방정식</span>은 상태의 효용을 후속 상태의 효용과 연결합니다. <span class="hl">가치 반복</span>은 갱신을 반복해서 그것을 풀며, $\gamma < 1$이면 언제나 수렴합니다.

- 최적 정책은 효용에서 한 단계 내다보기로 나오며, 위험과 보상의 균형을 잡습니다.

- <span class="hl">다음 주 (W11)</span>: 예제로부터의 학습
  - A회차: 학습의 형태, 지도 학습, 결정 트리
  - B회차: 모델 선택, 선형 회귀와 분류
  - 읽을거리: 교과서 19.1–19.4절과 19.6절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
