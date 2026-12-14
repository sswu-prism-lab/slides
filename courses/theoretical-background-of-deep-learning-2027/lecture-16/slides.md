---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 16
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">16주차: 귀속과 강건성, 종합</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">표현과 자기지도 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">잠재변수와 변분 추론</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">점수 기반 모델과 확산</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">고전 이론의 한계</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">암묵적 정칙화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">게으른 학습과 특징 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">자유 에너지, 확률 과정, 불확실성</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W16</span> <span class="text-gray-900 dark:text-gray-100">귀속과 강건성, 종합</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">통합 기울기와 완전성 (46.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기준점이라는 반사실 질문 (46.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">섀플리 값과 가치 함수 (46.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위생 검사 (46.8절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">취약성의 두 원인 (48.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위협 모델과 공격 (48.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">적대적 학습과 절충 (48.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기울기 가림과 적응적 공격 (48.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">16주의 종합</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 지난주(50.7절): 적합성 예측의 보장은 교환 가능성에 기대었습니다. 오늘 B회차는 입력을 일부러 옮기는 상대를 둡니다.

- 13주차(34.4절): 평평함 지표가 재매개변수화로 바뀌었습니다. 오늘 귀속에서 같은 일이 기준점으로 일어납니다.

- 12주차(33.8절): 지표는 대조군과 개입으로 평가했습니다. 오늘 두 절이 모두 대조군 하나로 결론이 뒤집힌 이야기입니다.

- 2주차(2.2절): 손실은 여유(margin)의 함수였습니다. 오늘 섭동이 깎는 것이 그 여유입니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- "이 화소가 예측에 기여했다"는 문장은 무엇과 비교한 것입니까?

- 공리를 만족하는 귀속 방법은 옳은 설명입니까?

- 그럴듯한 귀속 지도가 모델을 보지 않고도 나올 수 있습니까?

- 눈에 보이지 않는 섭동이 예측을 뒤집는 것은 모델의 결함입니까, 데이터의 성질입니까?

- 공격이 실패했다는 것은 방어가 성공했다는 뜻입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">통합 기울기와 완전성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기준점이라는 반사실 질문</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">섀플리 값과 가치 함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위생 검사</span></p>
</div>
</div>

---
layout: prism
heading: 통합 기울기와 완전성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 기울기 귀속 $\partial f_k/\partial x_i$는 포화한 곳에서 0입니다. 예측에 결정적이던 특징의 귀속이 0이 됩니다. 한 점이 아니라 경로를 봅니다.

- (정의 46.2.1) [통합 기울기(integrated gradients)]{.hl}. 기준점 $b$에서 입력 $x$까지 직선을 따라갑니다. 식 (46.4):

$$
\mathrm{IG}_i(x;b)=(x_i-b_i)\int_0^1\frac{\partial f_k}{\partial x_i}\big(b+\alpha(x-b)\big)\,\mathrm{d}\alpha
$$

- (정리 46.2.1, 완전성) $\sum_i\mathrm{IG}_i(x;b)=f_k(x)-f_k(b)$. 식 (46.5). $g(\alpha)=f_k(b+\alpha(x-b))$에 미적분의 기본정리를 쓴 것입니다.

- 나머지 공리: 민감도(기울기 귀속이 위반합니다), 구현 불변성, 대칭성, 선형성.

- 설명되는 것은 $f_k(x)$가 아니라 기준점 대비 증분 $f_k(x)-f_k(b)$입니다. $b$를 바꾸면 설명되는 양 자체가 바뀝니다.

---
layout: prism
heading: 통합 기울기와 완전성 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch46-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(46.2.5항): 중점 규칙의 완전성 오차가 $O(1/m^2)$가 아니라 $O(1/m)$입니다. ReLU 망은 경로 위에서 기울기가 꺾입니다.

- $m=16$에서 왼끝 규칙 0.0371, 중점 0.0086, 사다리꼴 0.0196. 같은 이름 아래 네 배의 차이입니다. 스텝 수, 구적 규칙, 기준점 셋 다 보고합니다.

- 스텝을 8에서 128로 올리면 완전성 오차가 14.1배 줄고 정답 적중률은 $-0.0011$ 변합니다. 공리를 더 잘 만족하는 것과 옳은 것은 다릅니다.

- 공리는 유일성을 주지 않습니다. 다른 경로를 쓰면 완전성이 그대로이고 답이 다릅니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 포화, 경로, 기준점"
---

<IgPathPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통합 기울기와 완전성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기준점이라는 반사실 질문</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">섀플리 값과 가치 함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위생 검사</span></p>
</div>
</div>

---
layout: prism
heading: 기준점이라는 반사실 질문 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.7rem; }
</style>

- (정의 46.3.1) [기준점(baseline)]{.hl}은 "특징이 없는 상태"를 대표하는 입력 $b$이고, 귀속은 언제나 반사실 질문 "$x$ 대신 $b$였다면 예측이 얼마나 달랐겠는가"의 답을 좌표별로 쪼갠 것입니다. 식 (46.6).

- 기준점 없는 귀속은 없습니다. 기울기$\times$입력은 $b=0$을 쓴 것입니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.8em;">

| 기준점 | 답하는 질문 | 위험 |
|---|---|---|
| 영 | 아무 신호도 없었다면 | 값이 0인 특징을 구조적으로 지운다 |
| 흐림 | 국소 구조만 없었다면 | 흐림 폭이 또 하나의 손잡이 |
| 데이터 평균 | 전형적인 영상이었다면 | 평균 자체가 데이터에 없는 영상 |
| 무작위 | 다른 영상이었다면 | 실행마다 답이 달라진다 |

</div>

- (표 46.3) 기준점을 분포에서 뽑아 평균하는 기대 기울기도 기준점을 없앤 것이 아니라 데이터 분포로 바꾼 것입니다. 식 (46.7).

---
layout: prism
heading: 기준점이라는 반사실 질문 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch46-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(46.3.5항): 지도 사이의 최소 순위 상관이 기준점을 바꾸면 0.4064, 방법을 바꾸면 0.8680. 기준점이 방법보다 지도를 크게 흔듭니다.

- 무작위 기준점 하나를 뽑는 방식은 두 번 돌린 결과의 순위 상관이 0.2758입니다.

- 정답 영역의 화소값이 기준점과 같으면 그 영역의 귀속 질량이 정확히 0입니다. $(x_i-b_i)$가 0이기 때문입니다.

- 중립적인 기준점은 없습니다. 기준점을 고르지 말고 질문을 고르고, 그 질문을 함께 적습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통합 기울기와 완전성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기준점이라는 반사실 질문</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">섀플리 값과 가치 함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위생 검사</span></p>
</div>
</div>

---
layout: prism
heading: 섀플리 값과 가치 함수 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- 특징 집합 $N=\{1,\ldots,d\}$와 가치 함수 $v:2^N\to\mathbb{R}$. (정의 46.4.1) [섀플리 값(Shapley value)]{.hl}. 식 (46.9):

$$
\phi_i(v)=\sum_{S\subseteq N\setminus\{i\}}\frac{\lvert S\rvert!\,(d-\lvert S\rvert-1)!}{d!}\big[v(S\cup\{i\})-v(S)\big]
$$

- (정리 46.4.1) 효율성, 대칭성, 더미, 가법성을 모두 만족하는 배분은 이것뿐입니다.

- 유일성은 $v$가 주어진 뒤의 이야기입니다. 딥러닝에서 $v$는 주어지지 않습니다. (정의 46.4.2) "특징을 뺀다"의 두 정의:

$$
v^{\text{주변부}}(S)=\mathbb{E}_{x'}\big[f(x_S,x'_{\bar S})\big],\qquad v^{\text{조건부}}(S)=\mathbb{E}\big[f(X)\mid X_S=x_S\big]
$$

- 앞의 것은 "모델이 그 특징을 보지 않게 하면"을, 뒤의 것은 "그 특징을 관측하지 못했다면"을 묻습니다. 계산은 $2^{d-1}$개의 부분집합이라 근사가 필요하고, 근사마다 전제가 다릅니다.

---
layout: prism
heading: 섀플리 값과 가치 함수 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch46-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(46.4.5항): $f(z)=z_0+z_2+\frac12z_3$. $z_1$의 가중치는 정확히 0이고 $z_0$과의 상관이 0.9입니다.

- 주변부: $(2.023,\ 0.000,\ 1.045,\ldots)$. 조건부: $(1.100,\ 0.900,\ 1.000,\ldots)$.

- 모델이 쓰지 않는 $z_1$에 조건부 방식이 0.900을 배분합니다. 더미 공리의 위반이 아닙니다. 조건부 가치 함수에서는 $z_1$이 더미가 아닙니다.

- 둘 다 효율성을 만족합니다. 공리로는 둘을 가릴 수 없습니다. 모델을 설명하려면 주변부, 데이터를 설명하려면 조건부입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 쓰이지 않는 특징의 몫"
---

<ShapleyCorrPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통합 기울기와 완전성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기준점이라는 반사실 질문</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">섀플리 값과 가치 함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">위생 검사</span></p>
</div>
</div>

---
layout: prism
heading: 위생 검사 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 충실성보다 앞서는 질문: 이 지도가 모델과 데이터를 보기는 합니까?

- (정의 46.8.1) [모델 무작위화 검사]{.hl}: 출력에 가까운 층부터 가중치를 다시 뽑아 가며 귀속 지도가 원본에서 얼마나 멀어지는지 잽니다. [데이터 무작위화 검사]{.hl}: 레이블을 섞어 학습한 모델의 지도와 견줍니다.

- 논리는 하나입니다. 무언가를 지웠는데 지도가 그대로라면, 그 지도는 지운 것을 보고 있지 않았습니다.

- 가중치에 둔감한 방법이 있는 이유: 역전파 마스크와 순전파 마스크의 곱이 입력의 활성 패턴을 강하게 반영합니다. 식 (46.18). 결과는 에지 검출기에 가깝습니다.

- 최소 요건입니다. 검사가 배제하는 것은 모델을 전혀 보지 않는 지도뿐입니다. 위생이 먼저이고 충실성이 다음입니다.

---
layout: prism
heading: 위생 검사 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch46-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(46.8.5항): 마지막 층 하나만 무작위화해도 기울기 계열은 순위 상관이 $-0.083$–$-0.055$로 떨어집니다.

- 유도 역전파는 $+0.611$로 남고, 전부 무작위화한 뒤에도 $+0.3555$, 레이블을 섞은 모델과는 $+0.4149$입니다. 두 검사 모두 탈락입니다.

- 그 방법이 삭제 AUC에서는 1위입니다. 충실성 점수만 보고하면 검사를 통과하지 못한 방법이 1등이 됩니다.

- 레이블을 섞은 모델에서는 다섯 방법 모두 정답 질량이 우연 수준(0.0352)으로 내려갑니다.

</div>
</div>

---
layout: prism
heading: "실험: 완전성, 기준점, 두 가치 함수"
---

<PyRunner>

```python
import numpy as np; from itertools import combinations; from math import factorial
rng = np.random.default_rng(0); dd, hh = 6, 16
W1 = rng.normal(size=(hh, dd)); c1 = rng.normal(size=hh); w2 = rng.normal(size=hh) / 4
f = lambda x: np.tanh(np.maximum(x @ W1.T + c1, 0) @ w2)
def grad(x):
    pre = x @ W1.T + c1; out = np.maximum(pre, 0) @ w2; return (1 - np.tanh(out) ** 2) * ((pre > 0) * w2) @ W1
def ig(x, b, m, rule):
    al = (np.arange(m) + (0.5 if rule == "mid" else 0.0)) / m
    return (x - b) * np.mean([grad(b + a * (x - b)) for a in al], axis=0)
x = rng.normal(size=dd) * 2; zero = np.zeros(dd); mean_b = np.full(dd, 0.5)
for m in [4, 16, 64, 256]:
    e = [abs(ig(x, zero, m, r).sum() - (f(x) - f(zero))) for r in ["left", "mid"]]
    print(f"완전성 오차, m = {m:3d}: 왼끝 규칙 {e[0]:.5f}   중점 규칙 {e[1]:.5f}")
for name, b in [("0  ", zero), ("0.5", mean_b)]: print(f"IG, 기준점 {name}:", ig(x, b, 256, "mid").round(3))
C = np.eye(4); C[0, 1] = C[1, 0] = 0.9; wt = np.array([1.0, 0.0, 1.0, 0.5]); xq = np.array([2.0, 2.0, 1.0, 0.0])
def v_marg(S): return sum(wt[i] * xq[i] for i in S)                       # 평균 0 인 참조로 갈아 끼운다
def v_cond(S):
    if not S: return 0.0
    S = list(S); return wt @ (C[:, S] @ np.linalg.solve(C[np.ix_(S, S)], xq[S]))     # 가우시안의 조건부 기댓값
def shapley(v, n=4):
    phi = np.zeros(n)
    for i in range(n):
        for k in range(n):
            for S in combinations([j for j in range(n) if j != i], k):
                phi[i] += factorial(k) * factorial(n - k - 1) / factorial(n) * (v(S + (i,)) - v(S))
    return phi
for nm, v in [("주변부", v_marg), ("조건부", v_cond)]:              # f = z0 + z2 + z3/2, z1 은 쓰이지 않고 z0 과 상관 0.9
    ph = shapley(v); print(f"{nm} 섀플리:", ph.round(3), " 합", ph.sum().round(3))
```

</PyRunner>

---
layout: prism
heading: "연습: 귀속을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 선형 모델 $f(x)=2x_1-x_2+0.5x_3$, $x=(1,2,4)$입니다. 기준점 $b=(0,0,0)$과 $b=(1,0,4)$에서 통합 기울기를 구하고 완전성을 확인하세요.

- (b) 두 특징의 게임에서 $v(\varnothing)=0$, $v(\{1\})=4$, $v(\{2\})=2$, $v(\{1,2\})=10$입니다. 섀플리 값을 구하세요.

- (c&#41; $f=z_0$이고 $z_1$은 쓰이지 않습니다. 둘의 상관이 $\rho=0.5$, 입력이 $z_0=z_1=2$, 평균이 0입니다. 조건부 가치 함수 $v(\{1\})=\rho z_1$로 두 특징의 섀플리 값을 구하세요.

- (d) 어떤 귀속 방법이 가중치를 전부 무작위화한 모델에서 원본과 순위 상관 $+0.36$을 냅니다. 삭제 AUC는 다섯 방법 가운데 1위입니다. 이 방법을 쓸 수 있습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 귀속을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 선형이면 $\mathrm{IG}_i=w_i(x_i-b_i)$입니다. $b=0$: $(2,-2,2)$, 합 2, $f(x)-f(0)=2$. $b=(1,0,4)$: $(0,-2,0)$, 합 $-2$, $f(x)-f(b)=2-4=-2$. 같은 모델, 같은 입력인데 첫 특징의 귀속이 2에서 0이 됩니다.

- (b) $\phi_1=\frac12(4-0)+\frac12(10-2)=6$, $\phi_2=\frac12(2-0)+\frac12(10-4)=4$. 합 10입니다.

- (c&#41; $\phi_0=\frac12(2-0)+\frac12(2-1)=1.5$, $\phi_1=\frac12(1-0)+\frac12(2-2)=0.5$. 쓰이지 않는 특징이 0.5를 받습니다. 주변부라면 $(2,0)$입니다.

- (d) 쓸 수 없습니다. 모델을 지웠는데 지도가 남았으므로 그 지도는 모델을 보고 있지 않습니다. 충실성 점수는 위생 검사를 통과한 뒤에만 읽습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 통합 기울기는 완전성을 만족합니다. 설명하는 것은 기준점 대비 증분이고, 공리는 유일성도 정확성도 주지 않습니다.

- 기준점은 반사실 질문입니다. 기준점을 바꾸는 것이 방법을 바꾸는 것보다 지도를 크게 흔듭니다.

- 섀플리 값의 유일성은 가치 함수가 주어진 뒤의 이야기입니다. 주변부와 조건부는 다른 질문에 답합니다.

- 귀속 방법을 쓰기 전에 위생 검사부터 합니다. 스텝 수, 구적 규칙, 기준점, 가치 함수의 정의를 함께 보고합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">16주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">적대적 강건성: 원인, 도구, 방어, 평가. 그리고 16주의 종합</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">취약성의 두 원인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위협 모델과 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적대적 학습과 절충</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 가림과 적응적 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">16주의 종합</span></p>
</div>
</div>

---
layout: prism
heading: 취약성의 두 원인 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 선형 분류기에서 $L_\infty$ 예산 $\varepsilon$이 깎는 여유는 $\varepsilon\lVert\Delta w\rVert_1$입니다(명제 48.1.1). 최적 섭동은 $\varepsilon\,\mathrm{sign}$의 꼭짓점입니다.

- (명제 48.2.1) 가중치가 좌표에 고르게 퍼져 있으면 여유 $m$을 지우는 데 필요한 예산은 식 (48.2):

$$
\varepsilon^\star=\frac{m}{\lVert\Delta w\rVert_1}=\frac{m}{\sqrt d\,\lVert\Delta w\rVert_2}\ \propto\ d^{-1/2}
$$

- 좌표마다의 작은 변화가 $d$개 쌓입니다. 문제는 어려워지지 않았는데 필요한 예산만 줄어듭니다. 고차원 선형성 가설입니다.

- 가우시안 모델 $x\sim\mathcal{N}(y\mu,I_d)$, $\mu=(\theta/\sqrt d)\mathbf{1}$: 표준 오차 $\Phi(-\theta)$는 차원과 무관하고 $\varepsilon^\star=\theta/\sqrt d$입니다. 식 (48.3). 강건 오차는 $\Phi(-(\theta-\varepsilon\sqrt d))$입니다.

- 이 가설이 설명하지 못하는 것: 서로 다른 모델 사이의 전이 가능성. 선형성만으로는 기울기 방향이 왜 정렬되는지 나오지 않습니다.

---
layout: prism
heading: 취약성의 두 원인 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch48-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 둘째 가설: 적대적 방향은 잡음이 아니라 [비강건 특징(non-robust feature)]{.hl}, 곧 예측에 쓸모 있지만 사람이 쓰지 않는 신호입니다.

- 실습(48.2.5항): 적대적으로 밀고 목표 레이블을 붙인 데이터는 사람 눈과의 일치율이 0.4928입니다. 그 데이터만으로 학습한 모델이 깨끗한 시험 집합에서 두 대조군보다 $+0.0960$ 높습니다.

- $\varepsilon^\star\sqrt d$는 $d=25$에서 1600까지 1.314–1.341에 머뭅니다.

- 두 가설은 경쟁하지 않습니다. 하나는 예산이 왜 작아도 되는지를, 다른 하나는 그 방향에 무엇이 있는지를 말합니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 차원이 예산을 줄인다"
---

<AdvDimPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">취약성의 두 원인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">위협 모델과 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적대적 학습과 절충</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 가림과 적응적 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">16주의 종합</span></p>
</div>
</div>

---
layout: prism
heading: 위협 모델과 공격
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.1rem 0.8rem; }
</style>

- [위협 모델(threat model)]{.hl}의 자리 다섯: 허용 섭동의 집합, 그 크기, 공격의 계산 예산, 공격자가 아는 것, 목표. 빈칸으로 두면 그 자리가 가장 관대하게 채워집니다.

- (정의 48.3.1) FGSM: $x'=x+\varepsilon\,\mathrm{sign}(\nabla_x\ell)$. (정의 48.3.2) PGD: 허용 집합 안에서 손실을 올리고 걸음마다 투영합니다. 선형 모델에서는 둘이 일치합니다. 둘의 간격이 비선형성의 증거입니다.

<div style="margin: 0.3rem auto 0 auto; width: 46%; font-size: 0.82em;">

| 같은 모델, $\varepsilon=0.2$ | 강건 정확도 |
|---|---|
| PGD 1걸음 | 0.4655 |
| PGD 10걸음 | 0.3425 |
| PGD 100걸음 | 0.3325 |

</div>

- (표 48.5에서) 약한 공격은 강건성을 0.1330만큼 부풀립니다.

- 같은 모델이 $L_\infty$ 0.2에서 0.3320, $L_2$ 3.2에서 0.0010, 한 화소 이동에서 0.9420입니다. 위협 모델을 밝히지 않은 강건성 주장은 틀린 것이 아니라 내용이 없습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">취약성의 두 원인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위협 모델과 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">적대적 학습과 절충</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 가림과 적응적 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">16주의 종합</span></p>
</div>
</div>

---
layout: prism
heading: 적대적 학습과 절충 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 48.4.1) [적대적 학습(adversarial training)]{.hl}은 안장점 문제를 풉니다. 식 (48.4):

$$
\min_\theta\ \mathbb{E}_{(x,y)}\Big[\max_{\delta\in\mathcal{S}}\ \ell\big(f_\theta(x+\delta),\,y\big)\Big]
$$

- 안쪽 최대화를 걸음마다 $K$회의 PGD로 근사합니다. 학습 한 걸음이 $K+1$배 비쌉니다. 13주차의 SAM과 같은 꼴이고, 섭동이 가중치가 아니라 입력에 있습니다.

- (명제 48.4.1) 강건하지만 약한 특징 하나와 약하지만 다수인 특징들로 된 데이터에서는, 표준 정확도가 높은 분류기가 다수 특징에 기대고 그 분류기의 강건 오차가 큽니다. 절충이 학습법이 아니라 데이터의 성질인 경우입니다.

- 반론: 그 명제는 특정 데이터 모델에 대한 것입니다. 실제 데이터에서 절충이 보여도 필연이라는 결론은 따라 나오지 않습니다. 표본이 부족해서일 수 있습니다.

---
layout: prism
heading: 적대적 학습과 절충 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch48-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(48.4.5항): 학습 예산을 0에서 0.3까지 올리면 깨끗한 정확도는 0.9690–0.9750에서 움직이지 않고 강건 정확도가 0.3320에서 0.8530으로 오릅니다. 이 과제에서 절충은 잡음보다 작습니다.

- (표 48.7) 걸음을 8배 준 표준 학습은 강건 정확도가 0.3320에서 0.1020으로 떨어지고, 같은 계산량의 적대적 학습은 0.8510입니다.

- 과적합은 두 방향입니다. 학습 데이터의 적대적 손실에 대한 것, 그리고 학습한 위협 모델에 대한 것.

- 한 위협 모델의 강건성이 다른 위협 모델로 옮겨간다는 보장은 없습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">취약성의 두 원인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위협 모델과 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적대적 학습과 절충</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기울기 가림과 적응적 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">16주의 종합</span></p>
</div>
</div>

---
layout: prism
heading: 기울기 가림과 적응적 공격 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 48.6.1) 방어가 결정 경계를 바꾸는 정도에 비해 입력 기울기를 훨씬 크게 망가뜨릴 때 [기울기를 가린다(gradient masking)]{.hl}고 합니다. 경로는 셋. 소실(양자화, 임계화), 확률화, 폭발·소실하는 깊은 계산.

- PGD는 실패합니다. 결정 경계는 그대로이므로 적대적 예제는 여전히 있습니다. 방어가 한 일은 찾는 방법 하나를 막은 것입니다.

- 진단 신호 셋: 입력 기울기의 크기가 0에 가깝다. 기울기를 쓰지 않는 무작위 공격이 PGD보다 강하다. $\varepsilon$을 키워도 정확도가 0으로 가지 않는다.

- [적응적 공격(adaptive attack)]{.hl}: 방어를 알고 설계한 공격. 끊긴 연산은 역전파에서만 매끄러운 근사로 바꿉니다(BPDA). 순전파는 그대로이므로 방어를 우회한 것이 아닙니다.

- 강건성 주장은 존재에 대한 주장입니다. "허용 집합 안에 오분류를 일으키는 점이 없다." 공격의 실패는 그 증거가 아닙니다.

---
layout: prism
heading: 기울기 가림과 적응적 공격 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.8rem; }
</style>

- 실습(48.6.5항): 모델 앞에 입력 양자화를 붙입니다. 방어 없는 모델은 깨끗함 0.9760, PGD($\varepsilon=0.2$) 아래 0.3227입니다.

<div style="margin: 0.3rem auto 0 auto; width: 50%; font-size: 0.84em;">

| 양자화 8단계, $\varepsilon=0.2$ | 정확도 |
|---|---|
| 깨끗함 | 0.9707 |
| PGD | 0.9707 |
| 무작위 공격 | 0.8160 |
| BPDA | 0.4253 |

</div>

- (표 48.11에서) PGD 아래의 정확도가 깨끗한 정확도와 정확히 같습니다. 입력 기울기가 부동소수점에서 0입니다. 세 신호가 모두 켜졌습니다.

- 발표된 방어 아홉 편 가운데 일곱 편이 기울기 가림에 기대었고 여섯 편이 같은 학회 주기 안에 무너졌습니다.

- 규범: 방어를 제안하는 쪽이 자기 방어를 아는 가장 강한 공격을 스스로 설계해 함께 보고합니다.

---
layout: prism
heading: "플레이그라운드: 실패한 공격과 성공한 방어는 다르다"
---

<MaskingPlay />

---
layout: prism
heading: "실험: 차원, 한 걸음 공격, 가려진 기울기"
---

<PyRunner>

```python
import numpy as np
from math import erf, sqrt
Phi = lambda t: 0.5 * (1 + erf(t / sqrt(2))); rng = np.random.default_rng(0); theta = 2.0
print("가우시안 모델 (theta = 2): 강건 정확도가 0.5 가 되는 예산과 그 값 x sqrt(d)")
for dd in [25, 100, 400, 1600]:
    n = 4000; y = rng.choice([-1.0, 1.0], size=n)
    X = y[:, None] * theta / np.sqrt(dd) + rng.normal(size=(n, dd))
    wv = np.ones(dd) / np.sqrt(dd); marg = y * (X @ wv); eps = np.linspace(0, 3 / np.sqrt(dd), 301)
    acc = np.array([(marg - e * np.abs(wv).sum() > 0).mean() for e in eps])
    es = eps[np.argmin(np.abs(acc - 0.5))]; sa = (marg > 0).mean()
    print(f"  d = {dd:4d}: 표준 정확도 {sa:.4f}  eps* = {es:.4f}  eps* sqrt(d) = {es * np.sqrt(dd):.3f}")
print(f"  이론: 표준 정확도 {Phi(theta):.4f}, eps* sqrt(d) = {theta:.3f}")
dd, n = 64, 2000; y = rng.choice([-1.0, 1.0], size=n)
X = 0.5 + y[:, None] * 0.6 / np.sqrt(dd) + 0.25 * rng.normal(size=(n, dd))
wv = np.ones(dd) / np.sqrt(dd); score = lambda Z: (Z - 0.5) @ wv
quant = lambda Z, L=8: np.round(np.clip(Z, 0, 1) * (L - 1)) / (L - 1)
acc = lambda Z: (y * score(Z) > 0).mean(); eps = 0.1
print(f"\n입력 양자화 8단계를 앞에 붙인 선형 분류기 (d = 64, eps = {eps})")
print(f"  깨끗함                          {acc(quant(X)):.4f}")
g_true = np.zeros_like(X)                                  # 반올림의 도함수는 거의 어디서나 0
print(f"  기울기 공격 (기울기가 0)        {acc(quant(X + eps * np.sign(g_true))):.4f}")
best = np.ones(n, dtype=bool)
for _ in range(20): best &= y * score(quant(X + eps * rng.choice([-1.0, 1.0], size=X.shape))) > 0
print(f"  무작위 부호 20회                {best.mean():.4f}")
g_bpda = -y[:, None] * wv[None, :]                         # 역전파에서만 양자화를 항등으로 본다 (손실의 기울기)
print(f"  BPDA                            {acc(quant(X + eps * np.sign(g_bpda))):.4f}")
print(f"  방어가 없을 때의 한 걸음 공격   {acc(X - eps * y[:, None] * np.sign(wv)):.4f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 예산과 평가"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 선형 분류기에서 여유가 $m=3$, $\lVert\Delta w\rVert_1=30$, $\lVert\Delta w\rVert_2=1.5$입니다. 여유를 지우는 $L_\infty$ 예산과 $L_2$ 예산을 구하세요.

- (b) 가우시안 모델에서 $\theta=2$입니다. $d=784$와 $d=150528$에서 $\varepsilon^\star$를 구하세요. $\sqrt{784}=28$, $\sqrt{150528}\approx388$입니다.

- (c&#41; $\theta=2$, $d=100$에서 $\varepsilon=0.1,\ 0.2,\ 0.3$의 강건 오차를 구하세요. $\Phi(-1)\approx0.16$입니다.

- (d) 어떤 방어의 정확도가 깨끗함 0.97, PGD 0.97, 무작위 공격 0.82, BPDA 0.43입니다. 이 방어의 강건 정확도로 보고할 수 있는 값은 무엇입니까? 어떤 신호가 경고였습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 예산과 평가"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $L_\infty$: $3/30=0.1$. $L_2$: $3/1.5=2$. 좌표가 많을수록 두 예산의 비가 벌어집니다.

- (b) $2/28\approx0.071$과 $2/388\approx0.0052$입니다. 문제의 난이도는 같은데 해상도가 오르면 필요한 예산이 줄어듭니다.

- (c&#41; $\Phi(-(2-1))=0.16$, $\Phi(0)=0.5$, $\Phi(1)=0.84$입니다. $\varepsilon\sqrt d$가 $\theta$를 넘는 순간 우연보다 나빠집니다.

- (d) 0.43 이하입니다. 강건 정확도는 가장 강한 공격 아래의 값이고, 더 강한 공격이 있을 수 있으므로 상한입니다. 경고는 둘. PGD의 값이 깨끗한 정확도와 같다. 기울기를 쓰지 않는 공격이 PGD보다 강하다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">취약성의 두 원인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위협 모델과 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적대적 학습과 절충</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 가림과 적응적 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">16주의 종합</span></p>
</div>
</div>

---
layout: prism
heading: "16주의 종합 (1/3): 무엇을 따라왔는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.16rem 0.8rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.82em;">

| 주 | 물은 것 | 남긴 문장 |
|---|---|---|
| 1–3 | 무엇을 최소화하고 어떻게 내려가는가 | 손실, 조건수, 잡음이 학습의 속도와 도달점을 정한다 |
| 4–6 | 깊은 망을 어떻게 학습 가능하게 하는가 | 초기화, 정규화, 잔차, 정칙화는 신호의 크기와 유효 자유도를 다스린다 |
| 7–9 | 구조와 표현은 무엇을 가정하는가 | 어텐션, 상태공간, 대조 학습은 각자의 귀납 편향이다 |
| 10–11 | 분포를 어떻게 배우는가 | ELBO와 점수 정합은 계산할 수 없는 양을 피하는 두 길이다 |
| 12–14 | 왜 일반화하는가 | 용량이 아니라 알고리즘과 데이터의 구조가 해를 고른다 |
| 15–16 | 숫자를 어떻게 읽는가 | 온도, 확률, 귀속, 강건성은 모두 가정을 적어야 뜻이 있다 |

</div>

- 같은 식이 다른 이름으로 돌아왔습니다. 능형과 조기 종료와 스펙트럼 편향. ELBO와 자유 에너지와 증거. 소프트맥스의 온도와 $\eta/B$.

---
layout: prism
heading: "16주의 종합 (2/3): 주장의 등급"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.16rem 0.8rem; }
</style>

- 이 특강에서 가장 자주 한 일은 문장의 등급을 가르는 것이었습니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.84em;">

| 등급 | 뜻 | 이 특강의 예 |
|---|---|---|
| 정리 | 가정 아래에서 증명됨 | 최소 노름 해, 최대 마진, 완전성, 적합성 예측의 포괄 |
| 유도 | 근사를 거친 계산 | 수정 손실, 유효 온도, 라플라스 근사, 크라머스 |
| 관찰 | 실험에서 반복해 보임 | 이중 하강, 안정성 가장자리, 낮은 주파수 먼저 |
| 은유 | 가정이 성립하지 않음 | SGD가 자유 에너지를 최소화한다 |

</div>

- 정리는 가정까지 함께 인용합니다. 선형, 무한 폭, 교환 가능성.

- 관찰은 대조군과 함께 읽습니다. 같은 예산의 기준선, 무작위화 검사, 교란 변수의 고정.

- 숫자는 손잡이와 함께 읽습니다. 구간 수, 기준점, 위협 모델, 스텝 수.

---
layout: prism
heading: "16주의 종합 (3/3): 다루지 않은 것"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 본 과정 32회는 책 57장 가운데 필수 절만 지났습니다. 절마다 실습 항(대개 다섯째 항)의 노트북이 있고, 슬라이드의 수치는 거기서 왔습니다.

- 심화는 모듈 A–G에 있습니다. 관심에 따라 골라 듣습니다.

- 열린 질문은 그대로 열려 있습니다. 특징 학습의 이론은 단일 인덱스 모델 밖에서 얇습니다. 비공허한 경계는 작은 모델에서만 얻었습니다. SGD의 정상 분포는 깁스 분포가 아닙니다. 조건부 포괄은 가정 없이 얻을 수 없습니다.

- 논문을 읽을 때의 세 질문으로 닫습니다. 이 주장은 어느 등급입니까? 대조군은 무엇입니까? 밝히지 않은 손잡이는 무엇입니까?

---
layout: prism
heading: B회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 고차원에서는 좌표마다의 작은 변화가 쌓여 여유를 지웁니다. 필요한 예산은 $d^{-1/2}$로 줄어듭니다. 그 방향에는 예측에 쓸모 있는 신호가 있습니다.

- 강건성 숫자는 위협 모델과 공격의 계산 예산을 함께 적어야 뜻이 있습니다.

- 적대적 학습은 안쪽 최대화를 PGD로 근사하는 안장점 문제입니다. 같은 계산량의 기준선과 비교합니다.

- 공격의 실패는 강건성의 증거가 아닙니다. 방어를 아는 공격으로 평가합니다.

- 16주 동안 수고하셨습니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
