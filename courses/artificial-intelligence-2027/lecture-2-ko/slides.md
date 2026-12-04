---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 2 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-2/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">2주차: 탐색에 의한 문제 해결</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span class="text-gray-900 dark:text-gray-100">탐색에 의한 문제 해결</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">문제 해결 에이전트</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">탐색 알고리즘</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">비정보 탐색</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정보 탐색</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">A*의 성질</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">휴리스틱 함수</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">문제 해결 에이전트</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐색 문제와 해</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">예제 문제</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">탐색 알고리즘</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">비정보 탐색</span></p>
  </div>

</div>

---
layout: prism
heading: 문제 해결 에이전트 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 지난주: 목표 기반 에이전트는 어떤 행동이 목표로 이어지는지 묻습니다. 올바른 행동이 분명하지 않으면 에이전트는 <span class="hl">미리 계획</span>해야 합니다.

- <span class="hl">문제 해결 에이전트</span>는 목표 상태에 도달하는 행동열을 찾습니다. 이 계산 과정을 <span class="hl">탐색</span>이라고 합니다.

- 네 단계로 동작합니다.
  - <span class="hl">목표 정식화</span>: 어떤 상태를 성공으로 볼지 정합니다
  - <span class="hl">문제 정식화</span>: 어떤 상태와 행동을 고려할지 정합니다
  - <span class="hl">탐색</span>: 목표에 도달하는 행동열을 찾을 때까지 모형 안에서 행동열을 시뮬레이션합니다
  - <span class="hl">실행</span>: 해의 행동을 하나씩 수행합니다

- 이번 주에는 가장 단순한 과업 환경을 가정합니다: 완전 관측 가능, 결정론적, 알려짐, 이산.
  - 이 경우 해는 고정된 행동열입니다. 에이전트는 지각을 보지 않고도 해를 실행할 수 있습니다.

- 에이전트는 세계 자체가 아니라 세계의 추상적인 <span class="hl">모형</span> 안에서 탐색합니다.

---
layout: prism
heading: 문제 해결 에이전트 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">탐색 문제</span>는 여섯 부분으로 정의됩니다.
  - 가능한 <span class="hl">상태</span>의 집합. 상태 공간이라고 합니다
  - <span class="hl">초기 상태</span> $s_0$
  - <span class="hl">목표 상태</span>의 집합. 판정 함수 $\text{IS-GOAL}(s)$로 주어집니다
  - 각 상태에서 가능한 <span class="hl">행동</span>: $\text{ACTIONS}(s)$
  - <span class="hl">전이 모형</span>: $\text{RESULT}(s, a)$는 상태 $s$에서 $a$를 수행한 결과 상태입니다
  - <span class="hl">행동 비용 함수</span>: $c(s, a, s')$

- 행동의 열은 <span class="hl">경로</span>를 이룹니다. <span class="hl">해</span>는 초기 상태에서 목표 상태에 이르는 경로입니다.

- 경로 비용은 행동 비용의 합입니다. <span class="hl">최적해</span>는 모든 해 중에서 경로 비용이 가장 낮은 해입니다.

- 상태 공간은 <span class="hl">그래프</span>로 그릴 수 있습니다. 정점은 상태이고 간선은 행동입니다.

- 좋은 정식화는 해에 영향을 주지 않는 세부 사항을 모두 제거합니다. 이를 <span class="hl">추상화</span>라고 합니다.

---
layout: prism
heading: "예제: 경로 찾기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주 내내 사용할 예제: 지도 위의 경로 찾기

<svg viewBox="0 0 560 240" style="width: 46%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
</svg>

- <span class="hl">상태</span>: 현재 위치한 도시 (S, A, B, C, D, E, G). <span class="hl">초기 상태</span>는 S, <span class="hl">목표 상태</span>는 G입니다.

- <span class="hl">행동</span>: 도로로 연결된 이웃 도시로 이동. <span class="hl">행동 비용</span>은 간선 옆의 숫자(도로의 길이)입니다.

- S에서 G로 가는 경로는 여러 개입니다. 예: S–A–C–G (비용 12), S–B–D–G (비용 12), S–A–C–D–G (비용 10)

---
layout: prism
heading: 예제 문제
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">8-퍼즐</span>
  - 상태: 여덟 개의 타일과 빈칸의 배치
  - 행동: 빈칸을 Left, Right, Up, Down으로 이동
  - 행동 비용: 이동 한 번에 1
  - 도달 가능한 상태는 $9!/2 = 181{,}440$개입니다.

- <span class="hl">진공청소기 세계</span>
  - 상태: 에이전트의 위치와 각 칸의 먼지 여부. $2 \times 2^2 = 8$개
  - 행동: Left, Right, Suck

- <span class="hl">실세계 문제</span>
  - 경로 찾기 (내비게이션, 항공권 검색)
  - 순회 문제 (외판원 문제)
  - VLSI 배치, 로봇 내비게이션, 조립 순서 결정

</div>
<div>

<div style="display: flex; gap: 1.2rem; justify-content: center; margin-top: 0.4rem;">
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">시작 상태</text>
</svg>
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">목표 상태</text>
</svg>
</div>

</div>
</div>

---
layout: prism
heading: "연습: 문제 정식화"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 4리터 물통과 3리터 물통, 그리고 수도꼭지가 있습니다. 물통에는 눈금이 없습니다.

- 물통을 가득 채우거나, 물통을 비우거나, 한 물통의 물을 다른 물통에 부을 수 있습니다. 붓는 동작은 첫 물통이 비거나 둘째 물통이 가득 찰 때까지 계속됩니다.

- 목표는 4리터 물통에 정확히 2리터를 담는 것입니다.

- (a) 이것을 탐색 문제로 정식화하세요: 상태, 초기 상태, 행동, 목표 판정, 행동 비용

- (b) 상태 공간에는 몇 개의 상태가 있나요?

- &#40;c&#41; 해를 하나 찾으세요.

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 문제 정식화"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 정식화의 한 예
  - 상태: 쌍 $(x, y)$. $x \in \{0,\ldots,4\}$는 4리터 물통의 물, $y \in \{0,\ldots,3\}$는 3리터 물통의 물
  - 초기 상태: $(0, 0)$
  - 행동: 각 물통 채우기, 각 물통 비우기, 한 물통에서 다른 물통으로 붓기 (여섯 가지)
  - 목표 판정: $x = 2$
  - 행동 비용: 행동 한 번에 1

- (b) 상태는 $5 \times 4 = 20$개입니다. 그중 일부는 $(0, 0)$에서 도달할 수 없습니다.

- &#40;c&#41; 행동 여섯 번으로 이루어진 해. 가능한 가장 짧은 해입니다.

$$(0,0) \rightarrow (4,0) \rightarrow (1,3) \rightarrow (1,0) \rightarrow (0,1) \rightarrow (4,1) \rightarrow (2,3)$$

<div class="sub-item">

물의 양은 실수이지만 실제로는 정수 값만 나타납니다. 정수 쌍을 상태로 고르는 것이 추상화 단계입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문제 해결 에이전트</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">탐색 알고리즘</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐색 트리와 최선 우선 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">성능 측정</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">비정보 탐색</span></p>
  </div>

</div>

---
layout: prism
heading: 탐색 알고리즘 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 탐색 알고리즘은 상태 공간 그래프 위에 <span class="hl">탐색 트리</span>를 만듭니다.
  - 루트는 초기 상태입니다. 트리의 각 <span class="hl">노드</span>는 상태에, 각 간선은 행동에 대응합니다.
  - 상태 공간은 세계를 기술합니다. 탐색 트리는 알고리즘이 시도한 경로들을 기술합니다.

- 노드는 네 가지를 저장합니다: <span class="hl">상태</span>, <span class="hl">부모</span> 노드, 그 노드를 만든 <span class="hl">행동</span>, 루트로부터의 <span class="hl">경로 비용</span> $g(n)$.
  - 목표 노드에서 루트까지 부모 포인터를 따라가면 해를 얻습니다.

- 노드를 <span class="hl">확장</span>한다는 것은 그 상태에서 가능한 모든 행동을 적용해서 결과마다 자식 노드를 생성하는 것입니다.

- <span class="hl">프런티어</span>(frontier)는 생성되었지만 아직 확장되지 않은 노드의 집합입니다. 노드가 생성된 적이 있는 상태의 집합을 <span class="hl">도달 집합</span>(reached)이라고 합니다.

- 프런티어는 상태 공간에서 도달한 부분과 도달하지 않은 부분을 가릅니다. 탐색 알고리즘은 <span class="hl">프런티어의 어느 노드를 다음에 확장하는가</span>에서만 서로 다릅니다.

---
layout: prism
heading: 탐색 알고리즘 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.822em;">

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">최선 우선 탐색</span>(best-first search): 평가 함수 $f(n)$의 값이 가장 작은 프런티어 노드를 확장합니다.

```python
def best_first_search(problem, f):
    node = Node(problem.initial)
    frontier = PriorityQueue(order_by=f)      # the node with the lowest f comes out first
    frontier.add(node)
    reached = {problem.initial: node}
    while frontier:
        node = frontier.pop()
        if problem.is_goal(node.state):
            return node                        # follow the parents to read the solution
        for child in expand(problem, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                frontier.add(child)
    return None                                # no solution
```

- <span class="hl">reached</span> 표 덕분에 같은 상태를 다시 탐색하지 않습니다. $f$를 바꾸면 다른 알고리즘이 되며, 오늘 배우는 알고리즘은 거의 모두 이 프로그램의 특수한 경우입니다.

</div>

---
layout: prism
heading: 탐색 알고리즘 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 탐색 알고리즘은 네 가지 기준으로 비교합니다.
  - <span class="hl">완결성</span>: 해가 있으면 항상 해를 찾고, 없으면 실패를 보고하는가?
  - <span class="hl">비용 최적성</span>: 경로 비용이 가장 낮은 해를 찾는가?
  - <span class="hl">시간 복잡도</span>: 얼마나 오래 걸리는가? 생성한 노드 수로 셉니다.
  - <span class="hl">공간 복잡도</span>: 메모리가 얼마나 필요한가? 저장한 노드 수로 셉니다.

- 상태 공간 그래프는 암묵적으로 주어지는 경우가 많고 무한할 수도 있으므로, 복잡도를 세 가지 수로 측정합니다.
  - $b$: <span class="hl">분기 계수</span>. 한 노드의 후속 노드 수의 최댓값
  - $d$: 가장 얕은 목표 노드의 <span class="hl">깊이</span>
  - $m$: 상태 공간에 있는 경로의 최대 길이

- 분기 계수가 $b$인 탐색 트리는 깊이 $k$에 $b^k$개의 노드를 가집니다. 노드 수는 깊이에 대해 <span class="hl">지수적</span>으로 늘어납니다.
  - 이 지수적 증가가 탐색의 핵심적인 어려움입니다. 오늘의 나머지 내용은 모두 이것과 싸우는 방법입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문제 해결 에이전트</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">탐색 알고리즘</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">비정보 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">너비 우선 탐색과 균일 비용 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">깊이 우선 탐색과 반복 심화</span></p>
  </div>

</div>

---
layout: prism
heading: 너비 우선 탐색
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.883em;">

- <span class="hl">비정보</span> 탐색 알고리즘은 어떤 상태가 목표에 얼마나 가까운지에 대해 아무것도 모릅니다.

- <span class="hl">너비 우선 탐색</span>(BFS)은 가장 얕은 노드를 먼저 확장합니다: $f(n) = \text{depth}(n)$.
  - 프런티어는 선입선출 큐입니다.
  - 깊이 $k$의 노드를 모두 확장한 뒤에 깊이 $k+1$의 노드를 확장합니다.

- 성질
  - 완결성: $b$가 유한하면 완결적입니다
  - 비용 최적성: 모든 행동의 비용이 같을 때만 성립합니다. 행동 수가 가장 적은 해를 찾습니다.
  - 시간과 공간: $1 + b + b^2 + \cdots + b^d = O(b^d)$

- 더 큰 문제는 메모리입니다. $b = 10$, 초당 백만 노드, 노드당 1 KB일 때:

<div style="margin: 0.4rem auto 0 auto; width: 70%; font-size: 0.82em;">

| 깊이 $d$ | 노드 수 | 시간 | 메모리 |
|---|---|---|---|
| 4 | 약 $10^4$ | 11밀리초 | 11 MB |
| 8 | 약 $10^8$ | 2분 | 110 GB |
| 12 | 약 $10^{12}$ | 13일 | 1,100 TB |

</div>

</div>

---
layout: prism
heading: 균일 비용 탐색
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 행동의 비용이 서로 다를 때는 경로 비용이 가장 낮은 노드를 확장합니다: $f(n) = g(n)$.
  - 이것이 <span class="hl">균일 비용 탐색</span>(UCS)입니다. 알고리즘 과목에서는 다익스트라 알고리즘이라고 부릅니다.
  - 프런티어는 $g$로 정렬한 우선순위 큐입니다.

- 물리적 그림: 탐색은 초기 상태에서 파동처럼 퍼져 나갑니다. 비용이 $g$보다 작은 상태를 모두 확장한 뒤에 비용이 $g$인 상태를 확장합니다.

- 목표 판정은 노드를 생성할 때가 아니라 <span class="hl">확장</span>할 때 해야 합니다.
  - 우리 예제에서 G는 처음에 C를 거쳐 비용 12로 생성됩니다. D를 거치는 비용 10의 더 싼 경로는 나중에 발견됩니다.

- 성질
  - 모든 행동 비용이 어떤 $\epsilon > 0$ 이상이면 완결적이고 비용 최적입니다
  - 시간과 공간: $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$. 여기서 $C^*$는 최적해의 비용입니다
  - 행동 비용이 모두 같으면 $O(b^{d+1})$이 되어 너비 우선 탐색과 비슷합니다.

---
layout: prism
heading: "연습: 손으로 하는 BFS와 UCS"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<svg viewBox="0 0 560 240" style="width: 40%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
</svg>

- 위 그래프에서 S에서 G로 가는 경로를 찾습니다. 동점이면 알파벳 순서가 빠른 노드를 먼저 확장합니다.

- (a) <span class="hl">너비 우선 탐색</span>이 노드를 확장하는 순서와, 찾은 경로 및 그 비용을 구하세요. 목표 판정은 노드를 확장할 때 합니다.

- (b) <span class="hl">균일 비용 탐색</span>이 노드를 확장하는 순서를 각 노드의 $g$ 값과 함께 구하고, 찾은 경로와 비용을 구하세요.

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 BFS와 UCS"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.918em;">

- (a) BFS는 깊이 순서로 확장합니다: S, 다음에 A, B, E, 다음에 C, D, 그리고 G.
  - G는 C를 거쳐 처음 도달하므로 경로는 S–A–C–G이고 <span class="hl">비용은 12</span>입니다. 간선 수(세 개)는 가장 적지만 가장 싼 경로는 아닙니다.

- (b) UCS는 $g$의 순서로 확장합니다.

<div style="margin: 0.4rem auto 0 auto; width: 88%; font-size: 0.8em;">

| 단계 | 확장 | 단계 후의 프런티어 (괄호 안은 $g$) |
|---|---|---|
| 1 | S (0) | A (2), E (3), B (5) |
| 2 | A (2) | E (3), B (4), C (6) |
| 3 | E (3) | B (4), C (6) |
| 4 | B (4) | C (6), D (8) |
| 5 | C (6) | D (7), G (12) |
| 6 | D (7) | G (10) |
| 7 | G (10) | 목표 도달 |

</div>

- 경로는 S–A–C–D–G이고 <span class="hl">비용은 10</span>으로 최적입니다. B, D, G가 각각 더 싼 항목으로 교체된 것에 주목하세요.

</div>

---
layout: prism
heading: 깊이 우선 탐색
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">깊이 우선 탐색</span>(DFS)은 가장 깊은 노드를 먼저 확장합니다: $f(n) = -\text{depth}(n)$.
  - 프런티어는 후입선출 스택입니다. 한 경로를 끝까지 따라간 뒤 되돌아옵니다.

- 성질
  - 비용 최적성: 성립하지 않습니다. 처음 찾은 해를 돌려줍니다.
  - 완결성: 유한한 상태 공간에서는 순환을 검사하면 완결적입니다. 무한한 상태 공간에서는 한 경로를 영원히 따라갈 수 있습니다.
  - 시간: $O(b^m)$. $O(b^d)$보다 훨씬 클 수 있습니다

- 그런데 왜 사용할까요? <span class="hl">메모리</span> 때문입니다.
  - 트리형 DFS는 현재 경로와 그 경로 위의 확장되지 않은 형제 노드만 저장합니다: $O(bm)$개.
  - $b = 10$이고 깊이가 12이면 $10^{12}$개가 아니라 약 120개입니다.

- <span class="hl">깊이 제한 탐색</span>: 깊이 $\ell$의 노드를 후속 노드가 없는 것처럼 취급합니다.
  - 영원히 실행되는 일은 없지만, 가장 얕은 해가 $\ell$보다 깊으면 실패합니다.
  - 좋은 제한 $\ell$은 보통 미리 알 수 없습니다.

---
layout: prism
heading: 반복 심화 탐색
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">반복 심화 탐색</span>(IDS): 해를 찾을 때까지 $\ell = 0, 1, 2, \ldots$로 깊이 제한 탐색을 실행합니다.

- 두 알고리즘의 장점을 결합합니다.
  - BFS처럼 완결적이고, 모든 행동의 비용이 같으면 비용 최적입니다.
  - DFS처럼 $O(bd)$의 메모리만 필요합니다.

- 트리의 위쪽 층을 여러 번 반복합니다. 낭비일까요? 생성하는 노드 수를 세어 봅시다.

$$N_{\text{IDS}} = d\,b + (d-1)\,b^2 + \cdots + 1 \cdot b^d, \qquad N_{\text{BFS}} = b + b^2 + \cdots + b^d$$

- $b = 10$, $d = 5$일 때 $N_{\text{IDS}} = 123{,}450$, $N_{\text{BFS}} = 111{,}110$입니다. 11%만 더 많습니다.
  - 트리의 노드 대부분은 맨 아래 층에 있고, 그 층은 한 번만 생성됩니다.

- 상태 공간이 메모리보다 크고 해의 깊이를 모를 때, 반복 심화가 가장 선호되는 비정보 탐색 방법입니다.

---
layout: prism
heading: 비정보 탐색 알고리즘의 비교
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0.6rem auto 0 auto; width: 100%; font-size: 0.86em;">

| 기준 | 너비 우선 | 균일 비용 | 깊이 우선 | 깊이 제한 | 반복 심화 |
|---|---|---|---|---|---|
| 완결적인가? | 예 | 예 | 아니오 | 아니오 | 예 |
| 비용 최적인가? | 비용이 같을 때만 | 예 | 아니오 | 아니오 | 비용이 같을 때만 |
| 시간 | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(b^m)$ | $O(b^\ell)$ | $O(b^d)$ |
| 공간 | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(bm)$ | $O(b\ell)$ | $O(bd)$ |

</div>

- 이 표는 분기 계수 $b$가 유한하고, 행동 비용이 $\epsilon > 0$ 이상이며, 깊이 우선 계열은 트리형 탐색이라고 가정합니다.

- 모든 알고리즘이 최악의 경우 지수 시간이 걸립니다. 알고리즘들은 메모리 사용량과 어떤 해를 돌려주는지에서 차이가 납니다.

- 더 잘하려면 <span class="hl">목표에 대한 정보</span>가 필요합니다. 이것이 B회차의 주제입니다.

---
layout: prism
heading: "Playground: 비정보 탐색"
---

<SearchPlayground lang="ko" mode="uninformed" />

---
layout: prism
heading: "실습: 최선 우선 탐색으로 만든 BFS와 UCS"
---

<PyRunner>

```python
import heapq
graph = {"S": {"A": 2, "B": 5, "E": 3}, "A": {"S": 2, "B": 2, "C": 4}, "B": {"S": 5, "A": 2, "D": 4},
         "C": {"A": 4, "D": 1, "G": 6}, "D": {"B": 4, "C": 1, "G": 3}, "E": {"S": 3}, "G": {"C": 6, "D": 3}}

def best_first(f, start="S", goal="G"):
    frontier = [(f(start, 0, 0), 0, start, 0, 0, [start])]    # (priority, tie, state, g, depth, path)
    reached = {start: frontier[0][0]}; expanded = []; tie = 0
    while frontier:
        p, _, s, g, d, path = heapq.heappop(frontier)
        if p > reached[s]: continue                           # a better entry was already expanded
        expanded.append(s)
        if s == goal: return path, g, expanded
        for s2, c in graph[s].items():
            p2 = f(s2, g + c, d + 1)
            if s2 not in reached or p2 < reached[s2]:
                reached[s2] = p2; tie += 1
                heapq.heappush(frontier, (p2, tie, s2, g + c, d + 1, path + [s2]))

for name, f in [("BFS", lambda s, g, d: d), ("UCS", lambda s, g, d: g)]:
    path, cost, expanded = best_first(f)
    print(f"{name}  path {'-'.join(path):10s} cost {cost:2d}   expanded {' '.join(expanded)}")
```

</PyRunner>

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

- <span class="hl">탐색 문제</span>는 상태, 초기 상태, 목표 상태, 행동, 전이 모형, 행동 비용으로 이루어집니다. 해는 초기 상태에서 목표 상태에 이르는 경로입니다.

- 탐색 알고리즘은 <span class="hl">탐색 트리</span>를 만듭니다. 확장할 노드의 <span class="hl">프런티어</span>와 <span class="hl">도달한</span> 상태의 표를 유지합니다.

- <span class="hl">최선 우선 탐색</span>은 $f(n)$이 가장 작은 노드를 확장합니다. $f$의 선택이 알고리즘을 정의합니다.

- 비정보 탐색 알고리즘
  - 너비 우선: $f$ = 깊이. 비용이 같으면 최적이지만 $O(b^d)$의 메모리가 필요합니다.
  - 균일 비용: $f = g$. 양의 비용이면 항상 최적입니다.
  - 깊이 우선: $O(bm)$의 메모리만 필요하지만 완결적이지도 최적이지도 않습니다.
  - 반복 심화: BFS의 완결성과 DFS의 메모리를 함께 가집니다.

- 모든 알고리즘이 최악의 경우 지수 시간이 걸립니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">2주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">정보 탐색 · A*의 성질 · 휴리스틱 함수</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정보 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐욕적 최선 우선 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">A* 탐색</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">A*의 성질</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">휴리스틱 함수</span></p>
  </div>

</div>

---
layout: prism
heading: 휴리스틱 함수와 정보 탐색
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">정보 탐색</span>은 목표가 어디에 있는지에 대한 문제 특화 지식을 사용합니다. 그 지식은 <span class="hl">휴리스틱 함수</span>의 형태로 주어집니다.

- $h(n)$ = 노드 $n$의 상태에서 목표 상태까지 가는 가장 싼 경로의 비용에 대한 <span class="hl">추정값</span>
  - 목표 상태에서는 $h = 0$입니다.
  - 경로 찾기에서는 목표까지의 직선 거리가 자연스러운 휴리스틱입니다.

<svg viewBox="0 0 560 240" style="width: 44%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <text x="28" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=8</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <text x="70" y="9" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=11</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <text x="205" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=6</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <text x="205" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=4</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <text x="365" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=3</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <text x="365" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=2</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
  <text x="539" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=0</text>
</svg>

- 예제 그래프에 휴리스틱 값을 붙였습니다. 예를 들어 $h(\text{B}) = 4$이고, B에서 G까지의 실제 최소 비용은 7입니다.

---
layout: prism
heading: 탐욕적 최선 우선 탐색
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">탐욕적 최선 우선 탐색</span>은 목표에 가장 가까워 보이는 노드를 확장합니다: $f(n) = h(n)$.

- 예제 그래프에서:
  - S를 확장합니다. 후속 노드는 A ($h = 6$), B ($h = 4$), E ($h = 11$)입니다.
  - 가장 작은 B를 확장합니다. 새 후속 노드는 D ($h = 2$)입니다.
  - D를 확장합니다. 새 후속 노드는 G ($h = 0$)입니다.
  - 경로는 S–B–D–G이고 <span class="hl">비용은 12</span>입니다. 노드를 네 개만 확장했습니다.

- 빠르지만 경로가 <span class="hl">최적이 아닙니다</span>. 최적 비용은 10입니다.
  - 이 알고리즘은 이미 지불한 비용을 무시합니다. B로 가는 첫 걸음에 5가 들지만 탐욕적 탐색은 이를 다시 고려하지 않습니다.

- 성질
  - 유한한 상태 공간에서는 (도달 표가 있으면) 완결적이고, 무한한 상태 공간에서는 완결적이지 않습니다
  - 비용 최적이 아닙니다
  - 최악의 경우 시간과 공간은 $O(|V|)$이지만, 휴리스틱이 좋으면 $O(bm)$에 가까운 경우가 많습니다

---
layout: prism
heading: A* 탐색 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">A* 탐색</span>은 지금까지 지불한 비용과 앞으로 들 것으로 추정되는 비용을 결합합니다.

$$f(n) = g(n) + h(n)$$

- $g(n)$은 초기 상태에서 $n$까지의 경로 비용이고, $h(n)$은 $n$에서 목표까지의 추정 비용입니다.
  - 따라서 $f(n)$은 <span class="hl">$n$을 지나는 가장 좋은 해의 추정 비용</span>입니다.

- 두 극단적인 경우를 보면 A*가 무엇 사이를 잇는지 알 수 있습니다.
  - $h = 0$이면 $f = g$: 균일 비용 탐색. 최적이지만 정보를 사용하지 않습니다.
  - $g$를 무시하면 $f = h$: 탐욕적 탐색. 정보를 사용하지만 지불한 비용을 잊습니다.

- 균일 비용 탐색과 마찬가지로 목표 판정은 노드를 확장할 때 하고, 한 상태에 더 싼 경로로 다시 도달할 수 있습니다.

- 모든 행동 비용이 $\epsilon > 0$ 이상이고 상태 공간이 유한하거나 해가 존재하면 A*는 완결적입니다.

---
layout: prism
heading: A* 탐색 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1fr 1.25fr; column-gap: 1.2rem; align-items: center;">
<div>

<svg viewBox="0 0 560 240" style="width: 100%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <text x="28" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=8</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <text x="70" y="9" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=11</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <text x="205" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=6</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <text x="205" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=4</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <text x="365" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=3</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <text x="365" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=2</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
  <text x="539" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=0</text>
</svg>

</div>
<div style="font-size: 0.8em;">

| 단계 | 확장 ($g$, $f$) | 단계 후의 프런티어 ($f = g + h$) |
|---|---|---|
| 1 | S (0, 8) | A (8), B (9), E (14) |
| 2 | A (2, 8) | B (8), C (9), E (14) |
| 3 | B (4, 8) | C (9), D (10), E (14) |
| 4 | C (6, 9) | D (9), G (12), E (14) |
| 5 | D (7, 9) | G (10), E (14) |
| 6 | G (10, 10) | 목표 도달 |

</div>
</div>

- 경로는 S–A–C–D–G이고 <span class="hl">비용은 10</span>으로 최적입니다.

- 균일 비용 탐색은 E도 확장했습니다 (일곱 노드). A*는 $f(\text{E}) = 14$가 해의 비용 10보다 크므로 E를 확장하지 않습니다 (여섯 노드).

- 2단계에서 B가 $f = 9$에서 $f = 8$로, 4단계에서 D가 $f = 10$에서 $f = 9$로 교체되었습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정보 탐색</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A*의 성질</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">허용성과 일관성</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">최적성과 탐색 등고선</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">휴리스틱 함수</span></p>
  </div>

</div>

---
layout: prism
heading: 허용성과 일관성
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- $h^*(n)$을 $n$에서 목표까지 가는 가장 싼 경로의 실제 비용이라고 합시다.

- 휴리스틱이 절대 과대평가하지 않으면 <span class="hl">허용적</span>(admissible)이라고 합니다: 모든 $n$에 대해 $h(n) \le h^*(n)$.
  - 허용적 휴리스틱은 낙관적입니다. 어떤 도로도 직선보다 짧을 수 없으므로 직선 거리는 허용적입니다.

- 모든 노드 $n$과 행동 $a$로 생성된 모든 후속 노드 $n'$에 대해 다음이 성립하면 휴리스틱이 <span class="hl">일관적</span>(consistent)이라고 합니다.

$$h(n) \le c(n, a, n') + h(n')$$

- 이것은 <span class="hl">삼각 부등식</span>입니다. $n$에서의 추정값은 한 걸음의 비용에 $n'$에서의 추정값을 더한 것을 넘을 수 없습니다.

- 일관성이 더 강한 조건입니다. 일관적인 휴리스틱은 모두 허용적입니다. (증명: 목표까지의 걸음 수에 대한 귀납법)

- 휴리스틱이 일관적이면 경로를 따라 $f$가 감소하지 않고, A*가 어떤 상태를 처음 확장할 때 이미 그 상태까지의 가장 싼 경로를 찾은 것입니다.

---
layout: prism
heading: A*가 비용 최적인 이유
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.889em;">

<div class="theorem-box" style="margin: 0.2rem auto 0.8rem auto;">
<div class="theorem-box-title">정리</div>
<div class="theorem-box-body">

$h$가 허용적이면 A*는 경로 비용이 가장 낮은 해를 돌려준다.

</div>
</div>

- 귀류법으로 증명합니다. $C^*$를 최적해의 비용이라 하고, A*가 비용 $C > C^*$인 경로를 돌려주었다고 가정합니다.

- 그러면 최적 경로 위의 어떤 노드 $n$은 확장되지 않았습니다. 그렇지 않다면 A*는 최적 경로를 돌려주었을 것입니다.

- 시작에서 $n$까지의 최적 경로 비용을 $g^*(n)$이라 하면, 이 노드에 대해

$$f(n) = g^*(n) + h(n) \le g^*(n) + h^*(n) = C^*$$

- 부등식에는 허용성을 사용했습니다. 따라서 $f(n) \le C^* < C$입니다.

- 그런데 A*는 $f$의 순서로 노드를 확장하고, $f = C$인 목표 노드를 돌려주었습니다. 그 전에 $n$을 확장했어야 합니다. 이것은 모순입니다.

</div>

---
layout: prism
heading: 탐색 등고선
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.955em;">

- $f$를 상태 공간 위의 높이라고 생각합시다. A*는 지형에 물이 차오르듯이 $f$가 커지는 순서로 상태를 확장합니다.

- 휴리스틱이 일관적이고 최적 비용이 $C^*$일 때:
  - A*는 $f(n) < C^*$인 노드를 모두 확장하고,
  - $f(n) > C^*$인 노드는 하나도 확장하지 않습니다.

- 균일 비용 탐색($h = 0$)의 등고선은 시작점을 중심으로 한 원 모양입니다. 모든 방향으로 퍼집니다.
  - 좋은 휴리스틱은 등고선을 목표 쪽으로 늘여서, 등고선 $f = C^*$ 안에 들어가는 상태가 줄어듭니다.
  - $h$가 $h^*$에 가까울수록 최적 경로 주위의 띠가 좁아집니다.

- A*는 <span class="hl">최적으로 효율적</span>입니다. 시작점에서 경로를 확장하고 같은 휴리스틱을 쓰는 다른 어떤 알고리즘도 $f < C^*$인 노드를 더 적게 확장하면서 최적성을 보장할 수 없습니다.

- <span class="hl">가중 A*</span>: $f(n) = g(n) + W \cdot h(n)$, $W > 1$.
  - 덜 탐색하지만 해의 비용이 $W \cdot C^*$까지 커질 수 있습니다. 최적성을 속도와 맞바꿉니다.
  - $W = 0$은 균일 비용 탐색, $W = 1$은 A*이고, $W \to \infty$이면 탐욕적 탐색에 가까워집니다.

</div>

---
layout: prism
heading: "Playground: 정보 탐색"
---

<SearchPlayground lang="ko" mode="informed" />

---
layout: prism
heading: "연습: 허용적이지 않은 휴리스틱"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<svg viewBox="0 0 560 240" style="width: 40%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M70 125 L205 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="78" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M70 125 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="130" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">5</text>
  <path d="M70 125 L70 35" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="58" y="84" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <path d="M205 50 L205 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="193" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">2</text>
  <path d="M205 50 L365 50" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="42" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M205 195 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="285" y="211" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">4</text>
  <path d="M365 50 L365 195" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="377" y="126" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">1</text>
  <path d="M365 50 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="80" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">6</text>
  <path d="M365 195 L495 125" style="stroke: #9aa0a6; stroke-width: 2; fill: none;"/>
  <text x="440" y="176" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">3</text>
  <circle cx="70" cy="125" r="19" style="fill: #5c60a8;"/>
  <text x="70" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">S</text>
  <text x="28" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=8</text>
  <circle cx="70" cy="35" r="19" style="fill: #4a6fa5;"/>
  <text x="70" y="41" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">E</text>
  <text x="70" y="9" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=11</text>
  <circle cx="205" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">A</text>
  <text x="205" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=6</text>
  <circle cx="205" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="205" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">B</text>
  <text x="205" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=4</text>
  <circle cx="365" cy="50" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="56" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">C</text>
  <text x="365" y="24" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=3</text>
  <circle cx="365" cy="195" r="19" style="fill: #4a6fa5;"/>
  <text x="365" y="201" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">D</text>
  <text x="365" y="233" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=2</text>
  <circle cx="495" cy="125" r="19" style="fill: #4ba08f;"/>
  <text x="495" y="131" text-anchor="middle" style="font-size: 17px; font-weight: 700; fill: #ffffff;">G</text>
  <text x="539" y="130" text-anchor="middle" style="font-size: 13px; fill: currentColor;">h=0</text>
</svg>

- 위 그래프에서 C의 휴리스틱 값을 $h(\text{C}) = 7$로 바꿉니다. 다른 값은 그대로입니다.

- (a) 새 휴리스틱은 허용적인가요? C에서 G까지의 실제 최소 비용 $h^*(\text{C})$를 구해서 답하세요.

- (b) 새 휴리스틱으로 A*를 실행하세요. 확장 순서, 찾은 경로, 그 비용을 구하세요.

- &#40;c&#41; 결과가 최적인가요? 최적성 증명의 어느 단계가 깨졌나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 허용적이지 않은 휴리스틱"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.958em;">

- (a) $h^*(\text{C}) = \min(6,\ 1 + 3) = 4$입니다. $h(\text{C}) = 7 > 4$이므로 과대평가합니다. <span class="hl">허용적이지 않습니다</span>.

- (b) $h(\text{C}) = 7$일 때의 A*:

<div style="margin: 0.4rem auto 0 auto; width: 84%; font-size: 0.8em;">

| 단계 | 확장 ($g$, $f$) | 단계 후의 프런티어 ($f$) |
|---|---|---|
| 1 | S (0, 8) | A (8), B (9), E (14) |
| 2 | A (2, 8) | B (8), C (13), E (14) |
| 3 | B (4, 8) | D (10), C (13), E (14) |
| 4 | D (8, 10) | G (11), C (13), E (14) |
| 5 | G (11, 11) | 목표 도달 |

</div>

- 경로는 S–A–B–D–G이고 <span class="hl">비용은 11</span>입니다.

- &#40;c&#41; 최적이 아닙니다. 최적 비용은 10입니다. 노드 C는 최적 경로 위에 있지만 $f(\text{C}) = 6 + 7 = 13 > C^* = 10$입니다. 증명의 $f(n) \le C^*$ 단계에는 $h(n) \le h^*(n)$이 필요한데, C에서 이것이 깨집니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정보 탐색</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">A*의 성질</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">휴리스틱 함수</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">8-퍼즐의 휴리스틱</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">완화된 문제에서 얻는 휴리스틱</span></p>
  </div>

</div>

---
layout: prism
heading: 8-퍼즐의 휴리스틱
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.942em;">

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 8-퍼즐의 두 가지 허용적 휴리스틱
  - $h_1$ = <span class="hl">제자리에 있지 않은 타일의 수</span>
  - $h_2$ = 각 타일에서 목표 위치까지의 <span class="hl">맨해튼 거리</span>의 합

- 오른쪽 시작 상태에서
  - $h_1 = 5$ (타일 8, 1, 2, 6, 5)
  - $h_2 = 3 + 1 + 2 + 2 + 2 = 10$
  - 실제 최적해의 길이는 14입니다.

- 두 휴리스틱 모두 허용적입니다. 제자리에 없는 타일은 적어도 한 번 움직여야 하고, 한 번의 이동은 타일 하나를 한 칸만 옮기기 때문입니다.

- 모든 상태에서 $h_2 \ge h_1$입니다. 이때 $h_2$가 $h_1$을 <span class="hl">지배</span>(dominate)한다고 합니다.
  - 지배하는 휴리스틱을 쓰면 A*가 확장하는 노드가 더 많아지지 않습니다.

</div>
<div>

<div style="display: flex; gap: 1.2rem; justify-content: center; margin-top: 0.4rem;">
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">시작 상태</text>
</svg>
<svg viewBox="0 0 100 118" style="width: 7.2rem;">
  <rect x="5" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="35" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="65" y="5" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="25" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="5" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="35" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="65" y="35" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="79" y="55" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="5" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="19" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="35" y="65" width="28" height="28" rx="4" style="fill: #5c60a8;"/>
  <text x="49" y="85" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="65" y="65" width="28" height="28" rx="4" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5; stroke-dasharray: 3 3;"/>
  <text x="50" y="112" text-anchor="middle" style="font-size: 11px; fill: currentColor;">목표 상태</text>
</svg>
</div>

</div>
</div>

</div>

---
layout: prism
heading: 완화된 문제에서 얻는 휴리스틱
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 좋은 휴리스틱은 어디서 올까요? 행동에 대한 제한을 줄인 문제를 <span class="hl">완화된 문제</span>(relaxed problem)라고 합니다.

- 8-퍼즐의 규칙: X가 Y와 인접하고 <span class="hl">동시에</span> Y가 빈칸이면 타일을 칸 X에서 칸 Y로 옮길 수 있다.
  - "Y가 빈칸"을 제거: 타일을 인접한 아무 칸으로나 옮길 수 있습니다. 이 완화된 문제의 최적 비용이 맨해튼 거리 $h_2$입니다.
  - 두 조건을 모두 제거: 타일을 아무 칸으로나 옮길 수 있습니다. 최적 비용은 제자리에 없는 타일의 수 $h_1$입니다.

- 문제를 완화하면 상태 공간 그래프에 간선이 추가됩니다. 원래 문제의 해는 여전히 해이므로 완화된 문제의 최적 비용은 더 낮아질 수만 있습니다.
  - 따라서 <span class="hl">완화된 문제의 최적 비용은 허용적 휴리스틱</span>입니다. 일관적이기도 합니다.

- 허용적 휴리스틱이 여러 개 있고 어느 것도 지배하지 않으면 $h(n) = \max\{h_1(n), \ldots, h_k(n)\}$을 사용합니다. 이것은 허용적이고 각각을 지배합니다.

- 그 밖의 출처: <span class="hl">패턴 데이터베이스</span>는 부분 문제의 정확한 해 비용을 저장하고, 풀이된 예제로부터 휴리스틱을 <span class="hl">학습</span>할 수도 있습니다.

---
layout: prism
heading: "실습: 8-퍼즐에서의 A*"
---

<PyRunner>

```python
import heapq
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
def h1(s): return sum(1 for i, t in enumerate(s) if t and t != GOAL[i])          # misplaced tiles
def h2(s): return sum(abs(i // 3 - (t - 1) // 3) + abs(i % 3 - (t - 1) % 3)      # Manhattan distance
                      for i, t in enumerate(s) if t)
def neighbors(s):
    i = s.index(0); r, c = divmod(i, 3)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            j = (r + dr) * 3 + c + dc; t = list(s); t[i], t[j] = t[j], t[i]; yield tuple(t)
def astar(start, h):
    frontier = [(h(start), 0, start)]; g = {start: 0}; expanded = 0
    while frontier:
        f, cost, s = heapq.heappop(frontier)
        if cost > g[s]: continue
        if s == GOAL: return cost, expanded
        expanded += 1
        for s2 in neighbors(s):
            if s2 not in g or cost + 1 < g[s2]:
                g[s2] = cost + 1; heapq.heappush(frontier, (cost + 1 + h(s2), cost + 1, s2))
start = (8, 1, 3, 4, 0, 2, 7, 6, 5)
print("h1 =", h1(start), " h2 =", h2(start))
for name, h in [("h = 0 (uniform-cost)", lambda s: 0), ("h1 (misplaced tiles)", h1), ("h2 (Manhattan)", h2)]:
    cost, expanded = astar(start, h)
    print(f"{name:22s} solution length {cost:2d}   nodes expanded {expanded:6d}")
```

</PyRunner>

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

- <span class="hl">휴리스틱</span> $h(n)$은 $n$에서 목표까지의 비용을 추정합니다. 정보 탐색은 이를 이용해 어느 노드를 확장할지 정합니다.

- <span class="hl">탐욕적 최선 우선 탐색</span>: $f = h$. 빠르지만 최적이 아닙니다.

- <span class="hl">A* 탐색</span>: $f = g + h$. 완결적이고, $h$가 허용적이면 비용 최적입니다.
  - 일관적인 휴리스틱은 삼각 부등식을 만족하고, 이때 경로를 따라 $f$가 감소하지 않습니다.
  - 휴리스틱이 좋을수록 확장하는 노드가 줄어듭니다. 실습에서 $h = 0$, $h_1$, $h_2$에 대해 4157, 301, 76개였습니다.

- 허용적 휴리스틱은 <span class="hl">완화된 문제</span>에서 유도할 수 있습니다.

- <span class="hl">다음 주 (W03)</span>: 국소 탐색과 게임
  - A회차: 언덕 오르기, 모의 담금질, 유전 알고리즘
  - B회차: 미니맥스와 알파–베타 가지치기
  - 읽을거리: 교과서 4.1절과 5.1–5.3절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
