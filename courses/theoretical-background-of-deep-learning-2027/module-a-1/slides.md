---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module A1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 A · 1주차: 최대엔트로피와 이징 모델</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A1</span> <span class="text-gray-900 dark:text-gray-100">최대엔트로피 · 이징 모델</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A2</span> <span style="color:#9aa0a6;">볼츠만 학습 · 스핀 유리 · 홉필드 망</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A3</span> <span style="color:#9aa0a6;">평균장 · 혼돈의 가장자리</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최대엔트로피 원리 (41.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지수족이 나오는 필연 (41.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최대우도와의 쌍대성 (41.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제약이 만족되지 않을 때 (41.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이징 모델과 전달 행렬 (42.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">차원과 상전이 (42.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임계 지수와 보편성 (42.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">유한 크기 스케일링 (42.2절)</p>
  </div>
</div>

---
layout: prism
heading: "모듈 A의 규율: 대응에 등급을 붙인다"
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 7부는 통계물리의 언어로 딥러닝을 다시 읽습니다. 모든 대응에 등급을 붙입니다.

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.82em;">

| 등급 | 뜻 | 예 |
|---|---|---|
| <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> | 수학적으로 같은 것 | 최대엔트로피 ↔ 지수족, 현대 홉필드 ↔ 어텐션 |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | 명시된 가정 아래 유도된 것 | 평균장 신호 전파 ↔ 깊이 예산, SGD ↔ 랑주뱅 방정식 |
| <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span> | 형식이 닮았으나 검증되지 않은 것 | 손실 지형 ↔ 스핀 유리, 창발 ↔ 상전이 |

</div>

- 등급은 개념이 아니라 문장에 붙습니다. 등급은 조건과 함께여야 뜻을 갖습니다.

- 먼저 필요한 본 과정: 9회(7.3–7.4절), 29회(40장, 45.1–45.3절).

---
layout: prism
heading: "복습: 40장에서 가져오는 것"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 에너지 $E(x)$와 온도 $T=1/\beta$가 주어지면 볼츠만 분포 $p(x)\propto e^{-\beta E(x)}$와 분배함수 $Z$가 정해집니다.

- 자유 에너지는 에너지와 엔트로피의 절충입니다: $F=\langle E\rangle-TS=-T\log Z$.

- 자유 에너지 ↔ 음의 로그 증거, 깁스–보고류보프 부등식 ↔ ELBO는 모두 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> 등급입니다(40.3–40.4절).

<div class="sub-item">

40장과 41장은 어떤 에너지인지를 묻지 않습니다. 42장에서 에너지를 하나 고정합니다.

</div>

- 이번 주의 물음: 볼츠만 분포의 꼴은 어디서 오고, 그 꼴에 에너지를 하나 넣으면 무엇이 나옵니까?

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- "아는 것만 반영하고 나머지는 최대한 열어 둔다"를 무엇으로 잽니까?

- 지수족은 편의로 고른 분포족입니까, 강제된 형태입니까?

- 최대엔트로피 적합이 수렴하지 않을 때 가장 먼저 확인할 것은 무엇입니까?

- 이웃끼리만 상호작용하는 모델에서 전역 질서가 생기는 조건은 무엇입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최대엔트로피 원리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지수족이 나오는 필연</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대우도와의 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약이 만족되지 않을 때</span></p>
</div>
</div>

---
layout: prism
heading: 최대엔트로피 원리 (1/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정의 41.1.1) 통계량 $f_1,\dots,f_K$와 목푯값 $b$가 주어질 때, 식 (41.1):

$$
p^\star=\arg\max_{p}\ H(p)\ \ \text{s.t.}\ \ \sum_xp(x)=1,\ \mathbb{E}_p[f_k]=b_k
$$

- (정리 41.1.1) 실현 가능하면 해는 유일하고

$$
p^\star(x)=\frac{q_0(x)}{Z(\lambda)}\exp\Bigl(\sum_{k=1}^{K}\lambda_kf_k(x)\Bigr)
$$

<div class="sub-item">

$q_0$는 기준 측도이고, $\lambda$는 제약이 성립하도록 정해집니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch41-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: 최대엔트로피 원리 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 라그랑주 함수를 $p(x)$로 미분해 $0$으로 둡니다:

$$
-\log\frac{p(x)}{q_0(x)}-1+\lambda_0+\sum_k\lambda_kf_k(x)=0\ \Rightarrow\ p(x)\propto q_0(x)\,e^{\lambda^{\top}f(x)}
$$

- $K=1$, $f_1=-E$이면 정준 앙상블입니다. 식 (41.7): $\lambda_1=\beta=1/T$.

<div class="sub-item">

온도는 에너지 제약에 붙은 라그랑주 승수의 역수입니다.

</div>

- 로그 분배함수의 미분이 적률을 줍니다. 식 (41.8):

$$
\frac{\partial\log Z}{\partial\lambda_k}=\mathbb{E}_{p_\lambda}[f_k], \qquad \frac{\partial^2\log Z}{\partial\lambda_j\partial\lambda_k}=\operatorname{Cov}_{p_\lambda}(f_j,f_k)
$$

<div class="sub-item">

첫 식이 곧 제약입니다. 둘째 식이 뒤에서 볼록성이 됩니다.

</div>

---
layout: prism
heading: 최대엔트로피 원리 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 통계량을 대입하면 익숙한 분포가 나옵니다. 평균과 분산을 제약하면 식 (41.9)–(41.10):

$$
p(x)\propto\exp\bigl(\lambda_1x+\lambda_2x^2\bigr),\qquad \lambda_1=\frac{\mu}{\sigma^2},\ \ \lambda_2=-\frac{1}{2\sigma^2}
$$

- 연속 변수의 미분 엔트로피는 좌표 변환에 불변이 아닙니다. 식 (41.11):

$$
H_u(p_u)=H_x(p_x)+\mathbb{E}\bigl[\log|g'(x)|\bigr]
$$

<div class="sub-item">

그래서 기준 측도 $q_0$를 명시하고 $-\operatorname{KL}(p\,\|\,q_0)$를 최대화합니다.

</div>

- 원리가 답하지 않는 것은 둘입니다: 어떤 통계량을 제약으로 삼는가, 어떤 기준 측도를 쓰는가.

<div class="sub-item">

가우시안이 나오는 것은 평균과 분산을 제약으로 골랐기 때문입니다. 귀납 편향(1.4.2항)이 들어가는 자리가 이 둘입니다.

</div>

---
layout: prism
heading: "플레이그라운드: 주사위의 최대엔트로피 분포"
---

<MaxEntDice />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대엔트로피 원리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지수족이 나오는 필연</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대우도와의 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약이 만족되지 않을 때</span></p>
</div>
</div>

---
layout: prism
heading: 지수족이 나오는 필연 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (정의 41.2.1) [지수족(exponential family)]{.hl}은 식 (41.12)의 분포족이며 $A$가 로그 분배함수입니다:

$$
p_\lambda(x)=q_0(x)\exp\bigl(\lambda^{\top}f(x)-A(\lambda)\bigr), \qquad A(\lambda)=\log\sum_xq_0(x)e^{\lambda^{\top}f(x)}
$$

- (정리 41.2.1) 최대엔트로피 해는 통계량 $f$를 갖는 지수족의 원소이고, 역으로 지수족의 원소는 $b=\mathbb{E}_{p_\lambda}[f]$를 목표로 하는 최대엔트로피 문제의 해입니다. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>

<div class="sub-item">

지수족은 "기댓값 몇 개만 안다"는 상황이 강제하는 유일한 형태입니다.

</div>

- 표본의 우도는 $\bar f=\tfrac1n\sum_if(x_i)$를 통해서만 $\lambda$에 의존합니다. 식 (41.14).

<div class="sub-item">

충분통계량을 고르는 것과 제약을 고르는 것은 같은 선택입니다.

</div>

---
layout: prism
heading: 지수족이 나오는 필연 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 음의 로그우도가 손실입니다. 식 (41.15): $-\log p_\lambda(x)=A(\lambda)-\lambda^{\top}f(x)-\log q_0(x)$.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.76em;">

| 지지집합 | 제약 | 기준 측도 | 분포 | 손실 |
|---|---|---|---|---|
| $[0,\infty)$ | $\mathbb{E}[x]$ | 르베그 | 지수 | $x/\mu+\log\mu$ |
| $\mathbb{R}$ | $\mathbb{E}[x],\mathbb{E}[x^2]$ | 르베그 | 가우시안 | 제곱오차 |
| $\{0,1\}$ | $\mathbb{E}[x]$ | 세는 측도 | 베르누이 | 이항 교차엔트로피 |
| $\{1,\dots,K\}$ | 범주별 도수 | 세는 측도 | 범주 | 교차엔트로피 |
| $\{0,1,2,\dots\}$ | $\mathbb{E}[x]$ | $1/x!$ | 푸아송 | $\mu-x\log\mu$ |

</div>

- "어떤 손실을 쓸 것인가"는 "데이터의 어떤 통계량을 믿을 것인가"와 같은 질문입니다(표 41.1).

<div class="sub-item">

지지집합이 파라미터에 의존하는 분포, 혼합분포, 일부 무거운 꼬리 분포는 지수족이 아닙니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대엔트로피 원리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지수족이 나오는 필연</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최대우도와의 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제약이 만족되지 않을 때</span></p>
</div>
</div>

---
layout: prism
heading: 최대우도와의 쌍대성 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (정리 41.3.1) 식 (41.1)의 라그랑주 쌍대는 볼록 문제입니다. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>

$$
\min_{\lambda\in\mathbb{R}^K}\ g(\lambda)\triangleq A(\lambda)-\lambda^{\top}b
$$

<div class="sub-item">

$b$를 경험 평균 $\bar f$로 두면 지수족의 음의 로그우도 최소화와 같습니다.

</div>

- 기울기와 헤시안. 식 (41.19), (41.21):

$$
\nabla g=\mathbb{E}_{p_\lambda}[f]-b,\qquad \nabla^2g=\operatorname{Cov}_{p_\lambda}(f)\succeq0
$$

- 최대우도의 정지 조건이 최대엔트로피의 제약입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch41-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: 최대우도와의 쌍대성 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 경사하강의 갱신은 모델 기댓값과 목표의 차입니다. 식 (41.20): $\lambda\leftarrow\lambda-\eta\bigl(\mathbb{E}_{p_\lambda}[f]-b\bigr)$.

<div class="sub-item">

에너지 기반 모델 학습(29.5절)과 볼츠만 학습(42.3절)에서 같은 형태가 다시 나옵니다.

</div>

- 볼록성의 귀결: 국소 최솟값이 전역 최솟값이고, 강볼록성은 통계량의 선형독립과 같으며, 곡률이 작은 방향이 추정하기 어려운 방향입니다.

- 원문제는 확률 $n$개를, 쌍대문제는 승수 $K$개를 움직입니다.

<div class="sub-item">

상태 60개, 통계량 3개인 실습에서 원문제는 $131.6$ ms, 쌍대문제는 $2.0$ ms였고 두 해의 최대 차이는 $1.6\times10^{-9}$였습니다(41.3.5항).

</div>

- 상태 공간이 지수적으로 크면 쌍대문제도 $\log Z$의 계산에서 막힙니다.

---
layout: prism
heading: "실험: 쌍대 문제를 경사하강으로 풀기"
---

<PyRunner>

```python
import numpy as np
x = np.arange(1, 7)          # 주사위 눈, 통계량 f(x) = x
b, lam = 4.5, 0.0            # 목표 평균, 승수의 초깃값
for it in range(200):
    p = np.exp(lam * x); p /= p.sum()      # 지수족 분포 p_lambda
    grad = (p * x).sum() - b               # 식 (41.19): 모델 기댓값 - 목표
    lam -= 0.5 * grad                      # 식 (41.20)
print("승수 lambda =", round(lam, 4), "  남은 기울기 =", f"{grad:.1e}")
print("분포 p =", np.round(p, 3).tolist())
print("엔트로피 =", round(-(p * np.log(p)).sum(), 4), "  (균등분포는", round(np.log(6), 4), ")")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대엔트로피 원리</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지수족이 나오는 필연</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대우도와의 쌍대성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제약이 만족되지 않을 때</span></p>
</div>
</div>

---
layout: prism
heading: 제약이 만족되지 않을 때 (1/2)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 실현 가능성은 기하의 문제입니다. 식 (41.24):

$$
\mathbb{E}_p[f]\in\mathrm{conv}\{f(x):x\in\mathcal{X}\}
$$

- (명제 41.4.1) $b$가 볼록 껍질 밖이면 $g$의 하한이 $-\infty$이고 경사하강은 $\lVert\lambda\rVert\to\infty$로 발산합니다.

<div class="sub-item">

목적함수가 아래로 유계가 아닙니다. 학습률이나 최적화기를 바꿔서 고칠 수 없습니다.

</div>

- 처방은 제약의 완화뿐입니다. 식 (41.26):

$$
\min_\lambda\ A(\lambda)-\lambda^{\top}b+\frac{1}{2\rho}\lVert\lambda\rVert^2
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch41-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: 제약이 만족되지 않을 때 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 경험 기댓값 $\bar f$는 특징 벡터의 볼록 결합이므로 언제나 실현 가능합니다. 유한 표본의 위험은 불가능해지는 것이 아니라 경계에 붙는 것입니다.

<div class="sub-item">

경계 근처에서는 $\operatorname{Cov}_{p_\lambda}(f)\to0$이어서 헤시안이 특이해지고 승수가 커집니다. 표본 10개에서 1000개로 늘리면 승수 노름의 95% 분위가 $9.40$에서 $3.43$으로 줄었습니다(41.4.5항).

</div>

- 수렴하지 않을 때의 진단 순서(알고리즘 41.2):

<div class="sub-item">

1단계: 선형계획으로 볼록 껍질 여유를 계산합니다. 최적화와 무관한 문제 설정의 성질입니다.

</div>

<div class="sub-item">

2단계: $\lVert\lambda_t\rVert$가 걸음에 비례해 자라고 기울기 노름이 상수로 남는지 봅니다.

</div>

- 문제 설정의 문제를 수렴 실패로 오진하지 않습니다. 딥러닝에서 손실이 내려가지 않을 때도 같은 순서가 쓰입니다.

---
layout: prism
heading: "연습: 쌍대성을 손으로 확인하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 상태가 $\{1,2,3\}$이고 제약이 평균 하나($f(x)=x$, $\mathbb{E}[x]=b$)이며 기준 측도는 세는 측도입니다.

- (a) $t=e^{\lambda}$로 두고 제약 $\mathbb{E}_{p_\lambda}[x]=b$를 $t$의 이차방정식으로 정리하세요.

- (b) $b=2$일 때 $\lambda$와 분포를 구하세요.

- (c&#41; $b=2.5$일 때 $\lambda$와 분포를 구하세요.

- (d) $b\to3$이면 $\lambda$는 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 쌍대성을 손으로 확인하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) $p_i\propto t^i$이므로 $\sum_i(i-b)t^i=0$입니다. $t$로 나누면 식 (41.23): $(3-b)t^2+(2-b)t+(1-b)=0$.

- (b) $t^2=1$에서 $t=1$, $\lambda=0$입니다. 분포는 균등합니다. 제약이 이미 만족되므로 승수가 켜지지 않습니다.

- (c&#41; $t^2-t-3=0$에서 $t=\tfrac{1+\sqrt{13}}{2}\approx2.303$, $\lambda=\log t\approx0.834$입니다. $p\approx(0.116,\ 0.268,\ 0.616)$이고 평균은 $2.5$입니다.

- (d) $(3-b)\to0$이므로 양의 근 $t\to\infty$, 곧 $\lambda\to\infty$입니다. 분포가 상태 $3$에 몰립니다.

<div class="sub-item">

$b$가 볼록 껍질 $[1,3]$의 경계에 닿으면 승수가 발산합니다. 41.4절의 내용입니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
</style>

- 제약 아래 엔트로피를 최대화하면 지수족이 나오고, 그 볼록 쌍대가 최대우도입니다. 둘 다 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> 등급입니다.

- 온도는 에너지 제약의 라그랑주 승수입니다. 손실을 고르는 것은 제약을 고르는 것입니다.

- 원리는 제약의 선택과 기준 측도의 선택에 답하지 않습니다. 편향은 사라지지 않고 그 둘로 옮겨 갑니다.

- 목표가 볼록 껍질 밖이면 승수가 발산합니다. 이것은 최적화의 문제가 아니라 문제 설정의 문제입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 A · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">이징 모델과 상전이</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">이징 모델과 전달 행렬</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원이 상전이를 결정한다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 지수와 보편성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한 크기 스케일링</span></p>
</div>
</div>

---
layout: prism
heading: 이징 모델과 전달 행렬 (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- (정의 42.1.1) 격자의 각 자리에 스핀 $s_i\in\{-1,+1\}$을 두고, 최근접 이웃 쌍 $\langle ij\rangle$에 대해 식 (42.1):

$$
E(s)=-J\sum_{\langle ij\rangle}s_is_j-h\sum_i s_i
$$

<div class="sub-item">

$J>0$이면 강자성입니다. 온도 $T=1/\beta$의 볼츠만 분포 $p(s)\propto e^{-\beta E(s)}$가 상태를 정합니다.

</div>

- 국소적 상호작용만으로 전역적 질서가 생깁니다. 그리고 그 일이 항상 일어나지는 않습니다.

- 이진 변수, 쌍 상호작용, 대칭이라는 세 조건 아래에서 쓸 수 있는 에너지는 이 형태뿐입니다. 이징 모델은 상호작용하는 이진 변수의 최소 모델입니다.

---
layout: prism
heading: 이징 모델과 전달 행렬 (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 40rem;" />

- 볼츠만 기계와 마르코프 확률장은 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>, 홉필드 망과 조합 최적화는 <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>, 손실 지형과의 대응은 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다(그림 42.2).

---
layout: prism
heading: 이징 모델과 전달 행렬 (3/4)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 주기 경계의 1차원 사슬에서 분배함수는 [전달 행렬(transfer matrix)]{.hl}의 거듭제곱의 대각합입니다: $Z=\operatorname{Tr}T^L=\lambda_+^L+\lambda_-^L$.

- (정리 42.1.1) 자리당 자유 에너지는 $f=-\beta^{-1}\log\lambda_+$이고

$$
\lambda_\pm=e^{\beta J}\cosh\beta h \pm\sqrt{e^{2\beta J}\sinh^2\beta h+e^{-2\beta J}}
$$

<div class="sub-item">

$f$가 모든 $\beta\in(0,\infty)$에서 해석적이므로 $T>0$에서 상전이가 없습니다.

</div>

- 2차원 $L\times L$ 격자에서는 전달 행렬이 $2^L\times2^L$이 됩니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: 이징 모델과 전달 행렬 (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- $h=0$이면 $T=e^{\beta J}I+e^{-\beta J}\sigma_x$이므로 고윳값은 $\lambda_+=2\cosh\beta J$, $\lambda_-=2\sinh\beta J$입니다.

- 자유 에너지와 자리당 에너지:

$$
f=-\frac1\beta\log(2\cosh\beta J),\qquad e=\frac{\partial(\beta f)}{\partial\beta}=-J\tanh\beta J
$$

- 고윳값의 비가 상관 함수의 감쇠율입니다:

$$
\frac{\lambda_-}{\lambda_+}=\tanh\beta J,\qquad \xi=-\frac{1}{\log\tanh\beta J}
$$

<div class="sub-item">

$T\to0$에서 $\xi\to\infty$이지만 유한한 $T$에서는 언제나 유한합니다. 떨어진 두 스핀이 서로를 모르면 전역 질서가 생길 수 없습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이징 모델과 전달 행렬</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">차원이 상전이를 결정한다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 지수와 보편성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한 크기 스케일링</span></p>
</div>
</div>

---
layout: prism
heading: 차원이 상전이를 결정한다 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 2차원 정사각 격자($h=0$)의 자유 에너지는 온사거가 폐형식으로 구했습니다. 임계 온도는 식 (42.5):

$$
T_c=\frac{2J}{\log(1+\sqrt2)}\approx 2.269185\,J
$$

- $T<T_c$에서 자발 자화는 식 (42.6):

$$
m(T)=\Big[1-\sinh^{-4}(2\beta J)\Big]^{1/8}
$$

<div class="sub-item">

지수 $1/8$이 임계 지수 $\beta_{\mathrm{c}}$입니다. 지수가 이렇게 정확히 알려진 상호작용 모델은 드뭅니다.

</div>

- 참값을 아는 문제로 절차를 채점하는 것이 42장의 방법입니다. 딥러닝에는 그런 시험대가 거의 없습니다.

---
layout: prism
heading: 차원이 상전이를 결정한다 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 31rem;" />

- [도메인 벽 논증]{.hl}: 계를 반으로 가르는 벽의 비용은 식 (42.7) $\Delta E=2J\,L^{d-1}$입니다. 1차원에서는 벽을 놓을 자리가 $L$개이므로 $\Delta F=2J-T\log L$이고, 큰 $L$에서는 어떤 $T>0$에서도 음수입니다.

- 2차원에서는 벽의 비용이 $L$에 비례해 자라므로 낮은 온도에서 엔트로피가 이기지 못합니다.

---
layout: prism
heading: "플레이그라운드: 2차원 이징 모델"
---

<IsingPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이징 모델과 전달 행렬</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원이 상전이를 결정한다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임계 지수와 보편성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유한 크기 스케일링</span></p>
</div>
</div>

---
layout: prism
heading: 임계 지수와 보편성 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정의 42.2.1) 환산 온도 $t=(T-T_c)/T_c$에 대해 식 (42.8):

$$
m\sim|t|^{\beta_{\mathrm{c}}},\ \ \chi\sim|t|^{-\gamma},\ \ \xi\sim|t|^{-\nu},\ \ c\sim|t|^{-\alpha}
$$

- 근본적인 것은 상관 길이 $\xi$입니다. $\xi$가 발산하면 길이 눈금이 없어지고, 눈금이 없으면 남는 함수 형태는 멱법칙뿐입니다.

- 2차원 이징: $\beta_{\mathrm{c}}=\tfrac18$, $\gamma=\tfrac74$, $\nu=1$, $\alpha=0$ (로그 발산).

<div class="sub-item">

스케일링 관계 $\alpha+2\beta_{\mathrm{c}}+\gamma=2$를 만족합니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: 임계 지수와 보편성 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- (정의 42.2.2) 같은 임계 지수 집합을 갖는 계들의 모임이 [보편성 부류(universality class)]{.hl}입니다. 부류는 공간 차원, 질서 변수의 성분 수, 상호작용의 도달 거리만으로 정해집니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.78em;">

| 부류 | $\beta_{\mathrm{c}}$ | $\gamma$ | $\nu$ | 비고 |
|---|---|---|---|---|
| 2차원 이징 | $1/8$ | $7/4$ | $1$ | 온사거 (엄밀) |
| 3차원 이징 | $0.3265$ | $1.2372$ | $0.6300$ | 등각 부트스트랩 |
| 평균장 | $1/2$ | $1$ | $1/2$ | $d>4$에서 정확 |
| 2차원 퍼콜레이션 | $5/36$ | $43/18$ | $4/3$ | 다른 부류 |
| 딥러닝의 "상전이" | — | — | — | <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span> |

</div>

- 보편성은 임계점에서만 성립합니다. $T_c$의 값은 미시 세부에 민감하고, 발산하는 방식만 같습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이징 모델과 전달 행렬</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">차원이 상전이를 결정한다</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계 지수와 보편성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">유한 크기 스케일링</span></p>
</div>
</div>

---
layout: prism
heading: 유한 크기 스케일링 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 유한한 $L$에서 $Z_L$은 $\beta$의 해석 함수입니다. 유한한 시뮬레이션에는 엄밀한 의미의 상전이가 없습니다.

<div class="sub-item">

봉우리는 둥글고, 위치가 $T_c$가 아니며, 관측량마다 다른 곳에 있습니다.

</div>

- (명제 42.2.1) $A\sim|t|^{-\rho}$로 발산하는 관측량은 유한한 $L$에서 식 (42.10):

$$
A(t,L)=L^{\rho/\nu}\,\Phi_A\big(tL^{1/\nu}\big)
$$

- 알고리즘 42.1의 세 방법: 빈더 누적률 $U=1-\langle m^4\rangle/(3\langle m^2\rangle^2)$의 교차점, 봉우리 위치의 외삽, 임계점에서의 로그–로그 기울기.

<div class="sub-item">

표집기를 먼저 고릅니다. 단일 스핀 갱신은 임계점에서 상관 시간이 $\tau\sim L^{z}$ ($z\approx2.17$)로 자랍니다. [임계 감속(critical slowing down)]{.hl}입니다.

</div>

---
layout: prism
heading: 유한 크기 스케일링 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 실습(42.2.5항): $L\in\{8,\dots,48\}$에서 로그–로그 기울기가 $-0.1205$와 $+1.7473$으로 이론값 $-\tfrac18$, $\tfrac74$에 맞습니다.

- 데이터 붕괴의 흩어짐을 $(\gamma/\nu,\ 1/\nu)$ 평면에서 훑으면 최소가 $(1.75,\ 1.35)$에 놓입니다.

<div class="sub-item">

"겹친다"는 것과 "지수가 정해진다"는 것은 다른 주장입니다. 같은 데이터에서 쓰는 격자만 바꿔도 $\gamma/\nu$가 $1.69$에서 $1.81$까지 움직입니다.

</div>

- 딥러닝에 보편성을 옮기려면 세 가지가 필요합니다: 열역학 극한, 서로 다른 구조에서의 지수 재현, 스케일링 함수의 일치. <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>

- 실무 규칙: 적합 구간을 밝히고, 구간을 바꿨을 때 지수가 얼마나 움직이는지 함께 보고합니다.

---
layout: prism
heading: "연습: 평균장 지수"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 평균장 근사에서 각 스핀은 유효장 $h_{\mathrm{eff}}=Jzm$을 느낍니다($z$는 배위수). 자기무모순 조건은 식 (42.11): $m=\tanh(\beta Jzm)$.

- (a) $m\neq0$인 해가 나타나는 조건과 $T_c$를 구하세요.

- (b) $T\to T_c^-$에서 $\tanh x\approx x-x^3/3$을 써서 $m$이 $|t|$의 몇 제곱으로 사라지는지 구하세요.

- (c&#41; 외부장을 넣은 $m=\tanh(\beta Jzm+\beta h)$에서 $T>T_c$의 감수율 $\chi=\partial m/\partial h$를 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 평균장 지수"
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- (a) 원점에서 우변의 기울기가 $1$을 넘어야 합니다. $\beta Jz>1$, 곧 $T_c=Jz$입니다.

- (b) $a=T_c/T$로 두면 $m\approx am-\tfrac13a^3m^3$이므로 $m^2\approx3(a-1)/a^3\approx3(1-T/T_c)$입니다. 따라서 $m\sim|t|^{1/2}$, $\beta_{\mathrm{c}}=\tfrac12$입니다.

- (c&#41; $m$이 작으므로 $m\approx\beta(Jzm+h)$입니다. $\chi=\dfrac{\beta}{1-\beta Jz}=\dfrac{1}{T-T_c}$, 곧 $\gamma=1$입니다.

<div class="sub-item">

2차원 이징의 $(\tfrac18,\tfrac74)$과 다릅니다. 평균장은 요동을 버리는데 임계점에서 지배적인 것이 요동입니다. 이웃 수가 많을수록 평균장이 정확해지고 $d>4$에서 정확히 맞습니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 1차원 이징에는 유한 온도 상전이가 없고 2차원에는 있습니다. 벽의 에너지 비용과 엔트로피 이득의 경쟁이 이를 정합니다.

- 임계점에서는 상관 길이가 발산하고 관측량이 멱법칙을 따릅니다. 지수는 보편성 부류가 정합니다.

- 유한한 계산에서 지수를 뽑으려면 유한 크기 스케일링이 필요하고, 지수 적합은 구간 선택에 민감합니다.

- 강의 뒤 읽기: 41장 전체, 42.1–42.2절. 문제 풀이는 7부 마무리의 자기 점검 열여섯 문항에서 고릅니다.

- 다음 주: 역이징 문제와 볼츠만 학습, 스핀 유리, 가드너 용량, 홉필드 망(42.3–42.7절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
