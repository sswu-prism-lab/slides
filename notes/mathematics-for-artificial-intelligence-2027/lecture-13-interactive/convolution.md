# 2. 합성곱 신경망의 데이터 흐름

> 🌐 [English version](../lecture-13-interactive-en/convolution) · 예상 소요 40분

> 이미지처럼 격자 구조를 가진 데이터를 다루는 합성곱 층을 살펴본다. 커널이 입력 위를 미끄러지며 계산하는 과정을 1차원에서 먼저 익히고, 2차원·다채널로 확장한 뒤, 풀링과 평탄화를 거쳐 퍼셉트론으로 이어지는 전체 흐름을 형상 중심으로 추적한다.

## 2.1 왜 합성곱인가

앞 장의 퍼셉트론은 이미지를 한 줄로 펴서 넣었다. 여기에는 두 가지 문제가 있다.

- **매개변수가 너무 많다.** $224\times224$ 컬러 이미지는 $224\times224\times3=150{,}528$개의 수이다. 이것을 노드 $1{,}000$개짜리 층에 완전히 연결하면 가중치만 약 $1.5$억 개가 필요하다.
- **공간 구조를 버린다.** 이미지를 한 줄로 펴면 "이 픽셀과 저 픽셀이 이웃이다"라는 정보가 사라진다.

**합성곱 신경망**<span class="gloss">convolutional neural network; CNN</span>은 작은 가중치 묶음 하나를 이미지의 **모든 위치에서 재사용**하여 두 문제를 함께 해결한다. 같은 패턴(예: 세로 경계선)은 이미지의 어디에 있든 같은 방식으로 찾으면 되기 때문이다.

## 2.2 이미지는 텐서다

- 회색조 이미지는 행렬 하나, 컬러 이미지는 행렬 3개(빛의 3원색 R, G, B)가 쌓인 3차원 텐서이다.
- 이미지 텐서는 일반적으로 $\mathbb{R}^{H\times W\times C}$로 표현한다. $H$는 높이, $W$는 너비, $C$는 **채널**<span class="gloss">channel</span> 수이다. 회색조는 $C=1$, 컬러는 $C=3$이다.

<PyRunner>

```python
import numpy as np

H, W = 4, 5
gray = np.zeros((H, W, 1))     # 회색조: C = 1
color = np.zeros((H, W, 3))    # 컬러:   C = 3

print("회색조 H x W x C :", gray.shape, "-> 저장된 수", gray.size, "개")
print("컬러   H x W x C :", color.shape, "-> 저장된 수", color.size, "개")
print("224 x 224 컬러 이미지의 수:", 224 * 224 * 3)
```

</PyRunner>

## 2.3 1차원 합성곱

### 정의

**합성곱**<span class="gloss">convolution</span>은 한 함수를 다른 함수 위에서 밀어 가며 겹치는 부분을 곱해 더하는 연산이다. 연속 함수 $f$, $g$에 대해서는 다음과 같이 정의한다.

$$
(f \star g)(t) \equiv \int_{-\infty}^{\infty} f(\tau)\, g(t-\tau)\, \mathrm{d}\tau
$$

기계학습에서는 이산 정의역을 다루므로 적분이 **합**으로 바뀐다. 입력 $x$ 위를 미끄러지는 작은 배열 $k$를 **커널**<span class="gloss">kernel</span> 또는 필터라고 부른다. 길이 $K$인 커널에 대해 출력의 $i$번째 값은 다음과 같다.

$$
y[i]=\sum_{j=0}^{K-1} x[i+j]\,k[j]
$$

즉 커널을 입력 위에 올려놓고, 겹친 칸끼리 곱해 모두 더한다. **창 안의 입력과 커널의 내적**이다. 그다음 커널을 한 칸 옮겨 같은 일을 반복한다.

::: warning 용어 주의
수학적 정의의 $g(t-\tau)$에는 커널을 **뒤집는** 과정이 들어 있다. 위 식처럼 뒤집지 않고 그대로 곱하는 연산의 정확한 이름은 교차상관<span class="gloss">cross-correlation</span>이다. 그러나 딥러닝에서는 커널 값 자체를 학습하므로 뒤집는지 여부가 중요하지 않고, 관례적으로 뒤집지 않는 연산을 "합성곱"이라고 부른다. 아래 Playground의 "커널 뒤집기"를 켜서 두 결과를 비교해 보자.
:::

### Playground

<Conv1dPlay />

::: tip 직접 해 보기
1. 패딩 $P=0$, 보폭 $S=1$에서 끝까지 재생하고 출력 길이가 입력보다 얼마나 줄었는지 확인하자.
2. $P=1$로 바꾸면 출력 길이가 어떻게 되는가?
3. 보폭을 $S=2$로 바꾸면 커널이 어떻게 움직이고 출력 길이는 어떻게 되는가?
4. 커널을 `1, 1, 1`로 바꾸면 출력은 무엇을 뜻하는가? `0, 1, 0`은?
:::

::: info ✏️ 예제 2-1 (4분)
입력 $x=[2,\ 6,\ 15,\ 31,\ 56,\ 27,\ 15,\ 0,\ -11]$과 커널 $k=[-1,\ 0,\ 1]$에 대해

1. 패딩 없이 계산한 결과를 구하라.
2. 양쪽에 $0$을 하나씩 덧붙인 뒤(영 패딩) 계산한 결과를 구하라.
:::

::: details 풀이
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
:::

<PyRunner>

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

## 2.4 패딩, 보폭, 출력 크기 공식

- **영 패딩**<span class="gloss">zero padding</span>: 합성곱을 하면 출력이 입력보다 작아진다. 크기를 유지하고 싶으면 입력 가장자리에 $0$을 덧댄다. 한쪽에 덧대는 칸 수를 $P$라고 한다.
- **보폭**<span class="gloss">stride</span>: 커널이 한 번에 움직이는 칸 수 $S$. 보폭이 크면 출력이 작아진다.

::: info 출력 크기 공식
입력 길이 $N$, 커널 크기 $K$, 패딩 $P$, 보폭 $S$일 때

$$
N_{\text{out}}=\left\lfloor\frac{N+2P-K}{S}\right\rfloor+1
$$

$\lfloor\cdot\rfloor$은 소수점 아래를 버리는 내림이다. 2차원에서는 높이와 너비에 각각 적용한다.
:::

공식은 외울 필요 없이 이렇게 읽으면 된다. 패딩을 붙인 입력의 길이는 $N+2P$이다. 커널을 맨 왼쪽에 놓고 나면 오른쪽으로 움직일 수 있는 여유가 $N+2P-K$칸 남는다. 한 번에 $S$칸씩 움직이므로 $\lfloor (N+2P-K)/S\rfloor$번 더 움직일 수 있고, 처음 위치 하나를 더해 $+1$이다.

::: info ✏️ 예제 2-2 (3분)
다음 각 경우의 출력 크기(한 변의 길이)를 구하라.

1. 입력 $32\times32$, 커널 $5\times5$, $P=2$, $S=1$
2. 입력 $32\times32$, 커널 $3\times3$, $P=0$, $S=2$
3. 입력 $28\times28$, 커널 $3\times3$, $P=1$, $S=2$
4. $S=1$일 때 크기 $K$(홀수)인 커널로 출력 크기를 입력과 같게 유지하려면 $P$는 얼마여야 하는가?
:::

::: details 풀이
1. $\lfloor(32+4-5)/1\rfloor+1=31+1=32$ → $32\times32$ (크기 유지)
2. $\lfloor(32+0-3)/2\rfloor+1=\lfloor14.5\rfloor+1=15$ → $15\times15$
3. $\lfloor(28+2-3)/2\rfloor+1=\lfloor13.5\rfloor+1=14$ → $14\times14$
4. $N+2P-K+1=N$에서 $P=\dfrac{K-1}{2}$. 예를 들어 $K=3$이면 $P=1$, $K=5$이면 $P=2$이다.
:::

## 2.5 2차원 합성곱

2차원에서도 원리는 같다. $K\times K$ 커널을 입력의 왼쪽 위에 올려놓고, 겹친 칸끼리 곱해 모두 더한 값을 출력의 한 칸에 적는다. 커널을 오른쪽으로, 끝에 닿으면 한 줄 아래로 옮겨 가며 반복한다.

$$
y[i,j]=\sum_{a=0}^{K-1}\sum_{b=0}^{K-1} x[\,iS+a,\ jS+b\,]\;k[a,b]
$$

<Window2dPlay mode="conv" />

::: tip 직접 해 보기
1. 입력 패턴 **세로 경계** + 커널 **세로 경계 검출**로 끝까지 재생해 보자. 출력의 어느 열에서 값이 큰가? 입력의 무엇과 대응하는가?
2. 커널만 **가로 경계 검출**로 바꾸면 출력이 어떻게 되는가? 그 이유는?
3. 입력 패턴을 **가로 경계**로 바꿔 2번과 비교해 보자.
4. $P=1$로 바꿔 출력 크기가 입력과 같아지는 것을 확인하고, $S=2$로 바꿔 출력이 얼마나 줄어드는지 공식으로 먼저 예측해 보자.
:::

::: info ✏️ 예제 2-3 (5분)
다음 $4\times4$ 입력에 $3\times3$ 커널을 패딩 없이 보폭 $1$로 적용한 결과를 구하라.

$$
x=\begin{bmatrix}1&2&0&1\\0&1&3&1\\2&1&0&0\\1&0&1&2\end{bmatrix},\qquad
k=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}
$$
:::

::: details 풀이
출력 크기는 $\lfloor(4-3)/1\rfloor+1=2$이므로 $2\times2$이다.

이 커널은 가운데 열이 $0$이므로, 창 안에서 **(왼쪽 열의 합) − (오른쪽 열의 합)** 만 계산하면 된다.

- $y[0,0]$: 창은 행 0–2, 열 0–2. 왼쪽 열 $1+0+2=3$, 오른쪽 열 $0+3+0=3$ → $3-3=0$
- $y[0,1]$: 창은 행 0–2, 열 1–3. 왼쪽 열 $2+1+1=4$, 오른쪽 열 $1+1+0=2$ → $4-2=2$
- $y[1,0]$: 창은 행 1–3, 열 0–2. 왼쪽 열 $0+2+1=3$, 오른쪽 열 $3+0+1=4$ → $3-4=-1$
- $y[1,1]$: 창은 행 1–3, 열 1–3. 왼쪽 열 $1+1+0=2$, 오른쪽 열 $1+0+2=3$ → $2-3=-1$

$$
y=\begin{bmatrix}0&2\\-1&-1\end{bmatrix}
$$
:::

<PyRunner>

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

## 2.6 채널이 여러 개일 때, 커널이 여러 개일 때

실제 합성곱 층은 두 가지가 더 일반화되어 있다.

- **입력 채널이 여러 개**: 입력이 $H\times W\times C_{\text{in}}$이면 커널도 같은 깊이를 가져 $K\times K\times C_{\text{in}}$이 된다. 창 안의 **모든 채널**에 걸쳐 곱해 더하므로, 커널 하나가 내놓는 출력은 여전히 2차원 행렬 한 장이다.
- **커널이 여러 개**: 커널을 $F$개 쓰면 출력 행렬이 $F$장 나오고, 이것을 쌓으면 출력 채널 수는 $C_{\text{out}}=F$가 된다. 커널마다 서로 다른 패턴을 검출한다.

$$
y[i,j,f]=\sum_{c=0}^{C_{\text{in}}-1}\ \sum_{a=0}^{K-1}\sum_{b=0}^{K-1} x[\,iS+a,\ jS+b,\ c\,]\;k_f[a,b,c]\;+\;b_f
$$

::: info 합성곱 층의 형상과 매개변수 수
$$
\underbrace{H\times W\times C_{\text{in}}}_{\text{입력}}\ \longrightarrow\ \underbrace{H_{\text{out}}\times W_{\text{out}}\times F}_{\text{출력}},
\qquad
\text{매개변수 수}=F\,(K\cdot K\cdot C_{\text{in}}+1)
$$

괄호 안의 $+1$은 커널마다 하나씩 있는 바이어스이다. 매개변수 수가 **입력 이미지의 크기 $H$, $W$와 무관**하다는 점이 핵심이다.
:::

2.1절의 예와 비교하면, $224\times224\times3$ 이미지에 $3\times3$ 커널 $64$개를 쓰는 합성곱 층의 매개변수는 $64\times(3\cdot3\cdot3+1)=1{,}792$개뿐이다.

<PyRunner>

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

## 2.7 풀링

**풀링**<span class="gloss">pooling</span>은 채널 수는 그대로 두고 높이와 너비를 줄이는 연산이다. 창 안의 값들을 대푯값 하나로 요약한다.

- **최대 풀링**<span class="gloss">max pooling</span>: 창 안의 최댓값을 취한다. "이 근처에 그 패턴이 있었는가"만 남긴다.
- **평균 풀링**<span class="gloss">average pooling</span>: 창 안의 평균을 취한다.
- 풀링에도 창 크기와 보폭이 있으며, 출력 크기는 2.4절의 공식($P=0$)을 그대로 쓴다. 가장 흔한 설정은 $2\times2$ 창, 보폭 $2$로, 높이와 너비가 절반이 된다.
- 풀링에는 **학습할 매개변수가 없다.** 또한 정보를 버리는 연산이므로 상황에 맞게 써야 한다.

<Window2dPlay mode="pool" />

::: info ✏️ 예제 2-4 (3분)
다음 $4\times4$ 입력에 $2\times2$ 창, 보폭 $2$로 최대 풀링과 평균 풀링을 각각 적용하라.

$$
\begin{bmatrix}1&3&2&4\\5&6&1&2\\7&8&3&0\\1&2&4&9\end{bmatrix}
$$
:::

::: details 풀이
입력을 네 개의 $2\times2$ 구역으로 나눈다.

$$
\left[\begin{array}{cc|cc}1&3&2&4\\5&6&1&2\\\hline 7&8&3&0\\1&2&4&9\end{array}\right]
$$

- 최대 풀링: 각 구역의 최댓값 → $\begin{bmatrix}6&4\\8&9\end{bmatrix}$
- 평균 풀링: 각 구역의 평균 → $\begin{bmatrix}15/4&9/4\\18/4&16/4\end{bmatrix}=\begin{bmatrix}3.75&2.25\\4.5&4\end{bmatrix}$
:::

<PyRunner>

```python
import numpy as np

def pool2d(x, size=2, stride=2, op=np.max):
    H_out = (x.shape[0] - size) // stride + 1
    W_out = (x.shape[1] - size) // stride + 1
    y = np.zeros((H_out, W_out))
    for i in range(H_out):
        for j in range(W_out):
            y[i, j] = op(x[i*stride : i*stride+size, j*stride : j*stride+size])
    return y

img = np.array([[1, 3, 2, 4],
                [5, 6, 1, 2],
                [7, 8, 3, 0],
                [1, 2, 4, 9]], dtype=float)

print("최대 풀링:\n", pool2d(img, op=np.max))
print("평균 풀링:\n", pool2d(img, op=np.mean))
print("창 3, 보폭 1 최대 풀링:\n", pool2d(img, size=3, stride=1))
```

</PyRunner>

## 2.8 평탄화, 그리고 전체 흐름

합성곱과 풀링을 몇 번 반복하면 높이와 너비는 줄고 채널 수는 늘어난다. 마지막에는 텐서를 한 줄로 펴는 **평탄화**<span class="gloss">flattening</span>를 한 뒤, 1장의 퍼셉트론(완전연결층)에 넣어 최종 결정을 내린다. $H\times W\times C$ 텐서를 평탄화하면 길이 $H\cdot W\cdot C$인 벡터가 된다.

$$
\text{이미지}\ \to\ [\text{합성곱}\to\text{활성화}\to\text{풀링}]\times\text{여러 번}\ \to\ \text{평탄화}\ \to\ \text{퍼셉트론}\ \to\ \text{출력}
$$

::: info ✏️ 예제 2-5 (5분)
$28\times28\times1$ 회색조 이미지가 다음 층들을 순서대로 통과한다. 각 층을 지난 뒤의 **형상**과 각 층의 **매개변수 수**를 구하라.

1. 합성곱: $3\times3$ 커널 $8$개, $P=1$, $S=1$
2. 최대 풀링: $2\times2$, 보폭 $2$
3. 합성곱: $3\times3$ 커널 $16$개, $P=0$, $S=1$
4. 최대 풀링: $2\times2$, 보폭 $2$
5. 평탄화
6. 완전연결층: 출력 $10$개
:::

::: details 풀이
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
:::

아래 코드는 이 예제의 신경망을 numpy만으로 구현해 실제로 데이터를 흘려보낸다. 가중치는 무작위이므로 출력값 자체에는 의미가 없지만, **형상이 예제의 표와 일치하는지** 확인할 수 있다.

<PyRunner>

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

## 정리

- 합성곱은 **커널과 창 안 입력의 내적**을 위치를 옮겨 가며 반복하는 연산이다. 같은 커널을 모든 위치에서 재사용한다.
- 출력 크기는 $\lfloor (N+2P-K)/S\rfloor+1$이다.
- 합성곱 층의 매개변수 수는 $F(K\cdot K\cdot C_{\text{in}}+1)$로, 입력 이미지의 크기와 무관하다.
- 풀링은 매개변수 없이 높이와 너비를 줄인다.
- 마지막에 평탄화하여 퍼셉트론으로 넘긴다.

이전: [1. 퍼셉트론의 데이터 흐름](./perceptron) · 다음: [3. 역전파](./backpropagation)
