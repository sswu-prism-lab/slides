---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module C2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 C · 2주차: 적대적 학습과 최적 수송</p>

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
heading: "모듈 C 일정: 생성 모델 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C1</span> <span style="color:#9aa0a6;">정규화 흐름</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C2</span> <span class="text-gray-900 dark:text-gray-100">적대적 학습과 최적 수송</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C3</span> <span style="color:#9aa0a6;">확산 표본화와 조건부 생성</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C4</span> <span style="color:#9aa0a6;">흐름 정합과 정류 흐름</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C5</span> <span style="color:#9aa0a6;">자기회귀 생성</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최소최대 게임과 최적 판별자 (28.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">균형과 회전 동역학 (28.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">판별자는 밀도비 추정기 (28.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모드 붕괴 (28.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">바서슈타인 거리와 립시츠 제약 (28.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최적 수송과 쌍대성 (28.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">안정화 기법 (28.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">GAN 평가 (28.7절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 흐름은 가역 변환의 사슬로 밀도를 정확히 추적했습니다. 값은 아키텍처 제약과 차원 고정이었습니다.

- 계산 가능성을 사려면 구조를 팔아야 했습니다. 결합층은 좌표의 절반을, 자기회귀 흐름은 두 방향의 대칭을, 연속 흐름은 솔버 비용과 추정 분산을 치렀습니다.

- 흐름은 표본 품질 축에서 졌고 우도 축에서는 이겼습니다. 한 지표로 순위를 매기면 그 지표가 못 보는 축이 사라집니다.

<div class="sub-item">

오늘은 밀도를 아예 포기합니다. 표본만 만들고, 그 표본이 진짜와 구별되지 않도록 다른 망을 시켜 학습시킵니다. 얻는 것은 아키텍처의 자유와 순전파 한 번의 표본화이고, 잃는 것은 우도, 검증 손실, 수렴 보장입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 최적 판별자를 대입하면 생성자는 무엇을 최소화합니까? 그 유도는 실무의 GAN에 적용됩니까?

- 균형이 존재하는 것과 학습이 그리로 가는 것은 어떻게 다릅니까?

- 바서슈타인 거리는 무엇을 고치겠다고 나왔고, 실제로 무엇이 고쳐졌습니까?

- 우도가 없으면 언제 멈추고, 두 방법을 어떻게 비교합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최소최대 게임과 최적 판별자</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">균형과 회전 동역학</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">판별자는 밀도비 추정기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모드 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 최소최대 게임과 최적 판별자 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 28.1.1) 생성자 $G$와 판별자 $D$의 목적함수, 식 (28.1). $p_g$는 $G(z)$의 분포입니다:

$$
\min_G\max_DV(G,D)=\mathbb{E}_{x\sim p_{\text{data}}}\big[\log D(x)\big]+\mathbb{E}_{z\sim p(z)}\big[\log\big(1-D(G(z))\big)\big]
$$

- (정리 28.1.1) $G$를 고정하면 최적 판별자는 식 (28.2)이고, 그 로짓은 로그밀도비입니다:

$$
D^\star(x)=\frac{p_{\text{data}}(x)}{p_{\text{data}}(x)+p_g(x)},\qquad \mathrm{logit}\,D^\star(x)=\log\frac{p_{\text{data}}(x)}{p_g(x)}
$$

<div class="sub-item">

증명: $V=\int\big(p_{\text{data}}\log D+p_g\log(1-D)\big)\mathrm{d}x$를 점마다 최대화합니다. $a\log t+b\log(1-t)$의 최대는 $t=a/(a+b)$입니다.

</div>

- (정리 28.1.2) 최적 판별자를 대입하면 식 (28.3)이고, 전역 최소는 $p_g=p_{\text{data}}$에서 $-2\log2$입니다:

$$
V(G,D^\star)=2\,\mathrm{JS}(p_{\text{data}}\,\|\,p_g)-2\log2
$$

---
layout: prism
heading: 최소최대 게임과 최적 판별자 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 이 유도에는 구멍이 둘 있습니다.

- 실무는 생성자 항 $\log(1-D(G(z)))$를 쓰지 않습니다. (정의 28.1.2) [비포화(non-saturating) 손실]{.hl}, 식 (28.5):

$$
\mathcal{L}_G=-\mathbb{E}_z\big[\log D(G(z))\big]
$$

<div class="sub-item">

두 손실은 최적점이 같고 기울기가 다릅니다. 이렇게 바꾸는 순간 $V(G,D)$의 최소최대 구조가 깨지므로 정리 28.1.2가 그대로 적용되지 않습니다. "GAN은 JS 발산을 최소화한다"는 교과서적 유도에 대한 서술입니다.

</div>

- 판별자를 최적까지 학습시키면 생성자가 받을 신호가 사라집니다. 두 분포의 지지집합이 겹치지 않으면 $D(G(z))\to0$이고 $\log(1-D(G(z)))$의 기울기도 0입니다.

<div class="sub-item">

실습(28.1.5항): 두 분포의 간격 4.0에서 포화 손실의 기울기가 $1.4\times10^{-7}$, 비포화 손실이 $8.0\times10^{-3}$입니다. 56,336배입니다. 같은 지점에서 판별자 정확도는 1.000입니다.

</div>

- 판별자가 약하면 밀도비 추정이 나쁘고, 강하면 기울기가 사라집니다. GAN 실무의 근본 긴장입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최소최대 게임과 최적 판별자</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">균형과 회전 동역학</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">판별자는 밀도비 추정기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모드 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 균형과 회전 동역학 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 정리 28.1.2는 최적 판별자에 대해 최소가 어디인지 말합니다. 실제 학습은 두 망을 번갈아 조금씩 갱신하고, 그 동역학이 균형으로 간다는 보장이 없습니다.

- (명제 28.1.3) $\min_x\max_y\,xy$에서 학습률 $\eta$의 동시 경사하강은 식 (28.4):

$$
\begin{pmatrix}x_{t+1}\\ y_{t+1}\end{pmatrix}=\begin{pmatrix}1&-\eta\\ \eta&1\end{pmatrix}\begin{pmatrix}x_t\\ y_t\end{pmatrix},\qquad \lambda=1\pm i\eta,\quad |\lambda|=\sqrt{1+\eta^2}>1
$$

<div class="sub-item">

극좌표로 보면 $r_{t+1}^2=(x-\eta y)^2+(y+\eta x)^2=(1+\eta^2)r_t^2$입니다. 매 걸음 정확히 $\sqrt{1+\eta^2}$배씩 멀어집니다.

</div>

- 어떤 $\eta>0$에서도 나선형으로 발산합니다. 학습률을 줄이면 발산이 느려질 뿐입니다.

<div class="sub-item">

벡터장 $(-y,\,x)$는 원점 둘레의 회전입니다. 연속 시간에서는 원 궤도를 돌고(조화 진동자), 오일러 이산화가 그 궤도를 바깥으로 밀어냅니다.

</div>

- 실제 처방은 교대 갱신, 외삽, 반복의 평균입니다.

---
layout: prism
heading: "플레이그라운드: 쌍선형 게임의 세 가지 갱신"
---

<BilinearGamePlay />

---
layout: prism
heading: 균형과 회전 동역학 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 그림 28.1입니다.

- $\eta=0.08$, 400걸음: 동시 갱신은 배율 3.582로 발산, 교대 갱신은 1.0016으로 거의 중립, 외삽 갱신은 0.279로 수렴했습니다.

- $\eta=0.02$에서 0.4까지 200걸음 뒤 반지름이 1.164, 1.435, 3.024, 56.47, $3.1\times10^6$입니다.

- 1차원 GAN(목표 $\mu=2.0$): 판별자 1걸음이면 마지막 100걸음의 표준편차 0.0206, 5걸음이면 0.0037입니다. 진폭은 줄고 진동은 남습니다.

</div>
</div>

---
layout: prism
heading: "실험: 쌍선형 게임의 반지름"
---

<PyRunner>

```python
import numpy as np
eta, T = 0.08, 400
def run(rule):
    x, y = 1.0, 0.5; r0 = np.hypot(x, y); sx = sy = 0.0
    for _ in range(T):
        if rule == "동시":   x, y = x - eta * y, y + eta * x
        elif rule == "교대": x = x - eta * y; y = y + eta * x              # 새 x를 쓴다
        else:                                                            # 외삽: 반 걸음 내다보고 그 기울기로 갱신
            xh, yh = x - eta * y, y + eta * x
            x, y = x - eta * yh, y + eta * xh
        sx += x; sy += y
    return np.hypot(x, y) / r0, np.hypot(sx / T, sy / T)
print(f"한 걸음 배율의 이론값 sqrt(1 + eta^2) = {np.sqrt(1 + eta**2):.6f},  400걸음이면 {np.sqrt(1 + eta**2)**T:.3f}")
for rule in ["동시", "교대", "외삽"]:
    ratio, avg = run(rule)
    print(f"{rule} 갱신: 반지름 배율 {ratio:.4f},  반복 평균의 반지름 {avg:.4f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최소최대 게임과 최적 판별자</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">균형과 회전 동역학</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">판별자는 밀도비 추정기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모드 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 판별자는 밀도비 추정기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.14rem 0.75rem; }
</style>

- 최적 판별자의 로짓이 로그밀도비입니다(식 28.6). 두 표본만으로 두 밀도의 비를 추정하고, 두 밀도 각각은 끝까지 알 필요가 없습니다.

- 같은 수학이 여러 곳에서 독립적으로 발명되었습니다.

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.78em;">

| 문제 | 구별하는 두 분포 | 자리 |
|---|---|---|
| GAN | 데이터와 생성 표본 | 28장 |
| 잡음 대조 추정 | 데이터와 잡음 | 29.5절 |
| 대조 학습 (InfoNCE) | 양성 쌍과 음성 쌍 | 21.1절 |
| 공변량 변화 보정 | 학습 분포와 시험 분포 | 49장 |

</div>

- 밀도비를 알면 생성 표본을 재가중할 수 있습니다. 식 (28.7):

$$
\mathbb{E}_{p_{\text{data}}}[f]=\mathbb{E}_{p_g}\Big[\frac{p_{\text{data}}}{p_g}f\Big]\approx\frac1N\sum_iw_if(x_i),\qquad w_i\propto\exp\big(\mathrm{logit}\,D(x_i)\big)
$$

<div class="sub-item">

값은 분산으로 치릅니다. 두 분포가 많이 다르면 소수의 표본이 가중치를 독점합니다.

</div>

---
layout: prism
heading: 판별자는 밀도비 추정기 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.89em; }
</style>

- 그림 28.2: 참 로그밀도비를 아는 설정입니다.

- 선형 목표에서 폭 4와 16의 가중 RMSE가 0.0419, 0.0420입니다. 폭 64에서 0.0658, 256에서 0.1277로 나빠집니다.

- 두 봉우리 혼합에서는 폭 2가 1.1740으로 실패하고 폭 8에서 0.0309입니다.

- 고주파 인공물을 심으면 판별자 기울기의 인공물 방향 정렬이 크기 0.05에서 0.106, 0.25에서 0.525입니다.

- 판별자의 목적은 구별입니다. 값싼 단서가 있으면 그것을 쓰고, 생성자는 인공물만 고칩니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최소최대 게임과 최적 판별자</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">균형과 회전 동역학</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">판별자는 밀도비 추정기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">모드 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 모드 붕괴 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (정의 28.3.1) 데이터 분포가 잘 분리된 모드 $K$개를 가질 때, 생성 분포가 그중 $k<K$개에만 질량을 두는 상태가 부분 붕괴입니다. $k=1$이면 완전 붕괴입니다.

<div class="sub-item">

진단에는 덮은 모드 수와 모드 사용 퍼플렉시티 $\exp(-\sum_jp_j\log p_j)$를 함께 씁니다. 모드 수만 세면 "여덟 개를 덮되 하나가 99%"인 상태가 구별되지 않습니다.

</div>

- 정밀도–재현율로 보면 부분 붕괴는 정밀도가 높고 재현율이 낮은 상태입니다. FID 하나는 붕괴와 흐림을 구별하지 못합니다.

<div class="sub-item">

25.4.5항에서 모드 붕괴 표본의 FID가 221.05, 흐릿한 표본이 221.00이었습니다. 정밀도/재현율은 0.887/0.253 대 0.494/0.028입니다.

</div>

- 완화 기법의 계보: 미니배치 판별(배치 안 표본 사이의 통계를 판별자에게 줍니다), 언롤드 GAN(판별자의 미래 갱신을 고려합니다), 다양성 정칙화, 다중 생성자.

- 유한 용량 판별자 아래에서는 붕괴한 생성자의 손실이 더 낮을 수 있습니다(28.3.4항). 그때는 붕괴가 최적해입니다.

---
layout: prism
heading: 모드 붕괴 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.89em; }
</style>

- 그림 28.3: 여덟 모드 고리입니다.

- 잠재 2차원에서는 어떤 설정에서도 여덟 모드를 덮었습니다. 1차원으로 줄이면 설정에 따라 붕괴가 나타납니다.

- 같은 설정에서 시드만 바꾸면 덮은 모드가 8, 1, 8입니다. 적어도 그 차이만큼은 최적화의 몫입니다.

- 미니배치 판별은 같은 세 시드에서 8, 7, 8입니다.

- 이 실험에서 WGAN-GP가 3/8로 가장 나빴습니다. 판별자를 다섯 번 갱신하므로 같은 걸음 수에서 생성자의 학습량이 적습니다.

</div>
</div>

---
layout: prism
heading: "연습: 최적 판별자와 회전"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 어떤 점에서 $p_{\text{data}}(x)=0.3$, $p_g(x)=0.1$입니다. 최적 판별자의 값과 로짓을 구하세요.

- (b) $p=\mathcal{N}(0,1)$, $q=\mathcal{N}(\delta,1)$의 로그밀도비 $\log p(x)/q(x)$를 구하세요. 이 경우 판별자는 얼마나 복잡해야 합니까? 두 분포의 분산이 다르면 어떻게 달라집니까?

- (c&#41; 쌍선형 게임에서 $\eta=0.1$의 동시 갱신을 200걸음 하면 반지름이 몇 배가 됩니까? $1.01^{100}\approx2.70$입니다.

- (d) 교대 갱신 $x\leftarrow x-\eta y$, $y\leftarrow y+\eta x_{\text{new}}$의 행렬을 적고 행렬식과 대각합을 구하세요. 고윳값의 크기는 얼마입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 최적 판별자와 회전"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $D^\star=0.3/0.4=0.75$, 로짓은 $\log3\approx1.10$입니다.

- (b) $-\frac{x^2}{2}+\frac{(x-\delta)^2}{2}=-\delta x+\frac{\delta^2}{2}$로 $x$의 일차식입니다. 로지스틱 회귀 하나로 정확히 표현됩니다. 분산이 다르면 $x^2$ 항이 남아 이차식이 되고, 선형 판별자로는 표현할 수 없습니다.

- (c&#41; 한 걸음에 $\sqrt{1.01}$배이므로 200걸음에 $1.01^{100}\approx2.70$배입니다. 실습의 반지름 $1.118\to3.024$와 같습니다.

- (d) $\begin{pmatrix}1&-\eta\\ \eta&1-\eta^2\end{pmatrix}$, 행렬식 1, 대각합 $2-\eta^2$입니다. $\eta<2$이면 고윳값이 켤레 복소수이고 크기가 정확히 1입니다.

<div class="sub-item">

크기 1은 수렴이 아니라 중립입니다. 궤도가 원점으로 가지 않고 닫힌 곡선을 돕니다. 수렴하려면 외삽처럼 회전을 안쪽으로 꺾는 항이 필요합니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 최적 판별자의 로짓은 로그밀도비이고, 대입하면 생성자의 목적이 JS 발산입니다. 실무의 비포화 손실에는 이 유도가 그대로 적용되지 않습니다.

- 쌍선형 게임의 동시 경사하강은 어떤 학습률에서도 발산합니다. 균형의 존재와 도달은 다른 문제입니다.

- 판별자는 밀도비 추정기입니다. 용량이 맞지 않거나 지름길이 있으면 로짓과 로그밀도비의 대응이 끊깁니다.

- 모드 붕괴에는 목적함수의 몫과 최적화의 몫이 모두 있습니다. 가르는 첫 실험은 시드를 여러 개 돌리는 것입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 C · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">바서슈타인 거리, 최적 수송, 안정화와 평가</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">바서슈타인 거리와 립시츠 제약</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최적 수송과 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안정화 기법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">GAN 평가</span></p>
</div>
</div>

---
layout: prism
heading: 바서슈타인 거리와 립시츠 제약 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (명제 28.4.1, 평행선) $p$를 $\{0\}\times[-1,1]$ 위의 균등분포, $q_\theta$를 $\{\theta\}\times[-1,1]$ 위의 균등분포라 하면 $\theta\neq0$에서 식 (28.8):

$$
\operatorname{KL}(p\,\|\,q_\theta)=\infty,\qquad \mathrm{JS}(p\,\|\,q_\theta)=\log2,\qquad W_1(p,q_\theta)=|\theta|
$$

<div class="sub-item">

지지집합이 서로소이면 혼합 $m=\frac12(p+q)$에 대해 $p$의 지지집합에서 $m=\frac12p$이므로 $\operatorname{KL}(p\,\|\,m)=\log2$입니다. $W_1$은 각 점을 수평으로 $|\theta|$만큼 옮기는 것이 최적 수송입니다.

</div>

- JS는 $\theta$에 대해 상수라 기울기가 0이고, $W_1$은 $\theta$를 줄이라는 신호를 줍니다.

- (정리 28.4.2, 칸토로비치–루빈슈타인 쌍대성) 상한은 1-립시츠 함수 전체에 대해 취합니다. 식 (28.9):

$$
W_1(p,q)=\sup_{\lVert f\rVert_L\leq1}\big(\mathbb{E}_{x\sim p}[f(x)]-\mathbb{E}_{x\sim q}[f(x)]\big)
$$

<div class="sub-item">

GAN의 형태와 같습니다. $f$가 판별자(비평자)이고, 다른 점은 $f$가 1-립시츠여야 한다는 것 하나입니다. 로그도 시그모이드도 없습니다.

</div>

---
layout: prism
heading: "플레이그라운드: 간격에 따른 세 가지 거리"
---

<DivergencePlay />

---
layout: prism
heading: 바서슈타인 거리와 립시츠 제약 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 립시츠 제약을 거는 방법은 세 세대입니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.76em;">

| 방법 | 내용 | 약점 |
|---|---|---|
| 가중치 클리핑 | 모든 가중치를 $[-c,c]$로 자릅니다 | 립시츠 상수를 알 수 없고, $c$가 작으면 표현력이 줄고 기울기가 소실됩니다 |
| 기울기 벌점 | 데이터와 생성 표본을 잇는 선분 위에서 $\lVert\nabla_xD\rVert\neq1$을 벌합니다 | 이중 역전파가 필요합니다. 실습에서 판별자 한 걸음이 1.89배 비쌉니다 |
| 스펙트럼 정규화 | 각 층의 가중치를 최대 특잇값으로 나눕니다 | 비용은 거의 0이지만 상한이 느슨합니다 |

</div>

- 실습(28.4.5항): 학습 뒤 판별자 기울기 노름의 최댓값이 JS 44.889, 가중치 클리핑 1.601, 기울기 벌점 1.046, 스펙트럼 정규화 1.000입니다.

- 스펙트럼 정규화의 상한은 층별 립시츠 상수의 곱입니다(식 28.14). 층들의 최대 특이 방향이 정렬될 때만 달성되므로 실제 상수는 훨씬 작습니다.

<div class="sub-item">

추정되는 것이 $W_1$이 아니라 그 축소판이 되고, 판별자가 필요 이상으로 약해집니다.

</div>

---
layout: prism
heading: 바서슈타인 거리와 립시츠 제약 (3/3)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.89em; }
</style>

- 그림 28.4: 평행선 문제입니다.

- 바서슈타인 계열의 기울기는 간격과 무관하게 1 근처입니다.

- 비포화 손실도 기울기를 잃지 않았습니다. $\theta=2.0$에서 14.83입니다. 명제 28.4.1의 소실은 포화 손실의 이야기입니다.

- $\theta$를 2.0에서 출발시켜 250번 갱신하면 JS가 $-0.0150$으로 0에 가장 가깝고, 기울기 벌점 $+0.1168$, 클리핑 $+0.2788$, 스펙트럼 정규화 $-0.2732$입니다.

- "이론적으로 더 나은 발산"과 "실증적으로 더 나은 학습"은 다른 주장입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">바서슈타인 거리와 립시츠 제약</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최적 수송과 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안정화 기법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">GAN 평가</span></p>
</div>
</div>

---
layout: prism
heading: 최적 수송과 쌍대성 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정의 28.5.1) 몽주 문제는 사상 $T$를, 칸토로비치 완화는 결합 분포 $\pi$를 찾습니다. $\Pi(p,q)$는 주변분포가 $p$와 $q$인 결합 분포 전체입니다. 식 (28.11):

$$
\min_{T:\,T_{\#}p=q}\int c\big(x,T(x)\big)\,\mathrm{d}p(x),\qquad W_c(p,q)=\min_{\pi\in\Pi(p,q)}\int c(x,y)\,\mathrm{d}\pi(x,y)
$$

<div class="sub-item">

몽주 문제는 해가 없을 수 있습니다. $p=\delta_0$, $q=\frac12\delta_{-1}+\frac12\delta_1$이면 함수 $T$는 질량을 반씩 나눠 보낼 수 없습니다. 칸토로비치 형태는 질량을 쪼갤 수 있어 항상 해가 있습니다.

</div>

- 식 (28.11)은 $\pi$에 대한 선형 계획입니다. 쌍대 이론이 그대로 적용됩니다.

- (정리 28.5.1) 쌍대 문제는 식 (28.12)이고, $c(x,y)=\lVert x-y\rVert$이면 식 (28.9)로 축약됩니다:

$$
W_c(p,q)=\sup_{\varphi(x)+\psi(y)\leq c(x,y)}\big(\mathbb{E}_p[\varphi]+\mathbb{E}_q[\psi]\big)
$$

---
layout: prism
heading: 최적 수송과 쌍대성 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

- 증명의 뼈대는 세 걸음입니다.

<div class="sub-item">

주변분포 제약을 라그랑주 승수 $\varphi$, $\psi$로 쓰고 최소최대를 교환합니다. 안쪽이 $\min_{\pi\geq0}\int(c-\varphi-\psi)\,\mathrm{d}\pi$가 되어, $\varphi(x)+\psi(y)\leq c(x,y)$일 때만 유한합니다.

</div>

<div class="sub-item">

주어진 $\varphi$에 대해 최선의 $\psi$는 $c$-변환 $\psi(y)=\inf_x\big(c(x,y)-\varphi(x)\big)$입니다.

</div>

<div class="sub-item">

$c=\lVert x-y\rVert$이면 $c$-변환을 두 번 적용한 $\varphi$가 1-립시츠이고 최적의 $\psi$는 $-\varphi$입니다. $\varphi(x)-\varphi(y)\leq\lVert x-y\rVert$가 곧 제약입니다.

</div>

- 1-립시츠 제약은 임의로 붙인 정칙화가 아니라 비용 함수 $\lVert x-y\rVert$가 쌍대에서 낳은 것입니다. 비용을 바꾸면 제약도 바뀝니다.

- 계산: 엔트로피 항을 더하면 훨씬 싸집니다. 식 (28.13):

$$
W_c^\varepsilon(p,q)=\min_{\pi\in\Pi(p,q)}\Big(\int c\,\mathrm{d}\pi+\varepsilon\int\pi\log\pi\Big),\qquad \pi_{ij}=u_iK_{ij}v_j,\quad K=e^{-c/\varepsilon}
$$

<div class="sub-item">

$u$, $v$를 주변분포 제약에 번갈아 맞추는 반복이 Sinkhorn 알고리즘입니다(21.6.2항). $\varepsilon$이 온도 역할을 합니다.

</div>

---
layout: prism
heading: "플레이그라운드: 엔트로피 정칙화와 수송 계획"
---

<SinkhornPlay />

---
layout: prism
heading: 최적 수송과 쌍대성 (3/3)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 28.5입니다.

- 정확한 비용에 대해 $\varepsilon=1.0$에서 1.044배, 0.1에서 1.005배이고, 수렴 반복 수는 17회, 209회입니다.

- 표본 기반 추정은 차원의 저주를 겪습니다. $\mathbb{E}[W_1(\hat p_n,p)]=O(n^{-1/d})$입니다. $d=8$에서 로그–로그 기울기가 $-0.239$(이론 $-2/d=-0.25$)입니다.

- 미니배치 최적 수송은 언제나 과대추정합니다. 전체 2.0530에 대해 배치 4에서 4.6167, 배치 64에서 2.0863입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">바서슈타인 거리와 립시츠 제약</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최적 수송과 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">안정화 기법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">GAN 평가</span></p>
</div>
</div>

---
layout: prism
heading: 안정화 기법 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.75rem; }
</style>

- 실무는 불안정을 여러 기법으로 눌러 왔습니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.78em;">

| 기법 | 내용 |
|---|---|
| 스펙트럼 정규화 | 층별 립시츠 상수를 1로 만듭니다 |
| 2-시간척도 갱신(TTUR) | 판별자와 생성자에 다른 학습률을 줍니다. 대개 판별자를 빠르게 해 밀도비 추정이 낡지 않게 합니다. |
| 생성자 EMA | 생성자 파라미터의 지수 이동 평균을 따로 유지하고 평가에만 씁니다. 진폭을 줄이는 장치입니다. |
| R1 정칙화 | 판별자의 기울기 노름을 실제 데이터 위에서만 벌합니다 |
| 적응적 판별자 증강 | 판별자의 과적합 정도를 보고 증강 강도를 조절합니다 |

</div>

- TTUR에는 확률적 근사 이론의 조건 아래 국소 내시 균형으로 수렴한다는 결과가 있습니다. 그 조건이 실제 GAN에서 성립하는지는 확인되지 않았습니다.

- EMA는 기울기를 받지 않고 판별자와 상호작용하지도 않습니다. 그래서 방법 절에서 빠지기 쉬운데 보고되는 FID를 바꿉니다.

<div class="sub-item">

재현 정보의 기준은 "이론에 나오는가"가 아니라 "숫자를 바꾸는가"입니다.

</div>

---
layout: prism
heading: 안정화 기법 (2/2)
---

<div style="display:grid; grid-template-columns: 1.05fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.87em; }
td, th { padding: 0.15rem 0.45rem !important; }
</style>

- 그림 28.6, 표 28.2: 여덟 모드 고리, 다섯 시드입니다.

| 설정 | 덮은 모드 | 곡선의 표준편차 |
|---|---|---|
| 기본 | 8.00 | 1.117 |
| + 스펙트럼 정규화 | 2.80 | 0.759 |
| + TTUR | 8.00 | 0.362 |
| + R1 | 8.00 | 0.585 |
| 전부 | 8.00 | 0.271 |

- 안정화는 분산의 문제입니다. 스펙트럼 정규화는 단독으로는 해롭고 조합에서는 유익했습니다.

</div>
</div>

---
layout: prism
heading: "실험: 층별 상한은 얼마나 느슨한가"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
top = lambda W: np.linalg.svd(W, compute_uv=False)[0]          # 최대 특잇값
print("  d    깊이 2     깊이 4     깊이 8    (실제 립시츠 상수 / 층별 상한의 곱)")
for d in [2, 8, 32, 128]:
    row = []
    for depth in [2, 4, 8]:
        ratios = []
        for _ in range(20):
            Ws = [rng.normal(size=(d, d)) for _ in range(depth)]
            prod = np.linalg.multi_dot(Ws) if depth > 1 else Ws[0]
            ratios.append(top(prod) / np.prod([top(W) for W in Ws]))    # 선형망에서 식 (28.14)의 느슨함
        row.append(np.mean(ratios))
    print(f"{d:4d}   {row[0]:.4f}    {row[1]:.4f}    {row[2]:.4f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">바서슈타인 거리와 립시츠 제약</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최적 수송과 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안정화 기법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">GAN 평가</span></p>
</div>
</div>

---
layout: prism
heading: GAN 평가 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.95em; }
</style>

- 우도가 없으면 검증 손실이 없고, 검증 손실이 없으면 언제 멈출지 알 수 없습니다.

<div class="sub-item">

판별자의 손실은 쓸 수 없습니다. 낮은 손실이 생성자가 나쁘다는 뜻인지 판별자가 좋다는 뜻인지 구별되지 않습니다. 게임의 값은 균형에서 상수입니다.

</div>

- 그래서 실무는 FID 같은 외부 지표가 최소인 체크포인트를 고릅니다. 지표에 잡음이 있으면 최솟값은 잡음의 하단을 고르는 것입니다.

<div class="sub-item">

체크포인트 $K$개의 값이 참값 $\mu$에 표준편차 $\sigma$의 독립 잡음이 더해진 것이면 최솟값의 기대는 대략 $\mu-\sigma\sqrt{2\log K}$입니다. 학습이 불안정한 방법일수록 $\sigma$가 커서 유리해집니다.

</div>

- 최고 체크포인트를 고르는 것은 시험 집합을 쓴 것입니다. 선택에 쓴 표본과 다른 표본으로 최종 값을 재고, 어느 규칙을 썼는지 적습니다.

- 사람 평가(쌍 비교, 2AFC 진위 판정)는 표본을 하나씩 보여 주므로 모드 붕괴가 보이지 않습니다.

- 두 방법의 비교에는 여러 시드의 평균과 표준편차, 검정, 효과 크기가 필요합니다.

---
layout: prism
heading: GAN 평가 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch28-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 28.7: 두 설정, 여섯 시드입니다.

- 방법 A의 최종 지표가 시드에 따라 0.0280에서 0.4968까지 18배 차이 납니다.

- 효과 크기 2.09의 차이도 시드 2개에서는 $p=0.341$, 3개에서 0.147, 4개에서 0.042, 6개에서 0.009입니다.

- 최고 체크포인트의 낙관 편향이 방법 A에서 28.1%, B에서 63.6%입니다. 방법 간 차이가 $-0.7414$에서 $-0.2315$로 3.2배 줄었습니다.

- GAN 변종을 같은 탐색 예산으로 다시 평가한 연구들에서 차이의 상당 부분이 탐색 예산과 시드 분산으로 설명되었습니다.

</div>
</div>

---
layout: prism
heading: 이론의 조건과 실무의 조건
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout td, .slidev-layout th { padding: 0.38rem 0.75rem; }
</style>

- 28장의 실측이 되풀이해 가리킨 것: 이론이 말하는 상황과 실무가 있는 상황이 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.84em;">

| 이론 | 실무에서 일어난 일 |
|---|---|
| 최적 판별자를 대입하면 JS 발산이다 (정리 28.1.2) | 비포화 손실을 쓰고, 그 손실에는 유도가 적용되지 않습니다 |
| 지지집합이 겹치지 않으면 JS가 기울기를 잃는다 (명제 28.4.1) | 비포화 손실은 $\theta=2.0$에서도 기울기 14.83을 유지했습니다 |
| 판별자는 최적이어야 한다 (정리 28.1.1) | 판별자가 완벽해지면 포화 손실의 기울기가 56,336배 작아졌습니다 |
| 스펙트럼 정규화는 1-립시츠를 건다 (식 28.14) | 상한이 느슨해 단독으로 켜면 덮은 모드가 평균 2.80이었습니다 |

</div>

- 네 경우 모두 이론이 틀린 것이 아닙니다. 이론이 성립하는 조건이 실무의 조건이 아닙니다.

- 처방: 같은 예산, 여러 시드, 분산과 함께 보고, 선택 규칙의 명시.

---
layout: prism
heading: "연습: 수송과 선택 편향"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (a) 두 델타 분포 $p=\delta_0$, $q=\delta_\theta$에서 $\theta=0.5$일 때 KL, JS, $W_1$을 구하세요.

- (b) $x=(0,1,3,6)$, $y=(1,2,4,5)$에 질량이 $\frac14$씩 있고 $c(x,y)=(x-y)^2$입니다. 정렬 배정의 비용을 구하고, $x=3$과 $x=6$의 목적지를 맞바꾼 배정의 비용과 비교하세요.

- (c&#41; 체크포인트 $K=20$개에서 최솟값을 고릅니다. $\sigma_A=0.05$, $\sigma_B=0.15$일 때 두 방법의 낙관 편향 $\sigma\sqrt{2\log K}$를 구하세요. $\sqrt{2\ln20}\approx2.45$입니다. 참 차이가 0.1이면 결론이 뒤집힐 수 있습니까?

- (d) 이차 비용의 표본 추정 편향이 $n^{-2/d}$로 준다면, $d=64$에서 편향을 절반으로 줄이려면 표본을 몇 배 늘려야 합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 수송과 선택 편향"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) $\operatorname{KL}=\infty$, $\mathrm{JS}=\log2$, $W_1=0.5$입니다. $\theta$의 함수인 것은 $W_1$뿐입니다.

- (b) 정렬 배정: $\frac14(1+1+1+1)=1$. 맞바꾼 배정: $\frac14\big(1+1+(3-5)^2+(6-4)^2\big)=2.5$. 볼록 비용의 1차원 최적 수송은 정렬이고, 교차하는 배정은 더 비쌉니다.

- (c&#41; A는 $0.05\times2.45\approx0.12$, B는 $0.15\times2.45\approx0.37$입니다. 편향의 차이 0.25가 참 차이 0.1보다 크므로 뒤집힐 수 있습니다.

- (d) $n^{-2/64}=\frac12$에서 $n=2^{32}$배입니다. 고차원에서 "바서슈타인 거리를 계산했다"는 것은 유한 표본의 추정치를 계산했다는 뜻이고, 그 값은 참값보다 체계적으로 큽니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- $W_1$은 지지집합이 겹치지 않아도 유한하고 연속입니다. 쌍대 형태에서 1-립시츠 제약이 나오고, 그 제약은 비용 함수 $\lVert x-y\rVert$가 낳은 것입니다.

- 엔트로피 정칙화는 수송 계획을 번지게 하는 값으로 계산을 삽니다. 표본 기반 추정과 미니배치 추정은 위로 편향됩니다.

- 안정화 기법은 평균이 아니라 시드 간 분산을 줄입니다. 조합 효과는 잘 통제되지 않았습니다.

- 최고 체크포인트 보고는 방법마다 다른 낙관 편향을 만듭니다.

- 강의 뒤 읽기: 28.1–28.7절.

- 다음 주: 확률 흐름 ODE의 복습, 표본화 가속, 안내(30.1–30.3절), 잠재 확산, 이산 확산, 역문제(30.4–30.6절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
