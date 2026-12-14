---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module D3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 D · 3주차: 대칭과 등변 신경망</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D1</span> <span style="color:#9aa0a6;">좌표 기반 표현과 스펙트럼 편향</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D2</span> <span style="color:#9aa0a6;">조건부 계산</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">D3</span> <span class="text-gray-900 dark:text-gray-100">대칭과 등변 신경망</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">군, 작용, 궤도 (18.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">불변과 등변 (18.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">집합 위의 망 (18.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">군 평균과 군 합성곱 (18.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">표현론의 최소 지식 (18.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스티어러블 CNN (18.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">연속군의 근사 (18.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">통합 관점 (18.8절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 11장: 합성곱은 평행이동에 등변이었습니다. 13.1.2항: 자기 어텐션은 위치 부호화를 넣지 않는 한 순열에 등변이었습니다. 15장: 메시지 전달은 노드 순열에 등변이었습니다.

- 13.4절, 16.3절: 사인·코사인 쌍의 내적은 좌표의 차이만 남겼습니다. 오늘 그 정체가 나옵니다.

- 17장: 구조가 약속한 이득에는 조건이 붙었습니다.

<div class="sub-item">

지금까지는 구조마다 대칭을 하나씩 발견했습니다. 오늘은 순서를 뒤집습니다. 어떤 변환에 대해 답이 변하는지 아닌지를 먼저 선언하고, 그 요구를 만족하는 층을 유도합니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 변환의 모임을 어떻게 적습니까? 답이 변하지 않는 것과 함께 변하는 것은 어떻게 다릅니까?

- 등변이라는 요구만으로 가능한 층은 얼마나 좁아집니까?

- 연속 회전처럼 원소를 다 셀 수 없는 군에서는 어떻게 합니까?

- 대칭을 구조에 넣는 것과 증강으로 가르치는 것은 언제 갈립니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">군, 작용, 궤도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불변과 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">집합 위의 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">군 평균과 군 합성곱</span></p>
</div>
</div>

---
layout: prism
heading: 군, 작용, 궤도 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.75rem; }
</style>

- (정의 18.1.1) 집합 $G$와 이항 연산이 닫힘, 결합법칙, 항등원, 역원을 만족하면 군입니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.82em;">

| 군 | 원소 | 크기 | 만난 곳 |
|---|---|---|---|
| $C_n$ (순환군) | $n$개의 회전 | $n$ | 이 장의 실험 |
| $D_n$ (이면체군) | 회전과 반사 | $2n$ | 18.1.4항 |
| $S_n$ (순열군) | 재배열 | $n!$ | 집합, 그래프(13·15장) |
| $(\mathbb{Z}^2,+)$ | 격자 이동 | 무한(이산) | 합성곱(11장) |
| $SO(2)$ | 평면 회전 | 무한(연속) | RoPE(13.4.3항) |
| $SO(3)$, $SE(3)$ | 공간 회전, 강체 운동 | 무한(연속) | 분자, 점군(18.7절) |

</div>

- 두 축: 유한과 무한(유한군은 원소를 전부 열거할 수 있습니다), 가환과 비가환.

- 군이 데이터 공간에 작용한다는 것은 각 $g$가 변환 $x\mapsto g\cdot x$로 실현되고 $g\cdot(h\cdot x)=(gh)\cdot x$라는 것입니다.

<div class="sub-item">

같은 군 원소가 입력 공간과 특징 공간에 서로 다른 행렬로 작용합니다. 그 행렬들의 모임이 표현 $\Gamma$입니다(18.1.3항).

</div>

---
layout: prism
heading: 군, 작용, 궤도 (2/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 궤도 $\mathrm{Orb}(x)$는 $x$가 군의 작용으로 닿는 점들이고, 안정자 $\mathrm{Stab}(x)$는 $x$를 고정하는 원소들입니다.

- (정리 18.1.1) 유한군의 작용에서 $|\mathrm{Orb}(x)|\times|\mathrm{Stab}(x)|=|G|$입니다.

- (예제 18.1.1) 정사각형의 대칭군 $D_4$: 꼭짓점은 궤도 4, 안정자 2. 일반점은 궤도 8, 안정자 1. 중심은 궤도 1, 안정자 8입니다(그림 18.1).

- 궤도의 크기는 증강 하나가 데이터 한 점을 몇 개로 불리는지, 군 평균이 몇 항의 합인지입니다.

- 첫 경고: 그 대칭은 데이터의 성질입니까, 과제의 성질입니까? 6을 180도 돌리면 9입니다. 구조에 넣을 것은 과제의 대칭입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 정사각형 위의 궤도와 안정자"
---

<OrbitPlay />

---
layout: prism
heading: "실험: 케일리 표와 궤도–안정자 정리"
---

<PyRunner>

```python
import numpy as np
ops = {}                                                         # D4의 여덟 원소: 회전 r^i, 반사 뒤 회전 s r^i
for i in range(4):
    ops[f"r{i}"] = lambda a, i=i: np.rot90(a, i)
    ops[f"s{i}"] = lambda a, i=i: np.rot90(np.fliplr(a), i)
names = list(ops); x = np.arange(9).reshape(3, 3)                # 비대칭 시험 배열
key = {ops[n](x).tobytes(): n for n in names}
table = [[key[ops[a](ops[b](x)).tobytes()] for b in names] for a in names]   # 케일리 표
print("닫힘: 합성 64개가 모두 여덟 원소 중 하나 ->", all(t in names for row in table for t in row))
noncomm = sum(table[i][j] != table[j][i] for i in range(8) for j in range(8))
print("가환이 아닌 쌍의 수:", noncomm, "/ 64")
A = np.array
tests = {"비대칭": x, "좌우 대칭": A([[1, 2, 1], [3, 4, 3], [5, 6, 5]]),
         "대각 대칭": A([[1, 2, 3], [2, 4, 5], [3, 5, 6]]), "완전 대칭": A([[1, 2, 1], [2, 3, 2], [1, 2, 1]])}
for name, a in tests.items():
    orbit = len({ops[n](a).tobytes() for n in names}); stab = sum(np.array_equal(ops[n](a), a) for n in names)
    print(f"{name}: 궤도 {orbit}  x  안정자 {stab}  =  {orbit * stab}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">군, 작용, 궤도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">불변과 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">집합 위의 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">군 평균과 군 합성곱</span></p>
</div>
</div>

---
layout: prism
heading: 불변과 등변 (1/2)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 18.2.1) 군이 입력 공간에 작용하고 출력 공간에 표현 $\Gamma$가 주어져 있을 때

$$
\begin{aligned}
\text{불변: }&f(g\cdot x)=f(x)\\
\text{등변: }&f(g\cdot x)=\Gamma(g)\,f(x)
\end{aligned}
$$

- 불변은 $\Gamma(g)\equiv I$인 등변의 특수한 경우입니다.

- 등변은 출력 공간에도 군이 작용해야 성립하는 개념입니다. 출력 쪽의 "변한다"가 정의되어 있어야 합니다.

- 이미지를 회전했을 때 "고양이"라는 판정은 불변이어야 하고, 분할 마스크는 함께 회전해야 합니다.

- 문헌에서 "합성곱의 평행이동 불변성"이라고 쓰지만, 합성곱 층은 등변이고 불변인 것은 전역 풀링까지입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 불변과 등변 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표준 설계는 등변 층을 쌓고 맨 끝에서 한 번 불변으로 읽는 것입니다.

- 합성 가능성: $f_2(f_1(gx))=f_2(\Gamma_1(g)f_1(x))=\Gamma_2(g)f_2(f_1(x))$. 등변끼리는 쌓을 수 있습니다.

- 정보 보존: 불변 사상은 궤도를 한 점으로 뭉갭니다. 일찍 뭉개면 뒤 층이 복구할 수 없습니다.

- 그림 18.4: 등변성은 단위 검사로 확인합니다. 올바른 $C_4$ 등변 층의 오차는 $2.2\times10^{-16}$이고, 색인 한 글자를 틀린 판은 $O(1)$입니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">군, 작용, 궤도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불변과 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">집합 위의 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">군 평균과 군 합성곱</span></p>
</div>
</div>

---
layout: prism
heading: 집합 위의 망 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 18.3.1, DeepSets) 가산 우주에서 뽑은 크기 $n$ 이하의 다중집합 위의 임의의 함수는 식 (18.1)의 형태로 표현됩니다.

$$
f(X)=\rho\Big(\sum_{x\in X}\phi(x)\Big)
$$

<div class="sub-item">

역방향은 즉시입니다. 합은 순서에 무관합니다. 정방향의 핵심은 합이 다중집합을 단사로 부호화할 수 있다는 것입니다.

</div>

- (정리 18.3.2) 선형 사상 $L:\mathbb{R}^n\to\mathbb{R}^n$이 모든 순열 행렬과 가환일 필요충분조건은

$$
L=\alpha I+\beta\,\mathbf{1}\mathbf{1}^\top
$$

- $n^2$개의 자유도가 2개로 줄어듭니다. $\alpha I$는 자기 자신의 처리, $\beta\mathbf{1}\mathbf{1}^\top$은 전체 합의 주입입니다(그림 18.5).

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 순열 등변 선형층"
---

<EquivLinearPlay />

---
layout: prism
heading: 집합 위의 망 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 18.6: 다중집합의 최빈값을 DeepSets로 배웠습니다. 정확도는 $\phi$의 출력 차원이 우주의 크기 10에 닿을 때 1.000이 됩니다($K=8$에서 0.82).

- 구성적 증명이 요구하는 폭입니다. 1.7절의 보편 근사, 15.3.3항의 단사 집계에 이어 세 번째 함정입니다.

- 집계에 따라 다릅니다. 최대 집계는 지지집합만 남겨 최빈값에서 0.12로 무너집니다.

- 표본 100개에서 순서를 읽는 기준선은 0.37이고, 매 걸음 새 순열로 증강하면 0.96으로 DeepSets(0.89)를 앞섭니다. 구조의 값은 $10^{-16}$의 보증과 분포 밖 강건성에 있습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">군, 작용, 궤도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불변과 등변</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">집합 위의 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">군 평균과 군 합성곱</span></p>
</div>
</div>

---
layout: prism
heading: 군 평균과 군 합성곱 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 18.4.1) 유한군에 대해 라이놀즈 연산자를 $(Qf)(x)=\frac{1}{|G|}\sum_{g\in G}f(g\cdot x)$로 두면 (i) $Qf$는 언제나 불변이고 (ii) $f$가 이미 불변이면 $Qf=f$입니다. $Q$는 사영입니다.

- 목표가 불변이면 임의의 망을 $Q$로 감싸도 목표는 도달 가능한 가설로 남습니다. 비용은 몸통 $|G|$번입니다.

- (예제 18.4.1) $f(x,y)=x+2y+3xy$를 $C_4$로 평균하면 0입니다. 프레임 평균화는 입력에 의존하는 부분집합 위에서만 평균해 비용을 줄입니다.

- 군 합성곱은 중간 층을 등변으로 유지합니다. 특징 맵을 군 위의 함수로 둡니다.

$$
(h\star\psi)(g)=\sum_{h'\in G}h(h')\,\psi(g^{-1}h')
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 군 평균과 군 합성곱 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 18.8: 학습은 표준 방향만 보고 배포는 네 회전 전부를 봅니다.

- 처치 없음은 표본을 늘려도 0.35 근방에 갇힙니다. 학습 분포에 없는 변환은 표본 수가 해결하지 않습니다.

- 군 평균 래퍼와 전체 군 증강은 모든 표본 수에서 동률입니다(0.56에서 0.96까지). $C_4$는 원소가 넷이라 증강이 금방 군 전체를 덮습니다.

- 갈림은 분포 밖에서 납니다. 0도와 90도만 증강한 판은 그 범위에서 0.99, 본 적 없는 180도와 270도에서 0.05입니다.

- 증강으로 배운 불변성은 통계적 성질이고 항등식이 아닙니다.

</div>
</div>

---
layout: prism
heading: "실험: 군 평균으로 등변 층에 사영하기"
---

<PyRunner>

```python
import numpy as np
from itertools import permutations
rng = np.random.default_rng(0); n = 4
perms = [np.eye(n)[list(p)] for p in permutations(range(n))]     # S_4의 순열 행렬 24개
L = rng.normal(size=(n, n))                                      # 제약 없는 선형층: 자유도 16
Lbar = sum(P.T @ L @ P for P in perms) / len(perms)              # 군 평균으로 등변 층에 사영
print("사영한 층 (대각은 모두 같고 비대각도 모두 같습니다):"); print(np.round(Lbar, 3))
beta = Lbar[0, 1]; alpha = Lbar[0, 0] - beta; gap = np.abs(Lbar - alpha * np.eye(n) - beta).max()
print(f"alpha = {alpha:.3f}, beta = {beta:.3f}   alpha I + beta 11^T 와의 차이 = {gap:.1e}")
x = rng.normal(size=n); P = perms[7]; e0 = np.abs(L @ P @ x - P @ L @ x).max()
e1 = np.abs(Lbar @ P @ x - P @ Lbar @ x).max()
print(f"등변 검사 |L(Px) - P L(x)|: 사영 전 {e0:.3f},  사영 후 {e1:.1e}")
C4 = lambda f: lambda x, y: (f(x, y) + f(-y, x) + f(-x, -y) + f(y, -x)) / 4            # 네 회전의 평균
Qf = C4(lambda x, y: x + 2 * y + 3 * x * y)                      # 예제 18.4.1
Qg = C4(lambda x, y: x ** 2 + 3 * y ** 2 + 2 * x * y + x)        # 연습 18.4.1
a, b = abs(Qf(0.7, -1.2)), Qg(0.7, -1.2)
print(f"Qf(0.7, -1.2) = {a:.3f}   Qg(0.7, -1.2) = {b:.3f}   2(x^2 + y^2) = {2 * (0.49 + 1.44):.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 궤도, 자유도, 평균"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 정육각형의 대칭군 $D_6$($|G|=12$)에서 꼭짓점, 대칭축 밖의 일반점, 중심의 궤도와 안정자의 크기를 구하세요.

- (b) 순열 등변 선형층 $\mathbb{R}^n\to\mathbb{R}^n$의 자유도는 $n=3$과 $n=10$에서 각각 몇 개입니까? 제약이 없을 때와 비교하세요.

- (c&#41; $f(x,y)=x^2+3y^2+2xy+x$를 $C_4$로 평균하세요. 회전은 $(x,y)\mapsto(-y,x)\mapsto(-x,-y)\mapsto(y,-x)$입니다.

- (d) $D_4$ 평균 래퍼와 $D_4$ 증강을 비교합니다. 추론 비용은 각각 몸통의 몇 배입니까? 분포 밖의 변환에서 보증이 있는 쪽은 어느 쪽입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 궤도, 자유도, 평균"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 꼭짓점: 궤도 6, 안정자 2. 일반점: 궤도 12, 안정자 1. 중심: 궤도 1, 안정자 12. 곱은 언제나 12입니다.

- (b) 둘 다 2개입니다($\alpha$와 $\beta$). 제약이 없으면 9개와 100개입니다. 자유도가 $n$에 의존하지 않으므로 같은 층이 크기가 다른 집합에 쓰입니다.

- (c&#41; $x^2$과 $y^2$은 네 회전에서 번갈아 나오므로 각각 $(x^2+y^2)/2$가 됩니다. $2xy$와 $x$는 상쇄됩니다. $Qf=\tfrac12(x^2+y^2)+\tfrac32(x^2+y^2)=2(x^2+y^2)$입니다. 살아남는 것은 반지름의 함수뿐입니다.

- (d) 래퍼는 8배, 증강은 1배입니다. 보증은 래퍼 쪽에 있습니다. 래퍼는 정의상 정확히 불변이고, 증강은 덮은 변환에서만 근사적으로 불변입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 궤도와 안정자의 크기의 곱은 군의 크기입니다. 구조에 넣을 것은 데이터의 대칭이 아니라 과제의 대칭입니다.

- 등변은 출력 공간의 작용까지 정해야 성립합니다. 등변 층을 쌓고 마지막에 한 번 불변으로 읽습니다.

- 순열 불변 함수는 $\rho(\sum\phi)$의 꼴이고, 순열 등변 선형층은 $\alpha I+\beta\mathbf{1}\mathbf{1}^\top$뿐입니다.

- 군 평균은 임의의 함수를 불변으로 사영합니다. 분포 안의 정확도로는 구조와 전체 증강이 갈리지 않을 수 있고, 갈림은 분포 밖에서 납니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 D · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">표현론, 스티어러블 CNN, 통합 관점</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">표현론의 최소 지식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스티어러블 CNN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속군의 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통합 관점</span></p>
</div>
</div>

---
layout: prism
heading: 표현론의 최소 지식 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 연속군은 원소를 다 셀 수 없으므로 평균을 낼 수 없습니다. 등변 층의 형태를 대수로 정합니다.

- 기약 표현은 더 쪼갤 수 없는 표현입니다. 모든 $\Gamma(g)$가 보존하는 진부분공간이 없습니다. 콤팩트 군의 임의의 표현은 기약 표현들의 직합으로 블록 대각화됩니다.

<div class="sub-item">

기약 표현은 그 군의 대칭이 허용하는 변환의 원자입니다. 문제를 기약 성분으로 분해해 성분별로 풉니다.

</div>

- (명제 18.5.1, 슈어의 보조정리) $\Gamma_1,\Gamma_2$가 기약이고 $T\Gamma_1(g)=\Gamma_2(g)T$이면 (i) $\Gamma_1\not\cong\Gamma_2$일 때 $T=0$, (ii) $\Gamma_1=\Gamma_2$(복소 기약)일 때 $T=\lambda I$입니다.

- 뜻: 기약 성분 사이의 등변 선형 사상은 같은 종류끼리의 스칼라배뿐입니다. 등변 층을 설계한다는 것은 특징을 기약 성분으로 나누고 성분별 스칼라만 학습한다는 것입니다.

- 정리 18.3.2의 $n^2\to2$가 이 보조정리의 한 사례입니다. $S_n$의 표준 작용은 $\mathbf{1}$ 방향과 그 직교 여공간, 두 기약 성분으로 쪼개지고 성분별 스칼라 둘이 $\alpha,\beta$입니다.

---
layout: prism
heading: 표현론의 최소 지식 (2/3)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout { font-size: 0.92em; }
</style>

- $SO(2)$의 기약 표현은 정수 주파수 $k$마다 하나씩입니다. 식 (18.2):

$$
\Gamma_k(\theta)=\begin{pmatrix}\cos k\theta&-\sin k\theta\\\sin k\theta&\cos k\theta\end{pmatrix}
$$

- RoPE의 행렬은 이 기약 표현들의 직합입니다. $\Gamma_k(t)^\top\Gamma_k(s)=\Gamma_k(s-t)$가 상대 위치 성질의 전부입니다(그림 18.9).

- (예제 18.5.1) 입력을 $90^\circ$ 돌리면 주파수 1 특징은 $90^\circ$, 주파수 2 특징은 $180^\circ$ 돕니다. 입력이 한 바퀴 돌 때 주파수 $k$ 특징은 $k$바퀴 돕니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 82%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 주파수별 특징의 회전"
---

<IrrepPlay />

---
layout: prism
heading: 표현론의 최소 지식 (3/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-fig-5-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- $SO(3)$의 실수 기약 표현은 차수 $\ell=0,1,2,\dots$마다 하나씩이고 차원이 $2\ell+1$입니다. 함수 쪽의 실현이 구면 조화 함수입니다.

- 그림 18.10: 회전 전후의 전개 계수는 같은 $\ell$ 블록 안에서만 움직이고 블록별 노름이 보존됩니다.

- 텐서곱은 다시 기약들로 분해됩니다: $\ell_1\otimes\ell_2\cong|\ell_1-\ell_2|\oplus\cdots\oplus(\ell_1+\ell_2)$. 계수가 클렙시–고르단 계수입니다.

- 등변 망의 비선형성은 "텐서곱 뒤 기약 분해"이거나 불변량에만 거는 게이트입니다. $\ell\leq\ell_{\max}$로 자르면 특징 차원은 $(\ell_{\max}+1)^2$입니다.

</div>
</div>

---
layout: prism
heading: "실험: 주파수가 다른 특징과 불변량"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
G = lambda k, t: np.array([[np.cos(k * t), -np.sin(k * t)], [np.sin(k * t), np.cos(k * t)]])   # 식 (18.2)
v1, v2 = rng.normal(size=2), rng.normal(size=2)                  # 주파수 1과 2의 특징
sq = lambda v: np.array([v[0] ** 2 - v[1] ** 2, 2 * v[0] * v[1]])    # 주파수 1 특징의 "제곱"은 주파수 2로 변환
print(" 각도    |v1|     |v2|    v1.v2    sq(v1).v2")
for deg in [0, 30, 90, 180]:
    t = np.deg2rad(deg); a, b = G(1, t) @ v1, G(2, t) @ v2
    print(f"{deg:4d}   {np.linalg.norm(a):.4f}  {np.linalg.norm(b):.4f}  {a @ b:7.4f}   {sq(a) @ b:7.4f}")
print("노름은 불변입니다. 주파수가 다른 두 특징의 내적은 불변이 아닙니다.")
print("주파수 1의 텐서곱에서 주파수 2 성분을 꺼내 짝지으면 불변량이 됩니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현론의 최소 지식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">스티어러블 CNN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속군의 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통합 관점</span></p>
</div>
</div>

---
layout: prism
heading: 스티어러블 CNN (1/2)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 평면 필터를 극좌표에서 각도 방향 푸리에, 곧 기약 표현 기저로 전개합니다.

$$
\psi(r,\varphi)=\sum_ka_k(r)\cos k\varphi+b_k(r)\sin k\varphi
$$

- 필터를 $\theta$ 돌리는 일은 계수 $(a_k,b_k)$에 $\Gamma_k(\theta)$를 곱하는 것입니다. 유한 개의 기저 응답으로 임의 각도의 응답이 합성됩니다(그림 18.11).

- (예제 18.6.1) 입력과 출력이 주파수 0 채널 하나와 주파수 1 채널 하나이고 필터를 $|k|\leq2$로 자르면 자유도는 $0\to0$: 1, $0\to1$과 $1\to0$: 각 2, $1\to1$: 4로 모두 9개입니다.

- 정의역이 구면이면 자연스러운 대칭은 $SO(3)$이고, 구면 CNN은 구면 조화 전개 위에서 합성곱을 합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 스티어러블 CNN (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 스티어러블 이론은 연속 평면에서 정확합니다. 픽셀 격자는 $90^\circ$의 배수가 아닌 회전을 정확히 표현하지 못합니다.

- 그림 18.12: 보통 망은 $90^\circ$에서도 판독이 0.04 흔들립니다. $C_4$, $C_8$ 래퍼는 자기 군의 각도에서 $10^{-17}$까지 내려가는 빗살이고, 그 사이의 오차는 보통 망보다 조금 낮을 뿐입니다.

- $N$으로 사는 것은 보증 각도의 개수입니다. 비용은 $N$배입니다. 남은 오차는 격자의 것입니다.

- 귀납 편향의 가치는 데이터양의 함수입니다(11.8.6항). 데이터가 적을 때 이득이 큽니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현론의 최소 지식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스티어러블 CNN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">연속군의 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">통합 관점</span></p>
</div>
</div>

---
layout: prism
heading: 연속군의 근사 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 정확한 등변을 막는 세 원인: 이산 격자(표본화가 군 작용과 가환하지 않습니다), 유한 절단($\ell_{\max}$), 수치 적분.

- 등변 오차를 자로 정합니다. $g$는 군에서 표본화합니다.

$$
\varepsilon(f)=\mathbb{E}_{x,g}\left[\frac{\lVert f(g\cdot x)-\Gamma(g)f(x)\rVert}{\lVert f(x)\rVert+\lVert f(g\cdot x)\rVert}\right]
$$

- 점군에서는 평행이동을 상대 좌표 $\mathbf{x}_i-\mathbf{x}_j$로 소거하고, 등변 벡터의 불변 스칼라 가중합으로 갱신합니다.

$$
\mathbf{x}_i\leftarrow\mathbf{x}_i+\sum_j(\mathbf{x}_i-\mathbf{x}_j)\,\psi(m_{ij})
$$

<div class="sub-item">

회전 $R$을 양변에 적용하면 $\psi$의 인자가 불변이라 $R$이 밖으로 빠집니다. 표현론 없이 벡터 출력의 등변성을 얻습니다.

</div>

- (예제 18.7.1) 쌍별 거리 행렬은 회전, 이동, 반사에 불변입니다. 그래서 거울상인 두 점군을 구별하지 못합니다.

---
layout: prism
heading: 연속군의 근사 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch18-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 18.13: 맨 좌표를 받는 MLP의 등변 오차는 각도와 함께 $O(1)$로 자랍니다. EGNN형 등변 층은 기계 정밀도의 바닥에 평평합니다.

- 점군에는 격자가 없어 연속군 등변이 정확히 성립합니다.

- 거리 임베딩은 회전에 완전 불변이지만 거울상 쌍을 같은 점으로 보냅니다. 부호 있는 부피 특징은 구별합니다.

- 불변량의 선택은 정보를 버리는 선택입니다. 거리만 고르면 카이랄성을 버립니다.

- 등변 오차는 대칭을 깨는 항의 세기에 비례합니다. 등변이라는 주장에는 오차를 함께 보고합니다.

</div>
</div>

---
layout: prism
heading: "실험: 거울상과 등변 갱신"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
X = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1.0]]); M = X * [1, 1, -1]      # 예제 18.7.1: 점군과 거울상
D = lambda P: np.linalg.norm(P[:, None] - P[None], axis=-1)
vol = lambda P: np.linalg.det(P[1:] - P[0])                                           # 부호 있는 부피
print(f"거리 행렬의 차이 = {np.abs(D(X) - D(M)).max():.1e}    부호 있는 부피: {vol(X):+.1f} 대 {vol(M):+.1f}")
A = rng.normal(size=(3, 3)); R, _ = np.linalg.qr(A); R *= np.sign(np.linalg.det(R))   # 무작위 회전
P = rng.normal(size=(6, 3)); w = rng.normal(size=4)
def egnn(P):                                                     # 상대 좌표의 불변 스칼라 가중합으로 갱신
    d = P[:, None] - P[None]; r2 = (d ** 2).sum(-1)
    return P + (d * np.tanh(w[0] * r2 + w[1])[..., None]).sum(1) * w[2]
mlp_W = rng.normal(size=(3, 3)); mlp = lambda P: np.tanh(P @ mlp_W.T)                 # 맨 좌표를 받는 보통 층
num = lambda f: np.linalg.norm(f(P @ R.T) - f(P) @ R.T)
err = lambda f: num(f) / (np.linalg.norm(f(P @ R.T)) + np.linalg.norm(f(P) @ R.T))
print(f"등변 오차: 보통 층 {err(mlp):.3f},  등변 갱신 {err(egnn):.1e}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표현론의 최소 지식</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스티어러블 CNN</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">연속군의 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">통합 관점</span></p>
</div>
</div>

---
layout: prism
heading: 통합 관점 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 기하 딥러닝의 청사진은 아키텍처를 정의역과 대칭군의 쌍으로 분류합니다. 3부 전체가 하나의 표가 됩니다(표 18.2).

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.85em;">

| 원리 | 정의역 | 대칭군 | 이 책의 자리 |
|---|---|---|---|
| Grid (격자) | 격자 신호 | 평행이동 | 11장(합성곱), 12·13·14장(시간축) |
| Group (군) | 동차 공간 | 회전, 반사 등 | 18.4–18.6절 |
| Graph (그래프) | 그래프 신호 | 순열 | 15장, 집합(18.3절), 어텐션(13장) |
| Geodesic (측지) | 다양체, 구면 | 등거리 사상 | 구면 CNN(18.6.2항) |
| Gauge (게이지) | 다발 위 특징 | 국소 좌표계 선택 | 언급만(18.8.3항) |

</div>

- 각 행은 "정의역 위의 신호와 존중할 대칭에서 등변 층으로"라는 같은 문장의 다른 대입입니다.

- 합성곱은 이제 "평행이동군 위의 군 합성곱"이라는 일반 문법의 한 칸입니다.

---
layout: prism
heading: 통합 관점 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 등변 설계 레시피(리스팅 18.1):

<div class="sub-item">

1. 레이블을 바꾸지 않는 변환을 후보로 나열합니다. 2. 후보마다 과제의 대칭인지 검사합니다. 레이블이 바뀌면 버리고, 근사적으로만 성립하면 구조가 아니라 증강으로 돌립니다.

</div>

<div class="sub-item">

3. 군과 출력의 표현을 정합니다. 4. 층을 짓습니다. 유한하고 작으면 군 합성곱이나 평균 래퍼, 연속이면 기약 표현 특징, 좌표 정의역이면 불변 메시지와 등변 갱신.

</div>

<div class="sub-item">

5. 등변 층을 쌓고 불변 읽기는 마지막에 둡니다. 6. 등변 단위 검사를 쓰고 오차를 추적합니다. 7. 자기 데이터 규모에서 증강 기준선과 비교합니다.

</div>

- 7번이 요점입니다. 등변 구조는 결론이 아니라 증강, 무처치와 겨룰 한 후보입니다.

- 이 틀이 설명하지 못하는 것: 트랜스포머의 병렬성, 최적화의 순함, 유연성. 위치 부호화는 순열 대칭을 일부러 깨는 장치였습니다. 16장과 17장은 다섯 원리의 축에 없습니다.

- 통합 관점은 사후 정리이고 예측 이론이 아닙니다.

---
layout: prism
heading: "연습: 주파수, 차원, 불변량"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 주파수 $k=0,1,2,3$의 $SO(2)$ 특징이 있습니다. 입력을 $90^\circ$ 돌리면 각 특징은 몇 도 돕니까? $120^\circ$ 돌릴 때 변하지 않는 특징은 어느 것입니까?

- (b) $SO(3)$ 특징을 $\ell_{\max}=3$과 $\ell_{\max}=6$에서 자르면 특징 차원은 각각 얼마입니까? $\ell=1\otimes\ell=1$은 어떤 차수들로 분해됩니까?

- (c&#41; 주파수 1 특징 둘 $v,w$로 만들 수 있는 회전 불변량을 둘 적으세요. 반사에도 불변인 것은 어느 쪽입니까?

- (d) 예제 18.6.1에서 등변 제약이 없다면 필터의 자유도는 몇 개입니까? 입력과 출력은 각각 3차원이고 각도 성분은 $|k|\leq2$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 주파수, 차원, 불변량"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $0^\circ,90^\circ,180^\circ,270^\circ$입니다. $120^\circ$에서는 $k=0$과 $k=3$이 변하지 않습니다($3\times120^\circ=360^\circ$). $C_3$ 대칭만 보는 특징입니다.

- (b) $(\ell_{\max}+1)^2$이므로 16과 49입니다. $1\otimes1\cong0\oplus1\oplus2$이고 차원은 $3\times3=1+3+5$입니다. 내적, 외적, 대칭 무추적 부분입니다.

- (c&#41; 내적 $v^\top w$와 행렬식 $v_1w_2-v_2w_1$입니다. 내적은 반사에도 불변이고 행렬식은 부호가 바뀝니다. 행렬식이 방향(카이랄성)을 봅니다.

- (d) 성분 쌍 $3\times3=9$개마다 각도 성분이 $1+2\times2=5$개이므로 45개입니다. 등변 제약이 45를 9로 줄였습니다.

---
layout: prism
heading: B회차 요약, 모듈 D를 마치며
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 기약 표현은 변환의 원자이고, 그 사이의 등변 선형 사상은 같은 종류끼리의 스칼라배뿐입니다. $SO(2)$는 주파수, $SO(3)$는 차수로 분해됩니다.

- 스티어러블 필터는 회전을 계수의 선형 변환으로 바꿉니다. 격자 위에서는 근사이고, 점군에서는 정확합니다.

- 불변량의 선택은 정보를 버리는 선택입니다. 등변 오차를 재고 함께 보고합니다.

- 다섯 기하 원리는 3부를 한 표로 정리합니다. 사후 정리이고 예측 이론이 아닙니다.

- 모듈 D의 세 주: 대역폭, 처리량, 데이터양. 구조의 이득은 조건과 함께 적습니다.

- 강의 뒤 읽기: 18.1–18.8절, 3부 마무리(오개념 사전과 자기 점검 문항).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
