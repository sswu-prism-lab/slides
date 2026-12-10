---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 9 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-9/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">9주차: 거대 언어 모델은 어떻게 작동하는가</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span class="text-gray-900 dark:text-gray-100">거대 언어 모델</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">토큰과 다음 토큰 예측</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">문맥을 읽는 법: 어텐션</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">학습에서 대화까지</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 프롬프트 설계 심화</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">네 가지 기법 써 보기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">한 가지만 바꿔 비교하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 번 고쳐 쓰기</p>
  </div>
</div>

---
layout: prism
heading: "3부: 2주차에서 여기까지"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 2주차를 한 문장으로: <span class="hl">언어 모델은 지금까지의 글을 읽고, 다음에 올 말에 확률을 매깁니다.</span> 그때는 "모델"을 열어 보지 않았습니다. 이제 열어 볼 준비가 되었습니다.

<div style="margin: 0.6rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 2부에서 배운 것 | 거대 언어 모델에서의 역할 |
|---|---|
| 뉴런과 가중치 (3주차) | 모델은 가중치 수십억 개 이상으로 이루어진 신경망입니다 |
| 틀린 만큼 고친다 (5–6주차) | 다음 토큰을 틀리면 그만큼 가중치를 고치며 학습합니다 |
| 역전파와 여러 층 (6주차) | 수십 층을 쌓고 역전파로 학습시킵니다 |
| 낱말 벡터 (7주차) | 토큰 하나하나를 숫자의 묶음으로 바꿔 계산을 시작합니다 |

</div>

- 원리를 알면 모델이 왜 어떤 질문에는 잘 답하고 어떤 질문에는 틀리는지, <span class="hl">질문을 어떻게 써야 하는지</span>가 보입니다.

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

- 모델은 글을 <span class="hl">어떤 단위로</span> 읽고 쓸까요?

- 같은 낱말이 문맥에 따라 다른 뜻이 되는 것을 모델은 어떻게 다룰까요?

- 다음 말 맞히기만 배운 모델이 어떻게 <span class="hl">질문에 답하는 대화 상대</span>가 될까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">토큰과 다음 토큰 예측</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">토큰: 모델이 읽는 단위</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">한 번에 한 토큰</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">대화도 이어 쓰기이다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문맥을 읽는 법: 어텐션</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">학습에서 대화까지</span></p>
  </div>

</div>

---
layout: prism
heading: "토큰: 모델이 읽는 단위"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델은 글을 글자 단위로도, 낱말 단위로도 읽지 않습니다. 그 사이의 단위인 <span class="hl">토큰</span>으로 읽습니다. 토큰은 낱말이거나 낱말의 조각입니다.

- 모델이 아는 모든 토큰의 목록이 <span class="hl">어휘</span>이며, 보통 수만에서 십만 개 남짓입니다. 토큰마다 번호가 있습니다. 모델에게 글은 <span class="hl">숫자의 열</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.8em;">

| 단계 | 일어나는 일 | 예 |
|:---:|---|---|
| 1 | 글을 토큰으로 나눕니다 | "인공", "지능", "은", … |
| 2 | 토큰을 번호로 바꿉니다 | 4821, 9307, 112, … |
| 3 | 번호마다 정해진 **임베딩**을 꺼냅니다 | 번호 하나가 숫자 수백에서 수천 개의 묶음이 됩니다 |

</div>

- <span class="hl">임베딩</span>은 7주차의 낱말 벡터입니다. 그 값도 학습으로 정해지며, 모델의 가중치의 일부입니다.

---
layout: prism
heading: "Playground: 글을 토큰으로 나누기"
---

<NotesPg :zoom="1.0"><TokenPlay lang="ko" /></NotesPg>

---
layout: prism
heading: "연습: 왜 토큰인가"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델이 글을 <span class="hl">낱말 단위</span>로 읽는다면 어떤 문제가 생길까요?

- <span class="hl">글자 단위</span>로 읽는다면 어떨까요?

- 토큰이 왜 <span class="hl">그 사이의</span> 단위인지 생각해 보세요.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 왜 토큰인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">낱말 단위의 문제</span>: 세상의 낱말에는 끝이 없습니다. 새 낱말, 고유명사, 오타, 다른 언어가 계속 나오고, 어휘에 없는 낱말은 아예 다룰 수 없습니다.

- <span class="hl">글자 단위의 문제</span>: 어떤 글이든 다룰 수 있지만, 글자 하나에는 뜻이 거의 없습니다. 열이 훨씬 길어져 계산 비용이 커집니다.

- <span class="hl">토큰은 둘 사이의 절충입니다.</span> 자주 쓰는 낱말은 통째로 두고, 드문 낱말은 조각으로 나눠 무엇이든 다룰 수 있게 합니다.

- 토큰으로 설명되는 것:
  - <span class="hl">글자 수를 세지 못합니다.</span> 글자가 아니라 토큰을 보기 때문입니다.
  - <span class="hl">산수에 약합니다.</span> 긴 숫자가 자릿수와 무관하게 쪼개집니다.
  - <span class="hl">길이와 비용은 토큰으로 셉니다.</span>

</div>

---
layout: prism
heading: 한 번에 한 토큰
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델의 계산 한 번은 <span class="hl">토큰 하나</span>를 내놓습니다. 긴 답은 이 계산을 되풀이해 만듭니다.
  - 지금까지의 토큰을 모두 넣습니다. 모델은 어휘의 모든 토큰에 대해 "다음에 올 확률"을 계산합니다.
  - 그 확률에 따라 토큰 하나를 고르고, 열의 끝에 붙입니다.
  - 되풀이합니다. "끝" 토큰이 뽑히면 멈춥니다.

- 답이 조금씩 흘러나오는 것처럼 보이는 것은 연출이 아닙니다. 실제로 토큰이 하나씩 만들어지고 있습니다.

- 한 번 내놓은 토큰은 <span class="hl">되돌릴 수 없습니다</span>. 앞에서 틀린 말을 하면 그것이 문맥의 일부가 되어 뒤에 영향을 줍니다.

- 2주차의 "여러 단계의 추론에서 한 번 틀리면 그 뒤가 모두 틀린다"의 이유입니다.

---
layout: prism
heading: 대화도 이어 쓰기이다
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 대화형 AI 서비스는 대화 전체를 <span class="hl">하나의 긴 글</span>로 만들어 모델에 넣습니다. 모델은 마지막 줄 뒤를 이어 씁니다.

```text
[시스템] 당신은 도움이 되는 AI 어시스턴트입니다. …
[사용자] 뉴런이 뭐야?
[어시스턴트] 뉴런은 신호를 받아 처리하고 전달하는 뇌의 세포입니다. …
[사용자] 더 짧게 말해 줘.
[어시스턴트]
```

- 모델은 대화를 <span class="hl">기억하지 않습니다</span>. 매번 대화 전체를 처음부터 다시 읽습니다.

- 맨 위의 <span class="hl">시스템 프롬프트</span>는 서비스가 미리 넣어 둔 지시문입니다. 우리 눈에는 보이지 않지만 모든 답에 영향을 줍니다.

- 우리가 쓰는 <span class="hl">프롬프트</span>는 "모델이 이어 쓸 글의 앞부분"입니다. 좋은 프롬프트는 그 뒤에 좋은 답이 자연스럽게 이어지는 글입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토큰과 다음 토큰 예측</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">문맥을 읽는 법: 어텐션</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">같은 낱말, 다른 뜻</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">어텐션: 누구를 얼마나 참고할 것인가</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">트랜스포머</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">학습에서 대화까지</span></p>
  </div>

</div>

---
layout: prism
heading: "어텐션: 누구를 얼마나 참고할 것인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- "<span class="hl">배</span>가 고프다", "<span class="hl">배</span>를 타고 간다", "<span class="hl">배</span>를 깎아 먹는다". 같은 토큰이고 처음 꺼낸 임베딩도 같지만 뜻은 전혀 다릅니다. 우리는 <span class="hl">주변의 낱말을 보고</span> 구별합니다.

- 각 토큰은 문맥의 다른 토큰들을 참고해 자신의 벡터를 고쳐야 합니다. 이 계산이 <span class="hl">어텐션</span>입니다.
  - 토큰은 다른 모든 토큰에 <span class="hl">"나와 얼마나 관련이 있는가"</span>의 점수를 매깁니다.
  - 점수를 합이 1인 <span class="hl">가중치</span>로 바꿉니다.
  - 다른 토큰들의 벡터를 그 비율대로 섞어 <span class="hl">자신의 벡터에 더합니다</span>.

- 문장의 모든 토큰이 동시에 이 일을 합니다.

- 어떤 낱말을 얼마나 참고할지의 규칙은 <span class="hl">사람이 써 넣지 않습니다</span>. 그 규칙도 가중치로 이루어져 있고, 다음 토큰을 잘 맞히도록 학습하는 과정에서 정해집니다.

</div>

---
layout: prism
heading: "Playground: 한 낱말이 참고하는 낱말"
---

<NotesPg :zoom="1.0"><AttentionPlay lang="ko" /></NotesPg>

---
layout: prism
heading: "연습: 무엇을 가리키는가"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음 두 문장에서 "그것"은 각각 무엇을 가리킬까요?
  - (1) "트로피가 가방에 들어가지 않았다. <span class="hl">그것</span>이 너무 컸기 때문이다."
  - (2) "트로피가 가방에 들어가지 않았다. <span class="hl">그것</span>이 너무 작았기 때문이다."

- "그것"이 올바른 낱말을 참고하려면 문법 말고 <span class="hl">무엇을 더</span> 알아야 할까요?

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 무엇을 가리키는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- (1) "그것"은 <span class="hl">트로피</span>입니다. 너무 큰 물건은 들어가지 않습니다. (2) "그것"은 <span class="hl">가방</span>입니다. 담는 쪽이 너무 작으면 들어가지 않습니다.

- 두 문장은 낱말 하나만 다르고 문법 구조는 똑같습니다.

- 문법만으로는 답할 수 없습니다. <span class="hl">세상에 대한 지식</span>이 필요합니다. 물건이 다른 물건에 들어가려면 크기가 어때야 하는지를 알아야 합니다.

- 이런 문장은 오랫동안 기계에게 매우 어려웠습니다. 규칙으로 풀려면 세상의 모든 상식을 써 넣어야 하기 때문입니다.

- 오늘날의 거대 언어 모델은 이런 문제를 대부분 맞힙니다. 다음 토큰을 맞히려고 학습하는 동안, 어텐션이 이런 관계를 찾아내도록 가중치가 맞춰졌습니다. 그것을 "이해"라고 부를 수 있는지는 12주차에 다룹니다.

</div>

---
layout: prism
heading: "층을 쌓는다: 트랜스포머"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 어텐션을 한 번 거치면 각 토큰의 벡터에 문맥이 조금 반영됩니다. 이것을 <span class="hl">여러 층</span>에 걸쳐 되풀이합니다. 시각의 계층적 처리와 닮았습니다.

<div style="margin: 0.5rem auto 0 auto; width: 84%; font-size: 0.8em;">

| 층 | 벡터가 주로 담는 것 (대략적인 경향) |
|---|---|
| 아래쪽 | 낱말의 형태, 품사, 가까운 낱말과의 관계 |
| 가운데 | 문장의 구조, 누가 무엇을 했는가, 대명사가 가리키는 것 |
| 위쪽 | 글 전체의 주제와 흐름, 다음에 올 내용에 대한 단서 |

</div>

- 맨 위층에서 나온 마지막 토큰의 벡터로 <span class="hl">다음 토큰의 확률</span>을 계산합니다.

- 어텐션 층을 쌓아 만든 구조가 <span class="hl">트랜스포머</span>입니다 (2017).

- 이름은 사람의 "주의"에서 빌려 왔지만, <span class="hl">영감을 얻은</span> 것과 복사한 것은 다릅니다.

</div>

---
layout: prism
heading: 트랜스포머가 가져온 것
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 트랜스포머 이전의 언어 신경망은 글을 <span class="hl">앞에서부터 한 토큰씩</span> 읽었습니다. 멀리 떨어진 낱말 사이의 관계를 놓치기 쉬웠고, 학습이 느렸습니다.

- 트랜스포머에서는 모든 토큰이 서로를 <span class="hl">직접, 동시에</span> 참고합니다.
  - 멀리 떨어진 낱말도 한 번에 이어집니다.
  - 계산을 병렬로 할 수 있어 GPU에 잘 맞습니다.

- 6주차의 "데이터, 계산 능력, 알고리즘"으로 말하면, <span class="hl">방대한 데이터와 큰 계산 능력을 남김없이 쓸 수 있게 해 준 알고리즘</span>이었습니다.

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| | 6주차의 퍼셉트론 | 오늘날의 거대 언어 모델 |
|---|---|---|
| 가중치(**매개변수**)의 수 | 3개 | 수십억에서 수천억 개 이상 |
| 학습 데이터 | 점 12개 | 사람이 평생 읽을 수 없는 양의 글 |
| 학습 원리 | 틀린 만큼 고친다 | **같습니다** |

</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토큰과 다음 토큰 예측</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문맥을 읽는 법: 어텐션</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">학습에서 대화까지</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">사전학습, 그리고 대화 상대로</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">온도와 문맥 창</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">환각을 다시 보기</span></p>
  </div>

</div>

---
layout: prism
heading: "사전학습: 다음 토큰 맞히기"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 학습의 첫 단계는 <span class="hl">사전학습</span>입니다. 과제는 하나입니다. <span class="hl">다음 토큰 맞히기</span>.
  - 글의 앞부분을 모델에 넣습니다. 모델은 다음 토큰의 확률을 냅니다.
  - 실제로 있던 토큰과 비교합니다. 역전파로 <span class="hl">틀린 만큼</span> 가중치를 고칩니다.

- 이것을 방대한 글의 모든 위치에서 되풀이합니다.

- 사람이 정답을 달아 줄 필요가 없습니다. <span class="hl">정답이 글 자체에 있기</span> 때문입니다. 그래서 인터넷의 글, 책, 코드를 그대로 학습에 쓸 수 있었습니다.

- 다음 토큰을 맞히려면 무엇을 알아야 할까요? "프랑스의 수도는 ___"에는 지리가, "3 더하기 4는 ___"에는 산수가, "범인은 ___"에는 줄거리 전체가 필요합니다.

- 과제는 단순하지만, <span class="hl">그 과제를 잘하는 데 필요한 것은 단순하지 않습니다</span>.

</div>

---
layout: prism
heading: 이어 쓰는 기계에서 대화 상대로
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- 사전학습만 한 모델은 <span class="hl">글을 이어 쓰는 기계</span>입니다. 질문을 주면 답하지 않고 비슷한 질문을 더 늘어놓을 수도 있습니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 단계 | 하는 일 | 얻는 것 |
|---|---|---|
| **사전학습** | 방대한 글에서 다음 토큰 맞히기 | 언어와 세상에 대한 넓은 지식 |
| **미세조정** | 사람이 만든 "질문과 좋은 답" 예시로 더 학습 | 지시를 따르고 질문에 답하는 방식 |
| **사람의 평가 반영** | 여러 답 가운데 사람이 더 좋다고 고른 쪽으로 조정 | 더 도움이 되고, 해롭지 않은 답 |
| **시스템 프롬프트** | 학습이 아니라, 대화 맨 앞에 지시문을 넣음 | 서비스마다 다른 말투와 규칙 |

</div>

- 사전학습에서 얻는 것은 넓은 <span class="hl">지식</span>이고, 그 뒤의 단계가 <span class="hl">그 지식을 쓰는 태도</span>를 정합니다.

- 1주차 실습에서 두 도구의 답이 달랐던 이유 가운데 하나입니다.

</div>

---
layout: prism
heading: "온도: 같은 질문에 다른 답"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- "그 확률에 따라 토큰 하나를 고른다"고 했습니다. <span class="hl">얼마나 고르게 뽑을지</span>를 정하는 값이 <span class="hl">온도</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 86%; font-size: 0.8em;">

| 온도 | 확률의 모양 | 답의 성격 |
|---|---|---|
| 낮다 | 점수가 가장 높은 토큰에 몰립니다 | 매번 비슷하고 안전한 답 |
| 중간 | 점수에 따라 적당히 퍼집니다 | 자연스럽고 다양한 답 |
| 높다 | 고르게 퍼집니다 | 엉뚱하고 예측하기 어려운 답 |

</div>

- 같은 질문에 답이 매번 다른 이유입니다. 모델은 확률만 내고, 거기서 <span class="hl">뽑는</span> 과정에 우연이 들어갑니다.

- 4주차의 <span class="hl">탐험과 활용</span>과 닮았습니다. 낮은 온도는 활용, 높은 온도는 탐험입니다.

<div class="sub-item">

이름은 물리학에서 왔습니다. 낮은 온도에서 입자는 에너지가 가장 낮은 상태에 모이고, 높은 온도에서는 여러 상태에 고르게 퍼집니다. 그 분포를 나타내는 식이 모델이 토큰을 고르는 식과 같은 모양입니다.

</div>

</div>

---
layout: prism
heading: "Playground: 온도"
---

<NotesPg :zoom="0.8"><TempPlay lang="ko" /></NotesPg>

---
layout: prism
heading: "연습: 낮은 온도인가, 높은 온도인가"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음 두 가지 일에는 각각 <span class="hl">낮은</span> 온도와 <span class="hl">높은</span> 온도 가운데 어느 쪽이 알맞을까요? 이유도 적어 보세요.
  - (1) 계약서의 날짜와 금액을 뽑아 표로 정리하기
  - (2) 동아리 이름 후보 스무 개 만들기

- 그리고, 온도를 낮추면 <span class="hl">환각이 사라질까요</span>?

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 낮은 온도인가, 높은 온도인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">낮은 온도.</span> 정답이 하나이고 결과가 매번 같아야 합니다. 다양함은 필요 없습니다.

- (2) <span class="hl">높은 온도.</span> 뻔하지 않은 후보가 많이 필요합니다. 일부가 엉뚱해도 괜찮습니다. 고르는 것은 사람입니다.

- <span class="hl">온도를 낮춘다고 환각이 사라지지 않습니다.</span> 온도는 모델이 낸 확률에서 토큰을 뽑는 방식만 바꿉니다.

- 모델이 틀린 답에 가장 높은 확률을 주었다면, 온도를 낮출수록 그 틀린 답을 더 확실하게 냅니다 (2주차의 "오스트레일리아의 수도는 시드니").

- 온도를 낮추면 답이 <span class="hl">일정해질</span> 뿐, <span class="hl">옳아지지는</span> 않습니다.

---
layout: prism
heading: 문맥 창과 모델이 아는 것의 경계
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 모델이 한 번에 받아들일 수 있는 토큰 수에는 한계가 있습니다. 이것이 <span class="hl">문맥 창</span>입니다. 시스템 프롬프트, 대화 전체, 올린 자료가 모두 이 안에 들어가야 합니다.
  - 아주 긴 대화에서는 앞의 내용을 놓칩니다. 새 대화를 열면 이전 대화를 모릅니다.
  - 자료를 주면 답이 좋아집니다. 필요한 내용이 창 안에 들어오기 때문입니다 (3주차 실습).

- 모델의 지식은 가중치에 있고, 가중치는 학습이 끝나면 바뀌지 않습니다. <span class="hl">지식 기준 시점</span> 이후의 일은 모릅니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 길 | 내용 | 특징 |
|---|---|---|
| **가중치** | 학습할 때 본 글에서 배운 것 | 넓지만 흐릿합니다. 출처를 정확히 대지 못합니다. 기준 시점 이후는 없습니다 |
| **문맥 창** | 지금 창 안에 들어 있는 글 | 좁지만 정확합니다. 검색 결과, 올린 파일, 앞의 대화 |

</div>

- 4주차 실습의 "기억으로 답하기"와 "찾아서 답하기"가 바로 이 두 길의 구분입니다.

</div>

---
layout: prism
heading: 환각을 다시 보기
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.92em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 2주차에 본 현상 | 이번 주에 본 원리 |
|---|---|
| 그럴듯하지만 틀린 답을 자신 있게 합니다 | 모델은 **확률이 높은 토큰**을 낼 뿐, 사실 여부를 따로 확인하는 단계가 없습니다 |
| 모른다고 하지 않고 지어냅니다 | "모릅니다"보다 그럴듯한 답이 이어질 확률이 높은 경우가 많습니다 |
| 참고문헌을 지어냅니다 | **형식**은 많이 보았지만, 가중치에 든 지식은 흐릿합니다 |
| 숫자와 계산을 틀립니다 | 숫자가 자릿수와 무관하게 토큰으로 쪼개집니다 |
| 최근 일을 모릅니다 | 지식 기준 시점 이후의 글은 가중치에 없습니다 |
| 한 번 틀리면 계속 틀립니다 | 내놓은 토큰은 되돌릴 수 없고, 다음 토큰의 문맥이 됩니다 |

</div>

- 환각은 고장이 아니라 <span class="hl">이런 방식으로 만든 모델의 기본 성질</span>입니다. 줄일 수는 있지만 없앨 수는 없습니다.

- 줄이는 방법: <span class="hl">필요한 사실을 문맥 창에 넣습니다</span>. 그리고 2주차의 결론은 그대로입니다. <span class="hl">AI 바깥의 자료로 검증합니다.</span>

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

- 모델은 <span class="hl">토큰</span>으로 읽고 쓰며, <span class="hl">한 번에 한 토큰</span>을 내고, 내놓은 토큰은 되돌리지 못합니다. 대화는 하나의 긴 글을 이어 쓰는 것이고, <span class="hl">프롬프트</span>는 그 글의 앞부분입니다.

- <span class="hl">어텐션</span>으로 각 토큰이 다른 토큰을 참고해 벡터를 문맥에 맞게 고칩니다. 어텐션 층을 쌓은 것이 <span class="hl">트랜스포머</span>입니다.

- <span class="hl">사전학습</span>은 다음 토큰을 맞히고 틀린 만큼 고치는 것입니다. 미세조정과 사람의 평가가 이어 쓰는 기계를 대화 상대로 만듭니다.

- <span class="hl">온도</span>는 답을 일정하게 할 뿐 옳게 하지는 않습니다. <span class="hl">문맥 창</span>은 모델이 한 번에 볼 수 있는 만큼입니다.

- 모델이 아는 길은 둘입니다. <span class="hl">가중치</span>(넓지만 흐릿함)와 <span class="hl">문맥 창</span>(좁지만 정확함). 환각은 기본 성질이며, 검증은 여전히 필요합니다.

</div>

---
layout: prism
heading: 팀 구성 안내
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 팀은 <span class="hl">4인 1조</span>입니다.

- 구성은 <span class="hl">자유</span>입니다. 무작위 배정을 원하는 학생은 교수자에게 알리면, 교수자가 무작위로 팀을 짜 배정합니다.

- 구성 마감: <span class="hl">9주차 목요일 수업 전까지</span>.

- 이번 주에 팀 프로젝트를 함께할 팀을 정합니다.

- 프로젝트의 내용과 기획서 쓰는 법은 10주차 3절에서 다룹니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">9주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 프롬프트 설계 심화</p>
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

- 프롬프트를 <span class="hl">모델이 이어 쓸 글의 앞부분</span>으로 설계합니다.

- 네 가지 기법을 써 봅니다. <span class="hl">역할, 예시, 단계 나누기, 출력 형식</span>.

- <span class="hl">한 가지만</span> 다른 두 프롬프트를 비교합니다.

- 세 번 고쳐 쓰며 무엇을 왜 바꿨는지 기록합니다. 2인 1조로 진행하며, Claude를 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 20분 | 1. 네 가지 기법 써 보기 |
| 15분 | 2. 한 가지만 바꿔 비교하기 |
| 20분 | 3. 세 번 고쳐 쓰기 |
| 10분 | 결과 공유 |
| 5분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: 원리에서 나오는 네 가지 기법
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 기법 | 하는 일 | 왜 통하는가 (화요일 강의) |
|---|---|---|
| **역할 주기** | "너는 1학년을 가르치는 조교야"처럼 누구로서 답할지 정합니다 | 그 역할의 사람이 쓴 글이 이어지는 것이 자연스러워집니다 |
| **예시 보여 주기** | 원하는 입력과 출력의 예를 한두 개 먼저 줍니다 | 모델은 앞의 글의 **모양**을 이어 씁니다. 설명보다 예시가 정확합니다 |
| **단계 나누기** | "먼저 ~하고, 그다음 ~해"처럼 순서를 정해 줍니다 | 모델은 한 번에 한 토큰씩 씁니다. 중간 과정을 글로 쓰게 하면 그것이 다음 토큰의 문맥이 됩니다 |
| **출력 형식 정하기** | 표, 목록, 글자 수, 항목 이름을 정해 줍니다 | 형식이 정해지면 이어 쓸 수 있는 글의 범위가 좁아집니다 |

</div>

- 이 기법들은 마법의 주문이 아닙니다. 모두 하나의 원리에서 나옵니다. <span class="hl">모델은 앞의 글을 이어 씁니다</span>.

---
layout: prism
heading: "활동 1: 네 가지 기법 써 보기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- 과제는 하나로 고정합니다. <span class="hl">"어텐션"을 고등학생에게 설명하는 글 만들기.</span> 기준 프롬프트 "어텐션을 설명해 줘."를 입력하고 답을 저장합니다.

- 아래 프롬프트를 각각 <span class="hl">새 대화</span>에서 입력합니다. 기준에 기법을 하나씩 더한 것입니다.
  - <span class="hl">역할</span>: "너는 고등학교 정보 선생님이야. 어텐션을 설명해 줘."
  - <span class="hl">예시</span>: "아래 예시와 같은 방식으로 어텐션을 설명해 줘. 예시: &#91;합성곱&#93; 사진 위에 작은 돋보기를 한 칸씩 옮기며 같은 무늬를 찾는 것. 비유: 틀린 그림 찾기에서 한 구역씩 훑어보기."
  - <span class="hl">단계</span>: "어텐션을 설명해 줘. 먼저 해결하려는 문제를 한 문장으로 쓰고, 다음에 예문 하나로 보여 주고, 마지막에 한 문장으로 정리해 줘."
  - <span class="hl">형식</span>: "어텐션을 설명해 줘. 세 문장 이내로, 수식 없이, 마지막 줄에는 핵심 낱말 세 개를 적어 줘."

- 다섯 개의 답을 표로 나란히 놓습니다. 길이, 고등학생이 이해할 만한가, 강의 노트와 맞는가, 눈에 띄는 점. 어느 기법이 답을 가장 많이 바꿨습니까?

</div>

---
layout: prism
heading: "활동 2: 한 가지만 바꿔 비교하기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 프롬프트를 고칠 때 여러 곳을 한꺼번에 바꾸면 무엇이 효과가 있었는지 알 수 없습니다.

- 활동 1에서 가장 잘된 프롬프트를 고릅니다. 이것을 <span class="hl">A</span>라고 합니다. A에서 <span class="hl">딱 한 곳만</span> 바꿔 <span class="hl">B</span>를 만듭니다 (역할만, 예시 하나 더, 길이 제한만).

- A와 B를 <span class="hl">각각 두 번씩, 새 대화에서</span> 실행합니다 (모두 네 번).

- 확인합니다.
  - A를 두 번 실행한 두 답은 얼마나 다릅니까? (이 차이는 <span class="hl">온도</span>에서 옵니다.)
  - A와 B의 차이가 같은 프롬프트를 두 번 실행한 차이보다 <span class="hl">큽니까</span>?

<div class="sub-item">

한 번씩만 비교하면 프롬프트를 바꿔서 답이 달라졌는지, 우연히 달라졌는지 알 수 없습니다. 6주차의 "훈련 데이터의 우연한 흔들림"과 같은 문제입니다.

</div>

</div>

---
layout: prism
heading: "활동 3: 세 번 고쳐 쓰기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- 과제 하나를 고릅니다. 3~7주차 가운데 한 주의 <span class="hl">복습 퀴즈 다섯 문제</span> / 이번 주 노트 한 절의 <span class="hl">발표용 한 쪽 요약</span> / <span class="hl">팀 프로젝트 아이디어 세 개를 표로</span> (문제, 사용자, 필요한 AI 기능).

- 처음 프롬프트를 써서 실행합니다(1차). 결과에서 <span class="hl">마음에 들지 않는 점 딱 하나</span>를 적습니다. "별로다"가 아니라 "문제가 모두 암기를 묻는다"처럼.

- 그 점을 고치도록 프롬프트를 바꿔 다시 실행합니다(2차). 한 번 더 되풀이합니다(3차). 최종 결과에 <span class="hl">사실 오류</span>가 없는지 강의 노트와 대조합니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.78em;">

| 차수 | 프롬프트에서 바꾼 것 | 왜 바꿨는가 | 결과가 어떻게 달라졌는가 |
|:---:|---|---|---|
| 1차 | (처음 프롬프트) | | |
| 2차 | | | |
| 3차 | | | |

</div>

<div class="sub-item">

프롬프트를 잘 써도 환각은 사라지지 않습니다. 프롬프트는 답의 <b>형식과 방향</b>을 바꿀 뿐, 모델이 모르는 사실을 알게 하지는 못합니다.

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

- 한 조에 하나, A4 한 쪽 이내로 냅니다.
  - <span class="hl">활동 1의 비교표</span>
  - <span class="hl">프롬프트 수정 기록</span>: 활동 3의 세 차수
  - <span class="hl">최종 프롬프트 전문</span>과 그 결과에서 찾은 오류 (없으면 "없음"이라고 쓰고 무엇과 대조했는지 적습니다)
  - <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 네 가지 기법 가운데 앞으로 가장 자주 쓸 것은 무엇입니까?
  - 프롬프트를 고쳐서 나아진 것은 무엇이고, 아무리 고쳐도 나아지지 않은 것은 무엇입니까?
  - 프롬프트를 잘 쓰는 능력과 답이 맞는지 판단하는 능력 가운데 어느 쪽이 더 중요하다고 생각합니까?

</div>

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

- 이번 주: 모델은 <span class="hl">한 번에 한 토큰씩 글을 이어 씁니다</span>. 어텐션이 문맥을 읽고, 다음 토큰 맞히기로 학습한 뒤 미세조정을 거쳐 대화 상대가 됩니다. 온도, 문맥 창, 환각은 모두 이 원리에서 나옵니다.

- 실습에서는 프롬프트를 <span class="hl">모델이 이어 쓸 글의 앞부분</span>으로 설계하고, 한 번에 한 가지만 바꾸고, 세 번 고쳐 썼습니다.

- <span class="hl">다음 주 (10주차)</span>: AI와 함께 만들기
  - A회차: 소프트웨어는 어떻게 만들어지는가, AI와 함께 코드 쓰기, 팀 프로젝트 기획하기
  - B회차: 말로 만드는 웹페이지
  - 수업 전에: 강의 노트의 10주차 개요 페이지를 읽어 옵니다.

- 팀 구성 마감: <span class="hl">9주차 목요일 수업 전까지</span>.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
