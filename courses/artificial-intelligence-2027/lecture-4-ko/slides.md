---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 4 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-4/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">4주차: 게임 탐색과 제약 충족</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span class="text-gray-900 dark:text-gray-100">게임 탐색과 제약 충족</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">몬테카를로 트리 탐색</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">선택 정책</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">확률 게임</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제약 충족 문제</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">CSP의 정식화</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제약 전파</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">몬테카를로 트리 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">평가 함수 대신 플레이아웃</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">선택, 확장, 시뮬레이션, 결과 역전파</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선택 정책</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 게임</span></p>
  </div>

</div>

---
layout: prism
heading: 알파–베타 탐색을 넘어서
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 지난주: 차단과 휴리스틱 평가 함수를 쓰는 알파–베타 탐색. 체스 프로그램은 이 방법으로 사람보다 강해졌습니다.

- 바둑에서는 이 접근이 두 가지 이유로 통하지 않습니다.
  - <span class="hl">분기 계수</span>가 361에서 시작합니다. 알파–베타 탐색은 4~5플라이가 한계입니다.
  - 좋은 <span class="hl">평가 함수</span>를 만들기 어렵습니다. 국면의 가치는 기물을 세는 것이 아니라 미묘한 모양에 달려 있습니다.

- 다른 아이디어: 국면을 특징으로 평가하지 않습니다. 그 국면에서 끝까지 <span class="hl">여러 판을 두어 보고</span> 결과를 평균해서 가치를 추정합니다.

- 이것이 <span class="hl">몬테카를로 트리 탐색</span>(MCTS)입니다. "몬테카를로"는 추정값이 무작위 표본에서 나온다는 뜻입니다.

- MCTS는 2016년 프로 기사 이세돌을 이긴 AlphaGo의 탐색 방법입니다.

---
layout: prism
heading: 몬테카를로 트리 탐색 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">플레이아웃</span>(playout, 시뮬레이션)은 주어진 국면에서 종료 상태까지 게임을 두는 것입니다. 수는 빠른 <span class="hl">플레이아웃 정책</span>으로 고르며, 가장 단순하게는 무작위로 고릅니다.

- 국면의 가치는 플레이아웃 결과의 평균으로 추정합니다.
  - 승을 1, 패를 0으로 두면 가치는 <span class="hl">승률</span>, 즉 승 / 플레이아웃 수입니다.

- <span class="hl">순수 몬테카를로 탐색</span>: 둘 수 있는 수마다 $N$번의 플레이아웃을 실행하고 승률이 가장 높은 수를 고릅니다.
  - 어떤 게임에서는 통하지만, 분명히 나쁜 수에도 플레이아웃을 낭비합니다.

- 더 잘하려면 두 가지가 필요합니다.
  - 유망한 수에 더 많은 플레이아웃을 쓰는 <span class="hl">선택 정책</span>
  - 그 수들을 따라 더 깊이 자라는 탐색 <span class="hl">트리</span>. 그래야 루트 근처의 통계가 더 정확해집니다

- 트리는 노드마다 두 수를 저장합니다. 그 노드를 지난 플레이아웃의 수와 그중 이긴 횟수입니다.

---
layout: prism
heading: 몬테카를로 트리 탐색 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- MCTS는 시간이 허락하는 동안 다음 네 단계를 반복합니다. 그림의 숫자는 승 / 플레이아웃 수이고, 화살표는 한 번의 반복 뒤의 값입니다.

<svg viewBox="0 0 780 270" style="width: 76%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M200 26 L90 84" style="stroke: #c2410c; stroke-width: 3; fill: none;"/>
  <path d="M200 26 L200 84" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <path d="M200 26 L310 84" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <path d="M90 84 L50 142" style="stroke: #c2410c; stroke-width: 3; fill: none;"/>
  <path d="M90 84 L135 142" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <path d="M50 142 L50 200" style="stroke: #c2410c; stroke-width: 3; fill: none;"/>
  <path d="M50 214 q-12 10 0 18 q12 8 0 18" style="stroke: #5c60a8; stroke-width: 2; stroke-dasharray: 4 3; fill: none;"/>
  <rect x="34" y="250" width="32" height="18" rx="4" style="fill: #4ba08f;"/>
  <text x="50" y="263" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #ffffff;">승</text>
  <rect x="163.0" y="14" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="200" y="30.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">11/20 → 12/21</text>
  <rect x="53.0" y="72" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="90" y="88.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">7/10 → 8/11</text>
  <rect x="178.0" y="72" width="44" height="24" rx="6" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.2;"/>
  <text x="200" y="88.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">3/6</text>
  <rect x="288.0" y="72" width="44" height="24" rx="6" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.2;"/>
  <text x="310" y="88.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">1/4</text>
  <rect x="13.0" y="130" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="50" y="146.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">4/5 → 5/6</text>
  <rect x="113.0" y="130" width="44" height="24" rx="6" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.2;"/>
  <text x="135" y="146.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">3/5</text>
  <rect x="13.0" y="188" width="74" height="24" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 2;"/>
  <text x="50" y="204.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">새 노드 → 1/1</text>
  <text x="372" y="40" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">1. 선택</text>
  <text x="372" y="58" style="font-size: 11.5px; fill: currentColor;">UCB1 값이 가장 큰 자식을 따라 트리의 잎까지 내려감</text>
  <text x="372" y="94" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">2. 확장</text>
  <text x="372" y="112" style="font-size: 11.5px; fill: currentColor;">그 잎에 새 자식 하나를 추가</text>
  <text x="372" y="148" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">3. 시뮬레이션</text>
  <text x="372" y="166" style="font-size: 11.5px; fill: currentColor;">새 노드에서 게임 끝까지 플레이아웃</text>
  <text x="372" y="202" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">4. 결과 역전파</text>
  <text x="372" y="220" style="font-size: 11.5px; fill: currentColor;">루트까지의 경로에서 승 / 플레이아웃 수를 갱신</text>
</svg>

- 반복이 끝나면 루트에서 <span class="hl">플레이아웃 수가 가장 많은</span> 수를 둡니다. 승률이 가장 높은 수보다 통계적으로 더 믿을 수 있습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">몬테카를로 트리 탐색</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">선택 정책</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐험과 활용</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">UCB1 공식</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 게임</span></p>
  </div>

</div>

---
layout: prism
heading: "UCB1: 탐험과 활용"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 선택 단계에서는 어느 자식을 따라갈지 정해야 합니다. 두 목표가 충돌합니다.
  - <span class="hl">활용</span>(exploitation): 지금까지 승률이 가장 좋은 자식을 따라가서 그 추정값을 더 정확하게 만듭니다.
  - <span class="hl">탐험</span>(exploration): 플레이아웃이 적은 자식을 시도합니다. 그 승률은 아직 믿을 수 없기 때문입니다.

- <span class="hl">UCB1</span> 공식(upper confidence bound)이 둘을 결합합니다. 노드 $n$에 대해:

$$\text{UCB1}(n) = \frac{U(n)}{N(n)} + C \sqrt{\frac{\ln N(\text{Parent}(n))}{N(n)}}$$

- $U(n)$은 $n$을 지난 플레이아웃 중 이긴 횟수, $N(n)$은 플레이아웃의 수입니다.
  - 첫 항은 승률입니다: 활용.
  - 둘째 항은 $n$의 플레이아웃이 부모에 비해 적을 때 큽니다: 탐험. $n$을 시도할 때마다 줄어듭니다.

- $C$가 둘 사이의 균형을 정합니다. 이론적으로는 $C = \sqrt{2}$이고, 실제로는 게임마다 조정합니다.

- UCB1을 선택 정책으로 쓰는 MCTS를 <span class="hl">UCT</span>라고 합니다. 플레이아웃이 충분하면 미니맥스의 결정으로 수렴합니다.

---
layout: prism
heading: "연습: 손으로 하는 UCB1"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- MCTS 트리의 루트에서 플레이아웃을 20번 했습니다. 세 자식의 통계(승 / 플레이아웃 수)는 다음과 같습니다.

<div style="margin: 0.5rem auto 0 auto; width: 56%; font-size: 0.9em;">

| 자식 | A | B | C |
|---|---|---|---|
| 승 / 플레이아웃 수 | 9 / 12 | 3 / 5 | 1 / 3 |

</div>

- $C = \sqrt{2} \approx 1.414$, $\ln 20 \approx 3.0$을 사용하세요.

- (a) 각 자식의 UCB1 값을 계산하세요. 다음 플레이아웃에서 어느 자식이 선택되나요?

- (b) 그 플레이아웃이 패배였다고 합시다. 선택된 자식의 플레이아웃이 하나 늘고 루트는 21번이 됩니다 ($\ln 21 \approx 3.04$). 그다음에는 어느 자식이 선택되나요?

- &#40;c&#41; 지금 탐색을 멈춘다면 어느 수를 두나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 UCB1"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) $N(\text{Parent}) = 20$일 때:

<div style="margin: 0.4rem auto 0 auto; width: 84%; font-size: 0.85em;">

| 자식 | 승률 | 탐험 항 $1.414\sqrt{\ln 20 / N}$ | UCB1 |
|---|---|---|---|
| A | $9/12 = 0.75$ | $1.414\sqrt{3.0/12} = 0.71$ | 1.46 |
| B | $3/5 = 0.60$ | $1.414\sqrt{3.0/5} = 1.09$ | 1.69 |
| C | $1/3 = 0.33$ | $1.414\sqrt{3.0/3} = 1.41$ | <span class="hl">1.75</span> |

</div>

- <span class="hl">C</span>가 선택됩니다. 승률은 가장 나쁘지만, 플레이아웃이 3번뿐이어서 그 추정값을 믿을 수 없기 때문입니다.

- (b) C는 이제 1 / 4입니다. 승률 0.25, 탐험 항 $1.414\sqrt{3.04/4} = 1.23$, UCB1 = 1.48. A와 B의 값은 거의 변하지 않으므로(1.46과 1.70) 다음에는 <span class="hl">B</span>가 선택됩니다.

- &#40;c&#41; 플레이아웃이 가장 많은(12번) <span class="hl">A</span>를 둡니다. 탐험은 다음에 어디를 볼지를 정할 뿐, 어느 수를 둘지를 정하지 않습니다.

---
layout: prism
heading: "Playground: UCB1에 의한 선택"
---

<UcbPlayground lang="ko" />

---
layout: prism
heading: 몬테카를로 트리 탐색 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 장점
  - <span class="hl">평가 함수가 필요 없습니다</span>. 게임의 규칙만 있으면 플레이아웃을 실행할 수 있습니다.
  - 트리가 유망한 수를 따라서만 자라므로 큰 분기 계수에도 대처합니다.
  - <span class="hl">애니타임</span>(anytime) 알고리즘입니다. 언제든 멈추고 그때까지 찾은 가장 좋은 수를 돌려줄 수 있습니다.
  - 플레이아웃 한 번의 시간은 게임 길이에 비례할 뿐, 지수적이지 않습니다.

- 단점
  - 탐색이 무작위여서 어떤 수순을 시도하지 않을 수 있으므로, 결정적인 한 수를 놓칠 수 있습니다.
  - 분명히 이긴 국면에서도 평가 함수라면 한눈에 볼 것을 확인하느라 많은 플레이아웃이 필요합니다.

- 플레이아웃 정책이 중요합니다. 무작위 수는 빠르지만, 그럴듯한 수(체스의 잡는 수, 바둑의 좋은 모양)를 선호하는 플레이아웃이 훨씬 좋은 추정값을 줍니다.

- <span class="hl">AlphaGo</span>와 <span class="hl">AlphaZero</span>는 두 아이디어를 결합합니다. 신경망 하나가 선택 단계에서 수를 제안하고, 다른 신경망이 국면의 가치를 추정해서 플레이아웃을 줄이거나 대체합니다 (W12–W13).

---
layout: prism
heading: "실습: 님 게임을 푸는 MCTS"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
import math, random
rnd = random.Random(0)
# Nim: a pile of stones, a move takes 1, 2 or 3 stones, and the player who takes the last stone wins.
class Node:
    def __init__(self, pile, parent=None, move=None):
        self.pile, self.parent, self.move = pile, parent, move
        self.children, self.wins, self.visits = [], 0, 0
        self.untried = [m for m in (1, 2, 3) if m <= pile]
def ucb1(n, C=1.4):
    return n.wins / n.visits + C * math.sqrt(math.log(n.parent.visits) / n.visits)
def mcts(pile, playouts):
    root = Node(pile)
    for _ in range(playouts):
        node = root
        while not node.untried and node.children:             # 1. selection
            node = max(node.children, key=ucb1)
        if node.untried:                                      # 2. expansion
            m = node.untried.pop(); child = Node(node.pile - m, node, m)
            node.children.append(child); node = child
        p, turn = node.pile, 0                                # 3. simulation with random moves
        while p > 0:
            p -= rnd.randint(1, min(3, p)); turn += 1
        win = turn % 2 == 0                                   # did the player who moved into `node` win?
        while node:                                           # 4. back-propagation
            node.visits += 1; node.wins += win
            win = not win; node = node.parent
    return root
root = mcts(10, 3000)
for c in sorted(root.children, key=lambda c: c.move):
    print(f"take {c.move}: playouts {c.visits:5d}   win rate {c.wins / c.visits:.2f}")
print("chosen move: take", max(root.children, key=lambda c: c.visits).move)
```

</PyRunner>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">몬테카를로 트리 탐색</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선택 정책</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">확률 게임</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">우연 노드와 기대 미니맥스</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">우연이 있는 게임의 평가</span></p>
  </div>

</div>

---
layout: prism
heading: 확률 게임 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 백개먼처럼 주사위를 쓰는 <span class="hl">확률 게임</span>에서는 상대의 수 전에 무엇이 나올지 모릅니다. 게임 트리에 <span class="hl">우연 노드</span>(chance node)를 넣습니다.

<svg viewBox="0 0 560 240" style="width: 46%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L140 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L420 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L70 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="89.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M70 150 L40 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M70 150 L100 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L210 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="191.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M210 150 L180 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M210 150 L240 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L350 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="369.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M350 150 L320 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M350 150 L380 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L490 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="471.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.5</text>
  <path d="M490 150 L460 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M490 150 L520 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">4</text>
  <circle cx="140" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="140" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">3</text>
  <text x="106" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a1</text>
  <circle cx="420" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="420" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">4</text>
  <text x="454" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a2</text>
  <path d="M70 167 L88 138 L52 138 Z" style="fill: #c2410c;"/>
  <text x="70" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">4</text>
  <path d="M210 167 L228 138 L192 138 Z" style="fill: #c2410c;"/>
  <text x="210" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M350 167 L368 138 L332 138 Z" style="fill: #c2410c;"/>
  <text x="350" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">1</text>
  <path d="M490 167 L508 138 L472 138 Z" style="fill: #c2410c;"/>
  <text x="490" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="27" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="40" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="87" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="100" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="167" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="180" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="227" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="240" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="307" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="320" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">10</text>
  <rect x="367" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="380" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="447" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="460" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="507" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="520" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">9</text>
  <text x="2" y="30" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="90" style="font-size: 11px; font-weight: 700; fill: #b08900;">CHANCE</text>
  <text x="2" y="154" style="font-size: 11px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- 우연 노드의 값은 자식 값의 <span class="hl">기댓값</span>입니다. 그림에서 두 결과의 확률은 각각 0.5입니다.
  - $a_1$: $0.5 \times 4 + 0.5 \times 2 = 3$, $\quad a_2$: $0.5 \times 1 + 0.5 \times 7 = 4$. MAX는 $a_2$를 고릅니다.

- 이렇게 MAX, MIN, 우연 노드의 값을 계산하는 것이 <span class="hl">기대 미니맥스</span>(expectiminimax)입니다. 우연 노드에서는 $\sum_r P(r)\,\text{값}(\text{RESULT}(s, r))$를 취합니다.

</div>

---
layout: prism
heading: 확률 게임 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.968em;">

- 비용: 주사위의 서로 다른 결과가 $n$가지이면 기대 미니맥스의 시간은 $O(b^m n^m)$입니다.
  - 백개먼에서는 주사위 두 개의 서로 다른 결과가 $n = 21$가지이고 $b \approx 20$입니다. 3플라이만 해도 $20^3 \times 21^3 \approx 7 \times 10^7$개의 노드입니다.
  - 멀리 내다보는 것도 덜 유용합니다. 특정한 주사위 열이 나올 확률이 매우 작아지기 때문입니다.

- <span class="hl">평가 함수</span>는 결정론적 게임에서보다 더 주의해야 합니다.
  - 미니맥스에서는 잎 값의 순서만 중요합니다. 우연 노드가 있으면 값을 평균하므로 <span class="hl">크기</span>가 중요합니다.
  - 예: 수 $a_1$은 확률 0.9와 0.1로 값 2와 3에 이르고, 수 $a_2$는 값 1과 4에 이릅니다.

<div style="margin: 0.4rem auto 0 auto; width: 80%; font-size: 0.85em;">

| 잎의 값 | $a_1$의 기댓값 | $a_2$의 기댓값 | 최선의 수 |
|---|---|---|---|
| 1, 2, 3, 4 | $0.9 \times 2 + 0.1 \times 3 = 2.1$ | $0.9 \times 1 + 0.1 \times 4 = 1.3$ | $a_1$ |
| 1, 10, 20, 300 (순서는 같음) | $0.9 \times 10 + 0.1 \times 20 = 11$ | $0.9 \times 1 + 0.1 \times 300 = 30.9$ | $a_2$ |

</div>

- 평가 함수는 이길 확률(또는 기대 효용)의 양의 선형 변환이어야 합니다.

- 몬테카를로 트리 탐색은 주사위를 자연스럽게 다룹니다. 플레이아웃에 무작위 주사위 결과를 포함하면 됩니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 기대 미니맥스"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.967em;">

<svg viewBox="0 0 560 240" style="width: 44%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L140 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L420 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L70 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="89.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M70 150 L40 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M70 150 L100 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L210 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="191.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M210 150 L180 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M210 150 L240 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L350 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="369.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M350 150 L320 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M350 150 L380 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L490 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="471.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M490 150 L460 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M490 150 L520 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <circle cx="140" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="106" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a1</text>
  <circle cx="420" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="454" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a2</text>
  <path d="M70 167 L88 138 L52 138 Z" style="fill: #c2410c;"/>
  <path d="M210 167 L228 138 L192 138 Z" style="fill: #c2410c;"/>
  <path d="M350 167 L368 138 L332 138 Z" style="fill: #c2410c;"/>
  <path d="M490 167 L508 138 L472 138 Z" style="fill: #c2410c;"/>
  <rect x="27" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="40" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="87" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="100" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="167" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="180" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="227" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="240" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="307" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="320" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">10</text>
  <rect x="367" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="380" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="447" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="460" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="507" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="520" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">9</text>
  <text x="2" y="30" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="90" style="font-size: 11px; font-weight: 700; fill: #b08900;">CHANCE</text>
  <text x="2" y="154" style="font-size: 11px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- 앞 슬라이드와 같은 트리입니다. 다만 동전이 공정하지 않아서, 각 우연 노드에서 왼쪽 결과의 확률이 0.8, 오른쪽 결과의 확률이 0.2입니다.

- (a) 네 MIN 노드의 값을 구하세요.

- (b) 두 우연 노드의 기댓값을 구하세요. MAX는 어느 수를 고르나요?

- &#40;c&#41; 확률이 0.5였을 때와 답이 달라졌나요? 왜 그런가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: 손으로 하는 기대 미니맥스"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<svg viewBox="0 0 560 240" style="width: 44%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L140 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L420 86" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L70 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="89.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M70 150 L40 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M70 150 L100 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M140 86 L210 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="191.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M210 150 L180 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M210 150 L240 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L350 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="369.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.8</text>
  <path d="M350 150 L320 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M350 150 L380 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M420 86 L490 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <text x="471.0" y="118.0" text-anchor="middle" style="font-size: 12px; fill: #c2410c; font-weight: 700;">0.2</text>
  <path d="M490 150 L460 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M490 150 L520 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">3.6</text>
  <circle cx="140" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="140" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">3.6</text>
  <text x="106" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a1</text>
  <circle cx="420" cy="86" r="17" style="fill: #e2b93b;"/>
  <text x="420" y="90.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">2.2</text>
  <text x="454" y="64" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">a2</text>
  <path d="M70 167 L88 138 L52 138 Z" style="fill: #c2410c;"/>
  <text x="70" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">4</text>
  <path d="M210 167 L228 138 L192 138 Z" style="fill: #c2410c;"/>
  <text x="210" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M350 167 L368 138 L332 138 Z" style="fill: #c2410c;"/>
  <text x="350" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">1</text>
  <path d="M490 167 L508 138 L472 138 Z" style="fill: #c2410c;"/>
  <text x="490" y="152" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="27" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="40" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="87" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="100" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="167" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="180" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="227" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="240" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="307" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="320" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">10</text>
  <rect x="367" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="380" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="447" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="460" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">7</text>
  <rect x="507" y="200" width="26" height="24" rx="5" style="fill: #4ba08f;"/>
  <text x="520" y="217" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">9</text>
  <text x="2" y="30" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="90" style="font-size: 11px; font-weight: 700; fill: #b08900;">CHANCE</text>
  <text x="2" y="154" style="font-size: 11px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- (a) MIN 노드는 자식의 최솟값을 취합니다. 왼쪽부터 4, 2, 1, 7입니다. 확률은 여기에 영향을 주지 않습니다.

- (b) $a_1$: $0.8 \times 4 + 0.2 \times 2 = 3.6$, $\quad a_2$: $0.8 \times 1 + 0.2 \times 7 = 2.2$. MAX는 <span class="hl">$a_1$</span>을 고르고 값은 3.6입니다.

- &#40;c&#41; 달라졌습니다. 확률이 0.5일 때는 $a_2$(값 4)가 최선이었습니다. $a_2$는 오른쪽 결과가 나와야 좋은 수인데, 그 확률이 0.5에서 0.2로 줄었습니다.

- 확률 게임에서 최선의 수는 효용뿐 아니라 <span class="hl">확률</span>에도 달려 있습니다.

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

- <span class="hl">몬테카를로 트리 탐색</span>은 플레이아웃 결과의 평균으로 국면의 가치를 추정합니다. 평가 함수가 필요 없습니다.

- 각 반복은 <span class="hl">선택</span>, <span class="hl">확장</span>, <span class="hl">시뮬레이션</span>, <span class="hl">결과 역전파</span>의 네 단계입니다. 마지막에는 플레이아웃이 가장 많은 수를 둡니다.

- <span class="hl">UCB1</span> 공식은 승률에 탐험 항을 더합니다. 덜 시도한 수는 보너스를 받고, 시도할수록 보너스가 줄어듭니다.

- MCTS는 큰 분기 계수에 대처하고 언제든 멈출 수 있습니다. 신경망과 결합해서 AlphaGo와 AlphaZero가 만들어졌습니다.

- <span class="hl">확률 게임</span>은 게임 트리에 우연 노드를 추가합니다. <span class="hl">기대 미니맥스</span>는 우연 노드에서 기댓값을 취하며, 최선의 수는 확률에 따라 달라집니다.

- 우연 노드가 있으면 평가 함수는 순서만 맞아서는 안 되고 실제 기대 효용에 비례해야 합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">4주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">제약 충족 문제 · CSP의 정식화 · 제약 전파</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제약 충족 문제</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">변수, 정의역, 제약</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">예제: 지도 색칠</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">CSP의 정식화</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 전파</span></p>
  </div>

</div>

---
layout: prism
heading: 제약 충족 문제 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- W02와 W03에서 상태는 블랙박스였습니다. 알고리즘은 상태가 목표인지 판정하고 후속 상태를 생성하는 것만 할 수 있었습니다.

- 이제 상자를 엽니다. 상태를 각각 값을 가지는 <span class="hl">변수</span>들의 집합으로 기술합니다. 이것이 <span class="hl">분해된 표현</span>(factored representation)입니다.

- <span class="hl">제약 충족 문제</span>(CSP)에는 세 구성 요소가 있습니다.
  - $\mathcal{X}$: <span class="hl">변수</span>의 집합 $\{X_1, \ldots, X_n\}$
  - $\mathcal{D}$: <span class="hl">정의역</span>의 집합 $\{D_1, \ldots, D_n\}$. $D_i$는 $X_i$가 가질 수 있는 값의 집합
  - $\mathcal{C}$: 어떤 값의 조합이 허용되는지를 말하는 <span class="hl">제약</span>의 집합

- <span class="hl">배정</span>(assignment)은 변수의 일부 또는 전부에 값을 주는 것입니다.
  - 어떤 제약도 위반하지 않으면 <span class="hl">일관된</span>(consistent) 배정입니다.
  - 모든 변수에 값이 있으면 <span class="hl">완전한</span>(complete) 배정이고, 그렇지 않으면 부분 배정입니다.

- CSP의 <span class="hl">해</span>는 일관되고 완전한 배정입니다.

---
layout: prism
heading: "예제: 지도 색칠"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">지도 색칠</span>: 이웃한 지역이 서로 다른 색이 되도록 지도를 칠합니다.

- 단순화한 한국 지도: 도 여덟 개와 제주. 광역시는 둘러싼 도에 합쳤습니다.

- CSP로 정식화하면
  - 변수: 경기, 강원, 충북, 충남, 경북, 전북, 경남, 전남, 제주
  - 정의역: 각 변수에 빨강, 초록, 파랑, 노랑
  - 제약: 경계를 맞댄 두 지역은 색이 달라야 합니다. 예: 경기 $\neq$ 강원. 모두 14개입니다.

- 오른쪽은 해 가운데 하나입니다. 이 문제의 해는 1,920개이고, 완전한 배정은 $4^9 = 262{,}144$개입니다.

- 제주는 제약이 없으므로 어떤 색이든 됩니다.

</div>
<div>

<svg viewBox="40 0 370 292" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M150 40 L300 34" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M150 40 L226 98" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M150 40 L110 120" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M300 34 L226 98" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M300 34 L340 126" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L110 120" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L340 126" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M110 120 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M340 126 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M340 126 L318 206" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M318 206 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M318 206 L130 240" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M170 180 L130 240" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <circle cx="150" cy="40" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="150" y="44.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">경기</text>
  <circle cx="300" cy="34" r="20" style="fill: #4ba08f; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="300" y="38.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">강원</text>
  <circle cx="226" cy="98" r="20" style="fill: #5c60a8; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="226" y="102.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">충북</text>
  <circle cx="110" cy="120" r="20" style="fill: #4ba08f; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="110" y="124.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">충남</text>
  <circle cx="340" cy="126" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="340" y="130.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">경북</text>
  <circle cx="170" cy="180" r="20" style="fill: #e2b93b; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="170" y="184.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">전북</text>
  <circle cx="318" cy="206" r="20" style="fill: #4ba08f; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="318" y="210.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">경남</text>
  <circle cx="130" cy="240" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="130" y="244.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">전남</text>
  <circle cx="290" cy="262" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="290" y="266.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">제주</text>
</svg>

</div>
</div>

---
layout: prism
heading: 제약 충족 문제 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 왜 일반적인 탐색 문제가 아니라 CSP로 정식화할까요?

- <span class="hl">자연스러운 표현</span>. 많은 실제 문제가 변수와 제약으로 주어집니다: 시간표, 좌석 배정, 제품 구성, 스도쿠.

- <span class="hl">범용 해결기</span>. 탐색 문제에는 그 문제를 위해 만든 휴리스틱이 필요합니다. CSP 해결기는 제약의 구조를 이용하므로 같은 해결기가 모든 CSP에 동작합니다.

- <span class="hl">이른 가지치기</span>. 상태 공간 탐색은 "이 상태가 목표인가?"만 물을 수 있습니다. CSP 해결기는 부분 배정이 <span class="hl">왜</span> 실패하는지 알 수 있고, 그 배정의 모든 확장을 한꺼번에 버립니다.
  - 예: 충북 = 빨강을 고르면 이웃한 다섯 지역은 빨강이 될 수 없습니다.
  - 탐색을 시작하기도 전에 다섯 이웃에 남는 조합이 $4^5 = 1024$개에서 $3^5 = 243$개로 줄어듭니다.

- 두 가지 기법이 함께 쓰입니다.
  - <span class="hl">제약 전파</span>(추론): 제약을 이용해 정의역에서 값을 제거합니다. 오늘의 주제입니다.
  - <span class="hl">탐색</span>: 변수 하나의 값을 고르고 계속 진행합니다. 다음 주의 주제입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 충족 문제</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">CSP의 정식화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">제약 그래프</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">변수와 제약의 종류</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 전파</span></p>
  </div>

</div>

---
layout: prism
heading: 제약 그래프
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">제약 그래프</span>: 노드는 변수이고, 간선은 같은 제약에 함께 나오는 두 변수를 잇습니다.

- 그래프의 구조가 문제의 난이도를 말해 줍니다.
  - 제주는 다른 노드와 이어져 있지 않으므로 <span class="hl">독립적인 부분 문제</span>입니다.
  - 충북과 전북은 이웃이 다섯이어서 가장 많이 제약받는 변수입니다.

- 충북을 둘러싼 다섯 지역(경기, 강원, 경북, 전북, 충남)은 길이 5의 순환을 이룹니다.
  - 홀수 순환을 칠하려면 세 가지 색이 필요하고, 충북은 그 셋과 모두 달라야 합니다.
  - 따라서 이 지도는 <span class="hl">세 가지 색으로는 칠할 수 없습니다</span>. 네 가지 색이 필요합니다.

</div>
<div>

<svg viewBox="40 0 370 292" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M150 40 L300 34" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M150 40 L226 98" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M150 40 L110 120" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M300 34 L226 98" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M300 34 L340 126" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L110 120" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L340 126" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M226 98 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M110 120 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M340 126 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M340 126 L318 206" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M318 206 L170 180" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M318 206 L130 240" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <path d="M170 180 L130 240" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;"/>
  <circle cx="150" cy="40" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="150" y="44.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">경기</text>
  <circle cx="300" cy="34" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="300" y="38.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">강원</text>
  <circle cx="226" cy="98" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="226" y="102.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">충북</text>
  <circle cx="110" cy="120" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="110" y="124.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">충남</text>
  <circle cx="340" cy="126" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="340" y="130.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">경북</text>
  <circle cx="170" cy="180" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="170" y="184.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">전북</text>
  <circle cx="318" cy="206" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="318" y="210.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">경남</text>
  <circle cx="130" cy="240" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="130" y="244.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">전남</text>
  <circle cx="290" cy="262" r="20" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="290" y="266.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">제주</text>
</svg>

</div>
</div>

---
layout: prism
heading: 변수와 제약의 종류
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 변수
  - <span class="hl">이산적이고 유한한 정의역</span>: 지도 색칠, 8-퀸, 스도쿠. 변수가 $n$개이고 정의역 크기가 $d$이면 완전한 배정은 $d^n$개입니다.
  - <span class="hl">이산적이고 무한한 정의역</span>: 정수로 나타낸 작업 시작 시각. 제약은 $T_1 + d_1 \le T_2$처럼 제약 언어로 적습니다.

- 제약
  - <span class="hl">단항</span>(unary): 변수 하나를 제한합니다. 예: 경기 $\neq$ 초록
  - <span class="hl">이항</span>(binary): 두 변수를 관련짓습니다. 예: 경기 $\neq$ 강원. 단항 제약과 이항 제약만 있는 CSP가 이항 CSP이고, 제약 그래프로 그릴 수 있습니다.
  - <span class="hl">전역</span>(global): 임의 개수의 변수가 관련됩니다. 가장 흔한 것은 모든 변수의 값이 달라야 한다는 $\text{Alldiff}$입니다.
  - <span class="hl">선호</span>(연성 제약): "교수는 오전 수업을 선호한다". CSP를 제약 최적화 문제로 바꿉니다.

- 예: <span class="hl">스도쿠</span>는 정의역이 $\{1, \ldots, 9\}$인 변수 81개와, 행·열·상자마다 하나씩 모두 27개의 Alldiff 제약으로 이루어집니다.

---
layout: prism
heading: "연습: CSP 정식화"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 2.4fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 지난주의 4-퀸 문제를 CSP로 정식화합니다. 서로 공격하지 않도록 퀸 4개를 $4 \times 4$ 판에 놓습니다.

- (a) 변수와 정의역을 정하세요. 힌트: 열마다 퀸이 정확히 하나 있습니다.

- (b) 두 변수 $Q_i$와 $Q_j$ 사이의 제약을 수식으로 적으세요.

- &#40;c&#41; 완전한 배정은 모두 몇 개인가요? 제약 그래프에는 간선이 몇 개 있나요?

- (d) 오른쪽 배정은 해인가요? 제약을 하나씩 확인하세요.

</div>
<div>

<div style="display: flex; justify-content: center;">
<svg viewBox="0 0 98 118" style="width: 8rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 4, 1, 3)</text>
</svg>
</div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: CSP 정식화"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.919em;">

- (a) 변수 $Q_1, Q_2, Q_3, Q_4$. $Q_i$는 $i$열에 있는 퀸의 행입니다. 정의역은 모두 $\{1, 2, 3, 4\}$입니다.
  - "열마다 퀸이 하나"는 표현에 이미 들어 있으므로 제약이 필요 없습니다.

- (b) 모든 쌍 $i < j$에 대해 두 조건:

$$Q_i \neq Q_j \quad \text{(같은 행이 아님)}, \qquad |Q_i - Q_j| \neq j - i \quad \text{(같은 대각선이 아님)}$$

- &#40;c&#41; 완전한 배정은 $4^4 = 256$개입니다. 모든 변수 쌍에 제약이 있으므로 제약 그래프는 완전 그래프이고 간선은 $\binom{4}{2} = 6$개입니다.

- (d) $(Q_1, Q_2, Q_3, Q_4) = (2, 4, 1, 3)$. 값이 모두 다르고, 차이는 다음과 같습니다.

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.85em;">

| 쌍 $(i, j)$ | (1,2) | (1,3) | (1,4) | (2,3) | (2,4) | (3,4) |
|---|---|---|---|---|---|---|
| $\lvert Q_i - Q_j \rvert$ | 2 | 1 | 1 | 3 | 1 | 2 |
| $j - i$ | 1 | 2 | 3 | 1 | 2 | 1 |

</div>

- 두 값이 같은 쌍이 없으므로 해입니다. 다른 해는 이것을 뒤집은 $(3, 1, 4, 2)$ 하나뿐입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 충족 문제</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">CSP의 정식화</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제약 전파</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">노드 일관성과 아크 일관성</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">AC-3 알고리즘</span></p>
  </div>

</div>

---
layout: prism
heading: 제약 전파
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.975em;">

- <span class="hl">제약 전파</span>는 제약을 이용해 한 변수의 가능한 값을 줄이고, 그것이 다시 다른 변수의 가능한 값을 줄이는 식으로 계속됩니다.

- 핵심 아이디어는 <span class="hl">국소 일관성</span>입니다. 제약 그래프의 작은 부분들을 일관되게 만들면 일관되지 않은 값이 그래프 전체에서 사라집니다.

- <span class="hl">노드 일관성</span>: 변수의 정의역에 있는 모든 값이 그 변수의 단항 제약을 만족합니다.
  - 경기가 초록을 싫어한다면 정의역에서 초록을 제거합니다. 그러면 단항 제약은 잊어도 됩니다.

- <span class="hl">아크 일관성</span>: $D_i$의 모든 값에 대해 둘 사이의 이항 제약을 만족하는 $D_j$의 값이 있으면, $X_i$는 $X_j$에 대해 아크 일관적입니다.
  - 그런 짝이 없는(<span class="hl">지지</span>가 없는) $X_i$의 값은 해의 일부가 될 수 없으므로 제거합니다.

- 예: $X$와 $Y$가 한 자리 숫자이고 제약이 $Y = 2X$입니다.
  - $X$를 $Y$에 대해 아크 일관적으로 만들려면 두 배가 한 자리인 값만 남깁니다: $D_X = \{0, 1, 2, 3, 4\}$.
  - $Y$를 $X$에 대해 아크 일관적으로 만들려면 짝수만 남깁니다: $D_Y = \{0, 2, 4, 6, 8\}$.

</div>

---
layout: prism
heading: AC-3 알고리즘
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.883em;">

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">AC-3</span>는 모든 변수를 아크 일관적으로 만드는 가장 널리 쓰이는 알고리즘입니다.

```python
def ac3(csp):
    queue = deque(csp.arcs)                         # every arc (Xi, Xj), in both directions
    while queue:
        Xi, Xj = queue.popleft()
        if revise(csp, Xi, Xj):                     # remove the values of Xi that have no support in Xj
            if not csp.domain[Xi]:
                return False                        # an empty domain: the CSP has no solution
            queue.extend((Xk, Xi) for Xk in csp.neighbors[Xi] if Xk != Xj)
    return True
```

- `revise`는 $D_j$에 지지하는 값이 없는 $X_i$의 값을 모두 지우고, 지운 것이 있는지를 알려 줍니다.

- $D_i$에서 값이 제거되면 $X_i$를 지지로 삼던 이웃의 값이 지지를 잃었을 수 있습니다. 그래서 아크 $(X_k, X_i)$를 큐에 다시 넣습니다.

- 제약이 $c$개이고 정의역 크기가 $d$이면 최악의 경우 시간은 $O(cd^3)$입니다. 아크 하나는 큐에 최대 $d$번 들어가고, 한 번 검사하는 데 $O(d^2)$이 걸립니다.

</div>

---
layout: prism
heading: "AC-3: 예제"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.98em;">

- 변수 $X$, $Y$, $Z$의 정의역은 $\{1, 2, 3\}$이고 제약은 $X < Y$, $Y < Z$입니다.

- 큐는 아크 $(X, Y)$, $(Y, X)$, $(Y, Z)$, $(Z, Y)$로 시작합니다.

<div style="margin: 0.4rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 아크 | 제거되는 값 | 이유 | 단계 후의 정의역 | 추가되는 아크 |
|---|---|---|---|---|
| $(X, Y)$ | $X$에서 3 | 3보다 큰 $Y$가 없음 | $X\{1,2\}$, $Y\{1,2,3\}$, $Z\{1,2,3\}$ | 없음 |
| $(Y, X)$ | $Y$에서 1 | 1보다 작은 $X$가 없음 | $X\{1,2\}$, $Y\{2,3\}$, $Z\{1,2,3\}$ | $(Z, Y)$, 이미 큐에 있음 |
| $(Y, Z)$ | $Y$에서 3 | 3보다 큰 $Z$가 없음 | $X\{1,2\}$, $Y\{2\}$, $Z\{1,2,3\}$ | $(X, Y)$ |
| $(Z, Y)$ | $Z$에서 1, 2 | $Z$는 2보다 커야 함 | $X\{1,2\}$, $Y\{2\}$, $Z\{3\}$ | 없음 |
| $(X, Y)$ | $X$에서 2 | $X$는 2보다 작아야 함 | $X\{1\}$, $Y\{2\}$, $Z\{3\}$ | 없음 |

</div>

- 모든 정의역에 값이 하나씩 남았습니다. 제약 전파만으로 문제가 <span class="hl">풀렸습니다</span>: $X = 1$, $Y = 2$, $Z = 3$.

- 아크 $(X, Y)$는 두 번 처리되었습니다. 그 사이에 $D_Y$가 바뀌었기 때문에 두 번째에 값이 제거되었습니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 AC-3"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 같은 문제에서 정의역만 키웁니다. 변수 $X$, $Y$, $Z$의 정의역은 $\{1, 2, 3, 4\}$이고 제약은 $X < Y$, $Y < Z$입니다.

- (a) AC-3를 실행하세요. 각 정의역에 어떤 값이 남나요?

- (b) 남은 값의 조합은 모두 해인가요? 예를 드세요.

- &#40;c&#41; 이 문제의 해는 몇 개인가요? 모두 나열하세요.

- (d) 이것은 아크 일관성에 대해 무엇을 말해 주나요? CSP를 푸는 데 아크 일관성으로 충분한가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 AC-3"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) AC-3는 $X$에서 4, $Y$에서 1, $Y$에서 4, $Z$에서 1과 2, 마지막으로 $X$에서 3을 제거합니다.

$$D_X = \{1, 2\}, \qquad D_Y = \{2, 3\}, \qquad D_Z = \{3, 4\}$$

- (b) 아닙니다. 예를 들어 $X = 2$, $Y = 2$는 $X < Y$를 위반하고, $Y = 3$, $Z = 3$은 $Y < Z$를 위반합니다.
  - 아크 일관성은 각 값이 이웃마다 <span class="hl">어떤</span> 짝을 가진다는 것만 보장합니다. 그 짝들이 서로 맞는다는 것은 보장하지 않습니다.

- &#40;c&#41; 해는 네 개입니다: $(1, 2, 3)$, $(1, 2, 4)$, $(1, 3, 4)$, $(2, 3, 4)$. 남은 정의역으로 만들 수 있는 조합은 $2 \times 2 \times 2 = 8$개입니다.

- (d) 일반적으로 아크 일관성만으로는 충분하지 않습니다. 전파 후에는 세 가지 결과가 가능합니다.
  - 정의역 하나가 비었다: 이 CSP에는 해가 없습니다.
  - 모든 정의역에 값이 정확히 하나씩 있다: 그것이 해입니다.
  - 어떤 정의역에 값이 여러 개 있다: <span class="hl">탐색</span>해야 합니다. 그래도 탐색 공간은 $4^3 = 64$개 대신 8개의 조합입니다.

---
layout: prism
heading: "Playground: AC-3로 하는 지도 색칠"
---

<MapColorPlayground lang="ko" />

---
layout: prism
heading: "실습: 파이썬으로 만든 AC-3"
---

<PyRunner>

```python
from collections import deque
def ac3(domains, neighbors, ok, trace=False):
    queue = deque((x, y) for x in domains for y in neighbors[x])
    while queue:
        x, y = queue.popleft()
        removed = [vx for vx in domains[x] if not any(ok(x, vx, y, vy) for vy in domains[y])]
        if removed:
            domains[x] = [v for v in domains[x] if v not in removed]
            if trace: print(f"  arc ({x}, {y}): remove {removed} from {x} -> {domains[x]}")
            if not domains[x]: return False
            queue.extend((z, x) for z in neighbors[x] if z != y)
    return True

less = {("X", "Y"), ("Y", "Z")}                               # 1) X < Y < Z
ok = lambda x, vx, y, vy: vx < vy if (x, y) in less else vx > vy
d = {v: [1, 2, 3, 4] for v in "XYZ"}
print("X < Y < Z:", ac3(d, {"X": ["Y"], "Y": ["X", "Z"], "Z": ["Y"]}, ok), d)

edges = "GG-GW GG-CB GG-CN GW-CB GW-GB CB-CN CB-GB CB-JB CN-JB GB-JB GB-GN GN-JB GN-JN JB-JN".split()
nb = {n: [] for n in "GG GW CB CN GB JB GN JN JJ".split()}    # 2) the map of Korea with 3 colors
for e in edges:
    a, b = e.split("-"); nb[a].append(b); nb[b].append(a)
d = {n: ["R", "G", "B"] for n in nb}; d["CB"] = ["R"]; d["GG"] = ["G"]
print("Korea, 3 colors, after CB = R and GG = G:")
print("  consistent:", ac3(d, nb, lambda x, vx, y, vy: vx != vy, trace=True))
```

</PyRunner>

---
layout: prism
heading: 아크 일관성을 넘어서
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.972em;">

- 모든 값에 지지가 있으면 아크 일관성은 아무것도 하지 못합니다.
  - 정의역이 모두 가득 찬 지도 색칠: 경기의 어떤 색에 대해서도 강원에 다른 색이 있습니다. AC-3는 아무것도 제거하지 않습니다.
  - 일부 변수에 값이 정해지고 나면 유용해집니다. 실습에서는 배정 두 번만으로 AC-3가 세 가지 색으로는 안 된다는 것을 증명했습니다.

- 더 강한 일관성은 더 많은 변수를 한꺼번에 봅니다.
  - <span class="hl">경로 일관성</span>(path consistency)은 변수 세 개의 조합을 고려합니다.
  - <span class="hl">$k$-일관성</span>: $k - 1$개 변수에 대한 일관된 배정은 어떤 $k$번째 변수로도 확장할 수 있습니다.
  - 더 많은 값을 제거하지만 시간과 메모리가 더 듭니다. 아크 일관성이 보통의 절충점입니다.

- <span class="hl">전역 제약</span>에는 전용의 효율적인 전파 알고리즘이 있습니다.
  - Alldiff: $m$개의 변수에 남은 서로 다른 값이 $n < m$개뿐이면 제약을 만족할 수 없습니다.

- 쉬운 스도쿠 퍼즐은 AC-3만으로 모든 칸이 채워집니다. 더 어려운 퍼즐에는 더 강한 추론이나 탐색이 필요합니다.

- 다음 주: 탐색과 제약 전파를 번갈아 하는 CSP의 <span class="hl">백트래킹 탐색</span>, 그리고 다음 변수와 값을 고르는 휴리스틱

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

- <span class="hl">CSP</span>는 변수, 정의역, 제약으로 이루어집니다. 해는 일관되고 완전한 배정입니다.

- <span class="hl">제약 그래프</span>는 문제의 구조를 보여 줍니다: 독립적인 부분 문제, 많이 제약받는 변수, 순환.

- <span class="hl">제약 전파</span>는 어떤 해의 일부도 될 수 없는 값을 제거합니다. <span class="hl">아크 일관성</span>은 모든 값이 이웃한 변수마다 지지하는 값을 가질 것을 요구합니다.

- <span class="hl">AC-3</span>는 $O(cd^3)$ 시간에 CSP를 아크 일관적으로 만듭니다. 해가 없음을 증명하거나, 문제를 바로 풀거나, 탐색할 더 작은 문제를 남깁니다.

- <span class="hl">다음 주 (W05)</span>: CSP 탐색과 명제 논리
  - A회차: CSP의 백트래킹 탐색과 휴리스틱
  - B회차: 논리 에이전트와 명제 논리
  - 읽을거리: 교과서 6.3절과 7.1–7.4절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
