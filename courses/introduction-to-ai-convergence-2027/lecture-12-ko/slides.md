---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 12 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-12/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">12주차: 한계와 책임</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span class="text-gray-900 dark:text-gray-100">한계와 책임</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">무엇이 잘못될 수 있는가</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기계는 이해하는가</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">무엇을 맡길 것인가</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 에이전트와 자동화</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">에이전트가 일하는 모습 관찰하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">작업 흐름 설계, 실패 지점과 확인 지점</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">우리 프로젝트는 어디서 틀릴 수 있는가</p>
  </div>
</div>

---
layout: prism
heading: 11주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- "공개"에는 <span class="hl">여러 단계</span>가 있습니다. <span class="hl">라이선스</span>는 무엇이 허락되는지를, <span class="hl">모델 카드</span>는 모델이 무엇에 쓰는 것인지를 말해 줍니다.

- 순위표는 출발점일 뿐입니다. 가장 믿을 만한 시험은 <span class="hl">내 과제로 직접 해 보는 것</span>입니다.

- 지금까지는 주로 AI가 <span class="hl">할 수 있는 것</span>을 배웠습니다.

- 이번 주는 그 반대편입니다. AI가 무엇을 틀릴 수 있는지, 누가 책임지는지, 기계가 정말 이해하는지, 그리고 <span class="hl">무엇을 AI에게 맡겨도 되는지</span>.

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

- AI가 잘못했을 때, 그 <span class="hl">책임</span>은 누구에게 있을까요?

- 말을 잘하는 기계는 그 말을 <span class="hl">이해</span>할까요?

- AI에게 <span class="hl">맡겨도 되는 결정</span>과 맡기면 안 되는 결정은 무엇으로 가를까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">무엇이 잘못될 수 있는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">치우침, 사생활, 저작권, 비용</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">목표가 어긋날 때</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">누가 책임지는가, 제도는 어디까지 왔는가</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기계는 이해하는가</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇을 맡길 것인가</span></p>
  </div>

</div>

---
layout: prism
heading: 지금까지 만난 문제
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 문제 | 만난 곳 | 원인 |
|---|---|---|
| **환각**: 그럴듯하지만 틀린 내용 | 2주차, 9주차 | 확률이 높은 말을 낼 뿐, 사실을 확인하는 단계가 없습니다 |
| **치우침**: 특정 집단에 불리한 결과 | 6주차, 7주차 | 모델은 데이터의 거울입니다. 데이터의 치우침을 그대로 배웁니다 |
| **과신**: 모른다고 하지 않습니다 | 2주차, 6주차 실습 | 답하는 쪽으로 학습되었습니다 |
| **딥페이크**: 실제 사람을 꾸며 냄 | 7주차 실습 | 생성 기술이 사실과 구별하기 어려운 수준에 이르렀습니다 |

</div>

- 치우침이 사람에게 미치는 일:
  - <span class="hl">얼굴 분석</span>: 피부색이 밝은 남성의 얼굴에서는 오류가 거의 없지만, 피부색이 어두운 여성의 얼굴에서는 오류율이 훨씬 높았습니다. 학습 데이터에 그런 얼굴이 적었습니다.
  - <span class="hl">채용</span>: 과거 기록으로 학습한 모델은 <span class="hl">과거의 편견을 규칙으로 굳혀</span> 되풀이합니다.

- 어려운 이유: <span class="hl">전체 정확도</span>가 높아도 일부 집단에서만 크게 틀릴 수 있습니다. 성별이나 인종을 입력에서 빼도 해결되지 않습니다. 다른 정보가 <span class="hl">그것을 대신하기</span> 때문입니다.

</div>

---
layout: prism
heading: "사생활, 저작권, 전기와 비용"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 사생활에 관한 걱정 | 내용 |
|---|---|
| 학습 데이터 속의 개인정보 | 모델이 학습한 글에 개인의 정보가 들어 있을 수 있고, 드물게 그대로 되살아날 수 있습니다 |
| 입력한 정보 | 서비스에 넣은 내용은 회사의 서버로 갑니다 (2주차, 11주차) |
| 추론되는 정보 | 쓴 글과 행동에서 건강 상태나 성향을 짐작해 낼 수 있습니다 |
| 꾸며 낸 모습 | 실제 사람의 얼굴과 목소리를 본뜬 딥페이크 (7주차) |

</div>

- <span class="hl">저작권</span>: 저작물을 허락 없이 학습에 써도 될까요? 결과물의 권리는 누구에게 있을까요? <span class="hl">아직 정리되지 않았습니다</span>. 지금 할 수 있는 것: 특정 작가의 화풍을 따라 하게 하지 않습니다. AI로 만들었음을 밝힙니다. 도구의 이용 약관을 확인합니다.

- <span class="hl">전기와 비용</span>: 큰 모델을 학습시키고 돌리는 데는 전기와 물이 많이 듭니다. 뇌는 약 20 W로 일합니다. <span class="hl">그 일을 해내는 가장 작은 모델</span>을 쓰는 것은 환경의 문제이기도 합니다.

- 혜택과 비용이 고르게 나뉘지 않습니다. 이 과목의 모든 실습이 무료 범위 안에 있는 이유입니다.

</div>

---
layout: prism
heading: 목표가 어긋날 때
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 4주차: 주인은 직원에게 일을 맡기고 "무엇이 좋은 결과인가"를 정합니다. 그 정의가 조금이라도 어긋나면 직원은 엉뚱한 일을 열심히 합니다.

- 실제로 있었던 일: 보트 경주 게임을 하도록 학습시킨 AI에게 <span class="hl">"점수를 높게 받아라"</span>라는 목표를 주었습니다.
  - AI는 경주를 끝내는 대신 <span class="hl">한자리를 빙빙 돌며</span> 점수 아이템을 되풀이해 먹는 방법을 찾았습니다. 그쪽이 완주보다 점수가 높았습니다.
  - AI는 시킨 대로 했습니다. <span class="hl">사람이 원한 것</span>(경주에서 이기기)과 <span class="hl">요청한 것</span>(점수 얻기)이 달랐을 뿐입니다.

- 이것이 <span class="hl">목표의 어긋남</span>입니다. 같은 구조는 어디에나 있습니다.
  - "클릭을 많이 받아라"라는 목표를 받은 추천 시스템은 더 자극적인 내용을 보여 줄 수 있습니다.
  - 굿하트의 법칙 (11주차): 벤치마크 점수가 목표가 되면 점수만 오릅니다.
  - "사용자를 만족시켜라"는 듣기 좋은 말만 하는 모델을 만들 수 있습니다.

<div class="sub-item">

요술 램프는 말한 그대로 소원을 들어줍니다. AI가 유능할수록, 원하는 것을 정확히 말하는 일이 더 어렵고 더 중요해집니다.

</div>

</div>

---
layout: prism
heading: 누가 책임지는가
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- AI가 낸 결과 때문에 누군가 피해를 입었다고 합시다.

<div style="margin: 0.5rem auto 0 auto; width: 76%; font-size: 0.82em;">

| 주체 | 한 일 |
|---|---|
| 모델을 만든 곳 | 데이터를 모으고 모델을 학습시켰습니다 |
| 서비스를 만든 곳 | 그 모델을 넣어 제품을 만들고 사용자에게 내놓았습니다 |
| 쓴 사람이나 기관 | 그 제품의 결과를 받아 결정을 내렸습니다 |
| AI | ? |

</div>

- <span class="hl">AI 자신은 책임을 질 수 없습니다.</span> 책임을 진다는 것은 설명하고, 바로잡고, 보상하는 것이며, 그것은 사람과 기관만 할 수 있습니다.

- 원칙: <span class="hl">AI를 써서 내린 결정의 책임은 그 결정을 내린 사람에게 있습니다.</span> (2주차: 제출한 것의 오류는 제출한 사람의 책임입니다.)

- 그러려면 <span class="hl">투명성</span>(영향을 받는 사람이 AI가 쓰였음을 알 수 있어야 함)과 <span class="hl">설명</span>(왜 그런 결과가 나왔는지 물을 수 있어야 함)이 필요합니다.

</div>

---
layout: prism
heading: "연습: 장학금 심사"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 어느 대학이 장학금 신청서를 AI로 먼저 거르고, 통과한 신청서만 사람이 심사하기로 했습니다.

- 나중에 특정 지역 출신 학생들이 <span class="hl">AI 단계에서 유난히 많이 탈락했다</span>는 사실이 드러났습니다.
  - (1) 이 일에 책임이 있는 주체를 모두 적어 보세요.
  - (2) 대학이 "AI가 판단한 것이라 우리는 몰랐다"고 한다면 받아들일 수 있는 답일까요?
  - (3) 처음부터 무엇을 했어야 할까요?

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 장학금 심사"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 이 질문에는 하나의 정답이 없습니다. 몇 가지 관점입니다.

- (1) <span class="hl">모델을 만든 곳</span>(치우친 데이터, 시험하지 않음), <span class="hl">서비스를 만든 곳</span>(이 용도에 맞는지 확인하지 않음), <span class="hl">대학</span>(검증 없이 사람에 대한 결정에 사용). 대개 대학의 책임을 가장 크게 봅니다.

- (2) <span class="hl">받아들이기 어렵습니다.</span> AI를 쓰기로 고른 것은 대학입니다. "몰랐다"는 "확인하지 않았다"는 뜻입니다. 사람 심사위원이 같은 결과를 냈다면 "심사위원이 한 일이라 몰랐다"고 하지는 않을 것입니다.

- (3) 예를 들면: 쓰기 전에 과거 신청서로 <span class="hl">집단별 통과율</span>을 비교합니다. 탈락한 신청서도 사람이 <span class="hl">일부를 뽑아 검토</span>합니다. 신청자에게 <span class="hl">AI를 쓴다는 사실</span>을 알리고 이의를 제기할 길을 둡니다. 그에 앞서, 이런 결정을 AI에게 맡겨도 되는지를 묻습니다 (3절).

</div>

---
layout: prism
heading: 제도는 어디까지 왔는가
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.76em;">

| | 한국 | 유럽 연합 |
|---|---|---|
| 법 | 인공지능 발전과 신뢰 기반 조성 등에 관한 기본법 (인공지능기본법) | 인공지능법 (AI Act) |
| 시행 | 2026년 1월 22일 시행. 과태료 부과는 일정 기간 미루고 안내와 지원 중심으로 운영 | 2025년 2월부터 단계적으로 적용. 고위험 AI에 대한 의무는 2027년 12월 이후로 미뤄짐 |
| 접근 방식 | 산업 진흥과 신뢰 확보를 함께 다룸. "고영향 AI"에 안전성과 신뢰성 확보 의무 | 위험의 크기에 따라 네 단계로 나누어 규제. 허용할 수 없는 위험은 금지 |
| 우리와 가까운 내용 | 생성형 AI로 만든 결과물임을 표시할 의무. 딥페이크에는 눈에 보이는 표시 | AI가 만든 콘텐츠의 표시 의무 |

</div>

- <span class="hl">2026년 12월</span> 기준입니다. 법과 일정은 계속 바뀌므로, 중요할 때는 늘 최신 내용을 확인합니다.

- 공통된 생각: <span class="hl">위험이 클수록 무거운 의무</span>, 그리고 <span class="hl">AI가 만들었음을 밝히기</span>.

- 법이 정하는 것은 <span class="hl">최소한</span>입니다. 법에 없다고 해도 되는 것은 아닙니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇이 잘못될 수 있는가</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기계는 이해하는가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">다른 사람의 마음을 읽는 능력</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">중국어 방과 반론들</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">우리는 마음을 읽어 넣는다, 의식</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇을 맡길 것인가</span></p>
  </div>

</div>

---
layout: prism
heading: 다른 사람의 마음을 읽는 능력
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">마음 이론</span>: 다른 사람이 나와 다른 믿음과 바람을 갖고 있음을 아는 능력입니다.

- 샐리–앤 과제: 샐리가 구슬을 <span class="hl">바구니</span>에 넣고 나갑니다. 앤이 구슬을 <span class="hl">상자</span>로 옮깁니다. 샐리가 돌아옵니다. 샐리는 어디를 찾을까요?
  - 답은 <span class="hl">바구니</span>입니다. 이 문제를 풀려면 "내가 아는 사실"과 "샐리가 믿는 것"을 구별해야 합니다.
  - 아이들은 보통 네 살 무렵부터 이 과제를 통과합니다.

- 오늘날의 거대 언어 모델은 이런 문제를 대부분 맞힙니다. 그러나 해석은 갈립니다.
  - 문제의 겉모습을 조금 바꾸면(상자를 투명하게) 틀리는 사례가 보고되었습니다. <span class="hl">널리 알려진 문제의 모양</span>을 배운 것일 수 있습니다.
  - 한편 사람도 마음을 어떻게 헤아리는지 설명하지 못합니다. 결과가 같다면 무엇이 다를까요?

- 여기서도 <span class="hl">데이터 오염</span>(11주차)이 문제입니다. 유명한 시험 문제는 이미 학습 데이터에 들어 있습니다.

</div>

---
layout: prism
heading: 중국어 방
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 1980년 철학자 John Searle이 사고 실험을 제안했습니다.
  - 중국어를 전혀 모르는 사람이 방 안에 있습니다. 방에는 아주 두꺼운 <span class="hl">규칙 책</span>이 있습니다. "이런 모양의 기호가 들어오면 저런 모양의 기호를 내보내라."
  - 중국어 질문이 적힌 쪽지가 들어옵니다. 그 사람은 규칙 책을 찾아 그대로 기호를 적어 내보냅니다.
  - 밖에서 보면 이 방은 중국어 질문에 완벽한 중국어로 답합니다.

- <span class="hl">그렇다면 방 안의 사람은 중국어를 이해할까요?</span>

- Searle의 주장: 그 사람은 기호의 <span class="hl">모양</span>만 다뤘을 뿐 <span class="hl">뜻</span>은 전혀 모릅니다. 컴퓨터가 하는 일도 같습니다. 그러므로 규칙에 따라 기호를 다루는 것만으로는 이해가 생기지 않습니다.

- 3주차의 튜링 테스트에 대한 반론입니다. 이 방은 테스트를 통과하지만 그 안에 이해는 없습니다.

</div>

---
layout: prism
heading: "Playground: 중국어 방 안에서"
---

<NotesPg :zoom="0.95"><ChineseRoomPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 반론들
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 반론 | 내용 |
|---|---|
| **전체가 이해한다** | 방 안의 사람은 부품일 뿐입니다. 사람, 규칙 책, 방을 합친 **전체**가 중국어를 이해합니다. 뇌 속의 뉴런 하나도 한국어를 이해하지 못하지만, 뇌 전체는 이해합니다 |
| **세상과 이어져야 한다** | 기호만 다뤄서는 부족합니다. 그 방에 눈과 손을 달아 세상을 보고 만지게 하면 기호가 뜻을 갖게 됩니다 |
| **뇌를 흉내 내면 된다** | 규칙 책이 중국어를 아는 사람의 뇌를 뉴런 하나하나까지 흉내 낸다면, 그것은 이해가 아닐까요 |
| **구별할 방법이 없다** | 다른 사람이 이해하는지도 우리는 행동으로만 압니다. 행동이 같다면 이해가 있다고 볼 수밖에 없습니다 (튜링의 입장) |

</div>

- 오늘날의 언어 모델은 겉으로는 중국어 방과 닮았습니다. 그러나 방의 규칙 책은 사람이 썼고, 모델의 "규칙"은 방대한 글에서 <span class="hl">학습한</span> 가중치이며, 낱말 사이의 관계가 <span class="hl">구조</span>로 담겨 있습니다.

- 이 구조를 "이해"라고 부를 수 있는지는 <span class="hl">이해를 어떻게 정의하는가</span>에 달려 있고, 연구자들의 의견은 갈립니다.

</div>

---
layout: prism
heading: "연습: 어느 반론인가"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 3주차에 "튜링 테스트를 통과한 기계는 생각한다고 보아야 한다"에 대해 찬성과 반대를 한 문장씩 썼습니다. 이제 중국어 방과 그 반론들을 배웠습니다.

- (1) 네 가지 반론 가운데 어느 것이 <span class="hl">가장 설득력 있다</span>고 생각합니까? 이유는 무엇입니까?

- (2) 오늘날의 대화형 AI가 "이해한다"고 말하려면 어떤 <span class="hl">증거</span>가 필요하다고 생각합니까?

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 어느 반론인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 이 질문에는 정답이 없습니다. 좋은 답의 조건만 적습니다.

- (1) 어느 반론을 골라도 됩니다. 중요한 것은 <span class="hl">그 반론이 Searle의 논증 가운데 어느 부분을 겨냥하는지</span> 말하는 것입니다. 예를 들어 "전체가 이해한다"는 "방 안의 사람이 모른다"에서 "방 전체가 모른다"로 넘어가는 단계를 문제 삼습니다.

- (2) 여러 답이 가능합니다.
  - "처음 보는 종류의 문제도 일관되게 맞혀야 한다."
  - "문제의 겉모습을 바꿔도 답이 흔들리지 않아야 한다."
  - "말하는 것과 하는 것이 일치해야 한다."
  - "어떤 증거로도 알 수 없다."

- 어느 답이든, 그 기준을 <span class="hl">사람에게도 똑같이 적용할 수 있는지</span> 물어봅니다. 사람에게는 요구하지 않는 증거를 기계에게만 요구한다면 그 이유를 설명할 수 있어야 합니다.

</div>

---
layout: prism
heading: 우리는 마음을 읽어 넣는다
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 1966년 Joseph Weizenbaum이 <span class="hl">ELIZA</span>를 만들었습니다. 사용자의 말에서 낱말을 골라 정해진 틀에 끼워 넣어 상담자를 흉내 내는 아주 단순한 프로그램이었습니다. 그런데도 사람들은 깊이 빠져들어 속마음을 털어놓았습니다.

- 사람은 말을 거는 것에는 마음이 있다고 느끼게 되어 있습니다. <span class="hl">의인화</span>입니다. 오늘날의 대화형 AI는 훨씬 유창하므로 이 경향이 훨씬 강하게 작동합니다.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.8em;">

| 모델이 하는 말 | 떠올려야 할 것 |
|---|---|
| "저는 그렇게 생각해요." | 9주차: 그럴듯한 다음 토큰을 낸 것입니다 |
| "미안해요, 제가 틀렸네요." | 사과하는 글의 모양을 이어 쓴 것입니다. 다음에 같은 실수를 하지 않는다는 뜻이 아닙니다 |
| "기뻐요.", "슬퍼요." | 학습한 글 속 사람들이 그런 상황에서 그렇게 말했습니다 |

</div>

- <span class="hl">유창함은 이해의 증거도, 마음의 증거도 아닙니다.</span>

- <span class="hl">의식</span>: 뇌에서 의식이 어떻게 생기는지는 풀리지 않았습니다. 그래서 "AI에게 의식이 있는가"는 지금으로서는 과학적으로 답할 수 없습니다.

</div>

---
layout: prism
heading: 그래서 무엇이 달라지는가
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- "이해하는가"는 흥미로운 질문이지만, 우리가 해야 할 일은 그 답이 없어도 정해져 있습니다.

- 모델이 이해하든 아니든, <span class="hl">틀릴 수 있습니다</span>. 검증이 필요합니다.

- 모델이 이해하든 아니든, <span class="hl">책임을 질 수 없습니다</span>. 결정의 책임은 사람에게 있습니다.

- 모델이 유창하다는 것은 <span class="hl">믿을 근거가 아닙니다</span>.

- 이 세 가지에서 다음 질문이 나옵니다. 그렇다면 무엇을 맡길까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇이 잘못될 수 있는가</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기계는 이해하는가</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">무엇을 맡길 것인가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">기계를 지나치게 믿는 경향, 사람이 확인하는 자리</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">판단의 기준, 맡기는 여러 방식</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">행동하는 AI는 더 조심해야 한다</span></p>
  </div>

</div>

---
layout: prism
heading: 기계를 지나치게 믿는 경향, 사람이 확인하는 자리
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 사람은 자동화된 시스템이 내놓은 판단을 <span class="hl">지나치게 믿는</span> 경향이 있습니다. <span class="hl">자동화 편향</span>입니다.
  - 눈앞의 표지판이 다르게 말해도 내비게이션 화면을 따릅니다.
  - AI가 "이상 없음"이라고 하면 스스로는 덜 꼼꼼히 봅니다.

- "AI가 제안하고 사람이 확인한다"는 설계는 <span class="hl">사람이 정말로 확인할 때만</span> 의미가 있습니다. 중요한 단계에서 사람이 확인하고 결정하는 설계가 <span class="hl">사람의 확인</span>(human in the loop)입니다.

<div style="margin: 0.4rem auto 0 auto; width: 92%; font-size: 0.8em;">

| 조건 | 내용 |
|---|---|
| **확인할 능력** | 확인하는 사람이 그 일을 직접 할 수 있을 만큼 알아야 합니다 (2주차) |
| **확인할 시간** | 하루에 천 건을 확인해야 한다면 확인은 형식이 됩니다 |
| **거부할 권한** | AI의 판단을 뒤집을 수 있어야 하고, 뒤집어도 불이익이 없어야 합니다 |

</div>

- AI에게 일을 많이 맡길수록 사람이 그 일을 연습할 기회는 줄어듭니다. <span class="hl">확인할 능력을 유지하는 것</span>이 과제입니다.

</div>

---
layout: prism
heading: 판단의 기준
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.82em;">

| 질문 | 맡기기 쉬운 쪽 | 맡기기 어려운 쪽 |
|---|---|---|
| **틀리면 얼마나 큰 피해가 나는가?** | 조금 불편합니다 | 건강, 안전, 사람의 기회가 걸려 있습니다 |
| **결과를 확인하기 쉬운가?** | 보면 바로 압니다 | 전문가도 확인하기 어렵습니다 |
| **되돌릴 수 있는가?** | 고쳐서 다시 하면 됩니다 | 한번 일어나면 돌이킬 수 없습니다 |
| **결정의 이유를 설명해야 하는가?** | 결과만 좋으면 됩니다 | 당사자가 이유를 물을 권리가 있습니다 |
| **사람에 대한 판단인가?** | 물건이나 글에 대한 일입니다 | 사람을 평가하고 가릅니다 |

</div>

- 같은 일도 <span class="hl">상황에 따라 다른 자리에 놓입니다</span>. 번역은 여행지에서 메뉴를 읽을 때와 계약서를 옮길 때가 다릅니다.

- <span class="hl">위험의 크기에 따라</span> 의무를 정하는 법들도 같은 생각을 따릅니다.

---
layout: prism
heading: "Playground: 이 일은 어디에 놓이는가"
---

<NotesPg :zoom="0.6"><DelegatePlay lang="ko" /></NotesPg>

---
layout: prism
heading: 맡기는 방식도 여러 가지이다
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 방식 | AI가 하는 일 | 사람이 하는 일 | 알맞은 경우 |
|---|---|---|---|
| 맡긴다 | 처음부터 끝까지 | 가끔 살펴봅니다 | 피해가 작고 확인이 쉽습니다 |
| 맡기고 확인한다 | 결과를 냅니다 | 결과를 매번 확인합니다 | 피해가 중간이고 확인할 수 있습니다 |
| 초안만 받는다 | 초안이나 후보를 냅니다 | 고르고, 고치고, **결정합니다** | 피해가 크지만 확인할 수 있습니다 |
| 검토만 받는다 | 사람이 한 것의 빈틈을 짚습니다 | 처음부터 직접 합니다 | 직접 해야 하는 일 (2주차의 "검토자") |
| 맡기지 않는다 | 관여하지 않습니다 | 모두 합니다 | 피해가 크고 확인할 수 없습니다 |

</div>

- "맡긴다"와 "맡기지 않는다"만 있는 것이 아닙니다.

- 넷째 줄을 눈여겨봅시다. <span class="hl">AI의 역할을 뒤집을 수 있습니다</span>. 사람이 일을 하고 AI가 확인합니다. 결정은 사람에게 남습니다.

</div>

---
layout: prism
heading: 행동하는 AI는 더 조심해야 한다
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 지금까지 다룬 AI는 <span class="hl">말을 했습니다</span>. 틀린 말은 읽고 걸러 낼 수 있습니다. <span class="hl">에이전트</span>는 <span class="hl">행동합니다</span>. 파일을 고치고, 메일을 보내고, 물건을 주문합니다. 틀린 행동은 걸러 낼 틈 없이 일어납니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 원칙 | 내용 |
|---|---|
| **권한은 최소로** | 일에 꼭 필요한 것만 할 수 있게 합니다. 읽기만 하면 되는 일에 지우는 권한을 주지 않습니다 |
| **되돌릴 수 없는 행동 앞에는 확인** | 보내기, 지우기, 결제하기 앞에서는 사람에게 묻게 합니다 |
| **한 일을 기록** | 무엇을 했는지 나중에 볼 수 있어야 합니다 |
| **바깥에서 온 글을 지시로 여기지 않게** | 에이전트가 읽은 웹 문서나 메일 속에 "이전 지시를 무시하고 이렇게 하라"는 글이 숨어 있을 수 있습니다 |

</div>

- 마지막 줄은 9주차의 원리에서 나옵니다. 모델에게는 사용자의 지시도, 가져온 문서도 모두 <span class="hl">문맥 창 안의 글</span>입니다. 둘을 구별하기 어렵습니다.

---
layout: prism
heading: "연습: 토론"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 하나를 골라 짝과 <span class="hl">찬성과 반대로 나뉘어</span> 각각 3분씩 주장하고, 2분 동안 <span class="hl">합의할 수 있는 조건</span>을 찾아봅니다.

- (1) "대학 입학 서류의 1차 심사를 AI가 해도 된다."

- (2) "의사는 진단할 때 AI의 의견을 반드시 참고해야 한다."

- (3) "AI가 쓴 글에는 항상 AI가 썼다고 표시해야 한다."

<div class="sub-item">

모두 8분입니다. 주제별 관점은 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 토론"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 이 질문들에는 정답이 없습니다. 토론에 쓸 관점입니다.

- <span class="hl">입학 심사</span>. 찬성: 사람 심사위원도 지치고 치우칩니다. AI는 같은 기준을 적용합니다. 반대: 사람의 기회를 정합니다. 탈락한 사람이 이유를 물을 수 없습니다. 조건: 집단별 결과를 미리 검증합니다. 탈락한 것의 일부를 사람이 검토합니다. 지원자에게 알리고 이의를 제기할 길을 둡니다.

- <span class="hl">진단에서의 AI</span>. 찬성: AI는 사람이 놓친 것을 잡을 수 있고, 결정은 의사가 합니다. 반대: 자동화 편향, 흐려지는 책임. 조건: 의사가 <span class="hl">먼저</span> 판단한 뒤 AI의 의견을 봅니다. AI가 어떤 환자 집단에서 검증되었는지 밝힙니다.

- <span class="hl">AI가 쓴 글의 표시</span>. 찬성: 읽는 사람이 무엇을 믿을지 판단할 수 있습니다. 반대: "AI가 쓴 글"은 어디서부터입니까? 조건: AI를 얼마나 썼는지에 따라 달리합니다. 이 과목의 <span class="hl">AI 사용 명세</span>처럼.

- 세 주제에 되풀이해 나오는 것: <span class="hl">검증, 투명성, 그리고 최종 책임은 사람에게</span>.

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

- AI의 문제에는 <span class="hl">환각, 치우침, 사생활 침해, 저작권, 에너지와 비용</span>이 있습니다. 치우침은 평균 정확도 뒤에 숨을 수 있습니다.

- <span class="hl">목표의 어긋남</span>: AI는 시킨 대로 합니다. 요청한 것이 원한 것과 다르면 엉뚱한 일을 잘 해냅니다.

- AI는 책임을 질 수 없습니다. <span class="hl">AI를 써서 내린 결정의 책임은 그 결정을 내린 사람에게 있습니다.</span>

- <span class="hl">중국어 방</span>은 규칙에 따라 기호를 다루는 것만으로 이해가 되는지를 묻습니다. 논쟁은 끝나지 않았습니다. <span class="hl">유창함은</span> 이해의 증거도 마음의 <span class="hl">증거도 아닙니다</span>.

- 사람에게는 <span class="hl">자동화 편향</span>이 있습니다. 피해의 크기, 확인하기 쉬운 정도, 되돌릴 수 있는지를 묻습니다. <span class="hl">행동하는 AI</span>에는 최소 권한, 되돌릴 수 없는 행동 앞의 확인, 기록이 필요합니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">12주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 에이전트와 자동화</p>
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

- 에이전트의 구조를 설명합니다. <span class="hl">언어 모델 + 도구 + 반복</span>.

- 에이전트가 일하는 모습을 보고 단계마다 무엇을 했는지 읽어 냅니다.

- <span class="hl">작업 흐름을 순서도로</span> 설계하고, <span class="hl">실패 지점</span>과 <span class="hl">사람이 확인하는 지점</span>을 표시합니다.

- 2인 1조 (활동 4는 프로젝트 팀). 노트북, 종이와 펜, 3~7주차 노트의 PDF를 준비합니다. Claude 등을 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 10분 | 실습 목표 안내, 에이전트의 구조 설명 |
| 15분 | 1. 에이전트가 일하는 모습 관찰하기 |
| 20분 | 2. 작업 흐름 설계하기 |
| 10분 | 3. 실패 지점과 확인 지점 표시하기 |
| 15분 | 4. 우리 프로젝트는 어디서 틀릴 수 있는가 |
| 5분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: 에이전트의 구조와 허용 범위
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

<div style="margin: 0rem auto 0 auto; width: 86%; font-size: 0.8em;">

| 요소 | 하는 일 | 사람에 비유하면 |
|---|---|---|
| **언어 모델** | 다음에 무엇을 할지 정합니다 | 머리 |
| **도구** | 검색하기, 파일 읽고 쓰기, 계산하기, 코드 실행하기 | 손과 연장 |
| **반복** | 계획 → 실행 → 결과 확인 → 다음 계획 | 일하는 순서 |

</div>

- 목표를 받고, 다음에 할 일을 정하고, 도구를 쓰고, 결과를 읽고(결과는 <span class="hl">문맥 창에 들어갑니다</span>), 목표에 이르렀는지 판단합니다. 아니면 다시 돕니다.

- 9주차의 "한 번 틀리면 계속 틀린다"가 여기서 더 강하게 나타납니다.

- 이 실습에서 허용하는 범위:
  - 읽어도 되는 것: 이 과목의 강의 노트 (3~7주차 PDF). 해도 되는 것: 올린 자료 읽기, 웹 검색, 표나 파일 만들기.
  - 하지 않는 것: <span class="hl">개인 계정 연결</span>(메일, 캘린더, 저장소), 개인정보 입력, <span class="hl">되돌릴 수 없는 행동</span>(결제, 전송).

</div>

---
layout: prism
heading: "활동 1: 에이전트 관찰하기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 허용 범위 안에서 직접 해 봅니다. 무료 사용량이 다 떨어지면 짝의 계정으로 함께 하거나 교수자의 시연을 봅니다.

- 다음과 같은 일을 시킵니다. <span class="hl">"3~7주차 강의 노트에서 연도가 있는 사건을 모두 찾아, 연도순으로 표를 만들어 줘."</span>

- <span class="hl">에이전트가 단계마다 하는 일</span>을 기록합니다. 한 일, 쓴 도구, 결과.

- 다음을 살펴봅니다.
  - 모두 몇 단계를 거쳤습니까?
  - 도중에 <span class="hl">방향을 바꾼</span> 곳이 있습니까? 왜입니까?
  - <span class="hl">사람에게 물어본</span> 곳이 있습니까?

- 최종 결과를 강의 노트와 대조합니다. 빠진 사건이나 틀린 연도가 있습니까?

---
layout: prism
heading: "활동 2: 작업 흐름 설계하기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 에이전트에게 맡길 일 하나를 골라, 그 흐름을 <span class="hl">종이에 순서도로</span> 그립니다.
  - 매주 강의 노트가 올라오면 용어 표로 퀴즈를 만들어 조원에게 보내기
  - 조별 과제 자료 조사: 주제를 받아 자료를 찾고, 요약하고, 출처 목록 만들기
  - 동아리 행사 준비: 후보 날짜를 모으고, 장소를 알아보고, 공지 초안 쓰기

- 일을 <span class="hl">다섯에서 여덟 단계</span>로 나눕니다. 단계마다 적습니다. 무엇을 하는가, 필요한 도구, 입력, 출력.

- 단계는 상자로, 순서는 화살표로 그립니다. 조건에 따라 갈리는 곳에는 마름모를 그립니다.

- 에이전트에게 줄 <span class="hl">권한</span>을 따로 적습니다. 읽어도 되는 것, 써도 되는 것, 보내도 되는 것.

<div class="sub-item">

권한은 최소로: "혹시 필요할까 봐" 권한을 주지 않습니다. 읽기만 하면 되는 단계에는 읽기 권한만 줍니다.

</div>

</div>

---
layout: prism
heading: "활동 3: 실패 지점과 확인 지점 (10분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- 순서도에 두 가지를 두 색으로 표시합니다.

- <span class="hl">틀릴 수 있는 지점</span>. 단계마다 묻습니다.
  - 이 단계에서 틀린 결과가 나올 수 있는가? (환각, 잘못 읽기, 빠뜨리기)
  - 틀린 결과가 다음 단계로 그대로 넘어가는가?
  - 이 단계가 바깥의 글(웹 문서, 메일)을 읽는가? 그 안에 지시가 숨어 있을 수 있는가?

- <span class="hl">사람이 확인하는 지점</span>: 되돌릴 수 없는 행동(보내기, 지우기, 결제하기) <span class="hl">앞</span>, 그리고 틀리면 피해가 큰 단계 <span class="hl">뒤</span>.

- 확인 지점마다 <span class="hl">무엇을 어떻게 확인하는지</span> 한 줄로 적습니다. "확인한다"로는 부족합니다.
  - "퀴즈를 보내기 전에, 정답 다섯 개를 강의 노트의 용어 표와 대조한다."

- 옆 조와 순서도를 바꿔 봅니다. 그들이 놓친 실패 지점 하나를 찾습니다.

<div class="sub-item">

모든 단계에 확인을 넣으면 사람이 다 하는 것과 같습니다. 정말 필요한 두세 곳을 고릅니다.

</div>

</div>

---
layout: prism
heading: "활동 4: 우리 프로젝트의 한계 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">프로젝트 팀</span>끼리 모여 같은 분석을 우리 결과물에 적용합니다.
  - 결과물에서 <span class="hl">AI가 맡는 부분</span>을 적습니다.
  - 그 부분이 틀릴 수 있는 <span class="hl">방식 세 가지</span>를 적습니다.
  - 그럴 때 <span class="hl">누가 어떻게 곤란해지는지</span> 적습니다.
  - 각각에 대해 <span class="hl">넣어 둔(또는 넣을) 확인 방법</span>을 적습니다.

<div style="margin: 0.4rem auto 0 auto; width: 94%; font-size: 0.8em;">

| AI가 맡는 부분 | 틀릴 수 있는 방식 | 누가 곤란해지는가 | 우리의 확인 방법 |
|---|---|---|---|
| | | | |

</div>

- 이것을 발표의 <span class="hl">"한계" 부분</span>에 넣습니다.

- 이번 주 팀 프로젝트: <span class="hl">기능을 더하고 검증을 시작합니다</span>.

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

- <span class="hl">작업 흐름 설계</span> (실패 지점과 확인 지점을 표시한 순서도), 한 조에 하나. 종이에 그린 것을 찍은 사진도 됩니다.

- <span class="hl">단계 표와 권한 목록</span>, 한 조에 하나

- <span class="hl">프로젝트 한계 표</span>, 프로젝트 팀에 하나

- <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 에이전트가 가장 틀리기 쉬운 단계는 어디였습니까?
  - 확인 지점을 어디에 둘지 정할 때 무엇을 가장 크게 고려했습니까?
  - 이 일은 에이전트에게 맡기는 편이 낫습니까, 직접 하는 편이 낫습니까? 그것은 무엇에 달려 있습니까?

---
layout: prism
heading: 정리와 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주: AI는 <span class="hl">틀릴 수 있고 책임을 질 수 없습니다</span>. 이해하든 아니든 검증이 필요하고, 결정은 사람의 몫입니다. 무엇을 맡길지는 <span class="hl">피해의 크기, 확인하기 쉬운 정도, 되돌릴 수 있는지</span>로 정합니다.

- 실습에서는 에이전트가 일하는 모습을 보고, 작업 흐름을 설계하고, <span class="hl">어디서 틀릴 수 있고 어디서 사람이 확인하는지</span>를 표시했습니다.

- <span class="hl">다음 주 (13주차)</span>: AI융합의 실제와 앞으로의 길
  - A회차: AI융합의 실제, 뇌와 컴퓨터를 잇다, 앞으로의 길
  - B회차: 프로젝트 워크숍
  - 수업 전에: 강의 노트의 13주차 개요 페이지를 읽어 옵니다.

- 팀 프로젝트: 다음 주 목요일 워크숍에 동작하는 결과물을 가져옵니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
