---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 1 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-1/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">1주차: 서론과 지능형 에이전트</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">서론과 지능형 에이전트</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">인공지능이란 무엇인가?</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기반 학문과 튜링 기계</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">인공지능의 역사</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">현재 수준, 위험과 이점</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">에이전트와 환경</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">합리성</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">과업 환경</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">에이전트의 구조</p>
  </div>
</div>

---
layout: prism
heading: 교수자
---

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig_01_01.JPG" style="height: 11rem; border-radius: 4px;" />
</div>

- 교육
  - 공학박사, 뇌공학 (2017년 9월 ~ 2022년 8월)
    - 학위논문: Deep Representation Learning in Biomedicine
  - 이학사, 물리학 (2013년 3월 ~ 2017년 2월)

- 경력
  - 데이터 과학자 (2022년 8월 ~ 2023년 8월)
    - SK하이닉스 Data Intelligence, 연구개발/제조기술 데이터분석 책임연구원
  - 조교수 (2023년 9월 ~ 현재)
    - 성신여자대학교 인공지능융합학부
    - 수정관 A-704; [e-mail](mailto:wjko@sungshin.ac.kr){style="color:#c2410c;"} | [Website](https://sswu-prism-lab.github.io/){style="color:#5c60a8; text-decoration: underline;"}

- 연구 분야
  - 위상적 딥러닝; 베이지안 딥러닝
  - 의생명 관련 분야 논문 28편 (주저자 16편)
    - [Google Scholar](https://scholar.google.com/citations?user=mzssJTUAAAAJ&hl=ko&oi=ao){style="color:#4285F4;"} | [ORCiD](https://orcid.org/0000-0001-7496-9007){style="color:#A6CE39;"}
  - 과학기술정보통신부 한국연구재단 우수신진연구 과제 (3년간 약 40만 달러)

---
layout: prism
heading: 연구해 온 것 - 뇌신호 표현
---

<div class="absolute top-0 left-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig0.png" style="height: 23rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig1.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig2.png" style="height: 8rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: 연구해 온 것 - 뇌영상 분석
---

<div class="absolute top-0 left-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig3.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig5.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-15">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig9.png" style="height: 11.5rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-15">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig4.png" style="height: 11.5rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: 연구해 온 것 - 의생명 데이터 마이닝
---

<div class="absolute top-0 left-10">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig6.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute top-0 right-10">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig7.png" style="height: 10rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig8.png" style="height: 12rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 left-53">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig10.png" style="height: 12rem; border-radius: 4px;" />
</div>

<div class="absolute bottom-0 right-0">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig12.png" style="height: 12rem; border-radius: 4px;" />
</div>

---
layout: prism
heading: 과목 소개
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 과목명: 인공지능

- 이 과목을 마치면 탐색, 논리, 확률적 추론, 의사결정, 학습이라는 인공지능의 주요 아이디어가 서로 어떻게 연결되는지 이해할 수 있습니다.

- 성적 평가 기준:
  - 지필고사 2회 (중간고사 40%, 기말고사 60%)
  - 과제 없음
  - 출석 (0%, 단 4회 이상 결석하면 자동으로 F가 부여됨에 유의)

- 교과서: Russell, Stuart and Norvig, Peter. _Artificial Intelligence: A Modern Approach_, 4th Edition. Pearson Education, 2022.
  - 번역서: 스튜어트 러셀, 피터 노빅. _인공지능: 현대적 접근방식_, 제4판.

- 수업은 영어로 진행합니다. 모든 슬라이드에는 한국어판이 있습니다 (오른쪽 위의 언어 버튼 사용).

---
layout: prism
heading: "과목 일정: 주 2회 수업"
---

<div class="absolute left-10 right-10" style="top: 0; bottom: 0rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: start;">
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W01</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 서론, 역사, 튜링 기계</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 지능형 에이전트와 환경</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W02</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 문제 정식화, 비정보 탐색</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 정보 탐색: A*, 휴리스틱</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W03</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 국소 탐색: 언덕 오르기, 모의 담금질, 유전 알고리즘</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 게임: 미니맥스, 알파–베타 가지치기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W04</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 몬테카를로 트리 탐색, 확률 게임</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; CSP: 정의, 제약 전파</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W05</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; CSP: 백트래킹 탐색과 휴리스틱</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 논리 에이전트, 명제 논리</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W06</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 명제 추론: 분해, 전방·후방 연쇄</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 1차 논리</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W07</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 지식 표현, 고전적 계획</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 불확실성: 베이즈 규칙, 나이브 베이즈</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W08</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 중간고사</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 시험 해설 및 피드백</span></span></div>
  </div>
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W09</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 베이즈 네트워크: 의미와 구성</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 추론: 열거, 표집</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W10</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 마르코프 모형, 은닉 마르코프 모형</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 효용, MDP, 가치 반복</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W11</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 학습의 형태, 결정 트리</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 모델 선택, 선형 모델</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W12</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; k-NN, SVM, 앙상블 학습</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 신경망, 역전파</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W13</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; CNN, RNN, 일반화</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 강화학습: TD 학습, Q-학습</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W14</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 자연어 처리와 대규모 언어 모델</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 컴퓨터 비전, AI 윤리와 안전</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W15</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 기말고사</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 시험 해설 및 피드백</span></span></div>
    <p style="margin: 1.2rem 0 0 0; font-size: 0.85rem; color:#9aa0a6;">매주 90분 수업 2회(A회차, B회차)로 진행합니다.</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">인공지능이란 무엇인가?</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">인공지능의 네 가지 접근</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">합리적 에이전트</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기반 학문과 튜링 기계</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능의 역사</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">현재 수준, 위험과 이점</span></p>
  </div>

</div>

---
layout: prism
heading: 인공지능이란 무엇인가? (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 인간과 다른 동물은 학습하고, 지각하고, 추론할 수 있습니다. 이 능력을 <span class="hl">지능</span>이라고 합니다.

- <span class="hl">인공지능</span>(AI)은 이 능력을 보이는 기계를 만드는 방법을 연구합니다.

- 연구자들의 목표는 하나로 합의되어 있지 않습니다. 두 가지 질문이 접근 방식을 나눕니다.
  - 목표가 <span class="hl">인간의 수행 능력</span>인가, <span class="hl">합리성</span>이라는 이상적인 기준인가?
  - 내부의 <span class="hl">사고 과정</span>이 중요한가, 외부로 드러나는 <span class="hl">행동</span>만 중요한가?

<div style="margin: 1.2rem auto 0 auto; width: 70%; font-size: 0.9em;">

| | 인간처럼 | 합리적으로 |
|---|---|---|
| **생각** | 인간처럼 생각하기 | 합리적으로 생각하기 |
| **행동** | 인간처럼 행동하기 | 합리적으로 행동하기 |

</div>

---
layout: prism
heading: 인공지능이란 무엇인가? (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">인간처럼 행동하기</span>: 튜링 테스트
  - 글로 질문하는 사람이 답변이 사람에게서 왔는지 기계에게서 왔는지 구별하지 못하면 그 기계는 테스트를 통과합니다.

- <span class="hl">인간처럼 생각하기</span>: 인지 모형화
  - 추론 단계가 인간과 일치하는 프로그램을 만들고, 심리학 실험과 뇌영상 결과에 비추어 검증합니다.

- <span class="hl">합리적으로 생각하기</span>: 사고의 법칙
  - 지식을 형식 논리로 적고 올바른 결론을 유도합니다. 확률은 이를 불확실한 지식으로 확장합니다.

- <span class="hl">합리적으로 행동하기</span>: 합리적 에이전트
  - 에이전트는 기대되는 결과가 가장 좋도록 행동합니다. 올바른 추론은 유용한 도구이지만 유일한 도구는 아닙니다.

---
layout: prism
heading: 인공지능이란 무엇인가? (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이 과목은 교과서와 마찬가지로 <span class="hl">합리적 에이전트</span> 접근을 따릅니다.
  - 좋은 행동이 항상 논리적 추론에서 나오는 것은 아니므로 사고의 법칙보다 일반적입니다.
  - 수학적으로 정의할 수 있어서, 에이전트를 설계하고 그것이 합리성을 달성함을 증명할 수 있습니다.

- <span class="hl">표준 모형</span>: 기계에 목적을 주면 기계가 그 목적을 달성하는 행동을 찾습니다.

- 복잡한 환경에서는 계산이 너무 오래 걸려서 완벽한 합리성을 달성할 수 없습니다. 실제 에이전트는 <span class="hl">제한된 합리성</span>을 가집니다.

- 표준 모형은 목적이 완전하고 올바르게 주어졌다고 가정합니다. 실제 문제에서는 이것이 어렵고, 여기서 <span class="hl">가치 정렬 문제</span>가 나옵니다. 기계에 넣는 목적이 우리가 실제로 원하는 것과 일치해야 합니다.

---
layout: prism
heading: "연습: 네 가지 접근"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 각 시스템이 네 가지 접근 중 어디에 속하는지 정하세요.

- (a) 기대 결과가 가장 좋은 수를 탐색하는 체스 엔진

- (b) 글로 하는 대화에서 사람과 구별할 수 없도록 만든 챗봇

- &#40;c&#41; 기억 실험에서 사람의 반응 시간과 오류를 재현하는 프로그램

- (d) 공리로부터 논리적 추론 규칙으로 결론을 유도하는 정리 증명기

- (e) 기대 이동 시간과 위험이 가장 낮은 경로를 선택하는 자율주행차

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 네 가지 접근"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) <span class="hl">합리적으로 행동하기</span>. 선택한 수의 품질만 중요하고, 사람이 같은 방식으로 생각하는지는 중요하지 않습니다.

- (b) <span class="hl">인간처럼 행동하기</span>. 목표는 사람처럼 보이는 행동이고, 이것이 튜링 테스트입니다.

- &#40;c&#41; <span class="hl">인간처럼 생각하기</span>. 오류까지 포함해서 내부 과정이 사람의 데이터와 얼마나 일치하는지로 평가합니다.

- (d) <span class="hl">합리적으로 생각하기</span>. 사고의 법칙을 따르며, 환경 안에서 행동하지는 않습니다.

- (e) <span class="hl">합리적으로 행동하기</span>. 불확실성 아래에서 기대 결과가 가장 좋은 행동을 선택합니다.

<div class="sub-item">

한 시스템이 두 칸에 걸칠 수도 있습니다. 사람 선수를 모방하도록 학습한 체스 엔진은 인간처럼 행동하기에 더 가깝습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능이란 무엇인가?</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기반 학문과 튜링 기계</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">인공지능의 기반 학문</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">튜링 기계와 멈춤 문제</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능의 역사</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">현재 수준, 위험과 이점</span></p>
  </div>

</div>

---
layout: prism
heading: 인공지능의 기반 학문 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 인공지능은 다른 분야들이 먼저 던진 질문 위에 세워졌습니다.

- <span class="hl">철학</span>
  - 형식적인 규칙으로 타당한 결론을 이끌어낼 수 있는가? 지식은 어떻게 행동으로 이어지는가?

- <span class="hl">수학</span>
  - 무엇을 계산할 수 있는가? 불확실한 정보로 어떻게 추론하는가?
  - 논리, 확률, 계산 이론이 인공지능의 형식 언어를 제공합니다.

- <span class="hl">경제학</span>
  - 다른 이들도 결정을 내리고 보상이 나중에 올 때, 선호하는 결과를 얻으려면 어떻게 결정해야 하는가?
  - 효용 이론, 게임 이론, 마르코프 결정 과정

- <span class="hl">신경과학</span>
  - 뇌는 정보를 어떻게 처리하는가? 뉴런은 인공 신경망에 영감을 주었습니다.

---
layout: prism
heading: 인공지능의 기반 학문 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">심리학</span>
  - 인간과 동물은 어떻게 생각하고 행동하는가? 인지심리학은 뇌를 정보 처리 장치로 봅니다.

- <span class="hl">컴퓨터 공학</span>
  - 효율적인 컴퓨터를 어떻게 만들 수 있는가? 인공지능에는 빠른 하드웨어와 좋은 소프트웨어 도구가 모두 필요합니다.

- <span class="hl">제어 이론과 사이버네틱스</span>
  - 인공물이 어떻게 스스로의 제어 아래 동작할 수 있는가? 제어기는 현재 상태와 목표 상태 사이의 오차를 최소화합니다.

- <span class="hl">언어학</span>
  - 언어는 사고와 어떤 관계인가? 여기서 전산언어학과 자연어 처리가 나왔습니다.

- 이 과목에서는 <span class="hl">수학</span>과 <span class="hl">컴퓨터 과학</span>에서 온 부분에 집중합니다.

---
layout: prism
heading: 튜링 기계 (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 기계가 생각할 수 있는지 묻기 전에, 기계가 무엇을 <span class="hl">계산</span>할 수 있는지 물어야 합니다.

- 1928년 다비트 힐베르트는 결정 문제(<span class="hl">Entscheidungsproblem</span>)를 제기했습니다. 주어진 수학 명제가 증명 가능한지를 판정하는 기계적 절차가 있는가?

- 이에 답하기 위해 앨런 튜링은 1936년에 "기계적 절차"가 무엇인지를 정의했습니다. 그의 추상 기계는 네 부분으로 이루어집니다.
  - 칸마다 기호 하나를 담고 필요한 만큼 길어지는 <span class="hl">테이프</span>
  - 한 번에 한 칸을 읽고 쓰는 <span class="hl">헤드</span>
  - 유한한 <span class="hl">상태</span> 집합. 그중 하나가 현재 상태
  - <span class="hl">전이표</span>: (상태, 읽은 기호) → (쓸 기호, 왼쪽 또는 오른쪽 이동, 다음 상태)

- 기계는 한 단계를 반복합니다. 읽고, 표를 찾고, 쓰고, 이동하고, 상태를 바꿉니다. 정지 상태에 도달하면 멈춥니다.

---
layout: prism
heading: 튜링 기계 (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 예: 이진수에 1을 더하는 기계. 헤드는 가장 왼쪽 자리에서 시작합니다. 빈칸 기호는 _로 씁니다.

<div style="margin: 0.6rem auto 0 auto; width: 78%; font-size: 0.82em;">

| 상태 | 읽기 | 쓰기 | 이동 | 다음 상태 |
|---|---|---|---|---|
| right | 0 또는 1 | 그대로 | R | right |
| right | _ | _ | L | carry |
| carry | 1 | 0 | L | carry |
| carry | 0 또는 _ | 1 | L | halt |

</div>

- <span class="hl">right</span> 상태에서 헤드는 수의 끝까지 이동합니다. <span class="hl">carry</span> 상태에서는 끝에 연속한 1을 0으로, 처음 만나는 0을 1로 바꿉니다.

- 입력 1011의 추적: 테이프가 1010, 1000, 1100으로 바뀌고 기계가 멈춥니다. 1011 + 1 = 1100.

---
layout: prism
heading: "실습: 파이썬으로 만든 튜링 기계"
---

<PyRunner>

```python
def run(tape, rules, state="right", blank="_", max_steps=200):
    tape = dict(enumerate(tape)); head = 0; steps = 0
    while state != "halt" and steps < max_steps:
        write, move, state = rules[(state, tape.get(head, blank))]
        tape[head] = write
        head += 1 if move == "R" else -1
        steps += 1
    cells = "".join(tape[i] for i in sorted(tape))
    return cells.strip(blank), steps

rules = {                                   # (state, read): (write, move, next)
    ("right", "0"): ("0", "R", "right"), ("right", "1"): ("1", "R", "right"),
    ("right", "_"): ("_", "L", "carry"), ("carry", "1"): ("0", "L", "carry"),
    ("carry", "0"): ("1", "L", "halt"),  ("carry", "_"): ("1", "L", "halt"),
}
for x in ["0", "1", "1011", "111"]:
    out, steps = run(x, rules)
    print(f"{x:>4} + 1 = {out:>4}   ({steps} steps)")
```

</PyRunner>

---
layout: prism
heading: 튜링 기계 (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 전이표는 유한하므로 기호열로 적어서 테이프에 올릴 수 있습니다.

- <span class="hl">보편만능 튜링 기계</span>는 임의의 기계 M의 기술과 입력 x를 테이프에서 읽은 뒤, x에 대한 M의 동작을 흉내 냅니다.
  - 고정된 기계 하나가 다른 모든 기계의 일을 할 수 있습니다.
  - 프로그램이 데이터가 되었습니다. 이것이 프로그램 내장식 컴퓨터의 아이디어입니다.

- <span class="hl">처치–튜링 논제</span>: 실효적인 절차로 계산할 수 있는 함수는 모두 튜링 기계로 계산할 수 있다.
  - "실효적인 절차"가 비형식적 개념이기 때문에 이것은 정리가 아니라 논제입니다.
  - 지금까지 제안된 일반적인 계산 모형은 모두 서로 동등한 것으로 밝혀졌습니다.

- 인공지능의 입장에서 이는, 지능이 일종의 계산이라면 원리적으로 컴퓨터만으로 지능을 구현할 수 있음을 뜻합니다.

---
layout: prism
heading: 튜링 기계 (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">멈춤 문제</span>: 프로그램 P와 입력 x가 주어졌을 때, P가 x에 대해 결국 멈추는지 판정하라.

- 튜링은 모든 P와 x에 대해 이 문제를 푸는 프로그램이 없음을 증명했습니다. 귀류법에 의한 증명의 개요:
  - 항상 "멈춘다" 또는 "돈다"를 올바르게 답하는 프로그램 H(P, x)가 있다고 가정합니다.
  - 프로그램 D(P)를 만듭니다. H(P, P)가 "멈춘다"고 답하면 무한히 돌고, 그렇지 않으면 멈춥니다.
  - D를 자기 자신에 대해 실행합니다. D(D)가 멈춘다면 H가 "돈다"고 답한 것이므로 D(D)는 멈추지 않습니다. D(D)가 돈다면 H가 "멈춘다"고 답한 것이므로 D(D)는 멈춥니다.
  - 두 경우 모두 모순이므로 H는 존재할 수 없습니다.

- 이것은 힐베르트의 질문에 대한 답이기도 합니다. 모든 수학 명제를 판정하는 기계적 절차는 없습니다.

- 인공지능을 위한 두 가지 교훈
  - 어떤 문제는 <span class="hl">결정 불가능</span>합니다. 컴퓨터가 아무리 빨라도 그 문제를 푸는 알고리즘은 없습니다.
  - 실제로는 <span class="hl">다루기 쉬움</span>(tractability)이 더 중요합니다. 결정 가능한 문제 중에도 입력 크기에 대해 지수적으로 늘어나는 시간이 필요한 것이 많습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능이란 무엇인가?</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기반 학문과 튜링 기계</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">인공지능의 역사</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">인공지능의 탄생에서 딥러닝까지</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">현재 수준, 위험과 이점</span></p>
  </div>

</div>

---
layout: prism
heading: 인공지능의 역사 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">시작 (1943–1956)</span>
  - 1943년: 매컬러와 피츠가 인공 뉴런 모형을 제안하고, 그 네트워크가 논리 함수를 계산할 수 있음을 보였습니다.
  - 1950년: 튜링의 논문 "Computing Machinery and Intelligence"가 튜링 테스트와 기계 학습의 아이디어를 소개했습니다.
  - 1956년: 존 매카시 등이 조직한 다트머스 여름 워크숍에서 이 분야의 이름이 정해졌습니다.

- <span class="hl">초기의 열광 (1952–1969)</span>
  - 뉴웰과 사이먼이 Logic Theorist와 General Problem Solver를 만들었습니다.
  - 매카시가 1958년에 Lisp 언어를 정의했습니다.
  - 로젠블랫이 퍼셉트론을 연구하고, 해가 존재하면 그 학습 규칙이 수렴함을 증명했습니다.
  - 프로그램이 퍼즐을 풀고, 정리를 증명하고, 체커를 두었습니다. 연구자들은 10~20년 안에 인간 수준의 기계가 나올 것이라고 예측했습니다.

---
layout: prism
heading: 인공지능의 역사 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">현실의 벽 (1966–1973)</span>
  - 초기 프로그램은 작은 예제에서는 동작했지만 규모가 커지면 동작하지 않았습니다. 탐색할 경우의 수가 지수적으로 늘어나기 때문입니다.
  - 1966년: ALPAC 보고서가 기계 번역을 비판했고 연구비가 삭감되었습니다.
  - 1969년: 민스키와 패퍼트가 단층 퍼셉트론이 XOR 같은 간단한 함수를 표현할 수 없음을 보였습니다.
  - 1973년: 라이트힐 보고서로 영국의 인공지능 연구비가 크게 삭감되었습니다.

- <span class="hl">전문가 시스템 (1969–1986)</span>
  - 일반적인 방법 대신, 좁은 영역에 대한 인간 전문가의 지식을 규칙으로 표현합니다.
  - DENDRAL (분자 구조), MYCIN (혈액 감염), R1 (DEC의 컴퓨터 구성)

- <span class="hl">인공지능의 겨울 (1980년대 후반)</span>
  - 규칙은 만들고 유지하기 어려웠고, 시스템은 학습하거나 불확실성을 다루지 못했습니다. 많은 회사가 약속을 지키지 못했습니다.

---
layout: prism
heading: 인공지능의 역사 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">신경망의 귀환 (1986–)</span>
  - 역전파 알고리즘으로 은닉층이 있는 네트워크를 학습할 수 있게 되었습니다.

- <span class="hl">확률적 추론과 기계학습 (1987–)</span>
  - 인공지능이 과학적 방법을 받아들였습니다. 공유 벤치마크, 통계, 엄밀한 실험이 그것입니다.
  - 음성 인식의 은닉 마르코프 모형, 불확실성 아래 추론을 위한 베이즈 네트워크 (Pearl, 1988)

- <span class="hl">빅데이터 (2001–)</span>
  - 웹에서 얻은 매우 큰 데이터 집합 덕분에 단순한 학습 방법의 성능이 크게 좋아졌습니다.

- <span class="hl">딥러닝 (2011–)</span>
  - 2012년: 심층 컨볼루션 네트워크가 ImageNet 대회에서 큰 차이로 우승했습니다.
  - 2016년: AlphaGo가 프로 바둑 기사 이세돌을 이겼습니다.
  - 2017년: 트랜스포머 구조. 2022년부터 대규모 언어 모델이 일반 대중에게 보급되었습니다.

<div class="sub-item">

마지막 항목들은 2020년에 쓰인 교과서보다 최신의 내용입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능이란 무엇인가?</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기반 학문과 튜링 기계</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능의 역사</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">현재 수준, 위험과 이점</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">오늘날 인공지능이 할 수 있는 일</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">위험과 이점</span></p>
  </div>

</div>

---
layout: prism
heading: 현재 수준
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 오늘날 인공지능은 무엇을 할 수 있을까요? 몇 가지 예와, 이 과목에서 관련된 주차는 다음과 같습니다.

- <span class="hl">게임</span>: 프로그램이 체스, 바둑, 포커에서 최고의 인간 선수를 이깁니다. (W03–W04)

- <span class="hl">계획과 스케줄링</span>: 물류, 공장 일정, 우주선 운용 (W07)

- <span class="hl">로봇 차량</span>: 스스로의 제어로 주행하고 비행하는 자동차와 드론 (W10, W13)

- <span class="hl">의학과 과학</span>: 의료 영상 진단, 단백질 구조 예측 (W11–W13)

- <span class="hl">언어</span>: 기계 번역, 음성 인식, 대규모 언어 모델 기반의 비서 (W14)

- <span class="hl">영상 이해</span>: 물체 인식, 영상 설명 생성, 영상 생성 (W13–W14)

<div class="sub-item">

이 시스템들의 대부분은 탐색, 확률 모형, 학습 등 여러 아이디어를 결합한 것입니다.

</div>

---
layout: prism
heading: 인공지능의 위험과 이점
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">이점</span>: 인공지능은 반복적이고 위험한 일을 대신할 수 있고, 의학·에너지·기후 과학 연구를 가속할 수 있습니다.

- 이미 존재하는 <span class="hl">위험</span>
  - 치명적 자율 무기
  - 대규모의 감시와 설득
  - 데이터나 목적이 편향되었을 때의 편향된 의사결정
  - 고용에 미치는 영향
  - 운전, 의료처럼 안전이 중요한 응용에서의 오류
  - 사이버 공격에서의 인공지능 사용

- 더 장기적인 질문은 인간보다 유능한 시스템을 어떻게 계속 통제할 것인가입니다.
  - 잘못 주어진 목적을 매우 잘 추구하는 기계는 위험합니다.
  - 이것이 가치 정렬 문제가 중요한 이유입니다. W14에서 다시 다룹니다.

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

- 인공지능은 네 가지 방식으로 정의할 수 있습니다. 이 과목은 <span class="hl">합리적으로 행동하기</span>의 관점을 취합니다. 에이전트는 자신이 아는 것을 바탕으로 옳은 일을 해야 합니다.

- 인공지능은 철학, 수학, 경제학, 신경과학, 심리학, 컴퓨터 공학, 제어 이론, 언어학 위에 세워졌습니다.

- <span class="hl">튜링 기계</span>는 계산이 무엇인지를 정의합니다. 보편만능 기계는 어떤 프로그램이든 실행할 수 있지만, 멈춤 문제처럼 어떤 프로그램으로도 풀 수 없는 문제가 있습니다.

- 인공지능의 역사에는 낙관과 실망의 주기가 있습니다. 이 분야는 손으로 쓴 규칙에서 확률과 데이터로부터의 학습으로 옮겨 왔습니다.

- 강력한 인공지능은 이점과 위험을 함께 가져옵니다. 기계에 주는 목적은 우리가 실제로 원하는 것과 일치해야 합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">1주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">에이전트와 환경 · 합리성 · 과업 환경 · 에이전트의 구조</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">에이전트와 환경</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">에이전트, 지각, 행동</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">진공청소기 세계</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합리성</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">과업 환경</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에이전트의 구조</span></p>
  </div>

</div>

---
layout: prism
heading: 에이전트와 환경 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">에이전트</span>는 <span class="hl">감지기</span>로 <span class="hl">환경</span>을 지각하고 <span class="hl">작동기</span>로 환경에 작용하는 모든 것입니다.

<svg viewBox="0 0 640 170" style="width: 62%; display: block; margin: 0.2rem auto 0 auto;">
  <defs><marker id="ag-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#4a6fa5"/></marker></defs>
  <rect x="20" y="20" width="250" height="130" rx="10" fill="none" stroke="#5c60a8" stroke-width="2"/>
  <text x="145" y="44" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #5c60a8;">에이전트</text>
  <rect x="170" y="56" width="84" height="30" rx="6" fill="none" stroke="#4a6fa5" stroke-width="1.5"/>
  <text x="212" y="76" text-anchor="middle" style="font-size: 13px; fill: currentColor;">감지기</text>
  <rect x="170" y="106" width="84" height="30" rx="6" fill="none" stroke="#4a6fa5" stroke-width="1.5"/>
  <text x="212" y="126" text-anchor="middle" style="font-size: 13px; fill: currentColor;">작동기</text>
  <rect x="40" y="76" width="84" height="40" rx="6" fill="none" stroke="#4ba08f" stroke-width="1.5"/>
  <text x="82" y="101" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: #4ba08f;">?</text>
  <path d="M170 71 H140 Q124 71 124 86" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <path d="M124 106 Q124 121 140 121 H170" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <rect x="440" y="20" width="180" height="130" rx="10" fill="none" stroke="#9aa0a6" stroke-width="2"/>
  <text x="530" y="90" text-anchor="middle" style="font-size: 16px; font-weight: 700; fill: #9aa0a6;">환경</text>
  <path d="M440 71 H254" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <text x="347" y="63" text-anchor="middle" style="font-size: 13px; fill: currentColor;">지각</text>
  <path d="M254 121 H440" fill="none" stroke="#4a6fa5" stroke-width="1.5" marker-end="url(#ag-arr)"/>
  <text x="347" y="141" text-anchor="middle" style="font-size: 13px; fill: currentColor;">행동</text>
</svg>

- <span class="hl">지각</span>(percept)은 에이전트가 한 시점에 감지한 내용이고, <span class="hl">지각열</span>(percept sequence)은 지금까지 지각한 모든 것의 이력입니다.

- <span class="hl">에이전트 함수</span>는 임의의 지각열을 행동으로 대응시킵니다: $f: \mathcal{P}^* \rightarrow \mathcal{A}$
  - 에이전트 함수는 추상적인 수학적 기술입니다.
  - <span class="hl">에이전트 프로그램</span>은 물리적 시스템 위에서 돌아가는 그 함수의 구체적인 구현입니다.

---
layout: prism
heading: 에이전트와 환경 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.35fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">진공청소기 세계</span>: 두 칸 A와 B가 있고, 각 칸은 깨끗하거나 더럽습니다.
  - 지각: 현재 위치와 그 칸이 더러운지 여부. 예: &#91;A, Dirty&#93;
  - 행동: Left, Right, Suck, NoOp (아무것도 하지 않음)

- 간단한 에이전트 함수: 현재 칸이 더러우면 빨아들이고, 그렇지 않으면 다른 칸으로 이동한다.

- 오른쪽 표는 이 에이전트 함수의 일부입니다. 지각열이 길어질수록 표는 끝없이 길어집니다.

- 이것은 좋은 에이전트일까요? 답하려면 먼저 "좋다"가 무엇을 뜻하는지 말해야 합니다.

</div>
<div style="font-size: 0.8em; margin-top: 0.5rem;">

| 지각열 | 행동 |
|---|---|
| &#91;A, Clean&#93; | Right |
| &#91;A, Dirty&#93; | Suck |
| &#91;B, Clean&#93; | Left |
| &#91;B, Dirty&#93; | Suck |
| &#91;A, Clean&#93;, &#91;A, Clean&#93; | Right |
| &#91;A, Clean&#93;, &#91;A, Dirty&#93; | Suck |
| ... | ... |

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에이전트와 환경</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">합리성</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">성능 척도</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">합리성과 전지</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">과업 환경</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에이전트의 구조</span></p>
  </div>

</div>

---
layout: prism
heading: 합리성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- <span class="hl">성능 척도</span>는 에이전트의 행동이 만들어 내는 환경 상태의 열을 평가합니다.
  - 에이전트가 어떻게 행동해야 한다는 생각이 아니라, 환경에서 우리가 실제로 원하는 일을 측정합니다.
  - 예: "빨아들인 먼지의 양"은 먼지를 쏟고 다시 치우는 것으로 최대화할 수 있습니다. "매 시점의 깨끗한 칸 수"가 더 낫습니다.

- 주어진 시점에 무엇이 합리적인지는 네 가지에 달려 있습니다.
  - 성공을 정의하는 성능 척도
  - 환경에 대한 에이전트의 사전 지식
  - 에이전트가 수행할 수 있는 행동
  - 지금까지의 에이전트의 지각열

<div class="theorem-box" style="margin: 0.6rem auto 0 auto;">
<div class="theorem-box-title">합리적 에이전트</div>
<div class="theorem-box-body">

합리적 에이전트는 가능한 각 지각열에 대해, 그 지각열과 내장된 지식을 바탕으로 성능 척도를 최대화할 것으로 기대되는 행동을 선택합니다.

</div>
</div>

</div>

---
layout: prism
heading: 합리성 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 합리성은 <span class="hl">전지</span>(omniscience)가 아닙니다.
  - 전지한 에이전트는 자기 행동의 실제 결과를 압니다. 현실에서는 불가능합니다.
  - 합리성은 <span class="hl">기대</span> 성능을 최대화합니다. 합리적인 선택도 나쁜 결과로 끝날 수 있습니다.

- 합리적 에이전트는 <span class="hl">정보를 수집</span>합니다.
  - 길을 건너기 전에 양쪽을 살피는 것은 미래의 지각을 바꾸기 위한 행동입니다.

- 합리적 에이전트는 지각한 것으로부터 <span class="hl">학습</span>합니다.
  - 사전 지식이 불완전하거나 틀릴 수 있고, 환경이 변할 수도 있습니다.

- 에이전트의 행동이 설계자의 지식에만 의존하지 않고 자신의 경험에 의존하는 만큼 그 에이전트는 <span class="hl">자율적</span>입니다.

- 앞 슬라이드의 진공청소기 에이전트는 일부 가정 아래에서만 합리적입니다. Playground에서 가정을 바꾸어 보고 언제 합리적이지 않게 되는지 확인하세요.

</div>

---
layout: prism
heading: "Playground: 진공청소기 세계"
---

<VacuumPlayground lang="ko" />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에이전트와 환경</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합리성</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">과업 환경</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">PEAS 기술</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">과업 환경의 속성</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에이전트의 구조</span></p>
  </div>

</div>

---
layout: prism
heading: "과업 환경: PEAS"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 에이전트를 설계하려면 먼저 <span class="hl">과업 환경</span>을 명시합니다. 과업 환경은 에이전트가 그 해답이 되는 문제입니다.

- <span class="hl">PEAS</span>: 성능 척도(Performance), 환경(Environment), 작동기(Actuators), 감지기(Sensors)

- 예: 자율주행 택시

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| | 기술 |
|---|---|
| 성능 척도 (**P**) | 안전하고 빠르고 합법적이며 편안한 운행, 낮은 비용, 다른 도로 이용자에 대한 적은 영향 |
| 환경 (**E**) | 도로, 다른 차량, 보행자, 날씨, 승객 |
| 작동기 (**A**) | 조향, 가속 페달, 브레이크, 신호등, 경적, 화면 |
| 감지기 (**S**) | 카메라, 레이더, GPS, 속도계, 주행 거리계, 엔진 센서, 마이크 |

</div>

- 성능 척도의 항목들은 서로 충돌하는 경우가 많습니다 (빠름과 안전). 설계자가 그 절충을 정해야 합니다.

---
layout: prism
heading: 과업 환경의 속성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">완전 관측 가능</span>과 <span class="hl">부분 관측 가능</span>
  - 감지기가 행동 선택에 관련된 환경의 상태 전체를 알려 주는가?
  - 체스 프로그램은 판 전체를 봅니다. 택시는 모퉁이 너머를 볼 수 없습니다.

- <span class="hl">단일 에이전트</span>와 <span class="hl">다중 에이전트</span>
  - 우리의 행동에 따라 행동이 달라지는 다른 에이전트가 있는가? 경쟁적일 수도 있고(체스) 협력적일 수도 있습니다(충돌을 피하는 차량들).

- <span class="hl">결정론적</span>과 <span class="hl">비결정론적</span>
  - 다음 상태가 현재 상태와 행동으로 완전히 결정되는가?
  - 불확실성을 확률로 기술하는 경우 그 환경을 <span class="hl">확률적</span>(stochastic)이라고 합니다.

- <span class="hl">일화적</span>(episodic)과 <span class="hl">순차적</span>
  - 일화적 환경에서는 각 결정이 이전 결정들과 독립입니다 (영상을 한 장씩 분류하기).
  - 순차적 환경에서는 현재의 결정이 미래의 모든 결정에 영향을 줍니다 (체스, 운전).

---
layout: prism
heading: 과업 환경의 속성 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">정적</span>과 <span class="hl">동적</span>: 에이전트가 결정하는 동안 환경이 변하는가?

- <span class="hl">이산</span>과 <span class="hl">연속</span>: 상태, 시간, 지각과 행동 각각에 적용됩니다.

- <span class="hl">알려진</span> 환경과 <span class="hl">알려지지 않은</span> 환경: 에이전트가 환경의 규칙을 아는가?

<div style="margin: 0.5rem auto 0 auto; width: 100%; font-size: 0.7em;">

| 과업 환경 | 관측 | 에이전트 | 결정론 | 일화 | 정적 | 이산 |
|---|---|---|---|---|---|---|
| 십자말풀이 | 완전 | 단일 | 결정론적 | 순차적 | 정적 | 이산 |
| 시계가 있는 체스 | 완전 | 다중 | 결정론적 | 순차적 | 준동적 | 이산 |
| 포커 | 부분 | 다중 | 확률적 | 순차적 | 정적 | 이산 |
| 택시 운전 | 부분 | 다중 | 확률적 | 순차적 | 동적 | 연속 |
| 의료 진단 | 부분 | 단일 | 확률적 | 순차적 | 동적 | 연속 |

</div>

- 준동적은 환경 자체는 변하지 않지만 점수가 시간에 따라 달라지는 경우입니다. 택시 운전은 모든 속성에서 어려운 쪽에 해당합니다.

---
layout: prism
heading: "연습: PEAS와 환경의 속성"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 실제 아파트의 바닥을 청소하는 <span class="hl">로봇 청소기</span>를 생각합시다.

- (a) PEAS 기술을 작성하세요: 성능 척도, 환경, 작동기, 감지기

- (b) 과업 환경을 여섯 가지 속성에 따라 분류하세요: 관측, 에이전트, 결정론, 일화, 정적, 이산

- &#40;c&#41; 두 칸짜리 진공청소기 세계와 비교하세요. 어떤 속성이 바뀌었나요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: PEAS와 환경의 속성"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 가능한 PEAS 기술의 한 예
  - 성능 척도: 청소한 면적, 사용한 시간과 배터리, 충돌 없음, 가구 손상 없음
  - 환경: 방, 가구, 카펫, 먼지, 사람과 반려동물
  - 작동기: 바퀴, 브러시, 흡입 모터
  - 감지기: 충돌 센서, 낭떠러지 센서, 먼지 센서, 카메라 또는 라이다, 배터리 잔량

- (b) <span class="hl">부분 관측 가능</span> (주변만 감지), <span class="hl">단일 에이전트</span> (사람과 반려동물은 환경의 일부로 취급 가능), <span class="hl">비결정론적</span> (바퀴가 미끄러지고 먼지가 생김), <span class="hl">순차적</span>, <span class="hl">동적</span>, <span class="hl">연속</span>

- &#40;c&#41; 위치 감지기가 있는 두 칸 세계는 결정론적, 정적, 이산이고 에이전트에게 지도가 필요 없습니다. 아파트에서는 로봇이 자신의 위치를 추정하고 청소한 곳을 기억해야 합니다.

<div class="sub-item">

추론이 일관되면 다른 답도 인정됩니다. 예를 들어 로봇에 반응하는 반려동물이 있으면 다중 에이전트 환경이 됩니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">에이전트와 환경</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합리성</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">과업 환경</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">에이전트의 구조</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">반사 에이전트와 모형 기반 에이전트</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">목표 기반, 효용 기반, 학습 에이전트</span></p>
  </div>

</div>

---
layout: prism
heading: 에이전트의 구조 (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 에이전트 = <span class="hl">아키텍처</span> + <span class="hl">프로그램</span>
  - 아키텍처는 감지기와 작동기를 갖춘 계산 장치입니다.
  - 에이전트 프로그램은 현재의 지각을 입력으로 받아 행동을 돌려줍니다.

- 가장 단순한 프로그램은 <span class="hl">테이블 기반 에이전트</span>입니다. 에이전트 함수 전체를 지각열로 색인한 조회표로 저장합니다.

- 가능한 지각이 $|\mathcal{P}|$개이고 수명이 $T$단계이면 표에는 $\sum_{t=1}^{T} |\mathcal{P}|^{t}$개의 항목이 필요합니다.
  - 체스만 해도 표에 최소 $10^{150}$개의 항목이 필요합니다.
  - 관측 가능한 우주의 원자 수는 $10^{80}$개보다 적습니다.

- 인공지능의 핵심 과제는 거대한 표 대신 작은 프로그램으로 합리적 행동을 만들어 내는 것입니다.

---
layout: prism
heading: 에이전트의 구조 (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">단순 반사 에이전트</span>는 현재의 지각만으로 행동을 선택하고 지각 이력은 무시합니다.
  - <span class="hl">조건–행동 규칙</span>을 사용합니다: 앞차가 제동 중이면 제동을 시작한다.
  - "더러우면 Suck, 아니면 이동"하는 진공청소기 에이전트는 세 줄짜리 프로그램을 가진 단순 반사 에이전트입니다.

- 현재의 지각만으로 올바른 결정을 내릴 수 있을 때, 즉 환경이 완전 관측 가능할 때만 동작합니다.

- 부분 관측 가능한 환경에서는 실패하는 경우가 많습니다.
  - 진공청소기 에이전트에서 위치 감지기를 제거합시다. 지각은 Dirty 또는 Clean뿐입니다.
  - 깨끗한 칸에서 고정된 규칙은 항상 Left 또는 항상 Right를 답해야 하므로, 에이전트가 벽에서 영원히 막힐 수 있습니다.
  - 방향을 무작위로 고르면 무한 루프는 피하지만, 합리적인 선택인 경우는 드뭅니다.

- 단순 반사 에이전트에는 기억이 없습니다. 더 잘하려면 지금 볼 수 없는 세계의 부분을 추적해야 합니다.

---
layout: prism
heading: 에이전트의 구조 (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">모형 기반 반사 에이전트</span>는 지각 이력을 요약하는 <span class="hl">내부 상태</span>를 유지합니다.

- 상태를 갱신하려면 두 종류의 지식이 필요합니다.
  - <span class="hl">전이 모형</span>: 세계가 스스로, 그리고 에이전트의 행동의 결과로 시간에 따라 어떻게 변하는가
  - <span class="hl">감지기 모형</span>: 세계의 상태가 지각에 어떻게 반영되는가

- 매 단계에서 에이전트는
  - 이전 상태, 마지막 행동, 새 지각으로부터 내부 상태를 갱신하고,
  - 내부 상태에 조건–행동 규칙을 적용합니다.

- 내부 상태는 에이전트의 최선의 추측입니다. 부분 관측 가능한 환경에서는 정확할 수 없습니다.
  - 진공청소기 에이전트는 "내가 떠날 때 B칸은 깨끗했다"를 기억할 수 있습니다.
  - 먼지가 다시 생길 수 있다면 그 기억은 시간이 지나면 틀리게 됩니다.

- 이 과목의 뒷부분: 베이즈 네트워크와 은닉 마르코프 모형은 이런 상태를 확률로 유지하는 방법입니다 (W09–W10).

</div>

---
layout: prism
heading: "실습: 반사 에이전트와 모형 기반 에이전트"
---

<PyRunner>

```python
import random
def simulate(agent, p_dirt, move_cost, steps=1000, seed=0):
    rnd = random.Random(seed)
    dirty = {"A": True, "B": True}; loc = "A"; score = 0; memory = set()
    for _ in range(steps):
        action = agent(loc, dirty[loc], memory)
        if action == "Suck": dirty[loc] = False
        elif action != "NoOp": loc = "A" if action == "Left" else "B"; score -= move_cost
        score += sum(not d for d in dirty.values())   # +1 per clean square
        for s in dirty:                               # dirt may come back
            if rnd.random() < p_dirt: dirty[s] = True
    return score
def reflex(loc, is_dirty, memory):
    if is_dirty: return "Suck"
    return "Right" if loc == "A" else "Left"
def model_based(loc, is_dirty, memory):
    memory.add(loc)                                   # this square will be clean
    if is_dirty: return "Suck"
    if memory == {"A", "B"}: return "NoOp"            # believes both are clean
    return "Right" if loc == "A" else "Left"
print("p_dirt  move_cost   reflex  model-based")
for p, c in [(0.0, 1), (0.0, 0), (0.05, 1), (0.05, 0)]:
    print(f"{p:6.2f}  {c:9d}  {simulate(reflex, p, c):7d}  {simulate(model_based, p, c):11d}")
```

</PyRunner>

---
layout: prism
heading: 에이전트의 구조 (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">목표 기반 에이전트</span>는 도달하고 싶은 상황에 대한 기술도 가집니다.
  - "이렇게 하면 무슨 일이 일어날까?"와 "그것이 내 목표를 달성할까?"를 묻습니다.
  - 목표에 도달하는 행동열을 찾는 것이 탐색과 계획의 주제입니다 (W02–W07).

- <span class="hl">효용 기반 에이전트</span>는 각 상태가 얼마나 바람직한지 점수를 매기는 <span class="hl">효용 함수</span>를 가집니다.
  - 목표는 좋은 상태와 나쁜 상태만 구분합니다. 효용은 절충을 가능하게 합니다. 더 빠르게 또는 더 안전하게, 더 싸게 또는 더 믿을 만하게.
  - 불확실성 아래에서 에이전트는 <span class="hl">기대 효용</span>을 최대화합니다 (W10).

- <span class="hl">학습 에이전트</span>는 경험을 통해 이들 각각을 개선합니다. 네 가지 구성 요소가 있습니다.
  - <span class="hl">수행 요소</span>: 행동을 선택합니다 (위의 에이전트 유형 중 어느 것이든)
  - <span class="hl">비평자</span>: 고정된 성능 기준에 비추어 에이전트가 얼마나 잘하고 있는지 알려 줍니다
  - <span class="hl">학습 요소</span>: 비평자의 피드백을 이용해 수행 요소를 바꿉니다
  - <span class="hl">문제 생성기</span>: 새로운 경험으로 이어지는 탐험적 행동을 제안합니다

- 데이터로부터의 학습은 W11–W13의 주제입니다.

---
layout: prism
heading: 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">에이전트</span>는 환경 안에서 지각하고 행동합니다. 에이전트 함수는 지각열을 행동에 대응시키고, 에이전트 프로그램이 이를 구현합니다.

- <span class="hl">합리적 에이전트</span>는 지금까지 지각한 것을 바탕으로 성능 척도의 기댓값을 최대화합니다.

- 과업 환경은 <span class="hl">PEAS</span>로 명시하고 그 속성으로 분류합니다: 관측, 에이전트, 결정론, 일화, 정적, 이산, 알려짐.

- 에이전트 프로그램: 단순 반사, 모형 기반 반사, 목표 기반, 효용 기반. 모두 학습 에이전트가 될 수 있습니다.

- <span class="hl">다음 주 (W02)</span>: 탐색에 의한 문제 해결
  - A회차: 문제 정식화와 비정보 탐색 (너비 우선, 균일 비용, 깊이 우선)
  - B회차: 정보 탐색 (A*와 휴리스틱 함수)
  - 읽을거리: 교과서 3장, 3.1–3.6절

</div>

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
