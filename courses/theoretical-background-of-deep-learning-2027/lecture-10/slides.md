---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Lecture 10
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">10주차: 잠재변수와 변분 추론</p>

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
    <p style="margin: 0.62rem 0; font-size: 1.05rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span class="text-gray-900 dark:text-gray-100">잠재변수와 변분 추론</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">명시적 밀도와 암묵적 밀도 (25.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">표본화, 우도, 잠재 표현 (25.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">질량 포괄과 모드 추구 (25.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">ELBO 유도와 두 항의 다툼 (26.2절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">재매개변수화와 저분산 기울기 (26.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">사후 붕괴와 KL 소멸 (26.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">이산 잠재: VQ-VAE와 코드북 붕괴 (26.6절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 2주차(2.1절): 최대우도는 $\mathrm{KL}(\hat p\|p_\theta)$의 최소화였고, 그 방향이 "데이터가 있는 곳에서 모델이 작으면 크게 벌한다"는 성격을 정했습니다. 오늘 반대 방향을 함께 봅니다.

- 2주차(2.5절): $H(p,q)=H(p)+\mathrm{KL}(p\|q)$와 깁스 부등식. ELBO의 유도가 같은 계산입니다.

- 5주차(9.5절): 연속 흐름은 가역이었고 밀도의 변화를 추적할 수 있었습니다. 생성 모델의 한 계열이 여기서 나옵니다.

- 지난주(21.4–21.5절): 표현이 한 점이나 한 축으로 무너지는 붕괴. 오늘은 잠재변수가 무시되는 붕괴와 코드북이 안 쓰이는 붕괴입니다.

<div class="sub-item">

오늘부터 5부 "생성"입니다. 27, 28, 30–32장은 모듈 C에서 다룹니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 생성 모델의 계열들은 무엇을 기준으로 나뉩니까?

- 우도가 좋은 모델이 좋은 표본을 냅니까?

- KL의 방향을 바꾸면 최적해가 어떻게 달라집니까?

- ELBO가 올랐다면 무엇이 좋아진 것입니까?

- 표본화를 지나는 기울기는 어떻게 계산하고, 잠재변수는 왜 무시됩니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">명시적 밀도와 암묵적 밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표본화, 우도, 잠재 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질량 포괄과 모드 추구</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">ELBO와 두 항의 다툼</span></p>
</div>
</div>

---
layout: prism
heading: 명시적 밀도와 암묵적 밀도
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch25-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 32rem;" />

- 계열을 나누는 질문은 "$\log p_\theta(x)$로 무엇을 할 수 있는가"입니다. 정확히 계산하는 계열(자기회귀, 정규화 흐름), 하한만 얻는 계열(VAE, 확산), 밀도 없이 표본만 내는 계열(GAN).

- 밀도를 알면 최대우도로 학습하고, 모델을 비교하고, 이상치를 점수화할 수 있습니다. 그러나 고차원에서 우도는 지각 품질과 어긋납니다.

- 이 분류는 고정된 사실이 아닙니다. 확산 모델도 확률 흐름 ODE(다음 주)로 정확한 로그우도를 계산합니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">명시적 밀도와 암묵적 밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">표본화, 우도, 잠재 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질량 포괄과 모드 추구</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">ELBO와 두 항의 다툼</span></p>
</div>
</div>

---
layout: prism
heading: 표본화, 우도, 잠재 표현 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 세 능력: 표본화가 싼가, 우도를 주는가, 쓸모 있는 잠재 표현을 주는가.

- (정의 25.2.1) [NFE]{.hl}: 표본 하나를 만드는 데 드는 순차적 신경망 순전파 횟수. 5부 전체의 비용 단위입니다.

- 자기회귀는 표본화가 차원 수 $d$회입니다. $8\times8$ 이미지 64회, $256\times256$ 컬러 이미지 196,608회. VAE, 흐름, GAN은 1회, 확산은 수십에서 수백 회.

- 이 삼각 관계는 현재 방법들에 대한 관찰이지 정리가 아닙니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch25-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 86%;" />

</div>
</div>

---
layout: prism
heading: 표본화, 우도, 잠재 표현 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch25-fig-2-4.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 100%; font-size: 0.78em;">

| 계열 | NFE | bpd | 우도 | FID |
|---|---|---|---|---|
| VAE | 1 | $-1.678$ | 상한 | 66.74 |
| 흐름 | 1 | $-2.369$ | 정확 | 30.88 |
| 확산 | 100 | $4.780$ | 상한 | 14.70 |
| 자기회귀 | 64 | $-0.653$ | 정확 | 65.75 |

</div>

- (표 25.2) 우도가 가장 좋은 흐름의 FID가 30.88, 우도가 가장 나쁜 확산의 FID가 14.70.

- 확산만 비용이 손잡이입니다. NFE 5, 25, 100에서 FID 26.36, 15.74, 14.70.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">명시적 밀도와 암묵적 밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표본화, 우도, 잠재 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">질량 포괄과 모드 추구</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">ELBO와 두 항의 다툼</span></p>
</div>
</div>

---
layout: prism
heading: 질량 포괄과 모드 추구 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- (정리 25.5.1) $q_\theta=\mathcal{N}(m,s^2)$로 임의의 $p$를 근사합니다.

    - 순방향 $\mathrm{KL}(p\|q)$의 최적해는 적률 맞추기입니다: $m^\star=\mathbb{E}_p[x]$, $s^{\star2}=\mathrm{Var}_p[x]$. $p$가 질량을 둔 곳을 모두 덮습니다([질량 포괄]{.hl}).

    - 역방향 $\mathrm{KL}(q\|p)$는 $p$가 작은 곳에 $q$가 질량을 두면 크게 벌합니다. 봉우리 하나에 들어앉습니다([모드 추구]{.hl}).

- 최대우도는 순방향입니다(2주차). 변분 추론은 역방향입니다. 근사 사후 $q$에서 표본을 뽑아 기댓값을 계산하기 때문입니다.

- 손계산: $p=\frac12\mathcal{N}(-3,1)+\frac12\mathcal{N}(3,1)$이면 $\mathbb{E}_p[x]=0$, $\mathrm{Var}_p[x]=1+9=10$이므로 순방향 최적해는 $m^\star=0$, $s^\star=\sqrt{10}\approx3.162$입니다. 두 봉우리 사이의 빈 곳에 가장 큰 밀도를 둡니다.

- 지지집합이 어긋나면 순방향이 먼저 터집니다. $q$가 0인 곳에 $p$가 질량을 두면 $\mathrm{KL}(p\|q)=\infty$입니다.

---
layout: prism
heading: 질량 포괄과 모드 추구 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch25-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(25.5.5항): 순방향 최적해가 $m=0.0000$, $s=3.1623$. 역방향의 두 최소는 $m=\pm3$에서 값이 모두 0.6889입니다.

- 역방향 KL에는 셋째 정류점이 있었습니다. $m=0$, $s=2.747$, 값 0.8402의 국소 최소이고, 초깃값 여섯 가운데 넷이 여기에 갇혔습니다.

- $q$의 지지 반폭을 $12\to3$으로 좁히면 순방향 KL이 $0.462\to343.4$, 역방향은 $0.932\to1.429$.

- "모드 붕괴는 역방향 KL 때문"은 단순화입니다. 최적해가 붕괴한 것과 최적화가 정류점에 갇힌 것은 처방이 다릅니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: KL의 두 방향"
---

<KlDirectionPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">명시적 밀도와 암묵적 밀도</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">표본화, 우도, 잠재 표현</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">질량 포괄과 모드 추구</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">ELBO와 두 항의 다툼</span></p>
</div>
</div>

---
layout: prism
heading: ELBO와 두 항의 다툼 (1/2)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 잠재변수 모델 $p_\theta(x)=\int p_\theta(x|z)\,p(z)\,\mathrm{d}z$. 적분을 계산할 수 없습니다.

- (정리 26.2.1) 임의의 $q_\phi(z|x)$에 대해 항등식:

$$
\log p_\theta(x)=\mathrm{ELBO}+\mathrm{KL}\big(q_\phi(z|x)\,\|\,p_\theta(z|x)\big)
$$

$$
\mathrm{ELBO}=\mathbb{E}_{q_\phi}\big[\log p_\theta(x|z)\big]-\mathrm{KL}\big(q_\phi(z|x)\,\|\,p(z)\big)
$$

- $\log p_\theta(x)=\mathbb{E}_q[\log\frac{p_\theta(x,z)}{q}]+\mathbb{E}_q[\log\frac{q}{p_\theta(z|x)}]$로 쪼갠 것입니다. KL이 0 이상이므로 [증거 하한(ELBO)]{.hl}입니다.

- 재구성 항은 $z$에 정보를 담으라고, KL 항은 사전분포에서 벗어나지 말라고 당깁니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch26-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: ELBO와 두 항의 다툼 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch26-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- ELBO가 올랐을 때 $\log p$가 오른 것인지 격차가 줄어든 것인지 알 수 없습니다. 두 모델의 ELBO를 비교하면 안 되는 이유입니다.

- 가우시안끼리의 KL은 폐형식입니다: $\mathrm{KL}(\mathcal{N}(\mu,\sigma^2)\|\mathcal{N}(0,1))=\frac12(\mu^2+\sigma^2-\log\sigma^2-1)$.

- 실습(26.2.5항): 학습 초기에는 KL이 0.07로 재구성 항이 지배합니다. 중요도 표본 수를 키운 IWAE 하한이 $30.156\ (K=1)\to33.266\ (K=256)$. 격차가 3 nat 이상입니다.

- $\beta$를 0.25에서 4로 키우면 KL이 $20.70\to2.88$. ELBO와 FID는 끝까지 함께 가지 않습니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 하한과 격차"
---

<ElboGapPlay />

---
layout: prism
heading: "실험: 두 방향의 최적해, ELBO의 항등식"
---

<PyRunner>

```python
import numpy as np
x = np.linspace(-14, 14, 5601); dx = x[1] - x[0]
N = lambda x, m, s: np.exp(-(x - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
p = 0.5 * N(x, -3, 1) + 0.5 * N(x, 3, 1)
def kls(m, s):
    q = N(x, m, s); fwd = np.sum(p * (np.log(p) - np.log(q + 1e-300))) * dx
    rev = np.sum(q * (np.log(q + 1e-300) - np.log(p))) * dx; return fwd, rev
grid = [(m, s) for m in np.linspace(-4, 4, 81) for s in np.linspace(0.5, 4, 71)]
vals = np.array([kls(m, s) for m, s in grid])
mf, sf = grid[int(vals[:, 0].argmin())]; mr, sr = grid[int(vals[:, 1].argmin())]
print(f"순방향 KL(p||q) 의 최소: m = {mf:+.2f}, s = {sf:.2f}   (이론 0, sqrt(10) = 3.16)")
print(f"역방향 KL(q||p) 의 최소: m = {mr:+.2f}, s = {sr:.2f}, 값 = {vals[:, 1].min():.4f}   (책 0.6889)")
print(f"가운데 m = 0, s = 2.75 에서 역방향 KL = {kls(0, 2.747)[1]:.4f}   (책의 국소 최소 0.8402)")
# 켤레 모델: z ~ N(0,1), x|z ~ N(z,1). 참 사후는 N(x/2, 1/2), log p(x) = log N(x; 0, 2)
xo = 1.5; logp = np.log(N(xo, 0, np.sqrt(2)))
def elbo(m, s):                                          # 재구성 항과 KL 항 모두 폐형식
    rec = -0.5 * np.log(2 * np.pi) - 0.5 * ((xo - m) ** 2 + s * s)
    kl = 0.5 * (m * m + s * s - np.log(s * s) - 1); return rec - kl, rec, kl
def gap(m, s): return np.log(np.sqrt(0.5) / s) + (s * s + (m - xo / 2) ** 2) / (2 * 0.5) - 0.5   # KL(q || 참 사후)
print(f"log p(x) = {logp:.4f}")
for m, s in [(0.0, 1.0), (0.75, 1.0), (0.75, np.sqrt(0.5))]:
    e, rec, kl = elbo(m, s); g = gap(m, s)
    print(f"  q = N({m:.2f}, {s:.2f}^2):  재구성 {rec:.3f}  KL {kl:.3f}  ELBO {e:.4f}  격차 {g:.4f}  합 {e + g:.4f}")
```

</PyRunner>

---
layout: prism
heading: "연습: KL의 방향과 ELBO"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $p=\frac12\mathcal{N}(-2,1)+\frac12\mathcal{N}(2,1)$을 가우시안 하나로 근사합니다. 순방향 KL의 최적 평균과 분산을 구하세요. 역방향 KL은 대략 어디에 자리 잡습니까?

- (b) 자기회귀 모델로 $32\times32$ 컬러 이미지 하나를 표본화하는 NFE는 얼마입니까? NFE 50의 확산 모델과 견주세요.

- (c&#41; 모델 A의 ELBO가 $-95$, 모델 B의 ELBO가 $-97$입니다. A의 격차(근사 사후와 참 사후의 KL)가 8, B의 격차가 2라면 $\log p(x)$는 어느 쪽이 큽니까?

- (d) $q=\mathcal{N}(1,0.25)$와 사전분포 $\mathcal{N}(0,1)$ 사이의 KL을 구하세요. $\ln0.25\approx-1.386$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: KL의 방향과 ELBO"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 평균 0, 분산 $1+4=5$입니다. 역방향은 $m\approx\pm2$, $s\approx1$의 한 봉우리에 자리 잡습니다.

- (b) $32\times32\times3=3072$회입니다. 확산의 60배가 넘습니다. 자기회귀 이미지 생성이 잠재 공간으로 옮겨 간 이유입니다.

- (c&#41; A는 $-95+8=-87$, B는 $-97+2=-95$입니다. ELBO는 2 차이로 A가 낫고 $\log p$는 8 차이로 A가 낫습니다. 격차가 반대였다면 순위가 뒤집혔을 것입니다. ELBO만으로는 알 수 없습니다.

- (d) $\frac12(\mu^2+\sigma^2-\ln\sigma^2-1)=\frac12(1+0.25+1.386-1)=0.818$ nat입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- 생성 모델의 계열은 밀도로 무엇을 할 수 있는지로 나뉩니다. 우도와 표본 품질은 어긋납니다.

- 순방향 KL은 질량을 덮고 역방향 KL은 봉우리를 고릅니다. 최대우도는 순방향, 변분 추론은 역방향입니다.

- $\log p=\mathrm{ELBO}+$격차. ELBO가 오른 이유는 둘 가운데 어느 것일 수도 있습니다.

- ELBO의 두 항은 서로 당깁니다. 재구성은 잠재에 정보를 담으려 하고 KL은 사전분포로 되돌리려 합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">10주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">변분 추론의 실제: 재매개변수화, 사후 붕괴, 이산 잠재</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">재매개변수화와 저분산 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사후 붕괴와 KL 소멸</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이산 잠재와 코드북 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 재매개변수화 (1/2)
---

<div style="display:grid; grid-template-columns: 1.8fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- ELBO의 재구성 항은 $\mathbb{E}_{z\sim q_\phi}[f(z)]$ 꼴입니다. $\phi$가 표본을 뽑는 분포 안에 있어서 기울기가 표본화를 지나야 합니다.

- (정리 26.3.1) $z=g_\phi(\epsilon)$, $\epsilon\sim p(\epsilon)$으로 다시 쓸 수 있으면

$$
\nabla_\phi\mathbb{E}_{q_\phi}[f(z)]=\mathbb{E}_{\epsilon}\big[\nabla_\phi f(g_\phi(\epsilon))\big]
$$

- 가우시안이면 $z=\mu+\sigma\epsilon$입니다. 확률 노드를 계산 그래프의 옆으로 밀어내 $\phi$에서 $f$까지 결정론적 경로를 만듭니다.

- [점수 함수 추정량]{.hl}은 어떤 분포에나 쓸 수 있습니다:

$$
\nabla_\phi\mathbb{E}_{q_\phi}[f(z)]=\mathbb{E}_{q_\phi}\big[f(z)\,\nabla_\phi\log q_\phi(z)\big]
$$

- $f$의 기울기를 쓰지 않고 값만 씁니다. 그 대가가 분산입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch26-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 94%;" />

</div>
</div>

---
layout: prism
heading: 재매개변수화 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch26-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(26.3.5항): 둘 다 불편이고 표본 수 $n$에 대해 $1/n$으로 줄어듭니다. 상수가 다릅니다. $n=1$에서 분산이 재매개변수화 3.674, 점수 함수 15.991, 점수 함수 + 기저선 13.975.

- 분산 비의 평균은 기저선 없이 4.29배, 기저선을 넣으면 2.87배.

- 이산 잠재에는 재매개변수화가 없습니다(표 26.1). 점수 함수 + 기저선(불편, 고분산), 직통 추정기(편향, 저분산), Gumbel–Softmax 완화.

- 재매개변수화가 언제나 저분산인 것은 아닙니다. $f$가 거칠면 그 기울기의 분산이 큽니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 두 추정량의 분산"
---

<GradVarPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재매개변수화와 저분산 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">사후 붕괴와 KL 소멸</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">이산 잠재와 코드북 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 사후 붕괴와 KL 소멸 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.14rem 0.8rem; }
</style>

- (정의 26.4.1) 잠재 차원 $j$에서 $q_\phi(z_j|x)\to p(z_j)$, 곧 $\mathbb{E}_x[\mathrm{KL}_j]=0$이 되는 것이 그 차원의 [사후 붕괴]{.hl}입니다. 그때 $z_j$는 $x$에 대한 정보를 담지 않습니다.

- 붕괴는 차원이 하나씩 죽는 과정입니다. KL의 총합보다 활성 차원의 수($\mathrm{Var}_x[\mu_j(x)]$가 문턱을 넘는 차원)가 더 많은 것을 말해 줍니다.

- 원인은 용량이 아니라 구조입니다. 디코더가 $z$ 없이도 $x$를 잘 모델링할 수 있으면(자기회귀 디코더가 그렇습니다) $z$를 쓰는 이득이 없고 KL 항의 비용만 남습니다. 완벽한 디코더에서는 $q=p(z)$가 ELBO의 최적해입니다.

- 완화 기법은 각각 무엇인가를 포기합니다:

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.84em;">

| 기법 | 하는 일 | 포기하는 것 |
|---|---|---|
| KL 담금질 | KL의 계수를 0에서 서서히 올림 | 초반에는 ELBO가 아님 |
| 자유 비트 | 차원별 KL에 하한을 둠 | 하한 아래에서 ELBO가 아님 |
| 디코더 약화 | 디코더의 문맥을 줄임 | 모델의 우도 |

</div>

---
layout: prism
heading: 사후 붕괴와 KL 소멸 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch26-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(26.4.5항): 비자기회귀 디코더는 폭을 키워도 KL이 내려가지 않습니다(18.0–21.2). 자기회귀 디코더에서만 내려갑니다(폭 32에서 14.0).

- $z$를 0으로 지웠을 때의 손실 증가: 폭 512에서 비자기회귀 249.42, 자기회귀 94.25. 자기회귀 디코더는 $z$에 덜 기댑니다.

- 잠재가 필요 없는 데이터에서는 붕괴가 정답입니다. 백색 잡음으로 학습하면 KL 0.177, 활성 차원 10/16.

- KL이 0인 것이 언제나 나쁜 것은 아닙니다. 완화 기법을 쓰면 최적화하는 것이 더 이상 ELBO가 아닙니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재매개변수화와 저분산 기울기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">사후 붕괴와 KL 소멸</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">이산 잠재와 코드북 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 이산 잠재와 코드북 붕괴 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- (정의 26.6.1) [VQ-VAE]{.hl}: 인코더 출력 $z_e(x)$를 코드북 $\{e_1,\ldots,e_K\}$의 가장 가까운 코드로 바꿉니다. 식 (26.11):

$$
k^\star=\arg\min_k\|z_e(x)-e_k\|,\qquad z_q(x)=e_{k^\star}
$$

- $\arg\min$은 미분할 수 없습니다. [직통 추정기]{.hl}: 순전파에서는 $z_q$를 쓰고 역전파에서는 $z_q$의 기울기를 $z_e$에 그대로 복사합니다.

- 목적함수는 재구성, 코드북 항 $\|\mathrm{sg}[z_e]-e\|^2$, 커밋먼트 항 $\gamma\|z_e-\mathrm{sg}[e]\|^2$입니다($\mathrm{sg}$는 기울기 차단).

- [코드북 붕괴]{.hl}: 한 번도 선택되지 않은 코드에는 기울기가 흐르지 않습니다. 인코더 출력은 움직이는데 그 코드는 초깃값에 머물러 더 멀어집니다. 자기강화입니다.

- 진단은 퍼플렉시티 $\mathrm{PPL}=\exp(-\sum_kp_k\log p_k)$(유효 코드 수)와 사용률입니다.

- 균등하게 쓰여도 코드 하나가 배치 $B$에서 안 뽑힐 확률은 $e^{-B/K}$입니다. $K=64$, $B=128$이면 0.135, $K=512$이면 0.78.

---
layout: prism
heading: 이산 잠재와 코드북 붕괴 (2/2)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch26-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 100%; font-size: 0.82em;">

| 변형 ($K=64$) | PPL | 사용률 | 재구성 |
|---|---|---|---|
| 기본 | 16.48 | 0.312 | 0.0351 |
| EMA 갱신 | 39.97 | 0.734 | 0.0280 |
| EMA + 재시작 | 54.07 | 0.984 | 0.0260 |

</div>

- (표 26.4) 기본 구현은 코드북의 3분의 1만 씁니다. 재구성이 사용률을 그대로 따라갑니다.

- $K=8$과 $K=32$에서 기본 구현의 퍼플렉시티가 1.00. 모든 입력이 코드 하나로 갔습니다.

- 코드 인덱스의 사전분포는 따로 학습해야 합니다.

</div>
</div>

---
layout: prism
heading: "실험: 기울기 추정량, 코드북의 사용률"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); mu, sig = 1.0, 0.8; f = lambda z: (z - 2.0) ** 2; df = lambda z: 2 * (z - 2.0)
eps = rng.normal(size=400000); z = mu + sig * eps
g_rep = df(z)                                            # 재매개변수화: d f(mu + sig eps) / d mu
g_sf = f(z) * (z - mu) / sig ** 2                        # 점수 함수: f(z) d log q / d mu
g_bl = (f(z) - f(z).mean()) * (z - mu) / sig ** 2        # 기저선을 뺀 점수 함수
print(f"참 기울기 d/dmu E[(z-2)^2] = 2 (mu - 2) = {2 * (mu - 2):.3f}")
for name, g in [("재매개변수화", g_rep), ("점수 함수", g_sf), ("점수 함수 + 기저선", g_bl)]:
    print(f"  {name:<12s} 평균 {g.mean():+.3f}   분산 {g.var():8.3f}")
relu_g = (z > 2.0).astype(float); sf_relu = np.maximum(z - 2, 0) * (z - mu) / sig ** 2
print(f"f = ReLU(z - 2) 이면: 재매개변수화의 분산 {relu_g.var():.3f},  점수 함수의 분산 {sf_relu.var():.3f}")
print("균등하게 쓰여도 한 배치에서 안 뽑히는 코드의 비율 (B = 128):")
for K in [8, 64, 512, 4096]:
    print(f"  K = {K:5d}:  (1 - 1/K)^B = {(1 - 1 / K) ** 128:.3f}   exp(-B/K) = {np.exp(-128 / K):.3f}")
ppl = lambda p: np.exp(-np.sum(p[p > 0] * np.log(p[p > 0])))
zipf = 1 / np.arange(1, 65); zipf /= zipf.sum()
for name, p in [("균등 64개", np.ones(64) / 64), ("20개만 균등", np.r_[np.ones(20) / 20, np.zeros(44)]),
                ("지프 분포", zipf), ("하나만", np.r_[1.0, np.zeros(63)])]:
    print(f"  {name:<10s} 퍼플렉시티 {ppl(p):6.2f}   사용률 {np.mean(p > 0):.3f}")
```

</PyRunner>

---
layout: prism
heading: "연습: 추정량, 붕괴, 코드북"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $z=\mu+\sigma\epsilon$, $f(z)=z^2$입니다. 재매개변수화 추정량 $\partial f/\partial\mu$를 $\epsilon$으로 적고, 그 기댓값이 $\nabla_\mu\mathbb{E}[z^2]=2\mu$임을 확인하세요.

- (b) 잠재가 16차원인 VAE에서 차원별 KL이 여섯 차원에서 0입니다. 활성 차원은 몇 개입니까? 자기회귀 디코더로 바꾸었더니 KL의 총합이 줄었다면 무엇을 의심합니까?

- (c&#41; 코드북 $K=256$, 배치 $B=128$입니다. 균등하게 쓰이더라도 한 배치에서 안 뽑히는 코드의 비율은 대략 얼마입니까? $e^{-0.5}\approx0.61$입니다.

- (d) 코드 넷의 사용 비율이 $(0.5,0.25,0.25,0)$입니다. 퍼플렉시티와 사용률을 구하세요. $\ln2\approx0.693$입니다.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 추정량, 붕괴, 코드북"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\partial f/\partial\mu=2z=2(\mu+\sigma\epsilon)$이고 $\mathbb{E}[\epsilon]=0$이므로 기댓값은 $2\mu$입니다. 분산은 $4\sigma^2$입니다.

- (b) 활성 차원은 10개입니다. 디코더가 $z$ 없이 $x$를 모델링하고 있을 수 있습니다. $z$를 0으로 지웠을 때 손실이 얼마나 느는지를 잽니다.

- (c&#41; $e^{-B/K}=e^{-0.5}\approx0.61$입니다. 코드북이 배치보다 크면 대부분의 코드가 매 스텝 갱신을 받지 못합니다.

- (d) 엔트로피가 $0.5\ln2+2\times0.25\ln4=1.5\ln2=1.04$이므로 퍼플렉시티는 $e^{1.04}=2^{1.5}\approx2.83$, 사용률은 0.75입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 재매개변수화는 표본화를 계산 그래프의 옆으로 밀어내 기울기의 경로를 만듭니다. 점수 함수 추정량은 어디에나 쓰이지만 분산이 큽니다.

- 사후 붕괴는 디코더가 잠재 없이도 잘할 수 있을 때 생깁니다. 완화 기법은 ELBO를 벗어납니다.

- 이산 잠재는 직통 추정기로 학습하고, 선택되지 않는 코드는 갱신되지 않아 죽습니다. 퍼플렉시티와 사용률을 함께 봅니다.

- 강의 뒤 읽기: 25.1, 25.2, 25.5절, 26.2–26.4절, 26.6절. 질문 하나를 다음 회 전까지 제출합니다.

<div class="sub-item">

25.3, 25.4절, 26.1, 26.5, 26.7절은 읽기로 넘깁니다. 26.7절(계층 VAE)은 다음 주의 확산과 바로 이어집니다.

</div>

- 다음 주: 점수 기반 모델과 확산. 전방 과정, 잡음 제거와 점수의 관계, 점수 정합, 랑주뱅 동역학을 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
