---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 6 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-6/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">6주차: 기계의 학습</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span class="text-gray-900 dark:text-gray-100">기계의 학습</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">퍼셉트론</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">두 번의 겨울과 부활</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">외우기와 일반화</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 코드 없이 모델 학습시키기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">분류기 학습시키기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">일부러 실패시키기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI로 표 데이터 분석하고 검산하기</p>
  </div>
</div>

---
layout: prism
heading: 5주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 동물은 <span class="hl">연결</span>을 배웁니다. 학습의 실체는 시냅스 세기의 변화입니다.

- <span class="hl">Hebb 규칙</span> $w \leftarrow w + \eta\,x\,y$는 커지기만 하고 결과를 보지 않습니다.

- 뇌는 놀랄 때 배웁니다. $V \leftarrow V + \alpha\,\delta$, <span class="hl">예측 오차</span> $\delta = R - V$.

- 지도학습, 비지도학습, 강화학습 모두 <span class="hl">틀린 만큼 고칩니다</span>. 이번 주에는 기계가 같은 일을 합니다.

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

- 기계는 어떻게 <span class="hl">스스로</span> 가중치를 고칠까요?

- 신경망 연구는 왜 두 번이나 얼어붙었고, 무엇이 그것을 <span class="hl">되살렸을까요</span>?

- 기계가 정말 배웠는지, 답을 <span class="hl">외웠을</span> 뿐인지 어떻게 구별할까요?

---
layout: prism
heading: 한눈에 보는 연표
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 1.0rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 연도 | 사건 | 흐름 |
|:---:|---|---|
| 1958 | Rosenblatt이 퍼셉트론을 발표합니다 | 첫 번째 기대 |
| 1969 | Minsky와 Papert가 『퍼셉트론』을 출간합니다 | 첫 번째 겨울의 시작 |
| 1980년대 초 | 전문가 시스템이 유행합니다 | 두 번째 기대 (기호주의) |
| 1986 | Rumelhart, Hinton, Williams가 역전파 논문을 발표합니다 | 다층 신경망을 학습시키는 방법 |
| 1980년대 말 | 전문가 시스템 시장이 무너집니다 | 두 번째 겨울의 시작 |
| 2012 | AlexNet이 ImageNet 대회에서 우승합니다 | 딥러닝의 부활 |

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">퍼셉트론: 스스로 배우는 뉴런</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">학습 규칙: 틀리면 고친다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">경계선을 찾아가는 과정</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">직선 하나의 한계</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">두 번의 겨울과 부활</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">외우기와 일반화</span></p>
  </div>

</div>

---
layout: prism
heading: "1958년, 배우는 기계"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 1958년 Frank Rosenblatt이 <span class="hl">퍼셉트론</span>을 발표했습니다. 구조는 McCulloch–Pitts 뉴런과 거의 같습니다.

- 다른 점은 하나입니다. <span class="hl">예시를 보여 주면 스스로 가중치를 고칩니다.</span>

- 문턱값을 편향으로. $\theta$를 왼쪽으로 옮기고 $b=-\theta$로 쓰면:

$$
y=1 \quad\text{if}\quad w_1x_1+w_2x_2+b\ \ge\ 0
$$

- $b$가 <span class="hl">편향</span>입니다. 문턱값과 같은 역할을 하며 부호만 반대입니다. 이제 $w_1, w_2, b$를 모두 같은 방식으로 고칠 수 있습니다.

- 당시의 기대는 엄청났습니다. 걷고, 말하고, 스스로를 복제하는 기계가 곧 나온다는 보도가 이어졌습니다.

---
layout: prism
heading: "학습 규칙: 틀리면 고친다"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 예시마다 입력 $(x_1, x_2)$와 <span class="hl">정답</span> $t$가 있습니다. 출력 $y$를 내고, 정답과 비교하고, 오차 $t-y$만큼 고칩니다.

$$
w_i \leftarrow w_i + \eta\,(t-y)\,x_i, \qquad b \leftarrow b + \eta\,(t-y)
$$

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.8em;">

| 경우 | 오차 $t-y$ | 일어나는 일 |
|---|:---:|---|
| 맞혔습니다 | 0 | 아무것도 바꾸지 않습니다 |
| 1이어야 하는데 0을 냈습니다 | +1 | 가중치를 **키웁니다** (다음에는 더 쉽게 발화하도록) |
| 0이어야 하는데 1을 냈습니다 | −1 | 가중치를 **줄입니다** (다음에는 덜 발화하도록) |

</div>

- 5주차의 $V \leftarrow V + \alpha\,\delta$와 나란히 놓아 봅시다. <span class="hl">모양이 같습니다.</span>

- Hebb 규칙($w \leftarrow w + \eta\,x\,y$)과 달리 $y$ 자리에 <span class="hl">오차</span> $(t-y)$가 있습니다. 결과를 보고 고칩니다.

</div>

---
layout: prism
heading: "연습: 학습 한 걸음"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 처음에 $w_1=0,\ w_2=0,\ b=0$이고 학습률은 $\eta=0.5$입니다.

- 입력 $(x_1,x_2)=(1,1)$, 정답 $t=0$인 예시를 보았습니다.
  - (1) 지금의 출력 $y$는 얼마입니까? (규칙: $w_1x_1+w_2x_2+b\ge 0$이면 1)
  - (2) 학습 규칙을 한 번 적용한 뒤의 $w_1, w_2, b$를 구하세요.
  - (3) 고친 뒤 같은 입력에 대한 출력은 얼마입니까?

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 학습 한 걸음"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (1) 합은 $0\cdot1+0\cdot1+0=0$이고 $0\ge 0$이므로 $y=1$입니다. 정답은 0이므로 <span class="hl">틀렸습니다</span>.

- (2) 오차는 $t-y=0-1=-1$입니다.
  - $w_1 \leftarrow 0 + 0.5\times(-1)\times 1 = -0.5$, 마찬가지로 $w_2=-0.5$
  - $b \leftarrow 0 + 0.5\times(-1) = -0.5$

- (3) 합은 $-0.5-0.5-0.5=-1.5<0$이므로 $y=0$입니다. 이제 <span class="hl">맞습니다</span>.

- 한 번 고쳐 이 예시는 맞히게 되었습니다. 그러나 이 수정 때문에 다른 예시가 틀릴 수 있습니다. 그래서 모든 예시를 <span class="hl">여러 바퀴 되풀이해</span> 봅니다.

---
layout: prism
heading: "Playground: 경계선을 찾아가는 과정"
---

<NotesPg :zoom="0.7"><PerceptronPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 직선 하나의 한계
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 그림으로 보면 퍼셉트론은 <span class="hl">직선 하나를 긋습니다</span>. 이것이 <span class="hl">결정 경계</span>입니다. 한쪽은 1, 다른 쪽은 0으로 판정합니다.

- 실험이 보여 주는 것:
  - 직선으로 나눌 수 있는 데이터(<span class="hl">선형 분리 가능</span>)에서 퍼셉트론은 나누는 직선을 <span class="hl">반드시</span> 찾습니다. 수학적으로 증명되어 있습니다.
  - <span class="hl">XOR에서는 끝나지 않습니다.</span> 네 점을 나누는 직선이 없습니다 (3주차의 내용을 이제 그림으로 봅니다).

- 3주차의 해결책: 뉴런을 <span class="hl">여러 층으로</span> 잇습니다.

- 그런데 퍼셉트론 학습 규칙은 <span class="hl">출력 뉴런의 가중치</span>만 고칠 수 있습니다. 중간 층의 뉴런에는 "정답"이 없어 오차를 계산할 수 없습니다.

- <span class="hl">여러 층의 신경망을 어떻게 학습시킬 것인가?</span> 답이 나오기까지 거의 20년이 걸렸습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">퍼셉트론: 스스로 배우는 뉴런</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">두 번의 겨울과 부활</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">첫 번째와 두 번째 겨울</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">조용한 돌파구: 역전파</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">2012년: 세 가지가 만나다</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">외우기와 일반화</span></p>
  </div>

</div>

---
layout: prism
heading: "첫 번째 겨울: 퍼셉트론의 한계"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 1969년 Marvin Minsky와 Seymour Papert가 『퍼셉트론』을 출간했습니다.

- 이 책은 <span class="hl">단층 퍼셉트론이 할 수 없는 것</span>을 수학적으로 엄밀하게 보였습니다. XOR가 가장 유명한 예입니다.

- 층을 쌓으면 한계를 넘을 수 있다는 것은 알려져 있었습니다. 그러나 여러 층을 <span class="hl">학습시킬 방법</span>이 없었고, 두 저자는 전망에 회의적이었습니다.

- 신경망 연구에 대한 관심과 연구비가 크게 줄었습니다. 기계 번역 같은 초기의 약속이 지켜지지 않아 AI 전체에 대한 실망도 커지고 있었습니다.

- 이처럼 기대와 연구비가 크게 줄어드는 시기를 <span class="hl">AI 겨울</span>이라고 합니다.

---
layout: prism
heading: "연습: 왜 분야가 얼어붙었는가"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 3주차에 <span class="hl">뉴런 세 개를 이어</span> XOR를 만들었습니다.

- 그런데 왜 "퍼셉트론은 XOR를 못 한다"는 사실이 분야 전체를 얼어붙게 했을까요?

- 3주차의 신경망과 퍼셉트론의 <span class="hl">차이</span>를 생각해 보세요.

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 왜 분야가 얼어붙었는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 3주차의 XOR 신경망에서는 <span class="hl">가중치와 문턱값을 우리가 직접 정했습니다</span>. 문제를 미리 분석했기 때문에 가능했습니다.

- 퍼셉트론의 매력은 <span class="hl">스스로 배운다</span>는 것이었습니다. 그러나 그 학습 규칙은 출력 뉴런 하나의 가중치만 고칠 수 있습니다.

- 중간 층의 뉴런은 정답을 모릅니다. 최종 출력이 틀렸을 때 <span class="hl">어느 중간 뉴런이 얼마나 책임이 있는지</span> 알 방법이 없었습니다.

- 그러므로 문제는 "여러 층으로 XOR를 계산할 수 있는가"가 아니라 <span class="hl">"여러 층을 학습시킬 수 있는가"</span>였습니다. 사람이 가중치를 모두 손으로 정해야 한다면 배우는 기계가 아닙니다.

---
layout: prism
heading: 기호주의의 전성기와 두 번째 겨울
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 신경망이 떠난 자리를 <span class="hl">기호주의</span>가 채웠습니다. 1980년대 초에 <span class="hl">전문가 시스템</span>이 유행했습니다.
  - 전문가의 지식을 수백, 수천 개의 "만약 … 이면 …" 규칙으로 써 넣은 프로그램입니다.
  - 감염병 진단을 돕거나 컴퓨터 부품 구성을 정하는 시스템이 실제로 쓰였습니다.

<div style="margin: 0.5rem auto 0 auto; width: 92%; font-size: 0.8em;">

| 문제 | 내용 |
|---|---|
| 지식을 꺼내기 어렵습니다 | 전문가도 자신이 어떻게 판단하는지 규칙으로 말하지 못하는 경우가 많습니다 |
| 유지하기 어렵습니다 | 규칙이 늘어날수록 서로 충돌하고, 고치는 비용이 커집니다 |
| 예상 밖에 약합니다 | 규칙에 없는 상황에서는 엉뚱한 답을 냅니다 |

</div>

- 4주차의 말로 하면 전문가 시스템은 <span class="hl">본능만 있고 학습이 없는</span> 시스템이었습니다. 가로등에 속는 새끼 거북과 같습니다.

- 1980년대 말 전문가 시스템 시장이 무너지면서 <span class="hl">두 번째 AI 겨울</span>이 왔습니다.

</div>

---
layout: prism
heading: "조용한 돌파구: 역전파"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 1986년 Rumelhart, Hinton, Williams가 여러 층의 신경망을 학습시키는 방법을 널리 알렸습니다. <span class="hl">역전파</span>입니다.
  - 입력을 넣고 출력까지 계산합니다(순방향). 출력에서 오차를 구합니다.
  - <span class="hl">그 오차를 출력에서 입력 쪽으로 거꾸로 전달하면서</span>, 각 가중치가 오차에 얼마나 책임이 있는지 계산합니다(역방향).
  - 책임이 큰 가중치일수록 많이 고칩니다.

- "중간 뉴런의 책임을 알 수 없다"는 문제가 풀렸습니다. 입력과 출력 사이의 층을 <span class="hl">은닉층</span>이라고 합니다.

- 이것이 되려면 뉴런의 출력이 0과 1 사이를 뛰지 않고 <span class="hl">매끄럽게</span> 변해야 합니다.

- 그래도 신경망은 곧바로 성공하지 못했습니다. 컴퓨터는 느렸고 데이터는 부족했습니다.

<div class="sub-item">

불량품이 나왔을 때: 조립, 부품, 설계를 거슬러 올라가며 각 단계가 얼마나 기여했는지 따지고, 많이 기여한 단계를 고칩니다.

</div>

</div>

---
layout: prism
heading: "2012년: 세 가지가 만나다"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 2012년 <span class="hl">ImageNet</span> 대회(사진 약 120만 장, 물체 1,000종)에서 토론토 대학의 <span class="hl">AlexNet</span>이 우승했습니다.
  - 오류율은 약 15%로, 2위의 26%보다 <span class="hl">10%포인트 넘게</span> 좋았습니다.
  - 층을 깊게 쌓은 신경망이었습니다. 이때부터 <span class="hl">딥러닝</span>이라는 이름이 널리 쓰였습니다.

<div style="margin: 0.5rem auto 0 auto; width: 96%; font-size: 0.78em;">

| 재료 | 1980년대 | 2012년 |
|---|---|---|
| **데이터** | 수천 개 수준의 예시 | 인터넷에서 모은 수백만 장의 사진과 사람이 붙인 정답 |
| **계산 능력** | 느린 컴퓨터 | 게임용 그래픽 처리 장치(GPU)를 계산에 활용 |
| **알고리즘** | 역전파 | 역전파에 더해, 깊은 신경망이 잘 학습되도록 하는 여러 기법 |

</div>

- 이 역사에서 배울 것: 좋은 생각도 <span class="hl">때를 만나야</span> 합니다. 기대와 실망은 되풀이됩니다. AI의 중심은 <span class="hl">규칙을 써 넣기에서 배우게 하기로</span> 옮겨 왔습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">퍼셉트론: 스스로 배우는 뉴런</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">두 번의 겨울과 부활</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">외우기와 일반화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">훈련 데이터와 시험 데이터</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">과적합</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">데이터가 치우치면 모델도 치우친다</span></p>
  </div>

</div>

---
layout: prism
heading: 훈련 데이터와 시험 데이터
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 지금까지 받은 메일 1만 통을 완벽하게 분류하는 스팸 필터를 만들었습니다. 그러나 필터가 필요한 것은 <span class="hl">내일 올 메일</span>입니다.

- 기계학습의 목표는 훈련 데이터를 맞히는 것이 아니라 <span class="hl">처음 보는 데이터를 맞히는 것</span>입니다. 이것이 <span class="hl">일반화</span>입니다.

<div style="margin: 0.5rem auto 0 auto; width: 80%; font-size: 0.82em;">

| | **훈련 데이터** | **시험 데이터** |
|---|---|---|
| 쓰임새 | 모델이 배우는 데 씁니다 | 다 배운 뒤 실력을 확인하는 데 씁니다 |
| 모델이 본 적이 있는가 | 있습니다 | **없습니다** |
| 학교에 비유하면 | 연습 문제 | 시험 문제 |

</div>

- 원칙은 하나입니다. <span class="hl">시험 데이터는 학습에 절대 쓰지 않습니다.</span>

---
layout: prism
heading: "연습: 100점"
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 시험 문제와 답을 미리 본 학생이 100점을 받았습니다.

- 이 점수는 그 학생의 <span class="hl">실력</span>을 보여 줄까요?

- 이 상황은 <span class="hl">기계학습의 말</span>로 하면 무엇에 해당할까요?

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 100점"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 보여 주지 않습니다. 그 점수는 배운 것을 새 문제에 적용하는 능력이 아니라 <span class="hl">기억</span>을 쟀습니다. 문제를 조금만 바꿔도 점수가 달라질 것입니다.

- 기계학습의 말로 하면 <span class="hl">시험 데이터가 학습에 새어 들어간 것</span>입니다. 이렇게 얻은 높은 성능은 실제 사용에서 재현되지 않습니다.

- 2주차와 같은 구조입니다. AI의 도움으로 연습 문제를 잘 푼 것이 "나는 할 수 있다"는 증거가 아니었듯, 훈련 데이터에서의 높은 성능은 "모델이 배웠다"는 증거가 아닙니다.

- <span class="hl">수행과 학습은 다릅니다.</span>

---
layout: prism
heading: "과적합: 답을 외운 모델"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 모델이 훈련 데이터의 <span class="hl">우연한 특징까지</span> 외워서, 훈련 데이터에서는 잘하지만 새 데이터에서는 못하는 것이 <span class="hl">과적합</span>입니다.

- 반대로 모델이 너무 단순해 훈련 데이터조차 제대로 따라가지 못하는 것이 <span class="hl">과소적합</span>입니다.

<div style="margin: 0.6rem auto 0 auto; width: 92%; font-size: 0.82em;">

| | 과소적합 | 알맞음 | 과적합 |
|---|---|---|---|
| 모델 | 너무 단순합니다 | 적당합니다 | 너무 복잡합니다 |
| 훈련 데이터에서 | 못합니다 | 잘합니다 | **아주** 잘합니다 |
| 시험 데이터에서 | 못합니다 | 잘합니다 | **못합니다** |
| 학생에 비유하면 | 공부를 덜 했습니다 | 원리를 이해했습니다 | 기출문제의 답만 외웠습니다 |

</div>

---
layout: prism
heading: "Playground: 복잡할수록 좋은가"
---

<NotesPg :zoom="0.8"><OverfitPlay lang="ko" /></NotesPg>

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
  - 복잡도를 1에서 7까지 천천히 올립니다. <span class="hl">훈련 데이터의 오차</span>는 어떻게 변합니까?
  - 복잡도 7에서 곡선은 여덟 점을 정확히 지납니다. 점선(실제 규칙)과 닮았습니까?
  - "시험 데이터 보기"를 누르고 다시 1에서 7까지 올립니다. <span class="hl">시험 데이터의 오차</span>는 어디서 가장 작습니까?

- 모델이 복잡해질수록 <span class="hl">훈련 오차는 계속 줄어듭니다</span>. 복잡한 모델은 무엇이든 외울 수 있습니다.

- <span class="hl">시험 오차는 줄다가 다시 커집니다.</span> 어느 지점을 넘으면 모델은 규칙이 아니라 점마다의 우연한 흔들림을 외웁니다.

- 가장 좋은 모델은 훈련 오차가 가장 작은 모델이 아니라 <span class="hl">시험 오차가 가장 작은</span> 모델입니다.

---
layout: prism
heading: "데이터가 치우치면 모델도 치우친다"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 연구자들이 일부러 꾸민 유명한 실험이 있습니다.
  - 늑대와 허스키를 구별하는 분류기를 치우친 사진으로 학습시켰습니다. <span class="hl">늑대 사진은 모두 배경에 눈이 있었습니다.</span>
  - 훈련 데이터에서는 잘했습니다. 그러나 분류기는 동물이 아니라 <span class="hl">배경에 눈이 있는지</span>를 보고 있었습니다. 눈밭의 허스키는 "늑대"였습니다.

- 모델은 우리가 가르치려던 것이 아니라 <span class="hl">데이터에서 가장 쉽게 정답과 이어지는 것</span>을 배웠습니다.

- 이것이 <span class="hl">데이터의 치우침</span>입니다. 실제로 문제가 되는 사례는 훨씬 심각합니다.
  - 특정 집단의 얼굴 사진이 적은 데이터로 학습한 얼굴 인식 시스템은 그 집단에서 오류가 더 많습니다.
  - 과거의 채용 기록으로 학습한 모델은 과거의 편견을 되풀이할 수 있습니다. (12주차)

<div class="sub-item">

모델은 데이터의 <b>거울</b>입니다. "얼마나 자주 맞는가"와 함께 늘 <b>"무엇으로 배웠는가"</b>를 물어야 합니다.

</div>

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

- <span class="hl">퍼셉트론</span>은 예시에서 스스로 가중치를 고칩니다. $w_i \leftarrow w_i + \eta\,(t-y)\,x_i$. 5주차의 예측 오차 학습과 모양이 같습니다.

- 퍼셉트론은 <span class="hl">직선 하나</span>를 긋습니다. XOR를 배우지 못하고, 중간 층을 학습시킬 방법이 없었습니다. <span class="hl">첫 번째 겨울</span>입니다.

- <span class="hl">전문가 시스템</span>은 사람이 규칙을 써 넣는 방식의 한계를 드러냈습니다. <span class="hl">두 번째 겨울</span>입니다.

- <span class="hl">역전파</span>는 오차를 거꾸로 전달합니다. 2012년 <span class="hl">데이터, 계산 능력, 알고리즘</span>이 함께 갖춰져 신경망이 딥러닝으로 되살아났습니다.

- 목표는 <span class="hl">일반화</span>입니다. 시험 데이터는 학습에 쓰지 않습니다. <span class="hl">과적합</span>은 외우는 것이고, 데이터가 치우치면 모델도 치우칩니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">6주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 코드 없이 모델 학습시키기</p>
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

- <span class="hl">데이터 수집 → 학습 → 시험</span>의 전 과정을 직접 해 봅니다.

- <span class="hl">일부러 치우친 데이터</span>로 분류기를 실패시키고, 이유를 설명합니다.

- 대화형 AI에게 표 데이터를 분석시키고 <span class="hl">검산</span>합니다.

- 2인 1조로 진행합니다. 노코드 분류기(예: Teachable Machine의 이미지 프로젝트, 가입 불필요), 구별할 물건 두 개, LMS의 표 데이터 파일을 준비합니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 20분 | 1. 분류기 학습시키기 |
| 20분 | 2. 일부러 실패시키기 |
| 15분 | 3. AI로 표 데이터 분석하고 검산하기 |
| 10분 | 결과 공유 |
| 5분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: "활동 1: 분류기 학습시키기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 도구를 열고 클래스 두 개를 만듭니다. 예: "펜"과 "지우개".

- <span class="hl">데이터 수집</span>: 클래스마다 웹캠으로 사진을 30장쯤 찍습니다. 물건을 돌리고, 가까이 멀리 옮기며 다양하게 찍습니다. (웹캠이 없으면 휴대전화 사진을 올립니다.)

- <span class="hl">학습</span>: 학습 버튼을 누르고 끝날 때까지 기다립니다.

- <span class="hl">시험</span>: 학습에 쓰지 않은 새 각도와 거리에서 물건을 보여 줍니다. 클래스마다 10번 시험하고 몇 번 맞혔는지 적습니다.

- 해 보기: 두 물건을 <span class="hl">동시에</span>, <span class="hl">아무것도</span> 보여 주지 않기, 학습하지 않은 <span class="hl">세 번째 물건</span>.

<div class="sub-item">

이 분류기는 "모르겠다"고 답하지 않습니다. 무엇을 보여 주든 배운 두 클래스 가운데 하나를 고릅니다. 2주차의 언어 모델과 닮았습니다.

</div>

</div>

---
layout: prism
heading: "활동 2: 일부러 실패시키기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 늑대와 허스키 실험을 직접 재현합니다. 새 분류기를 만들고 데이터를 <span class="hl">일부러 치우치게</span> 모읍니다.
  - 클래스 A의 사진은 모두 <span class="hl">한 배경</span>에서 찍습니다 (예: 흰 벽 앞).
  - 클래스 B의 사진은 모두 <span class="hl">다른 배경</span>에서 찍습니다 (예: 창문 앞, 책상 위).

- 학습한 뒤 학습 때와 같은 조건에서 시험합니다. 잘합니까?

- 이제 <span class="hl">배경을 바꿔서</span> 시험합니다. 그다음 물건 없이 <span class="hl">배경만</span> 보여 줍니다. 무엇이라고 답합니까?

- <span class="hl">이 분류기가 실제로 배운 것</span>을 한 문장으로 적습니다.

- 시간이 남으면 배경을 섞어 데이터를 다시 모으고 재학습해, 문제가 고쳐지는지 확인합니다.

<div class="sub-item">

사진에 사람의 얼굴이 들어가지 않게 합니다. 웹캠은 물건과 배경만 향하게 합니다.

</div>

</div>

---
layout: prism
heading: "활동 3: 표 데이터 분석과 검산 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- LMS 이번 주 자료의 표 데이터 파일을 대화형 AI에 올립니다. (올릴 수 없는 도구라면 표의 내용을 붙여 넣습니다.)

- 다음을 요청합니다.
  - "이 표에 무엇이 들어 있는지 설명해 줘. 각 열의 뜻과 행의 수를 알려 줘."
  - "&#91;숫자 열&#93;의 평균, 최댓값, 최솟값을 알려 줘."
  - "&#91;범주 열&#93;별로 &#91;숫자 열&#93;의 평균을 비교하는 막대그래프를 그려 줘."

- <span class="hl">검산합니다.</span> AI가 준 값 가운데 두 개를 골라 스프레드시트나 계산기로 직접 계산합니다. 행의 수가 맞습니까? 평균이 맞습니까?

- 값이 다르면 차이가 어디서 생겼는지 찾습니다. (빈칸을 어떻게 처리했는가? 일부 행만 읽었는가?)

<div class="sub-item">

대화형 AI는 실제로 코드를 실행할 때도 있고, 실행 없이 그럴듯한 숫자를 말할 때도 있습니다. 겉으로는 구별할 수 없습니다.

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
  - <span class="hl">활동 1의 시험 결과</span>: 클래스마다 10번 가운데 몇 번 맞혔는가
  - <span class="hl">실패 사례 하나</span>: 어떤 데이터로 학습했는가, 어떤 입력을 어떻게 틀렸는가, 분류기가 실제로 배운 것은 무엇이라고 생각하는가
  - <span class="hl">검산 결과</span>: AI가 준 값 두 개와 직접 계산한 값
  - <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - 분류기는 우리가 가르치려던 것을 배웠습니까, 다른 것을 배웠습니까?
  - 활동 2의 분류기를 "훈련 데이터로만" 평가했다면 문제를 알아챘을까요?
  - 우리가 쓰는 AI 서비스가 치우친 데이터로 학습했는지 알려면 무엇을 물어야 할까요?

</div>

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

- 이번 주: 퍼셉트론은 <span class="hl">틀리면 고칩니다</span>. 신경망은 두 번의 겨울을 지나 역전파, 데이터, 계산 능력으로 되살아났습니다. 진짜 목표는 <span class="hl">일반화</span>입니다.

- 실습에서는 분류기를 직접 학습시키고, <span class="hl">치우친 데이터</span>로 실패시키고, AI의 계산을 검산했습니다.

- <span class="hl">다음 주 (7주차)</span>: 시각과 언어
  - A회차: 보는 뇌, 시각 피질에서 합성곱 신경망으로, 낱말의 뜻을 숫자로
  - B회차: 멀티모달 도구
  - 수업 전에: 강의 노트의 7주차 개요 페이지를 읽어 옵니다.

- <span class="hl">중간고사 (8주차)</span>: 4월 20일(화) 09:00–10:00, 강의실

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
