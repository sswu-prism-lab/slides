---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module E2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 E · 2주차: 표현의 기하</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E2</span> <span class="text-gray-900 dark:text-gray-100">표현의 기하</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E3</span> <span style="color:#9aa0a6;">전이, 연속, 메타 학습</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">신경 붕괴 (23.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">단체 등각 밀착 프레임 (23.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">붕괴는 좋은가 나쁜가 (23.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">내재 차원 추정 (23.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위상으로 표현 보기 (23.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">다양체 가설의 검증 (23.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 지난주 연습: 단위 벡터 $B$개의 쌍 코사인은 $-1/(B-1)$ 아래로 내려갈 수 없었습니다. 오늘 그 등호의 배치를 만납니다.

- 19.2절: 선형 프로브로 표현에 무엇이 들어 있는지를 쟀습니다. 19.2.7항에서 중간 층이 전이에 더 좋은 이유를 미뤄 두었습니다.

- 20.3절: 유효 차원이 거리 집중을 지배했습니다. 20.4.6항: 이방성이 나쁜 표현과 상관된다고 해서 이방성을 고치면 표현이 좋아지는 것은 아니었습니다.

<div class="sub-item">

오늘은 표현을 만드는 방법이 아니라 학습이 끝난 표현의 모양을 재는 도구입니다. 재는 도구마다 대조군과 보고 규율이 붙습니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 학습 오차가 0이 된 뒤에도 계속 학습하면 마지막 층의 표현은 어디로 갑니까?

- 그 모양은 다른 과제에도 좋은 모양입니까?

- 표현이 "몇 차원"이라는 말은 무엇을 잰 것입니까?

- 데이터가 저차원 다양체 위에 있다는 가설은 무엇이 관찰되면 틀린 것입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">신경 붕괴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">단체 등각 밀착 프레임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">붕괴는 좋은가 나쁜가</span></p>
</div>
</div>

---
layout: prism
heading: 신경 붕괴 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 26rem;" />

- (정의 23.1.1) 마지막 특징 $h_{c,i}$, 클래스 평균 $\mu_c$, 전역 평균을 뺀 $\tilde\mu_c=\mu_c-\mu_G$에 대해

<div class="sub-item">

NC1 (클래스 내 변동 소멸): 클래스 내 산포 $\Sigma_W$가 클래스 간 산포 $\Sigma_B$에 비해 0으로 갑니다.

</div>

<div class="sub-item">

NC2 (단체 ETF 구조): $\tilde\mu_c$들의 노름이 같아지고 쌍 코사인이 $-1/(K-1)$로 갑니다.

</div>

<div class="sub-item">

NC3 (자기쌍대): 분류기 가중치 $W$가 노름을 맞춘 $\tilde\mu$ 행렬과 일치합니다.

</div>

<div class="sub-item">

NC4 (최근접 평균 규칙): 분류기의 예측이 최근접 클래스 평균 규칙의 예측과 일치합니다.

</div>

- 넷은 순차적 단계가 아니라 같은 국면의 네 측면입니다(그림 23.1).

---
layout: prism
heading: 신경 붕괴 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

- (정리 23.1.1) 특징 $h_{c,i}$를 자유 변수로 두고, 클래스마다 표본 수가 같고, 손실이

$$
\min_{H,W}\ \frac1N\sum_{c,i}\ell_{\mathrm{CE}}(Wh_{c,i},c)+\frac{\lambda_W}{2}\lVert W\rVert_F^2+\frac{\lambda_H}{2}\lVert H\rVert_F^2
$$

이면, $K\leq d+1$일 때 모든 전역 최소해에서 NC1–NC4가 성립합니다.

- 증명의 뼈대: 첫째, 손실과 정칙화가 볼록이므로 한 클래스의 특징을 그 평균으로 바꿔도 목적값이 늘지 않습니다(옌센). NC1입니다.

<div class="sub-item">

둘째, 클래스 치환에 대한 대칭과 $\lVert\cdot\rVert_F^2$ 정칙화가 평균들의 노름과 쌍 각도를 같게 만듭니다(엄밀한 증명은 부등식으로 메웁니다).

</div>

<div class="sub-item">

셋째, 등각이면서 최대한 분리된 배치는 단체 ETF입니다(정리 23.2.1). NC3은 $\nabla_W=0$에서, NC4는 NC1–NC3에서 따라옵니다.

</div>

- 가정 둘: 균형 데이터, 특징을 자유 변수로 두는 단순화. 실제 망의 특징은 입력의 함수입니다. 단순화된 모델에서 증명되었고 실제 망에서 관찰되며, 둘을 잇는 유도는 아직 없습니다.

---
layout: prism
heading: 신경 붕괴 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 23.2: 학습 정확도가 1.0에 닿은 뒤에도 3000걸음까지 학습을 이어 갔습니다.

- 정확도 1.0 이후에도 NC1이 0.204에서 0.180으로, NC3이 0.53에서 0.37로 내려갑니다. 언제 멈추는가가 기하를 정합니다.

- 네 지표의 속도가 다릅니다. NC4는 0.888에서 0.0008로 떨어지고 NC2는 0.235에서 0.291로 오히려 커졌습니다.

- 인용할 때 함께 적을 조건 넷: 균형 데이터, 오차 0 이후의 충분한 추가 학습, 마지막 특징 층, $K\leq d+1$. 불균형 데이터에서는 NC4가 0.0076으로 약해집니다.

</div>
</div>

---
layout: prism
heading: "실험: 비제약 특징 모델을 경사하강으로 풀기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); K, d, n = 4, 8, 10; N = K * n       # 클래스 4개, 특징 8차원, 클래스당 10개
H = rng.normal(size=(N, d)); W = 0.1 * rng.normal(size=(K, d)); y = np.repeat(np.arange(K), n); Y = np.eye(K)[y]
unit = lambda A: A / np.linalg.norm(A)
def nc(H, W):
    mu = np.array([H[y == c].mean(0) for c in range(K)]); mt = mu - mu.mean(0)
    nc1 = ((H - mu[y]) ** 2).sum() / N / ((mt ** 2).sum() / K)      # 클래스 내 산포 / 클래스 간 산포
    u = mt / np.linalg.norm(mt, axis=1, keepdims=True); off = (u @ u.T)[~np.eye(K, dtype=bool)]
    return nc1, np.abs(off + 1 / (K - 1)).mean(), np.linalg.norm(unit(W) - unit(mt))
print(" 걸음     손실       NC1        NC2       NC3")
for t in range(5001):                                               # 특징 H 자체가 자유 변수
    Z = H @ W.T; P = np.exp(Z - Z.max(1, keepdims=True)); P /= P.sum(1, keepdims=True)
    if t in (0, 200, 1000, 5000):
        a, b, c = nc(H, W); loss = -np.log(P[np.arange(N), y]).mean()
        print(f"{t:5d}  {loss:8.4f}  {a:9.2e}  {b:8.4f}  {c:8.4f}")
    G = (P - Y) / N; H, W = H - 0.5 * (G @ W + 5e-3 * H), W - 0.5 * (G.T @ H + 5e-3 * W)
print(f"단체 ETF의 쌍 코사인 -1/(K-1) = {-1 / (K - 1):.4f}.  NC2는 쌍 코사인이 이 값에서 벗어난 평균 크기입니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경 붕괴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">단체 등각 밀착 프레임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">붕괴는 좋은가 나쁜가</span></p>
</div>
</div>

---
layout: prism
heading: 단체 등각 밀착 프레임 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정의 23.2.1) 단위 벡터 $u_1,\dots,u_K\in\mathbb{R}^d$가 (i) $\sum_cu_c=0$이고 (ii) 모든 쌍의 내적이 같은 값이면 단체 등각 밀착 프레임(ETF)입니다.

- (정리 23.2.1) 쌍 코사인은 정확히 $-\frac{1}{K-1}$이고, 그런 배치는 $d\geq K-1$일 때에만 존재하며, 최대 쌍 코사인을 최소화하는 문제의 해입니다.

<div class="sub-item">

각도: $\lVert\sum_cu_c\rVert^2=K+K(K-1)\rho=0$에서 $\rho=-\frac{1}{K-1}$입니다.

</div>

<div class="sub-item">

존재: 그람 행렬 $G=\frac{K}{K-1}I-\frac{1}{K-1}\mathbf{1}\mathbf{1}^\top$의 고윳값은 $\frac{K}{K-1}$($K-1$중)과 0입니다. 계수가 $K-1$이므로 $d\geq K-1$이 필요합니다.

</div>

<div class="sub-item">

최적성: 임의의 배치에서 $0\leq K+K(K-1)\bar\rho$이므로 평균 쌍 코사인이 $-\frac{1}{K-1}$ 이상이고, 최댓값은 평균 이상입니다. ETF는 모든 쌍이 평균과 같아 하한을 달성합니다.

</div>

- 값은 $K$에만 의존합니다. $K=3$이면 $-0.5$, $K=10$이면 $-0.111$, $K=1000$이면 $-0.001$입니다. 클래스가 많으면 사실상 직교 배치입니다.

- $K=3$, $d=2$: $(1,0)$, $(-\tfrac12,\tfrac{\sqrt3}{2})$, $(-\tfrac12,-\tfrac{\sqrt3}{2})$. 합이 0이고 쌍 내적이 모두 $-\tfrac12$입니다.

---
layout: prism
heading: "플레이그라운드: 평면에 놓은 K개의 클래스 평균"
---

<EtfPlay />

---
layout: prism
heading: 단체 등각 밀착 프레임 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 23.3: $K=10$에서 $d\geq9$이면 최대 코사인이 $-0.1111$입니다. $d=5$에서 0, $d=2$에서 $+0.809$입니다.

- 평균 코사인은 정보를 주지 않습니다. 전역 평균을 빼면 합이 0에 가까워져 평균이 $-\frac{1}{K-1}$ 근방으로 강제됩니다. 산포나 최댓값을 봅니다.

- 학습된 망의 쌍 코사인 표준편차는 $K=10$, $d=32$에서도 0.399입니다. ETF가 존재할 수 있는데도 도달하지 않았습니다.

- $K\leq d+1$은 언어 모델의 출력층에서 깨집니다. 소프트맥스 병목(20.4.2항)과 같은 뿌리입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신경 붕괴</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">단체 등각 밀착 프레임</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">붕괴는 좋은가 나쁜가</span></p>
</div>
</div>

---
layout: prism
heading: 붕괴는 좋은가 나쁜가 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- NC1이 말하는 것은 같은 클래스의 서로 다른 표본이 표현에서 구별되지 않게 된다는 것입니다. 붕괴가 버리는 것은 클래스 내 구조입니다.

- 대가가 나오는 세 곳:

<div class="sub-item">

전이: 새 과제가 옛 클래스 안의 구별을 요구하면 그 정보는 이미 없습니다.

</div>

<div class="sub-item">

소수 클래스: 표본이 적은 클래스의 평균 추정이 부정확한 채로 모든 표본이 그 주위에 몰립니다.

</div>

<div class="sub-item">

불확실성 추정: 클래스 내 변동이 없으면 어려운 표본과 쉬운 표본이 같은 자리에 놓입니다.

</div>

- 19.2.7항에서 미뤄 둔 답: 마지막 층은 학습 과제의 결정 경계에 필요 없는 정보를 버리도록 학습되고, 그 극한이 신경 붕괴입니다. 중간 층은 아직 그만큼 버리지 않았습니다.

- 이론은 극단적 불균형에서 소수 클래스의 평균들이 겹친다고 예측합니다. 23.3.5항의 실측은 이 예측을 승인하지 않았습니다. 표본 수를 18.5배 기울여도 표본 6개짜리 클래스의 시험 정확도가 0.941이었습니다.

---
layout: prism
heading: 붕괴는 좋은가 나쁜가 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 23.4: 클래스 0–4로 학습한 망에서 NC1이 conv1의 1.125에서 마지막 특징의 0.095로 줄어드는 동안, 본 적 없는 클래스 5–9의 프로브 정확도가 0.990에서 0.679로 내려갑니다.

- 레이블 평활을 0에서 0.3까지 올리면 NC1이 0.087에서 0.005로 더 작아집니다. 전이는 0.679, 0.788, 0.676, 0.724로 단조롭지 않습니다.

- 수렴했다는 것과 좋은 표현이라는 것은 다릅니다. 지표를 고치면 표현이 좋아진다는 처방은 따라 나오지 않습니다.

</div>
</div>

---
layout: prism
heading: "연습: ETF와 그 조건"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 세 벡터 $(1,0)$, $(-\tfrac12,\tfrac{\sqrt3}{2})$, $(-\tfrac12,-\tfrac{\sqrt3}{2})$의 합과 쌍 내적을 확인하세요. $K=4$, $d=2$에서는 왜 같은 구성이 불가능합니까?

- (b) 평면에 네 단위 벡터를 가장 멀리 놓으면 최대 쌍 코사인은 얼마입니까? $K=4$의 ETF 값과 비교하세요.

- (c&#41; 출력 어휘가 5만이고 은닉 차원이 4096인 언어 모델의 출력층에서 단체 ETF가 존재합니까?

- (d) "이 모델은 신경 붕괴를 보였다"는 문장에 함께 적혀야 할 것을 넷 이상 드세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: ETF와 그 조건"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 합은 $(0,0)$이고 쌍 내적은 $-\tfrac12+0=-\tfrac12$, $\tfrac14-\tfrac34=-\tfrac12$입니다. $K=4$이면 $d\geq K-1=3$이 필요합니다. 평면에는 없습니다.

- (b) 정사각형의 꼭짓점 방향이 최선이고 이웃한 쌍의 코사인이 0입니다. ETF 값 $-\tfrac13$까지 내려가지 못합니다. 이때에도 평균 쌍 코사인은 $(4\times0+2\times(-1))/6=-\tfrac13$입니다. 평균은 차이를 보지 못합니다.

- (c&#41; $d\geq K-1$이 깨지므로 존재하지 않습니다. 어떤 토큰 쌍은 서로 가까울 수밖에 없습니다.

- (d) 어느 지표로 어느 문턱을 넘었는지, 균형 데이터인지, 오차 0 이후 얼마나 더 학습했는지, 어느 층에서 쟀는지, $K\leq d+1$인지.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 신경 붕괴는 같은 국면의 네 측면입니다. 비제약 특징 모델에서 전역 최소해로 증명되었고, 실제 망과 잇는 유도는 없습니다.

- 단체 ETF의 쌍 코사인은 $-1/(K-1)$이고 $d\geq K-1$에서만 존재합니다. 평균 코사인이 아니라 산포나 최댓값으로 잽니다.

- 붕괴가 버리는 것은 클래스 내 구조입니다. 붕괴한 층은 전이가 나쁩니다.

- 수렴했다는 것과 좋은 표현이라는 것은 다릅니다. 지표를 개선하는 것이 목적이 되면 안 됩니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 E · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">내재 차원, 위상, 다양체 가설</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">내재 차원 추정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위상으로 표현 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">다양체 가설의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 내재 차원 추정 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 추정량 | 정의 | 재는 것 | 주 약점 |
|---|---|---|---|
| PCA 설명 분산 | 고윳값의 누적합이 문턱(95%)을 넘는 최소 개수 | 선형 차원 | 휘어진 다양체에 과대 |
| 참여 비율 | $(\sum_i\lambda_i)^2/\sum_i\lambda_i^2$ | 유효 자유도 | 문턱은 없지만 여전히 선형 |
| TwoNN | 최근접 두 이웃의 거리 비 $\mu=r_2/r_1$의 분포 | 국소 다양체 차원 | 표본 수에 민감 |

</div>

- (명제 23.4.1) 점들이 국소적으로 $d$차원 균등 밀도를 가지면 $\Pr(\mu>t)=t^{-d}$입니다. $\log\mu$ 대 $-\log(1-F(\mu))$의 기울기가 $d$의 추정량입니다.

- 스위스 롤(참 2차원): PCA 3, 참여 비율 2.91, TwoNN 1.99. 선형 지표는 휘어진 다양체를 펴지 못합니다.

- 12차원 선형 부분공간: PCA 11, 참여 비율 9.28, TwoNN 10.10. 선형 지표가 원리적으로 옳은데도 유한 표본 때문에 과소추정합니다.

- 셋은 서로 다른 양을 잽니다. 값이 다른 것이 오류가 아닙니다.

---
layout: prism
heading: "플레이그라운드: TwoNN과 유한 표본"
---

<TwoNNPlay />

---
layout: prism
heading: 내재 차원 추정 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-fig-4-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 23.5: 학습된 망에서 층별 곡선의 모양이 추정량마다 다릅니다. PCA는 28에서 49로 올랐다가 5로, 참여 비율은 13.0에서 3.9로 단조 감소, TwoNN은 7.53에서 8.10으로 올랐다가 5.02로 내려갑니다.

- 무작위 초기화 망에서도 층을 따라 차원이 변합니다. 이 곡선을 함께 그립니다.

- 참 12차원 데이터에서 표본을 100에서 1600으로 늘리면 TwoNN이 8.83에서 9.82로 오르지만 12에 못 미칩니다.

- 절댓값을 보고하지 않습니다. 추정량, 표본 수, 대조군의 값, 표본 수에 대한 민감도를 함께 적고 상대 변화만 논합니다.

</div>
</div>

---
layout: prism
heading: "실험: 세 추정량을 알려진 다양체에서 검산하기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n = 1500
def estimates(X):
    lam = np.maximum(np.linalg.eigvalsh(np.cov(X.T))[::-1], 0); sq = (X ** 2).sum(1)
    pca = int(np.searchsorted(np.cumsum(lam) / lam.sum(), 0.95) + 1); pr = lam.sum() ** 2 / (lam ** 2).sum()
    D = np.sqrt(np.maximum(sq[:, None] + sq[None] - 2 * X @ X.T, 0)); np.fill_diagonal(D, np.inf)
    r = np.sort(D, axis=1)[:, :2]; mu = r[:, 1] / r[:, 0]
    return pca, pr, len(X) / np.log(mu).sum()                     # TwoNN: Pr(mu > t) = t^(-d) 의 최대우도 추정
t = 1.5 * np.pi * (1 + 2 * rng.random(n)); h = 21 * rng.random(n)
swiss = np.stack([t * np.cos(t), h, t * np.sin(t)], 1)            # 3차원에 잠긴 2차원 다양체
lin12 = rng.normal(size=(n, 12)) @ rng.normal(size=(12, 40))      # 40차원에 놓인 12차원 선형 부분공간
gauss = rng.normal(size=(n, 40))                                  # 구조 없는 40차원
print("데이터              참 차원   PCA(95%)   참여 비율   TwoNN")
for name, X, dim in [("스위스 롤", swiss, 2), ("12차원 부분공간", lin12, 12), ("등방 가우시안", gauss, 40)]:
    a, b, c = estimates(X); print(f"{name}:  {dim:6d}  {a:8d}  {b:9.2f}  {c:8.2f}")
for m in [100, 400, 1500]:
    print(f"12차원 부분공간, 표본 {m:4d}개: TwoNN = {estimates(lin12[:m])[2]:.2f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">내재 차원 추정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">위상으로 표현 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">다양체 가설의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 위상으로 표현 보기 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 36rem;" />

- 거리가 $\epsilon$ 이하인 점들의 모든 부분집합을 단체로 채운 것이 비에토리스–립스 복합체입니다. $\epsilon$을 키우며 연결 성분과 고리가 생기고 사라지는 것을 (탄생, 사망) 쌍으로 찍은 것이 지속 다이어그램입니다(그림 23.6).

- 대각선에서 멀수록 오래 살아남은 특징입니다. 0차원 지속은 최소 신장 트리와 같습니다.

- 안정성 정리: 두 점 집합의 하우스도르프 거리가 $\delta$이면 두 다이어그램의 병목 거리가 $2\delta$ 이하입니다.

---
layout: prism
heading: 위상으로 표현 보기 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-fig-5-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 23.7: 원형 배치의 $H_1$ 최대 지속은 1.367이고 고리는 하나입니다. 가우시안 덩어리는 최대 지속 0.215에 짧은 고리 19개입니다.

- 학습된 망의 $H_0$ 총 지속은 입력 47.3에서 fc1의 22.0으로 내려갔다가 마지막 특징에서 36.1로 오릅니다. 같은 층에서 무작위 망은 10.4입니다.

- 부분표본 크기가 답을 바꿉니다. $H_0$ 총 지속이 표본 40에서 17.2, 180에서 48.7입니다. 점 수와 반복 간 분산을 함께 보고합니다.

- 위상 지표에서 성능을 예측하는 관계는 확립되지 않았습니다.

</div>
</div>

---
layout: prism
heading: "실험: 0차원 지속과 부분표본의 크기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def h0(X):                                                        # 0차원 지속: 최소 신장 트리의 간선 길이 (프림)
    n = len(X); D = np.linalg.norm(X[:, None] - X[None], axis=-1)
    best = D[0].copy(); done = np.zeros(n, bool); done[0] = True; out = []
    for _ in range(n - 1):
        best[done] = np.inf; j = best.argmin(); out.append(best[j])
        done[j] = True; best = np.minimum(best, D[j])
    return np.sort(out)
th = 2 * np.pi * rng.random(200)
circle = np.stack([np.cos(th), np.sin(th)], 1) + 0.03 * rng.normal(size=(200, 2))
blobs = np.concatenate([rng.normal(size=(100, 2)) * 0.15 + c for c in ([-1, 0], [1, 0])])
for name, X in [("원형 배치", circle), ("두 덩어리", blobs)]:
    e = h0(X); print(f"{name}: 가장 긴 막대 {e[-1]:.3f}, 둘째 {e[-2]:.3f}, 중앙값 {np.median(e):.3f}")
print("두 덩어리에서만 막대 하나가 나머지보다 훨씬 깁니다. 오래 사는 연결 성분이 둘이라는 뜻입니다.")
for m in [40, 80, 160]:
    v = [h0(blobs[rng.choice(200, m, replace=False)]).sum() for _ in range(20)]
    print(f"두 덩어리, 부분표본 {m:3d}개: H0 총 지속 {np.mean(v):.2f} ± {np.std(v):.2f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">내재 차원 추정</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위상으로 표현 보기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">다양체 가설의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 다양체 가설의 검증 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (정의 23.6.1) 강한 판본: 데이터 분포의 지지집합이 $\mathbb{R}^D$의 $d$차원 매끄러운 다양체 $\mathcal{M}$($d\ll D$)과 같습니다. 약한 판본: 지지집합이 $\mathcal{M}$의 $\sigma$-근방에 대부분의 질량을 갖습니다.

<div class="sub-item">

강한 판본은 반례 하나로 반증되지만 그런 점은 잡음으로도 설명됩니다. 약한 판본은 $\sigma$를 지정하지 않으면 공허합니다.

</div>

- 검증 시도 넷: 내재 차원 추정, 국소 선형성, 오토인코더 재구성 오차, 적대적 방향의 차원(48장). 넷 다 지표이고 어느 것도 가설을 직접 검증하지 않습니다.

- 반증 가능성을 만들려면 대조군이 필요합니다. 가장 좋은 대조군은 화소 뒤섞기입니다. 각 표본의 성분을 섞으면 주변분포는 그대로이고 공간 구조만 없어집니다.

- 반증 조건: 실제 데이터의 내재 차원, 국소 선형성, 재구성 오차가 화소 뒤섞기 대조군과 통계적으로 구분되지 않으면 그 데이터에서 다양체 가설은 지지되지 않습니다.

---
layout: prism
heading: 다양체 가설의 검증 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch23-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 23.8: 실제 숫자 이미지의 TwoNN은 8.53, 재구성 상대오차는 0.141입니다. 화소 뒤섞기는 31.99와 0.893, 등방 가우시안은 34.22와 0.890입니다.

- 두 대조군이 거의 같습니다. 그 값이 "구조 없음"의 기준선입니다.

- 8차원 합성 다양체에 두께를 넣으면 TwoNN이 8.14에서 21.96까지 부풉니다.

- 확인된 것은 필요조건입니다. 가설을 전제로 만든 방법이 잘 작동한다는 것도 가설의 증거가 아닙니다.

</div>
</div>

---
layout: prism
heading: "연습: 거리 비, 고리, 대조군"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $\Pr(\mu>t)=t^{-d}$입니다. $d=2$와 $d=10$에서 $\mu>2$일 확률을 구하고, $\mu$의 중앙값을 $d$의 식으로 적으세요.

- (b) 반지름 1인 원주에 12개의 점이 균등하게 놓여 있습니다. 이웃한 점 사이의 거리를 구하세요. $\epsilon$이 그 값을 넘으면 무엇이 생깁니까? $\sin15^\circ\approx0.259$입니다.

- (c&#41; 실제 데이터의 TwoNN이 8.53, 화소 뒤섞기가 31.99, 등방 가우시안이 34.22입니다. 이 세 수로 말할 수 있는 것과 없는 것을 하나씩 적으세요.

- (d) "다양체 가설을 전제로 설계한 오토인코더가 잘 작동하므로 데이터는 저차원 다양체 위에 있다." 이 논증의 형식을 적고 무엇이 필요한지 말하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 거리 비, 고리, 대조군"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) $2^{-2}=0.25$와 $2^{-10}\approx0.001$입니다. 중앙값은 $2^{1/d}$입니다. 차원이 높으면 첫째와 둘째 이웃의 거리가 거의 같습니다. 20.3절의 거리 집중입니다.

- (b) $2\sin(\pi/12)\approx0.52$입니다. $\epsilon$이 그 값을 넘으면 이웃끼리 이어져 연결 성분이 하나가 되고 고리($H_1$) 하나가 태어납니다. 고리는 $\epsilon$이 훨씬 커져 안쪽이 삼각형으로 메워질 때 죽습니다.

- (c&#41; 말할 수 있는 것: 실제 데이터는 구조 없는 기준선과 뚜렷이 다릅니다(약 0.25배). 말할 수 없는 것: 그 구조가 매끄러운 다양체인지. 또 8.53이라는 절댓값 자체도 표본 수에 의존합니다.

- (d) "$H$이면 $M$이 작동한다, $M$이 작동한다, 따라서 $H$"는 후건 긍정입니다. $H$가 틀렸을 때 관찰되지 않을 무언가를 관찰해야 합니다. 대조군이 그 최소한의 장치입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 내재 차원의 세 추정량은 선형 차원, 유효 자유도, 국소 다양체 차원을 잽니다. 절댓값이 아니라 대조군에 대한 상대 변화를 보고합니다.

- 지속 다이어그램에는 안정성 정리가 있습니다. 총 지속 같은 요약값은 표본 수에 따라 달라지고, 성능과의 연결은 아직 약합니다.

- 다양체 가설은 대조군을 두어야 반증 가능한 진술이 됩니다. 현재의 지표로 확인되는 것은 필요조건입니다.

- 강의 뒤 읽기: 23.1–23.6절.

- 다음 주: 무엇이 전이되는가, 미세조정과 특징 왜곡, 파국적 망각(24.1–24.3절), 연속 학습의 세 계열, 메타 학습, 문맥 내 학습(24.4–24.6절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
