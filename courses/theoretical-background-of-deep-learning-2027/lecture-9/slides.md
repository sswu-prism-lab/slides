---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 9
download: true
info: |
  ## 딥러닝의 이론적 배경 특강 슬라이드
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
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
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">딥러닝의 이론적 배경</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">9주차: 표현과 자기지도 학습</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">AI융합학과</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">대학원 특강</p>
</div>

---
layout: prism
heading: 특강 일정
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">학습의 정식화와 함수 근사</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">손실 함수의 기원</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">경사 기반 최적화와 지형</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">자동미분과 초기화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">신호 전파, 정규화, 잔차</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">정칙화, 합성곱과 순환</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">어텐션과 트랜스포머</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">상태공간 모델과 그래프</span></p>
  </div>
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span class="text-gray-900 dark:text-gray-100">표현과 자기지도 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">잠재변수와 변분 추론</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">점수 기반 모델과 확산</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">고전 이론의 한계</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">암묵적 정칙화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">게으른 학습과 특징 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">자유 에너지, 확률 과정, 불확실성</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W16</span> <span style="color:#9aa0a6;">귀속과 강건성, 종합</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">프로브의 함정 (19.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">표현 유사도 측정 (19.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정규화가 바꾸는 기하 (20.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">차원의 저주와 유효 차원 (20.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이방성과 임베딩 붕괴 (20.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">대조 학습과 InfoNCE (21.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">온도와 후보 수 (21.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정렬과 균일성 (21.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">음성 없는 방법과 중복 감소 (21.4–21.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자기지도는 언제 작동하는가 (21.9절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 5주차(8.5절): 스케일 불변 함수의 기울기는 가중치에 수직이었습니다. 표현을 구면에 올리면 같은 구조가 다시 나옵니다.

- 2주차(2.4절): 온도는 소프트맥스 분포의 폭이었습니다. 대조 손실의 온도가 같은 역할을 합니다.

- 7주차(13.11절): 어텐션 가중치를 설명으로 쓰려면 대조군과 반사실 검증이 필요했습니다. 오늘 A회차는 표현을 "재는" 도구에 같은 요구를 합니다.

- 2주차(2.5절): KL과 교차엔트로피의 관계가 B회차의 InfoNCE 하한의 증명에 쓰입니다.

<div class="sub-item">

오늘부터 4부 "표현"입니다. 표현에 무엇이 들어 있는지를 재는 일과, 레이블 없이 표현을 만드는 일을 다룹니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 중간층 위에 분류기를 올려 정확도가 높게 나오면 그 층에 정보가 "있는" 것입니까?

- 두 모델의 표현이 같다는 것은 무엇에 대해 같다는 것입니까?

- 고차원에서는 거리가 의미를 잃는다는 말은 학습된 임베딩에도 참입니까?

- 대조 학습의 목적값이 오르면 표현이 좋아집니까?

- 음성 쌍 없이 학습하는 방법은 왜 한 점으로 무너지지 않습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">프로브의 함정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현 유사도 측정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화가 바꾸는 기하</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원의 저주와 유효 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이방성과 임베딩 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 프로브의 함정 (1/2)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- [프로브(probe)]{.hl}: 고정한 표현 $\varphi$ 위에 작은 판독기를 학습시켜, 그 정확도로 "이 층에 정보가 있다"를 주장합니다.

- (명제 19.3.1) 프로브족이 커지면 정확도는 단조로 오릅니다. 프로브가 임의의 함수이고 $\varphi$가 단사이면 표현 사이의 차이가 사라집니다. 프로브가 문제를 대신 풉니다.

- (정의 19.3.1) [통제 과제]{.hl}: 같은 입력, 같은 레이블 공간이되 레이블이 입력의 구조 없는 결정적 함수인 과제. [선택성]{.hl}은 식 (19.3):

$$
\mathrm{Sel}=A_\tau(\varphi;\mathcal{H})-A_{\tau^\mathrm{ctrl}}(\varphi;\mathcal{H})
$$

- [MDL 프로빙]{.hl}은 최종 정확도가 아니라 학습 곡선 전체를 셉니다. 큰 프로브는 초반에 많이 틀려 비트를 더 냅니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch19-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: 프로브의 함정 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch19-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(19.3.5항): 무작위 초기화 망의 특징도 선형 프로브에서 0.710, 폭 512의 프로브에서 0.787입니다. 통제 과제 정확도도 함께 오릅니다($0.463\to0.541$).

- 선택성은 학습된 표현 0.36–0.41, 무작위 표현 0.12–0.26. 정확도 격차(0.90 대 0.79)보다 크게 갈립니다.

- MDL이 가장 크게 벌립니다. 균등 부호 대비 압축이 4.59배 대 1.54배.

- 대조군 요구: 같은 프로브족, 같은 설정으로 잰 무작위 초기화 표현과 통제 과제의 정확도를 함께 보고합니다. 그 정보를 모델이 실제로 쓰는지는 개입으로만 답합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">프로브의 함정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">표현 유사도 측정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화가 바꾸는 기하</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원의 저주와 유효 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이방성과 임베딩 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 표현 유사도 측정
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.08rem 0.8rem; }
</style>

- $Z\in\mathbb{R}^{n\times d}$와 $ZQ$($Q$ 직교)는 같은 표현입니까. $ZA$는. 불변성 요구가 측정치를 정합니다(표 19.1).

<div style="margin: 0.3rem auto 0 auto; width: 66%; font-size: 0.82em;">

| 불변 요구 | 대표 측정치 | 성격 |
|---|---|---|
| 순열 | 뉴런 짝짓기 상관 | 뉴런 대응을 요구 |
| 직교 + 등방 스케일 | 선형 CKA | 각도 구조 보존 |
| 가역 선형 변환 | CCA, SVCCA | 부분공간만 봄 |

</div>

- (정의 19.4.1) [중심 커널 정렬(CKA)]{.hl}. $\tilde Z=HZ$로 중심화하면 선형 커널에서

$$
\mathrm{CKA}_\mathrm{lin}(Z,Y)=\frac{\|\tilde Y^\top\tilde Z\|_F^2}{\|\tilde Z^\top\tilde Z\|_F\,\|\tilde Y^\top\tilde Y\|_F}
$$

- (명제 19.4.1) $\mathrm{CKA}_\mathrm{lin}(ZQ,cY)=\mathrm{CKA}_\mathrm{lin}(Z,Y)$. 일반의 가역 행렬에는 불변이 아닙니다. CCA는 그 전체에 불변입니다.

- 불변성이 지나치게 넓으면 다른 표현을 같다고 말합니다. 대조군은 무작위 모델 쌍입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">프로브의 함정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현 유사도 측정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정규화가 바꾸는 기하</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원의 저주와 유효 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이방성과 임베딩 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 정규화가 바꾸는 기하
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- $L2$ 정규화 $x\mapsto x/\|x\|$는 표현을 단위 구면 $S^{d-1}$에 올립니다. 두 점의 관계가 각도 하나로 요약됩니다.

- (명제 20.2.1, 거의 직교성) $u,v$가 구면에서 독립 균등이면

$$
\mathbb{E}[u^\top v]=0,\qquad \mathrm{Var}(u^\top v)=\frac1d
$$

- $v=g/\|g\|$, $g\sim\mathcal{N}(0,I_d)$로 쓰면 $u^\top v$가 $g_1/\|g\|$와 같은 분포입니다. 고차원에서 무작위 두 방향은 거의 직각입니다.

- 구면 위의 대조 손실 $-\log\frac{\exp(u^\top v^+/\tau)}{\sum_j\exp(u^\top v_j/\tau)}$는 조건부 분포 $p(v|u)\propto\exp(u^\top v/\tau)$의 음의 로그우도입니다. 폰 미제스–피셔 분포이고, $\tau$가 그 폭입니다.

- 정규화는 자유도 하나, 노름을 지웁니다. 실습(20.2.5항): 무작위 쌍의 평균 코사인이 정규화 학습 $+0.020$, 정규화 없이 $+0.322$. 정규화하지 않은 표현에서 노름과 분류 확신도의 상관은 $+0.247$입니다.

---
layout: prism
heading: "플레이그라운드: 고차원 구면 위의 두 점"
---

<SphereDotPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">프로브의 함정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현 유사도 측정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화가 바꾸는 기하</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">차원의 저주와 유효 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이방성과 임베딩 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 차원의 저주와 유효 차원
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch20-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (정리 20.3.1, 거리 집중) 좌표가 독립 동일분포이면 $D_i=\|x^{(i)}-q\|$에 대해 $\frac{\mathrm{Var}[D_i^2]}{(\mathbb{E}[D_i^2])^2}=O(\frac1d)$이고 $D_{\max}/D_{\min}\to1$입니다. 증명이 쓴 것은 독립성뿐입니다.

- [참여 비율]{.hl} $\mathrm{PR}=(\sum_i\lambda_i)^2/\sum_i\lambda_i^2$. 고윳값 $k$개만 같고 나머지가 0이면 $k$입니다.

- 실습(20.3.5항): 독립 가우시안의 상대 대비는 $d=256$에서 0.297. 내재 차원을 2로 고정하면 겉보기 차원을 늘려도 124–168. 학습된 임베딩은 256차원에서 9.96이고 참여 비율은 4.35–4.72입니다.

- 정리는 참이고 그 전제는 실제 표현에서 거짓입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">프로브의 함정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현 유사도 측정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정규화가 바꾸는 기하</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원의 저주와 유효 차원</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">이방성과 임베딩 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 이방성과 임베딩 붕괴
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch20-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (정의 20.4.1) [이방성]{.hl}: 평균 코사인 $\frac{1}{n(n-1)}\sum_{i\neq j}\cos(z_i,z_j)$, 또는 스펙트럼 편중도 $\lambda_1/\sum_i\lambda_i$. 앞의 것은 중심이 원점에서 벗어난 정도에 민감합니다.

- 원인: 빈도 편향, 소프트맥스 병목, 그리고 교차엔트로피가 공통 성분을 벌하지 않는다는 것.

- 실습(그림 20.7): 무작위 초기화 망의 평균 코사인이 입력 $+0.648$에서 로짓 $+0.999$. 이방성은 깊은 비선형 사상의 기본값입니다. 중심화만 해도 $+0.708\to+0.001$.

- 그런데 정밀도@10은 원본 0.835, 중심화 0.815, 화이트닝 0.735, 상위 3개 제거 0.616. 이방성을 없애는 것이 목표가 아닙니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 거리가 집중되는 조건"
---

<ContrastPlay />

---
layout: prism
heading: "실험: 거의 직교, 거리 집중, 중심화"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
unit = lambda X: X / np.linalg.norm(X, axis=1, keepdims=True)
print("d       내적의 분산 x d (이론 1)    |내적| > 0.1 인 쌍의 비율")
for d in [8, 64, 512]:
    u, v = unit(rng.normal(size=(20000, d))), unit(rng.normal(size=(20000, d))); ip = (u * v).sum(1)
    print(f"{d:4d}         {ip.var() * d:6.3f}                  {np.mean(np.abs(ip) > 0.1):.3f}")
def contrast(X):                                         # 상대 대비 (D_max - D_min) / D_min, 질의 50개의 평균
    q, base = X[:50], X[50:]; D = np.linalg.norm(q[:, None, :] - base[None, :, :], axis=2)
    return ((D.max(1) - D.min(1)) / D.min(1)).mean()
pr = lambda X: (lam := np.linalg.eigvalsh(np.cov(X.T))).sum() ** 2 / (lam ** 2).sum()   # 참여 비율
print("겉보기 차원   독립 가우시안 (대비 / PR)      내재 차원 4 (대비 / PR)")
for d in [4, 16, 64, 256]:
    G = rng.normal(size=(1050, d)); Lo = rng.normal(size=(1050, 4)) @ rng.normal(size=(4, d))
    cg, cl = contrast(G), contrast(Lo)
    print(f"   {d:4d}        {cg:6.2f} / {pr(G):6.1f}              {cl:6.2f} / {pr(Lo):4.1f}")
Z = rng.normal(size=(2000, 32)) + 3.0 * rng.normal(size=32)       # 공통 성분이 얹힌 표현
mc = lambda Z: (lambda U: ((U @ U.T).sum() - len(U)) / (len(U) * (len(U) - 1)))(unit(Z))
print(f"평균 코사인: 원본 {mc(Z):+.3f}  →  중심화 뒤 {mc(Z - Z.mean(0)):+.3f}")
def cka(Z, Y):
    Z, Y = Z - Z.mean(0), Y - Y.mean(0)
    return np.linalg.norm(Y.T @ Z) ** 2 / (np.linalg.norm(Z.T @ Z) * np.linalg.norm(Y.T @ Y))
Z = rng.normal(size=(500, 16)) * np.linspace(3, 0.2, 16); Q = np.linalg.qr(rng.normal(size=(16, 16)))[0]
Ainv = np.diag(np.linspace(0.1, 5, 16))
c1, c2, c3 = cka(Z, Z @ Q), cka(Z, Z @ Ainv), cka(Z, rng.normal(size=(500, 16)))
print(f"CKA(Z, ZQ) = {c1:.3f},  CKA(Z, ZA) = {c2:.3f},  CKA(Z, 무작위) = {c3:.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 표현을 재는 도구"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 프로브 A는 실제 과제 0.90, 통제 과제 0.50입니다. 프로브 B는 0.95, 0.85입니다. 선택성은 각각 얼마입니까? 어느 쪽이 표현에 대해 더 많이 말해 줍니까?

- (b) $d=100$의 구면에서 무작위 두 점의 내적의 표준편차는 얼마입니까? $d=10{,}000$에서는?

- (c&#41; 공분산의 고윳값이 $(4,4,0,0)$일 때와 $(7,1,0,0)$일 때의 참여 비율을 구하세요.

- (d) 모든 임베딩에 같은 큰 상수 벡터를 더했습니다. 평균 코사인과 스펙트럼 편중도는 각각 어떻게 됩니까? 최근접 이웃 검색(유클리드 거리)의 결과는 바뀝니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 표현을 재는 도구"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 0.40과 0.10입니다. B는 정확도가 높지만 구조 없는 레이블도 잘 맞히므로 그 정확도의 대부분이 프로브의 몫입니다.

- (b) $1/\sqrt d$이므로 0.1과 0.01입니다. 코사인 0.3은 100차원에서 3 표준편차의 사건입니다.

- (c&#41; $(8)^2/(16+16)=2$와 $(8)^2/(49+1)=1.28$입니다. 0이 아닌 방향이 둘이어도 한쪽에 몰리면 유효 차원은 1에 가깝습니다.

- (d) 평균 코사인은 1에 가까워지고, 중심화한 공분산은 그대로라 스펙트럼 편중도는 변하지 않습니다. 유클리드 거리도 그대로이므로 검색 결과는 바뀌지 않습니다. 코사인 검색은 바뀝니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 프로브의 정확도는 표현과 프로브의 합작입니다. 무작위 표현과 통제 과제라는 대조군이 있어야 표현의 몫이 보입니다.

- 유사도 측정치는 불변성 요구에 따라 다릅니다. CKA는 직교 변환에, CCA는 가역 선형 변환 전체에 불변입니다.

- 고차원 구면에서 무작위 방향은 거의 직교합니다. 거리 집중은 좌표가 독립일 때의 정리이고, 학습된 임베딩의 유효 차원은 낮습니다.

- 이방성의 대부분은 평균 하나이고, 그것을 없앤다고 성능이 오르지는 않습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">9주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">자기지도 학습: InfoNCE, 정렬과 균일성, 붕괴</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">대조 학습과 InfoNCE</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">온도와 후보 수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬과 균일성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음성 없는 방법과 중복 감소</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기지도는 언제 작동하는가</span></p>
</div>
</div>

---
layout: prism
heading: 대조 학습과 InfoNCE (1/2)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 21.1.1) 양성 쌍 $(x,y_1)\sim p(x,y)$와 주변분포에서 뽑은 음성 $y_2,\ldots,y_N$, 임계 함수 $f$에 대해 [InfoNCE]{.hl}. 식 (21.1):

$$
\mathcal{I}_\mathrm{NCE}(f)=\mathbb{E}\Big[\log\frac{e^{f(x,y_1)}}{\frac1N\sum_{j=1}^Ne^{f(x,y_j)}}\Big]
$$

- $N$개 후보 가운데 양성이 어느 것인지 맞히는 분류 문제의 로그우도에 $\log N$을 더한 것입니다.

- 상호정보의 하한입니다. 식 (21.2): $\mathcal{I}_\mathrm{NCE}(f)\leq I(X;Y)$.

- 양성의 위치 $J$를 맞히는 분류기의 로그우도는 $-H(J|X,Y_{1:N})$을 넘지 못합니다. 따라서 $\mathcal{I}_\mathrm{NCE}\leq\log N$이기도 합니다. 하한에 천장이 있습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: 대조 학습과 InfoNCE (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 참 상호정보가 1.959 nat인 두 가우시안($\rho=0.99$)에서 최적 임계 함수를 써도 $N=4$이면 $\log4=1.386$을 넘지 못합니다.

- (명제 21.1.2) 가역 선형 사상 $A$에 대해 $I(AZ;Y)=I(Z;Y)$입니다. 그러나 선형 프로브의 정확도는 바뀝니다. 실습: 상위 네 방향만 $10^3$배 줄이면 $0.961\to0.879$. 정보는 한 비트도 버려지지 않았습니다.

- 실습(21.1.5항): 배치를 키우면 목적값은 $0.462\to2.592$로 단조 증가합니다. 선형 프로브는 배치 8에서 0.821, 16에서 0.777, 64에서 0.960, 256에서 0.955.

- 상호정보 최대화라는 설명만으로는 모자랍니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 하한의 천장"
---

<NceCeilingPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대조 학습과 InfoNCE</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">온도와 후보 수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬과 균일성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음성 없는 방법과 중복 감소</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기지도는 언제 작동하는가</span></p>
</div>
</div>

---
layout: prism
heading: 온도와 후보 수
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 유사도 $s_j=z^\top z_j$, 손실 $\ell=-\log\frac{e^{s_+/\tau}}{\sum_je^{s_j/\tau}}$에서 음성 $j$에 대한 기울기는

$$
\frac{\partial\ell}{\partial s_j}=\frac1\tau\,p_j,\qquad p_j=\frac{e^{s_j/\tau}}{\sum_{j'}e^{s_{j'}/\tau}}
$$

- 온도가 낮으면 유사도가 높은 음성이 기울기를 독차지하고, 높으면 고르게 밀어냅니다. 실습: 유사도 0.6 이상의 음성의 기울기 비중이 $\tau=0.05$에서 0.999, $1.0$에서 0.400.

- 실습(21.2.5항): 최적 온도가 배치에 따라 옮겨 갑니다. 배치 16에서는 $\tau=0.2$, 배치 256에서는 $\tau=0.5$가 최선입니다.

- 거짓 음성: 클래스가 10개이면 배치 $B$에 같은 클래스의 음성이 있을 확률이 $1-0.9^{B-1}$. 배치 64에서 0.999입니다. 온도, 학습률, 배치 크기는 함께 보고합니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대조 학습과 InfoNCE</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">온도와 후보 수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정렬과 균일성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음성 없는 방법과 중복 감소</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기지도는 언제 작동하는가</span></p>
</div>
</div>

---
layout: prism
heading: 정렬과 균일성 (1/2)
---

<div style="display:grid; grid-template-columns: 2.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 두 지표. 식 (21.4), (21.5):

$$
\mathcal{L}_\mathrm{align}=\mathbb{E}_{(x,x^+)}\big[\|z-z^+\|^2\big]
$$

$$
\mathcal{L}_\mathrm{unif}=\log\mathbb{E}_{x,x'}\big[e^{-2\|z-z'\|^2}\big]
$$

- [정렬]{.hl}은 양성 쌍을 붙이고, [균일성]{.hl}은 표현을 구면에 고르게 폅니다.

- (정리 21.3.1) 표현이 단위 구면 위에 있고 $f=z_x^\top z_y/\tau$이면, $N\to\infty$에서 InfoNCE의 손실은 양성 쌍의 유사도를 올리는 항과 모든 쌍을 밀어내는 항으로 갈립니다.

- 균일성의 두 역할: 붕괴를 막고, 정보를 보존합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 62%;" />

</div>
</div>

---
layout: prism
heading: 정렬과 균일성 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(21.3.4항): 두 힘은 다른 시간 척도로 움직입니다. 초기 100걸음에 균일성이 $-0.026\to-2.245$로 급락하고 그 뒤로 천천히 $-3.057$까지 내려갑니다.

- 정렬 항만 남기면 정렬이 정확히 0이 되고 프로브가 0.590으로 떨어집니다. 한 점으로 붕괴한 것입니다.

- 균일성만 남긴 판은 0.950으로 균형 잡힌 판(0.945)과 사실상 같았습니다.

- 과도한 균일성이 클래스 구조를 뭉갠다는 예측은 이 실험에서 확인되지 않았습니다. 클래스 10개, 표현 32차원이라 여유가 있었기 때문으로 보입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대조 학습과 InfoNCE</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">온도와 후보 수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬과 균일성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">음성 없는 방법과 중복 감소</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기지도는 언제 작동하는가</span></p>
</div>
</div>

---
layout: prism
heading: "음성 없는 방법 (1/2): 붕괴 회피"
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- BYOL과 SimSiam은 음성 쌍 없이 양성 쌍만 맞춥니다. 구성 요소는 예측기, [정지 기울기(stop-gradient)]{.hl}, 이동 평균 목표망입니다.

- 실습(21.4.5항) 절제:

    - 정지 기울기 제거: 유효 차원 1.00, 프로브 0.700.
    - 예측기 제거: 사영 공간은 유효 차원 1.00인데 몸통의 프로브는 0.876. 어디를 재느냐에 따라 "붕괴했다"의 답이 다릅니다.
    - 이동 평균 제거(SimSiam): 유효 차원 4.21, 프로브 0.936. 필수가 아닙니다.

- 붕괴 회피에 대한 설명은 경쟁 중이고 정리되지 않았습니다.

</div>
</div>

---
layout: prism
heading: "음성 없는 방법 (2/2): 중복 감소"
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- Barlow Twins: 두 뷰의 상호상관 행렬 $C$를 항등에 맞춥니다. 식 (21.7):

$$
\mathcal{L}_\mathrm{BT}=\sum_i(1-C_{ii})^2+\lambda\sum_{i\neq j}C_{ij}^2
$$

- VICReg는 불변, 분산, 공분산의 세 항입니다. 공분산 항이 균일성의 자리를 맡습니다.

- 실습(그림 21.8): 붕괴가 두 종류입니다. 분산 항을 빼면 규모가 0으로 무너집니다(프로브 0.379). 어떤 계수에서는 규모는 멀쩡한데 유효 차원이 1.01입니다.

- 차원 붕괴는 성능으로 안 보입니다. 유효 차원 1.01의 프로브가 0.915, 8.97의 프로브가 0.963입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대조 학습과 InfoNCE</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">온도와 후보 수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬과 균일성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음성 없는 방법과 중복 감소</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">자기지도는 언제 작동하는가</span></p>
</div>
</div>

---
layout: prism
heading: 자기지도는 언제 작동하는가
---

<div style="display:grid; grid-template-columns: 2.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 21.9.1, 스케치) 잠재 클래스 $y$가 주어졌을 때 두 뷰가 조건부 독립이면, 대조 학습으로 얻은 표현 위에서 클래스가 선형으로 분리됩니다.

- 다른 독법: 증강으로 이어지는 표본들을 간선으로 잇는 [증강 그래프]{.hl} 위의 스펙트럼 군집화. 성공 조건은 이 그래프가 클래스별 덩어리로 갈리는 것이고, 그것을 만드는 것이 증강입니다.

- 조건부 독립은 강한 가정입니다. 같은 사진에서 잘라 낸 두 조각은 배경, 조명, 촬영 기기를 공유합니다.

- 실습(21.9.5항): 뷰 사이의 잉여 상관 $\rho$를 0에서 0.99로 올리면 선형 분리 정확도가 $0.793\to0.645$. 스펙트럼 간극은 0.0605에서 0.0065로 줄어듭니다.

- 이론은 순서를 맞히고 값을 못 맞힙니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch21-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 72%;" />

</div>
</div>

---
layout: prism
heading: "실험: 천장, 온도, 붕괴의 두 종류"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); rho = 0.99; mi = -0.5 * np.log(1 - rho ** 2)
def nce(N, trials=4000):                                 # 최적 임계 함수 f = log p(y|x)/p(y) 로 계산한 InfoNCE
    x = rng.normal(size=(trials, 1)); y = rng.normal(size=(trials, N))
    y[:, 0] = rho * x[:, 0] + np.sqrt(1 - rho ** 2) * y[:, 0]
    f = -0.5 * np.log(1 - rho ** 2) - (y - rho * x) ** 2 / (2 * (1 - rho ** 2)) + y ** 2 / 2
    m = f.max(1, keepdims=True); return np.mean(f[:, 0] - (m[:, 0] + np.log(np.exp(f - m).mean(1))))
print(f"참 상호정보 {mi:.3f} nat")
for N in [2, 4, 16, 64, 256]: print(f"  N = {N:4d}:  InfoNCE = {nce(N):.3f}   천장 log N = {np.log(N):.3f}")
s = np.array([0.9, 0.7, 0.3, 0.0, -0.2])                 # 음성 다섯 개의 유사도
for tau in [0.05, 0.2, 1.0]:
    p = np.exp(s / tau); p /= p.sum(); print(f"  tau = {tau}: 음성별 기울기 비중 {np.round(p, 3)}")
print("거짓 음성이 하나 이상 있을 확률 (클래스 10개):", {B: round(1 - 0.9 ** (B - 1), 3) for B in [8, 16, 64]})
unit = lambda Z: Z / np.linalg.norm(Z, axis=1, keepdims=True)
def unif(Z):
    D = ((Z[:, None] - Z[None]) ** 2).sum(-1); return np.log(np.exp(-2 * D[~np.eye(len(Z), dtype=bool)]).mean())
pr = lambda Z: (lam := np.linalg.eigvalsh(np.cov(Z.T))).sum() ** 2 / (lam ** 2).sum()
good = unit(rng.normal(size=(400, 16))); point = unit(np.ones((400, 16)) + 0.01 * rng.normal(size=(400, 16)))
line = unit(np.outer(rng.normal(size=400), rng.normal(size=16)) + 0.05 * rng.normal(size=(400, 16)))
for name, Z in [("고르게 퍼짐", good), ("한 점 근처 (완전 붕괴)", point), ("한 축 위 (차원 붕괴)", line)]:
    print(f"  {name:<18s} 균일성 {unif(Z):6.2f}   유효 차원(PR) {pr(Z):5.2f}   좌표별 표준편차의 평균 {Z.std(0).mean():.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 대조 학습의 숫자"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 후보가 $N=8$개입니다. InfoNCE로 추정할 수 있는 상호정보의 최댓값은 얼마입니까? 참 상호정보가 5 nat이라면 후보가 적어도 몇 개여야 그 값을 담을 수 있습니까? $\ln8\approx2.08$, $e^5\approx148$입니다.

- (b) 음성 둘의 유사도가 $0.8$과 $0.2$입니다. $\tau=0.1$과 $\tau=1$에서 두 음성이 받는 기울기의 비 $e^{(0.8-0.2)/\tau}$를 구하세요. $e^6\approx403$, $e^{0.6}\approx1.82$입니다.

- (c&#41; 클래스가 100개이고 균형입니다. 배치 256의 한 앵커가 같은 클래스의 음성을 적어도 하나 가질 확률을 어림하세요. $0.99^{255}\approx0.077$입니다.

- (d) 모든 입력을 같은 벡터로 보내는 인코더에서 정렬 손실, Barlow Twins의 불변 항, VICReg의 분산 항은 각각 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 대조 학습의 숫자"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\log8\approx2.08$ nat입니다. 5 nat을 담으려면 $N\geq e^5\approx148$개가 필요합니다. 하한이 낮게 나오는 이유가 표현이 아니라 후보 수일 수 있습니다.

- (b) 403배와 1.82배입니다. 낮은 온도는 가장 비슷한 음성 하나에 기울기를 몰아줍니다.

- (c&#41; $1-0.077\approx0.92$입니다. 클래스가 많아도 배치가 크면 거짓 음성은 거의 언제나 있습니다.

- (d) 정렬 손실은 0으로 최적입니다. 좌표의 분산이 0이라 상호상관이 정의되지 않거나 0이 되어 불변 항이 벌을 줍니다. 분산 항은 표준편차가 문턱 아래라 최대로 벌을 줍니다. 정렬만으로는 붕괴를 막지 못합니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- InfoNCE는 상호정보의 하한이고 $\log N$이라는 천장이 있습니다. 상호정보는 가역 변환에 불변이라 표현의 품질을 정하지 못합니다.

- 온도는 어려운 음성에 기울기를 얼마나 몰아줄지를 정합니다. 온도, 배치, 학습률은 얽혀 있습니다.

- 대조 손실은 정렬과 균일성의 두 힘입니다. 균일성이 붕괴를 막습니다. 음성 없는 방법은 다른 장치로 그 일을 합니다.

- 붕괴에는 완전 붕괴와 차원 붕괴가 있고, 뒤의 것은 프로브 정확도로 잘 보이지 않습니다.

- 강의 뒤 읽기: 19.3, 19.4절, 20.2–20.4절, 21.1–21.5절, 21.9절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

19.1, 19.2절, 20.1절, 21.6–21.8절, 21.10절은 읽기로 넘깁니다. 22–24장은 모듈 E에서 다룹니다.

</div>

- 다음 주: 잠재변수와 변분 추론. 생성 모델의 지형도, ELBO, 재매개변수화를 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
