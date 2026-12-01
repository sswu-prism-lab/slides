---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff'
title: MAI - Lecture 13 (Interactive, KO)
download: true
info: |
  ## 인공지능수학 강의 슬라이드 (한국어판)
  Pattern Recognition and Intelligent System Modeling Lab, 성신여자대학교
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/mathematics-for-artificial-intelligence-2027/lecture-13-interactive/
---
<style>
.dark .slidev-page,
.dark .slidev-layout,
.dark .slide-container,
.dark #slide-content,
.dark .slidev-nav-go-container {
  background: #000000 !important;
}
.tikz-fig {
  background: #ffffff;
  border-radius: 8px;
  padding: 0.4rem 0.6rem;
}
</style>

<div class="absolute top-0 left-0 right-0 border-t border-gray-300"></div>

<div class="absolute top-4 left-6 flex items-center gap-3">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo.png" class="dark:hidden" style="height: 4rem;" />
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo_dark.png" class="hidden dark:block" style="height: 4rem;" />
</div>

<div class="h-full flex flex-col items-center justify-center text-center px-10" style="padding-top: 4rem;">
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">인공지능수학</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">13주차: 신경망의 데이터 흐름 <span style="font-size:0.75em;">(인터랙티브)</span></p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">인공지능융합학부</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">2027년 봄학기</p>
</div>

---
layout: prism
heading: 과목 커리큘럼
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">과목 개요</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">수와 연산, 체계</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">함수 해석</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">확률 1부</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">확률 2부</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">통계</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">중간 리뷰</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">중간고사</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">선형대수 1부</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">선형대수 2부</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">미분</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">행렬 미분</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span class="text-gray-900 dark:text-gray-100">신경망의 데이터 흐름</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span style="color:#9aa0a6;">기말 리뷰</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">기말고사</span></p>
  </div>
</div>

---
layout: prism
heading: "오늘의 진행 순서"
---

<div class="ex">

| 순서 | 주제 | 핵심 내용 | 시간 |
| :---: | --- | --- | :---: |
| 1 | 퍼셉트론의 데이터 흐름 | 뉴런 → 층 → 배치, 형상과 매개변수 수 | 30분 |
| 2 | 합성곱 신경망의 데이터 흐름 | 1차원·2차원 합성곱, 출력 크기, 다채널, 풀링, 평탄화 | 40분 |
| 3 | 역전파 | 손실 함수, 계산 그래프, 연쇄법칙, 2-2-1 신경망 | 30분 |
| 4 | 경사하강법과 학습 | 학습률, 소프트맥스·교차 엔트로피, 미니배치 SGD | 25분 |

</div>

- 각 주제는 **개념 → Playground → 손으로 푸는 예제 → numpy 실습** 순서로 진행한다.
  - Playground는 `▶ 재생` 또는 `◀ ▶`로 한 단계씩 넘기며, 설정을 직접 바꿔 볼 수 있다.

---
layout: prism
heading: "12주차 복습: 도함수의 형상"
---

| 함수 | 도함수 | 형상 |
| --- | --- | --- |
| $f:\mathbb{R}\to\mathbb{R}^n$ | 접벡터 | $n\times 1$ |
| $f:\mathbb{R}^m\to\mathbb{R}$ | 기울기(그래디언트) | $1\times m$ |
| $\mathbf{f}:\mathbb{R}^m\to\mathbb{R}^n$ | 야코비 행렬 | $n\times m$ |
| $f:\mathbb{R}^{n\times m}\to\mathbb{R}$ | 기울기 행렬 | 변수 행렬과 같은 개수의 성분 |

- 오늘의 손실 함수 $L$은 **수많은 매개변수를 받아 스칼라 하나를 내놓는 함수**이다.
  - 우리가 구하려는 것은 매개변수 하나하나에 대한 편미분을 모은 기울기이다.

---
layout: prism
heading: "목차"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">1. 퍼셉트론의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">2. 합성곱 신경망의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">3. 역전파</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">4. 경사하강법과 학습</span></p>
  </div>

</div>

---
layout: prism
heading: "신경망은 하나의 함수다"
---

- 신경망은 입력 $\mathbf{x}$와 매개변수 $\boldsymbol{\theta}$로 출력이 정해지는 **함수** $\hat{\mathbf{y}}=f(\mathbf{x};\boldsymbol{\theta})$이다.
- 이 함수는 단순한 함수(층)를 여러 번 **합성**한 것이다.

$$
f = f_L \circ f_{L-1} \circ \cdots \circ f_1
$$

- 입력은 수치들의 벡터, 즉 [특징 벡터(feature vector)]{.hl}이다.
- 입력에서 출력 방향으로 값을 계산해 나가는 과정이 [순전파(forward propagation)]{.hl}이다.

---
layout: prism
heading: "뉴런 하나: 가중합과 활성화"
---

- **가중합**: 입력에 가중치를 곱해 더하고 바이어스를 더한다. 9주차의 **내적**이다.
- **활성화**: 그 결과에 비선형 함수 $\sigma$를 적용한다.

$$
z = \sum_{i=1}^{m} w_i x_i + b = \mathbf{w}^\top \mathbf{x} + b, \qquad a = \sigma(z)
$$

- 가중치는 "이 입력이 얼마나 중요한가", 바이어스는 "얼마나 쉽게 켜지는가"를 정한다.
  - 내적은 $\mathbf{x}$가 $\mathbf{w}$와 같은 방향일수록 크다. 뉴런은 "입력이 내가 찾는 패턴과 얼마나 닮았는가"를 잰다.

---
layout: prism
heading: "실습: 뉴런 하나"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

x = np.array([1.0, 2.0, -1.0])    # 입력 3개
w = np.array([0.5, -0.3, 0.8])    # 가중치 3개
b = 0.1                           # 바이어스

z = w @ x + b                     # 가중합 (내적 + 바이어스)
a = sigmoid(z)                    # 활성화

print("가중합 z =", round(z, 4))
print("출력 a = sigmoid(z) =", round(a, 4))
```

</PyRunner>

---
layout: prism
heading: "층 하나: 행렬 곱 한 번"
---

- 뉴런 $n$개가 같은 입력 $m$개를 받으면, 가중치 벡터를 **행으로 쌓아** $n\times m$ 행렬 $\mathbf{W}$를 만든다.

$$
\mathbf{a}_i = \sigma(\mathbf{W}_i \mathbf{a}_{i-1} + \mathbf{b}_i),
\qquad \mathbf{W}_i \in \mathbb{R}^{n\times m},\ \ \mathbf{a}_{i-1}\in\mathbb{R}^{m},\ \ \mathbf{b}_i,\mathbf{a}_i\in\mathbb{R}^{n}
$$

- $\sigma$는 벡터의 각 성분에 따로 적용한다.
- **형상 확인**: $(n\times m)(m\times 1)=(n\times 1)$
  - 안쪽 숫자 $m$이 맞아야 곱할 수 있고, 결과는 바깥쪽 숫자 $n$을 따른다.

---
layout: prism
heading: "예제 1-1 (3분)"
---

<div class="ex">

다음 층의 출력 $\mathbf{a}=\mathrm{ReLU}(\mathbf{W}\mathbf{x}+\mathbf{b})$를 구하라. 단, $\mathrm{ReLU}(z)=\max(0,z)$이다.

$$
\mathbf{W}=\begin{bmatrix}1&-2\\0&3\\2&1\end{bmatrix},\quad
\mathbf{b}=\begin{bmatrix}-1\\-1\\0\end{bmatrix},\quad
\mathbf{x}=\begin{bmatrix}2\\1\end{bmatrix}
$$

</div>

---
layout: prism
heading: "예제 1-1 · 풀이"
---

<div class="ex sol">

$\mathbf{W}$는 $3\times 2$, $\mathbf{x}$는 $2\times 1$이므로 결과는 $3\times 1$이다.

$$
\mathbf{W}\mathbf{x}=\begin{bmatrix}1\cdot 2+(-2)\cdot 1\\0\cdot 2+3\cdot 1\\2\cdot 2+1\cdot 1\end{bmatrix}=\begin{bmatrix}0\\3\\5\end{bmatrix},
\qquad
\mathbf{z}=\mathbf{W}\mathbf{x}+\mathbf{b}=\begin{bmatrix}-1\\2\\5\end{bmatrix}
$$

ReLU는 음수를 $0$으로 바꾸므로 $\mathbf{a}=\begin{bmatrix}0&2&5\end{bmatrix}^\top$이다.

</div>

---
layout: prism
heading: "활성화 함수: 왜 비선형인가"
---

| 이름 | 식 | 출력 범위 | 주로 쓰는 곳 |
| --- | --- | --- | --- |
| ReLU | $\max(0, z)$ | $[0,\infty)$ | 층과 층 사이(은닉층) |
| 시그모이드 | $\dfrac{1}{1+e^{-z}}$ | $(0,1)$ | 이진 분류의 출력층 |
| tanh | $\dfrac{e^{z}-e^{-z}}{e^{z}+e^{-z}}$ | $(-1,1)$ | 은닉층 |

- 활성화 함수가 없으면 층을 아무리 쌓아도 소용이 없다. 다음 예제로 확인하자.

---
layout: prism
heading: "예제 1-2 (4분)"
---

<div class="ex">

활성화 함수가 없는 두 층 $\mathbf{a}_1=\mathbf{W}_1\mathbf{x}+\mathbf{b}_1$, $\mathbf{a}_2=\mathbf{W}_2\mathbf{a}_1+\mathbf{b}_2$가 있다.

$$
\mathbf{W}_1=\begin{bmatrix}1&2\\0&1\end{bmatrix},\ \mathbf{b}_1=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\mathbf{W}_2=\begin{bmatrix}1&-1\end{bmatrix},\ \mathbf{b}_2=\begin{bmatrix}2\end{bmatrix}
$$

이 두 층을 합쳐 $\mathbf{a}_2=\mathbf{W}\mathbf{x}+\mathbf{b}$ 꼴의 **층 하나**로 쓸 때의 $\mathbf{W}$와 $\mathbf{b}$를 구하라.

</div>

---
layout: prism
heading: "예제 1-2 · 풀이"
---

<div class="ex sol">

대입하여 전개하면

$$
\mathbf{a}_2=\mathbf{W}_2(\mathbf{W}_1\mathbf{x}+\mathbf{b}_1)+\mathbf{b}_2=(\mathbf{W}_2\mathbf{W}_1)\mathbf{x}+(\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2)
$$

$$
\mathbf{W}=\mathbf{W}_2\mathbf{W}_1=\begin{bmatrix}1\cdot1+(-1)\cdot0 & 1\cdot2+(-1)\cdot1\end{bmatrix}=\begin{bmatrix}1&1\end{bmatrix},\qquad
\mathbf{b}=\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2=1+2=3
$$

즉 **선형 층을 여러 개 쌓아도 결국 선형 층 하나와 같다.** 층 사이에 비선형 함수를 끼워 넣어야 비로소 층을 쌓는 의미가 생긴다.

</div>

---
layout: prism
heading: "Playground: 순전파 따라가기"
---

<MlpFlow />

---
layout: prism
heading: "배치: 입력 여러 개를 한꺼번에"
---

- 입력 $B$개를 **한 행에 하나씩** 쌓아 행렬 $\mathbf{X}\in\mathbb{R}^{B\times m}$로 만든다. 이 묶음이 [배치(batch)]{.hl}이다.
- 입력이 행벡터로 누워 있으므로 가중치 행렬을 전치해 **오른쪽**에 곱한다.

$$
\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top\in\mathbb{R}^{B\times n},\qquad \mathbf{A}=\sigma(\mathbf{Z})
$$

- 형상: $(B\times m)(m\times n)=(B\times n)$
  - 결과의 $k$번째 행은 $k$번째 입력을 따로 넣어 계산한 것과 같다.
  - 바이어스는 모든 행에 똑같이 더해진다(브로드캐스팅).

---
layout: prism
heading: "실습: 배치 순전파"
---

<PyRunner side>

```python
import numpy as np

W = np.array([[1.0, -2.0],
              [0.0,  3.0],
              [2.0,  1.0]])          # 3 x 2  (입력 2개 -> 노드 3개)
b = np.array([-1.0, -1.0, 0.0])      # 노드 3개의 바이어스

# 입력 4개를 한 행에 하나씩 쌓은 배치: 4 x 2
X = np.array([[2.0, 1.0],
              [0.0, 0.0],
              [1.0, -1.0],
              [-1.0, 2.0]])

Z = X @ W.T + b                      # (4 x 2)(2 x 3) = 4 x 3, b 는 모든 행에 더해진다
A = np.maximum(0.0, Z)               # ReLU

print("X :", X.shape, " W.T :", W.T.shape, " Z :", Z.shape)
print("Z =\n", Z)
print("A = ReLU(Z) =\n", A)

# 첫 번째 입력만 따로 계산해도 같은 결과가 나오는가? (예제 1-1 과 같은 입력)
print("첫 행을 따로 계산:", np.maximum(0.0, W @ X[0] + b))
```

</PyRunner>

---
layout: prism
heading: "형상과 매개변수 수 세기"
---

- 입력 $m$개, 출력 $n$개인 층 하나의 매개변수 수

$$
\underbrace{n\times m}_{\text{가중치}}+\underbrace{n}_{\text{바이어스}}=n(m+1)
$$

- 배치 크기 $B$는 **데이터의 형상**만 바꿀 뿐, 매개변수 수와는 무관하다.

---
layout: prism
heading: "예제 1-3 (4분)"
---

<div class="ex">

$28\times28$ 손글씨 숫자 이미지를 길이 $784$의 벡터로 펴서 넣는 MLP가 있다. 층의 크기는 $784\to128\to64\to10$이다.

1. 각 층의 가중치 행렬 $\mathbf{W}_1,\mathbf{W}_2,\mathbf{W}_3$의 형상을 쓰라.
2. 전체 매개변수 수를 구하라.
3. 이미지 $32$장을 배치로 넣었을 때, 입력 행렬과 최종 출력 행렬의 형상을 쓰라.

</div>

---
layout: prism
heading: "예제 1-3 · 풀이"
---

<div class="ex sol">

1. $\mathbf{W}_1\in\mathbb{R}^{128\times784}$, $\mathbf{W}_2\in\mathbb{R}^{64\times128}$, $\mathbf{W}_3\in\mathbb{R}^{10\times64}$
2. 층별로 $n(m+1)$을 계산한다.
   - 층 1: $128\times(784+1)=100{,}480$
   - 층 2: $64\times(128+1)=8{,}256$
   - 층 3: $10\times(64+1)=650$
   - 합계: $100{,}480+8{,}256+650=109{,}386$
3. 입력 $\mathbf{X}\in\mathbb{R}^{32\times784}$, 출력 $\in\mathbb{R}^{32\times10}$. 중간 형상은 $32\times128\to32\times64$로 흐른다.

</div>

---
layout: prism
heading: "실습: MLP의 형상 추적"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

sizes = [784, 128, 64, 10]           # 층의 크기
B = 32                               # 배치 크기

# 매개변수 만들기
params = []
for m, n in zip(sizes[:-1], sizes[1:]):
    W = rng.standard_normal((n, m)) * 0.05
    b = np.zeros(n)
    params.append((W, b))

# 순전파: 형상을 찍어 가며 흘려보내기
A = rng.random((B, sizes[0]))        # 가짜 이미지 32장
print("입력        :", A.shape)
total = 0
for i, (W, b) in enumerate(params, start=1):
    Z = A @ W.T + b
    A = np.maximum(0.0, Z) if i < len(params) else Z   # 마지막 층은 활성화 생략
    total += W.size + b.size
    print(f"층 {i} 통과 후 :", A.shape, f"(매개변수 {W.size + b.size:,}개)")
print(f"전체 매개변수 수 : {total:,}")
```

</PyRunner>

---
layout: prism
heading: "정리: 퍼셉트론"
---

- 뉴런 하나는 **내적 + 바이어스 + 비선형 함수**이다.
- 층 하나는 $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$, 즉 행렬 곱 한 번과 성분별 함수 적용이다.
- 비선형 활성화가 없으면 여러 층이 층 하나로 합쳐진다.
- 배치는 $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$로 한 번에 계산한다.
- 층 하나의 매개변수 수는 $n(m+1)$이다.

---
layout: prism
heading: "목차"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">1. 퍼셉트론의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">2. 합성곱 신경망의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">3. 역전파</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">4. 경사하강법과 학습</span></p>
  </div>

</div>

---
layout: prism
heading: "왜 합성곱인가"
---

- 이미지를 한 줄로 펴서 퍼셉트론에 넣으면 두 가지 문제가 생긴다.
  - **매개변수가 너무 많다.** $224\times224\times3=150{,}528$개의 수를 노드 $1{,}000$개에 연결하면 가중치가 약 $1.5$억 개이다.
  - **공간 구조를 버린다.** "이 픽셀과 저 픽셀이 이웃"이라는 정보가 사라진다.
- [합성곱 신경망(CNN)]{.hl}은 작은 가중치 묶음 하나를 이미지의 **모든 위치에서 재사용**한다.
- 이미지 텐서는 $\mathbb{R}^{H\times W\times C}$로 표현한다. 회색조는 $C=1$, 컬러는 $C=3$이다.

---
layout: prism
heading: "1차원 합성곱"
---

- 합성곱은 한 함수를 다른 함수 위에서 밀며 겹치는 부분을 곱해 더한다.

$$
(f \star g)(t) \equiv \int_{-\infty}^{\infty} f(\tau)\, g(t-\tau)\, \mathrm{d}\tau
\qquad\Longrightarrow\qquad
y[i]=\sum_{j=0}^{K-1} x[i+j]\,k[j]
$$

- 입력 위를 미끄러지는 작은 배열 $k$가 [커널(kernel)]{.hl}이다.
  - 출력 한 칸은 **창 안의 입력과 커널의 내적**이다.
- 수학적 정의는 커널을 **뒤집는다.** 뒤집지 않는 연산의 정확한 이름은 교차상관이지만, 딥러닝에서는 관례적으로 이것을 합성곱이라 부른다.

---
layout: prism
heading: "Playground: 1차원 합성곱"
---

<Conv1dPlay />

---
layout: prism
heading: "예제 2-1 (4분)"
---

<div class="ex">

입력 $x=[2,\ 6,\ 15,\ 31,\ 56,\ 27,\ 15,\ 0,\ -11]$과 커널 $k=[-1,\ 0,\ 1]$에 대해

1. 패딩 없이 계산한 결과를 구하라.
2. 양쪽에 $0$을 하나씩 덧붙인 뒤(영 패딩) 계산한 결과를 구하라.

</div>

---
layout: prism
heading: "예제 2-1 · 풀이"
---

<div class="ex sol">

커널 $[-1,0,1]$을 올려놓으면 $y[i]=-x[i]+0\cdot x[i+1]+x[i+2]=x[i+2]-x[i]$, 즉 **두 칸 떨어진 값의 차**가 된다.

1. 패딩 없음: 커널을 놓을 수 있는 위치는 $9-3+1=7$곳이다.

   $$
   [\,15-2,\ 31-6,\ 56-15,\ 27-31,\ 15-56,\ 0-27,\ -11-15\,]=[\,13,\ 25,\ 41,\ -4,\ -41,\ -27,\ -26\,]
   $$

2. 영 패딩: 입력이 $[0,2,6,15,31,56,27,15,0,-11,0]$이 되어 출력 길이는 $11-3+1=9$로 입력과 같아진다. 양 끝에 값이 하나씩 추가된다.

   $$
   [\,6-0,\ 13,\ 25,\ 41,\ -4,\ -41,\ -27,\ -26,\ 0-0\,]=[\,6,\ 13,\ 25,\ 41,\ -4,\ -41,\ -27,\ -26,\ 0\,]
   $$

**해석.** 이 커널은 11주차에서 배운 미분의 이산 버전(중심 차분)이다. 입력이 증가하는 구간에서는 양수, 감소하는 구간에서는 음수가 나오고, 변화가 급할수록 절댓값이 크다. 커널은 이처럼 입력에서 **특정한 패턴을 검출하는 장치**이다.

</div>

---
layout: prism
heading: "실습: 1차원 합성곱"
---

<PyRunner side>

```python
import numpy as np

def conv1d(x, k, pad=0, stride=1):
    """1차원 합성곱(커널을 뒤집지 않는 딥러닝 방식)."""
    x = np.concatenate([np.zeros(pad), x, np.zeros(pad)])   # 영 패딩
    K = len(k)
    n_out = (len(x) - K) // stride + 1                      # 출력 길이
    y = np.zeros(n_out)
    for i in range(n_out):
        window = x[i * stride : i * stride + K]             # 창 안의 입력
        y[i] = window @ k                                   # 내적
    return y

x = np.array([2, 6, 15, 31, 56, 27, 15, 0, -11], dtype=float)
k = np.array([-1, 0, 1], dtype=float)

print("패딩 없음        :", conv1d(x, k))
print("영 패딩 (P=1)    :", conv1d(x, k, pad=1))
print("보폭 2 (P=1,S=2) :", conv1d(x, k, pad=1, stride=2))
print("커널 뒤집기      :", conv1d(x, k[::-1]), "<- 수학적 합성곱")
```

</PyRunner>

---
layout: prism
heading: "패딩, 보폭, 출력 크기"
---

- [영 패딩(zero padding)]{.hl}: 크기를 유지하려고 가장자리에 $0$을 덧댄다. 한쪽에 덧대는 칸 수가 $P$이다.
- [보폭(stride)]{.hl}: 커널이 한 번에 움직이는 칸 수 $S$.

$$
N_{\text{out}}=\left\lfloor\frac{N+2P-K}{S}\right\rfloor+1
$$

- 읽는 법: 패딩한 길이 $N+2P$에서 커널을 맨 왼쪽에 놓으면 여유가 $N+2P-K$칸 남는다.
  - $S$칸씩 $\lfloor (N+2P-K)/S\rfloor$번 더 움직일 수 있고, 처음 위치를 더해 $+1$이다.

---
layout: prism
heading: "예제 2-2 (3분)"
---

<div class="ex">

다음 각 경우의 출력 크기(한 변의 길이)를 구하라.

1. 입력 $32\times32$, 커널 $5\times5$, $P=2$, $S=1$
2. 입력 $32\times32$, 커널 $3\times3$, $P=0$, $S=2$
3. 입력 $28\times28$, 커널 $3\times3$, $P=1$, $S=2$
4. $S=1$일 때 크기 $K$(홀수)인 커널로 출력 크기를 입력과 같게 유지하려면 $P$는 얼마여야 하는가?

</div>

---
layout: prism
heading: "예제 2-2 · 풀이"
---

<div class="ex sol">

1. $\lfloor(32+4-5)/1\rfloor+1=31+1=32$ → $32\times32$ (크기 유지)
2. $\lfloor(32+0-3)/2\rfloor+1=\lfloor14.5\rfloor+1=15$ → $15\times15$
3. $\lfloor(28+2-3)/2\rfloor+1=\lfloor13.5\rfloor+1=14$ → $14\times14$
4. $N+2P-K+1=N$에서 $P=\dfrac{K-1}{2}$. 예를 들어 $K=3$이면 $P=1$, $K=5$이면 $P=2$이다.

</div>

---
layout: prism
heading: "2차원 합성곱"
---

- $K\times K$ 커널을 입력의 왼쪽 위에 올려놓고, 겹친 칸끼리 곱해 모두 더한 값을 출력 한 칸에 적는다.
- 커널을 오른쪽으로, 끝에 닿으면 한 줄 아래로 옮기며 반복한다.

$$
y[i,j]=\sum_{a=0}^{K-1}\sum_{b=0}^{K-1} x[\,iS+a,\ jS+b\,]\;k[a,b]
$$

- 출력 크기 공식은 높이와 너비에 각각 적용한다.

---
layout: prism
heading: "Playground: 2차원 합성곱"
---

<Window2dPlay mode="conv" />

---
layout: prism
heading: "예제 2-3 (5분)"
---

<div class="ex">

다음 $4\times4$ 입력에 $3\times3$ 커널을 패딩 없이 보폭 $1$로 적용한 결과를 구하라.

$$
x=\begin{bmatrix}1&2&0&1\\0&1&3&1\\2&1&0&0\\1&0&1&2\end{bmatrix},\qquad
k=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$

</div>

---
layout: prism
heading: "예제 2-3 · 풀이"
---

<div class="ex sol">

출력 크기는 $\lfloor(4-3)/1\rfloor+1=2$이므로 $2\times2$이다.

이 커널은 가운데 열이 $0$이므로, 창 안에서 **(왼쪽 열의 합) − (오른쪽 열의 합)** 만 계산하면 된다.

- $y[0,0]$: 창은 행 0–2, 열 0–2. 왼쪽 열 $1+0+2=3$, 오른쪽 열 $0+3+0=3$ → $3-3=0$
- $y[0,1]$: 창은 행 0–2, 열 1–3. 왼쪽 열 $2+1+1=4$, 오른쪽 열 $1+1+0=2$ → $4-2=2$
- $y[1,0]$: 창은 행 1–3, 열 0–2. 왼쪽 열 $0+2+1=3$, 오른쪽 열 $3+0+1=4$ → $3-4=-1$
- $y[1,1]$: 창은 행 1–3, 열 1–3. 왼쪽 열 $1+1+0=2$, 오른쪽 열 $1+0+2=3$ → $2-3=-1$

$$
y=\begin{bmatrix}0&2\\-1&-1\end{bmatrix}
$$

</div>

---
layout: prism
heading: "실습: 2차원 합성곱"
---

<PyRunner side>

```python
import numpy as np

def conv2d(x, k, pad=0, stride=1):
    """2차원 합성곱: 입력 x (H x W), 커널 k (K x K)."""
    x = np.pad(x, pad)                                   # 사방에 0 덧대기
    K = k.shape[0]
    H_out = (x.shape[0] - K) // stride + 1
    W_out = (x.shape[1] - K) // stride + 1
    y = np.zeros((H_out, W_out))
    for i in range(H_out):
        for j in range(W_out):
            window = x[i*stride : i*stride+K, j*stride : j*stride+K]
            y[i, j] = np.sum(window * k)                 # 성분별로 곱해 모두 더한다
    return y

x = np.array([[1, 2, 0, 1],
              [0, 1, 3, 1],
              [2, 1, 0, 0],
              [1, 0, 1, 2]], dtype=float)
k = np.array([[1, 0, -1],
              [1, 0, -1],
              [1, 0, -1]], dtype=float)

print("패딩 없음 (2 x 2):\n", conv2d(x, k))
print("P = 1 (4 x 4):\n", conv2d(x, k, pad=1))
print("P = 1, S = 2 (2 x 2):\n", conv2d(x, k, pad=1, stride=2))
```

</PyRunner>

---
layout: prism
heading: "채널이 여러 개, 커널이 여러 개"
---

- **입력 채널이 여러 개**: 커널도 같은 깊이 $K\times K\times C_{\text{in}}$을 가진다. 커널 하나의 출력은 여전히 행렬 한 장이다.
- **커널이 $F$개**: 출력 행렬이 $F$장 나오고, 쌓으면 $C_{\text{out}}=F$가 된다.

$$
\underbrace{H\times W\times C_{\text{in}}}_{\text{입력}}\ \longrightarrow\ \underbrace{H_{\text{out}}\times W_{\text{out}}\times F}_{\text{출력}},
\qquad
\text{매개변수 수}=F\,(K\cdot K\cdot C_{\text{in}}+1)
$$

- 매개변수 수는 **이미지 크기 $H$, $W$와 무관**하다.
  - $224\times224\times3$ 이미지에 $3\times3$ 커널 $64$개: $64\times(27+1)=1{,}792$개뿐이다.

---
layout: prism
heading: "실습: 다채널 합성곱 층"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

def conv_layer(x, kernels, bias, pad=0, stride=1):
    """x: (H, W, C_in), kernels: (F, K, K, C_in), bias: (F,) -> (H_out, W_out, F)"""
    x = np.pad(x, ((pad, pad), (pad, pad), (0, 0)))      # 높이·너비 방향만 패딩
    F, K = kernels.shape[0], kernels.shape[1]
    H_out = (x.shape[0] - K) // stride + 1
    W_out = (x.shape[1] - K) // stride + 1
    y = np.zeros((H_out, W_out, F))
    for f in range(F):                                   # 커널마다
        for i in range(H_out):
            for j in range(W_out):
                window = x[i*stride : i*stride+K, j*stride : j*stride+K, :]
                y[i, j, f] = np.sum(window * kernels[f]) + bias[f]
    return y

x = rng.random((8, 8, 3))                # 8 x 8 컬러 이미지
kernels = rng.standard_normal((4, 3, 3, 3))   # 3 x 3 커널 4개, 깊이 3
bias = np.zeros(4)

y = conv_layer(x, kernels, bias, pad=1)
print("입력   :", x.shape)
print("커널   :", kernels.shape, "(F, K, K, C_in)")
print("출력   :", y.shape)
print("매개변수 수 :", kernels.size + bias.size, "= 4 x (3*3*3 + 1)")
```

</PyRunner>

---
layout: prism
heading: "풀링"
---

- [풀링(pooling)]{.hl}은 채널 수는 그대로 두고 높이와 너비를 줄인다.
  - [최대 풀링]{.hl}: 창 안의 최댓값. "이 근처에 그 패턴이 있었는가"만 남긴다.
  - [평균 풀링]{.hl}: 창 안의 평균.
- 출력 크기는 같은 공식($P=0$)을 쓴다. 가장 흔한 설정은 $2\times2$ 창, 보폭 $2$이다.
- 풀링에는 **학습할 매개변수가 없다.** 정보를 버리는 연산이므로 상황에 맞게 쓴다.

---
layout: prism
heading: "Playground: 풀링"
---

<Window2dPlay mode="pool" />

---
layout: prism
heading: "예제 2-4 (3분)"
---

<div class="ex">

다음 $4\times4$ 입력에 $2\times2$ 창, 보폭 $2$로 최대 풀링과 평균 풀링을 각각 적용하라.

$$
\begin{bmatrix}1&3&2&4\\5&6&1&2\\7&8&3&0\\1&2&4&9\end{bmatrix}
$$

</div>

---
layout: prism
heading: "예제 2-4 · 풀이"
---

<div class="ex sol">

입력을 네 개의 $2\times2$ 구역으로 나눈다.

$$
\left[\begin{array}{cc|cc}1&3&2&4\\5&6&1&2\\\hline 7&8&3&0\\1&2&4&9\end{array}\right]
$$

- 최대 풀링: 각 구역의 최댓값 → $\begin{bmatrix}6&4\\8&9\end{bmatrix}$
- 평균 풀링: 각 구역의 평균 → $\begin{bmatrix}15/4&9/4\\18/4&16/4\end{bmatrix}=\begin{bmatrix}3.75&2.25\\4.5&4\end{bmatrix}$

</div>

---
layout: prism
heading: "평탄화, 그리고 전체 흐름"
---

- 합성곱과 풀링을 반복하면 높이와 너비는 줄고 채널 수는 늘어난다.
- 마지막에 텐서를 한 줄로 펴는 [평탄화(flattening)]{.hl}를 한 뒤 퍼셉트론에 넣는다.
  - $H\times W\times C$ 텐서는 길이 $H\cdot W\cdot C$인 벡터가 된다.

$$
\text{이미지}\ \to\ [\text{합성곱}\to\text{활성화}\to\text{풀링}]\times\text{여러 번}\ \to\ \text{평탄화}\ \to\ \text{퍼셉트론}\ \to\ \text{출력}
$$

---
layout: prism
heading: "예제 2-5 (5분)"
---

<div class="ex">

$28\times28\times1$ 회색조 이미지가 다음 층들을 순서대로 통과한다. 각 층을 지난 뒤의 **형상**과 각 층의 **매개변수 수**를 구하라.

1. 합성곱: $3\times3$ 커널 $8$개, $P=1$, $S=1$
2. 최대 풀링: $2\times2$, 보폭 $2$
3. 합성곱: $3\times3$ 커널 $16$개, $P=0$, $S=1$
4. 최대 풀링: $2\times2$, 보폭 $2$
5. 평탄화
6. 완전연결층: 출력 $10$개

</div>

---
layout: prism
heading: "예제 2-5 · 풀이"
---

<div class="ex sol">

| 층 | 출력 형상 | 계산 | 매개변수 수 |
| --- | --- | --- | --- |
| 입력 | $28\times28\times1$ | | |
| 합성곱 1 | $28\times28\times8$ | $\lfloor(28+2-3)/1\rfloor+1=28$ | $8\times(3\cdot3\cdot1+1)=80$ |
| 풀링 1 | $14\times14\times8$ | $\lfloor(28-2)/2\rfloor+1=14$ | $0$ |
| 합성곱 2 | $12\times12\times16$ | $\lfloor(14-3)/1\rfloor+1=12$ | $16\times(3\cdot3\cdot8+1)=1{,}168$ |
| 풀링 2 | $6\times6\times16$ | $\lfloor(12-2)/2\rfloor+1=6$ | $0$ |
| 평탄화 | $576$ | $6\cdot6\cdot16$ | $0$ |
| 완전연결 | $10$ | | $10\times(576+1)=5{,}770$ |

전체 매개변수는 $80+1{,}168+5{,}770=7{,}018$개이다. 같은 이미지를 예제 1-3의 MLP에 넣었을 때의 $109{,}386$개와 비교해 보자.

</div>

---
layout: prism
heading: "실습: 작은 CNN의 순전파"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

def conv_layer(x, kernels, bias, pad=0):
    x = np.pad(x, ((pad, pad), (pad, pad), (0, 0)))
    F, K = kernels.shape[0], kernels.shape[1]
    H_out, W_out = x.shape[0] - K + 1, x.shape[1] - K + 1
    y = np.zeros((H_out, W_out, F))
    for f in range(F):
        for i in range(H_out):
            for j in range(W_out):
                y[i, j, f] = np.sum(x[i:i+K, j:j+K, :] * kernels[f]) + bias[f]
    return y

def max_pool(x):                              # 2 x 2, 보폭 2, 채널별로 적용
    H, W, C = x.shape
    return x.reshape(H // 2, 2, W // 2, 2, C).max(axis=(1, 3))

relu = lambda z: np.maximum(0.0, z)

# 매개변수 (무작위 초기화)
k1, b1 = rng.standard_normal((8, 3, 3, 1)) * 0.1, np.zeros(8)
k2, b2 = rng.standard_normal((16, 3, 3, 8)) * 0.1, np.zeros(16)
W3, b3 = rng.standard_normal((10, 576)) * 0.1, np.zeros(10)

x = rng.random((28, 28, 1))                   # 가짜 회색조 이미지
print("입력       :", x.shape)
x = relu(conv_layer(x, k1, b1, pad=1)); print("합성곱 1   :", x.shape)
x = max_pool(x);                         print("풀링 1     :", x.shape)
x = relu(conv_layer(x, k2, b2));         print("합성곱 2   :", x.shape)
x = max_pool(x);                         print("풀링 2     :", x.shape)
x = x.reshape(-1);                       print("평탄화     :", x.shape)
x = W3 @ x + b3;                         print("완전연결   :", x.shape)

n_params = sum(p.size for p in (k1, b1, k2, b2, W3, b3))
print("전체 매개변수 수 :", n_params)
```

</PyRunner>

---
layout: prism
heading: "정리: 합성곱 신경망"
---

- 합성곱은 **커널과 창 안 입력의 내적**을 위치를 옮겨 가며 반복한다.
- 출력 크기는 $\lfloor (N+2P-K)/S\rfloor+1$이다.
- 합성곱 층의 매개변수 수는 $F(K\cdot K\cdot C_{\text{in}}+1)$로, 이미지 크기와 무관하다.
- 풀링은 매개변수 없이 높이와 너비를 줄인다.
- 마지막에 평탄화하여 퍼셉트론으로 넘긴다.

---
layout: prism
heading: "목차"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">1. 퍼셉트론의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">2. 합성곱 신경망의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">3. 역전파</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">4. 경사하강법과 학습</span></p>
  </div>

</div>

---
layout: prism
heading: "학습은 최적화 문제다"
---

- 학습은 알맞은 출력이 나오도록 **매개변수를 고쳐 나가는 것**이다.
- "얼마나 틀렸는가"를 수 하나로 나타낸 것이 [손실 함수(loss function)]{.hl}이다.

$$
L=\frac{1}{2}(y-\hat{y})^2 \qquad\qquad L = L(\boldsymbol{\theta};\mathbf{x},y)
$$

- 학습은 $L$을 최소로 만드는 $\boldsymbol{\theta}$를 찾는 문제이고, 이를 위해 기울기 $\nabla L(\boldsymbol{\theta})$가 필요하다.
  - $\partial L/\partial w>0$이면 $w$를 줄여야, $<0$이면 키워야 손실이 준다.
- [역전파(backpropagation)]{.hl}는 모든 편미분을 효율적으로 계산하는 알고리즘이다.

---
layout: prism
heading: "연쇄법칙과 계산 그래프"
---

- 연쇄법칙: 길 위의 미분을 차례로 곱한다.

$$
\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{\mathrm{d}y}{\mathrm{d}u}\cdot\frac{\mathrm{d}u}{\mathrm{d}x}
\qquad\qquad
\underbrace{\frac{\partial f}{\partial(\text{입력})}}_{\text{넘겨줄 기울기}}=\underbrace{\frac{\partial f}{\partial(\text{출력})}}_{\text{받은 기울기}}\times\underbrace{\frac{\partial(\text{출력})}{\partial(\text{입력})}}_{\text{국소 미분}}
$$

- [계산 그래프(computation graph)]{.hl}: 식을 덧셈, 곱셈 같은 기본 연산의 그래프로 나타낸 것.
  - **덧셈 노드**: 국소 미분이 $1$이므로 받은 기울기를 그대로 양쪽에 넘긴다.
  - **곱셈 노드**: **상대편 입력값**을 곱해 넘긴다.

---
layout: prism
heading: "Playground: 계산 그래프"
---

<CompGraphPlay />

---
layout: prism
heading: "예제 3-1 (3분)"
---

<div class="ex">

$f=(x+y)\cdot z$에서 $x=2,\ y=3,\ z=-4$일 때 $f$의 값과 $\dfrac{\partial f}{\partial x},\ \dfrac{\partial f}{\partial y},\ \dfrac{\partial f}{\partial z}$를 구하라. (Playground의 기본값과 같으니, 먼저 손으로 풀고 확인하자.)

</div>

---
layout: prism
heading: "예제 3-1 · 풀이"
---

<div class="ex sol">

순전파: $q=2+3=5$, $f=5\cdot(-4)=-20$.

역전파:

- $\dfrac{\partial f}{\partial q}=z=-4$, $\quad\dfrac{\partial f}{\partial z}=q=5$
- $\dfrac{\partial f}{\partial x}=\dfrac{\partial f}{\partial q}\cdot\dfrac{\partial q}{\partial x}=-4\cdot1=-4$, $\quad\dfrac{\partial f}{\partial y}=-4\cdot1=-4$

검산: $f=xz+yz$로 전개하면 $\partial f/\partial x=z=-4$, $\partial f/\partial z=x+y=5$로 일치한다.

</div>

---
layout: prism
heading: "예제 3-2 (4분)"
---

<div class="ex">

$\sigma(x)=\dfrac{1}{1+e^{-x}}$일 때 $\dfrac{\mathrm{d}}{\mathrm{d}x}\sigma(x)=\sigma(x)\bigl(1-\sigma(x)\bigr)$임을 보여라.

</div>

---
layout: prism
heading: "예제 3-2 · 풀이"
---

<div class="ex sol">

$\sigma(x)=(1+e^{-x})^{-1}$로 쓰고 연쇄법칙을 적용한다.

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}x}=-(1+e^{-x})^{-2}\cdot(-e^{-x})=\frac{e^{-x}}{(1+e^{-x})^{2}}
=\frac{1}{1+e^{-x}}\cdot\frac{e^{-x}}{1+e^{-x}}
$$

여기서 $\dfrac{e^{-x}}{1+e^{-x}}=\dfrac{(1+e^{-x})-1}{1+e^{-x}}=1-\sigma(x)$이므로

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}x}=\sigma(x)\bigl(1-\sigma(x)\bigr)
$$

순전파에서 이미 계산해 둔 $a=\sigma(z)$를 재사용해 $a(1-a)$로 바로 구할 수 있다는 점이 실용적으로 중요하다. 이 값은 $a=0.5$일 때 최대 $0.25$이고, $a$가 $0$이나 $1$에 가까워지면 $0$에 가까워진다.

</div>

---
layout: prism
heading: "실습: 시그모이드의 도함수"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(x):  return 1.0 / (1.0 + np.exp(-x))
def dsigmoid(x): return sigmoid(x) * (1.0 - sigmoid(x))

xs = np.array([-4.0, -2.0, -0.5, 0.0, 0.5, 2.0, 4.0])
h = 1e-6
numeric = (sigmoid(xs + h) - sigmoid(xs - h)) / (2 * h)   # 미분의 정의로 근사

print("x            :", xs)
print("sigmoid(x)   :", np.round(sigmoid(xs), 4))
print("공식 a(1-a)  :", np.round(dsigmoid(xs), 6))
print("수치 미분    :", np.round(numeric, 6))
print("두 값이 일치 :", bool(np.allclose(dsigmoid(xs), numeric)))
```

</PyRunner>

---
layout: prism
heading: "뉴런 하나의 역전파"
---

$$
x\ \xrightarrow{\ \times w,\ +b\ }\ z\ \xrightarrow{\ \sigma\ }\ a\ \xrightarrow{\ \frac12(y-a)^2\ }\ L
$$

- 손실에서 $w$까지 이어지는 길 위의 미분을 곱한다.

$$
\frac{\partial L}{\partial w}=\frac{\partial L}{\partial a}\cdot\frac{\partial a}{\partial z}\cdot\frac{\partial z}{\partial w}
=(a-y)\cdot a(1-a)\cdot x,
\qquad
\frac{\partial L}{\partial b}=(a-y)\cdot a(1-a)\cdot 1
$$

---
layout: prism
heading: "예제 3-3 (5분)"
---

<div class="ex">

$x=2,\ w=0.5,\ b=-1,\ y=1$이고 $a=\sigma(wx+b)$, $L=\frac12(y-a)^2$이다.

1. 순전파로 $z,\ a,\ L$을 구하라.
2. 역전파로 $\dfrac{\partial L}{\partial w}$와 $\dfrac{\partial L}{\partial b}$를 구하라.
3. 구한 기울기의 부호를 보고, 손실을 줄이려면 $w$와 $b$를 각각 키워야 하는지 줄여야 하는지 답하라.

</div>

---
layout: prism
heading: "예제 3-3 · 풀이"
---

<div class="ex sol">

1. $z=0.5\cdot2-1=0$, $\ a=\sigma(0)=0.5$, $\ L=\frac12(1-0.5)^2=0.125$
2. 길 위의 미분을 하나씩 구한다.
   - $\dfrac{\partial L}{\partial a}=a-y=-0.5$
   - $\dfrac{\partial a}{\partial z}=a(1-a)=0.25$
   - $\dfrac{\partial z}{\partial w}=x=2$, $\ \dfrac{\partial z}{\partial b}=1$

   따라서 $\dfrac{\partial L}{\partial w}=(-0.5)(0.25)(2)=-0.25$, $\ \dfrac{\partial L}{\partial b}=(-0.5)(0.25)(1)=-0.125$
3. 두 기울기 모두 **음수**이므로 $w$와 $b$를 **키우면** 손실이 줄어든다. 실제로 출력 $a=0.5$가 정답 $y=1$보다 작으므로 $z$를 키워야 한다는 직관과 일치한다.

</div>

---
layout: prism
heading: "2-2-1 신경망: 순전파"
---

- 입력 2개, 은닉 노드 2개(시그모이드), 출력 노드 1개(활성화 없음), 제곱 오차 손실.
- 매개변수는 가중치 $w_0,\dots,w_5$와 바이어스 $b_0,b_1,b_2$로 모두 **9개**이다.

$$
\begin{aligned}
z_0 &= w_0 x_0 + w_2 x_1 + b_0, & a_0 &= \sigma(z_0)\\
z_1 &= w_1 x_0 + w_3 x_1 + b_1, & a_1 &= \sigma(z_1)\\
a_2 &= w_4 a_0 + w_5 a_1 + b_2, & L &= \tfrac{1}{2}(y - a_2)^2
\end{aligned}
$$

---
layout: prism
heading: "2-2-1 신경망: 역전파"
---

<div class="ex">

① 출력: $\dfrac{\partial L}{\partial a_2}=a_2-y$
&emsp;&emsp;② 출력층: $\dfrac{\partial L}{\partial w_4}=\dfrac{\partial L}{\partial a_2}\,a_0,\quad
\dfrac{\partial L}{\partial w_5}=\dfrac{\partial L}{\partial a_2}\,a_1,\quad
\dfrac{\partial L}{\partial b_2}=\dfrac{\partial L}{\partial a_2}$

③ 은닉 노드로 전달: $\dfrac{\partial L}{\partial z_0}=\dfrac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0),\qquad
\dfrac{\partial L}{\partial z_1}=\dfrac{\partial L}{\partial a_2}\,w_5\,a_1(1-a_1)$

④ 은닉층:

$$
\begin{aligned}
\frac{\partial L}{\partial w_0}&=\frac{\partial L}{\partial z_0}\,x_0, &
\frac{\partial L}{\partial w_2}&=\frac{\partial L}{\partial z_0}\,x_1, &
\frac{\partial L}{\partial b_0}&=\frac{\partial L}{\partial z_0}\\
\frac{\partial L}{\partial w_1}&=\frac{\partial L}{\partial z_1}\,x_0, &
\frac{\partial L}{\partial w_3}&=\frac{\partial L}{\partial z_1}\,x_1, &
\frac{\partial L}{\partial b_1}&=\frac{\partial L}{\partial z_1}
\end{aligned}
$$

**패턴**: 가중치의 기울기 = (그 가중치가 향하는 노드에 도착한 기울기) × (그 가중치를 타고 들어온 값)

</div>

---
layout: prism
heading: "Playground: 순전파 · 역전파 · 갱신"
---

<BackpropPlay />

---
layout: prism
heading: "예제 3-4 (5분)"
---

<div class="ex">

위 신경망에서 $x_0=1,\ x_1=2,\ y=1$이고, 순전파 결과가 $a_0=a_1=0.690$, $a_2=0.809$였다. 가중치는 $w_4=0.5$, $w_5=0.6$이다. 다음을 소수점 아래 셋째 자리까지 구하라.

1. $\dfrac{\partial L}{\partial a_2}$ 2. $\dfrac{\partial L}{\partial w_4}$ 3. $\dfrac{\partial L}{\partial z_0}$ 4. $\dfrac{\partial L}{\partial w_2}$

</div>

---
layout: prism
heading: "예제 3-4 · 풀이"
---

<div class="ex sol">

1. $\dfrac{\partial L}{\partial a_2}=a_2-y=0.809-1=-0.191$
2. $\dfrac{\partial L}{\partial w_4}=\dfrac{\partial L}{\partial a_2}\,a_0=(-0.191)(0.690)\approx-0.132$
3. $\dfrac{\partial L}{\partial z_0}=\dfrac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0)=(-0.191)(0.5)(0.690)(0.310)\approx-0.020$
4. $\dfrac{\partial L}{\partial w_2}=\dfrac{\partial L}{\partial z_0}\,x_1=(-0.020)(2)\approx-0.041$

(4번은 반올림 전의 값 $-0.02043$에 $2$를 곱한 결과이다.) Playground의 기본 설정이 바로 이 문제이므로, 각 단계의 값과 비교해 볼 수 있다.

</div>

---
layout: prism
heading: "실습: 역전파와 수치 미분 비교"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(x): return 1.0 / (1.0 + np.exp(-x))

x0, x1, y = 1.0, 2.0, 1.0

def forward(theta):
    """theta = [w0..w5, b0, b1, b2] -> 중간값과 손실"""
    w, b = theta[:6], theta[6:]
    a0 = sigmoid(w[0]*x0 + w[2]*x1 + b[0])
    a1 = sigmoid(w[1]*x0 + w[3]*x1 + b[1])
    a2 = w[4]*a0 + w[5]*a1 + b[2]
    L = 0.5 * (y - a2)**2
    return a0, a1, a2, L

def backward(theta):
    """역전파: 9개 매개변수에 대한 기울기"""
    w = theta[:6]
    a0, a1, a2, _ = forward(theta)
    d2  = a2 - y                       # (1) dL/da2
    dz0 = d2 * w[4] * a0 * (1 - a0)    # (3) dL/dz0
    dz1 = d2 * w[5] * a1 * (1 - a1)    #     dL/dz1
    return np.array([dz0*x0, dz1*x0, dz0*x1, dz1*x1,   # w0, w1, w2, w3
                     d2*a0, d2*a1,                     # w4, w5
                     dz0, dz1, d2])                    # b0, b1, b2

theta = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.1, -0.2, 0.05])
a0, a1, a2, L = forward(theta)
print(f"순전파: a0={a0:.4f}, a1={a1:.4f}, a2={a2:.4f}, L={L:.6f}\n")

analytic = backward(theta)
h = 1e-6
numeric = np.array([(forward(theta + h*e)[3] - forward(theta - h*e)[3]) / (2*h) for e in np.eye(9)])

names = ["w0", "w1", "w2", "w3", "w4", "w5", "b0", "b1", "b2"]
print("매개변수   역전파       수치 미분")
for n, g1, g2 in zip(names, analytic, numeric):
    print(f"  {n}     {g1: .6f}   {g2: .6f}")
print("\n최대 오차:", np.max(np.abs(analytic - numeric)))
```

</PyRunner>

---
layout: prism
heading: "왜 '역'방향인가"
---

- 수치 미분은 매개변수 하나마다 순전파를 두 번 한다. 매개변수가 $P$개면 순전파 $2P$번이다.
  - 예제 1-3의 작은 MLP만 해도 약 $22$만 번이다.
- 역전파는 **순전파 한 번 + 역방향 한 번**으로 모든 기울기를 얻는다.
- 비결은 **계산의 재사용**이다.
  - $\partial L/\partial a_2$는 한 번 계산해 9개 기울기 모두에 쓴다.
  - 출력 쪽에서부터 계산해야 앞에서 구한 값을 뒤에서 다시 쓸 수 있다.
- 행렬로 쓰면 층마다 같은 모양이다: $\ \dfrac{\partial L}{\partial \mathbf{W}_i}=\boldsymbol{\delta}_i\,\mathbf{a}_{i-1}^\top,\quad \boldsymbol{\delta}_{i-1}=\bigl(\mathbf{W}_i^\top\boldsymbol{\delta}_i\bigr)\odot\sigma'(\mathbf{z}_{i-1})$

---
layout: prism
heading: "목차"
---
<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">1. 퍼셉트론의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">2. 합성곱 신경망의 데이터 흐름</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#DBE3EA; font-weight:bold;">3. 역전파</span></p>
    <p style="margin: 1.6rem 0; font-size: 1.4rem;"><span style="color:#4a6fa5; font-weight:bold;">4. 경사하강법과 학습</span></p>
  </div>

</div>

---
layout: prism
heading: "경사하강법"
---

- 기울기 $\nabla L$은 함수가 **가장 빠르게 증가하는 방향**이다. 그 **반대 방향**으로 조금 움직인다.

$$
\mathbf{W}\leftarrow\mathbf{W}-\eta\,\frac{\partial L}{\partial\mathbf{W}},\qquad
\mathbf{b}\leftarrow\mathbf{b}-\eta\,\frac{\partial L}{\partial\mathbf{b}}
$$

- $\eta$는 [학습률(learning rate)]{.hl}로, 한 번에 얼마나 멀리 움직일지를 정한다.
  - 안개 낀 산에서 발밑 경사만 보고 내려가기: 기울기는 "어느 쪽이 내리막인가", 학습률은 "보폭"이다.
- 학습 한 번 = **순전파 → 역전파 → 갱신**

---
layout: prism
heading: "Playground: 경사하강법과 학습률"
---

<GdPlay />

---
layout: prism
heading: "예제 4-1 (4분)"
---

<div class="ex">

$f(w)=w^2$에 경사하강법을 적용한다. 시작점은 $w_0=4$이다.

1. $\eta=0.25$일 때 $w_1,\ w_2,\ w_3$을 구하라.
2. $\eta=1$일 때 $w_1,\ w_2$를 구하라.
3. $\eta=1.5$일 때 $w_1,\ w_2$를 구하라.
4. 이 함수에서 경사하강법이 수렴하는 $\eta$의 범위를 구하라.

</div>

---
layout: prism
heading: "예제 4-1 · 풀이"
---

<div class="ex sol">

$f'(w)=2w$이므로 갱신 규칙은 $w_{t+1}=w_t-\eta\cdot2w_t=(1-2\eta)\,w_t$이다. 즉 매번 $(1-2\eta)$를 곱하는 **등비수열**이다.

1. $\eta=0.25$: 공비 $0.5$ → $w_1=2,\ w_2=1,\ w_3=0.5$. 최솟값 $0$으로 수렴한다.
2. $\eta=1$: 공비 $-1$ → $w_1=-4,\ w_2=4$. 양쪽을 오가며 **진동**하고 가까워지지 않는다.
3. $\eta=1.5$: 공비 $-2$ → $w_1=-8,\ w_2=16$. 점점 멀어지며 **발산**한다.
4. 등비수열이 $0$으로 수렴하려면 $|1-2\eta|<1$이어야 하므로 $0<\eta<1$이다.

학습률이 클 때 발산하는 이유는 **골짜기 반대편으로 너무 멀리 건너뛰어** 처음보다 더 높은 곳에 도착하기 때문이다.

</div>

---
layout: prism
heading: "실습: 2-2-1 신경망 학습시키기"
---

<PyRunner side>

```python
import numpy as np

def sigmoid(x): return 1.0 / (1.0 + np.exp(-x))

x0, x1, y = 1.0, 2.0, 1.0

def loss_and_grad(theta):
    w = theta[:6]; b = theta[6:]
    # 순전파
    a0 = sigmoid(w[0]*x0 + w[2]*x1 + b[0])
    a1 = sigmoid(w[1]*x0 + w[3]*x1 + b[1])
    a2 = w[4]*a0 + w[5]*a1 + b[2]
    L = 0.5 * (y - a2)**2
    # 역전파
    d2  = a2 - y
    dz0 = d2 * w[4] * a0 * (1 - a0)
    dz1 = d2 * w[5] * a1 * (1 - a1)
    g = np.array([dz0*x0, dz1*x0, dz0*x1, dz1*x1, d2*a0, d2*a1, dz0, dz1, d2])
    return L, g

theta0 = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.1, -0.2, 0.05])

# (1) 학습률 0.5 로 6번 갱신
theta = theta0.copy()
for step in range(6):
    L, g = loss_and_grad(theta)
    print(f"갱신 {step}회 후 손실 = {L:.6f}")
    theta = theta - 0.5 * g                    # 갱신: 기울기의 반대 방향으로

# (2) 학습률에 따른 차이 (20번 갱신 후의 손실)
print()
for eta in [0.01, 0.5, 3.0]:
    theta = theta0.copy()
    for _ in range(20):
        L, g = loss_and_grad(theta)
        theta = theta - eta * g
    print(f"eta = {eta:>4} : 20회 갱신 후 손실 = {loss_and_grad(theta)[0]:.6f}")
```

</PyRunner>

---
layout: prism
heading: "분류를 위한 출력: 소프트맥스와 교차 엔트로피"
---

- 분류에서는 클래스마다 출력 노드를 두고, 그 값([로짓]{.hl})을 [소프트맥스(softmax)]{.hl}로 **확률**로 바꾼다.

$$
p_k=\frac{e^{z_k}}{\sum_{j=1}^{K}e^{z_j}}\qquad\qquad L=-\ln p_c\quad(c\text{는 정답 클래스})
$$

- $p_k>0$이고 $\sum_k p_k=1$이다. 가장 큰 로짓이 확률의 대부분을 가져간다.
- [교차 엔트로피(cross-entropy)]{.hl}: $p_c=1$이면 $L=0$, $p_c\to0$이면 $L\to\infty$. **확신을 가지고 틀릴수록** 크게 벌을 준다.
- 로짓에 대한 기울기는 **(예측한 확률) − (정답)** 이다: $\ \dfrac{\partial L}{\partial z_k}=p_k-y_k$

---
layout: prism
heading: "Playground: 소프트맥스와 교차 엔트로피"
---

<SoftmaxPlay />

---
layout: prism
heading: "예제 4-2 (4분)"
---

<div class="ex">

로짓이 $\mathbf{z}=[2,\ 1,\ 0]$이고 정답이 클래스 $0$이다. $e^2\approx7.389$, $e\approx2.718$, $\ln 0.665\approx-0.408$을 사용하라.

1. 소프트맥스 확률 $\mathbf{p}$를 구하라.
2. 교차 엔트로피 손실 $L$을 구하라.
3. 기울기 $\partial L/\partial\mathbf{z}$를 구하고, 각 로짓을 어느 방향으로 움직여야 하는지 설명하라.

</div>

---
layout: prism
heading: "예제 4-2 · 풀이"
---

<div class="ex sol">

1. $\sum_j e^{z_j}=7.389+2.718+1=11.107$이므로

   $$
   \mathbf{p}=\left[\frac{7.389}{11.107},\ \frac{2.718}{11.107},\ \frac{1}{11.107}\right]\approx[0.665,\ 0.245,\ 0.090]
   $$

2. $L=-\ln p_0=-\ln0.665\approx0.408$
3. $\mathbf{y}=[1,0,0]$이므로 $\dfrac{\partial L}{\partial\mathbf{z}}=\mathbf{p}-\mathbf{y}\approx[-0.335,\ 0.245,\ 0.090]$.

   경사하강법은 기울기의 반대 방향으로 움직이므로, 정답 클래스의 로짓 $z_0$는 **커지고** 나머지 $z_1,z_2$는 **작아진다**. 기울기의 합이 $0$인 것도 확인하자.

Playground의 기본값이 이 문제와 같다.

</div>

---
layout: prism
heading: "실습: 소프트맥스와 교차 엔트로피"
---

<PyRunner side>

```python
import numpy as np

def softmax(z):
    e = np.exp(z - np.max(z))          # 큰 값에서 넘침을 막기 위해 최댓값을 뺀다 (결과는 같다)
    return e / e.sum()

def cross_entropy(z, c):
    return -np.log(softmax(z)[c])

z = np.array([2.0, 1.0, 0.0])
c = 0                                  # 정답 클래스
p = softmax(z)
y = np.eye(3)[c]                       # 원-핫 벡터 [1, 0, 0]

print("확률 p        :", np.round(p, 4), " 합 =", round(float(p.sum()), 4))
print("손실 L        :", round(float(cross_entropy(z, c)), 4))
print("기울기 p - y  :", np.round(p - y, 4))

# 수치 미분으로 확인
h = 1e-6
numeric = np.array([(cross_entropy(z + h*e, c) - cross_entropy(z - h*e, c)) / (2*h) for e in np.eye(3)])
print("수치 미분     :", np.round(numeric, 4))
```

</PyRunner>

---
layout: prism
heading: "미니배치 확률적 경사하강법"
---

- 데이터가 $N$개이면 전체 손실과 기울기는 각 데이터의 **평균**이다: $\ \nabla L=\dfrac{1}{N}\sum_{n=1}^{N}\nabla L_n$

| 방식 | 갱신 한 번에 쓰는 데이터 | 특징 |
| --- | --- | --- |
| 배치 경사하강법 | 전체 $N$개 | 기울기가 정확하지만 갱신 한 번이 비싸다 |
| 확률적 경사하강법(SGD) | $1$개 | 갱신이 싸지만 기울기가 크게 흔들린다 |
| **미니배치 SGD** | $B$개 (보통 $16$–$256$) | 둘의 절충. 가장 널리 쓴다 |

- 미니배치의 평균 기울기는 전체 평균 기울기의 **추정값**이다(표본평균으로 모평균 추정).
- 전체 데이터를 한 바퀴 쓰는 것이 [에폭(epoch)]{.hl}이다. 한 에폭의 갱신 횟수는 $\lceil N/B\rceil$이다.

---
layout: prism
heading: "예제 4-3 (3분)"
---

<div class="ex">

학습 데이터가 $N=1{,}000$개이고 미니배치 크기가 $B=50$이다.

1. 한 에폭 동안 매개변수는 몇 번 갱신되는가?
2. $10$에폭을 학습하면 총 몇 번 갱신되는가?
3. 어떤 미니배치에서 데이터 $4$개의 $\partial L_n/\partial w$가 각각 $0.2,\ -0.6,\ 0.1,\ -0.5$였다. $\eta=0.5$, 현재 $w=1$일 때 갱신 후의 $w$를 구하라.

</div>

---
layout: prism
heading: "예제 4-3 · 풀이"
---

<div class="ex sol">

1. $1000/50=20$번
2. $20\times10=200$번
3. 평균 기울기는 $\dfrac{0.2-0.6+0.1-0.5}{4}=-0.2$이므로 $w\leftarrow1-0.5\times(-0.2)=1.1$

</div>

---
layout: prism
heading: "종합 실습: 코드와 식의 대응"
---

<div class="ex">

2차원 평면의 점이 **원 안쪽인지 바깥쪽인지** 분류한다. 구조는 입력 2 → 은닉 8 (ReLU) → 출력 2 (소프트맥스), 손실은 교차 엔트로피, 학습은 미니배치 SGD ($B=20$, $\eta=0.5$)이다.

| 코드 | 대응하는 식 |
| --- | --- |
| `Z1 = X @ W1.T + b1` | $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$ |
| `P = E / E.sum(...)` | $p_k=e^{z_k}/\sum_j e^{z_j}$ |
| `dZ2 = (P - yb) / len(idx)` | $\partial L/\partial z_k=p_k-y_k$, 배치 평균 |
| `dW2 = dZ2.T @ A1` | 도착한 기울기 × 들어온 값 |
| `dZ1 = (dZ2 @ W2) * (Z1 > 0)` | $\mathbf{W}^\top$로 되돌리고 ReLU의 국소 미분을 곱함 |
| `W2 -= eta * dW2` | $\mathbf{W}\leftarrow\mathbf{W}-\eta\,\partial L/\partial\mathbf{W}$ |

</div>

---
layout: prism
heading: "종합 실습: numpy만으로 신경망 학습시키기"
---

<PyRunner side>

```python
import numpy as np
rng = np.random.default_rng(0)

# ---- 1) 데이터: 원 안쪽(클래스 0) / 바깥쪽(클래스 1) ----
N = 200
X = rng.uniform(-1, 1, size=(N, 2))                 # N x 2
labels = (np.sum(X**2, axis=1) > 0.5).astype(int)   # 정답 클래스 번호
Y = np.eye(2)[labels]                               # 원-핫, N x 2

# ---- 2) 매개변수: 2 -> 8 -> 2 ----
W1 = rng.standard_normal((8, 2)) * 0.5; b1 = np.zeros(8)
W2 = rng.standard_normal((2, 8)) * 0.5; b2 = np.zeros(2)
print("매개변수 수:", W1.size + b1.size + W2.size + b2.size)

# ---- 3) 순전파 ----
def forward(X):
    Z1 = X @ W1.T + b1                              # B x 8
    A1 = np.maximum(0.0, Z1)                        # ReLU
    Z2 = A1 @ W2.T + b2                             # B x 2 (로짓)
    E = np.exp(Z2 - Z2.max(axis=1, keepdims=True))
    P = E / E.sum(axis=1, keepdims=True)            # 소프트맥스 (행마다)
    return Z1, A1, P

def evaluate():
    P = forward(X)[2]
    loss = -np.mean(np.log(P[np.arange(N), labels]))    # 평균 교차 엔트로피
    acc = np.mean(P.argmax(axis=1) == labels)           # 정확도
    return loss, acc

loss, acc = evaluate()
print(f"학습 전     : 손실 {loss:.4f}, 정확도 {acc:.1%}")

# ---- 4) 미니배치 SGD ----
eta, B = 0.5, 20
for epoch in range(1, 201):
    order = rng.permutation(N)                      # 데이터 순서 섞기
    for s in range(0, N, B):
        idx = order[s:s+B]
        xb, yb = X[idx], Y[idx]

        Z1, A1, P = forward(xb)                     # 순전파

        dZ2 = (P - yb) / len(idx)                   # 역전파: 출력층
        dW2 = dZ2.T @ A1
        db2 = dZ2.sum(axis=0)
        dZ1 = (dZ2 @ W2) * (Z1 > 0)                 # 역전파: 은닉층
        dW1 = dZ1.T @ xb
        db1 = dZ1.sum(axis=0)

        W2 -= eta * dW2; b2 -= eta * db2            # 갱신
        W1 -= eta * dW1; b1 -= eta * db1

    if epoch in (1, 5, 20, 50, 100, 200):
        loss, acc = evaluate()
        print(f"에폭 {epoch:>3}    : 손실 {loss:.4f}, 정확도 {acc:.1%}")
```

</PyRunner>

---
layout: prism
heading: "오늘의 정리"
---

<div class="ex">

1. **순전파**: 층 하나는 $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$이다. 합성곱 층은 커널과 창의 내적을 위치마다 반복한다.
2. **형상**: 완전연결층의 매개변수는 $n(m+1)$개, 합성곱 층은 $F(K\cdot K\cdot C_{\text{in}}+1)$개, 합성곱의 출력 크기는 $\lfloor(N+2P-K)/S\rfloor+1$이다.
3. **역전파**: 받은 기울기에 국소 미분을 곱해 출력에서 입력 쪽으로 전달한다.
4. **경사하강법**: $\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\eta\nabla L$. 학습률이 너무 작으면 느리고 너무 크면 발산한다.
5. **분류**: 소프트맥스로 확률을 만들고 교차 엔트로피로 손실을 잰다. 로짓에 대한 기울기는 $\mathbf{p}-\mathbf{y}$이다.
6. **미니배치 SGD**: 데이터를 작은 묶음으로 나누어 묶음의 평균 기울기로 갱신한다.

복습 문제와 자세한 설명은 [인터랙티브 노트](https://sswu-prism-lab.github.io/slides/notes/mathematics-for-artificial-intelligence-2027/lecture-13-interactive/)에 있다.

</div>

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
