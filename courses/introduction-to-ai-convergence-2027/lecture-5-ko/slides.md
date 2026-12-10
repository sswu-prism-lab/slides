---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 5 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-5/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">5주차: 뇌의 학습</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span class="text-gray-900 dark:text-gray-100">뇌의 학습</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">조건화: 연결을 배우다</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">시냅스가 변한다</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">보상과 예측 오차</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: AI로 영어 글쓰기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">내 힘으로 초안 쓰기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이유를 묻는 교정</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">번역 도구와 비교하기</p>
  </div>
</div>

---
layout: prism
heading: 4주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 뇌는 <span class="hl">다음 행동을 정하기</span> 위해 있습니다. 유전자는 느리게 바뀌므로 결정을 뇌에게 맡깁니다.

- <span class="hl">본능</span>은 빠르지만 고정되어 있습니다. <span class="hl">학습</span>은 비용을 치르고, 변하고 복잡한 세상에 적응합니다.

- 배우는 존재는 누구나 <span class="hl">탐험과 활용</span> 사이에서 고민합니다.

- 학습은 "시냅스 세기의 변화"라고 했습니다. 이번 주: 정확히 무엇이, 어떤 규칙으로 변할까요?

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

- 동물은 무엇과 무엇을 <span class="hl">연결</span>하면서 배울까요?

- 배웠다는 것은 뇌 속에서 <span class="hl">무엇이 달라졌다</span>는 뜻일까요?

- 뇌는 언제 배울까요? 보상을 받을 때일까요, <span class="hl">놀랄 때</span>일까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">조건화: 연결을 배우다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">파블로프의 개: 고전적 조건화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">효과의 법칙과 조작적 조건화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">두 학습의 비교</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">시냅스가 변한다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보상과 예측 오차</span></p>
  </div>

</div>

---
layout: prism
heading: "파블로프의 개: 고전적 조건화"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.94em;">

- 소화를 연구하던 Ivan Pavlov는, 개가 먹이를 <span class="hl">보기도 전에</span> 먹이 주는 사람의 발소리만 듣고 침을 흘린다는 것을 알아챘습니다.

- 실험: 먹이를 주기 직전에 늘 종을 울립니다.

<div style="margin: 0.5rem auto 0 auto; width: 70%; font-size: 0.82em;">

| 단계 | 일어나는 일 |
|---|---|
| 학습 전 | 먹이 → 침. 종소리 → 반응 없음 |
| 학습 중 | 종소리 다음에 먹이가 오는 일을 되풀이합니다 |
| 학습 후 | **종소리만으로 침을 흘립니다** |

</div>

- 이것이 <span class="hl">고전적 조건화</span>입니다. 개는 종소리가 <span class="hl">먹이를 예고한다</span>는 것을 배웠습니다. 한 자극에서 다른 자극을 예측하게 된 것입니다.

- <span class="hl">소거</span>: 먹이 없이 종만 되풀이해 울리면 침 흘리기가 점점 사라집니다. 예측이 틀리면 고칩니다.

</div>

---
layout: prism
heading: 효과의 법칙과 조작적 조건화
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Edward Thorndike는 고양이를 상자에 가두고 빠져나오는 데 걸리는 시간을 쟀습니다.
  - 처음에는 <span class="hl">우연히</span> 문을 엽니다. 되풀이할수록 탈출 시간이 점점 짧아집니다.
  - 갑자기 깨닫는 순간은 없었습니다. 성공으로 이어진 행동이 매번 조금씩 더 자주 나타났을 뿐입니다.

- <span class="hl">효과의 법칙</span>: 좋은 결과가 따른 행동은 다음에 더 자주 하고, 나쁜 결과가 따른 행동은 덜 합니다.

- B. F. Skinner는 이것을 <span class="hl">조작적 조건화</span>로 발전시켰습니다. 행동의 빈도가 <span class="hl">그 결과</span>에 따라 달라집니다.
  - <span class="hl">강화</span>는 행동을 더 잦게 만들고(먹이, 칭찬), <span class="hl">처벌</span>은 덜 잦게 만듭니다.

- 4주차의 두 팔 슬롯머신에서 "더 자주 당첨된 팔을 당기는 것"이 바로 이 학습입니다.

</div>

---
layout: prism
heading: 두 학습의 비교
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 92%; font-size: 0.82em;">

| | 고전적 조건화 | 조작적 조건화 |
|---|---|---|
| 배우는 것 | 자극과 자극의 관계 | 행동과 결과의 관계 |
| 한 문장으로 | "이것 다음에는 저것이 온다" | "이렇게 하면 저렇게 된다" |
| 학습자의 역할 | 가만히 있어도 배웁니다 | 스스로 행동해야 배웁니다 |
| 얻는 능력 | **예측** | **제어** |
| 대표 실험 | 파블로프의 개 | 손다이크의 고양이, 스키너의 쥐 |

</div>

- 두 학습의 공통점: 둘 다 <span class="hl">연결</span>을 배우고, 경험이 달라지면 그 연결을 <span class="hl">고칩니다</span>.

- 행동만 보아서는 답할 수 없는 질문:
  - 배울 때 뇌에서 <span class="hl">무엇이</span> 변할까요? → 2절
  - 뇌는 연결을 <span class="hl">얼마나, 언제</span> 고칠까요? → 3절

---
layout: prism
heading: "연습: 고전적인가, 조작적인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음 네 가지를 <span class="hl">고전적</span> 조건화와 <span class="hl">조작적</span> 조건화로 나눠 보세요.

- (1) 휴대전화 알림 소리가 나면 메시지를 확인하기도 전에 기분이 좋아집니다.

- (2) 숙제를 일찍 내서 칭찬받은 뒤로 일찍 내게 되었습니다.

- (3) 치과 드릴 소리만 들어도 몸이 긴장합니다.

- (4) 게임에서 어떤 버튼 조합으로 점수를 낸 뒤로 그 조합을 자주 씁니다.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 고전적인가, 조작적인가"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- (1) <span class="hl">고전적.</span> 알림 소리(자극)가 반가운 메시지(자극)를 예고한다는 것을 배웠습니다. 나는 아무것도 하지 않았습니다.

- (2) <span class="hl">조작적.</span> 일찍 내는 행동에 칭찬이 따랐고, 그 행동이 늘었습니다.

- (3) <span class="hl">고전적.</span> 드릴 소리가 통증을 예고한다는 것을 배웠습니다.

- (4) <span class="hl">조작적.</span> 행동(버튼 조합)에 결과(점수)가 따랐습니다.

- 둘을 가르는 질문은 하나입니다. <span class="hl">"내 행동이 결과를 바꾸는가?"</span> 그렇다면 조작적이고, 내가 무엇을 하든 두 자극이 이어질 뿐이라면 고전적입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조건화: 연결을 배우다</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">시냅스가 변한다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Hebb 규칙</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">시냅스 가소성</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">기억은 어디에 있는가: 환자 H.M.</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보상과 예측 오차</span></p>
  </div>

</div>

---
layout: prism
heading: "Hebb 규칙"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 1949년 Donald Hebb은 뇌에서 학습이 일어나는 방식을 제안했습니다. 뉴런 A가 뉴런 B를 발화시키는 데 <span class="hl">되풀이해 참여하면</span>, A에서 B로 가는 연결이 <span class="hl">강해집니다</span>.
  - 흔히 <span class="hl">"함께 발화하는 뉴런은 함께 연결된다"</span>로 요약합니다.

- 파블로프의 개에 적용하면: 종소리와 먹이가 함께 오므로 "종소리" 뉴런과 "침" 뉴런이 동시에 발화하고, "종소리" → "침" 연결이 조금씩 강해집니다.

- 3주차의 가중치 $w$로 수식을 쓰면:

$$
w \leftarrow w + \eta\, x\, y
$$

- $x$, $y$: 앞 뉴런과 뒤 뉴런의 발화(0 또는 1). $\eta$: <span class="hl">학습률</span>, 작은 양수입니다.

- $w$는 $x$와 $y$가 <span class="hl">둘 다</span> 1일 때만 커집니다.

</div>

---
layout: prism
heading: "연습: Hebb 규칙 적용하기"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 2rem; align-items: center;">
<div>

- 처음에 $w=0$이고 학습률은 $\eta=0.5$입니다.

- 오른쪽의 네 경험을 차례로 겪은 뒤 $w$는 얼마일까요?

- 규칙: $w \leftarrow w + \eta\, x\, y$

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>
<div style="font-size: 0.85em;">

| 경험 | $x$ (앞 뉴런) | $y$ (뒤 뉴런) |
|:---:|:---:|:---:|
| 1 | 1 | 1 |
| 2 | 1 | 0 |
| 3 | 1 | 1 |
| 4 | 0 | 1 |

</div>
</div>

---
layout: prism
heading: "풀이: Hebb 규칙 적용하기"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1fr 1.4fr; column-gap: 2rem; align-items: center;">
<div style="font-size: 0.85em;">

| 경험 | $x\,y$ | 더하는 값 | $w$ |
|:---:|:---:|:---:|:---:|
| 1 | 1 | 0.5 | 0.5 |
| 2 | 0 | 0 | 0.5 |
| 3 | 1 | 0.5 | 1.0 |
| 4 | 0 | 0 | 1.0 |

</div>
<div>

- 매번 $w$에 $\eta\,x\,y$를 더합니다.

- 답은 <span class="hl">$w=1.0$</span>입니다. 두 뉴런이 <span class="hl">함께 발화한</span> 두 번만 연결을 키웠습니다.

- 눈여겨볼 점: 이 규칙에서 $w$는 <span class="hl">커지기만</span> 합니다. 줄어들 방법이 없습니다.

</div>
</div>

---
layout: prism
heading: 실제로 시냅스가 변한다
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Hebb의 생각은 20년 넘게 가설로 남아 있다가 실험으로 확인되었습니다.

- <span class="hl">장기 강화(LTP)</span>: 1973년 Bliss와 Lømo는 토끼의 해마에서, 강한 자극을 되풀이하면 시냅스의 반응이 <span class="hl">몇 시간 이상 커진 채로 유지된다</span>는 것을 보였습니다.

- 군소의 학습 (Kandel, 4주차): 군소가 배울 때 특정 시냅스가 약해지거나 강해집니다.
  - 단기 기억: 있던 시냅스의 세기 변화. 장기 기억: <span class="hl">새 시냅스의 생성</span>.

- 시냅스의 세기가 경험에 따라 변하는 성질이 <span class="hl">시냅스 가소성</span>입니다.

<div class="sub-item">

풀밭을 한 번 가로질러 걸으면 흔적이 남지 않습니다. 같은 곳을 여러 사람이 되풀이해 걸으면 길이 나고, 길이 나면 더 쉽게 그 길로 걷게 됩니다.

</div>

</div>

---
layout: prism
heading: "기억은 어디에 있는가: 환자 H.M."
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 1953년, 심한 뇌전증을 앓던 Henry Molaison(H.M.)은 뇌 양쪽의 <span class="hl">해마</span>와 주변 조직을 제거하는 수술을 받았습니다.
  - 예전 기억, 지능, 성격은 대체로 그대로였습니다.
  - 그러나 <span class="hl">새로운 것을 기억하지 못하게</span> 되었습니다. 몇 분 전에 만난 사람을 다시 만나도 처음 보는 사람으로 대했습니다.

- <span class="hl">새 기술은 배울 수 있었습니다.</span> 거울 보고 그리기를 며칠 연습하자 실력이 늘었지만, 연습한 기억은 없었습니다.

<div style="margin: 0.5rem auto 0 auto; width: 94%; font-size: 0.78em;">

| 기억의 종류 | 예 | H.M.의 경우 |
|---|---|---|
| 사실과 사건의 기억 | 어제 먹은 점심, 새로 만난 사람의 이름 | 새로 만들지 못했습니다 |
| 기술과 습관의 기억 | 자전거 타기, 거울 보고 그리기 | 새로 배울 수 있었습니다 |

</div>

- 기억은 하나가 아닙니다. 해마는 <span class="hl">사실과 사건의 새 기억</span>을 만드는 데 필요합니다.

</div>

---
layout: prism
heading: "Hebb 규칙에 없는 것"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- Hebb 규칙은 큰 그림을 주었습니다. <span class="hl">학습 = 시냅스의 변화</span>. 그러나 학습 규칙으로는 모자랍니다.

- <span class="hl">커지기만 합니다.</span> 함께 발화할 때마다 연결이 강해질 뿐, 약해질 방법이 없습니다. 소거를 설명하지 못합니다.

- <span class="hl">결과를 보지 않습니다.</span> 두 뉴런이 함께 발화했는지만 봅니다. 결과가 좋았는지 나빴는지, 예측이 맞았는지 틀렸는지는 고려하지 않습니다.

- 그런데 1절의 학습은 모두 결과와 예측에 관한 것이었습니다.

- 필요한 것은 <span class="hl">"틀린 만큼 고치는"</span> 규칙입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조건화: 연결을 배우다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">시냅스가 변한다</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">보상과 예측 오차</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">학습은 놀랄 때 일어난다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">도파민과 강화학습</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">학습의 세 갈래</span></p>
  </div>

</div>

---
layout: prism
heading: 학습은 놀랄 때 일어난다
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- Rescorla와 Wagner (1972): 학습은 <span class="hl">기대와 실제가 다를 때만</span> 일어납니다.
  - 종소리 뒤에 처음 먹이가 오면 개는 놀랍니다. 많이 배웁니다.
  - 여러 번 되풀이한 뒤에는 먹이가 와도 놀랍지 않습니다. 더 배울 것이 없습니다.

- 그 차이가 <span class="hl">예측 오차</span>이고, 기대는 오차만큼 고쳐집니다.

$$
\delta = R - V, \qquad V \leftarrow V + \alpha\,\delta
$$

- $R$: 실제로 받은 보상(1 또는 0). $V$: 종소리를 들었을 때의 기대. $\alpha$: 학습률, 0과 1 사이.

- $\delta>0$: 기대보다 좋았다. $\delta<0$: 기대보다 나빴다. $\delta=0$: 기대한 대로였다.

<div class="sub-item">

식당에 대한 평가를 바꾸는 것은 맛 자체가 아니라, 맛과 기대의 차이입니다.

</div>

</div>

---
layout: prism
heading: "Playground: 기대와 놀람"
---

<NotesPg :zoom="0.8"><RpePlay lang="ko" /></NotesPg>

---
layout: prism
heading: "연습: 종소리 두 번"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 처음 기대는 $V=0$이고 학습률은 $\alpha=0.5$입니다.

- 종소리 뒤에 먹이($R=1$)가 <span class="hl">두 번</span> 옵니다. 두 번째 뒤의 기대 $V$는 얼마일까요?

- 이것이 계속되면 $V$는 어떤 값에 가까워질까요?

- 규칙: $\delta = R - V$, 그다음 $V \leftarrow V + \alpha\,\delta$

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 종소리 두 번"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 첫 번째: $\delta = 1 - 0 = 1$, $\ V \leftarrow 0 + 0.5\times 1 = 0.5$

- 두 번째: $\delta = 1 - 0.5 = 0.5$, $\ V \leftarrow 0.5 + 0.5\times 0.5 = 0.75$. 답은 <span class="hl">$V=0.75$</span>입니다.

- 계속하면 $0.875,\ 0.9375,\ \dots$로 <span class="hl">1에 점점 가까워집니다</span>. 매번 남은 거리의 절반을 가기 때문입니다.

- $V$가 1에 가까워지면 오차 $\delta$는 0에 가까워지고 학습은 저절로 멈춥니다. 처음에 빠르고 나중에 느린 <span class="hl">학습 곡선</span>이 이 수식에서 나옵니다.

- 이 규칙은 Hebb 규칙의 두 한계를 모두 해결합니다. 오차가 음수이면 기대가 <span class="hl">낮아지고</span>(소거), <span class="hl">결과</span> $R$을 봅니다.

</div>

---
layout: prism
heading: "도파민: 뇌 속의 예측 오차"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 1990년대에 Wolfram Schultz는 원숭이에게 신호(불빛)를 보여 주고 잠시 뒤 주스를 주면서 <span class="hl">도파민</span> 뉴런의 활동을 기록했습니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 상황 | 도파민 뉴런의 활동 | $\delta$ |
|---|---|:---:|
| 학습 전: 예고 없이 주스가 나옵니다 | 주스가 나올 때 **증가** | 양수 |
| 학습 후: 신호 뒤에 예상대로 주스가 나옵니다 | 주스가 나올 때 **변화 없음** (대신 신호가 나올 때 증가) | 0 |
| 학습 후: 신호가 나왔는데 주스가 안 나옵니다 | 주스가 나올 시각에 **감소** | 음수 |

</div>

- 도파민 뉴런은 보상 그 자체가 아니라 <span class="hl">"기대보다 좋았는가, 나빴는가"</span>를 알립니다. 즉 <span class="hl">보상 예측 오차</span>입니다.

- 놀라운 일치: Sutton과 Barto는 기계가 보상에서 배우는 알고리즘을 만들었고, 그 핵심 신호가 예측 오차였습니다. 1997년 Schultz, Dayan, Montague는 도파민 뉴런이 <span class="hl">바로 그 신호와 같은 모양</span>으로 활동한다는 것을 보였습니다.

</div>

---
layout: prism
heading: 강화학습
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 보상을 받으며 시행착오로 배우는 것이 <span class="hl">강화학습</span>입니다. 1절의 조작적 조건화를 기계가 하는 것입니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 요소 | 뜻 | 미로 속의 쥐 | 바둑 두는 AI |
|---|---|---|---|
| 상태 | 지금의 상황 | 지금 서 있는 위치 | 바둑판의 모양 |
| 행동 | 고를 수 있는 것 | 왼쪽, 오른쪽, 직진 | 둘 수 있는 자리 |
| 보상 | 행동의 결과로 얻는 것 | 치즈 | 이기면 +1, 지면 −1 |
| 목표 | 보상을 가장 많이 얻는 행동 방식 찾기 | 치즈까지 가는 길 | 이기는 수 |

</div>

- 방법은 같습니다. 각 상황과 행동이 얼마나 좋은지에 대한 <span class="hl">기대</span>를 갖고, 실제 결과와의 <span class="hl">오차만큼 고칩니다</span>.

- 여기에 4주차의 <span class="hl">탐험과 활용</span>이 필요합니다. AlphaGo(2016)는 자기 자신과 엄청나게 많이 대국하며 실력을 키웠습니다.

---
layout: prism
heading: 학습의 세 갈래
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 갈래 | 무엇을 보고 배우는가 | 사람의 경우 | 기계의 예 |
|---|---|---|---|
| **지도학습** | 정답이 붙은 예시 | 선생님이 "이건 고양이야"라고 알려 줍니다 | 사진 분류, 스팸 필터 |
| **비지도학습** | 정답 없는 데이터 | 아기가 말소리를 듣기만 하며 소리의 종류를 구별하게 됩니다 | 비슷한 것끼리 묶기 |
| **강화학습** | 행동에 따른 보상 | 자전거를 넘어져 가며 배웁니다 | 게임, 로봇 제어 |

</div>

- 세 갈래의 공통점: 모두 <span class="hl">예측하고, 실제와 비교하고, 틀린 만큼 고칩니다</span>. 무엇과 비교하는지가 다를 뿐입니다.

- 6주차에는 지도학습을 하는 가장 단순한 기계, 퍼셉트론을 다룹니다. 그 학습 규칙도 "틀린 만큼 고친다"입니다.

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

- <span class="hl">고전적 조건화</span>는 자극 사이의 관계를 배워 예측을 얻습니다. <span class="hl">조작적 조건화</span>는 행동과 결과의 관계를 배워 제어를 얻습니다.

- <span class="hl">Hebb 규칙</span>: 함께 발화하는 뉴런 사이의 연결이 강해집니다, $w \leftarrow w + \eta\,x\,y$. 학습의 실체는 <span class="hl">시냅스 가소성</span>입니다.

- 환자 H.M.의 사례는 새 기억을 만드는 데 <span class="hl">해마</span>가 필요하고, 기억에 여러 종류가 있음을 보였습니다.

- 학습은 기대와 실제가 다를 때 일어납니다. <span class="hl">예측 오차</span> $\delta = R - V$, 그리고 $V \leftarrow V + \alpha\,\delta$.

- <span class="hl">도파민</span> 뉴런은 보상 예측 오차를 알립니다. 지도학습, 비지도학습, 강화학습 모두 <span class="hl">틀린 만큼 고칩니다</span>.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">5주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: AI로 영어 글쓰기</p>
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

- 한국어로 정리한 생각을 <span class="hl">직접</span> 영어 단락으로 옮깁니다.

- AI에게 교정을 받되 <span class="hl">고친 곳마다 이유</span>를 듣고, 받아들일지 직접 판단합니다.

- <span class="hl">어디까지가 도움이고 어디부터가 대필인지</span> 기준을 세웁니다.

- 활동 1~3은 혼자, 활동 4는 짝과 합니다. 대화형 AI 도구 하나와 번역 도구 하나를 씁니다. Claude 등을 추천합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 20분 | 1. 내 힘으로 초안 쓰기 |
| 20분 | 2. 이유를 묻는 교정 |
| 10분 | 3. 번역 도구와 비교하기 |
| 15분 | 4. 짝과 바꿔 읽기 |
| 5분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: 도움과 대필의 경계
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- AI를 대신 써 주는 사람이 아니라 <span class="hl">글쓰기 선생</span>으로 쓰는 연습입니다. 2주차의 구분을 글쓰기에 적용하면:

<div style="margin: 0.6rem auto 0 auto; width: 98%; font-size: 0.8em;">

| 배움을 돕는 사용 | 배움을 대신하는 사용 |
|---|---|
| 내가 쓴 문장의 문법 오류를 찾고 이유를 설명받습니다 | 주제만 주고 단락을 통째로 받습니다 |
| 어색한 표현에 대해 대안 두세 개를 받아 내가 고릅니다 | 한국어 글을 통째로 번역시켜 그대로 냅니다 |
| 내 글의 논리에서 빠진 부분을 질문으로 지적받습니다 | AI가 다시 쓴 글을 읽지 않고 붙여 넣습니다 |

</div>

- 기준은 하나입니다. <span class="hl">내가 낸 모든 문장이 왜 그렇게 쓰였는지 설명할 수 있는가?</span>

---
layout: prism
heading: "활동 1: 내 힘으로 초안 쓰기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이번 주 강의에서 가장 인상 깊었던 것 하나를 고릅니다 (예: 파블로프의 개, 환자 H.M., 도파민과 예측 오차).

- 먼저 <span class="hl">한국어로</span> 메모 세 줄을 씁니다. 무엇인가, 왜 흥미로운가, 무엇과 이어지는가.

- 그 메모를 바탕으로 <span class="hl">AI 없이</span> 영어 단락을 씁니다. 150~200단어.
  - 사전은 써도 됩니다. 서툰 문장이어도 괜찮습니다.
  - 이번 주 개요 페이지의 용어 표를 활용합니다.

- <span class="hl">이 초안을 그대로 저장해 둡니다.</span> 나중에 고친 글과 비교합니다.

---
layout: prism
heading: "활동 2: 이유를 묻는 교정 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 초안을 AI에게 주고 이렇게 요청합니다.
  - "아래는 내가 쓴 영어 단락이야. <span class="hl">다시 쓰지 마.</span> 문법이 틀렸거나 표현이 어색한 곳을 하나씩 짚어 줘. 각각 (1) 원래 문장, (2) 고친 문장, (3) 이유를 표로 줘."

- 제안을 하나씩 읽고 정합니다. <span class="hl">수용</span>(이유를 이해했고 옳다고 판단), <span class="hl">거절</span>(뜻이 달라짐), <span class="hl">보류</span>(이유를 모르겠음. 더 쉬운 설명을 요청).

- 수용한 것만 초안에 <span class="hl">손으로</span> 반영합니다. 복사해 붙이지 않습니다.

- 되풀이되는 오류 유형(관사, 시제, 단수와 복수)을 찾습니다. 가장 잦은 유형 하나를 적습니다.

<div class="sub-item">

"고쳐 줘"라고만 하면 AI는 글 전체를 매끄럽게 다시 쓰고, 무엇이 왜 바뀌었는지 알 수 없습니다. AI의 문법 설명도 틀릴 수 있으니 이상하면 사전이나 문법 자료로 확인합니다.

</div>

</div>

---
layout: prism
heading: "활동 3과 4 (10분 + 15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">활동 3: 번역 도구와 비교하기</span>
  - 한국어 메모 세 줄을 번역 도구에 넣어 영어로 옮깁니다.
  - 내가 쓴 단락과 비교합니다. 몰랐던 표현이 있습니까? 번역이 내 뜻과 다르게 말한 곳이 있습니까?
  - <span class="hl">배울 만한 표현 두 개</span>만 골라 적습니다. 번역문을 그대로 쓰지 않습니다.

- <span class="hl">활동 4: 짝과 바꿔 읽기</span>
  - 고친 단락을 짝과 바꿔 읽습니다.
  - 짝의 글에서 <span class="hl">뜻이 분명하지 않은 문장 하나</span>를 골라 묻습니다. 쓴 사람은 그 문장을 다른 말로 소리 내어 설명합니다.
  - 설명하지 못하는 문장이 있다면 아직 내 문장이 아닙니다. 내 말로 다시 씁니다.

</div>

---
layout: prism
heading: 제출물
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 각자, A4 한 쪽 이내로 냅니다.
  - <span class="hl">첫 초안</span>(AI를 쓰기 전)과 <span class="hl">고친 단락</span>(150~200단어)
  - <span class="hl">교정 기록</span>: 수용한 제안 세 개와 거절한 제안 한 개, 각각의 이유
  - <span class="hl">가장 잦은 오류 유형</span> 하나
  - <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 첫 초안과 고친 단락을 비교하면 무엇이 가장 많이 달라졌습니까?
  - AI의 제안 가운데 받아들이지 않은 것이 있었습니까? 왜입니까?
  - 다음에 영어로 글을 쓸 때 스스로 살필 것 하나는 무엇입니까?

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

- 이번 주: 동물은 <span class="hl">연결</span>을 배웁니다. 학습의 실체는 <span class="hl">시냅스의 변화</span>입니다. 뇌는 <span class="hl">놀랄 때</span> 배우고, 예측 오차만큼 고칩니다.

- 실습에서는 AI를 <span class="hl">글쓰기 선생</span>으로 썼습니다. 먼저 내 초안, 이유가 붙은 교정, 그리고 하나하나에 대한 내 판단.

- <span class="hl">다음 주 (6주차)</span>: 기계의 학습
  - A회차: 퍼셉트론, 두 번의 겨울과 부활, 외우기와 일반화
  - B회차: 코드 없이 모델 학습시키기
  - 수업 전에: 강의 노트의 6주차 개요 페이지를 읽어 옵니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
