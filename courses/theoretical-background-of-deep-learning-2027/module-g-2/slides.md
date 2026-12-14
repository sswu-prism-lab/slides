---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: TBDL - Module G2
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
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">모듈 G · 2주차: 효율</p>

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
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G2</span> <span class="text-gray-900 dark:text-gray-100">효율</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G3</span> <span style="color:#9aa0a6;">적응과 정렬 (1): 선호 학습과 RLHF</span></p>
  </div>
  <div>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G4</span> <span style="color:#9aa0a6;">적응과 정렬 (2): 굿하트, DPO, 정렬세</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G5</span> <span style="color:#9aa0a6;">평가</span></p>
    <p style="margin: 1.2rem 0; font-size: 1.2rem;"><span style="color:#4a6fa5; font-weight:bold;">G6</span> <span style="color:#9aa0a6;">배포, 위험, 문서화 · 9부 마무리</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">양자화 (54.1절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">가지치기와 구조적 희소성 (54.2–54.3절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">지식 증류 (54.4절)</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(75분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">저계수 적응 (54.5절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">KV 캐시 (54.6절)</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">추측 디코딩과 서빙 (54.7–54.8절)</p>
  </div>
</div>

---
layout: prism
heading: 복습
---

<style>
.slidev-layout ul > li { margin-top: 1.7em; }
</style>

- 지난주(53.3절): 연산이 낼 수 있는 성능은 $\min(\pi,\beta I)$였습니다. 강도가 낮으면 FLOPs를 줄여도 빨라지지 않았습니다.

- 지난주(53.5절): 파라미터당 16바이트 가운데 최적화기 관련이 4분의 3이었습니다.

- 5.5.7항: 직통 추정기는 기울기가 끊기는 연산을 항등으로 취급했습니다. 13.9.6항: 어텐션 싱크는 맨 앞 토큰에 주목이 몰리는 현상이었습니다.

- 32.5절(모듈 C): 추측 디코딩의 수용–거부 규칙은 원래 분포를 정확히 보존했습니다.

<div class="sub-item">

오늘은 모델을 작게, 싸게, 빠르게 만드는 방법입니다. 방법마다 "무엇으로 손상을 쟀는가"와 "어느 하드웨어 상태에서 쟀는가"를 묻습니다.

</div>

---
layout: prism
heading: 오늘의 질문
---

<style>
.slidev-layout ul > li { margin-top: 2.1em; }
</style>

- 양자화한 모델의 퍼플렉시티가 11%만 올랐다면 손상은 작은 것입니까?

- 가중치의 90%를 지우면 10배 작아지고 10배 빨라집니까?

- 증류는 교사의 지식을 전달합니까?

- 저계수 적응은 왜 다른 방법을 제치고 표준이 되었습니까?

- 추측 디코딩은 몇 배 빠릅니까?

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">양자화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가지치기와 구조적 희소성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지식 증류</span></p>
</div>
</div>

---
layout: prism
heading: 양자화 (1/3)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 대칭 정수 양자화는 스케일 하나로 정해집니다. 식 (54.1):

$$
s=\frac{\max|w|}{2^{b-1}-1},\quad \hat w=s\cdot\mathrm{clip}\big(\mathrm{round}(w/s)\big)
$$

- 설계 선택은 스케일의 단위입니다. 텐서별은 최댓값 하나가 전체 격자 간격을 정합니다. 채널별과 그룹별은 그 결합을 끊습니다.

- 이상치 채널을 다루는 세 방법: 분리(그 채널만 부동소수점), 스무딩(식 (54.2)의 항등식으로 활성의 범위를 가중치로 옮김), 회전(직교 행렬로 에너지를 퍼뜨림).

- (예제 54.1.1) 균등 양자화의 오차 분산은 $\Delta^2/12$, 신호 대 잡음 비는 $4^b$입니다. 비트 하나가 6 dB입니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-tikz-01.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 양자화 (2/3)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-1-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 키–값 회상 과제를 완벽히 푸는 작은 트랜스포머의 가중치를 양자화하고 전체 퍼플렉시티와 답 위치의 정확도를 함께 쟀습니다.

- 3비트 텐서별: 전체 퍼플렉시티는 4.61에서 5.12로 11% 오르는데 답 정확도는 1.000에서 0.883입니다. 채널별은 0.998입니다.

- 2비트 채널별: 전체 퍼플렉시티는 2.8배, 답 위치의 퍼플렉시티는 47배입니다.

- 양자화 인식 학습은 순전파에서 양자화하고 역전파에서 항등으로 취급합니다. 직통 추정기의 네 번째 등장입니다.

</div>
</div>

---
layout: prism
heading: "양자화 (3/3): 퍼플렉시티의 희석"
---

<style>
.slidev-layout ul > li { margin-top: 1.3em; }
</style>

- 퍼플렉시티는 시퀀스의 모든 위치를 평균합니다. 능력은 대개 몇 개의 위치에 달려 있습니다.

- 길이 $n_\mathrm{ctx}$의 시퀀스에서 $m$개 위치가 능력에 해당하고 그 자리의 손실이 $\delta$만큼 올랐다면 전체 손실의 증가는

$$
\Delta L=\frac{m\,\delta}{n_\mathrm{ctx}}
$$

- 규율(54.1.7항): 압축의 손상은 압축이 겨냥하지 않은 지표로 잽니다. 최소한 능력별 과제, 긴 문맥 과제, 분포 밖 입력을 함께 봅니다.

- 4비트로 양자화해도 계산이 네 배 빨라지지는 않습니다. 메모리 이득은 거의 언제나 실현되고, 계산 이득은 그 폭의 명령이 하드웨어에 있을 때만 실현됩니다. 비트 폭은 하드웨어가 고릅니다.

<div class="sub-item">

원하는 것: 능력 / 대리 지표: 퍼플렉시티 / 잰 격차: 3비트에서 퍼플렉시티 +11%인데 답 정확도 1.000 → 0.883(54.1.6항)

</div>

---
layout: prism
heading: "플레이그라운드: 평균에 희석되는 손상"
---

<DilutionPlay />

---
layout: prism
heading: "실험: 이상치 채널과 스케일의 단위"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)
W = rng.normal(size=(64, 256)); W[3] *= 10                       # 출력 채널 하나가 유난히 크다
def quant(w, bits, axis=None):                                   # 식 (54.1). axis=1 이면 채널별 스케일
    s = np.abs(w).max(axis=axis, keepdims=True) / (2 ** (bits - 1) - 1)
    return s * np.clip(np.round(w / s), -2 ** (bits - 1), 2 ** (bits - 1) - 1)
x = rng.normal(size=(256, 2000)); y = W @ x
print("비트   텐서별 상대오차   채널별 상대오차   이상치만 fp로 분리")
for bits in [8, 6, 4, 3]:
    errs = []
    for mode in ["tensor", "channel", "split"]:
        if mode == "split":
            Wq = W.copy(); rest = np.arange(64) != 3; Wq[rest] = quant(W[rest], bits)
        else:
            Wq = quant(W, bits, axis=1 if mode == "channel" else None)
        errs.append(np.linalg.norm((Wq - W)[np.arange(64) != 3] @ x) / np.linalg.norm(y[np.arange(64) != 3]))
    print(f"{bits:3d}  {errs[0]:14.4f}  {errs[1]:14.4f}  {errs[2]:16.4f}")
print("오차는 이상치가 아닌 63개 채널의 출력에서 쟀습니다. 텐서별은 최댓값 하나에 격자 전체가 끌려갑니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">양자화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">가지치기와 구조적 희소성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">지식 증류</span></p>
</div>
</div>

---
layout: prism
heading: 가지치기와 복권 가설
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-2-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 비구조적 가지치기는 개별 가중치를, 구조적 가지치기는 채널이나 헤드를 통째로 지웁니다.

- 복권 가설: 조밀 망 안에는 그 초깃값 그대로 따로 학습시켜도 원래 망에 필적하는 부분망이 있습니다. 대조군은 같은 마스크에 다른 초깃값을 넣은 판입니다.

- 실습: 희소도 80%까지는 초깃값 되감기와 무작위 재초기화가 겹칩니다. 차이는 90%를 넘어서 벌어집니다(0.975 대 0.950).

- 규모를 키우면 되감기 지점을 학습 몇백 걸음 뒤로 옮겨야 성립합니다. 틀린 것이 아니라 성립 범위가 좁았던 주장입니다.

</div>
</div>

---
layout: prism
heading: 구조적 희소성
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- (예제 54.2.1) CSR은 값마다 열 인덱스를 저장합니다. $256\times256$ 행렬은 희소도 50.2%를 넘어야 조밀 저장보다 작아지고, 90%에서 절감은 10배가 아니라 4.90배입니다.

- 2:4 희소성은 네 자리 가운데 둘만 0이 아니게 합니다. 인덱스가 작아 전용 회로가 압축을 풀지 않고 곱합니다.

- (예제 54.3.1) 2:4 제약 아래 $\|W-M\odot W\|_F^2$의 최소화는 묶음별로 분리되고, 절댓값 상위 둘을 남기는 탐욕 해가 최적입니다.

- 제약의 단위를 키울수록(개별 가중치, 2:4, 블록, 채널, 층) 활용은 쉽고 정확도는 어렵습니다. 채널을 지우면 그냥 작은 조밀 행렬이 됩니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-tikz-02.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: FLOPs 절감과 벽시계
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-3-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 마스크만 씌운 조밀 곱의 시간은 희소도와 무관합니다. 0을 곱하는 것도 곱하는 것입니다.

- CSR은 희소도 75%에서 조밀보다 느리고(0.80배), 90%에서 1.84배, 99%에서 11.9배입니다. 90%의 달성률은 18%입니다.

- 2:4는 전용 명령이 없는 이 CPU에서 0.84배입니다. 저장만 1.88배 줄었습니다.

- 블록 희소성의 달성률은 블록 크기 16에서 3%, 128에서 58%, 256에서 71%입니다. 구조가 하드웨어의 효율 구간과 맞아야 이득이 납니다.

</div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">양자화</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">가지치기와 구조적 희소성</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">지식 증류</span></p>
</div>
</div>

---
layout: prism
heading: 지식 증류 (1/2)
---

<div style="display:grid; grid-template-columns: 1.35fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 교사의 출력 분포를 학생의 목표로 씁니다. 식 (54.3):

$$
L=\alpha L_\mathrm{CE}(z_s,y)+(1-\alpha)T^2\,\mathrm{KL}\big(p_t^{(T)}\,\|\,p_s^{(T)}\big)
$$

- 원-핫 레이블은 "이것은 3이다"만 말합니다. 교사의 분포는 오답들 사이의 비를 표본마다 다르게 말합니다.

- (명제 54.4.1) 학생 로짓에 대한 기울기는 $\frac1T(p_{s,i}^{(T)}-p_{t,i}^{(T)})$이고 $T$가 크면 $O(1/T^2)$입니다. $T^2$을 곱해야 온도와 무관한 크기가 됩니다.

- $T^2$ 보정을 빠뜨리면 온도를 올릴 때 소프트 항이 조용히 사라집니다.

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-tikz-03.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 지식 증류 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-4-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습(세 시드 평균): 하드 타깃 0.9555, 증류 최고 0.9715($T=6$ 근처)입니다.

- 교사를 전혀 쓰지 않은 레이블 평활이 0.9614입니다. 증류 이득 +0.0160 가운데 +0.0059, 37%가 교사 없이 설명됩니다. 이 비율은 설정마다 다릅니다.

- 보고 규칙: "교사의 지식이 전달되었다"에는 하드 타깃, 같은 목표 엔트로피의 레이블 평활, 증류의 세 판이 필요합니다.

- 조교를 거치는 처방은 이 규모에서 듣지 않았습니다(직접 0.9446 대 조교 0.9370). 기법의 이득은 조건부입니다.

</div>
</div>

---
layout: prism
heading: "연습: 압축의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) 8비트에서 4비트로 내리면 균등 양자화의 오차 분산은 몇 배가 됩니까? 신호 대 잡음 비는 몇 dB 줄어듭니까?

- (b) $256\times256$ fp32 행렬을 희소도 90%로 가지치기해 CSR로 저장합니다. 값과 열 인덱스가 각각 4바이트, 행 포인터가 257개입니다. 조밀 저장의 몇 분의 1입니까?

- (c&#41; 네 자리 묶음 $(0.9,\,-0.1,\,0.4,\,-0.5)$에 2:4 마스크를 씌웁니다. 무엇을 남기고, 제곱 오차는 얼마입니까?

- (d) 하드 타깃 0.9555, 레이블 평활 0.9614, 증류 0.9715입니다. 증류 이득 가운데 교사가 실제로 전달한 몫은 몇 %입니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 압축의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 분산은 $4^{-b}$에 비례하므로 $4^4=256$배입니다. $6.02\times4\approx24$ dB 줄어듭니다.

- (b) 0이 아닌 값이 6554개이므로 $6554\times8+257\times4\approx53{,}460$바이트, 52.2 KiB입니다. 조밀은 256 KiB이므로 4.90분의 1입니다. 10분의 1이 아닙니다.

- (c&#41; 절댓값 상위 둘인 0.9와 −0.5를 남깁니다. 버린 것의 제곱합은 $0.01+0.16=0.17$입니다. 다른 어떤 선택도 이보다 큽니다.

- (d) 전체 이득 0.0160, 평활만으로 0.0059이므로 남은 0.0101, 63%입니다. 교사 없는 대조군이 없으면 이 분해를 할 수 없습니다.

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- 양자화의 손상은 몇 개의 위치에 몰리고 평균 지표에 희석됩니다. 압축이 겨냥하지 않은 지표로 잽니다.

- 희소도와 저장, 희소도와 속도 사이에는 다리가 없습니다. 인덱스가 값만큼 비싸고, 불규칙한 0은 하드웨어가 쓰지 못합니다.

- 복권 가설의 대조군은 무작위 재초기화이고, 증류의 대조군은 레이블 평활입니다.

<div class="sub-item">

원하는 것: 실행 시간 / 대리 지표: FLOPs / 잰 격차: 희소도 90%에서 이상 10배 대 실측 1.84배(54.3.5항)

</div>

<div class="sub-item">

원하는 것: 교사의 지식 / 대리 지표: 증류 이득 / 잰 격차: 이득의 37%가 레이블 평활만으로 재현(54.4.6항)

</div>

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">모듈 G · 2주차 · 둘째 회차 (75분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">저계수 적응, KV 캐시, 추측 디코딩과 서빙</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">저계수 적응</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KV 캐시</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추측 디코딩과 서빙</span></p>
</div>
</div>

---
layout: prism
heading: 저계수 적응 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 사전학습 가중치를 얼리고 갱신만 저계수로 제한합니다. 식 (54.4):

$$
W'=W_0+s_r\,BA,\qquad B\in\mathbb{R}^{d_\mathrm{out}\times r},\ A\in\mathbb{R}^{r\times d_\mathrm{in}}
$$

- 학습 파라미터가 $d_\mathrm{out}d_\mathrm{in}$에서 $r(d_\mathrm{out}+d_\mathrm{in})$으로 줄어듭니다. (예제 54.5.1) $d=4096$, 24층의 질의·값 사영에 $r=8$이면 $3.1\times10^6$개, 전체의 0.065%입니다.

- 초기화: $A$는 작은 무작위, $B$는 0입니다. $\Delta W=0$이므로 시작 시점의 함수가 사전학습 모델과 같습니다.

- 필요한 가설: 적응에 필요한 갱신이 실제로 저계수여야 합니다. 정리가 아니라 잴 수 있는 경험적 가설입니다.

- 어댑터, 접두사 조정, 프롬프트 조정은 추론 경로나 문맥을 늘립니다. 저계수 적응은 $W_0+s_rBA$로 합치면 배포 시점에 흔적이 사라집니다(표 54.2).

---
layout: prism
heading: 저계수 적응 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-5-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: $r=8$(학습 파라미터 6736개)이 전체 미세조정(51466개)과 같은 0.9320에 닿습니다. $r=1$도 0.098에서 0.8514로 오릅니다.

- 전체 미세조정의 $\Delta W$에서 상위 특잇값 하나가 에너지의 52–76%를 담고, 90%에 필요한 계수는 4–8개입니다.

- 이전 과제의 정확도는 저계수 적응 0.310, 전체 미세조정 0.370입니다. 망각을 덜 일으킨다는 통념이 여기서는 성립하지 않았습니다.

- 두 어댑터를 그냥 더하면 각자의 성능이 무너집니다(0.932 → 0.635, 0.960 → 0.373). 행 공간과 열 공간의 겹침이 간섭을 정합니다.

</div>
</div>

---
layout: prism
heading: "실험: 갱신의 스펙트럼과 계수"
---

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0); d = 256
U, _ = np.linalg.qr(rng.normal(size=(d, d))); V, _ = np.linalg.qr(rng.normal(size=(d, d)))
def trial(decay):                                     # 특잇값이 k^(-decay) 로 줄어드는 '참 갱신'
    sv = np.arange(1, d + 1.0) ** -decay; dW = (U * sv) @ V.T
    energy = np.cumsum(sv ** 2) / np.sum(sv ** 2)
    out = [f"{decay:5.1f}   {energy[0]:6.3f}   {int(np.searchsorted(energy, 0.9)) + 1:6d}   "]
    for r in [1, 4, 8, 32]:                           # 계수 r 로 낼 수 있는 가장 좋은 근사 (에카르트-영)
        out.append(f"{np.sqrt(np.sum(sv[r:] ** 2) / np.sum(sv ** 2)):7.3f}")
    return "".join(out), dW
print("감쇠   1위 에너지  90% 계수    남는 상대오차: r=1    r=4    r=8   r=32     학습 파라미터 비 (r=8)")
for decay in [0.3, 0.7, 1.2, 2.0]:
    line, dW = trial(decay); print(line, f"      {8 * 2 * d / d ** 2:.3f}")
B = rng.normal(size=(d, 8)) * 0; A = rng.normal(size=(8, d)) / np.sqrt(d)
print("초기화 B = 0 에서 갱신의 크기:", np.linalg.norm(B @ A), "  (적응 전 함수가 그대로)")
print("스펙트럼이 빨리 줄수록 작은 계수로 충분합니다. 천천히 줄면 저계수 가설이 성립하지 않습니다.")
```

</PyRunner>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">저계수 적응</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">KV 캐시</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">추측 디코딩과 서빙</span></p>
</div>
</div>

---
layout: prism
heading: KV 캐시 (1/2)
---

<style>
.slidev-layout ul > li { margin-top: 1.2em; }
</style>

- 자기회귀 생성은 걸음마다 이전 모든 토큰의 키와 값을 씁니다. 저장하면 그 크기는 식 (54.5):

$$
M_\mathrm{KV}=2\,n_l\,n_\mathrm{ctx}\,h_{kv}\,d_h\,\tfrac b8\,B
$$

- 캐시는 문맥 길이, 동시 시퀀스 수 $B$, 층 수에 각각 선형입니다. $B$가 처리량을 정하므로 캐시가 서빙 비용을 정합니다.

- (예제 54.6.1) $n_l=32$, $d=4096$, 문맥 4096, fp16: 시퀀스 하나에 2.15 GB입니다. 캐시 예산 60 GB에 27개가 들어갑니다. 그룹 질의 어텐션(그룹 8개)이면 0.54 GB, 111개입니다.

- 줄이는 네 갈래: 헤드 수(다중 질의, 그룹 질의), 비트 수(양자화), 토큰(축출), 재계산. 앞의 둘은 모든 토큰을 남기고 표현을 줄입니다. 축출은 토큰을 버립니다.

- 페이지드 어텐션은 캐시를 고정 크기 블록으로 쪼개 필요할 때 할당합니다. 같은 접두사의 블록을 요청들이 공유할 수 있습니다.

---
layout: prism
heading: KV 캐시 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-6-6.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실습: 캐시의 94%를 남기고 토큰 하나만 버렸는데, 최근 창 정책에서 회상이 절반으로 떨어집니다. 맨 앞 토큰을 예외로 두면 회복됩니다. 어텐션 싱크가 설계 제약이 됩니다.

- 같은 구간에서 앞 여섯 토큰의 퍼플렉시티는 4.901에서 4.902입니다. 회상은 1.00에서 0.04입니다.

- 캐시 양자화는 관대합니다. 4비트까지 회상 1.000, 3비트 0.998, 2비트 0.723입니다.

- 규칙: 캐시 압축은 압축이 겨냥한 길이보다 긴 문맥에서 평가합니다. 창 크기 이하의 벤치마크에서는 손상이 정의상 0입니다.

</div>
</div>

---
layout: prism
heading: "플레이그라운드: 캐시가 정하는 동시 시퀀스 수"
---

<KvCachePlay />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">
<div>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">저계수 적응</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">KV 캐시</span></p>
    <p style="margin: 0.8rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">추측 디코딩과 서빙</span></p>
</div>
</div>

---
layout: prism
heading: 추측 디코딩의 이득 조건
---

<style>
.slidev-layout ul > li { margin-top: 0.95em; }
</style>

- 초안이 $\gamma$개를 제안하고 각 토큰이 확률 $\alpha$로 채택되면 한 주기에 확정되는 토큰 수의 기댓값은 식 (54.6), 속도 향상은 식 (54.7):

$$
\mathbb{E}[n]=\frac{1-\alpha^{\gamma+1}}{1-\alpha},\qquad
S=\frac{\mathbb{E}[n]\cdot T_\mathrm{tgt}(1)}{\gamma\,T_\mathrm{dft}(1)+T_\mathrm{tgt}(\gamma+1)}
$$

- 분모의 $T_\mathrm{tgt}(\gamma+1)$이 전부입니다. 배치가 작은 디코드는 대역폭 병목이라 토큰을 여러 개 함께 넣어도 시간이 거의 같습니다. 추측 디코딩은 그 노는 계산을 씁니다.

- (예제 54.7.1) $\alpha=0.8$, $\gamma=4$, 초안 비용 0.2: 대역폭 병목이면 $S=1.87$, 계산 병목이면 $S=0.58$입니다. 달라진 것은 하드웨어의 상태뿐입니다.

- 실측: 같은 알고리즘이 배치 4에서 4.54배, 배치 16에서 2.32배, 배치 128에서 0.94배입니다. 속도 주장에는 배치 크기, 채택률, 초안의 비용, 하드웨어가 붙어야 합니다.

- 초안 모델도 가중치와 KV 캐시를 씁니다. 그만큼 동시 시퀀스가 줄어듭니다.

---
layout: prism
heading: "플레이그라운드: 하드웨어 상태와 속도 향상"
---

<SpecServePlay />

---
layout: prism
heading: 처리량과 지연 (1/2)
---

<div style="display:grid; grid-template-columns: 1.3fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout { font-size: 0.9em; }
</style>

- 지표 셋: 첫 토큰까지의 시간(TTFT), 토큰 사이 시간(TPOT), 처리량($B/\mathrm{TPOT}$).

- 프리필은 프롬프트 전체를 한 번에 흘리는 큰 행렬곱이라 계산 병목이고, 디코드는 걸음마다 토큰 하나라 대역폭 병목입니다.

- 배치를 키우면 처리량과 TPOT가 함께 오릅니다. 목표 지연선의 왼쪽에서 가장 높은 점이 답입니다. 연속 배칭은 걸음 단위로 끝난 요청을 빼고 새 요청을 넣습니다.

- 리틀의 법칙 $L=\lambda W$. 식 (54.8):

$$
W=T_p(B)+N_\mathrm{gen}T_d(B),\quad \lambda=\frac BW
$$

</div>
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-tikz-05.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
</div>

---
layout: prism
heading: 처리량과 지연 (2/2)
---

<div style="display:grid; grid-template-columns: 1.2fr 1fr; gap: 1.2rem; align-items:center;">
<div>

<img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/tbdl/ch54-fig-8-5.svg" class="img-center dark:bg-white dark:rounded-md" style="width: 100%;" />

</div>
<div>

<style>
.slidev-layout ul > li { margin-top: 0.65em; }
.slidev-layout { font-size: 0.86em; }
</style>

- 실측: 배치 1에서 토큰당 시간이 프리필 753 μs, 디코드 3116 μs로 4.1배입니다. 배치 128에서는 1.2배입니다.

- 처리량은 배치 1의 321 tok/s에서 배치 128의 4921 tok/s로 15배, TPOT는 3.1 ms에서 26.0 ms로 8.3배 오릅니다.

- (예제 54.8.1) 배치 64, 생성 128토큰: $W=2.38$초, 초당 27요청입니다. 디코드 항이 프리필의 13.5배입니다.

- 사용자가 느끼는 것은 꼬리입니다. p99와 평균의 비가 배치 1에서 4.56, 배치 128에서 1.42입니다. 목표는 백분위로 적습니다. 이 수치는 부하 패턴에 조건부입니다.

</div>
</div>

---
layout: prism
heading: "연습: 서빙의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.6em; }
</style>

- (a) $d=4096$, 24층의 질의·값 사영에 계수 $r=16$의 저계수 적응을 붙입니다. 학습 파라미터는 몇 개이고 전체($4.8\times10^9$)의 몇 %입니까?

- (b) $n_l=24$, $d=1024$(표준 다중 헤드), 문맥 4096, fp16입니다. 시퀀스 하나의 KV 캐시는 몇 GB입니까? 캐시 예산이 20 GB이면 동시에 몇 개입니까?

- (c&#41; $\alpha=0.7$, $\gamma=4$, 초안 비용이 대상의 0.15배입니다. 대역폭 병목과 계산 병목에서 속도 향상은 각각 얼마입니까? $0.7^5\approx0.168$입니다.

- (d) 배치 32에서 프리필 0.10초, 디코드 한 걸음 0.012초, 평균 생성 128토큰입니다. 초당 몇 요청을 처리합니까?

<div class="sub-item">

3–4분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 서빙의 장부"
---

<style>
.slidev-layout ul > li { margin-top: 1.8em; }
</style>

- (a) 층당 $4rd$, 24층이면 $96rd=96\times16\times4096\approx6.3\times10^6$개, 0.13%입니다. $r=8$의 두 배입니다.

- (b) $2\times24\times4096\times1024\times2$바이트 $\approx0.40$ GB입니다. $20/0.40\approx49$개입니다.

- (c&#41; $\mathbb{E}[n]=(1-0.168)/0.3=2.77$입니다. 대역폭 병목: $2.77/(0.6+1)=1.73$. 계산 병목: $2.77/(0.6+5)=0.50$. 계산 병목에서는 절반으로 느려집니다(연습 54.7.1의 설정).

- (d) $W=0.10+128\times0.012=1.636$초, $\lambda=32/1.636\approx19.6$ req/s입니다. (b)와 (d)의 수치는 이 문항을 위해 정한 값입니다.

---
layout: prism
heading: B회차 요약과 다음 주
---

<style>
.slidev-layout ul > li { margin-top: 1.5em; }
</style>

- 저계수 적응은 갱신이 저계수라는 가설 위에 서 있고, 합치면 추론 비용이 없습니다. 망각이나 특징 왜곡을 줄이는지는 따로 재야 합니다.

- KV 캐시가 동시 시퀀스 수를 정합니다. 토큰을 버리는 압축은 긴 문맥에서만 손상이 보입니다.

- 추측 디코딩의 이득은 하드웨어가 대역폭 병목일 때만 납니다. 부하가 몰려 배치가 커지면 사라집니다.

- 서빙의 목표는 백분위 지연으로 적고, 그 아래에서 처리량을 최대화합니다.

- 강의 뒤 읽기: 54장. 다음 주: 55장 앞 절반(사전학습–미세조정, 지시 조정, 선호 학습과 RLHF, 브래들리–테리 모델, PPO, KL 제약).

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
