---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module F5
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 F · 5주차: 프라이버시의 설계 · 8부 마무리</p>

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
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F1</span> <span style="color:#9aa0a6;">기계적 해석가능성</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F2</span> <span style="color:#9aa0a6;">분포 변화와 일반화 실패</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F3</span> <span style="color:#9aa0a6;">공정성과 편향</span></p>
  </div>
  <div>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F4</span> <span style="color:#9aa0a6;">프라이버시와 기억</span></p>
    <p style="margin: 1.4rem 0; font-size: 1.25rem;"><span style="color:#4a6fa5; font-weight:bold;">F5</span> <span class="text-gray-900 dark:text-gray-100">프라이버시의 설계 · 8부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">세 목표의 교환과 대안 접근 (52.5.1–52.5.3항)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위협 모델과 대시보드 (52.5.4–52.5.7항)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">보고 규약표와 오개념 사전</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">계산 다섯 개, 연결 지도, 미해결 목록</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- 지난주 A회차: 멤버십 추론의 평균 지표는 소수에 집중된 위험을 감췄고, 추출 실패는 기억의 부재가 아니었습니다. 공격은 하한이었습니다.

- 지난주 B회차: 차등 프라이버시는 상한이고, DP-SGD의 대가는 드문 표본에 몰렸습니다. $\varepsilon$만으로는 재현되지 않았습니다.

- 3주차(51장): 기저율이 다르면 공정성의 세 계열을 함께 만족시킬 수 없었습니다.

- 25.6절(모듈 C): 생성 모델은 학습 데이터를 기억합니다.

<div class="sub-item">

오늘 A회차는 프라이버시, 효용, 공정성을 한 표에 올리고, B회차는 8부 전체를 보고의 형식 하나로 정리합니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.5em; }
</style>

- 프라이버시를 지키는 여러 방법 가운데 "얼마나 지켰는지"를 말할 수 있는 것은 무엇입니까?

- 합성 데이터로 학습하면 원본은 안전합니까?

- 가장 순해 보이는 조치가 가장 싼 조치입니까?

- 8부의 일곱 장이 공통으로 남긴 것은 무엇입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">세 목표의 교환과 대안 접근</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위협 모델과 대시보드</span></p>
</div>
</div>

---
layout: prism
heading: 세 목표의 교환
---

<div style="display:grid; grid-template-columns: 1.25fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 세 축은 프라이버시, 효용, 공정성입니다. 그림 52.8은 각 변에 이 부에서 잰 값을 붙였습니다.

- 프라이버시–효용: 공격이 우연 수준이 되는 잡음에서 시험 정확도도 우연에 가까웠습니다(표 52.15).

- 프라이버시–공정성: DP-SGD에서 드문 덩어리가 다수의 2.2배로 다쳤습니다(표 52.14).

- 공정성–효용: 최악 집단을 올리면 평균을 내주었습니다(51.5절).

- 세 요구는 같은 데이터 위에서 서로를 방해합니다. 드문 것을 지우면 프라이버시가 좋아지는데, 드문 것이 곧 소수 집단입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-tikz-04.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 대안 접근과 각각이 보장하는 것
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.82em;">

| 접근 | 무엇을 하는가 | 무엇을 보장하는가 | 이 절의 실측 |
|---|---|---|---|
| DP-SGD | 절단 + 잡음 | $(\varepsilon,\delta)$ | 정확도 −0.0224, 격차 +0.0116 |
| 데이터 최소화 | 특징을 줄입니다 | 없음 | 격차 3.2배 |
| 연합 학습 | 원데이터를 옮기지 않습니다 | 없음(갱신은 샙니다) | — |
| 합성 데이터 | 생성 모델에서 뽑습니다 | 없음 | LiRA AUC 0.6108 |

</div>

- (표 52.17) "없음"이 세 번 나옵니다. 나쁜 방법이라는 뜻이 아니라, 위험을 줄일 수는 있어도 얼마나 줄였는지 말하지 못한다는 뜻입니다. 말하지 못하면 비교할 수 없습니다.

- 연합 학습에서 서버로 가는 갱신은 데이터의 함수이므로 정보가 실립니다.

- 정량적 보장을 갖는 것은 DP 한 줄뿐이고, 그 줄의 대가는 지난주에 쟀습니다.

---
layout: prism
heading: 합성 데이터의 프라이버시
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch52-fig-5-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 생성 모델이 원본을 기억한다는 것(25.6절)의 직접적인 귀결입니다. 합성 데이터로 학습한 모델에 원본 표본의 멤버십 추론을 걸었습니다.

- 표 52.18: LiRA AUC가 원본 학습 0.7019, 합성 데이터 0.6108입니다. TPR@0.1%는 0.0125와 0.0058로, 합성을 거쳐도 우연의 5.8배입니다.

- 줄기는 했지만 사라지지 않았고, 얼마나 줄었는지는 이 실험을 해 봐야만 압니다. <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span>

- 보장을 얻으려면 생성 모델 자체를 DP로 학습해야 합니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">세 목표의 교환과 대안 접근</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">위협 모델과 대시보드</span></p>
</div>
</div>

---
layout: prism
heading: 위협 모델을 먼저 적습니다
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 88%; font-size: 0.82em;">

| 위협 모델 | 유효한 방어 | 근거 |
|---|---|---|
| 모델 출력만 봅니다(멤버십 추론) | DP-SGD, 정칙화 | 52.1.5항, 52.4.5항 |
| 모델에서 문장을 뽑습니다(추출) | 중복 제거, DP | 52.2.5항 |
| 집계 통계만 공개합니다 | 라플라스/가우시안 기법 | 52.3.5항 |
| 데이터를 통째로 넘깁니다 | 어떤 사후 조치도 부족 | 52.5.3항 |

</div>

- (표 52.19) 방어는 위협 모델에 대해서만 뜻을 가집니다. 48장의 원칙이 반복됩니다.

- "익명화했다"에는 위협 모델과 정량적 값, 재식별 공격을 실제로 걸어 본 결과가 따라와야 합니다. <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span>

- 없으면 규제 요건을 형식적으로 충족하면서 실질적 위험을 그대로 남길 수 있습니다.

---
layout: prism
heading: 세 지표를 함께 재는 대시보드
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
.slidev-layout td, .slidev-layout th { padding: 0.25rem 0.6rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 접근 | 정확도 | 다수 | 드문 | 격차 | 정량적 보장 |
|---|---|---|---|---|---|
| 원본 학습 | **0.8998** | 0.9094 | 0.8111 | +0.0983 | 없음 |
| DP-SGD ($\nu=15$) | 0.8774 | 0.8881 | 0.7782 | +0.1099 | $(\varepsilon,\delta)$ |
| 데이터 최소화(특징 1/2) | 0.8770 | 0.9078 | **0.5914** | **+0.3164** | 없음 |
| 합성 데이터 | 0.8976 | 0.9072 | 0.8090 | +0.0981 | 없음 |

</div>

- (표 52.20) 전체 정확도로 보면 데이터 최소화와 DP-SGD의 대가는 같은 크기입니다.

- 집단별로 보면 데이터 최소화에서 드문 덩어리가 무너집니다. 그 덩어리의 규칙을 담은 특징이 먼저 사라졌습니다.

- 공정성 비용은 조치의 세기가 아니라 무엇을 지우는지에 달려 있습니다. 세 축을 동시에 이기는 줄은 없습니다.

---
layout: prism
heading: "플레이그라운드: 세 축의 대시보드"
---

<DashboardPlay />

---
layout: prism
heading: "실험: 특징을 절반으로 줄이면 누가 다치는가"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d = 40
w_major = np.r_[rng.normal(size=d // 2), np.zeros(d // 2)]        # 다수의 규칙은 앞쪽 특징에 있다
w_rare = np.r_[np.zeros(d // 2), rng.normal(size=d // 2)]         # 드문 덩어리의 규칙은 뒤쪽 특징에 있다
def data(n, frac=0.1):
    X = rng.normal(size=(n, d)); g = rng.random(n) < frac
    y = np.where(g, X @ w_rare, X @ w_major) > 0
    return np.c_[X, g, X * g[:, None]], y * 2.0 - 1, g             # 덩어리 표지와 상호작용 항을 특징으로 준다
def fit_eval(cols, noise=0.0):
    w = np.linalg.lstsq(Xtr[:, cols], ytr, rcond=None)[0] + noise * rng.normal(size=len(cols))
    ok = np.sign(Xte[:, cols] @ w) == yte
    return ok.mean(), ok[~gte].mean(), ok[gte].mean()
Xtr, ytr, gtr = data(5000); Xte, yte, gte = data(20000)
full = np.arange(Xtr.shape[1]); half = np.r_[np.arange(d // 2), d, d + 1 + np.arange(d // 2)]  # 뒤쪽 절반을 지운다
rand = np.r_[rng.choice(d, d // 2, replace=False), d]; rand = np.r_[rand, d + 1 + rand[:-1]]   # 무작위 절반 [대조군]
print("설정                         전체     다수     드문     격차")
for name, cols, nz in [("원본", full, 0), ("가중치에 잡음 (장난감)", full, 0.04), ("뒤쪽 특징 절반 제거", half, 0),
                       ("무작위 절반 제거 [대조군]", rand, 0)]:
    a, m, r = fit_eval(cols, nz); print(f"{name:<22s}  {a:.4f}  {m:.4f}  {r:.4f}  {m - r:+.4f}")
print("같은 수의 특징을 지워도 누가 다치는지는 무엇을 지웠는지에 달려 있습니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 위협 모델과 대안의 값"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 표 52.20에서 데이터 최소화와 DP-SGD의 전체 정확도 손실, 그리고 격차의 변화를 각각 구하세요. 격차는 원본의 몇 배가 됩니까?

- (b) 병원이 환자 기록으로 만든 합성 데이터를 외부에 통째로 공개하려 합니다. 표 52.19의 어느 줄에 해당하고, 공개 전에 무엇을 재야 합니까?

- (c&#41; "연합 학습이므로 데이터가 기기를 떠나지 않아 안전하다." 표 52.17의 언어로 이 문장을 고쳐 쓰세요.

- (d) 프라이버시 방어를 고르기 전에 적어야 할 것을 네 가지 적어 보세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 위협 모델과 대안의 값"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 손실은 0.0228과 0.0224로 같습니다. 격차는 최소화가 +0.0983에서 +0.3164로 3.2배, DP-SGD가 +0.1099로 1.1배입니다.

- (b) "데이터를 통째로 넘긴다"입니다. 원본 표본에 대한 멤버십 추론을 실제로 걸어 낮은 위양성률의 TPR을 재야 합니다. 보장이 필요하면 생성 모델을 DP로 학습합니다.

- (c&#41; "원데이터는 옮기지 않지만 갱신은 정보를 싣고 나가며, 얼마나 새는지에 대한 정량적 보장은 없다."

- (d) 예: 공격자가 무엇에 접근하는가(출력, 가중치, 데이터), 무엇을 알고 있는가(부수 정보), 무엇을 얻으려 하는가(멤버십, 내용), 어떤 값을 어떤 수준 이하로 둘 것인가. 여기의 네 항목은 강의자가 정리한 것입니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.9em; }
</style>

- 프라이버시 조치 가운데 정량적 보장을 주는 것은 DP뿐입니다. 나머지는 위험을 줄일 수 있어도 얼마나 줄였는지 말하지 못합니다.

- 합성 데이터는 자동으로 안전하지 않습니다. 원본 표본에 공격을 걸어 봐야 압니다.

- 방어는 위협 모델을 적은 뒤에 고릅니다.

- 세 축을 함께 재면 가장 순해 보이던 조치가 소수 집단에게 가장 비쌌습니다.

<div class="sub-item">

8부의 결론: 신뢰성은 단일 지표가 아니라 목표들의 집합이며, 그 사이의 교환을 명시하는 것이 최소 요건입니다.

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 F · 5주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">8부 마무리: 보고 규약표, 오개념 사전, 계산 다섯 개, 미해결 목록</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">보고 규약표와 오개념 사전</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">계산 다섯 개, 연결 지도, 미해결 목록</span></p>
</div>
</div>

---
layout: prism
heading: "보고 규약표 (1/3): 세 표지"
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 8부가 남기는 실무의 산출물은 방법의 목록이 아니라 보고의 형식입니다. 주장을 읽거나 쓸 때 함께 있어야 하는 정보를 표로 묶습니다.

- <span style="color:#0072B2; font-weight:bold;">&#91;대조군&#93;</span> 무작위 기준선이나 자명한 기준선과 대조하지 않으면 성립하지 않는 주장입니다.

- <span style="color:#B07D00; font-weight:bold;">&#91;명세&#93;</span> 선택을 밝히지 않으면 재현되지 않는 주장입니다.

- <span style="color:#D55E00; font-weight:bold;">&#91;개입&#93;</span> 관찰만으로는 지지되지 않는 주장입니다.

- 표의 스무 줄 가운데 [명세]가 열한 번으로 가장 많습니다. 이 부의 주제에서 가장 흔한 실패는 틀린 계산이 아니라 밝히지 않은 선택입니다.

<div class="sub-item">

하나의 수로 요약하는 순간 서로 다른 실패가 같은 값으로 접힙니다. 일곱 장의 결론이 모두 이 모양이었습니다.

</div>

---
layout: prism
heading: "보고 규약표 (2/3): 해석과 강건성"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 주장 | 함께 보고해야 하는 것 | 표지 |
|---|---|---|
| "이 귀속 방법이 낫다" | 무작위 기준선, 위생 검사 통과 여부 | 대조군 |
| "이 귀속이 X를 설명한다" | 기준점과 그것을 고른 근거 | 명세 |
| "이 회로가 Y를 계산한다" | 개입 실험, 반증 가능한 예측, 절제 세기 훑기 | 개입 |
| "이 방향이 특징을 담는다" | 무작위 방향 대조군의 개입 효과 | 대조군 |
| "이 방어가 강건하다" | 위협 모델, 공격 세기, 적응적 공격 결과 | 대조군 |
| "분포 변화에 강건하다" | 어느 유형인지와 그 근거 | 명세 |
| "중요도 가중으로 보정했다" | ESS, 최대 가중치, 절단 문턱, 지지집합 겹침 | 명세 |
| "도메인 일반화를 개선했다" | 모델 선택 규약과 같은 규약의 ERM 기준선 | 대조군 |

</div>

<div class="sub-item">

셋째와 넷째 줄은 1주차(47장), 여섯째부터 여덟째 줄은 2주차(49장)에서 직접 쟀습니다. 인증 반경의 줄은 생략했습니다.

</div>

---
layout: prism
heading: "보고 규약표 (3/3): 불확실성, 공정성, 프라이버시"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 주장 | 함께 보고해야 하는 것 | 표지 |
|---|---|---|
| "잘 보정되었다" | ECE의 구간 수와 방식, 부분군별 ECE | 명세 |
| "90%를 보장한다" | $\alpha$, 부적합 점수, $n_\mathrm{cal}$, 집합 크기, 그룹별 포괄 | 명세 |
| "이 모델은 공정하다" | 어느 계열인지, 나머지 두 계열의 값, 고른 근거 | 명세 |
| "보호 속성을 쓰지 않았다" | 특징만으로 $A$를 맞히는 정확도 | 대조군 |
| "최악 집단을 개선했다" | 집단 정의와 근거, 평가 분포, 평균 성능의 손실 | 명세 |
| "프라이버시가 보호된다" | 위협 모델과 정량적 값, 낮은 위양성률의 TPR | 명세 |
| "기억되지 않았다" | 노출도와 후보 공간의 크기 | 명세 |
| "DP를 적용했다" | $(\nu,c,B,T,q)$, 회계 방법, 집단별 성능 | 명세 |
| "합성 데이터라 안전하다" | 원본 표본에 대한 공격 결과 | 대조군 |

</div>

<div class="sub-item">

불확실성의 두 줄("불확실성 추정이 좋다", "거부로 정확도를 올렸다")은 생략했습니다. 전체 표는 교재의 8부 마무리에 있습니다.

</div>

---
layout: prism
heading: "플레이그라운드: 주장에 빠진 것 찾기"
---

<ClaimCheckPlay />

---
layout: prism
heading: 오개념 사전 8선
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.82em;">

| # | 오해 | 어디를 보는가 |
|---|---|---|
| 1 | 귀속 지도가 예쁘면 설명이 정확한 것이다 | 46.5.7항, 46.8절 |
| 2 | 통합 기울기는 기준점과 무관한 객관적 귀속을 준다 | 46.3.7항 |
| 3 | 섀플리 값은 인과적 기여를 알려 준다 | 46.4.6항 |
| 4 | 적대적 강건성을 높이면 자연 강건성도 좋아진다 | 48.8.6항 |
| 5 | 적합성 예측은 개별 예측에 대한 보장을 준다 | 50.7.6항 |
| 6 | 세 공정성 지표를 모두 만족시키는 알고리즘을 만들면 된다 | 51.2.6항 |
| 7 | 멤버십 추론 정확도가 51%이면 안전하다 | 52.1.6항 |
| 8 | 합성 데이터를 쓰면 프라이버시가 보장된다 | 52.5.3항 |

</div>

- 1–3은 설명이 무엇을 뜻하는지에 대한 오해이고, 4–8은 보장이 무엇을 뜻하는지에 대한 오해입니다.

- 5와 7은 같은 구조입니다. 평균에 대한 진술을 개별에 대한 진술로 읽었습니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">보고 규약표와 오개념 사전</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">계산 다섯 개, 연결 지도, 미해결 목록</span></p>
</div>
</div>

---
layout: prism
heading: 이 부의 계산 다섯 개
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
</style>

- 통합 기울기의 완전성(46.2.1항): 경로 적분이 정확히 $f(x)-f(x')$로 합해지는 이유입니다.

- 무작위 평활의 인증 반경(48.5.2항): $R=\tfrac\sigma2\big(\Phi^{-1}(\underline{p_A})-\Phi^{-1}(\overline{p_B})\big)$, 표본 수가 만드는 상한 $R_{\max}\approx\sigma\sqrt{2\ln n}$입니다.

- 불확실성 분해(50.1.1항): 예측 엔트로피 = 우연적 + 인식적입니다.

- 적합성 예측의 유한표본 포괄(50.7.1항): 교환 가능성에서 $n+1$개 순위가 균등하고 $k/(n+1)$이 나옵니다.

- 공정성 상충 불가능성(51.2.1항): $\mathrm{FPR}=\tfrac{p}{1-p}\cdot\tfrac{1-\mathrm{PPV}}{\mathrm{PPV}}(1-\mathrm{FNR})$에서 두 줄입니다. 3주차에 했습니다.

- 덧붙이는 둘: 온도 스케일링이 정확도를 바꾸지 않음(50.6.2항), DP 잡음의 민감도 유도(52.4.4항)입니다. 뒤의 것을 지금 합니다.

---
layout: prism
heading: "유도: 절단과 민감도"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
</style>

- 표본별 기울기 $g_i$를 $\bar g_i=g_i\cdot\min(1,c/\|g_i\|)$로 자르면 $\|\bar g_i\|\leq c$입니다.

- 한 사람을 넣거나 뺀 두 배치의 합은 그 사람의 항만 다릅니다:

$$
\Big\|\sum_{i\in B}\bar g_i-\sum_{i\in B\setminus\{j\}}\bar g_i\Big\|=\|\bar g_j\|\leq c
$$

- $\ell_2$ 민감도가 $c$이므로 가우시안 기법은 합에 $\mathcal{N}(0,\nu^2c^2I)$를 더합니다. 배치 평균에 실리는 잡음의 표준편차는 $\nu c/B$입니다.

- 잡음과 민감도의 비는 $\nu c/c=\nu$입니다. $c$가 약분되므로 $\varepsilon$에는 $\nu$, $q$, $T$만 들어갑니다.

- 자르지 않으면 기울기 노름에 상한이 없어 민감도가 정해지지 않습니다.

- 성능에서는 $c$가 약분되지 않습니다. 작으면 신호가 잘리고, 크면 신호에 견준 잡음이 커집니다(표 52.16).

---
layout: prism
heading: "실험: 한 사람이 합을 얼마나 바꾸는가"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); B, d, c, nu = 64, 200, 1.0, 1.0
g = rng.normal(size=(B, d)) / np.sqrt(d)                           # 표본별 기울기 (노름이 1 근처)
g[0] *= 50                                                         # 한 사람의 기울기가 유난히 크다
def clip(g, c):
    return g * np.minimum(1, c / np.linalg.norm(g, axis=1, keepdims=True))
print("그 사람을 뺐을 때 합의 변화 (민감도)")
print(f"  자르지 않음: {np.linalg.norm(g.sum(0) - g[1:].sum(0)):7.2f}   (상한 없음)")
for cc in [0.1, 1.0, 10.0]:
    gc = clip(g, cc)
    print(f"  c = {cc:4.1f}:    {np.linalg.norm(gc.sum(0) - gc[1:].sum(0)):7.2f}   (상한 {cc})")
print("배치 평균의 신호 대 잡음 (nu = 1 고정, 잡음의 표준편차는 nu c / B)")
true = np.ones(d) / np.sqrt(d) * 0.3; g2 = true + rng.normal(size=(B, d)) / np.sqrt(d)
for cc in [0.1, 1.0, 10.0]:
    mean = clip(g2, cc).mean(0); noise = nu * cc / B * rng.normal(size=(2000, d))
    cos = ((mean + noise) @ true / np.linalg.norm(mean + noise, axis=1) / np.linalg.norm(true)).mean()
    kept = np.linalg.norm(mean) / np.linalg.norm(g2.mean(0))
    print(f"  c = {cc:4.1f}:  남은 신호의 크기 {kept:5.2f}배   잡음을 더한 뒤 참 방향과의 코사인 {cos:.3f}")
print("nu 가 같아 세 줄의 eps 는 같습니다. c 가 작으면 신호와 잡음이 함께 줄고, 크면 잡음만 커집니다.")
```

</PyRunner>

---
layout: prism
heading: 일곱 장의 연결 지도
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.22rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.8em;">

| 여기서 심은 것 | 저기서 갚는 곳 | 무엇이 드러나는가 |
|---|---|---|
| 46.8절 위생 검사 | 48.6.7항 적응적 공격 | 둘 다 대조군 없는 주장을 막는 장치 |
| 48.8.2항 질감–형태 단서 | 49.3.1항 지름길 | 같은 현상의 두 이름 |
| 49.3.5항 인위적 지름길 | 51.5.1항 그룹 DRO | 강건성 문제가 공정성 문제로 |
| 49.6.6항 보정의 순환 | 50.6.7항 분포 변화와 보정 | 감시와 불확실성이 서로를 가정 |
| 50.6.6항 부분군 보정 | 51.1.5항 세 계열 | 주변부 지표의 한계가 공정성에서 반복 |
| 51.3.7항 보호 속성 수집 | 52.5.6항 익명화 | 공정성과 프라이버시의 직접 충돌 |
| 51.6.2항 DP와 소수 집단 | 52.4.6항 롱테일 | 39.1.2항과 정면으로 부딪히는 자리 |

</div>

- 마지막 두 줄이 가장 단단한 매듭입니다. 공정성을 재려면 보호 속성을 모아야 하고, 프라이버시를 지키려면 드문 것을 지워야 하는데, 드문 것이 곧 소수 집단입니다.

---
layout: prism
heading: 미해결 목록
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 귀속 방법을 평가할 참 기준을 어떻게 정의할 것인가. 정답을 아는 장난감 과제의 우회는 실제 데이터로 옮겨지지 않습니다.

- 기계적 해석을 대규모 모델로 확장할 수 있는가. 47장의 장난감 계에서 성립한 절차가 규모에서도 성립한다는 근거가 아직 없습니다.

- 강건성–정확도 교환은 근본적인가, 데이터 부족의 문제인가.

- 분포 변화 아래에서 보정을 유지할 수 있는가. 보정을 확인하려면 레이블이 필요한데, 레이블이 없어서 보정을 가정했습니다.

- 세 공정성 지표 가운데 어느 것을 언제 써야 하는가. 기술이 답할 수 없는 질문이고, 그 사실 자체가 결론입니다.

- 프라이버시, 공정성, 효용을 동시에 개선할 수 있는가. 네 설정 가운데 어느 것도 세 축을 동시에 이기지 못했습니다.

---
layout: prism
heading: "연습: 8부 자기 점검에서"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) [유도] 표본별 기울기를 $c$로 자르면 $\ell_2$ 민감도가 $c$임을 보이고, $c$가 $\varepsilon$에 들어가지 않는 이유를 설명하세요.

- (b) [계산] $\mathrm{ESS}/n\approx e^{-\delta^2d}$에서 $d=10$, $\delta=0.5$이면 얼마입니까? 표본 1만 개는 몇 개의 값을 합니까? $e^{-2.5}\approx0.082$입니다.

- (c&#41; [진단] 분포 변화의 세 유형 가운데 레이블 없는 목표 데이터로는 확인할 수 없는 것은 무엇이고, 왜입니까?

- (d) [설계] "이 회로가 모듈러 덧셈을 계산한다"는 주장을 실패할 수 있게 만드는 절차를 적어 보세요.

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 8부 자기 점검에서"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 앞의 유도 그대로입니다. 두 합은 한 항만 다르고 그 항의 노름이 $c$ 이하입니다. 잡음이 $\nu c$로 민감도에 비례하므로 비율 $\nu$만 남습니다.

- (b) 0.082이므로 약 820개입니다. 차원당 0.5의 평균 이동이 10차원에서 표본의 92%를 지웁니다(2주차).

- (c&#41; 개념 변화입니다. $p(y\mid x)$가 바뀌었는지는 $x$만 보아서는 알 수 없습니다. 공변량 변화와 레이블 변화의 가정도 같은 이유로 검증이 아니라 가정입니다(2주차).

- (d) 가설에서 예측을 먼저 뽑습니다. 예: 핵심 주파수 성분을 절제하면 정확도가 우연 수준으로 떨어지고, 같은 크기의 무작위 성분을 절제하면 떨어지지 않는다. 절제 세기를 훑고, 예측이 틀리면 가설을 버립니다(1주차).

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 8부를 한 문장으로 줄이면: 신뢰성은 단일 지표가 아니라 목표들의 집합이며, 그 사이의 교환을 명시하는 것이 최소 요건입니다.

- 산출물은 보고 규약표입니다. 주장마다 대조군, 명세, 개입 가운데 무엇이 함께 와야 하는지를 확인합니다.

- 교환을 명시하는 것은 시작이지 끝이 아닙니다. 어느 것을 포기할지는 기술이 정해 주지 않습니다.

- 모듈 F에서 다룬 것은 모두 작은 모델에서 정확히 잴 수 있는 자리를 골라 확인한 것이었습니다.

- 강의 뒤 읽기: 52.5절, 8부 마무리.

- 모듈 F는 여기까지입니다. 이어지는 선택 모듈은 G(규모, 시스템, 정렬: 53–57장과 9부 마무리)입니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
