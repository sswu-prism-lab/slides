---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module G3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 G · 3주차: 적응과 정렬 (1)</p>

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
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G3</span> <span class="text-gray-900 dark:text-gray-100">적응과 정렬 (1): 선호 학습과 RLHF</span></p>
  </div>
  <div>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G4</span> <span style="color:#9aa0a6;">적응과 정렬 (2): 굿하트, DPO, 정렬세</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">네 단계 파이프라인 (55.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지시 조정과 데이터 품질 (55.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">선호 학습과 RLHF (55.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">브래들리–테리 모델과 보상 모델 (55.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정책 경사와 PPO (55.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">KL 제약이 하는 일 (55.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 24.1절(모듈 E): 전이가 성립하려면 원천과 목표가 표현을 공유하고, 목표 데이터가 그 표현을 처음부터 만들기에는 부족해야 했습니다. 24.3절: 좁은 데이터로 이어 학습하면 그 밖의 영역이 지워졌습니다.

- 2.3–2.4절: 로지스틱 회귀의 최대우도는 볼록이고, 소프트맥스는 로짓의 평행이동에 불변이었습니다.

- 25.5절: 역방향 KL은 모드를 추구하고 순방향 KL은 질량을 덮습니다.

- 38.3절(모듈 B): 자기 출력으로 다시 학습하면 분포가 좁아졌습니다.

<div class="sub-item">

오늘부터 두 주는 손실 함수로 적을 수 없는 목표를 다룹니다. 우회로는 선호 수집, 보상 모델, 정책 최적화의 세 단계이고, 화살표마다 무엇을 잃는지를 봅니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 계산의 1%를 쓰는 단계가 왜 모델의 행동을 그렇게 많이 정합니까?

- "고품질 예제 천 개면 충분하다"는 어떤 조건에서 참입니까?

- 보상 모델의 정확도 0.62는 좋은 값입니까, 나쁜 값입니까?

- PPO의 클리핑은 무엇을 지킵니까?

- KL 제약은 보상 해킹을 막습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">네 단계 파이프라인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지시 조정과 데이터 품질</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선호 학습과 RLHF</span></p>
</div>
</div>

---
layout: prism
heading: 네 단계 파이프라인 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.85em;">

| 단계 | 데이터 규모 | 목적함수 | 무엇을 바꾸는가 |
|---|---|---|---|
| 사전학습 | $10^{12}$–$10^{13}$ 토큰 | 다음 토큰 예측 | 세계에 대한 표현 |
| 중간 학습 | $10^{10}$–$10^{11}$ 토큰 | 다음 토큰 예측 | 특정 영역의 강화 |
| 지시 조정 | $10^{4}$–$10^{6}$ 예제 | 지도 학습 | 요청에 응하는 형식 |
| 선호 최적화 | $10^{4}$–$10^{6}$ 비교 | 쌍 비교 기반 | 선택지 사이의 순위 |

</div>

- (표 55.1) 목적함수는 두 종류뿐입니다. 앞의 셋은 주어진 문자열의 우도를 올리고, 마지막 하나만 둘 중 무엇이 나은지를 다룹니다.

- 비용: 학습 FLOPs는 약 $6ND$입니다. $N=7\times10^9$, $D=2\times10^{12}$이면 사전학습이 $8.4\times10^{22}$, 지시 조정($10^8$ 토큰)이 $4.2\times10^{18}$으로 비가 $2\times10^4$입니다. 선호 최적화도 사전학습의 $10^{-3}$을 넘지 않습니다.

- 계산의 대부분은 첫 단계에 있고, 최종 행동의 많은 부분은 마지막 1% 남짓이 정합니다. 이 구성은 관행이지 원리가 아닙니다.

---
layout: prism
heading: 네 단계 파이프라인 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 능력(덧셈의 답)과 형식을 따로 잴 수 있는 장난감 언어입니다. 단계별 능력은 0.8633, 0.6267, 0.9800, 0.3700입니다(표 55.2).

- 중간 학습은 담긴 조합을 완벽하게 만들고(1.0000) 담기지 않은 조합을 0.7333에서 0.1704로 지웁니다.

- 지시 조정에서 형식이 0.2050에서 1.0000이 됩니다. 능력도 0.9800으로 오릅니다. 형식만 가르치는 단계가 아니었습니다.

- 선호 최적화는 답에 대해 아무 말도 하지 않았는데 능력이 0.3700으로 떨어집니다. 중간 학습을 빼면 최종 능력이 0.7000으로 오릅니다(표 55.3).

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">네 단계 파이프라인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지시 조정과 데이터 품질</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선호 학습과 RLHF</span></p>
</div>
</div>

---
layout: prism
heading: 지시 조정과 데이터 품질 (1/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표면 정렬 가설: 능력은 거의 전부 사전학습에서 오고, 지시 조정은 어느 형식을 쓸지만 가르칩니다.

- 실습(표 55.5): 데이터 수 아홉 × 품질 셋의 격자입니다. 형식은 예제 네 개에서 0.99에 닿습니다. 답이 절반 틀린 데이터로도 그렇습니다.

- 능력은 1200개까지 계속 오르고(0.993), 품질이 낮으면 수를 늘려도 회복되지 않습니다. 품질 0.80은 0.783에서 멈춥니다. 수와 품질은 서로 바꿀 수 없습니다.

- 형식만 재는 평가로 충분한 데이터 수를 고르면 4, 능력까지 재면 1200입니다. 300배입니다.

</div>
</div>

---
layout: prism
heading: 지시 조정과 데이터 품질 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- "지시 조정은 능력을 더하지 않는다"를 검증 가능하게 씁니다(55.2.4항). 과제 $T$가 사전학습에 없었고 지시 조정 데이터가 $T$의 예제를 $n$개 담을 때, $T$의 정확도가 $n$에 대해 단조 증가하며 우연 수준을 넘는가.

- "소량 고품질이면 충분하다"가 참인 조건은 둘입니다. 평가가 형식을 재고 있을 때, 그리고 필요한 능력이 이미 사전학습에 있을 때입니다.

- 데이터 파이프라인의 단계마다 편향이 하나씩 들어갑니다(표 55.4): 시드 수집(수집처의 주제), 생성(생성 모델의 습관), 필터링(필터가 좋아하는 것만 남음), 중복 제거. 필터는 대리 지표이고, 세게 거는 것이 최적화입니다.

- 합성 데이터의 다양성 붕괴(55.2.7항): 회차마다 150개를 생성해 다음 회차의 재료로 쓰면 서로 다른 조합이 100, 78, 68, 61, 54, 47, 43으로 줄고 능력이 0.967에서 0.877로 떨어집니다. 자기가 만든 데이터 위에서 재면 이 붕괴가 보이지 않습니다.

- 지시 조정의 보고에는 선호 승률과 정답이 있는 과제의 정확도를 함께 적습니다.

---
layout: prism
heading: "실험: 자기 생성 데이터의 회차"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def rounds(per_round, real_frac=0.0, n_rounds=7, n_combo=100):
    pool = np.arange(n_combo); out = [len(np.unique(pool))]
    for _ in range(n_rounds - 1):
        gen = rng.choice(pool, size=per_round)                      # 모델은 본 조합만 다시 만든다
        k = int(real_frac * per_round)                              # 실제 데이터를 섞는 몫
        pool = np.concatenate([gen[k:], rng.integers(0, n_combo, size=k)])
        out.append(len(np.unique(pool)))
    return out
print("회차당 150개, 자기 생성만:      ", rounds(150))
print("회차당 150개, 실제 데이터 20%:  ", rounds(150, 0.2))
print("회차당 600개, 자기 생성만:      ", rounds(600))
print(f"첫 회차의 기댓값: 100 (1 - 0.99^150) = {100 * (1 - 0.99 ** 150):.1f}")
print("책의 실측은 100, 78, 68, 61, 54, 47, 43 입니다. 여기는 균등하게 다시 뽑는 가장 단순한 모형입니다.")
print("덮지 않는 조합은 다음 회차의 평가에서도 사라집니다. 그래서 안에서 재면 좋아 보입니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">네 단계 파이프라인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지시 조정과 데이터 품질</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">선호 학습과 RLHF</span></p>
</div>
</div>

---
layout: prism
heading: 선호 학습과 RLHF (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 30rem;" />

- 선호 수집: 프롬프트 $x\sim\rho$에 대해 참조 정책 $\pi_\mathrm{ref}$가 응답 둘을 내고 사람이 고릅니다. 보상 모델: 비교 데이터에서 $\hat r_\psi(x,y)$를 적합합니다. 정책 최적화는 식 (55.1):

$$
\max_\pi\ \mathbb{E}_{x\sim\rho}\Big\{\mathbb{E}_{y\sim\pi}\big[\hat r_\psi(x,y)\big]-\beta\,\mathrm{KL}\big(\pi(\cdot\mid x)\,\|\,\pi_\mathrm{ref}(\cdot\mid x)\big)\Big\}
$$

- 절대 점수가 아니라 쌍 비교를 묻는 이유: 척도의 표류가 상쇄되고, 최적해가 보상의 차이에만 의존하며, 사람들이 더 잘 일치합니다. 잃는 것은 "얼마나 나은지"입니다.

- 실패 지도(표 55.6)의 열 칸 가운데 여섯이 "무엇을 재는지", 넷이 "어떻게 최적화하는지"의 문제입니다.

---
layout: prism
heading: 선호 학습과 RLHF (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 주석자가 쌍 $(y_a,y_b)$에서 $a$를 고를 확률이 $p$이면 어떤 예측기도 그 쌍에서 $\max(p,1-p)$보다 잘 맞힐 수 없습니다. 식 (55.3):

$$
A=\mathbb{E}\big[p^2+(1-p)^2\big],\qquad \mathrm{Acc}^\star=\mathbb{E}\big[\max(p,1-p)\big]
$$

- $A$는 두 주석자가 일치할 확률로 관측할 수 있습니다. $p$가 모든 쌍에서 같으면 $\mathrm{Acc}^\star=\tfrac12+\tfrac12\sqrt{2A-1}$입니다.

- 실습: 잡음 $T=1.0$에서 참 보상 자신이 레이블을 맞히는 비율이 0.6429입니다. 보상 모델의 0.6220은 초라해 보이지만 상한의 95%입니다.

- 주석 잡음을 0.2에서 8로 올리면 최종 참 보상이 +0.693에서 +0.033이 됩니다. 주석자가 흔들리면 정책은 그만큼만 좋아집니다.

- 보상 모델의 정확도는 주석자 간 일치도와 함께 보고합니다.

---
layout: prism
heading: "플레이그라운드: 일치도가 정하는 천장"
---

<AgreementPlay />

---
layout: prism
heading: 선호 학습과 RLHF (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 주석자 집단 A는 참 보상만 보고, 집단 B는 참 보상과 정확히 직교인 문체 축에 이끌립니다. 집단 B의 비율을 0에서 1로 올립니다(표 55.9).

- 최종 정책의 문체 수준이 +0.0062에서 +0.9502로 갑니다. 참 보상은 +0.4988에서 +0.3302로 내려갑니다.

- 보상 모델 정확도는 0.6222에서 0.5459로 조금 떨어진 것처럼 보입니다. 우연 수준을 넘는 몫으로는 62%가 줄었습니다.

- 집계 방식이 결과를 바꿉니다. 브래들리–테리 최대우도는 모든 주석의 무게가 같고 모든 주석자의 효용이 같다고 가정합니다. 어느 집계가 옳은지는 기술이 답하지 않습니다.

</div>
</div>

---
layout: prism
heading: "연습: 파이프라인의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $N=7\times10^9$입니다. 사전학습 $2\times10^{12}$ 토큰과 지시 조정 $10^8$ 토큰의 학습 FLOPs($6ND$)는 각각 얼마이고 비는 얼마입니까?

- (b) 두 주석자의 일치도가 $A=0.68$입니다. $p$가 모든 쌍에서 같다고 보면 보상 모델 정확도의 상한은 얼마입니까? 보상 모델이 0.74를 얻었다면 우연 수준을 넘는 몫의 몇 %입니까?

- (c&#41; 조합 100개에서 균등하게 150개를 다시 뽑으면 서로 다른 조합은 평균 몇 개입니까? $0.99^{150}\approx0.221$입니다.

- (d) "예제 네 개로 지시 조정이 충분했다"는 보고를 받았습니다. 무엇을 더 물어야 합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 파이프라인의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $8.4\times10^{22}$과 $4.2\times10^{18}$, 비는 $2\times10^4$입니다. 지시 조정은 사전학습의 0.005%입니다.

- (b) $\mathrm{Acc}^\star=\tfrac12+\tfrac12\sqrt{0.36}=0.80$입니다. $(0.74-0.5)/(0.80-0.5)=80\%$입니다. 0.74라는 수만으로는 좋은지 나쁜지 알 수 없습니다.

- (c&#41; $100\times(1-0.221)\approx78$개입니다. 책의 실측 첫 회차와 같습니다. 한 회차에 22개가 사라집니다.

- (d) 무엇으로 평가했는지입니다. 형식을 재는 평가(선호 승률)라면 네 개로 포화합니다. 정답이 있는 과제의 정확도, 데이터의 품질, 필요한 능력이 사전학습에 있었는지를 함께 묻습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 네 단계 가운데 뒤의 단계가 앞의 능력을 지울 수 있습니다. 단계는 많을수록 좋은 것이 아닙니다.

- 형식은 예제 몇 개로 배우고 능력은 그렇지 않습니다. "소량이면 충분하다"는 형식을 재는 평가 위의 문장입니다.

- 보상 모델 정확도의 천장은 주석자 간 일치도입니다. 누가 주석했는지가 최종 정책을 정합니다.

<div class="sub-item">

원하는 것: 참 보상 / 대리 지표: 사람 주석 / 잰 격차: 주석 잡음 $T=0.2$이면 최종 참 보상 +0.693, $T=8$이면 +0.033(55.3.5항)

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 G · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">보상 모델, 정책 경사와 PPO, KL 제약</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">브래들리–테리 모델과 보상 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정책 경사와 PPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KL 제약이 하는 일</span></p>
</div>
</div>

---
layout: prism
heading: 브래들리–테리 모델 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (정의 55.4.1) 응답마다 실수 $r(x,y)$가 붙고 비교의 결과가 차이로만 정해집니다. 식 (55.4):

$$
P(y_a\succ y_b\mid x)=\sigma\big(r(x,y_a)-r(x,y_b)\big)
$$

- (명제 55.4.1) 음의 로그우도 $-\frac1n\sum_i\log\sigma(\Delta_i)$는 $r$에 대해 볼록입니다. 특징이 두 응답의 차인 로지스틱 회귀와 같습니다. 기울기의 계수 $\sigma(-\Delta_i)$ 때문에 이미 잘 맞히는 쌍은 거의 기여하지 않습니다.

- (명제 55.4.2) $r'(x,y)=r(x,y)+c(x)$는 모든 비교 확률과 최적 정책을 그대로 둡니다. 절대 보상은 식별되지 않습니다. "보상 모델의 평균 점수가 4.2다"는 아무 정보도 담지 않습니다.

- 손계산(55.4.4항): $y_1$이 $y_2$를 100번 가운데 70번, $y_2$가 $y_3$를 60번 이겼다면 $r_1-r_2=\log\tfrac{0.7}{0.3}=0.8473$, $r_2-r_3=0.4055$입니다. 비교하지 않은 쌍도 모델이 답합니다: $\sigma(1.2528)=0.7779$.

---
layout: prism
heading: 브래들리–테리 모델 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 26rem;" />

- 정확도와 최종 성능: 보상 모델 스무 개에서 홀드아웃 정확도와 최종 참 보상의 상관이 0.9745입니다. 그런데 오차의 위치를 바꾸면 정확도가 0.6063과 0.6081로 같은데 참 보상이 +1.0052와 +0.7700으로 갈립니다(표 55.10). 나쁜 응답을 위로 밀어 올리는 오차만 결과를 바꿉니다.

- 순환하는 선호($0\succ1$, $1\succ2$, $2\succ0$이 각각 0.8)를 넣으면 BT는 세 쌍 모두 0.5라고 답합니다. 순환은 잡음으로 보고됩니다.

- 보상 모델은 $\pi_\mathrm{ref}$가 뽑은 응답 위에서 학습되고, 정책은 그 분포를 떠나도록 최적화됩니다. 보상 모델이 가장 많이 쓰이는 곳이 가장 모르는 곳입니다.

---
layout: prism
heading: "실험: 손으로 맞추는 브래들리–테리"
---

<PyRunner>

```python
import numpy as np
sig = lambda z: 1 / (1 + np.exp(-z))
def fit(pairs, n_items=3, steps=4000, lr=0.5):                      # pairs: (이긴 쪽, 진 쪽, 횟수)
    r = np.zeros(n_items); total = sum(c for _, _, c in pairs)
    for _ in range(steps):
        g = np.zeros(n_items)
        for w, l, c in pairs:
            k = c * sig(-(r[w] - r[l])); g[w] -= k; g[l] += k        # 식 (55.6)
        r -= lr * g / total; r -= r.mean()                          # 게이지: 합이 0
    nll = -sum(c * np.log(sig(r[w] - r[l])) for w, l, c in pairs) / total
    return r, nll
r, nll = fit([(0, 1, 70), (1, 0, 30), (1, 2, 60), (2, 1, 40)])
print("55.4.4항의 판:  r =", np.round(r, 4), "  보지 않은 쌍 P(1 > 3) =", round(float(sig(r[0] - r[2])), 4))
shift = r + 13.19
print("상수를 더해도 비교 확률은 그대로:", round(float(sig(shift[0] - shift[1])), 4), round(float(sig(r[0] - r[1])), 4))
r, nll = fit([(0, 1, 80), (1, 0, 20), (1, 2, 80), (2, 1, 20), (2, 0, 80), (0, 2, 20)])
print("순환하는 선호:  r =", np.round(r, 4), "  음의 로그우도 =", round(float(nll), 4), "  (log 2 = 0.6931)")
h = -(0.8 * np.log(0.8) + 0.2 * np.log(0.2))
print(f"데이터가 허용하는 하한은 {h:.4f} 입니다. 모델은 세 쌍 모두 0.5 라고 답합니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">브래들리–테리 모델과 보상 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정책 경사와 PPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KL 제약이 하는 일</span></p>
</div>
</div>

---
layout: prism
heading: 정책 경사와 PPO (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (명제 55.5.1) 정책 경사는 식 (55.7)이고, 임의의 기준선 $b(x)$를 빼도 기댓값이 변하지 않습니다:

$$
\nabla_\theta J=\mathbb{E}_{x\sim\rho}\,\mathbb{E}_{y\sim\pi_\theta}\big[r(x,y)\,\nabla_\theta\log\pi_\theta(y\mid x)\big]
$$

- 그대로 쓰면 분산이 크고, 표본을 한 번밖에 못 쓰고, 큰 갱신이 정책을 무너뜨립니다. (정의 55.5.1) PPO는 중요도 비 $w_\theta=\pi_\theta/\pi_\mathrm{old}$와 이점 $A=r-b$로 식 (55.9)를 씁니다:

$$
L^\mathrm{CLIP}(\theta)=\mathbb{E}\Big[\min\big(w_\theta A,\ \mathrm{clip}(w_\theta,1-\epsilon,1+\epsilon)\,A\big)\Big]
$$

- $A>0$이고 $w_\theta>1+\epsilon$이면 기울기가 0입니다. 충분히 옮긴 방향으로는 더 밀지 않고, 반대 방향의 실수는 잘리지 않습니다.

- 1차원 확인: 행동 둘, $\pi_\mathrm{old}=0.5$, $\epsilon=0.2$이면 $\sigma(z)=0.6$에서 기울기가 꺼집니다.

---
layout: prism
heading: 정책 경사와 PPO (2/2)
---

<div style="display:grid; grid-template-columns: 0.9fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-5-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 보상에 상수 20을 더하면 참 기울기는 그대로인데 추정량의 분산이 770배가 됩니다. 기준선을 빼면 0.98배로 돌아옵니다(표 55.12). 기준선은 추정량이 잃은 불변성을 되돌리는 장치입니다.

- 에폭이 1이면 클리핑을 켜나 끄나 갱신이 완전히 같습니다. 중요도 비가 정확히 1이기 때문입니다(표 55.13).

- 에폭 16에서 갱신 노름이 11.1에서 1.54로 줄어듭니다. 같은 배치를 재사용해 부풀린 갱신의 크기입니다.

- 최고 성능은 기준선을 붙인 REINFORCE가 높습니다(+1.0718 대 +1.0100). 학습률 256에서 클리핑이 없으면 +0.5366, 있으면 +0.8368입니다. 클리핑이 지키는 것은 분산이 아니라 붕괴입니다.

</div>
</div>

---
layout: prism
heading: "실험: 기준선이 되돌리는 불변성"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); K = 8
r = rng.normal(size=K); z = rng.normal(size=K) * 0.5; pi = np.exp(z) / np.exp(z).sum()
true_grad = pi * (r - pi @ r)                                       # 소프트맥스 정책의 정확한 정책 경사
def estimate(shift, baseline, batch=64, reps=2000):
    ys = rng.choice(K, size=(reps, batch), p=pi)
    rew = r[ys] + shift
    if baseline: rew = rew - rew.mean(axis=1, keepdims=True)        # 배치 평균을 기준선으로
    onehot = np.eye(K)[ys]                                          # grad log pi(y) = onehot(y) - pi
    g = (rew[..., None] * (onehot - pi)).mean(axis=1)
    return np.abs(g.mean(0) - true_grad).max(), g.var(axis=0).sum()
print("더한 상수   기준선    편향 (최대)    분산의 합    분산비")
base = estimate(0, False)[1]
for shift, b in [(0, False), (1, False), (5, False), (20, False), (20, True)]:
    bias, var = estimate(shift, b)
    print(f"{shift:6d}     {'있음' if b else '없음'}     {bias:9.4f}    {var:9.4f}   {var / base:8.1f}")
print("참 기울기는 상수 이동에 불변입니다. 추정량은 그렇지 않고, 기준선이 그 불변성을 되돌립니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">브래들리–테리 모델과 보상 모델</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정책 경사와 PPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">KL 제약이 하는 일</span></p>
</div>
</div>

---
layout: prism
heading: KL 제약이 하는 일 (1/3)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 55.6.1) $\max_\pi\{\mathbb{E}_\pi[r]-\beta\,\mathrm{KL}(\pi\|\pi_\mathrm{ref})\}$의 해는 유일하며 식 (55.12):

$$
\pi^\star(y\mid x)=\frac{1}{Z_\beta(x)}\,\pi_\mathrm{ref}(y\mid x)\exp\Big(\frac{r(x,y)}{\beta}\Big)
$$

- 증명은 한 줄입니다. 목적함수를 $-\beta$로 나누면 식 (55.13):

$$
\mathcal{F}(\pi)=\mathrm{KL}(\pi\,\|\,\pi^\star)-\log Z_\beta
$$

- KL은 $\pi=\pi^\star$에서만 0입니다. $\beta\to\infty$이면 $\pi_\mathrm{ref}$로, $\beta\to0^+$이면 $r$의 최대점으로 갑니다(명제 55.6.2).

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: KL 제약이 하는 일 (2/3)
---

<div style="display:grid; grid-template-columns: 0.9fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch55-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 참 보상으로 최적화해도 손잡이 하나에 보상, 참조로부터의 거리, 다양성이 함께 움직입니다. $\beta=0.03$에서 응답 32개 가운데 27개의 확률이 $10^{-4}$ 아래입니다.

- 편향이 있는 대리 보상(문체와의 순위 상관 +0.65)으로 최적화하면 참 보상이 +0.7971에서 정점을 찍고 내려옵니다. 대리 보상은 계속 오릅니다(표 55.17).

- 같은 참 보상에서 역방향 KL의 해는 어떤 응답의 확률을 $10^{-114}$까지 내리고, 순방향은 $10^{-6}$이 한계입니다. 다양성의 감소는 부작용이 아니라 목적함수가 요구한 것입니다.

- 나쁜 참조 정책에 묶으면 KL 예산 1.0에서 −0.2258에 머뭅니다(좋은 참조는 +0.9076).

</div>
</div>

---
layout: prism
heading: KL 제약이 하는 일 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- "KL 제약이 보상 해킹을 막는다"는 9부 오개념의 다섯째 항목입니다. 막지 못하고 늦출 뿐입니다(55.6.6항).

- 첫째, 정점의 위치를 모릅니다. 그 정점은 참 보상 곡선의 정점인데 참 보상은 보이지 않습니다. 대리 보상은 끝까지 단조 증가합니다.

- 둘째, 예산이 곧 성능입니다. KL을 0.29로 조이면 참 보상이 +0.2243, 정점의 28%에 그칩니다.

- 셋째, 제약은 이동을 늦출 뿐 방향을 바꾸지 못합니다. 문체 수준은 KL과 함께 단조 증가합니다.

- 제약에는 방향이 없습니다. "KL 제약이 있으니 안전하다"는 참조 정책이 안전할 때만 참입니다. 정렬의 품질 상한은 상당 부분 지시 조정까지 마친 모델이 정합니다.

<div class="sub-item">

원하는 것: 정렬 / 대리 지표: KL 제약 / 잰 격차: 예산을 늘리면 참 보상이 정점을 지나고, 제약은 그 위치를 모름(55.6.6항)

</div>

---
layout: prism
heading: "플레이그라운드: 네 응답 밴딧의 최적 정책"
---

<KlPolicyPlay />

---
layout: prism
heading: "연습: 보상 모델과 최적 정책"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 한 프롬프트에서 $y_1$이 $y_2$를 100번 가운데 80번, $y_2$가 $y_3$를 60번 이겼습니다. $r_1-r_2$, $r_2-r_3$, 그리고 비교하지 않은 $P(y_1\succ y_3)$을 구하세요. $\ln4\approx1.386$, $\ln1.5\approx0.405$입니다.

- (b) 행동 둘, $\pi_\mathrm{old}=0.5$인 판에서 $\epsilon=0.1$이면 클리핑은 어느 확률에서 걸립니까? 에폭이 1이면 클리핑은 몇 번 발동합니까?

- (c&#41; 응답 둘, $\pi_\mathrm{ref}=(0.5,0.5)$, $r=(0,1)$입니다. $\beta=1$과 $\beta=0.5$에서 최적 정책을 구하세요. $e\approx2.718$, $e^2\approx7.389$입니다.

- (d) 보상 모델 둘의 홀드아웃 정확도가 0.606과 0.608입니다. 어느 쪽으로 최적화해도 결과가 비슷하다고 말할 수 있습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 보상 모델과 최적 정책"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $r_1-r_2=\ln\tfrac{0.8}{0.2}=1.386$, $r_2-r_3=0.405$입니다. $P(y_1\succ y_3)=\sigma(1.792)=6/7\approx0.857$입니다. 이행성을 가정했기 때문에 나오는 답입니다.

- (b) $w=1.1$, 곧 확률 0.55에서 걸립니다. 에폭이 1이면 $w\equiv1$이므로 한 번도 발동하지 않습니다.

- (c&#41; $\pi^\star\propto\pi_\mathrm{ref}e^{r/\beta}$입니다. $\beta=1$: $(1,e)/(1+e)=(0.269,0.731)$. $\beta=0.5$: $(1,e^2)/(1+e^2)=(0.119,0.881)$.

- (d) 없습니다. 표 55.10에서 정확도가 같은 두 모델의 최종 참 보상이 +1.0052와 +0.7700이었습니다. 오차가 나쁜 응답을 위로 올리는지를 따로 봐야 합니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 브래들리–테리 모델은 보상의 차이만 식별하고, 순환하는 선호를 잡음으로 보고합니다. 정확도는 오차의 위치를 보지 못합니다.

- 기준선은 추정량의 불변성을 되돌리고, 클리핑은 표본을 재사용할 때의 붕괴를 막습니다.

- KL 벌점이 있는 문제의 해는 $\pi_\mathrm{ref}\,e^{r/\beta}$입니다. 이 한 줄이 다음 주 DPO의 출발점입니다.

- KL 제약은 보상 해킹을 늦출 뿐이고, 참조 정책이 나쁘면 나쁜 곳에 묶어 둡니다.

- 강의 뒤 읽기: 55.1–55.6절. 다음 주: 55장 뒤 절반(AI 피드백, 굿하트와 보상 해킹, DPO, 추론 시간 정렬, 정렬세).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
