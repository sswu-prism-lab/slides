---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 8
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">8주차: 상태공간 모델과 그래프</p>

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
heading: 특강 일정
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">학습의 정식화와 함수 근사</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">손실 함수의 기원</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">경사 기반 최적화와 지형</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">자동미분과 초기화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">신호 전파, 정규화, 잔차</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">정칙화, 합성곱과 순환</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">어텐션과 트랜스포머</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span class="text-gray-900 dark:text-gray-100">상태공간 모델과 그래프</span></p>
  </div>
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">표현과 자기지도 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">잠재변수와 변분 추론</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">점수 기반 모델과 확산</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">고전 이론의 한계</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">암묵적 정칙화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">게으른 학습과 특징 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">자유 에너지, 확률 과정, 불확실성</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W16</span> <span style="color:#9aa0a6;">귀속과 강건성, 종합</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">연속 시간 SSM과 이산화 (14.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">HiPPO: 과거를 다항식으로 압축하기 (14.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">선형 어텐션과 SSM의 동치 (14.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">어텐션 대 SSM (14.7절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">메시지 전달의 일반형 (15.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">표현력의 상한 (15.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">과평활과 과압축 (15.4절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 6주차(12.3절): 순환망에서는 같은 행렬이 반복 곱해져 먼 과거의 기여가 묻혔습니다. 오늘의 상태공간 모델은 그 순환을 선형으로 두고, 무엇을 기억할지를 설계합니다.

- 지난주(13.1절): 어텐션은 모든 과거를 캐시에 두고 조회합니다. 상태가 길이에 비례해 자랍니다. A회차의 끝에서 이 선택의 값을 잽니다.

- 지난주(13.1절): 자기 어텐션은 순열 등변이었습니다. B회차의 메시지 전달도 같은 성질을 갖습니다. 트랜스포머는 완전 그래프 위의 메시지 전달입니다.

- 6주차(11.8절): 제약을 풀수록 데이터가 더 들었습니다. 그래프에서는 구조의 가정이 "이웃"입니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 선형 순환을 병렬로 학습할 수 있는 이유는 무엇입니까?

- 유한한 상태에 과거를 담는다면 무엇을 기준으로 압축합니까?

- "어텐션도 결국 상태공간 모델의 일종"이라는 말은 어디까지 참입니까?

- 메시지 전달 신경망이 원리적으로 구별하지 못하는 그래프가 있습니까?

- 깊은 그래프 신경망이 안 되는 이유는 하나입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">연속 시간 SSM과 이산화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">HiPPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 어텐션과 SSM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">어텐션 대 SSM</span></p>
</div>
</div>

---
layout: prism
heading: 연속 시간 SSM과 이산화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 14.1.1) [상태공간 모델(SSM)]{.hl}. 식 (14.1):

$$
x'(t)=Ax(t)+Bu(t),\qquad y(t)=Cx(t)+Du(t)
$$

- $A$가 순환망의 $W_h$, $B$가 입력의 문, $C$가 판독입니다. 다른 점은 시간이 연속이고 비선형이 없다는 것입니다. 층은 이 스칼라 입출력 시스템을 채널마다 하나씩 둡니다.

- (정리 14.1.2, 영차 유지 이산화) 입력이 구간마다 상수 $u_k$이면 $x_k=x(k\Delta)$에 대해. 식 (14.2):

$$
x_k=\bar Ax_{k-1}+\bar Bu_k,\qquad \bar A=e^{A\Delta},\quad \bar B=A^{-1}(e^{A\Delta}-I)B
$$

- 선형 ODE의 해 공식 $x(t)=e^{A(t-t_0)}x(t_0)+\int_{t_0}^te^{A(t-s)}Bu(s)\,\mathrm{d}s$에 상수 입력을 넣은 것입니다.

- 오일러는 $\bar A=I+\Delta A$입니다. 차이는 정확도가 아니라 안정성입니다. 연속 시스템이 안정이면 영차 유지는 $|\bar\lambda|<1$을 보존하고, 오일러는 $\Delta$가 커지면 깨집니다. $\Delta$는 학습되는 파라미터입니다.

---
layout: prism
heading: 연속 시간 SSM과 이산화 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch14-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 36rem;" />

- (명제 14.1.3) 같은 출력의 세 얼굴. 순환형 $x_k=\bar Ax_{k-1}+\bar Bu_k$, 합성곱형 $y_k=\sum_{j=0}^{k-1}K_ju_{k-j}$, $K_j\triangleq C\bar A^j\bar B$, 그리고 FFT로 계산하는 스펙트럼형.

- 학습은 합성곱형으로 합니다. 커널을 한 번 만들면 모든 위치가 병렬입니다. 추론은 순환형으로 합니다. 상태만 들고 다니므로 메모리가 상수입니다. 순환이 선형이라서 가능한 일입니다.

- (예제 14.1.1) $N=1$, $A=a<0$이면 $K_j=\frac{e^{a\Delta}-1}{a}e^{a\Delta j}$. 시간 상수 $\tau=-1/a$의 지수 이동 평균입니다. 3주차의 모멘텀과 같은 연산입니다.

---
layout: prism
heading: "플레이그라운드: 스칼라 SSM의 커널과 이산화"
---

<SsmKernelPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속 시간 SSM과 이산화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">HiPPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 어텐션과 SSM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">어텐션 대 SSM</span></p>
</div>
</div>

---
layout: prism
heading: "HiPPO: 과거를 다항식으로 압축하기"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch14-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 26rem;" />

- 상태 차원 $N$이 유한하므로 과거 전체를 들 수 없습니다. 과거 $u_{\leq t}$를 차수 $N$ 미만의 다항식으로 근사하고 그 계수 $c_n(t)=\int u(s)\,p_n(s;t)\,\mathrm{d}\mu_t(s)$를 상태로 삼습니다.

- 근사 오차를 재려면 과거의 각 시점을 얼마나 중요하게 볼지, 곧 측도 $\mu_t$를 정해야 합니다. 측도를 고르는 것이 기억의 성격을 고르는 것입니다. 창 길이 $\theta$의 균등 측도면 슬라이딩 윈도 기억입니다.

- (정리 14.2.1, HiPPO-LegT) 창 $[t-\theta,t]$의 균등 측도와 르장드르 기저에서 계수 벡터는 선형 ODE $c'(t)=\frac1\theta Ac(t)+\frac1\theta Bu(t)$를 따릅니다. $A$는 라이프니츠 규칙과 르장드르 다항식의 항등식에서 계산되어 나옵니다. 측도 → 기저 → 동역학의 순서입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속 시간 SSM과 이산화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">HiPPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">선형 어텐션과 SSM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">어텐션 대 SSM</span></p>
</div>
</div>

---
layout: prism
heading: 선형 어텐션과 SSM
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch14-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (정리 14.6.1) 인과적 선형 어텐션 $y_t=\frac{\sum_{j\leq t}\phi(q_t)^\top\phi(k_j)\,v_j}{\sum_{j\leq t}\phi(q_t)^\top\phi(k_j)}$는 순환과 같습니다. 식 (14.8):

$$
S_t=S_{t-1}+\phi(k_t)v_t^\top,\quad y_t=\frac{S_t^\top\phi(q_t)}{z_t^\top\phi(q_t)}
$$

- $\phi(q_t)$가 $j$와 무관해 합 밖으로 나오기 때문입니다. 선형 어텐션은 상태 크기 $d_k\times d_v$의 선형 순환망입니다.

- 갱신이 가산이라 아무것도 잊지 않습니다. 감쇠 $\gamma$를 넣으면 $S_t=\gamma S_{t-1}+\phi(k_t)v_t^\top$입니다.

- 실습(그림 14.10): 저장한 쌍의 수가 상태 크기에 다가서면 간섭으로 회상이 무너집니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속 시간 SSM과 이산화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">HiPPO</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">선형 어텐션과 SSM</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">어텐션 대 SSM</span></p>
</div>
</div>

---
layout: prism
heading: 어텐션 대 SSM (1/2)
---

<div style="display:grid; grid-template-columns: 2.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.84em;">

| 토큰당(층 하나) | 소프트맥스 어텐션 | SSM·선형 계열 |
|---|---|---|
| 상태 메모리 | KV 캐시 $O(td)$: 자란다 | $O(dN)$: 고정 |
| 시간 | 캐시 전체 조회 $O(td)$ | 상태 갱신, 길이와 무관 |

</div>

- (명제 14.7.1) 어휘 $V$의 키–값 쌍 $m$개를 회상하려면 상태($b$비트 실수 $D$개)가 $m\log_2V\lesssim Db$를 만족해야 합니다.

- (예제 14.7.1) $64\times64$ 상태, fp16, $V=2^{16}$: $Db\approx45{,}000$비트이므로 약 2,800쌍입니다.

- 소프트맥스 어텐션은 캐시가 $m$과 함께 자라 이 논증의 바깥에 있습니다. 혼합 구조는 소수의 어텐션 층에 회상을 맡깁니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch14-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 84%;" />

</div>
</div>

---
layout: prism
heading: 어텐션 대 SSM (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch14-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 14.12): 선형 연상 기억에 쌍 $m$개를 저장하고 읽습니다. 성공과 실패의 경계가 $m\propto d_k$를 따릅니다. 축을 $m/d_k$로 접으면 곡선이 하나로 겹칩니다.

- 같은 과제에서 소프트맥스 어텐션은 전 구간 정확도 1입니다.

- 퍼플렉시티가 같아도 회상은 다릅니다. 손실은 수많은 예측의 평균이고 정확한 회상이 필요한 위치는 소수입니다.

- "SSM이 이겼다"와 "참패했다"는 대부분 모순이 아니라 과제 선택의 차이입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 고정된 상태에 몇 쌍이 들어가는가"
---

<RecallPlay />

---
layout: prism
heading: "실험: 세 얼굴, 순환형, 회상 용량"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); N, L, dt = 4, 64, 0.1
A = -np.diag([0.5, 1.0, 2.0, 4.0]) + 0.3 * rng.normal(size=(N, N))
B = rng.normal(size=(N, 1)); C = rng.normal(size=(1, N))
w, V = np.linalg.eig(A); Ab = (V @ np.diag(np.exp(w * dt)) @ np.linalg.inv(V)).real     # exp(A dt)
Bb = np.linalg.solve(A, (Ab - np.eye(N)) @ B); u = rng.normal(size=L)
x = np.zeros((N, 1)); y_rec = []
for k in range(L): x = Ab @ x + Bb * u[k]; y_rec.append((C @ x).item())                # 순환형
K = np.array([(C @ np.linalg.matrix_power(Ab, j) @ Bb).item() for j in range(L)])
y_conv = np.array([sum(K[j] * u[k - j] for j in range(k + 1)) for k in range(L)])      # 합성곱형
y_fft = np.fft.irfft(np.fft.rfft(K, 2 * L) * np.fft.rfft(u, 2 * L), 2 * L)[:L]         # 스펙트럼형
print(f"세 표현의 최대 차: {np.abs(y_rec - y_conv).max():.1e}, {np.abs(y_rec - y_fft).max():.1e}")
for step in [0.1, 0.6]:
    eul = np.abs(np.linalg.eigvals(np.eye(N) + step * A)).max(); zoh = np.abs(np.exp(w * step)).max()
    print(f"  Delta = {step}: 최대 |고윳값|  오일러 {eul:.3f}   영차 유지 {zoh:.3f}")
q, k, v = [1, 2, 1], [2, 1, 3], [3, 1, 2]; S = z = 0.0                                   # 연습 14.6.1 의 설정
for t in range(3):
    S += k[t] * v[t]; z += k[t]; r = range(t + 1)
    par = sum(q[t] * k[j] * v[j] for j in r) / sum(q[t] * k[j] for j in r)
    print(f"  t = {t + 1}: 순환형 y = {S * q[t] / (z * q[t]):.4f},  병렬형 y = {par:.4f}")
def recall(dk, m, V=64, trials=20):
    ok = 0
    for _ in range(trials):
        keys = rng.normal(size=(m, dk)) / np.sqrt(dk); vals = rng.integers(V, size=m); E = np.eye(V)[vals]
        ok += (np.argmax(keys @ (keys.T @ E), axis=1) == vals).mean()      # S = sum k v^T, 읽기는 S^T k
    return ok / trials
for dk in [32, 128]:
    print(f"회상 정확도 (d_k = {dk}):", {m: round(float(recall(dk, m)), 2) for m in [4, 16, 64, 256]})
```

</PyRunner>

---
layout: prism
heading: "연습: 이산화와 상태의 용량"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $A=a=-1$, $B=C=1$인 스칼라 시스템을 $\Delta=\ln2$로 영차 유지 이산화하세요. $\bar a$, $\bar b$, 커널 $K_0,K_1,K_2$를 구하세요. 오일러로 이산화한 $\bar a$는 얼마이고, $\Delta$가 얼마를 넘으면 불안정합니까?

- (b) $\phi=\mathrm{id}$, $d_k=d_v=1$인 선형 어텐션에 $(q,k,v)=(1,2,3)$, $(2,1,1)$이 차례로 들어옵니다. $t=2$의 출력을 병렬형과 순환형으로 구하세요.

- (c&#41; 상태가 $128\times128$, 성분당 유효 11비트, 어휘 $V=2^{16}$입니다. 확실히 회상할 수 있는 쌍 수의 상한을 어림하세요.

- (d) 문맥 길이가 10배가 되면 토큰당 비용은 어텐션과 SSM에서 각각 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 이산화와 상태의 용량"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\bar a=e^{-\ln2}=\frac12$, $\bar b=\frac{\bar a-1}{a}=\frac12$, $K_j=\frac12\cdot(\frac12)^j$이므로 $\frac12,\frac14,\frac18$입니다. 오일러는 $1-\ln2\approx0.31$이고, $|1-\Delta|<1$이 깨지는 $\Delta>2$에서 불안정합니다. 영차 유지는 언제나 $0<\bar a<1$입니다.

- (b) 병렬형: 점수 $(q_2k_1,q_2k_2)=(4,2)$, $y_2=\frac{4\cdot3+2\cdot1}{6}=\frac{14}{6}$. 순환형: $S_2=6+1=7$, $z_2=3$, $y_2=\frac{7\cdot2}{3\cdot2}=\frac{14}{6}$.

- (c&#41; $Db=16384\times11\approx1.8\times10^5$비트, 쌍 하나에 16비트이므로 약 1만 1천 쌍입니다.

- (d) 어텐션은 $O(td)$라 10배, SSM은 그대로입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 선형 순환은 합성곱과 같은 출력을 냅니다. 학습은 병렬로, 추론은 상수 메모리로 합니다.

- 무엇을 기억할지는 측도가 정합니다. 측도와 기저를 정하면 상태의 동역학은 계산되어 나옵니다.

- 선형 어텐션은 행렬 상태의 선형 순환입니다. 소프트맥스 어텐션은 그 틀 밖에 있습니다.

- 고정된 상태의 회상 용량은 상태 크기에 선형으로 묶입니다. 캐시가 자라는 쪽만 그 한계가 없습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">8주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">그래프: 메시지 전달, 표현력의 상한, 두 가지 병</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">메시지 전달의 일반형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현력의 상한</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">과평활과 과압축</span></p>
</div>
</div>

---
layout: prism
heading: 메시지 전달의 일반형 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch15-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 33rem;" />

- (정의 15.1.1) [메시지 전달 층]{.hl}은 메시지 함수 $\psi$, 순열 불변 집계 $\bigoplus$, 갱신 함수 $\phi$입니다. 식 (15.1):

$$
m_v^{(l)}=\bigoplus_{u\in\mathcal{N}(v)}\psi\big(h_v^{(l-1)},h_u^{(l-1)},e_{uv}\big),\qquad h_v^{(l)}=\phi\big(h_v^{(l-1)},m_v^{(l)}\big)
$$

- 집계의 순열 불변성은 문제의 정의에서 나옵니다. 이웃은 집합이고 집합에는 순서가 없습니다.

- 격자 그래프에서 이웃별로 다른 가중치를 주면 합성곱, 완전 그래프에서 가중치를 내용으로 계산하면 트랜스포머입니다. 다른 것은 그래프가 어디서 오는가입니다.

---
layout: prism
heading: 메시지 전달의 일반형 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.1rem 0.8rem; }
</style>

- (명제 15.1.1, 순열 등변성) 노드 번호를 $P$로 재배열하면($A\mapsto PAP^\top$, $H\mapsto PH$) 출력도 같은 순열을 따릅니다. 재배열은 이름만 바꾸고 이웃 관계는 보존하기 때문입니다.

- 그래프 수준의 예측에는 불변이 필요합니다. 등변인 노드 표현을 순열 불변 판독으로 모읍니다: $h_G=\mathrm{READOUT}(\{h_v^{(L)}\})$, 합·평균·최댓값.

- 집계의 선택이 표현력을 정합니다:

<div style="margin: 0.3rem auto 0 auto; width: 56%; font-size: 0.86em;">

| 집계 | 남기는 것 | 지우는 것 |
|---|---|---|
| 합 | 이웃의 개수와 내용 | |
| 평균 | 비율 | 개수 |
| 최댓값 | 가장 큰 값 | 분포 |

</div>

- 문헌 비교에서 조용히 어긋나는 것: 자기 루프($A$ 대 $A+I$)와 집계의 정규화.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">메시지 전달의 일반형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">표현력의 상한</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">과평활과 과압축</span></p>
</div>
</div>

---
layout: prism
heading: 표현력의 상한 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch15-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 30rem;" />

- (정의 15.3.1) [1-WL 색 정련]{.hl}: 모든 노드에 같은 색을 주고, "내 색과 이웃 색들의 다중집합"을 단사 함수로 새 색에 대응시키기를 반복합니다. 메시지 전달과 구조가 같습니다. 색 대신 벡터를 쓸 뿐입니다.

- (정리 15.3.1) 1-WL이 $L$번의 정련으로 같은 색을 주는 두 노드는 어떤 $L$층 메시지 전달 신경망에서도 같은 표현을 받습니다. 층 수에 대한 귀납입니다. 단사 함수보다 더 세밀하게 구별하는 함수는 없습니다.

- (예제 15.3.1) 육각 고리 $C_6$과 삼각형 둘 $2C_3$. 모든 노드의 차수가 2이고 이웃도 차수 2입니다. 국소 구조가 같아서 어떤 국소 절차도 연결성의 차이를 보지 못합니다.

---
layout: prism
heading: 표현력의 상한 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch15-fig-3-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 15.3.2) 합 집계는 적절한 특징 사상과 결합하면 다중집합에 단사입니다. 평균은 $\{a\}$와 $\{a,a\}$를, 최댓값은 $\{a,b\}$와 $\{a,b,b\}$를 구별하지 못합니다. GIN의 설계가 이 명제입니다.

- 실습(그림 15.5): $C_6$과 $2C_3$의 그래프 임베딩 차이가 GCN도 GIN도 기계 정밀도의 0입니다(무작위 가중치 100회).

- 우회: 무작위 노드 특징을 주면 갈라지지만 재실행 분산이 생깁니다. 삼각형 수를 특징으로 넣으면 분산 없이 구별됩니다.

- 상한은 최악의 경우에 대한 진술입니다. 실제 데이터에서 그런 쌍이 자주 나오는지는 다른 질문입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">메시지 전달의 일반형</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현력의 상한</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">과평활과 과압축</span></p>
</div>
</div>

---
layout: prism
heading: 과평활과 과압축 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 비선형과 가중치를 걷어내면 GCN 층은 $H\mapsto\hat AH$, $\hat A=\tilde D^{-1/2}\tilde A\tilde D^{-1/2}$($\tilde A=A+I$)의 반복입니다.

- (정리 15.4.1, 과평활) 연결된 그래프에서 $\hat A$의 고윳값은 $1=\lambda_1>\lambda_2\geq\cdots\geq\lambda_n>-1$이고

$$
\hat A^LH=u_1(u_1^\top H)+O(\bar\lambda^L),\qquad \bar\lambda\triangleq\max(|\lambda_2|,|\lambda_n|)<1
$$

- 모든 노드의 표현이 차수의 제곱근에 비례하는 한 방향으로 수렴하고, 노드 사이의 차이는 $\bar\lambda^L$로 사라집니다. 6주차의 반복 곱과 같은 선형대수입니다.

- (예제 15.4.1) 완전 그래프 $K_4$는 $\bar\lambda=0$이라 한 층에 평활됩니다. 경로 $P_4$는 $\bar\lambda\approx0.73$이고 $0.73^L<10^{-2}$은 $L\gtrsim15$입니다.

- [과압축]{.hl}은 다른 병입니다. $L$홉 이웃의 수는 $L$에 지수적으로 자라는데 그 정보가 고정 폭의 벡터, 그리고 병목 간선을 지나야 합니다.

---
layout: prism
heading: 과평활과 과압축 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch15-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(그림 15.6): 조밀한 그래프는 이론선의 기울기로 즉시 붕괴합니다. 노드 64개의 고리($\bar\lambda=0.997$)는 30층에서도 거의 멀쩡합니다. 붕괴는 깊이가 아니라 $\bar\lambda^L$의 함수입니다.

- 잔차 연결을 켜면 과평활이 멈춥니다.

- 아령 그래프의 단대단 민감도는 병목 간선 수에 비례합니다. 잔차를 켜면 민감도는 오히려 더 작습니다. 잔차는 과압축의 약이 아닙니다.

- 두 병은 반대로 당깁니다. 장거리 의존은 깊이를 요구하고 깊이는 과평활을 부릅니다. "깊은 GNN이 안 되는 이유"를 하나로 말하지 않습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 평균을 반복하면"
---

<SmoothPlay />

---
layout: prism
heading: "실험: 구별하지 못하는 쌍, 평활의 속도"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def ring(n, off=0, size=None):
    A = np.zeros((size or n, size or n))
    for i in range(n): A[off + i, off + (i + 1) % n] = A[off + (i + 1) % n, off + i] = 1
    return A
C6 = ring(6); twoC3 = ring(3, 0, 6) + ring(3, 3, 6)
def norm_adj(A): At = A + np.eye(len(A)); dg = At.sum(1); return At / np.sqrt(np.outer(dg, dg))
def gnn(A, X, Ws, agg):                                  # agg = "gcn" (정규화 평균) 또는 "sum" (GIN 꼴)
    H = X
    for W in Ws: H = np.maximum(((norm_adj(A) if agg == "gcn" else A + np.eye(len(A))) @ H) @ W, 0)
    return H.sum(0)                                      # 합 판독
Ws = [rng.normal(size=(8, 8)) for _ in range(4)]; X0 = np.ones((6, 8))
for agg in ["gcn", "sum"]:
    print(f"{agg}: |h(C6) - h(2C3)| = {np.abs(gnn(C6, X0, Ws, agg) - gnn(twoC3, X0, Ws, agg)).max():.1e}")
tri = lambda A: np.diag(np.linalg.matrix_power(A, 3))[:, None] / 2 * np.ones((1, 8))   # 노드별 삼각형 수
dif = np.abs(gnn(C6, X0 + tri(C6), Ws, "sum") - gnn(twoC3, X0 + tri(twoC3), Ws, "sum")).max()
print(f"삼각형 수를 특징에 더하면: 차 = {dif:.2f}")
path = lambda n: np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
graphs = {"K4": np.ones((4, 4)) - np.eye(4), "P4": path(4), "C64 (고리)": ring(64)}
print("그래프        lambda_bar    차이가 1/100 이 되는 층 수")
for name, A in graphs.items():
    ev = np.sort(np.linalg.eigvalsh(norm_adj(A))); lb = max(abs(ev[0]), abs(ev[-2]))
    need = "1" if lb < 1e-9 else f"{np.log(100) / -np.log(lb):.0f}"
    print(f"{name:<12s}   {lb:8.4f}      {need}")
```

</PyRunner>

---
layout: prism
heading: "연습: 메시지, 색, 평활"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 삼각형에서 $h_1=(1,0)$, $h_2=(0,1)$, $h_3=(1,1)$입니다. 합 집계와 평균 집계로 노드 1이 받는 메시지를 구하세요. 노드 1에 $h=(1,1)$인 이웃이 하나 더 붙으면 두 집계의 메시지는 각각 어떻게 됩니까?

- (b) $C_6$과 $2C_3$에서 1-WL의 첫 정련 뒤 각 노드의 서명을 적으세요. 두 그래프를 구별하려면 어떤 정보를 더 주어야 합니까?

- (c&#41; 다중집합 $\{1,3\}$과 $\{2,2\}$를 평균 집계가 구별합니까? 최댓값 집계는 $\{1,3\}$과 $\{3,3\}$을 구별합니까?

- (d) $\bar\lambda=0.9$인 그래프에서 노드 사이의 차이가 $10^{-2}$로 줄어드는 층 수를 어림하세요. $\ln100\approx4.6$, $\ln0.9\approx-0.105$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 메시지, 색, 평활"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 합 $(1,2)$, 평균 $(0.5,1)$입니다. 이웃이 붙으면 합은 $(2,3)$, 평균은 $(\frac23,1)$입니다. 합은 개수를 남기고 평균은 비율만 남깁니다.

- (b) 두 그래프의 모든 노드가 "내 색 $x$, 이웃 $\{x,x\}$"로 같습니다. 정련을 더 해도 갈리지 않습니다. 삼각형 수 같은 구조 특징이나 노드 식별자가 필요합니다.

- (c&#41; 평균은 둘 다 2라 구별하지 못합니다. 최댓값도 둘 다 3입니다. 합은 4 대 4로 첫 쌍을 구별하지 못하지만, 적절한 특징 사상(예: 원-핫) 뒤의 합은 구별합니다.

- (d) $4.6/0.105\approx44$층입니다. 조밀한 그래프일수록 간극이 커서 더 빨리 뭉개집니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 메시지 전달은 순열 불변 집계와 갱신입니다. 합성곱과 트랜스포머는 특수한 그래프 위의 메시지 전달입니다.

- 메시지 전달의 구별 능력은 1-WL을 넘지 못합니다. 합 집계가 그 상한에 닿습니다.

- 과평활은 반복 평균의 스펙트럼에서, 과압축은 병목에서 옵니다. 처방이 다르고 서로 반대로 당깁니다.

- 강의 뒤 읽기: 14.1, 14.2, 14.6, 14.7절, 15.1, 15.3, 15.4절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

14.3–14.5절(구조화 SSM과 선택적 SSM), 15.2절, 15.5절 이후는 읽기로 넘깁니다. 16–18장은 모듈 D에서 다룹니다.

</div>

- 다음 주: 표현과 자기지도 학습. 프로브와 유사도 측정의 함정, 임베딩의 기하, 대조 학습을 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
