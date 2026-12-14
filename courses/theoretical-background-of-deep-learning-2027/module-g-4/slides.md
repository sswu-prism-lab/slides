---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module G4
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 G · 4주차: 적응과 정렬 (2)</p>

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
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G4</span> <span class="text-gray-900 dark:text-gray-100">적응과 정렬 (2): 굿하트, DPO, 정렬세</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G5</span> <span style="color:#9aa0a6;">평가</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI 피드백과 헌법적 방법 (55.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">굿하트와 보상 해킹 (55.8절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">DPO (55.9절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">추론 시간 정렬 (55.10절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정렬세와 능력 회귀 (55.11절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 지난주 A회차: 보상 모델 정확도의 천장은 주석자 간 일치도였고, 주석자의 구성이 최종 정책을 정했습니다.

- 지난주 B회차: 브래들리–테리 우도는 보상의 차이에만 의존했습니다. KL 벌점이 있는 문제의 해는 $\pi^\star\propto\pi_\mathrm{ref}\,e^{r/\beta}$였습니다(정리 55.6.1).

- 편향이 있는 대리 보상으로 최적화하면 참 보상이 정점을 지나 내려왔습니다. KL 제약은 그것을 늦출 뿐이었습니다.

- 38.6절(모듈 B): 추론 시간 계산을 늘리면 성능이 올랐습니다. 34.7절: 가중치 평균은 손실 지형의 성질이었습니다.

<div class="sub-item">

오늘은 그 갈라짐을 원리로 올리고(굿하트), 보상 모델을 소거하고(DPO), 학습 없이 정렬하고(best-of-n), 정렬이 치르는 값을 잽니다(정렬세).

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 판정 모델이 사람끼리 일치하는 만큼 사람과 일치하면 검증된 것입니까?

- 데이터를 더 모으면 보상 해킹이 해결됩니까?

- DPO는 RLHF보다 낫습니까?

- 학습하지 않고 best-of-$n$으로 고르기만 해도 보상 해킹이 일어납니까?

- 정렬세는 좋은 것을 가르치느라 치르는 값입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI 피드백과 헌법적 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">굿하트와 보상 해킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">DPO</span></p>
</div>
</div>

---
layout: prism
heading: AI 피드백과 헌법적 방법 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 구조는 둘입니다(55.7.1항). 자기 비평과 수정: 모델이 명시된 원칙을 근거로 자기 응답을 비평하고 다시 씁니다. AI 판정에 의한 선호 수집: 두 응답 가운데 어느 쪽이 원칙에 더 부합하는지를 모델이 판정합니다.

- 이점은 규모와 일관성입니다. 대가는 편향입니다. 사람 주석의 편향은 사람마다 달라 상쇄될 여지가 있지만 판정 모델 하나의 편향은 데이터 전체에 균일하게 새겨집니다.

- 가치 판단의 상당 부분이 가중치가 아니라 문서에 있습니다. 읽을 수 있고, 논쟁할 수 있고, 한 줄을 고쳐 결과가 어떻게 바뀌는지 볼 수 있습니다. 문서는 감사할 수 있고 버전 관리가 됩니다.

- 다만 문서에 적힌 원칙이 판정에 얼마나 반영되는지는 따로 검증해야 하고, 문서에 없는 편향은 여전히 가중치 안에 있습니다.

- 원칙 집합은 반드시 충돌합니다. 우선순위를 사전 순서, 가중합, 맥락 조건부 규칙 가운데 무엇으로 정할지를 적어야 합니다(55.7.4항).

---
layout: prism
heading: AI 피드백과 헌법적 방법 (2/2)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: AI 판정자는 사람보다 일관되지만(잡음 0.4 대 1.0) 참 보상과 직교인 문체 축에 이끌립니다. 사람–AI 일치도가 사람–사람과 같습니다(0.6446 대 0.6369).

- 20배 싼 AI 레이블은 예산 3000 근처까지 이기고 그 뒤로는 사람이 이깁니다. 잡음은 데이터로 지워지고 편향은 지워지지 않습니다(표 55.21).

- 판정자의 편향 계수를 0에서 4로 올리면 일치도는 0.6159에서 0.5311로, 최종 참 보상은 +0.8303에서 +0.1625로 갑니다. 감사할 것은 일치도가 아니라 문서입니다.

- 자기 개선 루프는 편향이 있으면 3회차에서 멈춥니다. 루프를 무너뜨리는 것은 반복되는 편향입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 싼 레이블이 이기는 구간"
---

<LabelBudgetPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI 피드백과 헌법적 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">굿하트와 보상 해킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">DPO</span></p>
</div>
</div>

---
layout: prism
heading: 굿하트와 보상 해킹 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 대리 지표를 $\hat r=r^\star+e$로 씁니다. KL 예산 $\kappa$ 안에서 대리를 최대화한 정책 $\pi_\kappa$에 대해 식 (55.15):

$$
\mathbb{E}_{\pi_\kappa}[\hat r]=\mathbb{E}_{\pi_\kappa}[r^\star]+\mathbb{E}_{\pi_\kappa}[e]
$$

- 우리가 보는 것은 왼쪽이고 관심 있는 것은 오른쪽 첫 항입니다. 격차 $\mathbb{E}_{\pi_\kappa}[e]$가 대리보다 빨리 자라면 참 목표가 감소합니다. $\pi_\kappa$는 $\hat r$이 높은 곳을 찾으므로 $e$가 큰 곳을 우선 방문합니다.

- 오차가 순수한 잡음 $\mathcal{N}(0,\sigma^2)$이면 후보 $n$개에서 착취할 수 있는 양은 식 (55.16):

$$
\mathbb{E}\big[\max_iZ_i\big]\approx\sigma\sqrt{2\ln n}
$$

- 로그의 제곱근이라 느리지만 멈추지 않습니다. 후보를 512배 늘리는 동안 잡음 이득이 0.55에서 3.25가 됩니다(표 55.25).

- 오차가 체계적 편향이면 방향이 있고, 그 방향으로 계속 갈 수 있습니다.

---
layout: prism
heading: 굿하트와 보상 해킹 (2/3)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (표 55.26) 잡음만 있으면 하락이 −0.0062, 편향과 겹치면 −0.1193입니다. 굿하트를 만드는 것은 잡음이 아니라 어긋난 목표입니다.

- (표 55.27) 대리 보상은 0.19에서 1.61까지 오르고, 참 보상은 정점 +0.3588을 지나 +0.2395가 됩니다.

- (표 55.28) 앙상블 평균에서 표준편차를 뺀 벌점은 하락을 없앱니다. 퍼짐과 실제 오차의 상관은 +0.41입니다.

- 완화 기법마다 전제가 있습니다. 앙상블은 오차가 독립이어야 합니다.

</div>
</div>

---
layout: prism
heading: 굿하트와 보상 해킹 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 표 55.27에서 참 보상의 열을 지웁니다. 실제로 보이는 대리 보상은 0.1931, 0.7478, 1.1939, 1.4785, 1.5699, 1.6062, 1.6097로 단조 증가합니다. 매 단계에서 "계속 밀자"가 유일한 합리적 결정입니다.

- 참 목표를 재는 별도의 장치가 없으면 보상 해킹은 원리적으로 탐지할 수 없습니다(55.8.6항). 대리와 다른 경로로 오는 신호를 하나 이상 확보합니다: 정답이 있는 과제의 정확도, 무작위 표본에 대한 사람의 검토, 배포 뒤의 사용자 행동.

- 굿하트의 원리(세 번째 등장: 20.4.6항 이방성 지표, 33.8.7항 복잡도 지표, 55.8절): $r^\star$와 상관하는 $\hat r$을 최적화 목표로 삼는 순간 그 상관은 최적화 강도에 따라 약해집니다.

- 규율 셋: 지표와 목표를 나눠 보고합니다. 최적화 강도(KL)를 함께 보고합니다. 상관을 주장한 분포를 벗어났는지 확인합니다.

<div class="sub-item">

원하는 것: 참 보상 / 대리 지표: 학습된 보상 모델 / 잰 격차: 대리 0.193 → 1.610 오르는 동안 참 보상은 정점 +0.359를 지나 +0.240(55.8.5항)

</div>

---
layout: prism
heading: "실험: 잡음의 최댓값"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
print("후보 수 n   잡음의 최댓값 (측정)   sqrt(2 ln n)     비")
for n in [2, 16, 64, 1024]:
    m = rng.normal(size=(4000, n)).max(axis=1).mean()
    print(f"{n:7d}   {m:14.4f}   {np.sqrt(2 * np.log(n)):14.4f}   {m / np.sqrt(2 * np.log(n)):6.3f}")
print()
print("점수 = 참값 + 오차 로 n 개 가운데 최고점을 고를 때, 고른 후보의 참값 (평균)")
print("     n    잡음 (sigma=1)   식 (55.22) 근사   참값이 높은 곳을 깎는 오차")
for n in [1, 4, 16, 64, 256, 1024]:
    true = rng.normal(size=(4000, n))
    noisy = true + rng.normal(size=(4000, n))                         # 방향 없는 오차
    wrong = true + 3.0 * np.maximum(true - 1.0, 0) * -1 + rng.normal(size=(4000, n)) * 0.3   # 참값이 높은 곳을 깎는다
    pick = lambda score: true[np.arange(4000), score.argmax(axis=1)].mean()
    pred = np.sqrt(2 * np.log(n)) / np.sqrt(2) if n > 1 else 0.0
    print(f"{n:6d}   {pick(noisy):10.4f}   {pred:12.4f}   {pick(wrong):14.4f}")
print("잡음만으로는 꺾이지 않습니다. 오차가 참값과 엮여 방향을 가질 때 고른 것의 참값이 멈춥니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI 피드백과 헌법적 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">굿하트와 보상 해킹</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">DPO</span></p>
</div>
</div>

---
layout: prism
heading: DPO (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 55.9.1) 최적 정책의 식을 보상에 대해 풉니다. 식 (55.17):

$$
r(x,y)=\beta\log\frac{\pi_r(y\mid x)}{\pi_\mathrm{ref}(y\mid x)}+\beta\log Z_\beta(x)
$$

- 브래들리–테리 우도에는 같은 프롬프트의 두 응답의 차만 들어갑니다. $\log Z_\beta(x)$가 상쇄됩니다. 식 (55.18):

$$
\mathcal{L}_\mathrm{DPO}=-\mathbb{E}\Big[\log\sigma\Big(\beta\log\tfrac{\pi_\theta(y_w)}{\pi_\mathrm{ref}(y_w)}-\beta\log\tfrac{\pi_\theta(y_l)}{\pi_\mathrm{ref}(y_l)}\Big)\Big]
$$

- 보상 모델은 사라진 것이 아니라 정책 안으로 들어갔습니다. $\beta\log(\pi_\theta/\pi_\mathrm{ref})$가 암묵 보상입니다.

- 보상의 게이지 동치류와 정책 사이의 사상이 전단사이므로 두 경로의 최적해가 같습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: DPO (2/2)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-9-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 사라진 것: 보상 모델, 온라인 표집, 가치 함수. 남은 것: 참조 정책, 계수 $\beta$, 그리고 굿하트입니다.

- 실습: 데이터 규모를 바꿔도 두 경로의 참 보상이 여섯째 자리까지 같습니다(표 55.31). "DPO가 RLHF보다 낫다"는 비교는 이 세계에서 성립할 수 없습니다. 같은 목적함수의 다른 매개화입니다.

- 실제 차이는 표집에서 옵니다. 같은 레이블 예산 8000쌍을 네 번에 나눠 현재 정책에서 다시 뽑으면 +1.0823, 한 번에 뽑으면 +0.4976입니다(표 55.32).

- 기울기는 선호된 수열의 로그우도를 올리고 거부된 수열의 로그우도를 내립니다. 선호가 결정론적이면 마진이 무한히 밀립니다(IPO가 겨냥한 문제).

</div>
</div>

---
layout: prism
heading: "실험: 두 경로가 같은 정책에서 만나는가"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); K, beta = 6, 0.5
sig = lambda z: 1 / (1 + np.exp(-z))
r_true = rng.normal(size=K); ref = rng.dirichlet(np.ones(K) * 2)
a, b = rng.integers(0, K, size=(2, 4000)); keep = a != b; a, b = a[keep], b[keep]
win = rng.random(len(a)) < sig(r_true[a] - r_true[b]); w, l = np.where(win, a, b), np.where(win, b, a)
def bt_grad(r):                                                   # 식 (55.6): BT 음의 로그우도의 기울기
    g = np.zeros(K); k = sig(-(r[w] - r[l])); np.add.at(g, w, -k); np.add.at(g, l, k); return g / len(w)
r = np.zeros(K)
for _ in range(6000): r -= 2.0 * bt_grad(r)                       # 경로 A: 보상 모델을 맞추고
pi_a = ref * np.exp(r / beta); pi_a /= pi_a.sum()                 #         식 (55.12)에 넣는다
z = np.log(ref).copy()
for _ in range(6000):                                             # 경로 B: 정책 로짓 위에서 DPO 손실을 내린다
    pi = np.exp(z - z.max()); pi /= pi.sum()
    g_r = bt_grad(beta * (np.log(pi) - np.log(ref)))              # 암묵 보상에 대한 기울기
    z -= 2.0 * beta * (g_r - pi * g_r.sum())                      # 로그소프트맥스의 연쇄법칙
pi_b = np.exp(z - z.max()); pi_b /= pi_b.sum()
print("경로 A (BT 후 최적 정책):", np.round(pi_a, 4))
print("경로 B (DPO):            ", np.round(pi_b, 4))
print(f"두 정책의 전변동 거리: {0.5 * np.abs(pi_a - pi_b).sum():.2e}")
```

</PyRunner>

---
layout: prism
heading: "연습: 대리와 목표"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 후보를 16개에서 1024개로 늘리면 잡음의 최댓값의 근사 $\sigma\sqrt{2\ln n}$은 몇 배가 됩니까? $\ln1024/\ln16=2.5$입니다.

- (b) $\beta=1$이고 한 쌍에서 $\log\frac{\pi_\theta(y_w)}{\pi_\mathrm{ref}(y_w)}=0.5$, $\log\frac{\pi_\theta(y_l)}{\pi_\mathrm{ref}(y_l)}=-0.3$입니다. 이 쌍의 DPO 손실은 얼마입니까? 학습을 시작할 때($\pi_\theta=\pi_\mathrm{ref}$)의 손실은 얼마입니까? $\sigma(0.8)\approx0.690$입니다.

- (c&#41; 어떤 쌍이 데이터에서 언제나 같은 방향으로 판정됩니다. DPO 손실은 어디에서 0이 됩니까? 그 결과는 무엇입니까?

- (d) "우리 판정 모델은 사람끼리 일치하는 만큼 사람과 일치한다." 이 검증이 놓치는 것은 무엇입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 대리와 목표"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\sqrt{2.5}\approx1.58$배입니다. 후보가 64배가 되어도 1.6배입니다. 느리지만 0이 아닙니다.

- (b) $-\log\sigma(0.8)=-\log0.690\approx0.371$입니다. 시작할 때는 두 로그 비가 0이므로 $-\log\sigma(0)=\log2\approx0.693$입니다.

- (c&#41; 마진이 무한대로 갈 때만 0입니다. 정책이 그 방향으로 한없이 밀려 참조 정책에서 멀어집니다. 선호가 이미 만족된 뒤에도 최적화가 계속됩니다(55.11절의 정렬세와 이어집니다).

- (d) 사람의 잡음이 크면 그 잡음이 판정자의 편향을 가립니다. 일치도는 판정자가 사람의 평균과 얼마나 가까운지를 재지 않습니다. 과제 유형별로 쪼개 보고하고, 판정자가 무엇에 이끌리는지를 따로 감사해야 합니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- AI 판정은 잡음을 줄이고 편향을 균일하게 새깁니다. 사람과의 일치도는 그 편향에 반응하지 않습니다.

- 굿하트를 만드는 것은 잡음이 아니라 어긋난 목표입니다. 데이터는 잡음을 지우고 편향은 지우지 못합니다.

- 참 목표를 재는 다른 경로의 신호가 없으면 보상 해킹은 탐지할 수 없습니다.

- DPO는 KL 제약 최적 정책의 식을 뒤집어 보상을 소거한 것입니다. RLHF와 같은 목적함수이고, 실제 차이는 표집과 튜닝에서 옵니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 G · 4주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">추론 시간 정렬, 정렬세와 능력 회귀</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">추론 시간 정렬</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬세와 능력 회귀</span></p>
</div>
</div>

---
layout: prism
heading: 추론 시간 정렬 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
</style>

- 가중치를 두고 생성할 때 정렬하는 네 축: best-of-$n$, 재순위, 검증자 기반 탐색, 자기 일관성. 계산을 더 써서 분포를 옮깁니다.

- (정리 55.10.1) 점수 $r$의 분포가 연속일 때, 참조 분포 $p$에서 $n$개를 뽑아 $r$이 최대인 것을 고르는 분포 $q_n$에 대해 식 (55.20):

$$
\mathrm{KL}(q_n\,\|\,p)=\log n-\frac{n-1}{n}
$$

- 증명: 확률적분변환 $u=F(y)$로 옮기면 균등분포 $n$개의 최댓값이고 밀도는 $nt^{n-1}$입니다. $\int_0^1nt^{n-1}\big(\log n+(n-1)\log t\big)dt$에서 부분적분으로 $\int_0^1nt^{n-1}\log t\,dt=-\tfrac1n$입니다.

- 이 값은 $r$과 $p$에 무관합니다. best-of-4는 0.636을, best-of-64는 3.17을 씁니다. 학습과 추론을 같은 축에 놓는 단위입니다.

- 점수가 $\mathcal{N}(0,1)$이면 기대 점수는 식 (55.21): $\sqrt{2\ln n}\approx\sqrt{2(\mathrm{KL}+1)}$입니다.

---
layout: prism
heading: 추론 시간 정렬 (2/3)
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-10-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 응답 수가 4096이면 실측 KL이 식 (55.20)과 넷째 자리까지 같습니다. 응답이 32개뿐이면 $n=128$에서 3.45 대 3.86으로 작습니다.

- 편향된 대리 보상으로 고르면 참 보상이 $n=16$에서 +0.3278로 정점을 찍고 $n=512$에서 +0.2395가 됩니다(표 55.34). 학습을 전혀 하지 않았습니다.

- 보상 해킹은 학습 알고리즘의 성질이 아니라 대리 지표를 세게 최적화하는 것의 성질입니다.

- 같은 KL이면 학습이 대리 보상을 언제나 더 얻습니다(표 55.35). 정리 55.6.1의 정책이 주어진 KL에서 대리 보상을 최대화하는 정책이기 때문입니다.

</div>
</div>

---
layout: prism
heading: 추론 시간 정렬 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 비용: 학습은 한 번 내고, best-of-$n$은 매 요청마다 $n$배를 냅니다. 학습 한 번이 추론 $C_\mathrm{tr}$회분이면 손익분기 요청 수는 식 (55.23):

$$
Q^\star=\frac{C_\mathrm{tr}}{n-1}
$$

- $C_\mathrm{tr}=2\times10^5$이면 $n=2$에서 20만, $n=8$에서 2.9만 요청입니다. 추론 시간 정렬이 싼 것은 요청이 적을 때뿐입니다. 그래도 쓰는 이유는 되돌릴 수 있고, 요청마다 다르게 쓸 수 있고, 실험이 빠르기 때문입니다.

- 검증자를 하나 더 붙이면 됩니까(표 55.36). 대리 보상과 다르게 틀리는 검증자를 섞으면 하락이 사라지고 $n=512$에서 +0.8274입니다. 같게 틀리는 검증자를 섞으면 +0.5034에서 멈춥니다. 두 검증자는 참 보상과의 상관이 거의 같습니다.

- 검증자의 값어치는 대리 보상과 다르게 틀리는가에 달려 있습니다. 실제 검증자는 대개 같은 데이터와 같은 사전학습 모델에서 나옵니다. 검증자를 최적화하기 시작하면 그것도 대리 지표입니다.

---
layout: prism
heading: "플레이그라운드: best-of-n의 KL과 손익분기"
---

<BonKlPlay />

---
layout: prism
heading: "실험: best-of-n이 쓰는 KL"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def bon_kl(n, M, trials=200000):                                  # 응답 M 개, 균등한 참조 분포, 점수 순위 = 번호
    picks = rng.integers(0, M, size=(trials, n)).max(axis=1)      # n 개를 뽑아 점수가 최대인 것
    q = np.bincount(picks, minlength=M) / trials
    nz = q > 0
    return np.sum(q[nz] * np.log(q[nz] * M))                      # KL(q || 균등)
print("   n    식 (55.20)    M = 32    M = 512    기대 점수 sqrt(2 ln n)   손익분기 요청 수 (C = 2e5)")
for n in [2, 4, 16, 64]:
    th = np.log(n) - (n - 1) / n
    score, q_star = np.sqrt(2 * np.log(n)), 2e5 / (n - 1)
    print(f"{n:4d}   {th:9.4f}   {bon_kl(n, 32):8.4f}   {bon_kl(n, 512):8.4f}   {score:14.3f}   {q_star:18.0f}")
print("응답이 유한하면 동점이 생겨 KL이 식보다 작습니다. 책의 표 55.33과 같은 방향입니다.")
print("계산을 16배 (n = 4 에서 64) 로 늘리면 KL은 5배, 기대 점수는 1.7배입니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추론 시간 정렬</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정렬세와 능력 회귀</span></p>
</div>
</div>

---
layout: prism
heading: "정렬세 (1/3): 정의와 대조군"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

- (정의 55.11.1) 능력 벤치마크 $B$와 정렬 절차 $A$에 대해 $\mathrm{Tax}(A,B)=B(\pi_\mathrm{before})-B(\pi_\mathrm{after})$입니다. 벤치마크마다, 평가 프로토콜마다 다른 수입니다.

- 원인 가설 넷(55.11.2항): 정렬 데이터의 분포가 좁다. 망각. 역방향 KL이 다양성을 줄인다. 손실의 형태: 선호 손실이 거부된 수열의 우도를 끌어내리는데, 거부된 수열도 언어의 규칙을 지키고 있다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.83em;">

| 대조군 | 무엇을 같게 두는가 | 똑같이 떨어지면 |
|---|---|---|
| 같은 걸음 수, 무해한 데이터 | 갱신 횟수 | (떨어지지 않으면) 걸음 수는 원인이 아닙니다 |
| 다른 선호 데이터 | 손실과 걸음 수 | 선호의 내용은 원인이 아닙니다 |
| 뒤집은 선호 | 손실과 걸음 수 | 선호의 방향도 원인이 아닙니다 |

</div>

- 셋째 대조군이 가장 강합니다. 정렬이 "좋은 것을 가르치느라" 능력을 잃은 것이라면 반대를 가르쳤을 때는 다른 결과가 나와야 합니다.

---
layout: prism
heading: "정렬세 (2/3): 원인"
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-11-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(표 55.37): 선호 정확도는 5걸음에서 이미 1.0000이고 그때 능력도 1.0000입니다. 최적화를 계속하면 320걸음에서 능력이 0.1867입니다. 암묵 마진은 0.64에서 14.78까지 자랍니다.

- 정렬세는 목적함수가 요구한 대가가 아니라 포화한 목적함수를 계속 민 결과입니다.

- 대조군(표 55.38): 같은 걸음 수를 지시 데이터에 쓰면 능력이 떨어지지 않습니다. 다른 선호 데이터로는 0.2167, 선호를 뒤집어도 0.4367로 떨어집니다. 남는 것은 손실의 형태입니다.

- 완화: 정렬 전후 가중치를 0.2 비율로 섞으면 선호 정확도 1.0000을 유지하면서 능력이 0.9900입니다. 지시 데이터를 스무 걸음 되새기면 0.9700입니다.

</div>
</div>

---
layout: prism
heading: "정렬세 (3/3): 무엇으로 쟀는가"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 62%; font-size: 0.85em;">

| 걸음 | 표준 형식으로만 | 형식을 바꿔 | 차이 |
|---|---|---|---|
| 80 | 0.9100 | 0.7933 | +0.1167 |
| 160 | 0.4900 | 0.2467 | +0.2433 |
| 320 | 0.4200 | 0.1867 | +0.2333 |

</div>

- (표 55.41) 정렬이 가르친 형식으로만 재면 세금의 3분의 1쯤이 감춰집니다. 정렬은 그 형식에서의 행동을 강화하므로 그 안에서는 모델이 멀쩡해 보입니다.

- 능력과 다양성은 서로 다른 단계에서 움직입니다(표 55.42). 다양성은 지시 조정에서 이미 무너졌고(엔트로피 1.34에서 0.00) 그때 능력은 손해가 없었습니다. 능력은 선호 최적화에서 무너졌습니다.

- 정렬을 보고할 때 함께 적는 넷: 정렬 전후의 능력 벤치마크, 그 벤치마크의 평가 프로토콜, 생성 다양성, 최적화 강도(KL 또는 걸음 수).

<div class="sub-item">

원하는 것: 능력 / 대리 지표: 선호 정확도 / 잰 격차: 5걸음에 선호 정확도 1.0000, 160걸음에 능력 0.2467(55.11.5항)

</div>

---
layout: prism
heading: "연습: 같은 축 위의 학습과 추론"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) best-of-4와 best-of-64가 쓰는 KL을 구하세요. $\ln4\approx1.386$, $\ln64\approx4.159$입니다.

- (b) 학습 한 번의 비용이 추론 $2\times10^5$회분입니다. best-of-8과 비용이 같아지는 요청 수는 얼마입니까? 하루 요청이 10만이면 며칠 만에 넘습니까?

- (c&#41; 160걸음에서 능력이 표준 형식으로 0.49, 형식을 바꿔 0.2467입니다. 정렬 전은 둘 다 1.0000입니다. 두 프로토콜의 정렬세는 각각 얼마이고, 표준 형식은 세금의 몇 %를 감춥니까?

- (d) 선호를 뒤집은 대조군에서도 능력이 떨어졌습니다. 이 결과가 배제하는 설명과 남기는 설명을 적어 보세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 같은 축 위의 학습과 추론"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $1.386-0.75=0.636$, $4.159-0.984=3.175$입니다. 계산은 16배, KL은 5배입니다.

- (b) $Q^\star=2\times10^5/7\approx2.9\times10^4$ 요청입니다. 하루 10만 요청이면 하루가 되기 전에 넘습니다.

- (c&#41; 0.51과 0.7533입니다. 차이 0.2433은 큰 쪽의 32%입니다. 프로토콜을 밝히지 않은 정렬세는 읽을 수 없습니다.

- (d) 배제: "좋은 선호를 가르친 대가"와 "그 선호의 내용". 선호의 방향이 반대여도 같은 일이 일어났습니다. 남는 것: 손실의 형태입니다. 선호 손실은 거부된 수열의 우도를 끌어내리고, 그 수열이 지키고 있던 규칙이 함께 내려갑니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- best-of-$n$은 KL $\log n-(n-1)/n$을 씁니다. 학습과 추론 시간 정렬이 같은 KL 축 위에 놓이고, 굿하트는 양쪽에 똑같이 나타납니다.

- 검증자는 대리 보상과 다르게 틀릴 때만 값어치가 있습니다.

- 정렬세의 원인은 이 실험에서 선호의 내용이 아니라 손실의 형태였고, 포화한 목적함수를 계속 민 결과였습니다. 가중치 평균과 되새김이 대부분을 되돌립니다.

- 55장의 규율: 무엇이 대리이고 무엇이 목표인지를 두 줄로 나눠 적고, 목표 쪽을 잴 방법을 대리와 다른 경로로 하나 이상 확보합니다.

- 강의 뒤 읽기: 55.7–55.11절. 다음 주: 56장 평가(오염, 사람 평가, 능력과 성향, LLM 심판, 통계적 비교, 항목반응이론, 재현성 체크리스트).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
