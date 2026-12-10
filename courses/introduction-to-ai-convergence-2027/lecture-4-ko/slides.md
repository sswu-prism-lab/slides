---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 4 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-4/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">4주차: 지능의 진화: 왜 학습하는가</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span class="text-gray-900 dark:text-gray-100">지능의 진화</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">생명, 유전자, 그리고 뇌</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">반사에서 학습으로</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">탐험과 활용</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: AI로 조사하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기억으로 답하기와 찾아서 답하기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">주제 조사</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">출처 확인 세 단계</p>
  </div>
</div>

---
layout: prism
heading: 3주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 뉴런은 <span class="hl">더하고, 비교하고, 내보냅니다</span>. 입력에 가중치를 곱해 더하고, 합이 문턱값을 넘으면 발화합니다.

- McCulloch–Pitts 뉴런으로 논리 게이트를 만듭니다. 뉴런 하나로는 XOR를 계산할 수 없고, <span class="hl">뉴런을 이으면</span> 됩니다.

- 그 모형에서 가중치는 모두 <span class="hl">사람이 정했습니다</span>. 학습하지 않았습니다.

- 이번 주: 생물은 왜 <span class="hl">학습</span>하게 되었을까요?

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

- 뇌는 <span class="hl">무엇을 하려고</span> 생겨났을까요?

- 유전자가 행동을 모두 정해 주면 될 텐데, 왜 굳이 <span class="hl">배워야</span> 할까요?

- 이미 아는 좋은 것을 고를까요, 모르는 것을 시험해 볼까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">생명, 유전자, 그리고 뇌</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뇌 없이도 고른다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뇌는 움직이기 위해 있다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">유전자가 뇌에게 맡긴 일</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반사에서 학습으로</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">탐험과 활용</span></p>
  </div>

</div>

---
layout: prism
heading: 지능의 정의로 돌아가기
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 1주차: <span class="hl">지능은 상황을 파악하고 목표에 알맞은 행동을 고르는 능력입니다.</span>

- 생물의 목표는 무엇일까요? 생명의 가장 기본적인 특징은 <span class="hl">자기 복제</span>입니다. 자신을 유지하고 자손을 남기는 것입니다.

- 그러므로 지능은 사람만 가진 특별한 능력이 아닙니다. <span class="hl">변하는 환경에서 살아남기 위해 결정을 내리는 능력</span>입니다.

- 알맞은 행동을 고르는 데 꼭 뇌가 필요한 것은 아닙니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 생물 | 하는 일 | 방법 |
|---|---|---|
| 세균 | 먹이가 많은 쪽으로 이동합니다 | 농도가 높아지는 동안은 직진하고, 낮아지면 아무 방향으로 방향을 바꿉니다 |
| 식물 | 빛을 향해 자랍니다 | 줄기에서 빛을 덜 받는 쪽이 더 빨리 자라 줄기가 휩니다 |

</div>

- 이런 반응은 <span class="hl">고정되어</span> 있습니다. 변하지 않습니다.

</div>

---
layout: prism
heading: 뇌는 움직이기 위해 있다
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 신경계는 <span class="hl">움직이는 동물</span>에게 나타납니다. 식물과 균류에는 뇌가 없습니다.

- <span class="hl">멍게</span>의 일생이 이것을 잘 보여 줍니다.
  - 어린 멍게는 올챙이처럼 헤엄치며 자리 잡을 곳을 찾습니다. 이때는 단순한 뇌와 신경삭이 있습니다.
  - 바위에 붙고 나면 다시는 움직이지 않습니다. 그리고 더는 필요 없는 신경계의 상당 부분을 흡수합니다.

- 움직이는 동물은 매 순간 결정해야 합니다. 어디로 갈지, 다가갈지 달아날지, 먹을지 말지. 움직이지 않으면 결정할 것이 훨씬 적습니다.

<div class="sub-item">

뇌는 "생각하는 기관"이기 전에 <b>다음에 어떻게 움직일지를 정하는 기관</b>입니다. 보고, 듣고, 기억하는 것은 모두 더 나은 행동을 고르기 위한 것입니다.

</div>

</div>

---
layout: prism
heading: "연습: 나무에는 왜 뇌가 없는가"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 나무는 수백 년을 살며 환경의 변화를 많이 겪습니다.

- 나무에는 왜 <span class="hl">뇌가 없을까요</span>?

- 다음 사실을 염두에 두고 답해 보세요. <span class="hl">뇌를 만들고 유지하는 데는 비용이 듭니다.</span>

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 나무에는 왜 뇌가 없는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 뇌의 이점은 <span class="hl">행동을 빨리 고르는 것</span>입니다. 나무는 빨리 움직일 수 없으므로 빠른 결정이 쓸모없습니다.

- 나무도 환경에 반응합니다. 빛을 향해 자라고 계절에 따라 잎을 떨굽니다. 이런 느린 반응은 화학 신호와 생장만으로 처리할 수 있습니다.

- 한편 뇌는 <span class="hl">비싼 기관</span>입니다. 사람의 뇌는 몸무게의 약 2%이지만, 쉬고 있을 때 몸이 쓰는 에너지의 약 20%를 씁니다.

- 이점 없이 비용만 드는 기관은 진화에서 유지되지 않습니다. 멍게가 자리 잡은 뒤 신경계를 없애는 것도 같은 이야기입니다.

---
layout: prism
heading: 유전자가 뇌에게 맡긴 일
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 생물의 몸과 기본적인 행동 방식은 <span class="hl">유전자</span>에 적혀 있습니다. 유전자는 <span class="hl">자연선택</span>에 의한 <span class="hl">진화</span>로 바뀝니다. 문제는 <span class="hl">속도</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 86%; font-size: 0.8em;">

| 환경에 적응하는 방법 | 바뀌는 데 걸리는 시간 | 바뀌는 것 |
|---|---|---|
| 진화 | 여러 세대 | 유전자 |
| 학습 | 몇 초에서 몇 년 | 뇌 (시냅스의 세기) |
| 반사 | 천분의 몇 초 | 없습니다. 이미 정해져 있습니다 |

</div>

- 유전자는 오늘 나타난 포식자에 대응할 수 없습니다. 그래서 유전자는 직접 결정하는 대신 <span class="hl">결정을 내리는 기관</span>을 만들었습니다. 그것이 뇌입니다.
  - 유전자는 뇌의 구조와 "좋고 나쁨"의 기본값(배고픔, 통증, 단맛)을 정합니다.
  - 구체적으로 어떻게 행동할지는 뇌가 그 자리에서 정합니다.

<div class="sub-item">

주인과 직원: 주인은 모든 일을 일일이 지시할 수 없어 일을 맡기고 보상 규칙을 정합니다. 사람이 AI에게 일을 맡길 때도 "좋은 결과"를 정의해야 합니다. (12주차)

</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">생명, 유전자, 그리고 뇌</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">반사에서 학습으로</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">반사와 본능</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">학습과 그 비용</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">본능과 학습의 맞교환</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">탐험과 활용</span></p>
  </div>

</div>

---
layout: prism
heading: 반사와 본능
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">반사</span>는 정해진 자극에 정해진 반응이 자동으로 따라 나오는 것입니다.
  - 뜨거운 것에 닿으면 뜨겁다고 느끼기도 전에 손이 물러납니다.
  - 뉴런 몇 개만 거치므로 <span class="hl">빠릅니다</span>. 그 대신 <span class="hl">변하지 않습니다</span>.

- <span class="hl">본능</span>은 타고난 행동 방식이며, 반사보다 길고 복잡합니다.
  - 회색기러기는 둥지 밖으로 굴러간 알을 부리로 굴려 옵니다. 도중에 알을 치워도 <span class="hl">알 없이 동작을 끝까지</span> 합니다.
  - 태어날 때 이미 준비되어 있고, 배우는 동안의 위험한 실수가 없습니다.

- 본능의 단점: <span class="hl">환경이 바뀌면 틀립니다.</span>
  - 갓 태어난 바다거북은 밝은 쪽으로 기어갑니다. 예전에는 그곳이 달빛 비친 바다였습니다. 가로등이 생기자 육지로 기어갑니다.
  - 규칙은 그대로인데, 규칙이 만들어진 전제가 깨졌습니다.

</div>

---
layout: prism
heading: 학습과 그 비용
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">학습</span>은 경험의 결과로 행동이 바뀌는 것입니다.

- 가장 단순한 학습은 <span class="hl">습관화</span>입니다. 바다달팽이 군소(*Aplysia*)의 몸을 가볍게 건드리면 아가미를 움츠리고, 해롭지 않은 접촉을 되풀이하면 점점 덜 움츠립니다.
  - Eric Kandel은 감각 뉴런과 운동 뉴런 사이의 <span class="hl">시냅스</span>가 <span class="hl">약해진다</span>는 것을 보였습니다 (2000년 노벨상).
  - 학습은 <span class="hl">시냅스 세기의 변화</span>입니다. 3주차의 가중치 $w$가 바뀌는 것입니다. (5주차)

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.78em;">

| 비용 | 설명 |
|---|---|
| 시간 | 배우는 동안에는 아직 잘하지 못합니다. 사람은 독립해 살 수 있기까지 십 년이 훨씬 넘게 걸립니다 |
| 실수 | 시행착오의 "착오"가 치명적일 수 있습니다 |
| 에너지 | 학습할 수 있는 큰 뇌는 유지하는 데 에너지가 많이 듭니다 |
| 돌봄 | 배우는 동안 누군가가 보호해 주어야 합니다 |

</div>

</div>

---
layout: prism
heading: 본능과 학습의 맞교환
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.8em;">

| | 본능 | 학습 |
|---|---|---|
| 준비되는 때 | 태어날 때 | 경험한 뒤 |
| 환경이 그대로일 때 | 빠르고 정확합니다 | 학습 비용만큼 손해입니다 |
| 환경이 바뀔 때 | 틀린 행동을 되풀이합니다 | 새 환경에 적응합니다 |
| 지식이 저장되는 곳 | 유전자 | 뇌 |
| 지식을 고치는 주체 | 진화 (세대에 걸쳐) | 개체 자신 (일생 안에) |

</div>

- 어느 쪽이 나은지는 <span class="hl">환경이 얼마나 빨리 바뀌는가</span>에 달려 있습니다.
  - 수백만 년 동안 변하지 않는 것(중력, 낮과 밤)은 본능에 맡기는 편이 낫습니다.
  - 일생 안에 변하는 것(먹이가 있는 곳, 누가 친구인가)은 배워야 합니다.

- 실제 동물은 둘을 섞어 씁니다. 사람도 반사와 본능을 갖고 있고, 그 위에 학습을 쌓습니다.

---
layout: prism
heading: "연습: 환경이 전혀 변하지 않는다면"
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 환경이 <span class="hl">전혀 변하지 않는다면</span> 학습이 필요할까요?

- 두 경우로 나눠 생각해 보세요.
  - (1) 환경이 변하지 않고, 그 환경에 필요한 모든 것을 유전자에 담을 수 있습니다.
  - (2) 환경은 변하지 않지만, 필요한 지식이 너무 많아 유전자에 다 담을 수 없습니다.

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 환경이 전혀 변하지 않는다면"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) <span class="hl">필요 없습니다.</span> 환경이 그대로이고 필요한 행동을 모두 유전자에 적을 수 있다면 본능이 가장 좋습니다. 학습에 드는 시간과 실수, 큰 뇌의 비용이 모두 낭비입니다.

- (2) <span class="hl">필요합니다.</span> 유전자가 담을 수 있는 정보에는 한계가 있습니다. 내가 사는 숲의 지형, 무리의 얼굴, 모국어의 낱말을 유전자에 다 적을 수는 없습니다. 이런 것은 <span class="hl">태어난 뒤에 채워 넣어야</span> 합니다.

- 그러므로 학습이 필요한 이유는 두 가지입니다. 환경이 <span class="hl">변하기</span> 때문이고, 세상이 <span class="hl">너무 복잡하기</span> 때문입니다.

<div class="sub-item">

경우 (1)은 3절의 Playground에서 환경을 "변하지 않음"으로 두고 확인할 수 있습니다.

</div>

---
layout: prism
heading: AI에서의 본능과 학습
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.88em;">

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 생물 | AI | 공통점 |
|---|---|---|
| 본능 | 규칙 기반 AI | 지식을 **미리** 넣어 둡니다. 예상한 상황에서는 정확하고, 그 밖에서는 틀립니다 |
| 학습 | 기계학습 | 지식을 **경험(데이터)에서** 얻습니다. 학습 비용을 치르고 새 상황에 적응할 수 있습니다 |
| 진화가 유전자를 고칩니다 | 사람이 규칙을 고칩니다 | 느리고, 바깥에서 고칩니다 |
| 개체가 스스로 배웁니다 | 모델이 데이터에서 배웁니다 | 빠르고, 안에서 고칩니다 |

</div>

- 가로등에 속는 새끼 거북은, 아무도 예상하지 못한 입력에 엉뚱한 답을 내는 규칙 기반 프로그램과 같습니다.

- AI의 역사는 <span class="hl">"규칙을 써 넣기"</span>에서 <span class="hl">"배우게 하기"</span>로 옮겨 왔습니다. 생물이 걸어온 길과 닮았습니다. (6주차)

- 오늘날의 AI도 둘을 섞어 씁니다. 신경망의 구조는 사람이 설계하고(본능에 해당), 가중치는 데이터에서 학습합니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">생명, 유전자, 그리고 뇌</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반사에서 학습으로</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">탐험과 활용</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">단골 식당과 새 식당</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">두 팔 슬롯머신 문제</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">생물과 AI의 탐험</span></p>
  </div>

</div>

---
layout: prism
heading: 단골 식당과 새 식당
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 점심을 먹으러 갑니다. 선택지는 둘입니다.
  - <span class="hl">단골 식당</span>: 늘 괜찮았습니다. 실패할 일이 없습니다.
  - <span class="hl">새로 생긴 식당</span>: 단골보다 훨씬 맛있을 수도 있고, 형편없을 수도 있습니다. 가 보기 전에는 모릅니다.

- 이것이 <span class="hl">탐험–활용 딜레마</span>입니다.
  - <span class="hl">활용</span>: 지금까지 찾은 것 가운데 가장 좋은 것을 고릅니다.
  - <span class="hl">탐험</span>: 더 좋은지 알아보려고 모르는 것을 시험해 봅니다.

- 활용만 하면 더 좋은 것을 영영 찾지 못합니다. 탐험만 하면 찾은 것을 써먹지 못합니다.

- 배우려면 시험해 봐야 합니다. 그러나 시험하는 동안에는 이미 아는 좋은 것을 놓칩니다.

---
layout: prism
heading: 두 팔 슬롯머신 문제
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 레버(팔)가 둘인 슬롯머신이 있습니다. 각 팔은 당길 때마다 정해진 확률로 당첨됩니다.
  - 두 확률은 <span class="hl">서로 다르고</span>, 우리는 그 값을 <span class="hl">모릅니다</span>.
  - 목표는 정해진 횟수 안에 최대한 많이 당첨되는 것입니다. 당첨이 <span class="hl">보상</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 전략 | 방법 | 생물로 말하면 |
|---|---|---|
| 본능 | 처음에 좋았던 팔만 계속 당깁니다 | 유전자에 적힌 대로 행동합니다 |
| 학습 | 지금까지 더 잘 나온 팔을 주로 당기고, 가끔($\varepsilon$의 비율로) 아무 팔이나 당깁니다 | 경험으로 판단을 고치고, 가끔 새로운 것을 시험합니다 |
| 무작위 | 매번 아무 팔이나 당깁니다 | 경험을 쓰지 않습니다 |

</div>

- 학습 전략의 $\varepsilon$(엡실론)은 <span class="hl">탐험률</span>입니다. $\varepsilon=0.1$이면 열 번에 한 번쯤 탐험합니다.

---
layout: prism
heading: "Playground: 본능과 학습의 대결"
---

<NotesPg :zoom="0.8"><BanditPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 실험이 보여 주는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 해 보기:
  - 직접 팔을 20번쯤 당겨 봅니다. 어느 팔이 더 좋은지 언제 확신하게 되었습니까?
  - 환경을 <span class="hl">"변하지 않음"</span>으로 두고, 그다음 <span class="hl">"30번마다 좋은 팔이 바뀜"</span>으로 두고 세 전략을 비교합니다.
  - 변하는 환경에서 $\varepsilon$을 0, 0.1, 0.5, 1로 바꿔 봅니다.

- <span class="hl">환경이 변하지 않으면 본능이 이깁니다.</span> 처음부터 좋은 팔을 알고 있으므로 탐험할 필요가 없습니다. 학습 전략은 탐험에 쓴 만큼 손해를 봅니다.

- <span class="hl">환경이 변하면 학습이 이깁니다.</span> 본능은 좋은 팔이 바뀐 것을 알아채지 못하고 나쁜 팔을 계속 당깁니다.

- 2절에서 본 본능과 학습의 맞교환입니다.

---
layout: prism
heading: "연습: 탐험률"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 학습 전략의 탐험률이 <span class="hl">$\varepsilon=1$</span>이면 어떤 전략이 될까요?

- <span class="hl">$\varepsilon=0$</span>이면, 좋은 팔이 바뀌는 환경에서 어떤 위험이 있을까요?

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 탐험률"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- $\varepsilon=1$이면 매번 아무 팔이나 당깁니다. <span class="hl">무작위 전략과 같습니다.</span> 배운 것을 쓰지 않습니다.

- $\varepsilon=0$이면 전혀 탐험하지 않고, 지금 더 좋다고 믿는 팔만 당깁니다. 그러면 <span class="hl">당기지 않는 팔에 대한 정보가 갱신되지 않습니다.</span>

- 다른 팔이 좋아져도 알 길이 없어 변화를 늦게 알아챕니다.

- 좋은 값은 그 사이 어딘가에 있고, <span class="hl">환경이 빨리 변할수록 탐험이 더 많이 필요합니다</span>.

---
layout: prism
heading: 생물과 AI의 탐험
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 동물도 이 문제를 풉니다.
  - 꿀벌은 좋은 꽃밭을 계속 찾아가지만, 일부는 새 꽃밭을 찾아 나섭니다.
  - 어린 동물은 놀이와 호기심으로 여러 가지를 시험하고, 나이가 들수록 익숙한 것을 고르는 경향이 있습니다. 어린 시절을 "탐험의 시기"로 보는 견해도 있습니다.

- <span class="hl">호기심</span>은 당장의 보상이 없어도 탐험하게 만드는 장치로 볼 수 있습니다.

- AI에서도 같은 문제가 나타납니다.
  - 추천 시스템: 잘 팔린 것만 보여 줄까요, 새로운 것을 시험할까요?
  - 게임을 배우는 AI: 지금까지 찾은 최선의 수만 둘까요, 둔 적 없는 수를 시험할까요?

- 보상을 받으며 시행착오로 배우는 것이 <span class="hl">강화학습</span>입니다. (5주차)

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

- 지능은 <span class="hl">변하는 환경에서 살아남기 위해 결정을 내리는 능력</span>입니다. 뇌는 움직이는 동물에게 나타났고, 다음 행동을 정하는 일을 합니다.

- 유전자는 느리게 바뀝니다. 그래서 <span class="hl">결정을 뇌에게 맡기고</span> 좋고 나쁨의 기본값만 정합니다.

- <span class="hl">반사와 본능</span>은 빠르고 배울 필요가 없지만, 환경이 바뀌면 틀립니다. <span class="hl">학습</span>은 시냅스 세기의 변화이고, 비용이 듭니다.

- 학습이 필요한 이유는 환경이 <span class="hl">변하고</span>, 세상이 유전자에 담기에는 <span class="hl">너무 복잡하기</span> 때문입니다. 본능과 학습은 규칙 기반 AI와 기계학습에 대응합니다.

- 배우려면 <span class="hl">탐험</span>해야 하고, 얻으려면 <span class="hl">활용</span>해야 합니다. 변하지 않으면 고정된 전략이, 변하면 학습 전략이 이깁니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">4주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: AI로 조사하기</p>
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

- AI가 <span class="hl">기억으로 답하는 것</span>과 <span class="hl">검색이나 자료를 근거로 답하는 것</span>을 구별합니다.

- AI가 준 출처를 <span class="hl">세 단계</span>로 확인합니다.

- 조사 결과를 <span class="hl">출처 검증표</span>와 함께 1쪽으로 정리합니다.

- 2인 1조로 진행합니다. 웹 검색이 되는 도구 하나와 비교용 도구 하나를 씁니다. Claude 등을 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 15분 | 1. 기억으로 답하기와 찾아서 답하기 |
| 30분 | 2. 주제 조사와 출처 검증 |
| 15분 | 결과 공유 |
| 10분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: 두 가지 답하는 방식, 출처 확인 세 단계
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 94%; font-size: 0.78em;">

| | 기억으로 답하기 | 찾아서 답하기 |
|---|---|---|
| 근거 | 학습 때 본 글 | 지금 검색한 웹 페이지, 내가 올린 자료 |
| 출처 표시 | 없거나, 지어낸 것일 수 있습니다 | 실제 링크가 붙습니다 |
| 최근 정보 | 모릅니다 | 찾을 수 있습니다 |
| 남는 위험 | 환각 | 출처를 잘못 읽거나, 믿기 어려운 출처를 고릅니다 |

</div>

- 찾아서 답하는 쪽이 더 믿을 만하지만, <span class="hl">링크가 붙었다고 내용이 맞는 것은 아닙니다.</span>

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.78em;">

| 단계 | 질문 | 확인 방법 |
|:---:|---|---|
| 1 | 출처가 **실제로 있는가** | 링크를 엽니다. 논문이면 제목으로 검색합니다 |
| 2 | 출처가 **정말 그렇게 말하는가** | 원문에서 해당 문장을 찾습니다 |
| 3 | 출처를 **믿을 수 있는가** | 누가, 언제 썼는가, 다른 출처와 일치하는가 |

</div>

---
layout: prism
heading: "활동 1: 기억으로 답하기와 찾아서 답하기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 검색을 <span class="hl">끈</span> 상태에서(또는 검색이 없는 도구에서) 묻습니다.
  - "1997년 Deep Blue와 Kasparov의 대국 결과를 판별 점수까지 알려 주고, 출처 세 개를 줘."

- 검색을 <span class="hl">켠</span> 상태에서 같은 질문을 합니다.

- 두 답을 비교합니다.
  - 점수와 날짜가 일치합니까?
  - 제시한 출처가 실제로 열립니까?

---
layout: prism
heading: "활동 2: 주제 조사와 출처 검증 (30분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- AI의 역사에서 주제 하나를 고릅니다 (6~7주차 강의와 이어집니다).
  - 1969년의 책 *Perceptrons* / Deep Blue와 Kasparov (1997) / ImageNet과 AlexNet (2012) / AlphaGo와 이세돌 (2016)

- AI 도구에게 조사를 시킵니다. 질문에 2주차의 <span class="hl">네 요소</span>를 넣습니다.
  - "AI 전공 1학년이 발표를 준비하고 있어. &#91;주제&#93;에 대해 무슨 일이 있었는지, 왜 중요한지, 그 뒤 무엇이 달라졌는지를 각각 세 문장으로 정리해 줘. 문장마다 출처를 붙여 줘."

- <span class="hl">사실 주장 다섯 개</span>를 고릅니다 (날짜, 숫자, 이름, 인과). 각각 <span class="hl">세 단계</span>를 거쳐 결과를 기록합니다. 확인되지 않은 주장은 빼거나 고칩니다.

- 비교용 도구에게 같은 주제를 물어, 두 도구가 다르게 말하는 곳을 찾습니다.

<div class="sub-item">

AI에게 출처를 "확인해 달라"고 하는 것은 검증이 아닙니다. <b>직접 열어서</b> 읽습니다. 페이지 내 찾기(Ctrl+F)를 씁니다.

</div>

</div>

---
layout: prism
heading: 제출물
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 한 조에 하나, A4 한 쪽 이내로 냅니다.
  - <span class="hl">조사 메모</span>: 무슨 일이 있었는가, 왜 중요한가, 그 뒤 무엇이 달라졌는가 (각 2~3문장, 확인된 내용만)
  - <span class="hl">출처 검증표</span>(아래)와 <span class="hl">AI 사용 명세</span>

<div style="margin: 0.4rem auto 0 auto; width: 96%; font-size: 0.78em;">

| 사실 주장 | AI가 준 출처 | 1. 있는가 | 2. 그렇게 말하는가 | 3. 믿을 수 있는가 | 판정 |
|---|---|:---:|:---:|:---:|---|
| (예) … | … | ○ | × | ○ | 고쳐 씀 |

</div>

- 돌아보기:
  - 다섯 주장 가운데 세 단계를 모두 통과한 것은 몇 개입니까?
  - 가장 흔한 문제는 어느 단계에서 생겼습니까?
  - 다음에 AI로 조사할 때는 질문을 어떻게 바꾸겠습니까?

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

- 이번 주: 뇌는 <span class="hl">다음 행동을 정하기</span> 위해 있습니다. 유전자는 결정을 뇌에게 맡깁니다. 본능은 빠르지만 고정되어 있고, <span class="hl">학습은 비용을 치르고 적응합니다</span>. 배우는 존재는 누구나 <span class="hl">탐험과 활용</span> 사이에서 고민합니다.

- 실습에서는 기억으로 답한 것과 찾아서 답한 것을 구별하고, 세 단계로 <span class="hl">출처를 직접 확인</span>했습니다.

- <span class="hl">다음 주 (5주차)</span>: 뇌의 학습
  - A회차: 조건화, 시냅스의 변화, 보상과 예측 오차
  - B회차: AI로 영어 글쓰기
  - 수업 전에: 강의 노트의 5주차 개요 페이지를 읽어 옵니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
