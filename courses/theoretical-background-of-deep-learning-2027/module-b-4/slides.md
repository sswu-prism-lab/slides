---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module B4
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 B · 4주차: 추론 시간 계산, 암기와 영향 함수</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B3</span> <span style="color:#9aa0a6;">스케일링 법칙과 계산 배분</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B4</span> <span class="text-gray-900 dark:text-gray-100">추론 시간 계산 · 암기와 영향 함수</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">추론 계산을 늘리는 방법 (38.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">검증자와 best-of-n (38.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">예측되는 것과 예측되지 않는 것 (38.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">예측 가능성과 이해 (38.7절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">기억의 세 가지 정의 (39.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">롱테일과 암기의 필요성 (39.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">영향 함수의 유도 (39.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">근사가 깨지는 곳 (39.2절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 스케일링 법칙 $L=A/N^\alpha+B/D^\beta+L_\infty$는 관찰 등급의 경험적 형태입니다. 적합 방법과 점의 선택이 지수를 바꿉니다.

- 최적 배분은 $N^\star\propto C^{\beta/(\alpha+\beta)}$이고, 추론 비용 $2NT$를 넣으면 더 작은 모델 쪽으로 옮겨 갑니다.

- 반복 학습의 유효 데이터는 $U(1+R^\ast)$에서 포화하고, 중복 제거는 상수만 바꿉니다.

- 사전학습 손실은 대리 지표입니다. 손실이 내려가는 구간에서 반례 성능이 나빠졌습니다.

<div class="sub-item">

지금까지 계산은 학습 계산이었고 데이터는 집합이었습니다. 오늘 A회차는 학습이 끝난 모델에 쓰는 계산을, B회차는 개별 학습 표본 하나가 한 일을 다룹니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 학습이 끝난 모델에 계산을 더 쓰면 무엇을 얻습니까? 그 이득은 어디에서 멈추거나 뒤집힙니까?

- 스케일링 법칙은 무엇을 예측하고 무엇을 예측하지 못합니까?

- "이 모델은 학습 데이터를 외웠다"는 문장은 무엇을 재서 하는 말입니까? 암기는 나쁜 것입니까?

- 표본 하나를 뺐을 때의 변화를 다시 학습하지 않고 알 수 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">추론 계산을 늘리는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">검증자와 best-of-n</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예측되는 것과 예측되지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예측 가능성과 이해</span></p>
</div>
</div>

---
layout: prism
heading: 추론 계산을 늘리는 방법
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- 방법은 넷이고, 비용의 형태와 필요한 부품이 각각 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.8em;">

| 방법 | 내용 | 필요한 부품 |
|---|---|---|
| 표본 수 | 같은 질문에 $n$번 답하고 하나를 고릅니다. 비용이 $n$에 비례합니다. | 고르는 장치 |
| 탐색 깊이 | 부분 해를 확장하며 트리를 넓힙니다. | 중간 상태를 평가하는 장치 |
| 검증자 재순위 | 표본을 만들고 별도의 검증자로 점수를 매겨 고릅니다. | 따로 학습시킨 검증자 |
| 긴 추론 사슬 | 한 답 안에서 토큰을 더 씁니다. 비용이 길이에 비례합니다. | 없음 |

</div>

- 앞의 셋은 고르는 장치의 품질에 성능이 걸려 있습니다.

- 같은 성능에 이르는 길이 여럿입니다. 큰 모델에 표본 하나를 쓸 수도 있고 작은 모델에 표본을 여럿 쓸 수도 있습니다.

<div class="sub-item">

가로축을 학습 비용, 세로축을 추론 비용으로 두고 목표 성능을 내는 설정을 찍으면 아래쪽 껍질이 선택지입니다. 어느 점을 고를지는 계획한 추론량이 정합니다(38.2.3항과 같은 구조).

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추론 계산을 늘리는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">검증자와 best-of-n</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예측되는 것과 예측되지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예측 가능성과 이해</span></p>
</div>
</div>

---
layout: prism
heading: 검증자와 best-of-n (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.05em; }
</style>

- (정리 38.6.1, 완벽한 검증자의 상한) 한 표본이 맞을 확률이 $p$이고 표본이 독립이면, $n$개 중 적어도 하나가 맞을 확률은 식 (38.11): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
\mathrm{pass}@n=1-(1-p)^{n}
$$

<div class="sub-item">

정답 여부를 아는 검증자가 있을 때만 이 값이 달성됩니다.

</div>

- 목표 실패 확률을 $\delta$로 두면 $n=\log\delta/\log(1-p)$입니다. $\delta$를 열 배 줄일 때마다 $n$에 $\log10/|\log(1-p)|$를 더합니다. 곱이 아니라 덧셈입니다.

- 검증자의 불완전함은 두 종류이고 서로 다른 일을 합니다.

<div class="sub-item">

잡음: 검증자 점수가 참 품질과 상관 $\rho<1$을 갖습니다. 곡선이 낮아지지만 꺾이지는 않습니다.

</div>

<div class="sub-item">

속일 방향: 오답 중 일부가 검증자만 높게 평가하는 모드를 갖습니다. $n$이 커질수록 그런 표본을 뽑을 확률이 1에 가까워지므로 곡선이 꺾여 내려옵니다.

</div>

- 잡음은 이득의 크기를 줄이고, 속일 방향은 이득의 부호를 바꿉니다.

---
layout: prism
heading: 검증자와 best-of-n (2/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
.slidev-layout { font-size: 0.92em; }
</style>

- 그림 38.7: 몬테카를로로 잰 두 곡선입니다.

- 상관을 0.4까지 낮춰도 $n=256$의 정확도가 0.346으로 $n=1$의 0.153보다 높습니다.

- 오답의 2%가 검증자 점수에만 $+3$을 받으면, 잡음이 없어도 정확도가 $n=16$의 0.379를 정점으로 $n=256$에서 0.165까지 내려옵니다.

- $\rho=0.5$에서 고른 표본의 검증자 점수는 계속 오르는데 정확도는 0.231에서 0.059로 내려갑니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 상한과 달성 가능한 성능"
---

<BestOfNPlay />

---
layout: prism
heading: 검증자와 best-of-n (3/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- $\mathrm{pass}@n$은 $n$개 중 하나라도 맞은 비율입니다. 정답을 아는 오라클이 고를 때만 달성됩니다. 모델의 범위를 재는 지표입니다.

- best-of-$n$은 실제 검증자가 고른 것의 정확도입니다. 배포할 수 있는 성능입니다.

- 두 값의 격차가 검증자에 남아 있는 일의 양입니다. $\mathrm{pass}@n$이 높은데 best-of-$n$이 낮으면 모델이 아니라 검증자를 고쳐야 합니다.

- 처방: 검증 집합에서 $n$을 훑어 정점을 찾고 거기서 멈춥니다. 검증자 점수와 참 성능을 함께 그립니다. 결함이 서로 다른 검증자를 여럿 씁니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch38-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

<p style="font-size:0.75em; color:#9aa0a6; text-align:center; margin-top:0.4rem;">그림 38.8</p>

</div>
</div>

---
layout: prism
heading: "실험: 잡음과 속일 방향"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); p, trials = 0.15, 20000
def best_of(n, fool):
    ok = rng.random((trials, n)) < p                      # 표본마다 정답 여부
    score = 2.0 * ok + rng.normal(size=(trials, n))       # 잡음이 있는 검증자 점수
    if fool:                                              # 오답의 2%가 검증자 점수에만 +4를 받는다
        score += 4.0 * (~ok & (rng.random((trials, n)) < 0.02))
    return ok[np.arange(trials), score.argmax(1)].mean()
print("   n   pass@n   잡음만   속일 방향")
for n in [1, 4, 16, 64, 256]:
    print(f"{n:4d}   {1 - (1 - p)**n:.3f}    {best_of(n, False):.3f}    {best_of(n, True):.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추론 계산을 늘리는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">검증자와 best-of-n</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">예측되는 것과 예측되지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예측 가능성과 이해</span></p>
</div>
</div>

---
layout: prism
heading: 예측되는 것과 예측되지 않는 것 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.75rem; }
</style>

- 표 38.2: 38장의 요약입니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.78em;">

| 대상 | 예측되는가 | 조건 | 근거 |
|---|---|---|---|
| 사전학습 손실 | 예 | 문턱을 지난 영역, 같은 방법론 | 38.1.5항 |
| 최적 배분 $(N,D)$ | 대체로 | 지수의 추정 오차만큼 흔들림 | 38.2.5항 |
| 유효 데이터 수 | 예 | 기준 곡선을 밝히면 | 38.3.5항 |
| 품질 개선의 이득 | 부분적 | 상수인지 지수인지 구분해야 | 38.4.5항 |
| 다운스트림 과제 성능 | 아니오 | 손실과 단조가 아닐 수 있음 | 38.5.5항 |
| 특정 능력의 출현 | 아니오 | 지표와 집계가 모양을 만듦 | 36.3절 |
| 안전성 · 정렬 | 아니오 | 곡선이 없음 | 9부 |
| 환원 불가 손실 | 아니오 | 바닥까지 못 재면 식별 안 됨 | 38.1.7항 |

</div>

- 예측되는 것은 모두 평균 손실에 관한 것이고, 예측되지 않는 것은 모두 특정 행동에 관한 것입니다.

<div class="sub-item">

손실은 수많은 예측의 평균이라 매끄럽고, 특정 능력은 그 평균 안의 한 구석입니다.

</div>

---
layout: prism
heading: 예측되는 것과 예측되지 않는 것 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 소규모 실험으로 대규모를 결정하는 여섯 단계와 각 단계의 위험입니다(알고리즘 38.2).

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.76em;">

| 단계 | 할 일 | 위험 |
|---|---|---|
| 1. 격자 설계 | 모델 크기와 데이터 수를 각각 다섯 점 이상, 자릿수에 걸쳐 | $D\approx N$ 근처의 점이 적합을 오염시킵니다 |
| 2. 표면 측정 | 학습 일정과 하이퍼파라미터를 공정하게 | 큰 모델만 잘 조정하면 지수가 부풀려집니다 ($\mu$P, 35.5.5항) |
| 3. 적합 | 로그 공간, 여러 초깃값, 방법론 명시 | 세 파라미터의 식별 문제 |
| 4. 불확실성 | 시드 반복, 유보 검증 | 건너뛰면 점추정이 사실처럼 굳습니다 |
| 5. 배분 | 정리 38.2.1에 추론 계획을 넣기 | 문헌의 상수를 그대로 옮기는 것 |
| 6. 다운스트림 계획 | 부분집단과 규모를 미리 정하기 | 손실만 보면 역스케일링을 놓칩니다 |

</div>

- 미리 정한 부분집단 지표 가운데 손실과 반대로 움직이는 것이 있으면, 그 지표를 결정 기준에 넣고 원인을 진단합니다(표 38.1).

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추론 계산을 늘리는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">검증자와 best-of-n</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">예측되는 것과 예측되지 않는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">예측 가능성과 이해</span></p>
</div>
</div>

---
layout: prism
heading: 예측 가능성과 이해 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 일반화를 설명하려는 세 갈래의 현재 위치입니다(표 38.3).

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.85em;">

| 갈래 | 위치 | 설명력 | 현재 상태 |
|---|---|---|---|
| 가설 공간의 복잡도 | 33.2절 | 높음 | 무작위 레이블 실험으로 크게 손상되었습니다. PAC-Bayes만 비공허합니다. |
| 알고리즘의 편향 | 34, 35장 | 중간 | 선형·커널에서는 정리가 있고, 심층망으로의 외삽은 미완입니다. |
| 경험적 규칙성 | 38장 | 낮음 | 예측력은 가장 높고 설명력은 가장 낮습니다. |

</div>

- "예측 가능하다"가 "이해했다"는 아닙니다. 근거는 셋입니다.

<div class="sub-item">

지수를 예측할 수 없습니다. $\alpha$, $\beta$는 측정해서 얻는 값이고 구조와 데이터에서 계산되는 값이 아닙니다.

</div>

<div class="sub-item">

예측되는 것이 좁습니다. 표 38.2의 위 절반이고 모두 평균 손실입니다.

</div>

<div class="sub-item">

깨지는 곳을 사전에 모릅니다.

</div>

- 자릿수를 걸쳐 손실을 몇 퍼센트 안에서 맞히는 도구는 공학적으로 대단한 것입니다. 그 도구의 이름을 설명으로 바꿔 부르지 않습니다.

---
layout: prism
heading: 예측 가능성과 이해 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- 스케일링 법칙은 현재 방법론에 대한 경험칙입니다. 구조, 최적화, 데이터, 목적함수 가운데 하나라도 바뀌면 지수를 다시 측정합니다.

<div class="sub-item">

책의 규약: 스케일링 지수를 인용할 때 그 값을 얻은 구조, 데이터, 최적화, 적합 방법을 함께 적습니다.

</div>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.76em;">

| 등급 | 38장의 내용 |
|---|---|
| <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span> | 제약 아래 최적 배분(38.2.1), 완벽한 검증자의 상한(38.6.1), 중복이 상수만 바꾼다는 항등식(식 38.10). 주어진 함수 형태 아래에서 참입니다. |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | 완전 중복에서 정규방정식이 약분된다는 것, 되먹임 학습의 분산 $(1-1/n)^t$, 다양체 차원 논증(스케치) |
| <span style="color:#B07D00; font-weight:bold;">&#91;관찰&#93;</span> | 식 (38.1)의 함수 형태, 세 추정 절차가 다른 답을 준다는 것, 반복 이득의 포화, 역스케일링, 속일 방향이 있으면 best-of-$n$이 꺾인다는 것 |
| <span style="color:#D55E00; font-weight:bold;">&#91;은유&#93;</span> | "규모가 능력을 만든다", "데이터가 고갈된다", "스케일링이 개선되었다" |

</div>

- 38장이 6부에 더하는 방법: 예측한 것과 이해한 것을 같은 말로 부르지 않습니다.

---
layout: prism
heading: "연습: 표본 수와 검증자"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 한 표본이 맞을 확률이 $p=0.15$입니다. $\ln0.85\approx-0.1625$입니다.

- (a) $\mathrm{pass}@n$이 50%, 90%, 99%에 닿는 $n$을 구하세요. $\ln0.5\approx-0.693$, $\ln0.1\approx-2.303$입니다.

- (b) 검증자가 무작위이면 $n$을 아무리 키워도 정확도가 얼마입니까?

- (c&#41; 오답의 2%가 검증자 점수에 보너스를 받습니다. $n$개 중 그런 표본이 하나 이상 있을 확률을 적고, 그 값이 0.9가 되는 $n$을 구하세요. $\ln0.983\approx-0.01715$입니다.

- (d) (a)와 (c&#41;를 비교해 best-of-$n$을 쓸 수 있는 $n$의 범위를 말해 보세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 표본 수와 검증자"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $n=\ln(1-\text{목표})/\ln0.85$에서 4.3, 14.2, 28.3이므로 5개, 15개, 29개입니다. 90%에서 99%로 가는 데 14개를 더합니다.

- (b) 무작위로 하나를 고르는 것과 같으므로 $p=0.15$입니다.

- (c&#41; 한 표본이 그런 표본일 확률이 $0.85\times0.02=0.017$이므로 $1-0.983^{n}$입니다. 0.9가 되는 것은 $n\approx134$입니다.

- (d) $n$이 15–29개이면 상한이 90–99%에 닿고, 그때 속이는 표본이 하나 이상 있을 확률은 23–39%입니다. $n$을 100개 넘게 키우면 대부분의 묶음에 속이는 표본이 들어 있습니다.

<div class="sub-item">

정점의 위치는 검증자의 결함 크기가 정합니다. 검증 집합에서 $n$을 훑어 찾습니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.3em; }
</style>

- 추론 계산을 늘리는 방법 넷 가운데 셋은 고르는 장치의 품질에 걸려 있습니다.

- $\mathrm{pass}@n=1-(1-p)^n$은 상한입니다. 검증자의 잡음은 곡선을 낮추고, 속일 방향은 곡선을 꺾어 내립니다.

- 스케일링 법칙이 예측하는 것은 평균 손실에 관한 것이고, 특정 행동은 예측하지 못합니다.

- 예측 가능성은 이해가 아닙니다. 방법이 바뀌면 지수를 다시 잽니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 B · 4주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">암기의 정량화와 영향 함수</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">기억의 세 가지 정의</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">롱테일과 암기의 필요성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">영향 함수의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사가 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 기억의 세 가지 정의 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 6부의 앞선 장들은 집합을 다뤘습니다. 39장은 학습 표본 하나가 무엇을 했는가를 묻습니다. 데이터 선택, 오류 진단, 기여의 보상, 삭제 요청이 모두 이 질문에 걸려 있습니다.

- (정의 39.1.1) 표본 $z_i=(x_i,y_i)$의 [기억 점수(memorization score)]{.hl}, 식 (39.1):

$$
\mathrm{mem}(i)=\Pr_{\mathcal{A}}\big[\mathcal{A}(S)(x_i)=y_i\big]-\Pr_{\mathcal{A}}\big[\mathcal{A}(S\setminus\{z_i\})(x_i)=y_i\big]
$$

<div class="sub-item">

크다는 것은 그 표본을 봤을 때만 그 표본을 맞힌다는 뜻입니다. 보지 않고도 맞히면 일반화로 덮인 것이고, 봐도 못 맞히면 배우지 못한 것입니다.

</div>

- (정의 39.1.2) 학습점 $i$가 평가점 $j$에 주는 [영향(influence)]{.hl}, 식 (39.2):

$$
\mathrm{infl}(i,j)=\Pr_{\mathcal{A}}\big[\mathcal{A}(S)(x_j)=y_j\big]-\Pr_{\mathcal{A}}\big[\mathcal{A}(S\setminus\{z_i\})(x_j)=y_j\big]
$$

<div class="sub-item">

$\mathrm{mem}(i)=\mathrm{infl}(i,i)$입니다.

</div>

---
layout: prism
heading: 기억의 세 가지 정의 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- (정의 39.1.3) 생성 모델에서 학습 데이터의 문자열 $s$가 [추출 가능(extractable)]{.hl}하다는 것은, 복호 절차가 접두 문자열 $c$를 받아 $s$를 그대로 출력하는 것입니다.

- 세 정의는 서로를 함의하지 않습니다.

<div class="sub-item">

추출되지 않는데 기억 점수가 높을 수 있습니다. 분류 모델에는 추출 개념 자체가 없습니다.

</div>

<div class="sub-item">

기억 점수가 0인데 추출될 수 있습니다. 그 문자열이 데이터에 여러 번 나왔다면 하나를 지워도 여전히 나옵니다.

</div>

- 암기와 과적합은 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| | 과적합 | 암기 |
|---|---|---|
| 무엇의 성질 | 집합. 학습 손실과 시험 손실의 격차입니다. | 표본. 표본마다 하나씩 있고 $[-1,1]$의 값입니다. |
| 관계 | 과적합이 0이어도 개별 표본의 기억 점수는 클 수 있습니다. | 모든 표본의 기억 점수가 0이면 과적합이 없습니다. |

</div>

- 기억 점수는 유용한 암기와 잡음 암기를 구분하지 못합니다. 둘을 가르는 것은 영향의 부호입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기억의 세 가지 정의</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">롱테일과 암기의 필요성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">영향 함수의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사가 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 롱테일과 암기의 필요성 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- 어떤 부분모집단이 학습 집합에 한 번만 나타났다면, 그 한 표본을 외우지 않고는 그 부분모집단의 시험점을 맞힐 방법이 없습니다(그림 39.1).

<div class="sub-item">

그런 부분모집단의 총 질량이 무시할 수 없으면 암기는 선택이 아니라 요구입니다.

</div>

---
layout: prism
heading: 롱테일과 암기의 필요성 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정리 39.1.1, 단순화한 판본) 데이터 분포가 부분모집단의 혼합 $\mathcal{D}=\sum_k\pi_k\mathcal{D}_k$이고, 각 $\mathcal{D}_k$ 안에서 레이블이 $K$개 값 가운데 하나로 결정적이며 서로 다른 $k$ 사이에는 구조가 없다고 합시다. 크기 $n$의 표본에서 정확히 한 번 나타난 부분모집단의 총 질량의 기댓값을 $\tau_n$이라 하면, 모든 $i$에서 $\mathrm{mem}(i)\leq\mu$인 학습 알고리즘의 기대 오차는 식 (39.3): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
\mathrm{err}\ \geq\ \Big(1-\frac1K-\mu\Big)\tau_n-o(1)
$$

- 증명 스케치

<div class="sub-item">

한 번 나타난 부분모집단은 정보적으로 고립되어 있습니다. 그 표본 말고는 그 부분모집단의 레이블에 대한 정보가 데이터에 없습니다.

</div>

<div class="sub-item">

그 조건부 정확도가 기억 점수입니다. 대칭성 때문에 같은 부분모집단의 시험점 $j$에 대해 $\mathrm{infl}(i,j)\approx\mathrm{mem}(i)$입니다.

</div>

<div class="sub-item">

질량 $\tau_n$인 영역에서 적어도 $1-1/K-\mu$의 비율로 틀립니다.

</div>

- 어떤 알고리즘도 피할 수 없다는 진술입니다. 정칙화나 구조로 우회할 수 없습니다.

---
layout: prism
heading: 롱테일과 암기의 필요성 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 손으로 확인하는 최소 사례(39.1.4항): 확률 $1-p$로 레이블이 항상 0인 머리가 나오고, 확률 $p$로 꼬리가 나옵니다. 꼬리는 $M$개의 부분모집단이고 각각의 레이블 $b_k\in\{0,1\}$은 독립입니다.

<div class="sub-item">

표본 $n$개에서 부분모집단 $k$가 나타난 횟수는 $\mathrm{Bin}(n,p/M)$이고, $M\gg n$이면 $\lambda=np/M$의 푸아송으로 근사됩니다.

</div>

$$
R_{\mathrm{no}}=\tfrac12\,p,\qquad R_{\mathrm{mem}}=\tfrac12\,p\,e^{-\lambda},\qquad \tau_n=p\,\lambda\,e^{-\lambda}
$$

<div class="sub-item">

암기하지 않는 학습기는 꼬리에서 $b_k=1$인 절반을 틀립니다. 완전히 암기하는 학습기는 한 번이라도 본 부분모집단을 맞힙니다.

</div>

- 암기의 이득 $\frac12p(1-e^{-\lambda})$는 $\lambda$에 대해 단조 증가합니다. $\lambda=1$ 근처에서 최대가 되는 것은 정확히 한 번 나타난 부분모집단의 질량 $\tau_n$입니다.

- 데이터가 충분히 많으면 $\tau_n\to0$이고 암기로만 메울 수 있는 몫이 사라집니다. 롱테일 정리가 문제가 되는 것은 데이터가 모자란 영역입니다.

---
layout: prism
heading: "플레이그라운드: 꼬리의 질량과 암기의 이득"
---

<TailMemPlay />

---
layout: prism
heading: 기억 점수의 분포
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 39.2: 지프 지수 1.15의 부분모집단 200개, 학습 1,500개, 부분표본 모델 400개입니다.

- 기억 점수의 중앙값이 0.0064, 95% 분위가 0.7502입니다.

- 클러스터 크기와의 스피어만 상관이 $-0.8177$입니다.

- 싱글턴 표본의 영향은 같은 클러스터 시험점에 $+0.1855$, 그 밖에 $-0.00030$입니다.

- 기억 점수 상위 400개를 지우면 희소 클러스터 정확도가 0.4083에서 0.2664로 떨어집니다. 무작위 제거는 0.4066입니다.

</div>
</div>

---
layout: prism
heading: 암기는 좋은가 나쁜가
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 롱테일 데이터에서 암기는 성능의 원천입니다. 정리 39.1.1과 실습이 같은 것을 말합니다.

<div class="sub-item">

"기억을 줄이자"는 조치에서 줄어드는 기억의 대부분은 꼬리의 것입니다. 그 비용을 내는 것은 꼬리에 속한 사람들입니다(39.5절).

</div>

- 잘못된 레이블도 똑같이 외워집니다. 학습 레이블의 10%를 뒤집은 실습:

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.85em;">

| | 평균 기억 점수 | 자기 클러스터 시험점에 대한 영향 |
|---|---|---|
| 레이블이 뒤집힌 표본 | 0.2315 | $-0.0038$ |
| 희소 클러스터 표본 | 0.5567 | $+0.1551$ |

</div>

<div class="sub-item">

둘 다 외워지지만 부호가 반대입니다. 기억 점수 하나로 지울 표본을 고르면 도움이 되는 쪽을 함께 지웁니다.

</div>

- 정확한 계산의 비용, 식 (39.6): 표준오차 $\varepsilon$에 필요한 모델 수는 $M=\Omega\big(1/(\varepsilon^2\min(q,1-q))\big)$입니다. $\varepsilon=0.05$, 포함률 $q=0.6$이면 약 1,000개입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기억의 세 가지 정의</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">롱테일과 암기의 필요성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">영향 함수의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사가 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 영향 함수의 유도 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

- 재학습을 피하는 가장 오래된 방법은 미분입니다. 표본 $i$의 가중치를 $\epsilon$만큼 올립니다. $\epsilon=-1/n$이 표본 $i$를 빼는 것입니다.

$$
R(\theta)=\frac1n\sum_{k=1}^{n}\ell(z_k,\theta),\qquad R_\epsilon(\theta)=R(\theta)+\epsilon\,\ell(z_i,\theta),\qquad \hat\theta_\epsilon=\arg\min_\theta R_\epsilon(\theta)
$$

- (정리 39.2.1, 영향 함수) $R$이 $\hat\theta$ 근방에서 두 번 연속 미분 가능하고 헤시안 $H=\nabla^2_\theta R(\hat\theta)$가 양정부호이면 식 (39.9): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
\left.\frac{d\hat\theta_\epsilon}{d\epsilon}\right|_{\epsilon=0}=-H^{-1}\nabla_\theta\ell(z_i,\hat\theta)
$$

- 표본 $i$를 뺐을 때 시험점 $z_j$의 손실 변화는 $\epsilon=-1/n$을 넣은 일차 근사, 식 (39.11):

$$
\ell(z_j,\hat\theta_{-i})-\ell(z_j,\hat\theta)\approx\frac1n\,\nabla_\theta\ell(z_j,\hat\theta)^{\top}H^{-1}\nabla_\theta\ell(z_i,\hat\theta)
$$

---
layout: prism
heading: 영향 함수의 유도 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 증명: $\hat\theta_\epsilon$이 최소점이므로 일계 조건이 모든 $\epsilon$에서 성립합니다. 식 (39.12):

$$
G(\hat\theta_\epsilon,\epsilon)=\nabla_\theta R(\hat\theta_\epsilon)+\epsilon\,\nabla_\theta\ell(z_i,\hat\theta_\epsilon)=0
$$

<div class="sub-item">

$\nabla_\theta G(\hat\theta,0)=H$가 가역이므로 음함수 정리에 의해 $\epsilon\mapsto\hat\theta_\epsilon$이 $\epsilon=0$ 근방에서 미분 가능합니다.

</div>

- $\epsilon$에 대해 미분하고 $\epsilon=0$을 넣습니다:

$$
\Big[\nabla_\theta^2R(\hat\theta_\epsilon)+\epsilon\nabla_\theta^2\ell(z_i,\hat\theta_\epsilon)\Big]\frac{d\hat\theta_\epsilon}{d\epsilon}+\nabla_\theta\ell(z_i,\hat\theta_\epsilon)=0\ \Longrightarrow\ H\left.\frac{d\hat\theta_\epsilon}{d\epsilon}\right|_{0}+\nabla_\theta\ell(z_i,\hat\theta)=0
$$

- $H$가 도함수의 계수로 나타났고, 풀어내려면 역행렬이 필요합니다. $H^{-1}$은 "이 방향으로 밀면 최적점이 얼마나 움직이는가"를 재는 유연도입니다.

<div class="sub-item">

곡률이 큰 방향에서는 밀어도 덜 움직이고 평평한 방향에서는 크게 움직입니다. 평평한 방향이 영향이 큰 방향입니다(34장).

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">기억의 세 가지 정의</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">롱테일과 암기의 필요성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">영향 함수의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">근사가 깨지는 곳</span></p>
</div>
</div>

---
layout: prism
heading: 근사가 깨지는 곳 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 실제 계산은 $H$를 만들지 않고 헤시안–벡터 곱(5.4절)으로 선형계 $Hs=v$를 풉니다(공액 기울기, LiSSA). 각 단계에 가정이 하나씩 붙어 있습니다(표 39.1).

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.76em;">

| 단계 | 가정 | 깨질 때의 증상 |
|---|---|---|
| 일계 조건 $\nabla R(\hat\theta)=0$ | 최적해에 도달했다 | 조기 종료나 확률적 잔여 잡음이 있으면 편향 |
| $H\succ0$ | 목적함수가 국소 볼록 | 음의 고윳값에서 부호가 뒤집힘 |
| 일차 테일러 | $\epsilon=-1/n$이 작다 | 지렛대가 큰 표본에서 과소 추정 |
| 감쇠 $H+\lambda I$ | $\lambda$가 결과를 지배하지 않는다 | $\lambda$를 바꾸면 순위가 바뀜 |
| 노이만 급수 | $\lVert I-\hat H/s\rVert<1$ | 발산하거나 $s$에 의존하는 결과 |
| 미니배치 HVP | 배치 헤시안이 불편 추정 | 분산이 큰 방향에서 잡음 |

</div>

- 앞의 두 줄이 심층망에서 동시에 깨집니다. 확률적 최적화는 최소점에 정착하지 않고, 헤시안 스펙트럼에는 음의 고윳값이 있습니다.

<div class="sub-item">

감쇠 $\lambda I$를 더해 양정부호로 만드는 순간 계산하는 양이 식 (39.9)가 아닌 다른 양이 됩니다.

</div>

---
layout: prism
heading: 근사가 깨지는 곳 (2/3)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 39.3: 능형 회귀(학습 600, 무작위 특징 128)와 파라미터 276개의 다층 퍼셉트론입니다.

- 폐형식 제외 예측(식 39.16)과 실제 재학습의 최대 차이는 $7.1\times10^{-15}$입니다.

- 일차 근사는 순위가 맞고(스피어만 0.9994) 크기가 틀립니다. $L_1$ 상대 오차 0.2758, 지렛대 상위 10%에서 0.3549입니다.

- 다층 퍼셉트론에서는 감쇠를 $10^{-4}$에서 1까지 훑어도 스피어만이 $-0.0148$에서 0.1833 사이입니다.

</div>
</div>

---
layout: prism
heading: 근사가 깨지는 곳 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 능형 회귀에서는 제외 예측이 [모자 행렬(hat matrix)]{.hl} $\mathcal{H}=A(A^\top A+\lambda I)^{-1}A^\top$의 대각 $h_i$로 닫힌 꼴입니다. 식 (39.16):

$$
\hat y_i^{(-i)}=\frac{\hat y_i-h_iy_i}{1-h_i}
$$

- 무엇과 비교하는지 물어야 합니다. 다층 퍼셉트론 실습에서 시드만 바꿔 다시 학습했을 때 질의점 손실의 표준편차가 0.6022이고, 표본 하나를 지웠을 때의 변화폭이 0.3007입니다.

<div class="sub-item">

정답의 잡음이 재려는 신호의 두 배입니다. 이 조건의 상관 0.18은 영향 함수의 성적표라기보다 정답의 재현성에 대한 진술입니다.

</div>

- 두 해석이 경쟁합니다: 근사가 나쁘다, 정답이 잘 정의되어 있지 않다. 둘 다 참이고, 상관을 보고할 때 같은 방식으로 잰 재학습 잡음 바닥을 함께 적어야 둘을 구별할 수 있습니다.

- 감쇠는 무엇을 재는지를 정하는 손잡이입니다. $(H+\lambda I)^{-1}=\sum_k\frac{1}{\sigma_k+\lambda}u_ku_k^\top$이므로 $\lambda$가 크면 기울기 내적만 남고, 작으면 평평한 몇 방향에 대한 사영이 됩니다.

---
layout: prism
heading: "실험: 제외 재학습, 폐형식, 일차 근사"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, p, lam = 200, 40, 0.01
A = rng.normal(size=(n, p)) / np.sqrt(p); y = A @ rng.normal(size=p) + 0.3 * rng.normal(size=n)
G = A.T @ A + lam * np.eye(p); Gi = np.linalg.inv(G); th = Gi @ A.T @ y
h = np.einsum('ij,jk,ik->i', A, Gi, A); yhat = A @ th                # 모자 행렬의 대각
closed = (yhat - h * y) / (1 - h)                                     # 식 (39.16)
def loo(i): return A[i] @ np.linalg.solve(G - np.outer(A[i], A[i]), A.T @ y - A[i] * y[i])
retrain = np.array([loo(i) for i in range(n)])                        # 표본을 하나씩 빼고 다시 푼다
first = yhat - h * (y - yhat)                                         # 일차 근사: theta - G^-1 a_i r_i
d_true, d_first = retrain - yhat, first - yhat
print(f"폐형식과 재학습의 최대 차이 = {np.abs(closed - retrain).max():.1e}")
print(f"일차 근사의 L1 상대 오차    = {np.abs(d_first - d_true).sum() / np.abs(d_true).sum():.3f}")
top = h >= np.quantile(h, 0.9)
print(f"지렛대 상위 10%에서         = {np.abs(d_first - d_true)[top].sum() / np.abs(d_true)[top].sum():.3f}")
print(f"h의 평균 = {h.mean():.3f}, 최대 = {h.max():.3f}")
print("일차 근사 = (1 - h) x 참값:", np.allclose(d_first, (1 - h) * d_true))
```

</PyRunner>

---
layout: prism
heading: "연습: 꼬리의 질량과 지렛대"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $p=0.3$, $M=2000$, $n=1500$일 때 $\lambda$, $R_{\mathrm{no}}$, $R_{\mathrm{mem}}$을 구하세요. $e^{-0.225}\approx0.799$입니다.

- (b) 정확히 한 번 나타난 부분모집단의 총 질량 $\tau_n=p\lambda e^{-\lambda}$를 구하고, 식 (39.3)에서 $K=2$, $\mu=0$일 때의 하한을 $R_{\mathrm{no}}-R_{\mathrm{mem}}$과 비교하세요.

- (c&#41; 기억 점수를 표준오차 0.05로 추정하려 합니다. 포함률이 $q=0.6$이면 모델이 대략 몇 개 필요합니까?

- (d) 능형 회귀에서 표본 $i$를 뺄 때 일차 근사가 주는 파라미터 변화는 참값의 $(1-h_i)$배입니다. $h_i=0.4$인 표본에서 일차 근사는 변화를 몇 퍼센트 작게 잡습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 꼬리의 질량과 지렛대"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\lambda=1500\times0.3/2000=0.225$, $R_{\mathrm{no}}=0.15$, $R_{\mathrm{mem}}=0.15\times0.799\approx0.120$입니다.

- (b) $\tau_n=0.3\times0.225\times0.799\approx0.054$이고 하한은 $\frac12\tau_n\approx0.027$입니다. 암기의 실제 이득은 $0.15-0.120=0.030$으로 하한보다 조금 큽니다. 두 번 이상 나타난 부분모집단의 몫이 더해졌기 때문입니다.

- (c&#41; $M\approx1/(\varepsilon^2\min(q,1-q))=1/(0.0025\times0.4)=1000$개입니다.

- (d) 40% 작게 잡습니다. 참값은 일차 근사의 $1/(1-0.4)\approx1.67$배입니다.

<div class="sub-item">

셔먼–모리슨 항등식에서 $\hat\theta_{-i}=\hat\theta-G^{-1}a_i\,(y_i-\hat y_i)/(1-h_i)$이고, 일차 근사에는 분모 $1-h_i$가 없습니다. 순위는 거의 유지되고 크기가 틀리는 이유입니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 기억 점수는 그 표본을 봤을 때와 보지 않았을 때의 정확도 차이입니다. 표본의 성질이고 과적합과 다릅니다.

- 롱테일에서는 암기하지 않는 학습기의 오차가 $(1-1/K-\mu)\tau_n$ 아래로 내려가지 못합니다.

- 유용한 암기와 잡음 암기는 영향의 부호로 갈립니다.

- 영향 함수는 $-H^{-1}\nabla_\theta\ell(z_i,\hat\theta)$입니다. 일계 조건, 양정부호 헤시안, 일차 근사, 감쇠가 가정이고 심층망에서는 앞의 둘이 동시에 깨집니다.

- 강의 뒤 읽기: 38.6–38.7절, 39.1–39.2절.

- 다음 주: TracIn, datamodels, Shapley(39.3절), 데이터 삭제와 기계 망각(39.4절), 기억·일반화·프라이버시의 삼각 긴장(39.5절), 6부 마무리.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
