---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module D1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 D · 1주차: 좌표 기반 표현과 스펙트럼 편향</p>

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
heading: "모듈 D 일정: 구조 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D1</span> <span class="text-gray-900 dark:text-gray-100">좌표 기반 표현과 스펙트럼 편향</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D2</span> <span style="color:#9aa0a6;">조건부 계산</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D3</span> <span style="color:#9aa0a6;">대칭과 등변 신경망</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">암묵 신경 표현 (16.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스펙트럼 편향 (16.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">푸리에 특징 (16.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">주기 활성과 SIREN (16.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">부피 렌더링 (16.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">표본 배치와 인코딩 (16.5절)</p>
  </div>
</div>

---
layout: prism
heading: 모듈 D에서 다루는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.85em;">

| 주 | 장 | 망이 하는 일 | 본 과정과 만나는 곳 |
|---|---|---|---|
| D1 | 16장 좌표 기반 표현과 스펙트럼 편향 | 데이터를 처리하지 않고 데이터 그 자체가 됩니다 | 위치 부호화(13.4절), 접선 커널(35장) |
| D2 | 17장 조건부 계산 | 입력마다 쓰는 파라미터와 계산량을 바꿉니다 | 트랜스포머의 비용(13장), 배치 의존(8장) |
| D3 | 18장 대칭과 등변 신경망 | 선언한 대칭을 층의 형태로 강제합니다 | 합성곱(11장), 어텐션(13장), 그래프(15장) |

</div>

- 3부에서 본 과정이 건너뛴 세 장입니다. 본 과정 12–16회(W06–W08)를 전제로 합니다.

- 세 장 모두 같은 결론으로 끝납니다. 구조가 주는 이득에는 조건이 붙고, 그 조건은 재서 확인해야 합니다.

<div class="sub-item">

16장은 대역폭, 17장은 처리량, 18장은 데이터양이 그 조건입니다.

</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 13.4절: 사인 위치 부호화는 정수 위치를 사인·코사인 쌍으로 올렸고, 그 내적은 위치의 차이만 남겼습니다.

- 7.1절: 층을 지나도 활성의 분산이 유지될 조건을 계산해 초기화 상수를 얻었습니다. He 초기화는 $nV=2$였습니다.

- 1.4절: 편향 없는 학습자는 없습니다. 문제는 편향과 과제의 궁합입니다.

<div class="sub-item">

지금까지 구조는 데이터의 대칭을 흡수하는 장치였습니다. 합성곱은 이동을, 그래프 망은 순열을 흡수했습니다. 오늘은 망이 신호 하나를 통째로 담는 그릇입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 이미지 한 장을 좌표의 함수로 적합하면 손실은 내려가는데 결과가 흐릿합니다. 무엇이 실패한 것입니까?

- 망은 어떤 함수부터 배웁니까? 그 순서를 바꿀 수 있습니까?

- 활성 함수를 사인으로 바꾸면 무엇을 얻고 무엇을 치릅니까?

- 여러 시점의 사진에서 3차원 장면을 얻는 일은 재구성입니까, 보간입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">암묵 신경 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스펙트럼 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">푸리에 특징</span></p>
</div>
</div>

---
layout: prism
heading: 암묵 신경 표현 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.75rem; }
</style>

- (정의 16.1.1) 신호 $s:\mathcal{X}\to\mathbb{R}^{d_{\mathrm{out}}}$의 관측 $\{(\mathbf{x}_i,s(\mathbf{x}_i))\}$에 신경망 $f_\theta$를 적합해 $f_\theta$ 자체를 신호의 표현으로 삼습니다.

<div class="sub-item">

문제 설정은 회귀 그대로입니다. 새로운 것은 적합이 끝난 뒤 데이터를 버리고 $\theta$만 남긴다는 점입니다.

</div>

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.82em;">

| 축 | 이산 배열 | 암묵 신경 표현 |
|---|---|---|
| 저장 | $O(R^d)$ | $O(\lvert\theta\rvert)$, 해상도와 무관 |
| 점 질의 | $O(1)$ 조회와 보간 | 순전파 $O(\lvert\theta\rvert)$ |
| 공간 미분 | 유한차분 | 자동미분 |
| 국소 편집 | 해당 원소만 수정 | $\theta$ 전역에 얽힘, 재학습 |
| 획득 방식 | 즉시 기록 | 최적화 수천 걸음 |

</div>

- 배열은 저장이 비싸고 질의가 쌉니다. 암묵 표현은 그 반대입니다(표 16.1).

- 격자 사이의 값은 보간 공식이 아니라 망의 귀납 편향이 정합니다.

---
layout: prism
heading: 암묵 신경 표현 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 16.2: $96\times96$ 합성 이미지를 좌표 MLP로 수천 걸음 적합했습니다.

- 손실은 꾸준히 줄지만 줄무늬는 뭉개지고 경계는 번집니다.

- 방사 방향 스펙트럼을 보면 저주파 대역은 거의 일치하고 어느 주파수 위로는 에너지가 없습니다.

- 용량 부족이 아닙니다. 같은 망이 16.3.5항에서 같은 이미지를 선명하게 적합합니다.

- 이 학습은 일반화가 아니라 압축입니다. 망 하나가 신호 하나입니다. 지표는 시험 정확도가 아니라 복원 품질입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">암묵 신경 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">스펙트럼 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">푸리에 특징</span></p>
</div>
</div>

---
layout: prism
heading: 스펙트럼 편향 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 신경망을 기울기법으로 회귀에 적합하면 목표의 저주파 성분이 고주파 성분보다 먼저 학습됩니다. 스펙트럼 편향 또는 주파수 원리라 부릅니다.

- 학습 초기의 망을 파라미터에 대해 선형화합니다: $f_\theta(\mathbf{x})\approx f_{\theta_0}(\mathbf{x})+\nabla_\theta f_{\theta_0}(\mathbf{x})^\top(\theta-\theta_0)$.

- (명제 16.2.1) 제곱 손실의 기울기 흐름에서 관측점 위의 잔차 $\mathbf{r}_t$는

$$
\dot{\mathbf{r}}_t=-K\,\mathbf{r}_t,\qquad K_{ij}=\nabla_\theta f_{\theta_0}(\mathbf{x}_i)^\top\nabla_\theta f_{\theta_0}(\mathbf{x}_j)
$$

<div class="sub-item">

$\dot{\mathbf{r}}=J\dot\theta$이고 $\dot\theta=-J^\top\mathbf{r}$이므로 $\dot{\mathbf{r}}=-JJ^\top\mathbf{r}$입니다.

</div>

- $K=\sum_a\lambda_a\mathbf{v}_a\mathbf{v}_a^\top$로 고유분해하면 성분마다 $\mathbf{v}_a^\top\mathbf{r}_t=e^{-\lambda_at}\,(\mathbf{v}_a^\top\mathbf{r}_0)$입니다.

<div class="sub-item">

잔차는 고유벡터 방향마다 독립적으로, 고윳값에 비례하는 속도로 사라집니다. $K$가 신경 접선 커널입니다(35.2절).

</div>

---
layout: prism
heading: 스펙트럼 편향 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 27rem;" />

- 좌표 입력 MLP의 $K$를 균등 격자에서 계산하면 고유벡터가 근사적으로 푸리에 모드이고, 고윳값은 주파수에 대해 멱법칙으로 줄어듭니다(그림 16.3).

- (예제 16.2.1) $\lambda_k=ck^{-2}$이면 10배 감쇠 시간은 $t_k=\ln10/\lambda_k\propto k^2$입니다. $t_8/t_1=64$, $t_{24}/t_1=576$입니다.

---
layout: prism
heading: "플레이그라운드: 주파수별 학습 시간표"
---

<SpectralBiasPlay />

---
layout: prism
heading: 스펙트럼 편향 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 16.4: 여섯 주파수($k=1,2,3,4,8,24$)를 겹친 신호를 넓은 2층 망과 경사하강으로 적합했습니다.

- 3만 걸음 뒤 $k\leq4$는 얻고 $k=8,24$는 아직 없습니다. 소멸 시간은 250, 2000, 8000, 18650걸음입니다.

- $\log\tau_k$ 대 $\log k$의 기울기는 3.1입니다. 지수 2는 원 위 균등 입력이라는 특정 설정의 값입니다.

- 반대쪽에서 읽으면 정칙화입니다. 백색 잡음은 망이 가장 늦게 배우는 대역에 있어, 일찍 멈추면 잡음을 덜 배웁니다.

</div>
</div>

---
layout: prism
heading: "실험: 접선 커널의 고윳값을 주파수별로 재기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, m = 256, 8192
th = 2 * np.pi * np.arange(n) / n; X = np.stack([np.cos(th), np.sin(th)], 1)   # 원 위의 좌표 256개
W = rng.normal(size=(m, 2)); b = rng.normal(size=m); a = rng.normal(size=m)     # 폭 8192의 2층 ReLU 망
pre = X @ W.T + b; act = np.maximum(pre, 0); d = (pre > 0) * a
K = (act @ act.T + (d @ d.T) * (X @ X.T + 1)) / m                               # 접선 커널 K = J J^T
ks = [1, 2, 3, 4, 8, 16]; lam = []
for k in ks:
    v = np.cos(k * th); v /= np.linalg.norm(v)                                  # 푸리에 모드
    lam.append(float(v @ K @ v))
    print(f"k = {k:2d}:  고윳값 {lam[-1]:9.4f}   수렴 시간 t_k / t_1 = {lam[0] / lam[-1]:8.1f}")
slope = np.polyfit(np.log(ks), np.log(lam), 1)[0]
print(f"log 고윳값 대 log k의 기울기 = {slope:.2f}  (고윳값이 k의 멱법칙으로 줄어듭니다)")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">암묵 신경 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스펙트럼 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">푸리에 특징</span></p>
</div>
</div>

---
layout: prism
heading: 푸리에 특징 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- 처방은 입력을 바꾸는 것입니다. 좌표를 주파수 벡터 $\mathbf{b}_1,\dots,\mathbf{b}_J$의 사인·코사인으로 올린 뒤 $f_\theta(\gamma(\mathbf{x}))$를 학습합니다. 식 (16.1):

$$
\gamma(\mathbf{x})=\frac{1}{\sqrt{J}}\big[\cos(2\pi\mathbf{b}_1^\top\mathbf{x}),\,\sin(2\pi\mathbf{b}_1^\top\mathbf{x}),\,\dots,\,\cos(2\pi\mathbf{b}_J^\top\mathbf{x}),\,\sin(2\pi\mathbf{b}_J^\top\mathbf{x})\big]
$$

- (정리 16.3.1) (i) 특징의 내적은 좌표 차이만의 함수입니다.

$$
\gamma(\mathbf{x})^\top\gamma(\mathbf{x}')=\frac{1}{J}\sum_{j=1}^{J}\cos\big(2\pi\mathbf{b}_j^\top(\mathbf{x}-\mathbf{x}')\big)\triangleq h(\mathbf{x}-\mathbf{x}')
$$

<div class="sub-item">

(ii) $\mathbf{b}_j\sim\mathcal{N}(\mathbf{0},\sigma^2I)$이면 $J\to\infty$에서 $\mathbb{E}[h(\boldsymbol{\Delta})]=e^{-2\pi^2\sigma^2\lVert\boldsymbol{\Delta}\rVert^2}$입니다. 상관 길이는 $1/(2\pi\sigma)$입니다.

</div>

<div class="sub-item">

(iii) $\gamma$를 첫 층으로 받은 망의 접선 커널은 $h$를 통해서만 좌표에 의존합니다. 곧 정상 커널입니다.

</div>

- 맨 좌표 MLP의 커널 스펙트럼은 손댈 수 없는 모양으로 굳어 있었습니다. 푸리에 특징은 그것을 $\sigma$로 설계하는 커널로 바꿉니다.

---
layout: prism
heading: 푸리에 특징 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 25rem;" />

- 과소 대역폭: 커널의 폭이 신호 세부의 규모보다 넓으면 세부가 뭉개집니다. 맨 좌표 MLP가 이 극단입니다.

- 과대 대역폭: 커널의 폭이 관측 격자 간격보다 좁으면 이웃 관측이 서로 풀려 관측 사이가 제약되지 않습니다(그림 16.6).

<div class="sub-item">

(예제 16.3.1) $\sigma=1$: $h(0.1)\approx0.821$, $h(0.25)\approx0.291$. $\sigma=4$: $h(0.1)\approx0.042$, $h(1/96)\approx0.966$, $h(3/96)\approx0.735$.

</div>

---
layout: prism
heading: "플레이그라운드: 대역폭과 커널의 폭"
---

<BandwidthPlay />

---
layout: prism
heading: 푸리에 특징 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 16.7: 픽셀의 4분의 1을 검증용으로 감추고 $\sigma$를 훑었습니다.

- 학습 PSNR은 18.9에서 41.2 dB까지 단조로 오릅니다. 검증 PSNR은 $\sigma=4$에서 22.2 dB의 봉우리를 갖고, $\sigma=32$에서는 9.9 dB로 맨 좌표(18.9 dB)보다 나쁩니다.

- 적정 $\sigma$는 신호의 스펙트럼과 관측 격자가 함께 정합니다. 자동 선택 공식이 없습니다.

- 사인 위치 부호화, RoPE, 푸리에 특징은 한 가족입니다(표 16.2).

</div>
</div>

---
layout: prism
heading: "연습: 학습 시간표와 대역폭"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (a) $\lambda_k=ck^{-\alpha}$일 때 $t_{16}/t_2$를 $\alpha=2$와 $\alpha=3.1$에서 구하세요. $8^{3.1}\approx630$입니다.

- (b) 실측 소멸 시간 $\tau_1=250$, $\tau_2=2000$, $\tau_3=8000$, $\tau_4=18650$에서 이웃한 쌍마다 지수 $\alpha$를 추정하세요. $\ln4/\ln1.5\approx3.42$, $\ln2.33/\ln1.33\approx2.94$입니다.

- (c&#41; $J=2$, $b_1=1$, $b_2=3$에서 $\gamma(0.1)^\top\gamma(0.25)$를 정리 16.3.1(i)로 구하세요. $\cos54^\circ\approx0.588$, $\cos162^\circ\approx-0.951$입니다.

- (d) 관측 격자가 $[0,1]$ 위의 256점입니다. 상관 길이 $1/(2\pi\sigma)$가 격자 간격과 같아지는 $\sigma$와, 격자 다섯 칸과 같아지는 $\sigma$를 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 학습 시간표와 대역폭"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $t_k\propto k^\alpha$이므로 $t_{16}/t_2=8^\alpha$입니다. $\alpha=2$이면 64배, $\alpha=3.1$이면 약 630배입니다. 지수를 낮게 잡으면 예산을 10배 가까이 적게 잡습니다.

- (b) $\ln(2000/250)/\ln2=3.00$, $\ln(8000/2000)/\ln1.5\approx3.42$, $\ln(18650/8000)/\ln(4/3)\approx2.94$입니다. 셋 다 3 근방이고 2와는 떨어져 있습니다.

- (c&#41; $\tfrac12\big[\cos(2\pi\cdot0.15)+\cos(2\pi\cdot0.45)\big]=\tfrac12(0.588-0.951)\approx-0.18$입니다. 좌표의 차이 0.15만 썼습니다.

- (d) $1/(2\pi\sigma)=1/256$에서 $\sigma\approx40.7$, $1/(2\pi\sigma)=5/256$에서 $\sigma\approx8.1$입니다. 두 실패 사이의 창은 대략 $8<\sigma<41$입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 암묵 신경 표현은 신호 하나를 망 하나의 가중치로 담습니다. 저장과 질의의 비용이 배열과 반대입니다.

- 선형화 영역에서 잔차는 접선 커널의 고유 방향마다 $e^{-\lambda t}$로 사라집니다. 고윳값이 주파수의 멱법칙으로 줄어들어 저주파부터 학습됩니다.

- 푸리에 특징은 커널을 정상 커널로 바꾸고, $\sigma$가 상관 길이를 정합니다.

- $\sigma$가 작으면 흐려지고 크면 관측 사이가 풀립니다. 검증 픽셀로 골라야 합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 D · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">SIREN, 신경 방사장</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">주기 활성과 SIREN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부피 렌더링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표본 배치와 인코딩</span></p>
</div>
</div>

---
layout: prism
heading: 주기 활성과 SIREN (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 두 번째 처방은 활성 함수 자체를 바꿉니다. 모든 층의 활성을 사인으로 둔 망이 SIREN입니다.

$$
\mathbf{h}^{(1)}=\sin\big(\omega_0\,W^{(0)}\mathbf{x}+\mathbf{b}^{(0)}\big),\qquad\mathbf{h}^{(l+1)}=\sin\big(W^{(l)}\mathbf{h}^{(l)}+\mathbf{b}^{(l)}\big)\quad(l\geq1)
$$

<div class="sub-item">

$\omega_0$은 첫 층의 주파수 스케일이고 관행값은 30입니다.

</div>

- 사인의 도함수는 위상이 밀린 사인입니다. 그래서 SIREN의 도함수도 같은 종류의 망이고, 몇 번을 미분해도 0이 되지 않습니다.

<div class="sub-item">

ReLU 망은 조각별 선형이라 2계 도함수가 거의 어디서나 0입니다. 미분에 손실을 거는 응용에서 이 차이가 결정적입니다.

</div>

- 푸리에 특징과 같은 점: 첫 층이 주파수를 주입합니다. $\omega_0$과 $\sigma$는 같은 역할의 손잡이입니다.

<div class="sub-item">

첫 층 가중치의 표준편차가 $s$이면 유효 주파수 규모는 SIREN이 $\omega_0s$, 푸리에 특징이 $2\pi\sigma$입니다. $\omega_0=30$, $s=1$은 $\sigma\approx4.8$에 해당합니다.

</div>

---
layout: prism
heading: 주기 활성과 SIREN (2/3)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 7.1절의 방법을 사인에 대해 실행합니다.

- (명제 16.4.1) 층 입력이 $\sin(z)$, $z\sim\mathcal{N}(0,q_{\mathrm{in}})$이고 가중치의 분산이 $V$, 팬인이 $n$이면 식 (16.2):

$$
q_{\mathrm{out}}=nV\,\mathbb{E}[\sin^2z]=\frac{nV}{2}\big(1-e^{-2q_{\mathrm{in}}}\big)
$$

- $nV=2$이면 $q\mapsto1-e^{-2q}$가 $q^*\approx0.797$에서 안정 고정점을 갖습니다. 기울기는 $2e^{-2q^*}\approx0.41$입니다.

- 균등 초기화 $\operatorname{Uniform}(-a,a)$는 $V=a^2/3$이므로 $a=\sqrt{6/n}$이 $nV=2$입니다. SIREN 처방의 정체입니다.

- (예제 16.4.1) $nV=1$이면 $1\to0.432\to0.289\to0.219\to\cdots$로 0을 향해 줄어듭니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 사인 층의 분산 재귀"
---

<SineInitPlay />

---
layout: prism
heading: 주기 활성과 SIREN (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 16.9: 8층 SIREN에서 초기화 배율 $c\cdot\sqrt{6/n}$의 $c$를 0.25에서 4까지 훑었습니다.

- $c\in[1,2]$에서만 학습이 성립합니다(43 dB 이상). $c\leq0.5$는 20 dB로 완만히 무너지고, $c=4$는 13 dB로 평균만 맞힙니다.

- $c=2$는 시드에 따라 33 dB로도 120 dB로도 끝납니다. 같은 훑기를 4층에서 하면 $c=4$도 33 dB를 넘습니다.

- 취약성은 구조의 상수가 아니라 깊이의 증가 함수입니다.

- 주기성 때문에 서로 다른 가중치가 같은 함수를 만들고, 앨리어싱이 생길 수 있습니다.

</div>
</div>

---
layout: prism
heading: "실험: 사인 층을 지나는 분산"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, depth = 1024, 8
for c in [0.5, 1.0, 2.0]:                                        # 초기화 배율: a = c * sqrt(6 / n)
    a = c * np.sqrt(6 / n); nV = n * a * a / 3; q = 1.0; out = []
    z = rng.normal(size=(2000, n))                               # 첫 사전 활성의 분산 1
    for l in range(depth):
        W = rng.uniform(-a, a, size=(n, n)); z = np.sin(z) @ W.T
        q = nV / 2 * (1 - np.exp(-2 * q)); out.append((z.var(), q))
    s = "  ".join(f"{v:.3f}/{t:.3f}" for v, t in out[::2] + [out[-1]])
    print(f"c = {c}: nV = {nV:.1f}   층 1, 3, 5, 7, 8의 분산 (실측/식 16.2)  {s}")
print("nV = 2의 고정점은 0.797입니다. 배율이 작으면 0으로 줄고, 크면 분산 4에 앉아 사인이 여러 주기에 걸칩니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">주기 활성과 SIREN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">부피 렌더링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표본 배치와 인코딩</span></p>
</div>
</div>

---
layout: prism
heading: 부피 렌더링 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 신경 방사장(NeRF)은 한 장면을 여러 시점에서 찍은 사진으로부터 새 시점의 사진을 만듭니다. 표현은 좌표 함수입니다. 위치와 방향을 받아 밀도 $\tau$와 색 $c$를 냅니다.

- (정리 16.5.1) 투과율을 $T(t)=\exp\big(-\int_{t_n}^{t}\tau(s)\,\mathrm{d}s\big)$로 두면 광선의 렌더링 적분은 식 (16.3):

$$
C=\int_{t_n}^{t_f}T(t)\,\tau(t)\,c(t)\,\mathrm{d}t
$$

- 광선을 길이 $\delta_i$의 구간으로 나누고 구간마다 $\tau_i,c_i$를 상수로 두면 식 (16.4):

$$
\hat C=\sum_{i=1}^{M}T_i\,\alpha_i\,c_i,\qquad\alpha_i=1-e^{-\tau_i\delta_i},\qquad T_i=\prod_{j<i}(1-\alpha_j)
$$

<div class="sub-item">

근사는 구간 안에서 상수라는 가정뿐이고 구간 안의 적분은 엄밀합니다.

</div>

- $\hat C$는 망 출력 $(\tau_i,c_i)$의 매끄러운 함수입니다. 픽셀 손실의 기울기가 모든 표본을 통해 흐릅니다.

---
layout: prism
heading: 부피 렌더링 (2/2)
---

<div style="display:grid; grid-template-columns: 1fr 1.15fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 가중치 $w_i=T_i\alpha_i$는 "앞에서 살아남았고 여기서 잡혔다"의 곱입니다(그림 16.10).

- 소멸을 비율 $\tau(t)$의 푸아송 과정으로 보면 $T(t)$는 광자가 $t$까지 살아남을 확률입니다. 픽셀색은 광자가 멈추는 위치의 분포에 대한 색의 기댓값입니다.

- (예제 16.5.1) $\tau=(0.5,2.0,1.0)$, $c=(0.2,0.9,0.4)$, $\delta=1$이면 $\alpha=(0.393,0.865,0.632)$, $T=(1,0.607,0.082)$, $w=(0.393,0.524,0.052)$입니다. 통과 확률은 0.030입니다.

- 불투명한 표면에서는 $w$가 표면 깊이에 몰립니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 광선 하나의 렌더링"
---

<VolumeRenderPlay />

---
layout: prism
heading: "실험: 이산화한 렌더링과 그 기울기"
---

<PyRunner>

```python
import numpy as np
def render(tau, c, delta):
    alpha = 1 - np.exp(-tau * delta)                             # 구간에서 잡힐 확률
    T = np.concatenate([[1.0], np.cumprod(1 - alpha)[:-1]])      # 앞에서 살아남을 확률
    w = T * alpha; return w @ c, w, T
tau = np.array([0.5, 2.0, 1.0]); c = np.array([0.2, 0.9, 0.4]); delta = 1.0
C, w, T = render(tau, c, delta)
print("투과율 T =", np.round(T, 3), "  가중치 w =", np.round(w, 3), f"  통과 확률 = {1 - w.sum():.3f}")
print(f"픽셀색 (식 16.4) = {C:.4f}")
t = np.linspace(0, 3, 300001); dt = t[1] - t[0]; i = np.minimum(t.astype(int), 2)    # 식 (16.3)의 직접 적분
Tt = np.exp(-np.concatenate([[0], np.cumsum(tau[i] * dt)[:-1]]))
print(f"픽셀색 (식 16.3을 잘게 적분) = {np.sum(Tt * tau[i] * c[i] * dt):.4f}")
g = [float((render(tau + 1e-6 * np.eye(3)[j], c, delta)[0] - C) / 1e-6) for j in range(3)]
print("밀도에 대한 기울기 dC/dtau =", np.round(g, 4), " (첫 구간의 밀도를 올리면 뒤의 밝은 구간이 가려집니다)")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">주기 활성과 SIREN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부피 렌더링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">표본 배치와 인코딩</span></p>
</div>
</div>

---
layout: prism
heading: 표본 배치와 인코딩
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 이산화의 비용: 픽셀 하나에 표본 $M$개, 표본마다 순전파 한 번입니다. $800^2$ 픽셀에 $M=128$이면 이미지 한 장에 약 8천만 번입니다.

- 계층적 표본화: 빈 공간에 표본을 낭비하지 않습니다. 가중치 $w_i$가 큰 곳에 표본을 다시 놓습니다. 표본 배치는 중요도의 문제입니다.

- 다중 해상도 해시 인코딩: 여러 해상도의 가상 격자 꼭짓점에 학습 가능한 특징 벡터를 해시 테이블로 저장합니다. 질의는 조회와 선형 보간, 그리고 아주 작은 MLP입니다.

<div class="sub-item">

미세 해상도에서는 해시 충돌이 생기지만 풀지 않습니다. 기울기가 큰 항목이 학습을 지배해 충돌을 통계적으로 흡수합니다.

</div>

- 원리로 보면 용량의 이사입니다. 신호의 내용이 망(전역, 느린 질의)에서 자료구조(국소, 빠른 질의)로 옮겨 가고, 망은 마무리 해석기로 줄어듭니다.

<div class="sub-item">

표 16.1의 "점 질의" 행을 겨냥한 설계입니다.

</div>

---
layout: prism
heading: 관측되지 않은 각도
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch16-fig-5-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 16.11: NeRF를 2차원으로 줄인 실습입니다. 원판 두 개의 장면을 평행 광선으로 찍은 64픽셀 "사진"으로 학습합니다.

- 학습 구간 안의 새 각도(보간)에서는 렌더가 맞고, 복원된 밀도장이 장면의 기하를 닮습니다.

- 학습 구간 밖의 각도(외삽)에서는 무너집니다.

- NeRF가 하는 일의 정확한 이름은 3차원 재구성이 아니라 관측된 뷰들의 보간입니다. 어느 광선도 지나지 않은 곳의 값은 망의 귀납 편향이 정합니다.

- 남길 원리 넷: 좌표 함수라는 표현, 대역을 설계하는 인코딩, 미분 가능한 관측 모델, 중요도에 따른 표본 배치.

</div>
</div>

---
layout: prism
heading: "연습: 고정점, 광선, 비용"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (a) $nV=3$에서 재귀 $q\mapsto1.5(1-e^{-2q})$를 $q_0=1$부터 돌리면 $1\to1.297\to1.388\to1.407\to1.410$입니다. 고정점에서 기울기 $3e^{-2q^*}$를 구해 안정인지 판정하세요. $e^{-2.82}\approx0.060$입니다.

- (b) 광선 위 두 구간의 밀도가 $\tau=(1,1)$, 색이 $c=(1,0)$, $\delta=1$입니다. 가중치와 픽셀색, 통과 확률을 구하세요. $e^{-1}\approx0.368$입니다.

- (c&#41; $512^3$ 격자의 밀도장을 float32로 저장하면 몇 바이트입니까? 폭 256, 은닉 8층 MLP의 파라미터는 약 46만 개입니다. 저장량의 비를 구하세요.

- (d) $800\times800$ 화소마다 표본 128개를 질의하고 질의당 연산을 $2\lvert\theta\rvert$로 어림하면 이미지 한 장의 총 연산은 얼마입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 고정점, 광선, 비용"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 고정점은 $q^*\approx1.41$이고 기울기는 $3\times0.060\approx0.18<1$이라 안정입니다. $nV=2$의 0.41보다 빨리 수렴하지만 사전 활성의 표준편차가 $\sqrt{1.41}\approx1.19$로 커집니다.

- (b) $\alpha=(0.632,0.632)$, $T=(1,0.368)$, $w=(0.632,0.233)$입니다. 픽셀색은 0.632, 통과 확률은 $0.368^2\approx0.135$입니다. 뒤 구간은 색이 0이라 기여하지 않습니다.

- (c&#41; $512^3\times4\approx5.4\times10^8$바이트(약 537 MB)입니다. MLP는 $4.6\times10^5\times4\approx1.8$ MB라 약 290배 작습니다.

- (d) 질의는 $800^2\times128\approx8.2\times10^7$번이고, 총 연산은 $8.2\times10^7\times9.2\times10^5\approx7.5\times10^{13}$입니다. 저장에서 번 것을 질의에서 치릅니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- SIREN은 활성을 사인으로 바꿉니다. 도함수도 같은 종류의 망입니다.

- 사인 층의 분산 재귀 $q\mapsto\frac{nV}{2}(1-e^{-2q})$에서 $nV=2$가 안정 고정점 $0.797$을 주고, 그것이 $\sqrt{6/n}$ 초기화입니다. 창은 좁고 깊이와 함께 더 좁아집니다.

- 부피 렌더링은 $w_i=T_i\alpha_i$로 색을 섞습니다. 미분 가능한 관측 모델이 표현과 픽셀을 잇습니다.

- NeRF는 관측된 뷰들의 보간입니다. 관측되지 않은 각도에서는 무너집니다.

- 강의 뒤 읽기: 16.1–16.5절.

- 다음 주: 전문가 혼합과 라우팅, 라우팅 붕괴, 상위 $k$ 라우팅의 기울기(17.1–17.3절), 용량 계수, 조기 종료, 처리량(17.4–17.6절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
