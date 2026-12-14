---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module A4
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 A · 4주차: 캐비티, 동역학적 평균장, 무작위 행렬</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A3</span> <span style="color:#9aa0a6;">평균장 · 혼돈의 가장자리</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A4</span> <span class="text-gray-900 dark:text-gray-100">캐비티와 동역학적 평균장 · 무작위 행렬</span></p>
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
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">캐비티 방법과 신념 전파 (43.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">근사 메시지 전달과 상태 진화 (43.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">동역학적 평균장 이론 (43.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">평균장이 틀리는 경우 (43.7절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">마르첸코–파스투르 법칙 (44.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">귀무 모델로 쓰기 (44.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">반원 법칙과 자유 독립 (44.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가중치 스펙트럼 진단 (44.3절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 평균장은 시행 분포를 곱 형태로 제한한 변분 계산이며, 버리는 것은 연결 상관 $\langle s_is_j\rangle-m_im_j$입니다.

- 자기무모순 방정식 $m=\tanh(\beta Jzm)$의 갈퀴 분기가 상전이입니다.

- 같은 구조가 신호 전파에 있습니다. $\chi=\sigma_w^2\,\mathbb{E}[\phi'(\sqrt{q^\star}z)^2]$, $\xi=-1/\log\chi$이고 $\chi=1$에서 상관 길이가 발산합니다.

- 평균장 신호 전파 ↔ 깊이 예산은 <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>이며, 실험이 지지하는 것은 단조 관계까지였습니다.

<div class="sub-item">

오늘은 평균장이 버린 상관을 일부 되찾는 방법, 시간을 넣는 방법, 그리고 평균장이 틀리는 조건을 다룹니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 변수를 하나 지운 계에서 방정식을 세우면 무엇을 되찾습니까? 그 방법은 언제 정확합니까?

- 표본이 충분하다는 것과 학습할 수 있다는 것은 같은 주장입니까?

- 고차원 SGD 궤적을 스칼라 두 개로 줄일 수 있는 조건은 무엇입니까?

- 아무 신호가 없는 행렬의 고윳값은 어디에 놓입니까? 그 기준선을 어떻게 씁니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">캐비티 방법과 신념 전파</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사 메시지 전달과 상태 진화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">동역학적 평균장 이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장이 틀리는 경우</span></p>
</div>
</div>

---
layout: prism
heading: 캐비티 방법과 신념 전파 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 40rem;" />

- 왼쪽에서 오른쪽으로 갈수록 가정을 하나씩 되돌려 상관을 되찾습니다. 정확해지는 조건은 배위수에서 그래프 모양으로, 다시 행렬 분포로 옮겨 갑니다(그림 43.10).

---
layout: prism
heading: 캐비티 방법과 신념 전파 (2/3)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (정의 43.5.1) 자리 $i$를 제거한 계에서 이웃 $j$의 주변분포가 [캐비티 주변분포]{.hl} $q^{(i)}_j$입니다. 이징에서는 캐비티 자화 $m^{(i)}_j$ 하나로 요약됩니다.

- $i$를 다시 넣으면 $i$가 받는 장은 $\sum_j J_{ij}m^{(i)}_j$입니다.

- 평균장과의 차이는 한 글자입니다. 평균장은 $m^{(i)}_j$ 자리에 $m_j$를 씁니다.

<div class="sub-item">

$i$를 빼도 이웃이 달라지지 않는다고 가정하는 것입니다. 캐비티는 그 차이를 추적해 상관을 일부 되찾습니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 11rem;" />

</div>
</div>

---
layout: prism
heading: 캐비티 방법과 신념 전파 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 캐비티 방정식을 변 위의 메시지로 쓰면 [신념 전파(belief propagation)]{.hl}입니다. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> 식 (43.11):

$$
u_{i\to j}=\operatorname{artanh}\Big[\tanh(\beta J_{ij})\,\tanh\Big(\beta h_i+\sum_{k\in\partial i\setminus j}u_{k\to i}\Big)\Big]
$$

- (정리 43.5.1) 인자 그래프가 나무이면 고정점이 유일하고, 그 고정점에서 계산한 $m_i$가 정확한 주변 자화입니다.

<div class="sub-item">

나무에서는 한 자리를 빼면 이웃들이 실제로 끊기므로 독립 가정이 사실이 됩니다.

</div>

- 실습: 마디 열넷의 나무에서 오차가 배정밀도 반올림 수준이고, 변 하나를 더해 고리를 만들면 소수 둘째 자리로 뜁니다.

<div class="sub-item">

고리 신념 전파의 고정점은 베테 자유 에너지의 정류점입니다. 틀린 답이라기보다 다른 목적함수의 정확한 답입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">캐비티 방법과 신념 전파</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">근사 메시지 전달과 상태 진화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">동역학적 평균장 이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장이 틀리는 경우</span></p>
</div>
</div>

---
layout: prism
heading: 근사 메시지 전달과 상태 진화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 희소 신호 복원: $y=Ax_0$, $A\in\mathbb{R}^{m\times n}$의 성분은 분산 $1/m$인 i.i.d. 가우시안, 측정 비율 $\delta=m/n$.

- [근사 메시지 전달(AMP)]{.hl}. 식 (43.12), $\eta$는 소프트 임계:

$$
x^{t+1}=\eta\big(x^t+A^\top z^t;\ \alpha\tau_t\big),\qquad z^{t+1}=y-Ax^{t+1}+\frac{\|x^{t+1}\|_0}{m}\,z^t
$$

<div class="sub-item">

마지막 항이 온사거 항입니다. 캐비티 논법에서 나오는 보정입니다.

</div>

- (명제 43.5.2) [상태 진화]{.hl}: $n\to\infty$에서 유효 잡음 수준이 스칼라 재귀를 따릅니다. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

$$
\tau_{t+1}^2=\sigma^2+\frac{1}{\delta}\,\mathbb{E}\big[(\eta(X+\tau_tZ;\alpha\tau_t)-X)^2\big]
$$

<div class="sub-item">

$n$차원 알고리즘의 성능이 자유 파라미터 없이 스칼라 재귀 하나로 예측됩니다.

</div>

---
layout: prism
heading: 근사 메시지 전달과 상태 진화 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (정의 43.5.2) 정보 이론적으로 복원 가능한 영역과 다항 시간 알고리즘이 성공하는 영역의 차이가 [통계–계산 격차]{.hl}입니다.

<div class="sub-item">

실습: 희소도 $\rho=0.1$에서 정보 이론적 하한은 $\delta>0.1$인데 AMP는 $\delta\approx0.39$부터 성공합니다. 조율 상수까지 최적화한 이론 문턱은 $\delta\approx0.329$입니다.

</div>

- 표본이 충분하다는 것과 학습할 수 있다는 것은 다른 주장입니다. 표본 복잡도만으로는 이 구분을 하지 못합니다.

- 행렬의 열 상관을 올리면 AMP의 오차가 자릿수로 폭발합니다. 온사거 항은 i.i.d. 가우시안 가정에서 유도된 보정이고, 틀린 보정은 없는 보정보다 나쁩니다.

<div class="sub-item">

알고리즘을 옮겨 쓸 때는 알고리즘이 세운 가정을 먼저 옮겨야 합니다. 코드는 어디서든 돌아가지만 유도는 그렇지 않습니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">캐비티 방법과 신념 전파</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사 메시지 전달과 상태 진화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">동역학적 평균장 이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">평균장이 틀리는 경우</span></p>
</div>
</div>

---
layout: prism
heading: 동역학적 평균장 이론 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 평형이 아니라 시간을 다룹니다. $N$차원 파라미터의 궤적 대신 몇 개의 요약량이 닫힌 방정식을 따르는지 봅니다. 책은 결과와 축소판만 싣습니다.

- 축소판: 교사 $w^\star$, 입력 $x\sim\mathcal{N}(0,I/N)$, 표적 $y=w^\star\cdot x$, 온라인 갱신 $w\leftarrow w+\eta(y-w\cdot x)x$. 식 (43.14):

$$
R=\frac{w\cdot w^\star}{N},\qquad Q=\frac{w\cdot w}{N},\qquad \varepsilon_g=\tfrac12(Q-2R+1)
$$

- (명제 43.6.1) $\alpha=t/N$을 시간으로 두면 $N\to\infty$에서 식 (43.15):

$$
\frac{dR}{d\alpha}=\eta\,(1-R),\qquad \frac{dQ}{d\alpha}=2\eta\,(R-Q)+\eta^2\,(1-2R+Q)
$$

<div class="sub-item">

$N$차원 확률 동역학이 2차원 결정론적 흐름이 됩니다.

</div>

---
layout: prism
heading: 동역학적 평균장 이론 (2/3)
---

<div style="display:grid; grid-template-columns: 1.75fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 방정식이 닫히는 이유는 하나입니다. 걸음마다 새 표본을 쓰므로 갱신에 쓰이는 $x$가 현재 $w$와 독립입니다.

- 데이터가 $P$개뿐이면 같은 $x$가 되풀이 쓰이고, $w$는 이미 그 $x$에 맞춰져 있습니다.

<div class="sub-item">

[기억 커널]{.hl}: 갱신이 과거 상태에 의존하게 되어 미분 방정식이 적분–미분 방정식이 됩니다.

</div>

<div class="sub-item">

[유효 잡음]{.hl}: 데이터 재사용이 만드는 상관된 잡음이 색을 갖는 가우시안 과정으로 나타납니다.

</div>

- 비마르코프성은 데이터 재사용에서 옵니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-08.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 13rem;" />

</div>
</div>

---
layout: prism
heading: 동역학적 평균장 이론 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- 실습: $N=4000$의 온라인 SGD 궤적이 식 (43.15)의 수치해와 겹칩니다. $N$을 키우면 차이가 멱으로 줄어듭니다(기울기 $-0.41$).

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.78em;">

| 축약이 성립하는 조건 | 실제 딥러닝에서 |
|---|---|
| 걸음마다 새 표본 | 거의 아님 (여러 에폭 학습) |
| 입력이 등방 가우시안 | 아님 (상관된 자연 데이터) |
| 교사–학생이 같은 구조 | 아님 (참 함수를 모름) |
| 활성이 선형 | 아님 |
| 차원 $\to\infty$ | 유한 |
| 걸음 폭이 $O(1)$ | 일정 조정 사용 |

</div>

- 신경 접선 커널(35장)은 모델을 선형화하고 특징이 움직이지 않습니다. 동역학적 평균장은 동역학을 축약하며 특징이 움직이는 영역도 다룰 수 있습니다.

---
layout: prism
heading: "플레이그라운드: 온라인 SGD와 축약 방정식"
---

<OnlineSgdPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">캐비티 방법과 신념 전파</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">근사 메시지 전달과 상태 진화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">동역학적 평균장 이론</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">평균장이 틀리는 경우</span></p>
</div>
</div>

---
layout: prism
heading: 평균장이 틀리는 경우 (1/2)
---

<div style="display:grid; grid-template-columns: 1.4fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (정의 43.7.1) 평균장 임계 지수가 정확해지는 최소 차원이 [상부 임계 차원]{.hl}입니다. 이징 부류에서 $d_c=4$입니다.

- (명제 43.7.1) [긴즈부르크 판정]{.hl}: 상관 부피 안의 질서 변수 요동이 질서 변수의 제곱보다 작아야 합니다. 식 (43.16):

$$
|t|^{(d-4)/2}\ \ll\ 1
$$

<div class="sub-item">

$d>4$에서는 $t\to0$일 때 언제나 만족되고, $d<4$에서는 반드시 깨집니다.

</div>

- 맞을 수 있는 것은 보편적인 양인 지수뿐입니다. 임계 온도는 어느 차원에서도 맞지 않습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch43-tikz-09.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 16rem;" />

</div>
</div>

---
layout: prism
heading: 평균장이 틀리는 경우 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.78em;">

| 딥러닝에서 깨지는 곳 | 무엇이 깨지는가 | 확인한 곳 |
|---|---|---|
| 유한 폭 | 요동이 $1/\sqrt n$로만 줄어듭니다 | 43.3.5항 |
| 상관된 입력 | i.i.d. 가정이 깨져 재귀가 달라집니다 | 43.5.6항 |
| 학습 후기 | 가중치가 독립이 아니게 됩니다 | 43.4.6항 |
| 잔차 구조 | 야코비안에 $I$가 더해집니다 | 7.4.5항 |
| 정규화 층 | 길이 재귀 자체가 사라집니다 | 7.4.5항 |
| 데이터 재사용 | 동역학이 비마르코프가 됩니다 | 43.6.6항 |

</div>

- 물리에는 언제 깨지는지를 미리 계산하는 판정식이 있고, 딥러닝에는 없습니다. 그래서 책은 매 절마다 측정을 붙입니다.

- 인용 규칙: 어느 극한인가, 무엇이 정확해지는가, 유한한 계에서 확인했는가. 하나라도 빠지면 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>으로 취급합니다.

---
layout: prism
heading: "연습: 축약 방정식 유도하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 갱신은 $w\leftarrow w+\eta(y-w\cdot x)x$, $y=w^\star\cdot x$, $x\sim\mathcal{N}(0,I/N)$, $\|w^\star\|^2=N$입니다.

- (a) $\Delta R=\tfrac1N\Delta w\cdot w^\star$의 기댓값을 $\mathbb{E}[xx^\top]=I/N$으로 계산하고 $dR/d\alpha$를 구하세요.

- (b) $R(0)=0$일 때 $R(\alpha)$를 구하세요.

- (c&#41; 식 (43.15)의 고정점 $(R,Q)$와 그때의 $\varepsilon_g$를 구하세요. $Q$의 방정식이 안정하려면 $\eta$가 어떤 범위여야 합니까?

- (d) (a)에서 $x$가 $w$와 독립이라는 것을 어디에서 썼습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 축약 방정식 유도하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $\Delta w=\eta\,x\,x^\top(w^\star-w)$이므로 $\mathbb{E}[\Delta R]=\tfrac{\eta}{N}\cdot\tfrac1N(w^\star-w)\cdot w^\star=\tfrac{\eta}{N}(1-R)$입니다. $\Delta\alpha=1/N$이므로 $dR/d\alpha=\eta(1-R)$입니다.

- (b) $R(\alpha)=1-e^{-\eta\alpha}$.

- (c&#41; $R=1$을 넣으면 $(2\eta-\eta^2)(1-Q)=0$이므로 $Q=1$, $\varepsilon_g=0$입니다. $Q$의 계수 $-2\eta+\eta^2$이 음수여야 하므로 $0<\eta<2$입니다.

- (d) $\mathbb{E}[xx^\top(w^\star-w)]=\mathbb{E}[xx^\top](w^\star-w)$로 기댓값을 갈라 쓴 자리입니다. 데이터를 되쓰면 이 등호가 성립하지 않습니다.

<div class="sub-item">

$\Delta Q$에서는 $\|\Delta w\|^2$ 항도 $O(1/N)$이어서 남습니다. 시간이 $N$번 흐르므로 버리면 $\eta^2$ 항이 사라집니다.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 캐비티 방법은 한 자리를 뺀 계에서 방정식을 세워 평균장이 버린 상관을 일부 되찾습니다. 신념 전파와 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>이고 나무에서 정확합니다.

- 조밀한 무작위 행렬에서는 근사 메시지 전달이 되고, 성능이 스칼라 재귀로 예측됩니다. 정보는 충분한데 알고리즘이 찾지 못하는 띠가 있습니다.

- 온라인 SGD의 궤적은 스칼라 두 개로 줄어듭니다. 데이터를 되쓰면 그 축약이 깨집니다.

- 같은 절차를 네 번 했습니다. 절차는 같고 정당화는 매번 새로 해야 합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 A · 4주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">무작위 행렬: 기준선으로서의 스펙트럼</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">마르첸코–파스투르 법칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">귀무 모델로 쓰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반원 법칙과 자유 독립</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가중치 스펙트럼 진단</span></p>
</div>
</div>

---
layout: prism
heading: 마르첸코–파스투르 법칙 (1/3)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- $X$가 $n\times p$이고 성분이 독립, 평균 $0$, 분산 $\sigma^2$입니다. 표본 공분산은 식 (44.1):

$$
S=\frac{1}{n}X^\top X
$$

- (정의 44.1.1) [마르첸코–파스투르(MP) 분포]{.hl}. 식 (44.2):

$$
\rho(x)=\frac{\sqrt{(\lambda_+-x)(x-\lambda_-)}}{2\pi\sigma^2\lambda x},\quad \lambda_\pm=\sigma^2(1\pm\sqrt\lambda)^2
$$

<div class="sub-item">

$\lambda>1$이면 $0$에서의 점질량 $1-1/\lambda$가 더해집니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 17rem;" />

</div>
</div>

---
layout: prism
heading: 마르첸코–파스투르 법칙 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (정리 44.1.1) $n,p\to\infty$, $p/n\to\lambda$이면 $S$의 경험 고윳값 분포가 MP 분포로 약수렴합니다. 4차 적률이 유한하면 최대 고윳값도 $\lambda_+$로 수렴합니다.

- 성분의 분포가 들어오지 않습니다. 분산만 들어옵니다.

<div class="sub-item">

가중치를 어떤 분포로 초기화했든 초기 스펙트럼은 같습니다.

</div>

- 종횡비 $\lambda=p/n$이 폭을 정합니다.

<div class="sub-item">

데이터가 부족할수록 신호가 없어도 고윳값이 넓게 퍼집니다. 표본 공분산을 그대로 믿으면 안 되는 이유의 정량적 형태입니다.

</div>

- 벌크에는 끝이 있습니다. $\lambda_+$ 위에 고윳값이 나오면 잡음으로 설명되지 않습니다.

---
layout: prism
heading: 마르첸코–파스투르 법칙 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- [스틸체스 변환(Stieltjes transform)]{.hl} $m(z)=\int\frac{\rho(x)}{x-z}\,dx$에 대한 방정식을 세워 풉니다. (명제 44.1.2) 식 (44.4):

$$
\lambda\sigma^2 z\,m(z)^2+\big(z-\sigma^2(1-\lambda)\big)\,m(z)+1=0
$$

- 증명의 뼈대는 한 자리를 빼고 남은 계에서 재는 것입니다. 캐비티 방법과 같은 절차이며 같은 항등식을 씁니다. <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>

- $\lambda=1$이면 $\lambda_-=0$이고 밀도가 $\rho(x)\simeq\dfrac{1}{\pi\sqrt x}$로 발산합니다. $\lambda\to1^-$에서 조건수 $\lambda_+/\lambda_-$가 발산합니다.

<div class="sub-item">

최소제곱해는 $S^{-1}$을 쓰므로 조건수가 오차 증폭률입니다. 능형 회귀는 아래 끝을 밀어 올립니다. 이중 하강(33.4절)에서 $p/n=1$이 특별한 자리인 이유입니다.

</div>

---
layout: prism
heading: "플레이그라운드: 표본 공분산의 스펙트럼"
---

<MpPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마르첸코–파스투르 법칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">귀무 모델로 쓰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반원 법칙과 자유 독립</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가중치 스펙트럼 진단</span></p>
</div>
</div>

---
layout: prism
heading: 귀무 모델로 쓰기 (1/2)
---

<div style="display:grid; grid-template-columns: 1.8fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- MP는 예측이 아니라 기준선입니다. 관측 스펙트럼을 설명하려는 것이 아니라 빼려는 것입니다.

- 절차:

<div class="sub-item">

종횡비를 셉니다. $W$가 $a\times b$이면 $n=\max(a,b)$, $p=\min(a,b)$로 두고 $s_i^2/n$을 스펙트럼으로 삼습니다.

</div>

<div class="sub-item">

분산을 벌크에서 추정합니다. 전체 성분의 표본 분산은 이상치에 오염됩니다.

</div>

<div class="sub-item">

벌크 끝 $\lambda_+$를 계산하고 그 위를 셉니다.

</div>

- MP 벌크 ↔ 초기화 스펙트럼은 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>입니다. 학습된 가중치에서는 독립 가정이 이미 깨져 있습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 12rem;" />

</div>
</div>

---
layout: prism
heading: 귀무 모델로 쓰기 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (명제 44.1.3) 모집단 공분산이 $\sigma^2(I+s\,uu^\top)$이면 최대 고윳값은 식 (44.6):

$$
\mu_{\max}\to \begin{cases} \sigma^2(1+\sqrt\lambda)^2, & s\leq\sqrt\lambda,\\[2pt] \sigma^2(1+s)\Big(1+\dfrac{\lambda}{s}\Big), & s>\sqrt\lambda \end{cases}
$$

<div class="sub-item">

$s\leq\sqrt\lambda$인 신호는 벌크에 묻힙니다. 정보가 없는 것이지 방법이 나쁜 것이 아닙니다.

</div>

- 실습: 가우시안, 라데마허, $t(3)$ 성분이 모두 같은 벌크로 갑니다(KS $0.0037$, $0.0035$, $0.0191$).

- 독립 가정이 깨지면 곧바로 틀립니다. AR(1) 상관을 $0.8$까지 올리면 KS가 140배가 됩니다.

<div class="sub-item">

모집단 고윳값 분포 $H$를 받는 일반형, 식 (44.5)로 갈아타면 다시 맞습니다. 첫걸음은 귀무 모델이 무엇을 가정하는지 적는 것입니다.

</div>

---
layout: prism
heading: "실험: MP 벌크와 스파이크의 검출 문턱"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
n, p = 800, 400; lam = p / n                              # 종횡비 0.5
lo, hi = (1 - np.sqrt(lam))**2, (1 + np.sqrt(lam))**2     # 벌크 끝 (sigma^2 = 1)
print(f"벌크 끝: {lo:.3f}, {hi:.3f}   검출 문턱 sqrt(lambda) = {np.sqrt(lam):.3f}")
for s in [0.0, 0.5, 1.0, 2.0]:                            # 모집단 스파이크 세기
    X = rng.normal(size=(n, p)); X[:, 0] *= np.sqrt(1 + s)
    ev = np.linalg.eigvalsh(X.T @ X / n)
    pred = (1 + s) * (1 + lam / s) if s > np.sqrt(lam) else hi   # 식 (44.6)
    print(f"s = {s:.1f}   최대 고윳값 = {ev[-1]:.3f}   예측 = {pred:.3f}   "
          f"둘째 고윳값 = {ev[-2]:.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마르첸코–파스투르 법칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">귀무 모델로 쓰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">반원 법칙과 자유 독립</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가중치 스펙트럼 진단</span></p>
</div>
</div>

---
layout: prism
heading: 반원 법칙과 자유 독립 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정리 44.2.1, 위그너 반원 법칙) $N\times N$ 실대칭 행렬의 성분이 독립이고 평균 $0$, 분산 $\sigma^2/N$이면 경험 고윳값 분포가 식 (44.7)로 약수렴합니다:

$$
\rho_{\mathrm{sc}}(x)=\frac{\sqrt{4\sigma^2-x^2}}{2\pi\sigma^2},\qquad |x|\leq2\sigma
$$

- (정리 44.2.2) MP에서 $x=1+\sqrt\lambda\,t$로 바꾸면 $\lambda\to0$에서 $t$의 분포가 표준 반원으로 수렴합니다.

<div class="sub-item">

표본이 차원보다 훨씬 많으면 표본 공분산은 참값 주위의 작은 요동이고, 그 요동이 반원을 그립니다.

</div>

- 고윳값은 서로 밀어냅니다. $2\times2$ 가우시안 직교 앙상블에서 간격의 분포는 $p(s)\propto s\,e^{-s^2/4}$이고 $p(0)=0$입니다.

<div class="sub-item">

무작위 행렬의 고윳값은 독립인 수의 모음이 아닙니다. 그래서 벌크가 이론값 주위로 단단히 조여듭니다.

</div>

---
layout: prism
heading: 반원 법칙과 자유 독립 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 38rem;" />

- (정의 44.2.1) [자유 독립]{.hl}: $\tau(A)=\tau(B)=0$이면 $\tau(ABAB)=0$입니다. 고전 독립이라면 $\mathbb{E}[a^2]\mathbb{E}[b^2]\neq0$입니다. 자유 합에서는 R-변환이 더해집니다: $R_{A+B}=R_A+R_B$.

<div class="sub-item">

자유 독립은 스펙트럼이 아니라 고유기저의 배치가 만듭니다. 층을 쌓는 것은 행렬을 곱하는 것이고, 그 언어가 자유 확률입니다(44.5절).

</div>

---
layout: prism
heading: 반원 법칙과 자유 독립 (3/3)
---

<style>
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.6rem; }
</style>

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 벌크와 가장자리는 다른 속도로 수렴합니다(표 44.2).

<div style="margin: 0.3rem auto 0 auto; width: 100%; font-size: 0.8em;">

| | 벌크 | 가장자리 |
|---|---|---|
| 지표 | 경험 분포와의 KS | 최대 고윳값의 요동 |
| 측정 기울기 | $-0.861$ | $-0.431$ |
| 이론 축척 | 고윳값 반발로 빠름 | $N^{-2/3}$ |

</div>

- 최대 고윳값은 규격화하면 트레이시–위덤 분포로 수렴합니다.

- 이상치 판정선은 $\lambda_+$에 가장자리 요동의 몇 배를 더한 자리에 둡니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 17rem;" />

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">마르첸코–파스투르 법칙</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">귀무 모델로 쓰기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반원 법칙과 자유 독립</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가중치 스펙트럼 진단</span></p>
</div>
</div>

---
layout: prism
heading: 가중치 스펙트럼 진단 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 40rem;" />

- 무작위 단계에서는 MP가 그대로 맞고 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>, 이상치가 생기면 스파이크 모델이 위치까지 설명하며 <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>, 무거운 꼬리가 나타나면 그것을 설명하는 이론이 없습니다 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>.

<div class="sub-item">

왼쪽에서 오른쪽으로 갈수록 관측은 뚜렷해지고 이론은 약해집니다(그림 44.7).

</div>

---
layout: prism
heading: 가중치 스펙트럼 진단 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 실습: 초기화에서 벌크 위 고윳값은 0개입니다. 학습하면 둘째 층의 이상치가 $0\to17\to30\to34$개로 늡니다. 같은 시점에 첫째 층은 3개입니다.

<div class="sub-item">

지수 하나의 절댓값보다 층 사이의 비교가 안전합니다.

</div>

- 꼬리 지수는 잘 나오는데 판정은 나오지 않습니다. 로그정규에서 뽑은 표본도 $\alpha=2.06$, KS $0.060$이라는 그럴듯한 적합을 줍니다.

- "꼬리가 멱법칙이다"라는 주장에 필요한 것(표 44.3): 절단점 $x_{\min}$과 꼬리 표본 수, 대안 분포와의 비교, 대조군(가짜 멱법칙).

<div class="sub-item">

로그–로그 그림, 적합된 지수, 적합의 KS 거리만으로는 충분하지 않습니다.

</div>

- 스펙트럼 지표와 시험 성능의 상관은 보고되었으나 인과는 확립되지 않았습니다. 무거운 꼬리 ↔ 암묵적 정칙화는 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다.

---
layout: prism
heading: "연습: 벌크 끝과 검출 문턱"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- $W\in\mathbb{R}^{a\times b}$ ($a\geq b$)의 성분이 $\mathcal{N}(0,\sigma^2)$이고, $\lambda=b/a$, 스펙트럼은 $s_i^2/a$입니다.

- (a) 벌크의 폭 $\lambda_+-\lambda_-$를 $\sigma^2$과 $\lambda$로 쓰세요.

- (b) $a=b=512$, $\sigma^2=2/a$(허 초기화)일 때 $\lambda_+$를 계산하세요.

- (c&#41; $\sigma^2=1$, $\lambda=0.5$입니다. 모집단 스파이크 $s=0.5$와 $s=2$에서 최대 고윳값의 극한을 각각 구하세요.

- (d) $\sigma^2$을 전체 성분의 표본 분산으로 추정하면 이상치 판정은 어느 방향으로 틀립니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 벌크 끝과 검출 문턱"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) $\sigma^2\big[(1+\sqrt\lambda)^2-(1-\sqrt\lambda)^2\big]=4\sigma^2\sqrt\lambda$.

- (b) $\lambda=1$이므로 $\lambda_+=4\sigma^2=8/512\approx0.0156$입니다.

- (c&#41; 문턱은 $\sqrt{0.5}\approx0.707$입니다. $s=0.5$는 문턱 아래이므로 $\mu_{\max}\to(1+\sqrt{0.5})^2\approx2.914$로 벌크 끝에 묻힙니다. $s=2$는 $\mu_{\max}\to3\times(1+0.25)=3.75$입니다.

- (d) 표본 분산이 이상치에 끌려 올라가 $\lambda_+$가 과대추정됩니다. 이상치가 실제보다 적게 검출됩니다. 벌크의 중앙값을 MP 중앙값에 맞추는 쪽이 안전합니다.

<div class="sub-item">

강건 추정이 필요한 이유는 판정의 방향을 바꾸기 때문입니다.

</div>

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 신호가 없는 행렬의 스펙트럼은 종횡비와 분산만으로 정해집니다. MP는 예측이 아니라 빼기 위한 기준선입니다.

- 신호는 $\sqrt\lambda$를 넘어야 벌크 밖으로 나옵니다. 벌크는 빨리 수렴하고 가장자리는 느리게 수렴합니다.

- 학습된 가중치의 스펙트럼은 벌크에서 벗어납니다. 이상치까지는 이론이 있고, 무거운 꼬리의 해석은 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다.

- 강의 뒤 읽기: 43.5–43.7절, 44.1–44.3절.

- 다음 주: 헤시안 스펙트럼과 등거리성(44.4–44.5절), 임계성과 멱법칙, 재규격화군 유비(45.4–45.5절), 7부 마무리.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
