---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 6 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-6/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">6주차: 논리 추론과 1차 논리</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span class="text-gray-900 dark:text-gray-100">논리 추론과 1차 논리</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정리 증명</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">분해</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">혼 절과 연쇄</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">왜 1차 논리인가</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">구문과 의미론</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">1차 논리의 추론</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정리 증명</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">동치, 타당성, 충족 가능성</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">추론 규칙과 증명</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분해</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">혼 절과 연쇄</span></p>
  </div>

</div>

---
layout: prism
heading: 모델 점검에서 정리 증명으로
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.862em;">

- 지난주: $\text{KB} \models \alpha$는 $2^n$개의 모델을 모두 열거해서 판정할 수 있습니다. 건전하고 완결적이지만 기호가 많으면 너무 느립니다.

- <span class="hl">정리 증명</span>(theorem proving): 모델을 보지 않고, 지식 베이스의 문장에 추론 규칙을 직접 적용해서 $\alpha$의 <span class="hl">증명</span>을 만듭니다.
  - 증명이 짧으면 모델 점검보다 훨씬 빠릅니다.

- 두 문장이 같은 모델에서 참이면 <span class="hl">논리적 동치</span>라고 하고 $\alpha \equiv \beta$로 적습니다. 동치를 이용해 문장을 고쳐 쓸 수 있습니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.85em;">

| 동치 | 이름 |
|---|---|
| $\neg(\neg \alpha) \equiv \alpha$ | 이중 부정 제거 |
| $\alpha \Rightarrow \beta \equiv \neg \alpha \lor \beta$ | 함의 제거 |
| $\alpha \Rightarrow \beta \equiv \neg \beta \Rightarrow \neg \alpha$ | 대우 |
| $\alpha \Leftrightarrow \beta \equiv (\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)$ | 쌍조건 제거 |
| $\neg(\alpha \land \beta) \equiv \neg \alpha \lor \neg \beta$, $\;\neg(\alpha \lor \beta) \equiv \neg \alpha \land \neg \beta$ | 드모르간 |
| $\alpha \lor (\beta \land \gamma) \equiv (\alpha \lor \beta) \land (\alpha \lor \gamma)$ | $\lor$의 $\land$에 대한 분배 |

</div>

</div>

---
layout: prism
heading: 타당성과 충족 가능성
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 문장이 <span class="hl">모든</span> 모델에서 참이면 <span class="hl">타당하다</span>(valid)고 합니다. 타당한 문장을 항진식이라고도 합니다.
  - $P \lor \neg P$는 타당합니다. $(P \land (P \Rightarrow Q)) \Rightarrow Q$도 타당합니다.

- 문장이 <span class="hl">어떤</span> 모델에서 참이면 <span class="hl">충족 가능하다</span>(satisfiable)고 합니다.
  - 지난주의 지식 베이스는 충족 가능합니다. 128개의 모델 중 3개에서 참입니다.
  - $P \land \neg P$는 충족 불가능합니다.

- 명제 논리 문장이 충족 가능한지 판정하는 것이 <span class="hl">SAT</span> 문제이며, NP-완전임이 처음으로 증명된 문제입니다.

- 두 개념은 함축과 연결됩니다.
  - <span class="hl">연역 정리</span>: $\alpha \models \beta$인 것은 문장 $\alpha \Rightarrow \beta$가 타당한 것과 같습니다.
  - <span class="hl">귀류법</span>(반박에 의한 증명): $\alpha \models \beta$인 것은 문장 $\alpha \land \neg \beta$가 충족 불가능한 것과 같습니다.

- 분해는 둘째 형태를 씁니다. KB에서 $\alpha$를 증명하려면 $\neg \alpha$를 가정하고 모순을 이끌어 냅니다.

---
layout: prism
heading: 추론 규칙과 증명
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.975em;">

- <span class="hl">추론 규칙</span>은 정해진 형태의 문장들에서 새 문장을 이끌어 냅니다. 건전한 규칙 두 가지 (동치도 모두 규칙입니다):

$$\textbf{전건 긍정: } \frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta} \qquad\qquad \textbf{논리곱 제거: } \frac{\alpha \land \beta}{\alpha}$$

- <span class="hl">증명</span>은 규칙을 차례로 적용한 것입니다. 예: $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$와 $R_4$: $\neg B_{1,1}$에서 $\neg P_{2,1}$을 증명합니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.85em;">

| 단계 | 문장 | 규칙 |
|---|---|---|
| 1 | $(P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1}$ | $R_2$에 쌍조건 제거와 논리곱 제거 |
| 2 | $\neg B_{1,1} \Rightarrow \neg(P_{1,2} \lor P_{2,1})$ | 1의 대우 |
| 3 | $\neg(P_{1,2} \lor P_{2,1})$ | 2와 $R_4$에 전건 긍정 |
| 4 | $\neg P_{1,2} \land \neg P_{2,1}$ | 3에 드모르간 |
| 5 | $\neg P_{2,1}$ | 4에 논리곱 제거 |

</div>

- 증명을 찾는 일은 <span class="hl">탐색 문제</span>입니다. 상태는 문장의 집합, 행동은 규칙의 적용, 목표는 $\alpha$를 포함하는 상태입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정리 증명</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">분해</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">논리곱 표준형</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">분해 알고리즘</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">혼 절과 연쇄</span></p>
  </div>

</div>

---
layout: prism
heading: 분해 규칙
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.88em;">

- 전건 긍정과 논리곱 제거는 건전하지만, 이것만으로는 증명할 수 없는 함축이 있습니다. 완결적인 절차에는 규칙 하나면 충분합니다. <span class="hl">분해</span>(resolution)입니다.

- <span class="hl">절</span>(clause)은 리터럴의 논리합입니다. 예: $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$.

- <span class="hl">단위 분해</span>: 절 하나와, 그 절의 리터럴 하나와 모순되는 리터럴에서 더 짧은 절을 얻습니다.

$$\frac{P_{2,2} \lor P_{1,3}, \quad \neg P_{2,2}}{P_{1,3}}$$

- <span class="hl">완전한 분해</span>: <span class="hl">상보 리터럴</span>(한쪽에 $\ell$, 다른 쪽에 $\neg \ell$)을 가진 두 절에서, 나머지 리터럴을 모두 모은 절인 <span class="hl">분해식</span>(resolvent)을 얻습니다.

$$\frac{\ell \lor \alpha, \quad \neg \ell \lor \beta}{\alpha \lor \beta} \qquad\qquad \text{예: } \frac{P_{1,1} \lor P_{2,2} \lor P_{1,3}, \quad \neg P_{1,1} \lor \neg P_{2,2}}{P_{2,2} \lor P_{1,3} \lor \neg P_{2,2}}$$

- 한 번에 상보 리터럴 한 쌍에 대해서만 분해하고, 분해식에서 중복된 리터럴은 하나만 남깁니다.

- 건전한 이유: $\ell$은 참이거나 거짓입니다. 참이면 $\beta$가 성립해야 하고, 거짓이면 $\alpha$가 성립해야 합니다.

</div>

---
layout: prism
heading: 논리곱 표준형
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.879em;">

- 분해는 절에만 적용됩니다. 명제 논리의 모든 문장은 절들의 논리곱, 즉 <span class="hl">논리곱 표준형</span>(conjunctive normal form, CNF)과 동치입니다.

- 변환의 네 단계. $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$에 적용합니다.

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.85em;">

| 단계 | 결과 |
|---|---|
| 1. $\Leftrightarrow$ 제거 | $(B_{1,1} \Rightarrow (P_{1,2} \lor P_{2,1})) \land ((P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1})$ |
| 2. $\Rightarrow$ 제거 | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg(P_{1,2} \lor P_{2,1}) \lor B_{1,1})$ |
| 3. $\neg$을 안쪽으로 (드모르간, 이중 부정) | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land ((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1})$ |
| 4. $\lor$을 $\land$에 분배 | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1})$ |

</div>

- 결과는 절 세 개입니다. 각각을 따로 읽을 수 있습니다.
  - $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$: (1,1)에 미풍이 있으면 (1,2)나 (2,1)에 구덩이가 있습니다.
  - $\neg P_{1,2} \lor B_{1,1}$: (1,2)에 구덩이가 있으면 (1,1)에 미풍이 있습니다.

- CNF로 적은 지식 베이스는 절의 집합입니다. 원래 문장은 기계가 쓰기에는 불편하지만 사람이 읽기에는 더 쉽습니다.

</div>

---
layout: prism
heading: 분해 알고리즘
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.844em;">

- $\text{KB} \models \alpha$를 보이려면 $\text{KB} \land \neg \alpha$가 <span class="hl">충족 불가능</span>함을 보입니다.
  - $\text{KB} \land \neg \alpha$를 CNF로 바꿉니다.
  - 상보 리터럴을 가진 절의 쌍을 분해하고, 새로 나온 분해식을 모두 집합에 추가합니다.
  - <span class="hl">빈 절</span>이 나오면 모순입니다: $\text{KB} \models \alpha$.
  - 더 추가할 새 절이 없으면 $\text{KB} \not\models \alpha$입니다.

- 예: $\text{KB} = R_2 \land R_4$, $\alpha = \neg P_{2,1}$. $\text{KB} \land \neg \alpha$의 절:

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| 출처 | 절 |
|---|---|
| $R_2$ | $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$, $\quad\neg P_{1,2} \lor B_{1,1}$, $\quad\neg P_{2,1} \lor B_{1,1}$ |
| $R_4$ | $\neg B_{1,1}$ |
| $\neg \alpha$ | $P_{2,1}$ |

</div>

- $\neg P_{2,1} \lor B_{1,1}$과 $P_{2,1}$에서 $B_{1,1}$을 얻습니다. 그다음 $B_{1,1}$과 $\neg B_{1,1}$에서 <span class="hl">빈 절</span>을 얻습니다. 따라서 $\text{KB} \models \neg P_{2,1}$입니다.

- 분해는 명제 논리에서 <span class="hl">건전하고 완결적</span>입니다. 절의 집합이 충족 불가능하면 분해는 반드시 빈 절을 이끌어 냅니다. 현대의 SAT 해결기도 같은 아이디어 위에 서 있습니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 분해"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 지난주의 기호: $R$("비가 왔다"), $S$("스프링클러가 켜져 있었다"), $W$("잔디가 젖어 있다").

- 지식 베이스에는 문장이 세 개 있습니다.
  - $R \Rightarrow W$
  - $S \Rightarrow W$
  - $R \lor S$ — 둘 중 하나가 일어났지만 어느 쪽인지는 모릅니다

- (a) 지식 베이스를 CNF로 바꾸세요. 절은 몇 개인가요?

- (b) $W$를 증명하려고 합니다. 귀류법을 위해 어떤 절을 추가해야 하나요?

- &#40;c&#41; 분해로 빈 절을 이끌어 내세요. 각 단계를 적으세요.

- (d) 전건 긍정만으로 이 지식 베이스에서 $W$를 증명할 수 있나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 분해"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.878em;">

- (a) 절 세 개: $\neg R \lor W$, $\;\neg S \lor W$, $\;R \lor S$.

- (b) 목표의 부정: $\neg W$.

- &#40;c&#41; 가능한 유도 하나:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| 단계 | 분해하는 절 | 분해식 |
|---|---|---|
| 1 | $\neg R \lor W$와 $\neg W$ | $\neg R$ |
| 2 | $\neg S \lor W$와 $\neg W$ | $\neg S$ |
| 3 | $R \lor S$와 $\neg R$ | $S$ |
| 4 | $S$와 $\neg S$ | <span class="hl">빈 절</span> |

</div>

- 가정 $\neg W$가 모순으로 이어지므로 $\text{KB} \models W$입니다.

- (d) <span class="hl">증명할 수 없습니다</span>. 전건 긍정에는 $R$이나 $S$가 알려진 사실로 필요한데, KB에는 논리합 $R \lor S$만 있습니다. 경우를 나누어 추론하는 것("어느 쪽이 일어났든 잔디는 젖는다")이 분해가 더해 주는 능력입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정리 증명</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분해</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">혼 절과 연쇄</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">전방 연쇄</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">후방 연쇄</span></p>
  </div>

</div>

---
layout: prism
heading: 혼 절과 한정 절
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.874em;">

- 분해는 완결적이지만 최악의 경우 지수 시간이 걸립니다. 실제 지식 베이스 중에는 <span class="hl">선형</span> 시간 추론이 가능한 제한된 형태가 많습니다.

- <span class="hl">한정 절</span>(definite clause)은 양의 리터럴이 <span class="hl">정확히 하나</span>인 절입니다. 함의로 적을 수 있습니다: $\neg \textit{Battery} \lor \neg \textit{Key} \lor \textit{Power}$는 $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$입니다.

- <span class="hl">사실</span>(fact)은 전제가 없는 한정 절입니다. <span class="hl">혼 절</span>(Horn clause)은 양의 리터럴이 많아야 하나인 절입니다.

- 이 회차의 나머지에서 쓸 자동차에 대한 지식 베이스:

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.86em;">

| 규칙 | 사실 |
|---|---|
| $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$ | $\textit{Battery}$ |
| $\textit{Power} \land \textit{Fuel} \Rightarrow \textit{EngineRuns}$ | $\textit{Key}$ |
| $\textit{EngineRuns} \land \textit{GearDrive} \Rightarrow \textit{Moves}$ | $\textit{Fuel}$ |
| $\textit{Power} \Rightarrow \textit{Lights}$ | $\textit{GearDrive}$ |
| $\textit{Lights} \land \textit{Night} \Rightarrow \textit{Visible}$ | |

</div>

</div>

---
layout: prism
heading: 전방 연쇄
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">전방 연쇄</span>(forward chaining): 알려진 사실에서 출발합니다. 어떤 규칙의 전제가 모두 알려지면 그 결론을 추가합니다(전건 긍정). 질의가 나오거나 더 추가할 것이 없을 때까지 반복합니다.

- 선형 시간을 만드는 장치: 규칙마다 아직 알려지지 않은 전제의 <span class="hl">개수</span>(count)를 유지하고, 알려졌지만 아직 처리하지 않은 기호를 <span class="hl">의제</span>(agenda)에 담아 둡니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.84em;">

| 의제에서 꺼낸 기호 | 효과 | 이후의 의제 |
|---|---|---|
| $\textit{Battery}$ | 규칙 1의 개수: 2 → 1 | $\textit{Key}$, $\textit{Fuel}$, $\textit{GearDrive}$ |
| $\textit{Key}$ | 규칙 1의 개수: 1 → 0, $\textit{Power}$ 추가 | $\textit{Fuel}$, $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{Fuel}$ | 규칙 2의 개수: 2 → 1 | $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{GearDrive}$ | 규칙 3의 개수: 2 → 1 | $\textit{Power}$ |
| $\textit{Power}$ | 규칙 2와 4가 0이 됨, $\textit{EngineRuns}$와 $\textit{Lights}$ 추가 | $\textit{EngineRuns}$, $\textit{Lights}$ |
| $\textit{EngineRuns}$ | 규칙 3의 개수: 1 → 0, $\textit{Moves}$ 추가 | $\textit{Lights}$, $\textit{Moves}$ |

</div>

- $\textit{Moves}$는 함축됩니다. $\textit{Night}$가 알려지지 않았으므로 $\textit{Visible}$은 추가되지 않습니다. 전방 연쇄는 한정 절에서 건전하고 완결적입니다.

</div>

---
layout: prism
heading: 후방 연쇄
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.869em;">

- <span class="hl">후방 연쇄</span>(backward chaining): 질의에서 출발합니다. 어떤 기호를 증명하려면 그것을 결론으로 가진 규칙을 찾아 그 규칙의 전제를 모두 재귀적으로 증명합니다. 알려진 사실은 더 증명할 필요가 없습니다.

- 자동차 지식 베이스에서 $\textit{Moves}$의 증명:
  - $\textit{Moves}$에는 $\textit{EngineRuns}$와 $\textit{GearDrive}$가 필요합니다.
  - $\textit{EngineRuns}$에는 $\textit{Power}$와 $\textit{Fuel}$이 필요합니다. $\textit{Power}$에는 사실인 $\textit{Battery}$와 $\textit{Key}$가 필요합니다. $\textit{Fuel}$은 사실입니다.
  - $\textit{GearDrive}$는 사실입니다. 증명이 끝났습니다.

- $\textit{Lights}$와 $\textit{Visible}$에 대한 규칙은 건드리지 않았습니다. 후방 연쇄는 <span class="hl">목표 지향</span>적입니다. 질의와 관련된 것만 보므로 비용이 KB 크기에 선형인 것보다 훨씬 적은 경우가 많습니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.86em;">

| | 전방 연쇄 | 후방 연쇄 |
|---|---|---|
| 방향 | 사실에서 결론으로 | 질의에서 사실로 |
| 이끄는 것 | 자료: 새 사실이 규칙을 발동 | 목표: 질문이 하위 목표를 만듦 |
| 주된 용도 | 감시, 규칙 엔진 | 질문에 답하기, 진단, Prolog |
| 약점 | 관련 없는 결론도 이끌어 냄 | 주의하지 않으면 하위 목표를 반복하거나 순환함 |

</div>

</div>

---
layout: prism
heading: "Playground: 전방 연쇄"
---

<ChainPlayground lang="ko" />

---
layout: prism
heading: "실습: 전방 연쇄와 후방 연쇄"
---

<div style="font-size: 0.881em;">

<PyRunner>

```python
from collections import deque
rules = [(["Battery", "Key"], "Power"), (["Power", "Fuel"], "EngineRuns"), (["EngineRuns", "GearDrive"], "Moves"),
         (["Power"], "Lights"), (["Lights", "Night"], "Visible")]
facts = ["Battery", "Key", "Fuel", "GearDrive"]
def forward_chaining(rules, facts, query):
    count = [len(premises) for premises, _ in rules]          # premises not yet known, for each rule
    inferred, agenda = set(), deque(facts)
    while agenda:
        p = agenda.popleft()
        if p == query:
            return True
        if p in inferred:
            continue
        inferred.add(p)
        for i, (premises, conclusion) in enumerate(rules):
            if p in premises:
                count[i] -= 1
                if count[i] == 0:                             # all premises known: Modus Ponens
                    print(f"  {' and '.join(premises)} => {conclusion}")
                    agenda.append(conclusion)
    return False
def backward_chaining(rules, facts, goal, depth=0, stack=()):
    print("  " * (depth + 1) + "prove", goal, "(fact)" if goal in facts else "")
    if goal in facts:
        return True
    if goal in stack:                                         # avoid loops
        return False
    return any(all(backward_chaining(rules, facts, p, depth + 1, stack + (goal,)) for p in premises)
               for premises, conclusion in rules if conclusion == goal)
print("forward chaining, query Moves:");   print("  entailed:", forward_chaining(rules, facts, "Moves"))
print("forward chaining, query Visible:"); print("  entailed:", forward_chaining(rules, facts, "Visible"))
print("backward chaining, query Moves:");  print("  entailed:", backward_chaining(rules, facts, "Moves"))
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

- <span class="hl">정리 증명</span>은 모델을 열거하는 대신 문장에 추론 규칙을 적용합니다. 증명을 찾는 일은 탐색 문제입니다.

- 문장이 모든 모델에서 참이면 <span class="hl">타당</span>하고, 어떤 모델에서 참이면 <span class="hl">충족 가능</span>합니다. $\alpha \models \beta$인 것은 $\alpha \land \neg \beta$가 충족 불가능한 것과 같습니다.

- CNF의 절에 대한 <span class="hl">분해</span>는 건전하고 완결적인 추론 절차입니다. KB에 $\neg \alpha$를 추가하고 빈 절을 이끌어 냅니다.

- <span class="hl">한정 절</span>로 이루어진 지식 베이스에서는 선형 시간에 추론할 수 있습니다.
  - <span class="hl">전방 연쇄</span>는 사실에서 결론으로 갑니다(자료 주도).
  - <span class="hl">후방 연쇄</span>는 질의에서 사실로 갑니다(목표 지향).

- 이 모든 것은 여전히 명제 논리입니다. 사실마다 기호 하나, 칸마다 규칙 하나가 필요합니다. 두 번째 회차에서 이 한계를 없앱니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">6주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">왜 1차 논리인가 · 구문과 의미론 · 1차 논리의 추론</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">왜 1차 논리인가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">명제 논리의 한계</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">객체, 관계, 함수</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">구문과 의미론</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">1차 논리의 추론</span></p>
  </div>

</div>

---
layout: prism
heading: 명제 논리의 한계
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.918em;">

- 명제 논리는 선언적이고 합성적이며 추론 방법이 잘 알려져 있습니다. 그러나 표현력이 작습니다.

- "어떤 칸에 미풍이 있는 것은 이웃한 칸에 구덩이가 있는 것과 같다"는 규칙에는 <span class="hl">칸마다</span> 문장이 하나씩 필요합니다.
  - $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$, $\;B_{1,2} \Leftrightarrow (P_{1,1} \lor P_{2,2} \lor P_{1,3})$, ... 4 × 4 동굴에는 16개, 100 × 100 동굴에는 10,000개의 문장.
  - 자연어로는 한 문장이면 됩니다. 자연어는 칸 일반에 대해 말할 수 있기 때문입니다.

- 명제 논리는 세계가 참 또는 거짓인 <span class="hl">사실</span>로 이루어져 있다고 가정합니다. 기호 $P_{1,2}$에는 부분이 없습니다. 이것이 구덩이에 대한 것인지, 칸 (1,2)에 대한 것인지 논리는 알지 못합니다.

- <span class="hl">1차 논리</span>(first-order logic, FOL)는 세계가 <span class="hl">객체</span>와 그들 사이의 <span class="hl">관계</span>로 이루어져 있다고 가정하고, 객체의 일부 또는 전부에 대한 사실을 말할 수 있습니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.86em;">

| 언어 | 세계에 존재하는 것 | 사실에 대해 에이전트가 믿는 것 |
|---|---|---|
| 명제 논리 | 사실 | 참 / 거짓 / 모름 |
| 1차 논리 | 사실, 객체, 관계 | 참 / 거짓 / 모름 |
| 확률론 (7주차) | 사실 | 0과 1 사이의 믿음의 정도 |

</div>

</div>

---
layout: prism
heading: 객체, 관계, 함수
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.942em;">

- <span class="hl">객체</span>(object): 우리가 말하려는 대상. 학생, 과목, 칸, 수, 웜퍼스.

- <span class="hl">관계</span>(relation): 객체들 사이에 성립하는 것.
  - 단항 관계는 <span class="hl">속성</span>입니다: Student, Hard, Breezy.
  - 인자가 더 많은 관계: Takes(학생, 과목), Adjacent(칸, 칸).

- <span class="hl">함수</span>(function): 입력마다 값이 정확히 하나인 관계. AdvisorOf(학생), LeftOf(칸).

- 예: "미나는 지도교수가 가르치는 어려운 과목을 수강한다."
  - 객체: 미나, 어떤 과목, 미나의 지도교수. 속성: 어렵다. 관계: 수강한다, 가르친다. 함수: ~의 지도교수.

- 1차 논리의 <span class="hl">모델</span>은 두 부분으로 이루어집니다.
  - <span class="hl">정의역</span>(domain): 객체의 집합. 비어 있으면 안 됩니다.
  - <span class="hl">해석</span>(interpretation): 각 상수가 어느 객체를 가리키는지, 각 관계가 어떤 객체 순서쌍들을 포함하는지, 각 함수가 어떤 대응인지.

- 가능한 모델의 수는 엄청나게 많거나 무한합니다. 진리표는 더 이상 쓸 수 없으므로, 추론은 문장 자체를 다루어야 합니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">왜 1차 논리인가</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">구문과 의미론</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">항과 원자 문장</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">한정사</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">1차 논리의 추론</span></p>
  </div>

</div>

---
layout: prism
heading: "구문: 항과 원자 문장"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.883em;">

- 세 종류의 기호 (관례상 대문자로 시작하고, 변수는 소문자로 시작합니다)

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.86em;">

| 기호 | 나타내는 것 | 예 |
|---|---|---|
| 상수 기호 | 객체 | $\textit{Mina}$, $\textit{AI}$, $\textit{Kim}$ |
| 술어 기호 | 관계 | $\textit{Student}$, $\textit{Takes}$, $\textit{Hard}$ |
| 함수 기호 | 함수 | $\textit{AdvisorOf}$ |

</div>

- <span class="hl">항</span>(term)은 객체를 가리키는 표현입니다. 상수, 변수, 또는 항에 적용한 함수입니다.
  - $\textit{Mina}$, $\;x$, $\;\textit{AdvisorOf}(\textit{Mina})$, $\;\textit{AdvisorOf}(\textit{AdvisorOf}(x))$

- <span class="hl">원자 문장</span>은 항에 적용한 술어입니다. 사실 하나를 말합니다.
  - $\textit{Student}(\textit{Mina})$, $\;\textit{Takes}(\textit{Mina}, \textit{AI})$, $\;\textit{Teaches}(\textit{AdvisorOf}(\textit{Mina}), \textit{AI})$

- <span class="hl">복합 문장</span>은 명제 논리와 같은 다섯 연결사를 씁니다.
  - $\textit{Takes}(\textit{Mina}, \textit{AI}) \land \textit{Hard}(\textit{AI}) \Rightarrow \textit{Busy}(\textit{Mina})$

- 함수 기호는 아무것도 계산하지 않습니다. $\textit{AdvisorOf}(\textit{Mina})$는 "미나의 지도교수"처럼 객체 하나의 이름입니다.

</div>

---
layout: prism
heading: 전칭 한정사와 존재 한정사
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.947em;">

- <span class="hl">전칭 한정사</span> $\forall$("모든 ~에 대해"): $\forall x\; P$는 정의역의 <span class="hl">모든</span> 객체 $x$에 대해 $P$가 참이면 참입니다.
  - "모든 학생은 AI를 수강한다": $\;\forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$

- <span class="hl">존재 한정사</span> $\exists$("~가 존재한다"): $\exists x\; P$는 <span class="hl">적어도 하나</span>의 객체 $x$에 대해 $P$가 참이면 참입니다.
  - "어떤 학생은 AI를 수강한다": $\;\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$

- $\forall$에는 $\Rightarrow$가, $\exists$에는 $\land$가 자연스러운 연결사입니다. 다른 조합은 흔한 실수입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.86em;">

| 잘못된 문장 | 실제로 말하는 것 |
|---|---|
| $\forall x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$ | 정의역의 모든 것이 학생이고 AI를 수강한다 (과목들도 포함해서) |
| $\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$ | 학생이 아닌 객체가 하나만 있어도 참이 된다 |

</div>

- 두 한정사는 드모르간 법칙처럼 부정으로 연결됩니다.

$$\neg \forall x\; P \;\equiv\; \exists x\; \neg P \qquad\qquad \neg \exists x\; P \;\equiv\; \forall x\; \neg P$$

- "모든 학생이 AI를 수강하는 것은 아니다"는 "AI를 수강하지 않는 학생이 있다"와 같습니다.

</div>

---
layout: prism
heading: 중첩된 한정사와 등호
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

- 한정사는 중첩할 수 있습니다. 같은 한정사끼리는 순서가 상관없습니다. $\forall x\; \forall y$는 $\forall y\; \forall x$와 같습니다.

- <span class="hl">서로 다른</span> 한정사는 순서에 따라 뜻이 달라집니다.
  - $\forall x\; \exists y\; \textit{Likes}(x, y)$: 누구나 누군가를 좋아한다 ($x$마다 다른 사람일 수 있음).
  - $\exists y\; \forall x\; \textit{Likes}(x, y)$: 모두가 좋아하는 한 사람이 있다.
  - 둘째 문장은 첫째 문장을 함축하지만 그 반대는 아닙니다.

- 변수가 둘인 규칙: "어떤 칸에 미풍이 있는 것은 이웃한 칸에 구덩이가 있는 것과 같다".

$$\forall s\; \textit{Breezy}(s) \Leftrightarrow \exists r\; \textit{Adjacent}(r, s) \land \textit{Pit}(r)$$

- 이 <span class="hl">한 문장</span>이 명제 논리의 미풍 규칙 16개를 대신하며, 어떤 크기의 동굴에서도 성립합니다.

- <span class="hl">등호</span>: $t_1 = t_2$는 두 항이 같은 객체를 가리키면 참입니다.
  - $\textit{AdvisorOf}(\textit{Mina}) = \textit{Kim}$
  - "미나는 적어도 두 과목을 수강한다": $\;\exists c\; \exists d\; \textit{Takes}(\textit{Mina}, c) \land \textit{Takes}(\textit{Mina}, d) \land \neg(c = d)$
  - $\neg(c = d)$가 없으면 과목이 하나뿐이어도 문장이 참이 됩니다. $c$와 $d$가 같은 객체를 가리킬 수 있기 때문입니다.

</div>

---
layout: prism
heading: "Playground: 한정사"
---

<QuantifierPlayground lang="ko" />

---
layout: prism
heading: "연습: 자연어에서 1차 논리로"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 술어 $\textit{Student}(x)$, $\textit{Course}(c)$, $\textit{Takes}(x, c)$, $\textit{Hard}(c)$와 상수 $\textit{AI}$를 사용합니다.

- 각 문장을 1차 논리로 옮기세요.
  - (a) 모든 학생은 어떤 과목을 수강한다.
  - (b) 모든 학생이 수강하는 과목이 있다.
  - &#40;c&#41; 어려운 과목을 모두 수강하는 학생은 없다.

- (d) 한 친구가 "어떤 학생은 AI를 수강한다"를 다음과 같이 옮겼습니다.

$$\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$$

- AI를 수강하는 학생이 없는데도 이 문장이 참인 세계를 설명하세요.

- (e) 문장 (a)와 (b) 중 어느 것이 다른 것을 함축하나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 자연어에서 1차 논리로"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.954em;">

- (a) $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Takes}(x, c)$

- (b) $\exists c\; \textit{Course}(c) \land \forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, c)$

- &#40;c&#41; $\neg \exists x\; \textit{Student}(x) \land \forall c\; (\textit{Course}(c) \land \textit{Hard}(c)) \Rightarrow \textit{Takes}(x, c)$
  - 동치인 형태: $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Hard}(c) \land \neg \textit{Takes}(x, c)$. 모든 학생은 어려운 과목 중 적어도 하나를 수강하지 않습니다.

- (d) 학생이 아닌 객체가 있는 세계면 됩니다. 예를 들어 과목 AI 자체가 그렇습니다. $x = \textit{AI}$일 때 전제 $\textit{Student}(\textit{AI})$가 거짓이므로 함의는 참이고, $\exists$에는 그런 $x$ 하나면 충분합니다.
  - 올바른 번역은 $\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$입니다.

- (e) <span class="hl">(b)가 (a)를 함축합니다</span>. 모든 학생이 수강하는 과목이 하나 있다면 모든 학생은 어떤 과목을 수강합니다. 역은 성립하지 않습니다. 학생마다 다른 과목을 수강하는 세계에서는 (a)가 참이고 (b)가 거짓입니다.

- (a)와 (b)에는 같은 단어들이 나오고 <span class="hl">한정사의 순서</span>만 다릅니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">왜 1차 논리인가</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">구문과 의미론</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">1차 논리의 추론</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">예시화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">단일화와 일반화된 전건 긍정</span></p>
  </div>

</div>

---
layout: prism
heading: 1차 논리의 사용
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.869em;">

- 1차 논리의 지식 베이스도 앞에서와 같은 두 연산으로 씁니다.
  - <span class="hl">TELL</span>은 문장(단언)을 추가합니다: $\textit{Student}(\textit{Mina})$, $\;\forall x\; \textit{Student}(x) \Rightarrow \textit{Person}(x)$.
  - <span class="hl">ASK</span>는 질의합니다: $\textit{Person}(\textit{Mina})$는 참을 돌려줍니다.

- 변수가 있는 질의는 <span class="hl">어떤 객체에 대해</span> 문장이 참인지를 묻습니다. 답은 <span class="hl">치환</span>(substitution), 즉 변수에 대한 결속의 목록입니다.
  - $\textit{Person}(x)$를 물으면 $x$를 $\textit{Mina}$에 결속하는 치환을 돌려주며 $x / \textit{Mina}$로 적습니다.

- 다음 슬라이드들에서 쓸 작은 지식 베이스:

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.86em;">

| | 문장 |
|---|---|
| 규칙 | $\forall x\; \forall c\; \textit{Student}(x) \land \textit{Takes}(x, c) \land \textit{Hard}(c) \Rightarrow \textit{Busy}(x)$ |
| 사실 | $\textit{Student}(\textit{Mina})$, $\;\textit{Student}(\textit{Jisu})$, $\;\textit{Takes}(\textit{Mina}, \textit{AI})$, $\;\textit{Takes}(\textit{Jisu}, \textit{Art})$, $\;\textit{Hard}(\textit{AI})$ |

</div>

- 이 규칙은 1차 논리의 <span class="hl">한정 절</span>입니다. 모든 학생과 모든 과목에 대해 한꺼번에 말합니다.

- 질문: 기계는 어떻게 $\textit{Busy}(\textit{Mina})$를 이끌어 낼까요? 그리고 또 누가 바쁠까요?

</div>

---
layout: prism
heading: 예시화에 의한 추론
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.903em;">

- <span class="hl">전칭 예시화</span>(universal instantiation): $\forall x\; \alpha$에서, $x$를 임의의 기초항(변수가 없는 항)으로 바꾼 $\alpha$를 추론할 수 있습니다.
  - 규칙에 $x / \textit{Mina}$, $c / \textit{AI}$를 적용하면:
  - $\textit{Student}(\textit{Mina}) \land \textit{Takes}(\textit{Mina}, \textit{AI}) \land \textit{Hard}(\textit{AI}) \Rightarrow \textit{Busy}(\textit{Mina})$

- <span class="hl">존재 예시화</span>(existential instantiation): $\exists x\; \alpha$에서, $x$를 다른 어디에도 나오지 않는 <span class="hl">새</span> 상수(스콜렘 상수)로 바꾼 $\alpha$를 추론할 수 있습니다.
  - $\exists c\; \textit{Takes}(\textit{Jisu}, c)$에서 $\textit{Takes}(\textit{Jisu}, C_1)$을 추론합니다. 모르는 과목에 이름을 붙이는 것입니다.

- <span class="hl">명제화</span>(propositionalization): 모든 규칙을 가능한 모든 방법으로 예시화합니다. 결과에는 변수가 없으므로 기초 원자 문장 각각을 명제 기호로 취급할 수 있고, A회차의 방법을 쓸 수 있습니다.

- 문제는 대부분의 예시가 쓸모없다는 것입니다.
  - 학생 2명과 과목 2개, 모두 4개의 상수만으로도 규칙의 예시는 $4 \times 4 = 16$개입니다. $x / \textit{AI}$, $c / \textit{Mina}$인 것도 포함됩니다. 그중 하나만 발동합니다.
  - 함수 기호가 있으면 기초항이 무한히 많습니다: $\textit{AdvisorOf}(\textit{Mina})$, $\textit{AdvisorOf}(\textit{AdvisorOf}(\textit{Mina}))$, ...

- 더 좋은 아이디어: 규칙의 전제를 알려진 사실과 일치시키는 치환을 직접 찾습니다.

</div>

---
layout: prism
heading: 단일화와 일반화된 전건 긍정
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.903em;">

- <span class="hl">단일화</span>(unification): $\text{UNIFY}(p, q)$는 두 문장을 똑같게 만드는 치환 $\theta$를 돌려주고, 그런 치환이 없으면 실패합니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.86em;">

| $p$ | $q$ | $\text{UNIFY}(p, q)$ |
|---|---|---|
| $\textit{Takes}(\textit{Mina}, c)$ | $\textit{Takes}(\textit{Mina}, \textit{AI})$ | $c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Mina}, c)$ | $x / \textit{Mina}$, $\;c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Jisu}, \textit{Art})$ | 실패: $\textit{AI}$와 $\textit{Art}$는 서로 다른 상수 |

</div>

- <span class="hl">일반화된 전건 긍정</span>(generalized Modus Ponens): 어떤 치환 $\theta$가 규칙의 모든 전제 $p_i$를 알려진 사실 $p_i'$와 똑같게 만들면, $\theta$를 적용한 결론을 추론합니다.

$$\frac{p_1', \; p_2', \; \ldots, \; p_n', \quad (p_1 \land p_2 \land \cdots \land p_n \Rightarrow q)}{\text{SUBST}(\theta, q)}$$

- 우리 규칙에서: 전제 $\textit{Student}(x)$, $\textit{Takes}(x, c)$, $\textit{Hard}(c)$는 $\theta$ = $x / \textit{Mina}$, $c / \textit{AI}$로 사실 $\textit{Student}(\textit{Mina})$, $\textit{Takes}(\textit{Mina}, \textit{AI})$, $\textit{Hard}(\textit{AI})$와 일치합니다. $\textit{Busy}(\textit{Mina})$를 추론합니다.
  - $x / \textit{Jisu}$로는 전제 $\textit{Hard}(\textit{Art})$와 일치하는 사실이 없으므로 $\textit{Busy}(\textit{Jisu})$는 추론되지 않습니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 단일화"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 변수는 소문자($x$, $y$, $z$)이고 상수는 대문자로 시작합니다. 각 쌍의 단일화 치환을 구하거나, 단일화가 실패하는 이유를 설명하세요.

<div style="margin: 0.5rem auto 0 auto; width: 76%; font-size: 0.92em;">

| | $p$ | $q$ |
|---|---|---|
| (a) | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(\textit{Mina}, \textit{Jisu})$ |
| (b) | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(y, \textit{Hana})$ |
| &#40;c&#41; | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(y, \textit{MotherOf}(y))$ |
| (d) | $\textit{Likes}(\textit{Mina}, x)$ | $\textit{Likes}(x, \textit{Hana})$ |
| (e) | $\textit{Likes}(x, \textit{MotherOf}(x))$ | $\textit{Likes}(\textit{MotherOf}(z), z)$ |

</div>

- (f) (d)의 두 문장은 지식 베이스의 서로 다른 규칙에서 왔습니다. 어떻게 하면 실패를 피할 수 있나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 단일화"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

- (a) $x / \textit{Jisu}$

- (b) $y / \textit{Mina}$, $\;x / \textit{Hana}$

- &#40;c&#41; $y / \textit{Mina}$, $\;x / \textit{MotherOf}(\textit{Mina})$. 첫째 인자에서 $y$가 결속되고, 그러면 둘째 인자는 $\textit{MotherOf}(\textit{Mina})$가 됩니다.

- (d) <span class="hl">실패</span>. 첫째 인자는 $x / \textit{Mina}$를, 둘째 인자는 $x / \textit{Hana}$를 요구합니다. 변수 하나가 서로 다른 두 상수일 수는 없습니다.

- (e) <span class="hl">실패</span>. 첫째 인자에서 $x / \textit{MotherOf}(z)$를 얻습니다. 그러면 둘째 인자는 $\textit{MotherOf}(\textit{MotherOf}(z)) = z$를 요구합니다. 변수 $z$가 자기 자신을 포함해야 하는 셈입니다. <span class="hl">출현 검사</span>(occur check)가 이것을 거부합니다.

- (f) 두 문장이 우연히 같은 이름 $x$를 썼을 뿐입니다. <span class="hl">변수 이름 분리</span>(standardizing apart)는 단일화 전에 한 문장의 변수 이름을 바꿉니다.
  - $\textit{Likes}(x_2, \textit{Hana})$는 $\textit{Likes}(\textit{Mina}, x)$와 단일화됩니다: $\;x_2 / \textit{Mina}$, $\;x / \textit{Hana}$.

- 단일화 치환은 가능한 한 일반적이어야 합니다. (b)에서처럼 꼭 필요한 것만 결속한 것이 <span class="hl">가장 일반적인 단일화 치환</span>(most general unifier)이며, 변수 이름을 바꾸는 것을 제외하면 유일합니다.

</div>

---
layout: prism
heading: "실습: 파이썬으로 만든 단일화"
---

<div style="font-size: 0.881em;">

<PyRunner>

```python
# A term is a string or a tuple (functor, arg1, ...). Variables start with a lowercase letter.
def is_var(t): return isinstance(t, str) and t[0].islower()
def subst(t, s):                                              # apply the substitution s to the term t
    if is_var(t): return subst(s[t], s) if t in s else t
    return tuple(subst(a, s) for a in t) if isinstance(t, tuple) else t
def occurs(v, t): return v == t or (isinstance(t, tuple) and any(occurs(v, a) for a in t))
def unify(x, y, s):
    if s is None: return None
    x, y = subst(x, s), subst(y, s)
    if x == y: return s
    if is_var(x): return None if occurs(x, y) else {**s, x: y}        # occur check
    if is_var(y): return unify(y, x, s)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y): s = unify(a, b, s)
        return s
    return None
def show(t): return t if isinstance(t, str) else f"{t[0]}({', '.join(show(a) for a in t[1:])})"
pairs = [(("Likes", "Mina", "x"), ("Likes", "Mina", "Jisu")), (("Likes", "Mina", "x"), ("Likes", "y", "Hana")),
         (("Likes", "Mina", "x"), ("Likes", "y", ("MotherOf", "y"))),
         (("Likes", "Mina", "x"), ("Likes", "x", "Hana")),
         (("Likes", "x", ("MotherOf", "x")), ("Likes", ("MotherOf", "z"), "z"))]
for p, q in pairs:
    s = unify(p, q, {})
    print(f"{show(p):22s} {show(q):24s}", "fail" if s is None else {v: show(subst(v, s)) for v in s})
def match(premises, facts, s):                                # all substitutions that satisfy every premise
    if not premises: yield s; return
    for f in facts:
        s2 = unify(premises[0], f, s)
        if s2 is not None: yield from match(premises[1:], facts, s2)
F = [("Student", "Mina"), ("Student", "Jisu"), ("Takes", "Mina", "AI"), ("Takes", "Jisu", "Art"), ("Hard", "AI")]
rule = ([("Student", "x"), ("Takes", "x", "c"), ("Hard", "c")], ("Busy", "x"))
print("generalized Modus Ponens:", [show(subst(rule[1], s)) for s in match(rule[0], F, {})])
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

- <span class="hl">1차 논리</span>는 객체, 관계, 함수로 이루어진 세계를 기술합니다. 항은 객체를 가리키고, 원자 문장은 객체에 대한 사실을 말합니다.

- <span class="hl">한정사</span>는 모든 객체에 대한 사실($\forall$, 대개 $\Rightarrow$와 함께)이나 어떤 객체에 대한 사실($\exists$, 대개 $\land$와 함께)을 말합니다. 서로 다른 한정사의 순서는 뜻을 바꿉니다.

- 한정사가 있는 추론: <span class="hl">예시화</span>는 변수를 기초항으로 바꾸고, <span class="hl">단일화</span>는 두 문장을 똑같게 만드는 치환을 찾습니다.

- <span class="hl">일반화된 전건 긍정</span>은 전제와 일치하는 모든 사실에 규칙을 적용합니다. 이를 통해 연쇄와 분해가 1차 논리로 확장됩니다.

- <span class="hl">다음 주 (W07)</span>: 계획과 불확실성
  - A회차: 지식 표현과 고전적 계획
  - B회차: 불확실성, 베이즈 규칙, 나이브 베이즈
  - 읽을거리: 교과서 10.1–10.2절과 11.1–11.2절, 12.1–12.6절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
