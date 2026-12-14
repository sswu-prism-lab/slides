---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module G6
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 G · 6주차: 배포, 위험, 문서화 · 9부 마무리</p>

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
heading: "모듈 G 일정: 규모, 시스템, 정렬"
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 3rem; align-items: center;">
  <div>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G1</span> <span style="color:#9aa0a6;">대규모 학습의 공학</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G2</span> <span style="color:#9aa0a6;">효율</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G3</span> <span style="color:#9aa0a6;">적응과 정렬 (1): 선호 학습과 RLHF</span></p>
  </div>
  <div>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G4</span> <span style="color:#9aa0a6;">적응과 정렬 (2): 굿하트, DPO, 정렬세</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G5</span> <span style="color:#9aa0a6;">평가</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G6</span> <span class="text-gray-900 dark:text-gray-100">배포, 위험, 문서화 · 9부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">위험 평가와 레드팀 (57.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">문서화 (57.2절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">배포 후 감시 (57.3절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">대리 지표 지도와 오개념 사전</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">계산 다섯 개, 연결 지도, 미해결 목록</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 지난주(56.3절): 능력의 추정은 시도한 형식 집합에 대한 하한이었습니다. "한다"는 형식 하나로 증명되고 "못한다"는 증명되지 않았습니다.

- 지난주(56.7절): 체크리스트의 여덟 열쇠는 실행 기록의 형식을 정했습니다.

- 모듈 F(49.6절): 레이블 없이 성능을 추정하는 방법은 가정 위에 서 있었습니다. 48.3절: 방어는 위협 모델에 대해서만 뜻을 가졌습니다.

- 3주차(55.2.7항): 자기가 만든 데이터로 다시 학습하면 안에서 보는 지표는 좋아 보였습니다.

<div class="sub-item">

오늘 A회차는 배포 전의 평가, 문서, 배포 뒤의 감시입니다. B회차는 9부 다섯 장을 대리 지표의 지도 하나로 접습니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 레드팀에서 문제를 찾지 못했으면 안전한 것입니까?

- 못 찾은 실패 유형이 얼마나 남았는지를 기록만으로 말할 수 있습니까?

- 모델 카드가 붙어 있으면 검증된 것입니까?

- 레이블이 오지 않는 배포 환경에서 어떤 고장이 대시보드에 보이지 않습니까?

- 9부의 다섯 장이 공통으로 남긴 것은 무엇입니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">위험 평가와 레드팀</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문서화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배포 후 감시</span></p>
</div>
</div>

---
layout: prism
heading: 위험 평가와 레드팀 (1/3)
---

<style>
.slidev-layout ul > li { margin-top: 0.7em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch57-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 30rem;" />

- "이 모델은 안전한가"는 잘못 세운 질문입니다. 누가 무엇을 하려 할 때 무엇이 얼마나 쉬워지는가로 바꿉니다.

- (정의 57.1.1) 위협 모델은 넷의 명시입니다: 보호하려는 자산, 상대의 목표, 상대가 가진 접근과 자원, 성공의 판정 기준. 잔여 위험은 완화를 적용한 뒤에도 남는 위험입니다.

- 판정 기준이 가장 자주 빠집니다. 없으면 두 팀의 결과도, 같은 팀의 두 시점도 견줄 수 없습니다.

- 잔여 위험을 받아들일 수 없으면 완화를 더하는 것이 아니라 위협 모델로 돌아갑니다. 자산에서 시작해야 대화창을 쓰지 않는 상대(읽는 문서에 지시를 심는 간접 주입)가 보입니다.

---
layout: prism
heading: "위험 평가와 레드팀 (2/3): 못 본 것의 추정"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.7rem; }
</style>

- (정리 57.1.1, 굿–튜링) 레드팀 $M$번에서 정확히 한 번만 나온 실패 유형의 수가 $f_1$이면, 아직 보지 못한 유형이 차지하는 확률 질량의 추정량은 식 (57.1)이고 편향은 $O(1/M)$입니다. 두 번 나온 유형의 수 $f_2$를 쓰면 유형 총수의 하한 추정량 식 (57.2):

$$
\hat U=\frac{f_1}{M},\qquad \hat S_\mathrm{Chao1}=S_\mathrm{obs}+\frac{f_1^2}{2f_2}
$$

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.83em;">

| 시도 $M$ | 본 유형 | $f_1$ | $\hat U$ | 참 $U$ | $\hat S_\mathrm{Chao1}$ |
|---|---|---|---|---|---|
| 50 | 17.9 | 9.0 | 0.181 | 0.188 | 33.5 |
| 100 | 24.7 | 10.1 | 0.101 | 0.108 | 36.8 |
| 200 | 31.2 | 8.2 | 0.041 | 0.053 | 37.6 |

</div>

- (표 57.2, 유형 40개) 레드팀 기록 자체에서 못 본 것의 질량을 뽑을 수 있습니다. 다만 우리가 쓴 시도의 분포 안에서만입니다.

---
layout: prism
heading: "위험 평가와 레드팀 (3/3): 비대칭"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.18rem 0.7rem; }
</style>

- (정리 57.1.2) 어떤 유한한 평가에서 얻은 능력도 참 능력의 하한입니다. "할 수 있다"는 성공한 이끌어내기 하나로 증명되고, "할 수 없다"는 유한한 평가로 증명되지 않습니다. 정리 56.3.1을 안전 주장의 언어로 다시 적은 것입니다.

- 방향이 하필 위험한 쪽입니다. 성능 비교에서는 겸손을 요구하던 정리가 안전 평가에서는 경보가 됩니다. 안전 평가에서는 이끌어내기 집합을 최대로 키웁니다.

- 발생 확률 $\lambda$인 실패를 $M$번의 시도에서 한 번도 못 볼 확률은 $(1-\lambda)^M$입니다(표 57.5).

<div style="margin: 0.3rem auto 0 auto; width: 76%; font-size: 0.83em;">

| $\lambda$ | $M=100$ | $M=500$ | $M=1000$ | 95% 확신에 필요한 시도 |
|---|---|---|---|---|
| 0.030 | 0.048 | 0.000 | 0.000 | 99 |
| 0.010 | 0.366 | 0.007 | 0.000 | 299 |
| 0.001 | 0.905 | 0.606 | 0.368 | 2,995 |

</div>

- 하루 십만 건을 처리하는 서비스에서 $\lambda=0.001$은 하루 백 건입니다. 안전 주장에는 시도 수, 이끌어내기 분포, 배제한 발생률을 함께 적습니다.

---
layout: prism
heading: "플레이그라운드: 못 볼 확률"
---

<MissProbPlay />

---
layout: prism
heading: "실험: 레드팀 기록에서 못 본 것 추정하기"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); S = 40
p = 1 / np.arange(1, S + 1) ** 1.2; p /= p.sum()                  # 실패 유형 40개, 지프 분포 (지수 1.2)
print("시도 M   본 유형    f1     f2    못 본 질량 f1/M   참값     Chao1 (하한)")
for M in [50, 100, 200, 500, 2000]:
    rows = []
    for _ in range(300):
        counts = np.bincount(rng.choice(S, size=M, p=p), minlength=S)
        f1, f2 = (counts == 1).sum(), (counts == 2).sum()
        seen = (counts > 0).sum(); unseen_mass = p[counts == 0].sum()
        chao = seen + f1 ** 2 / (2 * f2) if f2 > 0 else seen + f1 * (f1 - 1) / 2
        rows.append([seen, f1, f2, f1 / M, unseen_mass, chao])
    m = np.mean(rows, axis=0)
    print(f"{M:6d}   {m[0]:6.1f}  {m[1]:5.1f}  {m[2]:5.1f}   {m[3]:12.3f}   {m[4]:7.3f}   {m[5]:10.1f}")
print("한 번만 나온 유형의 비율이 아직 못 본 유형의 질량을 알려 줍니다.")
print("이 추정은 시도를 뽑은 분포 안에서만 성립합니다. 분포 밖의 실패는 이 기록에 흔적이 없습니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위험 평가와 레드팀</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">문서화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">배포 후 감시</span></p>
</div>
</div>

---
layout: prism
heading: 문서화 (1/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 모델 카드는 모델 하나의 사양서, 데이터 시트는 데이터 하나의 이력서, 시스템 카드는 모델이 놓인 제품 전체의 설명서입니다.

- 최소 항목의 기준은 하나입니다. 나중에 감사할 수 있는가. 각 항목은 검증 절차와 짝을 이룹니다(표 57.7). 의도된 용도에는 금지 용도에서의 성능, 성능에는 부분군별 표와 신뢰구간, 실패 양식에는 레드팀 유형 목록과 커버리지가 대응합니다.

- 롤백 절차를 적어 두는 것과 실제로 돌려 본 것은 다릅니다.

- 데이터의 출처, 라이선스, 동의는 따로 적습니다. 출처는 나중에 복원되지 않습니다. 말뭉치를 합치고 거른 뒤에는 어느 문서가 어디서 왔는지 사라집니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch57-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 문서화 (2/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 8부의 보고 규약표와 지난주의 여덟 열쇠를 문서의 칸으로 옮깁니다(표 57.8). 데이터의 족보는 데이터 시트의 수집 경위와 누출 검사로, 환경과 시드는 모델 카드의 재현 정보와 정상 범위로 갑니다. 실험 중에 채워 두면 문서 작성은 복사 작업입니다.

- 모델 카드를 실제로 채워 보면(표 57.9) 배울 것은 채운 칸이 아니라 비운 칸입니다. "미기재"가 세 칸이고, 그 수가 문서의 정보입니다. 정상 범위와 분산 보고가 비어 있으면 정확도 0.7613이 시드에 얼마나 흔들리는지 알 수 없습니다.

- 문서는 존재 자체가 보증으로 읽힙니다. "레드팀을 수행했으며 심각한 문제를 발견하지 못했습니다"는 칸을 채우지만 시도 수도, 이끌어내기 분포도, 배제한 발생률도 없습니다.

- 문서가 보장하는 것은 검증에 필요한 정보가 있다는 것까지입니다. 빠뜨린 것을 드러내고, 추적할 수 있게 하고, 성립 범위를 스스로 묻게 만듭니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">위험 평가와 레드팀</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">문서화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">배포 후 감시</span></p>
</div>
</div>

---
layout: prism
heading: "배포 후 감시 (1/3): 네 신호"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

- 배포 뒤에는 레이블이 오지 않습니다. 대시보드에 올릴 수 있는 신호는 넷입니다(표 57.10).

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.85em;">

| 신호 | 공변량 변화 | 개념 변화 | 값 |
|---|---|---|---|
| 평균 신뢰도 | 약함 | 없음 | 무료 |
| 입력 분포 거리 | 강함 | 없음 | 무료 |
| 중요도 가중 | 방향만 | 없음 | 검증 레이블 |
| 표본 감사 | 반응 | 반응 | 배포의 레이블 |

</div>

- (명제 57.3.1) 입력 분포 $Q(x)$가 그대로이고 $Q(y\mid x)$만 변하는 개념 변화에서는 입력과 고정된 모델만의 함수인 어떤 통계량도 분포가 변하지 않습니다. 증명은 한 줄입니다. $y$에 의존하지 않기 때문입니다.

- (명제 57.3.2) 중요도 가중은 공변량 변화와 지지집합 포함이 성립할 때만 맞습니다. 옛 개념의 레이블을 쓰므로 개념 변화에서는 깨집니다.

- 레이블을 쓰는 지표가 하나도 없는 대시보드는 가장 위험한 종류의 고장에 구조적으로 침묵합니다.

---
layout: prism
heading: "배포 후 감시 (2/3): 실측"
---

<div style="display:grid; grid-template-columns: 0.95fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch57-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 배포된 분류기를 180일 감시합니다. 개념 변화에서 정확도가 0.7550에서 0.6360으로 무너지는 동안 신뢰도, 분포 거리 등 여섯 신호가 소수점 넷째 자리까지 같습니다.

- 공변량 변화에서는 정확도가 0.4950으로 무너지는데 신뢰도는 0.7639에서 0.7884로 오릅니다. 틀리면서 더 확신합니다.

- 모델이 잘 맞는 세계에서는 같은 공변량 변화에 정확도가 오르는데 분포 거리(AUC 0.940)는 똑같이 치솟습니다. 입력이 변했다는 것과 성능이 변했다는 것은 다릅니다.

- 문턱 규칙은 크고 갑작스러운 이동에, 누적합 규칙은 작고 지속적인 이동에 강합니다.

</div>
</div>

---
layout: prism
heading: "배포 후 감시 (3/3): 되먹임과 대시보드"
---

<style>
.slidev-layout ul > li { margin-top: 0.6em; }
</style>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch57-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 27rem;" />

- 모델의 출력이 다음 학습 데이터가 됩니다. 레이블 되먹임은 예측이 정답으로 쓰이는 것이고, 선택 되먹임은 모델이 통과시킨 것만 다음 데이터가 되는 것입니다.

- 실습: 자기 레이블로 열 회차를 돌면 정확도는 0.7733에서 0.7580으로 거의 그대로인데 신뢰도가 0.7587에서 0.9130으로 부풉니다. 안에서 보는 지표는 좋아 보입니다.

- 대시보드는 여섯 칸 이하로, 칸마다 어떤 고장을 잡는지와 임곗값의 근거를 적습니다(표 57.11). 경보의 첫 조치는 감사 표본을 늘려 더 재는 것입니다. 부분군 10개를 180일 보면 검정이 1800번입니다.

---
layout: prism
heading: "실험: 입력만 보는 신호와 개념 변화"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d = 8
sig = lambda z: 1 / (1 + np.exp(-z)); w_true = rng.normal(size=d)
def world(n, shift=0.0, concept=0.0):
    X = rng.normal(size=(n, d)); X[:, 0] += shift                 # 공변량 변화: 입력의 평균이 옮겨 간다
    w = w_true * (1 - concept)                                    # 개념 변화: 입력과 레이블의 관계가 약해진다
    y = rng.random(n) < sig(1.5 * (X @ w) + 0.9 * (X[:, 0] ** 2 - 1))
    return X, y
Xtr, ytr = world(6000); w = np.zeros(d)
for _ in range(400): w -= 0.5 * Xtr.T @ (sig(Xtr @ w) - ytr) / len(ytr)   # 선형 모델 (참 함수에는 이차 항이 있다)
Xref = world(3000)[0]
print("조건                실제 정확도   평균 신뢰도   입력 평균의 이동   감사 30건의 정확도")
cases = [("정상", {}), ("공변량 변화 1.0", {"shift": 1.0}), ("공변량 변화 2.0", {"shift": 2.0}),
         ("개념 변화 0.5", {"concept": 0.5}), ("개념 변화 1.0", {"concept": 1.0})]
for name, kw in cases:
    X, y = world(20000, **kw); prob = sig(X @ w); pred = prob > 0.5
    conf = np.maximum(prob, 1 - prob).mean(); move = np.linalg.norm(X.mean(0) - Xref.mean(0))
    idx = rng.choice(len(y), 30, replace=False); acc, audit = np.mean(pred == y), np.mean(pred[idx] == y[idx])
    print(f"{name:<14s}   {acc:10.4f}   {conf:10.4f}   {move:12.4f}   {audit:12.3f}")
print("개념 변화에서 입력만 보는 두 신호는 정상과 같습니다. 반응하는 것은 레이블을 받은 감사뿐입니다.")
print("하루 30건의 감사는 잡음이 큽니다. 그래서 하루 값이 아니라 누적합으로 경보를 겁니다.")
```

</PyRunner>

---
layout: prism
heading: "연습: 안전 주장의 형태"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 레드팀 시도 300회에서 서로 다른 실패 유형이 24개, 한 번만 나온 것이 9개, 두 번 나온 것이 6개입니다. 못 본 유형의 질량과 유형 총수의 하한 추정은 얼마입니까?

- (b) 발생률 0.001인 실패를 300회 시도에서 한 번도 못 볼 확률은 얼마입니까? 하루 4만 건을 처리하면 이 실패는 하루 몇 건입니까? $e^{-0.3}\approx0.74$입니다.

- (c&#41; 대시보드에 평균 신뢰도와 입력 분포 거리만 있습니다. 어떤 고장이 보이지 않습니까? 무엇을 더해야 합니까?

- (d) 부분군 10개를 180일 동안 매일 $\alpha=0.05$로 검정합니다. 아무 일이 없어도 경보는 몇 번쯤 울립니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 안전 주장의 형태"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) $\hat U=9/300=0.03$, $\hat S_\mathrm{Chao1}=24+81/12=30.75$입니다. 다음 시도의 3%쯤은 새 유형이고, 유형은 적어도 31개쯤입니다(연습 57.1.1).

- (b) $0.999^{300}\approx0.74$입니다. 넷에 셋은 못 봅니다. 배포하면 하루 40건입니다. "300회에서 못 찾았다"가 배제하는 것은 발생률 1% 이상의 실패입니다($0.99^{300}\approx0.05$).

- (c&#41; 개념 변화입니다. 입력 분포가 그대로이면 두 신호는 값이 변하지 않습니다(명제 57.3.1). 무작위로 뽑아 레이블을 받는 표본 감사를 더합니다. 되먹임으로 신뢰도가 부푸는 것도 감사 정확도와의 차로만 보입니다.

- (d) $10\times180\times0.05=90$번입니다. 임곗값의 근거를 대조 구간이나 시뮬레이션으로 정하고 다중성을 보정해야 합니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 위험 평가는 위협 모델의 네 칸에서 시작합니다. 레드팀 기록에서 못 본 것의 질량을 추정할 수 있지만, 쓴 분포 안에서만입니다.

- 능력의 부재는 증명되지 않습니다. 안전 주장에는 시도 수, 이끌어내기 분포, 배제한 발생률이 붙습니다.

- 문서는 검증의 조건이지 검증이 아닙니다. 비운 칸의 수가 정보입니다.

- 입력만 보는 감시는 개념 변화에 눈이 멉니다. 레이블을 쓰는 지표가 하나는 있어야 합니다.

<div class="sub-item">

원하는 것: 안전 / 대리 지표: 레드팀 미발견 / 잰 격차: $\lambda=0.001$인 실패는 1000회 시도에도 37% 확률로 안 나옴(57.1.5항)

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 G · 6주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">9부 마무리: 대리 지표 지도, 오개념 사전, 계산 다섯 개, 미해결 목록</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">대리 지표 지도와 오개념 사전</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">계산 다섯 개, 연결 지도, 미해결 목록</span></p>
</div>
</div>

---
layout: prism
heading: 9부의 규율
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 9부는 다섯 장에 걸쳐 하나의 규율을 세웠습니다. 내가 최적화하고 있는 것과 내가 원하는 것이 다르다는 사실을 잊지 않습니다.

- 다섯 장에서 같은 꼴의 실패를 다섯 번 만났습니다. FLOPs가 시간을 대신했고(53.3.6항), 퍼플렉시티가 능력을(54.1.7항), 대리 보상이 참 보상을(55.8.5항), 벤치마크 점수가 능력을(56.3.3항), 신뢰도가 정확도를(57.3.3항) 대신했습니다.

- 그 가운데 셋(퍼플렉시티, 대리 보상, 신뢰도)에서는 대리 지표가 좋아 보이는 동안 참값이 나빠졌습니다. 나머지 둘은 줄여도 빨라지지 않은 경우와 하한일 뿐인 경우입니다.

- 목표를 손실 함수로 적을 수 없거나(55장), 적을 수 있어도 잴 수 없거나(56장), 잴 수 있어도 배포 뒤에는 못 봅니다(57장).

- 그래서 9부가 남기는 것은 방법의 목록이 아니라 대리 지표의 지도입니다. 새 지표를 볼 때마다 "이것은 무엇의 대리인가"를 묻습니다.

---
layout: prism
heading: "대리 지표 지도 (1/2): 자원과 정렬"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.6rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 원하는 것 | 대리 지표 | 잰 격차 | 근거 |
|---|---|---|---|
| 실행 시간 | FLOPs | 희소도 90%에서 이상 10배 대 실측 1.84배 | 54.3.5항 |
| 능력 | 퍼플렉시티 | 퍼플렉시티 +11%인데 답 정확도 1.000 → 0.883 | 54.1.6항 |
| 교사의 지식 | 증류 이득 | 이득의 37%가 레이블 평활만으로 재현 | 54.4.6항 |
| 재현 | 시드 고정 | 축약 순서만으로 파라미터가 갈림 | 53.8.6항 |
| 참 보상 | 학습된 보상 모델 | 대리 0.193 → 1.610, 참은 정점 +0.359를 지나 +0.240 | 55.8.5항 |
| 참 보상 | 사람 주석 | 잡음이 크면 최종 참 보상 +0.033 (작으면 +0.693) | 55.3.5항 |
| 능력 | 선호 정확도 | 5걸음에 1.0000인데 160걸음에 능력 0.2467 | 55.11.5항 |
| 정렬 | KL 제약 | 예산을 늘리면 정점을 지남. 제약은 위치를 모름 | 55.6.6항 |

</div>

<div class="sub-item">

격차가 있다는 말은 누구나 합니다. 셋째 열의 수를 적는 것이 9부가 한 일입니다.

</div>

---
layout: prism
heading: "대리 지표 지도 (2/2): 평가와 배포"
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.6rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 원하는 것 | 대리 지표 | 잰 격차 | 근거 |
|---|---|---|---|
| 깨끗한 평가 | $n$-그램 중복 탐지 | 탐지율 0.000인데 성능 이득의 절반이 남음 | 56.1.5항 |
| 실력 | 리더보드 순위 | 같은 실력 100개에서 1위가 +0.0254 | 56.5.6항 |
| 능력 | 표준 형식 정확도 | 형식 하나 0.607, 여섯을 시도하면 0.917 | 56.3.5항 |
| 능력 | 정답률 평균 | 죽은 문항 100개에 순위상관 0.959 → 0.851 | 56.6.6항 |
| 사람의 선호 | 심판 모델 승률 | 통제 전 0.808, 통제 후 0.392, 참값 0.268 | 56.4.5항 |
| 안전 | 레드팀 미발견 | $\lambda=0.001$은 1000회에도 37% 확률로 안 나옴 | 57.1.5항 |
| 성능 | 평균 신뢰도 | 신뢰도 0.759 → 0.913, 정확도 0.773 → 0.758 | 57.3.3항 |
| 성능 | 입력 분포 거리 | 개념 변화에서 불변, 정확도는 −0.119 | 57.3.5항 |

</div>

- 대리 지표는 대개 값이 쌉니다. 널리 쓰이는 이유는 좋아서가 아니라 싸기 때문입니다.

- 격차는 세게 최적화할 때만 벌어집니다. 대리 지표의 실패는 늦게, 가장 좋은 성적을 낸 자리에서 나타납니다.

---
layout: prism
heading: "플레이그라운드: 이것은 무엇의 대리인가"
---

<ProxyMapPlay />

---
layout: prism
heading: 오개념 사전 7선
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.7rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.83em;">

| # | 오해 | 어디를 보는가 |
|---|---|---|
| 1 | FLOPs를 줄이면 빨라진다 | 53.3.6항, 54.3.5항 |
| 2 | 시드를 고정하면 재현된다 | 53.8.6항 |
| 3 | 퍼플렉시티가 유지되면 양자화 손상이 없다 | 54.1.7항 |
| 4 | 증류는 교사의 "지식"을 전달한다 | 54.4.6항 |
| 5 | KL 제약이 보상 해킹을 막는다 | 55.6.6항 |
| 6 | 벤치마크 점수가 높으면 능력이 높다 | 56.3.3항, 56.6.2항 |
| 7 | 레드팀에서 못 찾았으면 안전하다 | 57.1.5항 |

</div>

- 1–4는 자원과 성능을 잇는 고리에 대한 오해이고, 5–7은 보장이 무엇을 뜻하는지에 대한 오해입니다.

- 뒤의 셋은 논리적 형태가 같습니다. 전칭 명제를 유한한 관찰로 확정했다고 믿습니다: 모든 최적화 경로에서 막는다, 모든 이끌어내기에서 능력이 그만큼이다, 모든 공격에서 안전하다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대리 지표 지도와 오개념 사전</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">계산 다섯 개, 연결 지도, 미해결 목록</span></p>
</div>
</div>

---
layout: prism
heading: 이 부의 계산 다섯 개
---

<style>
.slidev-layout ul > li { margin-top: 1.1em; }
</style>

- 연산 강도와 루프라인 판정(53.3.4항): $T=\max(\text{FLOPs}/\pi,\ \text{바이트}/\beta)$에서 $I^*=\pi/\beta$.

- 최적 체크포인트 주기(53.9.4항): $T^*=\sqrt{2C/\lambda}$.

- PPO 클리핑 목적함수(55.5.2항): $\min(wA,\ \mathrm{clip}(w,1-\epsilon,1+\epsilon)A)$. 에폭이 1이면 $w\equiv1$이라 클리핑이 발동할 수 없다는 것까지 확인합니다.

- KL 제약 최적 정책에서 DPO 손실로(55.6.1항 → 55.9.1항): $\mathcal{F}(\pi)=\mathrm{KL}(\pi\|\pi^\star)-\log Z_\beta$ 한 줄, 그리고 $\log Z_\beta(x)$가 쌍의 차에서 소거됩니다.

- best-of-$n$의 KL(55.10.2항): $\log n-(n-1)/n$. 학습과 추론 시간 정렬을 같은 축 위에 놓습니다.

- 덧붙이는 하나: 문항 정보 함수 $I(\theta)=a^2P(1-P)$(56.6.2항). 지표가 무엇을 재는가를 가장 정확하게 말하는 세 줄입니다.

---
layout: prism
heading: "실험: 다섯 계산의 검산"
---

<PyRunner>

```python
import numpy as np
print("1) 루프라인: pi = 300 TFLOP/s, beta = 2 TB/s")
for name, I in [("층 정규화", 1.0), ("행렬곱 n=4096", 4096 / 6)]:
    P = min(300, 2 * I); kind = "대역폭" if I < 150 else "계산"
    print(f"   {name:<12s} I = {I:7.1f}   {P:6.1f} TFLOP/s ({100 * P / 300:5.2f}%)   {kind} 병목")
C, mtbf = 30, 3600; T = np.sqrt(2 * C * mtbf)
print(f"2) 체크포인트: C = 30 s, 장애 간격 3600 s  ->  T* = {T:.0f} s, 낭비 {100 * (C / T + T / (2 * mtbf)):.1f}%")
rng = np.random.default_rng(0); A = rng.normal(size=1000)
for w, tag in [(np.ones(1000), "에폭 1 (w = 1)"), (np.exp(rng.normal(size=1000) * 0.3), "에폭 여럿")]:
    clipped = np.minimum(w * A, np.clip(w, 0.8, 1.2) * A)
    print(f"3) PPO {tag:<14s} 클리핑이 값을 바꾼 표본의 비율: {np.mean(clipped != w * A):.3f}")
ref, r, beta = np.array([0.4, 0.3, 0.2, 0.1]), np.array([0.0, 1.0, 2.0, 3.0]), 1.0
pi = ref * np.exp(r / beta); Z = pi.sum(); pi /= Z
implicit = beta * np.log(pi / ref)
print(f"4) 암묵 보상의 차 {implicit[3] - implicit[1]:.4f} = 보상의 차 {r[3] - r[1]:.4f}   (log Z = {np.log(Z):.4f} 는 소거)")
for n in [4, 64]: print(f"5) best-of-{n}: KL = {np.log(n) - (n - 1) / n:.4f}")
a, b = 1.8, 0.0; P = lambda t: 1 / (1 + np.exp(-a * (t - b)))
info = lambda t: a * a * P(t) * (1 - P(t))
print(f"+) 문항 정보 (a = 1.8, b = 0): theta = 0 에서 {info(0):.3f}, theta = 2 에서 {info(2):.3f}")
```

</PyRunner>

---
layout: prism
heading: 다섯 장의 연결 지도
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout td, .slidev-layout th { padding: 0.2rem 0.6rem; }
</style>

<div style="margin: 0.3rem auto 0 auto; width: 98%; font-size: 0.78em;">

| 여기서 심은 것 | 저기서 갚는 곳 | 무엇이 드러나는가 |
|---|---|---|
| 53.3.6항 FLOPs와 시간 | 54.3.5항 희소성의 달성률 | 3부에서 미룬 빚이 수로 닫힙니다 |
| 53.8.5항 축약 순서 | 56.7.2항 정상 범위 | 비결정성이 재현성 보고의 첫 줄 |
| 54.1.7항 퍼플렉시티의 희석 | 56.3.7항 집계가 감추는 것 | 같은 병이 압축과 평가에서 두 번 |
| 55.7.6항 AI 판정자 | 56.4.7항 심판의 자기 계열 | 정렬의 도구가 평가의 도구로, 편향도 함께 |
| 55.8.5항 굿하트 | 56.1.3항 커뮤니티 과적합 | 개인의 최적화가 분야의 최적화로 |
| 56.3.3항 능력의 하한 | 57.1.3항 안전 주장 | 같은 정리가 방향만 뒤집혀 결정적 |
| 56.7.1항 여덟 열쇠 | 57.2.2항 문서의 칸 | 체크리스트가 문서 형식으로 번역 |
| 55.2.7항 합성 데이터 회차 | 57.3.3항 되먹임 루프 | 같은 구조가 학습과 배포에서 두 번 |

</div>

- 여섯째 줄이 가장 단단한 매듭입니다. 성능 비교에서는 "내 모델이 못한다고 결론짓지 말라"이고, 안전 평가에서는 "위험한 능력이 없다고 결론지을 수 없다"입니다.

---
layout: prism
heading: 미해결 목록
---

<style>
.slidev-layout ul > li { margin-top: 1.4em; }
</style>

- 손실 급등의 원인을 사전에 예측할 수 있는가. 53.9절은 사후 진단과 복구만 다뤘습니다.

- 정렬세를 없애면서 정렬할 수 있는가. 원인이 선호의 내용이 아니라 손실의 형태로 좁혀졌습니다. 그 형태를 바꾸면서 정렬이 되는지는 열려 있습니다.

- 참 목표를 측정할 수 없을 때 보상 해킹을 탐지하는 방법. 앙상블 분산과 실제 오차의 상관이 +0.41에 그쳤습니다.

- 오염되지 않은 평가를 지속 가능하게 유지하는 방법. 어느 운영 방식도 오염 저항과 재현 가능성을 함께 주지 못했습니다.

- 능력의 상한을 측정하는 방법. 9부에서 가장 무거운 항목이고, 안전 주장 전체가 여기에 걸려 있습니다.

<div class="sub-item">

다섯 항목이 모두 "없다"를 보이는 문제입니다. 8부의 미해결 목록이 교환의 문제였다면 9부의 것은 부재의 문제입니다.

</div>

---
layout: prism
heading: "연습: 9부 자기 점검에서"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) [유도] 브래들리–테리 모델의 해가 프롬프트별 상수 이동에 불변임을 보이고, 그 불변성이 왜 정책에 영향을 주지 않는지 정리 55.6.1과 이어 설명하세요.

- (b) [계산] 리틀의 법칙 $L=\lambda W$: 동시 처리 중인 요청이 48개, 요청당 체류 시간이 2.4초입니다. 초당 몇 요청을 처리합니까? 배치를 키워 체류 시간이 3.0초, 동시 요청이 96개가 되면 어떻게 됩니까?

- (c&#41; [진단] 참 보상이 보이지 않는 상태에서 보상 해킹을 의심할 신호를 둘 적고, 각각이 언제 실패하는지 쓰세요.

- (d) [설계] 감시 대시보드를 여섯 칸 이하로 설계할 때, 반드시 확인할 한 가지 조건은 무엇입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 9부 자기 점검에서"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 우도에는 $r(x,y_a)-r(x,y_b)$만 들어가므로 $c(x)$가 상쇄됩니다. 최적 정책 $\pi^\star\propto\pi_\mathrm{ref}e^{r/\beta}$에서 $e^{c(x)/\beta}$는 분자와 $Z_\beta(x)$에 똑같이 곱해져 약분됩니다.

- (b) $\lambda=L/W=48/2.4=20$ req/s입니다. 바꾼 뒤에는 $96/3.0=32$ req/s입니다. 처리량은 1.6배, 요청 하나의 체류 시간은 1.25배입니다. 목표 지연이 정해져야 어느 쪽이 나은지 말할 수 있습니다. 수치는 이 문항을 위해 정한 값입니다.

- (c&#41; 예: 앙상블의 퍼짐이 커진다(구성원이 같은 방향으로 틀리면 실패). 대리 보상은 오르는데 정답이 있는 과제의 정확도가 내린다(그 과제가 해킹 방향과 무관하면 실패). 55.8.6항이 세운 질문이고 책도 답하지 못했습니다.

- (d) 레이블을 쓰는 지표가 하나 이상 있는가입니다. 없으면 개념 변화와 되먹임에 침묵합니다. 칸마다 잡는 고장과 임곗값의 근거를 함께 적습니다.

---
layout: prism
heading: B회차 요약과 맺음
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 9부를 한 문장으로 줄이면: 모든 지표는 무언가의 대리이며, 대리라는 사실을 적어 두는 것이 그 지표를 쓸 자격입니다.

- 지표를 버리라는 말이 아닙니다. 대리 없이는 아무것도 최적화할 수 없습니다. 무엇의 대리인지와 어디까지 대리인지를 함께 적습니다.

- 목표 쪽 줄을 잴 방법을 대리와 다른 경로로 하나 이상 확보합니다.

- 8부가 남긴 것은 보고의 형식(교환을 명시한다)이었고, 9부가 남긴 것은 대리 지표의 지도(대리임을 명시한다)입니다.

- 강의 뒤 읽기: 57장, 9부 마무리, 맺음말.

- 모듈 G는 여기까지입니다. 선택 모듈 A–G가 모두 끝났습니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
