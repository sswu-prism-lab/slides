---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module B5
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 B · 5주차: 데이터 기여도와 망각, 6부 마무리</p>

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
heading: "모듈 B 일정: 학습 동역학 심화"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B1</span> <span style="color:#9aa0a6;">그로킹 · 창발과 단계 구조</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B2</span> <span style="color:#9aa0a6;">상호정보 · 정보 병목 · 최소 기술 길이</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B3</span> <span style="color:#9aa0a6;">스케일링 법칙과 계산 배분</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B4</span> <span style="color:#9aa0a6;">추론 시간 계산 · 암기와 영향 함수</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">B5</span> <span class="text-gray-900 dark:text-gray-100">데이터 기여도와 망각 · 6부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 가지 기여도 평가 (39.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">제거로 검증하기 (39.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">정확한 망각과 근사 망각 (39.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">망각의 검증 (39.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">삼각 긴장 (39.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">불균등한 비용 (39.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">6부의 성적표 (6부 마무리)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">오개념과 미해결 문제 (6부 마무리)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 기억 점수는 표본을 봤을 때와 보지 않았을 때의 정확도 차이이고, 롱테일에서는 암기가 최적 일반화에 필요합니다(정리 39.1.1).

- 유용한 암기와 잡음 암기는 영향의 부호로 갈립니다. 그래서 영향을 재야 합니다.

- 정확히 재려면 표본마다 다시 학습해야 합니다. 영향 함수 $-H^{-1}\nabla_\theta\ell(z_i,\hat\theta)$는 그 비용을 미분으로 피합니다.

- 심층망에서는 일계 조건과 양정부호 헤시안이 동시에 깨지고, 감쇠가 무엇을 재는지를 정합니다. 재학습의 잡음 바닥이 신호보다 컸습니다.

<div class="sub-item">

오늘 A회차는 영향 함수 밖의 세 가지 기여도 평가와, 표본이 남긴 것을 되돌리는 문제를 다룹니다. B회차는 기억·일반화·프라이버시의 긴장을 정리하고 6부를 닫습니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.6em; }
</style>

- 기여도를 재는 방법들은 서로 같은 답을 줍니까? 귀속이 옳은지는 무엇으로 검증합니까?

- 한 표본의 "가치"는 다른 데이터셋으로 옮겨집니까?

- 무엇을 보이면 "지웠다"고 말할 수 있습니까?

- 암기가 성능에 필요하다면, 프라이버시 보호의 비용은 누가 냅니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">세 가지 기여도 평가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제거로 검증하기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정확한 망각과 근사 망각</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">망각의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 세 가지 기여도 평가 (1/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 학습 궤적 적분: 표본 $i$를 쓴 갱신들이 질의점 $j$의 손실을 얼마나 내렸는지를 체크포인트에서 더합니다. 식 (39.18):

$$
\mathrm{TracIn}(i,j)=\sum_{k=1}^{K}\eta_{t_k}\,\nabla_\theta\ell(z_i,\theta_{t_k})^{\top}\nabla_\theta\ell(z_j,\theta_{t_k})
$$

<div class="sub-item">

헤시안이 없고, 최적해가 아니라 궤적을 재므로 영향 함수의 앞 두 가정이 필요 없습니다. 체크포인트 선택이 새 손잡이입니다.

</div>

- 부분집합 재학습 회귀(datamodels): 부분집합의 지시 벡터에서 질의점의 출력으로 가는 선형 모델을 맞춥니다. 식 (39.19):

$$
g_j(S)\approx w_j^{\top}\mathbf{1}_S+b_j
$$

<div class="sub-item">

계수 $w_{j,i}$가 표본 $i$의 기여입니다. 지난 시간의 부분표본 영향 추정은 이 회귀의 가장 단순한 형태입니다. 설명변수 사이의 상관을 무시한 단변량 차이입니다.

</div>

---
layout: prism
heading: 세 가지 기여도 평가 (2/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 협조 게임 값(Shapley): 값 함수 $v(S)$를 부분집합 $S$로 학습한 모델의 성능으로 두고, 표본 $i$의 값을 식 (39.20)으로 정의합니다:

$$
\phi_i=\sum_{S\subseteq[n]\setminus\{i\}}\frac{|S|!\,(n-|S|-1)!}{n!}\big[v(S\cup\{i\})-v(S)\big]
$$

<div class="sub-item">

효율성, 대칭성, 더미, 가법성의 네 공리를 만족하는 유일한 배분이라는 것이 이 정의의 근거입니다.

</div>

- 세 접근은 서로 다른 것을 계산합니다.

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.85em;">

| 접근 | 계산하는 것 | 새로 생기는 손잡이 |
|---|---|---|
| TracIn | 학습 궤적을 따라 더한 기울기 내적 | 체크포인트의 선택 |
| datamodels | 부분집합 재학습에 맞춘 선형 회귀의 계수 | 부분집합의 수와 포함률 |
| 협조 게임 값 | 모든 부분집합에 걸친 한계 기여의 가중 평균 | 값 함수 $v$의 선택 |

</div>

---
layout: prism
heading: 세 가지 기여도 평가 (3/4)
---

<style>
.slidev-layout ul > li { margin-top: 0.85em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.75rem; }
</style>

- 표 39.2: 방법별 비용과 성질입니다. $n$은 표본 수, $M$은 재학습 횟수, $K$는 체크포인트 수, $P$는 파라미터 수입니다.

<div style="margin: 0.3rem auto 0 auto; width: 86%; font-size: 0.8em;">

| 방법 | 학습 비용 | 질의당 비용 | 성질 |
|---|---|---|---|
| 정확한 제외 재학습 | $n$회 학습 | $O(1)$ | 정의 그대로이고 잡음은 남습니다 |
| 부분표본 재학습 | $M$회 학습 | $O(M)$ | $M$이 정확도를 정합니다 |
| 영향 함수 | 1회 학습 | $O(nP)$ + HVP | 감쇠에 민감합니다 |
| TracIn | 1회 + 저장 | $O(KnP)$ | 헤시안이 필요 없습니다 |
| 협조 게임 값 | $2^n$회 학습 | — | 공리적이고 계산할 수 없습니다 |

</div>

- 비용을 더 쓴다고 정답에 가까워지지는 않습니다. 재학습 횟수를 늘려도 정답의 정의에 들어 있는 잡음은 줄지 않고, 협조 게임 값은 값 함수 $v$의 선택에 통째로 의존합니다.

- 용도마다 요구가 다릅니다. 큐레이션은 순위만, 오류 진단은 순위와 인과성을, 기여 귀속은 절댓값과 합의 의미를 요구합니다.

<div class="sub-item">

용도를 밝히지 않고 "기여도를 계산했다"고 하면 안 됩니다.

</div>

---
layout: prism
heading: 세 가지 기여도 평가 (4/4)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 협조 게임 값을 $n=3$에서 손으로 계산합니다(39.3.4항). 값 함수는 그 부분집합으로 학습한 모델이 질의점을 맞히면 1입니다.

$$
v(\{3\})=v(\{1,2\})=v(\{1,3\})=v(\{2,3\})=v(\{1,2,3\})=1,\qquad v(\emptyset)=v(\{1\})=v(\{2\})=0
$$

<div class="sub-item">

가중치는 $|S|=0$에서 $\frac13$, $|S|=1$에서 $\frac16$, $|S|=2$에서 $\frac13$입니다.

</div>

$$
\phi_3=\tfrac13(1-0)+\tfrac16(1-0)+\tfrac16(1-0)+\tfrac13(1-1)=\tfrac23,\qquad \phi_1=\phi_2=\tfrac16
$$

<div class="sub-item">

합이 $1=v(\{1,2,3\})-v(\emptyset)$입니다. 효율성 공리입니다.

</div>

- 표본 3은 혼자서도 맞히지만 $\{1,2\}$도 함께면 맞힙니다. 이 중복이 $\phi_3$를 1이 아니라 $\frac23$으로 만듭니다. 협조 게임 값은 대체 가능성을 할인합니다.

- 그 성질 때문에 값이 다른 표본들에 의존합니다. $\{1,2\}$가 데이터셋에 없었다면 $\phi_3=1$입니다.

---
layout: prism
heading: "실험: 협조 게임 값을 끝까지 세기"
---

<PyRunner>

```python
from itertools import combinations
from math import factorial
def shapley(n, v):
    phi = [0.0] * n
    for i in range(n):
        rest = [j for j in range(n) if j != i]
        for r in range(n):
            w = factorial(r) * factorial(n - r - 1) / factorial(n)      # 식 (39.20)의 가중치
            for S in combinations(rest, r):
                phi[i] += w * (v(set(S) | {i}) - v(set(S)))
    return phi
v3 = lambda S: int(3 in S or {1, 2} <= S)                # 책 39.3.4항의 값 함수 (표본 번호는 1부터)
v4 = lambda S: int(3 in S or 4 in S or {1, 2} <= S)      # 표본 3과 같은 역할의 표본 4를 추가
rename = lambda v: (lambda S: v({j + 1 for j in S}))
for n, v in [(3, v3), (4, v4)]:
    phi = shapley(n, rename(v))
    print(f"n = {n}:", [round(x, 4) for x in phi], " 합 =", round(sum(phi), 4))
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 기여도 평가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">제거로 검증하기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정확한 망각과 근사 망각</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">망각의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 제거로 검증하기 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 귀속을 검증하는 방법은 지목한 표본을 실제로 지우고 다시 학습하는 것입니다. 상관 계수는 검증이 아닙니다.

- 그림 39.4: 학습 500개의 롱테일 데이터, 부분표본 모델 500개로 정답을 만들었습니다.

- 정답(마진)과의 켄달 상관: 영향 함수 $+0.1336$, TracIn $-0.0110$, 입력 거리라는 가짜 기준 $+0.0546$.

- 방법 사이의 상관은 $-0.0011$에서 $+0.0484$입니다.

</div>
</div>

---
layout: prism
heading: 제거로 검증하기 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 방향에 주의합니다. 질의점이 틀린 점이면 고치기 위해 지울 것은 영향이 가장 음수인 표본입니다. 양수인 표본을 지우면 더 나빠져야 합니다.

- 실습(39.3.5항): 지운 표본 수를 1에서 40까지 늘리며 질의점의 마진을 추적했습니다.

<div style="margin: 0.3rem auto 0 auto; width: 78%; font-size: 0.85em;">

| 순위를 준 방법 | 질의점이 고쳐지는 $k$ | 그때 전체 정확도의 변화 |
|---|---|---|
| 정답(마진) | 10 | $+0.0042$ |
| 영향 함수 | 10 | $-0.0033$ |
| TracIn | 40 | $-0.0442$ |
| 가짜 기준, 무작위 대조군 | 40까지 고쳐지지 않음 | |

</div>

- 순위 상관 0.13은 낮아 보여도 인과적으로 쓸모가 있고, 0.05짜리 가짜 기준은 쓸모가 없습니다. 상관 계수만으로는 셋을 구별할 수 없습니다.

---
layout: prism
heading: 가치는 옮겨지지 않는다
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 실습: 학습 집합의 절반을 다른 데이터로 바꾸고 같은 표본 250개의 영향을 다시 쟀습니다.

<div class="sub-item">

두 맥락 사이의 스피어만이 0.1338이고 상위 10개 겹침이 0.20입니다. 가장 중요한 표본 하나는 두 맥락 모두에서 1위였고 나머지 순위는 사실상 무관합니다.

</div>

- 근사의 문제가 아니라 정의의 성질입니다. 값 함수 $v$가 데이터셋 전체에 의존하므로 $\phi_i$도 그렇습니다. 영향 함수의 $H$도 모든 표본으로 만들어집니다.

- "이 표본의 값은 얼마"라는 문장은 데이터셋을 명시하지 않으면 뜻이 없습니다. 그리고 데이터셋은 계속 바뀝니다.

- 방법 사이의 일치가 낮으므로 "이 표본이 원인이다"라는 주장은 어느 방법을 썼는지 밝혀야 재현할 수 있습니다.

<div class="sub-item">

서로 다른 측정치가 서로 다른 결론을 줄 때 이 장에는 외부 기준이 있습니다. 실제로 지워 보는 것입니다.

</div>

- 표본 8개에서 부분집합 256개를 모두 계산한 협조 게임 값은 정답(마진)과 스피어만 0.9286입니다. 공리적으로 옳고 계산적으로 불가능합니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 기여도 평가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제거로 검증하기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">정확한 망각과 근사 망각</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">망각의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 정확한 망각과 근사 망각 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.75rem; }
</style>

- (정의 39.4.1) 망각 절차 $\mathcal{U}$가 표본 $z_i$에 대해 [정확한 망각(exact unlearning)]{.hl}이라는 것은 모든 $S$와 모든 가측 집합 $E$에 대해 식 (39.25)가 성립하는 것입니다:

$$
\Pr\big[\mathcal{U}(\mathcal{A}(S),S,z_i)\in E\big]=\Pr\big[\mathcal{A}(S\setminus\{z_i\})\in E\big]
$$

- (정의 39.4.2) $(\varepsilon,\delta)$-[근사 망각(approximate unlearning)]{.hl}은 이 등식을 차등 프라이버시와 같은 형태로 완화한 것입니다. 식 (39.26)과 그 대칭식:

$$
\Pr\big[\mathcal{U}(\cdot)\in E\big]\leq e^{\varepsilon}\Pr\big[\mathcal{A}(S\setminus\{z_i\})\in E\big]+\delta
$$

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.8em;">

| | 정확한 망각 | 근사 망각 |
|---|---|---|
| 대표 구성 | 분할 학습, 전체 재학습 | 뉴턴 한 걸음, 기울기 되돌리기 |
| 비용과 성능 손실 | 조각 하나의 재학습. 손실이 조각 수에 따라 커집니다. | 한 번의 갱신. 손실이 작습니다. |
| 검증 | 구성에서 따라옵니다 | 별도 감사가 필요합니다 |

</div>

---
layout: prism
heading: 정확한 망각과 근사 망각 (2/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 알고리즘 39.3(분할 학습): 학습 집합을 서로소인 조각 $S_1,\dots,S_C$로 나누고 조각마다 모델을 학습해 투표로 예측합니다. 삭제 요청이 오면 그 표본이 속한 조각만 다시 학습합니다.

<div class="sub-item">

조각들이 서로소이고 조각별 학습이 독립이므로 식 (39.25)가 구성에서 바로 성립합니다.

</div>

- 비용은 $1/C$로 줄지만 각 모델이 보는 데이터가 $1/C$로 줄고 투표가 개별 모델의 확신을 버립니다.

- (명제 39.4.2) 삭제 요청 $Q$건이 조각에 균등하게 독립으로 떨어질 때의 기대 비용(전체 재학습 한 번이 1):

$$
C_{\mathrm{now}}=\frac{Q}{C},\qquad C_{\mathrm{batch}}=1-\Big(1-\frac1C\Big)^{Q}
$$

<div class="sub-item">

즉시 처리는 $Q>C$이면 전체 재학습보다 비쌉니다. 묶음 처리는 1을 넘지 않지만 $Q\gtrsim C$에서 1에 붙습니다.

</div>

- 분할 학습의 이득은 삭제가 드물고 지연이 허용될 때만 실재합니다.

---
layout: prism
heading: "플레이그라운드: 분할 재학습의 비용"
---

<ShardCostPlay />

---
layout: prism
heading: 정확한 망각과 근사 망각 (3/3)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 근사 망각의 대표 구성은 영향 함수를 뒤집어 쓰는 뉴턴 한 걸음입니다. 식 (39.27):

$$
\theta^{-i}\leftarrow\hat\theta+\frac1n H^{-1}\nabla_\theta\ell(z_i,\hat\theta)
$$

- (정리 39.4.1) 능형 회귀 $\hat\theta=G^{-1}A^\top y$, $G=A^\top A+\lambda I$에서 표본 $i$를 제외한 정확한 해는 식 (39.28): <span style="color:#0072B2; font-weight:bold;">&#91;정리&#93;</span>

$$
\hat\theta_{-i}=\hat\theta+\frac{G^{-1}a_i\,r_i}{1-h_i},\qquad r_i=a_i^\top\hat\theta-y_i,\qquad h_i=a_i^\top G^{-1}a_i
$$

<div class="sub-item">

증명은 $G_{-i}=G-a_ia_i^\top$에 셔먼–모리슨 항등식을 쓰는 것입니다. 지난 시간의 연습 (d)가 이 결과입니다.

</div>

- 식 (39.27)에는 $1/(1-h_i)$ 인자가 없으므로 이차 목적함수에서도 근사입니다.

- 이 정리는 기준선을 줍니다. 심층망에서 같은 갱신이 깨진다면 갱신 공식 때문이 아니라 목적함수가 이차가 아니기 때문입니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 가지 기여도 평가</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">제거로 검증하기</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">정확한 망각과 근사 망각</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">망각의 검증</span></p>
</div>
</div>

---
layout: prism
heading: 망각의 검증 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
.slidev-layout td, .slidev-layout th { padding: 0.35rem 0.75rem; }
</style>

- 식 (39.26)은 분포에 대한 진술이므로 모델 하나를 보고 확인할 수 없습니다. 실무의 대리 지표는 셋입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.85em;">

| 지표 | 재는 것 | 약점 |
|---|---|---|
| 파라미터 거리 | 재학습한 모델과 얼마나 가까운가 | 재학습이 시드마다 달라 기준이 흔들립니다 |
| 행동 거리 | 예측 분포가 얼마나 가까운가 | 여전히 표본 하나의 비교입니다 |
| 멤버십 추론 감사 | 지운 표본이 여전히 회원으로 판정되는가 | 공격자의 관점에서 재는 유일한 방법입니다 (52장) |

</div>

- 세 지표 모두 잡음 바닥을 함께 보고합니다.

<div class="sub-item">

실습(39.4.5항): 소형 다층 퍼셉트론에서 재학습 모델까지의 전변동 거리가 원래 모델 0.0193, 뉴턴 한 걸음 0.0184입니다. 시드만 바꾼 재학습은 0.0407입니다. 이 조건에서는 "망각했다"도 "망각하지 못했다"도 검정할 수 없습니다.

</div>

- 능형 회귀에서는 식 (39.28)과 실제 재학습의 차이가 최대 $2.7\times10^{-14}$이고, 비용은 재학습의 $1/31$입니다.

---
layout: prism
heading: 망각의 검증 (2/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
.slidev-layout { font-size: 0.88em; }
</style>

- 그림 39.5입니다.

- 조각을 1에서 32로 늘리면 투표 정확도가 0.9300에서 0.8111로, 희소군은 0.5955에서 0.3918로 떨어집니다.

- 전역 임곗값 공격은 AUC 0.6060이지만 거짓양성률 1%에서 참양성률이 0.0027입니다. 표본별 우도비 공격은 0.1282입니다.

- 표본별 공격 AUC와 기억 점수의 스피어만이 $+0.8248$입니다.

- 근사 복제본이 남으면 원본을 정확히 지워도 정보의 52.7%(거리 0)에서 1.5%(거리 5.0)가 남습니다.

</div>
</div>

---
layout: prism
heading: 법이 요구하는 것과 기술이 보장하는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.4rem 0.75rem; }
</style>

- "삭제했다"는 주장은 어떤 절차로 무엇을 재서 확인했는지를 함께 적지 않으면 검정할 수 있는 문장이 아닙니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.85em;">

| | 내용 |
|---|---|
| 법이 요구하는 것 | 대체로 "그 사람에 대한 정보를 더 이상 처리하지 않을 것" |
| 기술이 보장하는 것 | 식 (39.25) 또는 (39.26), 곧 "그 기록 하나를 뺀 것과 구별되지 않을 것" |

</div>

<div class="sub-item">

둘은 같지 않습니다. 근사 복제본이 남아 있으면 기록 하나를 정확히 지워도 그 사람에 대한 정보는 남습니다.

</div>

- 감사는 평균 AUC가 아니라 낮은 거짓양성률에서 봅니다. 취약한 표본은 기억된 표본입니다.

- 같은 단어가 반대 뜻으로 쓰입니다. 파국적 망각(24.3절)은 막으려는 현상이고, 기계 망각은 확실히 하려는 결과입니다.

<div class="sub-item">

파국적 망각의 완화 기법(재생 버퍼, 정칙화, 파라미터 분리)은 옛 데이터의 흔적을 보존하는 장치입니다. 재생 버퍼를 쓰는 시스템에서는 버퍼도 함께 지워야 합니다.

</div>

---
layout: prism
heading: "연습: 협조 게임 값과 삭제 비용"
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- (a) 손계산 예에 표본 4를 추가합니다. 표본 4는 표본 3과 같은 역할을 합니다(3 또는 4 중 하나만 있어도 $v=1$). 대칭성과 효율성 공리만으로 $\phi_3+\phi_4$와 $\phi_1+\phi_2$의 합을 적고, $\phi_1=\frac{1}{12}$일 때 $\phi_3$를 구하세요.

- (b) (a)의 결과는 "표본의 가치"에 대해 무엇을 말합니까?

- (c&#41; 조각 $C=32$에 삭제 요청이 $Q=10$건입니다. 즉시 처리와 묶음 처리의 기대 비용을 구하세요. $(31/32)^{10}\approx0.728$입니다.

- (d) $Q/C=\rho$를 고정하고 $C\to\infty$이면 묶음 비용은 $1-e^{-\rho}$입니다. 이 값이 0.5가 되는 $\rho$를 구하고, 하루 요청이 50건이고 조각이 32개인 서비스의 묶음 주기를 어림하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 협조 게임 값과 삭제 비용"
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- (a) 효율성에서 네 값의 합이 1입니다. 대칭성에서 $\phi_1=\phi_2$, $\phi_3=\phi_4$이므로 $2\phi_1+2\phi_3=1$이고, $\phi_3=\frac12-\frac1{12}=\frac{5}{12}\approx0.417$입니다.

- (b) 같은 표본 3의 값이 $\frac23$에서 $\frac5{12}$로 줄었습니다. 표본은 그대로이고 데이터셋만 바뀌었습니다. 값은 표본의 성질이 아니라 표본과 데이터셋의 성질입니다.

- (c&#41; 즉시 처리 $10/32\approx0.31$, 묶음 처리 $1-0.728=0.272$입니다. 요청이 200건이면 즉시 6.25, 묶음 0.998입니다.

- (d) $\rho=\ln2\approx0.69$이므로 $Q\approx22$건입니다. 하루 50건이면 약 10–11시간입니다. 주기를 이보다 길게 잡으면 묶음마다 조각의 절반 이상을 다시 학습합니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.0em; }
</style>

- TracIn은 궤적을, datamodels는 부분집합 회귀를, 협조 게임 값은 공리적 배분을 계산합니다. 셋은 서로 다른 순위를 줍니다.

- 귀속의 검증은 제거 실험입니다. 대조군(가짜 기준, 무작위)과 제거의 방향이 있어야 합니다.

- 표본의 가치는 데이터셋 전체에 의존합니다.

- 정확한 망각은 분포의 동일함이고 분할 학습으로 구성합니다. 손해는 꼬리에 떨어집니다.

- 근사 망각의 검증에는 잡음 바닥과 낮은 거짓양성률의 감사가 필요합니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 B · 5주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">삼각 긴장과 6부 마무리</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">삼각 긴장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불균등한 비용</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">6부의 성적표</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오개념과 미해결 문제</span></p>
</div>
</div>

---
layout: prism
heading: 삼각 긴장 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.5rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 세 요구가 같은 양, 곧 표본별 기억 점수를 두고 다른 방향으로 당깁니다(그림 39.6).

- 꼬리 성능: 희소 부분모집단을 맞히려면 $\mathrm{mem}(i)$가 커야 합니다(정리 39.1.1).

- 프라이버시: $(\varepsilon,\delta)$-차등 프라이버시는 기억 점수에 상한을 줍니다. 식 (39.33):

$$
\mathrm{mem}(i)\leq e^{\varepsilon}-1+\delta
$$

- 압축 기반 경계: PAC-Bayes와 MDL 계열 경계는 사전분포에서 멀리 간 만큼을 벌합니다. 암기는 경계를 느슨하게 만듭니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 삼각 긴장 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.9rem; }
</style>

- 식 (39.33)의 우변은 $\varepsilon$에 따라 다음과 같습니다.

<div style="margin: 0.3rem auto 0 auto; width: 60%; font-size: 0.9em;">

| $\varepsilon$ | 8 | 2 | 1 | 0.5 | 0.1 |
|---|---|---|---|---|---|
| $e^\varepsilon-1$ | 2980 | 6.39 | 1.72 | 0.65 | 0.105 |

</div>

<div class="sub-item">

실무에서 쓰이는 $\varepsilon=8$은 기억 점수를 전혀 제약하지 않습니다. $\varepsilon$이 한 자리 수 아래로 내려가면 롱테일 정리와 부딪칩니다.

</div>

- 정리 39.1.1의 하한에 $\mu(\varepsilon)=e^\varepsilon-1+\delta$를 넣으면 식 (39.34):

$$
\Delta R(\varepsilon)\ \geq\ \Big(1-\frac1K-\min\Big\{\mu(\varepsilon),\,1-\frac1K\Big\}\Big)\tau_n,\qquad \tau_n=p\,\lambda e^{-\lambda}
$$

<div class="sub-item">

좌변을 프라이버시가 추가로 물리는 오차로 읽으려면 암기를 허용한 기준선의 오차가 0이라는 가정이 필요합니다.

</div>

- 비용은 꼬리 질량에 비례하고 $\lambda=1$에서 최대입니다. 데이터가 아주 적으면 어차피 못 배우고, 아주 많으면 암기 없이도 배웁니다.

---
layout: prism
heading: "플레이그라운드: 프라이버시 예산과 꼬리 오차의 하한"
---

<PrivacyTailPlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">삼각 긴장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">불균등한 비용</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">6부의 성적표</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오개념과 미해결 문제</span></p>
</div>
</div>

---
layout: prism
heading: 불균등한 비용 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch39-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.75em; }
.slidev-layout { font-size: 0.89em; }
</style>

- 그림 39.7: DP-SGD, 학습 900개, $\delta=10^{-5}$입니다.

- 기준 정확도: 전체 0.9550, 흔함 1.0000, 중간 0.9580, 희소 0.7037.

- $\varepsilon=3.64$에서 흔함은 0.0107, 중간은 0.2021, 희소는 0.4709를 잃습니다.

- 잡음 없이 자르기만 걸어도 희소군이 0.7037에서 0.5238로 떨어집니다.

- 희소군의 평균 기억 점수가 0.4772에서 0.0524로 떨어지고 흔한군은 움직이지 않습니다.

</div>
</div>

---
layout: prism
heading: 불균등한 비용 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 상한은 모든 표본에 똑같이 걸리는데 비용은 똑같이 걸리지 않습니다.

<div class="sub-item">

잃을 것이 다릅니다. 크기 31 이상 클러스터의 평균 기억 점수는 0.0138이라 상한 0.105가 제약이 아닙니다. 싱글턴 클러스터의 0.6136은 곧바로 잘립니다.

</div>

<div class="sub-item">

자르기가 먼저 뭅니다. 아직 맞히지 못한 표본의 기울기가 크고 그런 표본이 꼬리에 몰려 있습니다. 학습이 끝난 시점의 기울기 노름 중앙값이 희소군 3.2381, 흔한군 0.0408입니다.

</div>

- 세 목표를 동시에 개선할 수 있는 일반적 조건은 알려져 있지 않습니다. 부분적인 답이 셋입니다.

<div class="sub-item">

데이터를 늘립니다. 꼬리를 더 표집한다는 것은 소수 집단의 데이터를 더 모은다는 뜻이라 그 자체가 프라이버시 문제입니다.

</div>

<div class="sub-item">

중복을 제거합니다. 드문 표본을 함께 잃을 위험이 있습니다.

</div>

<div class="sub-item">

집단별로 예산을 다르게 줍니다. 보호가 가장 필요한 사람들에게 보호를 덜 주는 배분입니다.

</div>

- 이 장이 주는 것은 교환 곡선입니다. 곡선의 어느 점을 고를지는 측정이 아니라 결정입니다. "평균적으로는 영향이 작다"는 그 배분을 지웁니다.

---
layout: prism
heading: "실험: 프라이버시 예산별 꼬리 오차의 하한"
---

<PyRunner>

```python
import numpy as np
p, M, n, K, delta = 0.3, 2000, 1500, 2, 1e-5            # 연습 39.5.1의 설정
lam = n * p / M; tau = p * lam * np.exp(-lam)            # 한 번만 나타난 부분모집단의 질량
print(f"lambda = {lam:.3f},  tau_n = {tau:.4f},  암기를 전혀 못 할 때의 하한 = {(1 - 1 / K) * tau:.4f}")
print(" eps    mem의 상한    꼬리 오차의 하한 (식 39.34)")
for eps in [0.05, 0.1, 0.2, 0.4, 0.5, 1, 2, 8]:
    mu = np.exp(eps) - 1 + delta                         # 식 (39.33)
    bound = (1 - 1 / K - min(mu, 1 - 1 / K)) * tau
    print(f"{eps:5.2f}   {mu:10.4f}    {bound:.4f}")
print(f"하한이 0이 되는 eps = log(2 - 1/K - delta) = {np.log(2 - 1 / K - delta):.3f}")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">삼각 긴장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불균등한 비용</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">6부의 성적표</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">오개념과 미해결 문제</span></p>
</div>
</div>

---
layout: prism
heading: 6부의 성적표 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.3rem 0.75rem; }
</style>

- 6부는 하나의 질문에 세 갈래로 답했습니다. 왜 일반화합니까?

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 갈래 | 장 | 성적 |
|---|---|---|
| 복잡도 | 33장 | 심하게 손상되었습니다. 무작위 레이블 실험이 전제를 깼고, 계산된 경곗값은 대부분 1을 넘습니다. |
| 알고리즘 편향 | 34–36장 | 옳은 방향이지만 선형 설정에 갇혀 있습니다. 최소 노름 수렴과 최대 마진 수렴은 증명되었고 심층망으로의 외삽은 미완입니다. |
| 경험적 규칙성 | 37–38장 | 맞히지만 설명하지 않습니다. 다음 모델의 손실을 몇 퍼센트 안에서 맞힙니다. |

</div>

- 39장은 셋 모두가 놓친 것을 다뤘습니다. 일반화의 상당 부분이 개별 표본의 암기에서 옵니다.

<div class="sub-item">

균등 수렴은 암기를 벌하고, 암묵적 편향은 암기를 예측하지 않으며, 스케일링 법칙은 암기를 언급하지 않습니다. 6부가 남기는 가장 큰 빈칸입니다.

</div>

- 예측 가능하다는 것이 이해했다는 뜻은 아닙니다. 설명하지 못하는 성능의 상당 부분이 개별 표본의 이름을 갖고 있습니다.

---
layout: prism
heading: 6부의 성적표 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/part6-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 35rem;" />

- 6부 연결 지도입니다. 아래쪽 띠가 일곱 장에 걸쳐 되풀이된 함정입니다. 상관은 높고 인과는 아닙니다.

<div class="sub-item">

해결책은 개입입니다. 평평함은 함수 보존 변환으로, 복잡도 지표는 통제된 개입으로, 압축은 이산화를 바꿔서, 스케일링은 실제로 외삽해서, 기여도는 실제로 지워서 검증합니다.

</div>

---
layout: prism
heading: 여섯 장이 요구한 습관
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
.slidev-layout td, .slidev-layout th { padding: 0.36rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.88em;">

| 장 | 습관 |
|---|---|
| 33장 | 경곗값을 실제로 계산해 봅니다. |
| 34장 | 주장의 등급(정리, 유도, 관찰, 은유)을 나눕니다. |
| 35장 | 어느 영역(게으른 학습, 특징 학습)에 있는지 잽니다. |
| 36장 | 같은 곡선을 만들 수 있는 기제를 모두 적고, 각각이 예측하는 다른 것을 잽니다. |
| 37장 | 재기 전에 그 양이 정의되는지를 먼저 확인합니다. |
| 38장 | 예측한 것과 이해한 것을 같은 말로 부르지 않습니다. |
| 39장 | 귀속은 실제로 지워서 검증하고, 평균이 지우는 배분을 따로 봅니다. |

</div>

- 상관 계수를 보고하기 전에 무엇을 바꿔 볼 수 있는지를 먼저 묻습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">삼각 긴장</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">불균등한 비용</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">6부의 성적표</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">오개념과 미해결 문제</span></p>
</div>
</div>

---
layout: prism
heading: 오개념 사전 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 편향–분산 U자 곡선은 보편 법칙이다.

<div class="sub-item">

제곱오차와 보간 이전 영역이라는 두 전제 위에서만 성립합니다. 용량을 보간 문턱 너머로 키우면 시험 오차가 다시 내려갑니다(33.4절).

</div>

- 무작위 레이블 실험은 딥러닝에 이론이 없음을 보였다.

<div class="sub-item">

보인 것은 가설 공간의 크기만으로는 일반화를 설명할 수 없다는 것입니다. 같은 실험이 알고리즘 편향 쪽 이론을 촉발했습니다.

</div>

- 평평한 최솟값이 잘 일반화한다는 것은 정리다.

<div class="sub-item">

관찰입니다. 층별 재척도 $W_1\to\alpha W_1$, $W_2\to W_2/\alpha$는 함수를 바꾸지 않으면서 헤시안 고윳값을 임의로 바꿉니다(정리 34.4.2).

</div>

- NTK가 딥러닝을 설명한다 / NTK는 쓸모없다.

<div class="sub-item">

둘 다 틀렸습니다. NTK는 정확히 정의된 극한의 증명된 결과이고, 실제 학습은 그 영역 밖에 있습니다. 주는 것은 설명이 아니라 기준선입니다.

</div>

---
layout: prism
heading: 오개념 사전 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.35em; }
</style>

- 창발 능력은 지표 착시일 뿐이다.

<div class="sub-item">

지표가 착시를 만드는 것은 사실입니다. 연속 지표로 다시 보아도 사라지지 않는 계단이 있고, 그것은 순차적 특징 학습이 예측하는 것입니다. "지표를 바꾸면 사라지는가"가 두 경우를 가르는 검정입니다.

</div>

- 정보 병목이 딥러닝의 압축을 설명한다.

<div class="sub-item">

결정론적 망에서 $I(X;T)$가 발산합니다. 압축 국면이 관찰되더라도 그것이 일반화를 설명한다는 증거가 없습니다. 현상은 실재하고 설명은 성립하지 않습니다.

</div>

- 암기는 언제나 나쁘다.

<div class="sub-item">

데이터가 롱테일이면 일부 표본의 암기가 최적 일반화에 필요합니다(정리 39.1.1). 잘못된 레이블도 똑같이 외워지므로 "암기는 좋다"도 틀렸습니다. 어떤 암기인지 물어야 합니다.

</div>

- 넷째, 다섯째, 일곱째는 양쪽 방향의 과장이 모두 틀린 경우입니다.

---
layout: prism
heading: 손으로 해야 할 계산 다섯
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.38rem 0.75rem; }
</style>

- 6부 마무리가 꼽은 유도입니다. 모듈 B에서는 다섯째를 3주차에 했습니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.85em;">

| | 유도 | 자리 |
|---|---|---|
| 1 | 이중 하강의 봉우리: 최소 노름 해의 잡음 항에 마르첸코–파스투르 법칙의 최소 특잇값을 넣습니다 | 명제 33.4.1, 모듈 A의 44.1절 |
| 2 | PAC-Bayes 경계: 돈스커–바라단 변분 공식에서 출발합니다 | 정리 33.6.1 |
| 3 | 암묵적 기울기 정칙화: 수정 손실 $L+\frac{\eta}{4}\lVert\nabla L\rVert^2$의 후방 오차 해석 | 식 (34.7) |
| 4 | NTK 스펙트럼이 학습 순서를 정한다: 오차의 고유 성분이 $e^{-\eta\lambda_kt}$로 줄어듭니다 | 명제 35.3.1 |
| 5 | 제약 $C=6ND$ 아래의 최적 배분 | 정리 38.2.1 |

</div>

- 문제 풀이 15분의 재료는 6부 마무리의 자기 점검 스무 문항입니다(유도 일곱, 계산 다섯, 반증 넷, 설계 넷).

<div class="sub-item">

오늘은 반증 문항 가운데 하나를 풉니다: "8B에서 없던 능력이 70B에서 생겼다"를 반박하세요. 어떤 지표로 다시 재야 하고, 다시 재도 남는 계단은 무엇을 뜻합니까?

</div>

---
layout: prism
heading: 미해결 목록 여섯
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 심층망의 암묵적 편향을 선형 설정 밖에서 특징짓지 못합니다.

- 안정성 가장자리 현상의 이론이 없습니다. 곡률이 $2/\eta$ 근처로 올라가 머무는 것은 반복 관찰되지만 유도는 국소 모델에 그칩니다.

- 파라미터화에 불변인 평평함 지표가 존재하는지 모릅니다.

- 특징 학습 동역학의 일반 이론이 없습니다. $\mu$P의 극한에서 무엇이 학습되는지는 두 층 밖에서 열려 있습니다.

- 스케일링 지수를 아키텍처와 데이터로부터 예측할 수 없습니다. 실제 지수는 언제나 사후에 적합됩니다.

- 기억·일반화·프라이버시를 동시에 개선할 수 있는 조건이 알려져 있지 않습니다.

---
layout: prism
heading: "연습: 프라이버시의 가격"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- $p=0.3$, $M=2000$, $n=1500$이므로 $\lambda=0.225$, $\tau_n\approx0.054$입니다. $K=2$, $\delta=10^{-5}$입니다.

- (a) $\varepsilon=0.1$에서 식 (39.33)의 상한과 식 (39.34)의 하한을 구하세요. $e^{0.1}\approx1.105$입니다.

- (b) 하한이 0이 되는 $\varepsilon$은 얼마입니까? $\ln1.5\approx0.405$입니다.

- (c&#41; (b)는 "$\varepsilon=8$이면 안전하다"는 주장과 어떤 관계입니까?

- (d) 전체 정확도로 5점 손해인 조치가 있습니다. 그 5점이 모두 질량 0.05인 꼬리에서 나왔다면 꼬리에 속한 표본에게는 무엇을 뜻합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 프라이버시의 가격"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- (a) 상한은 $e^{0.1}-1\approx0.105$이고, 하한은 $(0.5-0.105)\times0.054\approx0.021$입니다.

- (b) $\mu(\varepsilon)=1-1/K=0.5$가 되는 $\varepsilon=\ln1.5\approx0.405$입니다. 그보다 큰 $\varepsilon$에서는 이 하한이 아무것도 말하지 않습니다.

- (c&#41; $\varepsilon=8$에서 하한이 0이라는 것은 정확도 비용이 없다는 뜻이 아니라, 보장이 기억을 제약하지 않는다는 뜻입니다. 실습에서 회계가 보장하는 $\varepsilon$과 감사가 증명하는 $\varepsilon$ 사이가 두세 자릿수 벌어져 있었습니다.

- (d) 꼬리 안에서는 정확도를 거의 전부 잃은 것입니다. 실습의 $\varepsilon=3.64$에서 전체는 11점 손해이고 희소군은 상대적으로 67%를 잃었습니다.

<div class="sub-item">

집계 지표를 고르는 것 자체가 규범적 선택입니다. 기술적 분석은 선택지와 그 대가를 명시하는 데까지입니다.

</div>

---
layout: prism
heading: B회차 요약, 모듈 B를 마치며
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 꼬리 성능, 프라이버시, 압축 기반 경계가 표본별 기억 점수를 두고 서로 당깁니다. $\mathrm{mem}(i)\leq e^\varepsilon-1+\delta$입니다.

- 프라이버시의 비용은 꼬리가 냅니다. 자르기가 잡음보다 먼저 뭅니다.

- 6부의 세 갈래는 각각 손상되었거나, 선형에 갇혀 있거나, 맞히지만 설명하지 않습니다. 셋 모두 암기를 다루지 못합니다.

- 모듈 B의 다섯 주: 상전이라는 말의 등급, 정보량의 정의, 스케일링 법칙의 쓰임과 한계, 추론 시간 계산, 개별 표본의 기여.

- 강의 뒤 읽기: 39.3–39.5절, 6부 마무리.

- 이어지는 장: 46장(귀속의 삭제 검정)은 본 과정 31회에서, 51장(집단 간 성능 격차)과 52장(멤버십 추론과 차등 프라이버시)은 선택 모듈 F에서 다룹니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
