---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 13 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-13/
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
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">인공지능</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">13주차: 심층 학습의 실제와 강화학습</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">인공지능융합학부</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">2027년 봄학기</p>
</div>

---
layout: prism
heading: 과목 커리큘럼
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">서론과 지능형 에이전트</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">탐색에 의한 문제 해결</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">국소 탐색과 게임</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">게임 탐색과 제약 충족</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">CSP 탐색과 명제 논리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">논리 추론과 1차 논리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">지식 표현, 계획, 불확실성</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">중간고사</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">베이즈 네트워크</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">시간적 추론과 의사결정</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">예제로부터의 학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">비모수 모델과 신경망</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">딥러닝과 강화학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">언어, 비전, AI 윤리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">기말고사</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">합성곱 신경망</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">일반화</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">순환 신경망</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">보상으로부터의 학습</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">수동적 강화학습</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">능동적 강화학습</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">합성곱 신경망</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">합성곱과 커널</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">풀링과 구조</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">일반화</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순환 신경망</span></p>
  </div>

</div>

---
layout: prism
heading: 왜 합성곱인가
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.86em;">

- 지난주의 신경망은 완전 연결이었습니다. 모든 유닛이 모든 입력을 봅니다. 이미지에서는 두 가지 면에서 통하지 않습니다.
  - 가중치가 너무 많습니다. 1,000 × 1,000 컬러 이미지의 입력은 300만 개입니다. 유닛 1,000개의 은닉층 하나에 가중치 30억 개가 필요합니다.
  - 구조를 쓰지 못합니다. 가까운 픽셀은 서로 관련되고, 고양이는 사진의 어디에 있든 고양이입니다. 완전 연결 층은 이것을 위치마다 다시 배워야 합니다.

- <span class="hl">합성곱 신경망</span>(convolutional neural network, CNN)은 두 사실을 구조에 넣습니다.
  - <span class="hl">국소 연결</span>: 유닛은 앞 층의 작은 창만 봅니다.
  - <span class="hl">가중치 공유</span>: 한 층의 모든 유닛이 위치만 다르고 같은 가중치를 씁니다. 이 작은 가중치 묶음이 <span class="hl">커널</span>(kernel, 필터)입니다.

- <span class="hl">합성곱</span>(convolution)은 커널을 입력 위로 미끄러뜨리며 위치마다 가중 합을 적습니다. 커널 $(-1, 0, 1)$을 쓴 1차원 예:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| 입력 | 1 | 1 | 2 | 5 | 6 | 6 | 2 |
|---|---|---|---|---|---|---|---|
| 출력 | | 1 | 4 | 4 | 1 | −4 | |

</div>

- 출력은 입력이 올라가는 곳에서 크고 내려가는 곳에서 음수입니다. 이 커널은 <span class="hl">경계</span>(edge)를 찾습니다. 커널은 사람이 설계하지 않습니다. 가중치는 역전파로 학습됩니다.

</div>

---
layout: prism
heading: 2차원 합성곱
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.952em;">

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 이미지에서는 커널이 두 방향으로 미끄러지는 작은 정사각형입니다. 결과가 <span class="hl">특징 맵</span>(feature map)입니다. 오른쪽: 왼쪽이 어둡고 오른쪽이 밝은 곳에서 반응하는 2 × 2 커널.

- 출력의 크기: 입력의 폭이 $n$, 커널의 폭이 $k$이면

$$\text{출력의 폭} = \frac{n - k + 2p}{s} + 1$$

  - <span class="hl">보폭</span>(stride) $s$: 커널이 한 번에 옮겨 가는 칸 수. <span class="hl">패딩</span>(padding) $p$: 가장자리에 덧붙이는 0의 폭.

- 층 하나에 커널이 여러 개 있고 커널마다 특징 맵(<span class="hl">채널</span>) 하나가 나옵니다. 가중치의 수는 <span class="hl">이미지의 크기와 무관</span>합니다: $k \cdot k \cdot c_{in} \cdot c_{out} + c_{out}$개.
  - 흑백 이미지에 3 × 3 커널 8개: 80개. 28 × 28 이미지를 유닛 100개에 완전 연결: 78,500개.

</div>
<div>

<svg viewBox="0 0 330 150" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="6" y="24" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="24" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="50" y="24" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="72" y="24" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="24" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="39.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="46" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="46" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="50" y="46" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="72" y="46" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="46" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="61.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="68" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="68" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="50" y="68" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="72" y="68" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="68" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="83.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="90" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="50" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="72" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="90" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="105.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="6" y="112" width="22" height="22" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="17.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">0</text>
  <rect x="28" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="39.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="50" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="61.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="72" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="83.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="94" y="112" width="22" height="22" style="fill: rgba(92,96,168,0.35); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="105.0" y="127.0" text-anchor="middle" style="font-size: 11px; font-weight: 400; fill: currentColor;">1</text>
  <rect x="50" y="24" width="44" height="44" style="fill: none; stroke: #c2410c; stroke-width: 2.4;"/>
  <text x="61" y="16" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">이미지</text>
  <rect x="136" y="46" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="148.0" y="62.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">−1</text>
  <rect x="160" y="46" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="172.0" y="62.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="136" y="70" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="148.0" y="86.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">−1</text>
  <rect x="160" y="70" width="24" height="24" style="fill: rgba(194,65,12,0.15); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="172.0" y="86.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <text x="160" y="38" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">커널</text>
  <text x="124" y="74" text-anchor="middle" style="font-size: 14px; fill: currentColor;">∗</text><text x="198" y="74" text-anchor="middle" style="font-size: 14px; fill: currentColor;">=</text>
  <rect x="214" y="30" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="240" y="30" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="266" y="30" width="26" height="26" style="fill: rgba(75,160,143,0.72); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">2</text>
  <rect x="292" y="30" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="47.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="214" y="56" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="240" y="56" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="266" y="56" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="292" y="56" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="73.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="214" y="82" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="240" y="82" width="26" height="26" style="fill: rgba(75,160,143,0.42); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">1</text>
  <rect x="266" y="82" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="292" y="82" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="99.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="214" y="108" width="26" height="26" style="fill: rgba(75,160,143,0.72); stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="227.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">2</text>
  <rect x="240" y="108" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="253.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="266" y="108" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="279.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="292" y="108" width="26" height="26" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.4;"/>
  <text x="305.0" y="125.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">0</text>
  <rect x="266" y="30" width="26" height="26" style="fill: none; stroke: #c2410c; stroke-width: 2.4;"/>
  <text x="266" y="22" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">특징 맵</text>
  <text x="165" y="146" text-anchor="middle" style="font-size: 10.5px; fill: #c2410c;">−0 + 1 − 0 + 1 = 2</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 풀링과 CNN의 구조
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">풀링</span>(pooling)은 특징 맵을 줄입니다. <span class="hl">최대 풀링</span>은 2 × 2 블록마다 가장 큰 값만 남깁니다.
  - 폭과 높이가 절반이 되고, 특징이 한 픽셀 옮겨 가도 출력이 거의 같습니다.

- 전형적인 CNN은 (합성곱 + ReLU, 풀링)을 여러 번 쌓고 끝에 완전 연결 층과 소프트맥스를 둡니다. 예: 28 × 28 손글씨 숫자를 10개 클래스로 분류.

<svg viewBox="0 0 640 112" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="8" y="18.0" width="88" height="64" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="52.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">이미지</text>
  <text x="52.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">28 × 28 × 1</text>
  <path d="M98 50 L113 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="115" y="20.0" width="88" height="60" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/>
  <text x="159.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">합성곱 + ReLU</text>
  <text x="159.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">26 × 26 × 8</text>
  <path d="M205 50 L220 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="222" y="27.0" width="88" height="46" rx="6" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="266.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">풀링</text>
  <text x="266.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">13 × 13 × 8</text>
  <path d="M312 50 L327 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="329" y="30.0" width="88" height="40" rx="6" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/>
  <text x="373.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">합성곱 + ReLU</text>
  <text x="373.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">11 × 11 × 16</text>
  <path d="M419 50 L434 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="436" y="36.0" width="88" height="28" rx="6" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/>
  <text x="480.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">풀링</text>
  <text x="480.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">5 × 5 × 16</text>
  <path d="M526 50 L541 50" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="543" y="23.0" width="88" height="54" rx="6" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/>
  <text x="587.0" y="54" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">완전 연결</text>
  <text x="587.0" y="100" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;">400 → 10</text>
</svg>

- 층이 깊어질수록 유닛 하나가 보는 원래 이미지의 영역(<span class="hl">수용 영역</span>, receptive field)이 넓어집니다.
  - 앞쪽 층: 경계, 색, 질감. 가운데 층: 모서리, 무늬, 부분. 뒤쪽 층: 눈, 바퀴, 얼굴 같은 물체의 부분과 전체.
  - 이 <span class="hl">특징의 계층</span>을 사람이 정하지 않고 데이터에서 학습합니다.

---
layout: prism
heading: "연습: 손으로 하는 합성곱"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 5 × 5 이미지(0 = 어두움, 1 = 밝음)와 2 × 2 커널이 있습니다. 보폭은 1이고 패딩은 없습니다.

- (a) 특징 맵의 크기를 구하세요.

- (b) 특징 맵을 계산하세요. 창마다 왼쪽 열에는 −1, 오른쪽 열에는 1을 곱해서 더합니다.

- &#40;c&#41; ReLU를 적용한 뒤 2 × 2 최대 풀링(보폭 2)을 하세요.

- (d) 이 합성곱 층의 가중치는 편향을 포함해 몇 개인가요? 입력 25개를 출력 16개에 완전 연결하는 층은 몇 개인가요?

- (e) 이 커널은 이미지의 무엇에 반응하나요?

</div>
<div>

<div style="display: flex; gap: 1.2rem; justify-content: center; align-items: center; font-size: 0.8em;">
<div>

|   |   |   |   |   |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |

</div>
<div>

|   |   |
|---|---|
| −1 | 1 |
| −1 | 1 |

</div>
</div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 합성곱"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.5fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- (a) $(5 - 2 + 0) / 1 + 1 = 4$이므로 4 × 4입니다.

- (b) 오른쪽의 왼쪽 표. 예를 들어 맨 윗줄 셋째 칸의 창은 $\begin{smallmatrix} 0 & 1 \\ 0 & 1 \end{smallmatrix}$이므로 $-0 + 1 - 0 + 1 = 2$입니다.

- &#40;c&#41; 음수가 없으므로 ReLU는 아무것도 바꾸지 않습니다. 풀링 결과는 오른쪽 표입니다.

- (d) 합성곱 층: 가중치 4개와 편향 1개로 <span class="hl">5개</span>. 완전 연결 층: $25 \times 16 + 16 =$ <span class="hl">416개</span>.

- (e) 왼쪽이 어둡고 오른쪽이 밝은 곳, 즉 세로 방향의 경계에 반응합니다. 특징 맵의 0이 아닌 값은 이미지의 밝은 영역이 시작되는 대각선을 따라 놓입니다. 밝기가 일정한 곳에서는 −1과 1이 상쇄되어 0입니다.

</div>
<div>

<div style="display: flex; gap: 1.4rem; justify-content: center; align-items: center; font-size: 0.8em;">
<div>

|   |   |   |   |
|---|---|---|---|
| 0 | 0 | 2 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 |
| 2 | 0 | 0 | 0 |

</div>
<div>

|   |   |
|---|---|
| 1 | 2 |
| 2 | 0 |

</div>
</div>

</div>
</div>

---
layout: prism
heading: "Playground: 합성곱"
---

<ConvPlayground lang="ko" />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성곱 신경망</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">일반화</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">깊은 신경망이 과적합하는 이유</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">정칙화 기법</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순환 신경망</span></p>
  </div>

</div>

---
layout: prism
heading: 깊은 신경망의 일반화
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.929em;">

- 깊은 신경망은 가중치가 수백만 개여서 거의 어떤 훈련 집합이든, 레이블이 무작위여도, 완벽하게 맞출 수 있습니다. 훈련 손실만으로는 알 수 있는 것이 적습니다. 중요한 것은 검증 손실입니다.

- 신경망의 일반화를 돕는 기법이 여럿 있고, 함께 씁니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.88em;">

| 기법 | 하는 일 | 도움이 되는 이유 |
|---|---|---|
| <span class="hl">가중치 감쇠</span>(weight decay) | 손실에 $\lambda \sum_i w_i^2$을 더함 | 가중치를 작게 유지 (11주차의 정칙화) |
| <span class="hl">드롭아웃</span>(dropout) | 훈련 걸음마다 무작위로 일부 유닛을 끔 | 유닛이 특정한 다른 유닛에 기댈 수 없음. 솎아 낸 신경망 여럿의 앙상블처럼 작용 |
| <span class="hl">조기 종료</span>(early stopping) | 검증 손실이 오르기 시작하면 훈련을 멈춤 | 훈련 걸음 수가 초매개변수가 됨 |
| <span class="hl">데이터 증강</span>(data augmentation) | 예제를 바꾼 사본을 더함: 옮기고, 뒤집고, 자르고, 색을 바꾼 이미지 | 데이터가 늘고, 무엇이 중요하지 않은지를 배움 |

</div>

- 가장 좋은 처방은 <span class="hl">더 많은 데이터</span>입니다. 데이터가 적으면 큰 데이터로 훈련된 신경망에서 시작해 맞춰 씁니다 (전이 학습, 다음 주).

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성곱 신경망</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">일반화</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">순환 신경망</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">순차 데이터와 은닉 상태</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">장기 기억</span></p>
  </div>

</div>

---
layout: prism
heading: 순환 신경망
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.916em;">

<div style="display: grid; grid-template-columns: 1.3fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 문장이나 음성 같은 <span class="hl">순차 데이터</span>는 길이가 제각각이고 순서가 중요합니다. 입력 크기가 고정된 신경망에는 맞지 않습니다.

- <span class="hl">순환 신경망</span>(recurrent neural network, RNN)은 입력을 하나씩 읽으면서 <span class="hl">은닉 상태</span> $\mathbf{z}_t$를 갱신합니다. 은닉 상태는 지금까지 읽은 것의 요약입니다.

$$\mathbf{z}_t = g(\mathbf{W}_{z} \mathbf{z}_{t-1} + \mathbf{W}_{x} \mathbf{x}_t), \qquad \hat{\mathbf{y}}_t = g_y(\mathbf{W}_{y} \mathbf{z}_t)$$

- <span class="hl">모든 시점이 같은 가중치</span>를 씁니다. 합성곱이 위치에 대해 가중치를 공유하듯 RNN은 시간에 대해 공유합니다.

- 오른쪽: 시간에 따라 <span class="hl">펼치면</span> 층마다 가중치가 같은 깊은 순방향 신경망이 됩니다. 이 그래프에서 역전파를 합니다 (시간에 따른 역전파).

</div>
<div>

<svg viewBox="0 0 430 150" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="16" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="40" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z</text>
  <path d="M40 126 L40 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="40" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x</text>
  <path d="M40 56 L40 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="40" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y</text>
  <path d="M64 66 C92 50, 92 96, 66 82" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="94" y="77" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">w</text>
  <text x="128" y="78" text-anchor="middle" style="font-size: 16px; fill: currentColor;">=</text>
  <rect x="161" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="185" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z₁</text>
  <path d="M185 126 L185 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="185" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x₁</text>
  <path d="M185 56 L185 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="185" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y₁</text>
  <path d="M209 73 L244 73" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="227" y="67" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">w</text>
  <rect x="246" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="270" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z₂</text>
  <path d="M270 126 L270 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="270" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x₂</text>
  <path d="M270 56 L270 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="270" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y₂</text>
  <path d="M294 73 L329 73" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="312" y="67" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #5c60a8;">w</text>
  <rect x="331" y="56" width="48" height="34" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="355" y="77.5" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #374151;">z₃</text>
  <path d="M355 126 L355 92" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="355" y="141" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">x₃</text>
  <path d="M355 56 L355 26" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/><text x="355" y="18" text-anchor="middle" style="font-size: 14.5px; fill: currentColor;">y₃</text>
  <path d="M379 73 L412 73" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 1.5; fill: none;"/><text x="420" y="77" style="font-size: 15px; fill: currentColor;">…</text>
  <text x="270" y="118" text-anchor="middle" style="font-size: 10.5px; fill: currentColor;"></text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 장기 기억
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.955em;">

- RNN이 "지난주에 시험을 본 <span class="hl">학생들</span>은 ... <span class="hl">기뻐했다</span>"처럼 여러 단어 떨어진 것을 연결할 수 있을까요? 기울기는 모든 시점을 거슬러 가야 하고, 시점마다 거의 같은 인수 $w$가 곱해집니다.

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.88em;">

| 시점마다의 인수 $w$ | 0.5 | 1.0 | 1.5 |
|---|---|---|---|
| 20시점 뒤 $w^{20}$ | 0.00000095 | 1 | 3,325 |
| 일어나는 일 | 기울기 <span class="hl">소실</span>: 과거를 잊음 | 안정 | 기울기 <span class="hl">폭주</span>: 훈련이 무너짐 |

</div>

- <span class="hl">장단기 기억</span>(long short-term memory, LSTM)은 시점에서 시점으로 거의 그대로 복사되는($w \approx 1$) 기억 셀과, 학습되는 <span class="hl">게이트</span> 세 개를 더합니다.
  - 망각 게이트는 셀에서 무엇을 지울지, 입력 게이트는 무엇을 쓸지, 출력 게이트는 신경망의 나머지에 무엇을 보여 줄지 정합니다.

- LSTM은 2017년 무렵까지 언어와 음성의 표준이었습니다. 그래도 순서대로 한 시점씩 읽어야 해서 느리고, 아주 먼 연결은 어렵습니다.

- 다음 주: <span class="hl">주의</span>(attention)는 모든 단어가 다른 모든 단어를 직접 보게 합니다. 이것이 트랜스포머입니다.

</div>

---
layout: prism
heading: "실습: 합성곱, 풀링, 순환 유닛"
---

<div style="font-size: 0.859em;">

<PyRunner>

```python
image = [[0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0]]
kernels = {"vertical edge": [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]],
           "horizontal edge": [[-1, -1, -1], [0, 0, 0], [1, 1, 1]]}
def convolve(img, k):                                       # slide the kernel over the image
    n, m = len(img) - len(k) + 1, len(img[0]) - len(k[0]) + 1
    window = lambda r, c: sum(k[i][j] * img[r + i][c + j] for i in range(len(k)) for j in range(len(k[0])))
    return [[window(r, c) for c in range(m)] for r in range(n)]
relu = lambda fmap: [[max(0, v) for v in row] for row in fmap]
def max_pool(fmap):                                         # the largest value of every 2 x 2 block
    return [[max(fmap[r][c], fmap[r][c + 1], fmap[r + 1][c], fmap[r + 1][c + 1])
             for c in range(0, len(fmap[0]) - 1, 2)] for r in range(0, len(fmap) - 1, 2)]
for name, k in kernels.items():
    fmap = relu(convolve(image, k))
    print(f"{name}: feature map after ReLU")
    for row in fmap:
        print("   ", " ".join(f"{v:2d}" for v in row))
    print("    after 2 x 2 max pooling:", max_pool(fmap))
# how many weights? a 28 x 28 image and 100 hidden units, or 8 kernels of size 3 x 3
print("fully connected layer:", 28 * 28 * 100 + 100, "weights")
print("convolutional layer:  ", 3 * 3 * 8 + 8, "weights")
# a recurrent unit z_t = w * z_(t-1) + x_t remembers an input from the past
for w in (0.5, 1.0, 1.5):
    z, trace = 0.0, []
    for x in [1, 0, 0, 0, 0, 0]:
        z = w * z + x; trace.append(round(z, 3))
    print(f"w = {w}: states {trace}   gradient through 20 steps = w^20 = {w ** 20:.3g}")
```

</PyRunner>

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">합성곱 신경망</span>은 국소 연결과 가중치 공유를 씁니다. 커널이 입력 위를 미끄러지며 특징 맵을 만듭니다.

- 합성곱 층의 가중치 수는 이미지의 크기와 무관합니다. <span class="hl">풀링</span>은 특징 맵을 줄이고, 깊은 층일수록 더 넓은 영역과 더 추상적인 특징을 봅니다.

- 깊은 신경망은 무엇이든 맞출 수 있으므로 일반화에는 도움이 필요합니다. 맞는 구조, <span class="hl">가중치 감쇠</span>, <span class="hl">드롭아웃</span>, <span class="hl">조기 종료</span>, <span class="hl">데이터 증강</span>, 그리고 무엇보다 더 많은 데이터.

- <span class="hl">순환 신경망</span>은 순차 데이터를 한 시점씩 읽으며 은닉 상태를 유지합니다. 시간에 대해 가중치를 공유합니다.

- 긴 순차 데이터에서는 기울기가 사라지거나 폭주합니다. <span class="hl">LSTM</span> 유닛은 게이트로 조절되는 기억 셀을 유지합니다.

- 어느 경우든 생각은 같습니다. 데이터의 구조에 대해 아는 것은 구조에 넣고, 나머지는 학습합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">13주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">보상으로부터의 학습 · 수동적 강화학습 · 능동적 강화학습</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">보상으로부터의 학습</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">강화학습 문제</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모형이 있을 때와 없을 때</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">수동적 강화학습</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">능동적 강화학습</span></p>
  </div>

</div>

---
layout: prism
heading: 보상으로부터의 학습
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.955em;">

<div style="display: grid; grid-template-columns: 1.6fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 10주차에는 MDP를 가치 반복으로 풀었습니다. 그때는 전이 모형 $P(s' \mid s, a)$와 보상 함수를 <span class="hl">알고</span> 있었습니다.

- <span class="hl">강화학습</span>(reinforcement learning)에서는 에이전트가 둘 다 모릅니다. 행동해 보고, 다음 상태와 <span class="hl">보상</span>을 관찰할 뿐입니다.
  - 지도 학습과 달리 올바른 행동을 알려 주는 사람이 없습니다.
  - 보상은 늦게 올 수 있습니다. 체스에서는 맨 끝에 한 번 옵니다.

- 오른쪽: 10주차의 격자 로봇. 걸음마다 보상 −0.04, 의도한 방향으로 0.8, 양옆으로 0.1씩. 이제 로봇은 이 숫자를 모릅니다. <span class="hl">에피소드</span>(출발에서 종료까지의 시도)를 반복하며 배웁니다.

- 두 가지 접근
  - <span class="hl">모형 기반</span>(model-based): 경험에서 전이 모형과 보상을 추정하고, 그 모형으로 계획합니다 (가치 반복).
  - <span class="hl">모형 없는</span>(model-free): 모형을 건너뛰고 효용이나 행동의 가치를 직접 학습합니다. 오늘의 주제입니다.

</div>
<div>

<svg viewBox="0 0 290 215" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="26" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="26" y="70" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="26" y="8" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="88" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="88" y="70" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="88" y="8" width="62" height="62" style="fill: rgba(220,38,38,0.3); stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="150" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="150" y="70" width="62" height="62" style="fill: rgba(107,114,128,0.55); stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="150" y="8" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="212" y="132" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="212" y="70" width="62" height="62" style="fill: transparent; stroke: currentColor; stroke-opacity: 0.45;"/>
  <rect x="212" y="8" width="62" height="62" style="fill: rgba(75,160,143,0.45); stroke: currentColor; stroke-opacity: 0.45;"/>
  <text x="243.0" y="44.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: currentColor;">+1</text>
  <text x="119.0" y="44.0" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: currentColor;">−1</text>
  <path d="M70.6 163.0 L105.4 163.0" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M132.6 163.0 L167.4 163.0" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M194.6 163.0 L229.4 163.0" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M243.0 149.4 L243.0 114.6" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <path d="M243.0 87.4 L243.0 52.6" marker-end="url(#ar13)" style="stroke: #5c60a8; stroke-width: 2; fill: none;"/>
  <circle cx="57.0" cy="163.0" r="9" style="fill: #5c60a8;"/>
  <text x="57.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <text x="119.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="181.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
  <text x="243.0" y="209" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <text x="14" y="167.0" text-anchor="middle" style="font-size: 10px; fill: currentColor;">1</text>
  <text x="14" y="105.0" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <text x="14" y="43.0" text-anchor="middle" style="font-size: 10px; fill: currentColor;">3</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보상으로부터의 학습</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">수동적 강화학습</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">끝난 에피소드에서 배우기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">시간차 학습</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">능동적 강화학습</span></p>
  </div>

</div>

---
layout: prism
heading: 끝난 에피소드에서 배우기
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.89em;">

- <span class="hl">수동적</span> 강화학습: 정책 $\pi$가 정해져 있고, 에이전트는 각 상태의 효용 $U^\pi(s)$를 학습합니다. 10주차의 정책 평가를 모형 없이 하는 것입니다.

- 예: 복도 A → B → C를 지나 목표에 닿으면 보상 +10을 받고, 그 밖의 걸음의 보상은 0입니다. $\gamma = 0.9$이고 정책은 "언제나 오른쪽"입니다.

<svg viewBox="0 0 394 64" style="width: 50%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="10" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="41" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">A</text>
  <path d="M74 32 L102 32" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="88" y="24" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">0</text>
  <rect x="106" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="137" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">B</text>
  <path d="M170 32 L198 32" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="184" y="24" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">0</text>
  <rect x="202" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="233" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">C</text>
  <path d="M266 32 L294 32" marker-end="url(#ar13)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="280" y="24" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">+10</text>
  <rect x="298" y="14" width="62" height="36" rx="8" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="329" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">+10</text>
</svg>

- <span class="hl">직접 효용 추정</span>(direct utility estimation): 에피소드가 끝난 뒤, 방문한 상태마다 그 상태에서 끝까지 실제로 얻은 <span class="hl">수익</span>을 기록합니다. 여러 에피소드의 평균이 추정값입니다.
  - 에피소드 하나: C에서의 수익은 10, B에서는 $0.9 \times 10 = 9$, A에서는 $0.9^2 \times 10 = 8.1$.
  - 격자 로봇처럼 미끄러짐이 있으면 수익이 에피소드마다 달라서 많은 에피소드의 평균이 필요합니다.

- 약점 두 가지
  - 에피소드가 <span class="hl">끝날 때까지</span> 아무것도 배우지 못합니다.
  - 상태의 효용이 벨만 방정식 $U(s) = r + \gamma U(s')$으로 서로 묶여 있다는 사실을 쓰지 않습니다.

</div>

---
layout: prism
heading: 시간차 학습
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- <span class="hl">시간차 학습</span>(temporal-difference learning, TD)은 기다리지 않습니다. 보상 $r$을 받는 걸음 $s \to s'$ 하나마다 갱신합니다.

$$U(s) \leftarrow U(s) + \alpha \big( r + \gamma\, U(s') - U(s) \big)$$

- 괄호 안이 <span class="hl">TD 오차</span>입니다. 한 걸음 경험한 뒤의 추정 $r + \gamma U(s')$에서 지금의 추정 $U(s)$를 뺀 것입니다. 모형 $P$가 필요 없습니다.

- $\alpha = 0.5$, 모든 추정이 0에서 시작하는 복도에서 에피소드 A → B → C → 목표를 세 번:

<div style="margin: 0.3rem auto 0 auto; width: 72%; font-size: 0.88em;">

| | $U(A)$ | $U(B)$ | $U(C)$ |
|---|---|---|---|
| 에피소드 1 뒤 | 0 | 0 | 5 |
| 에피소드 2 뒤 | 0 | 2.25 | 7.5 |
| 에피소드 3 뒤 | 1.01 | 4.5 | 8.75 |
| 참값 | 8.1 | 9 | 10 |

</div>

- 에피소드 2: $U(B) \leftarrow 0 + 0.5\,(0 + 0.9 \times 5 - 0) = 2.25$. 추정이 다른 추정 위에 쌓이고(<span class="hl">부트스트래핑</span>), 보상에 대한 지식은 에피소드마다 한 상태씩 뒤로 옮겨 갑니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보상으로부터의 학습</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">수동적 강화학습</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">능동적 강화학습</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐험</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">Q-learning</span></p>
  </div>

</div>

---
layout: prism
heading: 탐험과 Q-learning
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.962em;">

- <span class="hl">능동적</span> 에이전트는 행동도 스스로 고릅니다. 그러려면 상태의 효용만으로는 부족합니다. $U$에서 행동을 고르려면 모형이 필요하기 때문입니다. 그래서 <span class="hl">행동</span>의 가치를 학습합니다.

- $Q(s, a)$는 $s$에서 $a$를 하고 그 뒤로 최적으로 행동할 때의 기대 수익입니다. 그러면 $U(s) = \max_a Q(s, a)$이고, 가장 좋은 행동은 그냥 $\arg\max_a Q(s, a)$입니다.

- <span class="hl">Q-learning</span>: 관찰한 걸음 $(s, a, r, s')$마다

$$Q(s, a) \leftarrow Q(s, a) + \alpha \big( r + \gamma \max_{a'} Q(s', a') - Q(s, a) \big)$$

- 행동 가치에 대한 TD 학습이며 <span class="hl">모형이 필요 없습니다</span>. 모든 상태–행동 쌍을 충분히 방문하고 $\alpha$를 적절히 줄이면 최적의 $Q$로 수렴합니다.

- <span class="hl">탐험이냐 활용이냐?</span> 지금 가장 좋아 보이는 행동만 하는(탐욕적) 에이전트는 실제로 가장 좋은 행동을 영영 해 보지 못할 수 있습니다. 탐험만 하는 에이전트는 배운 것을 쓰지 못합니다.
  - <span class="hl">$\varepsilon$-탐욕</span>($\varepsilon$-greedy): 확률 $\varepsilon$으로 무작위 행동을, 그 밖에는 탐욕적 행동을 합니다. $\varepsilon$은 흔히 시간이 갈수록 줄입니다.

</div>

---
layout: prism
heading: "연습: 손으로 하는 Q-learning"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.832em;">

- 칸 세 개짜리 복도입니다. S1에서 왼쪽으로 가면 구덩이(보상 −1, 종료), S3에서 오른쪽으로 가면 목표(보상 +1, 종료)입니다. 다른 걸음의 보상은 0이고 이동은 결정적입니다.

<svg viewBox="0 0 490 64" style="width: 64%; display: block; margin: 0 auto;">
<defs><marker id="ar13" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <rect x="10" y="14" width="62" height="36" rx="8" style="fill: #fef2f2; stroke: #dc2626; stroke-width: 1.5;"/><text x="41" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">−1</text>
  <path d="M74 32 L104 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="106" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="137" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">S1</text>
  <path d="M170 32 L200 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="202" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="233" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">S2</text>
  <path d="M266 32 L296 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="298" y="14" width="62" height="36" rx="8" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="329" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">S3</text>
  <path d="M362 32 L392 32" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="394" y="14" width="62" height="36" rx="8" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="425" y="37" text-anchor="middle" style="font-size: 12.5px; font-weight: 700; fill: #374151;">+1</text>
</svg>

- 모든 $Q$ 값은 0에서 시작합니다. $\alpha = 0.5$, $\gamma = 0.9$. 에이전트가 다음 여섯 걸음을 차례로 경험했습니다 (상태, 행동, 보상, 다음 상태).

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.88em;">

| 걸음 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 경험 | S2, 오른쪽, 0, S3 | S3, 오른쪽, +1, 종료 | S2, 오른쪽, 0, S3 | S3, 오른쪽, +1, 종료 | S2, 왼쪽, 0, S1 | S1, 왼쪽, −1, 종료 |

</div>

- (a) 걸음마다 Q-learning 갱신을 적용하세요. 종료 상태의 $\max Q$는 0입니다.

- (b) 여섯 걸음 뒤의 $Q$ 표에서 각 칸의 탐욕적 행동은 무엇인가요?

- &#40;c&#41; 걸음 1에서는 아무것도 바뀌지 않았는데 걸음 3에서는 바뀌었습니다. 왜 그런가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: 손으로 하는 Q-learning"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- (a) 갱신은 매번 $Q \leftarrow Q + 0.5\,(r + 0.9 \max Q(s', \cdot) - Q)$입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| 걸음 | 갱신 | 새 값 |
|---|---|---|
| 1 | $Q(S2, \text{right}) = 0 + 0.5\,(0 + 0.9 \times 0 - 0)$ | 0 |
| 2 | $Q(S3, \text{right}) = 0 + 0.5\,(1 + 0 - 0)$ | 0.5 |
| 3 | $Q(S2, \text{right}) = 0 + 0.5\,(0 + 0.9 \times 0.5 - 0)$ | 0.225 |
| 4 | $Q(S3, \text{right}) = 0.5 + 0.5\,(1 + 0 - 0.5)$ | 0.75 |
| 5 | $Q(S2, \text{left}) = 0 + 0.5\,(0 + 0.9 \times 0 - 0)$ | 0 |
| 6 | $Q(S1, \text{left}) = 0 + 0.5\,(-1 + 0 - 0)$ | −0.5 |

</div>

- (b) S3: 오른쪽 (0.75 대 0). S2: 오른쪽 (0.225 대 0). S1: 오른쪽 (0 대 −0.5). 에이전트는 목표로 걸어가는 법을 배웠고, S1에서는 피해야 할 것을 배웠습니다.

- &#40;c&#41; 걸음 1에서는 에이전트가 아직 보상을 본 적이 없어서 S3가 쓸모없어 보였고, 뒤로 전할 것이 없었습니다. 걸음 3에서는 $Q(S3, \text{right})$가 이미 0.5였습니다. 방문할 때마다 정보가 <span class="hl">한 걸음 뒤로</span> 전해집니다. 목표의 보상은 두 번째 지나갈 때 S2에 닿고, 세 번째에는 S1에 닿을 것입니다.

</div>

---
layout: prism
heading: "Playground: Q-learning"
---

<QLearnPlayground lang="ko" />

---
layout: prism
heading: 표를 넘어서
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.875em;">

- $Q$ 값의 표는 칸이 9개일 때는 통합니다. 백개먼의 상태는 약 $10^{20}$개, 바둑은 약 $10^{170}$개입니다. 대부분의 상태는 한 번도 방문하지 못합니다.

- <span class="hl">함수 근사</span>(function approximation): $Q(s, a)$를 신경망처럼 가중치를 가진 함수로 나타내고, TD 오차에 대한 경사 하강법으로 가중치를 학습합니다.
  - 신경망은 <span class="hl">일반화</span>합니다. 한 상태에서 배운 것이 비슷한 상태의 추정도 바꿉니다.
  - 깊은 신경망을 쓰면 <span class="hl">심층 강화학습</span>입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| 시스템 | 연도 | 학습한 것 |
|---|---|---|
| TD-Gammon | 1992 | 자기 자신과의 대국에서 TD 학습으로 최고 수준 인간 선수에 맞먹는 백개먼 |
| DQN | 2015 | Q-learning과 CNN으로 화면의 픽셀에서 수십 가지 아타리 비디오 게임 |
| AlphaGo, AlphaZero | 2016–2017 | 깊은 신경망, 자기 대국, 몬테카를로 트리 탐색(4주차)을 결합해 바둑, 체스, 쇼기 |

</div>

- 실제로 강화학습이 어려운 이유
  - 시도가 아주 많이 필요합니다. 시뮬레이터에서는 괜찮지만 실제 로봇이나 실제 환자로는 그럴 수 없습니다.
  - <span class="hl">보상이 우리가 정말 원하는 것을 말해야 합니다</span>. 에이전트는 주어진 보상을 최대화할 뿐, 그 뒤의 의도를 최대화하지 않습니다. 이 과목의 마지막 회차에서 다시 다룹니다.

</div>

---
layout: prism
heading: "실습: 격자에서의 Q-learning"
---

<div style="font-size: 0.839em;">

<PyRunner>

```python
import random
W, H, WALL, TERMINAL = 4, 3, {(3, 2)}, {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
start_states = [s for s in states if s not in TERMINAL]
def go(s, direction):
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def step(s, a, rnd):                                        # the environment: the agent cannot look inside
    u = rnd.random()
    return -0.04, go(s, a if u < 0.8 else SIDES[a][0] if u < 0.9 else SIDES[a][1])
def q_learning(episodes, alpha=0.1, epsilon=0.1, gamma=0.9, seed=1):
    rnd = random.Random(seed)
    Q = {(s, a): 0.0 for s in start_states for a in MOVE}
    for _ in range(episodes):
        s = rnd.choice(start_states)
        while s not in TERMINAL:                            # epsilon-greedy: sometimes a random action
            a = rnd.choice(list(MOVE)) if rnd.random() < epsilon else max(MOVE, key=lambda a: Q[(s, a)])
            r, s2 = step(s, a, rnd)
            future = TERMINAL[s2] if s2 in TERMINAL else max(Q[(s2, b)] for b in MOVE)
            Q[(s, a)] += alpha * (r + gamma * future - Q[(s, a)])              # the Q-learning update
            s = s2
    return Q
def cell(Q, s):
    if s not in start_states:
        return f"   {TERMINAL[s]:+.0f}       " if s in TERMINAL else "   wall     "
    best = max(MOVE, key=lambda a: Q[(s, a)])
    return f"{Q[(s, best)]:6.3f} {best:5s}"
def show(Q):
    for y in (3, 2, 1):
        print("   " + " | ".join(cell(Q, (x, y)) for x in range(1, W + 1)))
for episodes in (10, 100, 5000):
    print(f"after {episodes} episodes"); show(q_learning(episodes))
```

</PyRunner>

</div>

---
layout: prism
heading: 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.968em;">

- <span class="hl">강화학습</span>에서 에이전트는 전이 모형도 보상도 모릅니다. 자기 행동 뒤에 오는 보상에서 배웁니다.

- <span class="hl">시간차 학습</span>은 상태의 추정값을 보상에 다음 상태의 추정값을 더한 쪽으로 옮깁니다. 모형이 필요 없고 걸음마다 배웁니다.

- <span class="hl">Q-learning</span>은 행동의 가치를 학습합니다. 가장 좋은 행동은 $Q$ 값이 가장 큰 행동입니다.

- 에이전트는 <span class="hl">탐험</span>과 활용의 균형을 잡아야 합니다. 예를 들어 $\varepsilon$-탐욕 정책을 씁니다.

- 큰 문제에서는 표를 신경망 같은 함수로 바꿉니다: 심층 강화학습.

- <span class="hl">다음 주 (W14)</span>: 언어, 시각, 그리고 AI에 따르는 책임
  - A회차: 언어 모델, 단어 임베딩, 트랜스포머, 대규모 언어 모델
  - B회차: 컴퓨터 비전, AI의 윤리와 안전
  - 읽을거리: 교과서 23.1절, 24.1절, 24.4–24.5절, 25.1절, 25.4–25.5절, 27.3절

- 기말고사는 15주차이며 9주차부터 14주차까지를 다룹니다.

</div>

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
