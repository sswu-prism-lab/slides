---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">2주차: 손실 함수의 기원</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span class="text-gray-900 dark:text-gray-100">손실 함수의 기원</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">경사 기반 최적화와 지형</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">자동미분과 초기화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">신호 전파, 정규화, 잔차</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">정칙화, 합성곱과 순환</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">어텐션과 트랜스포머</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">상태공간 모델과 그래프</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">최대우도와 음의 로그우도 (2.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제곱오차 (2.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">교차엔트로피와 소프트맥스 (2.3–2.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">KL, 교차엔트로피, 엔트로피 (2.5절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지수족과 정준 연결 (2.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">적정 채점 규칙 (2.7절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">MAP과 정칙화 항 (2.11절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 지난주(1.1절): 위험은 기대 손실 $R(f)=\mathbb{E}_{(x,y)\sim p}[\ell(f(x),y)]$이고, 경험적 위험은 그것을 표본 평균으로 바꾼 것이었습니다.

- 지난주(1.2절): 손실이 정해지면 베이즈 최적 예측기가 정해졌습니다. 제곱오차의 최적해는 조건부 평균이었습니다.

- 지난주(1.6절): 초과 위험은 근사 오차, 추정 오차, 최적화 오차로 나뉘었습니다.

<div class="sub-item">

지난주에는 손실 $\ell$을 주어진 것으로 두었습니다. 이번 주의 질문은 그 손실이 어디서 오는가입니다. 답은 데이터가 어떻게 생성되었다고 가정하는가입니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 최대우도 추정과 경험적 위험 최소화는 어떤 관계입니까?

- 제곱오차를 쓸 때 우리는 무엇을 가정하고 있습니까?

- 소프트맥스 교차엔트로피의 기울기는 왜 "예측 − 관측"이라는 단순한 꼴입니까?

- 교차엔트로피 손실은 왜 0으로 수렴하지 않아도 됩니까?

- 손실에 더하는 벌점항은 어디서 옵니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">최대우도와 음의 로그우도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제곱오차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">교차엔트로피와 소프트맥스</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KL, 교차엔트로피, 엔트로피</span></p>
</div>
</div>

---
layout: prism
heading: 최대우도와 음의 로그우도 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- [통계 모델(statistical model)]{.hl}은 밀도의 족 $\mathcal{P}=\{p_\theta:\theta\in\Theta\}$입니다. 관측 $D=(z_1,\ldots,z_n)$을 고정하고 $\theta$의 함수로 본 $L(\theta;D)\triangleq p_\theta(D)$가 [우도(likelihood)]{.hl}입니다.

- [최대우도 추정(MLE)]{.hl}: $\hat\theta\in\arg\max_\theta L(\theta;D)$. 독립항등분포 가정 아래 결합밀도가 곱으로 쪼개지므로

$$
\log L(\theta;D)=\sum_{i=1}^n\log p_\theta(z_i)
$$

- 지도 학습에서는 $\log q(x_i)$ 항이 $\theta$와 무관해 사라집니다. 입력 분포를 모델화하지 않아도 되는 이유입니다.

- [음의 로그우도(NLL)]{.hl} $\ell_\theta(z)\triangleq-\log p_\theta(z)$를 손실로 두면 $\hat R_n(\theta)=-\frac1n\log L(\theta;D)$입니다. MLE는 로그 손실에 대한 경험적 위험 최소화입니다.

<div class="sub-item">

곱이 아니라 합을 다루는 이유: 값이 너무 작아지지 않고, 기울기가 표본별로 쪼개져 미니배치 평균이 전체 기울기의 불편 추정량이 됩니다.

</div>

---
layout: prism
heading: 최대우도와 음의 로그우도 (2/3)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- [경험 분포(empirical distribution)]{.hl}는 관측점마다 질량 $1/n$을 둡니다: $\hat p(z)=\frac1n\sum_i\delta_{z_i}(z)$.

- [KL 발산]{.hl}: $\mathrm{KL}(p\|q)\triangleq\mathbb{E}_{z\sim p}\big[\log\frac{p(z)}{q(z)}\big]$.

- (정리 2.1.1) MLE는 경험 분포와 모델 사이의 KL을 최소화합니다:

$$
\mathrm{KL}(\hat p\|p_\theta)=-H(\hat p)-\frac1n\sum_{i=1}^n\log p_\theta(z_i)
$$

- 첫 항은 데이터만으로 정해집니다. 모델족이 충분히 유연하면 MLE의 목표는 데이터를 그대로 외우는 것입니다.

- 방향이 $\mathrm{KL}(\hat p\|p_\theta)$라서, 데이터가 있는 곳에서 모델이 작으면 크게 벌합니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 최대우도와 음의 로그우도 (3/3)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-fig-1-4b.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- [피셔 정보]{.hl} $I(\theta)$는 스코어 $\nabla_\theta\log p_\theta$의 공분산이자 로그우도의 기대 곡률입니다.

- 정칙 조건 아래: 일치성 $\hat\theta_n\to\theta^*$, 점근 정규성 $\sqrt n(\hat\theta_n-\theta^*)\to\mathcal{N}(0,I(\theta^*)^{-1})$, 크라메르–라오 하한. 모두 $n\to\infty$의 진술입니다.

- 유한 표본에서는 편향됩니다. 가우시안 분산의 MLE는 $\mathbb{E}[\hat\sigma^2]=\frac{n-1}{n}\sigma^2$입니다.

- MLE가 없을 수도 있습니다. 가우시안 혼합에서 성분 하나를 관측점에 얹고 폭을 줄이면 우도가 무한대로 갑니다. 식별 가능성 조건은 신경망에서 언제나 깨집니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대우도와 음의 로그우도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제곱오차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">교차엔트로피와 소프트맥스</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KL, 교차엔트로피, 엔트로피</span></p>
</div>
</div>

---
layout: prism
heading: 제곱오차 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (가정 2.2.1, 등분산 가우시안 잡음) $p_\theta(y|x)=\mathcal{N}(y;f_\theta(x),\sigma^2I_d)$, 곧 $y=f_\theta(x)+\varepsilon$이고 $\sigma^2$은 $x$에도 $\theta$에도 의존하지 않습니다.

- 음의 로그우도는 식 (2.2):

$$
-\log p_\theta(y|x)=\frac d2\log(2\pi\sigma^2)+\frac{1}{2\sigma^2}\|y-f_\theta(x)\|^2
$$

- 첫 항은 상수이고 둘째 항의 계수는 양의 상수이므로

$$
\arg\min_\theta\hat R_n(\theta)=\arg\min_\theta\frac1n\sum_{i=1}^n\|y_i-f_\theta(x_i)\|^2
$$

- 제곱오차를 쓰는 것은 등분산 가우시안 잡음을 가정하는 것입니다. 그래서 제곱오차가 조건부 평균을 겨냥합니다.
<div class="sub-item">

출력 좌표의 단위가 다르면 좌표마다 비중이 잔차 척도의 제곱에 비례합니다. 등분산 가정을 지키려면 출력을 표준화합니다.

</div>

---
layout: prism
heading: "제곱오차 (2/2): 이분산과 이상치"
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.1rem 0.7rem; }
</style>

- 분산도 $x$의 함수로 두면($d=1$) 표본별 NLL은 $\ell=\tfrac12\log\sigma_\theta^2(x)+\frac{(y-f_\theta(x))^2}{2\sigma_\theta^2(x)}+\text{상수}$입니다. $r=y-f$, $v=\sigma^2$로 쓰면

$$
\frac{\partial\ell}{\partial f}=-\frac rv,\qquad \frac{\partial\ell}{\partial v}=\frac{1}{2v}\Big(1-\frac{r^2}{v}\Big)
$$

- 분산의 고정점 $v=r^2$에서 $\partial\ell/\partial f=-1/r$입니다. 못 맞히는 표본일수록 고치려는 압력이 약해집니다.

- 관측 하나의 영향은 $\mathrm{IF}(z)\propto H^{-1}\nabla_\theta\ell(\hat\theta;z)$이고, $\psi(r)=\ell'(r)$이 그 모양을 정합니다(표 2.2).

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.8em;">

| 손실 | $\ell(r)$ | $\psi(r)$ | 한 관측의 영향 |
|---|---|---|---|
| 제곱오차 | $\tfrac12r^2$ | $r$ | 무한 |
| 절대오차 | $\lvert r\rvert$ | $\mathrm{sign}(r)$ | 유계 |
| 후버 | 이차 → 일차 | $\mathrm{clip}(r,-\delta,\delta)$ | 유계 |
| 이분산 NLL | $\log\lvert r\rvert$ | $1/r$ | 큰 잔차를 무시 |

</div>

---
layout: prism
heading: "플레이그라운드: 이상치 하나가 옮기는 추정치"
---

<OutlierPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대우도와 음의 로그우도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제곱오차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">교차엔트로피와 소프트맥스</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KL, 교차엔트로피, 엔트로피</span></p>
</div>
</div>

---
layout: prism
heading: 교차엔트로피 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (가정 2.3.1, 범주형) 모델이 $q(x)\in\Delta^{K-1}$를 내고 $\mathbb{P}(y=k|x)=q_k(x)$입니다. 한 표본에 정확히 한 클래스입니다.

- 한 표본의 NLL은 정답에 준 확률의 음의 로그이고, 원-핫 $\mathbf{y}$로 쓰면 [교차엔트로피(cross-entropy)]{.hl} $H(p,q)\triangleq-\sum_kp_k\log q_k$입니다. 식 (2.4):

$$
-\log q_y(x)=-\sum_{k=1}^Ky_k\log q_k(x)=H(\mathbf{y},q(x))
$$

- 베이즈 최적해: 조건부 위험이 $H(\eta(x),q)$이므로 $f^*(x)=\eta(x)$, $R^*=\mathbb{E}_x[H(\eta(x))]$입니다. 최적해는 클래스 하나가 아니라 조건부 분포 전체입니다.

- 그래서 교차엔트로피의 하한은 0이 아니라 조건부 엔트로피입니다.

---
layout: prism
heading: "교차엔트로피 (2/2): 로짓에 대한 기울기"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 로짓 $z$로 쓴 손실은 $\ell(z)=-z_c+\log S$, $S=\sum_je^{z_j}$이고 $c$가 정답입니다. 첫 항의 미분은 $-\mathbb{1}\{m=c\}=-y_m$, 둘째 항은 $\frac{1}{S}e^{z_m}=q_m$이므로

$$
\frac{\partial\ell}{\partial z_m}=q_m-y_m,\qquad \nabla_z\ell=q-\mathbf{y}
$$

- 정답 성분은 $q_c-1<0$이라 로짓을 올리고, 오답 성분은 $q_m>0$이라 내립니다. 성분의 합은 0입니다. 모든 로짓을 같은 양만큼 올리는 방향으로는 기울기가 없습니다.

- 다중 클래스(범주형, 소프트맥스)와 다중 레이블(독립 베르누이 $K$개, 시그모이드)은 구현 선택지가 아니라 서로 다른 확률 모델입니다.

- 구현: 소프트맥스를 계산한 뒤 로그를 취하지 않습니다. $\mathrm{LSE}(z)=m+\log\sum_je^{z_j-m}$로 로짓에서 곧바로 로그 확률을 계산합니다(정리 2.3.1). 지수가 표현 범위를 넘으면 뒤의 로그가 복구하지 못합니다.

---
layout: prism
heading: 소프트맥스와 온도 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 2.4.1) $\mathrm{softmax}(z+c\mathbf{1})=\mathrm{softmax}(z)$. 평행이동에 불변입니다.

- 야코비안: $\frac{\partial q_k}{\partial z_l}=\delta_{kl}q_k-q_kq_l$, 곧

$$
J=\mathrm{diag}(q)-qq^\top
$$

- 대각은 자기 확률을 올리는 효과, $-qq^\top$은 정규화를 통한 경쟁입니다.

- (정리 2.4.2) $J\mathbf{1}=q-q=0$이고 영공간은 정확히 $\mathrm{span}\{\mathbf{1}\}$, 계수는 $K-1$입니다. 불변성의 미분 형태입니다.

- $v^\top Jv=\mathrm{Var}_{k\sim q}[v_k]\geq0$. 이차형식이 $q$ 아래에서 $v$의 분산입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 78%;" />

</div>
</div>

---
layout: prism
heading: 소프트맥스와 온도 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-fig-4-4a.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 온도 소프트맥스 $q^{(T)}=\mathrm{softmax}(z/T)$: $T\to0^+$이면 최댓값에 몰리고($1-q_{\max}=O(e^{-\Delta/T})$), $T\to\infty$이면 균등분포로 갑니다($O(1/T)$).

- $\arg\max$는 $T$에 무관하고, 엔트로피는 $T$에 대해 단조 증가합니다(명제 2.4.3).

- 실습: 온도 60개에서 정확도가 완전히 같습니다. 엔트로피, NLL, 보정 오차는 크게 움직이고, NLL의 최소는 $T=1$이 아닙니다.

- 소프트맥스 출력은 확률이지만 보정된 확률은 아닙니다. 온도는 로짓의 크기만 건드리고 방향은 그대로 둡니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 온도가 바꾸는 것과 바꾸지 못하는 것"
---

<TemperaturePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">최대우도와 음의 로그우도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제곱오차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">교차엔트로피와 소프트맥스</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">KL, 교차엔트로피, 엔트로피</span></p>
</div>
</div>

---
layout: prism
heading: KL, 교차엔트로피, 엔트로피 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 세 양은 모두 $p$에 대한 기댓값이고 괄호 안만 다릅니다.

$$
H(p)=\mathbb{E}_{y\sim p}[-\log p_y],\quad H(p,q)=\mathbb{E}_{y\sim p}[-\log q_y],\quad \mathrm{KL}(p\|q)=\mathbb{E}_{y\sim p}\Big[\log\frac{p_y}{q_y}\Big]
$$

- (정리 2.5.1, 삼각 항등식) $H(p,q)=H(p)+\mathrm{KL}(p\|q)$. 로그의 비를 차로 쪼개면 끝입니다.

- 지도 학습에서 각 $x$마다 성립하므로 기댓값을 취하면

$$
\underbrace{\mathbb{E}_x[H(\eta(x),q_\theta(x))]}_{R(\theta)}=\underbrace{\mathbb{E}_x[H(\eta(x))]}_{R^*}+\mathbb{E}_x[\mathrm{KL}(\eta(x)\|q_\theta(x))]
$$

- 첫 항은 $\theta$와 무관합니다. 교차엔트로피 최소화와 KL 최소화는 같은 최적화 문제이고, 목적함수 값이 $R^*$만큼 어긋나 있을 뿐입니다.

<div class="sub-item">

지난주의 초과 위험 $R(\theta)-R^*$가 로그 손실에서는 정확히 기대 KL입니다.

</div>

---
layout: prism
heading: KL, 교차엔트로피, 엔트로피 (2/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 2.5.3, 깁스 부등식) $\mathrm{KL}(p\|q)\geq0$이고 등호는 $p=q$일 때만입니다. $\log t\leq t-1$로:

$$
-\mathrm{KL}(p\|q)=\sum_kp_k\log\frac{q_k}{p_k}\leq\sum_k(q_k-p_k)\leq0
$$

- 귀결: $H(p,q)\geq H(p)$, 그리고 $H(p)\leq\log K$.

- 두 가우시안의 KL. 식 (2.6):

$$
\log\frac{\sigma_2}{\sigma_1}+\frac{\sigma_1^2+(\mu_1-\mu_2)^2}{2\sigma_2^2}-\frac12
$$

- KL은 거리가 아닙니다. 대칭이 아니고 삼각부등식도 없습니다. $\mathrm{supp}(p)\not\subseteq\mathrm{supp}(q)$이면 무한대입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "실험: 기울기, 안정성, 삼각 항등식"
---

<PyRunner>

```python
import numpy as np
z = np.array([2.0, 1.0, 0.0]); y = np.array([1.0, 0.0, 0.0])
def loss(z): return -z[0] + np.log(np.exp(z).sum())                 # 정답이 첫 클래스
q = np.exp(z) / np.exp(z).sum(); eps = 1e-6
num = np.array([(loss(z + eps * np.eye(3)[m]) - loss(z - eps * np.eye(3)[m])) / (2 * eps) for m in range(3)])
print("q =", np.round(q, 4), " 손실 =", round(float(loss(z)), 4))
print("기울기 q - y    =", np.round(q - y, 4), " (합", round(float((q - y).sum()), 6), ")")
print("유한 차분       =", np.round(num, 4))
big = z + 1000.0
with np.errstate(over="ignore", invalid="ignore"):
    naive = np.log(np.exp(big) / np.exp(big).sum())
stable = big - (big.max() + np.log(np.exp(big - big.max()).sum()))
print("로짓에 1000을 더하면  순진한 구현:", naive, "  로그-합-지수:", np.round(stable, 4))
p, r = np.array([0.5, 0.5]), np.array([0.9, 0.1])
H, Hx, KL = -(p * np.log(p)).sum(), -(p * np.log(r)).sum(), (p * np.log(p / r)).sum()
print(f"H(p) = {H:.4f}, H(p,q) = {Hx:.4f}, KL = {KL:.4f},  H(p) + KL = {H + KL:.4f}")
kl = lambda m1, s1, m2, s2: np.log(s2 / s1) + (s1 ** 2 + (m1 - m2) ** 2) / (2 * s2 ** 2) - 0.5
print(f"KL(N(0,1) || N(0,10^2)) = {kl(0, 1, 0, 10):.3f},   KL(N(0,10^2) || N(0,1)) = {kl(0, 10, 0, 1):.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 손실을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 상수 하나를 적합합니다. 데이터가 $(2,3,4,5,6)$일 때와 마지막 값이 26으로 바뀌었을 때, 제곱오차의 해와 절대오차의 해를 각각 구하세요.

- (b) 로짓 $z=(2,1,0)$이고 정답이 첫 클래스입니다. 확률 $q$, 손실, 로짓에 대한 기울기를 구하세요. $e\approx2.718$, $e^2\approx7.389$, $\ln0.665\approx-0.408$입니다.

- (c&#41; $p=(0.5,0.5)$, $q=(0.9,0.1)$에 대해 $H(p)$, $H(p,q)$, $\mathrm{KL}(p\|q)$를 구하세요. $\ln2\approx0.693$, $\ln0.9\approx-0.105$, $\ln0.1\approx-2.303$입니다.

- (d) 표본 5개로 가우시안의 분산을 최대우도로 추정합니다. 기댓값은 참 분산의 몇 배입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손실을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 처음에는 평균과 중앙값이 모두 4입니다. 바뀐 뒤에는 제곱오차의 해(평균)가 8로 옮겨 가고 절대오차의 해(중앙값)는 4 그대로입니다.

- (b) $q=(7.389,2.718,1)/11.107=(0.665,0.245,0.090)$, 손실 $=-\ln0.665=0.408$, 기울기 $q-\mathbf{y}=(-0.335,0.245,0.090)$입니다. 합이 0입니다.

- (c&#41; $H(p)=0.693$, $H(p,q)=0.5\times0.105+0.5\times2.303=1.204$, $\mathrm{KL}=1.204-0.693=0.511$입니다. 삼각 항등식 그대로입니다.

- (d) $\frac{n-1}{n}=0.8$배입니다. 최대우도는 분산을 체계적으로 작게 봅니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 최대우도 추정은 로그 손실에 대한 경험적 위험 최소화이고, 경험 분포와 모델 사이의 KL 최소화입니다.

- 제곱오차는 등분산 가우시안 잡음에서, 교차엔트로피는 범주형 분포에서 나옵니다. 손실을 고르는 것은 잡음 모델을 고르는 것입니다.

- 소프트맥스 교차엔트로피의 기울기는 $q-\mathbf{y}$입니다. 온도는 확률의 모양을 바꾸고 순서는 바꾸지 못합니다.

- $H(p,q)=H(p)+\mathrm{KL}(p\|q)$. 교차엔트로피의 하한은 데이터의 엔트로피입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">지수족, 적정 채점 규칙, MAP과 정칙화</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지수족과 정준 연결</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적정 채점 규칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">MAP과 정칙화 항</span></p>
</div>
</div>

---
layout: prism
heading: 지수족과 정준 연결 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 가우시안에서 제곱오차가, 범주형에서 교차엔트로피가 나온 것은 우연이 아닙니다.

- (정의 2.6.1) [지수족(exponential family)]{.hl}:

$$
p(y|\eta)=h(y)\exp\big(\eta^\top T(y)-A(\eta)\big),\qquad A(\eta)=\log\int h(y)e^{\eta^\top T(y)}\,\mathrm{d}y
$$

- $\eta$는 자연 모수, $T(y)$는 충분통계량이고, $A$는 정규화 조건이 정합니다.

- 베르누이를 표준형으로 옮기면

$$
\mu^y(1-\mu)^{1-y}=\exp\Big(y\log\frac{\mu}{1-\mu}+\log(1-\mu)\Big)
$$

- 따라서 $\eta=\log\frac{\mu}{1-\mu}$(로짓), $T(y)=y$, $A(\eta)=\log(1+e^\eta)$이고 $\mu=\sigma(\eta)$입니다. 시그모이드는 고른 것이 아니라 나온 것입니다.
<div class="sub-item">

분산이 알려진 가우시안은 $\eta=\mu/\sigma^2$, $T(y)=y$, $A(\eta)=\sigma^2\eta^2/2$입니다.

</div>

---
layout: prism
heading: 지수족과 정준 연결 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (명제 2.6.1) $\nabla_\eta A(\eta)=\mathbb{E}[T(y)]$. $A=\log Z$이므로 $\nabla A=\nabla Z/Z$이고

$$
\nabla_\eta Z=\int h(y)\,T(y)\,e^{\eta^\top T(y)}\,\mathrm{d}y\ \Rightarrow\ \nabla_\eta A=\int T(y)\,p(y|\eta)\,\mathrm{d}y
$$

- (명제 2.6.2) 한 번 더 미분하면 $\nabla_\eta^2A(\eta)=\mathbb{E}[TT^\top]-\mathbb{E}[T]\mathbb{E}[T]^\top=\mathrm{Cov}[T(y)]$. 따라서 $A$는 볼록입니다.

- [평균 모수]{.hl} $\mu\triangleq\nabla A(\eta)$, [정준 연결 함수(canonical link)]{.hl} $g=(\nabla A)^{-1}$.

- (명제 2.6.3) 자연 모수를 직접 예측하고($\eta=w^\top x$) NLL을 목적으로 삼으면

$$
\nabla_wL=\big(\underbrace{\nabla A(\eta)}_{\text{예측}}-\underbrace{T(y)}_{\text{관측}}\big)\,x
$$

- $-\log p(y|\eta)=A(\eta)-\eta^\top T(y)-\log h(y)$를 $\eta$로 미분한 것입니다. A회차의 $q-\mathbf{y}$는 이 명제의 범주형 경우입니다.

---
layout: prism
heading: 지수족과 정준 연결 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.83em;">

| 분포 | 자연 모수 $\eta$ | 정준 연결 | 분산 함수 | 대응 손실 |
|---|---|---|---|---|
| 가우시안($\sigma^2$ 고정) | $\mu/\sigma^2$ | 항등 | $\sigma^2$ | 제곱오차 |
| 베르누이 | $\log\frac{\mu}{1-\mu}$ | 로짓 | $\mu(1-\mu)$ | 이진 교차엔트로피 |
| 범주형 | $\log\frac{q_k}{q_K}$ | 다항 로짓 | $\mathrm{diag}(q)-qq^\top$ | 교차엔트로피 |
| 푸아송 | $\log\lambda$ | 로그 | $\lambda$ | 푸아송 손실 |

</div>

- (표 2.6) 출력이 실수이면 항등, 확률이면 로짓, 양의 계수이면 로그입니다. 출력층의 마지막 비선형을 고르는 관행은 정준 연결의 선택입니다.

- 범주형의 분산 함수는 A회차의 소프트맥스 야코비안과 같습니다. $\nabla^2A=\mathrm{Cov}[T]$이기 때문입니다.

- (예제 2.6.1) 계수 데이터에 푸아송을 두면 $L(w)=\sum_i(e^{\eta_i}-y_i\eta_i+\log y_i!)$, $\nabla_wL=\sum_i(e^{\eta_i}-y_i)x_i$입니다. 예측 $e^\eta$가 구조적으로 양수입니다.

---
layout: prism
heading: "실험: 로그 분배 함수의 두 미분"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); h = 1e-4
sig = lambda e: 1 / (1 + np.exp(-e))
fams = {"베르누이": (lambda e: np.log1p(np.exp(e)), lambda e, n: (rng.random(n) < sig(e)).astype(float)),
        "푸아송":   (lambda e: np.exp(e),           lambda e, n: rng.poisson(np.exp(e), n).astype(float))}
print("분포       eta     A'(eta)   표본 평균    A''(eta)   표본 분산")
for name, (A, sample) in fams.items():
    for eta in [-1.0, 0.5, 1.5]:
        d1 = (A(eta + h) - A(eta - h)) / (2 * h)
        d2 = (A(eta + h) - 2 * A(eta) + A(eta - h)) / h ** 2
        ys = sample(eta, 400000)
        print(f"{name:<6s} {eta:6.1f}   {d1:8.4f}   {ys.mean():8.4f}   {d2:8.4f}   {ys.var():8.4f}")
X = rng.normal(size=(200, 3)); w_true = np.array([0.5, -0.3, 0.2])
y = rng.poisson(np.exp(X @ w_true)).astype(float)
nll = lambda w: np.sum(np.exp(X @ w) - y * (X @ w))                 # 푸아송 NLL (상수 제외)
w = np.zeros(3); grad = X.T @ (np.exp(X @ w) - y)                   # (예측 - 관측) x 특징
num = np.array([(nll(w + h * e) - nll(w - h * e)) / (2 * h) for e in np.eye(3)])
print("푸아송 회귀의 기울기 (예측 - 관측) x 특징:", np.round(grad, 3), "  유한 차분:", np.round(num, 3))
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지수족과 정준 연결</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">적정 채점 규칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">MAP과 정칙화 항</span></p>
</div>
</div>

---
layout: prism
heading: 적정 채점 규칙 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 관점을 뒤집습니다. 확률 예측 $q$를 채점하는 규칙 $S(q,y)$가 있을 때, 믿는 확률을 정직하게 보고하는 것이 최적이 되는 규칙은 무엇입니까.

- (정의 2.7.1) 참 분포가 $p$일 때의 기대 점수 $\bar S(q,p)\triangleq\mathbb{E}_{y\sim p}[S(q,y)]$에 대해, 모든 $p,q$에서 $\bar S(p,p)\leq\bar S(q,p)$이면 [적정(proper)]{.hl}, 등호가 $q=p$에서만 성립하면 [엄격 적정(strictly proper)]{.hl}입니다.

- (정리 2.7.1) 로그 점수 $-\log q_y$와 브라이어 점수 $\sum_k(q_k-\mathbb{1}[y=k])^2$는 엄격 적정입니다.

$$
\bar S_{\log}(q,p)-\bar S_{\log}(p,p)=\mathrm{KL}(p\|q),\qquad
\bar S_\mathrm{Br}(q,p)=\|q-p\|^2+\Big(1-\sum_kp_k^2\Big)
$$

- 규칙마다 "얼마나 틀렸는가"를 재는 자가 다릅니다. 로그는 KL, 브라이어는 제곱거리입니다.

- 정확도는 적정하지만 엄격 적정이 아닙니다. $p=(0.6,0.4)$일 때 $q=(0.99,0.01)$을 보고해도 기대 정확도는 똑같이 0.6입니다. 정확도로만 채점하면 과신이 공짜입니다.

---
layout: prism
heading: "적정 채점 규칙 (2/3): 머피 분해"
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정리 2.7.2) 예측값 $q^{(m)}$이 나온 사건들의 실제 양성 빈도를 $\pi_m$, 전체 양성률을 $\bar y$라 하면

$$
\mathbb{E}[S_\mathrm{Br}]=\underbrace{\mathbb{E}_m[(q^{(m)}-\pi_m)^2]}_{\text{신뢰도}}-\underbrace{\mathbb{E}_m[(\pi_m-\bar y)^2]}_{\text{해상도}}+\underbrace{\bar y(1-\bar y)}_{\text{불확실성}}
$$

- 불확실성은 데이터의 몫입니다. 신뢰도(보정 오차)는 말한 확률이 실제 빈도와 맞는가이고 작을수록 좋습니다. 해상도는 예측이 사례를 얼마나 갈라놓는가이고 클수록 좋습니다.

- 언제나 전체 양성률을 말하는 예측기는 완벽하게 보정되어 있고 해상도가 0입니다. 보정만으로는 좋은 예측이 아닙니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: "적정 채점 규칙 (3/3): 순위가 갈린다"
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-fig-7-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 같은 데이터 위의 네 예측기를 로그, 브라이어, 정확도로 채점하면 순위가 뒤바뀝니다. 로그가 1위로 꼽는 예측기가 정확도에서는 꼴찌입니다.

- 원인: 브라이어의 사례당 벌점은 2에서 포화하고 로그의 벌점은 한계가 없습니다. 과신형 예측기의 로그 총점 가운데 상위 1% 사례의 몫이 10%입니다.

- 적정 규칙으로 학습했다고 보정이 보장되지는 않습니다. 교차엔트로피로 학습한 신경망은 체계적으로 과신합니다. 원인은 규칙이 아니라 추정 쪽(과적합, 로짓 팽창)에 있습니다.

- 적정성은 손실 선택의 필요조건에 가깝습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 정직한 보고가 최적인가"
---

<ProperScorePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지수족과 정준 연결</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적정 채점 규칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">MAP과 정칙화 항</span></p>
</div>
</div>

---
layout: prism
heading: MAP과 정칙화 항 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- (명제 2.11.1) 사후분포를 최대화하는 [MAP 추정]{.hl}은 베이즈 정리와 로그의 단조성에서

$$
\hat\theta_\mathrm{MAP}=\arg\max_\theta p(\theta|\mathcal{D})=\arg\min_\theta\big[-\log p(\mathcal{D}|\theta)-\log p(\theta)\big]
$$

- 사전분포가 성분별 가우시안 $\mathcal{N}(0,\tau^2)$이면 벌점은 $\frac{1}{2\tau^2}\|\theta\|_2^2$(가중치 감쇠), 성분별 라플라스이면 $\ell_1$ 벌점입니다.

- L2 벌점은 "파라미터가 0 근방에 가우시안으로 있을 것"이라는 믿음이고, L1 벌점은 "대부분 0에 가깝고 가끔 클 것"이라는 뾰족한 믿음입니다.

- (예제 2.11.1) 선형 모델 $y=X\theta+\epsilon$, $\epsilon\sim\mathcal{N}(0,\sigma^2I)$에 가우시안 사전을 두면 능형 회귀의 폐형식입니다:

$$
\hat\theta_\mathrm{MAP}=(X^\top X+\lambda I)^{-1}X^\top y,\qquad \lambda=\sigma^2/\tau^2
$$

- 벌점의 세기는 잡음 분산과 사전 분산의 비입니다. 여기서는 MAP이 사후 평균과 같지만, 사후분포가 가우시안이라는 특수한 사정 덕분입니다.

---
layout: prism
heading: "MAP과 정칙화 항 (2/2): 두 가지 경고"
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch02-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 24rem;" />

- 첫째, MAP은 사후분포의 최빈값일 뿐이고 고차원에서 최빈값은 분포를 대표하지 않습니다. $d$차원 표준 가우시안의 밀도는 원점에서 최대이지만 반지름 $r$ 근방의 질량은 $\propto r^{d-1}e^{-r^2/2}$라서 $r\approx\sqrt d$에서 최대입니다. $d=100$이면 반지름 1의 공 안의 질량이 $1.8\times10^{-80}$ 규모입니다.

- 둘째, MAP은 재매개변수화에 불변이 아닙니다. 사후가 $\mathrm{Beta}(2,4)$이면 $\theta$의 최빈값은 $1/4$입니다. $\phi=\mathrm{logit}\,\theta$로 바꾸면 밀도가 $\propto\sigma(\phi)^2(1-\sigma(\phi))^4$이고 최빈값은 $\sigma(\hat\phi)=1/3$입니다. 같은 믿음, 다른 MAP입니다.

- 최대우도는 재매개변수화에 불변입니다. 밀도의 최댓값은 좌표의 부피 요소에 의존합니다.

---
layout: prism
heading: "연습: 지수족, 채점, 사전분포"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 베르누이의 $A(\eta)=\log(1+e^\eta)$를 한 번, 두 번 미분해 평균과 분산을 확인하세요.

- (b) 이진 문제에서 참 확률이 $p=0.7$입니다. $q=0.7$과 $q=0.9$를 보고할 때의 기대 로그 점수와 기대 브라이어 점수($2(q-y)^2$의 기댓값)를 구하세요. $\ln0.7\approx-0.357$, $\ln0.3\approx-1.204$, $\ln0.9\approx-0.105$, $\ln0.1\approx-2.303$입니다.

- (c&#41; 능형 회귀에서 잡음 분산이 1, 사전 분산이 4입니다. $\lambda$는 얼마입니까? 가중치 감쇠를 세게 건다는 것은 사전분포에 대해 무엇을 말합니까?

- (d) 사후분포가 $\mathrm{Beta}(2,4)$일 때 $\theta$ 좌표의 MAP과 로짓 좌표의 MAP(를 $\theta$로 되돌린 값)을 구하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 지수족, 채점, 사전분포"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $A'(\eta)=\frac{e^\eta}{1+e^\eta}=\sigma(\eta)=\mu$, $A''(\eta)=\sigma(\eta)(1-\sigma(\eta))=\mu(1-\mu)$입니다. 평균과 분산 그대로입니다.

- (b) 로그: $q=0.7$이면 $0.7\times0.357+0.3\times1.204=0.611$, $q=0.9$이면 $0.7\times0.105+0.3\times2.303=0.764$. 브라이어: $2(0.7\times0.09+0.3\times0.49)=0.42$와 $2(0.7\times0.01+0.3\times0.81)=0.50$. 두 규칙 모두 정직한 보고가 낫습니다.

- (c&#41; $\lambda=\sigma^2/\tau^2=0.25$입니다. 감쇠를 세게 거는 것은 사전 분산을 좁게, 곧 파라미터가 0 근처에 있다는 믿음을 강하게 두는 것입니다.

- (d) $\theta$ 좌표: $\frac{a-1}{a+b-2}=\frac14$. 로짓 좌표: $\sigma^2(1-\sigma)^4$의 최대는 $\sigma=\frac{2}{2+4}=\frac13$입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 지수족에서는 $\nabla A=\mathbb{E}[T]$, $\nabla^2A=\mathrm{Cov}[T]$이고, 정준 연결 아래 NLL의 기울기는 언제나 (예측 − 관측) × 특징입니다.

- 엄격 적정 규칙에서는 정직한 보고가 유일한 최적입니다. 정확도는 그렇지 않습니다. 적정 규칙으로 학습해도 보정은 따로 확인해야 합니다.

- 벌점항은 사전분포의 로그입니다. MAP은 고차원에서 분포를 대표하지 않고 좌표에 따라 달라집니다.

- 강의 뒤 읽기: 2.1–2.7절, 2.11절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

2.8–2.10절(레이블 평활과 포컬 손실, 강건 손실, 순위·대조 손실)과 2.12절(손실 선택의 지도)은 읽기로 넘깁니다.

</div>

- 다음 주(3–4장): 경사 기반 최적화와 지형. 수렴 보장, 모멘텀과 Adam, 배치 크기와 학습률, 볼록성 없는 지형을 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
