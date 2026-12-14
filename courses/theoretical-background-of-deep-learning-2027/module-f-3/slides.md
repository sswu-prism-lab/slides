---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module F3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 F · 3주차: 공정성과 편향</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F3</span> <span class="text-gray-900 dark:text-gray-100">공정성과 편향</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F4</span> <span style="color:#9aa0a6;">프라이버시와 기억</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">무엇을 공정이라 부를 것인가 (51.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">상충 불가능성 정리 (51.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">편향의 원천 (51.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">완화의 세 단계 (51.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최악 집단 최적화 (51.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">다른 목표와의 충돌 (51.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 지난주(49.3절): 지름길은 학습 분포에서만 성립하는 상관이었습니다. i.i.d. 정확도가 좋아지는 동안 최악 집단이 나빠졌습니다.

- 49.5절: 집단 DRO와 불변 위험 최소화는 집단이나 환경의 구분을 알아야 했습니다.

- 본 과정 30회(50장): 보정은 같은 점수가 같은 뜻을 갖는 성질이었습니다.

- 39.1절(모듈 B): 롱테일 표본의 암기는 일반화에 필요했습니다.

<div class="sub-item">

오늘은 보호 속성 $A$가 들어옵니다. 집단 사이에서 무엇이 같아야 하는지를 정의하고, 그 정의들이 함께 성립할 수 있는지를 봅니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- "공정하다"를 수식으로 적으면 몇 가지가 나옵니까? 같은 모델이 그 모두를 만족할 수 있습니까?

- 지표가 나쁘게 나왔을 때 모델을 고치면 됩니까?

- 보호 속성을 입력에서 빼면 보호 속성을 쓰지 않는 것입니까?

- 프라이버시를 지키는 학습은 누구의 성능을 먼저 깎습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">무엇을 공정이라 부를 것인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상충 불가능성 정리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">편향의 원천</span></p>
</div>
</div>

---
layout: prism
heading: 무엇을 공정이라 부를 것인가 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- (정의 51.1.1) 보호 속성 $A$, 참 결과 $Y$, 예측 $\hat Y$에 대해 세 계열은 조건부 독립 하나씩입니다.

$$
\text{독립: }\hat Y\perp A,\qquad\text{분리: }\hat Y\perp A\mid Y,\qquad\text{충분: }Y\perp A\mid\hat Y
$$

- 이진 분류에서는 각각 선발률 $\Pr(\hat Y=1\mid A=a)$가 같음, $(\mathrm{TPR}_a,\mathrm{FPR}_a)$가 같음, $(\mathrm{PPV}_a,\mathrm{NPV}_a)$가 같음입니다.

- 차이는 조건화하는 변수 하나입니다. 독립은 $Y$를 의심하고, 분리는 $Y$를 믿고, 충분은 $\hat Y$의 뜻만 따집니다(표 51.2). 지표를 고르는 일은 규범적 선택입니다.

---
layout: prism
heading: 무엇을 공정이라 부를 것인가 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 51.3: 두 집단의 차이는 기저율(0.3475와 0.6553)뿐입니다. 모델은 참 사후확률과 거의 같습니다.

- 독립 위반($|\Delta$선발$|$)은 0.2772, 분리 위반($|\Delta$TPR$|$)은 0.0089, 충분 위반($|\Delta$PPV$|$)은 0.0584입니다. 같은 모델이 지표에 따라 다른 판정을 받습니다.

- 개인 공정성(정의 51.1.2): $|f(x)-f(x')|\leq L\,d(x,x')$. 유사성 척도 $d$를 정하는 것이 곧 원래 물음입니다.

- 어느 계열인지, 나머지 두 계열의 값, 고른 근거를 함께 적습니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇을 공정이라 부를 것인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">상충 불가능성 정리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">편향의 원천</span></p>
</div>
</div>

---
layout: prism
heading: 상충 불가능성 정리 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

- (보조정리 51.2.1, 숄데초바 항등식) 임의의 이진 분류기와 임의의 집단에 대해 식 (51.6):

$$
\mathrm{FPR}=\frac{p}{1-p}\cdot\frac{1-\mathrm{PPV}}{\mathrm{PPV}}\cdot(1-\mathrm{FNR})
$$

<div class="sub-item">

$\mathrm{TP}=np(1-\mathrm{FNR})$, $\mathrm{FP}=n(1-p)\mathrm{FPR}$이고 $(1-\mathrm{PPV})/\mathrm{PPV}=\mathrm{FP}/\mathrm{TP}$입니다. 가정이 없습니다.

</div>

- (정리 51.2.2) 기저율이 다르고($p_0\neq p_1$) 예측이 완벽하지 않으면 예측값 동등($\mathrm{PPV}_0=\mathrm{PPV}_1$)과 승산 균등(TPR, FPR이 같음)은 함께 성립하지 않습니다. 항등식을 두 집단에 적용해 나누면 $p_0/(1-p_0)=p_1/(1-p_1)$이 됩니다.

- (정리 51.2.3) $p_0\neq p_1$이면 독립과 분리가 함께 성립하는 것은 $\mathrm{TPR}=\mathrm{FPR}$일 때뿐입니다. 식 (51.7): $\Pr(\hat Y=1\mid A=a)=\mathrm{FPR}+p_a(\mathrm{TPR}-\mathrm{FPR})$.

- 탈출구는 기저율이 같거나, 예측이 완벽하거나, 예측이 무의미한 경우입니다. 물음은 "무엇을 포기할 것인가"로 바뀝니다.

---
layout: prism
heading: "플레이그라운드: 기저율과 세 계열"
---

<ImpossibilityPlay />

---
layout: prism
heading: 상충 불가능성 정리 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 51.5: 모델을 학습하지 않고 참 사후확률을 점수로 썼습니다. 항등식은 $4.2\times10^{-17}$의 차이로 성립합니다.

- 집단별 문턱을 자유롭게 골라도 네 위반량의 최댓값은 기저율 차이 0에서 0.0056, 0.5에서 0.2396 아래로 내려가지 않습니다.

- 기저율 차이 0.4에서 독립을 강제하면 $|\Delta$PPV$|$가 0.4317, 정확도가 0.7954입니다. 예측값 동등을 강제하면 $|\Delta$선발$|$이 0.4439입니다.

- 재범 예측 논쟁에서 한쪽은 거짓양성률의 차이를, 다른 쪽은 예측값 동등을 말했습니다. 정리에 의해 둘 다 참일 수밖에 없었습니다.

</div>
</div>

---
layout: prism
heading: "실험: 가장 좋은 예측기로 세 계열을 재기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 200000
def group(p):                                                     # 기저율 p 인 집단. 점수는 참 사후확률
    y = rng.random(n) < p; x = rng.normal(size=n) + np.where(y, 1.5, -1.5)
    s = 1 / (1 + (1 - p) / p * np.exp(-3 * x)); return y, s
def stats(y, s, t):
    yh = s > t; tp, fp, fn = (yh & y).sum(), (yh & ~y).sum(), (~yh & y).sum()
    return dict(sel=yh.mean(), tpr=tp / (tp + fn), fpr=fp / (~y).sum(), ppv=tp / (tp + fp), p=y.mean())
g0, g1 = group(0.3), group(0.7); a, b = stats(*g0, 0.5), stats(*g1, 0.5)
ident = a["p"] / (1 - a["p"]) * (1 - a["ppv"]) / a["ppv"] * a["tpr"]
print(f"항등식 (51.6): 실측 FPR = {a['fpr']:.10f},  우변 = {ident:.10f}")
show = lambda u, v: "  ".join(f"|d {k}| = {abs(u[k] - v[k]):.4f}" for k in ("sel", "tpr", "fpr", "ppv"))
print("공통 문턱 0.5:      ", show(a, b))
t1 = np.quantile(g1[1], 1 - a["sel"]); c = stats(*g1, t1)         # 집단 1의 문턱을 옮겨 선발률을 맞춘다
print(f"선발률을 맞춤 (집단 1의 문턱 {t1:.3f}):", show(a, c))
print("독립을 맞추면 분리와 충분이 벌어집니다. 점수는 참 사후확률이므로 더 좋은 모델은 없습니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇을 공정이라 부를 것인가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상충 불가능성 정리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">편향의 원천</span></p>
</div>
</div>

---
layout: prism
heading: 편향의 원천 (1/2)
---

<style>
.slidev-layout td, .slidev-layout th { padding: 0.16rem 0.6rem; }
</style>

<style>
.slidev-layout ul > li { margin-top: 0.5em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 27rem;" />

- 지표가 나쁘게 나왔다는 것은 진단이 아니라 증상입니다. 원천마다 개입할 수 있는 단계가 다릅니다(표 51.8).

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.78em;">

| 원천 | 유효한 개입 | 듣지 않는 개입 | 실측 서명 |
|---|---|---|---|
| 역사적 | 정책 결정(무엇을 목표로 둘지) | 모델 수정 | $\lvert\Delta$선발$\rvert$ 0.3557만 |
| 표본 | 소수 집단 추가 수집, 재가중 | 후처리 | 단독으로는 거의 없음 |
| 측정 | 측정 절차 개선, 집단별 모델 | 문턱 조정 | 정확도 $-0.07$, $\lvert\Delta$TPR$\rvert$ 0.1385 |
| 레이블 | 레이블 생성 과정의 감사 | 어떤 모델 개입도 | 방향에 따라 다름 |
| 집계 | 집단별 모델, 상호작용 항 | 재가중 | 정확도 $-0.014$ |

</div>

---
layout: prism
heading: 편향의 원천 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 51.10: 대칭인 기준선에서 원천을 하나씩 주입하고 참 자격으로 채점했습니다.

- 표본 편향과 집계 편향은 따로 있을 때 조용하고 함께 있을 때 뭅니다. 두 집단의 최적 규칙이 다르면 소수 집단 표본이 1,729개여도 격차 0.0626이 남습니다.

- 레이블이 대리일 때 체계적 누락과 $A$의 대리 지표가 함께 있으면 $|\Delta$TPR$|$이 0.1687입니다.

- 측정 편향에서 후처리로 $|\Delta$TPR$|$을 0으로 만들면 최악 집단이 0.8036에서 0.7089로 내려갑니다. 문턱을 옮기는 것은 오류의 종류를 바꿀 뿐입니다.

</div>
</div>

---
layout: prism
heading: "연습: 혼동 행렬과 항등식"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 한 집단 1,000명의 혼동 행렬이 TP 270, FP 30, FN 30, TN 670입니다. 기저율, 선발률, TPR, FPR, PPV를 구하세요.

- (b) (a)의 수로 식 (51.6)을 확인하세요.

- (c&#41; 두 집단의 기저율이 0.3과 0.7이고 승산 균등이 성립합니다($\mathrm{FNR}=0.1$, $\mathrm{FPR}=0.05$). 두 집단의 PPV를 구하세요. $\mathrm{PPV}_a=\big(1+\frac{1-p_a}{p_a}\cdot\frac{\mathrm{FPR}}{1-\mathrm{FNR}}\big)^{-1}$입니다.

- (d) $|\Delta$선발$|$만 크고 $|\Delta$TPR$|$이 작습니다. 표 51.8의 어느 원천이고, 모델은 무엇을 잘못했습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 혼동 행렬과 항등식"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 기저율 0.30, 선발률 0.30, $\mathrm{TPR}=270/300=0.90$, $\mathrm{FPR}=30/700\approx0.043$, $\mathrm{PPV}=270/300=0.90$입니다.

- (b) $\frac{0.3}{0.7}\times\frac{0.1}{0.9}\times0.9=0.0429$로 FPR과 같습니다. 네 수에서 나온 지표들이라 서로 독립일 수 없습니다.

- (c&#41; $\mathrm{PPV}_0=(1+\tfrac{0.7}{0.3}\times\tfrac{0.05}{0.9})^{-1}\approx0.885$, $\mathrm{PPV}_1=(1+\tfrac{0.3}{0.7}\times\tfrac{0.05}{0.9})^{-1}\approx0.977$입니다. 승산이 같은데 양성 예측의 뜻이 0.09 벌어집니다.

- (d) 역사적 편향입니다. 기저율의 차이가 그대로 통과한 것이고 모델은 아무 잘못도 하지 않았습니다. 유효한 개입은 모델 수정이 아니라 무엇을 목표로 둘지의 결정입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 세 계열은 조건화하는 변수 하나씩만 다른 조건부 독립입니다. 같은 모델이 계열에 따라 다른 판정을 받습니다.

- 기저율이 다르면 세 계열 가운데 어느 둘도 의미 있는 예측기에서 함께 성립하지 않습니다. 증명은 혼동 행렬의 항등식입니다.

- 편향의 원천마다 서명과 개입 지점이 다릅니다. 지표를 0으로 만드는 일과 문제를 고치는 일은 다릅니다.

- 선택이 불가피하므로 무엇을 선택했는지를 적습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 F · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">완화, 최악 집단, 목표들의 충돌</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">완화의 세 단계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최악 집단 최적화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">다른 목표와의 충돌</span></p>
</div>
</div>

---
layout: prism
heading: 완화의 세 단계 (1/2)
---

<style>
.slidev-layout td, .slidev-layout th { padding: 0.16rem 0.6rem; }
</style>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.8em;">

| 단계 | 대표 방법 | 요구 권한 | 못 하는 것 |
|---|---|---|---|
| 전처리 | 재가중, 재표본화, 표현 변환 | 학습 데이터 | 목표 위반량을 직접 지정 |
| 학습 중 | 제약, 벌점, 적대적 제거 | 학습 파이프라인 | 비용 구조가 바뀔 때 재사용 |
| 후처리 | 집단별 문턱, 점수 변환 | 점수와 추론 시점의 $A$ | $A$를 쓸 수 없는 관할에서 사용 |

</div>

- (명제 51.4.1) 점수가 고정되어 있으면 승산 균등 제약 아래 정확도를 최대화하는 규칙은 집단별 문턱입니다.

- 요구 권한이 방법을 고르는 첫 제약입니다. 집단별 문턱은 여러 관할에서 금지되어 있습니다. 그 제약은 법이 정합니다.

---
layout: prism
heading: 완화의 세 단계 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 51.9: 기저율 0.30 대 0.70입니다. 모델은 $A$를 입력으로 받지 않는데 특징만으로 $A$를 맞히는 정확도가 0.9790입니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 후처리만이 목표 위반량에 닿습니다. 위반 0.06 근처에서 후처리 0.8286, 벌점 0.7906이고 적대적 제거는 붕괴합니다(0.5038).

- $|\Delta$선발$|$을 0.30에서 0.01로 줄이면 $|\Delta$TPR$|$이 0.05에서 0.26, $|\Delta$PPV$|$가 0.15에서 0.41로 커집니다.

- 보고할 값은 $\lambda$가 아니라 목표 위반량과 실제 달성치입니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">완화의 세 단계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최악 집단 최적화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">다른 목표와의 충돌</span></p>
</div>
</div>

---
layout: prism
heading: 최악 집단 최적화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- 그룹 DRO, 식 (51.8): 평균 대신 가장 나쁜 집단의 위험을 최소화합니다.

$$
\min_\theta\max_gR_g(\theta)=\min_\theta\max_{q\in\Delta_G}\sum_gq_gR_g(\theta)
$$

- 선형 함수의 단체 위 최댓값은 꼭짓점에서 달성됩니다. $q$를 지수 기울기로 부드럽게 추적해 진동을 누릅니다.

- 49.3절의 지름길과 같은 구조입니다. 학습 분포에서만 성립하는 상관이 깨지는 표본들이 곧 소수 집단입니다(그림 51.10). 집단 표시가 없으면 "어려운 표본이 소수 집단"이라는 가정에 기댑니다(JTT).

---
layout: prism
heading: 최악 집단 최적화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 51.16: ERM은 i.i.d. 평균 0.9337, 균형 분포의 최악 집단 0.4182입니다. 그룹 DRO는 0.8385와 0.8319입니다. 평가 분포에 따라 판정이 뒤집힙니다.

- 지름길 좌표를 지운 모델의 최악 집단이 0.8416입니다. 원인이 지름길임을 대조군이 확인합니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 집단 정의가 격차를 정합니다. $A$만으로 나누면 두 모델의 격차가 0.1479, $A\times Y$로 나누면 0.4137입니다. 무작위 분할도 0.1361입니다.

- 집단 정의, 평가 분포, 평균의 손실을 함께 보고합니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: "실험: 평균과 최악 집단"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def data(n, rho):                                                 # 핵심 특징 x1 (잡음 큼), 지름길 x2 (확률 rho 로 y 와 일치)
    y = rng.integers(0, 2, n) * 2 - 1; a = np.where(rng.random(n) < rho, y, -y)
    X = np.stack([y + 1.0 * rng.normal(size=n), a + 0.3 * rng.normal(size=n), np.ones(n)], 1); return X, y, a
def fit(X, y, w_s):                                               # 가중 로지스틱 회귀
    w = np.zeros(3)
    for _ in range(2000): w -= 0.3 * (X * (-y * w_s / (1 + np.exp(y * (X @ w))))[:, None]).mean(0)
    return w
Xtr, ytr, atr = data(20000, 0.9); Xte, yte, ate = data(20000, 0.5)
gid = (atr == ytr); wt = np.where(gid, 1 / gid.mean(), 1 / (1 - gid.mean())) / 2     # 소수 집단의 비중을 올린다
print("방법        i.i.d. 평균   균형 평균   균형 최악 집단   지름길/핵심 계수비")
for name, ws in [("ERM", np.ones(len(ytr))), ("재가중", wt)]:
    w = fit(Xtr, ytr, ws); acc = lambda X, y, m: ((X[m] @ w > 0) == (y[m] > 0)).mean()
    iid = acc(Xtr, ytr, slice(None)); bal = acc(Xte, yte, slice(None))
    worst = min(acc(Xte, yte, (ate == s) & (yte == t)) for s in (-1, 1) for t in (-1, 1))
    print(f"{name}:  {iid:10.4f}  {bal:10.4f}  {worst:12.4f}  {abs(w[1] / w[0]):14.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">완화의 세 단계</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최악 집단 최적화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">다른 목표와의 충돌</span></p>
</div>
</div>

---
layout: prism
heading: 다른 목표와의 충돌 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 20rem;" />

- 공정성, 정확도, 프라이버시, 강건성은 같은 자원을 두고 다툽니다(그림 51.12).

- DP-SGD의 기울기 절단과 잡음은 드물게 나타나는 패턴을 먼저 지웁니다. 소수 집단의 패턴이 그것입니다. 표 51.20: 잡음을 0에서 80으로 올리면 소수 집단 정확도가 $-0.1425$, 다수 집단이 $-0.1047$ 움직이고 $|\Delta$TPR$|$이 0.0843에서 0.3235가 됩니다.

- 39.1절과 부딪힙니다. 롱테일의 암기가 일반화에 필요한데 DP-SGD는 그 암기를 막습니다. 평균만 보고하면 이 차이가 보이지 않습니다.

---
layout: prism
heading: 다른 목표와의 충돌 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch51-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 인과적 공정성: 직접 경로를 끊어도 격차의 대부분이 남습니다. 남은 간접 경로를 차별로 볼지는 데이터가 답하지 않습니다.

- 표 51.21: ERM은 정확도 0.9240, 최악 집단 0.8826입니다. DP($\sigma=30$)는 최악 집단이 0.8381입니다.

- 조합은 따로 잽니다. 두 개입을 겹친 값은 각각의 값에서 예측되지 않습니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 교환을 정리하는 것까지가 기술의 몫입니다. 남기는 것은 기록의 형식입니다(모델 카드, 데이터 시트).

</div>
</div>

---
layout: prism
heading: "연습: 문턱, 집단, 교환"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 식 (51.7)에서 $\mathrm{TPR}=0.9$, $\mathrm{FPR}=0.1$이고 기저율이 0.3과 0.7이면 두 집단의 선발률은 얼마입니까? 독립을 만족시키려면 무엇을 포기해야 합니까?

- (b) "보호 속성을 입력에 쓰지 않았다"는 보고에 함께 있어야 할 수는 무엇입니까?

- (c&#41; 두 모델의 최악 집단 격차가 $A$로 나누면 0.15, $A\times Y$로 나누면 0.41, 무작위로 나누면 0.14입니다. 무엇을 읽습니까?

- (d) DP 잡음을 올리자 전체 정확도가 0.92에서 0.80으로, 소수 집단이 0.90에서 0.76으로 내려갔습니다. 평균만 보고하면 무엇이 가려집니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 문턱, 집단, 교환"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $0.1+0.3\times0.8=0.34$와 $0.1+0.7\times0.8=0.66$입니다. 선발률을 같게 하려면 집단마다 다른 TPR이나 FPR을 써야 하므로 분리를 포기합니다. 둘 다 지키는 길은 $\mathrm{TPR}=\mathrm{FPR}$뿐입니다.

- (b) 특징만으로 $A$를 맞히는 정확도입니다. 실측에서는 0.979였습니다. $A$를 빼도 $A$는 남아 있습니다.

- (c&#41; $A$만으로 나눈 분할은 무작위 분할과 거의 같은 값을 줍니다. 문제가 되는 집단은 $A\neq Y$인 칸이고, 그 칸을 따로 보아야 격차가 드러납니다. 집단 정의가 결론을 정합니다.

- (d) 소수 집단이 $-0.14$, 전체가 $-0.12$로 소수 집단이 더 다칩니다. 격차가 벌어지는 것이 평균에는 보이지 않습니다. 집단별 저하를 따로 보고합니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 완화는 전처리, 학습 중, 후처리의 세 지점에서 가능하고 요구 권한이 다릅니다. 후처리만 목표 위반량에 정확히 닿습니다. 한 계열을 줄이면 다른 계열이 커집니다.

- 최악 집단 문제는 지름길 문제와 같은 구조입니다. 집단 정의와 평가 분포를 밝히지 않으면 교환이 보이지 않습니다.

- 프라이버시와 공정성은 롱테일을 두고 반대 방향으로 당깁니다.

- 강의 뒤 읽기: 51.1–51.6절.

- 다음 주: 멤버십 추론 공격, 학습 데이터 추출(52.1–52.2절), 차등 프라이버시의 정의, DP-SGD와 그 대가(52.3–52.4절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
