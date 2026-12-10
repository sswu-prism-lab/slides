---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 1 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-1/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">1주차: 인공지능이란 무엇이고, 우리는 어디로 가는가</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span class="text-gray-900 dark:text-gray-100">인공지능이란 무엇인가</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">과목 안내</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">인공지능이란 무엇인가</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI융합, 그리고 앞으로의 길</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 환경 준비와 첫 대화</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">계정 만들기와 설정 확인</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">강의 노트 사이트 둘러보기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">두 도구의 답 비교하기</p>
  </div>
</div>

---
layout: prism
heading: 강의자 소개
---

<div class="absolute top-0 right-5">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/fig_01_01.JPG" style="height: 11rem; border-radius: 4px;" />
</div>

- 학력
  - 뇌인지공학 박사 (2017. 9 ~ 2022. 8)
    - 박사 학위 논문: Deep Representation Learning in Biomedicine
  - 물리학 학사 (2013. 3 ~ 2017. 2)

- 경력
  - 데이터 사이언티스트 (2022. 8 ~ 2023. 8)
    - 선임연구원, R&D/M&T Data Analytics, Data Intelligence, SK hynix Inc.
  - 조교수 (2023. 9 ~ 현재)
    - 성신여자대학교 AI융합학과
    - 수정관 A-704; [이메일](mailto:wjko@sungshin.ac.kr){style="color:#c2410c;"} | [웹사이트](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline;"}
  
- 연구 관심사
  - 위상 딥러닝(topological deep learning), 베이지안 딥러닝
  - 생의학 관련 분야 논문 28편 (주저자 16편)
    - [Google Scholar](https://scholar.google.com/citations?user=mzssJTUAAAAJ&hl=ko&oi=ao){style="color:#4285F4;"} | [ORCiD](https://orcid.org/0000-0001-7496-9007){style="color:#A6CE39;"}
  - 과학기술정보통신부·한국연구재단 우수신진연구 사업 (3년간 약 40만 달러)

---
layout: prism
heading: 연구하는 것
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.6rem;">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/aic/prism-research-overview.png" style="max-height: 21.5rem; max-width: 100%; border-radius: 6px; background: #fff;" />
  <p style="margin: 0; font-size: 0.85rem; color:#9aa0a6;">PRISM 연구실: 의생명 데이터를 위한 심층 표현 학습. 자세한 소개는 13주차에 합니다.</p>
</div>

---
layout: prism
heading: 강좌 개요
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 과목명: AI융합개론. 1학년이 처음 듣는 전공 과목입니다.

- 이 과목을 마치면 다음을 할 수 있습니다.
  - 지능이 어떻게 생겨났고 AI가 뇌 연구에서 어떻게 시작되었는지 <span class="hl">이야기로 설명</span>합니다.
  - 오늘날의 AI가 할 수 있는 일과 못 하는 일을 <span class="hl">직관적으로 설명</span>합니다.
  - 공부, 글쓰기, 제작에 <span class="hl">AI 도구를 실제로 쓰고</span>, <span class="hl">결과를 스스로 검증</span>합니다.

- 평가 (100점):
  - 중간고사 30점, 주간 실습 제출물 30점 (3점 × 10회), 팀 프로젝트 40점
  - 출석 점수는 없습니다.

- <span class="hl">교과서는 없습니다.</span> 한국어와 영어로 된 강의 노트가 교과서를 대신합니다.

</div>

---
layout: prism
heading: "강좌 일정: 주 2회 수업"
---

<div class="absolute left-10 right-10" style="top: 0; bottom: 0rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: start;">
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W01</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 인공지능이란 무엇이고, 어디로 가는가</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 환경 준비와 첫 대화</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W02</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 대학에서 AI 잘 쓰기</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 좋은 질문 만들기와 환각 찾기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W03</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 뇌와 컴퓨터</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; AI로 공부하기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W04</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 지능의 진화: 왜 학습하는가</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; AI로 조사하기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W05</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 뇌의 학습</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; AI로 영어 글쓰기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W06</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 기계의 학습</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 코드 없이 모델 학습시키기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W07</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 시각과 언어</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 멀티모달 도구</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W08</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 중간고사</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 시험 해설, 팀 프로젝트 안내</span></span></div>
  </div>
  <div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W09</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 거대 언어 모델은 어떻게 작동하는가</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 프롬프트 설계 심화</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W10</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; AI와 함께 만들기</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 말로 만드는 웹페이지</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W11</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 공개 모델과 생태계</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 공개 모델 써 보기</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W12</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 한계와 책임</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 에이전트와 자동화</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W13</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; AI융합의 실제와 앞으로의 길</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 프로젝트 워크숍</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W14</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 팀 프로젝트 발표 I</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 팀 프로젝트 발표 I</span></span></div>
    <div style="display: grid; grid-template-columns: 2.8rem 1fr; margin: 0.42rem 0; font-size: 0.82rem; line-height: 1.3;"><span style="color:#4a6fa5; font-weight:bold;">W15</span><span><span class="text-gray-900 dark:text-gray-100"><b>A</b>&nbsp; 팀 프로젝트 발표 II</span><br/><span style="color:#9aa0a6;"><b>B</b>&nbsp; 마무리</span></span></div>
    <p style="margin: 1.2rem 0 0 0; font-size: 0.85rem; color:#9aa0a6;">매주 75분 수업이 두 번 있습니다. A회차는 강의(화), B회차는 실습(목)입니다.</p>
  </div>
</div>

---
layout: prism
heading: 수업 방식
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">화요일(A회차)</span>은 강의, <span class="hl">목요일(B회차)</span>은 실습입니다. 수업 시간은 09:00–10:15입니다.
  - 목요일에는 화요일에 배운 개념을 AI 도구로 직접 다뤄 봅니다. 2인 1조로 합니다.
  - 목요일에는 <span class="hl">개인 노트북</span>을 가져옵니다. AI 도구는 자유롭게 고르고, 유료 구독은 필요 없습니다.

- 수업은 <span class="hl">영어</span>로 진행합니다. 슬라이드와 강의 노트는 <span class="hl">한국어와 영어 두 버전</span>으로 제공합니다.
  - 슬라이드 오른쪽 위의 🌐 버튼으로 언어를 바꿉니다.

- 이 과목은 AI 도구 사용을 <span class="hl">전제로</span> 합니다. 숨기지 않고, 어떻게 썼는지 밝힙니다.
  - 기억할 세 가지: <span class="hl">밝힌다, 확인한다, 책임진다</span>. 자세한 내용은 2주차에 다룹니다.

- 공지는 LMS에 올립니다. 질문이나 면담 요청은 이메일로 합니다.

</div>

---
layout: prism
heading: 강의 노트
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 강의 노트가 교과서를 대신합니다: [sswu-prism-lab.github.io/slides/notes/introduction-to-ai-convergence-2027/](https://sswu-prism-lab.github.io/slides/notes/introduction-to-ai-convergence-2027/)

<div style="margin: 0.8rem auto 0 auto; width: 88%; font-size: 0.82em;">

| 요소 | 사용법 |
|---|---|
| 개요 페이지 | 오늘의 질문, 진행 순서, 용어 대조표가 있습니다. 수업 전에 읽습니다 |
| Playground | 값을 직접 바꿔 보며 개념을 확인하는 작은 실험 도구입니다 |
| 생각해 보기 | 3–5분 동안 먼저 스스로 답해 본 뒤 풀이를 펼칩니다 |
| 실습 안내 | 목요일 실습의 목표, 단계, 제출물이 있습니다. 실습 전에 읽습니다 |
| 언어 전환 | 각 페이지 맨 위의 링크로 같은 내용의 다른 언어판으로 갑니다 |

</div>

- 권장하는 순서: 개요 페이지 → 화요일 강의 → 강의 노트와 "생각해 보기" → 실습 안내 → 목요일 실습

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

- 무엇을 할 수 있어야 <span class="hl">지능</span>이 있다고 말할 수 있을까요?

- 인공지능, 기계학습, 딥러닝, 생성형 AI는 서로 <span class="hl">어떤 관계</span>일까요?

- <span class="hl">AI융합</span>이란 무엇이고, 앞으로 4년 동안 무엇을 배우게 될까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">인공지능이란 무엇인가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">지능이란 무엇인가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">인공지능을 보는 네 가지 관점</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">용어 지도</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">좁은 AI와 범용 인공지능</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI융합, 그리고 앞으로의 길</span></p>
  </div>

</div>

---
layout: prism
heading: "연습: 지능이 필요한 일"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">지능이 필요하다</span>고 생각하는 것을 모두 고르고, 어려운 것부터 순서를 매겨 보세요.

- (a) 체스 세계 챔피언을 이기기

- (b) 어질러진 방에서 양말 한 짝을 찾아 집어 들기

- &#40;c&#41; 처음 듣는 농담을 듣고 웃기

- (d) 수학 방정식 풀기

- (e) 붐비는 길에서 사람들과 부딪히지 않고 걷기

<div class="sub-item">

3분 동안 해 보고, 옆 사람과 순서를 비교해 보세요.

</div>

---
layout: prism
heading: "풀이: 모라벡의 역설"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 정답이 하나인 문제는 아닙니다. 요점은 <span class="hl">사람에게 어려운 일</span>과 <span class="hl">기계에게 어려운 일</span>이 다르다는 것입니다.

- 사람은 (a)와 (d)를 어려워하고, (b)와 (e)는 생각 없이 해냅니다.

- 기계는 반대였습니다. 체스와 방정식은 일찍부터 잘했지만, 양말을 집어 들고 붐비는 길을 걷는 일은 오랫동안 매우 어려운 문제였습니다.

- 이것을 <span class="hl">모라벡의 역설</span>이라고 합니다. 보고, 걷고, 잡는 일이 쉽게 느껴지는 것은 오랜 진화가 다듬어 놓았기 때문입니다. 그 어려움이 우리 눈에 보이지 않을 뿐입니다.

<div class="sub-item">

그래서 "지능 = 어려운 문제를 푸는 능력"이라는 정의로는 부족합니다. 무엇이 어려운지는 누구에게 묻느냐에 따라 달라집니다.

</div>

</div>

---
layout: prism
heading: 지능이란 무엇인가
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 지능을 한 문장으로 정의하기는 어렵습니다. 심리학자, 철학자, 공학자가 서로 다른 정의를 씁니다. 이 과목에서는 <span class="hl">작업 정의</span>를 하나 정해 씁니다.

<div style="margin: 1.4rem auto 0 auto; width: 82%; border: 1.5px solid #6b74b3; border-radius: 10px; padding: 0.7rem 1.2rem; background: rgba(107,116,179,0.07); font-size: 1.02em; line-height: 1.6;">
<b>지능</b>은 상황을 파악하고 목표에 알맞은 행동을 고르는 능력입니다.<b></b><br/>
<b>인공지능</b>은 그런 능력을 가진 기계를 만드는 분야입니다.<b></b>
</div>

- 이 정의에는 세 요소가 있습니다.
  - <span class="hl">상황 파악</span>: 보고, 듣고, 읽어서 지금 무슨 일이 일어나는지 압니다.
  - <span class="hl">목표</span>: 이루려는 것이 있습니다.
  - <span class="hl">행동 선택</span>: 할 수 있는 행동 가운데 목표에 알맞은 것을 고릅니다.

- 4주차에 지능이 왜 생겨났는지를 물을 때 이 정의로 돌아옵니다.

</div>

---
layout: prism
heading: 인공지능을 보는 네 가지 관점
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 연구자들이 "만들려고 한 것"은 두 가지 질문으로 나눌 수 있습니다.
  - 기준이 <span class="hl">사람</span>인가 <span class="hl">합리성</span>인가? <span class="hl">생각</span>을 보는가 <span class="hl">행동</span>을 보는가?

<div style="margin: 0.9rem auto 0 auto; width: 92%; font-size: 0.82em;">

| | 사람처럼 | 합리적으로 |
|---|---|---|
| **생각한다** | 사람의 사고 과정을 흉내 낸다 | 논리 규칙에 따라 추론한다 |
| **행동한다** | 사람과 구별되지 않게 행동한다 | 목표에 가장 알맞은 행동을 고른다 |

</div>

- <span class="hl">사람처럼 행동하기</span>: 튜링 테스트(3주차). <span class="hl">사람처럼 생각하기</span>: 인지과학. 이 과목의 2부가 여기서 출발합니다.

- <span class="hl">합리적으로 행동하기</span>가 오늘날 AI 공학의 주류 관점입니다. <span class="hl">합리적</span>이라는 말은 아는 것을 바탕으로 목표에 가장 알맞은 선택을 한다는 뜻입니다.

- 네 관점은 경쟁하는 답이라기보다 <span class="hl">서로 다른 질문</span>입니다.

</div>

---
layout: prism
heading: 용어 지도 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 뉴스에서는 이 네 용어를 거의 섞어 쓰지만, 실제로는 <span class="hl">큰 것이 작은 것을 포함</span>합니다.

<div style="display: grid; grid-template-columns: 17rem 1fr; column-gap: 2rem; align-items: center; margin-top: 0.8rem;">
<div><div style="border: 1.5px solid #6b74b3; border-radius: 14px; background: #eef0fa; padding: 0.3rem 0.6rem 0.45rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0.25rem;">인공지능 (AI)</div><div style="border: 1.5px solid #6b74b3; border-radius: 12px; background: #dde1f4; padding: 0.3rem 0.6rem 0.45rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0.25rem;">기계학습</div><div style="border: 1.5px solid #6b74b3; border-radius: 10px; background: #c7cdec; padding: 0.3rem 0.6rem 0.45rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0.25rem;">딥러닝</div><div style="border: 1.5px solid #6b74b3; border-radius: 8px; background: #aab2e0; padding: 0.3rem 0.6rem 0.3rem 0.6rem; color:#1f2340;"><div style="font-size: 0.8rem; font-weight: 700; margin-bottom: 0rem;">생성형 AI</div></div></div></div></div></div>
<div style="font-size: 0.8em;">

| 용어 | 뜻 |
|---|---|
| **인공지능** | 지능이 필요한 일을 기계가 하도록 만드는 분야 전체 |
| **기계학습** | 규칙을 사람이 쓰지 않고 데이터에서 배우게 하는 방법 |
| **딥러닝** | 여러 층으로 쌓은 신경망을 쓰는 기계학습 |
| **생성형 AI** | 글, 그림, 소리 같은 새 내용을 만들어 내는 AI |

</div>
</div>

- 기계학습이 아닌 AI도 있습니다. 사람이 지식과 규칙을 직접 써 넣는 <span class="hl">규칙 기반 AI</span>입니다. 초기의 AI는 대부분 이 방식이었습니다.

</div>

---
layout: prism
heading: 용어 지도 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 규칙을 쓰는 것과 규칙을 배우게 하는 것

<div style="margin: 0.8rem auto 0 auto; width: 94%; font-size: 0.8em;">

| | 전통적인 프로그래밍 | 기계학습 |
|---|---|---|
| **사람이 주는 것** | 규칙과 데이터 | 데이터와 정답 예시 |
| **컴퓨터가 내놓는 것** | 답 | 규칙 (모델) |
| **예** | 사람이 "제목에 '무료'가 있으면 스팸"이라고 쓴다 | 스팸과 정상 메일을 많이 보여 주고, 구별하는 방법을 컴퓨터가 찾게 한다 |

</div>

- "기계학습"이라는 말은 1959년 Arthur Samuel이 널리 알렸습니다. 그의 체커 프로그램은 대국을 거듭할수록 실력이 늘어, 만든 사람보다 체커를 잘 두게 되었습니다.

- 데이터로 학습한 결과물을 <span class="hl">모델</span>이라고 합니다. 모델은 입력을 받아 출력을 냅니다.

</div>

---
layout: prism
heading: "연습: 고양이를 알아보는 규칙"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 사진에 고양이가 있는지 판단하는 프로그램을 만들려고 합니다.

- 기계학습 없이 <span class="hl">사람이 규칙을 직접 쓴다면</span> 어떤 규칙이 필요할까요?

- 규칙을 세 개만 적어 보세요.

- 규칙마다 그 규칙이 <span class="hl">실패하는</span> 사진을 떠올려 보세요.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 고양이를 알아보는 규칙"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 92%; font-size: 0.82em;">

| 규칙 | 실패하는 경우 |
|---|---|
| "뾰족한 귀가 두 개 있다" | 귀가 접힌 고양이, 귀가 가려진 사진, 여우와 개 |
| "수염이 있다" | 수염이 보이지 않을 만큼 작은 사진, 수염이 있는 다른 동물 |
| "털이 있고 다리가 네 개다" | 웅크려서 다리가 가려진 경우, 털 없는 고양이, 개 |

</div>

- 규칙을 더할수록 예외가 늘어납니다. 그리고 "뾰족한 귀"를 픽셀의 숫자로 어떻게 쓸지부터가 분명하지 않습니다.

- 우리는 고양이를 한눈에 알아보지만, <span class="hl">어떻게 알아보는지 말로 옮기지 못합니다</span>.

- 이런 일은 규칙을 쓰는 것보다 고양이 사진을 많이 보여 주고 <span class="hl">기계가 배우게 하는</span> 편이 훨씬 잘 됩니다. 기계학습이 필요한 이유입니다.

---
layout: prism
heading: "Playground: AI 지도"
---

<AiMapPlay lang="ko" />

---
layout: prism
heading: 좁은 AI와 범용 인공지능
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 지금까지 만들어진 AI는 대부분 <span class="hl">좁은 AI</span>입니다. 정해진 일 하나를 잘합니다.
  - 바둑을 두는 AI는 바둑만 둡니다. 사진을 분류하는 AI는 번역을 하지 못합니다.

- <span class="hl">범용 인공지능(AGI)</span>은 사람처럼 여러 종류의 일을 두루 해내는 AI를 가리킵니다.

- 오늘날의 대화형 AI는 모델 하나로 글쓰기, 번역, 코딩, 질문 답변을 합니다. 그래서 이 구분이 흐려졌습니다. 이것이 범용 인공지능에 얼마나 가까운지는 연구자들 사이에서도 의견이 갈립니다. 12주차에 다시 다룹니다.

- <span class="hl">AI 효과</span>: 기계가 어떤 일을 해내면, 사람들은 곧 그것을 "진짜 지능은 아니다"라고 여깁니다. 체스, 글자 읽기, 길 찾기가 그랬습니다.

<div class="sub-item">

"인공지능"이라는 말이 가리키는 범위가 시대에 따라 달라지는 이유입니다.

</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인공지능이란 무엇인가</span></p>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI융합, 그리고 앞으로의 길</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">AI융합이란 무엇인가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">사례</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">세 가지 능력</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">학과 로드맵</span></p>
  </div>

</div>

---
layout: prism
heading: AI융합이란 무엇인가
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 우리 학과의 이름은 "AI학과"가 아니라 AI<span class="hl">융합</span>학과입니다.

- <span class="hl">AI융합</span>은 AI와 다른 분야의 지식을 결합해 그 분야의 문제를 푸는 일입니다. 흔히 <span class="hl">AI + X</span>라고 씁니다. X는 의료, 과학, 제조, 금융, 교육, 예술 무엇이든 될 수 있습니다.

- 핵심: <span class="hl">AI는 도구이고, 풀어야 할 문제는 각 분야에 있습니다.</span>
  - AI만 알면 무엇을 풀어야 하는지 모릅니다.
  - 분야만 알면 AI로 무엇이 가능한지 모릅니다.
  - 둘을 함께 아는 사람이 풀 가치가 있고 풀 수 있는 문제를 찾습니다.

<div class="sub-item">

AI는 강력한 망치입니다. 집을 지으려면 망치질만으로는 부족합니다. 무엇을 지을지는 집이 어떻게 서는지 아는 사람이 정합니다.

</div>

</div>

---
layout: prism
heading: AI융합의 사례
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 98%; font-size: 0.76em;">

| 분야 (X) | AI가 하는 일 | 분야 지식이 필요한 곳 |
|---|---|---|
| 의료 | 영상에서 병변을 찾아 판독을 돕는다 | 어떤 소견이 임상적으로 중요한지, 오진의 비용이 무엇인지 |
| 과학 | 아미노산 서열에서 단백질의 3차원 구조를 예측한다 | 예측을 실험으로 검증하는 일 |
| 제조 | 공정 데이터에서 불량의 조짐을 미리 찾는다 | 어떤 센서 값이 의미 있는지, 공정을 어떻게 바꿀 수 있는지 |
| 교육 | 번역하고, 학습자의 수준에 맞춰 설명한다 | 무엇을 가르쳐야 하는지, 학습자가 어디서 막히는지 |
| 예술과 콘텐츠 | 글, 그림, 음악의 초안을 만든다 | 무엇이 좋은 작품인지 판단하는 일 |

</div>

- 단백질 구조를 예측하는 AI를 만든 연구자들이 <span class="hl">2024년 노벨 화학상</span>을 받았습니다. AI가 다른 학문의 오랜 문제를 푸는 도구가 되었습니다.

- 제 연구도 AI융합입니다. 뇌 영상과 뇌 신호에 딥러닝을 적용해 질병 진단을 돕습니다.

---
layout: prism
heading: AI융합에 필요한 세 가지 능력
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 98%; font-size: 0.8em;">

| 능력 | 내용 | 주로 배우는 곳 |
|---|---|---|
| **AI를 이해하고 다루는 능력** | 수학, 프로그래밍, 기계학습과 딥러닝 | 전공 과목 |
| **분야를 이해하는 능력** | 문제가 속한 분야의 지식과 언어 | 융합 과목, 다른 전공 수업, 프로젝트 |
| **문제를 정의하고 검증하는 능력** | 무엇을 풀지 정하고 결과가 맞는지 확인하는 일 | 이 과목을 포함한 모든 실습과 프로젝트 |

</div>

- 세 번째 능력은 AI가 발전할수록 <span class="hl">더</span> 중요해집니다.

- AI가 그럴듯한 답을 쉽게 만들어 낼수록, <span class="hl">그 답이 맞는지 판단할 수 있는 사람</span>이 더 필요합니다. 2주차에 자세히 다룹니다.

---
layout: prism
heading: "연습: 나의 분야 X"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 관심 있는 분야 X를 하나 고르세요.
  - 예: 음악, 스포츠, 패션, 환경, 게임, 법, 심리학

- 다음을 각각 한 문장으로 적어 보세요.

- (1) 그 분야에서 AI가 도울 수 있는 문제 하나

- (2) 그 문제를 AI만으로는 풀 수 없고 <span class="hl">분야 지식이 필요한</span> 이유 하나

<div class="sub-item">

4분 동안 해 보세요. 적은 답은 간직해 두세요. 10주차에 팀 프로젝트 주제를 고를 때 다시 씁니다.

</div>

---
layout: prism
heading: "풀이: 나의 분야 X"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 정답이 하나인 문제는 아닙니다. 한 가지 예를 들면 다음과 같습니다.

- <span class="hl">분야</span>: 스포츠 (야구)

- <span class="hl">AI가 도울 수 있는 문제</span>: 투수의 투구 영상과 기록에서 부상 위험이 높아지는 조짐을 미리 찾습니다.

- <span class="hl">분야 지식이 필요한 이유</span>: 어떤 동작 변화가 부상과 관련 있는지, 선수와 팀이 그 경고를 받아들여 실제로 무엇을 바꿀 수 있는지는 야구와 스포츠 의학을 아는 사람이 판단해야 합니다.

<div class="sub-item">

좋은 답의 공통점은 두 가지입니다. 문제가 구체적이고, AI의 결과를 누가 어떻게 쓰는지가 드러납니다.

</div>

---
layout: prism
heading: 학과 로드맵
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0 auto; width: 96%; font-size: 0.78em;">

| 시기 | 과목 | 이 과목과의 관계 |
|---|---|---|
| 1학년 1학기 | **AI융합개론** | 전체 지도와 이야기, AI 도구 사용 |
| 1학년 1학기 | Python 프로그래밍 | 이 과목에서 하지 않는 코딩 문법 |
| 1학년 2학기 | 인공지능수학 | 신경망과 학습을 수식으로 |
| 2학년 1학기 | 인공지능 | 탐색, 논리, 학습 알고리즘 |
| 2학년 2학기 | 기계학습 | 학습, 일반화, 과적합을 본격적으로 |
| 3학년 1학기 | 고급기계학습 | 더 깊은 이론과 방법 |
| 3학년 1학기 | 심층학습 | 여러 층의 신경망을 설계하고 학습 |

</div>

- 이 과목에서 수식이나 코드가 나오면 "이런 것이 있구나" 하고 지나가도 됩니다.

- 꼭 가져가야 할 것은 두 가지입니다. <span class="hl">전체 지도</span>와 <span class="hl">검증하는 습관</span>입니다.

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

- <span class="hl">지능</span>은 상황을 파악하고 목표에 알맞은 행동을 고르는 능력입니다. 사람에게 쉬운 일이 기계에게는 어려울 수 있습니다.

- 인공지능을 보는 관점은 두 질문으로 나뉩니다. <span class="hl">사람처럼인가 합리적으로인가</span>, <span class="hl">생각인가 행동인가</span>.

- <span class="hl">AI ⊃ 기계학습 ⊃ 딥러닝</span>이고, 오늘날의 생성형 AI는 대부분 딥러닝으로 만듭니다. 기계학습은 규칙을 사람이 쓰지 않고 데이터에서 배우게 합니다.

- <span class="hl">AI융합</span>은 AI와 분야 지식을 결합해 그 분야의 문제를 푸는 일입니다. AI는 도구이고, 문제는 분야에 있습니다.

- 세 가지 능력이 필요합니다. AI를 다루는 능력, 분야를 이해하는 능력, <span class="hl">문제를 정의하고 검증하는 능력</span>입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">1주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 환경 준비와 첫 대화</p>
</div>

---
layout: prism
heading: "실습: 목표와 진행"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.15fr 1fr; column-gap: 2rem; align-items: start;">
<div>

- 학기 동안 쓸 <span class="hl">AI 도구 계정</span>을 만들고, 개인정보 설정을 확인합니다.

- <span class="hl">강의 노트 사이트</span>의 기능을 직접 써 봅니다.

- 같은 질문을 <span class="hl">두 도구</span>에 던져 답을 비교합니다.

- <span class="hl">사전 설문</span>에 답합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 짝 정하기 |
| 20분 | 1. 계정 만들기와 설정 확인 |
| 15분 | 2. 강의 노트 사이트 둘러보기 |
| 20분 | 3. 두 도구의 답 비교하기 |
| 10분 | 4. 사전 설문 |
| 5분 | 다음 주 예고 |

</div>
</div>

---
layout: prism
heading: "실습: 준비물"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">개인 노트북</span>, 웹 브라우저, 인터넷 연결

- 가입에 쓸 학교 이메일 또는 개인 이메일 계정

- 사용할 AI 도구는 자유롭게 고릅니다. 2인 1조로 진행합니다.

- 이 과목은 유료 구독을 요구하지 않습니다. 모든 실습은 <span class="hl">무료 범위</span> 안에서 할 수 있게 설계했습니다.
  - 무료 범위에는 사용량 제한이 있습니다. 제한에 걸리면 다른 도구로 넘어갑니다.

- 주민등록번호, 주소, 계좌 정보 같은 개인정보를 AI 도구에 입력하지 <span class="hl">않습니다</span>. 2주차에 자세히 다룹니다.

---
layout: prism
heading: "활동 1: 계정 만들기와 설정 확인 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">대화형 AI 도구 두 가지</span>를 골라 가입합니다. 하나는 주로 쓸 도구, 다른 하나는 비교용입니다.

- 가입할 때 다음을 확인합니다.
  - <span class="hl">무료로 쓸 수 있는 범위</span>: 하루 또는 몇 시간 단위의 사용량 제한
  - <span class="hl">가입 조건</span>: 나이 제한, 전화번호 인증. 가입이 막히면 손을 들어 알립니다.
  - <span class="hl">비밀번호</span>: 다른 서비스와 같은 비밀번호를 쓰지 않습니다.

- 로그인한 뒤 <span class="hl">설정</span>에서 다음을 찾아봅니다.
  - 내 대화가 모델 학습에 쓰입니까? 끌 수 있습니까?
  - 대화 기록을 지울 수 있습니까?

- 찾은 내용을 짝과 비교합니다. 두 도구의 설정은 어떻게 다릅니까?

</div>

---
layout: prism
heading: "활동 2: 강의 노트 사이트 둘러보기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주 개요 페이지를 열고, 맨 위의 🌐 링크로 <span class="hl">영어판</span>에 갔다가 돌아옵니다.

- 개요 페이지의 <span class="hl">용어 대조표</span>에서 처음 보는 낱말 세 개를 골라 적습니다.

- 2절의 <span class="hl">Playground</span>에서 예시 여덟 개를 모두 풀어 봅니다.

- 3주차 2절로 가서 <span class="hl">▶ Run</span> 버튼을 눌러 코드를 실행합니다. 아직 이해할 필요는 없습니다. 버튼이 동작하는지만 확인합니다.

- <span class="hl">PDF</span> 버튼으로 페이지 하나를 저장합니다.

---
layout: prism
heading: "활동 3: 두 도구의 답 비교하기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 두 도구에 <span class="hl">똑같은 질문</span>을 입력합니다.
  - "인공지능, 기계학습, 딥러닝의 차이를 대학교 1학년이 이해할 수 있게 세 문장으로 설명해 줘."

- 두 답을 나란히 놓고 다음을 적습니다.
  - 두 답이 <span class="hl">똑같이</span> 말하는 것은 무엇입니까? <span class="hl">다르게</span> 말하는 것은 무엇입니까?
  - 어느 답이 더 이해하기 쉬웠습니까? 왜 그렇습니까?

- 두 답을 강의 노트 2.3절과 비교합니다. 노트와 다르게 말하는 곳이 있습니까?

<div class="sub-item">

왜 두 도구에 묻습니까? 답 하나만 보면 맞는지 판단하기 어렵습니다. 두 답이 갈리는 곳이 바로 직접 확인해야 할 곳입니다.

</div>

</div>

---
layout: prism
heading: "활동 4: 사전 설문 (10분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 설문은 수업의 속도와 실습의 난이도를 맞추기 위한 것입니다. 성적에 반영되지 <span class="hl">않습니다</span>.

- 설문은 <span class="hl">LMS의 설문조사 링크</span>를 참조합니다.

- 이번 주 제출물:
  - 사전 설문 응답 (각자)
  - <span class="hl">두 도구 비교</span>: 무엇이 같았고 무엇이 달랐는지, 강의 노트와 비교하면 어땠는지를 한 문단으로 (한 조에 하나)

- 돌아보기:
  - 두 도구의 답은 얼마나 달랐습니까? 예상한 대로였습니까?
  - 설정에서 몰랐던 것을 찾았습니까?

---
layout: prism
heading: 정리와 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주: <span class="hl">지능</span>과 <span class="hl">인공지능</span>이 무엇인지, 용어들이 어떤 관계인지, <span class="hl">AI융합</span>이 무슨 뜻인지를 다뤘습니다.

- 실습에서는 도구를 준비했고, 두 AI 도구가 같은 질문에 다르게 답할 수 있음을 보았습니다.

- <span class="hl">다음 주 (2주차)</span>: 대학에서 AI 잘 쓰기
  - A회차: AI는 어떻게 답하는가(다음에 올 말 예측, 환각), AI와 함께 배우기, 정직하게 쓰기
  - B회차: 좋은 질문 만들기와 환각 찾기
  - 수업 전에: 강의 노트의 2주차 개요 페이지를 읽어 옵니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
