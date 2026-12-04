---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 5 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-5/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">5주차: CSP 탐색과 명제 논리</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span class="text-gray-900 dark:text-gray-100">CSP 탐색과 명제 논리</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">백트래킹 탐색</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">순서 휴리스틱</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">추론과 결합한 탐색</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지식 기반 에이전트</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">논리</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">명제 논리</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">백트래킹 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐색 문제로 본 CSP</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">백트래킹 알고리즘</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순서 휴리스틱</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추론과 결합한 탐색</span></p>
  </div>

</div>

---
layout: prism
heading: 탐색 문제로 본 CSP
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.949em;">

- 지난주: CSP는 변수, 정의역, 제약으로 이루어집니다. <span class="hl">제약 전파</span>(AC-3)는 해의 일부가 될 수 없는 값을 제거합니다.

- 전파만으로는 정의역에 값이 여러 개 남는 경우가 많습니다. 그러면 <span class="hl">탐색</span>해야 합니다. 값을 하나 고르고 어떻게 되는지 봅니다.

- CSP를 2주차의 탐색 문제로 보면
  - 상태: 부분 배정. 초기 상태: 빈 배정
  - 행동: 제약을 위반하지 않으면서, 값이 없는 변수 하나에 값을 줍니다
  - 목표 검사: 배정이 완전한가

- 변수가 $n$개이고 값이 $d$개이면 루트의 자식은 $nd$개, 다음 수준은 $(n - 1)d$개, 이런 식으로 잎이 $n! \cdot d^n$개가 됩니다. 완전한 배정은 $d^n$개뿐인데도 그렇습니다.

- 해결책은 <span class="hl">교환 법칙</span>(commutativity)입니다. 배정의 순서는 결과를 바꾸지 않습니다. 경기 = 빨강 다음에 충북 = 파랑을 하나, 그 반대로 하나 같은 상태입니다.
  - 따라서 트리의 각 노드에서 <span class="hl">변수 하나</span>만 고려합니다. 그러면 잎은 많아야 $d^n$개입니다.
  - 4색 한국 지도: $9! \cdot 4^9 \approx 9.5 \times 10^{10}$개의 잎이 $4^9 = 262{,}144$개로 줄어듭니다.

</div>

---
layout: prism
heading: 백트래킹 탐색
---

<style>
.slidev-layout { --slidev-code-font-size: 0.62rem; --slidev-code-line-height: 1.24; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

<div style="font-size: 0.82em;">

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">백트래킹 탐색</span>: 한 번에 변수 하나에 값을 주고, 어떤 변수에 가능한 값이 남지 않으면 되돌아가는 깊이 우선 탐색입니다.

```python
def backtrack(csp, assignment):
    if len(assignment) == len(csp.variables):
        return assignment                                    # 완전하고 일관된 배정: 해
    var = select_unassigned_variable(csp, assignment)        # 다음에 어느 변수를?
    for value in order_domain_values(csp, var, assignment):  # 어느 값을 먼저?
        if consistent(csp, var, value, assignment):
            assignment[var] = value
            inferences = inference(csp, var, assignment)     # 이 배정에서 무엇이 따라 나오는가?
            if inferences is not FAILURE:
                result = backtrack(csp, assignment)
                if result is not FAILURE: return result
            undo(inferences); del assignment[var]            # 이 값은 실패: 다음 값을 시도
    return FAILURE                                           # 맞는 값이 없음: 호출한 곳으로 돌아감
```

- 세 함수가 속도를 결정합니다. 순서 휴리스틱(`select_unassigned_variable`, `order_domain_values`)과 `inference`입니다. 어느 것도 특정 문제에 대한 지식을 필요로 하지 않습니다. 메모리는 변수 개수에 선형입니다.

</div>

---
layout: prism
heading: "백트래킹 탐색: 예제"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.899em;">

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 4-퀸 문제: 변수 $Q_1, \ldots, Q_4$($i$열에 있는 퀸의 행), 정의역 1, 2, 3, 4.

- 변수는 $Q_1, Q_2, Q_3, Q_4$ 순서로, 값은 1, 2, 3, 4 순서로 시도합니다. 추론은 하지 않습니다.

- 탐색의 진행
  - $Q_1 = 1$, $Q_2 = 3$. $Q_3$에 가능한 행이 없습니다. <span class="hl">되돌아가서</span> $Q_2 = 4$.
  - $Q_3 = 2$. $Q_4$에 가능한 행이 없습니다. $Q_3$에도, $Q_2$에도 남은 값이 없으므로 $Q_1$까지 되돌아갑니다.
  - $Q_1 = 2$, $Q_2 = 4$, $Q_3 = 1$, $Q_4 = 3$. 해입니다.

- 배정 8번, 되돌아감 4번. 완전한 배정 256개를 모두 만들어 검사하는 것보다 훨씬 적습니다.

- 부분 배정이 제약을 위반하는 순간 그 아래의 모든 확장을 버리기 때문입니다.

</div>
<div>

<div style="display: flex; justify-content: space-between; margin-top: 0.3rem;">
<svg viewBox="0 0 106 126" style="width: 30%;">
  <rect x="5" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="17.0" cy="89.0" r="8" style="fill: #5c60a8;"/>
  <text x="17.0" y="92.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="41.0" cy="41.0" r="8" style="fill: #5c60a8;"/>
  <text x="41.0" y="44.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="53.0" y="118" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #dc2626;">Q3: 남은 행 없음</text>
</svg>
<svg viewBox="0 0 106 126" style="width: 30%;">
  <rect x="5" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="17.0" cy="89.0" r="8" style="fill: #5c60a8;"/>
  <text x="17.0" y="92.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="41.0" cy="17.0" r="8" style="fill: #5c60a8;"/>
  <text x="41.0" y="20.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="65.0" cy="65.0" r="8" style="fill: #5c60a8;"/>
  <text x="65.0" y="68.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="53.0" y="118" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #dc2626;">Q4: 남은 행 없음</text>
</svg>
<svg viewBox="0 0 106 126" style="width: 30%;">
  <rect x="5" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="5" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="5" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="29" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="29" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="53" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="53" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="29" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="53" y="77" width="24" height="24" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="77" y="77" width="24" height="24" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="17.0" cy="65.0" r="8" style="fill: #5c60a8;"/>
  <text x="17.0" y="68.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="41.0" cy="17.0" r="8" style="fill: #5c60a8;"/>
  <text x="41.0" y="20.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="65.0" cy="89.0" r="8" style="fill: #5c60a8;"/>
  <text x="65.0" y="92.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="89.0" cy="41.0" r="8" style="fill: #5c60a8;"/>
  <text x="89.0" y="44.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="53.0" y="118" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #4ba08f;">해</text>
</svg>
</div>

</div>
</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">백트래킹 탐색</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">순서 휴리스틱</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">다음 변수: MRV와 차수</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">먼저 시도할 값: LCV</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추론과 결합한 탐색</span></p>
  </div>

</div>

---
layout: prism
heading: "변수의 순서: MRV와 차수"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음에 어느 변수에 값을 줄까요? 고정된 순서 $X_1, X_2, \ldots$가 가장 좋은 경우는 드뭅니다.

- <span class="hl">최소 잔여 값</span>(minimum-remaining-values, MRV): 가능한 값이 <span class="hl">가장 적게 남은</span> 변수를 고릅니다.
  - "먼저 실패하기"(fail-first) 휴리스틱이라고도 합니다. 값이 하나 남은 변수는 어차피 선택의 여지가 없고, 값이 남지 않은 변수는 현재 배정이 막다른 길임을 곧바로 보여 줍니다.
  - 어차피 모든 변수에 값을 주어야 한다면, 실패는 트리의 루트 가까이에서 찾는 편이 낫습니다.

- 모든 정의역의 크기가 같은 첫 변수를 고를 때는 MRV가 도움이 되지 않습니다.

- <span class="hl">차수 휴리스틱</span>(degree heuristic): <span class="hl">값이 없는 다른 변수</span>와의 제약에 가장 많이 관여하는 변수를 고릅니다. MRV의 동점을 깰 때 씁니다.
  - 한국 지도에서 충북과 전북은 이웃이 5개씩이고, 전남은 2개, 제주는 없습니다.
  - 충북에서 시작하면 다른 변수 다섯 개의 선택지가 한꺼번에 줄어듭니다.

- MRV는 값이 몇 개 남았는지 알아야 합니다. 그 수는 오늘의 마지막 부분인 추론(전방 점검)에서 나옵니다.

---
layout: prism
heading: "값의 순서: 최소 제약 값"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.975em;">

- 변수를 골랐다면, 그 값들을 어떤 순서로 시도할까요?

- <span class="hl">최소 제약 값</span>(least-constraining value, LCV): 값이 없는 이웃 변수의 선택지를 <span class="hl">가장 적게 없애는</span> 값을 먼저 시도합니다.
  - 나머지 배정에 가장 많은 자유를 남깁니다.

- 예(4색): 충북 = 빨강, 전북 = 초록이 배정되었습니다. 정의역이 초록, 파랑, 노랑인 강원의 값을 고릅니다.
  - 값이 없는 이웃은 경기(초록, 파랑, 노랑)와 경북(파랑, 노랑)입니다.
  - 강원 = 초록은 경기에서 값 하나를 없앱니다. 두 이웃에 값이 4개 남습니다.
  - 강원 = 파랑 또는 노랑은 경기와 경북 모두에서 값을 없앱니다. 값이 3개 남습니다.
  - LCV는 <span class="hl">초록</span>을 먼저 시도합니다.

- 왜 변수는 먼저 실패하는 것을, 값은 먼저 성공하는 것을 고를까요?
  - 모든 변수에 언젠가는 값을 주어야 하므로, 실패할 변수는 일찍 실패하는 것이 좋습니다.
  - 변수마다 값은 하나만 있으면 되므로, 해로 이어질 가능성이 가장 큰 값을 찾습니다.

- 모든 해를 구하려 하거나 해가 없는 경우에는 값의 순서가 아무 차이도 만들지 않습니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 순서 휴리스틱"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 한국 지도를 4색(빨강, 초록, 파랑, 노랑)으로 칠합니다. 배정할 때마다 이웃의 정의역에서 그 색을 지웁니다.

- 변수는 MRV로 고르고, 동점이면 차수 휴리스틱으로 고릅니다.

- (a) 첫 변수로 충북을 골라 빨강을 주었습니다(그림). 차수 휴리스틱에서 충북과 동점인 변수는 무엇인가요?

- (b) 이제 값이 없는 변수 각각에 남은 값은 몇 개인가요? 다음 변수는 무엇인가요?

- &#40;c&#41; 그 변수에 초록을 주었습니다. 그다음 변수는 무엇인가요?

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
  <circle cx="226" cy="98" r="20" style="fill: #c2410c; stroke: #6b7280; stroke-width: 1.4;"/>
  <text x="226" y="102.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #ffffff;">충북</text>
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

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 순서 휴리스틱"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) <span class="hl">전북</span>. 충북과 전북은 이웃이 5개씩으로 다른 어느 변수보다 많습니다.

- (b) 충북의 이웃 다섯(경기, 강원, 충남, 경북, 전북)에는 값이 3개 남았습니다. 경남, 전남, 제주는 여전히 4개입니다.
  - MRV로는 다섯 변수가 동점입니다. 차수 휴리스틱은 값이 없는 이웃의 수를 셉니다.

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| 변수 | 경기 | 강원 | 충남 | 경북 | 전북 |
|---|---|---|---|---|---|
| 값이 없는 이웃의 수 | 2 | 2 | 2 | 3 | <span class="hl">4</span> |

</div>

- 다음 변수는 <span class="hl">전북</span>입니다 (값이 없는 이웃은 충남, 경북, 경남, 전남).

- &#40;c&#41; 전북 = 초록 이후: 충남과 경북에 값이 2개(파랑, 노랑) 남았습니다. 경기, 강원, 경남, 전남은 3개입니다.
  - MRV로는 충남과 경북이 동점입니다. 충남은 값이 없는 이웃이 1개(경기), 경북은 2개(강원, 경남)입니다.
  - 다음 변수는 <span class="hl">경북</span>입니다.

- 탐색은 그래프에서 제약이 가장 심한 부분을 먼저 지나가고, 쉬운 지역(전남, 제주)은 끝으로 미룹니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">백트래킹 탐색</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순서 휴리스틱</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">추론과 결합한 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">전방 점검</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">아크 일관성 유지</span></p>
  </div>

</div>

---
layout: prism
heading: 전방 점검
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- <span class="hl">전방 점검</span>(forward checking): $X$에 값을 준 뒤, 값이 없는 $X$의 이웃 각각의 정의역에서 그 배정과 모순되는 값을 지웁니다. 정의역이 비면 곧바로 되돌아갑니다.

- 예: <span class="hl">3색</span> 한국 지도(해가 없음). 충북을 둘러싼 다섯 지역의 정의역:

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.84em;">

| 배정 이후 | 경기 | 강원 | 충남 | 경북 | 전북 |
|---|---|---|---|---|---|
| 충북 = R | G B | G B | G B | G B | G B |
| 경기 = G | G | <span class="hl">B</span> | <span class="hl">B</span> | G B | G B |
| 강원 = B | G | B | B | <span class="hl">G</span> | G B |
| 충남 = B | G | B | B | G | <span class="hl">G</span> |
| 경북 = G | G | B | B | G | <span class="hl">비어 있음</span> |

</div>

- 전방 점검은 MRV에 필요한 정보를 줍니다. 경기 = G 이후 강원과 충남에는 값이 하나만 남으므로 이 둘이 다음 변수가 됩니다.

- 막다른 길은 배정을 다섯 번 한 뒤에야 발견됩니다. 값을 준 변수로 들어오는 아크만 보기 때문입니다.

</div>

---
layout: prism
heading: 아크 일관성 유지
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.848em;">

- <span class="hl">아크 일관성 유지</span>(maintaining arc consistency, MAC): $X$에 값을 준 뒤, 값이 없는 $X$의 이웃 $Y$에 대한 아크 $(Y, X)$에서 시작해 AC-3를 실행합니다. 값이 지워질 때마다 지난주의 알고리즘처럼 계속 전파합니다.

- 같은 예. 충북 = R, 경기 = G 이후:
  - 강원과 충남이 B로 줄어듭니다 (여기까지가 전방 점검입니다).
  - 강원 = B가 경북에서 B를 지우고, 충남 = B가 전북에서 B를 지웁니다. 둘 다 G만 남습니다.
  - 경북과 전북은 이웃이므로 전북의 정의역이 <span class="hl">비게</span> 됩니다. 되돌아갑니다.

- MAC는 배정 다섯 번이 아니라 <span class="hl">두 번</span> 만에 막다른 길을 찾습니다.

- 3색으로는 부족함을 증명하는 데 필요한 배정 횟수 (다음 슬라이드의 playground로 측정):

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.86em;">

| 변수 순서 | 추론 없음 | 전방 점검 | MAC |
|---|---|---|---|
| 고정, 북쪽부터 | 27 | 27 | <span class="hl">9</span> |
| 고정, 남쪽부터 | 138 | 138 | 30 |
| MRV + 차수 | 51 | 27 | <span class="hl">9</span> |

</div>

- 변수 순서와 추론이 모두 중요합니다. 추론이 강할수록 노드 하나에 드는 시간은 늘고 방문하는 노드는 줄어듭니다.

</div>

---
layout: prism
heading: "Playground: 백트래킹 탐색"
---

<BacktrackPlayground lang="ko" />

---
layout: prism
heading: "실습: n-퀸을 푸는 백트래킹"
---

<div style="font-size: 0.928em;">

<PyRunner>

```python
# n-queens as a CSP: the variable of column c is the row of its queen.
def solve(n, mrv=False, fc=False):
    domains = {c: list(range(n)) for c in range(n)}
    assignment, count = {}, [0]
    ok = lambda c1, r1, c2, r2: r1 != r2 and abs(r1 - r2) != abs(c1 - c2)
    def backtrack():
        if len(assignment) == n:
            return True
        free = [c for c in range(n) if c not in assignment]
        var = min(free, key=lambda c: len(domains[c])) if mrv else free[0]     # MRV or fixed order
        for row in domains[var]:
            if not all(ok(var, row, c, r) for c, r in assignment.items()):
                continue
            assignment[var] = row; count[0] += 1
            saved = {c: domains[c] for c in free}
            if fc:                                                             # forward checking
                for c in free:
                    if c != var:
                        domains[c] = [r for r in domains[c] if ok(var, row, c, r)]
            if all(domains[c] for c in free) and backtrack():
                return True
            domains.update(saved); del assignment[var]                         # undo and try the next row
        return False
    backtrack()
    return count[0], [assignment[c] + 1 for c in range(n)]
print(" n   plain backtracking   forward checking   MRV + forward checking")
for n in (8, 12, 16):
    a, b, c = solve(n)[0], solve(n, fc=True)[0], solve(n, mrv=True, fc=True)[0]
    print(f"{n:2d} {a:20,d} {b:18,d} {c:24,d}   assignments")
print("solution for n = 8:", solve(8, mrv=True, fc=True)[1])
```

</PyRunner>

</div>

---
layout: prism
heading: 국소 탐색과 문제의 구조
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">국소 탐색</span>(3주차)도 CSP에 쓸 수 있습니다. 제약 몇 개를 위반하는 완전한 배정에서 시작해 고쳐 나갑니다.
  - <span class="hl">최소 충돌</span>(min-conflicts): 충돌에 관여한 변수 하나를 골라, 위반하는 제약이 가장 적은 값을 줍니다.
  - 퀸이 백만 개인 $n$-퀸 문제도 초기 배정 뒤에 평균 50단계 정도에 풉니다.
  - 문제에 해가 없다는 것은 증명하지 못합니다.

- 제약 그래프의 <span class="hl">구조</span>가 문제를 쉽게 만들 수 있습니다.
  - <span class="hl">독립적인 부분 문제</span>는 따로 풉니다: 한국 지도의 제주.
  - <span class="hl">트리 구조</span>의 CSP(순환이 없는 제약 그래프)는 되돌아감 없이 $O(nd^2)$ 시간에 풀립니다.
  - 거의 트리인 그래프: 변수 몇 개에 값을 주어 나머지를 트리로 만듭니다. 한국 지도에서 충북과 전북에 값을 주면 나머지 지역은 충남 – 경기 – 강원 – 경북 – 경남 – 전남의 사슬이 됩니다.

- 일반적인 CSP는 NP-완전이므로 모든 문제에서 빠른 알고리즘은 없습니다. 순서 휴리스틱, 추론, 구조가 실제 문제를 풀 수 있게 만듭니다.

- 실제 해결기(시간표, 일정 계획, 제품 구성)는 이 두 주의 기법을 모두 결합합니다.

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

- <span class="hl">백트래킹 탐색</span>은 깊이 우선으로 한 번에 변수 하나에 값을 주고, 변수에 가능한 값이 없으면 되돌아갑니다. 교환 법칙 덕분에 트리의 잎이 $n! \cdot d^n$개에서 $d^n$개로 줄어듭니다.

- <span class="hl">MRV</span>는 남은 값이 가장 적은 변수를 고르고(먼저 실패하기), <span class="hl">차수 휴리스틱</span>이 동점을 깹니다.

- <span class="hl">LCV</span>는 이웃에게 가장 많은 선택지를 남기는 값을 먼저 시도합니다(먼저 성공하기).

- <span class="hl">전방 점검</span>은 값을 준 변수의 이웃에서 모순되는 값을 지웁니다. <span class="hl">MAC</span>는 지워진 값을 AC-3로 전파해서 막다른 길을 더 일찍 찾습니다.

- <span class="hl">최소 충돌</span> 국소 탐색과 제약 그래프의 <span class="hl">구조</span>(독립적인 부분 문제, 트리)가 큰 CSP를 풀 수 있게 합니다.

- 이 기법들 중 어느 것도 특정 문제에 대한 지식을 쓰지 않습니다. 이것이 분해된 표현의 이점입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">5주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">지식 기반 에이전트 · 논리 · 명제 논리</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지식 기반 에이전트</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">지식 베이스, TELL과 ASK</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">웜퍼스 세계</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">논리</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">명제 논리</span></p>
  </div>

</div>

---
layout: prism
heading: 지식 기반 에이전트
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.929em;">

- 2~4주차의 탐색 에이전트는 좁은 의미로만 무언가를 압니다. 전이 모형이 각 행동의 결과를 알려 줄 뿐입니다. "저 칸에는 구덩이가 있을 수밖에 없다"와 같은 결론은 내리지 못합니다.

- <span class="hl">지식 기반 에이전트</span>(knowledge-based agent)는 <span class="hl">지식 베이스</span>(KB)를 가집니다. 지식 표현 언어로 적은 <span class="hl">문장</span>(sentence)의 집합이며, 각 문장은 세계에 대한 어떤 주장입니다.

- 두 가지 연산
  - <span class="hl">TELL</span>: 지식 베이스에 새 문장을 추가합니다 (예: 지금의 지각).
  - <span class="hl">ASK</span>: 지식 베이스에서 무엇이 따라 나오는지 질의합니다 (예: 어느 행동이 안전한가).
  - 질의에 답하려면 <span class="hl">추론</span>(inference), 즉 기존 문장에서 새 문장을 이끌어 내는 일이 필요합니다.

- 에이전트는 매 시점에 세 가지를 합니다. 지각한 것을 KB에 TELL하고, 어떤 행동을 할지 KB에 ASK하고, 그 행동을 했다고 KB에 TELL합니다.

- 이것이 <span class="hl">선언적</span>(declarative) 접근입니다. 모든 상황에 대한 행동을 프로그래밍하는 대신(절차적 접근), 에이전트가 알아야 할 것을 알려 줍니다.
  - 같은 에이전트 프로그램이 어떤 과업에도 동작하고, 에이전트는 설계자가 예상하지 못한 방식으로 지식을 쓸 수 있습니다.

</div>

---
layout: prism
heading: 웜퍼스 세계
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">웜퍼스 세계</span>(wumpus world): 4 × 4 동굴. 에이전트는 (1,1)에서 시작합니다. 칸 $(x, y)$의 $x$는 열, $y$는 행입니다.

- 동굴 어딘가에 괴물 <span class="hl">웜퍼스</span> 한 마리, <span class="hl">구덩이</span> 여러 개, <span class="hl">금</span> 하나가 있습니다. 웜퍼스나 구덩이가 있는 칸에 들어가면 죽습니다.

- 에이전트는 자기가 있는 칸에서만 지각합니다.
  - <span class="hl">미풍</span>(breeze): 상하좌우로 이웃한 칸에 구덩이가 있음
  - <span class="hl">악취</span>(stench): 이웃한 칸에 웜퍼스가 있음
  - <span class="hl">반짝임</span>(glitter): 이 칸에 금이 있음

- 과업 환경: 부분 관측 가능, 결정적, 순차적, 단일 에이전트.

- 에이전트는 동굴의 지도를 모릅니다. 지각과 규칙에서 어느 칸이 안전한지 <span class="hl">추론</span>해야 합니다.

</div>
<div>

<svg viewBox="0 0 270 268" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #5c60a8;">에이전트</text>
  <rect x="24" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="159.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <rect x="24" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">구덩이</text>
  <rect x="24" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="39.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <rect x="84" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">악취</text>
  <rect x="84" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="84" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="91.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #b08900;">금</text>
  <text x="114.0" y="107.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <rect x="84" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">웜퍼스</text>
  <rect x="144" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="151.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <text x="174.0" y="167.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">악취</text>
  <rect x="144" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">구덩이</text>
  <rect x="144" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="39.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <rect x="204" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="234.0" y="211.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <text x="234.0" y="227.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">악취</text>
  <rect x="204" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="234.0" y="159.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #374151;">구덩이</text>
  <rect x="204" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="234.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <rect x="204" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="218.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="114.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="158.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="174.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="10" y="98.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="234.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="38.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
</svg>

</div>
</div>

---
layout: prism
heading: 웜퍼스 세계에서의 추론
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.933em;">

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 에이전트의 지식이 자라는 과정 (오른쪽은 세 칸을 방문한 뒤의 지식)

- <span class="hl">(1,1)</span>: 미풍도 악취도 없습니다. 따라서 (1,2)와 (2,1)은 안전합니다.

- <span class="hl">(1,2)</span>: 미풍. (1,3)이나 (2,2)에 구덩이가 있습니다. 어느 쪽인지는 아직 모릅니다. (1,1)로 돌아갑니다.

- <span class="hl">(2,1)</span>: 악취가 있고 미풍은 없습니다.
  - 미풍이 없으므로 (2,2)와 (3,1)에는 구덩이가 없습니다. 따라서 구덩이는 <span class="hl">(1,3)</span>에 있습니다.
  - 악취가 있으므로 웜퍼스는 (2,2)나 (3,1)에 있습니다. 그런데 (1,2)에서는 악취가 없었으므로 (2,2)는 아닙니다. 웜퍼스는 <span class="hl">(3,1)</span>에 있습니다.
  - 따라서 (2,2)는 <span class="hl">안전</span>합니다.

- 결론 하나하나가 서로 다른 시점에 서로 다른 칸에서 얻은 지각을 결합한 것입니다. 지각한 것과 규칙이 옳다면 결론도 <span class="hl">반드시</span> 옳습니다.

</div>
<div>

<svg viewBox="0 0 270 268" style="width: 100%; display: block; margin: 0 auto;">
  <rect x="24" y="184" width="60" height="60" style="fill: #eef2ff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="24" y="124" width="60" height="60" style="fill: #eef2ff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="151.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4a6fa5;">미풍</text>
  <text x="54.0" y="167.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="24" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="99.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #dc2626;">구덩이!</text>
  <rect x="24" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="84" y="184" width="60" height="60" style="fill: #eef2ff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="211.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">악취</text>
  <text x="114.0" y="227.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="84" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="114.0" y="159.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #4ba08f;">OK</text>
  <rect x="84" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="84" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="174.0" y="219.0" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #dc2626;">웜퍼스!</text>
  <rect x="144" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="144" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="184" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="124" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="64" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <rect x="204" y="4" width="60" height="60" style="fill: #ffffff; stroke: #6b7280; stroke-width: 1;"/>
  <text x="54.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="10" y="218.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">1</text>
  <text x="114.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="10" y="158.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">2</text>
  <text x="174.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="10" y="98.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">3</text>
  <text x="234.0" y="260" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
  <text x="10" y="38.0" text-anchor="middle" style="font-size: 11px; fill: currentColor;">4</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: "Playground: 웜퍼스 세계"
---

<WumpusPlayground lang="ko" />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지식 기반 에이전트</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">논리</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">구문, 의미론, 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">함축과 추론</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">명제 논리</span></p>
  </div>

</div>

---
layout: prism
heading: "논리: 구문과 의미론"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 논리는 문장을 위한 형식 언어이며 두 부분으로 이루어집니다.

- <span class="hl">구문</span>(syntax): 어떤 문자열이 올바르게 만들어진 문장인가.
  - 산술에서 "$x + y = 4$"는 문장이고 "$x4y+ =$"는 문장이 아닙니다.

- <span class="hl">의미론</span>(semantics): 문장이 무엇을 뜻하는가. 가능한 세계 각각에서 각 문장의 <span class="hl">참 거짓</span>을 정의합니다.
  - "$x + y = 4$"는 $x = 1$, $y = 3$인 세계에서 참이고, $x = 1$, $y = 1$인 세계에서 거짓입니다.

- <span class="hl">모델</span>(model)은 가능한 세계를 수학적으로 추상화한 것입니다. 문장들이 말하는 모든 것에 값을 정해 줍니다.
  - 문장 $\alpha$가 모델 $m$에서 참이면 $m$이 $\alpha$를 <span class="hl">만족한다</span>고 하거나 $m$이 $\alpha$의 모델이라고 합니다.
  - $M(\alpha)$는 $\alpha$의 모든 모델의 집합입니다.

- 웜퍼스 세계에서 모델은 칸마다 구덩이가 있는지를 말합니다. 에이전트가 아는 것이 많아질수록 가능한 모델은 줄어듭니다.

- 고전 논리에서 모든 문장은 각 모델에서 참이거나 거짓입니다. "절반만 참"은 없습니다.

---
layout: prism
heading: 함축
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.905em;">

<div style="display: grid; grid-template-columns: 1.75fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">함축</span>(entailment): $\alpha$가 참인 모든 모델에서 $\beta$도 참이면 $\alpha$가 $\beta$를 함축한다고 하고 $\alpha \models \beta$로 적습니다.

$$\alpha \models \beta \iff M(\alpha) \subseteq M(\beta)$$

- 예: 에이전트가 (1,1)에서 아무것도 느끼지 못했고 (1,2)에서 미풍을 느꼈습니다. 칸 (2,1), (2,2), (1,3)에 구덩이가 있는지에 따라 모델은 $2^3 = 8$개입니다.

- KB(규칙과 지각)는 그중 <span class="hl">3개</span>에서 참입니다.

- $\alpha_1$ = "(2,1)에 구덩이가 없다": KB가 참인 모든 모델에서 참입니다. $\text{KB} \models \alpha_1$.

- $\alpha_2$ = "(2,2)에 구덩이가 없다": KB가 참인 모델 중 두 개에서 거짓입니다. $\text{KB} \not\models \alpha_2$.
  - 에이전트는 (2,2)가 안전하다고도, 위험하다고도 결론 내릴 수 없습니다.

</div>
<div>

<div style="font-size: 0.82em;">

| $P_{2,1}$ | $P_{2,2}$ | $P_{1,3}$ | KB | $\alpha_1$ | $\alpha_2$ |
|---|---|---|---|---|---|
| F | F | F | F | T | T |
| F | F | T | <span class="hl">T</span> | <span class="hl">T</span> | <span class="hl">T</span> |
| F | T | F | <span class="hl">T</span> | <span class="hl">T</span> | <span class="hl">F</span> |
| F | T | T | <span class="hl">T</span> | <span class="hl">T</span> | <span class="hl">F</span> |
| T | F | F | F | F | T |
| T | F | T | F | F | T |
| T | T | F | F | F | F |
| T | T | T | F | F | F |

</div>

</div>
</div>

</div>

---
layout: prism
heading: 추론
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 함축은 지식 베이스에서 무엇이 <span class="hl">따라 나오는지</span>를 말합니다. <span class="hl">추론</span>은 그것을 찾아내는 절차입니다.
  - 비유: KB에서 따라 나오는 것 전체가 건초 더미이고 $\alpha$가 바늘입니다. 함축은 바늘이 건초 더미 안에 있다는 것이고, 추론은 그 바늘을 찾는 일입니다.
  - 추론 알고리즘 $i$가 KB에서 $\alpha$를 이끌어 내면 $\text{KB} \vdash_i \alpha$로 적습니다.

- <span class="hl">모델 점검</span>(model checking): 모든 모델을 열거하고, KB가 참인 모든 모델에서 $\alpha$가 참인지 확인합니다. 앞 슬라이드에서 한 일입니다.

- 추론 알고리즘의 두 가지 성질
  - <span class="hl">건전성</span>(sound, 진리 보존): 함축되는 문장만 이끌어 냅니다. 건전하지 않은 알고리즘은 없는 것을 지어냅니다.
  - <span class="hl">완결성</span>(complete): 함축되는 문장은 모두 이끌어 낼 수 있습니다.

- 모델의 수가 유한하면 모델 점검은 건전하고 완결적입니다.

- KB가 실제 세계에서 참이라면, 건전한 절차로 이끌어 낸 문장도 모두 실제 세계에서 참입니다.
  - 추론은 구문, 즉 에이전트의 메모리에 있는 문장을 다룹니다. 그 결론은 세계 자체에 대해 성립합니다.

---
layout: prism
heading: "연습: 손으로 하는 함축"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 에이전트가 앞 슬라이드의 동굴에서 (1,1), (1,2), (2,1)을 방문했습니다. 이번에는 <span class="hl">웜퍼스</span>만 생각합니다.

- 지식 베이스
  - 웜퍼스는 정확히 한 마리이고, 방문한 칸에는 없습니다.
  - 어떤 칸에 악취가 있는 것은 이웃한 칸에 웜퍼스가 있는 것과 같습니다.
  - 지각: (1,1)에 악취 없음, (1,2)에 악취 없음, (2,1)에 악취 있음.

- 모델은 웜퍼스의 위치입니다. 방문하지 않은 칸이 13개이므로 모델은 13개입니다.

- (a) 지식 베이스는 어느 모델에서 참인가요?

- (b) KB는 "웜퍼스가 (3,1)에 있다"를 함축하나요?

- &#40;c&#41; 에이전트가 (1,2)를 방문하지 <span class="hl">않았다고</span> 합시다. 이제 KB는 어느 모델에서 참인가요? "웜퍼스가 (3,1)에 있다"를 함축하나요? "웜퍼스가 (2,2) 또는 (3,1)에 있다"는 함축하나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 함축"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) (2,1)의 악취는 웜퍼스가 (2,1)의 이웃인 (2,2)나 (3,1)에 있다는 뜻입니다. (1,1)은 방문한 칸입니다.
  - (1,2)에 악취가 없으므로 웜퍼스는 (1,3)에도 (2,2)에도 없습니다.
  - KB는 모델 <span class="hl">하나</span>에서만 참입니다. 웜퍼스가 (3,1)에 있는 모델입니다.

- (b) <span class="hl">함축합니다</span>. 이 문장은 KB의 모든 모델에서 참이고, 그런 모델은 하나뿐입니다.

- &#40;c&#41; (1,2)의 지각이 없으면 KB는 모델 <span class="hl">두 개</span>에서 참입니다. 웜퍼스가 (2,2)에 있거나 (3,1)에 있습니다.
  - "웜퍼스가 (3,1)에 있다"는 그중 하나에서 거짓입니다. <span class="hl">함축되지 않습니다</span>.
  - "웜퍼스가 (2,2) 또는 (3,1)에 있다"는 둘 다에서 참입니다. <span class="hl">함축됩니다</span>.

- 함축되지 않는다는 것은 거짓이라는 뜻이 아닙니다. KB는 "웜퍼스가 (3,1)에 없다"도 함축하지 않습니다. 에이전트가 아직 모를 뿐입니다.

- 지식이 늘면 모델이 줄고, 모델이 줄면 함축되는 문장이 늘어납니다. (1,2)의 지각이 모델 하나를 없애서 가능성을 확신으로 바꾸었습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지식 기반 에이전트</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">논리</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">명제 논리</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">문장과 진리표</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모델 점검에 의한 추론</span></p>
  </div>

</div>

---
layout: prism
heading: "명제 논리: 구문"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.873em;">

- <span class="hl">명제 논리</span>(propositional logic)는 가장 단순한 논리입니다. <span class="hl">원자 문장</span>은 명제 기호이며, 각 기호는 참 또는 거짓인 진술 하나를 나타냅니다.
  - $P_{1,3}$: "(1,3)에 구덩이가 있다". $\;B_{1,2}$: "(1,2)에 미풍이 있다". 기호에는 내부 구조가 없습니다.

- <span class="hl">복합 문장</span>은 다섯 가지 연결사로 만듭니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| 연결사 | 이름 | 예 | 읽는 법 |
|---|---|---|---|
| $\neg$ | 부정 | $\neg P_{1,1}$ | $P_{1,1}$이 아니다 |
| $\land$ | 논리곱 | $B_{1,2} \land \neg B_{1,1}$ | 그리고 |
| $\lor$ | 논리합 | $P_{2,2} \lor P_{1,3}$ | 또는 (하나 또는 둘 다) |
| $\Rightarrow$ | 함의 | $P_{1,3} \Rightarrow B_{1,2}$ | ...이면 ...이다 |
| $\Leftrightarrow$ | 쌍조건 | $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ | ...일 때 그리고 그때에만 |

</div>

- 우선순위는 높은 것부터 $\neg$, $\land$, $\lor$, $\Rightarrow$, $\Leftrightarrow$입니다. 따라서 $\neg A \land B \Rightarrow C$는 $((\neg A) \land B) \Rightarrow C$를 뜻합니다.

- <span class="hl">리터럴</span>(literal)은 원자 문장 또는 그 부정입니다: $P_{1,3}$과 $\neg P_{1,3}$.

</div>

---
layout: prism
heading: "명제 논리: 의미론"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.878em;">

- <span class="hl">모델</span>은 모든 명제 기호에 참 또는 거짓을 정해 줍니다. 기호가 $n$개이면 모델은 $2^n$개입니다.

- 복합 문장이 어떤 모델에서 참인지는 연결사의 <span class="hl">진리표</span>에서 나옵니다.

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.86em;">

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \Rightarrow Q$ | $P \Leftrightarrow Q$ |
|---|---|---|---|---|---|---|
| F | F | T | F | F | <span class="hl">T</span> | T |
| F | T | T | F | T | <span class="hl">T</span> | F |
| T | F | F | F | T | F | F |
| T | T | F | T | T | T | T |

</div>

- $P \Rightarrow Q$는 $P$가 참이고 $Q$가 거짓일 때만 거짓입니다. "$P$가 참이면 $Q$가 참이라고 주장하고, 그렇지 않으면 아무 주장도 하지 않는다"는 뜻입니다. $P$와 $Q$ 사이에 인과 관계가 있을 필요는 없습니다.
  - $P \Rightarrow Q$의 진리표는 $\neg P \lor Q$와 같습니다.

- 미풍 규칙은 쌍조건이어야 합니다. $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$은 미풍이 구덩이가 있을 때 <span class="hl">그리고 그때에만</span> 생긴다는 뜻입니다. 함의 $P_{1,2} \Rightarrow B_{1,1}$만으로는 구덩이 없이 미풍이 있는 것이 허용됩니다.

</div>

---
layout: prism
heading: 간단한 지식 베이스
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.908em;">

- 에이전트가 (1,1)과 (1,2)를 방문한 뒤의 구덩이에 대한 지식을 명제 논리로 적습니다.

- 기호: $P_{x,y}$는 $(x, y)$에 구덩이가 있으면 참이고, $B_{x,y}$는 $(x, y)$에 미풍이 있으면 참입니다.

- 세계의 규칙
  - $R_1$: $\neg P_{1,1}$ — 시작 칸에는 구덩이가 없습니다
  - $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$
  - $R_3$: $B_{1,2} \Leftrightarrow (P_{1,1} \lor P_{2,2} \lor P_{1,3})$

- 지각
  - $R_4$: $\neg B_{1,1}$ — (1,1)에 미풍 없음
  - $R_5$: $B_{1,2}$ — (1,2)에 미풍 있음

- 지식 베이스는 논리곱 $R_1 \land R_2 \land R_3 \land R_4 \land R_5$입니다. TELL로 문장을 추가하면 논리곱의 항이 하나 늘어납니다.

- 명제 논리에서는 미풍 규칙이 <span class="hl">칸마다 하나씩</span> 필요합니다. "모든 칸에 대해"를 한 번에 말할 수 없습니다. 이 한계가 다음 주의 1차 논리로 이어집니다.

</div>

---
layout: prism
heading: 열거에 의한 추론
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.876em;">

- <span class="hl">진리표 열거</span>에 의한 추론: 기호가 7개이므로 모델은 $2^7 = 128$개입니다. 각 모델에서 $R_1, \ldots, R_5$를 평가합니다.

<div style="font-size: 0.78em; margin: 0.3rem auto 0 auto; width: 92%;">

| $B_{1,1}$ | $B_{1,2}$ | $P_{1,1}$ | $P_{1,2}$ | $P_{2,1}$ | $P_{2,2}$ | $P_{1,3}$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ | KB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F | F | F | F | F | F | F | T | T | T | T | F | F |
| ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ |
| F | T | F | F | F | F | T | T | T | T | T | T | <span class="hl">T</span> |
| F | T | F | F | F | T | F | T | T | T | T | T | <span class="hl">T</span> |
| F | T | F | F | F | T | T | T | T | T | T | T | <span class="hl">T</span> |
| ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ | ⋮ |
| T | T | T | T | T | T | T | F | T | T | F | T | F |

</div>

- KB는 128개 중 <span class="hl">3개</span>의 모델에서만 참입니다. 세 모델 모두에서 $P_{2,1}$과 $P_{1,2}$는 거짓입니다: $\text{KB} \models \neg P_{2,1}$, $\text{KB} \models \neg P_{1,2}$.

- $P_{2,2}$는 그중 둘에서 참이고 하나에서 거짓입니다. $P_{2,2}$도 $\neg P_{2,2}$도 함축되지 않지만 $\text{KB} \models P_{2,2} \lor P_{1,3}$입니다.

- 이 알고리즘은 건전하고 완결적이지만 시간이 $O(2^n)$입니다. 다음 주에는 모델을 열거하지 않는 추론을 배웁니다.

</div>

---
layout: prism
heading: "연습: 진리표"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 명제 기호 세 개: $R$("지난밤에 비가 왔다"), $S$("스프링클러가 켜져 있었다"), $W$("잔디가 젖어 있다").

- 우리는 두 규칙 $R \Rightarrow W$와 $S \Rightarrow W$를 압니다.

- (a) 8개의 모델에 대해 두 규칙의 진리표를 적으세요. 두 규칙이 모두 참인 모델은 몇 개인가요?

- (b) 오늘 아침 잔디가 젖어 있습니다. 지식 베이스에 $W$를 추가합니다. KB는 $R$을 함축하나요?

- &#40;c&#41; 다른 날 아침에는 잔디가 말라 있습니다. KB는 두 규칙과 $\neg W$입니다. $\neg R$을 함축하나요?

- (d) (b)와 &#40;c&#41;의 차이를 한 문장으로 설명하세요.

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 진리표"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- (a) 두 규칙은 <span class="hl">5개</span>의 모델에서 모두 참입니다 (오른쪽 표).

- (b) <span class="hl">함축하지 않습니다</span>. $W$가 참인 KB의 모델은 4개이고, 그중 2개에서 $R$이 거짓입니다. 스프링클러 때문일 수도 있고, 표에 없는 다른 이유 때문일 수도 있습니다.

- &#40;c&#41; <span class="hl">함축합니다</span>. $W$가 거짓인 KB의 모델은 $R$, $S$, $W$가 모두 거짓인 것 하나뿐이고, 거기서 $\neg R$은 참입니다.

- (d) 함의 $R \Rightarrow W$는 $R$에서 $W$로, 그리고 $\neg W$에서 $\neg R$로만 결론을 허용합니다. $W$에서 $R$로 가는 것은 허용하지 않습니다.

- (b)의 잘못된 추론을 <span class="hl">후건 긍정의 오류</span>라고 합니다. 원인을 추측하는 일(진단)은 논리적 함축이 아니며, 7주차와 9주차의 확률적 추론에서 다룹니다.

</div>
<div>

<div style="font-size: 0.8em;">

| $R$ | $S$ | $W$ | $R \Rightarrow W$ | $S \Rightarrow W$ | 둘 다 |
|---|---|---|---|---|---|
| F | F | F | T | T | <span class="hl">T</span> |
| F | F | T | T | T | <span class="hl">T</span> |
| F | T | F | T | F | F |
| F | T | T | T | T | <span class="hl">T</span> |
| T | F | F | F | T | F |
| T | F | T | T | T | <span class="hl">T</span> |
| T | T | F | F | F | F |
| T | T | T | T | T | <span class="hl">T</span> |

</div>

</div>
</div>

---
layout: prism
heading: "실습: 파이썬으로 만든 진리표 함축"
---

<PyRunner>

```python
from itertools import product
symbols = ["B11", "B12", "P11", "P12", "P21", "P22", "P13"]
KB = [                                                        # every sentence is a function of a model
    lambda m: not m["P11"],                                   # R1
    lambda m: m["B11"] == (m["P12"] or m["P21"]),             # R2: B11 <=> (P12 or P21)
    lambda m: m["B12"] == (m["P11"] or m["P22"] or m["P13"]), # R3
    lambda m: not m["B11"],                                   # R4: percept in (1,1)
    lambda m: m["B12"],                                       # R5: percept in (1,2)
]
def models():
    for values in product([False, True], repeat=len(symbols)):
        yield dict(zip(symbols, values))
def tt_entails(kb, alpha):                                    # is alpha true in every model of the KB?
    return all(alpha(m) for m in models() if all(rule(m) for rule in kb))
kb_models = [m for m in models() if all(rule(m) for rule in KB)]
print(len(list(models())), "models,", len(kb_models), "of them satisfy the KB")
for m in kb_models:
    print("  pits in:", [s for s in symbols if s[0] == "P" and m[s]])
queries = {"not P21": lambda m: not m["P21"], "not P12": lambda m: not m["P12"], "P22": lambda m: m["P22"],
           "not P22": lambda m: not m["P22"], "P22 or P13": lambda m: m["P22"] or m["P13"]}
for name, alpha in queries.items():
    print(f"KB entails {name:10s}:", tt_entails(KB, alpha))
KB.append(lambda m: not m["P22"])                             # TELL: the agent learns that (2,2) has no pit
print("after TELL(not P22), KB entails P13:", tt_entails(KB, lambda m: m["P13"]))
```

</PyRunner>

---
layout: prism
heading: 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">지식 기반 에이전트</span>는 문장으로 이루어진 지식 베이스를 가지고, TELL로 문장을 추가하고 ASK로 질의합니다.

- 논리에는 <span class="hl">구문</span>(어떤 문장이 있는가)과 <span class="hl">의미론</span>(각 문장이 어느 모델에서 참인가)이 있습니다.

- <span class="hl">함축</span>: $\alpha$의 모든 모델에서 $\beta$가 참이면 $\alpha \models \beta$입니다. 추론 알고리즘은 <span class="hl">건전</span>하고 <span class="hl">완결적</span>이어야 합니다.

- <span class="hl">명제 논리</span>는 명제 기호와 $\neg$, $\land$, $\lor$, $\Rightarrow$, $\Leftrightarrow$로 문장을 만듭니다. 진리표 열거는 $O(2^n)$ 시간에 함축을 판정합니다.

- <span class="hl">다음 주 (W06)</span>: 논리 추론과 1차 논리
  - A회차: 명제 정리 증명 (추론 규칙, 분해, 전방 연쇄와 후방 연쇄)
  - B회차: 1차 논리
  - 읽을거리: 교과서 7.5절, 8.1–8.3절과 9.1–9.2절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
