---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 3 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-3/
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">3주차: 국소 탐색과 게임</p>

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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span class="text-gray-900 dark:text-gray-100">국소 탐색과 게임</span></p>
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
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">딥러닝과 강화학습</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">국소 탐색</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">국소 최댓값에서 벗어나기</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">개체군 기반 탐색</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">게임</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">게임에서의 최적 결정</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">불완전한 실시간 결정</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">국소 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">상태 공간 지형</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">언덕 오르기</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">국소 최댓값에서 벗어나기</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">개체군 기반 탐색</span></p>
  </div>

</div>

---
layout: prism
heading: 국소 탐색 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 지난주에는 해가 초기 상태에서 목표까지의 <span class="hl">경로</span>였습니다. 알고리즘은 경로를 메모리에 유지하면서 체계적으로 탐색했습니다.

- 많은 문제에서는 거기에 이르는 경로가 아니라 <span class="hl">최종 상태</span>만 중요합니다.
  - 체스판에 퀸 8개 놓기, 수업 시간표 짜기, 회로 배치 설계, 신경망 학습

- <span class="hl">국소 탐색</span>은 현재 상태 하나만 유지하고 이웃 상태로만 이동합니다. 지나온 곳을 기억하지 않습니다.

- 두 가지 장점
  - 메모리를 매우 적게, 보통 상수만큼만 사용합니다.
  - 체계적 탐색으로는 다룰 수 없을 만큼 크거나 무한한 상태 공간에서도 쓸 만한 해를 찾는 경우가 많습니다.

- 국소 탐색은 <span class="hl">최적화 문제</span>도 풉니다. <span class="hl">목적 함수</span>의 값이 가장 좋은 상태를 찾는 문제입니다.

- 그 대가로 국소 탐색은 체계적이지 않습니다. 해가 있는 상태 공간의 영역을 끝내 방문하지 못할 수도 있습니다.

---
layout: prism
heading: 국소 탐색 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">상태 공간 지형</span>: 각 상태에는 목적 함수의 값이라는 "높이"가 있습니다. 목표는 가장 높은 봉우리인 <span class="hl">전역 최댓값</span>을 찾는 것입니다.

<svg viewBox="0 0 560 220" style="width: 52%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M30.0 176.1 L32.5 176.1 L35.0 176.0 L37.5 175.9 L40.0 175.8 L42.5 175.7 L45.0 175.5 L47.5 175.3 L50.0 174.9 L52.5 174.5 L55.0 174.0 L57.5 173.4 L60.0 172.5 L62.5 171.6 L65.0 170.4 L67.5 168.9 L70.0 167.2 L72.5 165.3 L75.0 163.0 L77.5 160.4 L80.0 157.5 L82.5 154.3 L85.0 150.8 L87.5 147.1 L90.0 143.1 L92.5 139.0 L95.0 134.8 L97.5 130.6 L100.0 126.4 L102.5 122.5 L105.0 118.8 L107.5 115.5 L110.0 112.6 L112.5 110.3 L115.0 108.6 L117.5 107.6 L120.0 107.2 L122.5 107.5 L125.0 108.6 L127.5 110.3 L130.0 112.6 L132.5 115.5 L135.0 118.8 L137.5 122.4 L140.0 126.4 L142.5 130.5 L145.0 134.7 L147.5 138.9 L150.0 143.0 L152.5 146.9 L155.0 150.5 L157.5 153.9 L160.0 157.0 L162.5 159.7 L165.0 162.1 L167.5 164.1 L170.0 165.7 L172.5 166.9 L175.0 167.7 L177.5 168.2 L180.0 168.3 L182.5 168.0 L185.0 167.3 L187.5 166.3 L190.0 164.8 L192.5 162.8 L195.0 160.5 L197.5 157.6 L200.0 154.3 L202.5 150.5 L205.0 146.1 L207.5 141.3 L210.0 135.9 L212.5 130.0 L215.0 123.7 L217.5 117.0 L220.0 109.9 L222.5 102.5 L225.0 94.9 L227.5 87.3 L230.0 79.7 L232.5 72.3 L235.0 65.1 L237.5 58.4 L240.0 52.3 L242.5 46.9 L245.0 42.2 L247.5 38.5 L250.0 35.8 L252.5 34.2 L255.0 33.6 L257.5 34.2 L260.0 35.8 L262.5 38.5 L265.0 42.2 L267.5 46.9 L270.0 52.3 L272.5 58.4 L275.0 65.1 L277.5 72.3 L280.0 79.7 L282.5 87.3 L285.0 94.9 L287.5 102.4 L290.0 109.8 L292.5 116.8 L295.0 123.5 L297.5 129.8 L300.0 135.6 L302.5 140.8 L305.0 145.6 L307.5 149.7 L310.0 153.3 L312.5 156.3 L315.0 158.7 L317.5 160.4 L320.0 161.5 L322.5 161.9 L325.0 161.6 L327.5 160.5 L330.0 158.6 L332.5 156.0 L335.0 152.7 L337.5 148.9 L340.0 144.7 L342.5 140.5 L345.0 136.3 L347.5 132.6 L350.0 129.2 L352.5 126.4 L355.0 124.1 L357.5 122.2 L360.0 120.8 L362.5 119.7 L365.0 118.9 L367.5 118.2 L370.0 117.8 L372.5 117.4 L375.0 117.2 L377.5 117.0 L380.0 116.9 L382.5 116.8 L385.0 116.8 L387.5 116.8 L390.0 116.9 L392.5 117.0 L395.0 117.2 L397.5 117.5 L400.0 117.8 L402.5 118.3 L405.0 118.9 L407.5 119.8 L410.0 120.9 L412.5 122.4 L415.0 124.4 L417.5 126.8 L420.0 129.7 L422.5 133.2 L425.0 137.2 L427.5 141.7 L430.0 146.3 L432.5 150.9 L435.0 155.3 L437.5 159.3 L440.0 162.8 L442.5 165.7 L445.0 168.0 L447.5 169.8 L450.0 171.1 L452.5 171.9 L455.0 172.2 L457.5 172.0 L460.0 171.4 L462.5 170.3 L465.0 168.7 L467.5 166.6 L470.0 164.0 L472.5 160.9 L475.0 157.6 L477.5 154.3 L480.0 151.0 L482.5 148.1 L485.0 145.9 L487.5 144.5 L490.0 144.0 L492.5 144.5 L495.0 145.9 L497.5 148.2 L500.0 151.1 L502.5 154.4 L505.0 157.8 L507.5 161.2 L510.0 164.4 L512.5 167.1 L515.0 169.4 L517.5 171.3 L520.0 172.8 L522.5 173.9 L525.0 174.7 L527.5 175.2 L530.0 175.6 L530 190 L30 190 Z" style="fill: rgba(92,96,168,0.12); stroke: none;"/>
  <path d="M30.0 176.1 L32.5 176.1 L35.0 176.0 L37.5 175.9 L40.0 175.8 L42.5 175.7 L45.0 175.5 L47.5 175.3 L50.0 174.9 L52.5 174.5 L55.0 174.0 L57.5 173.4 L60.0 172.5 L62.5 171.6 L65.0 170.4 L67.5 168.9 L70.0 167.2 L72.5 165.3 L75.0 163.0 L77.5 160.4 L80.0 157.5 L82.5 154.3 L85.0 150.8 L87.5 147.1 L90.0 143.1 L92.5 139.0 L95.0 134.8 L97.5 130.6 L100.0 126.4 L102.5 122.5 L105.0 118.8 L107.5 115.5 L110.0 112.6 L112.5 110.3 L115.0 108.6 L117.5 107.6 L120.0 107.2 L122.5 107.5 L125.0 108.6 L127.5 110.3 L130.0 112.6 L132.5 115.5 L135.0 118.8 L137.5 122.4 L140.0 126.4 L142.5 130.5 L145.0 134.7 L147.5 138.9 L150.0 143.0 L152.5 146.9 L155.0 150.5 L157.5 153.9 L160.0 157.0 L162.5 159.7 L165.0 162.1 L167.5 164.1 L170.0 165.7 L172.5 166.9 L175.0 167.7 L177.5 168.2 L180.0 168.3 L182.5 168.0 L185.0 167.3 L187.5 166.3 L190.0 164.8 L192.5 162.8 L195.0 160.5 L197.5 157.6 L200.0 154.3 L202.5 150.5 L205.0 146.1 L207.5 141.3 L210.0 135.9 L212.5 130.0 L215.0 123.7 L217.5 117.0 L220.0 109.9 L222.5 102.5 L225.0 94.9 L227.5 87.3 L230.0 79.7 L232.5 72.3 L235.0 65.1 L237.5 58.4 L240.0 52.3 L242.5 46.9 L245.0 42.2 L247.5 38.5 L250.0 35.8 L252.5 34.2 L255.0 33.6 L257.5 34.2 L260.0 35.8 L262.5 38.5 L265.0 42.2 L267.5 46.9 L270.0 52.3 L272.5 58.4 L275.0 65.1 L277.5 72.3 L280.0 79.7 L282.5 87.3 L285.0 94.9 L287.5 102.4 L290.0 109.8 L292.5 116.8 L295.0 123.5 L297.5 129.8 L300.0 135.6 L302.5 140.8 L305.0 145.6 L307.5 149.7 L310.0 153.3 L312.5 156.3 L315.0 158.7 L317.5 160.4 L320.0 161.5 L322.5 161.9 L325.0 161.6 L327.5 160.5 L330.0 158.6 L332.5 156.0 L335.0 152.7 L337.5 148.9 L340.0 144.7 L342.5 140.5 L345.0 136.3 L347.5 132.6 L350.0 129.2 L352.5 126.4 L355.0 124.1 L357.5 122.2 L360.0 120.8 L362.5 119.7 L365.0 118.9 L367.5 118.2 L370.0 117.8 L372.5 117.4 L375.0 117.2 L377.5 117.0 L380.0 116.9 L382.5 116.8 L385.0 116.8 L387.5 116.8 L390.0 116.9 L392.5 117.0 L395.0 117.2 L397.5 117.5 L400.0 117.8 L402.5 118.3 L405.0 118.9 L407.5 119.8 L410.0 120.9 L412.5 122.4 L415.0 124.4 L417.5 126.8 L420.0 129.7 L422.5 133.2 L425.0 137.2 L427.5 141.7 L430.0 146.3 L432.5 150.9 L435.0 155.3 L437.5 159.3 L440.0 162.8 L442.5 165.7 L445.0 168.0 L447.5 169.8 L450.0 171.1 L452.5 171.9 L455.0 172.2 L457.5 172.0 L460.0 171.4 L462.5 170.3 L465.0 168.7 L467.5 166.6 L470.0 164.0 L472.5 160.9 L475.0 157.6 L477.5 154.3 L480.0 151.0 L482.5 148.1 L485.0 145.9 L487.5 144.5 L490.0 144.0 L492.5 144.5 L495.0 145.9 L497.5 148.2 L500.0 151.1 L502.5 154.4 L505.0 157.8 L507.5 161.2 L510.0 164.4 L512.5 167.1 L515.0 169.4 L517.5 171.3 L520.0 172.8 L522.5 173.9 L525.0 174.7 L527.5 175.2 L530.0 175.6" style="fill: none; stroke: #5c60a8; stroke-width: 2.5;"/>
  <path d="M30 12 V190 H536" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5;"/>
  <text x="14" y="100" text-anchor="middle" transform="rotate(-90 14 100)" style="font-size: 13px; fill: currentColor;">목적 함수</text>
  <text x="283" y="212" text-anchor="middle" style="font-size: 13px; fill: currentColor;">상태 공간</text>
  <text x="255" y="22" text-anchor="middle" style="font-size: 13px; fill: #4ba08f;">전역 최댓값</text>
  <text x="120" y="95" text-anchor="middle" style="font-size: 13px; fill: currentColor;">국소 최댓값</text>
  <text x="385" y="105" text-anchor="middle" style="font-size: 13px; fill: currentColor;">고원</text>
  <text x="490" y="132" text-anchor="middle" style="font-size: 13px; fill: currentColor;">국소 최댓값</text>
  <circle cx="185" cy="167" r="6" style="fill: #c2410c;"/>
  <text x="195" y="183" style="font-size: 13px; fill: #c2410c;">현재 상태</text>
</svg>

- <span class="hl">국소 최댓값</span>: 이웃보다는 높지만 전역 최댓값보다는 낮은 봉우리
- <span class="hl">고원</span>(plateau): 목적 함수 값이 평평한 영역. 어느 방향이 좋은지 알 수 없습니다.

---
layout: prism
heading: "예제: 8-퀸 문제"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">8-퀸 문제</span>: 서로 공격하지 않도록 퀸 8개를 체스판에 놓습니다.

- <span class="hl">완전 상태 정식화</span>
  - 상태: 열마다 퀸이 하나씩 있는 배치. $8^8 \approx 1.7 \times 10^7$개
  - 이웃: 퀸 하나를 같은 열의 다른 칸으로 옮긴 상태. $8 \times 7 = 56$개
  - 비용 $h$: 서로 공격하는 퀸의 쌍의 수. 해에서는 $h = 0$

- 오른쪽 상태에서는 $h = 6$입니다. 가장 좋은 이웃은 $h = 3$입니다.

- 경로는 중요하지 않습니다. $h = 0$인 배치만 찾으면 됩니다.

</div>
<div>

<div style="display: flex; justify-content: center; margin-top: 0.3rem;">
<svg viewBox="0 0 186 206" style="width: 11rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="93" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="93" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="115" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="115" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="137" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="137" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="93" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="115" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="137" y="159" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="159" y="159" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="170.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="173.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="126.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="129.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="104.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="107.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="104.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="104.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="126.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="126.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="148.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="148.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="170.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="170.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="93.0" y="198" text-anchor="middle" style="font-size: 11px; fill: currentColor;">h = 6</text>
</svg>
</div>

</div>
</div>

---
layout: prism
heading: 언덕 오르기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">언덕 오르기</span>(hill climbing): 값이 가장 큰 이웃으로 이동하기를 반복하고, 더 좋은 이웃이 없으면 멈춥니다.

```python
def hill_climbing(problem):
    current = problem.initial
    while True:
        neighbor = max(problem.neighbors(current), key=problem.value)   # the best neighbor
        if problem.value(neighbor) <= problem.value(current):
            return current                                               # no neighbor is better
        current = neighbor
```

- 현재 상태의 바로 다음 이웃만 봅니다. 그래서 <span class="hl">탐욕적 국소 탐색</span>이라고도 합니다.

- 8-퀸 문제에서 무작위 상태로부터 시작하면 (무작위 시작 1,000회 측정값)
  - 약 14%만 해에 도달하고, 나머지 86%는 $h > 0$인 상태에서 갇힙니다.
  - 성공할 때는 평균 4단계, 갇힐 때는 평균 3단계가 걸립니다. 상태가 1,700만 개인 것에 비하면 매우 빠릅니다.

---
layout: prism
heading: 언덕 오르기 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 언덕 오르기는 세 가지 상황에서 갇힙니다.

- <span class="hl">국소 최댓값</span>
  - 모든 이웃이 더 나쁘지만 전역 최댓값은 아닌 상태입니다. 알고리즘은 거기서 멈춥니다.

- <span class="hl">고원</span>
  - 모든 이웃의 값이 같습니다. 알고리즘이 따라갈 방향이 없습니다.
  - 고원은 평평한 국소 최댓값일 수도 있고, 아직 나아갈 수 있는 <span class="hl">어깨</span>(shoulder)일 수도 있습니다.

- <span class="hl">능선</span>(ridge)
  - 한 번의 이동으로는 서로 이어지지 않는 국소 최댓값들의 열입니다. 능선 전체는 올라가지만 한 번의 이동은 모두 내리막입니다.

- 세 경우 모두 알고리즘이 더 이상 나아가지 못하는 지점에 도달합니다. 이 회차의 나머지는 계속 나아가는 방법에 관한 것입니다.

---
layout: prism
heading: "연습: 손으로 하는 언덕 오르기"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 2.4fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 4-퀸 문제를 언덕 오르기로 풉니다. 상태는 각 열에 있는 퀸의 행 번호를 왼쪽 열부터 적은 것이고, 행은 아래에서부터 1, 2, 3, 4입니다.

- 시작 상태는 오른쪽의 $(1, 2, 3, 4)$입니다.

- (a) 시작 상태의 $h$ (서로 공격하는 쌍의 수)를 구하세요.

- (b) $h$가 가장 작은 이웃으로 이동하기를 반복하세요. 동점이면 가장 왼쪽 열의 퀸을, 그 안에서는 가장 낮은 행으로 옮깁니다.

- &#40;c&#41; 알고리즘은 어디서 멈추나요? 그 상태는 해인가요?

</div>
<div>

<div style="display: flex; justify-content: center;">
<svg viewBox="0 0 98 118" style="width: 8rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(1, 2, 3, 4)</text>
</svg>
</div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 언덕 오르기"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: flex; justify-content: center; gap: 0.6rem; margin-top: 0.4rem;">
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(1, 2, 3, 4)  h = 6</text>
</svg>
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 2, 3, 4)  h = 4</text>
</svg>
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 1, 3, 4)  h = 2</text>
</svg>
<svg viewBox="0 0 98 118" style="width: 7.4rem;">
  <rect x="5" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="5" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="5" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="27" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="27" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="49" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="49" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="5" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="27" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="49" y="71" width="22" height="22" style="fill: #e5e7eb; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <rect x="71" y="71" width="22" height="22" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.6;"/>
  <circle cx="16.0" cy="60.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="16.0" y="63.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="38.0" cy="16.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="38.0" y="19.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="60.0" cy="82.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="60.0" y="85.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <circle cx="82.0" cy="38.0" r="7.5" style="fill: #5c60a8;"/>
  <text x="82.0" y="41.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">Q</text>
  <text x="49.0" y="110" text-anchor="middle" style="font-size: 11px; fill: currentColor;">(2, 4, 1, 3)  h = 0</text>
</svg>
</div>

- (a) 네 퀸이 모두 한 대각선 위에 있으므로 여섯 쌍이 모두 서로 공격합니다. $h = 6$.

- (b) 1열의 퀸을 2행으로 옮기면 $(2, 2, 3, 4)$, $h = 4$. 이어서 2열의 퀸을 1행으로 옮기면 $(2, 1, 3, 4)$, $h = 2$.

- &#40;c&#41; $(2, 1, 3, 4)$의 이웃 12개는 모두 $h \ge 2$입니다. 알고리즘은 여기서 멈추고, 이 상태는 해가 아닙니다. <span class="hl">국소 최솟값</span>입니다.

- 해 가운데 하나는 맨 오른쪽의 $(2, 4, 1, 3)$입니다. 거기에 도달하려면 다른 상태에서 다시 시작하거나, 더 나쁘거나 같은 값의 이동을 허용해야 합니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">국소 탐색</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">국소 최댓값에서 벗어나기</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">무작위 재시작과 횡이동</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">모의 담금질</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">개체군 기반 탐색</span></p>
  </div>

</div>

---
layout: prism
heading: 언덕 오르기의 변형
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">횡이동</span>(sideways move): 고원이 어깨이기를 기대하고 값이 같은 이웃으로의 이동을 허용합니다.
  - 연속 횡이동 횟수에 제한을 두어야 합니다. 그렇지 않으면 평평한 국소 최댓값에서 영원히 헤맬 수 있습니다.
  - 8-퀸에서 제한을 100으로 두면 성공률이 14%에서 약 94%로 올라갑니다. 대신 성공 한 번에 약 20단계가 걸립니다.

- <span class="hl">확률적 언덕 오르기</span>: 오르막 이동 중에서 무작위로 고릅니다. 수렴은 느리지만 더 좋은 해를 찾기도 합니다.

- <span class="hl">첫 선택 언덕 오르기</span>: 현재 상태보다 좋은 이웃이 나올 때까지 이웃을 무작위로 생성합니다. 이웃이 수천 개인 상태에 유용합니다.

- <span class="hl">무작위 재시작 언덕 오르기</span>: 성공하지 못하면 무작위 상태에서 다시 시작합니다.
  - 한 번의 실행이 확률 $p$로 성공하면 실행 횟수의 기댓값은 $1/p$입니다.
  - 횡이동 없는 8-퀸: $p \approx 0.14$이므로 약 7번 실행하고 합쳐서 대략 23단계가 걸립니다.
  - 언젠가는 좋은 곳에서 시작하게 되므로 1에 가까워지는 확률로 완결적입니다.

---
layout: prism
heading: 모의 담금질 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.899em;">

- 언덕 오르기는 내리막으로 가지 않아서 갇힙니다. 무작위 걷기는 갇히지 않지만 너무 느립니다. <span class="hl">모의 담금질</span>(simulated annealing)은 둘을 결합합니다.

- 아이디어는 금속 공학에서 왔습니다. <span class="hl">담금질</span>(annealing)은 금속을 가열한 뒤 천천히 식혀서 원자들이 에너지가 낮은 결정 상태에 자리 잡게 하는 공정입니다.

- 매 단계에서
  - (가장 좋은 이웃이 아니라) <span class="hl">무작위</span> 이웃을 하나 고르고,
  - $\Delta E = \text{value(next)} - \text{value(current)}$를 계산하고,
  - $\Delta E > 0$이면 항상 이동을 받아들이고,
  - 그렇지 않으면 확률 $e^{\Delta E / T}$로 받아들인 다음,
  - 냉각 일정에 따라 <span class="hl">온도</span> $T$를 낮춥니다.

- $\Delta E = -1$인 나쁜 이동을 받아들일 확률은 $T$가 낮아질수록 작아집니다.

<div style="margin: 0.4rem auto 0 auto; width: 60%; font-size: 0.85em;">

| 온도 $T$ | 10 | 1 | 0.1 |
|---|---|---|---|
| $e^{-1/T}$ | 0.90 | 0.37 | 0.00005 |

</div>

</div>

---
layout: prism
heading: 모의 담금질 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 이 수락 규칙은 통계물리학의 <span class="hl">메트로폴리스 알고리즘</span>입니다.

- 온도 $T$를 고정하면, 탐색은 각 상태 $s$를 <span class="hl">볼츠만 분포</span>로 주어지는 확률로 방문합니다.

$$p(s) \propto e^{E(s)/T}$$

<div class="sub-item">

여기서 $E$는 최대화하려는 값입니다. 물리학에서는 에너지를 최소화하므로 분포가 $e^{-E/k_B T}$입니다.

</div>

- 온도는 탐색이 좋은 상태를 얼마나 강하게 선호하는지를 조절합니다.
  - 높은 $T$: 모든 상태의 확률이 거의 같습니다. 탐색은 지형 전체를 돌아다니는 무작위 걷기입니다.
  - 낮은 $T$: 확률이 가장 높은 상태들에 집중됩니다. 탐색은 언덕 오르기처럼 동작합니다.

- 값이 $\Delta$만큼 차이 나는 두 상태의 확률 비는 $e^{\Delta/T}$입니다.

---
layout: prism
heading: 모의 담금질 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">냉각 일정</span>(cooling schedule)은 $T$를 어떻게 낮출지를 정합니다. 매 단계 $T$에 1보다 조금 작은 상수를 곱하는 방법을 많이 씁니다.

- $T$를 천천히 낮추면 탐색이 먼저 지형의 올바른 영역을, 그다음에 그 안의 올바른 봉우리를 고르게 됩니다.

- 냉각 일정이 $T$를 충분히 천천히 낮추면 탐색은 1에 가까워지는 확률로 전역 최댓값에서 끝납니다.

- 너무 빨리 식히면 탐색이 국소 최댓값에 얼어붙습니다. 물리학에서는 이를 <span class="hl">급랭</span>(quenching)이라고 합니다. 너무 빨리 식힌 금속에는 결함이 남습니다.

- 냉각 일정은 해의 품질과 실행 시간 사이의 절충입니다. 다음 슬라이드의 playground에서 직접 해 보세요.

- 모의 담금질은 VLSI 배치, 공장 일정 계획 등 대규모 최적화 문제에 널리 쓰입니다.

---
layout: prism
heading: "Playground: 언덕 오르기와 모의 담금질"
---

<AnnealPlayground lang="ko" />

---
layout: prism
heading: "실습: 8-퀸 문제에서의 언덕 오르기"
---

<PyRunner>

```python
import random
def conflicts(s):                       # attacking pairs; s[c] = row of the queen in column c
    n = len(s)
    return sum(1 for a in range(n) for b in range(a + 1, n) if s[a] == s[b] or abs(s[a] - s[b]) == b - a)
def best_neighbors(s):
    best, moves = None, []
    for c in range(len(s)):
        for r in range(len(s)):
            if r != s[c]:
                t = s[:c] + [r] + s[c + 1:]; h = conflicts(t)
                if best is None or h < best: best, moves = h, [t]
                elif h == best: moves.append(t)
    return best, moves
def hill_climb(s, rnd, sideways=0):
    steps = 0; budget = sideways
    while True:
        h = conflicts(s)
        if h == 0: return True, steps
        best, moves = best_neighbors(s)
        if best > h or (best == h and budget == 0): return False, steps
        budget = budget - 1 if best == h else sideways
        s = rnd.choice(moves); steps += 1
rnd = random.Random(0); N = 200
for sideways in [0, 100]:
    res = [hill_climb([rnd.randrange(8) for _ in range(8)], rnd, sideways) for _ in range(N)]
    ok = [st for good, st in res if good]
    print(f"sideways moves {sideways:3d}:  solved {len(ok) / N:4.0%},  steps when solved {sum(ok) / len(ok):4.1f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">국소 탐색</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">국소 최댓값에서 벗어나기</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">개체군 기반 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">국소 빔 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">유전 알고리즘</span></p>
  </div>

</div>

---
layout: prism
heading: 국소 빔 탐색
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.97em;">

- 상태를 하나만 기억하는 것은 메모리 제한에 대한 극단적인 대응입니다. <span class="hl">국소 빔 탐색</span>은 $k$개의 상태를 유지합니다.

- 알고리즘
  - 무작위로 생성한 $k$개의 상태로 시작합니다.
  - 매 단계에서 $k$개 상태의 모든 후속 상태를 생성합니다.
  - 그중 목표가 있으면 멈춥니다. 없으면 가장 좋은 후속 상태 $k$개만 남기고 반복합니다.

- 이것은 무작위 재시작 $k$개를 병렬로 실행하는 것과 다릅니다.
  - 병렬 재시작에서는 각 탐색이 독립적으로 진행됩니다.
  - 빔 탐색에서는 $k$개의 상태가 경쟁합니다. 좋은 상태의 후속 상태가 나쁜 상태의 후속 상태를 대체하므로, 노력이 유망한 영역으로 옮겨 갑니다.

- 약점은 다양성의 부족입니다. $k$개의 상태가 금방 좁은 영역에 모이면, 탐색은 비싼 언덕 오르기가 됩니다.

- <span class="hl">확률적 빔 탐색</span>은 값에 비례하는 확률로 후속 상태 $k$개를 무작위로 고릅니다. 이것은 자연 선택과 닮았고, 다음 아이디어로 이어집니다.

</div>

---
layout: prism
heading: 유전 알고리즘 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">유전 알고리즘</span>은 후속 상태를 부모 상태 하나가 아니라 <span class="hl">둘</span>로부터 만드는 확률적 빔 탐색입니다.

- 구성 요소
  - $k$개의 상태로 이루어진 <span class="hl">개체군</span>. 각 상태를 개체라고 하고, 유한한 알파벳 위의 문자열로 표현합니다.
  - 더 좋은 상태에 더 높은 값을 주는 <span class="hl">적합도 함수</span>
  - <span class="hl">선택</span>: 적합도가 높을수록 큰 확률로 부모를 고릅니다.
  - <span class="hl">교차</span>: 두 부모를 무작위 지점에서 잘라 한쪽의 왼쪽 부분과 다른 쪽의 오른쪽 부분을 이어 붙입니다.
  - <span class="hl">돌연변이</span>: 자식의 각 위치를 작은 확률로 바꿉니다.

- 유전 알고리즘으로 본 8-퀸
  - 개체: 각 열에 있는 퀸의 행 번호를 적은 8자리 문자열. 예: 16257483
  - 적합도: 서로 공격하지 <span class="hl">않는</span> 퀸의 쌍의 수. 해에서는 $\binom{8}{2} = 28$입니다.

<div style="margin: 0.5rem auto 0 auto; width: 72%; font-size: 0.85em;">

| | 부모 1 | 부모 2 | 3번째 자리에서 교차한 자식 | 돌연변이 후 |
|---|---|---|---|---|
| 문자열 | 162&#124;57483 | 742&#124;86135 | 162&#124;86135 | 162861**7**5 |

</div>

---
layout: prism
heading: 유전 알고리즘 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 한 세대
  - 모든 개체의 적합도를 계산합니다.
  - $k$번 반복합니다: 부모 둘을 선택하고, 교차하고, 자식에 돌연변이를 적용합니다.
  - 자식들이 다음 개체군이 됩니다. <span class="hl">엘리트주의</span>(elitism)는 가장 좋은 개체를 그대로 복사하므로 최고 적합도가 감소하지 않습니다.

- 교차는 언제 도움이 될까요?
  - 초기에는 개체군이 다양해서 교차가 상태 공간에서 큰 걸음을 만듭니다. 나중에는 개체들이 비슷해져서 걸음이 작아집니다. 모의 담금질에서 온도를 낮추는 것과 비슷합니다.
  - 좋은 해가 조합할 수 있는 좋은 <span class="hl">블록</span>으로 이루어져 있을 때 교차가 유용합니다. 예: 처음 세 퀸의 올바른 배치
  - 문자열의 위치들에 의미 있는 구조가 없다면 교차는 돌연변이만 쓰는 것보다 나을 것이 없습니다.

- 설계 선택이 중요합니다: 표현 방법, 개체군 크기, 돌연변이율, 선택이 적합한 개체를 얼마나 강하게 선호하는지.
  - 선호가 너무 강하면 개체군이 너무 일찍 국소 최댓값으로 수렴합니다.

---
layout: prism
heading: "실습: 8-퀸을 푸는 유전 알고리즘"
---

<PyRunner>

```python
import random
rnd = random.Random(1)
def fitness(s):                         # non-attacking pairs of queens: 28 means a solution
    return 28 - sum(1 for a in range(8) for b in range(a + 1, 8) if s[a] == s[b] or abs(s[a] - s[b]) == b - a)
def child(pop, weights, mutation_rate=0.3):
    x, y = rnd.choices(pop, weights=weights, k=2)             # selection: fitter parents are chosen more often
    c = rnd.randrange(1, 8); s = x[:c] + y[c:]                # crossover at a random point
    if rnd.random() < mutation_rate: s[rnd.randrange(8)] = rnd.randrange(8)   # mutation
    return s
pop = [[rnd.randrange(8) for _ in range(8)] for _ in range(100)]
for gen in range(1, 1001):
    fit = [fitness(s) for s in pop]; best = pop[fit.index(max(fit))]
    if gen % 4 == 1 or max(fit) == 28:
        print(f"generation {gen:3d}: best fitness {max(fit)}, average {sum(fit) / len(fit):.1f}")
    if max(fit) == 28: break
    weights = [f ** 3 for f in fit]
    pop = [best] + [child(pop, weights) for _ in range(len(pop) - 1)]        # keep the best state (elitism)
print("solution:", [r + 1 for r in best])
```

</PyRunner>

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

- <span class="hl">국소 탐색</span>은 현재 상태만 유지하고 이웃으로 이동합니다. 메모리를 적게 쓰고 매우 큰 상태 공간에서도 동작하지만 체계적이지 않습니다.

- <span class="hl">언덕 오르기</span>는 가장 좋은 이웃으로 이동하고, 국소 최댓값·고원·능선에서 멈춥니다. 횡이동과 무작위 재시작으로 성공률이 크게 높아집니다.

- <span class="hl">모의 담금질</span>은 더 나쁜 이동을 확률 $e^{\Delta E/T}$로 받아들이고 시간이 지남에 따라 온도 $T$를 낮춥니다. 천천히 식히면 높은 확률로 전역 최댓값을 찾습니다.

- <span class="hl">국소 빔 탐색</span>은 서로 경쟁하는 $k$개의 상태를 유지합니다.

- <span class="hl">유전 알고리즘</span>은 개체군을 유지하고 선택, 교차, 돌연변이로 새 상태를 만듭니다.

- 이 방법들은 모두 <span class="hl">탐험</span>(새로운 영역 시도)과 <span class="hl">활용</span>(현재 상태 개선) 사이의 절충을 다룹니다. 온도, 재시작 횟수, 돌연변이율은 같은 절충을 조절하는 서로 다른 손잡이입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">3주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">게임 · 게임에서의 최적 결정 · 불완전한 실시간 결정</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">게임</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">2인 제로섬 게임</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">게임 트리</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">게임에서의 최적 결정</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불완전한 실시간 결정</span></p>
  </div>

</div>

---
layout: prism
heading: 게임 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.935em;">

- 지금까지는 에이전트가 환경 안에 혼자 있었습니다. <span class="hl">경쟁적 다중 에이전트 환경</span>에서는 다른 에이전트가 우리에 맞서 계획을 세우고, 그 목표는 우리의 목표와 충돌합니다.

- 이런 환경에서의 탐색을 <span class="hl">적대적 탐색</span>(adversarial search)이라고 합니다.

- 가장 단순하고 흔한 종류의 게임을 다룹니다.
  - 번갈아 두는 <span class="hl">두 명의 경기자</span>
  - <span class="hl">결정론적</span>: 주사위가 없습니다
  - <span class="hl">완전 정보</span>: 두 경기자 모두 상태 전체를 봅니다 (완전 관측 가능)
  - <span class="hl">제로섬</span>: 한 경기자에게 좋은 만큼 다른 경기자에게 나쁩니다. "모두 이기는" 결과는 없습니다.
  - 예: 체스, 바둑, 체커, 틱택토

- 두 경기자를 <span class="hl">MAX</span>와 <span class="hl">MIN</span>이라고 부릅니다. MAX가 먼저 두고 최종 점수를 최대화하려 합니다. MIN은 최소화하려 합니다.

- 게임이 인공지능에 흥미로운 이유는 무엇일까요?
  - 어렵습니다. 체스는 분기 계수가 약 35이고 한 판에 두 경기자의 수를 합쳐 약 80수가 두어지므로, 트리의 노드는 약 $35^{80} \approx 10^{123}$개입니다.

</div>

---
layout: prism
heading: 게임 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.946em;">

- 게임은 여섯 요소로 정의됩니다.
  - $S_0$: <span class="hl">초기 상태</span>
  - $\text{TO-MOVE}(s)$: 상태 $s$에서 둘 차례인 경기자
  - $\text{ACTIONS}(s)$: 상태 $s$에서 둘 수 있는 수
  - $\text{RESULT}(s, a)$: <span class="hl">전이 모형</span>. 수 $a$를 둔 뒤의 상태
  - $\text{IS-TERMINAL}(s)$: 게임이 끝났으면 참. 이런 상태가 <span class="hl">종료 상태</span>입니다.
  - $\text{UTILITY}(s, p)$: 종료 상태 $s$에서 경기자 $p$가 얻는 최종 수치. 체스에서는 승 1, 패 0, 무승부 $\tfrac{1}{2}$.

- 초기 상태, 행동, 전이 모형이 <span class="hl">게임 트리</span>를 정의합니다. 노드는 상태이고 간선은 수입니다.
  - 한 경기자의 수 하나를 <span class="hl">플라이</span>(ply)라고 합니다.

- 틱택토는 작습니다. 전체 게임 트리의 노드는 549,946개이고 종료 노드는 $9! = 362{,}880$개보다 적습니다.

- 탐색 문제의 해는 행동열이었습니다. 여기서는 그것으로 부족합니다. 두 번에 한 번은 MIN이 수를 고르기 때문입니다.
  - MAX에게는 <span class="hl">전략</span>이 필요합니다. 초기 상태에서의 수, MIN의 가능한 응수 각각에 대한 수, 그리고 그다음도 마찬가지입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">게임</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">게임에서의 최적 결정</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">미니맥스 탐색</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">알파–베타 가지치기</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불완전한 실시간 결정</span></p>
  </div>

</div>

---
layout: prism
heading: 미니맥스 탐색 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 상대가 최선을 다한다고 가정하고 각 상태의 값을 정의합니다. 이것이 <span class="hl">미니맥스 값</span>입니다.

$$\text{MINIMAX}(s) = \begin{cases} \text{UTILITY}(s, \text{MAX}) & s\text{가 종료 상태} \\ \max_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{MAX의 차례} \\ \min_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{MIN의 차례} \end{cases}$$

<svg viewBox="0 0 560 184" style="width: 50%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L113 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L58 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L113 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L169 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L280 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L224 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L280 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L336 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L447 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L391 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L447 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L502 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M113 105 L131 76 L95 76 Z" style="fill: #c2410c;"/>
  <text x="113" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="44" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="58" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="99" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="113" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">9</text>
  <rect x="155" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="169" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">7</text>
  <path d="M280 105 L298 76 L262 76 Z" style="fill: #c2410c;"/>
  <text x="280" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="210" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="224" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="266" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="280" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">8</text>
  <rect x="322" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="336" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <path d="M447 105 L465 76 L429 76 Z" style="fill: #c2410c;"/>
  <text x="447" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="377" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="391" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">12</text>
  <rect x="433" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="447" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="488" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="502" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">4</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- 잎의 숫자는 MAX의 효용입니다. MIN 노드는 자식 중 최솟값(5, 3, 4)을, 루트의 MAX 노드는 그중 최댓값 5를 가집니다. MAX의 최선의 수는 왼쪽입니다.

---
layout: prism
heading: 미니맥스 탐색 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- <span class="hl">미니맥스 탐색</span>은 게임 트리를 깊이 우선으로 끝까지 내려가서 종료 상태의 효용을 구한 뒤, 되돌아오면서 값을 위로 전달합니다.

```python
def minimax(game, state):
    if game.is_terminal(state):
        return game.utility(state, "MAX"), None
    values = [(minimax(game, game.result(state, a))[0], a) for a in game.actions(state)]
    return max(values) if game.to_move(state) == "MAX" else min(values)   # (value, move)
```

- 성질 (최대 깊이 $m$, 분기 계수 $b$)
  - 유한한 게임 트리에서 완결적입니다.
  - 최선을 다하는 상대에 대해 최적입니다. 상대가 실수하면 MAX는 적어도 미니맥스 값만큼은 얻습니다.
  - 시간 $O(b^m)$, 공간 $O(bm)$

- 틱택토는 문제없습니다. 체스에서는 $35^{80}$개의 노드를 볼 수 없습니다. 트리의 일부를 보지 않고도 같은 답을 얻을 방법이 필요합니다.

---
layout: prism
heading: 알파–베타 가지치기 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.944em;">

- 미니맥스의 답을 바꾸지 않으면서 트리의 일부를 건너뛸 수 있습니다. 이것이 <span class="hl">알파–베타 가지치기</span>입니다.

<svg viewBox="0 0 560 184" style="width: 48%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L113 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L58 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L113 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M113 88 L169 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L280 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L224 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 88 L280 150" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 88 L336 150" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 26 L447 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L391 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L447 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M447 88 L502 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M113 105 L131 76 L95 76 Z" style="fill: #c2410c;"/>
  <text x="113" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="44" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="58" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="99" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="113" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">9</text>
  <rect x="155" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="169" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">7</text>
  <path d="M280 105 L298 76 L262 76 Z" style="fill: #c2410c;"/>
  <text x="280" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">≤3</text>
  <rect x="210" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="224" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="266" y="137" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="280" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">8</text>
  <rect x="322" y="137" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="336" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">6</text>
  <path d="M447 105 L465 76 L429 76 Z" style="fill: #c2410c;"/>
  <text x="447" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">4</text>
  <rect x="377" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="391" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">12</text>
  <rect x="433" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="447" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="488" y="137" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="502" y="155" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">4</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
</svg>

- 왼쪽 MIN 노드의 값은 5입니다. 따라서 루트의 값은 적어도 5입니다.

- 가운데 MIN 노드의 첫 잎은 3입니다. 이 노드의 값은 많아야 3이고, MAX는 이미 5를 보장받았으므로 이 노드를 선택하지 않습니다. 남은 두 잎(8, 6)은 <span class="hl">볼 필요가 없습니다</span>.

- 오른쪽 MIN 노드의 잎은 12, 6, 4입니다. 12와 6은 5보다 크므로 계속 봐야 하고, 마지막 4에서 값이 4로 정해집니다.

- 아홉 개의 잎 중 일곱 개만 보고 같은 답 5를 얻었습니다.

</div>

---
layout: prism
heading: 알파–베타 가지치기 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<style>
.slidev-layout { --slidev-code-font-size: 0.68rem; --slidev-code-line-height: 1.3; }
.slidev-layout pre { margin: 0.3rem 0 !important; }
</style>

- 탐색 경로를 따라 두 값을 전달합니다.
  - $\alpha$: 지금까지 찾은, <span class="hl">MAX</span>가 보장받을 수 있는 가장 좋은(큰) 값
  - $\beta$: 지금까지 찾은, <span class="hl">MIN</span>이 보장받을 수 있는 가장 좋은(작은) 값

```python
def max_value(game, state, alpha, beta):
    if game.is_terminal(state): return game.utility(state, "MAX")
    v = -infinity
    for a in game.actions(state):
        v = max(v, min_value(game, game.result(state, a), alpha, beta))
        if v >= beta: return v             # MIN above will never let the game come here
        alpha = max(alpha, v)
    return v
```

- `min_value`는 대칭입니다. 최솟값을 취하고, $v \le \alpha$이면 일찍 돌아가고, $\beta$를 갱신합니다.

- 처음에는 $\alpha = -\infty$, $\beta = +\infty$로 호출합니다. 어떤 노드에서 $\alpha \ge \beta$가 되면 그 노드의 나머지 자식은 볼 필요가 없습니다.

---
layout: prism
heading: 알파–베타 가지치기 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- 알파–베타 가지치기는 미니맥스와 정확히 같은 수를 돌려줍니다. 달라지는 것은 작업량뿐입니다.

- 얼마나 절약되는지는 수를 조사하는 <span class="hl">순서</span>에 달려 있습니다.
  - 예제에서 오른쪽 MIN 노드의 잎이 4, 6, 12의 순서였다면 잎 두 개를 더 가지치기할 수 있었습니다.
  - 최선의 경우 (항상 가장 좋은 수를 먼저 조사): $O(b^m)$ 대신 $O(b^{m/2})$개의 노드
  - 유효 분기 계수가 $b$가 아니라 $\sqrt{b}$라는 뜻입니다. 체스에서는 35 대신 약 6입니다. 같은 시간에 알파–베타는 미니맥스보다 <span class="hl">두 배 깊이</span> 탐색할 수 있습니다.
  - 무작위 순서: $b$가 적당한 크기일 때 대략 $O(b^{3m/4})$

- 가장 좋은 수를 미리 알 수는 없지만 좋은 추측은 가능합니다.
  - 잡는 수를 먼저, 그다음 위협하는 수, 그다음 전진하는 수를 시도합니다.
  - <span class="hl">킬러 수</span>(killer move): 같은 깊이의 다른 곳에서 차단을 일으킨 수를 먼저 시도합니다.
  - <span class="hl">반복 심화</span>를 사용합니다. 깊이 $d - 1$에서 찾은 가장 좋은 수를 깊이 $d$에서 먼저 시도합니다.

- 수의 순서가 달라도 같은 국면에 도달할 수 있습니다(<span class="hl">전치</span>, transposition). 전치표는 이미 평가한 국면의 값을 저장합니다. 그래프 탐색의 도달 표와 같은 역할입니다.

---
layout: prism
heading: "연습: 손으로 하는 알파–베타"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<svg viewBox="0 0 560 246" style="width: 48%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L155 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L92 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L61 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L124 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L218 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L186 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L249 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 26 L405 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L342 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L311 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L374 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L468 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M468 150 L436 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M468 150 L499 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <path d="M155 105 L173 76 L137 76 Z" style="fill: #c2410c;"/>
  <path d="M92 133 L110 162 L74 162 Z" style="fill: #5c60a8;"/>
  <rect x="47" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="61" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="110" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="124" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M218 133 L236 162 L200 162 Z" style="fill: #5c60a8;"/>
  <rect x="172" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="186" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="235" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="249" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">9</text>
  <path d="M405 105 L423 76 L387 76 Z" style="fill: #c2410c;"/>
  <path d="M342 133 L360 162 L324 162 Z" style="fill: #5c60a8;"/>
  <rect x="297" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="311" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="360" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="374" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M468 133 L486 162 L450 162 Z" style="fill: #5c60a8;"/>
  <rect x="422" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="436" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">0</text>
  <rect x="485" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="499" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">7</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
  <text x="2" y="154" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
</svg>

- 위 게임 트리에서 루트는 MAX, 그 아래는 MIN, 그 아래는 다시 MAX이고, 잎의 숫자는 MAX의 효용입니다.

- (a) 모든 내부 노드의 미니맥스 값을 구하세요. MAX의 최선의 수는 왼쪽과 오른쪽 중 어느 것인가요?

- (b) 왼쪽에서 오른쪽으로 알파–베타 가지치기를 실행하세요. 조사하지 않는 잎은 어느 것인가요?

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 하는 알파–베타"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.931em;">

<svg viewBox="0 0 560 246" style="width: 46%; display: block; margin: 0.2rem auto 0 auto;">
  <path d="M280 26 L155 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L92 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L61 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M92 150 L124 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M155 88 L218 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L186 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M218 150 L249 212" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 26 L405 88" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L342 150" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L311 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M342 150 L374 212" style="stroke: #6b7280; stroke-width: 1.5; fill: none;"/>
  <path d="M405 88 L468 150" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M468 150 L436 212" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M468 150 L499 212" style="stroke: #c9ccd1; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none;"/>
  <path d="M280 9 L298 38 L262 38 Z" style="fill: #5c60a8;"/>
  <text x="280" y="34" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M155 105 L173 76 L137 76 Z" style="fill: #c2410c;"/>
  <text x="155" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M92 133 L110 162 L74 162 Z" style="fill: #5c60a8;"/>
  <text x="92" y="158" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">5</text>
  <rect x="47" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="61" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">3</text>
  <rect x="110" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="124" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">5</text>
  <path d="M218 133 L236 162 L200 162 Z" style="fill: #5c60a8;"/>
  <text x="218" y="158" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">≥6</text>
  <rect x="172" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="186" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">6</text>
  <rect x="235" y="199" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="249" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">9</text>
  <path d="M405 105 L423 76 L387 76 Z" style="fill: #c2410c;"/>
  <text x="405" y="90" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">≤2</text>
  <path d="M342 133 L360 162 L324 162 Z" style="fill: #5c60a8;"/>
  <text x="342" y="158" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #ffffff;">2</text>
  <rect x="297" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="311" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">1</text>
  <rect x="360" y="199" width="28" height="26" rx="5" style="fill: #4ba08f;"/>
  <text x="374" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #ffffff;">2</text>
  <path d="M468 133 L486 162 L450 162 Z" style="fill: #d1d5db;"/>
  <rect x="422" y="199" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="436" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">0</text>
  <rect x="485" y="199" width="28" height="26" rx="5" style="fill: #e5e7eb;"/>
  <text x="499" y="217" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #9aa0a6;">7</text>
  <text x="2" y="30" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
  <text x="2" y="92" style="font-size: 12px; font-weight: 700; fill: #c2410c;">MIN</text>
  <text x="2" y="154" style="font-size: 12px; font-weight: 700; fill: #5c60a8;">MAX</text>
</svg>

- (a) 세 번째 층의 MAX 노드는 왼쪽부터 5, 9, 2, 7입니다. MIN 노드는 $\min(5, 9) = 5$와 $\min(2, 7) = 2$이고, 루트는 $\max(5, 2) = 5$입니다. 최선의 수는 왼쪽입니다.

- (b) 조사하는 잎은 3, 5, 6, 1, 2의 다섯 개이고, <span class="hl">9, 0, 7은 조사하지 않습니다</span>.
  - 잎 3, 5를 보면 첫 MAX 노드의 값은 5입니다. 그 위의 MIN 노드에서 $\beta = 5$가 됩니다.
  - 다음 MAX 노드에서 잎 6을 보면 값이 6 이상이고 $6 \ge \beta$입니다. MIN은 이쪽을 고르지 않으므로 9를 가지치기합니다.
  - 루트에서 $\alpha = 5$가 됩니다. 오른쪽에서 잎 1, 2를 보면 MAX 노드의 값은 2이고, 그 위의 MIN 노드의 값은 2 이하입니다. $2 \le \alpha$이므로 남은 부분 트리(0, 7) 전체를 가지치기합니다.

</div>

---
layout: prism
heading: "Playground: 미니맥스와 알파–베타"
---

<MinimaxPlayground lang="ko" />

---
layout: prism
heading: "실습: 틱택토에서의 미니맥스와 알파–베타"
---

<PyRunner>

```python
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
count = 0
def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]: return b[i]
def value(b, player, alpha, beta, prune):   # utility for X: +1 win, 0 draw, -1 loss
    global count; count += 1
    w = winner(b)
    if w: return 1 if w == "X" else -1
    if " " not in b: return 0
    best = -2 if player == "X" else 2
    for i in range(9):
        if b[i] == " ":
            v = value(b[:i] + player + b[i + 1:], "O" if player == "X" else "X", alpha, beta, prune)
            if player == "X": best = max(best, v); alpha = max(alpha, v)
            else: best = min(best, v); beta = min(beta, v)
            if prune and alpha >= beta: break
    return best
for name, prune in [("minimax", False), ("alpha-beta", True)]:
    count = 0; v = value(" " * 9, "X", -2, 2, prune)
    print(f"{name:10s}  value of the empty board {v:2d}   nodes visited {count:7d}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">게임</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">게임에서의 최적 결정</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">불완전한 실시간 결정</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">평가 함수</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">탐색 차단</span></p>
  </div>

</div>

---
layout: prism
heading: 평가 함수
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.977em;">

- 알파–베타 가지치기를 써도 체스 프로그램은 종료 상태까지 탐색할 수 없습니다. 제한 시간 안에 결정해야 합니다.

- 1950년 클로드 섀넌이 제안한 아이디어: 탐색을 일찍 <span class="hl">차단</span>하고, 차단된 상태에 휴리스틱 <span class="hl">평가 함수</span> $\text{EVAL}(s)$를 종료 상태인 것처럼 적용합니다.
  - $\text{UTILITY}$를 $\text{EVAL}$로, 종료 판정을 <span class="hl">차단 판정</span>(예: 깊이 제한)으로 바꿉니다.

- 좋은 평가 함수는 종료 상태를 실제 효용과 같은 순서로 정렬하고, 빠르게 계산되며, 실제로 이길 가능성과 강한 상관관계를 가집니다.

- 대부분의 평가 함수는 상태의 <span class="hl">특징</span>을 계산해서 결합합니다. 가중합을 많이 씁니다.

$$\text{EVAL}(s) = w_1 f_1(s) + w_2 f_2(s) + \cdots + w_n f_n(s)$$

- 체스의 고전적인 특징은 기물의 가치입니다: 폰 1, 나이트 3, 비숍 3, 룩 5, 퀸 9. 그 밖에 폰 구조와 킹의 안전을 나타내는 특징이 있습니다.

- 현대의 프로그램은 평가 함수를 데이터로부터 <span class="hl">학습</span>합니다. 보통 신경망을 사용합니다 (W12–W13).

</div>

---
layout: prism
heading: 탐색 차단
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.924em;">

- 가장 단순한 차단 판정은 고정된 <span class="hl">깊이 제한</span> $d$입니다. 깊이가 $d$에 도달하면 멈춥니다.
  - 시간 제한이 있으면 <span class="hl">반복 심화</span>를 사용합니다. 깊이 1, 2, 3, ...으로 탐색하고, 시간 안에 끝난 가장 깊은 탐색의 수를 돌려줍니다.

- 깊이를 고정하면 불안정한 국면에서 틀린 답이 나올 수 있습니다.
  - 우리가 나이트를 잡은 직후에 탐색이 멈춘다고 합시다. 평가는 우리가 앞선다고 하지만, 상대는 다음 수에 우리의 퀸을 잡습니다.

- <span class="hl">정지 상태 탐색</span>(quiescence search): 조용한 국면에만 평가 함수를 적용합니다. 잡는 수가 남아 있으면 국면이 안정될 때까지 탐색을 연장합니다.

- <span class="hl">수평선 효과</span>(horizon effect): 프로그램이 피할 수 없는 손실에 직면합니다. 시간을 끄는 수들로 그 손실을 깊이 제한 너머의 보이지 않는 곳으로 밀어내고, 손실을 피했다고 믿습니다.

- 한 수에 약 2억 개의 노드를 보고 $b \approx 35$일 때, 순수한 미니맥스는 약 5플라이, 수 순서가 좋은 알파–베타는 약 10플라이에 도달합니다.

- 다음 주: 평가 함수가 필요 없는 몬테카를로 트리 탐색과, 우연이 있는 게임

</div>

---
layout: prism
heading: 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">게임</span>은 초기 상태, 둘 차례인 경기자, 행동, 전이 모형, 종료 판정, 효용으로 정의됩니다. 2인 제로섬 게임에서 MAX는 같은 수치를 최대화하고 MIN은 최소화합니다.

- 상태의 <span class="hl">미니맥스 값</span>은 두 경기자가 모두 최선을 다할 때의 결과입니다. 미니맥스 탐색은 이를 깊이 우선으로 $O(b^m)$ 시간에 계산합니다.

- <span class="hl">알파–베타 가지치기</span>는 같은 수를 돌려주면서 결과를 바꿀 수 없는 부분 트리를 건너뜁니다. 수 순서가 좋으면 $O(b^{m/2})$개의 노드만 조사해서 두 배 깊이 탐색합니다.

- 실제 프로그램은 탐색을 <span class="hl">차단</span>하고 <span class="hl">평가 함수</span>를 적용합니다. 정지 상태 탐색과 반복 심화가 차단을 믿을 만하게 만듭니다.

- <span class="hl">다음 주 (W04)</span>: 게임 탐색과 제약 충족
  - A회차: 몬테카를로 트리 탐색과 확률 게임
  - B회차: 제약 충족 문제와 제약 전파
  - 읽을거리: 교과서 5.4–5.5절과 6.1–6.2절

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
