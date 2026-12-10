---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 2 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-2/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">2주차: 대학에서 AI 잘 쓰기</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span class="text-gray-900 dark:text-gray-100">대학에서 AI 잘 쓰기</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI는 어떻게 답하는가</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI와 함께 배우기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정직하게 쓰기</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 좋은 질문 만들기와 환각 찾기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">질문 고쳐 쓰기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">환각 찾기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">첫 AI 사용 명세</p>
  </div>
</div>

---
layout: prism
heading: 1주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">지능</span>은 상황을 파악하고 목표에 알맞은 행동을 고르는 능력입니다.

- <span class="hl">AI ⊃ 기계학습 ⊃ 딥러닝</span>. 오늘날의 생성형 AI는 대부분 딥러닝으로 만듭니다.

- <span class="hl">AI융합</span>은 AI와 분야 지식을 결합합니다. AI는 도구이고, 문제는 분야에 있습니다.

- 실습에서 두 AI 도구는 같은 질문에 <span class="hl">다르게</span> 답했습니다. 오늘은 왜 그런지, 그래서 어떻게 해야 하는지를 다룹니다.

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

- 대화형 AI는 답을 <span class="hl">알고</span> 말할까요, 아니면 <span class="hl">그럴듯하게</span> 말할까요?

- AI에게 물으면 과제가 빨리 끝납니다. 그런데 그것이 왜 <span class="hl">배움</span>에는 문제가 될 수 있을까요?

- 어디까지가 도움을 받은 것이고, 어디부터가 <span class="hl">내 것이 아닌</span> 것일까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI는 어떻게 답하는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">다음에 올 말 예측하기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">그럴듯함과 사실은 다르다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">검증하는 습관</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI와 함께 배우기</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정직하게 쓰기</span></p>
  </div>

</div>

---
layout: prism
heading: 다음에 올 말 예측하기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 대화형 AI의 중심에는 <span class="hl">거대 언어 모델(LLM)</span>이 있습니다.

- 언어 모델이 하는 일은 하나입니다. <span class="hl">지금까지의 글을 읽고, 다음에 올 말을 예측합니다.</span>
  - "하늘이 맑고 햇살이" 다음에는 "따뜻하다", "밝다", "눈부시다"가 자연스럽고, "짜다"는 어울리지 않습니다.
  - 모델은 다음에 올 수 있는 모든 낱말에 <span class="hl">확률</span>을 매깁니다.

- 이 예측을 되풀이해 답 전체를 만듭니다.
  - 질문을 읽고 다음 낱말 하나를 고릅니다. 그 낱말을 글 끝에 붙입니다.
  - 길어진 글을 읽고 그다음 낱말을 고릅니다. 끝날 때까지 되풀이합니다.

- 모델이 다루는 단위는 <span class="hl">토큰</span>입니다. 낱말이거나 낱말의 조각입니다. 여기서는 그냥 "낱말"이라고 하겠습니다.

</div>

---
layout: prism
heading: 다음에 올 말 예측하기 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 휴대전화 자판의 <span class="hl">다음 단어 추천</span>을 떠올려 봅시다. 추천된 단어만 계속 누르면 그럴듯한 문장이 만들어집니다.

- 언어 모델은 이 기능을 엄청난 양의 글로 학습시킨 것입니다. 그래서 한 문장이 아니라 문서 전체의 흐름을 고려합니다.

- 이 능력은 어디서 올까요?
  - 모델은 방대한 책, 웹 페이지, 코드에서 "빠진 낱말 맞히기"를 수없이 되풀이하며 배웠습니다.
  - 다음 낱말을 잘 맞히려면 문법, 사실, 문서의 형식, 나아가 논증의 흐름까지 어느 정도 담아야 합니다.

- 다음 낱말을 예측하도록만 학습한 모델이 <span class="hl">번역하고, 요약하고, 설명할 수 있는</span> 이유입니다. 자세한 내용은 9주차에 다룹니다.

---
layout: prism
heading: "Playground: 다음 말 고르기"
---

<NotesPg :zoom="0.85"><NextWordPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 그럴듯함과 사실은 다르다
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 모델이 고르는 기준은 "이것이 사실인가"가 아니라 <span class="hl">"여기에 나올 법한가"</span>입니다.
  - 대부분은 나올 법한 말과 사실인 말이 일치합니다. 글에서 자주, 일관되게 말해지는 사실은 확률이 높기 때문입니다.
  - 그러나 둘이 어긋나는 경우가 있습니다. 이때 모델은 <span class="hl">그럴듯하지만 틀린 내용</span>을 자신 있는 말투로 내놓습니다.

- 이것을 <span class="hl">환각</span>이라고 합니다.

- 환각의 특징:
  - 말투로는 구별할 수 없습니다. 맞는 답과 틀린 답이 똑같이 유창합니다.
  - 형식이 완벽할수록 속기 쉽습니다. 저자, 연도, 제목을 갖춘 참고문헌이 처음부터 끝까지 지어낸 것일 수 있습니다.
  - "모른다"고 하는 것보다 무언가를 말하는 것이 더 "나올 법한" 경우가 많습니다.

</div>

---
layout: prism
heading: "연습: 시드니인가 캔버라인가"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Playground의 첫 문장 "오스트레일리아의 수도는"에서, 틀린 답 <span class="hl">"시드니"</span>의 확률이 맞는 답 <span class="hl">"캔버라"</span>보다 높게 설정되어 있습니다.

- <span class="hl">다음 말 예측</span>으로 학습한 모델에서 왜 이런 일이 생길 수 있는지 설명해 보세요.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 시드니인가 캔버라인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델은 어떤 낱말들이 <span class="hl">자주 함께 나오는지</span>를 배웁니다. 오스트레일리아에 관한 글에서는 가장 크고 유명한 도시인 시드니가 캔버라보다 훨씬 자주 나옵니다.

- "오스트레일리아"와 "시드니"가 강하게 묶여 있으면, "오스트레일리아의 수도는" 다음에도 시드니의 확률이 올라갈 수 있습니다.

- 그러므로 <span class="hl">자주 함께 나온다는 것</span>과 <span class="hl">그 문장이 사실이라는 것</span>은 다릅니다.

<div class="sub-item">

실제 모델은 이렇게 널리 알려진 사실은 대부분 맞힙니다. Playground의 확률은 원리를 보이려고 지어낸 값입니다. 이런 일이 실제로 생기는 곳은 글에 드물게 나오는 사실, 비슷한 것과 헷갈리기 쉬운 사실입니다.

</div>

---
layout: prism
heading: 언제 특히 조심해야 하는가
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 조심할 것 | 이유 |
|---|---|
| 참고문헌, 인용문, 링크 | 형식은 흉내 내기 쉽고, 모델은 그것이 실제로 있는지 확인하지 않습니다 |
| 숫자, 날짜, 통계 | 비슷해 보이는 값이 많아 섞이기 쉽습니다 |
| 최근 사건 | 모델의 학습은 어느 시점에서 끝납니다 |
| 덜 알려진 사람, 장소, 사건 | 학습한 글에 드물게 나옵니다 |
| 긴 계산, 여러 단계의 추론 | 중간에 한 번 틀리면 그 뒤가 모두 틀립니다 |

</div>

- 비교적 믿을 만한 것: <span class="hl">널리 알려진 개념</span>의 설명, <span class="hl">내가 준 글</span>을 다듬거나 요약하는 일, 아이디어 내기.

- 웹을 검색하거나 내가 올린 자료를 읽고 답하는 도구도 있습니다. 오류가 줄지만 없어지지는 않습니다.

---
layout: prism
heading: 검증하는 습관
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 이 과목의 모든 실습에는 <span class="hl">"AI가 틀린 곳 하나 찾기"</span>가 있습니다. 다음 세 단계를 습관으로 만드세요.

- <span class="hl">원문을 확인합니다.</span> AI가 출처를 주면 열어 봅니다. 실제로 있습니까? 정말 그렇게 말합니까?

- <span class="hl">다른 길로 확인합니다.</span> 강의 노트나 믿을 만한 기관의 자료와 비교합니다. 다른 AI 도구에 같은 질문을 하고 답이 갈리는 곳을 찾는 것도 도움이 됩니다.

- <span class="hl">내가 아는 것과 비교합니다.</span> 잘 아는 주제에서 AI가 얼마나 자주 틀리는지 보면, 모르는 주제에서 얼마나 의심해야 할지 감이 생깁니다.

<div class="sub-item">

AI에게 "확실해?"라고 되묻는 것은 검증이 아닙니다. 근거도 같은 방식으로 만들어지므로 지어낼 수 있습니다. 검증은 <b>AI 바깥의 자료</b>로 해야 합니다.

</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI는 어떻게 답하는가</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI와 함께 배우기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">수행과 학습은 다르다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">답을 받기와 설명을 받기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">AI의 네 가지 역할</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정직하게 쓰기</span></p>
  </div>

</div>

---
layout: prism
heading: 수행과 학습은 다르다
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">수행</span>: 지금 이 과제를 얼마나 잘 해냈는가. <span class="hl">학습</span>: 나중에, 도움 없이, 다른 문제에서도 할 수 있는가.

- 둘은 늘 함께 움직이지 않습니다. 수행을 올려 주는 도움이 학습을 떨어뜨릴 수 있습니다.

<div style="margin: 0.7rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 조건 (고등학생 약 1,000명, 수학 연습) | 연습 때 점수 | AI 없이 본 시험 |
|---|---|---|
| AI 없이 연습 | 기준 | 기준 |
| 일반 대화형 AI | 기준보다 48% 높음 | 기준보다 17% 낮음 |
| 답 대신 힌트를 주도록 만든 AI 튜터 | 기준보다 높음 | 해로운 효과가 대부분 사라짐 |

</div>

- 문제는 AI 자체가 아니라 <span class="hl">쓰는 방식</span>입니다. 연습 때 점수가 높다는 것은 "나는 할 수 있다"는 증거가 아닙니다.

<div class="sub-item">

Bastani et al. (2025), <i>PNAS</i>

</div>

</div>

---
layout: prism
heading: "왜 그런가: 어려움이 배움을 만든다"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">인출 연습</span>: 배운 것을 보지 않고 떠올리는 것이 다시 읽는 것보다 장기 기억에 효과적입니다.
  - AI에게 바로 답을 받으면 떠올릴 기회가 사라집니다.

- <span class="hl">바람직한 어려움</span>: 그 순간에는 느리고 힘들게 느껴지는 연습이 길게 보면 더 많이 남습니다.
  - 막혀서 고민하는 시간은 버리는 시간이 아닙니다. 배움이 일어나는 시간입니다.

- <span class="hl">유창성 착각</span>: 잘 쓰인 설명을 읽으면 "이해했다"는 느낌이 듭니다. 그러나 읽고 이해하는 것과 스스로 할 수 있는 것은 다릅니다.
  - AI의 설명은 특히 매끄러워서 이 착각이 더 쉽게 생깁니다.

<div class="sub-item">

헬스장에서 다른 사람이 바벨을 대신 들어 주면, 바벨은 올라가지만 내 근육은 자라지 않습니다. AI는 대신 들어 주는 사람이 될 수도, 자세를 봐 주는 트레이너가 될 수도 있습니다.

</div>

</div>

---
layout: prism
heading: 답을 받기와 설명을 받기
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 같은 도구도 질문을 바꾸면 다른 역할을 합니다.

<div style="margin: 0.7rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 배움을 대신하는 질문 | 배움을 돕는 질문 |
|---|---|
| "이 문제 풀어 줘." | "내 풀이에서 처음 틀린 줄이 어디인지만 알려 줘. 답은 말하지 마." |
| "이 글 요약해 줘." | "내 요약을 원문과 비교해서 빠뜨린 것을 알려 줘." |
| "보고서 써 줘." | "내 개요에서 논리의 빈틈을 질문 세 개로 짚어 줘." |
| "이 개념 설명해 줘." (읽고 끝) | "내가 이 개념을 설명할게. 틀린 곳을 짚어 줘." |
| "시험에 나올 것 정리해 줘." | "이 자료로 문제 다섯 개를 내 줘. 내가 답한 뒤에 채점해 줘." |

</div>

- 오른쪽 질문의 공통점: <span class="hl">생각은 내가 하고</span>, AI는 확인하고 되묻습니다.

---
layout: prism
heading: AI의 네 가지 역할
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.82em;">

| 역할 | 하는 일 | 배움에 미치는 영향 |
|---|---|---|
| **튜터** | 힌트를 주고, 단계별로 질문합니다 | 도움이 됩니다 |
| **연습 상대** | 문제를 내고, 내 설명을 들어 줍니다 | 도움이 됩니다 |
| **검토자** | 내가 만든 것의 오류와 빈틈을 찾습니다 | 도움이 됩니다 |
| **대리인** | 결과물을 대신 만들어 줍니다 | 그 과제에서 배울 기회가 사라집니다 |

</div>

- AI를 대리인으로 쓰는 것이 늘 나쁜 것은 아닙니다. <span class="hl">과제의 목적이 배움이 아닐 때</span>는 합리적인 선택입니다.
  - 예: 이미 할 줄 아는 반복 작업, 학습 목표와 관계없는 서식 정리

- 기준은 하나입니다. <span class="hl">"이 과제가 나에게 가르치려는 것이 무엇인가?"</span> 그 부분은 직접 합니다.

---
layout: prism
heading: "연습: 돕는가, 대신하는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 다음 다섯 가지 쓰임을 <span class="hl">"배움을 돕는다"</span>와 <span class="hl">"배움을 대신한다"</span>로 나눠 보세요. 상황에 따라 다르면 어떤 상황인지 적습니다.

- (1) 프로그래밍 과제의 오류 메시지를 붙여 넣고 "고쳐 줘"라고 합니다.

- (2) 내가 영어로 쓴 문단을 주고 "문법을 고치고, 고친 곳마다 이유를 설명해 줘"라고 합니다.

- (3) 수학 문제에서 막혀 "바로 다음 단계의 힌트만 줘"라고 합니다.

- (4) 읽기 과제를 읽지 않고 "세 줄로 요약해 줘"라고 합니다.

- (5) 발표 슬라이드의 글자 크기와 정렬을 맞춰 달라고 합니다.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: 돕는가, 대신하는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- (1) <span class="hl">대신합니다.</span> 오류를 읽고 원인을 찾는 것이 프로그래밍 과제의 핵심입니다. "이 오류가 무슨 뜻인지 설명해 줘. 고치는 건 내가 할게"로 바꾸면 돕는 쓰임이 됩니다.

- (2) <span class="hl">돕습니다.</span> 글은 내가 썼고, 이유를 읽으며 배웁니다. 이유를 읽지 않고 결과만 붙여 넣으면 대신하는 쓰임이 됩니다.

- (3) <span class="hl">돕습니다.</span> 먼저 시도했고, 최소한의 도움만 받았습니다.

- (4) <span class="hl">대신합니다.</span> 읽기 과제의 목적은 읽으면서 생각하는 것입니다. 먼저 읽고, 직접 요약한 뒤 비교하면 돕는 쓰임이 됩니다.

- (5) <span class="hl">상황에 따라 다릅니다.</span> 발표 내용이 학습 목표인 수업에서는 서식을 맡겨도 됩니다. 슬라이드 디자인을 가르치는 수업이라면 직접 해야 합니다.

</div>

---
layout: prism
heading: 스스로 점검하기
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI의 도움으로 무언가를 끝냈다면 세 가지를 물어봅니다.

- <span class="hl">AI 없이 다시 할 수 있는가?</span> 창을 닫고 빈 종이에 핵심을 적어 봅니다.

- <span class="hl">다른 사람에게 설명할 수 있는가?</span> 옆 사람에게 1분 동안 설명해 봅니다.

- <span class="hl">AI의 답에서 틀린 곳을 찾을 수 있는가?</span> 찾을 수 없다면 아직 그 내용을 충분히 알지 못하는 것입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI는 어떻게 답하는가</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI와 함께 배우기</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정직하게 쓰기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">과제는 무엇을 확인하려는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">이 과목의 AI 사용 규칙</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">인용하는 법, 입력하면 안 되는 것</span></p>
  </div>

</div>

---
layout: prism
heading: 과제는 무엇을 확인하려는가
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- AI를 쓰는 것 자체가 부정행위는 아닙니다. 문제는 <span class="hl">쓰고도 밝히지 않는 것</span>과 <span class="hl">허용되지 않은 곳에 쓰는 것</span>입니다.

- 과제와 시험은 <span class="hl">제출한 사람이 그 일을 할 수 있다는 증거</span>를 얻으려는 것입니다. 그래서 결과물만큼이나 누가, 어떤 도움을 받아 만들었는지가 중요합니다.

- <span class="hl">표절</span>은 다른 사람의 글이나 생각을 자기 것처럼 내놓는 일입니다. AI가 쓴 글을 내가 썼다고 내는 것도 같은 문제입니다.

- 무엇이 허용되는지는 <span class="hl">수업마다 다릅니다</span>. 강의계획서와 과제 안내를 확인합니다. 아무 말이 없으면 쓰기 <span class="hl">전에</span> 교수자에게 물어봅니다.

- 제출한 AI 생성 내용의 <span class="hl">오류에 대한 책임은 제출한 사람</span>에게 있습니다. "AI가 그렇게 말했다"는 이유가 되지 않습니다.

</div>

---
layout: prism
heading: 이 과목의 AI 사용 규칙
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.82em;">

| 활동 | AI 사용 | 조건 |
|---|---|---|
| 목요일 실습 | 전제로 합니다 | 제출물에 **AI 사용 명세**를 붙입니다 |
| 팀 프로젝트 | 권장합니다 | 제작 과정과 검증 기록을 함께 냅니다 |
| 강의 노트 공부, 복습 | 자유 | "배움을 돕는" 쓰임을 권합니다 |
| 중간고사 | 쓸 수 없습니다 | 강의 노트 범위에서 출제합니다 |

</div>

- 제출하는 모든 것에 적용하는 원칙:
  - <span class="hl">밝힌다.</span> 어떤 도구를 무엇에 썼는지 적습니다.
  - <span class="hl">확인한다.</span> 사실은 AI 바깥의 자료로 확인합니다.
  - <span class="hl">책임진다.</span> 제출한 것은 모두 직접 설명할 수 있어야 합니다.

---
layout: prism
heading: AI 사용 명세
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 제출물 끝에 서너 줄로 적습니다. 길 필요는 없지만 <span class="hl">구체적</span>이어야 합니다.

<div style="margin: 0.7rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 항목 | 적을 내용 | 예 |
|---|---|---|
| **도구** | 사용한 도구의 이름 | 대화형 AI 도구 A |
| **용도** | 무엇에 썼는가 | 내가 쓴 영어 문단의 문법 교정과 고친 이유 설명 |
| **내가 한 일** | 결과를 어떻게 확인하고 고쳤는가 | 제안 6개 가운데 4개를 받아들였고, 뜻이 바뀐 2개는 원래 문장을 유지 |
| **발견한 오류** | AI가 틀렸거나 모호했던 것 | Hebb 규칙이 1959년에 발표되었다고 했으나, 강의 노트에서 1949년임을 확인 |

</div>

- 좋지 않은 명세: <span class="hl">"AI를 참고했습니다."</span> 무엇을 어떻게 썼는지 알 수 없습니다.

---
layout: prism
heading: 인용하는 법, 입력하면 안 되는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- AI는 <span class="hl">출처가 아니라 도구</span>입니다.
  - AI에게서 어떤 사실을 알았다면, <span class="hl">원 출처</span>를 찾아 읽고 그것을 인용합니다.
  - 원 출처를 찾을 수 없는 사실은 쓰지 않습니다. 지어낸 것일 수 있습니다.
  - AI가 알려 준 참고문헌은 <span class="hl">직접 열어 본 것만</span> 목록에 넣습니다.

- 대화형 AI에 입력한 내용은 서비스 회사의 서버로 전송됩니다. <span class="hl">입력하지 않는 것</span>:
  - 주민등록번호, 주소, 전화번호, 계좌 정보 같은 개인정보 (내 것이든 남의 것이든)
  - 비밀번호, 인증 번호
  - 다른 사람의 공개되지 않은 글이나 과제, 연구실이나 회사의 비공개 자료
  - 시험 문제처럼 수업 밖으로 나가면 안 되는 자료

</div>

---
layout: prism
heading: "연습: 무엇이 문제인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 각 상황에서 <span class="hl">무엇이 문제인지</span>와 <span class="hl">대신 어떻게 해야 하는지</span>를 적어 보세요.

- (1) AI가 알려 준 논문 세 편을 보고서의 참고문헌에 넣었습니다. 열어 보지는 않았습니다.

- (2) 조별 과제에서 친구가 쓴 초안을 통째로 AI에 붙여 넣고 다듬어 달라고 했습니다.

- (3) 과제 안내에 AI에 관한 말이 없어서, AI를 쓰고도 밝히지 않았습니다.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 무엇이 문제인가"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">그 논문이 없을 수 있습니다.</span> 있더라도 그런 내용이 아닐 수 있습니다. 하나씩 찾아 열어 보고, 확인한 것만 넣습니다.

- (2) <span class="hl">친구의 공개되지 않은 글을 동의 없이 외부 서비스로 보냈습니다.</span> 먼저 친구에게 묻고, 조 안에서 규칙을 정합니다.

- (3) <span class="hl">말이 없다고 허용된 것은 아닙니다.</span> 쓰기 전에 교수자에게 묻고, 썼다면 명세를 붙입니다.

<div class="sub-item">

밝혀서 문제가 되는 경우보다 숨겨서 문제가 되는 경우가 훨씬 많습니다.

</div>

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

- 언어 모델은 <span class="hl">다음 낱말을 예측</span>하기를 되풀이해 답을 만듭니다. 고르는 기준은 사실 여부가 아니라 그럴듯함입니다. 둘이 어긋날 때 <span class="hl">환각</span>이 생깁니다.

- 환각은 말투로 알아챌 수 없습니다. AI에게 되묻지 말고 <span class="hl">AI 바깥의 자료</span>로 검증합니다.

- <span class="hl">수행</span>과 <span class="hl">학습</span>은 다릅니다. 떠올리고, 막히고, 고민하는 것이 배움을 만듭니다.

- AI를 <span class="hl">튜터, 연습 상대, 검토자</span>로 쓰고, 과제가 가르치려는 핵심은 직접 합니다.

- 이 과목에서는 세 원칙을 따릅니다. <span class="hl">밝힌다, 확인한다, 책임진다</span>. AI는 출처가 아니라 도구입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">2주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 좋은 질문 만들기와 환각 찾기</p>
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

- 질문에 <span class="hl">맥락, 목표, 형식, 제약</span>을 넣으면 답이 어떻게 달라지는지 직접 확인합니다.

- 잘 아는 주제에서 AI의 <span class="hl">틀린 답을 찾고</span>, AI 바깥의 자료로 확인합니다.

- 첫 <span class="hl">AI 사용 명세</span>를 씁니다.

- 1주차에 가입한 두 도구로, 2인 1조로 진행합니다. Claude를 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 10분 | 실습 목표 안내, 시연 |
| 20분 | 1. 질문 고쳐 쓰기 |
| 25분 | 2. 환각 찾기 |
| 10분 | 결과 공유 |
| 10분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: 좋은 질문의 네 요소
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 요소 | 묻는 것 | 예 |
|---|---|---|
| **맥락** | 나는 누구이고 어떤 상황인가 | "AI 전공 1학년이고, 고등학교 수학까지 배웠어." |
| **목표** | 무엇을 얻고 싶은가 | "뉴런이 신호를 전달하는 과정을 이해하고 싶어." |
| **형식** | 어떤 모양의 답을 원하는가 | "다섯 문장 이내로, 비유 하나를 넣어서." |
| **제약** | 지켜야 할 것, 하지 말아야 할 것 | "전문 용어는 처음 나올 때 풀이해 줘. 모르면 모른다고 해 줘." |

</div>

- 좋지 않은 질문은 이 네 가지를 모두 모델의 짐작에 맡깁니다.

- 9주차에 이 네 요소가 <span class="hl">왜</span> 효과가 있는지를 다시 다룹니다.

---
layout: prism
heading: "활동 1: 질문 고쳐 쓰기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- "좋지 않은 질문" 가운데 하나를 고릅니다.
  - "인공지능에 대해 설명해 줘." / "공부 계획을 짜 줘." / "영어 잘하는 법을 알려 줘."

- 그대로 입력하고 답을 저장합니다.

- <span class="hl">네 요소</span>를 넣어 질문을 고쳐 씁니다. 짝과 이야기하며 요소를 하나씩 더합니다.

- 고친 질문을 <span class="hl">새 대화</span>에 입력하고 답을 저장합니다. 두 답의 차이를 세 가지 적습니다.

- 고친 질문을 비교용 도구에도 입력해, 두 도구의 답이 어디서 갈리는지 봅니다.

<div class="sub-item">

왜 새 대화입니까? 한 대화 안에서는 앞의 내용이 뒤의 답에 영향을 줍니다.

</div>

</div>

---
layout: prism
heading: "활동 2: 환각 찾기 (25분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">잘 아는 주제</span>를 고릅니다. 출신 고등학교, 사는 동네, 좋아하는 가수나 선수, 취미.

- 구체적인 사실을 묻는 질문 다섯 개를 씁니다. 숫자, 날짜, 이름, 순서를 묻는 질문이 좋습니다.

- 답을 받아 하나씩 판정합니다. 맞음 / 틀림 / 확인할 수 없음.

- 틀린 답 하나를 골라 <span class="hl">AI 바깥의 자료</span>(공식 홈페이지, 믿을 만한 기사, 책)로 확인하고, 그 근거를 기록합니다.

- 같은 질문을 비교용 도구에도 던져 봅니다. 같은 곳에서 틀립니까?

<div class="sub-item">

틀린 답을 찾지 못했다면 질문을 더 구체적이고 덜 알려진 것으로 바꿔 봅니다. 개인정보는 입력하지 않습니다.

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
  - <span class="hl">질문 고쳐 쓰기</span>: 고치기 전 질문, 고친 질문, 차이 세 가지
  - <span class="hl">환각 찾기</span>: 질문 다섯 개와 판정을 적은 표, 틀린 답 하나와 찾은 근거(출처 포함)
  - <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 네 요소 가운데 어느 것이 답을 가장 많이 바꿨습니까?
  - 틀린 답은 맞는 답과 말투가 달랐습니까?
  - 모르는 주제였다면 그 오류를 알아챘을까요?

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

- 이번 주: AI는 <span class="hl">다음에 올 말을 예측</span>해 답하므로, 그럴듯함과 사실은 다릅니다. <span class="hl">수행과 학습은 다릅니다.</span> 밝힌다, 확인한다, 책임진다.

- 실습에서는 질문이 답을 어떻게 바꾸는지 보았고, 사실만큼 유창하게 들리는 오류를 찾았습니다.

- <span class="hl">다음 주 (3주차)</span>: 뇌와 컴퓨터
  - A회차: 뉴런과 시냅스, McCulloch–Pitts 뉴런, 튜링과 인공지능의 탄생
  - B회차: AI로 공부하기 (자료를 주고 묻기, 세 가지 수준의 설명, 퀴즈)
  - 수업 전에: 강의 노트의 3주차 개요 페이지를 읽어 옵니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
