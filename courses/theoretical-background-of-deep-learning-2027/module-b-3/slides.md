---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module B3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 B · 3주차: 스케일링 법칙</p>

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
heading: "모듈 B 일정: 학습 동역학 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B1</span> <span style="color:#9aa0a6;">그로킹 · 창발과 단계 구조</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B2</span> <span style="color:#9aa0a6;">상호정보 · 정보 병목 · 최소 기술 길이</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B3</span> <span class="text-gray-900 dark:text-gray-100">스케일링 법칙과 계산 배분</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B4</span> <span style="color:#9aa0a6;">추론 시간 계산 · 암기와 영향 함수</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B5</span> <span style="color:#9aa0a6;">데이터 기여도와 망각 · 6부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스케일링 법칙의 형태 (38.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">적합 방법이 결론을 바꾼다 (38.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최적 계산 배분 (38.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">배분 상수의 이전 (38.2절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">데이터 제약과 반복 학습 (38.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">합성 데이터의 되먹임 (38.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">데이터 품질과 중복 (38.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">법칙이 깨지는 곳 (38.5절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 연속 입력의 결정론적 망에서 $I(X;T)$는 발산합니다. 정보 평면의 가로축은 해상도의 함수였습니다.

- 추정치의 절댓값은 해석하지 않고, 조건을 고정한 상대 비교만 했습니다.

- 예측적 부호 길이는 온라인 학습의 누적 로그 손실입니다. 데이터를 한 번만 지나는 학습이라면 학습 곡선 아래의 넓이입니다.

- 파라미터 수는 기술 길이가 아니었습니다.

<div class="sub-item">

일반화를 설명하려는 시도는 세 갈래입니다. 가설 공간의 복잡도(33장), 알고리즘의 편향(34–35장), 경험적 규칙성. 오늘이 셋째입니다. 설명력은 가장 낮고 예측력은 가장 높습니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 스케일링 법칙의 각 항은 무엇을 뜻하고, 이 식은 어느 등급입니까?

- 같은 데이터에서 지수가 달라지는 이유는 무엇입니까?

- 계산 예산이 정해졌을 때 모델을 키웁니까, 데이터를 늘립니까?

- 데이터가 유한하거나 중복되어 있으면 무엇이 달라집니까? 법칙은 어디에서 깨집니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">스케일링 법칙의 형태</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적합 방법이 결론을 바꾼다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최적 계산 배분</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배분 상수의 이전</span></p>
</div>
</div>

---
layout: prism
heading: 스케일링 법칙의 형태 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- (정의 38.1.1) 모델 크기 $N$(파라미터 수)과 데이터 수 $D$에 대한 시험 손실을 식 (38.1)로 적는 것이 [스케일링 법칙(scaling law)]{.hl}입니다:

$$
L(N,D)=\frac{A}{N^{\alpha}}+\frac{B}{D^{\beta}}+L_\infty
$$

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.8em;">

| 항 | 뜻 |
|---|---|
| $A/N^\alpha$ | 모델의 한계. 데이터가 무한해도 남는 근사 오차입니다. |
| $B/D^\beta$ | 데이터의 한계. 모델이 무한히 커도 남는 추정 오차입니다. |
| $L_\infty$ | [환원 불가 손실]{.hl}. 데이터 자체의 잡음이나 입력에 없는 정보에서 옵니다. |

</div>

- 두 항이 더해진다는 가정이 이 형태의 핵심이자 약점입니다. 먼저 보고된 꼴은 $L(N)=(N_c/N)^{\alpha_N}$이었습니다. 두 함수형의 지수를 섞어 인용하면 안 됩니다.

- 식 (38.1)은 정리가 아니라 경험적 형태입니다. <span style="color:#B07D00; font-weight:bold;">&#91;관찰&#93;</span>

---
layout: prism
heading: 스케일링 법칙의 형태 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 왜 멱법칙입니까? 가장 단순한 논증은 데이터 다양체의 차원에서 옵니다.

<div class="sub-item">

데이터가 내재 차원 $d$인 다양체 위에 놓여 있습니다. 표본 $D$개를 뿌리면 이웃 사이의 전형적 거리가 $\varepsilon\sim D^{-1/d}$입니다.

</div>

<div class="sub-item">

목표 함수가 매끄럽고 모델이 국소적으로 보간하면 오차가 $\varepsilon$의 거듭제곱입니다. 식 (38.2):

</div>

$$
L\sim\varepsilon^{c}\sim D^{-c/d}
$$

<div class="sub-item">

지수와 내재 차원의 곱이 상수입니다. 제곱오차에서 조각별 상수 보간은 $c=2$, 조각별 선형은 $c=4$입니다. 모델 크기 쪽도 $L\sim N^{-c/d}$로 같은 꼴입니다.

</div>

- 실습(38.1.5항): 최근접 이웃 회귀에서 내재 차원 $d=2,3,4,5$의 $\beta$가 0.982, 0.689, 0.507, 0.367이고, 곱 $\beta d$가 1.96, 2.07, 2.03, 1.84입니다.

- 이 논증은 스케치입니다. "모델이 국소적으로 보간한다"가 심층망에서 참인지는 확인되지 않았습니다. 실습의 검사도 심층망에 대한 검사가 아닙니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스케일링 법칙의 형태</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">적합 방법이 결론을 바꾼다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최적 계산 배분</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배분 상수의 이전</span></p>
</div>
</div>

---
layout: prism
heading: 적합 방법이 결론을 바꾼다 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 식 (38.1)을 데이터에 맞출 때 정해야 할 것이 넷이고, 넷 모두 결론에 영향을 줍니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 선택 | 내용 |
|---|---|
| 잔차 공간 | 원 공간의 제곱오차는 손실이 큰 점에 무게를 몰아 줍니다. 로그 공간은 상대 오차를 재므로 모든 규모가 같은 무게입니다. 로그 공간이 기본입니다. |
| 이상점 | 후버 손실은 큰 잔차의 영향을 줄입니다. 이 선택이 지수를 바꾼 재분석 사례가 있습니다. |
| 넣는 점 | 작은 모델이나 적은 데이터의 점은 점근 영역이 아닐 수 있습니다. $D\approx N$ 근처는 이중 하강 영역입니다(33장). |
| 초깃값과 최적화 | 세 파라미터 적합은 국소 최솟값이 여럿입니다. 여러 초깃값에서 풀어 가장 좋은 것을 취합니다. |

</div>

- 책의 규약: 스케일링 법칙을 보고할 때 잔차 공간, 손실 함수, 쓴 점의 범위, 최적화 절차를 본문에 적습니다.

<div class="sub-item">

이 넷이 없으면 지수를 재현할 수 없고, 재현할 수 없는 지수는 인용할 수 없습니다.

</div>

---
layout: prism
heading: 적합 방법이 결론을 바꾼다 (2/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
.slidev-layout { font-size: 0.92em; }
</style>

- 그림 38.1: $L_\infty=0.0225$를 알고 시작하는 실습입니다($7\times7$ 격자, 49점).

- 세 목적함수: $\alpha$가 1.383–1.419, $\beta$가 1.244–1.370.

- 큰 쪽 절반만 쓰면 $\alpha$가 1.417에서 1.973으로, $\beta$가 1.326에서 1.028로 움직입니다.

- 작은 쪽 16점으로 적합하면 구간 밖 오차가 1.119배입니다.

- 시드 다섯 번: $\alpha=1.096\pm0.217$, $\beta=1.470\pm0.492$.

</div>
</div>

---
layout: prism
heading: 적합 방법이 결론을 바꾼다 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 세 파라미터 적합에서 $L_\infty$는 대개 식별되지 않습니다. 손실이 바닥 근처까지 내려간 데이터가 있어야 식별됩니다.

<div class="sub-item">

실습: $L_\infty$를 격자에 고정하고 나머지를 다시 적합해 목적함수의 골짜기를 그립니다. 바닥까지 잰 표면에서는 골짜기의 폭이 1.1배이고, 바닥의 네 배 위에서 멈춘 표면에서는 26.8배입니다.

</div>

<div class="sub-item">

시드를 바꾼 다섯 번의 적합에서 $L_\infty$의 참값이 0.0225인데 두 번은 0이 나왔습니다.

</div>

- 적합 구간 밖의 예측에는 불확실성을 붙입니다. 권하는 보고 항목은 셋입니다(알고리즘 38.1).

<div class="sub-item">

반복 측정의 흩어짐: 시드를 바꿔 전체 절차를 다시 돌리고 지수의 표준편차를 냅니다.

</div>

<div class="sub-item">

유보 검증: 큰 쪽 점을 빼고 적합해 예측 오차를 잽니다. 작은 실험으로 큰 것을 결정하는 실제 쓰임과 구조가 같습니다.

</div>

<div class="sub-item">

파라미터의 골짜기: $L_\infty$의 프로파일을 그립니다. 평평하면 그 값을 유효숫자 세 자리로 쓰면 안 됩니다.

</div>

- $D/N$이 세 배 안쪽인 12점을 빼면 잔차가 0.0061에서 0.0024로 줍니다. 스케일링 법칙은 보간 문턱을 지난 영역의 경험칙입니다.

---
layout: prism
heading: "플레이그라운드: 환원 불가 손실과 지수"
---

<ScalingFitPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스케일링 법칙의 형태</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적합 방법이 결론을 바꾼다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최적 계산 배분</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배분 상수의 이전</span></p>
</div>
</div>

---
layout: prism
heading: 최적 계산 배분 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 계산량을 $C\approx6ND$로 근사합니다(13.12.2항). 예산 $C$가 정해졌을 때 모델과 데이터 중 어느 쪽을 키웁니까?

- (정리 38.2.1, 최적 배분) 식 (38.1)과 제약 $C=6ND$ 아래에서 손실을 최소화하는 배분은 식 (38.3): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
N^\star\propto C^{\,a},\qquad D^\star\propto C^{\,1-a},\qquad a=\frac{\beta}{\alpha+\beta}
$$

- 증명: $D=C/(6N)$을 대입하면 한 변수 문제입니다.

$$
L(N)=AN^{-\alpha}+B\Big(\frac{6N}{C}\Big)^{\beta}+L_\infty,\qquad \frac{dL}{dN}=0\ \Longrightarrow\ N^{\alpha+\beta}=\frac{\alpha A}{\beta B\,6^{\beta}}\,C^{\beta}
$$

<div class="sub-item">

두 지수의 합이 1인 것은 제약이 곱을 고정하기 때문입니다. 정류점에서 $L^{\prime\prime}(N^\star)=(\alpha+\beta)\,\alpha A\,(N^\star)^{-\alpha-2}>0$입니다.

</div>

---
layout: prism
heading: 최적 계산 배분 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.95em; }
</style>

- 정리에서 읽을 것이 셋입니다.

<div class="sub-item">

지수의 비만 중요합니다. $\alpha=\beta$이면 $a=1/2$이고 모델과 데이터를 같은 비율로 키우는 것이 최적입니다.

</div>

<div class="sub-item">

상수 $A$, $B$는 배분의 지수를 바꾸지 않고 위치만 옮깁니다. "토큰이 파라미터의 몇 배"라는 상수는 $A/B$에 달려 있고 과제마다 다릅니다.

</div>

<div class="sub-item">

이 계산은 학습 비용만 셉니다.

</div>

- 추론을 넣으면 문제가 바뀝니다. 토큰 하나의 추론 비용이 대략 $2N$이므로 $T$개의 토큰을 처리할 계획이면 식 (38.7):

$$
C_{\mathrm{tot}}(N,D)=6ND+2NT
$$

<div class="sub-item">

목표 손실을 정하고 총비용을 최소화합니다. $N$은 두 항에 모두 있고 $D$는 앞 항에만 있으므로, $T$가 클수록 $N$을 줄이고 $D$를 늘리는 쪽이 유리합니다.

</div>

- 실습(38.2.5항): $T=0$에서 $(N,D)=(647,\,1602)$이던 최적이 $T=10^8$에서 $(417,\,85354)$가 됩니다. 모델이 1.55배 작아지고 데이터가 53배 커집니다.

---
layout: prism
heading: "플레이그라운드: 예산 고정 아래의 최적 배분"
---

<AllocationPlay />

---
layout: prism
heading: 최적 계산 배분 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 20rem;" />

- $\alpha$, $\beta$를 추정하는 절차가 셋입니다(그림 38.2). 하포락선은 모델 크기별 손실–계산량 곡선의 아래쪽 껍질을 잡고, 등계산량 단면은 계산량을 고정해 $N$을 훑으며, 모수적 적합은 식 (38.1)을 전체 표면에 맞춥니다.

<div class="sub-item">

하포락선은 격자의 해상도에, 등계산량 단면은 단면마다의 점 수에, 모수적 적합은 함수 형태의 정확성에 묶입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스케일링 법칙의 형태</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적합 방법이 결론을 바꾼다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최적 계산 배분</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">배분 상수의 이전</span></p>
</div>
</div>

---
layout: prism
heading: 배분 상수의 이전 (1/2)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.93em; }
</style>

- 그림 38.3: $8\times8$ 격자의 64점에 세 절차를 걸었습니다.

- 모수적 적합: $\alpha=1.402$, $\beta=1.617$, $a=0.5356$. 수치로 찾은 최적점의 기울기는 0.5365입니다.

- 하포락선 0.5313, 등계산량 단면 0.5179, 모수적 적합 0.5356.

- 차이 0.018은 데이터가 아니라 절차가 만들었습니다.

</div>
</div>

---
layout: prism
heading: 배분 상수의 이전 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 원 문헌들의 지수 추정이 서로 달랐고, 재분석에서 또 달라졌습니다.

<div class="sub-item">

초기 연구는 모델을 크게, 데이터를 상대적으로 적게 쓰는 것이 최적이라고 보고했습니다. 뒤의 연구는 세 절차를 모두 써서 균형에 가까운 배분($a\approx1/2$)을 얻었고, 차이의 상당 부분이 학습률 일정과 적합 방법에서 왔다고 밝혔습니다.

</div>

- "토큰은 파라미터의 스무 배" 같은 상수를 그대로 옮기지 않습니다. 특정 데이터, 구조, 목적함수, 학습 일정에서 얻은 값입니다.

<div class="sub-item">

실습: 과제의 내재 차원만 2, 3, 4, 5로 바꾸면 $N^\star$의 지수가 0.361, 0.545, 0.599, 0.583이 되고, 목표 손실에서의 최적 $D/N$이 1.57부터 5.27까지 3.4배 흩어집니다.

</div>

<div class="sub-item">

$C\approx6ND$는 어텐션의 제곱 항을 무시한 근사입니다. 문맥이 길면 제약 자체가 달라집니다.

</div>

- 실무의 절차: 자기 설정에서 작은 격자를 직접 재고, 세 절차를 모두 걸어 답이 얼마나 갈리는지 봅니다. 문헌의 상수는 출발점입니다.

---
layout: prism
heading: "실험: 최적 배분과 지수의 민감도"
---

<PyRunner>

```python
import numpy as np
A, B, Linf = 406.0, 410.0, 1.69                         # 연습 38.2.1의 값 (단위는 임의)
def best(alpha, beta, C):
    N = (alpha * A / (beta * B * 6**beta) * C**beta) ** (1 / (alpha + beta))    # 식 (38.6)
    D = C / (6 * N)
    return N, D, A * N**-alpha + B * D**-beta + Linf
for alpha in [0.34, 0.30]:
    beta = 0.28
    print(f"alpha = {alpha:.2f}, beta = {beta:.2f}:  a = beta / (alpha + beta) = {beta / (alpha + beta):.4f}")
    for C in [1e21, 1e23]:
        N, D, L = best(alpha, beta, C)
        print(f"   C = {C:.0e}   N* = {N:.2e}   D* = {D:.2e}   D*/N* = {D / N:6.1f}   L = {L:.3f}")
N, D, L = best(0.34, 0.28, 1e21)                        # 수치 확인: 제약 위에서 N을 훑는다
grid = np.logspace(8, 11, 3001); Lg = A * grid**-0.34 + B * (1e21 / (6 * grid))**-0.28 + Linf
print(f"격자 탐색의 최적 N = {grid[Lg.argmin()]:.2e}  (폐형식 {N:.2e})")
```

</PyRunner>

---
layout: prism
heading: "연습: 지수 적합과 배분"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 모델 크기를 고정하고 $D=10^3,10^4,10^5,10^6$에서 손실이 $0.85,\,0.52,\,0.34,\,0.25$였습니다.

- (a) $L_\infty=0$으로 두면 $\log_{10}L$은 $-0.071,\,-0.284,\,-0.469,\,-0.602$입니다. 양 끝 두 점으로 $\beta$를 어림하세요.

- (b) $L_\infty=0.15$로 두면 $L-L_\infty$는 $0.70,\,0.37,\,0.19,\,0.10$입니다. 같은 방법으로 $\beta$를 어림하세요.

- (c&#41; 최소제곱 적합으로 $D=10^8$의 손실을 예측하면 (a)는 0.105, (b)는 0.177입니다. (a)의 예측에서 이상한 점은 무엇입니까?

- (d) $\alpha=0.34$, $\beta=0.28$일 때 식 (38.3)의 $a$를 구하세요. 예산을 100배 키우면 $N^\star$는 몇 배가 됩니까? $100^{0.45}\approx8$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 지수 적합과 배분"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) $\beta\approx(0.602-0.071)/3\approx0.18$입니다. 최소제곱 값은 0.178입니다.

- (b) $\log_{10}0.70\approx-0.155$, $\log_{10}0.10=-1$이므로 $\beta\approx0.845/3\approx0.28$입니다. 최소제곱 값은 0.283입니다.

- (c&#41; $R^2$가 0.99와 1.00으로 둘 다 높은데 지수가 1.6배, 예측이 1.7배 다릅니다. (a)의 예측 0.105는 (b)가 가정한 바닥 0.15보다 낮습니다. 네 점으로는 어느 쪽이 맞는지 가릴 수 없습니다.

- (d) $a=0.28/0.62\approx0.45$입니다. $N^\star$는 $100^{0.45}\approx8$배, $D^\star$는 $100^{0.55}\approx12.5$배가 됩니다.

<div class="sub-item">

$\alpha$를 0.30으로만 바꾸면 $C=10^{21}$에서 $N^\star$가 $1.8\times10^9$에서 $6.4\times10^9$으로 3.5배 달라지고, $D^\star/N^\star$가 50에서 4.1로 바뀝니다. 외삽할 때는 지수의 흩어짐과 $L_\infty$의 골짜기를 함께 보고합니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 스케일링 법칙 $L=A/N^\alpha+B/D^\beta+L_\infty$는 관찰 등급의 경험적 형태입니다.

- 잔차 공간, 이상점 처리, 넣는 점, 최적화 절차가 지수를 바꿉니다. 점의 선택이 목적함수보다 크게 바꿉니다.

- $L_\infty$는 손실이 바닥 근처까지 내려간 데이터가 없으면 식별되지 않습니다.

- 최적 배분은 $N^\star\propto C^{\beta/(\alpha+\beta)}$입니다. 추론 비용을 세면 더 작은 모델을 더 오래 학습시키는 쪽으로 옮겨 갑니다.

- 배분의 상수는 과제마다 다릅니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 B · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">유한한 데이터, 데이터의 질, 법칙이 깨지는 곳</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">데이터 제약과 반복 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성 데이터의 되먹임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 품질과 중복</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">법칙이 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 데이터 제약과 반복 학습 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 지금까지는 데이터를 얼마든지 구할 수 있다고 가정했습니다. 이제 고유 표본이 $U$개뿐이고 계산 예산은 그보다 큽니다. 데이터를 $R$번 되풀이해 본 표본의 총수를 $D=U\cdot R$로 만듭니다.

- 비교의 기준은 계산량입니다. 갱신 횟수를 $D/B$로 두면 반복 학습과 신선한 데이터가 같은 계산을 씁니다.

<div class="sub-item">

그렇게 하지 않으면 데이터의 효과가 아니라 학습량의 효과를 재게 됩니다.

</div>

- (정의 38.3.1) 고유 표본 $U$개를 $R$번 되풀이해 얻은 손실을 $L$이라 할 때, 같은 계산으로 신선한 데이터를 써서 $L$을 내는 데이터 수 $D_{\mathrm{eff}}(U,R)$이 [유효 데이터 수(effective data size)]{.hl}입니다.

<div class="sub-item">

기준 곡선에 되꽂아 읽는 양입니다. 어떤 기준 곡선을 썼는지 적어야 합니다.

</div>

- 감쇠를 요약하는 형태로 널리 쓰이는 것이 식 (38.8)입니다. $R\to\infty$에서 $1+R^\ast$로 포화합니다:

$$
\frac{D_{\mathrm{eff}}}{U}=1+R^\ast\Big(1-e^{-(R-1)/R^\ast}\Big)
$$

---
layout: prism
heading: 데이터 제약과 반복 학습 (2/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.93em; }
</style>

- 그림 38.4: 4차원 다양체 위의 회귀, 고유 표본 4,096개입니다.

- $R=1$에서 두 값이 같고(0.2584), $R=8$에서 0.0774 대 0.0521, $R=32$에서 0.0214 대 0.0153입니다.

- $D_{\mathrm{eff}}/D$가 $R=32$에서 0.524입니다.

- 식 (38.8)에 맞추면 $R^\ast=20.3$입니다. 반복으로 얻는 데이터의 상한이 대략 $U\times21$입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 반복 학습의 유효 데이터 수"
---

<EffectiveDataPlay />

---
layout: prism
heading: 데이터 제약과 반복 학습 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 증강과 합성 데이터는 둘 다 $D$를 늘리고 $D_{\mathrm{eff}}$를 그보다 적게 늘립니다. 얼마나 적게인지가 그 방법의 값입니다.

<div class="sub-item">

증강: 새 표본을 만들지만 원본과 강하게 묶여 있습니다. 증가분이 완전 중복(0)과 새 표본(1) 사이이고 변환의 세기가 정합니다.

</div>

<div class="sub-item">

합성 데이터: 만든 모델이 갖고 있던 정보 이상을 담을 수 없습니다. 교사가 다른 정보원(계산기, 검증기, 사람)을 썼다면 그만큼이 새 정보입니다.

</div>

- "데이터가 고갈된다"는 주장의 전제는 넷입니다.

<div class="sub-item">

유효 데이터가 아니라 명목 데이터를 셉니다. 중복을 빼면 시점이 앞당겨집니다.

</div>

<div class="sub-item">

반복의 값을 0으로 봅니다. $R^\ast\approx20$이면 고유 데이터의 스물한 배까지 쓸 수 있습니다.

</div>

<div class="sub-item">

품질 기준을 고정합니다. 현재의 배분을 외삽합니다.

</div>

- 어떤 데이터, 어떤 품질 기준, 어떤 계산 예산에 대한 주장인지 확인합니다. 하나만 바뀌어도 시점이 자릿수로 달라집니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 제약과 반복 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">합성 데이터의 되먹임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 품질과 중복</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">법칙이 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 합성 데이터의 되먹임
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 자기 표본으로 되풀이 학습하면 분포의 꼬리가 먼저 사라지고 분산이 지수로 줄어듭니다.

- 실습(38.3.5항): 세대마다 앞 세대의 표본 $n$개로 최대우도 평균과 분산을 추정하고 다시 뽑는 사슬에서 분산의 기댓값은 정확히 다음과 같습니다.

$$
\mathbb{E}\big[\sigma_t^2\big]=\Big(1-\frac{1}{n}\Big)^t
$$

<div class="sub-item">

곱셈 과정이라 분포의 꼬리가 두껍습니다. $n=50$에서 시행 60회의 산술평균은 예측의 0.59배였습니다.

</div>

- 실제 데이터를 조금만 섞어도 멈춥니다. $n=200$, 60세대에서 합성만 쓰면 분산이 0.62이고, 매 세대 5%를 섞으면 0.93, 10%면 0.97, 25%면 0.995입니다.

- 붕괴의 조건은 셋입니다: 실제 데이터가 섞이지 않고, 표본 수가 유한하고, 선별이 없습니다.

<div class="sub-item">

문제는 합성 데이터의 존재가 아니라 실제 데이터의 부재입니다.

</div>

---
layout: prism
heading: "실험: 되먹임 사슬과 실제 데이터 섞기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, T, trials = 200, 60, 4000
def chain(mix):                                   # 세대마다 최대우도 (평균, 분산)을 추정하고 다시 뽑는다
    mu, var = np.zeros(trials), np.ones(trials); k = int(mix * n)
    for _ in range(T):
        x = mu[:, None] + np.sqrt(var)[:, None] * rng.normal(size=(trials, n))
        x[:, :k] = rng.normal(size=(trials, k))   # 앞의 k개는 실제 분포 N(0, 1)에서
        mu, var = x.mean(1), x.var(1)             # var는 n으로 나눈 최대우도 추정
    return var
print(f"이론 (1 - 1/n)^T = {(1 - 1 / n) ** T:.3f}")
for mix in [0.0, 0.05, 0.10, 0.25]:
    v = chain(mix)
    print(f"실제 데이터 {mix:4.0%}:  분산의 평균 = {v.mean():.3f}   중앙값 = {np.median(v):.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 제약과 반복 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성 데이터의 되먹임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">데이터 품질과 중복</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">법칙이 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 데이터 품질과 중복 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- 데이터 큐레이션이 식 (38.1)에서 바꿀 수 있는 자리는 둘입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.85em;">

| | 상수 $B$를 줄이는 개선 | 지수 $\beta$를 키우는 개선 |
|---|---|---|
| 로그–로그 곡선 | 아래로 평행이동합니다 | 기울기가 가팔라집니다 |
| 규모에 따른 이득 | 한 번뿐입니다. $B$를 절반으로 줄이는 것은 데이터를 $2^{1/\beta}$배 늘리는 것과 같습니다. | 규모를 키울수록 커집니다 |

</div>

- 두 개선은 다른 주장입니다. 구분하려면 적어도 세 규모에서 재고 로그–로그 기울기를 비교합니다.

<div class="sub-item">

한 규모의 비교로 "스케일링이 개선되었다"고 말하는 보고는 판정할 근거가 없습니다.

</div>

- 완전히 같은 표본은 데이터가 아닙니다. 능형 회귀에서 모든 표본을 $m$번 되풀이하면 식 (38.9)에서 $m$이 약분되어 해가 정확히 같습니다:

$$
(mX^\top X+\lambda mnI)\,w=mX^\top y
$$

---
layout: prism
heading: 데이터 품질과 중복 (2/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.93em; }
</style>

- 그림 38.5: 고유 표본을 2, 4, 8번 되풀이해도 시험 손실의 변화가 $4\times10^{-13}$입니다.

- 중복률 $p=0,\,0.5,\,0.75,\,0.875$의 곡선을 명목 $D$로 그리면 흩어짐이 0.525이고, 고유 데이터 수 $(1-p)D$로 그리면 0.028입니다.

- 근사 중복 하나의 값은 흔들기 $\epsilon=0$의 0.05에서 $\epsilon=0.3$의 1.38까지 오릅니다.

</div>
</div>

---
layout: prism
heading: 데이터 품질과 중복 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 곡선이 겹친다는 것은 $L(p,D)=L(0,(1-p)D)$라는 뜻입니다. 멱법칙 영역에서 식 (38.10):

$$
L(p,D)=\underbrace{A(1-p)^{-\beta}}_{\text{바뀌는 상수}}\,D^{-\beta}+L_\infty
$$

<div class="sub-item">

중복 제거처럼 데이터 수를 다시 세는 개선은 가로 이동이고, 가로 이동은 상수의 변화입니다. 지수를 바꾸려면 데이터의 구성이 규모에 따라 달라져야 합니다.

</div>

- 데이터를 고르는 방법은 분포를 바꾸는 개입이고, 그 대가는 평균 지표에 잘 나타나지 않습니다.

<div class="sub-item">

퍼플렉시티 필터는 참조 모델이 모르는 것을, 영향 함수 기반 선택은 목표 지표에 없는 능력을 버립니다. 분류기의 편향은 예시의 선택에 붙습니다.

</div>

<div class="sub-item">

실습: 작은 참조 모델의 잔차 상위 10%를 버리면 전체 시험 손실은 거의 그대로이고, 버린 쪽에서의 손실이 크게 나빠집니다.

</div>

- 중복 제거는 네 목적(계산 효율, 기억 감소, 프라이버시, 평가 오염 방지)에서 지지됩니다. 요구하는 문턱은 서로 다르므로 어떤 유사도의 어느 문턱인지 밝혀야 합니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 제약과 반복 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">합성 데이터의 되먹임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">데이터 품질과 중복</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">법칙이 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 법칙이 깨지는 곳 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 깨짐의 유형은 넷입니다(표 38.1). 겉모습이 비슷해도 원인이 다르므로 처방도 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.85em;">

| 유형 | 겉모습 | 진단 |
|---|---|---|
| 분포 변화 | 손실과 성능이 갈라집니다 | 평가 분포를 바꿔 재 봅니다 |
| 지표 포화 | 곡선이 평평해집니다 | 연속 지표로 다시 잽니다 (36.3절) |
| 상전이 | 계단 | 성분별로 분해해 봅니다 (36.4절) |
| 데이터 오염 | 곡선이 아래로 휩니다 | $n$-그램 겹침을 셉니다 |

</div>

- 가장 곤란한 깨짐은 사전학습 손실과 다운스트림 성능의 관계가 단조가 아닌 경우입니다.

<div class="sub-item">

학습 분포의 대부분에서 성립하는 지름길이 있고 소수의 반례에서만 어긋난다고 합시다. 모델이 커지면 지름길을 더 잘 쓰므로 전체 손실은 내려가고 반례에서의 성능은 나빠집니다. 더 커지면 핵심 규칙까지 배워 되살아날 수 있습니다.

</div>

- 앞쪽 구간이 [역스케일링(inverse scaling)]{.hl}입니다. 모델이 더 잘하게 된 것과 우리가 원한 것이 어긋난 것입니다.

---
layout: prism
heading: 법칙이 깨지는 곳 (2/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
.slidev-layout { font-size: 0.92em; }
</style>

- 그림 38.6: 핵심 규칙은 앞 다섯 좌표의 패리티, 지름길은 뒤 세 좌표의 패리티이고 학습 데이터의 90%에서 일치합니다.

- 폭 2에서 32로: 사전학습 손실 0.683에서 0.408, 반례 집단 정확도 0.438에서 0.058, 다수 집단 0.562에서 0.948.

- 폭 32에서 512로: 반례 집단이 0.136으로 되살아나고 사전학습 손실은 0.794로 나빠집니다.

</div>
</div>

---
layout: prism
heading: 법칙이 깨지는 곳 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 깨짐은 데이터 분포의 성질입니다. 반례 비율이 아주 작으면 지름길이 사실상 정답이고, 크면 모델이 처음부터 핵심 규칙을 배웁니다. 역스케일링은 그 사이 구간에서만 나타납니다.

- 사전학습 손실은 대리 지표입니다. 목표 지표와의 관계를 매번 검증해야 합니다.

<div class="sub-item">

다운스트림 지표를 함께 잽니다. 부분집단으로 나눠 잽니다. 관계를 매 규모에서 확인합니다.

</div>

- 깨짐을 사후에 설명하기는 쉽고 사전에 예측하기는 어렵습니다.

<div class="sub-item">

실험을 만든 뒤에는 기제가 투명합니다. 반례 비율을 모르는 상태에서 그 구간을 예측하는 것은 다른 문제입니다.

</div>

- 실무의 처방은 예측이 아니라 감시입니다.

<div class="sub-item">

여러 지표를 동시에 그립니다. 부분집단을 미리 정해 둡니다. 외삽은 손실에 대해서만 하고 성능은 규모마다 다시 잽니다.

</div>

---
layout: prism
heading: "연습: 유효 데이터 수"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (a) 식 (38.8)에서 $R^\ast=20$입니다. $R=8$과 $R=32$에서 $D_{\mathrm{eff}}/U$와 $D_{\mathrm{eff}}/D$를 구하세요. $e^{-0.35}\approx0.705$, $e^{-1.55}\approx0.212$입니다.

- (b) 반복으로 얻을 수 있는 유효 데이터의 상한은 $U$의 몇 배입니까?

- (c&#41; 말뭉치의 10%가 완전 중복이고 15%가 근사 중복(새 표본의 0.3 값)입니다. 명목 $10^{12}$토큰의 유효 데이터 수를 추정하세요.

- (d) $\beta=0.3$일 때 (c&#41;의 차이는 손실의 환원 가능한 부분을 몇 퍼센트 바꿉니까? $0.795^{-0.3}\approx1.071$입니다.

- (e) $n=100$인 되먹임 사슬에서 분산의 기댓값이 절반이 되는 세대 수를 어림하세요. $\ln2\approx0.693$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 유효 데이터 수"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $R=8$: $1+20(1-0.705)=6.9$, $D_{\mathrm{eff}}/D=0.86$. $R=32$: $1+20(1-0.212)=16.8$, $D_{\mathrm{eff}}/D=0.52$. 실습의 측정값 0.524와 같습니다.

- (b) $1+R^\ast=21$배입니다.

- (c&#41; 온전한 75%에 근사 중복의 값 $0.15\times0.3=0.045$를 더해 $0.795\times10^{12}$토큰입니다.

- (d) 환원 가능한 손실이 $(0.795)^{-0.3}\approx1.071$배, 곧 약 7% 큽니다. 근사 중복의 값을 0.6으로 잡으면 유효 비율이 0.84이고 약 5%입니다.

- (e) $(1-1/n)^t\approx e^{-t/n}=1/2$에서 $t\approx n\ln2\approx69$세대입니다. 시간 상수가 $n$입니다.

<div class="sub-item">

근사 중복의 값을 어떻게 잡았는지에 따라 답이 달라지므로, 중복 제거의 이득을 보고할 때는 유사도와 문턱을 함께 적습니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 반복 학습의 유효 데이터 수는 $U(1+R^\ast)$에서 포화합니다. 비교할 때는 계산량을 맞춥니다.

- 되먹임 사슬의 분산은 $(1-1/n)^t$로 줄고, 실제 데이터를 조금만 섞어도 멈춥니다.

- 중복 제거는 곡선을 가로로 옮깁니다. 바뀌는 것은 상수이고 지수는 그대로입니다.

- 사전학습 손실은 대리 지표입니다. 손실이 내려가는 구간에서 반례 성능이 나빠질 수 있습니다.

- 강의 뒤 읽기: 38.1–38.5절.

- 다음 주: 추론 시간 계산의 스케일링, 예측 가능성이 주는 것(38.6–38.7절), 암기의 정량화, 영향 함수(39.1–39.2절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
