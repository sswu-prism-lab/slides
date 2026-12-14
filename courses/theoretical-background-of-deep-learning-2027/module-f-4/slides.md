---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module F4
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 F · 4주차: 프라이버시와 기억</p>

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
heading: "모듈 F 일정: 신뢰성"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F1</span> <span style="color:#9aa0a6;">기계적 해석가능성</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F2</span> <span style="color:#9aa0a6;">분포 변화와 일반화 실패</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F3</span> <span style="color:#9aa0a6;">공정성과 편향</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F4</span> <span class="text-gray-900 dark:text-gray-100">프라이버시와 기억</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F5</span> <span style="color:#9aa0a6;">프라이버시의 설계 · 8부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">멤버십 추론 공격 (52.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">학습 데이터 추출 (52.2절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">차등 프라이버시 (52.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">DP-SGD와 그 대가 (52.4절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 지난주(51.6절): DP-SGD는 드문 패턴을 먼저 지우고, 그것이 소수 집단의 패턴이었습니다. 공정성을 재려면 보호 속성을 모아야 한다는 긴장도 남았습니다.

- 39.1절(모듈 B): 기억은 그 표본을 빼면 예측이 얼마나 달라지는가로 정의했습니다. 롱테일의 암기는 일반화에 필요했습니다.

- 12.5절: 기울기 절단은 배치 기울기의 노름을 잘라 최적화를 안정시켰습니다.

- 본 과정 32회(48장): 약하게 구현한 공격은 위험을 과소평가했습니다.

<div class="sub-item">

오늘은 모델이 학습 데이터에 대해 무엇을 흘리는지입니다. 앞의 절반은 공격으로 하한을 재고, 뒤의 절반은 정의로 상한을 둡니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- "이 사람의 데이터가 학습에 쓰였는가"를 맞히는 공격의 정확도가 51%이면 안전합니까?

- 모델에서 학습 데이터를 뽑아내지 못했다면 기억되지 않은 것입니까?

- 차등 프라이버시는 무엇을 약속하고 무엇을 약속하지 않습니까?

- $\varepsilon$이 같은 두 모델은 같은 모델입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">멤버십 추론 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">학습 데이터 추출</span></p>
</div>
</div>

---
layout: prism
heading: 멤버십 추론 공격 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- (정의 52.1.1) 도전자가 $D\sim\mathcal{D}^n$으로 $\theta=\mathcal{A}(D)$를 학습하고, 동전에 따라 멤버($z\sim D$)나 비멤버($z\sim\mathcal{D}$)를 뽑습니다. 공격자는 $\theta$에 접근해 $\hat b$를 냅니다. 성능은 $(\mathrm{FPR},\mathrm{TPR})$의 곡선입니다.

- 손실 문턱 공격은 손실이 작으면 멤버라고 답합니다. 표본마다 난이도가 다르다는 사실을 무시합니다.

- LiRA는 그림자 모델 $M$개로 표본마다 IN과 OUT의 분포를 적합해 우도비를 냅니다. 쉬운 표본은 멤버가 아니어도 손실이 작습니다.

---
layout: prism
heading: 멤버십 추론 공격 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (명제 52.1.1) 학습 집합의 비율 $\alpha$를 확실하게 식별하고 나머지에는 무작위로 답하는 공격의 균형 정확도는 식 (52.1):

$$
\tfrac12\big(\mathrm{TPR}+1-\mathrm{FPR}\big)=\tfrac12\Big(\big[\alpha+(1-\alpha)\tfrac12\big]+1-\tfrac12\Big)=\tfrac12+\tfrac\alpha4
$$

- $\alpha=0.01$이면 0.5025로 우연과 구별되지 않습니다. 같은 공격의 $\mathrm{FPR}=0$에서의 TPR은 0.01입니다.

- 뒤집으면 $\alpha=4(a-\tfrac12)$입니다. 균형 정확도 0.51이면 학습 집합의 4%가 확실히 식별됩니다. 100만 명이면 4만 명입니다.

- 평균 지표는 집중된 위험을 감춥니다. 보고는 곡선으로, 특히 $\mathrm{FPR}\in[10^{-3},10^{-2}]$ 구간의 TPR로 합니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

<div class="sub-item">

"프라이버시가 보호된다"는 위협 모델과 그 아래의 정량적 값이 없으면 내용이 없는 문장입니다.

</div>

---
layout: prism
heading: "플레이그라운드: 평균이 감추는 위험"
---

<MiaAvgPlay />

---
layout: prism
heading: 멤버십 추론 공격 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 52.3: 균형 정확도는 손실 문턱 0.5848, LiRA 0.6450입니다. TPR@0.1%는 0.0000과 0.0125(우연의 12.5배)입니다.

- LiRA 상위 50개의 멤버 가운데 74.4%가 레이블이 뒤집힌 표본입니다(전체 13.4%). 위험은 특이 표본에 집중됩니다.

- 그림자 모델 8개에서 128개로: TPR@0.1%가 0.0015에서 0.0125로 8.3배입니다. 약한 공격은 위험을 과소평가합니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 레이블 잡음을 15배 늘리면 학습–시험 격차가 47% 커지는데 AUC는 그대로입니다. 과적합이 곧 취약성은 아닙니다.

</div>
</div>

---
layout: prism
heading: "실험: 1%가 완전히 노출되는 공격"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 400000
def low_fpr(member, other):                       # 점수로 정렬했을 때 위양성률 0.1%에서의 TPR
    return (member > np.quantile(other, 0.999)).mean()
def balanced(guess_m, guess_o):                   # 답(멤버라고 했는가)의 균형 정확도
    return (guess_m.mean() + 1 - guess_o.mean()) / 2
print("공격                       균형 정확도   식 (52.1)   TPR@0.1%   100만 명 중 식별")
m, o = rng.normal(0.05, 1, n), rng.normal(0, 1, n)                # 모두를 아주 조금씩 구별하는 공격
print(f"모두를 조금씩 구별          {balanced(m > 0.025, o > 0.025):.4f}        -        {low_fpr(m, o):.4f}")
for alpha in [0.001, 0.01, 0.04]:                 # 비율 alpha 만 확실히 식별하고 나머지에는 동전을 던진다
    known = np.arange(n) < alpha * n
    m, o = rng.normal(0, 1, n) + 20 * known, rng.normal(0, 1, n)
    acc = balanced(known | (rng.random(n) < 0.5), rng.random(n) < 0.5)
    row = f"{acc:.4f}     {0.5 + alpha / 4:.4f}     {low_fpr(m, o):.4f}   {int(alpha * 1e6):8d}"
    print(f"{100 * alpha:4.1f}%만 확실히 식별         " + row)
print("균형 정확도는 네 공격을 가르지 못합니다. 낮은 위양성률의 TPR이 가릅니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">멤버십 추론 공격</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">학습 데이터 추출</span></p>
</div>
</div>

---
layout: prism
heading: 학습 데이터 추출 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 멤버십 추론이 한 비트를 얻는다면 추출은 내용 전체를 얻습니다. 언어 모델과 확산 모델에서 실제로 일어납니다.

- (정의 52.2.1) 후보 공간 $\mathcal{R}$의 비밀 $s$를 모델의 로그우도로 정렬한 순위로 노출도를 정의합니다. 식 (52.2):

$$
\mathrm{exposure}(s)=\log_2|\mathcal{R}|-\log_2\mathrm{rank}(s)
$$

- 1위이면 $\log_2|\mathcal{R}|$로 최대이고, 무작위 순위이면 기댓값이 $\log_2e\approx1.44$ 근처입니다.

- 기억은 정도의 문제입니다. "추출되었는가"라는 이진값은 공격의 세기에 따라 뒤집힙니다.

- 검증 문제: 추출을 확인하려면 학습 데이터가 필요합니다. 그래서 실험은 심어 둔 비밀(카나리아)로 합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 학습 데이터 추출 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 52.7: 학습 데이터에 카나리아를 $k$번 심었습니다. 후보 공간은 $10^4$, 최대 노출도는 13.29입니다.

- 심지 않으면 순위 7658위, 노출도 0.38입니다. $k=4$에서 210위(5.57), $k=8$에서 3위(11.70), $k=16$에서 1위입니다.

- $k=4$의 비밀은 추출되지 않지만 이미 노출도 5.57만큼 기억되어 있습니다. 추출 가능성은 하한의 측정입니다. 보고는 노출도와 후보 공간의 크기로 합니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

- 중복 제거가 가장 효과적인 완화입니다. 저작권(25.6절), 유효 데이터 수(38.4절), 프라이버시의 세 동기가 같은 처방으로 모입니다.

</div>
</div>

---
layout: prism
heading: "연습: 평균 지표와 노출도"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 균형 정확도가 0.52인 멤버십 추론 공격이 보고되었습니다. 식 (52.1)의 공격이라면 학습 집합 50만 명 가운데 몇 명이 확실히 식별됩니까?

- (b) 후보 공간이 $10^4$일 때 순위 1위, 3위, 210위의 노출도를 구하세요. $\log_210^4\approx13.29$, $\log_23\approx1.58$, $\log_2210\approx7.71$입니다.

- (c&#41; "상위 10개를 뽑아 보았으나 비밀이 없었으므로 기억되지 않았다." 순위가 210위인 비밀에 대해 이 문장은 무엇을 놓칩니까?

- (d) 그림자 모델 8개로 잰 TPR@0.1%가 0.0015였습니다. 이 수를 위험의 상한으로 읽어도 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 평균 지표와 노출도"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\alpha=4\times0.02=0.08$이므로 4만 명입니다. 보고된 수는 "52%"입니다.

- (b) 13.29, $13.29-1.58=11.71$, $13.29-7.71=5.58$입니다. 무작위의 기댓값 1.44보다 훨씬 큽니다.

- (c&#41; 비밀은 후보 1만 개 가운데 상위 2%에 있습니다. 노출도 5.58만큼 이미 기억되어 있고, 중복이 조금 늘거나 공격이 세지면 추출됩니다. 추출 실패는 기억의 부재가 아닙니다.

- (d) 안 됩니다. 공격은 언제나 하한입니다. 그림자 모델을 128개로 늘리자 8.3배가 되었습니다. 상한을 말하려면 다음 회차의 정의가 필요합니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 멤버십 추론의 성능은 곡선입니다. 균형 정확도와 AUC는 소수에 집중된 위험을 감춥니다. 낮은 위양성률의 TPR을 봅니다.

- 위험은 특이한 표본에 몰려 있고, 그 표본들은 일반화에 필요하다고 했던 바로 그 표본들입니다.

- 노출도는 기억을 연속량으로 잽니다. 중복 횟수가 가장 큰 손잡이이고 중복 제거가 가장 효과적인 완화입니다.

- 공격으로 잰 것은 하한입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 F · 4주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">차등 프라이버시, DP-SGD</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">차등 프라이버시</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">DP-SGD와 그 대가</span></p>
</div>
</div>

---
layout: prism
heading: 차등 프라이버시 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.5em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 18.5rem;" />

- (정의 52.3.1) 한 사람의 기록 하나만 다른 두 데이터셋을 인접하다고 합니다. 무작위 기법 $\mathcal{M}$이 $(\varepsilon,\delta)$-DP라는 것은 모든 인접 쌍과 모든 출력 집합 $E$에 대해 식 (52.3):

$$
\Pr[\mathcal{M}(D)\in E]\leq e^\varepsilon\Pr[\mathcal{M}(D')\in E]+\delta
$$

- 최악의 경우에 대한 진술입니다. 내용은 "식별할 수 없다"가 아니라 "한 사람이 있고 없고가 출력 분포를 $e^\varepsilon$배 넘게 바꾸지 못한다"입니다.

- (명제 52.3.1) 민감도 $S=\max_{D\sim D'}|f(D)-f(D')|$인 질의에 $\mathrm{Lap}(S/\varepsilon)$를 더하면 $(\varepsilon,0)$-DP입니다. 밀도의 비가 삼각부등식으로 $e^{\varepsilon|f(D)-f(D')|/S}\leq e^\varepsilon$입니다.

---
layout: prism
heading: 차등 프라이버시 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 해석(52.3.3항): 공격자의 사전 승산이 $o$이면 사후 승산은 $[oe^{-\varepsilon},oe^\varepsilon]$ 안에 있습니다. 사후확률로 옮기면:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.85em;">

| $\varepsilon$ | 사전 0.10 | 사전 0.50 | $e^\varepsilon$ |
|---|---|---|---|
| 0.1 | $[0.091,0.109]$ | $[0.475,0.525]$ | 1.1 |
| 1.0 | $[0.039,0.232]$ | $[0.269,0.731]$ | 2.7 |
| 8.0 | $[0.000,0.997]$ | $[0.000,0.9997]$ | 2981 |

</div>

- $\varepsilon=8$이면 0.5에서 0.9997까지입니다. 최악의 공격자는 실제로 0.9909를 달성합니다(표 52.12).

- 조합: $k$번 질의하면 기본 조합은 $k\varepsilon_0$, 고급 조합은 $\sqrt k$ 규모입니다. $\varepsilon_0=0.1$, $k=2000$이면 고급 조합으로도 42.5입니다.

- DP는 "아무것도 알 수 없다"가 아닙니다. 집단 수준의 통계는 그대로 나갑니다.

---
layout: prism
heading: "플레이그라운드: ε와 공격자의 사후확률"
---

<PosteriorPlay />

---
layout: prism
heading: "플레이그라운드: 질의를 되풀이할 때의 예산"
---

<CompositionPlay />

---
layout: prism
heading: 차등 프라이버시 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 52.11: 1만 명 가운데 조건을 만족하는 사람 수를 셉니다(참값 3691, 민감도 1).

- 평균 절대오차는 $\varepsilon=0.1$에서 10.24, $\varepsilon=8$에서 0.13입니다. 큰 쪽도 1만 명의 0.1%입니다. 비싼 것은 질의를 여러 번 하는 것입니다.

- 부수 정보가 흐린 공격자는 0.51–0.54에 머뭅니다. 상한은 최악의 공격자에 대한 것입니다.

- "$\varepsilon=8$로 학습했다"에는 그 $\varepsilon$의 이론적 보장이 약하다는 사실과 경험적 결과를 함께 적습니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: "실험: 라플라스 기법의 보장과 오차"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); truth, m = 3691, 400000           # 참값. 한 사람을 빼면 3690 (민감도 1)
print("   eps    평균 절대오차   확률의 비의 최댓값 (실측)   e^eps    최선 공격의 정확도")
for eps in [0.1, 0.5, 1.0, 2.0, 8.0]:
    a = truth + rng.laplace(0, 1 / eps, m); b = truth - 1 + rng.laplace(0, 1 / eps, m)   # 인접한 두 데이터셋의 출력
    w = 1 / eps if eps < 4 else 0.5
    edges = np.arange(truth - 12 * w, truth + 12 * w, w)
    ha, hb = np.histogram(a, edges)[0], np.histogram(b, edges)[0]
    ok = (ha > 400) & (hb > 400); ratio = np.max(np.maximum(ha[ok] / hb[ok], hb[ok] / ha[ok]))
    attack = ((a > truth - 0.5).mean() + (b <= truth - 0.5).mean()) / 2    # 출력이 큰 쪽이면 '있다'고 답한다
    print(f"{eps:6.1f}  {np.abs(a - truth).mean():10.2f}  {ratio:16.2f}  {np.exp(eps):12.2f}  {attack:14.4f}")
print("구간 폭 때문에 실측한 비는 e^eps 보다 조금 작습니다. eps 가 크면 한 사람의 유무가 거의 드러납니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차등 프라이버시</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">DP-SGD와 그 대가</span></p>
</div>
</div>

---
layout: prism
heading: DP-SGD와 그 대가 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 푸아송 표집($q=B/n$)으로 뽑은 배치에서 표본별 기울기를 $c$로 자르고, 합에 표준편차 $\nu c$의 가우시안 잡음을 더합니다.

- 자르면 한 사람이 합을 최대 $c$만큼 바꿉니다. 민감도가 $c$이고, $\nu$는 거기에 곱하는 배율입니다.

<div style="margin: 0.3rem auto 0 auto; width: 66%; font-size: 0.85em;">

| | 12.5절의 절단 | DP-SGD의 절단 |
|---|---|---|
| 대상 | 배치 기울기 | 표본별 기울기 |
| 목적 | 최적화 안정 | 민감도 고정 |
| 문턱 | 크게 잡아도 무해 | 크면 잡음이 커집니다 |

</div>

- $\varepsilon$에는 $\nu$, $q$, $T$만 들어가고 $c$는 들어가지 않습니다. 그런데 $c$는 성능을 크게 바꿉니다.

- 회계는 알고리즘의 일부입니다. 같은 $(\nu,q,T)$라도 회계 방법에 따라 보고되는 $\varepsilon$이 몇 배 다릅니다($q$가 작을 때 $\varepsilon\propto q\sqrt T$).

- 표본별 기울기 때문에 메모리가 배치 크기 × 파라미터 수에 비례합니다.

---
layout: prism
heading: DP-SGD와 그 대가 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 52.14(드문 덩어리 9.7%): $\nu=15$에서 전체는 0.8438로 쓸 만한데 다수는 0.0394, 드문 쪽은 0.0852 내려갑니다. 2.2배입니다.

- 표 52.15: 공격이 우연 수준(AUC 0.4967)이 되는 $\nu=4$에서 시험 정확도도 0.5327입니다.

- 표 52.16: 절단을 0.1에서 10으로 바꾸면 $\varepsilon$은 0.20 그대로인데 드문 덩어리가 0.7033에서 0.5575로 무너집니다.

- "DP를 적용했다"에는 $(\nu,c,B,T,q)$, 회계 방법, 집단별 성능을 적습니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: "연습: 보장의 해석과 조합"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $\varepsilon=1$이고 공격자의 사전확률이 0.5입니다. 사후확률의 상한은 얼마입니까? $e\approx2.718$입니다.

- (b) 질의당 $\varepsilon_0=0.1$로 20번과 500번 질의합니다. 기본 조합의 $\varepsilon$은 각각 얼마입니까? 고급 조합의 값은 2.36과 15.99입니다. 어느 쪽을 씁니까?

- (c&#41; 민감도가 1인 셈 질의에 $\varepsilon=0.5$의 라플라스 잡음을 더합니다. 잡음의 척도와 평균 절대오차는 얼마입니까?

- (d) 두 모델이 모두 "$\varepsilon=0.19$"를 보고합니다. 한쪽은 전체 정확도 0.79, 다른 쪽은 0.59입니다. 무엇이 달랐을 수 있습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 보장의 해석과 조합"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 사후 승산이 $e^1$ 이하이므로 $2.718/3.718\approx0.731$입니다. 동전 던지기에서 73%까지입니다.

- (b) 2.0과 50.0입니다. 20번에서는 기본 조합(2.0)이, 500번에서는 고급 조합(15.99)이 작습니다. 작은 쪽이 유효한 상한입니다.

- (c&#41; 척도는 $S/\varepsilon=2$이고, 라플라스 분포의 평균 절대값은 척도와 같으므로 2명입니다. 1만 명 가운데 2명입니다.

- (d) 잡음 배율과 절단 문턱입니다. 표 52.16에서 $(\nu,B)$가 $(40,64)$인 설정과 $(100,128)$인 설정이 같은 $\varepsilon$을 냈습니다. 회계가 만드는 바닥값 때문이기도 합니다. $\varepsilon$만으로는 재현되지 않습니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 차등 프라이버시는 한 사람의 참여가 출력 분포에 미치는 영향의 상한입니다. $\varepsilon$은 공격자의 사후 승산이 움직일 수 있는 배율입니다.

- 질의를 되풀이하면 예산이 소진됩니다. 큰 $\varepsilon$의 이론적 보장은 약합니다.

- DP-SGD는 표본별 기울기를 자르고 잡음을 더합니다. 대가는 균등하지 않고 드문 표본이 먼저 다칩니다.

- $\varepsilon$만 보고해서는 재현되지 않습니다.

- 강의 뒤 읽기: 52.1–52.4절.

- 다음 주: 프라이버시, 효용, 공정성의 실제 설계(52.5절)와 8부 마무리(보고 규약표, 오개념 사전, 계산 다섯, 미해결 목록).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
