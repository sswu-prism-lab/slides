---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 15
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">15주차: 자유 에너지, 확률 과정, 불확실성</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">상태공간 모델과 그래프</span></p>
  </div>
  <div>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">표현과 자기지도 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">잠재변수와 변분 추론</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">점수 기반 모델과 확산</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">고전 이론의 한계</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">암묵적 정칙화</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">게으른 학습과 특징 학습</span></p>
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span class="text-gray-900 dark:text-gray-100">자유 에너지, 확률 과정, 불확실성</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">볼츠만 분포와 온도 (40.1–40.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">자유 에너지와 베이즈 추론 (40.3–40.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">확률 미분방정식과 포커–플랑크 (45.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">SGD의 연속 근사와 유효 온도 (45.2–45.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">우연적 불확실성과 인식적 불확실성 (50.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">베이지안 신경망과 사후 근사 (50.2–50.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">보정과 온도 스케일링 (50.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">적합성 예측 (50.7절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 2주차(2.4절): 소프트맥스의 온도. 10주차(26.2절): ELBO와 격차. 오늘 둘이 같은 식의 두 얼굴임을 확인합니다.

- 13주차(34.3절, 34.8절): 넓은 골짜기의 엔트로피 이득과 유효 온도 $\eta/B$를 썼습니다. 오늘 그 계산을 처음부터 합니다.

- 11주차(29.6절): 랑주뱅 동역학의 정상 분포와 장벽. 오늘 밀도의 방정식과 탈출 시간의 식을 적습니다.

- 2주차(2.5절): 적정 채점 규칙과 보정. 오늘 B회차에서 보정된 숫자를 읽는 법으로 돌아옵니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 평균 에너지만 알 때 상태의 확률은 어떻게 정해야 합니까?

- ELBO, 변분 자유 에너지, 음의 로그 증거는 어떤 관계입니까?

- SGD를 확률 미분방정식으로 쓰면 정상 분포가 깁스 분포입니까?

- 데이터를 더 모으면 줄어드는 불확실성과 줄지 않는 불확실성은 어떻게 나뉩니까?

- "확률 0.8"이라는 출력은 무슨 뜻입니까? 모델이 틀려도 성립하는 보장이 있습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">볼츠만 분포와 온도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자유 에너지와 베이즈 추론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 미분방정식과 포커–플랑크</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">SGD의 연속 근사와 유효 온도</span></p>
</div>
</div>

---
layout: prism
heading: 볼츠만 분포와 온도 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정리 40.1.1) 제약 $\sum_xp(x)=1$, $\sum_xp(x)E(x)=U$ 아래에서 엔트로피를 최대화하는 분포는 유일합니다. 식 (40.1):

$$
p_\beta(x)=\frac{e^{-\beta E(x)}}{Z(\beta)},\qquad Z(\beta)=\sum_xe^{-\beta E(x)},\qquad T=1/\beta
$$

- 라그랑주 승수로 정류점을 얻고, 엔트로피가 강오목이라 유일합니다. 제약을 만족하는 임의의 $q$에 대해 식 (40.5):

$$
H(q)=\beta U+\log Z(\beta)-\mathrm{KL}(q\Vert p_\beta)
$$

- 엔트로피와 볼츠만 분포의 차이가 정확히 KL입니다. 같은 항등식이 변분 원리와 ELBO로 다시 나옵니다.

- (명제 40.1.2) [분배함수(partition function)]{.hl}의 미분이 관측량입니다. $-\partial_\beta\log Z=\langle E\rangle$, $\partial_\beta^2\log Z=\operatorname{Var}(E)$.

---
layout: prism
heading: 볼츠만 분포와 온도 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- $T\to0$이면 최저 에너지 상태에 질량이 모이고 $T\to\infty$이면 균등분포입니다. 소프트맥스의 온도와 문자 그대로 같은 기호입니다. $E_k=-s_k$. 식 (40.9).

- (정의 40.2.1) [열용량(heat capacity)]{.hl} $C(T)=\partial\langle E\rangle/\partial T=\operatorname{Var}(E)/T^2$. 계가 무엇을 고를지 바뀌는 온도에서 에너지 요동이 커지고 $C$가 봉우리를 만듭니다.

- 두 골짜기의 점유 확률의 비는 라플라스 근사로 식 (40.12):

$$
\frac{P_R}{P_L}=\exp\Big(-\frac{E_R-E_L}{T}\Big)\sqrt{\frac{\kappa_L}{\kappa_R}}
$$

- 지수는 깊은 골짜기를, 제곱근은 넓은 골짜기를 선호합니다. 실습(40.2절): 깊은 우물의 확률이 $T=0.06$에서 0.9758, $T=3.0$에서 0.4847, 교차 온도 0.2453.

- 낮은 온도의 분포에서는 표본을 뽑기 어렵습니다. 높은 온도에서 시작해 낮추는 담금질이 그 처방입니다.

---
layout: prism
heading: "플레이그라운드: 깊은 골짜기와 넓은 골짜기"
---

<TwoWellPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">볼츠만 분포와 온도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">자유 에너지와 베이즈 추론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 미분방정식과 포커–플랑크</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">SGD의 연속 근사와 유효 온도</span></p>
</div>
</div>

---
layout: prism
heading: 자유 에너지와 베이즈 추론 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 40.3.1) [헬름홀츠 자유 에너지(free energy)]{.hl} $F(T)=-T\log Z$. 평형에서 $F=\langle E\rangle-TH$입니다. 에너지를 낮추는 것과 엔트로피를 높이는 것의 타협이고 $T$가 환율입니다.

- (정리 40.3.2, 깁스–보고류보프) 임의의 $q$에 대해 $F[q]\triangleq\langle E\rangle_q-TH(q)$로 두면 식 (40.16):

$$
F[q]=F+T\,\mathrm{KL}(q\Vert p_\beta)\geq F
$$

- $T=1$, $E(z)=-\log p(x,z)$로 놓으면 $Z=p(x)$, $F=-\log p(x)$이고 식 (40.18):

$$
-\log p(x)\leq\mathbb{E}_q[-\log p(x,z)]-H(q)=-\mathrm{ELBO}
$$

- 변분 자유 에너지가 음의 ELBO입니다. 10주차에 옌센 부등식으로 얻은 것과 같은 부등식이고 격차도 같은 KL입니다. 유비가 아니라 같은 식입니다.

---
layout: prism
heading: 자유 에너지와 베이즈 추론 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정리 40.4.1) 에너지를 $E(\theta)=-\log p(D|\theta)-\log p(\theta)$로 두고 $T=1$이면 식 (40.22):

$$
\frac{e^{-E(\theta)}}{Z}=p(\theta|D),\qquad Z=\int e^{-E(\theta)}\,\mathrm{d}\theta=p(D),\qquad F=-\log p(D)
$$

- 볼츠만 분포가 사후분포, 분배함수가 증거, 자유 에너지가 음의 로그 증거입니다.

- 같은 부등식의 세 이름: 깁스–보고류보프 변분 원리, 증거 하한, 비트 되돌림 부호화 비용.

- 오컴의 면도날은 계산입니다. 라플라스 근사에서 식 (40.26):

$$
\log p(D)\approx\underbrace{\log p(D|\hat\theta)}_{\text{적합}}+\underbrace{\log p(\hat\theta)+\tfrac k2\log2\pi-\tfrac12\log\lvert H\rvert}_{\text{오컴 인자}}
$$

- 오컴 인자는 사후가 사전 안에서 차지하는 부피의 로그입니다. 파라미터를 세는 것과 벌점을 세는 것은 다릅니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">볼츠만 분포와 온도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자유 에너지와 베이즈 추론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">확률 미분방정식과 포커–플랑크</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">SGD의 연속 근사와 유효 온도</span></p>
</div>
</div>

---
layout: prism
heading: 확률 미분방정식과 포커–플랑크
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- (정의 45.1.1) [위너 과정(Wiener process)]{.hl}: $W_0=0$, 증분이 독립이고 $W_{t+s}-W_t\sim\mathcal{N}(0,s)$. 표준편차가 $\sqrt s$라서 미분이 없습니다.

- 계산 규칙 하나: $(\mathrm{d}W)^2=\mathrm{d}t$. 그래서 $\mathrm{d}f=(bf'+\frac{\sigma^2}{2}f'')\,\mathrm{d}t+\sigma f'\,\mathrm{d}W$입니다. 식 (45.3). 연쇄 법칙에 한 항이 더 붙습니다.

- (정리 45.1.1) $\mathrm{d}X=b(X)\,\mathrm{d}t+\sigma\,\mathrm{d}W$의 밀도는 [포커–플랑크 방정식]{.hl}을 따릅니다. 식 (45.4):

$$
\frac{\partial p}{\partial t}=-\frac{\partial}{\partial x}\big[b(x)\,p\big]+\frac{\sigma^2}{2}\frac{\partial^2p}{\partial x^2}
$$

- $b=-U'$이면 정상해가 $p_\infty\propto\exp(-2U/\sigma^2)$입니다. 11주차의 랑주뱅 동역학이 이 경우입니다.

- (명제 45.1.2, 요동–소산) $\mathrm{d}X=-\theta X\,\mathrm{d}t+\sigma\,\mathrm{d}W$의 정상 분산은 $D/\theta$, $D=\sigma^2/2$. 요동과 소산은 비로만 관측됩니다. 정상 분포만 보아서는 학습률과 배치 크기를 가를 수 없습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">볼츠만 분포와 온도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">자유 에너지와 베이즈 추론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">확률 미분방정식과 포커–플랑크</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">SGD의 연속 근사와 유효 온도</span></p>
</div>
</div>

---
layout: prism
heading: SGD의 연속 근사와 유효 온도 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

- 미니배치 기울기는 $g_\mathcal{B}=\nabla L+\xi$, $\operatorname{Cov}(\xi)=C(w)/B$입니다. $C$는 표본별 기울기의 공분산입니다. 식 (45.8).

- (정리 45.2.1) $t=k\eta$, $\eta\to0$에서 SGD의 분포는 다음 방정식의 해와 약한 의미에서 일치합니다. 오차 $O(\eta)$. 식 (45.9):

$$
\mathrm{d}w=-\nabla L(w)\,\mathrm{d}t+\sqrt{\frac{\eta}{B}\,C(w)}\ \mathrm{d}W
$$

- 조건 셋: 작은 걸음, 가우시안 잡음, 걸음 사이의 독립. 실무에서 $\eta h_{\max}$는 $O(1)$입니다.

- (정리 45.2.2) $L=\frac12w^\top Hw$와 상수 $C$에서 정상 공분산은 리아푸노프 방정식의 해입니다. 식 (45.10):

$$
H\Sigma+\Sigma H=\frac{\eta}{B}\,C
$$

- 정상 분포가 $\exp(-L/T)$, 곧 $\Sigma=TH^{-1}$이 되는 것은 $C\propto I$일 때 그리고 그때뿐입니다.

---
layout: prism
heading: SGD의 연속 근사와 유효 온도 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch45-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- (명제 45.3.1) $C$를 고정하면 정상 분포는 $T_\mathrm{eff}\propto\eta/B$를 통해서만 달라집니다. 유도입니다. 그 분포가 깁스 형태라는 것은 등방 잡음을 요구하고, 성립하지 않습니다.

- (명제 45.3.2, 크라머스) 장벽을 넘는 평균 시간은 식 (45.14):

$$
\tau=\frac{2\pi}{\sqrt{U''(x_a)\lvert U''(x_b)\rvert}}\exp\Big(\frac{\Delta U}{T}\Big)
$$

- 실습(45.3.5항): $\log\tau$ 대 $1/T$의 기울기 0.9897(참 장벽 1). 꼬리가 무거운 잡음에서는 체류 시간이 48.5배가 아니라 2.3배만 늘어납니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 등방 잡음과 등방 정상 분포는 반대다"
---

<LyapunovPlay />

---
layout: prism
heading: "실험: 열용량, 리아푸노프, 탈출 시간"
---

<PyRunner>

```python
import numpy as np
xs = np.linspace(-3, 3, 6001); dx = xs[1] - xs[0]            # 깊고 좁은 우물(왼쪽)과 얕고 넓은 우물(오른쪽)
E = -1.0 * np.exp(-(xs + 1) ** 2 / (2 * 0.2 ** 2)) - 0.7 * np.exp(-(xs - 1) ** 2 / (2 * 0.6 ** 2))
print("  T      넓은 우물의 확률   <E>      열용량 Var(E)/T^2")
for T in [0.05, 0.1, 0.2, 0.3, 0.5, 1.0]:
    q = np.exp(-(E - E.min()) / T); q /= q.sum(); mE = q @ E
    print(f"{T:5.2f}     {q[xs > 0].sum():8.4f}       {mE:7.4f}   {(q @ E ** 2 - mE ** 2) / T ** 2:8.4f}")
rng = np.random.default_rng(0); H = np.diag([4.0, 0.5]); eta, B = 0.05, 8
print("\n정리 45.2.2: 정상 공분산의 대각 성분 (리아푸노프 해 / SGD 실측)")
for name, C in [("등방 잡음 C = I", np.eye(2)), ("C = H", H.copy())]:
    S = (eta / B) * C / (np.diag(H)[:, None] + np.diag(H)[None, :])         # 대각 H 에서 성분별 해
    w = np.zeros((4000, 2)); Lc = np.linalg.cholesky(C)
    for _ in range(3000): w -= eta * (w @ H + rng.normal(size=w.shape) @ Lc.T / np.sqrt(B))
    gibbs = (eta / (2 * B)) / np.diag(H) * np.trace(C) / 2
    print(f"  {name:14s}: 해 {np.diag(S).round(5)}  실측 {w.var(axis=0).round(5)}  깁스형 {gibbs.round(5)}")
print("\n크라머스: U = (x^2 - 1)^2, 장벽 1. 체류 시간의 로그와 1/T")
res = []
for T in [0.5, 0.35, 0.25]:
    x = -np.ones(400); side = -np.ones(400); cross = 0; dt = 0.01; steps = 30000
    for _ in range(steps):
        x += -4 * x * (x * x - 1) * dt + np.sqrt(2 * T * dt) * rng.normal(size=400)
        flip = (x * side < 0) & (np.abs(x) > 0.7); cross += flip.sum(); side[flip] *= -1
    tau = 400 * steps * dt / max(cross, 1); res.append((1 / T, np.log(tau)))
    print(f"  T = {T:4.2f}: 전이 {cross:5d}회   평균 체류 시간 {tau:8.2f}")
print(f"  기울기 = {np.polyfit(*zip(*res), 1)[0]:.3f}  (장벽의 높이 1)")
```

</PyRunner>

---
layout: prism
heading: "연습: 온도가 하는 일"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 두 상태의 에너지가 0과 1입니다. $T=1$과 $T=0.2$에서 높은 상태의 확률을 구하세요. $e^{-1}\approx0.368$, $e^{-5}\approx0.0067$입니다.

- (b) 식 (40.12)에서 오른쪽 골짜기가 0.3만큼 얕고 곡률이 9분의 1입니다. 두 골짜기의 확률이 같아지는 온도를 구하세요. $\ln3\approx1.10$입니다.

- (c&#41; $H=\mathrm{diag}(4,\,0.5)$, $\eta/B=0.01$입니다. $C=I$와 $C=H$에서 정상 분산의 두 대각 성분을 구하세요. 어느 쪽이 깁스 분포입니까?

- (d) 장벽 $\Delta U=1$입니다. 배치를 4배로 키워 유효 온도가 0.4에서 0.1로 내려가면 탈출 시간은 몇 배가 됩니까? $e^{7.5}\approx1800$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 온도가 하는 일"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $T=1$: $0.368/1.368\approx0.27$. $T=0.2$: $0.0067/1.0067\approx0.0067$입니다. 온도를 5분의 1로 낮추면 40분의 1입니다.

- (b) $\exp(-0.3/T)\times3=1$에서 $T=0.3/\ln3\approx0.27$입니다. 이보다 높으면 넓은 쪽이 우세합니다.

- (c&#41; $\Sigma_{ii}=\frac{\eta}{B}C_{ii}/(2h_i)$. $C=I$: $0.00125$와 $0.01$로 $H^{-1}$에 비례합니다. 깁스 분포입니다. $C=H$: 둘 다 $0.005$로 등방입니다. 깁스 분포가 아닙니다.

- (d) $\exp(1/0.1-1/0.4)=e^{7.5}\approx1800$배입니다. 장벽을 고정하면 온도의 역수에 지수적으로 움직입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 볼츠만 분포는 평균 에너지 제약 아래의 최대 엔트로피 분포입니다. 온도는 깊이와 넓이 사이의 환율입니다.

- 변분 자유 에너지는 음의 ELBO이고, $T=1$의 자유 에너지는 음의 로그 증거입니다. 같은 식입니다.

- SGD의 연속 근사에서 정상 분포의 폭은 $\eta/B$가 정합니다. 그 모양이 깁스 분포가 되려면 잡음이 등방이어야 하고, 실제로는 그렇지 않습니다.

- 탈출 시간은 장벽과 온도의 비에 지수적입니다. 지수는 믿고 앞 인자는 믿지 않습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">15주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">불확실성: 두 성분, 사후의 근사, 숫자를 읽는 법, 가정 없는 보장</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">우연적 불확실성과 인식적 불확실성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이지안 신경망과 사후 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보정과 온도 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적합성 예측</span></p>
</div>
</div>

---
layout: prism
heading: 우연적 불확실성과 인식적 불확실성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- (정의 50.1.1) 사후 $p(\theta|D)$가 주어졌을 때 입력 $x$에서의 예측 엔트로피는 둘로 갈립니다. 식 (50.1):

$$
\underbrace{H\big[\mathbb{E}_\theta\,p(y|x,\theta)\big]}_{\text{전체}}=\underbrace{\mathbb{E}_\theta\,H\big[p(y|x,\theta)\big]}_{\text{우연적}}+\underbrace{I(y;\theta|x)}_{\text{인식적}}
$$

- [우연적(aleatoric)]{.hl} 불확실성은 주사위의 몫이고, [인식적(epistemic)]{.hl} 불확실성은 주사위가 공정한지 모르는 몫입니다. 뒤의 것만 데이터로 줄어듭니다.

- 베이즈 선형 회귀에서는 분산이 정확히 갈립니다. 식 (50.2):

$$
\operatorname{Var}[y_*|x_*]=\phi(x_*)^\top S\,\phi(x_*)+\sigma^2(x_*)
$$

- 둘째 항에는 사후 공분산 $S$가 없습니다. 사후가 아무리 좁아져도 그대로입니다.

---
layout: prism
heading: 우연적 불확실성과 인식적 불확실성 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch50-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(50.1.5항): $n$을 20에서 800으로 늘리면 우연적 성분은 0.145782 그대로이고 인식적 성분만 0.25362에서 0.03651로 줄었습니다.

- (명제 50.1.1) 어떤 분류기도 [베이즈 위험]{.hl} $\mathbb{E}_x[\min(p(x),1-p(x))]$ 아래로 내려가지 못합니다. 식 (50.3).

- 측정: 베이즈 위험 0.1419, 표본 3000개의 앙상블 0.1472. 격차 $+0.0053$.

- 앙상블에서는 식 (50.4)로 읽습니다. 구성원의 분산의 평균이 우연적, 평균들의 흩어짐이 인식적입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 줄어드는 띠와 줄지 않는 띠"
---

<TwoBandsPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">우연적 불확실성과 인식적 불확실성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">베이지안 신경망과 사후 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보정과 온도 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적합성 예측</span></p>
</div>
</div>

---
layout: prism
heading: 베이지안 신경망과 사후 근사 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 베이즈 규칙이 답을 줍니다. $p(y_*|x_*,D)=\int p(y_*|x_*,\theta)\,p(\theta|D)\,\mathrm{d}\theta$. 식 (50.5). 두 적분 모두 계산할 수 없습니다. 실무의 방법은 모두 이 식의 근사입니다.

- 평균장 변분 근사는 사후의 상관을 전부 0으로 놓습니다. (명제 50.2.1) 목표가 $\mathcal{N}(m,S)$일 때 $\mathrm{KL}(q\Vert p)$의 최소해는 식 (50.6):

$$
\sigma_i^2=\big(\Lambda_{ii}\big)^{-1}\leq S_{ii},\qquad\Lambda=S^{-1}
$$

- 10주차의 역방향 KL이 한 봉우리에 앉았던 것과 같은 성질입니다. 분산을 과소평가합니다. 실습(50.2.5항): 인식적 예측 분산이 정확한 값의 0.271배, 데이터가 없는 구간에서 0.238배.

- (명제 50.2.2) 가중치 사전을 고르는 일은 커널을 고르는 일입니다. $f=\phi^\top\theta$, $\theta\sim\mathcal{N}(0,\alpha^{-1}I)$이면 $f\sim\mathcal{GP}(0,\alpha^{-1}\phi(x)^\top\phi(x'))$. 지난주의 초기화 극한입니다.

---
layout: prism
heading: 베이지안 신경망과 사후 근사 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout td, .slidev-layout th { padding: 0.1rem 0.7rem; }
</style>

- [라플라스 근사]{.hl}: 로그 사후를 최빈값에서 2차까지 전개하면 $\mathcal{N}(\hat\theta,H^{-1})$입니다. 식 (50.9). 선형-가우시안 모델에서는 정확합니다(정리 50.3.1).

- 예측은 로짓을 선형화하고 프로빗 근사로 옮깁니다. 식 (50.10). $\mu$에 대해 단조라서 정확도와 순위가 보존됩니다.

$$
\Pr[y=1|x_*]\approx\sigma\Big(\frac{\mu(x_*)}{\sqrt{1+\pi v(x_*)/8}}\Big)
$$

- SWAG은 상수 학습률 SGD의 궤적 통계를 사후로 씁니다. 그 폭은 데이터가 아니라 학습률이 정합니다.

<div style="margin: 0.3rem auto 0 auto; width: 82%; font-size: 0.78em;">

| 방법 | 학습 / 추론 비용 | 정확도 | ECE | NLL |
|---|---|---|---|---|
| MAP | 1 / 1 | 0.8305 | 0.0450 | 0.4315 |
| 마지막 층 라플라스 | 1 + 헤시안 / 1 | 0.8305 | 0.0317 | 0.3871 |
| SWAG (20표본) | 1 / 20 | 0.8340 | 0.0348 | 0.4133 |
| 딥 앙상블 (5개) | 5 / 5 | 0.8330 | 0.0427 | 0.4044 |

</div>

- (표 50.4) 둘 다 하나의 최빈값 주변만 봅니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">우연적 불확실성과 인식적 불확실성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이지안 신경망과 사후 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">보정과 온도 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">적합성 예측</span></p>
</div>
</div>

---
layout: prism
heading: 보정과 온도 스케일링 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.12rem 0.8rem; }
</style>

- (정의 50.6.1) [보정(calibration)]{.hl}: $\Pr(Y=1\,|\,\hat p(X)=q)=q$. 유한 표본에서는 신뢰도를 $B$개 구간으로 나누어 식 (50.16):

$$
\widehat{\mathrm{ECE}}=\sum_{b=1}^{B}\frac{\lvert I_b\rvert}{n}\Big\lvert\operatorname{acc}(I_b)-\operatorname{conf}(I_b)\Big\rvert
$$

- 구간 수와 구간 방식에 따라 값이 달라집니다. 같은 예측에서 1.6배. 둘 다 밝히지 않은 ECE는 비교할 수 없습니다.

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.82em;">

| 예측기 | 정확도 | ECE | 브라이어 |
|---|---|---|---|
| 딥 앙상블 | 0.8330 | 0.0427 | 0.1196 |
| 상수 예측기 (언제나 0.5687) | 0.5687 | 0.0000 | 0.2453 |

</div>

- (표 50.13) ECE가 더 낮은 쪽이 쓸모없는 쪽입니다. ECE는 정확도나 적정 채점 규칙과 함께 읽습니다.

---
layout: prism
heading: 보정과 온도 스케일링 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch50-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- [온도 스케일링]{.hl}: 검증 집합에서 NLL을 최소화하는 스칼라 $T$ 하나로 로짓을 나눕니다.

- (정리 50.6.1) $\arg\max_k\mathrm{softmax}(z/T)_k$는 $T$에 의존하지 않습니다. 이진 분류에서는 순위에만 의존하는 지표가 모두 보존됩니다.

- 실습(50.6.5항): $T^\star=1.4282$. 정확도 변화 0. ECE 0.0427에서 0.0234로($-45\%$), 브라이어는 $-1.5\%$, NLL $-6.9\%$.

- 전체가 보정되어도 부분군은 그렇지 않을 수 있습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">우연적 불확실성과 인식적 불확실성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">베이지안 신경망과 사후 근사</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보정과 온도 스케일링</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">적합성 예측</span></p>
</div>
</div>

---
layout: prism
heading: 적합성 예측 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 발상: 모델의 오차를 모델로 예측하지 않고, 과거의 오차를 세어 눈금으로 삼습니다. [분할 적합성 예측(split conformal prediction)]{.hl}.

- 보정 집합의 점수 $s_i=s(X_i,Y_i)$를 구하고, $\hat q$를 $\lceil(n+1)(1-\alpha)\rceil$번째로 작은 값으로 둡니다. 예측 집합은 $C(x)=\{y:s(x,y)\leq\hat q\}$입니다.

- (정리 50.7.1) 데이터가 교환 가능하면 식 (50.19):

$$
1-\alpha\leq\Pr\big(Y_{n+1}\in C(X_{n+1})\big)\leq1-\alpha+\frac{1}{n+1}
$$

- 증명: 새 점수의 순위가 $\{1,\ldots,n+1\}$ 위에서 균등합니다. 분포에 대한 가정도, 모델의 품질에 대한 가정도 쓰지 않습니다.

- 점수의 선택은 보장이 아니라 유용성을 정합니다. 모델이 나쁘면 보장은 그대로이고 집합이 커집니다.

---
layout: prism
heading: 적합성 예측 (2/2)
---

<div style="display:grid; grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch50-fig-7-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 보장은 주변부입니다. 평균적으로 90%이지 "이 입력에 대해 90%"가 아닙니다.

- (명제 50.7.2) 분포에 대한 가정 없이 조건부 포괄을 유한한 크기의 집합으로 보장하는 것은 불가능합니다.

- 실습(표 50.19, $\alpha=0.1$): 신뢰도 구간별 포괄률이 0.7496에서 0.9630까지 갈립니다. 구간마다 따로 눈금을 맞추면(몬드리안) 폭이 0.2134에서 0.0222로 줄고 집합의 평균 크기가 1.170에서 1.268로 커집니다.

- 교환 가능성이 깨지면(분포 이동) 보장도 깨집니다. 다음 주의 주제와 이어집니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 세어서 얻는 보장"
---

<ConformalPlay />

---
layout: prism
heading: "실험: 평균장의 분산, 상수 예측기, 포괄률"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
print("명제 50.2.1: 목표 N(0, S), S = [[1, r], [r, 1]] 에 대한 평균장 해의 분산 1 / Lambda_ii")
for r in [0.0, 0.5, 0.9, 0.99]:
    S = np.array([[1, r], [r, 1.0]]); Lam = np.linalg.inv(S)
    print(f"  상관 {r:4.2f}: 참 분산 1.000   평균장 분산 {1 / Lam[0, 0]:.4f}")
n = 20000; x = rng.normal(size=n); y = (rng.random(n) < 1 / (1 + np.exp(-2.0 * x))).astype(float)
def ece(prob, y, nb=15):
    conf = np.maximum(prob, 1 - prob); hit = ((prob > 0.5) == (y > 0.5)).astype(float)
    idx = np.minimum(((conf - 0.5) * 2 * nb).astype(int), nb - 1); sel = [idx == b for b in range(nb)]
    return sum(k.mean() * abs(hit[k].mean() - conf[k].mean()) for k in sel if k.any())
print("\n예측기              정확도    ECE      브라이어   NLL")
for name, T in [("과신 (T = 0.4)", 0.4), ("보정됨 (T = 1)", 1.0), ("상수 예측기", None)]:
    q = np.full(n, y.mean()) if T is None else 1 / (1 + np.exp(-2.0 * x / T))
    acc = ((q > 0.5) == (y > 0.5)).mean(); nll = -np.mean(y * np.log(q) + (1 - y) * np.log(1 - q))
    print(f"  {name:14s}  {acc:.4f}   {ece(q, y):.4f}   {np.mean((q - y) ** 2):.4f}    {nll:.4f}")
print("\n분할 적합성 예측 (alpha = 0.1, 회귀, 모델은 일부러 나쁘게 f(x) = 0)")
for ncal in [20, 100, 1000]:
    cov, width = [], []
    k = int(np.ceil((ncal + 1) * 0.9 - 1e-9))
    for rep in range(4000):
        s = np.abs(rng.standard_t(3, size=ncal)); qh = np.sort(s)[k - 1]
        cov.append(abs(rng.standard_t(3)) <= qh); width.append(2 * qh)
    hi = 0.9 + 1 / (ncal + 1)
    print(f"  보정 표본 {ncal:4d}: 포괄률 {np.mean(cov):.4f}  (보장 0.9 이상 {hi:.4f} 이하)  평균 폭 {np.mean(width):.2f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 숫자를 읽는 법"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 앙상블 구성원 넷의 예측 평균이 1.0, 1.4, 0.8, 1.2이고 각자의 분산이 0.25입니다. 식 (50.4)로 우연적 성분과 인식적 성분을 구하세요.

- (b) 사후 공분산이 $S=\begin{pmatrix}1&0.9\\0.9&1\end{pmatrix}$입니다. 평균장 해의 좌표별 분산을 구하세요.

- (c&#41; 로짓이 $(2.0,\ 0.5)$입니다. $T=1$과 $T=2$에서 첫 클래스의 확률을 구하세요. 예측 레이블은 바뀝니까? $e^{-1.5}\approx0.223$, $e^{-0.75}\approx0.472$입니다.

- (d) 보정 표본이 $n=19$, $\alpha=0.1$입니다. $\hat q$는 몇 번째로 작은 점수입니까? 포괄 확률의 범위를 구하세요. $n=9$이면 무슨 일이 생깁니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 숫자를 읽는 법"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 우연적 0.25. 평균들의 평균이 1.1이고 편차의 제곱 평균은 $(0.01+0.09+0.09+0.01)/4=0.05$입니다. 인식적 0.05, 전체 0.30입니다.

- (b) $\Lambda_{11}=1/(1-0.81)=5.26$이므로 0.19입니다. 참 분산 1의 5분의 1입니다.

- (c&#41; $T=1$: $1/(1+0.223)=0.818$. $T=2$: $1/(1+0.472)=0.679$. 신뢰도만 내려가고 레이블은 그대로입니다.

- (d) $\lceil20\times0.9\rceil=18$번째입니다. 포괄 확률은 $18/20=0.90$에서 $0.95$ 사이입니다. $n=9$이면 $\lceil10\times0.9\rceil=9$번째, 곧 가장 큰 점수이고 포괄 확률이 정확히 0.9입니다. 더 작은 $n$에서는 집합이 전체가 됩니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 불확실성은 우연적 성분과 인식적 성분으로 갈리고, 데이터로 줄어드는 것은 인식적 성분뿐입니다.

- 사후의 근사는 저마다 무엇인가를 버립니다. 평균장은 상관을, 라플라스와 SWAG은 다른 봉우리를 버립니다.

- 보정은 필요하지만 충분하지 않습니다. 상수 예측기가 완벽하게 보정되어 있습니다. 온도 스케일링은 결정을 바꾸지 않습니다.

- 적합성 예측은 교환 가능성만으로 주변부 포괄을 보장합니다. 조건부 보장은 가정 없이 얻을 수 없습니다.

- 다음 주(마지막): 귀속(46장)과 적대적 강건성(48장), 그리고 16주의 종합.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
