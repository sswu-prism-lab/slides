---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 7 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-7/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">7주차: 지식 표현, 계획, 불확실성</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span class="text-gray-900 dark:text-gray-100">지식 표현, 계획, 불확실성</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지식 표현</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">고전적 계획</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">탐색으로서의 계획</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">불확실성 아래에서의 행동</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">확률</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">베이즈 규칙</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지식 표현</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">온톨로지와 범주</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">상속과 기본값</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">고전적 계획</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">탐색으로서의 계획</span></p>
  </div>

</div>

---
layout: prism
heading: 온톨로지 공학
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.882em;">

- 5~6주차에서 언어(명제 논리와 1차 논리)와 추론 방법을 배웠습니다. 남은 질문은 지식 베이스에 <span class="hl">어떤 내용</span>을 넣을 것인가입니다.

- 장난감 영역에는 술어 몇 개면 됩니다. 실제 영역에는 어디에나 나오는 일반적인 개념이 필요합니다.
  - 객체의 범주, 물질과 측정값, 사건과 시간, 다른 에이전트의 믿음.

- <span class="hl">온톨로지 공학</span>(ontological engineering): 이런 일반적인 개념을 어떻게 표현할지 정하는 일입니다. <span class="hl">온톨로지</span>(ontology)는 한 영역의 어휘, 즉 범주와 관계, 그리고 그것들을 잇는 규칙을 정합니다.

- <span class="hl">상위 온톨로지</span>(upper ontology)는 가장 일반적인 개념(사물, 물리적 객체, 사건, 사람, ...)의 틀입니다. 더 구체적인 개념은 그 아래에 놓입니다.

- 실제로 중요한 이유
  - 서로 다른 사람이 만든 지식 베이스는 온톨로지를 공유해야만 합칠 수 있습니다.
  - 검색 엔진의 지식 그래프, 의학 용어 체계, 상품 분류 체계는 모두 큰 온톨로지입니다.

- 모든 것을 위한 단 하나의 온톨로지는 아직 없습니다. 실제로는 목적에 맞게 온톨로지를 만들며, 좋은 온톨로지는 다시 쓸 수 있을 만큼 일반적입니다.

</div>

---
layout: prism
heading: 범주와 객체
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.861em;">

- 많은 추론은 <span class="hl">범주</span>(category) 수준에서 일어납니다. 객체 하나를 보고, 그 범주를 알아보고, 그 범주에 대해 아는 것을 씁니다.
  - "이것은 노트북이므로 배터리가 있고 닫을 수 있다."

- 1차 논리로 적은 범주
  - 원소: $\textit{Mina} \in \textit{Students}$
  - 하위 범주: $\textit{Students} \subset \textit{Persons}$
  - 모든 원소의 속성: $\forall x\; x \in \textit{Students} \Rightarrow \textit{HasStudentID}(x)$

- <span class="hl">상속</span>(inheritance): 하위 범주의 원소는 그 범주의 원소이므로 범주의 속성을 가집니다.
  - $\textit{Mina} \in \textit{Students}$와 $\textit{Students} \subset \textit{Persons}$에서 $\textit{Mina} \in \textit{Persons}$를 얻고, 그러면 사람에 대한 모든 규칙이 미나에게 적용됩니다.

- 하위 범주 관계는 범주들을 <span class="hl">분류 체계</span>(taxonomy)로 조직합니다. 생물 분류, 도서 분류, 교육과정의 과목 구성과 같은 계층입니다.

- 범주 사이의 관계
  - <span class="hl">서로소</span>(disjoint): 공통 원소가 없습니다. 학부생과 대학원생.
  - <span class="hl">전체 분해</span>(exhaustive decomposition): 합치면 범주 전체를 덮습니다. 모든 학생은 학부생이거나 대학원생입니다.
  - <span class="hl">분할</span>(partition): 서로소이면서 전체 분해입니다.

</div>

---
layout: prism
heading: 의미망과 기본값
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.921em;">

<div style="display: grid; grid-template-columns: 1.9fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">의미망</span>(semantic network): 범주와 객체를 노드로, 관계를 링크로 그립니다. 상속은 링크를 따라 올라가는 것입니다.

- "Polly는 날 수 있는가?" Polly → 앵무새 → 새로 올라가면 "날 수 있음: 예"를 찾습니다.

- "Pip은 날 수 있는가?" 펭귄에서 먼저 "아니오"를 찾습니다. 더 구체적인 범주의 값이 일반적인 범주의 <span class="hl">기본값</span>(default)을 덮어씁니다.

- 1차 논리로는 이것이 어렵습니다.
  - $\forall x\; x \in \textit{Birds} \Rightarrow \textit{CanFly}(x)$와 "펭귄은 날지 못한다"를 함께 적으면 모순입니다.
  - 논리는 <span class="hl">단조적</span>입니다. 문장을 추가해도 이미 함축된 것은 사라지지 않습니다.

- 예외가 있는 기본값을 다루려면 <span class="hl">비단조 추론</span>이 필요합니다. 새 정보가 결론을 취소할 수 있습니다. 또는 확률로 말합니다("대부분의 새는 난다", B회차).

</div>
<div>

<svg viewBox="0 0 330 250" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M150 79 L150 39" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="158.0" y="63.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">부분집합</text>
  <path d="M70 147 L150 105" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="102.0" y="130.0" text-anchor="end" style="font-size: 9.5px; fill: #6b7280;">부분집합</text>
  <path d="M230 147 L150 105" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="198.0" y="130.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">부분집합</text>
  <path d="M70 213 L70 173" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="78.0" y="197.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">원소</text>
  <path d="M230 213 L230 173" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="238.0" y="197.0" text-anchor="start" style="font-size: 9.5px; fill: #6b7280;">원소</text>
  <rect x="108" y="13" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="150" y="30.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">동물</text>
  <rect x="108" y="79" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="150" y="96.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">새</text>
  <rect x="28" y="147" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="70" y="164.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">앵무새</text>
  <rect x="188" y="147" width="84" height="26" rx="5" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.3;"/>
  <text x="230" y="164.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">펭귄</text>
  <rect x="28" y="213" width="84" height="26" rx="13" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.3;"/>
  <text x="70" y="230.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Polly</text>
  <rect x="188" y="213" width="84" height="26" rx="13" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.3;"/>
  <text x="230" y="230.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">Pip</text>
  <text x="200" y="96" style="font-size: 10.5px; font-weight: 700; fill: #4ba08f;">날 수 있음: 예</text>
  <text x="278" y="164" style="font-size: 10.5px; font-weight: 700; fill: #dc2626;">아니오</text>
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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지식 표현</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">고전적 계획</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">상태, 목표, 행동 스키마</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">예제: 배달 로봇</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">탐색으로서의 계획</span></p>
  </div>

</div>

---
layout: prism
heading: 고전적 계획
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.957em;">

- <span class="hl">계획</span>(planning): 초기 상태에서 목표에 이르는 행동의 순서를 찾습니다. 2주차의 탐색 에이전트도 이 일을 했지만 두 가지 한계가 있었습니다.
  - 상태가 블랙박스여서, 문제마다 후속 상태를 만드는 함수와 휴리스틱이 따로 필요했습니다.
  - 새 문제마다 사람이 그 코드를 작성해야 했습니다.

- <span class="hl">고전적 계획</span>(classical planning)은 분해된 표현을 씁니다. 상태는 사실들로 기술하고, 행동은 무엇을 요구하고 무엇을 바꾸는지로 기술합니다. 그러면 계획기 하나가 이 언어로 적은 모든 문제를 풉니다.
  - 환경은 완전 관측 가능하고, 결정적이고, 정적이며, 에이전트는 하나입니다.

- 그 언어가 <span class="hl">PDDL</span>(Planning Domain Definition Language)입니다.

- <span class="hl">상태</span>는 기초 원자 <span class="hl">플루언트</span>(fluent, 시간에 따라 바뀔 수 있는 사실)의 논리곱입니다.
  - $\textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{In}(P_1, \textit{Office}) \land \textit{HandEmpty}$
  - <span class="hl">닫힌 세계 가정</span>(closed-world assumption): 언급되지 않은 플루언트는 모두 거짓입니다.

- <span class="hl">목표</span>는 성립해야 하는 리터럴의 논리곱입니다: $\textit{In}(P_1, \textit{Lab}) \land \textit{In}(P_2, \textit{Office})$. 이것들을 포함하는 상태는 로봇이 어디에 있든 모두 목표 상태입니다.

</div>

---
layout: prism
heading: 행동 스키마
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.841em;">

- <span class="hl">행동 스키마</span>(action schema)는 변수를 써서 행동의 한 부류 전체를 기술합니다. <span class="hl">전제 조건</span>(precondition, 실행 전에 성립해야 하는 것)과 <span class="hl">효과</span>(effect, 바뀌는 것)로 이루어집니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.86em;">

| 행동 | 전제 조건 | 효과 |
|---|---|---|
| $\textit{Move}(a, b)$ | $\textit{At}(\textit{Robot}, a) \land \textit{Adjacent}(a, b)$ | $\neg \textit{At}(\textit{Robot}, a) \land \textit{At}(\textit{Robot}, b)$ |
| $\textit{Pick}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{In}(p, r) \land \textit{HandEmpty}$ | $\neg \textit{In}(p, r) \land \neg \textit{HandEmpty} \land \textit{Holding}(p)$ |
| $\textit{Drop}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{Holding}(p)$ | $\textit{In}(p, r) \land \textit{HandEmpty} \land \neg \textit{Holding}(p)$ |

</div>

- 기초 행동은 상태 $s$가 전제 조건의 양의 리터럴을 모두 포함하면 $s$에서 <span class="hl">적용 가능</span>합니다.

- 효과의 양의 리터럴이 <span class="hl">추가 목록</span>(add list), 부정된 리터럴이 <span class="hl">삭제 목록</span>(delete list)입니다. 행동의 결과는 다음과 같습니다.

$$\text{RESULT}(s, a) = (s - \text{DEL}(a)) \cup \text{ADD}(a)$$

- 효과에 언급되지 않은 것은 모두 그대로 남습니다. 스키마는 바뀌지 <span class="hl">않는</span> 것을 나열할 필요가 없으며, 이 단순한 설정에서는 그것으로 프레임 문제가 해결됩니다.

- 스키마 세 개가 이 영역의 모든 행동을 기술합니다. 방 3개와 물건 2개에 대해 이동 4개, 집기 6개, 놓기 6개입니다.

</div>

---
layout: prism
heading: "예제: 배달 로봇"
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

- 방 세 개가 한 줄로 이어져 있습니다: 실험실(Lab) – 복도(Hall) – 사무실(Office). 로봇은 물건을 한 번에 하나만 들 수 있습니다.

- 초기 상태
  - $\textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{HandEmpty}$
  - $\textit{In}(P_1, \textit{Office}) \land \textit{In}(P_2, \textit{Lab})$

- 목표: 두 물건의 자리를 바꿉니다.
  - $\textit{In}(P_1, \textit{Lab}) \land \textit{In}(P_2, \textit{Office})$

- <span class="hl">계획</span>(plan)은 초기 상태에서 차례로 적용할 수 있고 목표를 만족하는 상태로 끝나는 행동의 순서입니다. 가장 짧은 계획은 행동 9개입니다.
  - $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Pick}(P_2, \textit{Lab})$, $\textit{Move}(\textit{Lab}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Office})$, $\textit{Drop}(P_2, \textit{Office})$,
  - $\textit{Pick}(P_1, \textit{Office})$, $\textit{Move}(\textit{Office}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Drop}(P_1, \textit{Lab})$

</div>
<div>

<svg viewBox="0 0 360 130" style="width: 100%; display: block; margin: 0.2rem auto 0 auto;">
  <rect x="10" y="10" width="104" height="96" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;"/>
  <text x="62" y="124" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">Lab</text>
  <path d="M114 58 L128 58" style="stroke: #6b7280; stroke-width: 5; fill: none;"/>
  <rect x="128" y="10" width="104" height="96" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;"/>
  <text x="180" y="124" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">Hall</text>
  <path d="M232 58 L246 58" style="stroke: #6b7280; stroke-width: 5; fill: none;"/>
  <rect x="246" y="10" width="104" height="96" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;"/>
  <text x="298" y="124" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">Office</text>
  <rect x="36" y="56" width="52" height="24" rx="5" style="fill: #4ba08f;"/><text x="62" y="72.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #ffffff;">P2</text>
  <rect x="272" y="56" width="52" height="24" rx="5" style="fill: #5c60a8;"/><text x="298" y="72.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #ffffff;">P1</text>
  <circle cx="180" cy="50" r="17" style="fill: #c2410c;"/><text x="180" y="54.5" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #ffffff;">로봇</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: "연습: 행동 적용하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 배달 영역과 그 초기 상태 $s_0$를 사용합니다.

$$s_0 = \textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{HandEmpty} \land \textit{In}(P_1, \textit{Office}) \land \textit{In}(P_2, \textit{Lab})$$

- (a) $s_0$에서 적용 가능한 기초 행동은 무엇인가요?

- (b) $\textit{Move}(\textit{Hall}, \textit{Lab})$를 적용하고 이어서 $\textit{Pick}(P_2, \textit{Lab})$를 적용하세요. 각 행동의 추가 목록과 삭제 목록, 그리고 결과 상태 $s_2$를 적으세요.

- &#40;c&#41; $s_2$에서 $\textit{Pick}(P_1, \textit{Office})$는 적용 가능한가요? 어느 전제 조건이 성립하지 않나요?

- (d) 로봇이 두 물건을 한꺼번에 들 수 있다고 합시다. 스키마를 어떻게 바꾸겠습니까? 가장 짧은 계획(행동 9개)이 더 짧아지나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 행동 적용하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

- (a) $\textit{Move}(\textit{Hall}, \textit{Lab})$와 $\textit{Move}(\textit{Hall}, \textit{Office})$뿐입니다. 복도에는 물건이 없고 로봇은 아무것도 들고 있지 않습니다.

- (b) 두 단계:

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.84em;">

| 행동 | 삭제 목록 | 추가 목록 | 이후의 상태 |
|---|---|---|---|
| $\textit{Move}(\textit{Hall}, \textit{Lab})$ | $\textit{At}(\textit{Robot}, \textit{Hall})$ | $\textit{At}(\textit{Robot}, \textit{Lab})$ | $\textit{At}(\textit{Robot}, \textit{Lab})$, $\textit{HandEmpty}$, $\textit{In}(P_1, \textit{Office})$, $\textit{In}(P_2, \textit{Lab})$ |
| $\textit{Pick}(P_2, \textit{Lab})$ | $\textit{In}(P_2, \textit{Lab})$, $\textit{HandEmpty}$ | $\textit{Holding}(P_2)$ | $\textit{At}(\textit{Robot}, \textit{Lab})$, $\textit{Holding}(P_2)$, $\textit{In}(P_1, \textit{Office})$ |

</div>

- &#40;c&#41; <span class="hl">적용할 수 없습니다</span>. 전제 조건 두 개가 성립하지 않습니다: $\textit{At}(\textit{Robot}, \textit{Office})$와 $\textit{HandEmpty}$. $\textit{In}(P_1, \textit{Office})$만 성립합니다.

- (d) $\textit{Pick}$의 전제 조건, 그리고 $\textit{Pick}$과 $\textit{Drop}$의 효과에서 $\textit{HandEmpty}$를 없앱니다. 가장 짧은 계획은 여전히 행동 <span class="hl">9</span>개입니다.
  - 물건마다 집기 한 번과 놓기 한 번이 필요합니다: 행동 4개.
  - 로봇은 한쪽 끝으로 갔다가 반대쪽 끝으로 가고 다시 돌아와야 합니다: 이동 $1 + 2 + 2 = 5$번. 두 물건이 서로 반대 방향으로 가므로 한꺼번에 들어도 줄어드는 것이 없습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지식 표현</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">고전적 계획</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">탐색으로서의 계획</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">전방 탐색과 후방 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">완화된 문제에서 얻는 휴리스틱</span></p>
  </div>

</div>

---
layout: prism
heading: 전방 상태 공간 탐색
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.972em;">

- 계획 문제는 탐색 문제를 정의하므로 2주차의 알고리즘을 그대로 쓸 수 있습니다.
  - 초기 상태: 문제의 초기 상태
  - 행동: 그 상태에서 전제 조건이 성립하는 기초 행동
  - 결과: 삭제 목록을 지우고 추가 목록을 더합니다
  - 목표 검사: 상태가 목표의 모든 리터럴을 포함하는가

- <span class="hl">전방 탐색</span>(progression)은 초기 상태에서 출발해 목표 상태가 나올 때까지 행동을 적용합니다.

- 두 가지 어려움
  - 적용 가능한 행동 중 다수가 목표와 <span class="hl">관련이 없습니다</span>. 방이 100개인 건물의 로봇은 도움이 되지 않는 여러 방향으로 움직일 수 있습니다.
  - 상태 공간이 큽니다. 플루언트가 $n$개이면 상태는 $2^n$개까지 있을 수 있습니다.

- 전방 탐색은 좋은 휴리스틱이 나온 뒤에야 실용적이 되었습니다. 중요한 점은 상태와 행동의 구조가 알려져 있으므로 문제 기술에서 휴리스틱을 <span class="hl">자동으로</span> 만들 수 있다는 것입니다. 영역마다 사람이 고안할 필요가 없습니다.

- 배달 문제에서 너비 우선 탐색은 도달 가능한 45개의 상태 중 37개를 확장한 뒤 9단계 계획을 찾습니다.

</div>

---
layout: prism
heading: 후방 탐색과 휴리스틱
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- <span class="hl">후방 탐색</span>(regression)은 목표에서 출발해 이렇게 묻습니다. 어떤 행동이 마지막 단계로서 이것을 만들어 냈을까?
  - <span class="hl">관련 있는</span> 행동만 고려합니다. 목표의 리터럴을 추가하고 아무것도 삭제하지 않는 행동입니다.
  - 목표 $g$를 행동 $a$에 대해 회귀시키면 새 하위 목표가 됩니다: $g' = (g - \text{ADD}(a)) \cup \text{PRECOND}(a)$.
  - 예: 목표 $\textit{In}(P_1, \textit{Lab})$를 $\textit{Drop}(P_1, \textit{Lab})$에 대해 회귀시키면 $\textit{At}(\textit{Robot}, \textit{Lab}) \land \textit{Holding}(P_1)$이 됩니다.

- <span class="hl">완화된 문제에서 얻는 휴리스틱</span>(2주차와 같음): 문제를 더 쉽게 만들고, 쉬운 문제를 풀어서, 그 비용을 추정값으로 씁니다.
  - <span class="hl">전제 조건 무시</span>: 모든 행동이 언제나 적용 가능합니다. 추정값은 대략 만족되지 않은 목표의 수입니다.
  - <span class="hl">삭제 목록 무시</span>: 어떤 것도 거짓이 되지 않으므로 진전이 취소되지 않습니다. 이 완화된 문제는 훨씬 쉽고, 그 해의 길이가 좋은 추정값입니다.

- 배달 문제에서 확장한 상태의 수 (다음 슬라이드의 playground로 측정). 셋 모두 9단계 계획을 찾습니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.86em;">

| 탐색 | 너비 우선 | A\* (만족되지 않은 목표의 수) | A\* (집기, 운반, 놓기 비용) |
|---|---|---|---|
| 확장한 상태의 수 | 37 | 34 | <span class="hl">18</span> |

</div>

- 둘째 휴리스틱은 제자리에 있지 않은 물건마다 아직 필요한 집기, 놓기, 운반 이동을 셉니다. 빈손으로 하는 이동은 무시하므로 허용적입니다.

</div>

---
layout: prism
heading: "Playground: 배달 로봇의 계획"
---

<PlanPlayground lang="ko" />

---
layout: prism
heading: "실습: 파이썬으로 만든 계획기"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
from collections import deque
rooms, packages = ["Lab", "Hall", "Office"], ["P1", "P2"]
adjacent = {("Lab", "Hall"), ("Hall", "Lab"), ("Hall", "Office"), ("Office", "Hall")}
def actions(state):                                     # (name, delete list, add list) of applicable actions
    here = next(f[1] for f in state if f[0] == "At")
    for r in rooms:
        if (here, r) in adjacent:
            yield f"Move({here}, {r})", {("At", here)}, {("At", r)}
    for p in packages:
        if ("In", p, here) in state and ("HandEmpty",) in state:
            yield f"Pick({p}, {here})", {("In", p, here), ("HandEmpty",)}, {("Holding", p)}
        if ("Holding", p) in state:
            yield f"Drop({p}, {here})", {("Holding", p)}, {("In", p, here), ("HandEmpty",)}
def plan(initial, goal):                                # forward breadth-first search
    frontier, reached, expanded = deque([(initial, [])]), {initial}, 0
    while frontier:
        state, steps = frontier.popleft(); expanded += 1
        if goal <= state:                               # the state contains every literal of the goal
            return steps, expanded
        for name, delete, add in actions(state):
            result = frozenset((state - delete) | add)  # RESULT(s, a) = (s - DEL(a)) + ADD(a)
            if result not in reached:
                reached.add(result); frontier.append((result, steps + [name]))
    return None, expanded
initial = frozenset({("At", "Hall"), ("HandEmpty",), ("In", "P1", "Office"), ("In", "P2", "Lab")})
steps, expanded = plan(initial, {("In", "P1", "Lab"), ("In", "P2", "Office")})
print(f"plan with {len(steps)} actions, {expanded} states expanded")
for i, name in enumerate(steps, 1):
    print(f"  {i}. {name}")
steps, expanded = plan(initial, {("In", "P1", "Hall"), ("In", "P2", "Hall")})
print("another goal, both packages in the hall:", len(steps), "actions,", expanded, "states expanded")
```

</PyRunner>

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.955em;">

- <span class="hl">온톨로지 공학</span>은 지식 베이스에 무엇을 넣을지를 정합니다. 범주와 그 사이의 관계, 그리고 다시 쓸 수 있는 일반적인 개념입니다.

- 범주는 <span class="hl">분류 체계</span>를 이루고, 원소는 범주의 속성을 <span class="hl">상속</span>합니다. 예외가 있는 기본값은 단조적인 논리와 맞지 않습니다.

- <span class="hl">고전적 계획</span>은 상태를 플루언트의 논리곱으로, 행동을 <span class="hl">전제 조건</span>과 <span class="hl">효과</span>(추가 목록과 삭제 목록)를 가진 스키마로 기술합니다.

- 계획 문제는 탐색 문제입니다. <span class="hl">전방 탐색</span>은 초기 상태에서 출발하고, <span class="hl">후방 탐색</span>은 관련 있는 행동에 대해 목표를 회귀시킵니다.

- 분해된 표현 덕분에 <span class="hl">영역에 독립적인 휴리스틱</span>을 얻습니다. 전제 조건이나 삭제 목록을 무시하고 완화된 문제를 풉니다.

- 고전적 계획은 결정적이고 완전 관측 가능한 세계를 가정합니다. 행동이 실패할 수 있거나 상태를 알 수 없으면 에이전트에게 확률이 필요합니다. 두 번째 회차의 주제입니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">7주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">불확실성 아래에서의 행동 · 확률 · 베이즈 규칙</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">불확실성 아래에서의 행동</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">논리만으로는 부족한 이유</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">확률과 효용</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 규칙</span></p>
  </div>

</div>

---
layout: prism
heading: 불확실성 아래에서의 행동
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.853em;">

- 실제 에이전트가 진실 전체를 아는 경우는 드뭅니다. 환경은 부분적으로만 관측되고, 감지기에는 잡음이 있고, 행동의 결과도 확실하지 않습니다.

- 논리 에이전트는 지각과 모순되지 않는 모든 가능한 세계를 고려해야 합니다. 웜퍼스 세계에서 안전이 <span class="hl">증명된</span> 칸이 없으면, 한 칸이 다른 칸보다 훨씬 안전한데도 멈춰 버릴 수 있습니다.

- 의학 진단 규칙을 적어 봅시다.
  - $\textit{Fever} \Rightarrow \textit{Flu}$는 틀렸습니다. 열의 원인은 그 밖에도 많습니다.
  - $\textit{Fever} \Rightarrow \textit{Flu} \lor \textit{Cold} \lor \textit{COVID} \lor \ldots$에는 끝없는 목록이 필요합니다.
  - $\textit{Flu} \Rightarrow \textit{Fever}$도 틀렸습니다. 독감 환자가 모두 열이 나는 것은 아닙니다.

- 여기서 논리가 실패하는 이유는 세 가지입니다.
  - <span class="hl">게으름</span>: 모든 조건과 예외를 나열하기에는 일이 너무 많습니다.
  - <span class="hl">이론적 무지</span>: 의학에는 이 영역에 대한 완전한 이론이 없습니다.
  - <span class="hl">실용적 무지</span>: 규칙을 다 알더라도 이 환자에게 모든 검사를 할 수는 없습니다.

- 에이전트는 <span class="hl">믿음의 정도</span>만 가질 수 있습니다. 그 도구가 확률론입니다. "열이 있을 때 독감일 확률은 0.47"은 우리가 모르거나 나열하고 싶지 않은 모든 것을 요약합니다.

</div>

---
layout: prism
heading: 확률과 효용
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.978em;">

- 믿음만으로는 무엇을 할지 정해지지 않습니다. 예: 중간고사를 보러 집에서 얼마나 일찍 나서야 할까요?

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.86em;">

| 계획 | 제시간에 도착할 확률 | 기다리는 시간 | 기대 효용 |
|---|---|---|---|
| 30분 전에 출발 | 0.70 | 짧음 | $0.70 \times 100 + 0.30 \times (-500) - 6 = -86$ |
| 60분 전에 출발 | 0.95 | 보통 | $0.95 \times 100 + 0.05 \times (-500) - 12 = 58$ |
| 120분 전에 출발 | 0.999 | 긺 | $0.999 \times 100 + 0.001 \times (-500) - 24 = 75.4$ |
| 240분 전에 출발 | 0.9999 | 매우 긺 | $0.9999 \times 100 + 0.0001 \times (-500) - 48 = 51.9$ |

</div>

- 이 수치는 제시간에 도착하면 <span class="hl">효용</span> 100, 시험을 놓치면 −500, 일찍 나선 1분마다 −0.2라고 가정한 것입니다.

- 성공 확률이 가장 높은 계획이 가장 좋은 계획은 아닙니다. 선택은 확률과 선호 모두에 달려 있습니다: <span class="hl">결정 이론 = 확률론 + 효용 이론</span>.

- 에이전트가 행동의 모든 가능한 결과에 대해 평균한 <span class="hl">기대 효용이 최대</span>인 행동(maximum expected utility, MEU)을 고르면 합리적입니다. 효용은 10주차에 다시 나옵니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불확실성 아래에서의 행동</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">확률</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">결합 분포와 조건부 확률</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">독립</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 규칙</span></p>
  </div>

</div>

---
layout: prism
heading: 확률의 기본 표기
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.87em;">

- <span class="hl">가능한 세계</span>(possible world) $\omega$는 상황에 대한 완전한 기술 하나입니다(논리의 용어로는 모델). 세계마다 0과 1 사이의 확률이 있고 그 합은 1입니다.

- <span class="hl">사건</span>(event)은 명제로 기술되는 세계의 집합입니다. 사건의 확률은 그 세계들의 확률의 합입니다. 따라서 $P(\neg a) = 1 - P(a)$, $P(a \lor b) = P(a) + P(b) - P(a \land b)$입니다.
  - 주사위 두 개: $P(\textit{Total} = 11) = P((5,6)) + P((6,5)) = 2/36$.

- <span class="hl">확률 변수</span>(random variable)에는 값의 정의역이 있습니다. $\textit{Flu}$는 참과 거짓, $\textit{Weather}$는 맑음, 비, 흐림, 눈. $\textit{Flu} = \textit{true}$를 $\textit{flu}$로, $\textit{Flu} = \textit{false}$를 $\neg \textit{flu}$로 적습니다.

- <span class="hl">사전</span>(무조건부) 확률: 다른 정보가 없을 때의 믿음, $P(\textit{flu}) = 0.1$.

- <span class="hl">조건부</span>(사후) 확률: 증거가 주어졌을 때의 믿음.

$$P(a \mid b) = \frac{P(a \land b)}{P(b)} \qquad\text{따라서}\qquad P(a \land b) = P(a \mid b)\, P(b) \quad \text{(곱 규칙)}$$

- 굵은 글씨의 $\mathbf{P}(X)$는 <span class="hl">분포</span> 전체, 즉 $X$의 모든 값의 확률입니다. $\mathbf{P}(\textit{Weather}) = \langle 0.6, 0.1, 0.29, 0.01 \rangle$.

</div>

---
layout: prism
heading: 완전 결합 분포를 이용한 추론
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.837em;">

- <span class="hl">완전 결합 분포</span>(full joint distribution)는 모든 변수의 값의 모든 조합에 확률을 줍니다. 어떤 질문에도 답할 수 있지만, 부울 변수가 $n$개이면 $2^n$칸이 필요합니다. 예:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.86em;">

| | $\textit{fever}$, $\textit{cough}$ | $\textit{fever}$, $\neg \textit{cough}$ | $\neg \textit{fever}$, $\textit{cough}$ | $\neg \textit{fever}$, $\neg \textit{cough}$ |
|---|---|---|---|---|
| $\textit{flu}$ | 0.056 | 0.024 | 0.014 | 0.006 |
| $\neg \textit{flu}$ | 0.018 | 0.072 | 0.162 | 0.648 |

</div>

- <span class="hl">주변화</span>(marginalization): 다른 변수를 모두 더해서 없앱니다. $P(\textit{fever}) = 0.056 + 0.024 + 0.018 + 0.072 = 0.17$

- <span class="hl">조건부 확률</span>: 증거와 맞는 칸들만 남기고 그 안에서의 비율을 구합니다.

$$P(\textit{flu} \mid \textit{fever}) = \frac{P(\textit{flu} \land \textit{fever})}{P(\textit{fever})} = \frac{0.056 + 0.024}{0.17} = 0.47$$

- <span class="hl">정규화</span>(normalization): 분모 $P(\textit{fever})$는 $\textit{Flu}$의 두 값에 대해 같습니다. 분자만 계산한 뒤 합이 1이 되도록 나누면 됩니다.

$$\mathbf{P}(\textit{Flu} \mid \textit{fever}) = \alpha \langle 0.08, 0.09 \rangle = \langle 0.47, 0.53 \rangle$$

</div>

---
layout: prism
heading: "연습: 결합 분포표로 하는 추론"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 앞 슬라이드의 완전 결합 분포를 사용합니다.

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.86em;">

| | $\textit{fever}$, $\textit{cough}$ | $\textit{fever}$, $\neg \textit{cough}$ | $\neg \textit{fever}$, $\textit{cough}$ | $\neg \textit{fever}$, $\neg \textit{cough}$ |
|---|---|---|---|---|
| $\textit{flu}$ | 0.056 | 0.024 | 0.014 | 0.006 |
| $\neg \textit{flu}$ | 0.018 | 0.072 | 0.162 | 0.648 |

</div>

- (a) $P(\textit{flu})$와 $P(\textit{cough})$를 구하세요.

- (b) $P(\textit{flu} \lor \textit{fever})$를 구하세요.

- &#40;c&#41; $P(\textit{flu} \mid \textit{fever} \land \textit{cough})$를 구하세요. 열만 있을 때의 0.47과 비교하세요.

- (d) $P(\textit{flu} \mid \textit{fever} \land \neg \textit{cough})$를 구하세요. 기침이 없다는 것도 증거인가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 결합 분포표로 하는 추론"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.946em;">

- (a) $P(\textit{flu}) = 0.056 + 0.024 + 0.014 + 0.006 = 0.10$
  - $P(\textit{cough}) = 0.056 + 0.014 + 0.018 + 0.162 = 0.25$

- (b) 둘 중 적어도 하나가 참인 칸 여섯 개를 더합니다: $0.10 + 0.018 + 0.072 = 0.19$.
  - 또는 논리합의 규칙으로: $P(\textit{flu}) + P(\textit{fever}) - P(\textit{flu} \land \textit{fever}) = 0.10 + 0.17 - 0.08 = 0.19$.

- &#40;c&#41; 증거와 맞는 것은 $\textit{fever}$, $\textit{cough}$ 열뿐입니다.

$$P(\textit{flu} \mid \textit{fever} \land \textit{cough}) = \frac{0.056}{0.056 + 0.018} = \frac{0.056}{0.074} = 0.76$$

- 두 번째 증상이 믿음을 0.47에서 <span class="hl">0.76</span>으로 올립니다.

- (d) $P(\textit{flu} \mid \textit{fever} \land \neg \textit{cough}) = \dfrac{0.024}{0.024 + 0.072} = 0.25$

- 그렇습니다. 증상이 없다는 것은 독감에 반하는 증거입니다. 믿음이 0.47에서 <span class="hl">0.25</span>로 내려갑니다. 확률적 추론은 논리와 달리 비단조적입니다. 새 증거가 믿음을 낮출 수 있습니다.

</div>

---
layout: prism
heading: 독립
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.861em;">

- 한 변수를 아는 것이 다른 변수에 대해 아무것도 알려 주지 않으면 두 변수는 <span class="hl">독립</span>(independent)입니다.

$$P(a \mid b) = P(a) \qquad\text{또는 같은 뜻으로}\qquad P(a \land b) = P(a)\, P(b)$$

- 예: 우리 표에 변수 $\textit{Weather}$(값 4개)를 추가합니다. 완전 결합 분포는 $8 \times 4 = 32$칸이 됩니다. 그러나 오늘의 날씨는 이 환자가 독감인지와 상관이 없습니다.

$$\mathbf{P}(\textit{Flu}, \textit{Fever}, \textit{Cough}, \textit{Weather}) = \mathbf{P}(\textit{Flu}, \textit{Fever}, \textit{Cough})\, \mathbf{P}(\textit{Weather})$$

- 32칸짜리 표 하나를 $8 + 4 = 12$칸의 작은 표 두 개가 대신합니다. 독립인 동전 던지기 $n$번이면 $2^n$개 대신 $n$개의 수면 됩니다.

- 독립은 영역에 대한 지식입니다. 데이터가 아니라 세계가 어떻게 돌아가는지에 대한 이해에서 나옵니다.

- $\textit{Fever}$와 $\textit{Cough}$는 독립일까요? 아닙니다.
  - $P(\textit{fever} \land \textit{cough}) = 0.074$인데 $P(\textit{fever})\, P(\textit{cough}) = 0.17 \times 0.25 = 0.0425$입니다.
  - 둘 다 독감이 원인이므로, 하나를 보면 다른 하나의 가능성이 커집니다.

- 완전한 독립은 드뭅니다. 더 약하고 훨씬 흔한 형태인 <span class="hl">조건부 독립</span>이 확률적 추론을 실용적으로 만듭니다. 베이즈 규칙 다음에 나옵니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불확실성 아래에서의 행동</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">베이즈 규칙</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">인과적 지식과 진단적 지식</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">나이브 베이즈 모델</span></p>
  </div>

</div>

---
layout: prism
heading: 베이즈 규칙
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.833em;">

- 곱 규칙은 두 가지로 적을 수 있습니다: $P(a \land b) = P(a \mid b)\, P(b) = P(b \mid a)\, P(a)$. $P(a)$로 나누면 <span class="hl">베이즈 규칙</span>(Bayes' rule)이 됩니다.

$$P(b \mid a) = \frac{P(a \mid b)\, P(b)}{P(a)} \qquad\qquad P(\textit{cause} \mid \textit{effect}) = \frac{P(\textit{effect} \mid \textit{cause})\, P(\textit{cause})}{P(\textit{effect})}$$

- 유용한 이유: 우리는 대개 <span class="hl">인과</span> 방향인 $P(\textit{effect} \mid \textit{cause})$를 세계가 돌아가는 방식에서 압니다. 필요한 것은 <span class="hl">진단</span> 방향인 $P(\textit{cause} \mid \textit{effect})$입니다.

- 예: 어떤 질병이 인구의 1%에게 있습니다. 검사는 환자의 90%에서 질병을 찾아내고(민감도), 건강한 사람의 5%에게 잘못된 양성을 냅니다. 어떤 사람이 양성 판정을 받았습니다.

$$P(d \mid +) = \frac{P(+ \mid d)\, P(d)}{P(+ \mid d)\, P(d) + P(+ \mid \neg d)\, P(\neg d)} = \frac{0.90 \times 0.01}{0.90 \times 0.01 + 0.05 \times 0.99} = \frac{0.009}{0.0585} = 0.154$$

- 검사가 "90% 정확"한데도 <span class="hl">15%</span>에 불과합니다. 10,000명 중 환자 100명 가운데 90명이 양성이지만, 건강한 9,900명 가운데 495명도 양성입니다.

- 사전 확률 $P(d)$를 무시하는 것은 흔한 실수이며, 기저율 무시라고 부릅니다.

</div>

---
layout: prism
heading: "Playground: 베이즈 규칙"
---

<BayesPlayground lang="ko" />

---
layout: prism
heading: "연습: 손으로 하는 베이즈 규칙"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 스팸 필터가 스팸 메일의 95%와 정상 메일의 2%에 표시를 합니다. 들어오는 메일의 20%가 스팸입니다. 어떤 메일에 표시가 붙었습니다. 그 메일이 스팸일 확률은 얼마인가요?

- (b) 강의의 검사(민감도 90%, 잘못된 양성 5%)를 인구의 0.1%에게만 있는 훨씬 드문 질병에 씁니다. 이제 $P(d \mid +)$는 얼마인가요?

- &#40;c&#41; 사전 확률이 1%인 질병으로 돌아갑니다. 그 사람이 검사를 한 번 더 받았고 다시 양성이 나왔습니다. 그 사람의 실제 상태가 주어지면 두 결과는 독립이라고 가정합니다. 양성이 두 번 나온 뒤 질병이 있을 확률은 얼마인가요?
  - 힌트: 강의의 답 0.154를 새 사전 확률로 쓰세요.

- (d) 한 문장으로: 두 검사 모두 꽤 정확한데도 (a)와 (b)의 답이 이렇게 다른 이유는 무엇인가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 베이즈 규칙"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

- (a) $P(\textit{spam}) = 0.2$일 때:

$$P(\textit{spam} \mid \textit{flag}) = \frac{0.95 \times 0.2}{0.95 \times 0.2 + 0.02 \times 0.8} = \frac{0.19}{0.206} = 0.92$$

- (b) $P(d) = 0.001$일 때:

$$P(d \mid +) = \frac{0.90 \times 0.001}{0.90 \times 0.001 + 0.05 \times 0.999} = \frac{0.0009}{0.05085} = 0.018$$

- &#40;c&#41; 첫 검사 뒤의 사후 확률이 두 번째 검사의 사전 확률이 됩니다.

$$P(d \mid +, +) = \frac{0.90 \times 0.154}{0.90 \times 0.154 + 0.05 \times 0.846} = \frac{0.1385}{0.1808} = 0.77$$

- 양성 한 번이면 15%, 두 번이면 <span class="hl">77%</span>입니다. 증거가 들어올 때마다 믿음을 한 단계씩 갱신합니다.

- (d) <span class="hl">사전 확률</span>이 다릅니다. 메일의 20%가 스팸이지만 질병은 0.1%의 사람에게만 있습니다. 원인이 드물면 양성 결과의 대부분은 원인이 없는 많은 경우에서 나옵니다.

</div>

---
layout: prism
heading: 조건부 독립과 나이브 베이즈
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.839em;">

- $\textit{Fever}$와 $\textit{Cough}$는 독립이 아닙니다. 그러나 환자가 독감인지를 <span class="hl">알고 나면</span>, 기침은 열에 대해 더 알려 주는 것이 없습니다. 둘은 $\textit{Flu}$가 주어졌을 때 <span class="hl">조건부 독립</span>(conditionally independent)입니다.

$$P(\textit{fever} \land \textit{cough} \mid \textit{flu}) = P(\textit{fever} \mid \textit{flu})\, P(\textit{cough} \mid \textit{flu}) \qquad \text{우리 표에서: } 0.56 = 0.8 \times 0.7$$

- 8칸짜리 결합 분포표 전체가 수 5개에서 나옵니다: $P(\textit{flu}) = 0.1$, $\;P(\textit{fever} \mid \textit{flu}) = 0.8$, $\;P(\textit{fever} \mid \neg \textit{flu}) = 0.1$, $\;P(\textit{cough} \mid \textit{flu}) = 0.7$, $\;P(\textit{cough} \mid \neg \textit{flu}) = 0.2$.

- <span class="hl">나이브 베이즈 모델</span>(naive Bayes model): 원인 하나와, 원인이 주어지면 서로 조건부 독립인 여러 결과.

$$\mathbf{P}(\textit{Cause}, e_1, \ldots, e_n) = \mathbf{P}(\textit{Cause}) \prod_{i} \mathbf{P}(e_i \mid \textit{Cause}) \qquad\qquad \mathbf{P}(\textit{Cause} \mid e_1, \ldots, e_n) = \alpha\, \mathbf{P}(\textit{Cause}) \prod_{i} \mathbf{P}(e_i \mid \textit{Cause})$$

- 크기가 <span class="hl">선형</span>으로 늘어납니다. 부울 결과가 $n$개이면 $2^{n+1}$개 대신 $2n + 1$개의 수가 필요합니다.

- 표로 확인: $\mathbf{P}(\textit{Flu} \mid \textit{fever}, \textit{cough}) = \alpha \langle 0.1 \times 0.8 \times 0.7,\; 0.9 \times 0.1 \times 0.2 \rangle = \alpha \langle 0.056, 0.018 \rangle = \langle 0.76, 0.24 \rangle$.

- "나이브"(순진한)라고 부르는 이유는 원인이 주어져도 결과들이 실제로는 독립이 아닌 경우가 많기 때문입니다. 그래도 이 모델은 텍스트 분류 등에서 실제로 잘 동작합니다.

</div>

---
layout: prism
heading: "실습: 나이브 베이즈 스팸 필터"
---

<PyRunner>

```python
from collections import Counter
spam = ["win free prize now", "free money now", "claim your free prize", "win money"]
ham = ["meeting at noon", "project meeting tomorrow", "lunch at noon", "free for lunch tomorrow",
       "see you at the meeting", "project report"]
train = [("spam", text) for text in spam] + [("ham", text) for text in ham]
classes = ["spam", "ham"]
prior = {c: sum(label == c for label, _ in train) / len(train) for c in classes}
counts = {c: Counter(w for label, text in train if label == c for w in text.split()) for c in classes}
vocabulary = {w for _, text in train for w in text.split()}
def likelihood(word, c):                                   # P(word | class) with add-one smoothing
    return (counts[c][word] + 1) / (sum(counts[c].values()) + len(vocabulary))
def classify(text):
    score = dict(prior)                                    # P(class) * product of P(word | class)
    for word in text.split():
        if word in vocabulary:
            for c in classes:
                score[c] *= likelihood(word, c)
    total = sum(score.values())                            # normalization
    return {c: round(score[c] / total, 3) for c in classes}
print("priors:", prior, " vocabulary size:", len(vocabulary))
for word in ["free", "prize", "meeting"]:
    print(f"P({word} | spam) = {likelihood(word, 'spam'):.3f}   P({word} | ham) = {likelihood(word, 'ham'):.3f}")
for text in ["free prize tomorrow", "meeting about the project", "free lunch at the meeting"]:
    print(f"{text!r:30s} ->", classify(text))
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

- 불확실성 아래에서 논리는 게으름과 무지 때문에 실패합니다. 에이전트는 <span class="hl">믿음의 정도</span>를 가지며, 합리적인 에이전트는 <span class="hl">기대 효용</span>을 최대화합니다.

- <span class="hl">완전 결합 분포</span>는 주변화와 정규화로 모든 질의에 답하지만 크기가 지수적입니다.

- <span class="hl">베이즈 규칙</span>은 인과적 지식 $P(\textit{effect} \mid \textit{cause})$를 진단적 믿음 $P(\textit{cause} \mid \textit{effect})$로 바꿉니다. 사전 확률이 중요합니다.

- <span class="hl">독립</span>과 <span class="hl">조건부 독립</span>은 결합 분포를 작은 조각으로 나눕니다. <span class="hl">나이브 베이즈</span> 모델에는 선형 개수의 매개변수면 됩니다.

- <span class="hl">다음 주 (W08)</span>: 중간고사
  - A회차: 중간고사. 범위는 1~7주차입니다: 에이전트, 탐색, 게임, CSP, 논리, 계획, 불확실성.
  - B회차: 시험 해설과 피드백
  - 시험 이후(9주차): 나이브 베이즈를 여러 원인과 결과로 일반화한 베이즈 네트워크

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
