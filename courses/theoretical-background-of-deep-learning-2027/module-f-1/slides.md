---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module F1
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 F · 1주차: 기계적 해석가능성</p>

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
heading: "모듈 F 일정: 신뢰성"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F1</span> <span class="text-gray-900 dark:text-gray-100">기계적 해석가능성</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F2</span> <span style="color:#9aa0a6;">분포 변화와 일반화 실패</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F3</span> <span style="color:#9aa0a6;">공정성과 편향</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F4</span> <span style="color:#9aa0a6;">프라이버시와 기억</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F5</span> <span style="color:#9aa0a6;">프라이버시의 설계 · 8부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">회로 관점 (47.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">중첩과 다의 뉴런 (47.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">희소 오토인코더 (47.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">인과 개입: 활성 패치 (47.4절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">유도 헤드 (47.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">반증 가능한 해석 (47.6절)</p>
  </div>
</div>

---
layout: prism
heading: 모듈 F에서 다루는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
.slidev-layout td, .slidev-layout th { padding: 0.28rem 0.75rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.82em;">

| 주 | 범위 | 주장의 예 | 함께 보고할 것 |
|---|---|---|---|
| F1 | 47장 기계적 해석가능성 | "이 회로가 Y를 계산한다" | 개입 실험, 반증 가능한 예측, 절제 세기 훑기 |
| F2 | 49장 분포 변화 | "분포 변화에 강건하다" | 어느 유형의 변화인지와 그 근거 |
| F3 | 51장 공정성 | "이 모델은 공정하다" | 어느 계열인지, 나머지 계열의 값 |
| F4 | 52.1–52.4절 프라이버시 | "DP를 적용했다" | $(\nu,c,B,T,q)$, 회계 방법, 집단별 성능 |
| F5 | 52.5절, 8부 마무리 | "합성 데이터라 안전하다" | 원본 표본에 대한 공격 결과 |

</div>

- 8부에서 본 과정(30–32회)이 다루지 않은 네 장입니다. 표는 8부 마무리의 보고 규약표에서 한 줄씩 가져왔습니다.

- 책의 세 표지: <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span> 무작위·자명 기준선과 대조하지 않으면 성립하지 않는 주장, <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span> 선택을 밝히지 않으면 재현되지 않는 주장, <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span> 관찰만으로는 지지되지 않는 주장.

<div class="sub-item">

표지의 색은 책이 아니라 이 덱에서 정했습니다.

</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 본 과정 31회(46장): 귀속 방법은 무작위 기준선과 위생 검사 없이는 읽을 수 없었습니다. 귀속은 입력의 어디가 중요한지를 말했습니다.

- 13.10절: MLP 층을 키–값 메모리로 읽었고, 단위는 뉴런이 아니라 방향이라고 교정했습니다.

- 36.2절(모듈 B): 그로킹한 모델이 모듈러 덧셈을 푸리에 회로로 푼다고 예고했습니다.

- 24.6절(모듈 E): 문맥 내 학습을 현상 수준에서 다뤘고, 기제는 47.5절로 미뤘습니다.

<div class="sub-item">

오늘은 모델의 안쪽입니다. 가중치와 활성을 사람이 이해하는 절차로 옮길 수 있는지, 옮겼다는 주장을 어떻게 검사하는지를 봅니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 가중치를 알고리즘으로 읽을 수 있다는 주장은 무엇이 함께 와야 검사할 수 있습니까?

- 뉴런 하나가 개념 하나를 담습니까?

- 활성을 지웠더니 출력이 바뀌었습니다. 그 방향은 특징입니까?

- 회로와 능력이 같은 시점에 나타났습니다. 회로가 능력을 만든 것입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">회로 관점</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">중첩과 다의 뉴런</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">희소 오토인코더</span></p>
</div>
</div>

---
layout: prism
heading: 회로 관점 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 27rem;" />

- (정의 47.1.1) 특징은 활성 공간의 방향으로, 그 성분이 입력의 이해 가능한 성질과 대응하는 것입니다. 회로는 그런 특징들과 그것을 잇는 가중치의 부분집합으로, 하나의 부분 알고리즘을 이룹니다.

- 검사 가능하려면 셋이 함께 옵니다(그림 47.1): 지목 <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>, 개입과 대조 <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span> <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>, 완전성(지목한 것만으로 성능의 몇 퍼센트가 설명되는가).

- 성공 사례: 곡선 검출기(부분), 유도 헤드(부분), 모듈러 산술의 푸리에 회로(거의 완전). 셋 다 소형 모델이거나 큰 모델의 좁은 조각입니다.

---
layout: prism
heading: 회로 관점 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-fig-1-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 47.2: $p=53$의 모듈러 덧셈입니다. 학습 정확도는 250스텝, 시험 정확도는 9000스텝에 99%를 넘습니다.

- 임베딩의 상위 8개 주파수가 차지하는 세기가 학습 전 0.3472에서 0.5317로 모입니다. 1.53배입니다.

- 상위 주파수만 남겨 재구성하면 8개에서 0.923, 16개에서 0.995입니다. "소수의 주파수"는 26개 가운데 16개입니다.

- 푸리에 기저를 고른 것은 답을 알았기 때문입니다. "알고리즘으로 읽힌다"는 연구자가 고른 좌표계 위의 진술입니다.

</div>
</div>

---
layout: prism
heading: "실험: 손으로 만든 푸리에 회로"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); p = 53
a, b = np.meshgrid(np.arange(p), np.arange(p), indexing="ij"); c = np.arange(p); truth = (a + b) % p
def logits(freqs, noise):
    out = np.zeros((p, p, p))
    for k in freqs:
        w = 2 * np.pi * k / p; e = lambda f, v: f(w * v) + noise * rng.normal(size=(p, p))   # 잡음 낀 임베딩
        ca, sa, cb, sb = e(np.cos, a), e(np.sin, a), e(np.cos, b), e(np.sin, b)
        cs, sn = ca * cb - sa * sb, sa * cb + ca * sb              # 각의 덧셈: cos w(a+b), sin w(a+b)
        out += cs[..., None] * np.cos(w * c) + sn[..., None] * np.sin(w * c)   # 모든 c 에 대해 cos w(a+b-c)
    return out
print("주파수의 수    잡음 0     잡음 0.3    잡음 0.6")
for n in [1, 2, 4, 8, 16, 26]:
    fr = rng.choice(np.arange(1, 27), n, replace=False)
    acc = [(logits(fr, s).argmax(-1) == truth).mean() for s in (0.0, 0.3, 0.6)]
    print(f"{n:8d}     {acc[0]:.3f}     {acc[1]:.3f}     {acc[2]:.3f}")
print("잡음이 없으면 주파수 하나로 충분합니다. 잡음이 있으면 여러 주파수의 표결이 필요합니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">회로 관점</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">중첩과 다의 뉴런</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">희소 오토인코더</span></p>
</div>
</div>

---
layout: prism
heading: 중첩과 다의 뉴런 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 47.2.1) 표현 차원 $m$보다 많은 $n>m$개의 특징을 서로 직교하지 않는 방향에 실어 저장하는 것이 중첩입니다. 대가는 간섭 $\langle v_i,v_j\rangle\neq0$입니다.

- 한 번에 켜지는 특징이 몇 개뿐이면 겹쳐 담아도 대부분 방해하지 않습니다. 희소성이 용량을 삽니다.

- 장난감 모델, 식 (47.1): $\hat x=\mathrm{ReLU}(W^\top Wx+b)$, $W\in\mathbb{R}^{m\times n}$. 손실은 중요도 $I_i$로 가중한 재구성 오차입니다.

- (명제 47.2.1) 특징당 차원, 식 (47.2):

$$
D_i=\frac{\lVert W_i\rVert^4}{\sum_j\langle W_i,W_j\rangle^2}
$$

- 직교하면 $D_i=1$, $k$개가 한 방향을 나눠 쓰면 $D_i=1/k$입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 88%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 평면에 n개의 특징"
---

<SuperpositionPlay />

---
layout: prism
heading: 중첩과 다의 뉴런 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 47.4: $n=20$, $m=5$에서 희소도를 훑었습니다. 중요도는 $I_i=0.85^i$입니다.

- 희소도 0에서는 5개만 담고 특징당 차원이 1.00입니다. 0.6부터 1 아래로 내려가고(8개, 0.62), 0.99에서는 17개를 담습니다(0.29).

- 은닉 좌표 하나가 반응하는 특징의 수는 3.6에서 10.4로 늡니다. "뉴런 하나 = 개념 하나"가 성립하지 않습니다.

- 존슨–린덴슈트라우스의 하한은 $m=5$에서 1.06–1.66인데 실제로는 17개입니다. 옮길 수 있는 것은 개념이고 수는 이 설정의 것입니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">회로 관점</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">중첩과 다의 뉴런</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">희소 오토인코더</span></p>
</div>
</div>

---
layout: prism
heading: 희소 오토인코더 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 31rem;" />

- (정의 47.3.1) 활성 $h\in\mathbb{R}^m$을 크기 $d\gg m$의 사전으로 분해합니다. 식 (47.3): $f=\mathrm{ReLU}(W_e(h-b_{\text{pre}})+b_e)$, $\hat h=W_df+b_{\text{pre}}$. 목적함수는 $\lVert\hat h-h\rVert^2+\lambda\lVert f\rVert_1$입니다.

- 중첩은 적은 차원에 많은 것을 희소하게 담은 것이므로, 많은 차원에 하나씩 펼치면 풀린다는 논리입니다.

- $\lambda$와 $d$는 자유 파라미터이고 옳은 값을 정해 주는 원리가 없습니다. 재구성 손실, $L_0$, 죽은 특징 비율은 어느 것도 인과를 재지 않습니다.

---
layout: prism
heading: 희소 오토인코더 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 47.6: $\lambda$를 $10^{-3}$에서 0.3으로 올리면 $L_0$가 12.8에서 2.4로, 미설명 분산이 0.003에서 0.082로 갑니다. 참값은 2.01입니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

- 참 특징과의 최대 코사인은 평균 0.9945입니다. 무작위 단위 벡터도 평균 0.8713이고 39.5%가 0.9를 넘습니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 사전을 40에서 80으로 키우면 새 원소 50개가 기존 원소와 0.9 이상 겹칩니다. 특징이 쪼개집니다.

- 방향 하나를 지운 출력 변화(식 47.4): 참 특징 0.00694, 사전 방향 0.01327, 무작위 방향 0.01482.

</div>
</div>

---
layout: prism
heading: "연습: 겹쳐 담기와 세어 보기"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $m=2$, $n=3$이고 노름이 같은 세 방향의 간섭 $\sum_{i\neq j}\langle W_i,W_j\rangle^2$을 최소화하는 배치는 무엇입니까? 그때의 특징당 차원을 구하세요.

- (b) 두 특징이 서로 반대 방향(대척점)에 놓이면 특징당 차원은 얼마입니까? 표 47.3에서 그 값 근처에 특징이 몰리는 희소도는 어디입니까?

- (c&#41; 상위 8개 주파수만 남기면 세기의 53%, 정확도 0.923입니다. "모델은 소수의 주파수로 계산한다"는 문장을 수와 함께 다시 쓰세요.

- (d) 5차원에 사전 40개를 두면 무작위 벡터와의 최대 코사인도 평균 0.87입니다. "참 특징을 0.99로 회수했다"는 보고에 무엇이 빠졌습니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 겹쳐 담기와 세어 보기"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $120^\circ$ 간격의 세 방향입니다. 쌍마다 $\cos^2120^\circ=\tfrac14$이라 간섭은 $6\times\tfrac14=1.5$이고, $D_i=1/(1+2\times\tfrac14)=\tfrac23$입니다. 세 특징의 합은 $2=m$입니다.

- (b) $\langle W_i,W_j\rangle^2=\lVert W_i\rVert^4$이므로 $D_i=\tfrac12$입니다. 희소도 0.9에서 특징당 차원이 0.5 근처에 여섯 개 몰립니다.

- (c&#41; "전체 26개 가운데 16개의 주파수가 있어야 정확도 0.995가 회복된다. 8개로는 0.923이다." 방향은 맞지만 수를 대면 절반이 넘습니다.

- (d) 무작위 방향 대조군입니다. 0.99는 0.87과 나란히 놓을 때만 읽을 수 있습니다. 그리고 회수는 인과가 아닙니다. 지웠을 때의 효과도 무작위 방향과 비교해야 합니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 2.2em; }
</style>

- 회로 주장은 지목, 개입과 대조, 완전성이 함께 와야 검사할 수 있습니다. 완결된 해부는 과제가 하나이고 답을 아는 자리에서만 나왔습니다.

- 특징이 차원보다 많으면 겹쳐 담습니다. 희소성이 그것을 가능하게 하고, 뉴런 하나가 여러 특징에 반응합니다.

- 희소 오토인코더는 겹친 방향을 펼칩니다. 사전 크기와 희소성 계수가 답을 바꾸고, 재구성이 좋아도 인과적이지 않을 수 있습니다.

- 세어 보거나 무작위 대조군을 넣으면 서사가 흔들립니다.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 F · 1주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">인과 개입, 유도 헤드, 반증 가능한 해석</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">인과 개입: 활성 패치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유도 헤드</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반증 가능한 해석</span></p>
</div>
</div>

---
layout: prism
heading: "인과 개입: 활성 패치 (1/2)"
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 26rem;" />

- (정의 47.4.1) 깨끗한 입력 $x$와 오염된 입력 $x'$로 모델을 돌리고, 오염된 실행의 한 자리의 활성을 깨끗한 실행의 것으로 갈아 끼웁니다. 회복률, 식 (47.5):

$$
R=\frac{\mathcal{L}(x')-\mathcal{L}_{\text{patch}}}{\mathcal{L}(x')-\mathcal{L}(x)}
$$

- 관찰이 아니라 조작입니다($\mathrm{do}$ 연산). 경로 패치는 $A\to B$ 경로만 이식해 그 기여를 분리합니다. 매개 분석과 같은 구조입니다.

- 분모는 오염을 어떻게 만드느냐가 정합니다. 대조 쌍의 구성은 질문 그 자체입니다. <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

---
layout: prism
heading: "인과 개입: 활성 패치 (2/2)"
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 그림 47.8: 뒤 절반이 앞 절반의 반복인 수열에 두 층 어텐션 모델을 학습했습니다.

- 1층의 앞 절반을 이식하면 회복률 1.0002, 뒤 절반은 0.0135입니다. 2층은 반대입니다(0.0000과 1.0000). 1층이 앞 절반에 써 두고 2층이 읽습니다.

- 패치한 활성의 마할라노비스 거리는 자연 활성과 같았습니다(7.682와 7.711). 확인한 뒤에야 할 수 있는 말입니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 완전 절제는 두 층 모두 손실을 무너뜨립니다(5.475와 4.456). 출력 배율 0.5에서는 1층이 1.436, 2층이 0.036입니다. 포화된 개입은 순위를 주지 못합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인과 개입: 활성 패치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">유도 헤드</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">반증 가능한 해석</span></p>
</div>
</div>

---
layout: prism
heading: 유도 헤드 (1/2)
---

<div style="display:grid; grid-template-columns: 1.5fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 47.5.1) 유도 회로는 두 성분입니다. 이전 토큰 헤드는 각 위치에 바로 앞 토큰의 정보를 써 둡니다. 유도 헤드는 현재 토큰과 같은 토큰이 앞서 나온 자리를 찾아 그 다음 토큰을 복사해 옵니다.

- 둘이 함께 있어야 "$[A][B]\dots[A]\to[B]$"가 구현됩니다(그림 47.9).

- 유도 점수: 반복 구간의 각 위치에서 "직전 등장의 다음 자리"에 준 어텐션의 평균입니다.

- 동시 출현: 유도 점수가 오르는 시점과 반복 구간의 손실이 내려가는 시점의 차이가 0스텝이고 두 곡선의 상관이 $-0.9715$입니다. 첫 등장 구간의 손실은 $\log32=3.466$의 바닥에 그대로입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 유도 헤드 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 47.6의 세 겹 증거:

<div class="sub-item">

(a) 동시 출현: 상관 $-0.9715$. 배제하는 것은 무관함뿐입니다.

</div>

<div class="sub-item">

(b) 대조군: 반복이 없는 수열로 학습하면 유도 점수가 0.028에서 0.032입니다. 본 실험은 0.4304입니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

</div>

<div class="sub-item">

(c) 개입: 2층 출력을 줄이면 손실이 0.009에서 4.451입니다. 1층을 줄이면 2층의 유도 점수가 0.0623으로 무너집니다. <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span>

</div>

- 이 필요성은 과제가 강제한 것입니다. 실제 언어 모델에는 경로가 여럿이라 "기여한다"까지만 갈 수 있습니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">인과 개입: 활성 패치</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">유도 헤드</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">반증 가능한 해석</span></p>
</div>
</div>

---
layout: prism
heading: 반증 가능한 해석 (1/2)
---

<div style="display:grid; grid-template-columns: 1.6fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (정의 47.6.1) 해석 주장이 적어야 할 네 자리:

<div class="sub-item">

지목: 어느 성분인가 <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span>

</div>

<div class="sub-item">

예측: 그것이 $X$를 계산한다면 무엇이 관찰되어야 하는가

</div>

<div class="sub-item">

대조: 지목하지 않은 같은 크기의 성분에서는 무엇이 관찰되어야 하는가 <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

</div>

<div class="sub-item">

완전성: 그 성분만으로 성능의 몇 퍼센트가 설명되는가

</div>

- 확인하는 절차는 다섯 단계입니다(그림 47.13). 예측 가운데 최소 하나는 개입, 최소 하나는 새 데이터여야 합니다.

- 세 지표: 인과 매개 효과(회복률), 대체 손실(이해한 것으로 갈아 끼웠을 때의 저하), 완전성. 식 (47.6):

$$
\text{완전성}=\frac{\text{성능}(\text{지목한 것만})}{\text{성능}(\text{전체})}
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-tikz-07.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 92%;" />

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 완전성과 무작위 대조군"
---

<CompletenessPlay />

---
layout: prism
heading: 반증 가능한 해석 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch47-fig-6-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 표 47.7: 47.1.5항의 해석을 네 명제로 바꿔 검사했습니다.

<div class="sub-item">

P1 학습이 주파수를 모은다: 1.53배. P2 상위 $k$개로 회복: $k=16$에 0.995.

</div>

<div class="sub-item">

P3 (개입) 상위 6개를 지우면 0.7346, 하위 6개를 지우면 0.9975. <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span> <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

</div>

<div class="sub-item">

P4 (새 데이터) 새 시드와 새 법에서 4개 중 3개만 재현. $p=61$에서 P3의 격차가 0.0998입니다.

</div>

- 완전성: 상위 8개만 남기면 0.9227, 무작위 8개는 0.5236입니다. 해석이 가져온 것은 그 차이입니다.

</div>
</div>

---
layout: prism
heading: "실험: 상위 k개와 무작위 k개"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(1); p = 53
a, b = np.meshgrid(np.arange(p), np.arange(p), indexing="ij"); c = np.arange(p); truth = (a + b) % p
amp = 0.8 ** np.arange(26)                                         # 주파수마다 다른 세기 (큰 것부터)
noise = 0.5 * rng.normal(size=(p, p, p))                          # 주파수로 설명되지 않는 나머지
def acc(keep):
    z = noise.copy()
    for k in keep: z += amp[k] * np.cos(2 * np.pi * (k + 1) * ((a + b)[..., None] - c) / p)
    return (z.argmax(-1) == truth).mean()
full = acc(range(26)); print(f"전체 26개: 정확도 {full:.3f}")
print(" 남긴 수   상위 k개   완전성    무작위 k개 (20회 평균)   완전성")
for k in [4, 8, 16]:
    top = acc(range(k)); rnd = np.mean([acc(rng.choice(26, k, replace=False)) for _ in range(20)])
    print(f"{k:6d}    {top:.3f}    {top / full:.3f}       {rnd:.3f}                {rnd / full:.3f}")
print("완전성은 같은 크기의 무작위 성분과 나란히 놓을 때만 읽을 수 있습니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 회복률, 완전성, 절제"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 깨끗한 실행의 손실이 0.0156, 오염된 실행이 9.4357입니다. 한 자리를 이식한 뒤 손실이 4.90이면 회복률은 얼마입니까?

- (b) 상위 8개만 남긴 정확도가 0.9227, 전체가 0.9959, 무작위 8개가 0.5236입니다. 완전성과 대조군의 완전성을 구하세요.

- (c&#41; 출력 배율 0.5에서 손실이 1층을 줄이면 0.021에서 1.436, 2층을 줄이면 0.036입니다. 각각 몇 배입니까? 완전 절제(5.475와 4.456)만 보았다면 무엇을 놓쳤습니까?

- (d) 두 곡선의 상관이 $-0.97$입니다. 이 관찰과 어울리는 인과 구조 셋을 적고, 그것을 가르는 실험을 말하세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 회복률, 완전성, 절제"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $R=(9.4357-4.90)/(9.4357-0.0156)\approx0.48$입니다. 표 47.4의 "앞 절반의 앞쪽"에 해당하는 값입니다. 정보가 앞 절반에 고르게 퍼져 있습니다.

- (b) $0.9227/0.9959\approx0.927$과 $0.5236/0.9959\approx0.526$입니다. 해석이 가져온 것은 약 0.40입니다.

- (c&#41; 약 68배와 1.7배입니다. 완전 절제에서는 두 층이 대칭으로 보입니다. 세기를 훑어야 1층이 훨씬 민감하다는 비대칭이 드러납니다.

- (d) 회로가 능력을 만든다, 능력을 배우다 보니 회로가 생긴다, 셋째 원인이 둘을 함께 만든다. 가르는 것은 개입입니다. 절제는 필요성까지만 줍니다. 충분성은 회로를 심어서 능력이 생기는 것을 보여야 합니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 활성 패치는 관찰이 아니라 조작입니다. 회복률은 오염의 설계에 따라 달라지고, 패치한 활성이 분포 안에 있는지 확인해야 합니다.

- 유도 회로는 두 층에 걸친 하나의 회로입니다. 동시 출현, 대조군, 개입의 세 겹 증거가 있고, 그래도 문맥 내 학습의 전부는 아닙니다.

- 해석 주장은 지목, 예측, 대조, 완전성의 네 자리를 채워야 검사할 수 있습니다. 예측 가운데 하나는 개입, 하나는 새 데이터입니다.

- 강의 뒤 읽기: 47.1–47.6절.

- 다음 주: 분포 변화의 세 유형, 중요도 가중, 지름길 학습(49.1–49.3절), 분포 밖 탐지, 도메인 일반화, 레이블 없는 성능 감시(49.4–49.6절).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
