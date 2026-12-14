---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module A5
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 A · 5주차: 헤시안 스펙트럼, 임계성, 7부 마무리</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A4</span> <span style="color:#9aa0a6;">캐비티와 동역학적 평균장 · 무작위 행렬</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">A5</span> <span class="text-gray-900 dark:text-gray-100">헤시안 스펙트럼 · 임계성 · 7부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">헤시안의 벌크와 이상치 (44.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">추정기와 파라미터화 (44.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">곱 행렬과 등거리성 (44.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">ReLU의 계수 붕괴 (44.5절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">멱법칙 주장을 검사하는 절차 (45.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임계성 주장의 기준 (45.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">재규격화군과 그 유비 (45.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">7부 마무리</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 2em; }
</style>

- 신호가 없는 행렬의 스펙트럼은 MP 분포를 따릅니다. 벌크 끝은 $\lambda_\pm=\sigma^2(1\pm\sqrt\lambda)^2$이고, 신호는 $\sqrt\lambda$를 넘어야 벌크 밖으로 나옵니다.

- 자유 독립인 행렬의 합과 곱은 스펙트럼을 계산할 수 있습니다. 자유 독립은 고유기저의 배치가 만듭니다.

- 임계 조건 $\chi=1$에서 상관 길이 $\xi=-1/\log\chi$가 발산합니다(43.3절).

<div class="sub-item">

오늘 앞부분은 이 도구를 헤시안과 야코비안에 씁니다. 뒷부분은 7부 전체에서 쓴 판정 절차를 정리합니다.

</div>

- 1차원 이징의 상관 길이는 $\xi=-1/\log\tanh\beta J$였습니다(42.1절). 오늘 이 식이 재규격화군 변환에서 다시 나옵니다.

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 헤시안 스펙트럼의 벌크와 이상치 가운데 어디까지가 유도되고 어디부터가 관측입니까?

- 임계 초기화는 야코비안 특잇값의 무엇을 고정하고 무엇을 고정하지 않습니까?

- "멱법칙을 따른다"는 주장은 무엇을 통과해야 합니까?

- 매력적인 유비를 만났을 때 어떤 순서로 판정합니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">헤시안의 벌크와 이상치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추정기와 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">곱 행렬과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">ReLU의 계수 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 헤시안의 벌크와 이상치 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 반복해서 보고되는 그림: $0$ 근처에 몰린 큰 벌크, 그 위에 떨어진 소수의 이상치, 그리고 클래스 수 근처인 이상치의 개수.

- 교차엔트로피 손실의 헤시안은 두 항으로 쪼개집니다. 식 (44.12):

$$
H=\underbrace{\frac1n\sum_i J_i^\top \Lambda_i J_i}_{G\ (\text{가우스–뉴턴})} +\underbrace{\frac1n\sum_i\sum_c \frac{\partial\ell}{\partial f_c}\nabla^2 f_{ic}}_{R\ (\text{잔차})}
$$

<div class="sub-item">

$J_i\in\mathbb{R}^{C\times P}$는 로짓의 야코비안이고 $\Lambda_i=\operatorname{diag}(p_i)-p_ip_i^\top$입니다.

</div>

- (정의 44.4.1) $G$가 [가우스–뉴턴 행렬]{.hl}입니다. $G\succeq0$이고, 교차엔트로피에서는 피셔 정보 행렬과 같습니다.

<div class="sub-item">

음의 고윳값은 전부 $R$에서 옵니다. $R$의 크기는 손실의 크기에 비례합니다.

</div>

---
layout: prism
heading: 헤시안의 벌크와 이상치 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 36rem;" />

- (정리 44.4.1) 표본마다 선형 관계가 정확히 하나 있으므로 식 (44.14): $\operatorname{rank}G\leq\min(P,\ n(C-1))$. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

<div class="sub-item">

과매개변수화된 망에서 $P\gg n(C-1)$이면 $G$는 대부분의 방향에 대해 $0$입니다. 벌크와 이상치의 존재는 유도되고, "개수가 클래스 수와 같다"는 유도되지 않습니다.

</div>

---
layout: prism
heading: 헤시안의 벌크와 이상치 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 실습(44.4.5항): $(C,n)$을 바꾸어 재면 가우스–뉴턴 항의 계수가 상한 $\min(P,n(C-1))$을 정확히 포화합니다.

- 클래스 구조는 고유벡터에 있고 고윳값에는 없습니다. 상위 $C-1$개 고유벡터가 클래스 부분공간에 담기는 에너지가 $0.674$, 그다음 $C$개는 $0.061$입니다. 고윳값에는 틈이 거의 없습니다.

<div class="sub-item">

신경 붕괴(23.1절)와 같은 대상을 다른 각도에서 본 것입니다. 그 구조가 보이는 학습 구간은 좁습니다.

</div>

- 음의 고윳값 비율은 $0.479$에서 $0.220$으로 줄지만 사라지지 않습니다. 도달한 지점은 국소 최소가 아니라 안장에 가깝습니다(4.4.4항).

<div class="sub-item">

"음의 고윳값이 있다"와 "탈출할 수 있다"는 다른 문장입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">헤시안의 벌크와 이상치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">추정기와 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">곱 행렬과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">ReLU의 계수 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 추정기와 파라미터화 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- $P=10^8$이면 헤시안은 저장조차 할 수 없습니다. 쓰는 것은 헤시안–벡터 곱뿐이고, 모든 지표에 추정기가 끼어 있습니다.

<div style="margin: 0.3rem auto 0 auto; width: 82%; font-size: 0.78em;">

| 방법 | 잘 잡는 것 | 놓치는 것 | 비용 |
|---|---|---|---|
| 거듭제곱법 | 최대 고윳값 하나 | 나머지 전부 | 곱 수십 회 |
| 란초시 | 양 끝의 고윳값 | 벌크의 미세 구조 | 곱 수백 회 |
| 확률적 란초시 구적 | 밀도의 대략적 모양 | 좁은 봉우리 | 곱 수백 회 |
| 유한 차분 | 특정 방향의 곡률 | 스펙트럼 전체 | 곱 몇 회 |

</div>

- 실습: 란초시 추정에서 최대 고윳값의 상대 오차는 $2.3\times10^{-7}$, 밀도의 $L^1$ 오차는 $0.0258$입니다. 가장자리는 정확하고 벌크는 뭉개집니다.

- 어떤 추정기를 몇 번의 곱으로 썼는지 함께 적고, 정답이 있는 작은 계에서 먼저 돌려 봅니다.

---
layout: prism
heading: 추정기와 파라미터화 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (명제 44.4.2) 가역 변환 $\theta=g(\phi)$로 파라미터를 바꾸면 정류점에서

$$
H_\phi=(\nabla g)^\top H_\theta\,(\nabla g)
$$

<div class="sub-item">

고윳값은 보존되지 않습니다. 층별 스케일 재조정 $(W_1,W_2)\mapsto(cW_1,W_2/c)$은 함수도 손실도 바꾸지 않으면서 헤시안 고윳값을 바꿉니다.

</div>

- 평평함 지표를 무너뜨린 것과 같은 논증입니다(34.4절).

- 같은 아키텍처, 같은 파라미터화 안에서의 비교만 의미가 있습니다. 정규화 층이 있는 망과 없는 망의 비교도 마찬가지입니다.

<div class="sub-item">

$\mu_{\max}/\mu_{\mathrm{mean}}$ 같은 비도 보존되지 않습니다. 불변인 양은 함수 공간에서 재야 하며, 그것은 미해결입니다.

</div>

---
layout: prism
heading: "연습: 계수 상한 계산하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 정리 44.4.1: $\operatorname{rank}G\leq\min(P,\ n(C-1))$.

- (a) 표본 하나가 기여하는 벡터 $a_{i1},\dots,a_{iC}$가 왜 $C$차원이 아니라 $C-1$차원만 칩니까?

- (b) $C=1000$, $n=10^4$, $P=10^8$일 때 상한을 계산하세요. $P$의 몇 퍼센트입니까?

- (c&#41; 배치 크기 $B=32$, $C=10$인 미니배치로 $G$를 추정하면 볼 수 있는 곡률 방향은 많아야 몇 개입니까?

- (d) 망이 어떤 표본에 대해 확신하면($p_{ic}=0$인 성분이 생기면) 그 표본의 기여는 어떻게 됩니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 계수 상한 계산하기"
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- (a) 표본마다 $\sum_c\sqrt{p_{ic}}\,a_{ic}=0$이라는 선형 관계가 하나 있기 때문입니다.

- (b) $n(C-1)=9.99\times10^6$입니다. $P$의 약 $10\%$입니다. 나머지 $90\%$의 방향에서 $G$는 $0$입니다.

- (c&#41; $B(C-1)=32\times9=288$개입니다.

- (d) $a_{ic}\propto\sqrt{p_{ic}}$이므로 그 성분만큼 차원이 더 줄어듭니다. 망이 확신할수록 곡률이 살아 있는 차원이 줄어듭니다.

<div class="sub-item">

파라미터가 수백만 개인 망에서 배치 하나로 볼 수 있는 곡률 방향이 288개뿐입니다. 미니배치 헤시안 지표를 해석할 때 기억해야 하는 수입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">헤시안의 벌크와 이상치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추정기와 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">곱 행렬과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">ReLU의 계수 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: 곱 행렬과 등거리성 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 34rem;" />

- 입력–출력 야코비안은 층별 행렬의 곱입니다. 식 (44.15): $J=\prod_{l=L}^{1}D_lW_l$, $D_l=\operatorname{diag}(\phi'(h_l))$.

- (명제 44.5.1) 직교 행렬의 곱은 직교이므로 퍼짐이 $0$입니다. 가우시안이면 로그 특잇값이 서로 다른 리아푸노프 지수로 갈라져 퍼짐이 $L$과 함께 증가합니다. <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span>

---
layout: prism
heading: 곱 행렬과 등거리성 (2/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (정의 44.5.1) $J$의 특잇값이 모두 $1$ 근처에 몰려 있는 상태가 [동역학적 등거리성(dynamical isometry)]{.hl}입니다.

- $J$의 특잇값은 방향별 기울기 증폭률입니다. 평균이 $1$이어도 퍼져 있으면 어떤 방향은 폭발하고 어떤 방향은 소멸합니다.

- 임계 조건 $\chi=1$은 특잇값의 평균만 고정합니다. 퍼짐은 초기화가 정합니다.

<div class="sub-item">

직교 초기화에서 남는 퍼짐은 전부 비선형의 $D_l$이 만듭니다. tanh처럼 $\phi^\prime$이 $1$ 근처에 몰린 활성이면 그 기여가 작습니다.

</div>

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-08.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 15rem;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 무작위 행렬 곱의 특잇값"
---

<JacobianPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">헤시안의 벌크와 이상치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추정기와 파라미터화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">곱 행렬과 등거리성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">ReLU의 계수 붕괴</span></p>
</div>
</div>

---
layout: prism
heading: ReLU의 계수 붕괴 (1/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (명제 44.5.2) ReLU이면 $D_l$의 대각 성분이 $0$ 또는 $1$이고 평균적으로 절반이 $0$입니다. 식 (44.16):

$$
\operatorname{rank}J\ \leq\ \min_l\operatorname{rank}D_l\ \approx\ \frac N2
$$

<div class="sub-item">

이 상한은 $W_l$을 직교로 두어도 낮출 수 없습니다.

</div>

- 퍼짐과 계수를 구별합니다. 가우시안 초기화의 문제는 퍼짐이고 직교로 바꾸면 고쳐집니다. ReLU의 문제는 계수이고 초기화로는 고쳐지지 않습니다.

- 잔차 연결은 $J$에 항등 행렬을 더해 지워진 방향을 되살립니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch44-tikz-09.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 17rem;" />

</div>
</div>

---
layout: prism
heading: ReLU의 계수 붕괴 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.8em;">

| 조합 (폭 128, 깊이 32) | 평균 제곱 $s$ | 퍼짐 | 살아 있는 비율 | 등거리성 |
|---|---|---|---|---|
| tanh + 직교 | $0.87$ | $1.51$ | $1.000$ | 근사적으로 성립 |
| tanh + 가우시안 | $0.82$ | $5.12$ | $0.617$ | 깨집니다 |
| ReLU + 직교 | $0.76$ | $4.78$ | $0.380$ | 불가능 |
| ReLU + 가우시안 | $0.76$ | $5.23$ | $0.320$ | 불가능 |

</div>

- 임계 조건은 둘째 열만 고정합니다(표 44.5). 유한 폭 보정도 작지 않습니다. 깊이 16에서 폭을 16에서 256으로 키우면 퍼짐이 $1.346$에서 $0.940$으로 줄어듭니다.

- 이 계산은 초기화 시점의 것입니다. 학습이 진행되면 인접 층의 특이벡터가 정렬되어 자유 독립 가정이 깨집니다.

<div class="sub-item">

답하는 것: 어떤 (활성, 초기화) 조합이 초기화 시점에 등거리적인가. 답하지 않는 것: 학습이 끝난 망의 야코비안이 어떤 모양인가.

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 헤시안의 벌크는 가우스–뉴턴 항의 계수 상한에서 나옵니다. 이상치의 개수가 클래스 수와 같다는 것은 관측입니다.

- 헤시안 지표에는 언제나 추정기와 파라미터화가 끼어 있습니다. 같은 파라미터화 안에서만 비교합니다.

- 임계 초기화는 야코비안 특잇값의 평균을 고정하고, 직교 초기화는 퍼짐을 잡습니다. ReLU의 계수 붕괴는 초기화로 고쳐지지 않습니다.

- 44장은 도구가 가장 직접적으로 쓸모 있는 자리이자 검증을 가장 많이 요구하는 자리였습니다. 재기 쉬운 지표일수록 검증 없이 인용되기 쉽습니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 A · 5주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">어디까지가 진짜이고 어디까지가 비유인가</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">멱법칙 주장을 검사하는 절차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계성 주장의 기준</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재규격화군과 그 유비</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">7부 마무리</span></p>
</div>
</div>

---
layout: prism
heading: 멱법칙 주장을 검사하는 절차 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 알고리즘 45.1(클라우셋 절차)은 세 단계입니다.

<div class="sub-item">

1단계: 절단점 $x_{\min}$을 KS 거리로 고르고 지수를 최대우도로 추정합니다. $\alpha=1+n_{\mathrm{tail}}\big/\sum_{x_i\geq x_{\min}}\log(x_i/x_{\min})$.

</div>

<div class="sub-item">

2단계: 적합도 부트스트랩으로 $p$를 구합니다. "멱법칙이 참이라 해도 이만큼 어긋날 수 있는가"를 묻습니다.

</div>

<div class="sub-item">

3단계: 대안 분포(로그정규, 지수, 절단 멱법칙)와 우도비 $R$을 비교합니다. "다른 설명이 더 나은가"를 묻습니다.

</div>

- 보고할 것: $\alpha$, $x_{\min}$, $n_{\mathrm{tail}}$, $p$, 모든 $R$과 그 $p$.

- 2단계와 3단계는 서로 다른 것을 묻습니다. 둘 다 통과해야 주장이 섭니다.

<div class="sub-item">

절차가 $x_{\min}$을 자유롭게 고르므로 꼬리에 실제로 몇 개가 남았는지를 반드시 밝힙니다.

</div>

---
layout: prism
heading: 멱법칙 주장을 검사하는 절차 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch45-tikz-06.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 33rem;" />

- 로그정규의 로그밀도는 $\log x$의 이차식입니다. 식 (45.15): $\log p(x)=-\log x-\dfrac{(\log x-\mu)^2}{2\sigma^2}+\text{상수}$.

<div class="sub-item">

이차항의 계수가 $-1/(2\sigma^2)$이므로 $\sigma$가 크면 넓은 구간에서 직선과 구별되지 않습니다. "몇 자릿수에 걸쳐 직선"이라는 보고는 그 자체로는 의미가 없습니다.

</div>

---
layout: prism
heading: "실험: 로그정규에서 멱법칙 "발견"하기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
def fit(x):               # 1단계: x_min을 KS 거리로 고르고 alpha를 최대우도로 추정
    x = np.sort(x); best = None
    for xmin in np.quantile(x, np.linspace(0.3, 0.97, 40)):
        t = x[x >= xmin]; a = 1 + len(t) / np.log(t / xmin).sum()
        ks = np.abs(np.arange(1, len(t) + 1) / len(t) - (1 - (t / xmin)**(1 - a))).max()
        if best is None or ks < best[2]: best = (a, xmin, ks, len(t))
    return best
n = 2000
data = {"참 멱법칙 (alpha = 2.5)": (1 - rng.random(n))**(-1 / 1.5),
        "로그정규 (sigma = 1.6)": np.exp(1.6 * rng.normal(size=n)),
        "로그정규 (sigma = 2.4)": np.exp(2.4 * rng.normal(size=n))}
for name, x in data.items():
    a, xmin, ks, nt = fit(x)
    print(f"{name:24s} alpha = {a:.2f}   KS = {ks:.3f}   꼬리 표본 수 = {nt}")
```

</PyRunner>

---
layout: prism
heading: 멱법칙 주장을 검사하는 절차 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- 실습(45.4.5항): 적합만으로는 구별되지 않습니다.

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.8em;">

| 데이터 | 적합된 $\alpha$ | KS | 적합도 $p$ |
|---|---|---|---|
| 참 멱법칙 | $2.503$ | $0.0090$ | $0.930$ |
| 로그정규 | $2.208$ | $0.0446$ | $0.025$ |
| 지수 | $4.103$ | $0.0573$ | $0.000$ |
| 절단 멱법칙 | $2.198$ | $0.0226$ | $0.005$ |

</div>

- 선호적 연결로 만든 차수 분포는 지수가 이론값 $3$과 맞는데도 2단계에서 기각되고, 3단계의 우도비에서는 로그정규를 이깁니다. 두 검정이 엇갈릴 때는 이유를 찾아야 합니다.

- 표본이 적으면 아무것도 결정되지 않습니다. 로그정규를 기각하는 비율이 표본 100개에서 $0.17$, 1000개에서 $0.50$입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">멱법칙 주장을 검사하는 절차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임계성 주장의 기준</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재규격화군과 그 유비</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">7부 마무리</span></p>
</div>
</div>

---
layout: prism
heading: 임계성 주장의 기준
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- (정의 45.4.1) 파라미터를 맞추지 않아도 계가 스스로 임계점으로 흘러가 멱법칙 통계를 보이는 현상이 [자기조직화 임계성]{.hl}입니다. 주장하려면 넷을 요구합니다.

<div class="sub-item">

분포가 멱법칙인가. 알고리즘 45.1을 통과했는가.

</div>

<div class="sub-item">

지수들이 축척 관계로 서로 맞는가(42.2.1항).

</div>

<div class="sub-item">

유한 크기 축척이 붕괴하는가(42.2.5항).

</div>

<div class="sub-item">

맞추지 않았는데 그리로 갔는가.

</div>

- 딥러닝에서 이 넷을 모두 통과한 주장은 책이 아는 한 없습니다. 신호 전파의 임계성은 넷째를 어깁니다. $\sigma_w$를 맞춰야 임계에 갑니다.

- "이 분포는 멱법칙이다"와 "이 분포는 꼬리가 무겁다"는 다른 주장입니다. 절차가 기각하면 현상을 버리는 것이 아니라 주장을 약하게 고칩니다.

<div class="sub-item">

가중치 스펙트럼(44.3절)이 그 예입니다. 멱법칙이라 말할 수 없지만 꼬리가 무거워지는 것은 사실입니다.

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">멱법칙 주장을 검사하는 절차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계성 주장의 기준</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">재규격화군과 그 유비</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">7부 마무리</span></p>
</div>
</div>

---
layout: prism
heading: 재규격화군과 그 유비 (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch45-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 38rem;" />

- (정의 45.5.1) [재규격화군 변환]{.hl}은 조대화(짧은 거리의 자유도를 합쳐 없앤다)와 재척도화(길이 단위를 되돌린다)의 합성 $R$입니다. 결과가 같은 형태의 결합 상수 $K'=R(K)$를 주어야 합니다.

<div class="sub-item">

변환은 하나이고, 결과가 같은 형태여야 하며, 고정점이 목적입니다. 고정점 근처의 선형화가 보편성과 임계 지수를 설명합니다.

</div>

---
layout: prism
heading: 재규격화군과 그 유비 (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- (정리 45.5.1) 외부장이 없는 1차원 이징 사슬에서 홀수 자리의 스핀을 합쳐 없애면 남은 계가 다시 같은 형태이고, 결합 상수는 식 (45.16):

$$
\tanh K'=(\tanh K)^2
$$

- 고정점은 $K^*=0$(안정)과 $K^*=\infty$(불안정) 둘뿐입니다.

<div class="sub-item">

유한한 온도는 $0<K<\infty$이고 흐름은 그런 $K$를 전부 $K=0$으로 보냅니다. 유한 온도에 고정점이 없다는 것이 상전이가 없다는 뜻입니다. 정리 42.1.1을 전달 행렬 없이 다시 얻었습니다.

</div>

- 상관 길이 $\xi=-1/\log\tanh K$는 소거 한 번에 정확히 절반이 됩니다. "눈금을 바꾼다"의 정확한 뜻입니다.

- 실습: $K_0=2$에서 소거한 실제 배열의 유효 결합이 이론값과 최대 오차 $0.00131$로 맞습니다.

---
layout: prism
heading: "플레이그라운드: 1차원 이징의 재규격화군 흐름"
---

<RgFlowPlay />

---
layout: prism
heading: 재규격화군과 그 유비 (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

- "층은 조대화 단계다"를 검증 가능한 명제로 번역합니다(표 45.5).

<div style="margin: 0.3rem auto 0 auto; width: 80%; font-size: 0.78em;">

| 명제 | 재규격화군이 요구하는 것 | 실제 망에서 |
|---|---|---|
| (P1) | 층마다 같은 변환 | 층마다 다른 커널 |
| (P2) | 상관 길이가 일정 비율로 줄어듦 | 비율이 층마다 다름 |
| (P3) | 고정점으로 수렴 | 줄지만 고정점이 없음 |
| (P4) | 관련 방향의 식별 | 후보만 있음 |
| (P5) | 보편성 | 검증된 사례 없음 |

</div>

- 실습: 학습된 합성곱 망에서 이웃 층의 커널 코사인 유사도가 평균 $0.024$로 거의 직교합니다. 상관 길이의 축소 비는 $0.29$–$1.51$로 층마다 다릅니다.

- 판정은 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다. 첫 조건부터 어긋나고, 그것은 정의 자체에 대한 것입니다.

---
layout: prism
heading: 재규격화군과 그 유비 (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 성공 사례도 있습니다. 변분 재규격화군과 제한 볼츠만 기계의 대응, 조대화 규칙 자체를 학습시켜 이징의 변환을 되찾은 사례입니다.

<div class="sub-item">

공통점: 대응이 확립된 경우는 "재규격화군을 하도록 만든 계"이지 "우연히 재규격화군을 하고 있는 계"가 아닙니다.

</div>

- 구조적인 어려움이 있습니다. 재규격화군에서는 조대화 규칙을 사람이 정하는데, 학습된 망에서는 그 규칙이 학습의 결과입니다.

- 이 유비가 쓸모없다는 뜻은 아닙니다. 유비의 값어치는 무엇을 하게 만드는가에 있습니다. 이 유비는 "층이 무엇을 버리는가"를 묻게 만들었습니다.

<div class="sub-item">

금지되는 것은 유비를 근거로 삼는 것입니다.

</div>

---
layout: prism
heading: "연습: 재규격화군 변환을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- $\tanh K'=(\tanh K)^2$, $\xi=-1/\log\tanh K$입니다.

- (a) 소거 한 번에 $\xi$가 정확히 절반이 됨을 보이세요.

- (b) $K=1.5$에서 출발합니다. $\tanh1.5\approx0.905$입니다. $\tanh K$의 값을 다섯 번 따라가고, 마지막 $K$가 대략 얼마인지 구하세요.

- (c&#41; $K=1.5$에서 $\xi\approx10.0$입니다. 다섯 번 뒤의 $\xi$는 얼마입니까?

- (d) "심층망의 각 층은 조대화 단계다"가 성립하려면 가장 먼저 무엇이 참이어야 합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 재규격화군 변환을 손으로"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\log\tanh K'=2\log\tanh K$이므로 $\xi'=-1/(2\log\tanh K)=\xi/2$입니다.

- (b) $0.905\to0.819\to0.671\to0.451\to0.203\to0.041$입니다. $\tanh K$가 작으면 $K\approx\tanh K$이므로 $K\approx0.041$입니다.

<div class="sub-item">

$K$로 적으면 $1.5\to1.155\to0.813\to0.485\to0.206\to0.041$입니다.

</div>

- (c&#41; $10.0/2^5\approx0.31$입니다. 격자 간격보다 짧아졌습니다. 떨어진 스핀이 서로를 모릅니다.

- (d) (P1), 곧 층에서 층으로 가는 사상이 층에 무관하게 같아야 합니다. 그렇지 않으면 "흐름"과 "고정점"이라는 말이 정의되지 않습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">멱법칙 주장을 검사하는 절차</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임계성 주장의 기준</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">재규격화군과 그 유비</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">7부 마무리</span></p>
</div>
</div>

---
layout: prism
heading: 7부 마무리 (1/3)
---

<div style="display:grid; grid-template-columns: 1.9fr 1fr; gap: 1rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 매력적인 유비를 다루는 네 단계(45.5.8항):

<div class="sub-item">

1단계: 원본을 정확히 배웁니다. 손으로 끝까지 계산해 봅니다.

</div>

<div class="sub-item">

2단계: 검증 가능한 명제로 번역합니다.

</div>

<div class="sub-item">

3단계: 항목별로 검사합니다. 어디서 깨지는지를 압니다.

</div>

<div class="sub-item">

4단계: 등급을 붙이고 그 등급으로 인용합니다.

</div>

- 1단계를 건너뛰는 것이 가장 흔한 실수입니다. 원본을 모르면 무엇이 대응하는지 판정할 수 없습니다.

- 7부는 물리를 가르치는 부가 아니라, 물리의 언어를 쓰되 그것에 속지 않는 법을 가르치는 부였습니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch45-tikz-08.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 11.5rem;" />

</div>
</div>

---
layout: prism
heading: 7부 마무리 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.6rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.72em;">

| 등급 | 대응 | 조건 |
|---|---|---|
| <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> | 자유 에너지 ↔ 음의 로그 증거, 최대엔트로피 ↔ 지수족 ↔ 최대우도 | 조건 없음 |
| <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> | 볼츠만 학습 ↔ EBM 학습, 캐비티 방정식 ↔ 신념 전파 | 같은 기울기, 같은 재귀 |
| <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span> | 현대 홉필드 ↔ 어텐션, MP 벌크 ↔ 초기화 스펙트럼 | $W_Q=W_K=W_V=I$, 성분이 독립 |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | 가드너 용량 ↔ 저장 한계, 평균장 신호 전파 ↔ 깊이 예산 | 무작위 패턴과 복제법, 무한 폭과 초기화 시점 |
| <span style="color:#009E73; font-weight:bold;">&#91;유도&#93;</span> | 캐비티/AMP ↔ 희소 복원, 가우스–뉴턴 계수 ↔ 헤시안 벌크, 자유 곱 ↔ 층 쌓기 | i.i.d. 가우시안 행렬, 상한이 포화, 층 간 자유 독립 |
| <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span> | 손실 지형 ↔ 스핀 유리, 무거운 꼬리 ↔ 암묵적 정칙화 | 가정이 미성립, 인과 미확립 |
| <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span> | 층 ↔ 재규격화군, 창발 ↔ 상전이 | (P1)부터 어긋남, 열역학 극한 부재 |

</div>

- 등급은 조건과 함께여야 뜻을 갖습니다(7부 마무리의 대응 등급표에서 발췌).

---
layout: prism
heading: 7부 마무리 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 판정 연습(자기 점검 문항): 다음 주장에 등급을 붙이고 근거를 한 문장씩 적습니다.

<div class="sub-item">

(가) "어텐션은 홉필드 망이다": 갱신 식의 일치는 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>, 트랜스포머가 연상 기억이라는 해석은 <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다.

</div>

<div class="sub-item">

(다) "층은 조대화 단계다": <span style="color:#D55E00; font-weight:bold;">&#91;유비&#93;</span>입니다. 같은 변환의 반복이라는 첫 조건이 성립하지 않습니다.

</div>

<div class="sub-item">

(라) "변분 추론은 평균장이다": 곱 형태 시행 분포로 자유 에너지를 최소화한 것이 평균장 변분 추론이며 <span style="color:#0072B2; font-weight:bold;">&#91;동일&#93;</span>입니다(40.3.2항, 43.1절).

</div>

- 미해결 목록에서: 복제법이 왜 옳은 답을 주는가, 손실 지형 충돌의 화해, 딥러닝에 보편성 부류가 존재하는가, 딥러닝의 긴즈부르크 판정식, 스펙트럼 지표와 성능의 인과.

- 좋은 유비는 틀렸을 때에도 좋은 질문을 남깁니다. 유비를 버릴 필요는 없고, 그것이 유비라는 것을 적어 두면 됩니다.

---
layout: prism
heading: 모듈 A를 마치며
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 반드시 손으로 끝까지 해 볼 계산 다섯(7부 마무리):

<div class="sub-item">

자유 에너지 = 음의 로그 증거 (40.4.1항)

</div>

<div class="sub-item">

최대엔트로피에서 지수족으로 (41.2.1항)

</div>

<div class="sub-item">

현대 홉필드 = 소프트맥스 어텐션 (42.6.3항)

</div>

<div class="sub-item">

평균장 $\chi$와 상관 길이 (43.3.1항)

</div>

<div class="sub-item">

1차원 이징의 재규격화군 변환 (정리 45.5.1)

</div>

- 강의 뒤 읽기: 44.4–44.5절, 45.4–45.5절, 7부 마무리. 자기 점검 열여섯 문항 가운데 판정 넷을 글로 적어 제출합니다.

- 이어지는 선택 모듈: 학습 동역학 심화(모듈 B, 36–39장). 36.5절의 "창발 ↔ 상전이" 판정에 오늘의 네 단계를 다시 씁니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
