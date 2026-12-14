---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module G5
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 G · 5주차: 평가</p>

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
heading: "모듈 G 일정: 규모, 시스템, 정렬"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G1</span> <span style="color:#9aa0a6;">대규모 학습의 공학</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G2</span> <span style="color:#9aa0a6;">효율</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G3</span> <span style="color:#9aa0a6;">적응과 정렬 (1): 선호 학습과 RLHF</span></p>
  </div>
  <div>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G4</span> <span style="color:#9aa0a6;">적응과 정렬 (2): 굿하트, DPO, 정렬세</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G5</span> <span class="text-gray-900 dark:text-gray-100">평가</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G6</span> <span style="color:#9aa0a6;">배포, 위험, 문서화 · 9부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">벤치마크 오염과 과적합 (56.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">사람 평가와 LLM 심판 (56.2, 56.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">능력과 성향 (56.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">통계적으로 정직한 비교 (56.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">항목반응이론 (56.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">재현성 체크리스트 (56.7절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 지난주(55.8절): 대리 지표를 최적화 목표로 삼으면 참 목표와의 상관이 최적화 강도에 따라 약해졌습니다. 잡음의 최댓값은 $\sigma\sqrt{2\ln n}$으로 자랐습니다.

- 지난주(55.7절): 판정 모델과 사람의 일치도는 판정자의 편향에 반응하지 않았습니다. 55.11절: 정렬이 가르친 형식으로 재면 세금의 3분의 1이 감춰졌습니다.

- 1주차(53.8절): 시드를 고정해도 축약 순서만으로 파라미터가 갈렸습니다.

- 4.5절: 검증 집합을 보고 고른 값은 검증 집합에 과적합합니다. 모듈 F(52.1절): 학습에서 본 표본은 손실이 낮았습니다.

<div class="sub-item">

오늘은 측정 자체를 계기로 취급합니다. 벤치마크, 사람, 심판 모델, 오차 막대, 문항이 각각 무엇을 재고 있는지 눈금을 확인합니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 학습 말뭉치에 시험 문항이 없다는 것을 확인하면 오염이 없는 것입니까?

- 리더보드 1위는 가장 좋은 방법입니까?

- 모델이 어떤 문제를 틀렸을 때 "그것을 못한다"고 말할 수 있습니까?

- 정확도 $0.712\pm0.004$에서 뒤의 수는 무엇의 오차입니까?

- 문항이 많은 벤치마크가 좋은 벤치마크입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">벤치마크 오염과 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사람 평가와 LLM 심판</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">능력과 성향</span></p>
</div>
</div>

---
layout: prism
heading: 벤치마크 오염 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 56.1.1) 직접 오염: 문항이 문자열 그대로 학습 말뭉치에 있습니다. 간접 오염: 변형, 번역, 해설의 형태로 있습니다. 프로토콜 오염: 말뭉치에는 없지만 모델 선택에 쓰였습니다.

- 점수를 보고 다음 실험을 정하는 순간 평가 집합의 정보가 모델로 흘러 들어갑니다. 이 경로는 말뭉치를 검사해도 보이지 않습니다.

- 실습: 변형 강도 0.8에서 $n$-그램 탐지율은 0.000인데 성능 이득의 절반 안팎이 남습니다(표 56.3). 손실 기반 탐지는 같은 설정에서 AUC 0.795입니다.

- 오염의 존재는 문항 하나로 증명되고, 부재는 전칭 명제라 증명할 수 없습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "벤치마크 오염 (2/2): 재사용의 대가"
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.7rem; }
</style>

- 데이터가 새지 않아도, 참 정확도가 모두 $p$인 후보 $m$개 가운데 최선을 보고하면 그 값은 $p$보다 큽니다. (명제 56.1.1) 확률 $1-\delta$ 이상의 상한 식 (56.1)과 극단값 근사 식 (56.2):

$$
\max_{i\leq m}\big|\hat p_i-p_i\big|\leq\sqrt{\frac{\log(2m/\delta)}{2n}},\qquad
\mathbb{E}\big[\max_i\hat p_i\big]-p\approx\sqrt{\tfrac{p(1-p)}{n}}\sqrt{2\log m}
$$

<div style="margin: 0.3rem auto 0 auto; width: 60%; font-size: 0.83em;">

| 후보 수 $m$ | 실측 편향 | 식 (56.1) | 식 (56.2) |
|---|---|---|---|
| 10 | +0.0113 | 0.0547 | 0.0324 |
| 100 | +0.0259 | 0.0644 | 0.0458 |
| 1000 | +0.0375 | 0.0728 | 0.0561 |

</div>

- (표 56.2, $n=1000$, $p=0.65$) 시험 집합을 두 배로 키워도 편향은 $\sqrt2$배만 줄어듭니다. 분야 전체로는 $m$이 수천에서 수만입니다.

- 공개 정적, 비공개, 동적 평가 집합 가운데 오염 저항과 재현 가능성을 함께 주는 방식은 없습니다.

---
layout: prism
heading: "플레이그라운드: 최선을 골라 보고하면"
---

<WinnersCursePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">벤치마크 오염과 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">사람 평가와 LLM 심판</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">능력과 성향</span></p>
</div>
</div>

---
layout: prism
heading: 사람 평가
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 필요한 주석 수는 차이의 제곱에 반비례합니다(식 56.4). 승률 0.50 대 0.55를 가르려면 783쌍, 0.52는 4903쌍, 0.51은 19620쌍입니다. 200쌍은 0.60 이상의 차이만 검출합니다.

- 일관성과 위치 선호는 독립된 축입니다(표 56.8). 잡음만 키우면 일관성이 0.624에서 0.509로 떨어지고 위치 선호는 0.500에 머뭅니다.

- 순서를 섞으면 위치 편향은 지워집니다. 잡음이 승률을 0.5 쪽으로 끌어당기는 축소는 남습니다.

- (명제 56.2.1) 공통 편향은 다수결로 지워지지 않습니다. 같은 데이터에 주석자 집단을 바꾸면 A의 승률이 0.2537, 0.3744, 0.5387로 갈리고 결론이 뒤집힙니다.

</div>
</div>

---
layout: prism
heading: LLM 심판 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 심판 모델을 쓸 때의 세 가지 암묵적 가정(56.4.1항): 심판이 사람과 같은 것을 잰다(정렬). 심판의 오차가 피심판 모델의 성질과 상관없다(독립). 제시 방식이 판정을 바꾸지 않는다(안정). 셋 다 검증할 수 있고 셋 다 자주 거짓입니다.

- 되풀이 보고된 편향: 위치(먼저 제시된 쪽), 길이(긴 답), 자기 계열 선호 등입니다. 편향은 로짓 위에서 더해집니다.

- (명제 56.4.1) 선택 확률이 $\sigma(z_i+c\,s_i)$이고 $s_i=\pm1$이 제시 순서이면 식 (56.7):

$$
\tfrac12\Big(\sigma^{-1}\big(\Pr[A\mid s=+1]\big)-\sigma^{-1}\big(\Pr[A\mid s=-1]\big)\Big)=c
$$

- 두 순서의 로짓 평균은 $z_i$이고 $c$에 의존하지 않습니다. 순서 무작위화가 지우는 것은 위치 편향뿐입니다. 길이와 자기 계열 선호는 그대로 남습니다.

- 최소 요건 셋: 순서를 바꿔 다시 묻는다. 길이를 통제한다. 다른 계열의 심판으로 반복해 두 값을 나란히 보고한다.

---
layout: prism
heading: LLM 심판 (2/2)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(표 56.12): 모델 B가 참으로 낫고(A의 참 승률 0.2683) A가 더 길며 심판과 같은 계열입니다. A의 승률이 그대로 0.8075, 순서 무작위화 0.6558, 길이 통제 0.6133, 다른 계열 심판까지 0.3923입니다.

- 통제를 하나만 걸어서는 결론이 바뀌지 않습니다. 순서 무작위화와 다른 계열 심판은 각각 빠지면 결론이 뒤집힌 채 남습니다.

- 사람과의 일치율: 편향 없는 주석과 0.4475, 심판과 같은 편향을 가진 주석과 0.6008입니다. 일치율이 높다는 것이 심판의 타당성을 뜻하지 않습니다.

- 심판 순위표가 개발의 목표가 되면 굿하트 구조가 생깁니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 통제를 하나씩 걸기"
---

<JudgeBiasPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">벤치마크 오염과 과적합</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사람 평가와 LLM 심판</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">능력과 성향</span></p>
</div>
</div>

---
layout: prism
heading: 능력과 성향 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 56.3.1) 과제 $T$를 묻는 형식의 집합 $\mathcal{F}$와 표준 형식 $f_0$에 대해 식 (56.6):

$$
\mathrm{cap}_\mathcal{F}=\max_{f\in\mathcal{F}}\mathrm{acc}(M,f,T),\quad \mathrm{prop}=\mathrm{acc}(M,f_0,T)
$$

- 능력은 시도한 형식 집합에 대한 양입니다. $\mathcal{F}$를 키우면 오르고 내려가지 않습니다.

- (정리 56.3.1) $\mathcal{F}_1\subseteq\mathcal{F}_2$이면 $\mathrm{cap}_{\mathcal{F}_1}\leq\mathrm{cap}_{\mathcal{F}_2}$입니다. 어떤 형식 집합에서 얻은 값도 참 능력의 하한입니다.

- "이 모델은 X를 한다"는 형식 하나로 증명되고, "못한다"는 어떤 유한한 실험으로도 증명되지 않습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 능력과 성향 (2/2)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 본 적 없는 감싸기 토큰으로 바꾸는 것은 영향이 없고, 같은 토큰의 자리를 옮기면 전부 무너집니다. "형식에 민감하다"는 말은 너무 성깁니다.

- 그 형식을 학습에서 본 비율이 0.01이면 정확도 0.780, 0.10이면 1.000입니다. 모델 쌍의 66.7%가 형식에 따라 대소가 갈립니다.

- 형식 하나로 잰 값의 평균은 0.607, 여섯을 시도해 최선을 취하면 0.917입니다.

- 공정한 비교는 각 모델에 대해 독립적으로 형식을 탐색하고 각자의 최선을 견주되, 탐색 예산을 양쪽에 같게 주는 것입니다.

<div class="sub-item">

원하는 것: 능력 / 대리 지표: 표준 형식 정확도 / 잰 격차: 0.607 대 0.917(56.3.5항)

</div>

</div>
</div>

---
layout: prism
heading: "실험: 순서를 바꿔 위치 편향 되찾기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 4000
sig = lambda z: 1 / (1 + np.exp(-z)); logit = lambda p: np.log(p / (1 - p))
z = rng.normal(-0.6, 1.0, size=n)                                 # 항목별 참 품질 차 (A - B). B 가 평균적으로 낫다
print(f"참 승률 (A): {np.mean(z > 0):.3f}")
print("심은 편향 c   A 먼저   A 나중   두 순서 평균   식 (56.7)로 되찾은 c")
for c in [0.0, 0.3, 0.6, 1.2]:
    first = rng.random(n) < sig(z + c)                            # A 를 먼저 보였을 때 A 를 고름
    second = rng.random(n) < sig(z - c)                           # A 를 나중에 보였을 때 A 를 고름
    w1, w2 = first.mean(), second.mean()
    print(f"{c:8.1f}   {w1:7.3f}  {w2:7.3f}   {(w1 + w2) / 2:9.3f}   {0.5 * (logit(w1) - logit(w2)):12.3f}")
print("한 방향으로만 물으면 편향이 그대로 승률에 들어갑니다. 두 순서를 평균하면 c 가 지워집니다.")
print("되찾은 c 는 조금 작습니다. 항목마다 다른 품질 차를 평균한 뒤 로짓을 취했기 때문입니다.")
print("평균한 승률도 참 승률과 다릅니다. 심판의 잡음이 승률을 0.5 쪽으로 끌어당깁니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 측정의 눈금"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 문항 500개, 참 정확도가 모두 0.70인 후보 50개 가운데 최선을 보고합니다. 식 (56.1)의 상한($\delta=0.05$)과 식 (56.2)의 근사는 각각 얼마입니까? $\ln2000\approx7.60$, $\sqrt{2\ln50}\approx2.80$입니다.

- (b) 승률 0.50 대 0.60을 유의수준 0.05, 검정력 0.8로 가르는 데 필요한 주석 수를 식 (56.4)로 구하세요. $z_{0.975}=1.96$, $z_{0.8}=0.84$, $\sqrt{0.24}\approx0.49$입니다.

- (c&#41; 심판이 A를 먼저 보이면 A의 승률이 0.70, 나중에 보이면 0.45입니다. 위치 편향 $c$와 편향을 지운 승률을 구하세요. $\mathrm{logit}(0.70)\approx0.85$, $\mathrm{logit}(0.45)\approx-0.20$입니다.

- (d) "이 모델은 이 과제를 하지 못한다"는 주장에 반드시 붙어야 하는 것은 무엇입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 측정의 눈금"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 상한: $\sqrt{7.60/1000}\approx0.087$. 근사: $\sqrt{0.21/500}\times2.80\approx0.0205\times2.80\approx0.057$. 보고된 0.757은 참값 0.70과 구별되지 않습니다(연습 56.1.1의 설정).

- (b) $(1.96\times0.5+0.84\times0.49)^2/0.1^2=(0.98+0.41)^2/0.01\approx194$쌍입니다. 200쌍짜리 사람 평가가 검출하는 것은 이 크기의 차이부터입니다.

- (c&#41; $c=\tfrac12(0.85+0.20)=0.525$. 로짓 평균은 $\tfrac12(0.85-0.20)=0.325$이고 승률로 0.58입니다. 한 방향으로만 물었다면 0.70이나 0.45를 보고했을 것입니다.

- (d) 시도한 형식의 목록입니다. 능력의 추정은 하한이므로, 목록이 없으면 그 주장은 반증 가능한 형태가 아닙니다. 형식을 시험 집합으로 골랐는지도 밝힙니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 오염은 데이터의 경로와 결정의 경로로 들어옵니다. 뒤의 것은 말뭉치를 검사해도 보이지 않고, 후보 수의 로그의 제곱근으로 자랍니다.

- 사람 평가와 심판 모델은 편향과 분산이 있는 계기입니다. 일치도는 편향을 진단하지 못합니다. 통제는 하나씩이 아니라 함께 걸어야 결론이 정해집니다.

- 능력의 추정은 하한입니다. 형식 하나로 잰 값은 능력을 낮게 봅니다.

<div class="sub-item">

원하는 것: 사람의 선호 / 대리 지표: 심판 모델 승률 / 잰 격차: 통제 전 0.808, 셋을 다 걸면 0.392, 참값 0.268(56.4.5항)

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 G · 5주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">통계적 비교, 항목반응이론, 재현성 체크리스트</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">통계적으로 정직한 비교</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">항목반응이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재현성 체크리스트</span></p>
</div>
</div>

---
layout: prism
heading: 통계적으로 정직한 비교 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 오차 막대의 무작위성은 세 층입니다(56.5.1항). 층 1: 시험 문항의 표집. 층 2: 시드와 초기화. 층 3: 학습 데이터의 표집. 논문의 오차 막대는 대개 가장 안쪽만 잡습니다.

- $n=2000$, $p=0.700$, 시드 간 표준편차 0.010이면 층 1만 0.0105, 층 2만 0.0100, 둘 다 0.0143입니다. 표기에는 무엇의 오차인지를 붙입니다.

- (명제 56.5.1) 참 정확도가 모두 $p$인 방법 $m$개의 1위는 식 (56.8):

$$
\mathbb{E}\big[\max_i\hat p_i\big]\approx p+\sigma\sqrt{2\log m}
$$

- 방법 100개이면 1위가 +0.0254만큼 부풀고(표 56.14), 다시 재면 내려옵니다. 순위표 1위의 값은 성능 추정치가 아니라 최댓값의 실현값입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 통계적으로 정직한 비교 (2/2)
---

<div style="display:grid; grid-template-columns: 0.95fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-fig-5-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 56.5.2) 같은 시험 집합에서 잰 두 모델은 짝지어 검정합니다. $\mathrm{Var}(\bar D)=(\sigma_X^2+\sigma_Y^2-2\rho\sigma_X\sigma_Y)/n$입니다. 문항 상관 0.85이면 구간이 절반 이하입니다.

- 시드 하나로 비교하면(표 56.15, $n=2000$) 참 차이 0.006이 표집 오차만으로 34.5% 뒤집힙니다. 시드 표준편차 0.02를 더하면 41.7%입니다.

- 0.006은 시드 20개에도 8.2%가 뒤집힙니다. 구간이 0을 품으면 어느 쪽 부호도 주장할 수 없습니다.

- 실력이 같은 두 방법을 벤치마크 20개에서 견주면 하나라도 유의하게 이길 확률이 0.412입니다. 돌린 벤치마크의 수를 밝힙니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 한 번의 비교가 뒤집힐 확률"
---

<FlipRatePlay />

---
layout: prism
heading: "실험: 짝짓기가 줄이는 구간"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, pa, pb = 2000, 0.712, 0.700
def sample(rho):                                                  # 문항 난이도를 공유하는 두 모델의 정오
    shared = rng.normal(size=n); ea, eb = rng.normal(size=(2, n))
    la = np.sqrt(rho) * shared + np.sqrt(1 - rho) * ea; lb = np.sqrt(rho) * shared + np.sqrt(1 - rho) * eb
    return la < np.quantile(la, pa), lb < np.quantile(lb, pb)     # 잠재 변수의 상관이 rho
print("잠재 상관   정오의 상관   짝지은 95% 구간 폭   짝짓지 않은 폭   엇갈린 문항 수")
for rho in [0.0, 0.5, 0.8, 0.95]:
    xa, xb = sample(rho); dvals = xa.astype(float) - xb
    idx = rng.integers(0, n, size=(2000, n))
    paired = np.percentile(dvals[idx].mean(axis=1), [2.5, 97.5])
    ia, ib = rng.integers(0, n, size=(2, 2000, n))
    unpaired = np.percentile(xa[ia].mean(axis=1) - xb[ib].mean(axis=1), [2.5, 97.5])
    corr, discord = np.corrcoef(xa, xb)[0, 1], int((xa != xb).sum())
    wp, wu = paired[1] - paired[0], unpaired[1] - unpaired[0]
    print(f"{rho:7.2f}   {corr:9.3f}   {wp:14.4f}   {wu:12.4f}   {discord:10d}")
print("두 모델이 같은 문항을 맞히고 틀릴수록 차이의 구간이 좁아집니다. 정보는 엇갈린 문항에만 있습니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통계적으로 정직한 비교</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">항목반응이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재현성 체크리스트</span></p>
</div>
</div>

---
layout: prism
heading: 항목반응이론 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 56.6.1) 모델 $j$의 능력 $\theta_j$, 문항 $i$의 난이도 $b_i$와 변별도 $a_i$로 식 (56.10):

$$
P_{ij}=\sigma\big(a_i(\theta_j-b_i)\big)
$$

- (정리 56.6.1) 변별도가 모두 같으면 정답 수가 $\theta_j$의 충분통계량입니다. 이때는 정답률 평균이 최적이고 항목반응이론이 필요 없습니다.

- (명제 56.6.2) 문항이 능력 $\theta$에 대해 주는 피셔 정보는 식 (56.11):

$$
I_i(\theta)=a_i^2\,P_i(\theta)\big(1-P_i(\theta)\big)
$$

- $\theta=b_i$에서 최대 $a_i^2/4$입니다. 변별도가 큰 문항도 능력 분포에서 멀면 정보를 주지 않습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 항목반응이론 (2/2)
---

<div style="display:grid; grid-template-columns: 0.95fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-fig-6-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 벤치마크는 두 방식으로 낡습니다. 포화: 대부분의 문항에서 $P\approx1$입니다. 죽은 문항: 정답 표시 오류, 모호한 문항이 쌓입니다.

- 실습(표 56.16): 총 200문항에서 죽은 문항을 0개에서 100개로 늘리면 참 능력과의 순위상관이 정답률 평균은 0.959에서 0.851로 무너지고, 항목반응이론은 0.957에서 0.948입니다.

- 전체 문항의 15%인 변별 문항이 정보의 61%를 냅니다. 추정 변별도가 낮은 50문항을 버리면 남은 문항의 단순 평균이 0.9480입니다.

- 난이도는 추정에 쓴 모델 집단에 상대적입니다. 벤치마크는 모델과 함께 늙습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 문항특성곡선과 정보"
---

<IccPlay />

---
layout: prism
heading: "실험: 죽은 문항과 정답률 평균"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); M = 80
sig = lambda z: 1 / (1 + np.exp(-z))
def rank_corr(x, y):
    rx, ry = np.argsort(np.argsort(x)), np.argsort(np.argsort(y)); return np.corrcoef(rx, ry)[0, 1]
theta = rng.normal(size=M)
print("죽은 문항   포화 문항   정답률 평균   걸러 낸 뒤 평균   남긴 문항 수   전체 정답률")
for dead in [0, 40, 80, 120]:
    a = np.r_[rng.uniform(1.5, 2.5, 30), rng.uniform(1.0, 2.0, 170 - dead), rng.uniform(0.03, 0.06, dead)]
    b = np.r_[rng.uniform(0.5, 2.0, 30), rng.uniform(-4.0, -2.5, 170 - dead), rng.uniform(-1, 1, dead)]
    X = rng.random((M, 200)) < sig(a * (theta[:, None] - b))      # 정오 행렬 (모델 x 문항)
    total = X.mean(axis=1)
    rest = (X.sum(axis=1, keepdims=True) - X) / 199               # 그 문항을 뺀 나머지의 정답률
    cc = lambda i: np.corrcoef(X[:, i], rest[:, i])[0, 1] if X[:, i].std() > 0 else 0
    disc = np.array([cc(i) for i in range(200)])
    keep = disc > 0.15                                            # 나머지 점수와 상관이 낮은 문항을 버린다
    r_all, r_keep = rank_corr(total, theta), rank_corr(X[:, keep].mean(axis=1), theta)
    kept, sat = int(keep.sum()), 170 - dead
    print(f"{dead:7d}   {sat:8d}   {r_all:10.4f}   {r_keep:12.4f}   {kept:10d}   {X.mean():10.3f}")
print("문항 모수를 맞추지 않고 문항-나머지 상관으로만 걸렀습니다. 벤치마크의 크기는 품질이 아닙니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통계적으로 정직한 비교</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">항목반응이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">재현성 체크리스트</span></p>
</div>
</div>

---
layout: prism
heading: 재현성 체크리스트 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.8em;">

| 항목 | 이름 | 실행 기록에 남길 것 | 성격 |
|---|---|---|---|
| C1 | 데이터의 족보 | 데이터 버전, 분할, 전처리, 누출 검사 | 기록 |
| C2 | 환경과 시드 | 시드, 라이브러리 버전, 하드웨어, 비결정성의 정상 범위 | 기록 |
| C3 | 평가 프로토콜 | 지표의 정의, 후보 집합, 제외 규칙 | 기록 |
| C4 | 대조군 | 기준선 | 설계 |
| C5 | 탐색 예산 | 탐색 공간, 방법별 탐색 예산 | 설계 |
| C6 | 분산 보고 | 시드 수, 구간 | 설계 |
| C7 | 성립 범위 | 절제의 축 | 태도 |
| C8 | 반증 시도 | 적대적 검사 | 태도 |

</div>

- (표 56.18) 이 장의 여섯 절이 들어가는 자리: 오염은 C1의 누출 검사, 사람과 심판은 C3의 지표 정의, 형식 집합은 C3의 후보 집합, 통계적 비교는 C5와 C6입니다.

- C7과 C8을 먼저 정합니다. 성립 범위와 반증 시도를 실험 전에 적으면 그 두 줄이 실험 설계를 바꿉니다.

---
layout: prism
heading: 재현성 체크리스트 (2/2)
---

<div style="display:grid; grid-template-columns: 0.95fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch56-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (정의 56.7.1) 재현의 네 갈래: 반복(같은 코드, 데이터, 환경), 재현(환경이 달라도 같은 결론), 복제(논문만 보고 다시 만들어도), 일반화(다른 설정에서도). 가중치 공개는 반복을 돕지 않습니다.

- 정상 범위를 모르면 어떤 차이도 해석할 수 없습니다. 무엇을 고정한 채로 쟀는지에 따라 범위가 몇 배 다릅니다.

- 실습(표 56.20): 8/8을 받은 기록이 정상 범위 0.0040을 적었는데, 환경만 바꿔 잰 값이었습니다. 시드만 바꾸면 차이가 0.0073으로 범위를 넘습니다.

- 체크리스트가 보장하는 것은 재현이 아니라 무엇이 달랐는지 알 수 있게 되는 것까지입니다. 가장 값진 것은 성립 범위를 스스로 적게 만드는 것입니다.

</div>
</div>

---
layout: prism
heading: "연습: 비교의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 문항 2000개, 참 정확도가 모두 0.700인 방법 100개의 리더보드입니다. 식 (56.8)로 1위의 부풀림을 구하세요. $\sqrt{0.21/2000}\approx0.0102$, $\sqrt{2\ln100}\approx3.03$입니다. 실측 +0.0254와 견주어 보세요.

- (b) 두 모델의 문항별 정오의 분산이 같고 상관이 0.75입니다. 짝지은 비교의 분산은 짝짓지 않은 비교의 몇 배입니까? 구간의 폭은 몇 배입니까?

- (c&#41; 문항 $(a,b)=(1.8,\,0.0)$이 능력 $\theta=0$과 $\theta=2$에 주는 정보를 구하세요. $\sigma(3.6)\approx0.973$입니다.

- (d) $n=2000$, $p\approx0.7$에서 참 차이가 0.012인 두 방법을 시드 하나로 견줍니다. 시드 분산이 없을 때 순서가 뒤집힐 확률은 얼마입니까? 차이의 표준편차는 $\sqrt{2\times0.21/2000}\approx0.0145$, $\Phi(-0.83)\approx0.20$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 비교의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $0.0102\times3.03\approx0.031$입니다. 실측은 +0.0254로 근사가 조금 큽니다. 어느 쪽이든 1위의 값은 참값보다 2–3%p 높게 보고됩니다.

- (b) $(2-2\rho)/2=1-\rho=0.25$배입니다. 폭은 제곱근이므로 절반입니다(식 56.9).

- (c&#41; $\theta=0$: $1.8^2\times0.5\times0.5=0.81$로 최댓값 $a^2/4$입니다. $\theta=2$: $3.24\times0.973\times0.027\approx0.085$입니다. 같은 문항이 능력이 높은 모델에게는 정보를 10분의 1만 줍니다.

- (d) $\Phi(-0.012/0.0145)=\Phi(-0.83)\approx0.20$입니다. 표 56.15의 0.204와 같습니다. 다섯 번에 한 번은 반대로 나옵니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 오차 막대에는 무엇이 무작위였는지를 붙입니다. 1위의 값은 최댓값의 실현값이고 참가자 수를 세지 않으면 보정할 수 없습니다.

- 같은 시험 집합이면 짝지어 견줍니다. 작은 차이는 시드 몇 개로 가를 수 없습니다.

- 문항이 주는 정보는 $a^2P(1-P)$입니다. 포화한 문항과 죽은 문항은 문항 수만 늘립니다.

- 체크리스트는 재현을 보장하지 않고, 무엇이 달랐는지 알 수 있게 합니다.

<div class="sub-item">

원하는 것: 실력 / 대리 지표: 리더보드 순위 / 잰 격차: 같은 실력의 방법 100개에서 1위가 +0.0254(56.5.6항)

</div>

- 강의 뒤 읽기: 56장. 다음 주: 57장(위험 평가와 레드팀, 문서화, 배포 후 감시)과 9부 마무리.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
