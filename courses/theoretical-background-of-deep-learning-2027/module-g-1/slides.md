---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module G1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 G · 1주차: 대규모 학습의 공학</p>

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
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G1</span> <span class="text-gray-900 dark:text-gray-100">대규모 학습의 공학</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G2</span> <span style="color:#9aa0a6;">효율</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G3</span> <span style="color:#9aa0a6;">적응과 정렬 (1): 선호 학습과 RLHF</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">부동소수점과 혼합 정밀도 (53.1–53.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">연산 강도와 루프라인 (53.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 가지 병렬 (53.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">메모리 예산: ZeRO와 재계산 (53.5, 53.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">통신 겹치기와 재현성 (53.6, 53.8절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">학습 실패와 복구 (53.9절)</p>
  </div>
</div>

---
layout: prism
heading: 모듈 G에서 다루는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 주 | 범위 | 원하는 것 | 대리 지표 | 책이 잰 격차 |
|---|---|---|---|---|
| G1 | 53장 대규모 학습 | 재현 | 시드 고정 | 축약 순서만으로 파라미터가 갈림 |
| G2 | 54장 효율 | 실행 시간 | FLOPs | 이상 10배 대 실측 1.84배 |
| G3 | 55.1–55.6절 정렬 | 참 보상 | 사람 주석 | 주석 잡음에 따라 +0.693 대 +0.033 |
| G4 | 55.7–55.11절 정렬 | 참 보상 | 학습된 보상 모델 | 대리가 오르는 동안 참값은 정점을 지나 하락 |
| G5 | 56장 평가 | 실력 | 리더보드 순위 | 같은 실력 100개의 1위가 +0.0254 |
| G6 | 57장 배포, 9부 마무리 | 안전 | 레드팀 미발견 | 37% 확률로 안 나오는 실패 |

</div>

- 9부의 규율: 내가 최적화하고 있는 것과 내가 원하는 것이 다르다는 사실을 잊지 않습니다. 새 지표를 볼 때마다 "이것은 무엇의 대리인가"를 묻습니다.

- 표는 9부 마무리의 대리 지표 지도에서 주마다 한 줄씩 가져왔습니다. 53장과 54장은 목표가 분명한데 자원이 목표를 다시 쓰는 자리입니다.

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 본 과정 13–14회(13장): 어텐션의 점수 행렬은 문맥 길이의 제곱으로 자랐습니다. 타일링은 근사가 아니라 재배열이라고 했습니다(13.7.3항).

- 3부에서 네 번: 이론 복잡도는 속도의 대리 지표일 뿐이라고 관찰로만 적었습니다. 오늘 그 근거를 봅니다.

- 5.6절: 체크포인팅은 메모리와 계산을 바꿉니다. 12.5절: 기울기 클리핑은 갱신의 크기를 묶습니다.

- 3.7절: 최적 학습률은 배치 크기에 의존합니다.

<div class="sub-item">

이 장은 학습을 더 똑똑하게 만드는 방법이 아니라 학습을 끝나게 만드는 방법입니다. 비트, 바이트, 시간, 실패를 셉니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 같은 16비트인데 왜 fp16이 아니라 bf16이 학습의 표준이 되었습니까?

- FLOPs를 절반으로 줄였는데 왜 빨라지지 않습니까?

- 장치 64개를 데이터, 텐서, 파이프라인 병렬로 어떻게 나눕니까?

- 시드를 고정하면 재현됩니까?

- 체크포인트는 얼마나 자주 저장해야 합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">부동소수점과 혼합 정밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연산 강도와 루프라인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 병렬</span></p>
</div>
</div>

---
layout: prism
heading: "부동소수점: 범위와 정밀도"
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

- 원칙(53.1.1항): 지수 비트는 표현할 수 있는 값의 범위를, 가수 비트는 이웃한 두 값 사이의 간격을 정합니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.85em;">

| 형식 | 가수 | 지수 | $\varepsilon$ | 최소 정규수 | 최댓값 |
|---|---|---|---|---|---|
| fp32 | 23 | 8 | $1.2\times10^{-7}$ | $1.2\times10^{-38}$ | $3.4\times10^{38}$ |
| bf16 | 7 | 8 | $7.8\times10^{-3}$ | $1.2\times10^{-38}$ | $3.4\times10^{38}$ |
| fp16 | 10 | 5 | $9.8\times10^{-4}$ | $6.1\times10^{-5}$ | $6.6\times10^{4}$ |

</div>

- (표 53.1) bf16은 fp32와 범위가 같고 정밀도만 낮습니다. fp16은 정밀도가 조금 낫고 범위가 12자릿수로 좁습니다.

- 학습이 요구하는 것은 정밀도가 아니라 범위입니다. 기울기 크기는 여러 자릿수에 걸쳐 분포합니다. 가수 7비트의 반올림 오차는 미니배치 잡음보다 대개 작습니다.

- 예외는 누적입니다. 작은 값을 큰 값에 반복해 더하는 자리(마스터 가중치, 모멘트)는 fp32로 남깁니다.

---
layout: prism
heading: 누적 오차와 비결합성
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 합산의 오차 상한: 순차 $O(N\varepsilon)$, 쌍대 $O(\log N\cdot\varepsilon)$, 카한 $O(\varepsilon)$입니다. fp32, $N=10^6$에서 실측 $1.2\times10^{-4}$, $1.6\times10^{-8}$, $1.6\times10^{-8}$입니다.

- fp16에서 1을 2만 번 더하면 2048에서 멈춥니다(예제 53.1.1). 간격이 2가 되는 자리입니다. 누적기는 항보다 높은 정밀도로 둡니다.

- 덧셈은 결합법칙을 만족하지 않습니다. fp32에서 $(1-1)+10^{-8}=10^{-8}$, $1+(-1+10^{-8})=0$입니다.

- fp16의 $e^x$는 $x=11.09$에서 넘칩니다. 소프트맥스는 최댓값을 빼고 계산합니다.

</div>
</div>

---
layout: prism
heading: "실험: 멈추는 누적합과 순서에 따른 합"
---

<PyRunner>

```python
import numpy as np
s = np.float16(0)
for _ in range(20000): s = np.float16(s + np.float16(1))
print("fp16에서 1을 20000번 더한 값:", int(s), "  (2048에서 간격이 2가 됩니다)")
rng = np.random.default_rng(0); x = (rng.random(300000) * 2e-3).astype(np.float32)    # 참값 합은 약 300
exact = x.astype(np.float64).sum()
seq = np.float32(0)
for v in x: seq = np.float32(seq + v)                                       # 순차 합산
c = np.float32(0); kah = np.float32(0)
for v in x:                                                                            # 카한의 보정 합산
    y = np.float32(v - c); t = np.float32(kah + y); c = np.float32((t - kah) - y); kah = t
for name, val in [("순차", seq), ("쌍대 (numpy sum)", x.sum()), ("카한", kah)]:
    print(f"fp32 {name:<16s} 상대오차 {abs(val - exact) / exact:.1e}")
a, b, c3 = np.float32(1), np.float32(-1), np.float32(1e-8)
print("(a + b) + c =", (a + b) + c3, "   a + (b + c) =", a + (b + c3))
vals = {float(np.float32(x[rng.permutation(10 ** 5)].cumsum(dtype=np.float32)[-1])) for _ in range(30)}
print("같은 수 10만 개를 순서만 바꿔 30번 더했을 때 서로 다른 값의 수:", len(vals))
```

</PyRunner>

---
layout: prism
heading: 혼합 정밀도와 손실 스케일링
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 연산을 세 무리로 나눕니다(53.2.1항). 행렬곱과 합성곱은 낮은 정밀도로, 축약(소프트맥스, 정규화 통계, 손실, 기울기 누적)은 높은 정밀도로, 마스터 가중치는 반드시 fp32로 둡니다.

- 손실 스케일링. 식 (53.1):

$$
\frac{\partial(S\cdot L)}{\partial\theta}=S\cdot\frac{\partial L}{\partial\theta}
$$

- 손실에 $S$를 곱하면 중간 기울기가 모두 $S$배가 되고, 갱신 직전에 $1/S$를 곱합니다. 바뀌는 것은 중간값이 놓이는 지수 구간뿐입니다.

- (명제 53.2.1) 손실 스케일링은 학습률을 $S$배 하는 것과 다릅니다. $|g|$가 최소 서브노멀보다 작으면 $\mathrm{fl}(g)=0$이고, 0에 큰 수를 곱해도 0입니다. 스케일링은 반올림이 일어나는 자리를 바꿉니다.

- 동적 스케일링: 넘치면 $S$를 절반으로 줄이고 그 걸음을 버리며, 한동안 넘치지 않으면 두 배로 올립니다.

---
layout: prism
heading: 스케일링 없이 멈추는 학습
---

<div style="display:grid; grid-template-columns: 1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (예제 53.2.1) 기울기 크기가 $[10^{-9},10^{-2}]$이면 fp16의 안전한 창은 $60<S<6.6\times10^6$입니다. 분포가 12자릿수를 넘으면 bf16으로 옮깁니다.

- 실습: 기울기 중앙값이 $3.1\times10^{-8}$이면 원소의 64.5%가 fp16의 바닥 아래로 사라집니다.

- 정확도: fp32 0.976, bf16 0.973, 스케일링한 fp16 0.970, 스케일링 없는 fp16 0.092.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부동소수점과 혼합 정밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">연산 강도와 루프라인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 병렬</span></p>
</div>
</div>

---
layout: prism
heading: 연산 강도와 루프라인 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 연산 강도는 옮기는 바이트당 수행하는 부동소수점 연산 수입니다. 식 (53.2):

$$
I=\frac{\text{FLOPs}}{\text{메모리에서 오간 바이트}}
$$

- 하드웨어의 두 상한은 최대 연산 성능 $\pi$(FLOP/s)와 메모리 대역폭 $\beta$(B/s)입니다. 식 (53.3):

$$
P(I)=\min(\pi,\ \beta I),\qquad I^*=\pi/\beta
$$

- 임계 강도 $I^*$의 왼쪽에서는 데이터를 나르는 속도가, 오른쪽에서는 계산하는 속도가 상한을 정합니다.

- 왼쪽에 있는 연산은 계산을 줄여도 빨라지지 않습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 86%;" />

</div>
</div>

---
layout: prism
heading: 연산 강도와 루프라인 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 74%; font-size: 0.85em;">

| 연산 | 강도 (FLOP/B) | 실측 (GFLOP/s) | 지붕 대비 |
|---|---|---|---|
| 행렬곱 $n=512$ | 85.3 | 270.6 | 95.5% |
| 행렬곱 $n=128$ | 21.3 | 177.4 | 62.6% |
| 층 정규화 | 1.00 | 24.6 | 47.3% |
| 소프트맥스 | 0.62 | 9.1 | 27.8% |
| 원소별 덧셈 | 0.083 | 2.0 | 45.6% |

</div>

- (표 53.2, 임계 강도 5.4 FLOP/B인 CPU) 행렬곱 $n\times n$의 강도는 $n/6$으로 크기에 비례합니다. 원소별 덧셈은 $1/12$, 정규화는 약 1로 상수입니다. 행렬곱만 임계 강도의 오른쪽에 있습니다.

- (명제 53.3.1) 원소별 연산 $k$개를 융합하면 FLOPs는 그대로이고 바이트가 $1/k$이 되어 강도가 $k$배입니다. 실측: 넷을 융합하면 23.7 ms에서 3.4 ms로 7.0배입니다.

- 타일링 어텐션이 빠른 이유도 같습니다. 점수 행렬을 메모리에 쓰지 않아 강도가 $d_h/2$에서 $n_\mathrm{ctx}/4$로 올라갑니다.

---
layout: prism
heading: "플레이그라운드: 루프라인 위의 연산"
---

<RooflinePlay />

---
layout: prism
heading: 복잡도는 속도의 대리 지표입니다
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실행 시간은 $T=\max(\text{FLOPs}/\pi,\ \text{바이트}/\beta)$입니다. 강도가 $I^*$보다 작으면 FLOPs가 답에 들어가지 않습니다.

- 타일링 구현은 $n_\mathrm{ctx}\leq1024$에서 오히려 느리고(110 대 53 GFLOP/s) 4096에서 뒤집힙니다(31.8 대 43.0). 작은 점수 행렬은 캐시 안에서만 오갑니다.

- 루프라인은 예측이 아니라 진단의 도구입니다. 캐시 계층과 커널 오버헤드를 지웁니다.

- 복잡도는 종이에서 증명되고 속도는 자기 하드웨어에서 측정됩니다. 둘을 나눠 적습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">부동소수점과 혼합 정밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연산 강도와 루프라인</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">세 가지 병렬</span></p>
</div>
</div>

---
layout: prism
heading: 세 가지 병렬 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 무엇을 자르는가로 나눕니다(53.4.1항).

- 데이터 병렬은 배치를 자릅니다. 기울기를 all-reduce로 평균하고, 통신량은 파라미터 수에 비례합니다.

- 텐서 병렬은 층 안의 행렬을 자릅니다. 층마다 all-reduce가 필요하고, 통신량은 활성의 크기(배치 × 문맥 × 폭)에 비례합니다.

- 파이프라인 병렬은 층을 자릅니다. 단계 경계에서만 활성을 주고받아 통신이 가장 적지만 버블이 생깁니다.

- 세 통신량이 서로 다른 양에 비례하므로 최적 조합이 있고, 그 위치는 모델과 배치와 하드웨어에 따라 움직입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 세 가지 병렬 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (명제 53.4.1) 단계 $P$개에 마이크로배치 $M$개를 흘리면 버블 비율은 식 (53.5):

$$
\frac{P-1}{M+P-1}
$$

- $P=8$에서 $M=8$이면 46.7%, $M=64$이면 9.9%입니다. $M$을 키우면 마이크로배치가 작아져 행렬곱이 지붕에서 멀어집니다. 버블과 연산 강도가 반대로 당깁니다.

- GPipe와 1F1B는 버블이 같고 활성 메모리가 다릅니다. $M=16$에서 보유량이 GPipe $[16,16,16]$, 1F1B $[4,8,16]$입니다($P=4,8,16$).

- (예제 53.4.1) 64장치, 층 48, 폭 4096: $(d,t,P)=(8,1,8)$은 0.319초, $(2,8,4)$는 0.126초입니다. 텐서 병렬을 노드 내부의 빠른 링크에 둔 조합이 이깁니다. 텐서 병렬 차수는 노드 안의 장치 수를 넘지 않습니다.

- 유효 배치는 $B_\mathrm{eff}=B_\mathrm{micro}\times M\times d$입니다. 구성을 바꾸면 학습률을 다시 맞춘 뒤 비교합니다.

---
layout: prism
heading: "연습: 비트와 바이트 세기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) bf16의 가수는 7비트입니다. 1을 반복해 더하면 누적합이 어느 값에서 멈춥니까?

- (b) $\pi=300$ TFLOP/s, $\beta=2$ TB/s인 가속기에서 층 정규화($I=1$)와 $4096\times4096$ 행렬곱($I=n/6$)은 각각 어느 쪽 병목입니까? 층 정규화는 $\pi$의 몇 %를 낼 수 있습니까?

- (c&#41; 파이프라인 단계가 4개, 마이크로배치가 12개입니다. 버블 비율은 얼마입니까?

- (d) 마이크로배치 8, 누적 4회, 데이터 병렬 차수 8로 학습하다가 차수를 2로 줄였습니다. 유효 배치는 어떻게 바뀝니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 비트와 바이트 세기"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $[2^k,2^{k+1})$의 간격은 $2^{k-7}$입니다. $2^8=256$에서 간격이 2가 되어 1을 더하면 두 값의 중간이고, 짝수 쪽으로 반올림되어 256에 머뭅니다. fp16(2048)보다 일찍 멈춥니다(연습 53.1.1).

- (b) $I^*=150$ FLOP/B입니다. 층 정규화는 대역폭 병목이고 최대 $\beta I=2$ TFLOP/s로 $\pi$의 0.67%입니다. 행렬곱은 $I=683$으로 계산 병목입니다(예제 53.3.1).

- (c&#41; $3/(12+3)=20\%$입니다.

- (d) $8\times4\times8=256$에서 $8\times4\times2=64$로 4분의 1이 됩니다. 학습률을 그대로 두면 병렬 구성이 아니라 학습률을 비교하게 됩니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 지수 비트는 범위를, 가수 비트는 정밀도를 정합니다. 학습에는 범위가 필요하고, 누적에는 정밀도가 필요합니다.

- 손실 스케일링은 학습률이 아니라 반올림이 일어나는 자리를 바꿉니다.

- 연산이 낼 수 있는 성능은 $\min(\pi,\beta I)$입니다. 강도가 낮은 연산은 FLOPs를 줄여도 빨라지지 않습니다.

- 세 병렬은 자르는 대상이 다르고 통신량이 비례하는 양이 다릅니다. 링크의 계층 구조가 실용적인 조합을 정합니다.

<div class="sub-item">

원하는 것: 실행 시간 / 대리 지표: FLOPs / 잰 격차: 강도가 임계값 아래면 FLOPs가 시간에 들어가지 않음(53.3.6항)

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 G · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">메모리 예산, 통신, 재현성, 실패와 복구</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">메모리 예산: ZeRO와 재계산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통신 겹치기와 재현성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">학습 실패와 복구</span></p>
</div>
</div>

---
layout: prism
heading: 메모리 회계와 ZeRO (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 56%; font-size: 0.85em;">

| 성분 | 정밀도 | 바이트/파라미터 |
|---|---|---|
| 가중치 | bf16 | 2 |
| 기울기 | bf16 | 2 |
| 마스터 가중치 | fp32 | 4 |
| Adam 1차 모멘트 | fp32 | 4 |
| Adam 2차 모멘트 | fp32 | 4 |

</div>

- (표 53.3) 파라미터당 16바이트이고, 최적화기 관련이 $12\Psi$로 4분의 3입니다. 활성은 이 표에 없는 별개의 항입니다.

- ZeRO는 이 항목을 장치 $N$개로 하나씩 나눕니다. 장치당 계수는 차례로 $16$, $4+12/N$(최적화기 상태), $2+14/N$(기울기까지), $16/N$(파라미터까지)입니다.

- 1, 2단계는 통신이 늘지 않습니다. 3단계는 층마다 파라미터를 모았다가 버려야 해서 통신이 1.5배가 됩니다.

---
layout: prism
heading: 메모리 회계와 ZeRO (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (예제 53.5.1) $\Psi=7.5\times10^9$, $N=64$: 장치당 123.8, 41.2, 27.5, 13.7 GiB입니다. 활성 12 GiB는 어느 단계에서도 남습니다.

- 1단계 하나로 절반 이하가 됩니다. $N$을 늘려도 1, 2단계는 상수 4와 2가 남아 거의 개선되지 않습니다.

- 통신 대 계산의 비는 $\frac{N}{n_\mathrm{tok}}\cdot\frac{b}{\beta}$에 비례합니다. 모델 크기 $\Psi$는 약분됩니다. 걸음당 토큰이 $1.5\times10^6$ 근처일 때 ZeRO-3의 효율이 90%를 넘습니다.

- 작은 모델에는 ZeRO-1이나 2를 씁니다. 층마다 부르는 집합 통신의 고정 지연이 그대로 드러납니다.

</div>
</div>

---
layout: prism
heading: 활성 재계산과 메모리 예산
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- Pre-LN 층 하나가 역전파를 위해 저장하는 토큰당 원소 수는 식 (53.10): $16d_\mathrm{model}+h\,n_\mathrm{ctx}$입니다. $n^*_\mathrm{ctx}=16d/h$보다 긴 문맥에서는 점수 행렬이 지배합니다.

- (예제 53.7.1) 층 24, 폭 1024, 문맥 8192, 80 GiB: 재계산을 켜면 최대 배치가 7에서 64로 늘고, 걸음당 계산은 1.76배입니다.

- 계산기와 실측의 비는 1이 아닙니다. 작은 문맥에서 3.8, 긴 문맥에서 1.7 근처입니다. 여유를 10–20% 두고 그 여유율을 한 번 재서 적어 둡니다.

- 재계산한 값은 처음 값과 같아야 합니다. 구간에 들어갈 때 난수 상태를 저장합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">메모리 예산: ZeRO와 재계산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">통신 겹치기와 재현성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">학습 실패와 복구</span></p>
</div>
</div>

---
layout: prism
heading: 통신과 계산 겹치기
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 마지막 층의 기울기부터 보내면 나머지 역전파와 겹칩니다. 완전 은닉의 조건은 식 (53.7): $2\Psi b/\beta\leq T_\mathrm{bwd}$.

- (예제 53.6.1) 버킷 수 $K=1$이면 612 ms, 8192에서 420.0 ms, $2.6\times10^5$이면 4124 ms입니다. 왼쪽은 꼬리, 오른쪽은 지연입니다.

- 지연은 숨기지만 대역폭 부족은 숨기지 못합니다.

- 오차 보정(식 53.9)은 압축이 버린 성분을 다음 걸음에 더합니다. top-0.01이 0.943에서 0.973으로 돌아옵니다(압축 없음 0.978).

</div>
</div>

---
layout: prism
heading: 재현성 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 시드를 고정해도 결과가 달라지는 원천은 넷입니다: 병렬 축약의 순서, 원자적 누적의 도착 순서, 라이브러리의 알고리즘 자동 선택, 분산 통신의 도착 순서.

- 넷 모두 난수와 무관합니다. 뿌리는 덧셈의 비결합성 하나입니다.

- 결정론적 모드가 약속하는 것은 같은 하드웨어, 같은 라이브러리 버전, 같은 스레드와 블록 구성, 같은 병렬 구성일 때의 재현입니다. 하나라도 다르면 비트 단위 재현은 보장되지 않습니다.

- 비트 단위 재현은 모든 중간값이 같다는 것이고(디버깅, 회귀 검사), 통계적 재현은 결론이 같다는 것입니다(과학적 주장).

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 82%;" />

</div>
</div>

---
layout: prism
heading: 재현성 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 데이터 순서와 초기화를 고정하고 부분 기울기를 더하는 순서만 바꿨습니다. 파라미터의 비트 일치율이 41.5%로 내려갔고, 시험 정확도의 산포는 0.0000입니다.

- 시드를 바꾼 실행의 산포는 0.0227입니다.

- 틀린 문장: "시드를 고정했으므로 재현 가능하다." 맞는 문장: "난수에서 오는 변동은 제거되었다. 나머지 변동의 크기는 따로 측정해 보고한다."

- 결과가 다를 때의 순서: 같은 설정을 여러 번 돌려 산포를 재고, 차이를 산포와 비교하고, 산포 밖이면 다른 것을 목록으로 만들어 하나씩 되돌립니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">메모리 예산: ZeRO와 재계산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통신 겹치기와 재현성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">학습 실패와 복구</span></p>
</div>
</div>

---
layout: prism
heading: 학습 실패의 진단
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

- 대규모 학습의 실패는 넷입니다(53.9.1항): 손실 급등, 발산, 하드웨어 장애, 데이터 파이프라인 정지. 앞의 둘은 학습의 문제이고 뒤의 둘은 시스템의 문제입니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.83em;">

| 급등의 가설 | 진단 신호 | 확인 방법 |
|---|---|---|
| 이상치 배치 | 그 걸음의 손실만 튑니다 | 배치를 저장해 다시 흘려 봅니다 |
| 로짓 폭증 | $\max\lvert z\rvert$가 먼저 자랍니다 | 층별 활성 최댓값 추적 |
| 정밀도 | 넘침 카운터 증가 | bf16으로 바꿔 재현되는지 |
| 상태 오염 | 갱신/가중치 비 이상 | 최적화기 상태 노름 추적 |
| 학습률 | 경계 근처에서 재현 | 학습률만 낮춰 재현 |

</div>

- (표 53.5) 급등이 난 뒤에 원인을 알려면 그 전부터 기록하고 있어야 합니다. 걸음마다 손실, 기울기 노름, 로짓 최댓값, 갱신 노름 대 가중치 노름의 비, 넘침 카운터를 남깁니다.

---
layout: prism
heading: 급등의 재현과 완화
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch53-fig-9-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 이상 배치 하나에 손실이 0.011에서 611.8로, 기울기 노름이 1857배로 뜁니다. 신호는 급등과 같은 걸음에 뜨고 예고가 없습니다. 대응은 예측이 아니라 판정 후 되돌리기입니다.

- (표 53.6) 클리핑은 최대 손실을 0.181로 묶지만 정상 걸음에도 개입합니다. 건너뛰기는 깨끗한 판에서 정상 배치를 66회 버립니다. z-손실은 이 급등에 무력합니다. 롤백만 깨끗한 판과 같은 0.980입니다.

- 최종 성능의 차이는 시드 산포 0.0227 안에 있습니다. 이 표로 순위를 가를 수는 없습니다.

- 롤백은 파라미터, 최적화기 상태, 데이터 반복자의 상태를 함께 되돌립니다.

</div>
</div>

---
layout: prism
heading: 최적 체크포인트 주기
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 장치가 많으면 장애는 확률이 아니라 일정입니다.

- (명제 53.9.1) 장애가 율 $\lambda$의 푸아송 과정이고 체크포인트 한 번의 비용이 $C$초, 주기가 $T$초이면($\lambda T\ll1$) 낭비되는 시간의 비율은 식 (53.12), 최적 주기는 식 (53.13):

$$
W(T)\approx\frac CT+\frac{\lambda T}2,\qquad T^*=\sqrt{\frac{2C}{\lambda}}
$$

- 첫 항은 저장 비용의 몫이고, 둘째 항은 장애 때 잃는 계산입니다. 장애 시점이 주기 안에 균등하므로 평균 $T/2$를 잃습니다.

- (예제 53.9.1) $C=30$초, 평균 장애 간격 3600초이면 $T^*=465$초, 낭비 12.9%입니다. $C=600$초이면 $T^*=2078$초, 낭비 57.7%입니다.

- 제곱근이라 둔감합니다. 장애율이 10배가 되어도 주기는 3.2배만 줄입니다. $W$는 최소점 근처에서 평평합니다.

---
layout: prism
heading: "플레이그라운드: 체크포인트 주기와 낭비"
---

<CheckpointPlay />

---
layout: prism
heading: "연습: 예산 세기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $\Psi=5\times10^9$, 장치 16개입니다. 파라미터 관련 메모리는 ZeRO 없이, 1단계, 3단계에서 장치당 각각 몇 GB입니까? (계수는 $16$, $4+12/N$, $16/N$)

- (b) $\Psi=3\times10^9$, bf16, 역전파 0.6초입니다. 기울기 all-reduce를 완전히 숨기려면 대역폭이 얼마 이상이어야 합니까?

- (c&#41; 체크포인트 비용 60초, 평균 장애 간격 2시간입니다. 최적 주기와 낭비 비율은 얼마입니까? $\sqrt{864000}\approx930$입니다.

- (d) "시드를 고정했으므로 이 실험은 재현 가능하다"를 고쳐 쓰고, 재현 보고에 넣을 항목을 셋 이상 적어 보세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 예산 세기"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $16\Psi=80$ GB, $(4+0.75)\Psi=23.75$ GB, $\Psi=5$ GB입니다. 활성은 여기에 더해집니다.

- (b) 식 (53.7)에서 $\beta\geq2\Psi b/T_\mathrm{bwd}=2\times3\times10^9\times2/0.6=2\times10^{10}$ B/s, 곧 20 GB/s입니다.

- (c&#41; $T^*=\sqrt{2\times60\times7200}\approx930$초, $W=60/930+930/14400\approx12.9\%$입니다. 최소 낭비는 $\sqrt{2C\lambda}$라서 $C\lambda$가 같은 예제 53.9.1과 값이 같습니다.

- (d) "난수에서 오는 변동은 제거되었다. 나머지 변동의 크기는 따로 측정해 보고한다." 항목: 시드, 하드웨어 모델, 라이브러리 버전, 스레드와 블록 구성, 병렬 구성, 결정론 모드 여부, 같은 설정을 반복한 산포.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 메모리는 파라미터 관련($16\Psi$)과 활성으로 나뉘고 손잡이가 다릅니다. ZeRO는 앞의 것을, 재계산은 뒤의 것을 줄입니다.

- 겹치기는 지연을 숨기지만 대역폭 부족은 숨기지 못합니다.

- 비결정성의 뿌리는 난수가 아니라 덧셈의 비결합성입니다. 비트 단위 재현과 통계적 재현을 나눠 말합니다.

- 급등은 예고 없이 옵니다. 기록을 미리 남기고, 최적 주기 $\sqrt{2C/\lambda}$로 저장합니다.

<div class="sub-item">

원하는 것: 재현 / 대리 지표: 시드 고정 / 잰 격차: 순서와 초기화를 고정해도 축약 순서만으로 비트 일치율 41.5%(53.8.5항)

</div>

- 강의 뒤 읽기: 53장. 다음 주: 54장 효율(양자화, 가지치기, 증류, 저계수 적응, KV 캐시와 서빙).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
