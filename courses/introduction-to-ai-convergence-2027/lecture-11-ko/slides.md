---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 11 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-11/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">11주차: 공개 모델과 생태계</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span class="text-gray-900 dark:text-gray-100">공개 모델과 생태계</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">공개 모델과 비공개 모델</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모델 허브와 모델 카드</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">크기, 비용, 순위표</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 공개 모델 써 보기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모델 허브 둘러보기와 데모 써 보기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">작은 모델 실행하기, 모델 카드 읽기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">프로젝트 도구를 직접 시험해 고르기</p>
  </div>
</div>

---
layout: prism
heading: 10주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI는 <span class="hl">구현</span>을 맡습니다. 요구사항을 정하고 결과를 확인하는 일은 사람에게 남습니다.

- 완료 기준이 있는 <span class="hl">명세</span>, <span class="hl">작은 단계</span>, 좋은 오류 보고.

- 팀 프로젝트는 <span class="hl">문제에서 출발해</span> 쓸모 있는 가장 작은 것으로 줄이고, <span class="hl">검증 방법</span>이 중심입니다.

- 지금까지는 회사의 서비스를 통해 모델을 썼습니다. 이번 주: <span class="hl">내려받아 직접 돌릴 수 있는</span> 모델, 그리고 그 가운데서 고르는 법.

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

- 모델이 <span class="hl">공개되었다</span>는 것은 정확히 무엇이 공개되었다는 뜻일까요?

- 처음 보는 모델을 써도 되는지 <span class="hl">무엇을 읽고</span> 판단할까요?

- 순위표에서 1위인 모델이 <span class="hl">나에게도</span> 가장 좋은 모델일까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">공개 모델과 비공개 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모델은 무엇으로 이루어져 있는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">공개의 여러 단계, 득과 실</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">라이선스: 무엇이 허락되는가</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모델 허브와 모델 카드</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">크기, 비용, 순위표</span></p>
  </div>

</div>

---
layout: prism
heading: 모델은 무엇으로 이루어져 있는가
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.82em;">

| 구성 요소 | 내용 | 비유 (요리) |
|---|---|---|
| **구조와 코드** | 신경망이 어떻게 생겼는지, 어떻게 실행하는지 | 조리 기구와 조리법의 틀 |
| **학습 데이터** | 모델이 읽고 배운 글 | 재료 |
| **학습 방법** | 어떤 순서와 설정으로 학습했는지 | 불 조절과 시간 |
| **가중치** | 학습의 결과로 얻은 숫자 수십억 개 | 완성된 요리 |

</div>

- 모델을 <span class="hl">쓰는 데</span> 필요한 것은 구조와 <span class="hl">가중치</span>입니다. 완성된 요리만 있으면 먹을 수 있는 것과 같습니다.

- 모델을 <span class="hl">똑같이 다시 만들거나 속속들이 검증하려면</span> 학습 데이터와 학습 방법까지 필요합니다.

---
layout: prism
heading: 공개의 여러 단계
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 단계 | 공개되는 것 | 쓰는 방법 | 할 수 있는 일 |
|---|---|---|---|
| **비공개 모델** | 없음. 결과만 받습니다 | 회사의 서비스나 **API**를 통해 | 질문을 보내고 답을 받습니다 |
| **가중치 공개 모델** | 구조와 가중치 | 내려받아 직접 돌립니다 | 내 컴퓨터에서 실행, 추가 학습, 속을 들여다보기 |
| **완전히 공개된 모델** | 구조, 가중치, 학습 데이터, 학습 방법 | 내려받아 직접 돌립니다 | 위의 것에 더해, 처음부터 다시 만들기와 검증 |

</div>

- 우리가 지금까지 쓴 대화형 AI 서비스는 대부분 첫째 단계입니다.

- 흔히 "공개 모델" 또는 "오픈소스 모델"이라고 부르는 것은 대부분 <span class="hl">둘째 단계</span>입니다. 가중치는 받을 수 있지만 무엇으로 학습했는지는 다 알 수 없습니다.

- "오픈"이라는 말에 주의합니다. <span class="hl">오픈소스</span>는 원래 누구나 보고, 고치고, 다시 나눌 수 있어야 한다는 뜻입니다. 이름표가 아니라 <span class="hl">실제로 무엇이 공개되었고 무엇이 허락되는지</span>를 봅니다.

---
layout: prism
heading: 공개하면 무엇이 좋고 무엇이 걱정인가
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.76em;">

| | 공개 모델 | 비공개 모델 |
|---|---|---|
| **성능** | 같은 시기의 가장 큰 비공개 모델보다 낮은 경우가 많습니다 | 가장 앞선 모델은 대개 비공개입니다 |
| **비용** | 받는 것은 무료. 돌릴 컴퓨터가 필요합니다 | 쓰는 만큼 냅니다. 무료 범위에는 제한이 있습니다 |
| **내 데이터** | 내 컴퓨터 안에서만 처리할 수 있습니다 | 입력한 내용이 회사의 서버로 갑니다 |
| **통제** | 모델이 바뀌지 않습니다 | 회사가 모델을 바꾸거나 중단할 수 있습니다 |
| **들여다보기** | 가중치를 열어 연구할 수 있습니다 | 속을 볼 수 없습니다 |
| **고쳐 쓰기** | 내 데이터로 추가 학습할 수 있습니다 | 회사가 허락한 범위에서만 |
| **악용 방지** | 한번 공개되면 누가 어떻게 쓰는지 막기 어렵습니다 | 회사가 위험한 요청을 걸러 낼 수 있습니다 |
| **쓰기 쉬움** | 설치와 설정이 필요합니다 | 가입만 하면 됩니다 |

</div>

- 어느 쪽이 "더 좋은가"에는 답이 없습니다. <span class="hl">상황에 따라 다릅니다.</span> 환자의 진료 기록처럼 밖으로 내보낼 수 없는 자료를 다룬다면 병원 안에서 돌릴 수 있는 공개 모델이 맞습니다.

</div>

---
layout: prism
heading: "라이선스: 무엇이 허락되는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 공개된 모델, 코드, 데이터에는 <span class="hl">라이선스</span>가 붙어 있습니다. "내려받을 수 있다"와 "마음대로 써도 된다"는 다릅니다.

<div style="display: grid; grid-template-columns: 1fr 1.25fr; column-gap: 1.5rem; align-items: start; font-size: 0.74em; margin-top: 0.5rem;">
<div>

| 확인할 것 | 예 |
|---|---|
| **상업적으로** 써도 되는가? | 허용 / 비상업적 용도만 |
| **고쳐서** 써도 되는가? | 허용 / 금지 |
| 고친 것을 **다시 나눠도** 되는가? | 자유 / 같은 라이선스를 유지해야 함 |
| **출처를 밝혀야** 하는가? | 대부분 필요 |
| **쓰면 안 되는 용도**가 있는가? | 모델 전용 라이선스에 흔합니다 |

</div>
<div>

| 갈래 | 성격 | 예 |
|---|---|---|
| 허용적 라이선스 | 출처만 밝히면 상업적 사용과 수정이 대체로 자유롭습니다 | MIT, Apache 2.0 |
| 같은 조건 유지 | 고쳐서 나눌 때 같은 라이선스로 공개해야 합니다 | GPL |
| 비상업 | 돈을 버는 용도로는 쓸 수 없습니다 | CC BY-NC |
| 모델 전용 라이선스 | 회사가 직접 만든 조건. 용도나 규모 제한이 붙기도 합니다 | 모델마다 다릅니다 |

</div>
</div>

- 헷갈리면 <span class="hl">라이선스 원문을 직접 읽습니다</span>. 요약이나 AI의 설명에 기대지 않습니다.

---
layout: prism
heading: "연습: 문제가 있는가"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음 세 상황에서 각각 문제가 있는지, 있다면 무엇인지 적어 보세요.

- (1) <span class="hl">비상업 라이선스</span>로 공개된 모델을 팀 프로젝트(수업 과제)에 썼습니다.

- (2) 같은 모델로 만든 앱에 <span class="hl">광고를 붙여</span> 공개했습니다.

- (3) <span class="hl">허용적 라이선스</span>의 모델을 썼는데, 발표 자료 어디에도 모델 이름을 적지 않았습니다.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 문제가 있는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">대체로 문제없습니다.</span> 수업 과제는 돈을 버는 용도가 아닙니다. 다만 라이선스 원문에서 연구와 교육 목적이 허용되는지 확인하고, 어떤 모델을 썼는지 밝힙니다.

- (2) <span class="hl">문제가 있습니다.</span> 앱 자체는 무료여도 광고로 수익을 얻는 것은 상업적 사용입니다.

- (3) <span class="hl">문제가 있습니다.</span> 허용적 라이선스도 대부분 <span class="hl">출처 표시</span>를 요구합니다. 그리고 이 과목의 규칙(2주차)은 어떤 도구를 썼는지 밝히도록 합니다.

<div class="sub-item">

라이선스는 2주차의 "AI가 틀리기 쉽고, 틀리면 대가가 큰" 내용의 대표적인 예입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">공개 모델과 비공개 모델</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">모델 허브와 모델 카드</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모델 허브</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모델 이름 읽기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모델 카드, 카드에 없는 것도 정보이다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">크기, 비용, 순위표</span></p>
  </div>

</div>

---
layout: prism
heading: 모델 허브와 모델 이름 읽기
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">모델 허브</span>는 공개된 모델이 모여 있는 곳입니다. <span class="hl">모델</span>(가중치, 파일, 설명서), <span class="hl">데이터셋</span>, 브라우저에서 바로 써 볼 수 있는 <span class="hl">데모</span>가 있습니다. 가장 널리 쓰이는 곳은 Hugging Face입니다.

- <span class="hl">앱 장터</span>와 닮았습니다. 누구나 올릴 수 있어 좋은 것과 그렇지 않은 것이 섞여 있습니다. 쓰기 전에 누가 만들었고 무엇을 하는 모델인지 확인합니다.

- 모델 이름에는 정보가 담겨 있습니다. 지어낸 예: `haneul-mini-3b-instruct-q4`

<div style="margin: 0.4rem auto 0 auto; width: 84%; font-size: 0.8em;">

| 부분 | 뜻 |
|---|---|
| `haneul-mini` | 모델 계열의 이름 |
| `3b` | 매개변수가 약 30억 개 (b는 billion, 10억) |
| `instruct` | 지시를 따르도록 **미세조정**한 판 (9주차). `chat`이라고 쓰기도 합니다 |
| `q4` | 가중치를 4비트로 **양자화**한 판 (3절) |

</div>

- 이름은 단서일 뿐입니다. 확실한 것은 <span class="hl">모델 카드</span>에 있습니다.

</div>

---
layout: prism
heading: 모델 카드
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">모델 카드</span>는 모델에 붙은 설명서입니다. 약 상자의 설명서, 식품 포장의 성분표와 같은 역할을 합니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 항목 | 알려 주는 것 | 왜 중요한가 |
|---|---|---|
| **용도** | 무엇에 쓰라고 만든 모델인가 | 만든 쪽이 시험해 본 쓰임새입니다 |
| **용도 밖** | 쓰면 안 되는 곳 | 만든 쪽이 책임지지 않겠다고 밝힌 쓰임새입니다 |
| **학습 데이터** | 무엇으로, 언제까지의 자료로 배웠는가 | 모델은 데이터의 거울 (6주차), 지식 기준 시점 (9주차) |
| **평가** | 어떤 시험에서 몇 점을 받았는가 | 3절에서 읽는 법을 다룹니다 |
| **한계와 치우침** | 알려진 약점 | 만든 쪽이 스스로 밝힌 문제입니다 |
| **라이선스** | 무엇이 허락되는가 | 1절 |

</div>

- 모델 카드는 <span class="hl">만든 쪽이 직접 쓰는</span> 문서입니다. 검증을 받도록 강제하는 곳은 없습니다.

---
layout: prism
heading: "Playground: 모델 카드 읽기"
---

<NotesPg :zoom="0.72"><ModelCardPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 카드에 없는 것도 정보이다
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 카드의 모습 | 읽는 법 |
|---|---|
| 학습 데이터가 "여러 공개 자료"라고만 적혀 있습니다 | 무엇으로 배웠는지 알 수 없습니다. 치우침을 짐작하기 어렵습니다 |
| 한계가 전혀 적혀 있지 않습니다 | 한계가 없다는 뜻이 아닙니다. 조사하지 않았거나 밝히지 않은 것입니다 |
| 평가 점수가 높은 것만 골라 적혀 있습니다 | 불리한 결과는 뺐을 수 있습니다 |
| 카드 자체가 비어 있습니다 | 중요한 일에는 쓰지 않습니다 |

</div>

- 데이터에도 같은 종류의 문서가 있습니다. 누가, 어떻게, 왜 모았는지를 적은 <span class="hl">데이터시트</span>입니다.

---
layout: prism
heading: "연습: 어느 모델을 고를까"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 팀 프로젝트에서 "강의 노트를 요약해 주는 도구"를 만들려고 공개 모델 두 개를 찾았습니다. 둘 다 성능은 비슷해 보입니다.

- <span class="hl">모델 A</span>: 용도, 학습 데이터, 한계, 라이선스가 모두 적혀 있습니다. 한계 항목에 "한국어 요약에서 고유 명사를 틀리는 경우가 있다"고 적혀 있습니다.

- <span class="hl">모델 B</span>: 평가 점수만 적혀 있습니다. 한계 항목이 없습니다.

- 어느 쪽을 고르겠습니까? 이유는 무엇입니까?

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 어느 모델을 고를까"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">모델 A</span>가 더 나은 선택입니다.

- A는 약점을 밝혔고 B는 밝히지 않았습니다. B에 약점이 없다는 뜻이 아닙니다. <span class="hl">알 수 없다</span>는 뜻입니다.

- A의 약점은 바로 쓸 수 있는 정보입니다. "고유 명사를 틀린다"는 것을 알면, 검증 방법에 <span class="hl">"요약의 이름과 용어를 원문과 대조한다"</span>를 넣을 수 있습니다.

- 약점을 밝히는 쪽이 더 믿을 만하다는 것은 사람에게도, 10주차의 프로젝트 평가 기준("한계를 솔직하게 밝힌 발표")에도 똑같이 적용됩니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">공개 모델과 비공개 모델</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모델 허브와 모델 카드</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">크기, 비용, 순위표</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">크기와 양자화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">큰 모델과 작은 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">벤치마크와 순위표 읽기</span></p>
  </div>

</div>

---
layout: prism
heading: 크기와 양자화
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 모델의 크기는 보통 <span class="hl">매개변수의 수</span>로 말합니다. 매개변수 하나를 저장하는 데 메모리가 필요하므로, 크기는 곧 <span class="hl">필요한 컴퓨터의 크기</span>입니다.

$$
\text{필요한 메모리} \approx \text{매개변수 수} \times \frac{\text{매개변수 하나의 비트 수}}{8}\ \text{바이트}
$$

- 매개변수 하나를 16비트로 저장하면 2바이트입니다. 매개변수가 70억 개인 모델은 <span class="hl">약 14GB</span>가 필요합니다.

- <span class="hl">양자화</span>는 가중치 하나를 더 적은 비트로 나타내는 것입니다. 16비트에서 4비트로 가면 크기가 4분의 1이 됩니다.

- 대가는 <span class="hl">정밀도</span>입니다. 성능이 조금 떨어지지만, 줄어든 크기에 비하면 작은 경우가 많습니다.

<div class="sub-item">

사진을 저장할 때 화질을 조금 낮추면 파일 크기가 크게 줄어들고, 눈으로 보기에는 거의 같습니다. 너무 낮추면 뭉개집니다.

</div>

</div>

---
layout: prism
heading: "Playground: 내 기기에 올라가는가"
---

<NotesPg :zoom="1.0"><SizePlay lang="ko" /></NotesPg>

---
layout: prism
heading: 큰 모델과 작은 모델
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="margin: 0rem auto 0 auto; width: 86%; font-size: 0.82em;">

| | 큰 모델 | 작은 모델 |
|---|---|---|
| 능력 | 어려운 추론, 긴 글, 넓은 지식에 강합니다 | 단순하고 범위가 좁은 일은 충분히 합니다 |
| 속도 | 느립니다 | 빠릅니다 |
| 비용과 전력 | 많이 듭니다 | 적게 듭니다 |
| 돌릴 곳 | 데이터센터 | 노트북, 휴대전화 |
| 내 데이터 | 대개 밖으로 보내야 합니다 | 기기 안에서 처리할 수 있습니다 |

</div>

- <span class="hl">가장 큰 모델이 언제나 정답은 아닙니다.</span> 맞춤법 고치기에 가장 큰 모델을 쓰는 것은 편의점에 가려고 버스를 빌리는 것과 같습니다.

- 좋은 선택은 <span class="hl">그 일을 해낼 수 있는 가장 작은 모델</span>입니다. 10주차의 "쓸모가 있는 가장 작은 것"과 같은 생각입니다.

- 전력도 중요합니다. 큰 모델을 학습시키고 돌리는 데는 전기가 많이 듭니다. (12주차)

</div>

---
layout: prism
heading: 벤치마크와 순위표 읽기
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- <span class="hl">벤치마크</span>는 모델을 비교하려고 만든 표준 시험이고, <span class="hl">순위표</span>는 그 점수로 모델을 줄 세운 표입니다. 6주차의 시험 데이터와 같은 역할입니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 질문 | 왜 물어야 하는가 |
|---|---|
| **무엇을** 잰 시험인가? | 수학 문제 풀이 점수가 높다고 한국어 요약을 잘하는 것은 아닙니다 |
| 시험 문제가 **학습 데이터에 들어가지 않았는가?** | 공개된 시험 문제는 다음 모델의 학습 데이터에 섞여 들어갑니다. **데이터 오염**입니다 |
| **누가** 쟀는가? | 만든 곳이 직접 잰 점수와 제3자가 잰 점수는 무게가 다릅니다 |
| 점수 차이가 **의미 있는 크기인가?** | 71점과 72점의 차이는 다시 재면 뒤집힐 수 있습니다 |
| **내가 하려는 일**과 얼마나 닮았는가? | 가장 중요한 질문입니다 |

</div>

- 시험 문제를 미리 본 학생의 점수는 실력이 아닙니다 (6주차). 모델도 마찬가지입니다.

- <span class="hl">굿하트의 법칙</span>: 측정값이 목표가 되면 더는 좋은 측정값이 아닙니다. 시험에 맞춘 모델은 시험 점수만 오를 수 있습니다.

</div>

---
layout: prism
heading: "연습: 순위표 1위"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 팀 프로젝트에 쓸 모델을 고르려고 순위표를 보았습니다. 모델 <span class="hl">X가 종합 1위</span>, 모델 <span class="hl">Y가 5위</span>입니다.

- 우리 프로젝트는 <span class="hl">"한국어 강의 노트에서 퀴즈 만들기"</span>입니다.

- 순위표만 보고 X를 고르면 될까요?

- 고르기 전에 <span class="hl">직접 해 볼 수 있는 것</span>을 적어 보세요.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 순위표 1위"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 순위표만으로는 정할 수 없습니다. 종합 순위는 여러 시험의 평균이고, 그 시험이 <span class="hl">한국어</span>를, <span class="hl">퀴즈 만들기</span>를 재는지 알 수 없습니다. X가 우리의 조건(무료 범위, 라이선스, 크기)에 맞는지도 확인해야 합니다.

- 직접 해 볼 수 있는 것:
  - 강의 노트의 한 절을 고릅니다.
  - X와 Y에게 <span class="hl">같은 프롬프트</span>로 퀴즈를 만들게 합니다. 각각 두세 번 실행합니다.
  - 결과를 강의 노트와 대조해 틀린 문제와 모호한 문제를 셉니다.
  - 오류가 적은 쪽을 고릅니다.

- 이것이 <span class="hl">우리만의 작은 벤치마크</span>입니다. 열 문제뿐이어도 우리 과제와 똑같은 시험이므로, 순위표의 수천 문제보다 더 많은 것을 알려 줍니다. 이 기록은 그대로 프로젝트의 검증 기록에 넣습니다.

</div>

---
layout: prism
heading: 모델을 고르는 순서
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 먼저 <span class="hl">해야 할 일</span>을 정합니다. (10주차의 명세)

- <span class="hl">조건</span>을 확인합니다. 무료 범위, 라이선스, 데이터를 밖으로 보내도 되는가, 쓸 수 있는 컴퓨터.

- 조건에 맞는 후보를 두세 개 고릅니다. <span class="hl">모델 카드를 읽습니다.</span>

- <span class="hl">내 과제로 직접 시험해 봅니다.</span>

- 그 일을 해내는 것 가운데 <span class="hl">가장 작고 쓰기 쉬운 것</span>을 고릅니다.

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

- 모델은 구조, 학습 데이터, 학습 방법, <span class="hl">가중치</span>로 이루어집니다. 공개에는 <span class="hl">여러 단계</span>가 있고, "공개 모델"은 대부분 가중치만 공개한 것입니다.

- 모델은 <span class="hl">라이선스</span>가 허락하는 범위에서만 쓸 수 있습니다.

- <span class="hl">모델 허브</span>에는 모델, 데이터셋, 데모가 모여 있습니다. <span class="hl">모델 카드</span>에서 용도, 용도 밖, 학습 데이터, 평가, 한계, 라이선스를 읽습니다. <span class="hl">카드에 없는 것도 정보입니다.</span>

- 크기는 매개변수의 수이고, <span class="hl">양자화</span>로 줄입니다. <span class="hl">그 일을 해내는 가장 작은 모델</span>이 좋은 선택입니다.

- <span class="hl">순위표</span>를 읽을 때는 무엇을 쟀는지, 문제가 새지 않았는지, 누가 쟀는지, 내 과제와 닮았는지를 묻습니다. 가장 믿을 만한 시험은 <span class="hl">내 과제로 직접 해 보는 것</span>입니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">11주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 공개 모델 써 보기</p>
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

- 모델 허브(Hugging Face의 Models, Spaces)에서 <span class="hl">데모</span>를 찾아 써 봅니다.

- 무료 노트북 환경(Google Colab)에서 <span class="hl">작은 공개 모델</span>을 직접 실행합니다.

- <span class="hl">모델 카드</span>를 읽고 용도, 한계, 라이선스를 정리합니다.

- 프로젝트 도구를 <span class="hl">내 과제로 직접 시험해</span> 고릅니다. 2인 1조 (활동 4는 프로젝트 팀). 노트북과 Google 계정이 필요합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 15분 | 1. 모델 허브 둘러보기와 데모 써 보기 |
| 20분 | 2. 작은 모델을 직접 실행하기 |
| 15분 | 3. 모델 카드 읽고 요약하기 |
| 15분 | 4. 프로젝트 도구를 직접 시험해 고르기 |
| 5분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: "활동 1: 모델 허브와 데모 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- Hugging Face의 Models를 엽니다. 모델을 <span class="hl">작업별로</span>(번역, 요약, 이미지 분류, 음성 인식), <span class="hl">언어별로</span> 거르는 방법을 찾습니다. 한국어를 지원하는 모델은 몇 개입니까?

- Spaces에서 아래 낱말로 검색해 상태가 "Running"인 <span class="hl">데모 세 개</span>를 골라 써 봅니다.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 데모 | 검색어 | 해 볼 것 |
|---|---|---|
| 번역 | translation | 이번 주 한국어 강의 노트의 한 문장을 영어로 옮깁니다. 영어판 노트와 비교합니다 |
| 요약 | summarization | 강의 노트의 한 문단을 넣습니다. 빠지거나 틀린 것이 있습니까? |
| 이미지 분류 | image classification | 책상 위 물건의 사진을 넣습니다. 6주차에 만든 분류기와 무엇이 다릅니까? |

</div>

- 데모마다 <span class="hl">잘한 점 하나와 틀린 점 하나</span>를 적습니다. 지금까지 쓴 대화형 AI 서비스와 무엇이 다른지 한 문장으로 적습니다.

<div class="sub-item">

데모 페이지는 누구나 만들어 올릴 수 있습니다. 개인정보나 민감한 자료를 넣지 않습니다.

</div>

</div>

---
layout: prism
heading: "활동 2: 작은 모델을 직접 실행하기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- 새 코드를 쓰지 않습니다. 두 칸을 Google Colab의 새 노트북에 붙여 넣고 <span class="hl">차례로 실행합니다</span>.

```python
# 칸 1: 모델 내려받기
from transformers import pipeline
pipe = pipeline("text-generation", model="HuggingFaceTB/SmolLM2-360M-Instruct")

# 칸 2: 문장을 넣고 답 받기
messages = [{"role": "user", "content": "Explain what a neuron is in two sentences."}]
out = pipe(messages, max_new_tokens=100)
print(out[0]["generated_text"][-1]["content"])
```

- <span class="hl">입력 문장을 직접 고쳐</span> 다시 실행합니다. 입력 세 개를 시험하고, 그 가운데 하나는 <span class="hl">한국어</span>로 합니다.

- 적습니다. 내려받은 모델의 크기는 얼마이고, 매개변수 × 비트 ÷ 8과 맞습니까? 답이 나오는 데 얼마나 걸렸습니까? 품질은 대화형 AI 서비스와 비교해 어떻습니까?

<div class="sub-item">

이 모델은 빌린 컴퓨터 안에서 돌았습니다. 입력한 문장은 모델을 만든 회사로 가지 않았습니다. 실행되지 않으면 오류 메시지를 그대로 복사합니다.

</div>

</div>

---
layout: prism
heading: "활동 3: 모델 카드 읽고 요약하기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 활동 2에서 실행한 모델의 <span class="hl">모델 카드</span>를 엽니다.

- 각각 한두 문장으로 요약합니다. 용도, 용도 밖, 학습 데이터, 평가, 한계와 치우침, 라이선스. 카드에 적혀 있지 않은 항목은 <span class="hl">"적혀 있지 않음"</span>이라고 씁니다.

- 두 질문에 답합니다.
  - 이 모델을 팀 프로젝트(수업 과제)에 써도 됩니까? 어느 항목이 그 답을 뒷받침합니까?
  - <span class="hl">이 카드에 없어서 아쉬운 정보</span>는 무엇입니까?

- 카드를 AI에게 번역하거나 요약하게 해도 됩니다. 다만 <span class="hl">라이선스 항목은 원문을 직접 확인합니다</span>.

---
layout: prism
heading: "활동 4: 프로젝트 도구 고르기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- <span class="hl">프로젝트 팀</span>끼리 모여 화요일 연습의 방법을 우리 프로젝트에 적용합니다.
  - 프로젝트에서 AI가 맡을 일 <span class="hl">하나</span>를 정합니다 (예: 강의 노트에서 퀴즈 만들기).
  - 그 일의 <span class="hl">시험 입력 세 개</span>를 준비합니다. 실제로 쓸 자료에서 고릅니다.
  - 후보 도구 <span class="hl">두 개</span>에 같은 프롬프트로 시험합니다. 각각 두 번씩 실행합니다.
  - 결과를 원자료와 대조해 표를 채웁니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.78em;">

| 시험 입력 | 도구 A: 틀린 곳 / 모호한 곳 | 도구 B: 틀린 곳 / 모호한 곳 |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

</div>

- 어느 도구를 쓸지 정하고 이유를 한 문장으로 적습니다. 무료 범위와 이용 조건도 함께 확인합니다. 이 표는 프로젝트의 <span class="hl">검증 기록</span>에 넣습니다.

</div>

---
layout: prism
heading: 제출물
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">데모 체험 기록</span>: 데모 세 개 각각의 잘한 점과 틀린 점, 한 조에 하나

- <span class="hl">모델 카드 요약표</span>와 두 질문의 답, 한 조에 하나

- <span class="hl">도구 비교표</span>와 고른 이유, 프로젝트 팀에 하나

- <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 직접 돌려 본 작은 모델과 대화형 AI 서비스의 차이는 어디서 가장 크게 느껴졌습니까?
  - 모델 카드를 읽기 전과 후에, 그 모델에 대한 생각이 달라졌습니까?
  - 우리 프로젝트에 가장 큰 모델이 꼭 필요합니까?

---
layout: prism
heading: 정리와 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주: "공개"에는 <span class="hl">여러 단계</span>가 있습니다. <span class="hl">라이선스</span>는 무엇이 허락되는지를, <span class="hl">모델 카드</span>는 모델이 무엇에 쓰는 것인지를 말해 줍니다. 순위표는 출발점일 뿐입니다. <span class="hl">내 과제로 직접 시험합니다.</span>

- 실습에서는 데모를 써 보고, 작은 공개 모델을 직접 실행하고, 모델 카드를 읽고, 프로젝트 도구를 직접 시험해 골랐습니다.

- <span class="hl">다음 주 (12주차)</span>: 한계와 책임
  - A회차: 무엇이 잘못될 수 있는가, 기계는 이해하는가, 무엇을 맡길 것인가
  - B회차: 에이전트와 자동화
  - 팀 프로젝트: 기능을 더하고 검증을 시작합니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
