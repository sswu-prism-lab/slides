---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module A3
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 A · 3주차: 평균장과 혼돈의 가장자리</p>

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
heading: "모듈 A 일정: 통계물리의 렌즈"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A1</span> <span style="color:#9aa0a6;">최대엔트로피 · 이징 모델</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A2</span> <span style="color:#9aa0a6;">볼츠만 학습 · 스핀 유리 · 홉필드 망</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A3</span> <span class="text-gray-900 dark:text-gray-100">평균장 · 혼돈의 가장자리</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A4</span> <span style="color:#9aa0a6;">캐비티와 동역학적 평균장 · 무작위 행렬</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A5</span> <span style="color:#9aa0a6;">헤시안 스펙트럼 · 임계성 · 7부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">평균장 근사의 유도 (43.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">평균장이 정확해지는 조건 (43.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자기무모순 방정식의 분기 (43.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">안정성과 이력 (43.2절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">신호 전파를 물리 언어로 (43.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">질서 상과 혼돈 상 (43.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">상관 길이와 깊이 예산 (43.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이론의 적용 범위 (43.4절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 볼츠만 학습과 에너지 기반 모델 학습은 같은 기울기를 씁니다. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>

- "손실 지형은 스핀 유리다"는 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다. 유도에 쓰인 가정이 실제 망에서 성립하지 않습니다.

- 용량은 하나의 수가 아닙니다. 가드너 $2N$, 홉필드 $0.138N$, 현대 홉필드의 지수 용량은 서로 다른 것을 잽니다.

- 연습 42.2.1에서 평균장의 자기무모순 방정식 $m=\tanh(\beta Jzm)$을 결과로만 썼습니다.

<div class="sub-item">

오늘 이 식을 변분 원리에서 유도하고, 같은 구조가 신호 전파(7.4절)에서 다시 나오는 것을 봅니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 평균장 근사는 정확히 무엇을 버립니까? 언제 그 근사가 정확해집니까?

- 상전이는 방정식의 어떤 현상으로 옮겨집니까?

- 초기화의 $(\sigma_w,\sigma_b)$가 깊이 예산을 정한다는 주장은 어느 등급입니까?

- "혼돈의 가장자리에서 계산이 최적이다"는 문장은 무엇을 더 밝혀야 성립합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">평균장 근사의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장이 정확해지는 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기무모순 방정식의 분기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안정성과 이력</span></p>
</div>
</div>

---
layout: prism
heading: 평균장 근사의 유도 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 깁스–보고류보프 변분 원리(정리 40.3.2). 어떤 시행 분포 $q$에 대해서든 식 (43.1):

$$
F\ \leq\ F[q]=\mathbb{E}_q[E]-T\,H(q)
$$

<div class="sub-item">

등호는 $q=p_\beta$일 때만 성립합니다.

</div>

- (정의 43.1.1) [평균장 근사(mean-field approximation)]{.hl}는 시행 분포족을 곱 형태로 제한하고 우변을 최소화하는 것입니다:

$$
q(s)=\prod_i q_i(s_i),\qquad q_i(s_i)=\frac{1+m_is_i}{2}
$$

<div class="sub-item">

이징 스핀에서는 $m_i=\mathbb{E}_{q_i}[s_i]$가 유일한 자유도입니다.

</div>

- 평균장은 어림짐작이 아니라 변분 원리에서 나오는 계산입니다.

---
layout: prism
heading: 평균장 근사의 유도 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 38rem;" />

- 평균장은 사영입니다. 곱 형태로 제한한다는 것은 두 자리의 연결 상관 $C_{ij}=\langle s_is_j\rangle-m_im_j$를 $0$으로 두는 것과 같습니다(그림 43.1).

<div class="sub-item">

근사의 품질을 좌우하는 양이 이 하나로 압축됩니다.

</div>

---
layout: prism
heading: 평균장 근사의 유도 (3/3)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (정리 43.1.1) 변분 자유 에너지 $F[m]$의 정지 조건 $\partial F/\partial m_i=0$은 식 (43.3):

$$
m_i=\tanh\Big(\beta\Big[\sum_jJ_{ij}m_j+h_i\Big]\Big)
$$

- 괄호 안이 [유효장(effective field)]{.hl}입니다. 식 (43.4):

$$
h_i^{\mathrm{eff}}=\sum_jJ_{ij}m_j+h_i
$$

- 변수 $N$개의 결합 문제가 독립된 문제 $N$개로 분해됩니다. $m_j$와 유효장의 순환은 [자기무모순(self-consistency)]{.hl}으로 닫습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 11.5rem;" />

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장 근사의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">평균장이 정확해지는 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기무모순 방정식의 분기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안정성과 이력</span></p>
</div>
</div>

---
layout: prism
heading: 평균장이 정확해지는 조건 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (명제 43.1.2) 각 자리가 $z$개의 이웃과 결합 세기 $J/z$로 이어져 있으면 유효장의 상대 요동이 $O(z^{-1/2})$입니다. $z\to\infty$에서 평균장이 정확해집니다.

<div class="sub-item">

완전 그래프의 정확한 자화는 크기를 키우면 평균장 값으로 수렴합니다. 수렴은 임계 온도에서 가장 느립니다.

</div>

- 평균장은 언제나 임계 온도를 과대평가합니다. $T_c^{\mathrm{MF}}=2d$와 참값의 비:

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.85em;">

| 차원 | $d=1$ | $d=2$ | $d=3$ | $d=4$ |
|---|---|---|---|---|
| $T_c^{\mathrm{MF}}/T_c$ | 정의되지 않음 (상전이가 없음) | $1.76$ | $1.33$ | $1.20$ |

</div>

- 손잡이는 차원이 아니라 배위수입니다. 격자에서는 $z=2d$이므로 차원이 배위수의 대리 손잡이입니다.

---
layout: prism
heading: 평균장이 정확해지는 조건 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 근사의 내용은 요동을 무시하는 것이고, 근사를 쓰는 목적은 상전이를 기술하는 것입니다. 그런데 상전이의 본질이 요동의 발산입니다.

<div class="sub-item">

그래도 쓸모가 있습니다. 임계점에서 멀면 정확하고, 틀리는 방향을 알며, 고차원에서는 정확합니다(이징에서 $d_c=4$).

</div>

- "평균장"은 분야마다 다른 극한을 뜻합니다(표 43.1).

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.76em;">

| | 물리의 평균장 | 딥러닝의 평균장 극한 | 딥러닝의 평균장 매개화 |
|---|---|---|---|
| 무엇을 무한대로 | 배위수 $z$ | 층의 폭 $n$ | 폭 $n$ (다른 규격) |
| 정확해지는 것 | 평형 분포 | 한 번의 전방 전파 | 학습 동역학 |
| 대표 결과 | $m=\tanh\beta Jzm$ | 신호 전파 재귀 | 분포 흐름 방정식 |
| 이 책의 자리 | 43.1절 | 7.4절, 43.3절 | 35.5절 |

</div>

- 이 말을 만나면 무엇이 무한대로 가는지, 무엇이 정확해지는지를 먼저 확인합니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장 근사의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장이 정확해지는 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">자기무모순 방정식의 분기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">안정성과 이력</span></p>
</div>
</div>

---
layout: prism
heading: 자기무모순 방정식의 분기 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- $h=0$에서 식 (43.5): $m=F(m)$, $F(m)=\tanh(\beta Jz\,m)$. 대각선과의 교점이 해입니다.

- 원점에서의 기울기가 교점의 개수를 정합니다. 식 (43.6):

$$
F'(0)=\beta Jz=\frac{Jz}{T}
$$

- (명제 43.2.1) $T>T_c=Jz$에서 해는 $m=0$ 하나, $T<T_c$에서 $\{0,\pm m^\star\}$ 셋입니다:

$$
m^\star\simeq\sqrt{3\,(1-T/T_c)}
$$

- 상전이 ↔ 갈퀴 분기. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 자기무모순 방정식을 그래프로 풀기"
---

<MeanFieldPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장 근사의 유도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장이 정확해지는 조건</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자기무모순 방정식의 분기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">안정성과 이력</span></p>
</div>
</div>

---
layout: prism
heading: 안정성과 이력 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 해가 셋이면 어느 것이 보입니까? 두 기준이 같은 답을 줍니다.

<div class="sub-item">

사상의 안정성: 반복 $m\leftarrow F(m)$에서 고정점이 끌개일 조건은 $|F^\prime(m^\dagger)|<1$입니다. $T<T_c$에서 $F^\prime(0)=T_c/T>1$이므로 $m=0$은 반발점입니다.

</div>

<div class="sub-item">

자유 에너지: 식 (43.2)의 값을 세 해에서 비교하면 $\pm m^\star$가 낮습니다.

</div>

- 실습: $T=0.7$에서 무작위 출발점 200개가 전부 $\pm m^\star$로 갔습니다. 불안정한 해는 관측되지 않습니다.

- $T_c$ 바로 아래에서 적합한 지수는 $0.4977$이었습니다. 지수는 적합 구간이 정합니다.

- 분기점이 곧 임계 온도입니다. 해의 개수가 $T=T_c=Jz$에서 1개에서 3개로 갈라집니다.

---
layout: prism
heading: 안정성과 이력 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 고정점이 여럿이면 출발한 곳이 도착하는 곳을 정합니다. 물리에서는 [이력(hysteresis)]{.hl}, 최적화에서는 초깃값 의존이라 부릅니다.

<div class="sub-item">

$T=0.6$에서 장을 위아래로 훑으면 고리가 열리고 폭이 $0.36$입니다.

</div>

- 이력은 평형 현상이 아닙니다. 계가 장벽을 넘지 못해 준안정 상태에 머물기 때문에 관측됩니다.

<div class="sub-item">

"서로 다른 초깃값이 서로 다른 해로 간다"는 관측은 골짜기가 여럿이라는 증거일 수도 있고, 최적화가 장벽을 못 넘은 것일 수도 있습니다.

</div>

- 자기무모순 방정식이 해를 갖는다는 것은 근사가 스스로와 모순되지 않는다는 뜻일 뿐입니다. 정확성의 근거가 아닙니다.

<div class="sub-item">

같은 방정식이 완전 그래프에서는 정확하고 2차원 격자에서는 크게 틀립니다. 방정식은 두 경우를 구별하지 않습니다.

</div>

---
layout: prism
heading: "연습: 자기무모순 방정식을 종이에서 풀기"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- $Jz=1$로 두어 $T_c=1$입니다. $y=\tanh((m+h)/T)$와 $y=m$의 교점을 봅니다.

- (a) $h=0$일 때 $T=1.6$, $T=1.0$, $T=0.6$에서 교점의 개수를 구하세요.

- (b) $T=0.6$의 세 교점에서 기울기 $F'(m)=(1-m^2)/T$를 써서 안정성을 판정하세요. $m^\star\approx0.907$입니다.

- (c&#41; $T=0.6$에서 두 해가 만나 사라지는 점은 $F'(m)=1$을 만족합니다. 그 점 $m_s$와 임계 장 $|h_c|$를 구하세요. $\operatorname{artanh}(0.632)\approx0.745$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 자기무모순 방정식을 종이에서 풀기"
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- (a) 원점 기울기가 $1/T$입니다. $T=1.6$에서 1개, $T=1.0$에서 1개(원점에서 대각선에 접합니다), $T=0.6$에서 3개입니다.

- (b) $m=0$: $F'=1/0.6\approx1.67>1$이므로 불안정합니다. $m=\pm0.907$: $F'=(1-0.823)/0.6\approx0.29<1$이므로 안정합니다.

- (c&#41; $1-m_s^2=T$에서 $m_s=\sqrt{0.4}\approx0.632$입니다. $m_s=\tanh((m_s+h_c)/T)$를 풀면 $|h_c|=|T\operatorname{artanh}(m_s)-m_s|\approx|0.447-0.632|=0.185$입니다.

<div class="sub-item">

이력 고리의 폭은 $2|h_c|\approx0.37$이고, 실습에서 격자로 잰 값이 $0.36$입니다. 이 분기는 갈퀴 분기가 아니라 안장–마디 분기입니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
</style>

- 평균장은 시행 분포를 곱 형태로 제한한 변분 계산입니다. 버리는 것은 연결 상관 하나입니다.

- 배위수가 무한대로 가면 정확해집니다. 저차원과 임계점 근처에서 가장 크게 틀리고, 언제나 질서를 과대평가합니다.

- 상전이는 자기무모순 방정식의 갈퀴 분기입니다. 안정한 고정점만 관측됩니다.

- 자기 일관성과 정확성은 다른 문제입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 A · 3주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">혼돈의 가장자리와 깊이 예산</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">신호 전파를 물리 언어로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질서 상과 혼돈 상</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상관 길이와 깊이 예산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이론의 적용 범위</span></p>
</div>
</div>

---
layout: prism
heading: 신호 전파를 물리 언어로 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 폭이 무한한 tanh 망에서 두 입력의 상관 $c^l$은 층을 따라 식 (43.8)을 따릅니다($q^\star$는 길이 재귀의 고정점):

$$
c^{l+1}=F(c^l)=\frac{\sigma_w^2\,\mathbb{E}[\phi(u_a)\phi(u_b)]+\sigma_b^2}{q^\star},\qquad \chi=F'(1)=\sigma_w^2\,\mathbb{E}_{z}\big[\phi'(\sqrt{q^\star}z)^2\big]
$$

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.82em;">

| 7.4절의 말 | 물리의 말 |
|---|---|
| 층 $l$ | 시간 |
| $c=1$에서의 기울기 $\chi$ | 고정점에서의 야코비안 |
| $\log\chi$ | 리아푸노프 지수 |
| $\xi=-1/\log\chi$ (식 43.9) | 상관 길이 |

</div>

- 정의를 옮겨 적은 것이므로 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>입니다. 새 계산은 없습니다.

---
layout: prism
heading: 신호 전파를 물리 언어로 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 40rem;" />

- 대각선과의 교점이 고정점이고 $c=1$에서의 기울기 $\chi$가 그 안정성을 정합니다. 가장자리에서 두 곡선이 접하며 상관 길이가 발산합니다(그림 43.6).

<div class="sub-item">

$\xi\sim|t|^{-\nu}$(42.2.1항)와 같은 모양입니다. $|t|$의 자리를 $|\chi-1|$이 대신합니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신호 전파를 물리 언어로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">질서 상과 혼돈 상</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상관 길이와 깊이 예산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이론의 적용 범위</span></p>
</div>
</div>

---
layout: prism
heading: 질서 상과 혼돈 상
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 두 상 모두 깊은 층에서 입력을 구분하지 못합니다. 구분하지 못하는 방식이 반대입니다.

<div class="sub-item">

[질서 상]{.hl}($\chi<1$): 모든 입력이 같아집니다($c\to1$). 마지막 층의 표현이 입력과 무관해집니다.

</div>

<div class="sub-item">

[혼돈 상]{.hl}($\chi>1$): 가까운 입력조차 무관해집니다($c\to c^\star<1$). 표현이 입력의 미세한 차이에 지배됩니다.

</div>

- 실습: $\sigma_b=0.05$에서 임계 $\sigma_w=1.1225$입니다. $\sigma_w=0.8$, $1.1225$, $1.5$의 $\log\chi$는 $-0.460$, $0$, $+0.128$이고 부호가 상을 정합니다.

- 혼돈 상에서는 $c=1$이 반발점이므로 $-1/\log\chi$가 음수가 되어 뜻이 없습니다. 끌개 $c^\star$에서의 수렴 속도로 다시 정의해야 합니다.

- 무한 폭 예측은 유한 폭에서 잘 맞고, 차이는 폭의 멱으로 줄어듭니다(기울기 $-0.41$).

---
layout: prism
heading: "플레이그라운드: 상관 사상과 혼돈의 가장자리"
---

<ChaosEdgePlay />

---
layout: prism
heading: "실험: 초기화에서 상관 길이 계산하기"
---

<PyRunner>

```python
import numpy as np
z = np.linspace(-8, 8, 2001); w = np.exp(-z**2 / 2); w /= w.sum()   # 표준정규 측도
def edge(sw, sb):
    q = 1.0
    for _ in range(2000):                                 # 길이 재귀의 고정점 q*
        q = sw**2 * (w * np.tanh(np.sqrt(q) * z)**2).sum() + sb**2
    chi = sw**2 * (w * (1 - np.tanh(np.sqrt(q) * z)**2)**2).sum()   # 식 (43.8)
    return q, chi
for sw in [0.8, 1.0, 1.1225, 1.5]:
    q, chi = edge(sw, 0.05)
    xi = f"{-1 / np.log(chi):8.1f}" if chi < 0.9999 else "       -"
    print(f"sigma_w = {sw:.4f}   q* = {q:.4f}   chi = {chi:.4f}   log chi = {np.log(chi):+.3f}   xi = {xi}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신호 전파를 물리 언어로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질서 상과 혼돈 상</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">상관 길이와 깊이 예산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이론의 적용 범위</span></p>
</div>
</div>

---
layout: prism
heading: 상관 길이와 깊이 예산 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 30rem;" />

- 두 입력의 상관 차이 $\epsilon^l$이 $e^{-l/\xi}$로 줄어듭니다. 식 (43.10): $L_{\max}\approx c\,\xi(\sigma_w,\sigma_b)$, $c=O(1)$. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

- $\xi$는 데이터 없이 $(\sigma_w,\sigma_b)$만으로 계산됩니다. 상수 $c$는 이론에 없으므로 이론이 주는 것은 두 설정 사이의 비교입니다.

---
layout: prism
heading: 상관 길이와 깊이 예산 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 학습에는 순전파에서 표현이 입력을 구분하는 것과 역전파에서 기울기가 앞쪽 층에 도달하는 것이 모두 필요합니다.

- (명제 43.4.1) 가중치가 독립 등방 가우시안이고 활성이 원소별이면 두 감쇠율이 모두 $\sigma_w^2\,\mathbb{E}[\phi'(\sqrt{q^\star}z)^2]$로 일치합니다.

<div class="sub-item">

잔차 항을 넣거나 층마다 규격을 다르게 두면 둘이 갈라집니다. 두 눈금이 같다고 가정하지 말고 확인합니다.

</div>

- 알고리즘 43.1: 목표 상관 길이 $\xi_{\mathrm{target}}$을 정하고, $\chi(\sigma_w,\sigma_b)$를 구적으로 계산한 뒤, $\xi=-1/\log\chi$가 목표가 되는 $\sigma_w$를 이분법으로 찾습니다.

<div class="sub-item">

이론이 처방을 내놓는 드문 사례입니다. 초기화를 고르는 일이 깊이 예산을 고르는 일이 됩니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">신호 전파를 물리 언어로</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질서 상과 혼돈 상</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">상관 길이와 깊이 예산</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">이론의 적용 범위</span></p>
</div>
</div>

---
layout: prism
heading: 이론의 적용 범위 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- "학습 실패"를 두 가지로 정의해 따로 잽니다: 무작위 표현 위의 선형 프로브(표현이 정보를 유지하는가), 고정 예산 안의 학습 정확도(최적화가 성공하는가).

- 실습(43.4.5항):

<div class="sub-item">

순전파와 역전파의 $\xi$는 로그 상관이 $+0.942$로 대각선 위에 놓입니다.

</div>

<div class="sub-item">

프로브로 잰 깊이는 $\xi$와 함께 늘지만 비례하지는 않습니다. 적합 상수는 $c=0.582$이고 점마다의 비는 $0.38$에서 $11.57$까지 흩어집니다.

</div>

<div class="sub-item">

통째로 학습시키면 끊기는 깊이가 $32$–$64$ 사이에 몰립니다. 같은 $\xi$에서 폭, 학습 예산, 과제 난이도를 바꾸면 결과가 움직입니다.

</div>

- 이론이 예측하는 양과 잰 양이 다르면 이론을 잘못 채점합니다.

---
layout: prism
heading: 이론의 적용 범위 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 이 이론이 지지하는 문장: 폭이 충분히 크고 정규화와 잔차가 없는 tanh 망에서, 다른 조건을 고정한 채 $(\sigma_w,\sigma_b)$만 바꾸면, 깊은 층의 표현이 입력 구분을 유지하는 최대 깊이가 $\xi$와 함께 단조 증가합니다.

<div class="sub-item">

비례 관계와 그 상수는 이론이 보장하지 않습니다. "학습 가능"을 덧붙이려면 최적화가 병목이 아니라는 가정이 더 필요합니다.

</div>

- 초기화 시점의 성질입니다. 학습이 시작되면 가중치의 독립성이 깨집니다.

- 현대 아키텍처는 네 전제(무한 폭, 정규화 없음, 잔차 없음, 초기화 시점)를 모두 어깁니다. 잔차망은 이 이론이 지적한 문제를 구조로 우회합니다.

- "혼돈의 가장자리에서 계산이 최적이다"는 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다. 과제 의존과 "최적"의 정의 등을 밝히지 않으면 좁은 결과가 보편 원리로 승격됩니다.

---
layout: prism
heading: "연습: 상관 길이와 반증 가능성"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- $\sigma_b=0.05$인 tanh 망입니다.

- (a) $\sigma_w=0.8$에서 $\log\chi=-0.460$입니다. 상관 길이 $\xi$를 구하세요.

- (b) $\chi=0.99$가 되도록 초기화하면 $\xi$는 얼마입니까? (a)와 비교하면 깊이 예산이 몇 배입니까?

- (c&#41; "깊은 망은 학습이 어렵다"는 왜 반증 가능한 진술이 아닙니까?

- (d) "$L>c\,\xi$이면 학습이 실패한다"에서 $c$를 $\sigma_w$마다 따로 고르는 것을 허용하면 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 상관 길이와 반증 가능성"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) $\xi=-1/\log\chi=1/0.460\approx2.2$층입니다.

- (b) $\log0.99\approx-0.01005$이므로 $\xi\approx99.5$층입니다. 같은 $c$라면 깊이 예산이 약 46배입니다.

- (c&#41; "깊은"과 "어렵다"가 정해져 있지 않아, 어떤 결과가 나와도 진술과 어긋나지 않습니다.

- (d) 어떤 결과에도 맞는 $c$를 사후에 고를 수 있으므로 진술이 반증 불가능해집니다. 하나의 $c$가 모든 점에서 통해야 합니다.

<div class="sub-item">

실습에서 하나의 $c$는 통하지 않았습니다. 점마다의 비가 30배 흩어졌고, 그래서 책은 주장을 "$\xi$와 함께 단조 증가한다"로 좁혔습니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 신호 전파의 계산(7.4절)에 물리의 이름표를 붙였습니다. $\log\chi$는 리아푸노프 지수이고 $\xi=-1/\log\chi$는 상관 길이입니다.

- 질서 상과 혼돈 상은 반대 방향으로 실패합니다. $\chi=1$에서 상관 길이가 발산합니다.

- 평균장 신호 전파 ↔ 깊이 예산은 <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>입니다. 조건은 무한 폭과 초기화 시점이고, 지지되는 것은 단조 관계까지입니다.

- 강의 뒤 읽기: 43.1–43.4절.

- 다음 주: 캐비티 방법과 근사 메시지 전달, 동역학적 평균장 이론, 평균장이 틀리는 경우(43.5–43.7절), 마르첸코–파스투르 법칙(44.1–44.3절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
