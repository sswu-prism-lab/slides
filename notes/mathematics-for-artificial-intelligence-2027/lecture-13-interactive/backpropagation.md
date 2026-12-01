# 3. 역전파

> 🌐 [English version](../lecture-13-interactive-en/backpropagation) · 예상 소요 30분

> 지금까지는 값이 입력에서 출력으로 흐르는 순전파를 보았다. 이제 방향을 뒤집어, 출력의 오차가 각 매개변수에 얼마나 책임이 있는지를 **출력에서 입력 쪽으로** 계산해 나가는 역전파를 다룬다. 도구는 11주차의 연쇄법칙 하나뿐이다.

## 3.1 학습은 최적화 문제다

- 신경망을 학습시킨다는 것은, 입력에 대해 알맞은 출력이 나오도록 **매개변수(가중치와 바이어스)를 고쳐 나가는 것**이다.
- "얼마나 틀렸는가"를 수 하나로 나타낸 것이 **손실 함수**<span class="gloss">loss function</span>이다. 예를 들어 정답 $y$와 출력 $\hat{y}$에 대한 **제곱 오차**<span class="gloss">squared error</span>는 다음과 같다.

$$
L=\frac{1}{2}(y-\hat{y})^2
$$

- 데이터 $(\mathbf{x},y)$가 주어져 있을 때, 손실은 **매개변수의 함수**이다. 모든 가중치와 바이어스를 하나의 벡터 $\boldsymbol{\theta}$로 묶어 $L(\boldsymbol{\theta};\mathbf{x},y)$로 쓴다.
- 따라서 학습은 **$L$을 최소로 만드는 $\boldsymbol{\theta}$를 찾는 최적화 문제**이다. 이를 위해 필요한 것이 기울기 $\nabla L(\boldsymbol{\theta})$, 즉 매개변수 하나하나에 대한 편미분 $\partial L/\partial\theta_k$이다.

::: tip 편미분의 뜻
$\dfrac{\partial L}{\partial w}$는 "다른 것은 모두 그대로 두고 $w$만 아주 조금 키우면 손실이 얼마나 변하는가"이다. 이 값이 양수이면 $w$를 줄여야 손실이 줄고, 음수이면 $w$를 키워야 손실이 준다.
:::

**역전파**<span class="gloss">backpropagation</span>는 이 편미분들을 모든 매개변수에 대해 빠짐없이, 그리고 효율적으로 계산하는 알고리즘이다. 딥러닝 학습의 사실상 표준이며, 역전파가 없으면 신경망 훈련은 매우 느려지거나 불가능해진다.

## 3.2 연쇄법칙 복습

$y$가 $u$의 함수이고 $u$가 $x$의 함수이면

$$
\frac{\mathrm{d}y}{\mathrm{d}x}=\frac{\mathrm{d}y}{\mathrm{d}u}\cdot\frac{\mathrm{d}u}{\mathrm{d}x}
$$

신경망은 함수를 여러 겹 합성한 것이므로, 손실을 어떤 매개변수로 미분하려면 그 매개변수에서 손실까지 이어지는 길 위의 **미분을 차례로 곱하면** 된다.

## 3.3 계산 그래프

복잡한 식을 덧셈, 곱셈 같은 기본 연산의 그래프로 나타낸 것을 **계산 그래프**<span class="gloss">computation graph</span>라고 한다. 예를 들어 $f=(x+y)\cdot z$는 중간 변수 $q=x+y$를 두어 두 단계로 나눌 수 있다.

- **순전파**: 왼쪽에서 오른쪽으로 값을 계산한다. $q=x+y$, 그다음 $f=q\cdot z$.
- **역전파**: 오른쪽 끝의 $\partial f/\partial f=1$에서 출발해 왼쪽으로 기울기를 전달한다.

::: info 역전파의 규칙
각 노드는 오른쪽에서 **받은 기울기**에 자신의 **국소 미분**을 곱해 왼쪽으로 넘겨준다.

$$
\underbrace{\frac{\partial f}{\partial(\text{입력})}}_{\text{넘겨줄 기울기}}=\underbrace{\frac{\partial f}{\partial(\text{출력})}}_{\text{받은 기울기}}\times\underbrace{\frac{\partial(\text{출력})}{\partial(\text{입력})}}_{\text{국소 미분}}
$$

- **덧셈 노드** $q=x+y$: 국소 미분이 $1$이므로 받은 기울기를 그대로 양쪽에 넘긴다.
- **곱셈 노드** $f=q\cdot z$: $\partial f/\partial q=z$, $\partial f/\partial z=q$이므로 **상대편 입력값**을 곱해 넘긴다.
:::

<CompGraphPlay />

::: info ✏️ 예제 3-1 (3분)
$f=(x+y)\cdot z$에서 $x=2,\ y=3,\ z=-4$일 때 $f$의 값과 $\dfrac{\partial f}{\partial x},\ \dfrac{\partial f}{\partial y},\ \dfrac{\partial f}{\partial z}$를 구하라. (Playground의 기본값과 같으니, 먼저 손으로 풀고 확인하자.)
:::

::: details 풀이
순전파: $q=2+3=5$, $f=5\cdot(-4)=-20$.

역전파:

- $\dfrac{\partial f}{\partial q}=z=-4$, $\quad\dfrac{\partial f}{\partial z}=q=5$
- $\dfrac{\partial f}{\partial x}=\dfrac{\partial f}{\partial q}\cdot\dfrac{\partial q}{\partial x}=-4\cdot1=-4$, $\quad\dfrac{\partial f}{\partial y}=-4\cdot1=-4$

검산: $f=xz+yz$로 전개하면 $\partial f/\partial x=z=-4$, $\partial f/\partial z=x+y=5$로 일치한다.
:::

## 3.4 시그모이드의 도함수

역전파에서 활성화 함수 노드의 국소 미분이 필요하다. 시그모이드는 도함수가 자기 자신으로 간단히 표현된다.

::: info ✏️ 예제 3-2 (4분)
$\sigma(x)=\dfrac{1}{1+e^{-x}}$일 때 $\dfrac{\mathrm{d}}{\mathrm{d}x}\sigma(x)=\sigma(x)\bigl(1-\sigma(x)\bigr)$임을 보여라.
:::

::: details 풀이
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
:::

<PyRunner>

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

## 3.5 뉴런 하나의 역전파

가장 작은 신경망인 뉴런 하나로 전체 과정을 연습해 보자.

$$
x\ \xrightarrow{\ \times w,\ +b\ }\ z\ \xrightarrow{\ \sigma\ }\ a\ \xrightarrow{\ \frac12(y-a)^2\ }\ L
$$

연쇄법칙에 따라 손실에서 $w$까지 이어지는 길 위의 미분을 곱한다.

$$
\frac{\partial L}{\partial w}=\frac{\partial L}{\partial a}\cdot\frac{\partial a}{\partial z}\cdot\frac{\partial z}{\partial w}
=(a-y)\cdot a(1-a)\cdot x,
\qquad
\frac{\partial L}{\partial b}=(a-y)\cdot a(1-a)\cdot 1
$$

::: info ✏️ 예제 3-3 (5분)
$x=2,\ w=0.5,\ b=-1,\ y=1$이고 $a=\sigma(wx+b)$, $L=\frac12(y-a)^2$이다.

1. 순전파로 $z,\ a,\ L$을 구하라.
2. 역전파로 $\dfrac{\partial L}{\partial w}$와 $\dfrac{\partial L}{\partial b}$를 구하라.
3. 구한 기울기의 부호를 보고, 손실을 줄이려면 $w$와 $b$를 각각 키워야 하는지 줄여야 하는지 답하라.
:::

::: details 풀이
1. $z=0.5\cdot2-1=0$, $\ a=\sigma(0)=0.5$, $\ L=\frac12(1-0.5)^2=0.125$
2. 길 위의 미분을 하나씩 구한다.
   - $\dfrac{\partial L}{\partial a}=a-y=-0.5$
   - $\dfrac{\partial a}{\partial z}=a(1-a)=0.25$
   - $\dfrac{\partial z}{\partial w}=x=2$, $\ \dfrac{\partial z}{\partial b}=1$

   따라서 $\dfrac{\partial L}{\partial w}=(-0.5)(0.25)(2)=-0.25$, $\ \dfrac{\partial L}{\partial b}=(-0.5)(0.25)(1)=-0.125$
3. 두 기울기 모두 **음수**이므로 $w$와 $b$를 **키우면** 손실이 줄어든다. 실제로 출력 $a=0.5$가 정답 $y=1$보다 작으므로 $z$를 키워야 한다는 직관과 일치한다.
:::

## 3.6 2-2-1 신경망의 역전파

이제 입력 2개, 은닉 노드 2개, 출력 노드 1개인 신경망으로 넓혀 보자. 은닉층은 시그모이드를 쓰고, 출력 노드에는 활성화 함수를 쓰지 않으며, 손실은 제곱 오차이다. 매개변수는 가중치 $w_0,\dots,w_5$와 바이어스 $b_0,b_1,b_2$로 모두 **9개**이다.

**순전파**

$$
\begin{aligned}
z_0 &= w_0 x_0 + w_2 x_1 + b_0, & a_0 &= \sigma(z_0)\\
z_1 &= w_1 x_0 + w_3 x_1 + b_1, & a_1 &= \sigma(z_1)\\
a_2 &= w_4 a_0 + w_5 a_1 + b_2, & L &= \tfrac{1}{2}(y - a_2)^2
\end{aligned}
$$

**역전파** — 출력에서 출발해 입력 쪽으로 한 층씩 내려간다.

① 출력에 대한 기울기

$$
\frac{\partial L}{\partial a_2}=-(y-a_2)=a_2-y
$$

② 출력층의 매개변수 ($a_2=w_4a_0+w_5a_1+b_2$를 각각 미분)

$$
\frac{\partial L}{\partial w_4}=\frac{\partial L}{\partial a_2}\,a_0,\qquad
\frac{\partial L}{\partial w_5}=\frac{\partial L}{\partial a_2}\,a_1,\qquad
\frac{\partial L}{\partial b_2}=\frac{\partial L}{\partial a_2}
$$

③ 은닉 노드로 전달 (시그모이드의 국소 미분 $a(1-a)$를 곱한다)

$$
\frac{\partial L}{\partial z_0}=\frac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0),\qquad
\frac{\partial L}{\partial z_1}=\frac{\partial L}{\partial a_2}\,w_5\,a_1(1-a_1)
$$

④ 은닉층의 매개변수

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

::: tip 패턴 읽기
모든 가중치의 기울기는 **(그 가중치가 향하는 노드에 도착한 기울기) × (그 가중치를 타고 들어온 값)** 의 꼴이다. 바이어스는 "들어온 값"이 $1$인 가중치로 보면 된다.
:::

### Playground

아래에서 순전파 4단계와 역전파 6단계를 숫자와 함께 하나씩 따라가 보자. 역전파가 끝나면 학습률 $\eta$를 정해 매개변수를 한 번 갱신할 수 있다(갱신 규칙은 다음 장에서 자세히 다룬다).

<BackpropPlay />

::: tip 직접 해 보기
1. 단계 5에서 $\partial L/\partial a_2$의 **부호**를 보자. 출력 $a_2$가 정답 $y$보다 큰가, 작은가?
2. 단계 10까지 간 뒤 `θ ← θ − η∇L`을 누르고, 손실이 줄었는지 확인하자. 그다음 `초기 매개변수로`를 누르고 학습률을 $\eta=0.05$로 낮춰 다시 해 보자. 손실이 줄어드는 속도가 어떻게 달라지는가?
3. $x_0=0$으로 두면 $w_0$와 $w_1$의 기울기는 얼마가 되는가? 위의 식 ④로 이유를 설명해 보자.
:::

::: info ✏️ 예제 3-4 (5분)
위 신경망에서 $x_0=1,\ x_1=2,\ y=1$이고, 순전파 결과가 $a_0=a_1=0.690$, $a_2=0.809$였다. 가중치는 $w_4=0.5$, $w_5=0.6$이다. 다음을 소수점 아래 셋째 자리까지 구하라.

1. $\dfrac{\partial L}{\partial a_2}$ 2. $\dfrac{\partial L}{\partial w_4}$ 3. $\dfrac{\partial L}{\partial z_0}$ 4. $\dfrac{\partial L}{\partial w_2}$
:::

::: details 풀이
1. $\dfrac{\partial L}{\partial a_2}=a_2-y=0.809-1=-0.191$
2. $\dfrac{\partial L}{\partial w_4}=\dfrac{\partial L}{\partial a_2}\,a_0=(-0.191)(0.690)\approx-0.132$
3. $\dfrac{\partial L}{\partial z_0}=\dfrac{\partial L}{\partial a_2}\,w_4\,a_0(1-a_0)=(-0.191)(0.5)(0.690)(0.310)\approx-0.020$
4. $\dfrac{\partial L}{\partial w_2}=\dfrac{\partial L}{\partial z_0}\,x_1=(-0.020)(2)\approx-0.041$

(4번은 반올림 전의 값 $-0.02043$에 $2$를 곱한 결과이다.) Playground의 기본 설정이 바로 이 문제이므로, 각 단계의 값과 비교해 볼 수 있다.
:::

### numpy로 확인하기

역전파로 구한 기울기가 맞는지 확인하는 가장 확실한 방법은 **미분의 정의**로 직접 근사한 값과 비교하는 것이다. 매개변수 하나를 아주 조금($h$) 바꿔 손실의 변화를 재면 된다.

$$
\frac{\partial L}{\partial\theta_k}\approx\frac{L(\theta_k+h)-L(\theta_k-h)}{2h}
$$

<PyRunner>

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

## 3.7 왜 '역'방향인가

수치 미분으로도 기울기를 구할 수 있는데 왜 역전파를 쓰는가? **비용** 때문이다.

- 수치 미분은 매개변수 하나마다 순전파를 두 번씩 해야 한다. 매개변수가 $P$개면 순전파 $2P$번이다. 예제 1-3의 작은 MLP만 해도 약 $22$만 번이다.
- 역전파는 **순전파 한 번 + 역방향 한 번**으로 모든 기울기를 한꺼번에 얻는다.

비결은 **계산의 재사용**이다. 3.6절에서 $\partial L/\partial a_2$는 한 번만 계산해 9개 기울기 모두에 썼고, $\partial L/\partial z_0$는 $w_0,w_2,b_0$ 세 개에 함께 썼다. 출력 쪽에서부터 계산해야 이렇게 앞에서 구한 값을 뒤에서 다시 쓸 수 있다.

## 3.8 심화: 행렬로 쓰는 역전파

::: details 12주차의 행렬 미분과 연결하기 (선택)
3.6절의 식들은 행렬로 묶으면 층마다 같은 모양이 된다. 층 $i$의 가중합에 대한 기울기를 $\boldsymbol{\delta}_i=\partial L/\partial\mathbf{z}_i$ (열벡터)라고 하면

$$
\frac{\partial L}{\partial \mathbf{W}_i}=\boldsymbol{\delta}_i\,\mathbf{a}_{i-1}^\top,\qquad
\frac{\partial L}{\partial \mathbf{b}_i}=\boldsymbol{\delta}_i,\qquad
\boldsymbol{\delta}_{i-1}=\bigl(\mathbf{W}_i^\top\boldsymbol{\delta}_i\bigr)\odot\sigma'(\mathbf{z}_{i-1})
$$

여기서 $\odot$는 성분별 곱이다. 첫 번째 식은 "도착한 기울기 × 들어온 값"이라는 패턴을 외적으로 쓴 것이고, 세 번째 식은 순전파에서 $\mathbf{W}_i$를 곱했던 것을 역방향에서는 $\mathbf{W}_i^\top$를 곱해 되돌린다는 뜻이다. 형상을 확인해 보면 $\boldsymbol{\delta}_i\,\mathbf{a}_{i-1}^\top$는 $(n\times1)(1\times m)=n\times m$으로 $\mathbf{W}_i$와 같다.

2-2-1 신경망에 적용하면 $\mathbf{W}_1=\begin{bmatrix}w_0&w_2\\w_1&w_3\end{bmatrix}$, $\mathbf{W}_2=\begin{bmatrix}w_4&w_5\end{bmatrix}$이고, 위 세 식이 3.6절의 ①–④와 정확히 일치한다. 다음 장의 종합 실습 코드는 이 행렬 형태를 배치로 확장한 것이다.
:::

## 정리

- 학습은 손실 $L(\boldsymbol{\theta})$를 줄이는 최적화이고, 이를 위해 기울기 $\nabla L$이 필요하다.
- 역전파는 **받은 기울기 × 국소 미분**을 출력에서 입력 방향으로 반복하는 것이다. 연쇄법칙 그 자체이다.
- 시그모이드의 국소 미분은 $a(1-a)$이다.
- 가중치의 기울기는 **도착한 기울기 × 들어온 값**이다.
- 역전파는 중간 결과를 재사용하므로 순전파 한 번 정도의 비용으로 모든 기울기를 얻는다.

이전: [2. 합성곱 신경망의 데이터 흐름](./convolution) · 다음: [4. 경사하강법과 학습](./training)
