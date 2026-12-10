---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 13 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-13/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">13주차: AI융합의 실제와 앞으로의 길</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">뇌와 컴퓨터</span></p>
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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">AI융합의 실제</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI융합의 실제</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">뇌와 컴퓨터를 잇다</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">앞으로의 길</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 프로젝트 워크숍</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스스로 점검하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">다른 팀과 바꿔 써 보기, 고칠 것 정하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">발표 뼈대 짜고 해 보기</p>
  </div>
</div>

---
layout: prism
heading: 12주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI는 <span class="hl">틀릴 수 있고 책임을 질 수 없습니다</span>. AI를 써서 내린 결정의 책임은 그 결정을 내린 사람에게 있습니다.

- <span class="hl">유창함은</span> 이해의 증거도 마음의 <span class="hl">증거도 아닙니다</span>.

- 무엇을 맡길지는 피해의 크기, 확인하기 쉬운 정도, 되돌릴 수 있는지로 정합니다.

- 1주차에 AI융합을 "AI와 분야 지식을 결합해 그 분야의 문제를 푸는 것"이라고 하고 표 하나로 넘어갔습니다. 이제 모델이 어떻게 배우고 어디서 틀리는지 압니다. <span class="hl">그 눈으로 다시 봅니다.</span>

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

- AI는 실제 현장에서 <span class="hl">어떤 과정을 거쳐</span> 쓸모 있는 것이 될까요?

- 뇌에서 출발한 AI는 다시 <span class="hl">뇌를 이해하고 돕는 데</span> 어떻게 쓰일까요?

- 앞으로 4년 동안 <span class="hl">무엇을 준비</span>해야 할까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI융합의 실제</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">과학: 50년 묵은 문제</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">의료와 산업</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">세 사례에 공통된 과정</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">뇌와 컴퓨터를 잇다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">앞으로의 길</span></p>
  </div>

</div>

---
layout: prism
heading: "과학: 50년 묵은 문제"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- <span class="hl">단백질</span>은 아미노산이 줄지어 이어진 사슬이고, 이 사슬이 특정한 3차원 모양으로 접힙니다. <span class="hl">모양이 곧 기능입니다.</span> 순서만 보고 모양을 계산하는 것은 반세기 동안 생물학의 큰 미해결 문제였습니다.

- 2020년 <span class="hl">AlphaFold</span>가 실험에 가까운 정확도에 이르렀습니다. 2억 개가 넘는 단백질의 예측 구조를 누구나 무료로 씁니다. (2024년 노벨 화학상)

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 요소 | AlphaFold의 경우 | 배운 곳 |
|---|---|---|
| **문제가 분명했다** | 입력(아미노산 순서)과 출력(3차원 구조)이 명확합니다 | 10주차: 명세 |
| **데이터가 있었다** | 수십 년 동안 실험으로 밝혀 공개해 둔 구조 약 17만 개 | 6주차: 세 가지 재료 |
| **시험이 있었다** | 아직 공개되지 않은 구조로 겨루는 대회가 2년마다 열렸습니다 | 11주차: 데이터 오염이 없음 |
| **분야 지식이 들어갔다** | 진화 과정에서 함께 변하는 아미노산은 서로 가까이 있습니다 | 1주차: 분야를 이해하는 능력 |
| **검증이 계속된다** | 예측은 가설입니다. 중요한 구조는 여전히 실험으로 확인합니다 | 2주차: 검증은 AI 바깥에서 |

</div>

- 이 성공은 AI만의 것이 아닙니다. 실험 과학자들이 <span class="hl">자료를 모두에게 공개했고</span>, 공정한 <span class="hl">시험</span>을 꾸준히 연 사람들이 있었습니다.

</div>

---
layout: prism
heading: "의료: 뇌를 읽는 AI"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 방법 | 재는 것 | 장점 | 한계 |
|---|---|---|---|
| **뇌파 (EEG)** | 머리 표면의 전기 신호 | 천분의 1초 단위로 빠르게 잽니다. 값싸고 간편합니다 | 어느 부위에서 온 신호인지 알기 어렵습니다. 잡음이 많습니다 |
| **기능적 자기공명영상 (fMRI)** | 뇌 부위별 혈류의 변화 | 어느 부위가 활동하는지 자세히 보입니다 | 몇 초 단위로 느립니다. 장비가 크고 비쌉니다 |

</div>

- 이 신호는 눈으로 읽기에는 너무 복잡하고 미묘합니다. 여기에 딥러닝을 적용해 뇌 질환의 조짐을 일찍 찾거나 진단을 돕는 연구가 있습니다. 교수자의 연구 분야입니다.

---
layout: prism
heading: PRISM 연구실의 연구 개요
---

<div style="text-align: center;">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aic/prism-research-overview.png" style="max-height: 20.5rem; margin: 0 auto; display: block;" />
  <p style="color:#9aa0a6; font-size: 0.8rem; margin: 0.3rem 0 0 0;">왼쪽부터 의생명과학 데이터, 심층 표현 학습, 응용 과제.</p>
</div>

---
layout: prism
heading: 의료에서 AI가 특히 어려운 이유
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 어려움 | 내용 | 배운 곳 |
|---|---|---|
| 데이터가 적다 | 환자 한 명의 자료를 얻는 데 큰 비용과 동의가 필요합니다 | 6주차: 데이터 |
| 사람마다 다르다 | 한 병원에서 잘 되던 모델이 다른 병원에서 안 될 수 있습니다 | 6주차: 일반화 |
| 치우침이 위험하다 | 특정 나이, 성별, 인종의 자료가 적으면 그 집단에서 오진이 늘어납니다 | 12주차: 치우침 |
| 자료를 내보낼 수 없다 | 진료 기록은 가장 민감한 개인정보입니다 | 11주차: 로컬 실행 |
| 이유를 설명해야 한다 | 의사와 환자는 "왜 그렇게 판단했는가"를 알아야 합니다 | 12주차: 설명 |
| 틀리면 피해가 크다 | 놓친 질병, 불필요한 치료 | 12주차: 맡길 것의 기준 |

</div>

- 주제는 달라도 질문은 같습니다. <span class="hl">적고, 잡음이 많고, 사람마다 다른 데이터에서 어떻게 믿을 만한 것을 배울 것인가?</span>

- 그래서 의료 AI는 <span class="hl">의사를 대신하는 것이 아니라 돕도록</span> 설계합니다. 12주차의 "초안만 받는다"나 "검토만 받는다"에 해당합니다. 환자에게 쓰기 전에 여러 병원의 자료로 <span class="hl">검증</span>하고 당국의 <span class="hl">승인</span>을 받아야 합니다.

</div>

---
layout: prism
heading: "산업: 공장의 데이터"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- 반도체 같은 제품을 만드는 공장에서는 수많은 센서가 수백 단계의 공정에서 온도, 압력, 시간을 쉬지 않고 기록합니다.
  - 최종 검사 전에 <span class="hl">불량을 예측</span>하고, 수백 단계 가운데 <span class="hl">원인을 찾고</span>, 기계가 고장 나기 전에 <span class="hl">설비의 이상을 감지</span>합니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 어려움 | 내용 |
|---|---|
| 불량은 드물다 | 정상 제품이 대부분입니다. "모두 정상"이라고만 답해도 정확도가 높게 나옵니다. 정확도라는 숫자 하나에 속기 쉽습니다 |
| 환경이 변한다 | 장비를 바꾸고 공정을 고치면 데이터의 성질이 달라집니다. 4주차의 "변하는 환경"입니다. 모델을 계속 다시 학습시켜야 합니다 |
| 현장이 받아들여야 한다 | 모델이 "이 장비가 이상하다"고 해도, 현장의 기술자가 믿고 조치하지 않으면 소용이 없습니다 |
| 데이터가 회사의 비밀이다 | 밖으로 내보낼 수 없습니다 |

</div>

- <span class="hl">무엇을 재는가</span>가 모델보다 중요한 경우가 많습니다.

</div>

---
layout: prism
heading: 세 사례에 공통된 과정
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.94em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 단계 | 하는 일 | 주로 필요한 능력 |
|:---:|---|---|
| 1 | **문제를 정한다**: 누구의, 어떤 문제인가. 풀리면 무엇이 달라지는가 | 분야 지식 |
| 2 | **데이터를 모으고 살핀다**: 무엇이 있고, 무엇이 빠져 있고, 어디가 치우쳐 있는가 | 분야 지식 + AI |
| 3 | **모델을 만든다** | AI |
| 4 | **검증한다**: 처음 보는 자료에서도, 다른 조건에서도 되는가 | AI + 분야 지식 |
| 5 | **현장에 넣는다**: 누가, 언제, 어떻게 쓰는가. 틀리면 어떻게 하는가 | 분야 지식 |
| 6 | **지켜보고 고친다**: 환경이 변하면 다시 한다 | 둘 다 |

</div>

- 모델을 만드는 것은 <span class="hl">여섯 단계 가운데 하나</span>입니다. 10주차의 소프트웨어 제작 과정과 같은 모양입니다.

- AI가 발전할수록 3단계는 쉬워집니다. <span class="hl">문제를 정하고, 검증하고, 현장에 넣는 일</span>의 비중이 커집니다.

- 여러분의 팀 프로젝트도 작은 규모로 이 과정을 거쳤습니다.

</div>

---
layout: prism
heading: "연습: 정확도 97%"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 어느 병원이 발표했습니다. <span class="hl">"우리가 만든 AI는 폐 질환을 97%의 정확도로 진단합니다."</span>

- 이 숫자를 믿고 쓰기 전에 <span class="hl">물어야 할 것 다섯 가지</span>를 적어 보세요.

- 지금까지 배운 것을 모두 떠올려 봅니다.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 정확도 97%"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">어떤 자료로 시험했습니까?</span> 학습 자료와 같은 병원의 것입니까, 다른 병원의 것입니까? (6주차: 일반화)

- <span class="hl">환자 가운데 실제로 병이 있는 사람의 비율은 얼마입니까?</span> 100명 가운데 3명만 병이 있다면 "모두 정상"이라고만 답해도 97%입니다.

- <span class="hl">집단별로는 어떻습니까?</span> 나이나 성별에 따라 정확도가 다릅니까? (12주차: 평균이 가리는 치우침)

- <span class="hl">틀린 3%는 어떤 오류입니까?</span> 있는 병을 놓친 것입니까, 없는 병을 있다고 한 것입니까? 두 실수의 피해는 다릅니다.

- <span class="hl">누가 쟀습니까?</span> 만든 쪽입니까, 독립된 기관입니까? (11주차: 순위표 읽기)

- <span class="hl">숫자 하나는 답이 아니라 질문의 시작입니다.</span>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI융합의 실제</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">뇌와 컴퓨터를 잇다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뇌의 신호를 읽는다는 것</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">해독과 뇌–컴퓨터 인터페이스</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뇌를 읽는 기술이 던지는 질문</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">앞으로의 길</span></p>
  </div>

</div>

---
layout: prism
heading: 뇌의 신호를 읽는다는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 이 과목은 뇌에서 출발했습니다. 이제 방향을 뒤집습니다. AI를 <span class="hl">뇌를 읽고 돕는 데</span> 씁니다.

- 아주 많은 뉴런이 함께 활동하면 그 전기적 흔적을 머리 밖에서도 잡을 수 있습니다. <span class="hl">뇌파</span>입니다 (사람의 뇌파는 1920년대에 처음 기록되었습니다).

- 이 신호는 <span class="hl">아주 작고 잡음에 묻혀 있습니다</span>.
  - 두개골과 피부를 지나오면서 약해지고 뭉개집니다.
  - 눈을 깜빡이거나 이를 악물기만 해도 훨씬 큰 전기 신호가 섞입니다.

- 가장 기본적인 방법은 뜻밖에 단순합니다. <span class="hl">여러 번 재서 평균을 냅니다</span>.
  - 자극에 대한 <span class="hl">반응</span>은 매번 같으므로 평균을 내도 남습니다.
  - <span class="hl">잡음</span>은 매번 다르므로 서로 지워집니다.

- $N$번을 평균하면 잡음이 $\sqrt{N}$분의 1로 줄어듭니다. 잡음을 반으로 줄이려면 네 배를 재야 합니다.

</div>

---
layout: prism
heading: "Playground: 잡음 속에서 신호 찾기"
---

<NotesPg :zoom="0.75"><AveragePlay lang="ko" /></NotesPg>

---
layout: prism
heading: "해독: 뇌 신호에서 의도를 읽기"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- 평균을 내려면 같은 일을 여러 번 해야 합니다. <span class="hl">신호 한 번</span>에서 바로 읽어 내려면 기계학습이 필요합니다.

- 뇌 신호에서 사람의 의도나 상태를 알아내는 것이 <span class="hl">해독</span>입니다. <span class="hl">지도학습</span> 문제입니다.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.8em;">

| 지도학습의 요소 | 뇌 신호 해독에서 |
|---|---|
| 입력 | 여러 전극에서 기록한 뇌 신호 |
| 정답 | 그때 그 사람이 하려던 것 (왼손을 움직이는 상상, 오른손을 움직이는 상상) |
| 학습 | 신호와 정답의 짝을 많이 보여 주고, 신호만 보고 의도를 맞히게 합니다 |
| 일반화 | 처음 보는 신호에서도 맞혀야 합니다 |

</div>

- 데이터는 적고, 신호는 사람마다 다르고, 같은 사람도 날마다 다릅니다.

- 7주차의 합성곱 신경망이 여기서도 쓰입니다. 필터가 사진에서 가장자리를 찾듯, 뇌 신호에서 특정한 무늬를 찾습니다.

</div>

---
layout: prism
heading: 뇌–컴퓨터 인터페이스
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- 뇌 신호를 읽어 기계를 움직이거나 뜻을 전하는 기술이 <span class="hl">뇌–컴퓨터 인터페이스(BCI)</span>입니다.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 방식 | 신호를 얻는 곳 | 장점 | 한계 |
|---|---|---|---|
| **비침습** | 머리 표면 (뇌파) | 수술이 필요 없습니다. 안전합니다 | 신호가 약하고 뭉개져 있습니다. 느립니다 |
| **침습** | 뇌에 직접 심은 전극 | 신호가 또렷합니다. 뉴런 하나하나의 활동까지 잡습니다 | 수술이 필요합니다. 감염 등의 위험이 있습니다 |

</div>

- <span class="hl">글자 입력</span>: 화면의 글자가 차례로 깜빡입니다. 원하는 글자가 깜빡일 때 뇌에 특정한 반응이 나타납니다. 전혀 움직이지 못하는 사람도 뇌파만으로 글을 쓸 수 있습니다.

- <span class="hl">커서와 로봇 팔</span>: 2006년 팔다리가 마비된 사람이 생각만으로 화면의 커서를 움직였습니다. 나중에는 로봇 팔을 움직여 스스로 음료를 마시는 데까지 이르렀습니다.

- <span class="hl">말하기</span>: 2023년 말을 할 수 없게 된 사람의 뇌 신호를 문장으로 해독하는 연구가 발표되었습니다. 뇌 신호가 흐릿한 곳은 9주차의 "다음에 올 말의 확률"이 채웁니다.

</div>

---
layout: prism
heading: 원이 닫힌다
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 이 과목의 이야기를 한 줄로:

- <span class="hl">뇌를 관찰했고 → 뉴런을 수학으로 옮겼고 → 그것을 쌓아 배우는 기계를 만들었고 → 그 기계가 이제 뇌의 신호를 읽어, 말을 잃은 사람에게 말을 돌려줍니다.</span>

- 뇌 연구가 AI에 생각을 주었고, AI가 다시 뇌 연구와 환자에게 도구를 줍니다.

- 서로 다른 분야가 만나 혼자서는 할 수 없던 일을 해내는 것, 이것이 1주차에 말한 <span class="hl">AI융합</span>입니다.

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 던지는 질문 | 내용 |
|---|---|
| **사생활** | 뇌 신호는 가장 내밀한 정보입니다. 누가 그것을 저장하고, 무엇에 쓸 수 있습니까? |
| **동의** | 스스로 뜻을 전하기 어려운 환자에게서 어떻게 동의를 받습니까? |
| **오류의 책임** | 해독이 틀려 로봇 팔이 잘못 움직였다면 누구의 책임입니까? |
| **공평한 접근, 치료와 강화** | 비싼 기술의 혜택을 누가 받습니까? 기능을 되찾는 것과 능력을 높이는 것 사이의 선은 어디입니까? |

</div>

</div>

---
layout: prism
heading: "연습: 빈 곳을 채우는 말"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- "말하기" 사례에서, 뇌 신호가 흐릿할 때 해독 시스템은 빈 곳을 <span class="hl">언어 모델이 예측한 그럴듯한 낱말</span>로 채웁니다.

- 이것의 <span class="hl">좋은 점 하나</span>와 <span class="hl">걱정되는 점 하나</span>를 적어 보세요.

- 2주차와 9주차에 배운 것을 떠올려 봅니다.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 빈 곳을 채우는 말"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">좋은 점</span>: 뇌 신호만으로는 여러 낱말 가운데 어느 것인지 가릴 수 없을 때, 문맥에 맞는 낱말을 고르면 정확도와 속도가 크게 오릅니다. 시끄러운 곳에서 들을 때 문맥으로 빈 곳을 채우는 것과 같습니다.

- <span class="hl">걱정되는 점</span>: 언어 모델은 <span class="hl">그럴듯한</span> 낱말을 고릅니다. 사용자가 하려던 말이 흔하지 않은 표현이었다면, 시스템이 더 흔한 표현으로 바꿔 버릴 수 있습니다. 나온 문장은 유창하지만 그 사람의 말이 아닙니다.

- 2주차의 "그럴듯함과 사실은 다르다"가 여기서는 <span class="hl">"그럴듯함과 그 사람이 하려던 말은 다르다"</span>가 됩니다.

- 그러므로 이런 시스템은 사용자에게 결과를 <span class="hl">확인하고 고칠 방법</span>을 주어야 합니다. 12주차의 "사람의 확인"에서 그 사람은 여기서 당사자 자신입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI융합의 실제</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">뇌와 컴퓨터를 잇다</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">앞으로의 길</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">지나온 길</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">앞으로 4년 동안 준비할 것</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">AI가 잘하게 될수록 중요해지는 것</span></p>
  </div>

</div>

---
layout: prism
heading: 지나온 길
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.72em;">

| 주차 | 주제 | 한 줄로 |
|:---:|---|---|
| 1 | 인공지능이란 무엇인가 | 지능은 상황을 파악하고 목표에 알맞은 행동을 고르는 능력입니다 |
| 2 | 대학에서 AI 잘 쓰기 | 그럴듯함과 사실은 다릅니다. 수행과 학습은 다릅니다 |
| 3 | 뇌와 컴퓨터 | 뉴런은 더하고, 비교하고, 내보냅니다. 능력은 연결에서 나옵니다 |
| 4 | 지능의 진화 | 세상이 변하고 복잡하기 때문에 배웁니다 |
| 5 | 뇌의 학습 | 배운다는 것은 시냅스가 변하는 것이고, 틀린 만큼 고치는 것입니다 |
| 6 | 기계의 학습 | 기계도 틀린 만큼 고치며 배웁니다. 목표는 처음 보는 것을 맞히는 것입니다 |
| 7 | 시각과 언어 | 뇌에서 얻은 생각이 기계의 설계가 되었습니다 |
| 9 | 거대 언어 모델 | 다음 토큰을 예측하는 일 하나가 대화 상대를 만들었습니다 |
| 10 | AI와 함께 만들기 | 코드는 AI가 쓸 수 있습니다. 무엇을 만들지와 맞는지 확인하는 일은 사람에게 남습니다 |
| 11 | 공개 모델과 생태계 | 가장 믿을 만한 시험은 내 일로 직접 해 보는 것입니다 |
| 12 | 한계와 책임 | AI는 틀릴 수 있고 책임질 수 없습니다 |
| 13 | AI융합의 실제 | 모델은 긴 과정의 한 단계입니다 |

</div>

---
layout: prism
heading: 과목을 세 줄로
---

<style>
.slidev-layout ul > li { margin-top: 2.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">AI는 뇌에서 배웠습니다.</span>
  - 뉴런, 학습, 계층적 처리.

- <span class="hl">AI는 예측하고 틀린 만큼 고치며 배웁니다.</span>
  - 그래서 데이터의 거울이고, 그럴듯하지만 틀릴 수 있습니다.

- <span class="hl">그래서 문제를 정의하고, 검증하고, 책임지는 것은 사람입니다.</span>

---
layout: prism
heading: AI융합학과를 나온 사람이 하는 일
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 갈래 | 하는 일 | 특히 필요한 것 |
|---|---|---|
| **AI 연구** | 새로운 모델과 학습 방법을 만듭니다 | 수학, 실험 설계, 논문 읽기와 쓰기. 대개 대학원 |
| **AI 개발** | 모델을 제품과 서비스로 만듭니다 | 프로그래밍, 시스템, 협업 |
| **데이터 분석** | 데이터에서 의미를 찾아 결정을 돕습니다 | 통계, 분야 이해, 전달력 |
| **분야 속의 AI 전문가** | 의료, 제조, 금융, 콘텐츠 등 한 분야에서 AI를 적용합니다 | 그 분야의 지식과 언어 |
| **기획과 정책** | 무엇을 만들지, 어떻게 쓰게 할지를 정합니다 | 문제 정의, 사회와 제도에 대한 이해 |

</div>

- 갈래가 뚜렷이 나뉘지는 않으며, 일하면서 옮겨 다니는 사람이 많습니다.

- 어느 갈래든 1주차의 세 능력을 씁니다. <span class="hl">AI를 다루는 능력, 분야를 이해하는 능력, 문제를 정의하고 검증하는 능력</span>.

<div class="sub-item">

졸업 후 진로에 관한 정보는 학교와 학과 홈페이지의 공지, 일자리플러스센터 등을 참고합니다.

</div>

</div>

---
layout: prism
heading: 앞으로 4년 동안 준비할 것
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- <span class="hl">수학</span>: 선형대수, 미적분, 확률과 통계. 이 과목에서 "이런 것이 있다"로 넘어간 것을 2학기 인공지능수학에서 직접 계산합니다.

- <span class="hl">프로그래밍</span>: AI가 코드를 쓰는 시대에도 코드를 읽고 쓸 줄 아는 사람이 AI를 훨씬 잘 씁니다. 프로그래밍 과목의 과제는 직접 합니다.

- <span class="hl">영어</span>: 이 분야의 새 지식은 거의 모두 영어로 먼저 나옵니다. 제대로 도움을 받으려면 스스로 읽고 쓸 수 있어야 합니다.

- <span class="hl">한 분야</span>: "AI + X"의 X를 찾습니다. 이번 학기 팀 프로젝트에서 고른 문제가 출발점일 수 있습니다.

- <span class="hl">검증하는 습관</span>: 모든 실습에 "AI가 틀린 곳 하나 찾기"가 있었습니다. 도구는 바뀝니다. <span class="hl">확인하는 습관은 남습니다.</span>

<div class="sub-item">

연구에 참여하기: 학부생도 연구실의 과제를 돕거나 작은 주제를 맡을 수 있습니다. 관심 있는 주제가 있으면 연구실 홈페이지를 본 뒤 교수님께 이메일로 문의합니다.

</div>

</div>

---
layout: prism
heading: "학과 연구실 소개: PRISM Lab"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 항목 | 내용 |
|---|---|
| 소개 | 의생명과학 데이터를 잘 분석하기 위한 **심층 표현 학습** 알고리즘을 만듭니다 |
| 데이터 | 뇌파 같은 생체 신호, 뇌 영상(MRI · fMRI), 유전 정보, 의료 기록 |
| 연구 주제 | 데이터의 성질에 맞춘 신경망 구조 / 베이즈 통계, 위상수학, 물리학에 바탕을 둔 학습 알고리즘 / 뇌 질환 진단, 수면, 뇌–컴퓨터 인터페이스 등 의생명 AI |
| 과목과의 연결 | 6주차의 일반화, 이번 주 1절과 2절 |
| 학부 연구생 | 작은 주제를 맡아 실험하고, 결과를 학회나 논문으로 발표합니다. 학부 연구생이 국내외 학회에서 발표한 사례가 있습니다 |
| 준비 | Python과 PyTorch |
| 연락처 | wjko@sungshin.ac.kr, 수정관 A-704, sswu-prism-lab.github.io |

</div>

- Pattern Recognition and Intelligent System Modeling Lab · 고원준 교수

---
layout: prism
heading: AI가 잘하게 될수록 중요해지는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 남는 것 | 왜 남는가 | 배운 곳 |
|---|---|---|
| **무엇을 풀지 정하는 일** | AI는 주어진 목표를 향해 갑니다. 목표는 사람이 줍니다 | 10주차: 요구사항, 12주차: 목표의 어긋남 |
| **맞는지 확인하는 일** | 유창함은 옳음의 증거가 아닙니다 | 2주차, 9주차, 11주차 |
| **분야를 아는 일** | 무엇이 중요한 문제인지, 무엇이 말이 되는 답인지는 그 분야를 아는 사람만 압니다 | 1주차, 13주차 |
| **책임지는 일** | AI는 책임질 수 없습니다 | 12주차 |
| **스스로 할 줄 아는 일** | 확인하려면 그 일을 알아야 합니다 | 2주차: 수행과 학습, 12주차: 확인할 능력 |

</div>

- AI에게 답을 받기는 쉽습니다. 그러나 <span class="hl">스스로 할 줄 알아야</span> 그 답이 맞는지 가릴 수 있고, 무엇을 시킬지도 압니다.

- 그러므로 대학에서 배우는 것은 AI 시대에 덜 중요해지지 않습니다. <span class="hl">더 중요해집니다</span>.

</div>

---
layout: prism
heading: "연습: 돌아보기와 내다보기"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 1주차 실습의 사전 설문에 "이 과목에서 가장 기대하는 것"과 "가장 걱정되는 것"을 적었습니다. 그 답을 떠올리며 적어 보세요.

- (1) 학기 초와 비교해 AI에 대한 생각이 <span class="hl">달라진 점</span> 하나

- (2) 이 과목에서 배운 것 가운데 <span class="hl">다음 학기에 바로 쓸 것</span> 하나

- (3) 앞으로 4년 동안 찾고 싶은 <span class="hl">나의 X</span> (AI와 함께 다루고 싶은 분야)

<div class="sub-item">

5분 동안 해 보세요. 정해진 답은 없고, 자신의 답이 정답입니다. 짝과 나누고, (3)의 답은 잊지 않도록 어딘가에 적어 둡니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">AlphaFold</span>: 분명한 문제, 공개된 데이터, 공정한 시험, 분야 지식이 만났습니다. <span class="hl">의료 AI</span>는 의사를 돕도록 설계합니다. <span class="hl">산업 AI</span>에서는 무엇을 재는가가 중요합니다.

- 어느 분야든 과정은 <span class="hl">문제 정의 → 데이터 → 모델 → 검증 → 현장 → 지켜보기</span>입니다. 모델은 그 한 단계입니다. 숫자 하나는 질문의 시작입니다.

- 뇌 신호는 작고 잡음에 묻혀 있습니다. <span class="hl">해독</span>은 지도학습입니다. <span class="hl">뇌–컴퓨터 인터페이스</span>는 뇌 신호로 기계를 움직이거나 뜻을 전합니다.

- 뇌에서 배운 AI가 다시 뇌를 돕습니다. 이것이 <span class="hl">AI융합</span>입니다.

- <span class="hl">수학, 프로그래밍, 영어, 한 분야, 검증하는 습관</span>을 준비합니다. AI가 잘하게 될수록 무엇을 풀지 정하고, 확인하고, 책임지는 일이 중요해집니다.

</div>

---
layout: prism
heading: 발표 안내
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 팀 프로젝트 발표는 <span class="hl">14주차와 15주차</span>에 합니다.

- 발표 순서는 <span class="hl">무작위</span>로 정합니다.

- 발표 시간은 팀마다 <span class="hl">10분</span>입니다.

- 제출할 자료는 <span class="hl">발표 슬라이드</span>입니다. 자기 팀의 <span class="hl">발표 시간 전까지</span> 제출합니다.

- 평가는 <span class="hl">교수자가</span> 합니다.

- 일찍 발표한 팀에게는 가산점이 있습니다.

- 발표의 구성은 목요일 워크숍에서 다룹니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">13주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 프로젝트 워크숍</p>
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

- 프로젝트가 <span class="hl">기획서의 완료 기준</span>을 채웠는지 점검합니다.

- <span class="hl">다른 팀에게 써 보게 해서</span> 우리 눈에 보이지 않던 문제를 찾습니다.

- <span class="hl">발표의 뼈대</span>를 짜고 한 번 해 봅니다.

- 프로젝트 팀별로 진행합니다. 동작하는 버전, 기획서, 과정 기록과 검증 기록, 11주차와 12주차의 표를 가져옵니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 워크숍 안내 |
| 10분 | 1. 스스로 점검하기 |
| 20분 | 2. 다른 팀과 바꿔 써 보기 |
| 15분 | 3. 고칠 것 정하고 고치기 |
| 20분 | 4. 발표 뼈대 짜고 해 보기 |
| 5분 | 남은 일 나누기 |

</div>
</div>

---
layout: prism
heading: "활동 1: 스스로 점검하기 (10분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- 기획서를 펴 놓고 항목마다 <span class="hl">됨 / 일부 / 안 됨</span>을 표시하고, 근거나 남은 일을 적습니다. <span class="hl">솔직하게</span> 씁니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.78em;">

| 점검 항목 |
|---|
| 완료 기준대로 처음부터 끝까지 동작한다 |
| 핵심 기능이 모두 들어 있다 |
| 기획서의 검증 방법을 실제로 수행했다 |
| 검증에서 찾은 오류와 고친 내용이 기록되어 있다 |
| 무료 범위 안에서 다시 만들 수 있고, 실제 개인정보를 다루지 않는다 |
| 어떤 도구를 무엇에 썼는지 적혀 있다 |
| 쓴 모델과 자료의 이용 조건을 확인했다 |
| 팀원 누구나 전체를 설명할 수 있다 |

</div>

- "일부"나 "안 됨"은 발표 전에 <span class="hl">고칠 것</span>과 <span class="hl">한계로 밝힐 것</span>으로 나눕니다. 모두 고치려 하지 않습니다.

</div>

---
layout: prism
heading: "활동 2: 다른 팀과 바꿔 써 보기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 옆 팀과 짝을 짓습니다. 한 팀이 먼저 <span class="hl">사용자</span>, 다른 팀이 <span class="hl">관찰자</span>가 됩니다. 9분 뒤에 바꿉니다.

- <span class="hl">사용자 팀</span>은 아무 설명도 듣지 않고 결과물을 써 봅니다. 떠오르는 생각을 <span class="hl">소리 내어 말하며</span> 씁니다. ("이 버튼을 누르면 어떻게 되지?")

- <span class="hl">관찰자 팀</span>(만든 팀)은 <span class="hl">돕지 않습니다</span>. 다음만 적습니다.
  - 사용자가 <span class="hl">막힌</span> 곳, <span class="hl">예상과 다르게</span> 쓴 곳
  - <span class="hl">오류</span>가 난 곳 (한 일, 기대한 것, 실제로 일어난 일)
  - AI가 낸 내용 가운데 <span class="hl">틀린</span> 것, 사용자가 <span class="hl">좋다</span>고 한 것

- 마지막 2분 동안 사용자 팀이 <span class="hl">가장 큰 문제 하나</span>와 <span class="hl">가장 좋은 점 하나</span>를 말해 줍니다.

<div class="sub-item">

왜 돕지 않습니까? 발표가 끝나면 이것을 쓰는 사람 곁에 우리는 없습니다. 사용자가 막히는 곳이 바로 고쳐야 할 곳입니다.

</div>

</div>

---
layout: prism
heading: "활동 3: 고칠 것 정하고 고치기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 활동 1과 2에서 찾은 문제를 모두 적고, 하나하나를 두 가지 가운데 하나로 나눕니다.

<div style="margin: 0.5rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 구분 | 기준 | 하는 일 |
|---|---|---|
| **고친다** | 발표 전에 고칠 수 있고, 고치지 않으면 핵심 기능이 쓸모없습니다 | 지금 고치기 시작합니다 |
| **한계로 밝힌다** | 고치기에 시간이 부족하거나, 범위 밖입니다 | 발표의 "한계" 부분에 적습니다 |

</div>

- <span class="hl">고칠 것은 많아야 두 가지</span>로 정합니다. 발표 직전에 많이 고치면 되던 것이 망가집니다.

- 고치기 전에 <span class="hl">지금 버전을 저장</span>합니다. 고친 뒤에는 완료 기준을 처음부터 다시 해 봅니다.

---
layout: prism
heading: "활동 4: 발표 뼈대 짜고 해 보기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- 발표는 결과물을 자랑하는 자리가 아니라 <span class="hl">문제를 어떻게 풀었고 무엇을 확인했는지</span> 전하는 자리입니다.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 순서 | 내용 | 답해야 할 질문 | 비중 |
|:---:|---|---|:---:|
| 1 | 문제 | 누구의, 언제 생기는, 어떤 문제인가 | 15% |
| 2 | 해결 방법과 시연 | 무엇을 만들었는가. 실제로 동작하는 모습 | 30% |
| 3 | AI의 역할 | 결과물 안에서, 그리고 만드는 과정에서 AI가 한 일과 **우리가 한 일** | 15% |
| 4 | 검증 | 맞는지 어떻게 확인했는가. **찾은 오류**와 고친 과정 | 20% |
| 5 | 한계 | 무엇이 안 되는가. 어디서 틀릴 수 있는가. 누가 곤란해지는가 | 15% |
| 6 | 배운 것 | 다시 한다면 무엇을 다르게 하겠는가 | 5% |

</div>

- 칸마다 <span class="hl">한 문장</span>씩 씁니다(8분). 팀 안에서 <span class="hl">한 번 발표</span>하고 시간을 잽니다(6분). 듣는 사람이 질문을 하나씩 합니다(4분). 누가 어느 부분을 발표할지 나눕니다(2분).

<div class="sub-item">

시연이 실패할 때를 대비해 동작하는 모습을 미리 화면 녹화해 둡니다. 흔한 실수: 문제를 말하지 않고 결과부터 보여 주기, 한계를 숨기기, 'AI가 다 했다'고 말하기.

</div>

</div>

---
layout: prism
heading: 제출물과 발표 날까지 남은 일
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 프로젝트 팀마다 하나씩 냅니다.
  - <span class="hl">자기 점검표</span> (활동 1)
  - <span class="hl">사용자 관찰 기록</span> (활동 2)
  - <span class="hl">고칠 것과 한계로 밝힐 것의 목록</span> (활동 3)
  - <span class="hl">발표 뼈대</span>, 여섯 문장 (활동 4)

- 발표 날까지 남은 일:
  - 고치기로 한 것을 고치고, 완료 기준을 다시 해 봅니다.
  - 시연을 화면 녹화해 둡니다.
  - 발표 전체를 적어도 한 번 해 봅니다. 시간을 잽니다.
  - 과정 기록과 AI 사용 명세를 마무리합니다.

---
layout: prism
heading: 정리와 앞으로의 일정
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주: 어느 분야든 모델은 <span class="hl">긴 과정의 한 단계</span>입니다. 뇌에서 배운 AI가 이제 뇌를 돕습니다. AI가 잘하게 될수록 중요해지는 것은 <span class="hl">무엇을 풀지 정하고, 확인하고, 책임지는 일</span>입니다.

- 워크숍에서는 프로젝트를 점검하고, 다른 팀에게 써 보게 하고, 고칠 것을 정하고, 발표 뼈대를 짰습니다.

- <span class="hl">14주차와 15주차</span>: 팀 프로젝트 발표
  - 순서는 무작위, 팀마다 10분, 슬라이드로 발표
  - 슬라이드는 자기 팀의 발표 시간 전까지 제출

- 이번이 마지막 강의였습니다. <span class="hl">도구는 바뀝니다. 확인하는 습관은 남습니다.</span>

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
