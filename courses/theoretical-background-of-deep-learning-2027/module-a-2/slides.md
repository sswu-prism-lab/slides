---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module A2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 A · 2주차: 볼츠만 학습, 스핀 유리, 홉필드 망</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A2</span> <span class="text-gray-900 dark:text-gray-100">볼츠만 학습 · 스핀 유리 · 홉필드 망</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">역이징 문제와 볼츠만 학습 (42.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">음의 상을 근사하는 방법 (42.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">스핀 유리와 좌절 (42.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">손실 지형과의 대응 (42.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가드너 용량과 복제법 (42.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">홉필드 망 (42.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">현대 홉필드와 어텐션 (42.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">용량과 오기억 (42.7절)</p>
  </div>
</div>

---
layout: prism
heading: 복습 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 제약 아래 엔트로피를 최대화하면 지수족이 나오고, 그 쌍대가 최대우도입니다. 쌍대 문제의 갱신은 식 (41.20):

$$
\lambda\leftarrow\lambda-\eta\bigl(\mathbb{E}_{p_\lambda}[f]-b\bigr)
$$

<div class="sub-item">

모델 기댓값과 목표의 차입니다. 오늘 이 식이 볼츠만 학습으로 다시 나옵니다.

</div>

- 이징 모델은 상호작용하는 이진 변수의 최소 모델입니다:

$$
E(s)=-J\sum_{\langle ij\rangle}s_is_j-h\sum_i s_i
$$

---
layout: prism
heading: 복습 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
</style>

- 1차원에는 유한 온도 상전이가 없고, 2차원에는 $T_c\approx2.269\,J$에서 있습니다.

- 임계점에서 상관 길이가 발산하고 관측량이 멱법칙을 따릅니다. 지수는 보편성 부류가 정합니다.

- 유한한 계에는 엄밀한 의미의 상전이가 없습니다. 크기를 바꿔 가며 재고 외삽합니다.

<div class="sub-item">

이 절차가 오늘 두 번 더 나옵니다. 가드너 용량(42.5.6항)과 홉필드 용량(42.7.5항)입니다.

</div>

- 지난주까지는 결합 $J$를 주고 분포를 물었습니다. 오늘은 방향을 뒤집습니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 관측된 상관에서 결합을 되찾을 수 있습니까? 그 계산에서 비싼 부분은 어디입니까?

- 결합의 부호를 무작위로 만들면 에너지 지형은 어떻게 바뀝니까?

- "손실 지형은 스핀 유리다"와 "어텐션은 홉필드 망이다"는 각각 어느 등급입니까?

- 망이 "몇 개를 기억한다"는 말은 무엇을 지정해야 뜻을 갖습니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">역이징 문제와 볼츠만 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음의 상을 근사하는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스핀 유리와 좌절</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">손실 지형과의 대응</span></p>
</div>
</div>

---
layout: prism
heading: 역이징 문제와 볼츠만 학습 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 데이터 $\{s^{(1)},\dots,s^{(n)}\}$에서 $J$와 $h$를 최대우도로 추정합니다. 모델은 $p_\theta(s)=Z(\theta)^{-1}\exp\big[\tfrac12\sum_{ij}J_{ij}s_is_j+\sum_i h_is_i\big]$입니다.

- (정리 42.3.1) 평균 로그우도 $\ell$은 $\theta$의 오목 함수이고, 식 (42.12):

$$
\frac{\partial\ell}{\partial J_{ij}} =\langle s_is_j\rangle_{\mathrm{데이터}}-\langle s_is_j\rangle_{\mathrm{모델}}, \qquad \frac{\partial\ell}{\partial h_i} =\langle s_i\rangle_{\mathrm{데이터}}-\langle s_i\rangle_{\mathrm{모델}}
$$

- 세 가지로 읽습니다.

<div class="sub-item">

적률 맞추기: 정지점에서 데이터와 모델의 1차·2차 적률이 같습니다.

</div>

<div class="sub-item">

두 개의 상: [양의 상(positive phase)]{.hl}은 데이터를 끌어올리고 [음의 상(negative phase)]{.hl}은 모델이 스스로 만든 것을 눌러 내립니다.

</div>

<div class="sub-item">

비용의 비대칭: 양의 상은 데이터에서 세면 되지만, 음의 상은 $p_\theta$에서 표집해야 합니다.

</div>

---
layout: prism
heading: 역이징 문제와 볼츠만 학습 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 에너지 기반 모델의 학습 규칙(29.5절)은 식 (42.14):

$$
\nabla_\theta\big[-\log p_\theta(x)\big] =\nabla_\theta E_\theta(x)-\mathbb{E}_{p_\theta}\big[\nabla_\theta E_\theta\big]
$$

- $E_\theta(s)=-\tfrac12 s^\top Js-h^\top s$를 넣으면 식 (42.12)가 됩니다. 볼츠만 학습 ↔ 에너지 기반 모델 학습은 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> 등급입니다.

<div class="sub-item">

에너지 함수를 이차식으로 특수화했을 뿐입니다. 특수화는 가정이 아니라 모델 선택입니다.

</div>

- 따라서 한쪽의 처방이 다른 쪽으로 옮겨집니다. 표집기를 바꾸는 것이 학습률을 조정하는 것보다 근본적인 처방입니다.

<div class="sub-item">

무리 갱신이 임계 감속을 해결한 것(42.2.3항)과 같은 이야기입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역이징 문제와 볼츠만 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">음의 상을 근사하는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스핀 유리와 좌절</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">손실 지형과의 대응</span></p>
</div>
</div>

---
layout: prism
heading: 음의 상을 근사하는 방법 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- 음의 상은 $2^n$개 상태의 합입니다. 근사는 표집을 쓰는 것과 쓰지 않는 것으로 나뉩니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.76em;">

| 방법 | 표집 | 근사 오차 | 축척 | 시간(초) |
|---|---|---|---|---|
| 정확한 음의 상 (열거) | — | $0$ (기준) | $0.975$ | $3.45$ |
| CD-1 | 예 | $0.0033$ | $0.974$ | $3.94$ |
| CD-10 | 예 | $0.0030$ | $0.976$ | $28.07$ |
| PCD-1 | 예 | $0.0032$ | $0.976$ | $3.87$ |
| 평균장 역전 $J\approx-(C-mm^\top)^{-1}$ | 아니오 | $0.1080$ | $1.107$ | $0.00$ |
| 유사우도 | 아니오 | $0.0051$ | $0.971$ | $1.46$ |

</div>

- 같은 데이터의 표본 잡음은 $0.0255$입니다(표 42.3, $n=12$, 표본 $6000$).

<div class="sub-item">

CD와 유사우도는 근사로 잃는 것이 데이터 때문에 잃는 것보다 적습니다. 평균장 역전만 그 선을 넘습니다.

</div>

---
layout: prism
heading: 음의 상을 근사하는 방법 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 분포는 빨리 맞고 파라미터는 느리게 맞습니다. 표본을 늘릴 때 참 분포와의 KL은 로그–로그 기울기 $-1.03$으로 줄어듭니다.

- 근사의 오차와 표본의 오차를 나눠서 보고해야 합니다. 표본 잡음을 상쇄하면 CD-1과 평균장 역전의 차이가 네 배에서 33배로 벌어집니다.

- 차이는 강한 결합에서만 드러납니다. 약한 결합에서 잰 벤치마크로 방법을 고르면 안 됩니다.

- $\log(\text{오차})$ 대 $\log(\text{섞임 시간})$의 기울기가 표집을 쓰는 방법에서는 최대 $0.12$, 쓰지 않는 방법에서는 $1.5$ 이상입니다.

<div class="sub-item">

사슬이 느려서 생기는 실패와 근사식 자체가 성립하지 않아 생기는 실패는 다른 종류입니다.

</div>

- 학습률을 낮추는 것은 처방이 아닙니다. 편향은 잡음이 아니므로 걸음을 작게 해도 줄지 않습니다.

---
layout: prism
heading: "연습: 2스핀 계의 역문제"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 스핀 둘에 $E=-Js_1s_2$인 계입니다($h=0$).

- (a) 분배함수 $Z$와 $\langle s_1s_2\rangle$를 구하세요.

- (b) 데이터에서 $\langle s_1s_2\rangle_{\mathrm{데이터}}=c$를 관측했습니다. 정리 42.3.1의 정지 조건에서 최대우도 추정 $\hat J$를 구하세요.

- (c&#41; $\beta=1$, $c=0.6$일 때 $\hat J$의 값을 구하세요.

- (d) $c\to\pm1$이면 $\hat J$는 어떻게 됩니까? 지난주의 어느 현상과 같습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 2스핀 계의 역문제"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 같은 부호인 두 상태의 가중치는 $e^{\beta J}$, 다른 부호인 두 상태는 $e^{-\beta J}$입니다. $Z=4\cosh\beta J$, $\langle s_1s_2\rangle=\tanh\beta J$.

- (b) 정지 조건은 $c=\tanh\beta\hat J$이므로 $\hat J=\beta^{-1}\operatorname{artanh}(c)$입니다.

- (c&#41; $\operatorname{artanh}(0.6)=\tfrac12\log\tfrac{1.6}{0.4}=\log2\approx0.693$.

- (d) $\hat J\to\pm\infty$입니다. 경험 제약이 볼록 껍질의 경계에 붙으면 승수가 발산하는 것(41.4.3항)과 같은 현상입니다.

<div class="sub-item">

$\operatorname{artanh}$의 미분이 $1/(1-c^2)$이므로 $\hat J$의 오차는 $O\big(1/\sqrt{n(1-c^2)}\big)$입니다. 상관이 강할수록 결합 추정이 불안정합니다. 이것은 알고리즘이 아니라 문제의 성질입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역이징 문제와 볼츠만 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음의 상을 근사하는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">스핀 유리와 좌절</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">손실 지형과의 대응</span></p>
</div>
</div>

---
layout: prism
heading: 스핀 유리와 좌절 (1/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정의 42.4.1) [SK 모델]{.hl}: 모든 스핀이 서로 연결되고 결합이 독립 가우시안입니다. 식 (42.15):

$$
J_{ij}\sim\mathcal{N}\Big(0,\ \frac{J^2}{n}\Big),\quad J_{ij}=J_{ji},\quad J_{ii}=0
$$

<div class="sub-item">

결합은 한 번 뽑히면 고정됩니다(quenched).

</div>

- (정의 42.4.2) 폐회로의 결합 부호의 곱이 음수이면 그 회로는 [좌절(frustration)]{.hl}되었습니다.

<div class="sub-item">

모든 결합을 동시에 만족시키는 배열이 없습니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 17rem;" />

</div>
</div>

---
layout: prism
heading: 스핀 유리와 좌절 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 좌절은 예외가 아니라 무작위 결합의 기본 상태입니다. 결합 부호가 대칭이면 삼각형의 절반이 좌절됩니다.

<div class="sub-item">

$n=32$에서 삼각형 $4960$개 가운데 $0.5032$의 비율이 좌절되었습니다.

</div>

- 좌절이 골짜기를 만듭니다. $n$을 10에서 30으로 키우면 SK 모델에서 탐욕 하강이 도달하는 국소 최솟값이 3개에서 56개로 늡니다($\approx1.14^n$).

<div class="sub-item">

결합의 부호만 모두 양수로 바꾼 강자성 대조군은 모든 크기에서 하나입니다.

</div>

- 골짜기를 만드는 것은 결합의 크기가 아니라 결합끼리의 모순입니다.

- 결합의 대칭 $J_{ij}=J_{ji}$가 깨지면 에너지 함수 자체가 사라집니다. 골짜기, 장벽, 바닥 상태라는 어휘도 함께 사라집니다.

---
layout: prism
heading: 스핀 유리와 좌절 (3/3)
---

<div style="display:grid; grid-template-columns: 1.1fr 1fr; gap: 0.8rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정의 42.4.3) 같은 결합에서 독립으로 표집한 두 배열의 [겹침(overlap)]{.hl}. 식 (42.16):

$$
q_{ab}=\frac1n\sum_i s_i^a s_i^b
$$

- 파리지의 해: 낮은 온도에서 겹침 분포 $P(q)$가 연속적인 지지집합을 갖고 순수 상태들이 계층적으로 조직됩니다. [복제 대칭 깨짐]{.hl}입니다.

- 이 주장은 열역학 극한의 것입니다. 스핀 몇십 개의 실습에서는 초거리성이 확인되지 않았습니다.

<div class="sub-item">

못 봤다는 것과 없다는 것은 다릅니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 20rem;" />

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">역이징 문제와 볼츠만 학습</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">음의 상을 근사하는 방법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">스핀 유리와 좌절</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">손실 지형과의 대응</span></p>
</div>
</div>

---
layout: prism
heading: 손실 지형과의 대응 (1/2)
---

<div style="display:grid; grid-template-columns: 1fr 1.15fr; gap: 0.8rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 주장: 깊은 망의 손실 지형에도 임계점이 지수적으로 많고, 에너지에 따라 층을 이루며, 낮은 임계점일수록 극소점입니다.

- 유도에 쓰인 가정 다섯 가운데 넷이 실제 망에서 성립하지 않습니다(그림 42.10).

- 검증 가능한 예측이 확인된 사례가 없습니다. 이 대응은 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span> 등급입니다.

<div class="sub-item">

유비는 가설을 만드는 데 유용합니다. 금지되는 것은 유비를 근거로 삼는 것입니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 22rem;" />

</div>
</div>

---
layout: prism
heading: 손실 지형과의 대응 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 두 서술이 부딪칩니다.

<div class="sub-item">

서술 A (4.4.5항): 고차원에서 나쁜 국소 극소는 사실상 문제가 되지 않습니다. 임계점의 대부분은 안장점입니다.

</div>

<div class="sub-item">

서술 B (스핀 유리의 일반 그림): 골짜기가 지수적으로 많고 높은 장벽으로 갈려 있어, 동역학은 출발한 곳에 갇힙니다.

</div>

- 책은 세 가지 화해 시도를 나란히 둡니다.

<div class="sub-item">

무엇이 갇히는가가 다릅니다. 낮은 골짜기들의 손실이 비슷하다면, 갇히는 것과 나쁜 해에 머무는 것은 다른 일입니다.

</div>

<div class="sub-item">

골짜기가 손실이 낮은 경로로 연결되어 있습니다(40.5.5항). 책은 이 화해를 현재 가장 유력하다고 봅니다.

</div>

<div class="sub-item">

크기가 다릅니다. 과매개변수화 영역에서는 해가 연속체를 이루며, SK가 다루는 영역이 아닙니다.

</div>

- 어느 하나를 택하지 않습니다. 7부 마무리의 미해결 목록에 올라 있습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.4em; }
</style>

- 볼츠만 학습의 기울기는 데이터 적률과 모델 적률의 차입니다. 에너지 기반 모델 학습과 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>입니다.

- 비싼 것은 음의 상입니다. 근사의 오차와 표본의 오차를 나눠 보고하고, 강한 결합에서 방법을 비교합니다.

- 무작위 결합은 좌절을 만들고, 좌절은 골짜기를 지수적으로 많이 만듭니다.

- "손실 지형은 스핀 유리다"는 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다. 가정을 낱낱이 적고 각각이 성립하는지 확인하는 것이 판정 절차입니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 A · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">저장 용량과 연상 기억</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가드너 용량과 복제법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">홉필드 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">현대 홉필드와 어텐션</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">용량과 오기억</span></p>
</div>
</div>

---
layout: prism
heading: 가드너 용량과 복제법 (1/3)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- $N$차원 퍼셉트론이 무작위 패턴 $P$개를 저장할 수 있습니까? 구면 $\|w\|^2=N$ 위의 가중치에 대해 안정도는 식 (42.17):

$$
\Delta_\mu(w)=\frac{y^\mu\,(w\cdot\xi^\mu)}{\sqrt N}
$$

- (정의 42.5.1) [가드너 부피]{.hl}. 식 (42.18):

$$
V(\kappa)=\int_{\|w\|^2=N}dw\ \prod_{\mu=1}^{P}\Theta\big(\Delta_\mu(w)-\kappa\big)
$$

<div class="sub-item">

패턴 하나가 구면을 한 번 자릅니다. $V=0$이 되는 하중 $\alpha=P/N$이 용량입니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-08.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 11rem;" />

</div>
</div>

---
layout: prism
heading: 가드너 용량과 복제법 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 원하는 것은 $\langle\log V\rangle$인데 계산할 수 있는 것은 $\langle V^n\rangle$입니다. [복제 트릭(replica trick)]{.hl}은 식 (42.19):

$$
\langle\log V\rangle=\lim_{n\to0}\frac{\langle V^n\rangle-1}{n}
$$

<div class="sub-item">

$\langle V^n\rangle$에서 패턴 평균은 복제 사이의 겹침 $q_{ab}=w^a\cdot w^b/N$만의 함수가 됩니다. 변수 $N$개의 문제가 겹침 $n(n-1)/2$개의 문제로 바뀝니다.

</div>

- 정당화되지 않은 조작이 세 곳 있습니다.

<div class="sub-item">

정수 $n$에서 계산한 것을 실수 $n$으로 확장합니다.

</div>

<div class="sub-item">

$n\to0$과 $N\to\infty$의 순서를 바꿉니다.

</div>

<div class="sub-item">

$n<1$에서 안장점의 최대와 최소가 뒤바뀝니다.

</div>

- 그런데도 답이 맞습니다. 파리지 공식은 뒤에 엄밀히 증명되었고, $\alpha_c=2$는 커버의 조합 논증과 일치합니다.

---
layout: prism
heading: 가드너 용량과 복제법 (3/3)
---

<style>
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

<div style="display:grid; grid-template-columns: 1.8fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 복제 대칭 가정 아래 마진 $\kappa$의 용량. 식 (42.20):

$$
\frac{1}{\alpha_c(\kappa)} =(1+\kappa^2)\Phi(\kappa)+\kappa\,\phi(\kappa)
$$

- $\kappa=0$이면 $\alpha_c=2$입니다. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

<div class="sub-item">

조건: 무작위 패턴, 복제법.

</div>

- 실습: 유한 $N$의 전이점을 $1/N$에 대해 외삽하면 $\alpha_c=1.9811$입니다.

- 패턴에 상관을 넣으면 용량이 $2.03$에서 $0.60$으로 떨어집니다. 용량은 망의 성질이 아니라 (패턴, 표지) 쌍의 성질입니다.

</div>
<div>

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.85em;">

| 마진 $\kappa$ | $\alpha_c(\kappa)$ |
|---|---|
| $0.0$ | $2.0000$ |
| $0.25$ | $1.3646$ |
| $0.5$ | $0.9612$ |
| $1.0$ | $0.5196$ |
| $1.5$ | $0.3099$ |

</div>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가드너 용량과 복제법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">홉필드 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">현대 홉필드와 어텐션</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">용량과 오기억</span></p>
</div>
</div>

---
layout: prism
heading: 홉필드 망 (1/2)
---

<div style="display:grid; grid-template-columns: 1.45fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (정의 42.6.1) 대칭 결합 $W=W^\top$, $W_{ii}=0$. 에너지와 비동기 갱신:

$$
E(s)=-\tfrac12\,s^\top W s,\qquad s_i\leftarrow\operatorname{sgn}\Big(\sum_j W_{ij}s_j\Big)
$$

- [헵 규칙(Hebb rule)]{.hl}로 패턴 $\xi^1,\dots,\xi^K$를 저장합니다. 식 (42.24):

$$
W_{ij}=\frac1N\sum_{\mu=1}^{K}\xi_i^\mu\xi_j^\mu\quad(i\neq j)
$$

<div class="sub-item">

결합이 모든 쌍에 있는 이징 모델입니다. 다른 것은 결합을 어디서 얻느냐뿐입니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-09.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 16rem;" />

</div>
</div>

---
layout: prism
heading: 홉필드 망 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 상태가 $\xi^\nu$일 때 자리 $i$가 받는 장은 신호와 잡음의 합입니다. 식 (42.25):

$$
h_i=\underbrace{\frac{N-1}{N}\,\xi_i^\nu}_{\text{신호}} +\underbrace{\frac1N\sum_{\mu\neq\nu}\xi_i^\mu\sum_{j\neq i}\xi_j^\mu\xi_j^\nu}_{\text{잡음}}
$$

<div class="sub-item">

잡음이 신호를 넘지 않는 한 저장한 패턴이 고정점입니다.

</div>

- (정리 42.6.1) $W=W^\top$이고 $W_{ii}=0$이면 비동기 갱신은 에너지를 증가시키지 않습니다.

<div class="sub-item">

자리 $i$가 바뀌면 $\Delta E=-(s_i^{\text{new}}-s_i)\,h_i=-2|h_i|\leq0$입니다. 대칭성과 0 대각선을 각각 한 번씩 씁니다.

</div>

- 실습: 대칭 결합에서는 에너지가 한 번도 오르지 않았고, 비대칭 잡음을 섞자 1783번 가운데 895번(50.2%)이 올랐습니다.

---
layout: prism
heading: "플레이그라운드: 홉필드 망의 저장과 복원"
---

<HopfieldPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가드너 용량과 복제법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">홉필드 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">현대 홉필드와 어텐션</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">용량과 오기억</span></p>
</div>
</div>

---
layout: prism
heading: 현대 홉필드와 어텐션 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (정의 42.6.2) 패턴을 행으로 쌓은 $\Xi\in\mathbb{R}^{K\times d}$와 연속 상태 $x\in\mathbb{R}^d$. 식 (42.27):

$$
E(x)=-\frac1\beta\operatorname{lse}\big(\beta\,\Xi x\big)+\tfrac12\|x\|^2+\text{상수}, \qquad \operatorname{lse}(z)=\log\sum_\mu e^{z_\mu}
$$

- (정리 42.6.2) 오목–볼록 절차의 갱신은 식 (42.28):

$$
x^{\text{new}}=\Xi^\top\operatorname{softmax}\big(\beta\,\Xi x\big)
$$

- 질의 $Q=x^\top$, 열쇠 $K=\Xi$, 값 $V=\Xi$, 역온도 $\beta=1/\sqrt d$인 소프트맥스 어텐션 $\operatorname{softmax}(QK^\top/\sqrt d)\,V$와 같은 식입니다. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>

<div class="sub-item">

실습에서 두 식의 출력 차이는 $5.6\times10^{-16}$입니다. 근사도 유비도 아니고 기호를 바꿔 쓴 것입니다.

</div>

---
layout: prism
heading: 현대 홉필드와 어텐션 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-10.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 35rem;" />

- 식의 일치는 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>이지만, 트랜스포머가 연상 기억이라는 해석은 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다. 사영 $W_Q,W_K,W_V$가 있고, $\Xi$가 고정된 기억이 아니며, 한 걸음만 쓰고, $\beta$의 규약이 다릅니다.

<div class="sub-item">

실습에서 사영을 넣는 순간 복원률이 $1.000$에서 $0.000$으로 떨어졌습니다.

</div>

---
layout: prism
heading: "실험: 현대 홉필드 갱신과 어텐션"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
K, d = 8, 16
Xi = rng.choice([-1.0, 1.0], size=(K, d))    # 저장 패턴 (행)
x = Xi[2] + 0.6 * rng.normal(size=d)         # 패턴 2에 잡음을 섞은 질의
def softmax(z):
    e = np.exp(z - z.max()); return e / e.sum()
beta = 1 / np.sqrt(d)
hop = Xi.T @ softmax(beta * Xi @ x)          # 식 (42.28): 현대 홉필드 갱신
att = softmax(x @ Xi.T / np.sqrt(d)) @ Xi    # softmax(Q K^T / sqrt d) V
print("두 출력의 최대 차이 =", np.abs(hop - att).max())
for b in [0.05, beta, 1.0, 4.0]:
    p = softmax(b * Xi @ x)
    neff = np.exp(-(p * np.log(p + 1e-300)).sum())       # 유효 항 수
    ok = (np.sign(Xi.T @ p) == Xi[2]).mean()             # 패턴 2와 부호가 같은 비율
    print(f"beta = {b:.2f}   유효 항 수 = {neff:.2f}   복원 일치율 = {ok:.2f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가드너 용량과 복제법</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">홉필드 망</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">현대 홉필드와 어텐션</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">용량과 오기억</span></p>
</div>
</div>

---
layout: prism
heading: 용량과 오기억 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- (명제 42.7.1) 무작위 패턴 $K$개를 헵 규칙으로 저장하면 잡음 $\eta_i$는 근사적으로 분산 $\alpha=K/N$의 가우시안입니다. 자리 하나가 뒤집힐 확률은 식 (42.30):

$$
P_{\mathrm{err}}=\Phi\Big(-\frac{1}{\sqrt\alpha}\Big)
$$

- 뒤집힌 자리가 다시 잡음을 키우는 되먹임을 자기무모순으로 다루면 $\alpha_c\approx0.138$입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.78em;">

| 자리 | 값 | 무엇을 묻는가 | 가정 |
|---|---|---|---|
| 가드너 | $2N$ | 어떤 $w$가 존재하는가 | 무작위 패턴, 무작위 표지 |
| 홉필드 (헵) | $0.138N$ | 헵 규칙이 작동하는가 | 무작위 패턴, 비동기 갱신 |
| 현대 홉필드 | $\sim2^{cN}$ | 소프트맥스가 골라내는가 | 패턴 분리도, $\beta$ 고정 |

</div>

- 용량을 인용할 때는 저장 규칙, 회상 동역학, 패턴과 표지의 분포를 함께 밝힙니다.

---
layout: prism
heading: 용량과 오기억 (2/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (정리 42.7.2) 홀수 $\ell$개 패턴의 다수결은 $K/N\to0$ 극한에서 고정점입니다. 식 (42.33):

$$
\sigma=\operatorname{sgn}\big(\xi^{\mu_1}+\cdots+\xi^{\mu_\ell}\big)
$$

<div class="sub-item">

오기억은 사고가 아니라 헵 규칙의 구조적 귀결입니다.

</div>

- 실습($N=300$, $K=9$): 세 패턴 혼합의 $88.3\%$가 안정했고, 무작위 상태 200개 가운데 안정한 것은 0개였습니다.

- 현대 홉필드의 지수 용량은 $\beta$를 고정했을 때의 진술입니다($K_{\max}\approx2^{0.54N}$). $\beta=1/\sqrt N$으로 함께 줄이면 기울기가 크게 낮아집니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch42-tikz-11.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 17rem;" />

</div>
</div>

---
layout: prism
heading: "연습: 마진과 용량"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 식 (42.20): $\dfrac{1}{\alpha_c(\kappa)}=(1+\kappa^2)\Phi(\kappa)+\kappa\,\phi(\kappa)$. $\Phi(1)\approx0.8413$, $\phi(1)\approx0.2420$을 씁니다.

- (a) $\kappa=0$에서 $\alpha_c$를 구하세요.

- (b) $\kappa=1$에서 $\alpha_c$를 구하고 (a)와 비교하세요.

- (c&#41; 고정된 $w$에 대해 한 패턴이 마진 $\kappa$를 만족할 확률은 $1-\Phi(\kappa)$입니다. "패턴 $P$개가 독립이므로 남는 부피의 비는 $[1-\Phi(\kappa)]^P$"라는 추론은 어디가 틀렸습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 마진과 용량"
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- (a) $\Phi(0)=\tfrac12$이고 둘째 항이 $0$이므로 $1/\alpha_c=\tfrac12$, $\alpha_c=2$입니다.

- (b) $1/\alpha_c=2\times0.8413+0.2420=1.9246$이므로 $\alpha_c\approx0.52$입니다. 마진 $1$을 요구하면 용량이 4분의 1로 줄어듭니다.

- (c&#41; 같은 $w$가 모든 조건에 나오므로 조건들이 독립이 아닙니다. 그 추론대로라면 부피가 어떤 $P$에서도 양수여서 용량이라는 문턱이 생기지 않습니다.

<div class="sub-item">

마진과 용량의 교환은 마진 최대화(34.6절)와 같은 곡선의 양 끝입니다. "몇 개를 저장하는가"는 "얼마나 여유 있게"와 함께 말해야 합니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 가드너 용량 $\alpha_c=2$는 무작위 패턴과 복제법이라는 조건 아래의 <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> 결과입니다. 복제법은 비엄밀한 계산법이며, 결과가 독립적으로 확인되었는지를 함께 밝힙니다.

- 현대 홉필드 갱신과 소프트맥스 어텐션은 같은 식입니다. 그 식이 트랜스포머에서 연상 기억으로 쓰인다는 해석은 별개의 주장입니다.

- 용량은 하나의 수가 아닙니다. $2N$, $0.138N$, 지수는 서로 다른 것을 잽니다.

- 강의 뒤 읽기: 42.3–42.7절. 42.5.5항의 연습을 손으로 밟아 보기를 권합니다.

- 다음 주: 평균장 근사와 자기무모순 방정식, 혼돈의 가장자리와 학습 가능한 깊이(43.1–43.4절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
