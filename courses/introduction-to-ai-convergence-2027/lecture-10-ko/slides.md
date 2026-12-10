---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 10 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-10/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">10주차: AI와 함께 만들기</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span class="text-gray-900 dark:text-gray-100">AI와 함께 만들기</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">소프트웨어는 어떻게 만들어지는가</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI와 함께 코드 쓰기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">팀 프로젝트 기획하기</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 말로 만드는 웹페이지</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">명세 쓰기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">만들고, 더하고, 확인하기, 망가뜨려 보기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">팀 프로젝트 기획서 초안</p>
  </div>
</div>

---
layout: prism
heading: 9주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델은 <span class="hl">한 번에 한 토큰씩 글을 이어 씁니다</span>. 프롬프트는 모델이 이어 쓸 글의 앞부분입니다.

- 모델은 <span class="hl">확률이 높은 토큰</span>을 낼 뿐, 사실 여부를 따로 확인하는 단계가 없습니다. 환각은 기본 성질입니다.

- 요청이 모호하면 모델은 빈 곳을 가장 흔한 모양으로 채웁니다. <span class="hl">필요한 것은 문맥 창에 넣습니다.</span>

- 모델은 학습하면서 방대한 <span class="hl">코드</span>도 읽었습니다. 그래서 코드도 이어 쓸 수 있습니다. 이번 주에는 그것으로 무언가를 만듭니다.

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

- 프로그램을 만든다는 것은 <span class="hl">코드를 쓰는 일</span>만을 뜻할까요?

- AI가 코드를 써 준다면, <span class="hl">사람이 할 일</span>은 무엇일까요?

- 한 달 안에 팀이 끝낼 수 있는 프로젝트는 어떻게 정할까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">소프트웨어는 어떻게 만들어지는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">만드는 과정</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">웹페이지의 세 재료</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">파일 하나짜리 웹페이지</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI와 함께 코드 쓰기</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">팀 프로젝트 기획하기</span></p>
  </div>

</div>

---
layout: prism
heading: 만드는 과정
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">프로그램</span>은 컴퓨터가 할 일을 순서대로 적은 지시문입니다. 컴퓨터는 적힌 대로만 합니다. 핵심은 타자가 아니라 <span class="hl">해야 할 일을 빈틈없이 정하는 것</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.8em;">

| 단계 | 묻는 것 | 결과물 |
|:---:|---|---|
| 1. **요구사항** | 누가, 무엇을 하려고 쓰는가 | 해야 할 일의 목록 |
| 2. **설계** | 화면은 어떻게 생기고, 정보는 어떻게 저장되는가 | 화면 그림, 구조 |
| 3. **구현** | 설계한 것을 코드로 어떻게 쓰는가 | 코드 |
| 4. **테스트** | 요구사항대로 동작하는가 | 확인 기록, 발견한 **버그** |
| 5. **배포** | 다른 사람이 어떻게 쓰게 하는가 | 공개된 결과물 |

</div>

- 실제로는 <span class="hl">작게 만들고, 써 보고, 고치기를 되풀이합니다</span>. 구현은 다섯 단계 가운데 하나입니다.

<div class="sub-item">

가장 비싼 실수는 앞에서 생깁니다. 요구사항을 잘못 잡으면 잘 동작하는 엉뚱한 것이 나옵니다. AI가 코드를 빨리 쓸수록 엉뚱한 것도 빨리 만들어집니다.

</div>

</div>

---
layout: prism
heading: "연습: 영어 단어장 앱"
---

<style>
.slidev-layout ul > li { margin-top: 2.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 친구가 <span class="hl">"영어 단어장 앱을 만들어 줘"</span>라고 부탁했습니다.

- 만들기 전에 친구에게 <span class="hl">물어봐야 할 것</span>을 다섯 가지 적어 보세요.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 영어 단어장 앱"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 예를 들면 (정해진 답은 없습니다):
  - <span class="hl">낱말은 어디서 옵니까?</span> 사용자가 입력합니까, 미리 들어 있습니까?
  - <span class="hl">무엇을 보여 줍니까?</span> 뜻만입니까, 예문과 발음도입니까?
  - <span class="hl">외웠는지 어떻게 확인합니까?</span> 퀴즈가 있습니까? 어떤 형식입니까?
  - <span class="hl">껐다 켜도 낱말이 남아 있어야 합니까?</span>
  - <span class="hl">어디서 씁니까?</span> 휴대전화입니까, 컴퓨터입니까?

- "단어장 앱"이라는 말은 이 가운데 아무것도 정해 주지 않습니다.

- 사람에게 부탁하면 되물어 오지만, AI는 흔히 <span class="hl">묻지 않고 빈 곳을 그럴듯하게 채워</span> 만들어 버립니다. 2주차의 "모른다고 하지 않고 지어낸다"가 코드에서도 일어납니다.

- 그래서 <span class="hl">요구사항을 정하는 것은 우리의 일</span>입니다.

</div>

---
layout: prism
heading: 웹페이지의 세 재료
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 웹페이지는 설치가 필요 없고, 파일 하나를 브라우저로 열면 바로 보입니다. 처음 만들어 보기에 좋습니다.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.82em;">

| 재료 | 맡는 일 | 집에 비유하면 |
|---|---|---|
| **HTML** | **구조**: 무엇이 있는가 (제목, 문단, 버튼, 입력 칸) | 기둥과 벽, 방의 배치 |
| **CSS** | **꾸밈**: 어떻게 보이는가 (색, 크기, 배치) | 벽지와 가구 |
| **JavaScript** | **동작**: 누르면 무슨 일이 일어나는가 | 전기와 수도, 스위치 |

</div>

- 코드를 읽지 못해도 괜찮습니다. 다만 <span class="hl">어느 부분이 무엇을 맡는지</span> 알면 AI가 준 코드에서 고칠 곳을 짚을 수 있습니다.
  - "버튼 색을 바꿔 줘"는 CSS의 일입니다.
  - "버튼을 눌러도 아무 일도 없어"는 JavaScript의 일입니다.
  - "제목 아래에 입력 칸을 하나 더 넣어 줘"는 HTML의 일입니다.

---
layout: prism
heading: "Playground: 구조, 꾸밈, 동작"
---

<NotesPg :zoom="0.85"><HtmlLayersPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 파일 하나짜리 웹페이지
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 세 재료를 모두 <span class="hl">파일 하나</span>에 넣을 수 있습니다. 이름이 `.html`로 끝나는 파일입니다.

- 파일을 두 번 누르면 브라우저에서 열립니다. 인터넷 연결도 설치도 필요 없습니다.

- 실습에서 쓰는 방법입니다.
  - 만들고 싶은 것을 AI에게 설명하고 <span class="hl">"파일 하나짜리 HTML로 만들어 줘"</span>라고 합니다.
  - 받은 코드를 일반 텍스트 편집기에 붙여 넣고 `이름.html`로 저장합니다.
  - 그 파일을 브라우저로 열어 확인합니다.
  - 고칠 점을 AI에게 말하고, 되풀이합니다.

- 만든 페이지를 대화 옆에 바로 보여 주는 대화형 AI 도구도 있습니다. 원리는 같습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">소프트웨어는 어떻게 만들어지는가</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI와 함께 코드 쓰기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">달라진 것과 달라지지 않은 것</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">명세, 작게 나누기, 오류 되돌려 주기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">읽고 확인하는 책임</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">팀 프로젝트 기획하기</span></p>
  </div>

</div>

---
layout: prism
heading: AI 코딩 보조의 세 가지 형태
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 형태 | 하는 일 | 사람의 역할 | 비유 |
|---|---|---|---|
| **자동 완성** | 코드를 쓰는 도중에 다음 몇 줄을 제안합니다 | 코드를 직접 쓰고, 제안을 받아들일지 정합니다 | 옆에서 다음 말을 거드는 동료 |
| **대화** | 설명을 듣고 코드를 써 주거나, 코드를 설명하고 고쳐 줍니다 | 요청하고, 받은 코드를 옮겨 실행해 봅니다 | 물어보면 답해 주는 선배 |
| **에이전트** | 목표를 받아 파일을 만들고, 실행해 보고, 오류를 고치는 일을 스스로 되풀이합니다 | 목표와 한계를 정하고, 결과를 검토합니다 | 일을 맡기고 보고를 받는 시공업체 |

</div>

- 표의 아래로 갈수록 AI가 맡는 일이 늘고, 사람은 <span class="hl">쓰는 일에서 정하고 확인하는 일로</span> 옮겨 갑니다.

- 이번 주 실습은 <span class="hl">대화</span> 형태를 씁니다. 에이전트는 12주차 실습에서 다룹니다.

- <span class="hl">바이브 코딩</span>: 코드를 거의 읽지 않고 말로 설명해 만드는 방식입니다. 시제품을 빨리 만드는 데 강력하지만, 아래에서 볼 위험도 함께 커집니다.

---
layout: prism
heading: 달라진 것과 달라지지 않은 것
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.82em;">

| 단계 | AI와 함께할 때 |
|---|---|
| 요구사항 | **여전히 사람의 일.** 무엇을 만들지는 AI가 대신 정해 줄 수 없습니다 |
| 설계 | AI가 여러 안을 내 줄 수 있습니다. **고르는 것은 사람** |
| 구현 | **AI가 대부분 맡을 수 있습니다** |
| 테스트 | AI가 도울 수 있지만, "의도대로인가"는 **의도를 아는 사람**만 판단할 수 있습니다 |
| 배포 | 도구가 도와줍니다. 내놓아도 되는지는 **사람이 책임집니다** |

</div>

- 줄어든 것은 <span class="hl">손으로 코드를 쓰는 시간</span>입니다.

- 늘어난 것은 <span class="hl">원하는 것을 정확히 말하는 일</span>과 <span class="hl">결과가 맞는지 확인하는 일</span>의 비중입니다.

- 1주차에 말한 AI융합의 세 번째 능력, 문제를 정의하고 결과를 검증하는 능력입니다.

---
layout: prism
heading: "명세: 원하는 것을 정확히 말하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

- 요청이 모호하면 모델은 빈 곳을 <span class="hl">가장 흔한 모양</span>으로 채웁니다. 빈 곳을 줄이도록 쓴 문서가 <span class="hl">명세</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 항목 | 적을 내용 | 예 (영어 단어장) |
|---|---|---|
| 목적 | 왜 만드는가 | "이번 주 강의의 영어 용어를 외우려고" |
| 사용자 | 누가 쓰는가 | "나와 우리 조원. 휴대전화 브라우저에서" |
| 기능 | 무엇을 할 수 있어야 하는가 (번호를 붙인 목록) | "① 낱말과 뜻 입력 ② 목록 보기 ③ 뜻을 가리고 맞히는 퀴즈" |
| 화면 | 무엇이 어디에 있는가 | "위에 입력 칸 둘과 추가 버튼, 아래에 목록" |
| 제약 | 지켜야 할 것, 쓰지 말 것 | "파일 하나짜리 HTML. 외부 서비스에 연결하지 않는다" |
| **완료 기준** | 무엇이 되면 다 된 것인가 | "낱말 다섯 개를 넣고 퀴즈를 끝까지 풀 수 있다" |

</div>

- <span class="hl">완료 기준</span>이 특히 중요합니다. 이것이 없으면 "다 되었는지" 확인할 방법이 없습니다.

</div>

---
layout: prism
heading: "작게 나누고, 하나씩 확인하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.88em;">

- 모든 기능을 한꺼번에 요청하면 두 가지 문제가 생깁니다. 틀렸을 때 <span class="hl">어디가</span> 틀렸는지 찾기 어렵고, 앞의 실수가 뒤로 번집니다.

- <span class="hl">동작하는 가장 작은 것</span>에서 시작해 기능을 <span class="hl">하나씩</span> 더합니다.

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| 차례 | 요청 | 확인할 것 |
|:---:|---|---|
| 1 | 낱말과 뜻을 입력하면 아래 목록에 나타나는 페이지 | 입력한 것이 목록에 보이는가 |
| 2 | 목록의 낱말을 지우는 버튼 | 누른 것만 지워지는가 |
| 3 | 뜻을 가리고 맞히는 퀴즈 | 정답과 오답을 제대로 가리는가 |
| 4 | 색과 글자 크기 다듬기 | 휴대전화에서도 잘 보이는가 |

</div>

- 지금 단계를 확인한 <span class="hl">뒤에</span> 다음으로 넘어가고, 앞 단계도 다시 확인합니다.

- 동작하는 버전마다 <span class="hl">따로 저장해 둡니다</span>. 망가졌을 때 돌아갈 곳이 필요합니다.

</div>

---
layout: prism
heading: "연습: 오류 알리기"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 코드는 한 번에 완벽하게 나오지 않습니다. 고치는 과정이 <span class="hl">디버깅</span>입니다. AI에게 세 가지를 알려 줍니다. <span class="hl">한 일, 기대한 것, 실제로 일어난 일</span> (오류 메시지는 그대로 복사합니다).

- 다음 두 요청 가운데 어느 쪽이 문제를 더 빨리 고칠 수 있을까요? 이유를 9주차의 원리로 설명해 보세요.
  - (가) "안 돼. 고쳐 줘."
  - (나) "퀴즈에서 정답을 입력했는데 '틀렸습니다'라고 나와. 'neuron'이 정답인데 'Neuron'이라고 대문자로 썼어. 대문자와 소문자를 구별하지 않게 해 줘."

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 오류 알리기"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">(나)</span>입니다.

- 모델은 <span class="hl">문맥 창 안의 글</span>만 보고 다음 토큰을 정합니다. (가)에는 무엇이 안 되는지에 대한 정보가 없습니다. 모델은 가장 흔한 문제를 짐작해 고칠 수밖에 없고, 짐작이 틀리면 멀쩡한 곳을 건드립니다.

- (나)에는 <span class="hl">한 일, 기대한 것, 실제로 일어난 일</span>이 모두 있습니다. 원인(대소문자 구별)까지 짚어, 고칠 곳이 하나로 좁혀집니다.

- 좋은 오류 보고는 AI에게만 통하는 요령이 아닙니다. 사람 동료에게 도움을 청할 때도 똑같이 필요합니다.

---
layout: prism
heading: 읽고 확인하는 책임
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.87em;">

- AI가 쓴 코드는 <span class="hl">그럴듯해 보이는 코드</span>입니다. 확인하는 방법: 완료 기준대로 <span class="hl">실행해 봅니다</span>, <span class="hl">이상한 입력을 넣어 봅니다</span>, <span class="hl">설명을 요청합니다</span>, <span class="hl">다른 사람에게 써 보게 합니다</span>.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.76em;">

| 위험 | 내용 | 지킬 것 |
|---|---|---|
| 조용히 틀린다 | 오류 없이 실행되지만 결과가 틀립니다 (예: 점수 계산) | 답을 아는 입력으로 결과를 검산합니다 |
| 비밀 정보의 노출 | 비밀번호나 인증 키를 코드에 적어 공개합니다 | 비밀 정보를 코드와 프롬프트에 넣지 않습니다 |
| 없는 것을 지어낸다 | 존재하지 않는 기능이나 외부 코드의 이름을 씁니다 | 모르는 외부 코드를 그대로 설치하지 않습니다 |
| 이해하지 못한 코드 | 왜 되는지 모르면 고칠 수도 없습니다 | 설명을 요청하고, 설명할 수 없는 부분은 줄입니다 |
| 남의 정보를 다룬다 | 다른 사람의 개인정보를 모으거나 저장합니다 | 프로젝트에서 실제 개인정보를 다루지 않습니다 |

</div>

- 배우는 것과 만드는 것: 이 과목의 팀 프로젝트에서는 코드를 AI에게 맡기는 것이 목적에 맞습니다. <span class="hl">Python 프로그래밍 과제</span>에서는 배울 기회를 없앱니다. 판단은 <span class="hl">그 과제가 무엇을 가르치려는가</span>에 달려 있습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">소프트웨어는 어떻게 만들어지는가</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI와 함께 코드 쓰기</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">팀 프로젝트 기획하기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">주제 고르기: 문제에서 출발한다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">범위 줄이기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">기획서, 평가 기준, 일정</span></p>
  </div>

</div>

---
layout: prism
heading: 프로젝트의 목표
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">어떤 분야(X)의 구체적인 문제를 골라 AI 도구로 풀어 봅니다.</span> 평가하는 것은 결과물이 얼마나 화려한가가 아니라 <span class="hl">문제를 정의하고 결과를 검증하는 능력</span>입니다.

- 지켜야 할 조건:
  - <span class="hl">무료 범위 안에서</span> 만듭니다. 유료 구독이 있어야만 재현되는 결과물은 인정하지 않습니다.
  - <span class="hl">실제 개인정보를 다루지 않습니다.</span>
  - <span class="hl">AI를 어떻게 썼는지 밝힙니다.</span> 제작 과정과 검증 기록을 함께 냅니다.

- 정해진 것:
  - 팀은 4인 1조입니다 (9주차에 구성). 팀 프로젝트의 배점은 40점입니다.
  - 결과는 슬라이드로 <span class="hl">10분</span> 발표합니다. 시연 등 영상은 <span class="hl">2분 내외</span>로 준비합니다.

---
layout: prism
heading: "주제 고르기: 문제에서 출발한다"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 흔한 실수는 <span class="hl">도구에서 출발하는 것</span>입니다. "챗봇을 만들자", "이미지 생성으로 뭔가 하자".

- 좋은 프로젝트는 <span class="hl">문제에서 출발합니다</span>. 누가, 어떤 상황에서, 무엇이 불편한가? 1주차 생각해 보기 1-3에 적은 것을 꺼내 봅니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 질문 | 나쁜 예 | 좋은 예 |
|---|---|---|
| **누구의** 문제인가? | "사람들" | "영어 강의를 처음 듣는 우리 과 1학년" |
| **언제** 생기는가? | "공부할 때" | "수업 전에 그 주의 영어 용어를 미리 익히려 할 때" |
| **지금은** 어떻게 하고 있는가? | "그냥 한다" | "용어 대조표를 눈으로 읽고 넘어가서 수업 때 기억나지 않는다" |

</div>

- <span class="hl">우리 자신의 문제</span>를 고르는 것이 좋습니다. 사용자를 찾을 필요가 없고, 잘 되었는지 스스로 판단할 수 있습니다.

---
layout: prism
heading: 범위 줄이기
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 처음 떠올린 아이디어는 거의 언제나 <span class="hl">너무 큽니다</span>. 기준은 <span class="hl">최소 기능 제품(MVP)</span>입니다. 쓸모가 있는 가장 작은 것.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 줄이는 방법 | 처음 | 줄인 뒤 |
|---|---|---|
| 사용자를 좁힌다 | 모든 대학생 | 우리 수업 수강생 |
| 기능을 하나로 한다 | 단어장, 퀴즈, 발음, 복습 알림, 친구와 대결 | 그 주의 용어로 퀴즈 풀기 |
| 범위를 좁힌다 | 모든 과목 | AI융합개론 3–7주차 |
| 사람이 맡는다 | AI가 용어를 자동으로 뽑는다 | 용어 목록은 우리가 강의 노트에서 직접 옮긴다 |

</div>

- 마지막 줄을 눈여겨봅시다. <span class="hl">모든 것을 AI에게 맡길 필요는 없습니다.</span> 사람이 더 정확하고 빠른 곳은 사람이 합니다. 그 판단도 AI융합의 일부입니다.

---
layout: prism
heading: "연습: 아이디어 줄이기"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 어느 팀이 다음과 같은 아이디어를 냈습니다.

- <span class="hl">"AI가 학생의 성적, 공부 습관, 수면 시간을 분석해서 맞춤형 공부 계획을 세워 주고, 매일 알림을 보내 주고, 친구들과 진도를 비교해 주는 앱"</span>

- 한 달 안에 끝낼 수 있도록 범위를 줄여 보세요. <span class="hl">사용자</span>, <span class="hl">핵심 기능 하나</span>, <span class="hl">하지 않을 것 두 가지</span>를 적습니다.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 아이디어 줄이기"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 한 가지 예:
  - <span class="hl">사용자</span>: 우리 팀 네 명, 중간고사 2주 전
  - <span class="hl">핵심 기능 하나</span>: 과목마다 시험 범위와 남은 날짜를 넣으면, 날짜별로 공부할 것을 나눈 표를 받습니다
  - <span class="hl">하지 않을 것</span>: 성적과 수면 시간 수집 (실제 개인정보이고, 한 달 안에 모을 수도 없습니다), 알림 보내기와 친구 비교 (핵심 기능이 쓸모 있는지 확인한 다음의 일입니다)

- 줄이면서 던질 질문: <span class="hl">"이것이 없어도 핵심 기능이 쓸모가 있는가?"</span> 그렇다면 뺍니다.

- 줄이고 나서야 <span class="hl">검증할 방법</span>이 보입니다. 네 명이 그 계획을 실제로 따를 만하다고 느끼는지, AI가 나눠 준 분량이 현실적인지를 직접 확인할 수 있습니다.

</div>

---
layout: prism
heading: 기획서
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.74em;">

| 항목 | 적을 내용 |
|---|---|
| 1. 프로젝트 이름 | 무엇인지 한눈에 알 수 있는 이름 |
| 2. 문제 | 누구의, 언제 생기는, 어떤 문제인가. 지금은 어떻게 하고 있는가 |
| 3. 해결 방법 | 무엇을 만드는가. 한두 문장 |
| 4. 핵심 기능 | 세 개 이하. 번호를 붙입니다 |
| 5. 하지 않을 것 | 범위에서 뺀 것 두세 가지와 이유 |
| 6. AI의 역할 | 결과물 안에서 AI가 하는 일, 만드는 과정에서 AI가 하는 일을 나누어 적습니다 |
| 7. 사용할 도구 | 모두 무료 범위인지 확인합니다 |
| 8. 완료 기준 | 무엇이 되면 다 된 것인가 |
| 9. **검증 방법** | 결과물이 맞게 동작하는지, AI가 낸 내용이 맞는지 **어떻게 확인할 것인가** |
| 10. 역할과 일정 | 누가 무엇을 맡는가. 주차별로 무엇을 끝내는가 |

</div>

- A4 한 쪽입니다. 9번 <span class="hl">검증 방법</span>이 가장 중요합니다. 퀴즈의 정답을 모두 강의 노트와 대조한다, 팀 밖의 친구 세 명에게 써 보게 한다, 사실 주장 열 개를 원문과 대조한다.

</div>

---
layout: prism
heading: 평가 기준과 일정
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start; font-size: 0.76em;">
<div>

| 기준 | 묻는 것 |
|---|---|
| 문제 정의 | 누구의 어떤 문제인지 구체적인가. 범위가 알맞은가 |
| 동작 | 완료 기준대로 실제로 동작하는가 |
| 검증 | 결과가 맞는지 어떻게 확인했는가. 찾은 오류와 고친 과정이 기록되어 있는가 |
| AI 사용의 투명성 | 어떤 도구를 무엇에 썼는지, 무엇을 직접 했는지 밝혔는가 |
| 발표 | 문제, 해결 방법, 한계를 정해진 시간 안에 분명하게 전달하는가 |

</div>
<div>

| 주차 | 할 일 |
|:---:|---|
| 9 | 팀 구성 |
| 10 | 주제 정하기, **기획서 초안** |
| 11 | 기획서 확정, 가장 작은 동작하는 버전 |
| 12 | 기능 더하기, 검증 시작 |
| 13 | **프로젝트 워크숍** |
| 14–15 | **발표** (팀마다 10분) |

</div>
</div>

- <span class="hl">한계를 솔직하게 밝힌 발표</span>를 감춘 발표보다 높게 평가합니다.

- 팀으로 일하기: 역할은 나누되 <span class="hl">전체는 모두가 설명할 수 있어야</span> 합니다. AI와의 대화를 기록해 둡니다. 동작하는 버전을 저장합니다. 팀의 규칙을 정합니다.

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

- 프로그램은 <span class="hl">빈틈없는 지시문</span>입니다. 만드는 과정은 요구사항 → 설계 → 구현 → 테스트 → 배포이고, 작게 되풀이합니다.

- 웹페이지는 <span class="hl">HTML(구조), CSS(꾸밈), JavaScript(동작)</span>로 이루어지며, 파일 하나에 담을 수 있습니다.

- AI가 맡는 것은 주로 <span class="hl">구현</span>입니다. 요구사항을 정하고 결과를 확인하는 일은 사람에게 남습니다.

- 완료 기준이 있는 <span class="hl">명세</span>를 씁니다. <span class="hl">작게 나누어</span> 만듭니다. 오류는 한 일, 기대한 것, 실제로 일어난 일로 알립니다. <span class="hl">실행하고, 이상한 입력을 넣고, 검산합니다.</span>

- 프로젝트는 <span class="hl">문제에서 출발해</span>, 쓸모 있는 가장 작은 것으로 줄이고, 기획서의 핵심은 <span class="hl">검증 방법</span>입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">10주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 말로 만드는 웹페이지</p>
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

- 명세를 쓰고 AI에게 <span class="hl">파일 하나짜리 웹페이지</span>를 만들게 합니다.

- 기능을 <span class="hl">하나씩</span> 더하며 단계마다 직접 확인합니다.

- <span class="hl">한 일, 기대한 것, 실제로 일어난 일</span>을 알려 오류를 고칩니다.

- 팀 프로젝트 <span class="hl">기획서 초안</span>을 씁니다. 2인 1조 (활동 4는 프로젝트 팀). 개인 노트북을 쓰고, Claude를 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 10분 | 1. 명세 쓰기 |
| 25분 | 2. 만들고, 더하고, 확인하기 |
| 10분 | 3. 일부러 망가뜨려 보기 |
| 20분 | 4. 팀 프로젝트 기획서 초안 |
| 5분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: 파일 만들기, 열기, 링크로 공유하기
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 파일을 만들고 여는 법:
  - AI가 준 코드를 <span class="hl">전부 복사</span>합니다 (코드 상자의 복사 버튼을 씁니다).
  - 일반 텍스트 편집기에 붙여 넣습니다. <span class="hl">다른 이름으로 저장</span>에서 `quiz.html`처럼 `.html`로 끝나는 이름을 줍니다. 파일 형식은 "모든 파일"로 둡니다.
  - 저장한 파일을 두 번 눌러 브라우저에서 엽니다. 코드를 바꾼 뒤에는 다시 저장하고 <span class="hl">새로 고침</span>을 누릅니다.

- 버전을 남깁니다. 동작하는 상태가 되면 `quiz-1.html`, `quiz-2.html`처럼 번호를 붙여 저장합니다.

- 파일이 아니라 <span class="hl">웹페이지의 링크</span>를 제출합니다.
  - Claude에서는 만든 페이지가 대화 옆에 바로 열립니다. 그 페이지의 <span class="hl">공유(게시) 기능</span>으로 링크를 만듭니다. 다른 도구는 그 도구의 공유 기능을 씁니다.
  - 링크를 <span class="hl">로그인하지 않은 브라우저 창</span>에서 열어, 다른 사람에게도 열리는지 확인합니다.

</div>

---
layout: prism
heading: "활동 1: 명세 쓰기 (10분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 하나를 고릅니다. 모두 3~9주차 강의 내용을 재료로 씁니다.
  - <span class="hl">용어 퀴즈</span>: 한국어 뜻을 보고 영어 용어를 맞힙니다
  - <span class="hl">플래시 카드</span>: 카드를 누르면 뒤집혀 뜻이 보입니다
  - <span class="hl">OX 퀴즈</span>: 강의 내용에 관한 문장을 보고 맞는지 틀린지 고릅니다

- 명세를 <span class="hl">먼저 종이에</span> 씁니다. 목적, 사용자, 기능(세 개 이하, 번호), 화면, 제약, 완료 기준.
  - 제약: 파일 하나짜리 HTML, 외부 서비스에 연결하지 않습니다.

- 문제나 낱말은 <span class="hl">강의 노트에서 직접</span> 골라 다섯 개 이상 준비합니다. AI에게 지어내게 하지 않습니다.

---
layout: prism
heading: "활동 2: 만들고, 더하고, 확인하기 (25분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- <span class="hl">첫 요청</span>에는 <span class="hl">기능 하나만</span> 담습니다. 명세의 목적, 사용자, 제약을 함께 적습니다.
  - "AI 전공 1학년이 강의 용어를 외우는 데 쓸 퀴즈 페이지를 만들고 싶어. 파일 하나짜리 HTML로, 외부 서비스에 연결하지 않게 만들어 줘. 지금은 이것만 만들어 줘: 한국어 뜻 하나를 보여 주고, 영어 용어를 입력해 '확인'을 누르면 맞았는지 틀렸는지 알려 줘. 다음 다섯 항목을 써 줘."

- 저장하고, 열고, <span class="hl">완료 기준을 직접 해 봅니다</span>.

- 되면 번호를 붙여 저장하고 다음 기능을 요청합니다. <span class="hl">"지금 코드에 다음 기능을 더해 줘"</span>. 그때마다 앞의 기능이 여전히 되는지 다시 확인합니다.

- 문제가 생기면 세 가지를 알립니다. 한 일 / 기대한 것 / 실제로 일어난 일.

- 겉모습은 마지막에 다듬습니다. 단계마다 기록합니다. 요청한 것, 확인한 방법, 결과, 문제가 있었다면 어떻게 고쳤는가.

</div>

---
layout: prism
heading: "활동 3: 일부러 망가뜨려 보기 (10분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 만든 사람은 되는 방법으로만 씁니다. 이번에는 <span class="hl">일부러 실패하게</span> 써 봅니다.
  - 아무것도 입력하지 않고 확인을 누릅니다.
  - 정답을 <span class="hl">대문자로</span>, 또는 <span class="hl">앞뒤에 빈칸을 넣어</span> 입력합니다.
  - 아주 긴 글을 입력합니다. 마지막 항목을 끝낸 뒤 한 번 더 누릅니다.
  - 휴대전화에서 열어 봅니다 (파일을 옮길 수 있다면).

- 찾은 문제 가운데 <span class="hl">하나</span>를 골라 AI에게 알리고 고칩니다.

- 옆 조와 <span class="hl">자리를 바꿔</span> 서로의 페이지를 써 봅니다. 우리가 놓친 문제를 찾습니까?

- AI에게 "이 코드가 무엇을 하는지 초보자에게 설명해 줘"라고 묻습니다. 이해되지 않는 부분 하나를 골라 다시 묻습니다.

<div class="sub-item">

비밀번호나 개인정보를 코드와 프롬프트에 넣지 않습니다. AI가 외부 서비스에 연결하는 코드를 제안하면 받아들이지 않습니다.

</div>

</div>

---
layout: prism
heading: "활동 4: 팀 프로젝트 기획서 초안 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">프로젝트 팀</span>끼리 모여 화요일의 양식으로 기획서 초안을 씁니다.
  - 팀원마다 문제 하나를 말합니다. 1주차 생각해 보기 1-3에 적은 것이나 새 문제. (5분)
  - 하나를 골라 <span class="hl">세 질문</span>에 답합니다. 누구의 문제인가, 언제 생기는가, 지금은 어떻게 하고 있는가. (5분)
  - <span class="hl">범위를 줄입니다.</span> 핵심 기능은 세 개 이하, 하지 않을 것은 두 가지 이상. (5분)
  - <span class="hl">검증 방법</span>을 씁니다. 결과가 맞는지 어떻게 확인할 것인가. (5분)
  - 나머지 항목을 채웁니다. 빈칸이 있어도 됩니다. 다음 주까지 고쳐 확정합니다.

<div class="sub-item">

AI에게 주제를 골라 달라고 하지 않습니다. <b>검토자</b>로 씁니다. "아래 기획서 초안에서 범위가 너무 큰 곳과 검증 방법의 빈틈을 질문 세 개로 짚어 줘."

</div>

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

<div style="font-size: 0.97em;">

- <span class="hl">만든 웹페이지의 링크</span>, 한 조에 하나, LMS의 이번 주 제출란에 냅니다.

- <span class="hl">과정 기록</span>, 한 조에 하나, A4 한 쪽 이내:
  - 명세, 단계별 기록, 활동 3에서 찾은 문제와 고친 방법
  - AI 사용 명세: 도구, 용도, 내가 한 일, 발견한 오류

- <span class="hl">팀 프로젝트 기획서 초안</span>, 프로젝트 팀마다 하나.

- 돌아보기:
  - 무엇에 시간이 가장 많이 들었습니까? 코드가 나오기를 기다리는 것, 원하는 것을 정하는 것, 확인하는 것?
  - 기능을 하나씩 더하지 않고 한꺼번에 요청했다면 어떻게 되었을까요?
  - AI의 설명을 듣고 나서, 이제 직접 바꿀 수 있겠다 싶은 코드 부분이 있습니까?

</div>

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

- 이번 주: AI는 <span class="hl">구현</span>을 맡고, 사람은 <span class="hl">요구사항을 정하고 결과를 확인합니다</span>. 명세, 작은 단계, 좋은 오류 보고. 팀 프로젝트는 문제에서 출발하고 검증이 중심입니다.

- 실습에서는 말로 동작하는 웹페이지를 만들고, 일부러 망가뜨려 보고, 팀의 기획서 초안을 썼습니다.

- <span class="hl">다음 주 (11주차)</span>: 공개 모델과 생태계
  - A회차: 공개 모델과 비공개 모델, 모델 허브와 모델 카드, 크기·비용·순위표
  - B회차: 공개 모델 써 보기
  - 팀 프로젝트: <span class="hl">기획서를 확정</span>하고 가장 작은 동작하는 버전을 만듭니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
