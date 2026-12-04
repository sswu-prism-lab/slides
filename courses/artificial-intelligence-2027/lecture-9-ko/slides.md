---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 9 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-9/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">9주차: 베이즈 네트워크</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span class="text-gray-900 dark:text-gray-100">베이즈 네트워크</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">베이즈 네트워크</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">의미</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">구조</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정확한 추론</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">표집</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가능도 가중</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">베이즈 네트워크</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">나이브 베이즈에서 네트워크로</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">노드, 간선, 조건부 확률표</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">의미</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">구조</span></p>
  </div>

</div>

---
layout: prism
heading: 나이브 베이즈에서 네트워크로
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 7주차: 완전 결합 분포는 모든 질의에 답하지만, 부울 변수가 $n$개이면 $2^n - 1$개의 수가 필요합니다. 실제 문제에서는 그 수들을 추정할 수도 저장할 수도 없습니다.

- 독립과 조건부 독립이 크기를 줄입니다. 나이브 베이즈 모델은 정해진 패턴 하나를 썼습니다. 원인 하나, 그리고 원인이 주어지면 조건부 독립인 결과들입니다.
  - $\mathbf{P}(\textit{Flu}, \textit{Fever}, \textit{Cough}) = \mathbf{P}(\textit{Flu})\, \mathbf{P}(\textit{Fever} \mid \textit{Flu})\, \mathbf{P}(\textit{Cough} \mid \textit{Flu})$: 수 7개 대신 5개.

- 실제 영역은 더 복잡합니다.
  - 증상 하나에 <span class="hl">원인이 여럿</span>일 수 있습니다. 기침은 독감 때문일 수도, 알레르기 때문일 수도 있습니다.
  - 결과가 <span class="hl">또 다른 결과</span>를 낳습니다. 열이 나면 학생이 수업에 빠집니다.

- <span class="hl">베이즈 네트워크</span>(Bayesian network)는 이런 의존 관계의 어떤 패턴이든 그래프로 나타냅니다. 결합 분포에 대한 완전한 기술이며, 대개 매우 간결합니다.

- 베이즈 네트워크와 확률의 관계는 규칙의 지식 베이스와 논리의 관계와 같습니다. <span class="hl">국소적인</span> 지식(무엇이 무엇에 직접 의존하는가)을 적어 두면, 추론이 모든 질의의 답을 이끌어 냅니다.

---
layout: prism
heading: 베이즈 네트워크
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">베이즈 네트워크</span>는 확률이 붙은 방향 그래프입니다.
  - <span class="hl">노드</span> 하나가 확률 변수 하나입니다.
  - $X$에서 $Y$로 가는 방향 <span class="hl">간선</span>은 $X$가 $Y$의 <span class="hl">부모</span>(parent)라는 뜻입니다. $X$가 $Y$에 직접 영향을 줍니다.
  - 그래프에 방향 순환이 없습니다. 방향성 비순환 그래프(DAG)입니다.
  - 각 노드 $X_i$에는 부모가 노드에 미치는 영향을 주는 조건부 분포 $\mathbf{P}(X_i \mid \textit{Parents}(X_i))$가 있습니다.

- 이산 변수의 조건부 분포는 <span class="hl">조건부 확률표</span>(conditional probability table, CPT)입니다. 부모 값의 조합마다 행이 하나씩 있습니다.
  - 부울 부모가 $k$개인 부울 노드에는 $2^k$개의 행이 있고, 행마다 수 하나 $P(x_i \mid \ldots)$가 필요합니다. 다른 값의 확률은 1에서 그 수를 뺀 것입니다.
  - 부모가 없는 노드에는 행이 하나입니다. 그 노드의 사전 확률입니다.

- <span class="hl">구조</span>(노드와 간선)는 어느 변수가 어느 변수에 직접 의존하는지를 말하고, <span class="hl">매개변수</span>(CPT의 수)는 얼마나 강하게 의존하는지를 말합니다.

- 간선은 대개 원인에서 결과로 향합니다. 전문가가 수치를 주기에 자연스러운 방향입니다.

---
layout: prism
heading: "예제: 진단 네트워크"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.873em;">

<div style="display: grid; grid-template-columns: 1.2fr 0.95fr 0.95fr; column-gap: 1.2rem; align-items: start;">
<div>

- 학생에 대한 다섯 부울 변수: 독감($\textit{Flu}$), 알레르기($\textit{Allergy}$), 열($\textit{Fever}$), 기침($\textit{Cough}$), 수업 결석($\textit{Absent}$).

- 구조에 담긴 지식
  - 독감은 열과 기침의 원인입니다.
  - 알레르기도 기침의 원인입니다.
  - 열이 나면 결석합니다.

- 수 10개가 31칸짜리 결합 분포표 전체를 정합니다.

- 7주차의 수치와 같습니다: $P(\textit{cough} \mid \textit{flu}) = 0.2 \times 0.9 + 0.8 \times 0.65 = 0.7$.

</div>
<div>

<svg viewBox="0 0 330 236" style="width: 100%; display: block; margin: 0 auto;">
  <defs><marker id="bn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M97.4 49.3 L73.8 99.3" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M126.1 47.3 L165.9 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M245.9 47.3 L206.1 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M58.0 136.0 L58.0 180.0" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="110" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="110" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">독감</text>
  <ellipse cx="262" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="262" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">알레르기</text>
  <ellipse cx="58" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">열</text>
  <ellipse cx="186" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="186" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">기침</text>
  <ellipse cx="58" cy="202" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="206.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">결석</text>

</svg>

</div>
<div>

<div style="font-size: 0.74em;">

| $P(\textit{flu})$ | $P(\textit{allergy})$ |
|---|---|
| 0.1 | 0.2 |

| $\textit{Flu}$ | $P(\textit{fever} \mid \textit{Flu})$ | $\textit{Fever}$ | $P(\textit{absent} \mid \textit{Fever})$ |
|---|---|---|---|
| T | 0.8 | T | 0.7 |
| F | 0.1 | F | 0.05 |

| $\textit{Flu}$ | $\textit{Allergy}$ | $P(\textit{cough} \mid \textit{Flu}, \textit{Allergy})$ |
|---|---|---|
| T | T | 0.9 |
| T | F | 0.65 |
| F | T | 0.6 |
| F | F | 0.1 |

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
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 네트워크</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">의미</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">곱으로 나타낸 결합 분포</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">간결성</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">구조</span></p>
  </div>

</div>

---
layout: prism
heading: 곱으로 나타낸 결합 분포
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.855em;">

- 베이즈 네트워크의 의미: 완전 결합 분포의 모든 칸은 각 CPT에서 수 하나씩을 가져와 <span class="hl">곱한</span> 것입니다.

$$P(x_1, \ldots, x_n) = \prod_{i=1}^{n} P(x_i \mid \textit{parents}(X_i))$$

- 우리 네트워크에서 결합 분포는 인수 다섯 개의 곱입니다:

$$\mathbf{P}(\textit{Flu})\, \mathbf{P}(\textit{Allergy})\, \mathbf{P}(\textit{Fever} \mid \textit{Flu})\, \mathbf{P}(\textit{Cough} \mid \textit{Flu}, \textit{Allergy})\, \mathbf{P}(\textit{Absent} \mid \textit{Fever})$$

- 예: 독감이 있고, 알레르기는 없고, 열과 기침이 있고, 결석한 학생.

$$P(\textit{flu}, \neg \textit{allergy}, \textit{fever}, \textit{cough}, \textit{absent}) = 0.1 \times 0.8 \times 0.8 \times 0.65 \times 0.7 = 0.029$$

- 이 식이 나오는 곳: 곱 규칙으로는 언제나 <span class="hl">연쇄 법칙</span>(chain rule)을 쓸 수 있습니다.

$$P(x_1, \ldots, x_n) = P(x_1)\, P(x_2 \mid x_1)\, P(x_3 \mid x_1, x_2) \cdots P(x_n \mid x_1, \ldots, x_{n-1})$$

- 네트워크는 각 인수에서 부모만 중요하다고 주장합니다: $P(x_i \mid x_1, \ldots, x_{i-1}) = P(x_i \mid \textit{parents}(X_i))$. 없는 간선 하나하나가 조건부 독립에 대한 주장입니다.

</div>

---
layout: prism
heading: 간결성
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- 네트워크가 간결한 이유는 각 변수가 <span class="hl">소수</span>의 다른 변수에만 직접 의존하기 때문입니다. 이런 시스템을 국소적으로 구조화되었다, 또는 희소하다고 합니다.

- 부울 변수 $n$개가 각각 많아야 $k$개의 부모를 가질 때 필요한 수의 개수:

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.88em;">

| | 완전 결합 분포 | 베이즈 네트워크 |
|---|---|---|
| 일반적으로 | $2^n - 1$ | 많아야 $n \cdot 2^k$ |
| 우리 네트워크 ($n = 5$) | 31 | $1 + 1 + 2 + 4 + 2 = 10$ |
| $n = 30$, $k = 5$ | 약 $10^9$ | 많아야 960 |

</div>

- 부모의 수가 적게 유지되는 한, 크기는 변수 개수에 지수적이 아니라 <span class="hl">선형</span>으로 늘어납니다.

- 비용은 $k$에 숨어 있습니다. 부모가 많은 노드는 CPT가 큽니다. 부울 부모가 10개이면 1,024행입니다.

- 완전히 연결된 네트워크(모든 노드가 앞의 노드 전부를 부모로 가짐)는 완전 결합 분포표보다 나을 것이 없습니다. 간결성은 <span class="hl">없는 간선</span>에서 나옵니다.

- 수가 적으면 그 수를 추정할 수도 있습니다. 데이터에서 추정하거나, 전문가에게 31개가 아니라 10개의 질문만 하면 됩니다.

</div>

---
layout: prism
heading: "연습: 네트워크 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.98em;">

<div style="display: grid; grid-template-columns: 1.9fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 진단 네트워크를 사용합니다. $P(\textit{flu}) = 0.1$, $P(\textit{allergy}) = 0.2$, $P(\textit{fever} \mid \textit{flu}) = 0.8$, $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$, $P(\textit{absent} \mid \textit{fever}) = 0.7$, $P(\textit{absent} \mid \neg \textit{fever}) = 0.05$.

- (a) 다섯 변수가 모두 거짓일 확률을 구하세요.

- (b) $P(\neg \textit{flu}, \textit{allergy}, \neg \textit{fever}, \textit{cough}, \neg \textit{absent})$를 구하세요.

- &#40;c&#41; 부모가 $\textit{Fever}$와 $\textit{Cough}$인 새 노드 $\textit{Tired}$를 추가합니다. 네트워크에 수가 몇 개 더 필요한가요? 완전 결합 분포표는 몇 칸에서 몇 칸으로 늘어나나요?

- (d) 이 네트워크에 따르면 알레르기는 열에 직접 영향을 주나요? 그래프의 무엇에서 알 수 있나요?

</div>
<div>

<svg viewBox="0 0 330 236" style="width: 100%; display: block; margin: 0 auto;">
  <defs><marker id="bn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M97.4 49.3 L73.8 99.3" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M126.1 47.3 L165.9 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M245.9 47.3 L206.1 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M58.0 136.0 L58.0 180.0" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="110" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="110" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">독감</text>
  <ellipse cx="262" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="262" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">알레르기</text>
  <ellipse cx="58" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">열</text>
  <ellipse cx="186" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="186" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">기침</text>
  <ellipse cx="58" cy="202" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="206.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">결석</text>

</svg>

<div style="font-size: 0.7em; margin-top: 0.4rem;">

| $\textit{Flu}$ | $\textit{Allergy}$ | $P(\textit{cough} \mid \textit{Flu}, \textit{Allergy})$ |
|---|---|---|
| T | T | 0.9 |
| T | F | 0.65 |
| F | T | 0.6 |
| F | F | 0.1 |

</div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: 네트워크 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 각 CPT에서 "거짓" 값에 해당하는 인수를 하나씩 가져옵니다.

$$P(\neg \textit{flu}, \neg \textit{allergy}, \neg \textit{fever}, \neg \textit{cough}, \neg \textit{absent}) = 0.9 \times 0.8 \times 0.9 \times 0.9 \times 0.95 = 0.554$$

- 학생의 절반 이상은 다섯 가지 중 어느 것에도 해당하지 않습니다.

- (b) 기침 표에서 $\textit{Flu}$ = F, $\textit{Allergy}$ = T인 행의 값은 0.6입니다.

$$P(\neg \textit{flu}, \textit{allergy}, \neg \textit{fever}, \textit{cough}, \neg \textit{absent}) = 0.9 \times 0.2 \times 0.9 \times 0.6 \times 0.95 = 0.092$$

- &#40;c&#41; 부울 부모가 2개인 부울 노드에는 $2^2 = 4$개의 행이 있으므로 네트워크에는 수가 <span class="hl">4개</span> 더 필요합니다. 모두 14개입니다. 완전 결합 분포표는 31칸에서 $2^6 - 1 = 63$칸으로 늘어납니다.

- (d) <span class="hl">주지 않습니다</span>. $\textit{Allergy}$에서 $\textit{Fever}$로 가는 간선이 없고, $\textit{Fever}$의 부모는 $\textit{Flu}$ 하나뿐입니다. 학생이 독감인지 알고 나면 알레르기는 열에 대해 아무것도 알려 주지 않습니다.
  - 다른 것을 전혀 모르는 상태에서는 $\textit{Allergy}$와 $\textit{Fever}$가 여기서 완전히 독립이기도 합니다. 공통 원인이 없기 때문입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이즈 네트워크</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">의미</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">구조</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">네트워크 구성하기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">조건부 독립</span></p>
  </div>

</div>

---
layout: prism
heading: 네트워크 구성하기
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.868em;">

- 언제나 올바른 네트워크를 주는 절차
  - 변수의 <span class="hl">순서</span> $X_1, \ldots, X_n$을 정합니다.
  - $X_i$마다 차례로, 앞선 변수 중 <span class="hl">최소한의 집합</span>을 부모로 고릅니다. 그 부모가 주어지면 나머지 앞선 변수는 더 이상 상관이 없어야 합니다: $\mathbf{P}(X_i \mid X_1, \ldots, X_{i-1}) = \mathbf{P}(X_i \mid \textit{Parents}(X_i))$.
  - $X_i$의 CPT를 적습니다.

- 어떤 순서로 해도 같은 결합 분포를 나타내는 네트워크가 나옵니다. 그러나 네트워크가 얼마나 간결한지는 순서가 결정합니다.

- <span class="hl">원인을 결과보다 먼저</span>: $\textit{Flu}$, $\textit{Allergy}$, $\textit{Fever}$, $\textit{Cough}$, $\textit{Absent}$ 순서로 하면 간선 4개, 수 10개인 우리 네트워크가 나옵니다.

- <span class="hl">결과를 원인보다 먼저</span>: $\textit{Absent}$, $\textit{Cough}$, $\textit{Fever}$, $\textit{Allergy}$, $\textit{Flu}$ 순서로 하면 간선이 더 필요합니다.
  - $\textit{Cough}$에는 $\textit{Absent}$가 부모로 필요합니다. 결석한 학생은 아플 가능성이 크고, 따라서 기침할 가능성도 큽니다.
  - $\textit{Flu}$에는 $\textit{Fever}$, $\textit{Cough}$, $\textit{Allergy}$가 부모로 필요합니다.
  - 수치도 주기에 부자연스럽습니다. $P(\textit{cough} \mid \textit{absent})$는 얼마일까요?

- 실용적인 규칙: 근본 원인을 먼저 넣고, 그것이 직접 영향을 주는 변수를 넣고, 이런 식으로 계속합니다. 인과 모델이 대개 가장 간결하고, 그 수치를 얻기도 가장 쉽습니다.

</div>

---
layout: prism
heading: 네트워크의 조건부 독립
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.858em;">

<div style="display: grid; grid-template-columns: 2fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 그래프에서 조건부 독립을 읽을 수 있습니다. 기본 성질: 노드는 <span class="hl">부모가 주어지면</span> 자손이 아닌 모든 노드와 조건부 독립입니다.

- 세 가지 기본 패턴
  - <span class="hl">사슬</span> 독감 → 열 → 결석: 열을 알고 나면 독감은 결석에 대해 더 알려 주는 것이 없습니다.
  - <span class="hl">공통 원인</span> 열 ← 독감 → 기침: 열과 기침은 종속이지만, 독감이 주어지면 독립입니다 (나이브 베이즈).
  - <span class="hl">공통 결과</span> 독감 → 기침 ← 알레르기: 독감과 알레르기는 독립입니다. 그러나 기침이 관측되면 <span class="hl">종속</span>이 됩니다.

- 마지막 패턴이 <span class="hl">설명 소거</span>(explaining away)입니다. 기침하는 학생이 독감이라는 것을 알면 기침이 이미 설명되므로 알레르기일 가능성은 줄어듭니다.
  - $P(\textit{allergy}) = 0.20$, $\;P(\textit{allergy} \mid \textit{cough}) = 0.50$, $\;P(\textit{allergy} \mid \textit{cough}, \textit{flu}) = 0.26$

- 노드의 <span class="hl">마르코프 담요</span>(Markov blanket)는 부모, 자식, 자식의 다른 부모입니다. 이것이 주어지면 노드는 네트워크의 나머지 전부와 독립입니다.

</div>
<div>

<svg viewBox="0 0 330 236" style="width: 100%; display: block; margin: 0 auto;">
  <defs><marker id="bn-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;"/></marker></defs>
  <path d="M97.4 49.3 L73.8 99.3" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M126.1 47.3 L165.9 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M245.9 47.3 L206.1 101.7" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <path d="M58.0 136.0 L58.0 180.0" marker-end="url(#bn-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;"/>
  <ellipse cx="110" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="110" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">독감</text>
  <ellipse cx="262" cy="34" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="262" y="38.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">알레르기</text>
  <ellipse cx="58" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">열</text>
  <ellipse cx="186" cy="118" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="186" y="122.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">기침</text>
  <ellipse cx="58" cy="202" rx="44" ry="17" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.4;"/>
  <text x="58" y="206.5" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">결석</text>

</svg>

</div>
</div>

</div>

---
layout: prism
heading: "Playground: 베이즈 네트워크"
---

<BayesNetPlayground lang="ko" />

---
layout: prism
heading: "실습: 파이썬으로 만든 베이즈 네트워크"
---

<PyRunner>

```python
from itertools import product
parents = {"Flu": [], "Allergy": [], "Fever": ["Flu"], "Cough": ["Flu", "Allergy"], "Absent": ["Fever"]}
cpt = {"Flu": {(): 0.1}, "Allergy": {(): 0.2}, "Fever": {(True,): 0.8, (False,): 0.1},   # P(X = true | parents)
       "Cough": {(True, True): 0.9, (True, False): 0.65, (False, True): 0.6, (False, False): 0.1},
       "Absent": {(True,): 0.7, (False,): 0.05}}
variables = list(parents)
def prob(var, value, world):                               # P(var = value | values of its parents in world)
    p = cpt[var][tuple(world[x] for x in parents[var])]
    return p if value else 1 - p
def joint(world):                                          # product of one factor per node
    result = 1.0
    for var in variables:
        result *= prob(var, world[var], world)
    return result
worlds = [dict(zip(variables, values)) for values in product([True, False], repeat=len(variables))]
print("worlds:", len(worlds), "  sum of all joint probabilities:", round(sum(joint(w) for w in worlds), 6))
print("numbers in the network:", sum(len(t) for t in cpt.values()), "  full joint table:", len(worlds) - 1)
example = dict(Flu=True, Allergy=False, Fever=True, Cough=True, Absent=True)
print("P(flu, no allergy, fever, cough, absent) =", round(joint(example), 5))
def query(var, evidence):                                  # P(var = true | evidence) by summing joint entries
    match = [w for w in worlds if all(w[k] == v for k, v in evidence.items())]
    return sum(joint(w) for w in match if w[var]) / sum(joint(w) for w in match)
print("P(allergy)              =", round(query("Allergy", {}), 3))
print("P(allergy | cough)      =", round(query("Allergy", {"Cough": True}), 3))
print("P(allergy | cough, flu) =", round(query("Allergy", {"Cough": True, "Flu": True}), 3), "  <- explaining away")
print("P(flu | absent)         =", round(query("Flu", {"Absent": True}), 3))
print("P(flu | absent, fever)  =", round(query("Flu", {"Absent": True, "Fever": True}), 3),
      "  P(flu | fever) =", round(query("Flu", {"Fever": True}), 3))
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

- <span class="hl">베이즈 네트워크</span>는 확률 변수들의 방향성 비순환 그래프입니다. 각 노드에는 부모가 주어졌을 때의 <span class="hl">조건부 확률표</span>가 있습니다.

- 네트워크는 완전 결합 분포를 곱으로 정의합니다: $P(x_1, \ldots, x_n) = \prod_i P(x_i \mid \textit{parents}(X_i))$.

- <span class="hl">간결</span>합니다. 모든 노드의 부모가 많아야 $k$개이면 $2^n - 1$개 대신 많아야 $n \cdot 2^k$개의 수가 필요합니다.

- 네트워크를 구성할 때는 <span class="hl">원인을 결과보다 먼저</span> 놓는 순서를 쓰고, 노드마다 최소한의 부모 집합을 줍니다.

- 그래프는 <span class="hl">조건부 독립</span>을 보여 줍니다. 노드는 부모가 주어지면 자손이 아닌 노드와 독립입니다. 공통 결과를 관측하면 그 원인들이 종속이 됩니다(<span class="hl">설명 소거</span>).

- 네트워크는 지식을 담고 있습니다. 두 번째 회차는 그것을 쓰는 일, 즉 어떤 질의에 대해서든 $\mathbf{P}(X \mid \mathbf{e})$를 계산하는 일을 다룹니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">9주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">정확한 추론 · 표집 · 가능도 가중</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정확한 추론</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">열거에 의한 추론</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">정확한 추론의 비용</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표집</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가능도 가중</span></p>
  </div>

</div>

---
layout: prism
heading: 베이즈 네트워크의 추론
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 기본 과제: <span class="hl">증거 변수</span>의 관측값 $\mathbf{e}$가 주어졌을 때 <span class="hl">질의 변수</span> $X$의 사후 분포를 계산합니다.
  - $\mathbf{P}(\textit{Flu} \mid \textit{cough})$: 질의 변수는 $\textit{Flu}$이고, 증거는 $\textit{Cough} = \textit{true}$입니다.

- 나머지 변수는 모두 <span class="hl">숨은 변수</span>(hidden variable) $\mathbf{Y}$입니다. 여기서는 $\textit{Allergy}$, $\textit{Fever}$, $\textit{Absent}$입니다. 값을 모르므로 그 모든 값에 대해 더해야 합니다.

$$\mathbf{P}(X \mid \mathbf{e}) = \alpha\, \mathbf{P}(X, \mathbf{e}) = \alpha \sum_{\mathbf{y}} \mathbf{P}(X, \mathbf{e}, \mathbf{y})$$

- 합의 각 항은 완전 결합 분포의 칸 하나이고, 네트워크는 각 칸을 CPT 수들의 곱으로 줍니다. 따라서 베이즈 네트워크는 <span class="hl">어떤</span> 질의에도 답할 수 있습니다.

- 같은 네트워크가 모든 방향으로 동작합니다.
  - 진단(결과에서 원인으로): $\mathbf{P}(\textit{Flu} \mid \textit{absent})$
  - 인과(원인에서 결과로): $\mathbf{P}(\textit{Absent} \mid \textit{flu})$
  - 공통 결과의 원인들 사이: $\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$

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

<div style="font-size: 0.93em;">

- 질의: $\mathbf{P}(\textit{Flu} \mid \textit{cough})$. 네트워크의 곱을 숨은 변수 $a$(알레르기), $v$(열), $s$(결석)에 대해 더하고, 각 인수를 그것과 관계없는 합 밖으로 꺼냅니다.

$$P(\textit{flu} \mid \textit{cough}) = \alpha\, P(\textit{flu}) \sum_{a} P(a)\, P(\textit{cough} \mid \textit{flu}, a) \sum_{v} P(v \mid \textit{flu}) \sum_{s} P(s \mid v)$$

- $s$에 대한 합과 $v$에 대한 합은 분포 전체의 합이므로 각각 1입니다. $\textit{Fever}$와 $\textit{Absent}$는 이 질의와 <span class="hl">무관</span>합니다. 질의의 조상도, 증거의 조상도 아니기 때문입니다.

- 남는 것을 $\textit{Flu}$의 두 값에 대해 계산하면:

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| $\textit{Flu}$ | 사전 확률 | $\textit{Allergy}$에 대한 합 | 곱 |
|---|---|---|---|
| 참 | 0.1 | $0.2 \times 0.9 + 0.8 \times 0.65 = 0.70$ | 0.07 |
| 거짓 | 0.9 | $0.2 \times 0.6 + 0.8 \times 0.1 = 0.20$ | 0.18 |

</div>

- 정규화: $\mathbf{P}(\textit{Flu} \mid \textit{cough}) = \alpha \langle 0.07, 0.18 \rangle = \langle 0.28, 0.72 \rangle$. 기침은 독감에 대한 믿음을 0.10에서 <span class="hl">0.28</span>로 올립니다.

</div>

---
layout: prism
heading: 정확한 추론의 비용
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.963em;">

- 열거는 완전 결합 분포표를 만들지 않으므로 메모리는 변수 개수에 선형입니다. 그러나 <span class="hl">시간</span>은 최악의 경우 여전히 $O(2^n)$입니다. 숨은 변수의 모든 조합마다 항을 하나씩 더하기 때문입니다.

- 그 일의 상당 부분은 반복입니다. 바깥 변수의 값마다 같은 안쪽 합을 다시 계산합니다.

- <span class="hl">변수 소거</span>(variable elimination)는 반복을 없앱니다. 안쪽 합을 한 번만 계산해 표(인수)로 저장하고 다시 씁니다. 동적 계획법입니다.

- 정확한 추론의 비용은 네트워크의 <span class="hl">구조</span>에 달려 있습니다.
  - <span class="hl">폴리트리</span>(polytree)는 어느 두 노드 사이에도 방향을 무시한 경로가 많아야 하나인 네트워크입니다. 우리 네트워크는 폴리트리입니다. 정확한 추론이 네트워크 크기에 선형인 시간에 끝납니다.
  - 고리가 많은 네트워크에서는 저장하는 인수가 지수적으로 커질 수 있습니다.

- 일반적으로 베이즈 네트워크의 정확한 추론은 <span class="hl">NP-난해</span>입니다. 네트워크로 임의의 명제 논리 문제를 표현할 수 있으므로, 추론은 적어도 SAT만큼 어렵습니다.

- 크고 조밀하게 연결된 네트워크에서는 정확한 답을 포기하고 <span class="hl">표집</span>으로 확률을 추정합니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 열거"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 진단 네트워크를 사용합니다. 필요한 수:
  - $P(\textit{flu}) = 0.1$, $\;P(\textit{allergy}) = 0.2$
  - $P(\textit{cough} \mid \textit{Flu}, \textit{Allergy})$: (T, T)이면 0.9, (T, F)이면 0.65, (F, T)이면 0.6, (F, F)이면 0.1

- (a) 열거로 $\mathbf{P}(\textit{Allergy} \mid \textit{cough})$를 구하세요. 어느 숨은 변수에 대해 더해야 하고, 어느 숨은 변수가 무관한가요?

- (b) 이제 의사가 그 학생이 독감임을 알아냈습니다. $\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$를 구하세요. 합이 필요 없습니다. 왜 그런가요?

- &#40;c&#41; $P(\textit{allergy})$, $P(\textit{allergy} \mid \textit{cough})$, $P(\textit{allergy} \mid \textit{cough}, \textit{flu})$를 비교하세요. 셋째 값이 둘째 값보다 작은 이유를 한 문장으로 설명하세요.

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 열거"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.939em;">

- (a) $\textit{Flu}$에 대해 더합니다. $\textit{Fever}$와 $\textit{Absent}$는 그 합이 1이므로 무관합니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| $\textit{Allergy}$ | 사전 확률 | $\textit{Flu}$에 대한 합 | 곱 |
|---|---|---|---|
| 참 | 0.2 | $0.1 \times 0.9 + 0.9 \times 0.6 = 0.63$ | 0.126 |
| 거짓 | 0.8 | $0.1 \times 0.65 + 0.9 \times 0.1 = 0.155$ | 0.124 |

</div>

- $\mathbf{P}(\textit{Allergy} \mid \textit{cough}) = \alpha \langle 0.126, 0.124 \rangle = \langle 0.504, 0.496 \rangle$

- (b) $\textit{Flu}$가 이제 증거이므로 조상 중에 숨은 변수가 남지 않습니다.

$$\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu}) = \alpha \langle 0.2 \times 0.9,\; 0.8 \times 0.65 \rangle = \alpha \langle 0.18, 0.52 \rangle = \langle 0.257, 0.743 \rangle$$

- &#40;c&#41; $0.20 \rightarrow 0.50 \rightarrow 0.26$. 기침은 알레르기의 증거이지만, 독감이 이미 기침을 <span class="hl">설명</span>하므로 기침이 더 이상 알레르기를 그만큼 강하게 뒷받침하지 않습니다.

- 독감과 알레르기 사이에는 간선이 없고 둘은 사전에는 독립입니다. 공통 결과가 관측된 뒤에야 설명으로서 서로 경쟁합니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정확한 추론</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">표집</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">직접 표집</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">기각 표집</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가능도 가중</span></p>
  </div>

</div>

---
layout: prism
heading: 직접 표집
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- 아이디어: 확률을 더하는 대신, 네트워크에서 무작위 세계를 많이 <span class="hl">생성</span>하고 셉니다.

- <span class="hl">직접 표집</span>(direct sampling, 사전 표집): 부모가 자식보다 먼저 오는 순서로 노드를 지나갑니다. 각 변수를, 부모가 이미 가진 값에 해당하는 CPT 행에서 표집합니다. 그러면 각 세계가 정확히 그 결합 확률로 나옵니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.88em;">

| 단계 | 분포 | 무작위 선택 |
|---|---|---|
| $\textit{Flu}$ | $P(\textit{flu}) = 0.1$ | 거짓 |
| $\textit{Allergy}$ | $P(\textit{allergy}) = 0.2$ | 참 |
| $\textit{Fever}$ | $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$ | 거짓 |
| $\textit{Cough}$ | $P(\textit{cough} \mid \neg \textit{flu}, \textit{allergy}) = 0.6$ | 참 |
| $\textit{Absent}$ | $P(\textit{absent} \mid \neg \textit{fever}) = 0.05$ | 거짓 |

</div>

- 어떤 사건이 일어난 표본의 비율이 그 확률의 추정값이며, 표본의 수 $N$이 커지면 참값으로 수렴합니다 (오차는 $1 / \sqrt{N}$처럼 줄어듭니다).
  - $P(\textit{cough}) \approx$ (기침이 있는 표본의 수) / $N$. 참값은 0.25입니다.

</div>

---
layout: prism
heading: 기각 표집
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 직접 표집은 사전 확률을 추정합니다. 조건부 확률 $P(X \mid \mathbf{e})$에는 <span class="hl">증거와 맞는</span> 표본이 필요합니다.

- <span class="hl">기각 표집</span>(rejection sampling): 직접 표집으로 표본을 생성하고, 증거와 맞지 않는 표본은 모두 <span class="hl">기각</span>한 뒤, 남은 표본 중 $X$가 참인 비율로 $P(X \mid \mathbf{e})$를 추정합니다.

- 예: 표본 1,000개로 $P(\textit{flu} \mid \textit{absent})$ 추정하기.
  - $P(\textit{absent}) = 0.16$이므로 약 160개의 표본에서 $\textit{Absent} = \textit{true}$입니다. 나머지 840개는 버립니다.
  - 남은 160개 중 약 57개에 독감이 있습니다. 추정값은 $57 / 160 \approx 0.36$입니다. 참값은 0.355입니다.

- 이 추정은 참 사후 확률로 수렴하지만, 너무 많이 버린다는 것이 약점입니다. 남는 표본의 비율은 $P(\mathbf{e})$입니다.
  - 증거가 $\textit{absent} \land \textit{cough}$이면 표본의 6%만 살아남습니다.
  - 증거 변수가 많을수록 $P(\mathbf{e})$는 대개 지수적으로 작아집니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정확한 추론</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표집</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가능도 가중</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">증거로 표본에 가중치 주기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">방법의 비교</span></p>
  </div>

</div>

---
layout: prism
heading: 가능도 가중
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">가능도 가중</span>(likelihood weighting)은 증거와 맞는 표본만 생성하므로 버리는 것이 없습니다.
  - 증거 변수는 관측값으로 <span class="hl">고정</span>합니다. 나머지 변수만 평소의 순서대로 표집합니다.
  - 표본마다 <span class="hl">가중치</span>를 줍니다. 그 표본에서 부모가 주어졌을 때 증거 값들의 확률을 곱한 것입니다.

- 예: 증거 $\textit{cough}$와 $\textit{absent}$. 가중치는 $w = 1$에서 시작합니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.86em;">

| 변수 | 하는 일 | 결과 |
|---|---|---|
| $\textit{Flu}$ | $P(\textit{flu}) = 0.1$에서 표집 | 거짓 |
| $\textit{Allergy}$ | $P(\textit{allergy}) = 0.2$에서 표집 | 참 |
| $\textit{Fever}$ | $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$에서 표집 | 거짓 |
| $\textit{Cough}$ | 증거: $w \leftarrow w \times P(\textit{cough} \mid \neg \textit{flu}, \textit{allergy})$ | $w = 0.6$ |
| $\textit{Absent}$ | 증거: $w \leftarrow w \times P(\textit{absent} \mid \neg \textit{fever})$ | $w = 0.6 \times 0.05 = 0.03$ |

</div>

- 이 표본은 가중치 0.03으로 "독감 아님"이라고 말합니다. 열이 있었다면 14배 더 크게 반영되었을 것입니다.

- 추정: $P(X \mid \mathbf{e}) \approx$ ($X$가 참인 표본의 가중치 합) / (모든 표본의 가중치 합). 일치성이 있고 표본을 버리지 않지만, 많은 표본이 아주 작은 가중치를 받을 수 있습니다.

</div>

---
layout: prism
heading: "Playground: 표집"
---

<SamplingPlayground lang="ko" />

---
layout: prism
heading: "실습: 파이썬으로 하는 표집"
---

<div style="font-size: 0.859em;">

<PyRunner>

```python
import random
parents = {"Flu": [], "Allergy": [], "Fever": ["Flu"], "Cough": ["Flu", "Allergy"], "Absent": ["Fever"]}
cpt = {"Flu": {(): 0.1}, "Allergy": {(): 0.2}, "Fever": {(True,): 0.8, (False,): 0.1},
       "Cough": {(True, True): 0.9, (True, False): 0.65, (False, True): 0.6, (False, False): 0.1},
       "Absent": {(True,): 0.7, (False,): 0.05}}
order = list(parents)                                       # parents come before children
p_true = lambda var, sample: cpt[var][tuple(sample[x] for x in parents[var])]
def prior_sample(rnd):
    sample = {}
    for var in order:
        sample[var] = rnd.random() < p_true(var, sample)
    return sample
def rejection(query, evidence, n, rnd):
    kept = [s for s in (prior_sample(rnd) for _ in range(n)) if all(s[k] == v for k, v in evidence.items())]
    return sum(s[query] for s in kept) / len(kept), len(kept)
def likelihood_weighting(query, evidence, n, rnd):
    total = hit = 0.0
    for _ in range(n):
        sample, weight = {}, 1.0
        for var in order:
            if var in evidence:                             # fix the value and multiply the weight
                sample[var] = evidence[var]
                weight *= p_true(var, sample) if evidence[var] else 1 - p_true(var, sample)
            else:
                sample[var] = rnd.random() < p_true(var, sample)
        total += weight; hit += weight * sample[query]
    return hit / total
evidence = {"Cough": True, "Absent": True}
print("query P(flu | cough, absent), exact value 0.658")
for n in (100, 1000, 10000, 30000):
    r, kept = rejection("Flu", evidence, n, random.Random(1))
    lw = likelihood_weighting("Flu", evidence, n, random.Random(1))
    print(f"N = {n:6d}   rejection {r:.3f} (kept {kept:5d})   likelihood weighting {lw:.3f}")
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

- 추론은 결합 분포를 숨은 변수에 대해 더해서 $\mathbf{P}(X \mid \mathbf{e})$를 계산합니다. <span class="hl">열거</span>는 이것을 직접 하며, 최악의 경우 지수 시간이 걸립니다.

- 정확한 추론은 <span class="hl">폴리트리</span>에서는 선형이고 일반적으로는 NP-난해입니다. 변수 소거는 반복되는 일을 피합니다.

- <span class="hl">직접 표집</span>은 네트워크에서 세계를 생성합니다. <span class="hl">기각 표집</span>은 증거와 맞는 표본만 남기며, 증거가 드물면 표본의 대부분을 낭비합니다.

- <span class="hl">가능도 가중</span>은 증거를 고정하고 각 표본에 증거의 가능도로 가중치를 줍니다. 표집에 의한 추정은 모두 표본의 수가 커지면 수렴합니다.

- <span class="hl">다음 주 (W10)</span>: 시간에 따른 추론, 그리고 의사결정
  - A회차: 마르코프 모형과 은닉 마르코프 모형
  - B회차: 효용, 마르코프 결정 과정, 가치 반복
  - 읽을거리: 교과서 14.1–14.3절, 16.1–16.2절, 17.1–17.2절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
