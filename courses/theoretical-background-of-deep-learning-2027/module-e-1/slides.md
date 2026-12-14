---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module E1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 E · 1주차: 멀티모달</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E1</span> <span class="text-gray-900 dark:text-gray-100">멀티모달</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">E2</span> <span style="color:#9aa0a6;">표현의 기하</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정렬의 목적함수 (22.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">CLIP의 대조 목적과 배치 (22.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">모달리티 격차 (22.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">토크나이제이션 (22.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제로샷 분류 (22.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">융합 시점 (22.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">한쪽 모달리티가 지배할 때 (22.7절)</p>
  </div>
</div>

---
layout: prism
heading: 모듈 E에서 다루는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.85em;">

| 주 | 장 | 질문 | 이 장이 세우는 대조군 |
|---|---|---|---|
| E1 | 22장 멀티모달 | 두 모달리티를 어떻게 맞추고 합칩니까 | 같은 예산의 단일 모달리티 모델 |
| E2 | 23장 표현의 기하 | 학습이 끝난 표현은 어떤 모양입니까 | 무작위 초기화 망, 화소 뒤섞기 |
| E3 | 24장 전이, 연속, 메타 학습 | 표현을 옮겨 쓰면 무엇이 옮겨집니까 | 같은 예산의 처음부터 학습, 같은 메모리의 리플레이 |

</div>

- 4부에서 본 과정이 건너뛴 세 장입니다. 본 과정 17–18회(W09: 표현, 임베딩의 기하, 자기지도 학습)를 전제로 합니다.

- 세 장의 공통 구조: 지표 하나가 좋아 보일 때 기준선을 하나 더 돌립니다. 결론의 부호가 바뀌는 일이 여러 번 나옵니다.

<div class="sub-item">

22.7절, 24.1절, 24.4절이 4부의 넷째, 다섯째, 여섯째 대조군 요구입니다.

</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 21.1절: InfoNCE가 잴 수 있는 상호정보에는 음성 수 $N$에 대해 $\log N$의 천장이 있었습니다(정리 21.1.1).

- 21.3절: 대조 손실은 정렬과 균일성의 두 항으로 읽혔습니다. 균일성 항이 없으면 표현이 한 점으로 무너졌습니다.

- 21.4.5항: 붕괴는 손실 곡선에 나타나지 않습니다. 스펙트럼(유효 차원)으로 진단합니다.

- 20.2절: 고차원 구면에서 임의의 두 방향은 거의 직교합니다(명제 20.2.1).

<div class="sub-item">

오늘은 인코더가 둘입니다. 이미지와 텍스트처럼 서로 다른 모달리티를 같은 공간에 놓습니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 짝지어진 입력의 표현을 가깝게 만드는 것만으로 충분합니까?

- 배치를 키우면 언제나 좋아집니까?

- 두 모달리티의 표현이 서로 다른 영역에 뭉쳐 있으면 결함입니까?

- 멀티모달 모델의 성능이 높으면 두 모달리티가 모두 쓰이고 있는 것입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정렬의 목적함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">CLIP의 대조 목적과 배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모달리티 격차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토크나이제이션</span></p>
</div>
</div>

---
layout: prism
heading: 정렬의 목적함수 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 22.1.1) 두 인코더 $f_{m_1},f_{m_2}$에 대해 짝지어진 입력의 상이 가깝고 짝지어지지 않은 입력의 상이 멀도록 정하는 문제가 모달리티 정렬입니다.

- 세 접근: 회귀, 정준 상관, 대조. 셋의 차이는 짝지어지지 않은 쌍을 어떻게 다루는가입니다.

- (명제 22.1.1) 회귀 목적 $\mathbb{E}[\lVert f_{m_1}(x_{m_1})-f_{m_2}(x_{m_2})\rVert^2]$의 전역 최소는 0이고, 두 인코더가 같은 상수를 내는 해가 그 값을 달성합니다. 단위 구면에 올려도 같습니다.

<div class="sub-item">

짝지어지지 않은 쌍이 손실에 없으면 목적함수가 붕괴를 벌하지 않습니다. 21.3절의 균일성 항이 없는 것입니다.

</div>

- 대조 목적은 분모에 짝지어지지 않은 쌍을 넣습니다. 식 (22.1):

$$
\mathcal{L}_{\text{con}}=-\mathbb{E}\left[\log\frac{e^{s(x_{m_1},x_{m_2})/\tau}}{\sum_je^{s(x_{m_1},x_{m_2}^{(j)})/\tau}}\right]
$$

---
layout: prism
heading: 정렬의 목적함수 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.1: $8\times8$ 숫자 이미지와 속성 토큰 가방의 짝 데이터입니다.

- 정렬 항만 쓰면 유효 차원이 1.09, 제로샷 정확도가 0.127(우연 0.10)입니다. 대칭 InfoNCE는 14.99와 0.705입니다.

- 정렬 손실은 $2\times10^{-4}$까지 내려갑니다. 손실 곡선은 붕괴를 성공으로 보고합니다.

- 쌍의 잡음에는 문턱이 있습니다. 잡음 비율 0.7까지 성능이 거의 평평하다가 0.9에서 무너집니다.

- "같은 공간에 놓인다"는 은유입니다. 목적함수가 강제하는 것은 짝의 유사도가 더 높다는 순위 조건뿐입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬의 목적함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">CLIP의 대조 목적과 배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모달리티 격차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토크나이제이션</span></p>
</div>
</div>

---
layout: prism
heading: CLIP의 대조 목적과 배치 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 배치의 짝 $\{(x_{m_1}^{(i)},x_{m_2}^{(i)})\}_{i=1}^{B}$에서 정규화된 표현의 유사도 행렬 $S_{ij}=z_{m_1}^{(i)\top}z_{m_2}^{(j)}/\tau$를 만듭니다. 식 (22.2):

$$
\mathcal{L}=\tfrac12\Big[\mathrm{CE}\big(S,\mathrm{diag}\big)+\mathrm{CE}\big(S^\top,\mathrm{diag}\big)\Big]
$$

<div class="sub-item">

대각이 양성이고 나머지가 전부 음성입니다. 첫 항은 이미지에서 텍스트를 찾는 방향, 둘째 항은 그 반대입니다.

</div>

- 배치가 곧 음성 집합이므로 천장 $\log B$가 적용됩니다. 배치를 키우면 천장이 오르고 대조 문제가 어려워집니다.

- 반대 방향의 항: 개념의 수가 $C$이면 앵커 하나가 만나는 거짓 음성은 대략 $(B-1)/C$개이고, 배치 전체로는 $B(B-1)/C$쌍입니다.

- 온도는 $\log(1/\tau)$를 파라미터로 두어 함께 학습합니다. 수렴값은 배치 16에서 0.141, 64에서 0.098, 256에서 0.080입니다. 음성이 많을수록 낮은 온도로 갑니다.

---
layout: prism
heading: "플레이그라운드: 배치 크기와 거짓 음성"
---

<FalseNegPlay />

---
layout: prism
heading: CLIP의 대조 목적과 배치 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.2: 클래스가 10개인 설정에서 배치를 8부터 256까지 훑었습니다.

- 제로샷 정확도가 0.961(배치 8)에서 0.559(배치 256)로 내려갑니다.

- 배치 256이면 앵커 하나당 거짓 음성이 25.5개입니다. 같은 클래스 쌍을 분모에서 빼면 0.988로 회복됩니다. 회복량은 배치 16에서 1.0%p, 64에서 16.8%p, 256에서 42.9%p입니다.

- 정확한 진술: 배치를 키우는 이득은 개념 수가 배치보다 훨씬 클 때만 나타납니다.

- 개념 수가 적은 도메인(소수 질환의 의료 영상, 몇 가지 결함 유형)에 큰 배치 레시피를 옮기면 같은 일이 일어납니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬의 목적함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">CLIP의 대조 목적과 배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">모달리티 격차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토크나이제이션</span></p>
</div>
</div>

---
layout: prism
heading: 모달리티 격차 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 22.3.1) 정규화된 두 표현 집합에 대해 중심 거리는 $\lVert\bar z_{m_1}-\bar z_{m_2}\rVert$이고, 선형 분리 가능성은 두 집합을 구분하는 최적 선형 분류기의 정확도입니다.

- (명제 22.3.1) 두 인코더가 독립으로 무작위 초기화되면 각 출력 분포는 서로 다른 좁은 원뿔에 집중되고, 두 원뿔이 겹칠 확률은 차원이 커질수록 작아집니다.

- 대조 목적은 같은 방향을 향하라고 요구하지 않습니다. 요구하는 것은 순위뿐이라 두 구름을 겹치게 만들 유인이 없습니다.

- 실측: 학습을 한 번도 하지 않은 두 인코더의 출력이 중심 거리 1.28, 선형 분리 가능성 1.000입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 모달리티 격차 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.4: 이 설정에서는 학습이 격차를 줄였습니다. 중심 거리 1.28에서 0.136, 선형 분리 가능성 1.000에서 0.618입니다.

- 중심을 정확히 맞춰 격차를 없애도 제로샷이 0.628에서 0.645, 검색이 0.662에서 0.682입니다. 3%p 이내입니다.

- 텍스트 표현 전체를 평행이동하면 1위 항목은 바뀌지만(일치율 0.635) 클래스 수준의 검색 정확도는 유지됩니다.

- "갈려 있다"는 현상 기술이고 "나쁘다"는 가치 판단입니다. 격차를 목표로 삼기 전에 무엇과 상관되는지 먼저 잽니다.

</div>
</div>

---
layout: prism
heading: "실험: 초기화만으로 생기는 격차"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); n, k, d = 1000, 16, 64
s = rng.normal(size=(n, k))                                      # 두 모달리티가 공유하는 잠재 내용
enc = lambda: (rng.normal(size=(k, 128)) / 4, rng.normal(size=(128, d)) / 11, rng.normal(size=128))
def run(e, x):                                                   # 무작위 초기화 2층 인코더, 출력은 단위 구면
    h = np.maximum(x @ e[0] + e[2], 0) @ e[1]; return h / np.linalg.norm(h, axis=1, keepdims=True)
z1, z2 = run(enc(), s), run(enc(), s)                            # 독립으로 초기화한 두 인코더 (학습 없음)
m1, m2 = z1.mean(0), z2.mean(0); u = m1 - m2; cos = m1 @ m2 / np.linalg.norm(m1) / np.linalg.norm(m2)
print(f"중심 거리 = {np.linalg.norm(u):.3f}   두 중심의 코사인 = {cos:+.3f}")
t = (m1 + m2) @ u / 2; sep = ((z1 @ u > t).mean() + (z2 @ u < t).mean()) / 2
print(f"중심 차이 방향 하나로 가른 선형 분리 정확도 = {sep:.3f}")
S = z1 @ z2.T; top = S.argmax(1)                                 # 검색: 각 z1에 가장 가까운 z2
shift = z2 + 0.5 * rng.normal(size=d) / np.sqrt(d); shift /= np.linalg.norm(shift, axis=1, keepdims=True)
same = ((z1 @ shift.T).argmax(1) == top).mean()
print(f"후보 전체를 같은 벡터로 평행이동한 뒤 상위 1위가 그대로인 비율 = {same:.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정렬의 목적함수</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">CLIP의 대조 목적과 배치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">모달리티 격차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">토크나이제이션</span></p>
</div>
</div>

---
layout: prism
heading: 토크나이제이션 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 모달리티마다 무엇을 하나의 단위로 볼 것인가가 다릅니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.85em;">

| 모달리티 | 이산화 전략 |
|---|---|
| 오디오 | 스펙트로그램의 시간–주파수 격자, 또는 잔차 벡터 양자화로 만든 이산 토큰 열 |
| 비디오 | 시공간 패치(튜블릿), 또는 프레임을 성기게 표본화 |
| 표 형식 | 범주형 열은 임베딩, 수치 열은 구간화하거나 정규화한 스칼라. 대체로 부스팅 트리에 못 미칩니다 |

</div>

- 무엇을 하나의 단위로 묶는 순간 그 단위 안의 구조는 모델이 볼 수 없고 단위 사이의 관계만 남습니다. 귀납 편향의 정의입니다.

<div class="sub-item">

숫자를 통째로 한 토큰으로 만들면 자릿수 사이의 관계를 표현할 수 없습니다(32.2절).

</div>

- 어텐션 비용이 $O(T^2)$이므로 프레임률을 두 배로 하면 비용이 네 배, 공간 해상도를 두 축 모두 두 배로 하면 열여섯 배입니다.

---
layout: prism
heading: 토크나이제이션 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.5: $8\times8$ 이미지를 패치 토큰과 양자화 토큰으로 바꾸어 비교했습니다.

- 패치 토큰은 표본당 256바이트로 0.972, 코드북 32의 양자화 토큰은 10바이트로 0.940입니다. 25배 압축에 3.2%p입니다.

- 코드북이 크다고 좋지 않습니다. $K=8$에서 0.921, 32에서 0.940, 128에서 0.893입니다. 어휘가 커지면 토큰마다의 학습 표본이 줍니다.

- 텍스트 특징의 스케일만 바꿔도 몸통이 쓰는 모달리티가 바뀝니다. 스케일 0.01에서는 텍스트를 지워도 3.7%p만 잃고, 100에서는 이미지를 지워도 9.4%p만 잃습니다. 인코더 출력마다 정규화 층을 둡니다.

</div>
</div>

---
layout: prism
heading: "연습: 손실, 거짓 음성, 토큰"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (a) 배치 $B$에서 양성 쌍의 유사도가 모두 1, 음성 쌍의 유사도가 모두 $\rho$이면 식 (22.2)의 값은 $\log\big(1+(B-1)e^{(\rho-1)/\tau}\big)$입니다. $B=4$, $\rho=0$, $\tau=0.5$에서 계산하세요. $e^{-2}\approx0.135$입니다.

- (b) 단위 벡터 $B$개의 쌍 코사인이 모두 같다면 그 값은 $-1/(B-1)$까지만 내려갑니다. $\lVert\sum_iz_i\rVert^2\geq0$에서 보이세요.

- (c&#41; 앵커 하나당 기대 거짓 음성 $(B-1)/C$를 두 경우에 구하세요: $B=256$, $C=10$과 $B=32768$, $C=10^6$.

- (d) 오디오 1초(16 kHz, 16비트)를 초당 50토큰, 코드북 1024의 이산 토큰으로 바꾸면 비트 수는 몇 분의 1이 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손실, 거짓 음성, 토큰"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $\log(1+3\times0.135)=\log1.406\approx0.34$입니다. 온도를 0.1로 내리면 $e^{-10}$이 되어 손실이 거의 0입니다. 낮은 온도는 같은 배치를 "쉬운" 문제로 만듭니다.

- (b) $\lVert\sum_iz_i\rVert^2=B+B(B-1)\rho\geq0$이므로 $\rho\geq-1/(B-1)$입니다. 등호의 배치가 다음 주의 단체 등각 밀착 프레임입니다(23.2절).

- (c&#41; $255/10=25.5$개와 $32767/10^6\approx0.03$개입니다. 앞은 완화가 필요하고 뒤는 필요 없습니다. 같은 손잡이인데 개념 수가 답을 정합니다.

- (d) 원 파형은 $16000\times16=256{,}000$비트, 토큰은 $50\times\log_21024=500$비트이므로 512분의 1입니다. 버린 것이 무엇인지는 과제가 정합니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 정렬 항만으로는 상수 해가 최적입니다. 짝지어지지 않은 쌍이 손실에 들어가야 합니다.

- 배치는 음성 집합입니다. 천장 $\log B$는 오르고 거짓 음성 $(B-1)/C$도 함께 늡니다.

- 모달리티 격차는 초기화에서 이미 있고, 줄여도 검색과 제로샷은 거의 그대로입니다. 현상 기술과 가치 판단을 나눕니다.

- 토크나이제이션은 압축의 선택이 아니라 귀납 편향의 선택입니다. 모달리티 사이의 스케일을 맞추지 않으면 한쪽이 지배합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 E · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">제로샷, 융합, 모달리티 붕괴</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제로샷 분류</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">융합 시점</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">한쪽 모달리티가 지배할 때</span></p>
</div>
</div>

---
layout: prism
heading: 제로샷 분류 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 클래스 $c$의 프롬프트를 $t_c$라 하고 $w_c=f_{m_2}(t_c)/\lVert f_{m_2}(t_c)\rVert$로 두면 제로샷 예측은 식 (22.3):

$$
\hat y(x)=\arg\max_c\ z_{m_1}(x)^\top w_c
$$

- 가중치 행렬이 $W=[w_1,\dots,w_C]^\top$인 선형 분류기와 같습니다. 제로샷 분류는 분류기 가중치를 학습 대신 텍스트 인코더로 구성하는 것입니다.

<div class="sub-item">

프롬프트를 바꾸는 것은 가중치를 바꾸는 것이고, 여러 프롬프트를 평균하는 것은 가중치를 평균하는 것입니다.

</div>

- 검색과 분류의 비대칭: 분류는 이미지 하나를 $C$개의 프롬프트에 대해, 검색은 텍스트 하나를 $N$개의 이미지에 대해 정렬합니다. 두 방향을 모두 보고합니다.

- "제로샷"은 평가 데이터의 레이블을 학습에 쓰지 않았다는 뜻이고 그 개념을 본 적이 없다는 뜻이 아닙니다. 평가 이미지 자체가 학습 데이터에 들어 있을 수도 있습니다(56.1절).

---
layout: prism
heading: 제로샷 분류 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.6: 같은 모델, 같은 데이터에서 프롬프트 템플릿 40개의 정확도를 쟀습니다.

- 최소 0.600, 최대 0.709로 폭이 10.9%p입니다. 두 모델의 차이가 이보다 작으면 프롬프트의 잡음을 재고 있습니다.

- 앙상블 32개에서 표준편차가 0.0176에서 0.0057로 3.09배 줄어듭니다. 독립이면 5.66배입니다. 프롬프트 임베딩이 서로 상관되어 있습니다.

- 검증에서 최선인 프롬프트를 고르면 시험 정확도가 0.702로 무작위 프롬프트의 평균 0.653보다 5.0%p 높습니다. 선택이 만든 차이입니다. 골랐다면 제로샷이 아닙니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 상관된 프롬프트의 앙상블"
---

<EnsemblePlay />

---
layout: prism
heading: "실험: 프롬프트의 폭, 앙상블, 선택"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); C, d, n, P = 10, 32, 2000, 200
U = rng.normal(size=(C, d)); U /= np.linalg.norm(U, axis=1, keepdims=True)       # 클래스의 참 방향
y = rng.integers(0, C, n); Z = U[y] + 0.3 * rng.normal(size=(n, d))              # 이미지 표현
common = 0.20 * rng.normal(size=(C, d))                                          # 모든 프롬프트가 공유하는 오차
W = U[None] + common[None] + 0.28 * rng.normal(size=(P, C, d))                   # 프롬프트 200개의 분류기 가중치
acc = lambda w: ((Z @ (w / np.linalg.norm(w, axis=1, keepdims=True)).T).argmax(1) == y).mean()
single = np.array([acc(W[p]) for p in range(P)]); sd = single.std()
print(f"프롬프트 하나: 평균 {single.mean():.3f}, 표준편차 {sd:.4f}, 폭 {100 * (single.max() - single.min()):.1f}%p")
for K in [4, 16, 32]:
    a = np.array([acc(W[rng.choice(P, K, replace=False)].mean(0)) for _ in range(200)])
    print(f"앙상블 {K:2d}개: 평균 {a.mean():.3f}, 표준편차 {a.std():.4f}  (독립이면 {sd / np.sqrt(K):.4f})")
val = rng.random(n) < 0.5; hit = lambda p, m: ((Z[m] @ W[p].T).argmax(1) == y[m]).mean()
pick = np.argmax([hit(p, val) for p in range(P)]); rand = np.mean([hit(p, ~val) for p in range(P)])
print(f"검증에서 고른 프롬프트의 시험 정확도 {hit(pick, ~val):.3f}  대  무작위 프롬프트의 시험 평균 {rand:.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제로샷 분류</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">융합 시점</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">한쪽 모달리티가 지배할 때</span></p>
</div>
</div>

---
layout: prism
heading: 융합 시점 (1/2)
---

<div style="display:grid; grid-template-columns: 1fr 1.15fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.9em; }
td, th { padding: 0.2rem 0.6rem !important; }
</style>

- 초기는 원 입력을, 중기는 특징을, 후기는 예측을 결합합니다(그림 22.7).

| 시점 | 상호작용 | 결측 강건성 |
|---|---|---|
| 초기 | 가장 깊다 | 약하다 |
| 중기 | 특징 수준 | 중간 |
| 후기 | 가법뿐 | 강하다 |

- (명제 22.6.1) 후기 융합이 $h_{m_1}(x_{m_1})+h_{m_2}(x_{m_2})$의 가법 결합이면 로짓이 가법 분해되지 않는 과제를 표현할 수 없습니다.

- 가법이므로 한쪽이 없어도 나머지 항이 유효한 예측입니다. 같은 성질의 두 얼굴입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 융합 시점 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-6-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.8: 두 숫자가 일치하는가를 묻는 과제에서 초기 융합 0.844, 중기 융합 0.899, 후기 융합 0.476입니다. 우연 수준(0.519) 아래입니다.

- 결측: 초기 융합은 텍스트가 없어도 0.928이지만 이미지가 없으면 0.538입니다. 중기 융합이 0.861과 0.819로 가장 균형 잡혀 있습니다.

- 확률 0.4의 모달리티 드롭아웃을 넣으면 중기 융합의 결측 성능이 0.985와 0.906으로 오릅니다.

- 파라미터가 초기 21,530, 중기 53,994, 후기 55,060입니다. 구조 비교는 파라미터를 맞춥니다.

</div>
</div>

---
layout: prism
heading: "실험: 가법 결합이 풀지 못하는 과제"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); K, n = 5, 4000
a = rng.integers(0, K, n); b = np.where(rng.random(n) < 0.5, a, rng.integers(0, K, n))   # 두 모달리티의 값
y = (a == b).astype(float)                                       # 과제: 두 값이 일치하는가
A, B = np.eye(K)[a], np.eye(K)[b]
def fit(X, steps=3000, lr=0.5):                                  # 로지스틱 회귀
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        p = 1 / (1 + np.exp(-X @ w)); w -= lr * X.T @ (p - y) / n
    return ((X @ w > 0) == (y > 0.5)).mean()
late = np.hstack([A, B, np.ones((n, 1))])                        # 후기 융합: h1(a) + h2(b)
joint = np.einsum('ni,nj->nij', A, B).reshape(n, -1)             # 상호작용: (a, b) 쌍마다 값 하나
print(f"일치하는 표본의 비율 = {y.mean():.3f}  (다수 클래스만 찍으면 {max(y.mean(), 1 - y.mean()):.3f})")
print(f"가법 결합 (후기 융합) 정확도 = {fit(late):.3f}")
print(f"상호작용을 허용한 결합 정확도 = {fit(joint):.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제로샷 분류</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">융합 시점</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">한쪽 모달리티가 지배할 때</span></p>
</div>
</div>

---
layout: prism
heading: 한쪽 모달리티가 지배할 때 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- (정의 22.7.1) 모달리티 $m_2$를 제거한 성능이 전체 성능과 거의 같으면 모델이 $m_2$를 쓰지 않는 것이고, 이를 모달리티 붕괴라 합니다.

- 진단 세 줄: 각 모달리티를 지우고 성능을 잽니다. 각 모달리티만으로 학습한 단일 모델의 성능을 잽니다. 융합 성능이 두 단일 성능의 최댓값을 넘는지 봅니다.

<div class="sub-item">

둘째 줄이 자주 빠집니다. 그러면 "지웠더니 떨어졌다"가 기여를 뜻하는지 결측 입력에 대한 취약함을 뜻하는지 구분되지 않습니다.

</div>

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.82em;">

| 원인 | 완화 | 완화가 전제하는 것 |
|---|---|---|
| 학습 속도의 차이 (승자 독식) | 모달리티별 학습률 | 원인이 학습 속도의 차이일 것 |
| 정보량의 불균형 | 모달리티 단위 드롭아웃 | 각 모달리티만으로도 어느 정도 예측이 될 것 |
| 지름길 학습 (49장) | 단독 예측에 보조 손실 | 단독 예측이 의미 있는 과제일 것 |

</div>

<div class="sub-item">

표는 22.7.2항의 원인 셋과 22.7.3항의 완화 셋을 나란히 놓은 것이고, 행끼리 일대일로 짝지어지는 것은 아닙니다.

</div>

---
layout: prism
heading: 한쪽 모달리티가 지배할 때 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch22-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 22.9: 텍스트의 잡음 비율로 정보량의 불균형을 조작했습니다.

- 잡음 0.05에서는 텍스트를 지우면 0.997에서 0.298로 무너지고 이미지를 지워도 0.950입니다. 잡음 0.95에서는 반대입니다(0.973과 0.126). 지배하는 쪽은 데이터셋이 정합니다.

- 융합이 최선의 단독 모델을 한 번도 넘지 못했습니다. 네 설정 모두 $-0.2$%p에서 $-1.0$%p입니다.

- (비고 22.7.1) 멀티모달의 이득은 같은 예산의 단일 모달리티 모델을 함께 보고할 때만 검증됩니다.

</div>
</div>

---
layout: prism
heading: "연습: 앙상블, 선택, 판정"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 프롬프트 하나의 정확도 표준편차가 0.0176입니다. 독립이라면 32개 앙상블의 표준편차는 얼마입니까? 실측은 0.0057입니다. 유효 앙상블 크기를 구하세요.

- (b) 프롬프트 40개 가운데 검증 분할에서 가장 좋은 것을 골라 "제로샷 0.702"라고 보고했습니다. 무엇이 빠졌습니까?

- (c&#41; 후기 융합(가법 결합)으로 표현할 수 있는 과제입니까? (i) 두 모달리티가 각자 낸 클래스 로짓의 합으로 분류 (ii) 이미지의 숫자와 텍스트의 숫자가 같은지 판정.

- (d) 융합 모델이 0.968, 이미지 단일 모델이 0.975, 텍스트 단일 모델이 0.310입니다. 판정하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 앙상블, 선택, 판정"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $0.0176/\sqrt{32}\approx0.0031$입니다. 유효 크기는 $(0.0176/0.0057)^2\approx9.5$입니다. 32개가 독립적인 9.5개만큼만 일합니다.

- (b) 프롬프트를 어떻게 정했는지, 그 과정에 레이블이 쓰였는지, 고정된 프롬프트 집합의 평균과 분산(0.653 안팎)입니다. 고르는 데 검증 집합의 레이블을 썼으므로 제로샷이 아닙니다.

- (c&#41; (i)은 정의 그대로 가법이라 표현됩니다. (ii)는 로짓이 가법 분해되지 않아 표현되지 않습니다(명제 22.6.1). 실측에서 0.476이었습니다.

- (d) 융합이 최선의 단독(0.975)을 넘지 못했습니다. 순 이득이 $-0.7$%p입니다. 두 번째 모달리티는 계산과 복잡도만 더했습니다. 절대 성능 0.968만 보면 드러나지 않습니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 제로샷 분류는 텍스트 인코더로 구성한 선형 분류기입니다. 프롬프트에 따른 폭을 보고하고, 프롬프트를 골랐다면 제로샷이라 부르지 않습니다.

- 후기 융합은 가법 결합이라 상호작용을 표현하지 못하고, 같은 이유로 결측에 강합니다. 구조 비교는 파라미터를 맞춥니다.

- 융합 성능만으로는 두 모달리티가 모두 쓰이는지 알 수 없습니다. 절제와 단일 모달리티 기준선을 함께 둡니다.

- 강의 뒤 읽기: 22.1–22.7절.

- 다음 주: 신경 붕괴, 단체 등각 밀착 프레임, 붕괴는 좋은가(23.1–23.3절), 내재 차원, 위상, 다양체 가설(23.4–23.6절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
