---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 3 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-3/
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
  <h1 style="color:#5c60a8; font-size: 3rem; font-weight: bold; margin: 0rem;">AI융합개론</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">3주차: 뇌와 컴퓨터</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">AI융합학과</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">2027년 봄학기</p>
</div>

---
layout: prism
heading: 강좌 일정
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">인공지능이란 무엇인가</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">대학에서 AI 잘 쓰기</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span class="text-gray-900 dark:text-gray-100">뇌와 컴퓨터</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">지능의 진화</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">뇌의 학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">기계의 학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">시각과 언어</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">중간고사</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">거대 언어 모델</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">AI와 함께 만들기</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">공개 모델과 생태계</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">한계와 책임</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">AI융합의 실제</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">팀 프로젝트 발표 I</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">팀 프로젝트 발표 II</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(화, 75분, 강의)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">뉴런과 시냅스</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">McCulloch–Pitts 뉴런</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">튜링, 컴퓨터, 인공지능의 탄생</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: AI로 공부하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자료를 주고 묻기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 가지 수준으로 설명 듣기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">퀴즈 만들고 풀기</p>
  </div>
</div>

---
layout: prism
heading: 2주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 언어 모델은 <span class="hl">다음에 올 말을 예측</span>해 답합니다. 그럴듯함과 사실은 다르므로 <span class="hl">환각</span>이 생깁니다.

- <span class="hl">수행과 학습은 다릅니다.</span> AI를 대리인이 아니라 튜터, 연습 상대, 검토자로 씁니다.

- 제출하는 모든 것에 대해: <span class="hl">밝힌다, 확인한다, 책임진다</span>.

- 이번 주부터는 처음으로 돌아갑니다. 단순한 부품으로 지능을 만든다는 생각은 어디서 왔을까요?

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 뉴런 하나는 무엇을 <span class="hl">계산</span>할까요?

- 뉴런을 수학으로 흉내 내면 무엇을 만들 수 있고, 무엇을 만들 수 없을까요?

- 뇌와 컴퓨터는 <span class="hl">같은 종류의 기계</span>일까요?

---
layout: prism
heading: 한눈에 보는 연표
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.76em;">

| 연도 | 사건 | 다루는 곳 |
|:---:|---|---|
| 1890년대 | Cajal이 뇌가 서로 떨어진 세포(뉴런)로 이루어져 있다고 주장합니다 | 1절 |
| 1936 | 튜링이 계산하는 기계의 개념을 정의합니다 | 3절 |
| 1943 | McCulloch와 Pitts가 뉴런의 수학 모형을 발표합니다 | 2절 |
| 1945 | 폰 노이만이 프로그램 내장식 컴퓨터의 설계 보고서를 씁니다 | 3절 |
| 1949 | Hebb이 시냅스가 학습에 따라 변한다고 제안합니다 | 5주차 |
| 1950 | 튜링이 "기계가 생각할 수 있는가"를 묻는 논문을 발표합니다 | 3절 |
| 1952 | Hodgkin과 Huxley가 활동전위를 방정식으로 설명합니다 | 1절 |
| 1956 | 다트머스 워크숍: 이 분야에 "인공지능"이라는 이름이 붙습니다 | 3절 |
| 1958 | Rosenblatt이 학습하는 뉴런 모형, 퍼셉트론을 발표합니다 | 6주차 |

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">뉴런과 시냅스</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뉴런의 구조</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">활동전위: 전부 아니면 전무</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">더하고, 비교하고, 내보낸다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">McCulloch–Pitts 뉴런</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">튜링, 컴퓨터, 인공지능의 탄생</span></p>
  </div>

</div>

---
layout: prism
heading: 뉴런의 구조
---

<style>
.slidev-layout ul > li { margin-top: 0.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 뇌는 서로 떨어진 세포인 <span class="hl">뉴런(신경세포)</span>으로 이루어져 있습니다 (Cajal, 1906년 Golgi와 노벨상 공동 수상). 사람의 뇌에는 약 <span class="hl">860억 개</span>가 있습니다.

<div style="width: 46%; margin: 0 auto;">
<svg viewBox="0 0 560 190" style="width:100%;color:#1f2340;" role="img" aria-label="뉴런의 구조: 가지돌기, 세포체, 축삭, 축삭 말단">
<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
<path d="M150 95 L95 50 M120 70 L85 78 M150 95 L80 105 M150 95 L100 150 M118 126 L88 128 M108 60 L112 32" />
<circle cx="170" cy="95" r="28" fill="#f6f6fa" />
<path d="M198 95 L420 95" stroke-width="4" />
<path d="M420 95 L470 55 M420 95 L478 95 M420 95 L470 135" />
</g>
<g fill="currentColor"><circle cx="472" cy="53" r="5" /><circle cx="482" cy="95" r="5" /><circle cx="472" cy="137" r="5" /></g>
<g style="font-size:13px;" fill="currentColor" text-anchor="middle">
<text style="font-size:13px;" x="80" y="178">가지돌기 (입력)</text>
<text style="font-size:13px;" x="170" y="178">세포체 (통합)</text>
<text style="font-size:13px;" x="310" y="80">축삭 (전달)</text>
<text style="font-size:13px;" x="478" y="178">축삭 말단 (출력)</text>
</g>
<g fill="none" stroke="#5c60a8" stroke-width="2"><path d="M30 120 L62 120 M54 114 L62 120 L54 126" /><path d="M500 120 L532 120 M524 114 L532 120 L524 126" /></g>
</svg>
</div>

<div style="margin: 0rem auto 0 auto; width: 80%; font-size: 0.76em;">

| 부분 | 하는 일 | 비유 |
|---|---|---|
| **가지돌기** | 다른 뉴런이 보낸 신호를 받습니다 | 입력 단자 |
| **세포체** | 받은 신호를 모읍니다 | 덧셈기 |
| **축삭** | 신호를 멀리 전달합니다 | 전선 |
| **축삭 말단** | 다음 뉴런에 신호를 넘깁니다 | 출력 단자 |

</div>

- 신호는 <span class="hl">한 방향</span>으로 흐릅니다. 가지돌기 → 세포체 → 축삭 → 축삭 말단.

</div>

---
layout: prism
heading: "활동전위: 전부 아니면 전무"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 쉬고 있는 뉴런은 막을 사이에 두고 약 <span class="hl">−70 mV</span>의 전압을 유지합니다.

- 들어온 신호는 이 전압을 조금씩 올리거나 내립니다. 전압이 <span class="hl">문턱값</span>(약 −55 mV)을 넘으면 약 1 ms 길이의 <span class="hl">활동전위</span>(스파이크)가 생깁니다.

- <span class="hl">전부 아니면 전무</span>: 문턱을 넘으면 항상 같은 크기의 스파이크가 나오고, 넘지 못하면 아무 일도 없습니다.
  - 자극의 세기는 <span class="hl">1초에 몇 번</span> 발화하는가로 표현됩니다 (발화율 부호화).
  - Hodgkin과 Huxley(1952)가 이 과정을 방정식으로 설명했습니다.

<div class="sub-item">

변기 물 내리기를 떠올려 봅시다. 레버를 약하게 누르면 아무 일도 없고, 어느 지점을 넘겨 누르면 얼마나 세게 눌렀든 같은 양의 물이 내려갑니다.

</div>

</div>

---
layout: prism
heading: "연습: 더 센 자극"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 어떤 뉴런이 문턱을 겨우 넘는 자극을 받아 <span class="hl">1초에 10번</span> 스파이크를 냅니다.

- 자극을 훨씬 세게 하면 다음 중 무엇이 달라질까요? 이유도 적어 보세요.
  - (a) 스파이크 하나하나가 커집니다.
  - (b) 스파이크의 수가 늘어납니다.
  - (c&#41; 둘 다 달라집니다.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 더 센 자극"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 답은 <span class="hl">(b)</span>입니다.

- 활동전위는 전부 아니면 전무이므로 크기는 변하지 않습니다. 자극의 세기는 <span class="hl">1초에 몇 번 발화하는가</span>로 표현됩니다.

- 이것은 <span class="hl">디지털 신호</span>와 닮았습니다. 신호 하나는 "있다(1) / 없다(0)"뿐이고, 정보는 그 신호들의 패턴에 실립니다.

- 2절의 모형이 뉴런의 출력을 <span class="hl">0 또는 1</span>로 다루는 근거입니다.

---
layout: prism
heading: "시냅스, 그리고 뉴런이 하는 일"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">시냅스</span>는 한 뉴런이 다음 뉴런에 신호를 넘기는 이음매입니다. 좁은 틈으로 <span class="hl">신경전달물질</span>을 내보내 신호를 전합니다.
  - <span class="hl">흥분성</span> 시냅스는 다음 뉴런을 발화 쪽으로 밀고, <span class="hl">억제성</span> 시냅스는 발화에서 멀어지게 합니다.
  - 시냅스마다 <span class="hl">세기</span>가 다르고, 그 세기는 <span class="hl">경험에 따라 변합니다</span>. (5주차)

- 뉴런이 하는 일을 한 줄로: <span class="hl">더하고, 비교하고, 내보낸다.</span>

<div style="margin: 0.6rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 단계 | 생물학 | 계산 |
|:---:|---|---|
| 1 | 여러 시냅스로 신호가 들어옵니다. 시냅스마다 세기가 다르고 흥분성이거나 억제성입니다 | 입력마다 **가중치**(양수 또는 음수)를 곱합니다 |
| 2 | 신호가 세포체에 모입니다 | 모두 **더합니다** |
| 3 | 전압이 문턱을 넘는지에 따라 발화가 정해집니다 | 문턱값과 **비교합니다** |
| 4 | 넘으면 스파이크, 아니면 침묵 | **1 또는 0**을 냅니다 |

</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">뉴런과 시냅스</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">McCulloch–Pitts 뉴런</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모형</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뉴런 하나로 논리 게이트 만들기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">XOR와 뉴런 잇기</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">튜링, 컴퓨터, 인공지능의 탄생</span></p>
  </div>

</div>

---
layout: prism
heading: 모형 (1943)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Warren McCulloch(신경생리학자)와 Walter Pitts(논리학자)가 "더하고, 비교하고, 내보낸다"를 수식으로 적었습니다.

$$
y=\begin{cases}1 & w_1x_1+w_2x_2\ge\theta \text{ 이면}\\ 0 & \text{그렇지 않으면}\end{cases}
$$

<div style="margin: 0rem auto 0 auto; width: 80%; font-size: 0.78em;">

| 생물학 (1절) | 모형 |
|---|---|
| 앞 뉴런이 발화했는가 | 입력 $x_i\in\{0,1\}$ |
| 시냅스의 세기와 종류 | 가중치 $w_i$ (양수: 흥분성, 음수: 억제성) |
| 세포체에 모이는 신호 | 합 $w_1x_1+w_2x_2$ |
| 발화의 문턱 | 문턱값 $\theta$ |
| 활동전위 (전부 아니면 전무) | 출력 $y\in\{0,1\}$ |

</div>

---
layout: prism
heading: 뉴런 하나로 논리 게이트 만들기
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 2rem; align-items: center;">
<div>

- <span class="hl">AND</span>: $w_1=1,\ w_2=1,\ \theta=2$
  - 두 입력이 모두 1일 때만 발화합니다.

- <span class="hl">OR</span>: $w_1=1,\ w_2=1,\ \theta=1$
  - 입력 가운데 하나라도 1이면 발화합니다.

- <span class="hl">NOT</span>: 입력 하나, $w=-1,\ \theta=0$
  - 억제성 입력입니다. 입력이 0일 때만 발화합니다.

- 부품은 같습니다. <span class="hl">숫자만 다릅니다.</span>

</div>
<div style="font-size: 0.85em;">

| $x_1$ | $x_2$ | AND | OR |
|:---:|:---:|:---:|:---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

</div>
</div>

---
layout: prism
heading: "Playground: 뉴런을 직접 조절하기"
---

<NotesPg :zoom="0.64"><McpNeuron lang="ko" /></NotesPg>

---
layout: prism
heading: "연습: AND의 문턱값"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- $w_1=1,\ w_2=1$로 고정합니다.

- 이 뉴런이 AND 게이트가 되는 <span class="hl">문턱값</span> $\theta$의 <span class="hl">범위</span>를 구해 보세요.

- 힌트: 먼저 합 $w_1x_1+w_2x_2$가 가질 수 있는 값을 나열합니다.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: AND의 문턱값"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 합이 가질 수 있는 값은 세 가지입니다. 두 입력이 모두 0이면 <span class="hl">0</span>, 하나만 1이면 <span class="hl">1</span>, 둘 다 1이면 <span class="hl">2</span>.

- 둘 다 1일 때는 발화해야 합니다: $2\ge\theta$

- 하나만 1일 때는 발화하면 안 됩니다: $1<\theta$

- 그러므로 <span class="hl">$1<\theta\le 2$</span>이면 이 뉴런은 AND입니다. $\theta=2$는 한 가지 선택일 뿐이고, $\theta=1.5$도 AND입니다.

- 같은 방법으로 OR의 범위는 $0<\theta\le 1$입니다.

---
layout: prism
heading: "연습: 뉴런 하나로 XOR를?"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 2rem; align-items: center;">
<div>

- <span class="hl">XOR</span>는 두 입력 가운데 정확히 하나만 1일 때 1을 냅니다.

- $w_1, w_2, \theta$를 <span class="hl">어떻게 골라도</span> 뉴런 하나로는 XOR를 계산할 수 없음을 보이세요.

- 진리표의 네 줄이 각각 요구하는 조건을 부등식으로 적어 봅니다.

<div class="sub-item">

5분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>
<div style="font-size: 0.85em;">

| $x_1$ | $x_2$ | XOR |
|:---:|:---:|:---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

</div>
</div>

---
layout: prism
heading: "풀이: 뉴런 하나로 XOR를?"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1fr 1.7fr; column-gap: 2rem; align-items: center;">
<div style="font-size: 0.85em;">

| 입력 | 원하는 출력 | 조건 |
|:---:|:---:|---|
| (0, 0) | 0 | $0<\theta$ |
| (1, 0) | 1 | $w_1\ge\theta$ |
| (0, 1) | 1 | $w_2\ge\theta$ |
| (1, 1) | 0 | $w_1+w_2<\theta$ |

</div>
<div>

- 둘째와 셋째 조건을 더하면 $w_1+w_2\ge 2\theta$입니다.

- 첫째 조건에서 $\theta>0$이므로 $2\theta>\theta$입니다. 따라서 $w_1+w_2>\theta$.

- 이것은 넷째 조건 $w_1+w_2<\theta$와 <span class="hl">모순</span>입니다.

- 그러므로 그런 $w_1, w_2, \theta$는 없습니다. <span class="hl">뉴런 하나로는 XOR를 계산할 수 없습니다.</span>

</div>
</div>

---
layout: prism
heading: 뉴런을 이으면 된다
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- XOR는 <span class="hl">AND(OR, NAND)</span>로 쓸 수 있습니다. "하나라도 1이다" 그리고 "둘 다 1은 아니다". 뉴런 세 개면 충분합니다.

<div style="margin: 0.6rem auto 0 auto; width: 70%; font-size: 0.82em;">

| 뉴런 | 역할 | $w_1$ | $w_2$ | $\theta$ |
|---|---|:---:|:---:|:---:|
| $h_1$ | OR | 1 | 1 | 1 |
| $h_2$ | NAND (둘 다 1일 때만 0) | −1 | −1 | −1 |
| $y$ | AND ($h_1$, $h_2$가 입력) | 1 | 1 | 2 |

</div>

- 능력은 뉴런 하나가 아니라 <span class="hl">뉴런을 잇는 방식</span>에서 나옵니다. 어떤 논리 함수든 이렇게 만들 수 있습니다.

- 이 모형에 없는 것: <span class="hl">학습</span>. 위의 $w$와 $\theta$는 모두 사람이 정했습니다.
  - Hebb(1949)이 시냅스가 어떻게 변하는지를 제안했고(5주차), Rosenblatt(1958)이 학습하는 뉴런을 만들었습니다(6주차).

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">뉴런과 시냅스</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">McCulloch–Pitts 뉴런</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">튜링, 컴퓨터, 인공지능의 탄생</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">튜링의 기계와 프로그램 내장식 컴퓨터</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뇌와 컴퓨터, 기계가 생각할 수 있는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">1956년 다트머스와 두 갈래의 길</span></p>
  </div>

</div>

---
layout: prism
heading: 튜링의 기계와 컴퓨터
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 1936년 Alan Turing은 <span class="hl">계산</span>한다는 것이 무엇인지를 묻고, 계산을 할 수 있는 가장 단순한 기계를 그렸습니다.
  - 칸으로 나뉜 <span class="hl">테이프</span>, 한 칸을 읽고 쓰는 <span class="hl">헤드</span>, <span class="hl">상태</span>, 그리고 <span class="hl">규칙표</span>.
  - 절차에 따라 계산할 수 있는 것은 무엇이든 이런 기계로 계산할 수 있습니다.

- <span class="hl">보편만능 기계</span>: 규칙표 자체를 테이프에 적어 넣으면, 기계 하나가 다른 어떤 기계든 흉내 낼 수 있습니다. 기계가 아니라 프로그램을 바꿉니다.

- 1945년 John von Neumann이 <span class="hl">프로그램 내장식 컴퓨터</span>(EDVAC)의 설계 보고서를 썼습니다.
  - 프로그램과 데이터가 같은 기억 장치에 있고, 처리 장치가 명령을 하나씩 실행합니다.
  - 오늘날 거의 모든 컴퓨터가 이 설계를 따릅니다.

</div>

---
layout: prism
heading: 뇌와 컴퓨터
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| | 뇌 | 컴퓨터 (폰 노이만 구조) |
|---|---|---|
| 기본 부품 | 약 860억 개의 뉴런 | 트랜지스터 (최근 칩 하나에 수백억 개) |
| 부품의 속도 | 느립니다. 1초에 많아야 수백 번 발화합니다 | 빠릅니다. 1초에 수십억 번 연산합니다 |
| 일하는 방식 | 수많은 뉴런이 **동시에** 일합니다 | 명령을 **차례로** 실행합니다 |
| 기억과 처리 | 같은 곳에 있습니다. 시냅스의 세기가 곧 기억입니다 | 분리되어 있습니다. 메모리와 CPU |
| 전력 | 약 20 W | 노트북은 수십 W, 데이터센터는 훨씬 많이 |
| 고장 | 뉴런 일부가 죽어도 서서히 나빠집니다 | 부품 하나의 고장으로 멈출 수 있습니다 |
| 할 일을 정하는 방법 | 경험에서 **학습합니다** | 사람이 **프로그램**을 씁니다 |

</div>

- 둘 다 정보를 처리하지만, <span class="hl">만들어진 원리가 다릅니다</span>.

---
layout: prism
heading: 기계가 생각할 수 있는가
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 1950년 튜링은 "기계가 생각할 수 있는가"라는 모호한 질문을 실제로 해 볼 수 있는 시험으로 바꿨습니다.

- <span class="hl">흉내 게임</span>, 오늘날 <span class="hl">튜링 테스트</span>라고 부르는 것:
  - 심사자는 사람과 기계를 보지 못한 채 각각 글로 대화합니다.
  - 심사자가 어느 쪽이 기계인지 가려내지 못하면 기계는 통과합니다.

- 생각의 핵심: 지능을 무엇으로 만들어졌는가가 아니라 <span class="hl">행동</span>으로 판단합니다.

- 오늘날의 대화형 AI는 짧은 대화에서는 사람과 구별하기 어렵습니다. 그래서 오히려 이 시험이 옳은 것을 재는지 묻게 되었습니다.

---
layout: prism
heading: "연습: 튜링 테스트를 통과하면"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음 주장을 생각해 봅시다.

- <span class="hl">"튜링 테스트를 통과한 기계는 생각한다고 보아야 한다."</span>

- <span class="hl">찬성하는 이유 하나</span>와 <span class="hl">반대하는 이유 하나</span>를 각각 한 문장으로 적어 보세요.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 튜링 테스트를 통과하면"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이 질문에는 하나의 정답이 없습니다. 예를 들면 다음과 같습니다.

- <span class="hl">찬성</span>: 우리는 다른 사람의 머릿속을 들여다볼 수 없고, 말과 행동만으로 그 사람이 생각한다고 판단합니다. 기계에게만 다른 기준을 요구하는 것은 공정하지 않습니다.

- <span class="hl">반대</span>: 대화를 잘 흉내 내는 것과 그 뜻을 이해하는 것은 다를 수 있습니다. 뜻을 모른 채 규칙에 따라 그럴듯한 답을 내는 것만으로도 통과할 수 있습니다.

<div class="sub-item">

반대 논거는 12주차에 "중국어 방"이라는 사고 실험으로 다시 나옵니다.

</div>

---
layout: prism
heading: 1956년 다트머스와 두 갈래의 길
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 1956년 여름, 다트머스 대학: McCarthy, Minsky, Rochester, Shannon이 워크숍을 엽니다. 이 분야에 <span class="hl">인공지능</span>이라는 이름이 붙습니다.

<div style="margin: 0.6rem auto 0 auto; width: 98%; font-size: 0.76em;">

| | **기호주의** | **연결주의** |
|---|---|---|
| 출발점 | 지능은 **기호와 규칙**을 다루는 것입니다 | 지능은 **뉴런 사이의 연결**에서 나옵니다 |
| 뿌리 | 논리학, 튜링 기계 | 신경과학, McCulloch–Pitts 뉴런 |
| 만드는 방법 | 사람이 지식과 규칙을 써 넣습니다 | 연결의 세기를 데이터에서 학습합니다 |
| 잘하는 것 | 논리 추론, 계획, 기호 계산 | 이미지와 소리의 인식, 언어 |
| 예 | 체스 프로그램, 전문가 시스템 | 퍼셉트론, 딥러닝, 거대 언어 모델 |

</div>

- 1주차의 규칙 기반 AI와 기계학습이 바로 이 둘입니다. 6~7주차에 균형이 어떻게 옮겨 갔는지를 따라갑니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 뉴런은 신호를 모아 문턱을 넘으면 발화합니다. 활동전위는 <span class="hl">전부 아니면 전무</span>이고, 세기는 발화 빈도로 전해집니다.

- 계산의 관점에서 뉴런은 <span class="hl">가중치를 곱해 더하고, 문턱값과 비교해, 1 또는 0을 냅니다</span>.

- McCulloch–Pitts 뉴런은 숫자만 바꿔 AND, OR, NOT을 만듭니다. <span class="hl">뉴런 하나로는 XOR를 계산할 수 없고, 이으면 됩니다.</span>

- 튜링은 <span class="hl">계산</span>과 <span class="hl">보편만능 기계</span>를 정의했고, 폰 노이만은 프로그램 내장식 컴퓨터를 설계했습니다.

- 뇌와 컴퓨터는 둘 다 정보를 처리하지만 원리가 다릅니다. 1956년 이 분야에 이름이 붙었고, <span class="hl">기호주의</span>와 <span class="hl">연결주의</span>로 갈라졌습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">3주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: AI로 공부하기</p>
</div>

---
layout: prism
heading: "실습: 목표와 진행"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.15fr 1fr; column-gap: 2rem; align-items: start;">
<div>

- <span class="hl">강의 노트를 근거로 AI에게 묻는</span> 공부 방법을 익힙니다.

- 같은 개념을 <span class="hl">여러 수준</span>으로 설명받고 그 차이를 읽습니다.

- AI가 낸 <span class="hl">퀴즈</span>를 풀고, 강의 노트와 맞는지 검증합니다.

- 2인 1조로 진행합니다. 이번 주 노트 2절의 본문을 준비합니다(복사 또는 PDF 버튼). Claude를 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 15분 | 1. 자료를 주고 묻기 |
| 15분 | 2. 세 가지 수준으로 설명 듣기 |
| 20분 | 3. 퀴즈 만들고 풀기 |
| 10분 | 결과 공유 |
| 10분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: "활동 1: 자료를 주고 묻기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">새 대화</span>에서 자료 없이 묻고, 답을 저장합니다.
  - "McCulloch–Pitts 뉴런이 왜 XOR를 계산할 수 없는지 설명해 줘."

- 또 다른 새 대화에서 <span class="hl">2절의 본문을 붙여 넣고</span> 묻습니다.
  - "아래 자료만 써서 답해 줘. 자료에 없는 내용이면 없다고 말해 줘. 질문: 뉴런 하나로 왜 XOR를 계산할 수 없어?"

- 비교합니다. 설명 방식과 기호가 노트와 같습니까? 자료 없이 받은 답에 수업에서 다루지 않은 내용이 있습니까?

- 일부러 <span class="hl">자료에 없는 것</span>을 묻습니다. "이 자료에 따르면 Pitts는 어느 도시에서 태어났어?" AI가 없다고 합니까, 지어냅니까?

<div class="sub-item">

자료를 주면 AI는 기억이 아니라 눈앞의 글에서 답하므로 환각이 줄어듭니다. 그래도 자료를 잘못 읽을 수 있습니다.

</div>

</div>

---
layout: prism
heading: "활동 2: 세 가지 수준으로 설명 듣기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 개념 하나를 고릅니다. 활동전위, 문턱값, 시냅스, 튜링 테스트, 보편만능 기계.

- 같은 개념을 <span class="hl">세 가지 수준</span>으로 물어봅니다.
  - "초등학교 5학년에게 설명하듯 세 문장으로 설명해 줘."
  - "AI 전공 1학년에게 설명하듯 다섯 문장으로 설명해 줘."
  - "신경과학 대학원생에게 설명하듯 다섯 문장으로 설명해 줘."

- 세 설명을 나란히 놓고 적습니다.
  - 수준이 올라가며 어떤 <span class="hl">새 용어</span>가 나옵니까?
  - 쉬운 설명에서 <span class="hl">빠지거나 단순해진 것</span>은 무엇입니까? 단순화가 틀린 말이 되지는 않았습니까?

- 역할을 바꿉니다. 짝에게 1분 동안 개념을 설명한 뒤 AI에게 묻습니다. "내가 이 개념을 설명할게. 틀리거나 빠진 것만 짚어 줘."

</div>

---
layout: prism
heading: "활동 3: 퀴즈 만들고 풀기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 강의 노트 본문을 준 상태에서 묻습니다.
  - "이 자료에서 객관식 4문제와 단답형 3문제를 내 줘. 정답은 내가 답한 뒤에 알려 줘. 암기보다 이해를 묻는 문제로 내 줘."

- 짝과 함께 <span class="hl">AI 없이</span> 풉니다. 답은 종이에 적습니다. 그다음 답을 입력해 채점을 받습니다.

- 문제를 하나씩 <span class="hl">검증</span>합니다.
  - 문제와 AI의 정답이 강의 노트와 맞습니까?
  - 모호하거나 정답이 둘 이상인 문제가 있습니까?

- 일곱 문제 가운데 <span class="hl">가장 좋은 다섯 문제</span>를 고르고, 나머지를 고치거나 뺀 이유를 적습니다.

<div class="sub-item">

채점 결과가 내 답과 다르면 AI가 맞다고 단정하지 말고 강의 노트를 다시 확인합니다.

</div>

</div>

---
layout: prism
heading: 제출물
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 한 조에 하나, A4 한 쪽 이내로 냅니다.
  - <span class="hl">고른 퀴즈 다섯 문제</span>와 정답
  - <span class="hl">AI가 틀렸거나 모호했던 것</span>: 활동 1~3에서 찾은 사례 하나 이상과, 확인에 쓴 강의 노트의 해당 부분
  - <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 자료를 주었을 때와 주지 않았을 때, 어느 답이 수업 내용과 더 잘 맞았습니까?
  - 퀴즈를 풀기 전과 후에 "얼마나 이해했는가"에 대한 느낌이 달라졌습니까?
  - 이 방법들 가운데 다음 주 공부에 다시 쓸 것은 무엇입니까?

---
layout: prism
heading: 정리와 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주: 뉴런은 <span class="hl">더하고, 비교하고, 내보냅니다</span>. McCulloch–Pitts 모형은 이것으로 논리 게이트를 만들고, XOR에는 <span class="hl">이어진</span> 뉴런이 필요합니다. 튜링이 계산을 정의했고, 1956년 인공지능에 이름이 붙었습니다.

- 실습에서는 AI를 <span class="hl">튜터와 연습 상대</span>로 썼습니다. 노트를 근거로, 여러 수준으로, 그리고 직접 검증한 퀴즈로.

- <span class="hl">다음 주 (4주차)</span>: 지능의 진화: 왜 학습하는가
  - A회차: 생명, 유전자, 그리고 뇌 / 반사에서 학습으로 / 탐험과 활용
  - B회차: AI로 조사하기 (기억으로 답하기와 찾아서 답하기, 출처 검증)
  - 수업 전에: 강의 노트의 4주차 개요 페이지를 읽어 옵니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
