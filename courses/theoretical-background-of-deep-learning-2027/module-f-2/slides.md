---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module F2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 F · 2주차: 분포 변화와 일반화 실패</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F2</span> <span class="text-gray-900 dark:text-gray-100">분포 변화와 일반화 실패</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F3</span> <span style="color:#9aa0a6;">공정성과 편향</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 가지 분포 변화 (49.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">중요도 가중과 분산 폭발 (49.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지름길 학습 (49.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">분포 밖 탐지 (49.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">도메인 일반화와 불변 위험 (49.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">레이블 없는 성능 감시 (49.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 24.1절(모듈 E): 전이를 다루며 공변량 변화, 레이블 변화, 과제 변화를 구분했습니다. 미세조정 뒤 분포 밖 성능은 조용히 떨어졌습니다.

- 본 과정 30회(50장): 보정은 신뢰도가 정답률을 말해 주는 성질이었습니다.

- 본 과정 32회(48장): 방어는 알려진 공격에 대한 대응이었고, 적응적 공격 앞에서 다시 재야 했습니다.

- 지난주: 주장은 대조군, 명세, 개입과 함께 와야 검사할 수 있었습니다.

<div class="sub-item">

오늘은 학습 분포와 배포 분포가 다를 때입니다. 무엇이 달라졌는지에 따라 고칠 수 있는지가 갈립니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- "분포가 달라졌다"는 말이 가리키는 사건은 몇 가지이고, 어느 것을 레이블 없이 고칠 수 있습니까?

- 중요도 가중은 언제 쓸 수 없습니까?

- 모델이 엉뚱한 단서를 배우는 것은 결함입니까?

- 배포한 뒤 레이블 없이 성능이 떨어졌는지 알 수 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">세 가지 분포 변화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">중요도 가중과 분산 폭발</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지름길 학습</span></p>
</div>
</div>

---
layout: prism
heading: 세 가지 분포 변화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 28rem;" />

- (정의 49.1.1) 원천 $P$와 목표 $Q$에 대해. 공변량 변화: $P(x)\neq Q(x)$, $P(y\mid x)=Q(y\mid x)$. 레이블 변화: $P(y)\neq Q(y)$, $P(x\mid y)=Q(x\mid y)$. 개념 변화: $P(y\mid x)\neq Q(y\mid x)$.

- 앞의 둘은 무엇이 불변인지를 이름에 담고 있고, 셋째는 담을 것이 없습니다.

- (명제 49.1.1) $P(x)=Q(x)$이면서 $P(y\mid x)\neq Q(y\mid x)$이면 레이블 없는 목표 표본은 아무리 많아도 $Q$를 $P$와 구별하지 못합니다. $x$만의 통계량은 두 분포에서 같습니다.

---
layout: prism
heading: 세 가지 분포 변화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 49.2, 공변량: 오설정 $c=0$이면 목표 오라클과의 격차가 $+0.0002$, $c=0.9$이면 $+0.31$입니다. 중요도 가중이 전부 되찾지만 유효 표본이 $n$의 0.041배입니다.

- 레이블: BBSE(혼동행렬 $C$와 목표의 예측 분포 $q$로 $Cv=q$를 풉니다)로 0.7885가 0.9528로 오릅니다.

- 개념: 레이블 방향을 $90^\circ$ 돌리면 정확도가 0.4987입니다. 입력 분포 거리(MMD)는 0.00131 그대로입니다.

- 강건성 주장은 어느 유형인지와 그 근거를 함께 적습니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 분포 변화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">중요도 가중과 분산 폭발</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지름길 학습</span></p>
</div>
</div>

---
layout: prism
heading: 중요도 가중과 분산 폭발 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 25rem;" />

- 식 (49.1): $\mathbb{E}_q[\ell]=\mathbb{E}_p\big[\tfrac{q(x)}{p(x)}\ell\big]\approx\tfrac1n\sum_iw_i\ell_i$. 불편이지만 분산이 문제입니다. (정의 49.2.1) $\mathrm{ESS}=(\sum_iw_i)^2/\sum_iw_i^2$.

- (정리 49.2.1) 참 조건부가 모델족 안에 있으면 $P(x)$가 무엇이든 최대우도는 같은 $\theta^\star$로 갑니다. 중요도 가중은 변화가 아니라 오설정에 대한 대응입니다.

- (명제 49.2.2) $p=\mathcal{N}(0,I_d)$, $q=\mathcal{N}(\delta\mathbf{1},I_d)$이면 식 (49.2): $\mathbb{E}[\mathrm{ESS}]/n\to\exp(-\delta^2d)$. $\mathbb{E}_p[w^2]=\exp(\delta^2d)$에서 나옵니다. 지수 안에 차원이 있습니다.

---
layout: prism
heading: "플레이그라운드: 유효 표본 크기의 붕괴"
---

<EssPlay />

---
layout: prism
heading: 중요도 가중과 분산 폭발 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 49.4: $d=10$, $\delta=0.5$이면 표본 20,000개가 1,875개가 됩니다.

- $d=10$, $\delta=0.25$에서 편향은 $-0.0012$인데 한 번의 추정이 참값에서 20% 넘게 벗어났습니다.

- $\tau$에서 자르면 편향이 생기고 분산이 줍니다. RMSE는 $\tau=5$에서 최소입니다(0.0624 대 0.0685). <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

- 지지집합이 겹치지 않으면 가중은 정의되지 않습니다. 그때 최대 가중치는 오히려 내려갑니다. 큰 가중치를 받을 표본이 뽑히지 않았을 뿐입니다.

</div>
</div>

---
layout: prism
heading: "실험: 가중의 분산과 절단"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 20000
print("  delta    d    ESS/n (실측)   exp(-delta^2 d)   최대 가중치의 몫")
for delta, dim in [(0.1, 10), (0.2, 10), (0.3, 10), (0.5, 10), (0.2, 50)]:
    x = rng.normal(size=(n, dim)); w = np.exp(delta * x.sum(1) - dim * delta ** 2 / 2)    # q(x) / p(x)
    ess = w.sum() ** 2 / (w ** 2).sum()
    pred, top = np.exp(-delta ** 2 * dim), w.max() / w.sum()
    print(f"{delta:7.2f}  {dim:3d}   {ess / n:10.4f}   {pred:12.4f}   {top:12.4f}")
dim, delta, m = 10, 0.3, 500; f = lambda x: x.sum(1) ** 2 / dim       # 목표 분포에서 f 의 평균을 추정
truth = 1 + delta ** 2 * dim
print(f"\n가중치 절단 (d = {dim}, delta = {delta}, 표본 {m}개, 300회 반복, 참값 {truth:.2f})")
for tau in [np.inf, 40, 20, 10, 5]:
    est = []
    for _ in range(300):
        x = rng.normal(size=(m, dim)); w = np.minimum(np.exp(delta * x.sum(1) - dim * delta ** 2 / 2), tau)
        est.append((w * f(x)).mean())
    e = np.array(est) - truth; rmse = np.sqrt((e ** 2).mean())
    print(f"  tau = {tau:5}:  편향 {e.mean():+.4f}   표준편차 {e.std():.4f}   RMSE {rmse:.4f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 분포 변화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">중요도 가중과 분산 폭발</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지름길 학습</span></p>
</div>
</div>

---
layout: prism
heading: 지름길 학습 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (정의 49.3.1) 학습 분포에서 레이블을 잘 예측하지만 의도한 과제와 인과적으로 무관한 특징이 지름길입니다.

- (명제 49.3.1) 지름길이 레이블과 확률 $\rho$로 일치하고 핵심 특징만으로 얻는 정확도의 상한이 $a^\star$이면, $\rho>a^\star$일 때 지름길이 경험 위험을 더 낮춥니다. 경험 위험 최소화의 관점에서 지름길은 정답입니다.

<div class="sub-item">

읽기 쉬움도 작용합니다. 실습의 지름길은 에너지가 핵심 특징의 28배입니다. 같은 손실을 주는 두 해가 있으면 최적화는 쉬운 쪽으로 갑니다.

</div>

- 사례: 병원별 촬영 장비의 표지를 읽은 폐렴 진단, 병변 옆의 자를 읽은 피부 병변 분류, 부정어만 본 자연어 추론. 모두 사후에 발견되었습니다.

- 완화의 네 갈래(제거, 재가중, 증강, 목적함수)는 모두 지름길이 무엇인지, 또는 집단이나 환경의 구분을 미리 알아야 합니다. 의도하지 않은 것의 목록을 미리 만들 수는 없습니다.

---
layout: prism
heading: 지름길 학습 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 49.6: $16\times16$ 영상에 핵심 특징(진폭 0.30)과 지름길(진폭 1.2)을 함께 넣었습니다. $a^\star=0.9076$입니다.

- 지름길 추종 비율이 $\rho=0.90$의 0.3087에서 $\rho=0.95$의 0.5437로 문턱 근처에서 뜁니다.

- $\rho=0.95$: i.i.d. 정확도 0.9672, 최악 집단 0.5164입니다. 지름길을 지우면 0.9076과 0.9058입니다. <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span>

- 지운 데이터에 두 번째 지름길을 심으면 다시 0.9612와 0.5263입니다. 하나를 막으면 다른 것을 찾습니다.

</div>
</div>

---
layout: prism
heading: "연습: 유효 표본과 문턱"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 가중치가 $(1,1,1,1)$일 때와 $(3.7,0.1,0.1,0.1)$일 때의 ESS를 구하세요.

- (b) 식 (49.2)에서 $\delta=0.2$일 때 ESS가 $n$의 절반 아래로 내려가는 차원은 얼마부터입니까? $\ln2\approx0.693$입니다.

- (c&#41; 핵심 특징만으로 얻는 정확도의 상한이 0.91입니다. 지름길이 레이블과 일치하는 비율이 0.85일 때와 0.97일 때 경험 위험 최소화는 어느 쪽을 택합니까? 배포에서 일치 비율이 0.5가 되면 어떻게 됩니까?

- (d) 입력 분포 거리가 변하지 않았습니다. "분포 변화가 없다"고 말할 수 있습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 유효 표본과 문턱"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $16/4=4$와 $4^2/(13.69+0.03)\approx1.17$입니다. 표본은 넷인데 실질적으로 하나입니다.

- (b) $\exp(-0.04d)<\tfrac12$에서 $d>17.3$, 곧 18차원부터입니다. 좌표당 이동이 0.2뿐인데도 그렇습니다.

- (c&#41; 0.85이면 핵심 특징(0.91)이, 0.97이면 지름길이 손실을 더 낮춥니다. 지름길에 기댄 모델은 일치 비율이 0.5인 배포에서 우연 수준으로 갑니다. i.i.d. 정확도는 이 차이를 보여 주지 않습니다.

- (d) 말할 수 없습니다. 개념 변화는 $P(x)$를 바꾸지 않습니다(명제 49.1.1). 입력만으로 배제할 수 있는 것은 공변량 변화뿐입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 세 유형은 고칠 수 있는지가 다릅니다. 공변량 변화와 레이블 변화는 목표 레이블 없이 고쳐지고, 개념 변화는 입력만으로 탐지조차 되지 않습니다.

- 옳게 설정된 모델에 공변량 변화는 무해합니다. 중요도 가중의 유효 표본은 $\exp(-\delta^2d)$로 무너집니다.

- 지름길은 변화가 오기 전에 심겨 있고, 경험 위험 최소화의 관점에서는 정답입니다. 완화는 아는 지름길 하나를 막는 일입니다.

- 배포 전에 보는 숫자(i.i.d. 정확도)가 좋아지는 동안 최악 집단이 나빠질 수 있습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 F · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">분포 밖 탐지, 도메인 일반화, 감시</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">분포 밖 탐지</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">도메인 일반화와 불변 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">레이블 없는 성능 감시</span></p>
</div>
</div>

---
layout: prism
heading: 분포 밖 탐지 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.85em;">

| 계열 | 점수 | 쓰는 것 |
|---|---|---|
| 최대 소프트맥스(MSP) | $\max_cp_c$ | 출력 확률 |
| 자유 에너지 | $\log\sum_ce^{z_c}$ | 로짓 전체 |
| 최대 로짓 | $\max_cz_c$ | 로짓 |
| 마할라노비스 | $-\min_cd_c(h)$ | 은닉 표현 |
| 앙상블 불일치 | $-\mathbb{1}[\hat y_1\neq\hat y_2]$ | 두 모델 |

</div>

- "분포 밖"은 데이터의 성질이 아닙니다. 흐릿한 영상은 화질 관리에서는 밖이고 강건성 평가에서는 안입니다. 무엇이 밖인지는 응용이 정합니다.

- 탐지 성능은 안쪽과 바깥의 쌍에 대해 정의됩니다. 쌍을 바꾸면 순위가 바뀝니다.

- 밀도 모델의 우도는 소속이 아니라 단순함을 잽니다. 가우시안 로그우도는 평균 근처에 몰린 입력에서 높습니다. 그 입력이 어느 분포에 속하는지와 무관합니다.

---
layout: prism
heading: 분포 밖 탐지 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 49.10: 같은 모델에 세 가지 바깥을 썼습니다(AUROC).

- MSP는 근거리 0.801, 원거리(매끈) 0.824로 1위인데 원거리(잡음)에서 0.383으로 뒤집힙니다.

- 마할라노비스는 원거리(잡음)에서 1.000인데 근거리에서 0.452입니다.

- 화소별 가우시안의 우도는 매끈한 바깥 데이터에 안쪽보다 높은 값을 줍니다($-154.6$ 대 $-240.4$). AUROC가 0.081입니다.

- 한 숫자로 요약하면 방법이 아니라 고른 쌍을 보고하게 됩니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분포 밖 탐지</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">도메인 일반화와 불변 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">레이블 없는 성능 감시</span></p>
</div>
</div>

---
layout: prism
heading: 도메인 일반화와 불변 위험 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 21rem;" />

- 세 설정: 도메인 적응(목표 입력이 있음), 도메인 일반화(목표 입력도 없음), 시험 시점 적응(배포 중 스트리밍).

- (정의 49.5.1) 표현 $\Phi$가 불변이라는 것은 어떤 분류기 $w$가 모든 환경에서 동시에 최적이라는 뜻입니다. $Y$의 직접 원인만으로 예측하면 환경이 바뀌어도 관계가 유지된다는 것이 동기입니다(그림 49.10).

- $\mathrm{IRM}_{v1}$, 식 (49.4): $\min_\Phi\sum_eR^e(\Phi)+\lambda\sum_e\lVert\nabla_{w|w=1}R^e(w\cdot\Phi)\rVert^2$. 벌점은 잔차와 예측값의 상관이 환경마다 0일 것을 요구합니다(식 49.5).

---
layout: prism
heading: 도메인 일반화와 불변 위험 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 49.13: ERM의 시험 정확도는 0.2588, IRM($\lambda=100$)은 0.5852, 인과 오라클은 0.7390입니다.

- $\lambda$를 학습 환경 검증으로 고르면 0.2645, 시험 환경 검증(오라클)으로 고르면 0.5852입니다. $\lambda$에 따른 차이가 방법 사이의 차이와 맞먹습니다.

- 환경을 넷으로 늘리면 IRM이 0.7317로 오라클에 닿습니다. ERM도 0.5552로 좋아집니다.

- 모델 선택 규약과 같은 규약의 ERM을 함께 보고합니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">분포 밖 탐지</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">도메인 일반화와 불변 위험</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">레이블 없는 성능 감시</span></p>
</div>
</div>

---
layout: prism
heading: 레이블 없는 성능 감시 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- 세 계열: 신뢰도 기반(평균 신뢰도, ATC), 분포 거리 기반, 불일치 기반.

- 보정이 완벽하면 $\mathbb{E}[\hat p]=\Pr[y=\hat y]$입니다(식 49.6). 평균 신뢰도가 정확도의 불편 추정량입니다.

- (명제 49.6.1) 두 분류기의 오차가 독립이고 오차율이 $\epsilon$이면 이진 분류에서 $\Pr[f_1\neq f_2]=2\epsilon(1-\epsilon)$입니다. 두 모델이 같은 입력에서 함께 틀리면 불일치는 오차를 과소평가합니다(그림 49.11).

---
layout: prism
heading: "플레이그라운드: 불일치로 오차 읽기"
---

<DisagreePlay />

---
layout: prism
heading: 레이블 없는 성능 감시 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch49-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 49.16: 손상 15개 조건에서 실제 정확도와 추정량의 상관입니다. 붕괴한 세 조건을 빼면 독립 두 모델의 불일치가 $+0.977$, 보정 신뢰도가 $+0.424$입니다.

- 순위는 주지만 값은 주지 못합니다. 같은 12개 조건에서 평균절대오차가 약 5%p입니다.

- 붕괴한 조건에서는 정확도가 0.51인데 신뢰도가 0.998, 일치도가 0.97입니다. 둘 다 확신하고 둘 다 일치하며 둘 다 틀립니다.

- ECE는 0.0037에서 0.2273으로 오릅니다. 신뢰도는 가장 필요한 순간에 가장 못 믿을 것이 됩니다. 감시는 진단을 대신하지 못합니다.

</div>
</div>

---
layout: prism
heading: "실험: 함께 틀리는 두 모델"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 200000
def pair(eps, rho):                                               # 오차율 eps, 오차의 상관 rho 인 두 분류기
    both = eps ** 2 + rho * eps * (1 - eps)                       # 둘 다 틀릴 확률
    e1 = rng.random(n) < eps; v = rng.random(n)
    return e1, np.where(e1, v < both / eps, v < (eps - both) / (1 - eps))
print(" 오차율   상관    불일치율   독립 가정으로 푼 오차율   실제와의 차")
for eps in [0.05, 0.15, 0.30]:
    for rho in [0.0, 0.3, 0.7]:
        e1, e2 = pair(eps, rho); dis = (e1 != e2).mean()
        est = (1 - np.sqrt(max(0.0, 1 - 2 * dis))) / 2            # dis = 2 eps (1 - eps) 를 eps 에 대해 푼 것
        print(f"{eps:6.2f}  {rho:5.1f}   {dis:8.4f}   {est:14.4f}   {est - e1.mean():+18.4f}")
print("오차가 독립이면 불일치에서 오차율이 복원됩니다. 함께 틀릴수록 오차를 작게 읽습니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 순위, 규약, 감시"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 표 49.10에서 근거리 데이터로 탐지기를 고르면 무엇이 뽑힙니까? 그 탐지기의 원거리(잡음) 성적은 얼마입니까?

- (b) IRM의 $\lambda$를 학습 환경 검증으로 고르면 시험 정확도가 0.2645, 시험 환경 검증으로 고르면 0.5852입니다. 같은 규약의 ERM은 각각 0.2588입니다. 논문에 무엇을 적어야 합니까?

- (c&#41; 두 모델의 불일치율이 0.18입니다. 오차가 독립이라면 오차율은 얼마입니까? 오차의 상관이 0.5라면 실제 오차율은 그보다 큽니까, 작습니까?

- (d) 감시 지표가 "신뢰도 0.998, 일치도 0.97"을 보고합니다. 안심해도 됩니까? 무엇을 더 확인합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 순위, 규약, 감시"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) MSP(0.801)가 뽑힙니다. 원거리(잡음)에서는 0.383으로 무작위보다 나쁩니다. 고른 쌍 밖에서는 순위가 유지되지 않습니다.

- (b) 모델 선택 규약과 그 규약에서의 ERM입니다. 0.5852는 시험 환경의 레이블로 $\lambda$를 고른 값입니다. 배포 전에 쓸 수 있는 규약에서는 IRM과 ERM이 거의 같습니다.

- (c&#41; $2\epsilon(1-\epsilon)=0.18$에서 $\epsilon=0.1$입니다. 상관이 있으면 불일치는 $2\epsilon(1-\epsilon)(1-\rho)$로 줄어듭니다. 상관 0.5이면 실제 오차율은 약 0.24로 더 큽니다.

- (d) 안심할 수 없습니다. 상수 예측기로 붕괴한 모델이 정확히 그 값을 냅니다. 예측이 한 클래스로 쏠렸는지, 두 모델이 독립적으로 학습되었는지 확인합니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 분포 밖 탐지의 순위는 안쪽과 바깥의 쌍이 정합니다. 우도는 소속이 아니라 단순함을 잽니다.

- 불변 위험 최소화는 환경이 충분히 다양하고 $\lambda$를 고를 수 있을 때 작동합니다. 비교는 같은 모델 선택 규약의 ERM과 합니다.

- 레이블 없는 감시는 순위는 주고 값은 주지 못합니다. 두 모델이 함께 틀리는 자리에서 무너집니다.

- 강의 뒤 읽기: 49.1–49.6절.

- 다음 주: 공정성의 세 계열, 상충 불가능성 정리, 편향의 원천(51.1–51.3절), 완화의 세 단계, 최악 집단 최적화, 다른 목표와의 충돌(51.4–51.6절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
