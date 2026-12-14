---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module C5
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 C · 5주차: 자기회귀 생성</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C2</span> <span style="color:#9aa0a6;">적대적 학습과 최적 수송</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C3</span> <span style="color:#9aa0a6;">확산 표본화와 조건부 생성</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C4</span> <span style="color:#9aa0a6;">흐름 정합과 정류 흐름</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">C5</span> <span class="text-gray-900 dark:text-gray-100">자기회귀 생성</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">순서는 귀납 편향 (32.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">토크나이저가 정하는 것 (32.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">디코딩 전략 (32.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">노출 편향 (32.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">추측 디코딩 (32.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제약 디코딩 (32.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자기회귀와 확산을 한 틀에서 (32.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">5부의 여섯 답 (32.7절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 31장: 확률 경로를 설계하고 그 벡터장에 회귀했습니다. 확산과 흐름 정합의 차이는 경로, 파라미터화, 손실 가중의 세 손잡이로 환원되었습니다.

- 30.5절: 마스크 확산의 목적함수는 임의 순서 자기회귀의 우도였습니다. 한 걸음에 여러 토큰을 뽑으면 그 토큰들 사이의 상관을 잃었습니다.

- 27.3절: 자기회귀 흐름에서는 좌표 순서만 바꿔도 bits/dim이 크게 달라졌습니다.

<div class="sub-item">

오늘은 5부에 남은 마지막 계보입니다. 연쇄 법칙으로 한 토큰씩 만듭니다. ELBO는 하한이었고, GAN은 우도를 계산하지 않았으며, 확산은 가중된 하한이었습니다. 여기서는 등식입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 연쇄 법칙은 어떤 순서에서도 정확합니다. 그렇다면 순서는 아무래도 좋습니까?

- 모델 학습이 시작되기 전에 이미 정해지는 것은 무엇입니까?

- 모델이 준 분포에서 어떻게 뽑습니까? 가장 확률이 높은 수열이 가장 좋은 수열입니까?

- 토큰당 한 번의 호출을 분포를 바꾸지 않고 줄일 수 있습니까? 형식을 강제하면 내용도 맞습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">순서는 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토크나이저가 정하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">디코딩 전략</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">노출 편향</span></p>
</div>
</div>

---
layout: prism
heading: 순서는 귀납 편향 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정의 32.1.1) 순열 $\pi$에 대한 자기회귀 분해는 모든 $\pi$에서 성립하는 등식입니다. 식 (32.1):

$$
p(x)=\prod_{k=1}^{d}p\big(x_{\pi(k)}\mid x_{\pi(1)},\dots,x_{\pi(k-1)}\big)
$$

- (명제 32.1.1) 무한 용량에서는 순서가 아무래도 좋습니다. 유한 용량에서는 총 오차는 각 조건부의 근사 오차의 합이고, 각 항의 크기가 $\pi$에 의존합니다. 식 (32.2):

$$
\operatorname{KL}\big(p\,\|\,p_\theta^{(\pi)}\big)=\sum_{k=1}^{d}\mathbb{E}\Big[\operatorname{KL}\big(p(x_{\pi(k)}\mid x_{\pi(<k)})\,\|\,p_\theta(x_{\pi(k)}\mid x_{\pi(<k)})\big)\Big]
$$

<div class="sub-item">

조건이 되는 변수들이 예측 대상과 강하게 연관되어 있고, 그 연관이 모델의 귀납 편향과 맞을 때 조건부가 쉬워집니다. 이미지의 래스터 순서가 잘 작동하는 이유입니다.

</div>

- 모든 순서를 배우는 임의 순서 모델의 목적함수(식 32.3)는 마스크 확산의 목적함수와 같습니다.

---
layout: prism
heading: 순서는 귀납 편향 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-fig-1-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 32.1: $8\times8$ 숫자 그림을 네 순서로 학습했습니다.

- 폭 96의 시험 비트/화소: 래스터 0.625, 나선 0.652, 열 우선 0.653, 무작위 고정 0.702. 순서만으로 12.3% 차이입니다. 폭 48에서는 22.8%입니다.

- 순서는 귀납 편향입니다. 음성, 센서 신호, 텍스트에는 자연스러운 순서가 있습니다. 화소, 원자, 집합의 원소, 표의 행에는 없습니다.

- 수학적 정확성은 학습 가능성을 말해 주지 않습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순서는 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">토크나이저가 정하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">디코딩 전략</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">노출 편향</span></p>
</div>
</div>

---
layout: prism
heading: 토크나이저가 정하는 것 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.75rem; }
</style>

- 바이트 쌍 부호화(BPE)는 문자에서 시작해 가장 자주 인접하는 쌍을 되풀이해 병합합니다. 탐욕적 압축률을 최적화합니다.

- 유니그램 LM은 말뭉치 우도의 손실이 가장 작은 조각을 제거해 갑니다. 어느 쪽도 의미 단위를 최적화하지 않습니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.82em;">

| 결정되는 것 | 무엇에 영향을 주는가 | 어디서 문제가 되는가 |
|---|---|---|
| 어휘 크기 | 임베딩·출력층 파라미터 수 | 소형 모델의 예산 배분 |
| 시퀀스 길이 | 어텐션 비용 $O(L^2)$ | 문맥 창의 실질 용량 |
| 희귀어 처리 | 드문 개념의 표현 | 고유명사, 전문 용어 |
| 수치 표현 | 자리 정렬 | 산술 |
| 언어별 압축률 | 같은 내용의 토큰 수 | 다국어 형평성과 비용 |

</div>

- 어느 것도 나중에 고치기 쉽지 않습니다. 토크나이저를 바꾸면 임베딩 행렬이 무의미해지므로 사실상 재학습입니다.

---
layout: prism
heading: 토크나이저가 정하는 것 (2/2)
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout { font-size: 0.95em; }
</style>

- 철자 세기, 여러 자리 덧셈, 문자 단위 조작의 실패는 상당 부분 토큰 경계의 문제입니다. 단어가 하나의 토큰이면 모델은 그 안의 문자를 볼 수 없습니다.

- 자리별로 쪼개도 생성 방향(왼쪽부터)과 자리올림 방향(오른쪽부터)이 어긋납니다(그림 32.2).

- 실습(32.2.5항): 같은 모델과 데이터로 세 자리 덧셈을 학습하면, 정순 출력의 자리별 정확도가 0.999, 0.985, 0.936, 0.181입니다. 마지막에 쓰는 최하위 자리에서 무너집니다.

- 진단 순서: 입력 표현이 정보를 담고 있는가, 학습 데이터에 예가 있는가, 디코딩 전략이 능력을 드러내는가. 아키텍처와 규모는 그다음입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순서는 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토크나이저가 정하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">디코딩 전략</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">노출 편향</span></p>
</div>
</div>

---
layout: prism
heading: 디코딩 전략 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 탐욕 디코딩과 빔 탐색은 $\arg\max_xp_\theta(x)$에 다가가려는 시도입니다. 그것이 목표여야 합니까?

- 빔 탐색의 역설: 빔을 넓히면 모델 우도가 더 높은 수열을 찾지만 그 수열의 품질은 오히려 나빠집니다.

- 최빈값은 전형적인 표본이 아닙니다. 독립 베르누이 변수 $d$개가 각각 $p=0.6$이면 최빈 수열은 "모두 1"이지만 그 확률은 $0.6^d$이고, 실제 표본은 60% 근처가 1입니다.

<div class="sub-item">

확률이 가장 높은 한 점과 확률 질량이 몰려 있는 영역은 다릅니다. 통계역학에서 바닥 상태 하나와 엔트로피가 큰 전형적 상태들이 다른 것과 같은 구조입니다.

</div>

- 실습(32.3.5항): 은닉 마르코프 원천에서 최빈 수열의 모델 로그우도는 토큰당 $-0.774$로 실제 데이터($-1.503$)보다 높습니다. 3-그램 분포와의 KL은 2.637 대 0.0031로 850.6배 나쁩니다.

<div class="sub-item">

기계 번역에서 완전 탐색을 하면 상당수의 입력에서 빈 문자열이 최대우도 출력이었습니다. 빔 탐색이 잘 작동한 것은 탐색이 부정확해서였습니다.

</div>

---
layout: prism
heading: 디코딩 전략 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 표본화 쪽 전략들은 분포를 다시 빚습니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 손잡이 | 하는 일 | 성질 |
|---|---|---|
| 온도 $T$ | 로짓을 $T$로 나눕니다 | $T\to0$이면 최빈값에 집중하고 $T\to\infty$이면 균등해집니다 |
| top-$k$ | 상위 $k$개만 남기고 재정규화합니다 | 분포가 뾰족하면 꼬리를 붙잡고, 평평하면 지나치게 자릅니다 |
| top-$p$ (핵 표본화) | 누적 확률이 $p$가 될 때까지 남깁니다 | 남기는 개수가 분포의 모양에 따라 달라집니다 |
| 반복 벌점 | 이미 나온 토큰의 로짓을 낮춥니다 | 조사, 이름, 변수명처럼 정당한 반복도 억제합니다 |

</div>

- 탐욕·빔 디코딩은 같은 입력에 언제나 같은 출력을 줍니다. 다양성이 목적인 과제에 쓰면 다양성 지표가 0입니다.

- 디코딩 전략은 과제의 성격에서 따라 나와야 합니다. 번역이나 요약처럼 정답이 좁으면 결정론적 디코딩이, 창작이나 데이터 증강이면 표본화가 합리적입니다.

---
layout: prism
heading: "플레이그라운드: 온도, top-k, top-p"
---

<DecodePlay />

---
layout: prism
heading: 디코딩 전략 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 32.4: 참 분포를 아는 은닉 마르코프 원천입니다.

- 하나의 모델인데 전략에 따라 3-그램 KL이 0.0055에서 2.906까지 529배 흔들립니다.

- 지표에 따라 순위가 뒤집힙니다. 참 로그우도 기준 최고는 탐욕 디코딩($-0.812$)인데 그 전략의 분포 일치는 최악입니다.

- 디코딩 전략은 평가의 일부입니다. 전략과 파라미터를 밝히지 않은 생성 품질 보고는 재현할 수 없습니다.

- 자유도를 하나 남겨 결과에 유리하게 고르고 보고하지 않는 함정입니다. 손실 가중, 최고 체크포인트에 이어 5부에서 되풀이됩니다.

</div>
</div>

---
layout: prism
heading: "실험: 최빈 수열과 전형적인 수열"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); p = 0.6
H = -(p * np.log(p) + (1 - p) * np.log(1 - p))                   # 토큰당 엔트로피
print(f"토큰당 로그확률: 최빈 수열 {np.log(p):.3f},  전형적인 수열 {-H:.3f}")
for d in [10, 50, 200]:
    x = rng.random((20000, d)) < p                                # 표본 2만 개
    logp = np.where(x, np.log(p), np.log(1 - p)).sum(1)
    print(f"d = {d:3d}:  최빈 수열의 확률 {p**d:.2e}   표본에서 1의 비율 {x.mean():.3f}   "
          f"표본의 토큰당 로그확률 {logp.mean() / d:.3f} ± {logp.std() / d:.3f}")
print("모델 우도가 가장 높은 수열(모두 1)에서 1의 비율은 1.000입니다. 어떤 표본과도 닮지 않았습니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">순서는 귀납 편향</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">토크나이저가 정하는 것</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">디코딩 전략</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">노출 편향</span></p>
</div>
</div>

---
layout: prism
heading: 노출 편향 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (정의 32.4.1) 학습에서 조건 $x_{<t}$가 데이터에서 오는 것이 [교사 강요]{.hl}입니다. 추론에서는 $x_{<t}$가 모델 자신의 출력이고, 두 조건 분포의 차이에서 오는 성능 저하가 [노출 편향]{.hl}입니다.

<div class="sub-item">

학습 분포와 시험 분포가 다른 분포 변화의 한 형태입니다. 그 이동을 모델 자신이 만든다는 점이 특이합니다.

</div>

- (명제 32.4.1, 스케치) 각 시각의 조건부 오차가 전변동 거리로 $\epsilon$ 이하이고 모델이 $l$-립시츠일 때, $l\leq1$(비확장)이면 길이 $L$ 수열의 전체 오차가 $O(\epsilon L)$로 묶입니다.

<div class="sub-item">

누적이 선형인지 지수인지는 모델의 안정성에 달려 있습니다. 잘 학습된 모델은 벗어난 접두사에서도 데이터 쪽으로 되돌아오는 수축 성질을 가질 수 있습니다.

</div>

- 완화책: 예정 표본화(학습 중에 확률 $\epsilon_t$로 참 토큰 대신 모델의 예측을 접두사에 넣습니다), 시퀀스 수준 학습(완성된 수열의 점수를 목적으로 삼습니다. 강화 학습이 필요하고 분산이 큽니다).

- 병렬 학습이 가능한 것은 조건이 참 데이터이기 때문이고, 조건이 참 데이터이기 때문에 노출 편향이 생깁니다. 하나의 설계 결정이 계산의 이득과 통계의 값을 함께 만듭니다(13.5.6항).

---
layout: prism
heading: 노출 편향 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 32.5: 교사 강요 조건과 자유 생성 조건의 KL의 간격이 노출 편향입니다.

- 격차는 폭 24에서 $1.8\times10^{-4}$, 폭 48에서 $1\times10^{-5}$입니다. 교사 강요 오차 자체는 $10^{-3}$ 수준입니다.

- "전체 오차가 줄면서 그 일부인 노출 편향도 줄었다"가 정확한 서술입니다.

- 예정 표본화는 격차를 지웠지만 자유 생성의 KL을 0.00350에서 0.00439로, 교사 강요의 KL을 0.00332에서 0.00442로 올렸습니다.

- 합의된 것: 실재하고, 모델이 나쁠수록 큽니다. 합의되지 않은 것: 대규모 모델에서 주된 병목인가.

</div>
</div>

---
layout: prism
heading: "연습: 분포를 다시 빚기"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 독립 베르누이 변수 20개가 각각 $p=0.6$입니다. 최빈 수열은 무엇이고 그 확률은 얼마입니까? $0.6^{20}\approx3.7\times10^{-5}$입니다. 전형적인 표본에서 1의 개수는 대략 얼마입니까?

- (b) 첫 토큰의 분포가 $(0.5,0.3,0.2)$입니다. 온도 $T=0.5$와 $T=2$에서의 분포를 구하세요. $\sqrt{0.5}\approx0.707$, $\sqrt{0.3}\approx0.548$, $\sqrt{0.2}\approx0.447$입니다.

- (c&#41; 같은 분포에 top-$p$를 $p=0.7$로 걸면 무엇이 남습니까?

- (d) 폭 96에서 래스터 순서가 0.625, 무작위 고정 순서가 0.702비트/화소입니다. 순서만으로 몇 퍼센트 차이입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 분포를 다시 빚기"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) "모두 1"이고 확률은 $3.7\times10^{-5}$입니다. 전형적인 표본은 1이 12개 안팎입니다. 1이 정확히 12개인 수열 하나의 확률은 더 낮지만 그런 수열이 $\binom{20}{12}\approx1.3\times10^5$개 있습니다.

- (b) $T=0.5$는 확률을 제곱해 정규화합니다: $(0.25,0.09,0.04)/0.38\approx(0.66,0.24,0.11)$. $T=2$는 제곱근입니다: $(0.707,0.548,0.447)/1.702\approx(0.42,0.32,0.26)$.

- (c&#41; 누적 확률이 0.7에 닿을 때까지 남기므로 앞의 둘(누적 0.8)이 남고, 재정규화하면 $(0.625,0.375)$입니다.

- (d) $(0.702-0.625)/0.625\approx12.3\%$입니다.

<div class="sub-item">

온도는 볼츠만 분포의 온도와 같은 조작입니다. 낮추면 에너지(음의 로그확률)가 낮은 상태에 몰리고, 높이면 엔트로피가 이깁니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 연쇄 법칙은 어떤 순서에서도 등식입니다. 유한 용량에서는 순서가 조건부의 난이도를 정하는 귀납 편향입니다.

- 토크나이저는 어휘 크기, 시퀀스 길이, 수치 표현, 언어별 압축률을 학습 전에 정합니다. 실패를 진단할 때 입력 표현부터 봅니다.

- 모델 우도가 가장 높은 수열은 전형적인 표본이 아닙니다. 디코딩 전략은 평가의 일부입니다.

- 노출 편향은 실재하고, 이 책의 소규모 설정에서는 주된 오차원이 아니었습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 C · 5주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">추측 디코딩, 제약 디코딩, 5부를 닫으며</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">추측 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기회귀와 확산을 한 틀에서</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">5부의 여섯 답</span></p>
</div>
</div>

---
layout: prism
heading: 추측 디코딩 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 작고 빠른 초안 모델 $q$가 토큰 $k$개를 자기회귀로 제안하고, 크고 느린 대상 모델 $p$가 그 $k+1$개 위치를 한 번의 전방 계산으로 채점합니다.

<div class="sub-item">

제안 $\tilde x\sim q$를 확률 $\min(1,\,p(\tilde x)/q(\tilde x))$로 수용합니다. 거부되면 잔차 분포 $\mathrm{norm}[\max(0,\,p-q)]$에서 새로 뽑고 그 라운드를 끝냅니다.

</div>

- (정리 32.5.1) 각 위치에서 출력되는 토큰의 분포는 정확히 $p$입니다. 최종 출력이 $x$일 확률을 두 경로로 나눕니다.

$$
\underbrace{q(x)\min\Big(1,\frac{p(x)}{q(x)}\Big)}_{\text{제안되어 수용됨}}=\min\big(q(x),p(x)\big),\qquad \underbrace{\beta\cdot\frac{\max(0,\,p(x)-q(x))}{\beta}}_{\text{거부된 뒤 잔차에서}}=\max\big(0,\,p(x)-q(x)\big)
$$

<div class="sub-item">

거부 확률은 $\beta=1-\sum_y\min(q(y),p(y))=\sum_y\max(0,p(y)-q(y))$입니다. 두 경로를 더하면 식 (32.8): $\min(q,p)+\max(0,p-q)=p$.

</div>

- 양자화, 가지치기, 증류는 모델을 바꾸므로 출력 분포가 달라집니다. 추측 디코딩은 같은 분포를 더 적은 호출로 뽑습니다.

---
layout: prism
heading: 추측 디코딩 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (명제 32.5.2) 각 위치의 수용 확률이 독립적으로 $a$이면 한 라운드에서 얻는 기대 토큰 수는 식 (32.9):

$$
\mathbb{E}[\text{토큰}]=\sum_{j=0}^{k}a^j=\frac{1-a^{k+1}}{1-a}
$$

- $a=0.8$이면 $k=4$에서 3.36개, $k=8$에서 4.33개입니다. $k$를 늘려도 $1/(1-a)$에서 포화합니다. 수용률이 낮으면 큰 $k$는 낭비입니다.

- 가속은 메모리 대역폭에서 옵니다. 추측 디코딩은 연산을 줄이지 않고 오히려 늘립니다. 줄이는 것은 대상 모델의 가중치를 메모리에서 읽어 오는 횟수입니다.

<div class="sub-item">

배치 크기 1의 자기회귀 생성은 토큰 하나마다 모델 전체의 가중치를 읽습니다. 이미 계산 병목이면 이득이 없습니다.

</div>

- 분포가 같다는 것이지 표본이 같다는 것이 아닙니다. 같은 시드에서도 출력 문자열이 다르므로 회귀 시험은 분포 수준의 검증으로 바꿉니다.

---
layout: prism
heading: "플레이그라운드: 수용률과 기대 토큰 수"
---

<SpecDecodePlay />

---
layout: prism
heading: 추측 디코딩 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 32.6입니다.

- 추측 디코딩과 보통 디코딩의 출력 사이의 3-그램 KL이 $k=2$에서 0.0197, $k=4$에서 0.0169입니다. 보통 디코딩의 두 시드 사이가 0.0176입니다. 같은 눈금입니다.

- 길이 24의 수열에 대상 모델 호출이 24번에서 $k=1$의 12.8번, $k=8$의 3.5번으로 줄었습니다. 대역폭 기준 1.88배에서 6.86배입니다.

- 같은 실험을 총 연산량으로 재면 모든 설정에서 가속이 1보다 작습니다(0.94에서 0.57).

</div>
</div>

---
layout: prism
heading: "실험: 수용–거부 규칙이 분포를 지키는지"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
p = np.array([0.50, 0.30, 0.15, 0.05]); q = np.array([0.20, 0.55, 0.05, 0.20]); n = 400000   # 대상, 초안
x = rng.choice(4, size=n, p=q)                                   # 초안의 제안
accept = rng.random(n) < np.minimum(1, p[x] / q[x])              # 수용 판정
resid = np.maximum(0, p - q); resid /= resid.sum()               # 잔차 분포
out = np.where(accept, x, rng.choice(4, size=n, p=resid))
print("대상 분포 p      :", p)
print("출력의 경험 분포 :", np.round(np.bincount(out, minlength=4) / n, 4))
print(f"수용률 = {accept.mean():.4f}   (이론 sum min(p, q) = {np.minimum(p, q).sum():.4f})")
a = accept.mean()
for k in [2, 4, 8]:                                              # 라운드당 토큰 수: 식 (32.9)
    acc = rng.random((n // 10, k)) < a; first = np.where(acc.all(1), k, (~acc).argmax(1))
    print(f"k = {k}:  라운드당 토큰 수의 모의실험 {(first + 1).mean():.3f},  식 (32.9) {(1 - a**(k + 1)) / (1 - a):.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추측 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제약 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기회귀와 확산을 한 틀에서</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">5부의 여섯 답</span></p>
</div>
</div>

---
layout: prism
heading: 제약 디코딩 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 출력이 JSON이어야 하거나 정해진 스키마를 따라야 할 때, 문법을 유한 상태 기계로 컴파일하고 각 상태에서 허용되지 않는 토큰의 로짓을 $-\infty$로 만듭니다.

- 제약은 조건화가 아닙니다. 참 조건부(식 32.10)는 전체 수열에 대해 정규화하고, 제약 디코딩(식 32.11)은 각 시각에서 국소적으로 정규화합니다:

$$
p(x\mid x\in G)=\frac{p(x)\,\mathbb{1}[x\in G]}{\sum_{y\in G}p(y)},\qquad \tilde p(x)=\prod_t\frac{p(x_t\mid x_{<t})\,\mathbb{1}[x_t\in A(x_{<t})]}{\sum_{v\in A(x_{<t})}p(v\mid x_{<t})}
$$

<div class="sub-item">

"지금 허용되지만 나중에 막다른 길로 이어지는" 토큰의 취급이 다릅니다. 참 조건부는 그런 토큰에 질량을 주지 않고, 국소 절단은 줍니다.

</div>

- 문법은 문자 단위이고 모델은 토큰 단위입니다. 각 (FSM 상태, 토큰) 쌍의 도달 가능성과 다음 상태를 미리 표로 만들어 둡니다.

---
layout: prism
heading: 제약 디코딩 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 32.7: 문법을 "형식 + 값 세 개의 합이 12"로 둔 과제입니다.

- 덜 학습된 모델에서 유효 비율이 0.491에서 1.000이 되는데 내용 정확도는 0.215에서 0.427입니다.

- 토큰 종류만 검사하는 순진한 구현은 유효 비율이 0.491이었습니다. 절반이 막다른 길에 빠졌습니다. 도달 가능성까지 검사해야 형식이 보장됩니다.

- 제약은 유효성을 보장하고 정확성을 보장하지 않습니다. 형식 오류로 걸러졌을 출력이 형식이 맞는 오답으로 살아남습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추측 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">자기회귀와 확산을 한 틀에서</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">5부의 여섯 답</span></p>
</div>
</div>

---
layout: prism
heading: 자기회귀와 확산을 한 틀에서 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 30rem;" />

- 생성은 아무것도 모르는 상태에서 완전히 아는 상태로 가는 것이고, 그 사이를 어떤 순서로 지나갈지를 정하는 일입니다(그림 32.8). 자기회귀는 위치 순으로, 확산은 잡음 수준 순으로 지나갑니다.

<div class="sub-item">

위치별로 다른 잡음 수준을 두면 두 계열 사이의 스펙트럼이 생깁니다. 마스크 확산이 그 다리입니다(정리 30.5.1).

</div>

---
layout: prism
heading: 자기회귀와 확산을 한 틀에서 (2/2)
---

<div style="display:grid; grid-template-columns: 1fr 1.1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.86em; }
td, th { padding: 0.2rem 0.5rem !important; }
</style>

- 한 선 위의 세 모델: 고정 순서 AR → 임의 순서 AR = 마스크 확산($k=1$) → 마스크 확산($k>1$).

| | NFE | 걸음당 비용 | 병렬성 |
|---|---|---|---|
| 자기회귀 | $L$ | 낮음 (KV 캐시) | 없음 |
| 마스크 확산 | $S$ | 높음 | 걸음 안 $L/S$개 |

- 실습(32.7.5항): 마스크 확산은 어떤 NFE에서도 자기회귀의 품질에 닿지 못했습니다. 3-그램 KL이 $L=16$에서 0.0095 대 0.0386, $L=48$에서 0.0031 대 0.106입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch32-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추측 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약 디코딩</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기회귀와 확산을 한 틀에서</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">5부의 여섯 답</span></p>
</div>
</div>

---
layout: prism
heading: 5부의 여섯 답 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- 모든 생성 모델은 하나의 질문에 대한 서로 다른 답입니다. 다루기 어려운 분포를 다루기 쉬운 것들의 연쇄로 어떻게 쪼갤 것인가.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 계열 | 무엇으로 쪼개는가 | 책이 적은 값 | 다룬 주 |
|---|---|---|---|
| VAE (26장) | 잠재변수. 조각은 인코더와 디코더 | 하한과 그 격차 | 본 과정 |
| 정규화 흐름 (27장) | 가역 변환의 사슬 | 아키텍처 제약 | C1 |
| GAN (28장) | 쪼개지 않고 판별자를 통해 간접적으로 | 검증 손실의 부재 | C2 |
| 확산 (29–30장) | 잡음 수준. 조각은 작은 잡음 제거 문제 | 표본화의 순차성 | 본 과정, C3 |
| 흐름 정합 (31장) | 같은 것을 다른 좌표로. 조각의 모양을 고릅니다 | (따로 적지 않음) | C4 |
| 자기회귀 (32장) | 위치. 조각은 정확한 조건부 | 순서 선택과 순차성 | C5 |

</div>

- 어떤 답도 표본 품질, 다양성, 표본화 속도를 동시에 최대화하지 못합니다. 그 사실을 감추는 가장 흔한 방법이 지표를 하나만 보고하는 것입니다.

---
layout: prism
heading: 5부의 여섯 답 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 통일 관점은 선택지를 정리해 주지만 선택을 대신해 주지 않습니다. 책에서 세 번 나온 주의입니다.

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.85em;">

| 자리 | 하나로 본 것 | 환원된 손잡이 |
|---|---|---|
| 18.8.5항 | 합성곱, 어텐션, 그래프 신경망 | 메시지 전달 |
| 31.5.7항 | 확산, 흐름 정합, 정규화 흐름 | 경로, 파라미터화, 손실 가중 |
| 32.7.6항 | 자기회귀와 확산 | 정보를 드러내는 순서 |

</div>

- 통일이 주는 것은 무엇이 진짜 다른지를 분리해 주는 것입니다. 어느 손잡이를 어디에 둘지는 데이터와 예산과 요구사항이 정합니다. 실험은 여전히 필요하고, 달라지는 것은 무엇을 실험할지 안다는 것입니다.

- 5부는 계산의 부이면서 측정의 부였습니다.

<div class="sub-item">

가장 아름다운 계산: 트위디 항등식(정리 29.3.1), 조건부 흐름 정합(정리 31.2.1).

</div>

<div class="sub-item">

가장 중요한 습관: 우도와 지각 품질의 분리(명제 25.3.2), 정밀도–재현율의 분리(25.4절).

</div>

---
layout: prism
heading: "연습: 수용률과 비용"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 수용률 $a=0.8$에서 $k=4$와 $k=8$의 라운드당 기대 토큰 수를 구하세요. $0.8^5\approx0.328$, $0.8^9\approx0.134$입니다. $k\to\infty$의 상한은 얼마입니까?

- (b) 대상 분포 $p=(0.5,0.3,0.2)$, 초안 분포 $q=(0.2,0.6,0.2)$입니다. 수용 확률과 잔차 분포를 구하고, 첫째 토큰이 나올 확률이 0.5임을 확인하세요.

- (c&#41; 자기회귀의 걸음당 비용이 $c_{\text{ar}}$, 마스크 확산이 $c_{\text{df}}$입니다. 길이 $L$의 수열에서 확산이 더 싸질 조건을 스텝 수 $S$에 대해 적으세요.

- (d) 제약 디코딩을 켠 뒤 "JSON 파싱 성공률 100%"가 되었습니다. 이 수가 말해 주지 않는 것은 무엇입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 수용률과 비용"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) $k=4$: $(1-0.328)/0.2=3.36$개. $k=8$: $(1-0.134)/0.2=4.33$개. 상한은 $1/(1-a)=5$개입니다.

- (b) 수용 확률은 $\sum\min(p,q)=0.2+0.3+0.2=0.7$입니다. 잔차 $\max(0,p-q)=(0.3,0,0)$을 정규화하면 첫째 토큰에 전부입니다. 첫째 토큰이 나올 확률은 $\min(0.2,0.5)+0.3=0.5$입니다.

- (c&#41; $S\,c_{\text{df}}<L\,c_{\text{ar}}$, 곧 $S<L\,c_{\text{ar}}/c_{\text{df}}$입니다. KV 캐시가 있으면 $c_{\text{ar}}\ll c_{\text{df}}$이므로 $S$가 $L$보다 훨씬 작아야 합니다. 그때 30.5.7항의 상관 손실이 커집니다.

- (d) 내용이 맞는지입니다. 실습에서 유효 비율이 1.000일 때 내용 정확도는 0.427이었습니다. 형식 오류로 걸러졌을 출력이 형식이 맞는 오답으로 남습니다.

---
layout: prism
heading: B회차 요약, 모듈 C를 마치며
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 추측 디코딩은 수용–거부 규칙으로 대상 모델의 분포를 정확히 지킵니다. 기대 토큰 수는 $(1-a^{k+1})/(1-a)$이고, 가속은 메모리 대역폭에서 옵니다.

- 제약 디코딩은 국소 절단이고 조건화가 아닙니다. 유효성을 보장하고 정확성을 보장하지 않습니다.

- 자기회귀는 위치 순으로, 확산은 잡음 수준 순으로 정보를 드러냅니다. 마스크 확산이 둘을 잇습니다.

- 모듈 C의 다섯 주: 가역 변환, 게임, 확산의 가속과 조종, 경로의 설계, 연쇄 법칙. 다섯 주 모두 지표를 쌍으로 보고하는 것으로 끝났습니다.

- 강의 뒤 읽기: 32.1–32.7절, 5부 마무리(오개념 사전과 자기 점검 문항).

- 권장 경로에서는 모듈 C 다음이 모듈 A(통계물리의 렌즈)입니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
