# 4. 경사하강법과 학습

> 🌐 [English version](../lecture-13-interactive-en/training) · 예상 소요 25분

> 역전파로 기울기를 구했다면, 남은 일은 그 기울기를 써서 매개변수를 고치는 것이다. 경사하강법의 갱신 규칙과 학습률의 역할을 살펴보고, 분류 문제에 쓰는 소프트맥스와 교차 엔트로피, 데이터를 나누어 쓰는 미니배치를 더해, 마지막에는 numpy만으로 작은 신경망을 처음부터 끝까지 학습시킨다.

## 4.1 경사하강법

11주차에서 배웠듯이 기울기 $\nabla L$은 함수가 **가장 빠르게 증가하는 방향**을 가리킨다. 손실을 줄이고 싶으므로 그 **반대 방향**으로 조금 움직인다. 이것이 **경사하강법**<span class="gloss">gradient descent</span>이다.

::: info 기본 경사하강법의 갱신 규칙
$$
\mathbf{W}\leftarrow\mathbf{W}-\eta\,\frac{\partial L}{\partial\mathbf{W}},\qquad
\mathbf{b}\leftarrow\mathbf{b}-\eta\,\frac{\partial L}{\partial\mathbf{b}}
$$

매개변수 전체를 $\boldsymbol{\theta}$로 묶으면 $\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\eta\,\nabla L(\boldsymbol{\theta})$이다. $\eta$는 **학습률**<span class="gloss">learning rate</span>로, 한 번에 얼마나 멀리 움직일지를 정한다.
:::

::: tip 직관
짙은 안개가 낀 산에서 가장 낮은 곳을 찾아 내려간다고 생각해 보자. 멀리는 보이지 않지만 발밑의 경사는 느낄 수 있다. 가장 가파른 내리막 쪽으로 한 걸음 옮기고, 그 자리에서 다시 경사를 재는 일을 반복한다. 기울기는 "어느 쪽이 내리막인가"를, 학습률은 "보폭"을 정한다.
:::

학습 한 번은 다음 세 단계의 반복이다.

1. **순전파**: 현재 매개변수로 출력과 손실을 계산한다.
2. **역전파**: 모든 매개변수에 대한 손실의 기울기를 계산한다.
3. **갱신**: 기울기의 반대 방향으로 매개변수를 조금 옮긴다.

## 4.2 학습률

학습률은 너무 작아도, 너무 커도 문제가 된다. 변수가 하나인 함수에서 직접 확인해 보자.

<GdPlay />

::: tip 직접 해 보기
함수 $f(w)=w^2$에서
1. $\eta=0.1$로 재생해 보자. 점이 최솟값 $w=0$에 다가가는 속도가 점점 느려지는 이유는 무엇인가?
2. $\eta=0.01$과 $\eta=0.5$를 각각 시도해 보자.
3. $\eta=1.0$과 $\eta=1.1$에서는 어떤 일이 일어나는가?

두 번째 함수로 바꿔서
4. 시작점을 $w_0=4$와 $w_0=-4$로 각각 두면 도착하는 곳이 같은가? 경사하강법은 **출발한 골짜기의 바닥**(극솟값)에 도착할 뿐, 전체에서 가장 낮은 곳(최솟값)을 보장하지 않는다.
:::

::: info ✏️ 예제 4-1 (4분)
$f(w)=w^2$에 경사하강법을 적용한다. 시작점은 $w_0=4$이다.

1. $\eta=0.25$일 때 $w_1,\ w_2,\ w_3$을 구하라.
2. $\eta=1$일 때 $w_1,\ w_2$를 구하라.
3. $\eta=1.5$일 때 $w_1,\ w_2$를 구하라.
4. 이 함수에서 경사하강법이 수렴하는 $\eta$의 범위를 구하라.
:::

::: details 풀이
$f'(w)=2w$이므로 갱신 규칙은 $w_{t+1}=w_t-\eta\cdot2w_t=(1-2\eta)\,w_t$이다. 즉 매번 $(1-2\eta)$를 곱하는 **등비수열**이다.

1. $\eta=0.25$: 공비 $0.5$ → $w_1=2,\ w_2=1,\ w_3=0.5$. 최솟값 $0$으로 수렴한다.
2. $\eta=1$: 공비 $-1$ → $w_1=-4,\ w_2=4$. 양쪽을 오가며 **진동**하고 가까워지지 않는다.
3. $\eta=1.5$: 공비 $-2$ → $w_1=-8,\ w_2=16$. 점점 멀어지며 **발산**한다.
4. 등비수열이 $0$으로 수렴하려면 $|1-2\eta|<1$이어야 하므로 $0<\eta<1$이다.

학습률이 클 때 발산하는 이유는 **골짜기 반대편으로 너무 멀리 건너뛰어** 처음보다 더 높은 곳에 도착하기 때문이다.
:::

### 2-2-1 신경망 학습시키기

앞 장의 신경망에 "순전파 → 역전파 → 갱신"을 반복 적용하고, 학습률에 따라 결과가 어떻게 달라지는지 본다.

<PyRunner>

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

## 4.3 분류를 위한 출력: 소프트맥스

지금까지의 출력은 실수 하나였다. "이 이미지는 $0$부터 $9$ 중 어느 숫자인가" 같은 **분류** 문제에서는 클래스마다 출력 노드를 하나씩 두고, 그 값들을 **확률**로 바꾼다.

출력층의 가중합 $z_1,\dots,z_K$(이를 **로짓**<span class="gloss">logit</span>이라 한다)를 확률로 바꾸는 함수가 **소프트맥스**<span class="gloss">softmax</span>이다.

$$
p_k=\frac{e^{z_k}}{\sum_{j=1}^{K}e^{z_j}}
$$

- 지수함수는 항상 양수이므로 $p_k>0$이고, 전체 합으로 나누었으므로 $\sum_k p_k=1$이다. 4주차에서 배운 **확률분포**의 조건을 만족한다.
- 지수함수는 큰 값을 훨씬 더 크게 만들므로, 가장 큰 로짓이 확률의 대부분을 가져간다.

## 4.4 교차 엔트로피 손실

정답 클래스를 $c$라고 하자. 신경망이 정답 클래스에 부여한 확률 $p_c$가 $1$에 가까울수록 좋다. 이것을 손실로 만든 것이 **교차 엔트로피**<span class="gloss">cross-entropy</span>이다.

$$
L=-\ln p_c
$$

- $p_c=1$이면 $L=0$이고, $p_c\to0$이면 $L\to\infty$이다. **확신을 가지고 틀릴수록** 크게 벌을 준다.
- 정답을 원-핫 벡터 $\mathbf{y}$($c$번째만 $1$, 나머지는 $0$)로 쓰면 $L=-\sum_k y_k\ln p_k$로도 쓸 수 있다.

<SoftmaxPlay />

::: info 소프트맥스 + 교차 엔트로피의 기울기
이 조합의 가장 큰 장점은 로짓에 대한 기울기가 매우 단순하다는 것이다.

$$
\frac{\partial L}{\partial z_k}=p_k-y_k
$$

즉 **(예측한 확률) − (정답)** 이다. 앞 장의 제곱 오차에서 $\partial L/\partial a_2=a_2-y$였던 것과 같은 모양이다.
:::

::: details 유도 (선택)
$p_c=e^{z_c}/\sum_j e^{z_j}$를 대입하면 $L=-z_c+\ln\sum_j e^{z_j}$이다. $z_k$로 편미분하면

$$
\frac{\partial L}{\partial z_k}=-\frac{\partial z_c}{\partial z_k}+\frac{e^{z_k}}{\sum_j e^{z_j}}=-y_k+p_k
$$

첫째 항은 $k=c$일 때만 $1$이므로 $y_k$와 같고, 둘째 항은 $\ln$의 미분과 연쇄법칙에서 나온다.
:::

::: info ✏️ 예제 4-2 (4분)
로짓이 $\mathbf{z}=[2,\ 1,\ 0]$이고 정답이 클래스 $0$이다. $e^2\approx7.389$, $e\approx2.718$, $\ln 0.665\approx-0.408$을 사용하라.

1. 소프트맥스 확률 $\mathbf{p}$를 구하라.
2. 교차 엔트로피 손실 $L$을 구하라.
3. 기울기 $\partial L/\partial\mathbf{z}$를 구하고, 각 로짓을 어느 방향으로 움직여야 하는지 설명하라.
:::

::: details 풀이
1. $\sum_j e^{z_j}=7.389+2.718+1=11.107$이므로

   $$
   \mathbf{p}=\left[\frac{7.389}{11.107},\ \frac{2.718}{11.107},\ \frac{1}{11.107}\right]\approx[0.665,\ 0.245,\ 0.090]
   $$

2. $L=-\ln p_0=-\ln0.665\approx0.408$
3. $\mathbf{y}=[1,0,0]$이므로 $\dfrac{\partial L}{\partial\mathbf{z}}=\mathbf{p}-\mathbf{y}\approx[-0.335,\ 0.245,\ 0.090]$.

   경사하강법은 기울기의 반대 방향으로 움직이므로, 정답 클래스의 로짓 $z_0$는 **커지고** 나머지 $z_1,z_2$는 **작아진다**. 기울기의 합이 $0$인 것도 확인하자.

Playground의 기본값이 이 문제와 같다.
:::

<PyRunner>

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

## 4.5 미니배치 확률적 경사하강법

지금까지는 데이터 하나에 대한 손실을 다뤘다. 데이터가 $N$개이면 전체 손실은 각 데이터 손실의 **평균**이고, 기울기도 평균이다.

$$
L(\boldsymbol{\theta})=\frac{1}{N}\sum_{n=1}^{N}L_n(\boldsymbol{\theta}),\qquad
\nabla L=\frac{1}{N}\sum_{n=1}^{N}\nabla L_n
$$

$N$이 수만, 수백만이면 갱신 한 번을 위해 모든 데이터를 다 보는 것은 너무 느리다. 그래서 데이터를 무작위로 섞어 작은 묶음으로 나누고, **묶음 하나의 평균 기울기**로 갱신한다.

| 방식 | 갱신 한 번에 쓰는 데이터 | 특징 |
| --- | --- | --- |
| 배치 경사하강법 | 전체 $N$개 | 기울기가 정확하지만 갱신 한 번이 비싸다 |
| 확률적 경사하강법<span class="gloss">SGD</span> | $1$개 | 갱신이 싸지만 기울기가 크게 흔들린다 |
| **미니배치 SGD** | $B$개 (보통 $16$–$256$) | 둘의 절충. 실제로 가장 널리 쓴다 |

- 미니배치의 평균 기울기는 전체 평균 기울기의 **추정값**이다. 6주차에서 배운 표본평균으로 모평균을 추정하는 것과 같은 원리이며, $B$가 클수록 추정이 안정적이다.
- 전체 데이터를 한 바퀴 다 쓰는 것을 **에폭**<span class="gloss">epoch</span>이라 한다. 한 에폭 동안의 갱신 횟수는 $\lceil N/B\rceil$이다.

::: info ✏️ 예제 4-3 (3분)
학습 데이터가 $N=1{,}000$개이고 미니배치 크기가 $B=50$이다.

1. 한 에폭 동안 매개변수는 몇 번 갱신되는가?
2. $10$에폭을 학습하면 총 몇 번 갱신되는가?
3. 어떤 미니배치에서 데이터 $4$개의 $\partial L_n/\partial w$가 각각 $0.2,\ -0.6,\ 0.1,\ -0.5$였다. $\eta=0.5$, 현재 $w=1$일 때 갱신 후의 $w$를 구하라.
:::

::: details 풀이
1. $1000/50=20$번
2. $20\times10=200$번
3. 평균 기울기는 $\dfrac{0.2-0.6+0.1-0.5}{4}=-0.2$이므로 $w\leftarrow1-0.5\times(-0.2)=1.1$
:::

## 4.6 종합 실습: numpy만으로 신경망 학습시키기

오늘 배운 모든 것을 하나의 코드로 모은다. 2차원 평면의 점이 **원 안쪽인지 바깥쪽인지** 분류하는 문제이다. 직선 하나로는 나눌 수 없으므로 은닉층이 필요하다.

- 구조: 입력 2 → 은닉 8 (ReLU) → 출력 2 (소프트맥스)
- 손실: 교차 엔트로피
- 학습: 미니배치 SGD ($B=20$, $\eta=0.5$)

코드의 각 줄이 앞에서 배운 식 중 어느 것에 해당하는지 대응시켜 보자.

| 코드 | 대응하는 식 | 배운 곳 |
| --- | --- | --- |
| `Z1 = X @ W1.T + b1` | $\mathbf{Z}=\mathbf{X}\mathbf{W}^\top+\mathbf{b}^\top$ | 1.6절 |
| `P = E / E.sum(...)` | $p_k=e^{z_k}/\sum_j e^{z_j}$ | 4.3절 |
| `dZ2 = (P - yb) / len(idx)` | $\partial L/\partial z_k=p_k-y_k$, 배치 평균 | 4.4절, 4.5절 |
| `dW2 = dZ2.T @ A1` | 도착한 기울기 × 들어온 값 | 3.6절, 3.8절 |
| `dZ1 = (dZ2 @ W2) * (Z1 > 0)` | $\mathbf{W}^\top$로 되돌리고 ReLU의 국소 미분을 곱함 | 3.8절 |
| `W2 -= eta * dW2` | $\mathbf{W}\leftarrow\mathbf{W}-\eta\,\partial L/\partial\mathbf{W}$ | 4.1절 |

ReLU의 국소 미분은 입력이 양수이면 $1$, 음수이면 $0$이므로 `(Z1 > 0)`을 곱하면 된다.

<PyRunner>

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

::: tip 더 해 볼 것
이 코드를 자신의 컴퓨터나 Colab에 옮겨 다음을 바꿔 보자. (1) 학습률 `eta`를 $0.01$, $5$로 바꾸면? (2) 배치 크기 `B`를 $1$, $200$으로 바꾸면? (3) 은닉 노드 수를 $2$로 줄이면 정확도가 어디까지 올라가는가? (4) ReLU 줄을 지워 활성화를 없애면? 예제 1-2의 결론을 떠올려 보자.
:::

## 오늘의 정리

1. **순전파**: 층 하나는 $\mathbf{a}_i=\sigma(\mathbf{W}_i\mathbf{a}_{i-1}+\mathbf{b}_i)$이다. 합성곱 층은 커널과 창의 내적을 위치마다 반복한다.
2. **형상**: 완전연결층의 매개변수는 $n(m+1)$개, 합성곱 층은 $F(K\cdot K\cdot C_{\text{in}}+1)$개이고, 합성곱의 출력 크기는 $\lfloor(N+2P-K)/S\rfloor+1$이다.
3. **역전파**: 받은 기울기에 국소 미분을 곱해 출력에서 입력 쪽으로 전달한다. 가중치의 기울기는 "도착한 기울기 × 들어온 값"이다.
4. **경사하강법**: $\boldsymbol{\theta}\leftarrow\boldsymbol{\theta}-\eta\nabla L$. 학습률이 너무 작으면 느리고 너무 크면 발산한다.
5. **분류**: 소프트맥스로 확률을 만들고 교차 엔트로피로 손실을 잰다. 로짓에 대한 기울기는 $\mathbf{p}-\mathbf{y}$이다.
6. **미니배치 SGD**: 데이터를 작은 묶음으로 나누어 묶음의 평균 기울기로 갱신한다.

## 복습 문제

수업 후에 스스로 풀어 볼 문제들이다.

::: info 복습 1 · 합성곱 층의 형상
$64\times64\times3$ 이미지에 $5\times5$ 커널 $16$개를 $P=2$, $S=1$로 적용한 뒤, $2\times2$ 보폭 $2$의 최대 풀링을 적용한다. (1) 합성곱 층의 출력 형상, (2) 합성곱 층의 매개변수 수, (3) 풀링 후의 형상을 구하라.
:::

::: details 풀이
1. $\lfloor(64+4-5)/1\rfloor+1=64$이므로 $64\times64\times16$
2. $16\times(5\cdot5\cdot3+1)=16\times76=1{,}216$
3. $\lfloor(64-2)/2\rfloor+1=32$이므로 $32\times32\times16$
:::

::: info 복습 2 · 꺼진 ReLU
뉴런 하나가 $a=\mathrm{ReLU}(wx+b)$, $L=\frac12(y-a)^2$로 주어진다. $x=3,\ w=-1,\ b=2,\ y=1$일 때 $\partial L/\partial w$를 구하고, 이 상태에서 경사하강법을 적용하면 어떤 일이 생기는지 설명하라.
:::

::: details 풀이
$z=-1\cdot3+2=-1<0$이므로 $a=0$, $L=0.5$이다. $\partial L/\partial a=a-y=-1$이지만 ReLU의 국소 미분이 $z<0$에서 $0$이므로

$$
\frac{\partial L}{\partial w}=(-1)\cdot0\cdot3=0,\qquad \frac{\partial L}{\partial b}=0
$$

손실이 $0$이 아닌데도 기울기가 $0$이어서 **매개변수가 전혀 갱신되지 않는다.** 이 입력에 대해서 이 뉴런은 학습할 수 없다. 이런 현상을 "죽은 ReLU"라고 부른다.
:::

::: info 복습 3 · 경사하강법
$f(w)=(w-3)^2$에 $w_0=0$, $\eta=0.25$로 경사하강법을 세 번 적용하여 $w_1,w_2,w_3$을 구하라.
:::

::: details 풀이
$f'(w)=2(w-3)$이므로 $w_{t+1}=w_t-0.5(w_t-3)$, 즉 매번 $3$까지의 거리가 절반이 된다.

$w_1=0-0.25\cdot(-6)=1.5$, $\quad w_2=1.5-0.25\cdot(-3)=2.25$, $\quad w_3=2.25-0.25\cdot(-1.5)=2.625$
:::

이전: [3. 역전파](./backpropagation) · [개요로 돌아가기](./)
