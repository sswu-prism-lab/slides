# 11 · 예제로부터의 학습

> 🌐 [English notes](../lecture-notes-en/chapter-11) · 슬라이드: [W11 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-11/) · [W11 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-11-ko/) · 교재 19.1–19.4절, 19.6절

> 지도 학습은 레이블이 붙은 예제에서 알려지지 않은 함수를 근사하는 가설을 찾는다. 결정 트리는 정보 이득이 큰 속성부터 검사하며 자라고, 선형 모델은 손실을 줄이는 방향으로 가중치를 조금씩 옮긴다. 어느 모델이든 목표는 훈련 집합이 아니라 새 예제에서 잘 맞는 것이다.

## 11.1 학습의 형태

에이전트가 세계를 관찰해서 성능을 높인다면 **학습**하고 있는 것이다. 설계자가 모든 상황을 예상할 수 없고, 세계가 변하고, 프로그램을 어떻게 써야 할지 모르는 경우가 많기 때문에 학습이 필요하다.

| 종류 | 에이전트가 받는 것 | 예 |
| --- | --- | --- |
| **지도 학습**<span class="gloss">supervised learning</span> | 올바른 출력(레이블)이 붙은 입력–출력 쌍 | "고양이" 또는 "개"로 표시된 사진 |
| **비지도 학습**<span class="gloss">unsupervised learning</span> | 레이블 없이 입력만 | 고객을 군집으로 묶기 |
| **강화학습**<span class="gloss">reinforcement learning</span> | 행동 뒤의 보상과 벌 | 게임의 승패 (13장) |

### 지도 학습

$N$개의 예제 $(x_1, y_1), \ldots, (x_N, y_N)$으로 이루어진 **훈련 집합**<span class="gloss">training set</span>이 주어지고, 각 $y_j = f(x_j)$는 알려지지 않은 함수 $f$에서 나왔다. $f$를 근사하는 함수 $h$를 찾는다.

- $h$는 **가설**<span class="gloss">hypothesis</span>이며 **가설 공간**<span class="gloss">hypothesis space</span> $\mathcal{H}$에서 고른다.
- **분류**<span class="gloss">classification</span>는 출력이 유한한 값 중 하나이고, **회귀**<span class="gloss">regression</span>는 출력이 수이다.
- 가설은 **일반화**<span class="gloss">generalization</span>할 때 좋은 것이다. 본 적 없는 예제의 출력을 예측해야 하며, 이것은 별도의 **시험 집합**<span class="gloss">test set</span>에서 측정한다.
- **오컴의 면도날**<span class="gloss">Ockham's razor</span>: 데이터와 일치하는 가장 단순한 가설을 고른다. 가설 공간이 클수록 더 많은 함수를 맞출 수 있지만 잡음까지 맞추기도 쉬워진다.

## 11.2 결정 트리

문제: 학생이 다음 퀴즈를 통과할까? 지난 학생 12명의 기록이 훈련 집합이다.

| # | 공부 시간 | 출석 | 숙면 | 커피 | 통과 |
| --- | --- | --- | --- | --- | --- |
| 1 | 많음 | 예 | 예 | 아니오 | 예 |
| 2 | 많음 | 아니오 | 예 | 예 | 예 |
| 3 | 많음 | 예 | 아니오 | 예 | 예 |
| 4 | 많음 | 아니오 | 아니오 | 아니오 | 예 |
| 5 | 보통 | 예 | 예 | 예 | 예 |
| 6 | 보통 | 예 | 아니오 | 아니오 | 예 |
| 7 | 보통 | 아니오 | 예 | 아니오 | 아니오 |
| 8 | 보통 | 아니오 | 아니오 | 예 | 아니오 |
| 9 | 적음 | 예 | 예 | 아니오 | 아니오 |
| 10 | 적음 | 아니오 | 예 | 예 | 아니오 |
| 11 | 적음 | 예 | 아니오 | 예 | 아니오 |
| 12 | 적음 | 아니오 | 아니오 | 아니오 | 아니오 |

**결정 트리**<span class="gloss">decision tree</span>는 속성을 차례로 검사해서 결정에 이른다. 내부 노드는 속성 하나에 대한 검사, 가지는 그 속성의 값, 잎은 출력이다. 루트에서 잎까지의 경로 하나가 "만약 ~이면" 규칙 하나이므로 사람이 읽을 수 있다.

### 결정 트리의 학습

가장 작은 트리를 찾는 것은 계산상 어려우므로 탐욕적으로 만든다. 예제를 가장 잘 나누는 속성을 골라 검사하고, 값마다 생기는 부분집합에 대해 재귀적으로 반복한다.

- 남은 예제가 모두 같은 출력이면 그 출력을 잎으로 한다.
- 예제가 없으면 부모 노드의 다수 출력을 쓴다.
- 속성이 남지 않았는데 출력이 섞여 있으면(잡음) 다수 출력을 쓴다.
- 그 밖에는 가장 좋은 속성을 골라 계속 나눈다.

이 데이터에서 학습된 트리는 다음과 같다. 12개의 예제를 모두 맞히고, 숙면과 커피는 쓰지 않는다.

- 공부 시간 = 많음 → 통과
- 공부 시간 = 적음 → 실패
- 공부 시간 = 보통 → 출석 = 예이면 통과, 아니오이면 실패

### 엔트로피와 정보 이득

좋은 속성은 예제를 가능한 한 순수한 부분집합으로 나눈다. **엔트로피**<span class="gloss">entropy</span>는 불확실성을 비트 단위로 잰다. 확률 $q$로 참인 부울 변수에 대해

$$
B(q) = -\big(q \log_2 q + (1 - q) \log_2 (1 - q)\big), \qquad B(0.5) = 1, \quad B(0) = B(1) = 0, \quad B(2/3) = 0.918
$$

속성 $A$를 검사하면 부분집합들의 엔트로피의 가중 평균인 **나머지**가 남는다. **정보 이득**<span class="gloss">information gain</span>은 엔트로피가 줄어든 양이다.

$$
\textit{Gain}(A) = B\Big(\frac{p}{p + n}\Big) - \sum_{k} \frac{p_k + n_k}{p + n}\, B\Big(\frac{p_k}{p_k + n_k}\Big)
$$

| 속성 | 부분집합 (통과, 실패) | 나머지 | 이득 |
| --- | --- | --- | --- |
| 공부 시간 | 적음 (0, 4), 보통 (2, 2), 많음 (4, 0) | $\frac{4}{12} \times 0 + \frac{4}{12} \times 1 + \frac{4}{12} \times 0 = 0.333$ | 0.667 |
| 출석 | 예 (4, 2), 아니오 (2, 4) | $\frac{6}{12} \times 0.918 + \frac{6}{12} \times 0.918 = 0.918$ | 0.082 |
| 숙면 | 예 (3, 3), 아니오 (3, 3) | 1 | 0 |
| 커피 | 예 (3, 3), 아니오 (3, 3) | 1 | 0 |

알고리즘은 이득이 가장 큰 공부 시간을 루트로 고른다.

::: info 연습 · 손으로 하는 정보 이득
1. 루트에서 속성 "출석"의 정보 이득을 구하라.
2. 공부 시간이 "보통"인 예제 4개(5~8번)에서 출석, 숙면, 커피의 이득을 구하라. 어느 속성을 고르는가?
3. 완성된 트리로 (보통, 출석함, 잠을 못 잠, 커피 마심)과 (적음, 출석함, 잘 잠, 커피 안 마심)인 학생을 분류하라.
:::

::: details 풀이 및 해설
1. 출석 = 예: 통과 4, 실패 2. 출석 = 아니오: 통과 2, 실패 4. $\textit{Gain} = 1 - (\frac{6}{12} \times 0.918 + \frac{6}{12} \times 0.918) = 0.082$.
2. 부분집합의 엔트로피는 1비트이다. 출석은 예 (2, 0), 아니오 (0, 2)로 나누므로 이득 1. 숙면과 커피는 (1, 1), (1, 1)로 나누므로 이득 0. 출석을 고른다.
3. 첫째 학생은 통과, 둘째 학생은 실패이다. 숙면과 커피는 보지 않는다.

같은 속성이 루트에서는 거의 쓸모없고(0.082) 부분집합에서는 결정적일 수 있다(1). 정보 이득은 언제나 그 노드에 도달한 예제로 잰다.
:::

## 11.3 과적합과 가지치기

9번 학생이 실수로 "통과"로 표시되었다고 하자. 알고리즘은 이 예제 하나를 맞추려고 "적음" 아래에 출석과 숙면을 검사하는 새 가지를 키운다. 트리는 다시 훈련 집합에서 완벽해지고, 새 학생에 대해서는 더 나빠진다.

- **과적합**<span class="gloss">overfitting</span>은 가설이 일반적으로는 성립하지 않는 훈련 집합의 특이한 점까지 맞추는 것이다. 속성이 많고 가설 공간이 클수록 일어나기 쉽고, 훈련 예제가 많을수록 덜 일어난다.
- **가지치기**<span class="gloss">pruning</span>: 트리를 끝까지 키운 뒤, 아래에 잎만 있는 검사 노드가 우연보다 분명히 낫지 않으면(통계적 유의성 검정) 다수 출력의 잎으로 바꾼다.
- 대안은 일찍 멈추는 것이다(깊이 제한, 잎마다 최소 예제 수). 이런 한도는 초매개변수이며 검증 집합으로 고른다.
- 트리 하나는 읽기 쉽고 빠르지만 불안정하다. 데이터가 조금만 바뀌어도 완전히 달라질 수 있다.

::: tip 실습 · 결정 트리 학습
엔트로피와 정보 이득을 계산하고, 재귀적으로 트리를 학습해서 출력합니다.
:::

<PyRunner>

```python
from math import log2
from collections import Counter
attributes = ["Hours", "Attended", "Slept", "Coffee"]
data = [("high", "yes", "yes", "no", "pass"), ("high", "no", "yes", "yes", "pass"), ("high", "yes", "no", "yes", "pass"),
        ("high", "no", "no", "no", "pass"), ("med", "yes", "yes", "yes", "pass"), ("med", "yes", "no", "no", "pass"),
        ("med", "no", "yes", "no", "fail"), ("med", "no", "no", "yes", "fail"), ("low", "yes", "yes", "no", "fail"),
        ("low", "no", "yes", "yes", "fail"), ("low", "yes", "no", "yes", "fail"), ("low", "no", "no", "no", "fail")]
def entropy(examples):
    counts = Counter(e[-1] for e in examples)
    return -sum(c / len(examples) * log2(c / len(examples)) for c in counts.values())
def gain(examples, i):                                      # i번 속성의 정보 이득
    remainder = 0.0
    for value, count in Counter(e[i] for e in examples).items():
        remainder += count / len(examples) * entropy([e for e in examples if e[i] == value])
    return entropy(examples) - remainder
def learn(examples, available, parent_majority=None):
    if not examples:
        return parent_majority
    majority = Counter(e[-1] for e in examples).most_common(1)[0][0]
    if len({e[-1] for e in examples}) == 1 or not available:
        return majority
    best = max(available, key=lambda i: gain(examples, i))  # 이득이 가장 큰 속성
    rest = [i for i in available if i != best]
    values = sorted({e[best] for e in data})
    return (best, {v: learn([e for e in examples if e[best] == v], rest, majority) for v in values})
def show(tree, indent="  "):
    if isinstance(tree, str):
        print(indent + "-> " + tree); return
    for value, subtree in tree[1].items():
        print(f"{indent}{attributes[tree[0]]} = {value}"); show(subtree, indent + "    ")
for i, name in enumerate(attributes):
    print(f"gain({name}) = {gain(data, i):.3f}")
show(learn(data, [0, 1, 2, 3]))
```

</PyRunner>

## 11.4 모델 선택

잡음이 섞인 곡선에서 나온 훈련 점 10개에 1차에서 9차까지의 다항식을 맞추고, 훈련 점과 다른 점 10개에서 평균 제곱 오차를 잰다.

| 차수 | 1 | 2 | 3 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- | --- |
| 훈련 오차 | 0.328 | 0.322 | 0.040 | 0.030 | 0.024 | 0.000 |
| 새 점에서의 오차 | 0.208 | 0.217 | 0.015 | 0.027 | 0.055 | 0.510 |

- 훈련 오차는 모델이 복잡해질수록 언제나 내려간다.
- 새 점에서의 오차는 내려가다가 다시 올라간다. 1차나 2차는 **과소적합**<span class="gloss">underfitting</span>(너무 단순함), 9차는 과적합(잡음을 따라감)이다.
- **모델 선택**<span class="gloss">model selection</span>은 새 데이터에서의 오차가 가장 작아지도록 가설 공간의 복잡도를 고르는 일이다. 훈련 오차는 이 선택에 쓸 수 없다.

### 검증과 교차 검증

| 집합 | 쓰는 곳 | 횟수 |
| --- | --- | --- |
| 훈련 집합 | 후보 모델 각각의 매개변수 맞추기 | 여러 번 |
| **검증 집합**<span class="gloss">validation set</span> | 후보를 비교하고 초매개변수 고르기 | 여러 번 |
| 시험 집합 | 고른 모델에 대한 마지막의 편향 없는 추정 | 한 번 |

- **초매개변수**<span class="gloss">hyperparameter</span>는 훈련 집합에서 학습되지 않는 학습 알고리즘의 설정이다(다항식의 차수, 트리의 최대 깊이, 학습률).
- 시험 집합을 어떤 선택에든 쓰면 더 이상 공정한 추정이 아니다. 이것을 **엿보기**<span class="gloss">peeking</span>라고 한다.
- **$k$-겹 교차 검증**<span class="gloss">k-fold cross-validation</span>: 데이터를 $k$개 부분으로 나누고, $k - 1$개 부분으로 훈련하고 남은 한 부분으로 검증하는 일을 $k$번 해서 검증 오차를 평균한다.

## 11.5 선형 회귀와 경사 하강법

**손실 함수**<span class="gloss">loss function</span> $L(y, \hat{y})$는 정답이 $y$일 때 $\hat{y}$를 예측한 비용이다.

| 손실 | 정의 | 주된 용도 |
| --- | --- | --- |
| 절댓값 손실 $L_1$ | $\lvert y - \hat{y} \rvert$ | 회귀, 이상값에 강함 |
| 제곱 손실 $L_2$ | $(y - \hat{y})^2$ | 회귀 |
| 0/1 손실 | $y = \hat{y}$이면 0, 아니면 1 | 분류 |

학습은 훈련 예제에 대한 평균 손실인 **경험적 손실**을 최소화한다. **정칙화**<span class="gloss">regularization</span>는 복잡도에 벌점을 더한다: $\textit{Cost}(h) = \textit{EmpLoss}(h) + \lambda\, \textit{Complexity}(h)$. 선형 모델에서 복잡도는 대개 $\sum_i w_i^2$이고, $\lambda$는 검증 집합으로 고른다.

### 선형 회귀

**선형 회귀**<span class="gloss">linear regression</span>의 가설은 직선 $h_{\mathbf{w}}(x) = w_1 x + w_0$이고 $w_0$, $w_1$이 **가중치**이다. 제곱 손실의 합 $\sum_j (y_j - (w_1 x_j + w_0))^2$은 가중치에 대해 볼록하므로 최솟값이 하나뿐이고, 닫힌 형태의 해가 있다.

$$
w_1 = \frac{N \sum x_j y_j - \sum x_j \sum y_j}{N \sum x_j^2 - (\sum x_j)^2}, \qquad w_0 = \frac{\sum y_j - w_1 \sum x_j}{N}
$$

예: 학생 8명의 공부 시간(1~8시간)과 점수(48, 50, 61, 62, 72, 74, 85, 88)에서는 $w_1 = 6.0$, $w_0 = 40.5$이다.

### 경사 하강법

대부분의 모델에는 닫힌 형태의 해가 없다. **경사 하강법**<span class="gloss">gradient descent</span>은 임의의 가중치에서 시작해 기울기의 반대 방향으로 작은 걸음을 반복해서 옮긴다.

$$
w_i \leftarrow w_i - \alpha\, \frac{\partial}{\partial w_i} \textit{Loss}(\mathbf{w})
$$

제곱 손실을 쓰는 선형 회귀에서는

$$
w_0 \leftarrow w_0 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j)), \qquad w_1 \leftarrow w_1 + \alpha \sum_{j} (y_j - h_{\mathbf{w}}(x_j))\, x_j
$$

- $\alpha$는 **학습률**<span class="gloss">learning rate</span>이다. 너무 작으면 걸음이 아주 많이 필요하고, 너무 크면 최솟값을 지나쳐 손실이 커질 수 있다.
- **배치** 경사 하강법은 걸음마다 모든 예제를 쓰고, **확률적** 경사 하강법(SGD)은 예제 하나 또는 작은 미니배치를 쓴다.

::: info 연습 · 경사 하강법 한 걸음
훈련 예제는 $(1, 2)$, $(2, 3)$, $(3, 5)$이고 $w_0 = w_1 = 0$에서 시작한다. 손실은 제곱 오차의 합이다.

1. 시작할 때의 손실을 구하라.
2. $\alpha = 0.1$로 배치 경사 하강법을 한 걸음 실행하고 손실을 구하라.
3. $\alpha = 0.05$로 다시 하라. 어느 학습률이 더 좋은가?
:::

::: details 풀이 및 해설
1. 오차가 2, 3, 5이므로 $4 + 9 + 25 = 38$.
2. $\sum (y_j - h) = 10$, $\sum (y_j - h)\, x_j = 23$이므로 $w_0 = 1.0$, $w_1 = 2.3$. 예측은 3.3, 5.6, 7.9, 오차는 −1.3, −2.6, −2.9, 손실은 $1.69 + 6.76 + 8.41 = 16.86$. 모든 예측이 너무 크다. 걸음이 최솟값을 지나쳤다.
3. $w_0 = 0.5$, $w_1 = 1.15$. 예측은 1.65, 2.8, 3.95, 손실은 약 1.27. 작은 걸음이 훨씬 낫다. 가장 좋은 직선은 $w_1 = 1.5$, $w_0 = 0.33$이고 손실은 0.17이다.
:::

## 11.6 선형 분류

선형 함수로 분류도 할 수 있다. **결정 경계**<span class="gloss">decision boundary</span> $\mathbf{w} \cdot \mathbf{x} = 0$이 두 클래스를 나눈다. 직선으로 완벽하게 나눌 수 있는 데이터를 **선형 분리 가능**<span class="gloss">linearly separable</span>하다고 한다. 딱딱한 문턱은 거의 모든 곳에서 기울기가 0이어서 경사 하강법이 통하지 않는다.

**로지스틱 회귀**<span class="gloss">logistic regression</span>는 문턱을 매끄러운 로지스틱 함수로 바꾼다.

$$
h_{\mathbf{w}}(\mathbf{x}) = \frac{1}{1 + e^{-\mathbf{w} \cdot \mathbf{x}}}
$$

출력은 0과 1 사이의 수이며 클래스 1일 확률로 읽을 수 있다. 로그 손실을 쓰면 갱신은 선형 회귀와 같은 형태이다: $w_i \leftarrow w_i + \alpha \sum_j (y_j - h_{\mathbf{w}}(\mathbf{x}_j))\, x_{j,i}$. 이런 모델 하나가 신경망의 유닛 하나이다.

::: tip 실습 · 선형 회귀와 로지스틱 회귀
공부 시간과 점수 데이터에서 닫힌 형태의 해와 경사 하강법을 비교하고, 학습률이 너무 크면 어떻게 되는지 봅니다. 이어서 70점 이상을 통과로 놓고 로지스틱 회귀로 결정 경계를 학습합니다.
:::

<PyRunner>

```python
from math import exp
hours = [1, 2, 3, 4, 5, 6, 7, 8]
score = [48, 50, 61, 62, 72, 74, 85, 88]
n = len(hours)
# 1) 선형 회귀: 닫힌 형태의 해
sx, sy = sum(hours), sum(score)
sxy, sxx = sum(x * y for x, y in zip(hours, score)), sum(x * x for x in hours)
w1 = (n * sxy - sx * sy) / (n * sxx - sx * sx); w0 = (sy - w1 * sx) / n
print(f"closed form:       w1 = {w1:.3f}  w0 = {w0:.3f}")
# 2) 선형 회귀: 평균 제곱 오차에 대한 배치 경사 하강법
def descend(alpha, steps):
    a = b = 0.0                                             # a = w0, b = w1
    for _ in range(steps):
        errors = [y - (b * x + a) for x, y in zip(hours, score)]
        a += alpha * sum(errors) / n
        b += alpha * sum(e * x for e, x in zip(errors, hours)) / n
    loss = sum((y - (b * x + a)) ** 2 for x, y in zip(hours, score)) / n
    return a, b, loss
for steps in (1, 10, 100, 1000, 3000):
    a, b, loss = descend(0.04, steps)
    print(f"alpha 0.04, {steps:4d} steps: w1 = {b:6.3f}  w0 = {a:6.3f}  loss = {loss:8.3f}")
a, b, loss = descend(0.1, 20)
print(f"alpha 0.10,   20 steps: loss = {loss:.3g}   (too large: the loss explodes)")
# 3) 로지스틱 회귀: 통과 = 70점 이상
passed = [1 if s >= 70 else 0 for s in score]
a = b = 0.0
for _ in range(5000):
    errors = [y - 1 / (1 + exp(-(b * x + a))) for x, y in zip(hours, passed)]
    a += 0.1 * sum(errors); b += 0.1 * sum(e * x for e, x in zip(errors, hours))
print(f"logistic regression: decision boundary at {-a / b:.2f} hours")
print("P(pass) for 3, 4, 5, 6 hours:", [round(1 / (1 + exp(-(b * x + a))), 2) for x in (3, 4, 5, 6)])
```

</PyRunner>

## 요약

- 지도 학습은 레이블이 붙은 예제에서, 알려지지 않은 함수를 근사하는 가설을 가설 공간에서 찾는다.
- 결정 트리는 노드마다 정보 이득이 가장 큰 속성을 골라 탐욕적으로 학습한다. 엔트로피는 예제의 집합이 얼마나 섞여 있는지를 잰다.
- 훈련 오차는 모델이 복잡해질수록 줄어들지만, 새 데이터에서의 오차는 과소적합과 과적합 사이에서 최소가 된다.
- 초매개변수는 검증 집합이나 교차 검증으로 고르고, 시험 집합은 맨 마지막에 한 번만 쓴다.
- 선형 회귀에는 닫힌 형태의 해가 있고, 경사 하강법은 미분 가능한 손실이면 어디에나 쓸 수 있다. 로지스틱 회귀는 선형 함수를 확률을 출력하는 분류기로 바꾼다.
