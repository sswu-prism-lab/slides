---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module E3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 E · 3주차: 전이, 연속, 메타 학습</p>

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
heading: "모듈 E 일정: 표현 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E1</span> <span style="color:#9aa0a6;">멀티모달</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E2</span> <span style="color:#9aa0a6;">표현의 기하</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E3</span> <span class="text-gray-900 dark:text-gray-100">전이, 연속, 메타 학습</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">무엇이 전이되는가 (24.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">미세조정과 특징 왜곡 (24.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">파국적 망각 (24.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">연속 학습의 세 계열 (24.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">메타 학습 (24.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">문맥 내 학습 (24.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 지난주: 붕괴한 층은 전이가 나빴습니다. NC4는 충분히 학습한 분류망의 예측이 최근접 클래스 평균 규칙과 일치한다는 관찰이었습니다.

- 19.2절, 19.4절: 선형 프로브는 표현에 무엇이 남아 있는지를, CKA는 두 표현이 얼마나 닮았는지를 쟀습니다. 오늘 둘 다 계측기로 돌아옵니다.

- 7.2절: 표준 초기화는 층별 분산을 맞추도록 설계되었습니다.

- 5.4절: 헤시안–벡터 곱은 역전파 두 번으로 계산됩니다.

<div class="sub-item">

오늘은 표현을 옮겨 쓰는 일입니다. 한 과제에서 다른 과제로(전이), 과제의 열을 따라(연속), 과제의 분포를 상대로(메타).

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 사전학습 가중치로 시작하면 더 잘합니다. 그 이득은 표현의 몫입니까, 초깃값의 몫입니까?

- 미세조정은 분포 밖에서 무엇을 망가뜨립니까?

- 옛 과제의 성능이 떨어졌다면 표현이 지워진 것입니까, 판독기가 덮어써진 것입니까?

- 빠르게 적응하도록 학습한 모델은 정말 빠른 적응을 배웠습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">무엇이 전이되는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">미세조정과 특징 왜곡</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">파국적 망각</span></p>
</div>
</div>

---
layout: prism
heading: 무엇이 전이되는가 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (정의 24.1.1) 원 과제 $p_S(x,y)$와 목표 과제 $p_T(x,y)$가 다른 세 방식:

<div class="sub-item">

공변량 변화: $p_S(x)\neq p_T(x)$이지만 $p(y\mid x)$는 같습니다. 레이블 변화: $p_S(y)\neq p_T(y)$이지만 $p(x\mid y)$는 같습니다. 과제 변화: $p(y\mid x)$가 다릅니다.

</div>

- 사전학습으로 초기화한 성능을 $A_{\text{tr}}$, 같은 예산의 무작위 초기화를 $A_{\text{sc}}$라 하면 전이 이득은 $G=A_{\text{tr}}-A_{\text{sc}}$입니다.

- (정의 24.1.2) 사전학습 가중치를 층 안에서 무작위로 치환해 구조는 지우고 통계(평균, 분산, 노름)는 남긴 초깃값의 성능을 $A_\pi$라 하면 식 (24.1):

$$
G=\underbrace{(A_{\text{tr}}-A_\pi)}_{\text{표현의 몫}}+\underbrace{(A_\pi-A_{\text{sc}})}_{\text{최적화의 몫}}
$$

<div class="sub-item">

최적화의 몫은 좋은 초기화 스케일만으로 얻는 이득입니다. 표준 초기화가 이미 분산을 맞춘다면 작아야 합니다. 크다면 학습 설정이 초기화에 민감하다는 신호입니다.

</div>

- 대조군은 코드 몇 줄입니다. 만드는 비용이 낮다는 것이 생략할 변명을 없앱니다.

---
layout: prism
heading: "플레이그라운드: 전이 이득의 두 몫"
---

<TransferSplitPlay />

---
layout: prism
heading: 무엇이 전이되는가 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 24.2: 원 과제는 회전 없는 숫자, 목표는 $\theta$만큼 돌린 숫자 $n$개입니다.

- 이득은 과제가 가깝고 데이터가 적은 구석에 몰려 있습니다. $\theta=0$에서 $n=30$이면 $+22.4$%p, $n=300$이면 $+3.6$%p이고, $\theta=90^\circ$에서는 음수입니다.

- $\theta=20^\circ$, $n=30$: 사전학습 0.898, 층 내 셔플 0.821, 기본 초기화 0.707. $G=+19.1$%p $=+7.7$(표현)$+11.4$(최적화)입니다. 60%가 초기화 통계의 몫입니다.

- (비고 24.1.2) 같은 예산의 처음부터 학습과 함께 보고합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇이 전이되는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">미세조정과 특징 왜곡</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">파국적 망각</span></p>
</div>
</div>

---
layout: prism
heading: 미세조정과 특징 왜곡 (1/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- (정리 24.2.1) 특징이 $\phi(x)=\Phi x$인 선형 모델에서 분포 내 입력이 부분공간 $V$에만 있으면, 경사하강 중 식 (24.2):

$$
\Phi_tP_{V^\perp}=\Phi_0P_{V^\perp},\qquad w_t\neq w_0
$$

- 증명: $\nabla_\Phi\mathcal{L}=2\,\mathbb{E}[(w^\top\Phi x-y)\,w\,x^\top]$이고 $x\in V$이므로 모든 기울기가 $M=MP_V$ 꼴입니다. $V^\perp$ 방향의 특징은 움직이지 않습니다. 판독기 $w$는 움직입니다.

- 분포 밖 입력 $x_{\text{out}}=x_V+x_\perp$의 예측:

$$
w_t^\top\Phi_tx_V+\underbrace{w_t^\top\Phi_0x_\perp}_{\text{옛 특징, 새 판독기}}
$$

- 판독기가 특징보다 빨리 움직이면 판독기가 보지 못한 방향에서 둘의 짝이 어긋납니다(그림 24.3).

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 미세조정과 특징 왜곡 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.85em;">

| 방법 | 학습 파라미터 | 데이터 요구량 | 왜곡 위험 |
|---|---|---|---|
| 선형 프로브 | $O(d)$ | 매우 적음 | 없음 |
| 마지막 블록만 | $O(d^2)$ | 적음 | 낮음 |
| 어댑터, LoRA | $O(rd)$, $r\ll d$ | 적음 | 낮음 |
| 부분 미세조정 | 층 수에 비례 | 중간 | 중간 |
| 전체 미세조정 | 전체 | 많음 | 높음 |

</div>

- 적응은 하나의 행위가 아니라 연속체입니다. 선형 프로브는 $\Phi$를 건드리지 않으므로 짝이 깨지지 않습니다. 다만 사전학습 특징이 이미 충분해야 합니다.

- LP-FT: 왜곡의 크기가 $\lVert w_t-w_\star\rVert$에 비례하므로 판독기를 먼저 맞춥니다. 1단계에서 몸통을 얼리고 선형 프로브를 학습한 뒤 2단계에서 전체를 미세조정합니다.

<div class="sub-item">

분포 밖 성능을 지키는 기법입니다. 분포 내 지표만 보면 전체 미세조정과 거의 같은 값을 줍니다.

</div>

---
layout: prism
heading: 미세조정과 특징 왜곡 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 24.4: $+15^\circ$ 회전 숫자 200개에 적응시키고 $-25^\circ$를 분포 밖으로 두었습니다.

- 분포 내 성능은 선형 프로브 0.945, 전체 미세조정 0.968, LP-FT 0.966입니다. 분포 밖 성능은 사전학습의 0.677에서 0.524, 0.559, 0.538로 모두 내려갑니다.

- 변하는 것은 뒤쪽 층입니다(CKA: conv1 1.000, fc1 0.948). LP-FT의 이득은 이 규모에서 재현되지 않았습니다.

- 학습률을 $10^{-2}$로 올리면 fc1 CKA가 0.859, 분포 밖 성능이 0.412입니다.

</div>
</div>

---
layout: prism
heading: "실험: 옛 특징에 새 판독기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
# 정리 24.2.1: 분포 내 입력이 V = span(e1) 에만 있을 때 특징 Phi 와 판독기 w 를 함께 경사하강
Phi = np.eye(2); w = np.array([0.2, 1.0])
x = np.stack([rng.normal(size=200), np.zeros(200)], 1); y = 2 * x[:, 0]
Phi0, w0 = Phi.copy(), w.copy()
for t in range(2000):
    r = x @ Phi.T @ w - y                                        # 분포 내 잔차
    gPhi = 2 * np.outer(w, (r[:, None] * x).mean(0)); gw = 2 * (r[:, None] * (x @ Phi.T)).mean(0)
    Phi, w = Phi - 0.05 * gPhi, w - 0.05 * gw
print("특징의 둘째 열 (V의 직교 방향): 처음", Phi0[:, 1], " 끝", np.round(Phi[:, 1], 4), " <- 움직이지 않습니다")
print("판독기 w: 처음", w0, " 끝", np.round(w, 3))
print(f"분포 내 예측 (x = e1): {w @ Phi @ [1, 0]:.3f}  (참값 2)")
a, b = w0 @ Phi0 @ [0, 1], w @ Phi @ [0, 1]
print(f"분포 밖 예측 (x = e2): 처음 {a:.3f} -> 끝 {b:.3f}   옛 특징에 새 판독기가 걸렸습니다")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">무엇이 전이되는가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">미세조정과 특징 왜곡</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">파국적 망각</span></p>
</div>
</div>

---
layout: prism
heading: 파국적 망각 (1/3)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 24.3.1) $A_{i,j}$는 $T_i$까지 학습한 시점에 잰 $T_j$의 성능입니다.

$$
\begin{aligned}
\mathrm{ACC}&=\frac1K\sum_{j=1}^{K}A_{K,j}\\
\mathrm{FGT}&=\frac{1}{K-1}\sum_{j=1}^{K-1}\big(\max_{i\leq K}A_{i,j}-A_{K,j}\big)\\
\mathrm{BWT}&=\frac{1}{K-1}\sum_{j=1}^{K-1}\big(A_{K,j}-A_{j,j}\big)
\end{aligned}
$$

- ACC는 마지막 행의 평균, FGT는 정점 대비 하락, BWT는 학습 직후 대비 변화입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 파국적 망각 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 망각의 기제: 두 과제가 같은 파라미터를 공유하는데 $T_2$의 기울기가 $T_1$의 손실을 고려하지 않습니다.

- (명제 24.3.1) 선형 모델에서 $T_1$의 해 $w_1$에서 출발해 $T_2$의 제곱 손실에 경사하강을 수렴시키면 식 (24.6), (24.7):

$$
w_2=w_1+X_2^+(y_2-X_2w_1),\qquad\lVert X_1w_2-y_1\rVert^2-\lVert X_1w_1-y_1\rVert^2=\lVert X_1X_2^+r_2\rVert^2
$$

<div class="sub-item">

갱신이 모두 $X_2$의 행공간 안에 있기 때문입니다. $X_1$의 행공간과 $X_2$의 행공간이 직교하면 망각은 0입니다. 망각의 크기는 두 과제가 파라미터 공간에서 겹치는 정도가 정합니다.

</div>

- (정의 24.3.2) 순차 학습 뒤의 특징 위에서 $T_1$의 선형 프로브를 다시 학습하면 성능이 회복되는 경우가 판독기 망각입니다. 회복되지 않으면 표현 망각입니다.

<div class="sub-item">

처방이 다릅니다. 판독기 망각은 과제별 헤드를 따로 두면 줄지만 표현 망각은 그렇지 않습니다.

</div>

---
layout: prism
heading: 파국적 망각 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-fig-3-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 24.6: 회전각이 다른 다섯 과제입니다. 대각선은 0.96 이상인데 마지막 행은 0.308까지 떨어집니다. ACC 0.552, FGT 0.525입니다.

- 순서만 바꿔도 ACC가 0.543(가까운 것부터)에서 0.738(번갈아)까지 19.5%p 달라집니다.

- 순차 학습을 마친 모델로 $T_1$을 직접 예측하면 0.384입니다. 몸통을 얼리고 $T_1$의 선형 프로브만 다시 학습하면 0.940입니다.

- (비고 24.3.1) 두 수를 함께 보고합니다. 저하의 93%가 판독기 망각이었습니다.

</div>
</div>

---
layout: prism
heading: "실험: 겹침이 정하는 망각"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d = 20
def task(rows):                                                  # 과제: 입력이 특정 좌표들에만 있는 선형 회귀
    X = np.zeros((30, d)); X[:, rows] = rng.normal(size=(30, len(rows))); return X, X @ rng.normal(size=d)
def forget(r1, r2):
    (X1, y1), (X2, y2) = task(r1), task(r2)
    w1 = np.linalg.pinv(X1) @ y1                                 # T1의 해
    step = np.linalg.pinv(X2) @ (y2 - X2 @ w1); w2 = w1 + step   # 식 (24.6): w1에서 출발해 T2로 수렴한 해
    inc = np.sum((X1 @ w2 - y1) ** 2) - np.sum((X1 @ w1 - y1) ** 2)
    return abs(inc), np.sum((X1 @ step) ** 2), np.sum((X2 @ w2 - y2) ** 2)
print("T1은 좌표 0-9를 씁니다.")
print("T2가 쓰는 좌표       T1 손실의 증가   식 (24.7)의 값   T2 손실")
for name, r2 in [("같은 0-9", range(0, 10)), ("절반 겹침 5-14", range(5, 15)), ("겹치지 않음 10-19", range(10, 20))]:
    a, b, c = forget(list(range(0, 10)), list(r2)); print(f"{name}:  {a:12.3f}  {b:12.3f}  {c:10.1e}")
```

</PyRunner>

---
layout: prism
heading: "연습: 분해와 세 지표"
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (a) 네 초기화의 성능이 사전학습 0.898, 층 내 셔플 0.821, 기본 초기화 0.707입니다. 전이 이득과 그 두 몫을 구하세요.

- (b) 세 과제의 성능 행렬이 다음과 같습니다. ACC, FGT, BWT를 구하세요.

$$
A=\begin{bmatrix}0.9&0.3&0.1\\0.6&0.9&0.3\\0.4&0.7&0.9\end{bmatrix}
$$

- (c&#41; 순차 학습 뒤 $T_1$의 직접 예측이 0.384, 프로브 재학습이 0.940, $T_1$만 학습한 모델이 0.982입니다. 저하 가운데 판독기 망각의 비율은 얼마입니까?

- (d) 명제 24.3.1에서 두 과제의 입력이 서로 직교하는 좌표만 쓰면 망각이 0인 이유를 한 문장으로 적으세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 분해와 세 지표"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $G=0.898-0.707=19.1$%p입니다. 표현의 몫은 $0.898-0.821=7.7$%p, 최적화의 몫은 $0.821-0.707=11.4$%p입니다. 60%가 초기화 통계입니다.

- (b) $\mathrm{ACC}=(0.4+0.7+0.9)/3\approx0.667$, $\mathrm{FGT}=\big((0.9-0.4)+(0.9-0.7)\big)/2=0.35$, $\mathrm{BWT}=-0.35$입니다. 나중에 좋아진 과제가 없으면 FGT와 BWT는 부호만 다릅니다.

- (c&#41; 전체 저하는 $0.982-0.384=59.8$%p이고 프로브로 회복되는 양은 $0.940-0.384=55.6$%p입니다. $55.6/59.8\approx93$%가 판독기 망각입니다.

- (d) $T_2$의 갱신은 $X_2$의 행공간 안에만 있고, 그 방향은 $X_1$이 읽지 않으므로 $X_1(w_2-w_1)=0$입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 전이 이득은 표현의 몫과 최적화의 몫으로 나뉩니다. 실측에서 60%가 초기화 통계의 몫이었습니다. 같은 예산의 처음부터 학습을 함께 보고합니다.

- 미세조정은 분포 내 데이터가 보지 못한 방향에서 특징과 판독기의 짝을 어긋나게 합니다. 분포 밖 저하는 분포 내 지표에 나타나지 않습니다.

- 성능 행렬에서 ACC, FGT, BWT를 읽습니다. 순서만으로 결론이 달라집니다.

- 망각의 대부분은 판독기의 문제였습니다. 직접 예측과 프로브 재학습을 함께 보고합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 E · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">연속 학습, 메타 학습, 문맥 내 학습</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">연속 학습의 세 계열</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">메타 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문맥 내 학습</span></p>
</div>
</div>

---
layout: prism
heading: 연속 학습의 세 계열 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 과제 $A$ 다음에 $B$를 배웁니다. 원하는 것은 $p(\theta\mid D_A,D_B)$입니다. 식 (24.8):

$$
\log p(\theta\mid D_A,D_B)=\log p(D_B\mid\theta)+\log p(\theta\mid D_A)-\log p(D_B\mid D_A)
$$

- 둘째 항, 곧 옛 데이터의 사후분포를 갖고 있지 않습니다. EWC는 이 항을 이차식으로 근사합니다.

- (정리 24.4.1) $\theta_A^\star$ 주변의 라플라스 근사 $\log p(\theta\mid D_A)\approx\text{상수}-\tfrac12(\theta-\theta_A^\star)^\top H_A(\theta-\theta_A^\star)$에서 $H_A$를 피셔 정보의 대각으로 바꾸면 식 (24.10):

$$
\mathcal{L}_{\mathrm{EWC}}(\theta)=\mathcal{L}_B(\theta)+\frac{\lambda}{2}\sum_iF_{A,ii}\,(\theta_i-\theta_{A,i}^\star)^2
$$

<div class="sub-item">

$H_A\approx F_A$: 음의 로그우도의 헤시안에서 $\mathbb{E}_{y\sim p_\theta}[\nabla^2p_\theta/p_\theta]=\nabla^2\sum_yp_\theta=0$이라 둘째 항이 사라집니다. 가우스–뉴턴 근사와 같은 등식입니다(4.1절).

</div>

<div class="sub-item">

$\lambda$는 유도에서 나오지 않습니다. 대각 근사와 함께 이 유도의 정직하지 않은 지점입니다.

</div>

---
layout: prism
heading: 연속 학습의 세 계열 (2/3)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 정칙화는 파라미터 공간에서, 리플레이는 데이터 공간에서, 구조는 계산 그래프에서 옛 과제를 보호합니다(그림 24.7).

- 리플레이: 옛 표본을 남겨 새 과제와 섞습니다. 원 표본, 생성 모델, 로짓이나 특징 가운데 무엇을 저장하느냐로 갈립니다.

- 구조: 다중 헤드, 동적 확장, 마스킹. 다중 헤드는 옛 헤드를 지키지만 몸통이 표류해 짝이 어긋납니다.

- 1차원에서 $\ell_A=\tfrac a2(\theta-\mu)^2$, $\ell_B=\tfrac b2(\theta-\nu)^2$이면 식 (24.10)의 최소점은

$$
\theta^\star=\frac{b\nu+\lambda a\mu}{b+\lambda a}
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 60%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: EWC의 1차원 모형"
---

<EwcPlay />

---
layout: prism
heading: 연속 학습의 세 계열 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<div style="margin: 0.3rem auto 0 auto; width: 100%; font-size: 0.8em;">

| 조건 | ACC | 망각 | 마지막 과제 |
|---|---|---|---|
| 처치 없음 | 0.552 | 0.525 | 0.966 |
| EWC | 0.654 | 0.388 | 0.936 |
| 리플레이 (200) | 0.929 | 0.051 | 0.963 |
| 구조 (다중 헤드) | 0.630 | 0.430 | 0.975 |

</div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
td, th { padding: 0.12rem 0.4rem !important; }
</style>

- 표 24.2: 200개짜리 리플레이 버퍼가 EWC를 27.5%p 차이로 이겼습니다. EWC가 쓰는 281 KB에는 $8\times8$ 이미지가 1,088개 들어갑니다.

- (비고 24.4.1) 같은 메모리 예산의 단순 경험 재생과 함께 보고합니다.

- $\lambda$를 5000으로 올리면 옛 과제 평균이 0.462에서 0.756으로 오르고 마지막 과제가 0.963에서 0.595로 내려갑니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속 학습의 세 계열</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">메타 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문맥 내 학습</span></p>
</div>
</div>

---
layout: prism
heading: 메타 학습 (1/3)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.88em; }
</style>

- (정의 24.5.1) 과제마다 데이터를 지지 집합 $S$와 질의 집합 $Q$로 나눕니다. 식 (24.11):

$$
\min_\omega\ \mathbb{E}_{\mathcal{T}\sim p(\mathcal{T})}\,\mathbb{E}_{S,Q\sim\mathcal{T}}\ \mathcal{L}_Q\big(\mathcal{A}_\omega(S)\big)
$$

- 질의 집합은 일반화를 목적함수 안으로 끌고 들어오는 장치입니다.

- MAML은 $\omega$를 초깃값으로 봅니다. 내부 루프 $\theta'=\theta-\alpha\nabla_\theta\mathcal{L}_S(\theta)$의 결과를 $\theta$로 미분하면 식 (24.13):

$$
\nabla_\theta\mathcal{L}_Q(\theta')=\big(I-\alpha\nabla_\theta^2\mathcal{L}_S(\theta)\big)\nabla_{\theta'}\mathcal{L}_Q(\theta')
$$

- 헤시안–벡터 곱이라 역전파 두 번에 계산됩니다. 헤시안 항을 버리면 FOMAML입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 78%;" />

</div>
</div>

---
layout: prism
heading: 메타 학습 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.14rem 0.75rem; }
</style>

- (정의 24.5.2) 프로토타입 분류기: 클래스 $c$의 원형을 $\pi_c=\frac{1}{|S_c|}\sum_{x\in S_c}f_\omega(x)$로 두면 식 (24.14):

$$
p(c\mid x)=\frac{\exp\big(-\lVert f_\omega(x)-\pi_c\rVert^2\big)}{\sum_{c'}\exp\big(-\lVert f_\omega(x)-\pi_{c'}\rVert^2\big)}
$$

<div class="sub-item">

NC4와 같은 규칙입니다. 한쪽에서 창발하는 것을 다른 쪽은 설계로 강제합니다.

</div>

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.8em;">

| 방법 (5방향) | 1샷 | 5샷 | 학습 시간 |
|---|---|---|---|
| 처음부터 (지지 집합만) | 0.821 | 0.945 | — |
| 무작위 인코더 + 최근접 평균 | 0.688 | 0.835 | — |
| 사전학습 + 최근접 평균 | 0.869 | 0.933 | 7.8초 |
| 사전학습 + 로지스틱 회귀 | 0.823 | 0.938 | 7.8초 |
| 프로토타입 망 | 0.859 | 0.934 | 12.9초 |
| ANIL | 0.788 | 0.876 | 22.4초 |
| MAML | 0.796 | 0.874 | 45.0초 |

</div>

---
layout: prism
heading: 메타 학습 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 24.3: 사전학습에 최근접 평균을 얹은 것이 1샷 최고(0.869)입니다. MAML은 7.3%p 낮고 5.8배 비쌉니다. 5샷에서는 처음부터 학습한 기준선이 모두를 이겼습니다.

- 그림 24.10: 시험 때 내부 루프의 범위를 바꾸면 전체 적응 0.884, 마지막 층만 0.827, 몸통만 0.812입니다.

- 적응 전후의 CKA는 conv1 0.9990, conv2 0.9720, fc1 0.9110, 로짓 0.6705입니다. 내부 루프는 몸통을 거의 건드리지 않습니다.

- (비고 24.5.1) MAML이 배운 것은 빠른 적응이 아니라 표현에 가깝습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속 학습의 세 계열</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">메타 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">문맥 내 학습</span></p>
</div>
</div>

---
layout: prism
heading: 문맥 내 학습 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 27rem;" />

- (정의 24.6.1) 고정된 파라미터의 모델에 $(x_1,y_1,\dots,x_k,y_k,x_{\text{query}})$를 넣었을 때 출력이 $y_{\text{query}}$에 가까워지고, 그 정확도가 $k$가 늘수록 개선되면 문맥 내 학습입니다.

- (명제 24.6.1) 선형 어텐션 한 층은 적절한 가중치에서 $\hat y_\ast=x_\ast^\top\big(\eta\sum_iy_ix_i\big)$를 냅니다. $w=0$에서 출발한 경사하강 한 걸음입니다(식 24.16).

- 잡음 없는 선형 회귀에서 최적 예측기의 정규화 오차는 $1-k/d$($k<d$), 0($k\geq d$)입니다(식 24.17).

---
layout: prism
heading: "플레이그라운드: 문맥 길이와 오차"
---

<IclCurvePlay />

---
layout: prism
heading: 문맥 내 학습 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch24-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 24.12: $d=4$의 선형 회귀입니다. 4층 모델의 정규화 MSE는 문맥 0개에서 0.995, 3개에서 0.284, 9개에서 0.0191입니다.

- 규모가 갈림길입니다. 1층은 문맥 9개에서도 0.7253입니다. "창발"의 시점은 문턱값이 정합니다.

- 과제 가중치를 8개로 제한한 대조군은 학습한 $w$에서 0.0066, 새 $w$에서 0.6524입니다. 외운 것이 아님을 대조군이 보입니다.

- $w$의 크기를 3배로 하면 0.1134입니다. 최소자승이라면 0입니다. "암묵적 경사하강"은 은유입니다.

</div>
</div>

---
layout: prism
heading: "실험: 문맥의 예시로 푸는 회귀"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d, trials = 4, 4000
print(" 문맥 k   최소 노름 최소자승   경사하강 한 걸음 (식 24.16)   이론 1 - k/d")
for k in [0, 1, 2, 3, 4, 6, 9]:
    e_ls = e_gd = tot = 0.0
    for _ in range(trials):
        w = rng.normal(size=d); X = rng.normal(size=(k, d)); y = X @ w; xq = rng.normal(size=d); yq = xq @ w
        w_ls = np.linalg.pinv(X) @ y if k else np.zeros(d)       # 문맥의 예시로 푼 최소자승
        w_gd = X.T @ y / (k + d + 1)                             # w = 0 에서 출발한 경사하강 한 걸음, eta = 1/(k+d+1)
        e_ls += (xq @ w_ls - yq) ** 2; e_gd += (xq @ w_gd - yq) ** 2; tot += yq ** 2
    print(f"{k:6d}   {e_ls / tot:14.3f}   {e_gd / tot:18.3f}   {max(0, 1 - k / d):16.2f}")
print("최소자승은 k = d 에서 0에 닿습니다. 한 걸음짜리 경사하강은 같은 방향으로 내려가지만 0에 닿지 않습니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 벌점, 야코비안, 문맥"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 1차원에서 $\ell_A=\tfrac a2(\theta-\mu)^2$, $\ell_B=\tfrac b2(\theta-\nu)^2$이고 $a=4$, $b=1$, $\mu=0$, $\nu=1$입니다. $\lambda=1$과 $\lambda=0.25$에서 EWC의 최소점을 구하세요.

- (b) MAML에서 $\mathcal{L}_S=\tfrac a2\theta^2$이면 내부 루프 $J$걸음의 야코비안은 $(1-\alpha a)^J$입니다. $a=10$일 때 $\alpha=0.05$와 $\alpha=0.25$에서 $J=5$의 값을 구하세요. $0.5^5\approx0.031$, $1.5^5\approx7.6$입니다.

- (c&#41; 식 (24.17)에서 $d=8$일 때 문맥 2개와 8개의 정규화 오차는 얼마입니까?

- (d) "MAML 1샷 0.796"이라는 보고에 함께 있어야 할 기준선을 둘 드세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 벌점, 야코비안, 문맥"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $\theta^\star=\dfrac{b\nu+\lambda a\mu}{b+\lambda a}$이므로 $\lambda=1$이면 $1/5=0.2$, $\lambda=0.25$이면 $1/2=0.5$입니다. $\lambda=1$의 해는 두 과제의 데이터를 합쳐 학습한 사후분포의 최빈값과 같습니다. 이차식이라 라플라스 근사가 정확하기 때문입니다.

- (b) $\alpha=0.05$: $0.5^5\approx0.031$로 소멸합니다. $\alpha=0.25$: $(-1.5)^5\approx-7.6$으로 폭발합니다. $\alpha>2/a$이면 발산합니다. 순환망의 시간 역전파와 같은 구조입니다(12.3절).

- (c&#41; $1-2/8=0.75$와 0입니다. 과제의 차원이 곧 필요한 문맥 길이입니다.

- (d) 같은 몸통의 사전학습에 최근접 클래스 평균을 얹은 것(0.869)과, 지지 집합만으로 처음부터 학습한 것(0.821)입니다. 둘 다 MAML보다 높았습니다.

---
layout: prism
heading: B회차 요약, 모듈 E를 마치며
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- EWC는 옛 과제의 사후분포를 라플라스 근사한 벌점입니다. 같은 메모리의 리플레이를 기준선으로 둡니다.

- MAML의 외부 기울기에는 헤시안이 들어갑니다. 실측에서 MAML이 배운 것은 표현에 가까웠습니다.

- 문맥 내 학습은 파라미터를 바꾸지 않고 예시가 늘수록 좋아지는 현상입니다. 해석과 기제는 따로 검증합니다.

- 24장의 다섯 결과는 모두 기준선을 하나 더 돌린 결과입니다: 초기화 통계의 몫 60%, 판독기 망각 93%, 리플레이 대 EWC 27.5%p, 사전학습 대 MAML 7.3%p, 최소자승이 아닌 문맥 내 학습.

- 모듈 E의 세 주가 남긴 질문은 하나입니다. 무엇과 비교할 것인가.

- 강의 뒤 읽기: 24.1–24.6절, 4부 마무리.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
