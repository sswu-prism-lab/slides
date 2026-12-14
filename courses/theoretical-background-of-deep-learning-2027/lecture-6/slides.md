---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 6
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">6주차: 정칙화, 합성곱과 순환</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span class="text-gray-900 dark:text-gray-100">정칙화, 합성곱과 순환</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">드롭아웃을 베이지안 근사로 읽기 (10.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가중치 감쇠, L2, AdamW의 분리 (10.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">조기 종료의 암묵적 정칙화 (10.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">궤적이 만드는 정칙화 (10.8절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지역성, 가중치 공유, 평행이동 등변 (11.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">등변은 어디까지 참인가 (11.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">합성곱을 어텐션의 특수 경우로 (11.8절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기울기 소실의 선형대수 (12.3절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 지난주(8.5절): 정규화 앞 가중치는 스케일 불변이고, 그 가중치에 대한 감쇠는 정칙화가 아니라 유효 학습률 $\eta/\|w\|^2$의 손잡이였습니다. A회차의 10.3절이 이것을 다시 씁니다.

- 3주차(3.4절): Adam은 기울기를 $\sqrt{\hat v}$로 나눕니다. 벌점항이 그 나눗셈 안에 있느냐 밖에 있느냐가 오늘의 AdamW입니다.

- 지난주(7.6절): 기울기 소실의 원인은 포화와 스펙트럼이었습니다. 순환망에서는 같은 행렬이 반복 곱해집니다. B회차의 끝에서 봅니다.

<div class="sub-item">

A회차로 2부가 끝납니다. B회차부터 3부 "구조"입니다. 구조는 가설 공간에 건 제약이고, 그 제약이 데이터와 맞을 때만 이득입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 드롭아웃을 켜고 여러 번 추론해 얻은 분산은 "모델이 모르는 정도"입니까?

- L2 벌점과 가중치 감쇠는 언제 같고 언제 다릅니까?

- 일찍 멈추는 것이 왜 정칙화입니까?

- 합성곱층은 선형층에 어떤 제약을 건 것이고, 그 제약은 어디까지 지켜집니까?

- 순환망이 먼 과거를 배우지 못하는 것은 기울기가 작아서입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">드롭아웃을 베이지안 근사로 읽기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가중치 감쇠, L2, AdamW</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">궤적이 만드는 정칙화</span></p>
</div>
</div>

---
layout: prism
heading: 드롭아웃을 베이지안 근사로 읽기
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch10-fig-2-3.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- [MC 드롭아웃]{.hl}: 추론에서도 드롭아웃을 켜고 $T$번 예측해 평균과 분산을 냅니다. 근사 사후분포는 $W_\ell=M_\ell\,\mathrm{diag}(z_\ell)$, $z\sim\mathrm{Bernoulli}(q_\ell)$의 이산 혼합입니다.

- 유도의 가정: 가우시안 사전분포와 L2 계수의 대응, 알려진 잡음 분산, 베르누이 근사족, 사람이 고정한 $q_\ell$, $T\to\infty$.

- 실습(그림 10.4): 데이터를 16배로 늘릴 때 예측 표준편차가 MC 드롭아웃 1.026배, 딥 앙상블 0.182배, 라플라스 0.219배($n^{-1/2}$ 예측은 0.25).

- 폭을 정하는 $q$가 학습되지 않으므로 띠의 폭이 데이터가 아니라 하이퍼파라미터로 정해집니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">드롭아웃을 베이지안 근사로 읽기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가중치 감쇠, L2, AdamW</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">궤적이 만드는 정칙화</span></p>
</div>
</div>

---
layout: prism
heading: 가중치 감쇠, L2, AdamW (1/2)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- [L2 벌점]{.hl}은 목적함수를 바꿉니다. 기울기가 $\nabla L+\lambda w$가 됩니다. [가중치 감쇠]{.hl}는 갱신 규칙을 바꿉니다. $w$에 $(1-\eta\lambda)$를 곱합니다.

- (명제 10.3.1) 모멘텀 없는 경사하강에서는 같습니다:

$$
w-\eta(\nabla L+\lambda w)=(1-\eta\lambda)w-\eta\nabla L
$$

- 기울기에 변환 $T$가 걸리면 $T(\nabla L+\lambda w)\neq T(\nabla L)+\lambda w$라서 갈립니다. 모멘텀이면 벌점이 누적되어 $\frac{1}{1-\beta}$배가 됩니다. Adam이면 식 (10.5):

$$
\begin{aligned}
\text{Adam + L2:}\quad &w\leftarrow w-\eta\,\frac{\hat m+\lambda w}{\sqrt{\hat v}+\varepsilon}\\
\text{AdamW:}\quad &w\leftarrow w-\eta\,\frac{\hat m}{\sqrt{\hat v}+\varepsilon}-\eta\lambda w
\end{aligned}
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch10-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 88%;" />

</div>
</div>

---
layout: prism
heading: 가중치 감쇠, L2, AdamW (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch10-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (예제 10.3.1) $\hat v\approx g^2$이면 한 스텝의 감쇠량의 비는 $\frac{\text{Adam+L2}}{\text{AdamW}}\approx\frac{1}{|g|}$입니다. $|g|=10^{-3}$인 좌표에서 1000배, $|g|=10$에서 0.1배.

- Adam + L2는 기울기가 작은 좌표, 곧 이미 잘 맞춰진 좌표를 가장 세게 끌어내립니다.

- 실습(그림 10.6): 최적 $\lambda$가 $3.2\times10^{-4}$(Adam + L2)에서 $3.2\times10^{-2}$(AdamW)로 두 자릿수 옮겨 갑니다. 모멘텀 0.9의 SGD에서도 두 방식이 갈립니다.

- AdamW의 감쇠 단계는 L2 벌점의 근접 연산자입니다. 설정을 옮길 때는 $\lambda$가 아니라 $\sqrt{\eta\lambda}$나 $\eta\lambda T$를 맞춥니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 벌점이 나눗셈 안에 있을 때"
---

<DecayPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">드롭아웃을 베이지안 근사로 읽기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가중치 감쇠, L2, AdamW</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">궤적이 만드는 정칙화</span></p>
</div>
</div>

---
layout: prism
heading: 조기 종료 (1/2)
---

<div style="display:grid; grid-template-columns: 1.8fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (명제 10.7.1) 최소제곱 $\frac{1}{2n}\|Xw-y\|^2$에 $w_0=0$에서 경사하강 $t$번. $X=U\Sigma V^\top$의 좌표에서. 식 (10.9):

$$
\big(V^\top w_\mathrm{GD}(t)\big)_i=\Big[1-\Big(1-\frac{\eta s_i^2}{n}\Big)^t\Big]\frac{u_i^\top y}{s_i}
$$

- 능형 회귀는. 식 (10.10):

$$
\big(V^\top w_\mathrm{ridge}(\lambda)\big)_i=\frac{s_i^2}{s_i^2+n\lambda}\cdot\frac{u_i^\top y}{s_i}
$$

- 둘 다 최소제곱 해에 [수축 인자]{.hl}를 곱합니다. $\eta s_i^2/n\ll1$에서 $\lambda\approx1/(\eta t)$이면 서로 근사합니다.

- 좌표 $i$가 절반 차는 데 $\ln2\cdot n/(\eta s_i^2)$스텝. 큰 특잇값 방향부터 학습됩니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch10-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: 조기 종료 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch10-fig-7-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 신호는 대체로 큰 특잇값 방향에 있고 잡음은 모든 방향에 퍼져 있습니다. 일찍 멈추면 신호 대 잡음 비가 나쁜 방향을 채우지 않습니다.

- 실습(그림 10.12): $s=6.0$인 방향은 0.8스텝, $s=0.05$인 방향은 11090스텝. 잡음이 있는 데이터에서 시험 오차는 $t=14$에서 최소(2.685), 끝까지 가면 7.081입니다.

- 대응은 근사입니다. 가장 가까운 능형 해의 $\lambda$가 $1/(\eta t)$의 0.46–0.83배였습니다.

- 대가: 종료 시점을 고르는 데 검증 집합이 소비됩니다. 이중 하강 영역에서는 "오르면 멈춘다"가 봉우리에서 멈추는 일이 됩니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 스텝 수와 능형 계수"
---

<ShrinkPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">드롭아웃을 베이지안 근사로 읽기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가중치 감쇠, L2, AdamW</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">조기 종료</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">궤적이 만드는 정칙화</span></p>
</div>
</div>

---
layout: prism
heading: 궤적이 만드는 정칙화
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch10-fig-8-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- [명시적 정칙화]{.hl}는 어느 점이 최소점인지를 바꾸고, [암묵적 정칙화]{.hl}는 최소점 집합 가운데 어디로 가는지를 바꿉니다.

- 실습(그림 10.13): 파라미터가 표본의 376배인 망에서 감쇠, 드롭아웃, 증강을 전부 꺼도 시험 정확도는 0.985–0.989. 같은 망이 무작위 레이블을 100% 외웁니다.

- 초기화 배율과 학습률만 바꿔도 가중치 노름이 12.5–58.1로 갈립니다.

- (정리 10.8.1) 분리 가능한 데이터에서 로지스틱 손실의 경사하강은 방향이 최대 마진 해로 갑니다. 속도는 $O(1/\log t)$, 선형 모델의 결과입니다.

</div>
</div>

---
layout: prism
heading: "실험: 감쇠량의 비, 수축 인자"
---

<PyRunner>

```python
import numpy as np
eta, lam, w = 1e-2, 0.1, 1.0
print("|g|       Adam+L2 의 감쇠량    AdamW 의 감쇠량    비 (이론 1/|g|)")
for g in [1e-3, 1e-2, 1e-1, 1.0, 3.0, 10.0]:
    v = g ** 2                                            # 둘째 모멘트가 g^2 로 수렴했다고 둔다
    a_l2 = eta * (g + lam * w) / np.sqrt(v) - eta * g / np.sqrt(v)   # 벌점이 나눗셈 안
    a_w = eta * lam * w                                              # 벌점이 나눗셈 밖
    print(f"{g:6.3f}      {a_l2:10.2e}          {a_w:8.2e}        {a_l2 / a_w:8.2f}")
beta, lamw, vel = 0.9, 0.1, 0.0
for t in range(200): vel = beta * vel + lamw              # 모멘텀 누적기에 들어간 벌점항
print(f"모멘텀 0.9 에서 벌점항의 정상 상태: {vel:.3f} = lambda w 의 {vel / lamw:.1f} 배")
s = np.array([2.0, 0.2]); eta2 = 0.2; rho = eta2 * s ** 2          # 예제 10.7.1 (1/n 인자 없음)
print("t     경사하강의 수축 인자      같은 인자를 주는 lambda      공식 1/(eta t)")
for t in [5, 50]:
    f = 1 - (1 - rho) ** t; lam_eq = s ** 2 * (1 / f - 1)
    rule = 1 / (eta2 * t)
    print(f"{t:3d}   {f[0]:.5f}  {f[1]:.4f}        {lam_eq[0]:.4f}  {lam_eq[1]:.4f}             {rule:.2f}")
rng = np.random.default_rng(0); n, p = 50, 50; sc = np.linspace(3, 0.05, p)   # 특잇값이 넓게 퍼진 설계
X = rng.normal(size=(n, p)) * sc; Xt = rng.normal(size=(2000, p)) * sc
w_true = rng.normal(size=p); y = X @ w_true + rng.normal(size=n) * 3
wg = np.zeros(p); errs = []
for t in range(3000):
    wg -= 0.02 / n * X.T @ (X @ wg - y); errs.append(np.mean((Xt @ (wg - w_true)) ** 2))
print(f"시험 오차: 최소 {min(errs):.3f} (t = {int(np.argmin(errs)) + 1}),  끝까지 가면 {errs[-1]:.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 감쇠와 수축"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $\eta=10^{-3}$, $\lambda=0.05$, $|w|=0.4$입니다. AdamW가 한 스텝에 제거하는 양은 얼마입니까? Adam + L2는 $|g|=0.01$인 좌표와 $|g|=10$인 좌표에서 각각 얼마를 제거합니까?

- (b) 모멘텀 $\beta=0.9$의 SGD에 L2 벌점을 기울기로 넣으면 정상 상태에서 벌점항은 몇 배가 됩니까?

- (c&#41; 특잇값 $s=(3,0.6,0.1)$, $\eta=0.1$($1/n$ 인자 없음)입니다. $t=10$에서 세 좌표의 수축 인자 $1-(1-\eta s_i^2)^t$를 구하세요. $0.964^{10}\approx0.693$, $0.999^{10}\approx0.990$입니다. $\lambda=1/(\eta t)$의 능형 인자 $\frac{s_i^2}{s_i^2+\lambda}$와 견주세요.

- (d) 데이터를 16배로 늘렸습니다. 인식적 불확실성이라면 표준편차는 대략 몇 배가 되어야 합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 감쇠와 수축"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) AdamW: $\eta\lambda|w|=2\times10^{-5}$. Adam + L2: $\eta\lambda|w|/|g|$이므로 $2\times10^{-3}$(100배)과 $2\times10^{-6}$(0.1배)입니다.

- (b) $\frac{1}{1-\beta}=10$배입니다. 두 방식이 갈리는 조건은 적응적 방법이 아니라 기울기가 변환되는 모든 경우입니다.

- (c&#41; $\eta s_i^2=0.9,\ 0.036,\ 0.001$이므로 인자는 $\approx1$, $0.307$, $0.010$입니다. 능형($\lambda=1$)은 $0.900$, $0.265$, $0.0099$입니다. 양 끝은 맞고 가운데와 큰 특잇값에서 모양이 다릅니다.

- (d) $1/\sqrt{16}=0.25$배입니다. 1.026배라면 그 띠는 데이터가 말해 주는 양이 아닙니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- MC 드롭아웃의 띠는 데이터를 늘려도 줄지 않습니다. 유도가 있다는 것과 그 가정이 성립한다는 것은 다릅니다.

- L2와 가중치 감쇠는 기울기가 변환되는 순간 갈립니다. AdamW는 벌점을 $\sqrt{\hat v}$의 나눗셈 밖으로 뺍니다.

- 경사하강은 큰 특잇값 방향부터 채웁니다. 조기 종료는 능형 회귀와 근사적으로 대응합니다.

- 명시적 정칙화를 모두 꺼도 일반화합니다. 남는 설명은 궤적이고, 13주차에 다시 다룹니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">6주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">합성곱과 순환의 귀납 편향</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지역성, 가중치 공유, 평행이동 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">등변은 어디까지 참인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성곱을 어텐션의 특수 경우로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 소실의 선형대수</span></p>
</div>
</div>

---
layout: prism
heading: 지역성, 가중치 공유, 평행이동 등변 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- [상호상관]{.hl} $(x\star w)[i]\triangleq\sum_jx[i+j]\,w[j]$. 프레임워크가 합성곱이라 부르는 연산은 거의 전부 이것입니다. 커널이 학습되므로 뒤집기는 흡수됩니다.

- [평행이동]{.hl} $(T_vx)[i]\triangleq x[i-v]$.

- (정리 11.1.1, 평행이동 등변성) $\mathbb{Z}$ 전체에서 정의된 신호에 대해

$$
(T_vx)\star w=T_v(x\star w)
$$

- 증명: $\sum_jx[i+j-v]\,w[j]=(x\star w)[i-v]$. 가정은 경계가 없다는 것입니다.

- 등변인 층은 "어디에 있는가"를 지우지 않은 채 "무엇이 있는가"를 계산합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch11-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 90%;" />

</div>
</div>

---
layout: prism
heading: 지역성, 가중치 공유, 평행이동 등변 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- 유한한 1차원 신호에서 합성곱층은 행렬입니다. 식 (11.2)의 $n=5$, $k=3$인 경우:

$$
A=\begin{pmatrix}w_0&w_1&w_2&0&0\\0&w_0&w_1&w_2&0\\0&0&w_0&w_1&w_2\end{pmatrix}
$$

- 선형층에 건 두 제약입니다. [희소 연결]{.hl}(지역성): 커널 폭 밖은 0. [가중치 공유]{.hl}: 0이 아닌 성분은 $k$개 값의 반복. 성분 15개, 0이 아닌 것 9개, 자유 파라미터 3개.

- (명제 11.1.2) 모든 순환 평행이동과 교환하는 선형 사상은 어떤 커널과의 순환 상호상관입니다. 가중치 공유는 평행이동 등변성과 동치입니다.

- 실습(그림 11.2): 파라미터 수를 맞춘 합성곱망은 수백 개, 완전연결망은 수천 개의 표본이 필요합니다. 화소를 순열하면 합성곱망의 이점만 사라집니다.

- 가중치 공유는 "특징의 유용성이 위치와 무관하다"는 가정입니다. 정렬된 얼굴 이미지에서는 깨집니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지역성, 가중치 공유, 평행이동 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">등변은 어디까지 참인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성곱을 어텐션의 특수 경우로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 소실의 선형대수</span></p>
</div>
</div>

---
layout: prism
heading: 등변은 어디까지 참인가
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch11-fig-7-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 깊은 분류망이 1픽셀 이동에 예측을 바꾸는 원인은 셋입니다. 다운샘플링의 앨리어싱, 패딩의 경계 효과, 비선형이 만드는 고주파.

- (예제 11.7.1) $\mathrm{ReLU}(\sin t)=\frac1\pi+\frac12\sin t-\frac2\pi\sum_m\frac{\cos2mt}{4m^2-1}$. 주파수 1의 입력이 2, 4, 6, …의 고조파를 얻고, 다음 솎기가 그것을 접습니다.

- 실습(그림 11.10): 기본 망은 1픽셀 이동에 표본의 13%에서 예측이 바뀝니다. 솎기 전에 블러를 넣으면 절반 근처로 줄어듭니다.

- 제로 패딩은 절대 위치를 누출합니다. 구조적 등변은 항등식이고 증강으로 얻는 등변은 통계적 성질입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지역성, 가중치 공유, 평행이동 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">등변은 어디까지 참인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">합성곱을 어텐션의 특수 경우로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기울기 소실의 선형대수</span></p>
</div>
</div>

---
layout: prism
heading: 합성곱을 어텐션의 특수 경우로
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch11-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 34rem;" />

- 어텐션의 최소 형태는 값들의 가중 평균 $y_i=\sum_ja_{ij}W_Vx_j$, $\sum_ja_{ij}=1$입니다. (명제 11.8.1) 가중치가 내용과 무관하게 $a_{ij}=\alpha_{j-i}$로 고정이면 $y_i=\sum_u\alpha_u(W_Vx_{i+u})$, 곧 합성곱층입니다.

- (정리 11.8.2, 진술) 상대 위치 부호화를 쓰는 다중 헤드 자기 어텐션은 헤드 수가 $k^2$ 이상이면 임의의 $k\times k$ 합성곱층을 표현합니다. 반대 방향은 안 됩니다. 합성곱의 가중치는 입력이 무엇이든 같습니다.

- 실습(그림 11.11): 국소 결합이 필요한 과제에서 한 헤드가 오프셋 $+1$에 질량의 절반 이상을 싣습니다. 모든 헤드가 그렇게 되지는 않고, 데이터가 적으면 국소화가 덜 됩니다. 제약이 약할수록 배우는 비용을 데이터로 냅니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지역성, 가중치 공유, 평행이동 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">등변은 어디까지 참인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성곱을 어텐션의 특수 경우로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기울기 소실의 선형대수</span></p>
</div>
</div>

---
layout: prism
heading: 기울기 소실의 선형대수 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 순환망에서 시각 $T$의 상태가 시각 $t$의 상태에 갖는 감도. $W_h$가 모든 인자에 공통입니다. 식 (12.2):

$$
\frac{\partial h_T}{\partial h_t}=\prod_{s=t+1}^{T}D_sW_h,\qquad D_s=\mathrm{diag}\big(\phi'(z_s)\big)
$$

- (정리 12.3.1) $\gamma\triangleq\sup|\phi'|$일 때 $\gamma\,\sigma_{\max}(W_h)<1$이면

$$
\Big\|\frac{\partial h_T}{\partial h_t}\Big\|_2\leq\big(\gamma\,\sigma_{\max}(W_h)\big)^{T-t}\to0
$$

- 선형 순환에서 스펙트럼 반경 $\rho(W_h)>1$이면 $\|W_h^{T-t}\|\geq\rho^{T-t}\to\infty$. 비선형이 끼면 폭발은 조건부입니다.

- (예제 12.3.1) 회전 $r\,R_\theta$는 $\|W_h^k\|=r^k$이고 $r=1$이면 정보가 회전하며 살아남습니다. $\big(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\big)^k=\big(\begin{smallmatrix}1&k\\0&1\end{smallmatrix}\big)$는 $\rho=1$인데 노름이 자랍니다.

---
layout: prism
heading: 기울기 소실의 선형대수 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch12-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 12.4): 초기 $\rho$를 0.5에서 1.3까지 제어하면 거리별 기울기 노름이 로그 축에서 직선으로 줄어듭니다. $\rho>1$에서도 tanh의 포화 때문에 느리게 줄어듭니다.

- 학습 가능한 의존 길이의 정점은 원시 $\rho=1$보다 조금 위입니다. 장거리 신호가 사는 곳은 유효 이득이 1 근방인 좁은 띠입니다.

- 소실은 크기가 아니라 구성비의 문제입니다. 전체 기울기는 시각별 항의 합이고, 거리 $k$의 기여가 $(\gamma\sigma_{\max})^k$로 줄어 가까운 과거가 지배합니다. 기울기 노름은 멀쩡합니다.

- 폭발은 클리핑으로 관리하고, 소실은 구조(게이팅)를 바꿔야 합니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 같은 행렬을 반복해서 곱하면"
---

<PowerPlay />

---
layout: prism
heading: "실험: 등변성의 경계, 반복 곱의 노름"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, k = 12, 3; w = rng.normal(size=k); x = rng.normal(size=n)
def corr(x, mode):                                       # 상호상관: 순환 경계 또는 제로 패딩
    xp = np.concatenate([x, x[:k - 1]]) if mode == "circ" else np.concatenate([x, np.zeros(k - 1)])
    return np.array([xp[i:i + k] @ w for i in range(len(x))])
shift = lambda v, s: np.roll(v, s)
for mode in ["circ", "zero"]:
    err = np.abs(corr(shift(x, 2), mode) - shift(corr(x, mode), 2))
    bad = np.where(err > 1e-9)[0].tolist()
    print(f"{mode}: |conv(shift x) - shift(conv x)| 의 최댓값 {err.max():.2e},  어긋난 위치 {bad}")
A = np.zeros((n - k + 1, n))
for i in range(n - k + 1): A[i, i:i + k] = w
print(f"토플리츠 행렬: 성분 {A.size}개, 0이 아닌 것 {int((A != 0).sum())}개, 자유 파라미터 {k}개, 계수 {np.linalg.matrix_rank(A)}")
t = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
spec = np.abs(np.fft.rfft(np.maximum(np.sin(t), 0))) / 2048; spec[0] /= 2
print("ReLU(sin t) 의 주파수 0..6 성분:", np.round(spec[:7], 4), " (이론: 1/pi, 1/2, 그리고 2m 에 2/(pi(4m^2-1)))")
rot = lambda r, th: r * np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
mats = {"대각 (1.1, 0.8)": np.diag([1.1, 0.8]), "회전 r = 1": rot(1.0, 0.3),
        "회전 r = 0.95": rot(0.95, 0.3), "조르당 [[1,1],[0,1]]": np.array([[1.0, 1.0], [0.0, 1.0]])}
print("행렬                    rho     sigma_max    ||W^10||    ||W^50||    ||W^100||")
for name, W in mats.items():
    rho = np.abs(np.linalg.eigvals(W)).max(); sm = np.linalg.norm(W, 2)
    ns = [np.linalg.norm(np.linalg.matrix_power(W, p), 2) for p in [10, 50, 100]]
    print(f"{name:<22s} {rho:5.2f}    {sm:6.3f}     {ns[0]:9.3g}   {ns[1]:9.3g}   {ns[2]:9.3g}")
```

</PyRunner>

---
layout: prism
heading: "연습: 제약과 반복 곱"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $32\times32$ 이미지, 입력 3채널, 출력 16채널입니다. 같은 크기의 출력을 내는 완전연결층과 $3\times3$ 합성곱층의 가중치 수를 구하세요.

- (b) $x=(0,1,2,0)$, $w=(1,-1)$, 패딩 없음입니다. $x\star w$를 구하세요. $x$를 오른쪽으로 한 칸 민 $(0,0,1,2)$에서는 어떻게 됩니까? 등변성이 성립한 부분과 깨진 부분을 짚으세요.

- (c&#41; 가중치가 $\alpha_{-1}=0.25$, $\alpha_0=0.5$, $\alpha_1=0.25$로 고정된 "어텐션"은 무엇입니까? 이것으로 "기준 토큰과 같은 값을 가진 위치의 내용을 모아라"를 한 층에 구현할 수 있습니까?

- (d) $\gamma\,\sigma_{\max}(W_h)=0.9$인 순환망에서 거리 50과 100의 기울기 기여의 상계를 구하세요. $0.9^{50}\approx5.2\times10^{-3}$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 제약과 반복 곱"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 완전연결 $(3\cdot1024)(16\cdot1024)\approx5.0\times10^7$개, 합성곱 $16\cdot3\cdot9=432$개입니다. 약 12만 배 차이입니다.

- (b) $y_i=x_i-x_{i+1}$이므로 $(-1,-1,2)$입니다. 민 입력에서는 $(0,-1,-1)$입니다. 앞의 두 값은 한 칸 밀려 나왔고, 끝의 $2$는 경계 밖으로 나가 사라졌습니다.

- (c&#41; 블러 커널의 합성곱입니다. 구현할 수 없습니다. 모아야 할 위치가 입력마다 다른데 가중치가 입력과 무관하기 때문입니다.

- (d) $5.2\times10^{-3}$과 그 제곱 $2.7\times10^{-5}$입니다. 가까운 과거의 항이 $O(1)$이면 전체 기울기 노름은 정상으로 보입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 합성곱층은 선형층에 지역성과 가중치 공유를 건 것이고, 가중치 공유는 평행이동 등변성과 동치입니다. 그 이득은 모델과 문제의 관계입니다.

- 등변은 경계에서 멀고, 솎기 격자가 허용하며, 앨리어싱이 관리되는 범위에서 참입니다.

- 고정된 상대 위치 가중치의 어텐션이 합성곱입니다. 제약을 풀수록 가설 공간이 커지고 데이터가 더 듭니다.

- 순환망에서는 같은 행렬이 반복 곱해집니다. 먼 과거의 기여는 합 안에서 묻힙니다.

- 강의 뒤 읽기: 10.2, 10.3, 10.7, 10.8절, 11.1, 11.7, 11.8절, 12.3절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

10.1, 10.4–10.6절, 11.2–11.6절, 12.1, 12.2, 12.4–12.7절은 읽기로 넘깁니다. 12.4절(게이팅)과 12.6절(어텐션의 기원)은 다음 주와 이어집니다.

</div>

- 다음 주: 어텐션과 트랜스포머. 소프트 검색, $\sqrt d$ 스케일, 위치 정보, 블록 해부를 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
