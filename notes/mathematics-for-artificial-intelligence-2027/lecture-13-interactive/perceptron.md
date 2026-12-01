# 1. 퍼셉트론의 데이터 흐름

> 🌐 [English version](../lecture-13-interactive-en/perceptron) · 예상 소요 30분

> 신경망의 가장 기본 단위인 뉴런 하나에서 출발해, 층 하나가 **행렬 곱 한 번**이라는 사실과, 여러 입력을 한꺼번에 흘려보내는 **배치**까지 다룬다.

## 1.1 신경망은 하나의 함수다

- 신경망은 입력을 받아 출력을 내놓는 **함수**이다. 입력 $\mathbf{x}$와 매개변수 $\boldsymbol{\theta}$가 정해지면 출력 $\hat{\mathbf{y}}=f(\mathbf{x};\boldsymbol{\theta})$가 하나로 정해진다.
- 이 함수는 단순한 함수(층)를 여러 번 **합성**한 것이다. 3주차에서 배운 합성함수 그대로이다.

$$
f = f_L \circ f_{L-1} \circ \cdots \circ f_1
$$

- 전통적인 신경망에서 입력은 수치들의 벡터, 즉 **특징 벡터**<span class="gloss">feature vector</span>이다. 학습에는 특징 벡터마다 정답(레이블)이 붙은 데이터셋을 쓴다.
- 입력에서 출력 방향으로 값을 계산해 나가는 과정을 **순전파**<span class="gloss">forward propagation</span>라고 한다.

## 1.2 뉴런 하나: 가중합과 활성화

뉴런 하나는 두 단계의 계산을 한다.

1. **가중합**: 입력 $x_1,\dots,x_m$에 가중치 $w_1,\dots,w_m$를 곱해 더하고 바이어스 $b$를 더한다. 9주차의 **내적**이다.
2. **활성화**: 그 결과에 비선형 함수 $\sigma$를 적용한다.

$$
z = \sum_{i=1}^{m} w_i x_i + b = \mathbf{w}^\top \mathbf{x} + b, \qquad a = \sigma(z)
$$

::: tip 직관
가중치는 "이 입력을 얼마나 중요하게 볼 것인가", 바이어스는 "얼마나 쉽게 켜질 것인가"를 정한다. 내적 $\mathbf{w}^\top\mathbf{x}$는 입력 $\mathbf{x}$가 가중치 벡터 $\mathbf{w}$와 같은 방향을 향할수록 커지므로, 뉴런 하나는 "입력이 내가 찾는 패턴과 얼마나 닮았는가"를 재는 장치로 볼 수 있다.
:::

<PyRunner>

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

## 1.3 층 하나: 행렬 곱 한 번

뉴런 $n$개가 같은 입력 $m$개를 받으면, 각 뉴런의 가중치 벡터를 **행으로 쌓아** $n\times m$ 행렬 $\mathbf{W}$로 만들 수 있다. 그러면 $n$번의 내적이 행렬 곱 한 번이 된다.

::: info 층 단위 순전파
층 $i-1$의 출력이 $m$개, 층 $i$의 노드가 $n$개일 때

$$
\mathbf{a}_i = \sigma(\mathbf{W}_i \mathbf{a}_{i-1} + \mathbf{b}_i),
\qquad \mathbf{W}_i \in \mathbb{R}^{n\times m},\ \ \mathbf{a}_{i-1}\in\mathbb{R}^{m},\ \ \mathbf{b}_i,\mathbf{a}_i\in\mathbb{R}^{n}
$$

$\sigma$는 벡터의 각 성분에 따로따로 적용한다.
:::

형상을 확인하는 습관이 중요하다. $(n\times m)$ 행렬에 $(m\times 1)$ 벡터를 곱하면 $(n\times 1)$이 된다. **안쪽 숫자 $m$이 서로 맞아야** 곱할 수 있고, 결과는 바깥쪽 숫자 $n$을 따른다.

::: info ✏️ 예제 1-1 (3분)
다음 층의 출력 $\mathbf{a}=\mathrm{ReLU}(\mathbf{W}\mathbf{x}+\mathbf{b})$를 구하라. 단, $\mathrm{ReLU}(z)=\max(0,z)$이다.

$$
\mathbf{W}=\begin{bmatrix}1&-2\\0&3\\2&1\end{bmatrix},\quad
\mathbf{b}=\begin{bmatrix}-1\\-1\\0\end{bmatrix},\quad
\mathbf{x}=\begin{bmatrix}2\\1\end{bmatrix}
$$
:::

::: details 풀이
$\mathbf{W}$는 $3\times 2$, $\mathbf{x}$는 $2\times 1$이므로 결과는 $3\times 1$이다.

$$
\mathbf{W}\mathbf{x}=\begin{bmatrix}1\cdot 2+(-2)\cdot 1\\0\cdot 2+3\cdot 1\\2\cdot 2+1\cdot 1\end{bmatrix}=\begin{bmatrix}0\\3\\5\end{bmatrix},
\qquad
\mathbf{z}=\mathbf{W}\mathbf{x}+\mathbf{b}=\begin{bmatrix}-1\\2\\5\end{bmatrix}
$$

ReLU는 음수를 $0$으로 바꾸므로 $\mathbf{a}=\begin{bmatrix}0&2&5\end{bmatrix}^\top$이다.
:::

<PyRunner>

```python
import numpy as np
rng = np.random.default_rng(0)

# 층 i 의 노드 n = 3개, 층 i-1 의 출력 m = 4개
n, m = 3, 4
W = rng.standard_normal((n, m))       # 가중치 행렬: n x m
b = rng.standard_normal((n, 1))       # 바이어스: n x 1
a_prev = rng.standard_normal((m, 1))  # 이전 층 출력: m x 1

z = W @ a_prev + b                    # n x 1
a = np.maximum(0.0, z)                # ReLU

print("W      :", W.shape)
print("a_prev :", a_prev.shape)
print("z      :", z.shape, "->", z.ravel().round(3))
print("a      :", a.shape, "->", a.ravel().round(3))
```

</PyRunner>

## 1.4 활성화 함수: 왜 비선형이어야 하는가

| 이름 | 식 | 출력 범위 | 주로 쓰는 곳 |
| --- | --- | --- | --- |
| ReLU | $\max(0, z)$ | $[0,\infty)$ | 층과 층 사이(은닉층) |
| 시그모이드 | $\dfrac{1}{1+e^{-z}}$ | $(0,1)$ | 이진 분류의 출력층 |
| tanh | $\dfrac{e^{z}-e^{-z}}{e^{z}+e^{-z}}$ | $(-1,1)$ | 은닉층 |

활성화 함수가 없으면 층을 아무리 쌓아도 소용이 없다. 다음 예제로 직접 확인해 보자.

::: info ✏️ 예제 1-2 (4분)
활성화 함수가 없는 두 층 $\mathbf{a}_1=\mathbf{W}_1\mathbf{x}+\mathbf{b}_1$, $\mathbf{a}_2=\mathbf{W}_2\mathbf{a}_1+\mathbf{b}_2$가 있다.

$$
\mathbf{W}_1=\begin{bmatrix}1&2\\0&1\end{bmatrix},\ \mathbf{b}_1=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\mathbf{W}_2=\begin{bmatrix}1&-1\end{bmatrix},\ \mathbf{b}_2=\begin{bmatrix}2\end{bmatrix}
$$

이 두 층을 합쳐 $\mathbf{a}_2=\mathbf{W}\mathbf{x}+\mathbf{b}$ 꼴의 **층 하나**로 쓸 때의 $\mathbf{W}$와 $\mathbf{b}$를 구하라.
:::

::: details 풀이
대입하여 전개하면

$$
\mathbf{a}_2=\mathbf{W}_2(\mathbf{W}_1\mathbf{x}+\mathbf{b}_1)+\mathbf{b}_2=(\mathbf{W}_2\mathbf{W}_1)\mathbf{x}+(\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2)
$$

$$
\mathbf{W}=\mathbf{W}_2\mathbf{W}_1=\begin{bmatrix}1\cdot1+(-1)\cdot0 & 1\cdot2+(-1)\cdot1\end{bmatrix}=\begin{bmatrix}1&1\end{bmatrix},\qquad
\mathbf{b}=\mathbf{W}_2\mathbf{b}_1+\mathbf{b}_2=1+2=3
$$

즉 **선형 층을 여러 개 쌓아도 결국 선형 층 하나와 같다.** 층 사이에 비선형 함수를 끼워 넣어야 비로소 층을 쌓는 의미가 생긴다.
:::

## 1.5 Playground: 순전파 따라가기

입력 2개, 은닉 노드 3개, 출력 노드 2개인 작은 **다층 퍼셉트론**<span class="gloss">multilayer perceptron; MLP</span>이다. 값이 층을 지나며 어떻게 바뀌는지 한 단계씩 확인해 보자.

<MlpFlow />

::: tip 직접 해 보기
1. 단계 1에서 멈추고 $z_1[0]$을 손으로 계산해 화면의 값과 비교해 보자.
2. 은닉층 활성화를 **ReLU**로 두고 $x_0$를 움직여 보자. 어떤 은닉 노드가 $0$으로 "꺼지는" 순간이 있는가?
3. 활성화를 **없음(항등)** 으로 바꾸면 출력이 입력에 대해 어떻게 변하는가? 예제 1-2의 결론과 연결해 보자.
:::

## 1.6 배치: 입력 여러 개를 한꺼번에

실제로는 입력을 하나씩 넣지 않고 여러 개를 묶어서 넣는다. 이 묶음을 **배치**<span class="gloss">batch</span>라고 한다.

- 입력 하나가 벡터 하나이므로, 입력 $B$개는 **행렬**로 표현하는 것이 자연스럽다. 관례적으로 **한 행이 입력 하나**가 되도록 쌓는다.

$$
\mathbf{X}=\begin{bmatrix}\text{— }\mathbf{x}^{(1)\top}\text{ —}\\ \vdots\\ \text{— }\mathbf{x}^{(B)\top}\text{ —}\end{bmatrix}\in\mathbb{R}^{B\times m}
$$

- 입력이 행벡터로 누워 있으므로, 가중치 행렬을 전치해서 **오른쪽**에 곱한다.

$$
\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top\in\mathbb{R}^{B\times n},\qquad \mathbf{A}=\sigma(\mathbf{Z})
$$

형상은 $(B\times m)(m\times n)=(B\times n)$이다. 결과의 $k$번째 행은 $k$번째 입력을 따로 넣어 계산한 것과 정확히 같다. 바이어스는 모든 행에 똑같이 더해진다(numpy의 브로드캐스팅).

<PyRunner>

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

## 1.7 형상과 매개변수 수 세기

입력 $m$개, 출력 $n$개인 층 하나의 매개변수 수는 다음과 같다.

$$
\underbrace{n\times m}_{\text{가중치}}+\underbrace{n}_{\text{바이어스}}=n(m+1)
$$

배치 크기 $B$는 **데이터의 형상**만 바꿀 뿐 매개변수 수와는 무관하다는 점에 유의하자.

::: info ✏️ 예제 1-3 (4분)
$28\times28$ 손글씨 숫자 이미지를 길이 $784$의 벡터로 펴서 넣는 MLP가 있다. 층의 크기는 $784\to128\to64\to10$이다.

1. 각 층의 가중치 행렬 $\mathbf{W}_1,\mathbf{W}_2,\mathbf{W}_3$의 형상을 쓰라.
2. 전체 매개변수 수를 구하라.
3. 이미지 $32$장을 배치로 넣었을 때, 입력 행렬과 최종 출력 행렬의 형상을 쓰라.
:::

::: details 풀이
1. $\mathbf{W}_1\in\mathbb{R}^{128\times784}$, $\mathbf{W}_2\in\mathbb{R}^{64\times128}$, $\mathbf{W}_3\in\mathbb{R}^{10\times64}$
2. 층별로 $n(m+1)$을 계산한다.
   - 층 1: $128\times(784+1)=100{,}480$
   - 층 2: $64\times(128+1)=8{,}256$
   - 층 3: $10\times(64+1)=650$
   - 합계: $100{,}480+8{,}256+650=109{,}386$
3. 입력 $\mathbf{X}\in\mathbb{R}^{32\times784}$, 출력 $\in\mathbb{R}^{32\times10}$. 중간 형상은 $32\times128\to32\times64$로 흐른다.
:::

<PyRunner>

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

## 정리

- 뉴런 하나는 **내적 + 바이어스 + 비선형 함수**이다.
- 층 하나는 $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$, 즉 행렬 곱 한 번과 성분별 함수 적용이다.
- 비선형 활성화가 없으면 여러 층이 층 하나로 합쳐진다.
- 배치는 입력을 행으로 쌓은 행렬이며, $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$로 한 번에 계산한다.
- 층 하나의 매개변수 수는 $n(m+1)$이다.

다음: [2. 합성곱 신경망의 데이터 흐름](./convolution)
