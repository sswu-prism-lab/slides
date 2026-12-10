---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AIC - Lecture 7 (KO)
download: true
info: |
  ## Introduction to AI Convergence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/introduction-to-ai-convergence-2027/lecture-7/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">7주차: 시각과 언어</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span class="text-gray-900 dark:text-gray-100">시각과 언어</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">보는 뇌</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">시각 피질에서 합성곱 신경망으로</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">언어: 낱말의 뜻을 숫자로</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(목, 75분, 실습)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">실습: 멀티모달 도구</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이미지 읽기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">개념 그림 만들기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">음성 인식, 진짜와 만든 것 구별하기</p>
  </div>
</div>

---
layout: prism
heading: 6주차 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">퍼셉트론</span>은 오차만큼 스스로 가중치를 고칩니다. 직선 하나로는 XOR를 배우지 못합니다.

- <span class="hl">역전파</span>로 여러 층을 학습시킬 수 있게 되었습니다. 2012년 데이터, 계산 능력, 알고리즘이 만났습니다. <span class="hl">AlexNet</span>과 딥러닝입니다.

- 목표는 <span class="hl">일반화</span>입니다. 모델은 데이터의 거울입니다.

- 이번 주: AlexNet은 <span class="hl">보는</span> 신경망이었습니다. 그 설계는 어디서 왔을까요? 그리고 신경망은 <span class="hl">낱말</span>을 어떻게 다룰까요?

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

- 뇌는 눈에 들어온 빛의 점들에서 어떻게 <span class="hl">물체</span>를 알아볼까요?

- 뇌가 보는 방식을 기계로 옮기면 어떤 모양이 될까요?

- 낱말의 <span class="hl">뜻</span>을 숫자로 나타낼 수 있을까요?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">보는 뇌</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">눈은 카메라가 아니다</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Hubel과 Wiesel의 발견</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">계층적 처리: 선에서 얼굴까지</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">시각 피질에서 합성곱 신경망으로</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">언어: 낱말의 뜻을 숫자로</span></p>
  </div>

</div>

---
layout: prism
heading: 눈은 카메라가 아니다
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- <span class="hl">망막</span>에는 빛을 받아들이는 세포가 1억 개 넘게 있습니다. 그러나 망막에 맺히는 것은 <span class="hl">빛의 점들</span>뿐입니다. "컵"이나 "친구의 얼굴"이라는 정보는 없습니다.

- <span class="hl">본다는 것</span>은 빛의 점들에서 <span class="hl">물체를 알아내는 계산</span>입니다. 이 계산은 눈이 아니라 뇌에서 일어납니다.

<div style="margin: 0.5rem auto 0 auto; width: 84%; font-size: 0.8em;">

| 단계 | 위치 | 하는 일 |
|:---:|---|---|
| 1 | 망막 | 빛을 신경 신호로 바꿉니다 |
| 2 | 시상의 중계 부위 | 신호를 대뇌로 전달합니다 |
| 3 | 1차 시각 피질 (V1) | 방향을 가진 **선과 가장자리**를 찾습니다 |
| 4 | 그다음 시각 영역들 | 선을 조합해 **모서리, 곡선, 무늬**를 찾습니다 |
| 5 | 더 높은 영역 | **물체와 얼굴**을 알아봅니다 |

</div>

- 신호는 여러 단계를 거치고, 단계마다 조금 더 복잡한 것을 알아냅니다.

</div>

---
layout: prism
heading: Hubel과 Wiesel의 발견
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 1950년대 말 Hubel과 Wiesel은 고양이의 1차 시각 피질에서 뉴런 하나하나의 반응을 기록했습니다.
  - 화면의 점에는 뉴런이 거의 반응하지 않았습니다. 슬라이드 가장자리가 드리운 <span class="hl">선의 그림자</span>에 뉴런이 세차게 발화했습니다.

- V1의 뉴런은 시야의 아주 작은 영역, 곧 <span class="hl">수용장</span>만 보고, <span class="hl">특정 방향의 선</span>에 가장 강하게 반응합니다.

<div style="margin: 0.5rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 종류 | 반응하는 것 | 특징 |
|---|---|---|
| **단순 세포** | 수용장 안 **정해진 위치**에 있는 특정 방향의 선 | 선이 조금만 옆으로 가도 반응이 줄어듭니다 |
| **복합 세포** | 수용장 안 **어디에 있든** 특정 방향의 선 | 위치가 조금 달라져도 계속 반응합니다 |

</div>

- 복합 세포는 단순 세포 여럿의 출력을 <span class="hl">모아서</span> 만들어집니다. (1981년 노벨상)

</div>

---
layout: prism
heading: "연습: 단순 세포"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 어떤 단순 세포가 <span class="hl">세로선</span>에 가장 강하게 반응합니다. 이 세포의 수용장에 다음 자극을 차례로 보여 줍니다.

- 반응이 <span class="hl">강한 것부터 약한 것</span> 순서로 나열해 보세요.
  - (가) 수용장 한가운데의 세로선
  - (나) 수용장 한가운데의 가로선
  - (다) 수용장 전체를 고르게 덮는 밝은 빛
  - (라) 수용장 한가운데의 약간 기울어진 선

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 단순 세포"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">(가) > (라) > (나) ≈ (다)</span>

- (가) 좋아하는 방향의 선이 맞는 위치에 있으므로 반응이 가장 강합니다.

- (라) 방향이 조금 어긋나 반응이 줄어듭니다. (나) 방향이 완전히 달라 거의 반응하지 않습니다.

- (다) 가장 놀라운 경우입니다. 빛은 가장 많이 들어오는데 거의 반응하지 않습니다. 이 세포는 "밝기"가 아니라 <span class="hl">밝고 어두운 곳의 경계가 놓인 방향</span>에 반응합니다.

- 시각 피질은 밝기 자체가 아니라 <span class="hl">변화</span>, 곧 가장자리를 찾습니다. 물체의 윤곽은 가장자리로 이루어져 있습니다.

---
layout: prism
heading: "계층적 처리: 선에서 얼굴까지"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- V1을 지나면 수용장은 <span class="hl">넓어지고</span> 좋아하는 자극은 <span class="hl">복잡해집니다</span>. 높은 단계의 뉴런은 아래 단계의 출력을 <span class="hl">조합해</span> 만들어집니다. <span class="hl">계층적 처리</span>입니다.

<div style="margin: 0.4rem auto 0 auto; width: 70%; font-size: 0.8em;">

| 단계 | 뉴런이 반응하는 것 | 수용장 |
|---|---|---|
| 초기 | 방향을 가진 선, 가장자리 | 아주 좁습니다 |
| 중간 | 모서리, 곡선, 단순한 무늬 | 중간 |
| 후기 | 물체의 부분, 얼굴, 손 | 넓습니다 |

</div>

- 이 발견이 "보는 기계"에 남긴 설계도:

<div style="margin: 0.4rem auto 0 auto; width: 92%; font-size: 0.8em;">

| 원리 | 뇌에서 | 다음 절에서 만날 이름 |
|---|---|---|
| **좁게 본다** | 뉴런 하나는 시야의 작은 영역만 봅니다 | 필터 |
| **같은 일을 모든 곳에서 한다** | 세로선을 찾는 뉴런이 시야의 모든 위치마다 있습니다 | 합성곱 |
| **위치에 너그러워진다** | 복합 세포는 위치가 조금 달라도 반응합니다 | 풀링 |
| **쌓는다** | 단순한 특징을 조합해 복잡한 특징을 만듭니다 | 여러 층 |

</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보는 뇌</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">시각 피질에서 합성곱 신경망으로</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">필터와 합성곱</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">풀링과 층 쌓기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">닮은 점과 다른 점</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">언어: 낱말의 뜻을 숫자로</span></p>
  </div>

</div>

---
layout: prism
heading: "필터: 작은 영역에서 무늬 찾기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- Fukushima의 <span class="hl">네오코그니트론</span>(1980)은 Hubel과 Wiesel의 발견을 본떴습니다. LeCun은 여기에 역전파를 결합했습니다. 필터를 <span class="hl">데이터에서 학습</span>합니다. 이것이 <span class="hl">합성곱 신경망(CNN)</span>입니다.

- 컴퓨터에게 이미지는 <span class="hl">숫자의 표</span>입니다. <span class="hl">필터</span>(커널)는 보통 3×3쯤 되는 작은 숫자의 표입니다.

- 필터를 한 영역에 겹쳐 놓고 <span class="hl">같은 자리의 숫자끼리 곱해서 모두 더합니다</span>. 결과가 크면 그곳에 그 무늬가 있다는 뜻입니다.

$$
\text{세로 경계 필터}=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

- 왼쪽이 밝고 오른쪽이 어두운 곳에서 큰 값을 냅니다. 필터는 3주차의 뉴런에 <span class="hl">좁은 수용장</span>을 준 것입니다.

</div>

---
layout: prism
heading: "연습: 필터 적용하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 세로 경계 필터를 다음 세 영역에 각각 적용해 값을 구해 보세요. (1은 밝음, 0은 어두움)

$$
\text{필터}=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

$$
A=\begin{bmatrix}1&1&0\\1&1&0\\1&1&0\end{bmatrix},\qquad
B=\begin{bmatrix}1&1&1\\1&1&1\\1&1&1\end{bmatrix},\qquad
C=\begin{bmatrix}1&1&1\\1&1&1\\0&0&0\end{bmatrix}
$$

<div class="sub-item">

4분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 필터 적용하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 같은 자리의 숫자끼리 곱해서 모두 더합니다. 필터의 가운데 열은 0이므로 왼쪽 열과 오른쪽 열만 보면 됩니다.

- <span class="hl">A</span>: 왼쪽 열 $1+1+1=3$, 오른쪽 열 $-(0+0+0)=0$. 합은 <span class="hl">3</span>. 세로 경계가 있습니다.

- <span class="hl">B</span>: 왼쪽 열 $3$, 오른쪽 열 $-(1+1+1)=-3$. 합은 <span class="hl">0</span>. 고르게 밝아서 경계가 없습니다.

- <span class="hl">C</span>: 왼쪽 열 $1+1+0=2$, 오른쪽 열 $-(1+1+0)=-2$. 합은 <span class="hl">0</span>. 경계가 있지만 가로 방향입니다.

- 이 필터는 <span class="hl">단순 세포</span>와 똑같이 행동합니다. 좋아하는 방향의 경계에는 강하게 반응하고, 고른 밝기나 다른 방향의 경계에는 반응하지 않습니다.

</div>

---
layout: prism
heading: "합성곱: 같은 필터를 모든 곳에"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 세로 경계는 이미지의 어디에나 있을 수 있습니다. 그래서 <span class="hl">같은 필터를 모든 위치에 차례로 적용합니다</span>. 왼쪽 위에서 시작해 한 칸씩 옮겨 갑니다.

- 이 연산이 <span class="hl">합성곱</span>입니다. 결과는 새로운 숫자의 표입니다. 각 칸은 "이 위치에 그 무늬가 얼마나 있는가"를 말합니다.

- "같은 일을 모든 곳에서 한다"는 원리에 해당합니다.

- 큰 이점: 위치마다 다른 가중치를 두지 않고 <span class="hl">필터 하나를 함께 쓰므로</span>, 학습할 가중치의 수가 크게 줄어듭니다.

- 필터 하나는 <span class="hl">한 가지 무늬</span>만 찾습니다. 그래서 실제 신경망은 한 층에 필터를 수십, 수백 개 둡니다.

---
layout: prism
heading: "Playground: 필터 밀어 보기"
---

<NotesPg :zoom="0.72"><Window2dPlay mode="conv" lang="ko" /></NotesPg>

---
layout: prism
heading: 풀링과 층 쌓기
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">풀링</span>은 합성곱 결과에서 가까운 칸들을 묶어 값 하나로 줄입니다. 예를 들어 2×2 묶음마다 가장 큰 값만 남깁니다.
  - 무늬가 한 칸 옆으로 가도 값은 거의 변하지 않습니다. <span class="hl">복합 세포</span>가 하는 일입니다.

<div style="margin: 0.5rem auto 0 auto; width: 90%; font-size: 0.8em;">

| 층 | 필터가 찾는 것 | 뇌에서 대응하는 것 |
|---|---|---|
| 첫 층 | 여러 방향의 가장자리, 색의 경계 | 1차 시각 피질의 단순 세포 |
| 중간 층 | 모서리, 곡선, 질감 | 중간 시각 영역 |
| 깊은 층 | 눈, 바퀴, 털 같은 물체의 부분 | 높은 시각 영역 |
| 마지막 | "고양이", "자동차" 같은 판정 | 물체 인식 |

</div>

- 이 필터들은 <span class="hl">사람이 설계하지 않습니다</span>. 정답이 붙은 사진 수백만 장으로 학습시키면 역전파가 숫자를 찾습니다.

- 학습된 첫 층의 필터를 꺼내 보면 <span class="hl">가장자리 검출기</span>가 나옵니다. Hubel과 Wiesel이 찾은 것과 닮았습니다. 같은 문제를 푼 뇌와 기계가 비슷한 해법에 이르렀습니다.

</div>

---
layout: prism
heading: 닮은 점과 다른 점
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 98%; font-size: 0.82em;">

| | 뇌의 시각 | 합성곱 신경망 |
|---|---|---|
| 닮은 점 | 좁은 수용장, 계층적 처리, 가장자리부터 시작 | 같습니다 |
| 배우는 방법 | 정답 없이, 보고 움직이며 배웁니다 | 정답이 붙은 사진 수백만 장이 필요합니다 |
| 신호의 방향 | 위에서 아래로 내려오는 신호도 많습니다 (기대가 보는 것에 영향을 줍니다) | 주로 아래에서 위로만 흐릅니다 |
| 속는 방식 | 착시 | 사람 눈에는 보이지 않는 미세한 변화로 판정이 뒤바뀔 수 있습니다 |

</div>

- 합성곱 신경망은 뇌에서 <span class="hl">영감을 얻은</span> 것이지, 뇌를 <span class="hl">복사한</span> 것이 아닙니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보는 뇌</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">시각 피질에서 합성곱 신경망으로</span></p>
    <p style="margin: 1.2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">언어: 낱말의 뜻을 숫자로</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">뇌 속의 언어</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">분포 가설과 낱말 벡터</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">낱말에서 문장으로</span></p>
  </div>

</div>

---
layout: prism
heading: 뇌 속의 언어
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- 신경망은 숫자만 다룰 수 있습니다. 이미지는 처음부터 숫자의 표였지만 낱말은 그렇지 않습니다.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 발견 | 손상된 곳 | 나타난 증상 |
|---|---|---|
| Broca, 1861년 | 왼쪽 이마엽의 아래쪽 뒷부분 | 말을 **알아듣지만**, 유창하게 **말하지 못합니다** |
| Wernicke, 1874년 | 왼쪽 관자엽의 위쪽 뒷부분 | 유창하게 **말하지만** 뜻이 통하지 않고, 말을 **알아듣지 못합니다** |

</div>

- 말을 <span class="hl">만드는 것</span>과 <span class="hl">알아듣는 것</span>은 서로 다른 영역에 더 크게 의존하며, 주로 뇌의 왼쪽이 맡습니다.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| | 기호로 다루기 | 숫자로 다루기 |
|---|---|---|
| 방법 | 사람이 사전과 규칙을 써 넣습니다 | 방대한 글에서 낱말이 **어떻게 쓰이는지**를 배우게 합니다 |
| 강점 | 정확하고 설명할 수 있습니다 | 사람이 일일이 쓰지 않아도 됩니다 |
| 약점 | 세상의 모든 지식을 다 써 넣을 수 없습니다 | 왜 그런 값이 되었는지 설명하기 어렵습니다 |

</div>

</div>

---
layout: prism
heading: "연습: 지어낸 낱말"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 다음 문장들의 빈칸에는 같은 지어낸 낱말 <span class="hl">"투바"</span>가 들어갑니다.
  - "아침마다 따뜻한 **투바**를 한 잔 마신다."
  - "**투바**에 설탕을 넣을까요, 우유를 넣을까요?"
  - "이 카페는 **투바** 향이 좋기로 유명하다."

- "투바"는 무엇과 비슷한 것일까요?

- <span class="hl">사전을 보지 않고도</span> 그렇게 짐작할 수 있는 이유는 무엇일까요?

<div class="sub-item">

3분 동안 해 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 지어낸 낱말"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- "투바"는 <span class="hl">커피나 차와 비슷한 음료</span>라고 짐작할 수 있습니다.

- <span class="hl">함께 나오는 낱말</span> 덕분입니다. "따뜻한", "한 잔", "마신다", "설탕", "우유", "카페", "향". 커피나 차가 쓰일 자리에 똑같이 놓여 있습니다.

- 우리는 낱말의 뜻을 대부분 이렇게 배웠습니다. 어릴 때 사전을 찾아 가며 말을 배운 사람은 없습니다.

- <span class="hl">분포 가설</span>: <span class="hl">비슷한 맥락에 나오는 낱말은 뜻이 비슷합니다.</span>

- 그러므로 낱말의 뜻을 따로 정의할 필요가 없습니다. 어떤 낱말과 함께 나오는지를 세면 됩니다. 그것은 숫자입니다.

---
layout: prism
heading: "낱말 벡터: 뜻을 위치로"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 낱말 하나를 <span class="hl">숫자 여러 개의 묶음</span>으로 나타냅니다. 이것이 <span class="hl">낱말 벡터</span> 또는 <span class="hl">임베딩</span>입니다.

- 숫자 두 개는 지도 위의 한 점입니다. 수백 개여도 생각은 같습니다. 낱말 하나가 아주 큰 공간의 <span class="hl">한 점</span>이 됩니다.

- 점의 위치는 <span class="hl">학습으로</span> 정합니다. 방대한 글을 읽으며, 비슷한 맥락에 나오는 낱말이 서로 가까워지도록 위치를 조금씩 고칩니다.

- 그 결과 <span class="hl">뜻이 비슷한 낱말은 가까이</span>, 뜻이 다른 낱말은 멀리 놓입니다.

- <span class="hl">가까움</span>은 뜻의 비슷함을 나타냅니다. <span class="hl">방향</span>은 관계를 나타냅니다. "남자에서 여자로"는 "왕에서 여왕으로"와 같은 방향입니다.

---
layout: prism
heading: "Playground: 낱말 지도"
---

<NotesPg :zoom="0.75"><WordMapPlay lang="ko" /></NotesPg>

---
layout: prism
heading: 낱말에서 문장으로
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- "왕과 여왕은 성별이 다르다"고 알려 준 사람은 없습니다. 모델은 <span class="hl">다음 낱말을 맞히도록</span> 학습했을 뿐이고, 그 과정에서 이 구조가 저절로 생겼습니다.

- 주의: 낱말 벡터는 글에서 배우므로 <span class="hl">글에 담긴 편견도 함께 배웁니다</span>. 6주차의 "데이터가 치우치면 모델도 치우친다"가 언어에서 나타난 모습입니다.

- 한계: 낱말마다 고정된 점 하나이므로 <span class="hl">맥락에 따라 달라지는 뜻</span>을 담지 못합니다 ("배가 고프다", "배를 타고 간다").

- 2017년 <span class="hl">트랜스포머</span>가 발표되었습니다. 문장 속의 낱말들이 서로를 참고해 자기 벡터를 맥락에 맞게 고칩니다. 오늘날의 대화형 AI는 이 구조를 아주 크게 만든 것입니다. (9주차)

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.78em;">

| | 사람 | 거대 언어 모델 |
|---|---|---|
| 배우는 데 필요한 말의 양 | 어린 시절 몇 년 동안 듣는 말 | 사람이 평생 읽을 수 없을 만큼 방대한 글 |
| 낱말과 세상의 연결 | "뜨겁다"를 데어 보고 압니다 | "뜨겁다"가 어떤 낱말과 함께 나오는지로 압니다 |

</div>

</div>

---
layout: prism
heading: 2부를 마치며
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="margin: 0rem auto 0 auto; width: 96%; font-size: 0.84em;">

| 주차 | 한 줄 요약 |
|:---:|---|
| 3 | 뉴런은 더하고, 비교하고, 내보냅니다. 뉴런을 이으면 무엇이든 계산할 수 있습니다 |
| 4 | 뇌는 변하는 세상에서 행동을 고르기 위해 생겼고, 그래서 배웁니다 |
| 5 | 배운다는 것은 시냅스가 변하는 것이고, 틀린 만큼 고치는 것입니다 |
| 6 | 기계도 같은 원리로 배웁니다. 데이터와 계산 능력이 갖춰지자 그 원리가 힘을 발휘했습니다 |
| 7 | 보는 것과 말하는 것 모두, 뇌에서 얻은 생각이 기계의 설계가 되었습니다 |

</div>

- <span class="hl">중간고사</span>: 4월 20일(화) 09:00–10:00, 강의실. 범위: 2부 전체 (3주차–7주차 강의 노트).

- 준비 방법: 각 절의 "정리"와 "생각해 보기"를 <span class="hl">AI 없이</span> 다시 풀어 봅니다. 강의 노트를 자료로 주고 AI에게 퀴즈를 내게 하는 것(3주차 실습)도 좋습니다.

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

- <span class="hl">본다는 것</span>은 빛의 점들에서 물체를 알아내는 계산입니다. V1의 뉴런은 좁은 <span class="hl">수용장</span> 안에서 <span class="hl">특정 방향의 선</span>에 반응하고, 처리는 <span class="hl">계층적</span>입니다.

- <span class="hl">합성곱 신경망</span>은 이 원리를 옮긴 것입니다. <span class="hl">필터</span>는 작은 영역에서 한 가지 무늬를 찾고, <span class="hl">합성곱</span>은 그것을 모든 곳에 적용하고, <span class="hl">풀링</span>은 위치에 너그럽게 만듭니다.

- 필터는 <span class="hl">데이터에서 학습</span>하며, 학습된 첫 층은 시각 피질의 세포를 닮습니다.

- <span class="hl">분포 가설</span>: 비슷한 맥락에 나오는 낱말은 뜻이 비슷합니다. <span class="hl">낱말 벡터</span>는 공간의 한 점입니다. 가까움은 비슷함, 방향은 관계입니다.

- 낱말 벡터는 글의 편견도 배웁니다. 맥락을 다루는 <span class="hl">트랜스포머</span>가 오늘날 대화형 AI의 바탕입니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">7주차 · 두 번째 회차 (목, 75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">실습: 멀티모달 도구</p>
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

- AI에게 <span class="hl">사진과 도표를 읽게</span> 하고, 어디서 잘하고 어디서 틀리는지 알아봅니다.

- <span class="hl">이미지 생성</span> 프롬프트의 요소를 익혀 개념을 설명하는 그림을 만듭니다.

- <span class="hl">음성 인식</span>을 써 보고 오류를 찾습니다.

- <span class="hl">표시, 저작권, 딥페이크</span>에 관한 규칙을 알고 지킵니다. 2인 1조. Claude 등을 추천합니다. 이미지는 몇 장만 만듭니다.

</div>
<div style="font-size: 0.82em;">

| 시간 | 내용 |
|:---:|---|
| 5분 | 실습 목표 안내, 시연 |
| 15분 | 1. 이미지 읽기 |
| 20분 | 2. 개념 그림 만들기 |
| 10분 | 3. 음성 인식 |
| 15분 | 4. 진짜와 만든 것 구별하기, 규칙 정리 |
| 10분 | 제출물 정리 |

</div>
</div>

---
layout: prism
heading: "지켜야 할 것, 활동 1: 이미지 읽기 (15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.93em;">

- 항상 지킵니다.
  - <span class="hl">실제 사람의 얼굴 사진을 올리지 않습니다</span> (자신, 친구, 유명인 모두).
  - <span class="hl">실제 사람을 닮은 이미지나 목소리를 만들지 않습니다.</span>
  - 특정 작가의 화풍이나 기존 캐릭터를 따라 하게 하지 않습니다.
  - 만든 이미지에는 늘 <span class="hl">AI로 만들었음</span>을 표시합니다.

- 활동 1: 얼굴이 없는 이미지 세 가지를 올립니다. 강의실이나 책상의 <span class="hl">사진</span>, 2절 Playground의 <span class="hl">화면 캡처</span>, <span class="hl">손으로 쓴 메모</span> 한 줄.
  - "이 이미지에 무엇이 있는지 설명해 줘." / "물건이 몇 개야? 하나씩 세어 줘." / "이 표의 숫자를 정확히 읽어 줘." / "뭐라고 쓰여 있어?"

- 답을 실제와 비교합니다. 어디서 틀립니까? 전체 묘사, 물건의 수, 작은 글자와 숫자, 왼쪽과 오른쪽.

- 오류 하나를 골라, 왜 그런 것이 틀리기 쉬운지 이야기합니다.

</div>

---
layout: prism
heading: "활동 2: 개념 그림 만들기 (20분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.9em;">

- 3~7주차의 개념 하나를 고릅니다 (뉴런의 구조, 탐험과 활용, 예측 오차, 과적합, 시각의 계층적 처리). 먼저 구도를 <span class="hl">종이에 손으로</span> 그려 봅니다.

<div style="margin: 0.4rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 요소 | 묻는 것 | 예 |
|---|---|---|
| 대상 | 무엇을 그리는가 | "뉴런 하나. 왼쪽에 가지돌기, 가운데 세포체, 오른쪽으로 긴 축삭" |
| 구도 | 어떻게 배치하는가 | "옆에서 본 모습, 왼쪽에서 오른쪽으로 신호가 흐른다" |
| 양식 | 어떤 느낌인가 | "교과서 삽화, 단순한 선, 흰 배경" |
| 제외 | 넣지 말 것 | "글자 없음, 사람 없음" |

</div>

- 그림을 만들고 <span class="hl">강의 노트와 비교해 틀린 곳</span>을 찾습니다. 과학 삽화는 구조가 틀리는 일이 많습니다.

- 프롬프트를 한두 번 고칩니다. 무엇을 바꿨고 그 결과 무엇이 달라졌는지 적습니다. 가장 나은 그림을 고르고, 남은 오류를 글로 적습니다.

<div class="sub-item">

이미지 생성 도구는 그림 속 글자를 자주 틀립니다. 프롬프트에서 글자를 빼고, 이름표는 나중에 직접 붙입니다.

</div>

</div>

---
layout: prism
heading: "활동 3과 4 (10분 + 15분)"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.95em;">

- <span class="hl">활동 3: 음성 인식</span>
  - 강의 노트의 한 문단(3~4문장)을 소리 내어 읽고 음성 인식으로 받아 적게 합니다. 한국어로 한 번, 영어판으로 한 번.
  - 받아 적은 글을 원문과 비교해 틀린 낱말에 표시합니다. 어떤 낱말이 틀렸습니까? (전문 용어, 사람 이름, 영어와 한국어가 섞인 곳)

- <span class="hl">활동 4: 진짜와 만든 것 구별하기</span>
  - 활동 2의 그림을 다른 조와 바꿔 봅니다. AI로 만들었음을 알 수 있는 흔적이 있습니까?
  - 흔적을 찾기 어렵다면 그것은 무엇을 뜻합니까? AI로 만든 이미지에 왜 표시를 해야 합니까? 실제 사람의 얼굴이나 목소리를 흉내 내는 것은 왜 문제입니까? 학습에 쓰인 그림을 만든 사람들의 권리는 어떻습니까?
  - 팀 프로젝트에서 생성 이미지를 쓸 때 지킬 <span class="hl">규칙 세 가지</span>를 조에서 정합니다.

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
  - <span class="hl">개념 그림 한 장</span> (AI로 만들었음을 표시)
  - <span class="hl">과정 기록</span>: 쓴 프롬프트, 고친 내용, 그림에 남은 오류
  - <span class="hl">이미지 읽기에서 찾은 오류 하나</span>
  - <span class="hl">조에서 정한 규칙 세 가지</span>
  - <span class="hl">AI 사용 명세</span>: 도구, 용도, 내가 한 일, 발견한 오류

- 돌아보기:
  - AI는 이미지에서 무엇을 잘 읽고, 무엇을 자주 틀립니까?
  - 원하는 그림을 얻는 데 프롬프트의 어느 요소가 가장 도움이 되었습니까?
  - 만든 그림을 발표 슬라이드에 그대로 넣어도 됩니까? 넣는다면 무엇을 함께 적어야 합니까?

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

- 이번 주: <span class="hl">보는 것</span>과 <span class="hl">말하는 것</span> 모두, 뇌에서 얻은 생각이 기계의 설계가 되었습니다. 필터와 낱말 벡터는 <span class="hl">데이터에서 학습</span>합니다.

- 실습에서는 AI에게 이미지를 읽게 하고, 개념 그림을 만들고, 음성 인식을 써 보고, 생성물에 관한 규칙을 정했습니다.

- <span class="hl">다음 주 (8주차)</span>: 중간고사, 4월 20일(화) 09:00–10:00, 강의실. 범위: 3주차–7주차 강의 노트.

- <span class="hl">중간고사 이후 (9주차)</span>: 거대 언어 모델
  - 3부에서는 2부를 바탕으로 오늘날의 AI를 이해하고 직접 써 봅니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
