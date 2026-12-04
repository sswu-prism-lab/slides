# 12 · 비모수 모델, 앙상블, 신경망

> 🌐 [English notes](../lecture-notes-en/chapter-12) · 슬라이드: [W12 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-12/) · [W12 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-12-ko/) · 교재 19.7–19.8절, 21.1–21.2절, 21.4절

> 최근접 이웃은 예제를 그대로 두었다가 가까운 것들의 투표로 예측하고, 서포트 벡터 머신은 마진이 가장 큰 경계를 찾고, 앙상블은 여러 모델의 답을 합친다. 신경망은 단순한 유닛을 층으로 연결해서 특징을 스스로 학습하며, 역전파가 모든 가중치의 기울기를 한 번에 계산한다.

## 12.1 비모수 모델과 k-최근접 이웃

선형 모델은 훈련 집합을 정해진 개수의 가중치로 요약한다. 이런 모델을 **모수 모델**<span class="gloss">parametric model</span>이라고 한다. **비모수 모델**<span class="gloss">nonparametric model</span>은 매개변수의 개수가 정해져 있지 않고 데이터와 함께 커진다.

| | 모수 모델 | 비모수 모델 |
| --- | --- | --- |
| 저장하는 것 | 정해진 개수의 가중치 | 예제 (또는 예제와 함께 커지는 구조) |
| 가정 | 함수의 형태에 대한 강한 가정 | 약한 가정: 비슷한 입력은 출력도 비슷하다 |
| 데이터가 적을 때 | 가정이 맞으면 잘 작동 | 과적합하기 쉬움 |
| 데이터가 많을 때 | 정해진 형태 이상으로 좋아지지 못함 | 아주 복잡한 함수도 맞출 수 있음 |
| 예측 한 번의 비용 | 작음 | 훈련 집합과 함께 커짐 |

### k-최근접 이웃

**$k$-최근접 이웃**<span class="gloss">$k$-nearest neighbors</span>은 새 입력 $\mathbf{x}_q$에 가장 가까운 훈련 예제 $k$개를 찾아, 분류에서는 다수결을, 회귀에서는 평균을 출력한다. 훈련 단계가 없고 모든 일은 예측할 때 일어난다. 거리는 보통 유클리드 거리이다.

$$
d(\mathbf{x}_q, \mathbf{x}_j) = \sqrt{\textstyle\sum_i (x_{q,i} - x_{j,i})^2}
$$

예제 데이터는 학생 18명의 주당 공부 시간과 하루 수면 시간, 그리고 퀴즈 통과 여부이다(실습 코드에 전체 목록이 있다). 새 학생 (7.5, 6.0)의 가장 가까운 이웃은 실패한 학생이므로 $k = 1$의 예측은 실패이다. $k = 3$이면 통과 2, 실패 1이고 $k = 5$이면 통과 4, 실패 1이어서 예측은 통과이다.

### k의 선택과 거리

- $k$는 초매개변수이다. $k = 1$이면 특이한 점까지 자기 주변을 결정하므로 과적합하고(훈련 오차 0), $k$가 크면 세부가 사라져 과소적합한다.
- $k$는 교차 검증으로 고른다. 학생 18명에 대해 각 학생을 나머지 17명으로 예측하는 하나 빼기 교차 검증의 결과는 다음과 같다.

| $k$ | 1 | 3 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- |
| 18명 중 오류 | 7 | 3 | 2 | 4 | 4 |

- 거리는 단위에 따라 달라지므로 먼저 모든 속성의 척도를 맞춘다(예: 평균 0, 표준편차 1).
- **차원의 저주**<span class="gloss">curse of dimensionality</span>: 속성이 많으면 최근접 이웃이 가깝지 않다. 단위 입방체에 고르게 퍼진 점 1,000,000개에서 가장 가까운 이웃 10개를 담는 상자의 한 변은 $(10 / 10^6)^{1/n}$이다. 2차원에서 0.003, 17차원에서 0.5, 200차원에서 0.94이다.

::: info 연습 · 손으로 하는 k-NN
훈련 예제 8개와 새 점 $q = (6, 4)$가 있다.

| | A | B | C | D | E | F | G | H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x_1$ | 1 | 2 | 4 | 5 | 4 | 7 | 7 | 8 |
| $x_2$ | 2 | 5 | 1 | 4 | 6 | 3 | 7 | 5 |
| 클래스 | 실패 | 실패 | 실패 | 실패 | 통과 | 통과 | 통과 | 통과 |

1. $q$에서 각 점까지의 유클리드 거리의 제곱을 구하고 가까운 순서로 늘어놓아라.
2. $k = 1$, $k = 3$, $k = 5$일 때의 예측을 구하라.
3. $k = 8$이면 어떻게 되는가? $k$를 고를 때의 주의점 두 가지를 말하라.
4. 이 훈련 집합에서 $k = 1$의 훈련 오차는 얼마인가? 그것이 좋은 모델이라는 뜻인가?
:::

::: details 풀이 및 해설
1. 가까운 순서로 D (1), F (2), H (5), E (8), G (10), C (13), B (17), A (29).
2. $k = 1$: D 하나뿐이므로 실패. $k = 3$: D, F, H는 통과 2, 실패 1이므로 통과. $k = 5$: 통과 4, 실패 1이므로 통과. D는 통과한 학생들 한가운데에 있는 실패한 학생이어서, $k = 1$이면 이 점 하나가 결정하고 $k = 3$이면 투표에서 진다.
3. 통과 4, 실패 4로 동점이다. 클래스가 둘이면 홀수 $k$를 써서 동점을 피한다. 그리고 $k = N$이면 예측이 $q$와 무관하게 훈련 집합의 다수 클래스가 된다.
4. 0이다. 훈련 점의 가장 가까운 이웃은 자기 자신이기 때문이다. 이것은 새 점에 대해 아무것도 말해 주지 않으므로, 오차는 빼 둔 예제로 재야 한다.
:::

## 12.2 서포트 벡터 머신

선형 분리 가능한 데이터에는 분리하는 직선이 무한히 많다. **서포트 벡터 머신**<span class="gloss">support vector machine, SVM</span>은 그중 **마진**<span class="gloss">margin</span>, 즉 경계 주위의 빈 띠의 너비가 가장 큰 것을 고른다. 클래스를 $y = +1$, $-1$로 적으면 분류기는 $h(\mathbf{x}) = \operatorname{sign}(\mathbf{w} \cdot \mathbf{x} + b)$이고, 학습은 다음 문제를 푼다.

$$
\text{최소화 } \tfrac{1}{2} \lVert \mathbf{w} \rVert^2 \quad \text{조건: 모든 } j \text{에 대해 } y_j (\mathbf{w} \cdot \mathbf{x}_j + b) \ge 1
$$

- 마진의 너비는 $2 / \lVert \mathbf{w} \rVert$이다. 볼록 문제이므로 최적해가 하나뿐이다.
- 띠의 가장자리에 놓인 점이 **서포트 벡터**<span class="gloss">support vector</span>이다. 경계는 이 점들만으로 정해지고, 다른 점은 옮기거나 지워도 경계가 그대로이다.
- 예: 서포트 벡터가 (1, 1)과 (3, 3)이면 경계는 $x_1 + x_2 = 4$이고 $\mathbf{w} = (0.5, 0.5)$, $b = -2$, 마진은 $2 / \lVert \mathbf{w} \rVert = 2.83$이다.

데이터가 선형 분리 가능하지 않을 때의 방법은 두 가지이다.

- **소프트 마진**<span class="gloss">soft margin</span>: 몇 개의 점이 띠 안이나 반대쪽에 놓이는 것을 벌점을 주고 허용한다. 초매개변수 $C$가 넓은 마진과 적은 위반 사이의 균형을 정한다.
- 새 특징: 더 높은 차원에서는 분리 가능해질 수 있다. 커피를 0–1잔 또는 5–6잔 마신 학생은 실패하고 2–4잔 마신 학생은 통과했다면 $x$의 문턱 하나로는 나눌 수 없지만, 특징 $(x - 3)^2$을 더하면 직선 $(x - 3)^2 = 2.5$로 나뉜다.
- **커널 트릭**<span class="gloss">kernel trick</span>: SVM은 예제를 내적 $\mathbf{x}_j \cdot \mathbf{x}_k$의 형태로만 쓴다. 내적을 **커널 함수**<span class="gloss">kernel function</span> $K(\mathbf{x}_j, \mathbf{x}_k)$로 바꾸면 새 특징을 계산하지 않고도 높은 차원에서 분리자를 찾는다. 다항식 커널 $K(\mathbf{x}, \mathbf{z}) = (1 + \mathbf{x} \cdot \mathbf{z})^d$와 가우스 커널 $K(\mathbf{x}, \mathbf{z}) = e^{-\gamma \lVert \mathbf{x} - \mathbf{z} \rVert^2}$이 대표적이다. 원래 공간에서 보면 경계는 곡선이 된다.

## 12.3 앙상블 학습

**앙상블 학습**<span class="gloss">ensemble learning</span>은 여러 모델(기반 모델)을 훈련하고 예측을 합친다. 각각 80% 맞히고 오류가 서로 독립인 분류기 5개의 다수결은 다음 확률로 맞는다.

$$
\binom{5}{3} 0.8^3\, 0.2^2 + \binom{5}{4} 0.8^4\, 0.2 + 0.8^5 = 0.942
$$

실제로는 모델들이 같은 데이터에서 배우므로 오류가 상관되어 있다. 과제는 모델들을 서로 다르게 만드는 것이다.

- **배깅**<span class="gloss">bagging</span>: 원래의 $N$개에서 $N$개를 복원 추출해서(부트스트랩 표본) 훈련 집합 $K$개를 만들고, 각각에서 모델 하나씩을 훈련한다. 분류는 투표로, 회귀는 평균으로 합친다. 깊은 결정 트리처럼 불안정한 모델에 가장 효과적이다.
- **랜덤 포레스트**<span class="gloss">random forest</span>: 결정 트리의 배깅에 더해, 분할할 때마다 무작위로 고른 일부 속성($n$개 중 약 $\sqrt{n}$개)만 쓴다. 조정할 것이 적고 과적합에 강하지만 트리 수백 개는 읽을 수 없다.
- **부스팅**<span class="gloss">boosting</span>: 모델을 하나씩 차례로 훈련하며, 새 모델은 앞의 모델들이 틀린 예제에 집중한다. AdaBoost는 예제에 가중치를 붙여, 틀린 예제의 가중치를 올린 뒤 다음 모델을 훈련하고, 마지막에 더 정확한 모델의 발언권이 더 큰 투표를 한다. 기반 모델은 **약한 학습기**<span class="gloss">weak learner</span>면 되고, 흔히 검사가 하나뿐인 트리인 **결정 그루터기**<span class="gloss">decision stump</span>를 쓴다.
- **그레이디언트 부스팅**<span class="gloss">gradient boosting</span>은 새 모델을 남아 있는 오차에 맞춘다. 표 형태의 데이터에서 가장 성공적인 방법에 속한다.

학생 18명에 대한 그루터기의 AdaBoost에서 투표의 훈련 오류는 다음과 같다. 그루터기 9개는 특이한 두 명까지 모두 맞춘다. 부스팅도 잡음에 과적합할 수 있으므로 반복 횟수는 검증으로 고른다.

| 그루터기의 수 | 1 | 3 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- |
| 투표의 훈련 오류 (18명 중) | 3 | 2 | 2 | 2 | 0 |

::: tip 실습 · k-NN과 AdaBoost
하나 빼기 교차 검증으로 $k$를 고르고, 결정 그루터기로 AdaBoost를 실행한다. $k = 17$에서는 18명 모두 틀린다. 한 명을 빼면 나머지 17명 중에서는 그 학생의 반대 클래스가 언제나 다수이기 때문이다.
:::

<PyRunner>

```python
from math import log, exp
# (주당 공부 시간, 하루 수면 시간, 1 = 통과)
data = [(8.2, 8.3, 1), (9.2, 5.7, 1), (7.0, 7.6, 1), (6.3, 8.5, 1), (8.0, 5.0, 1), (9.1, 7.6, 1),
        (4.9, 7.1, 1), (2.8, 5.4, 1), (6.3, 6.8, 1), (0.7, 5.1, 0), (2.0, 7.1, 0), (2.8, 7.9, 0),
        (0.7, 8.2, 0), (3.7, 5.3, 0), (2.1, 4.5, 0), (5.4, 4.2, 0), (7.1, 6.0, 0), (4.1, 6.6, 0)]
n = len(data)
# 1) k-최근접 이웃, 하나 빼기 교차 검증으로 k 고르기
def knn(train, q, k):
    nearest = sorted(train, key=lambda p: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)[:k]
    return 1 if 2 * sum(p[2] for p in nearest) > k else 0
print("new student (7.5, 6.0):", {k: "pass" if knn(data, (7.5, 6.0), k) else "fail" for k in (1, 3, 5)})
for k in (1, 3, 5, 7, 9, 17):
    errors = sum(knn(data[:i] + data[i + 1:], data[i], k) != data[i][2] for i in range(n))
    print(f"k = {k:2d}: {errors:2d} errors of {n} when each student is left out in turn")
# 2) 결정 그루터기로 하는 AdaBoost: (속성, 문턱, 문턱보다 클 때의 출력)
stumps = []
for f in (0, 1):
    values = sorted({p[f] for p in data})
    for a, b in zip(values, values[1:]):
        stumps += [(f, (a + b) / 2, 1), (f, (a + b) / 2, 0)]
predict = lambda s, p: s[2] if p[s[0]] > s[1] else 1 - s[2]
w = [1 / n] * n; ensemble = []
for rnd in range(1, 10):
    error, s = min((sum(wi for wi, p in zip(w, data) if predict(s, p) != p[2]), s) for s in stumps)
    z = 0.5 * log((1 - error) / error)                      # 투표에서 이 그루터기의 가중치
    w = [wi * exp(z if predict(s, p) != p[2] else -z) for wi, p in zip(w, data)]  # 틀린 예제의 가중치 올리기
    w = [wi / sum(w) for wi in w]; ensemble.append((z, s))
    vote = lambda p: 1 if sum(z if predict(s, p) else -z for z, s in ensemble) > 0 else 0
    wrong = sum(vote(p) != p[2] for p in data)
    rule = f"{'study' if s[0] == 0 else 'sleep'} > {s[1]:.2f} -> {'pass' if s[2] else 'fail'}"
    print(f"round {rnd}: {rule:22s} weighted error {error:.3f}  errors of the vote {wrong}")
```

</PyRunner>

## 12.4 신경망

신경망은 단순한 **유닛**<span class="gloss">unit</span>으로 이루어진다. 유닛은 입력의 가중 합에 **활성화 함수**<span class="gloss">activation function</span> $g$를 적용한다: $a = g\big(\sum_i w_i a_i + b\big)$. $g$가 로지스틱 함수이면 유닛 하나는 로지스틱 회귀이다. 선형 함수를 겹쳐도 선형 함수이므로 $g$는 비선형이어야 한다.

| 활성화 함수 | $g(z)$ | 범위 | 도함수 $g'(z)$ |
| --- | --- | --- | --- |
| 로지스틱 (시그모이드) | $\sigma(z) = 1 / (1 + e^{-z})$ | 0에서 1 | $\sigma(z)(1 - \sigma(z))$, 최대 0.25 |
| tanh | $\tanh(z)$ | −1에서 1 | $1 - \tanh^2(z)$, 최대 1 |
| ReLU | $\max(0, z)$ | 0 이상 | $z > 0$이면 1, 아니면 0 |

**순방향 신경망**<span class="gloss">feedforward network</span>에서는 연결이 유닛의 층을 따라 한 방향으로만 간다. 입력층, 하나 이상의 **은닉층**<span class="gloss">hidden layer</span>, 출력층이 있다.

유닛 하나는 직선 하나로만 나누므로 XOR(입력 중 정확히 하나가 1)을 계산할 수 없다. 은닉 유닛 두 개가 있으면 된다.

$$
h_1 = \operatorname{ReLU}(x_1 + x_2), \quad h_2 = \operatorname{ReLU}(x_1 + x_2 - 1), \quad y = h_1 - 2 h_2
$$

| $x_1, x_2$ | 0, 0 | 0, 1 | 1, 0 | 1, 1 |
| --- | --- | --- | --- | --- |
| $h_1, h_2$ | 0, 0 | 1, 0 | 1, 0 | 2, 1 |
| $y$ | 0 | 1 | 1 | 0 |

- 은닉층은 입력을 새 특징으로 바꾸고, 출력층은 그 특징 위의 선형 모델이다. 특징은 사람이 고르지 않고 학습된다.
- 유닛이 충분히 많은 은닉층 하나로 어떤 연속 함수든 근사할 수 있지만 유닛이 아주 많이 필요할 수 있다. 층이 많은 깊은 신경망은 흔히 훨씬 적은 유닛으로 된다(심층 학습).

### 출력층과 손실 함수

| 과업 | 출력층 | 예제 하나의 손실 |
| --- | --- | --- |
| 회귀 (수) | 선형 유닛 하나: $\hat{y} = in$ | 제곱 손실 $(y - \hat{y})^2$ |
| 두 클래스 | 시그모이드 유닛 하나: $\hat{y} = \sigma(in)$ | $-\big(y \log \hat{y} + (1 - y) \log (1 - \hat{y})\big)$ |
| $K$개 클래스 | **소프트맥스**<span class="gloss">softmax</span> 유닛 $K$개: $\hat{y}_k = e^{in_k} / \sum_m e^{in_m}$ | 정답 클래스 $c$에 대해 $-\log \hat{y}_c$ |

소프트맥스 출력은 양수이고 합이 1이다. 예를 들어 $in = (2, 1, 0)$이면 $\hat{y} = (0.665, 0.245, 0.090)$이다. 두 분류 손실은 음의 로그 가능도(교차 엔트로피)이며, 정답 클래스에 확률 0.9를 주면 손실이 0.105, 0.1을 주면 2.303이다. 오류율(0/1 손실)은 기울기가 거의 모든 곳에서 0이어서, 로그 손실이 그 대신 쓰인다.

## 12.5 역전파

훈련하려면 모든 가중치에 대한 손실의 기울기가 필요하다. **계산 그래프**<span class="gloss">computation graph</span>는 신경망을 단순한 연산(노드)과 값을 나르는 간선으로 나타낸다. 예로 ReLU 은닉 유닛 하나와 선형 출력 유닛 하나를 가진 신경망을 쓴다.

$$
h = \operatorname{ReLU}(w_1 x + b_1), \qquad \hat{y} = w_2 h + b_2, \qquad L = (y - \hat{y})^2
$$

훈련 예제가 $x = 2$, $y = 1$이고 $w_1 = 0.5$, $b_1 = 0$, $w_2 = 0.5$, $b_2 = 0$일 때,

- **순전파**<span class="gloss">forward pass</span>: $w_1 x + b_1 = 1$, $h = 1$, $\hat{y} = 0.5$, $L = 0.25$.
- **역전파**<span class="gloss">backpropagation</span>는 연쇄 법칙을 출력에서 입력 쪽으로 적용한다. 끝에서 $\partial L / \partial \hat{y} = 2(\hat{y} - y) = -1$로 시작하고, 노드마다 들어온 기울기에 그 노드의 국소 도함수를 곱해서 뒤로 넘긴다.
  - 덧셈은 기울기를 그대로 넘긴다: $\partial L / \partial b_2 = -1$.
  - 곱셈 $w_2 h$: $h$ 쪽으로는 $-1 \times w_2 = -0.5$, 가중치에 대해서는 $\partial L / \partial w_2 = -1 \times h = -1$.
  - ReLU는 입력이 양수이면 그대로, 아니면 0을 넘긴다. 이어서 $\partial L / \partial b_1 = -0.5$, $\partial L / \partial w_1 = -0.5 \times x = -1$.
- $\alpha = 0.1$로 한 걸음 옮기면 $w_1 = 0.6$, $b_1 = 0.05$, $w_2 = 0.6$, $b_2 = 0.1$이고, 새 예측은 $\hat{y} = 0.85$, 손실은 0.25에서 0.0225로 줄어든다.

뒤로 한 번 지나가면 모든 기울기가 나오고 비용은 순전파와 같은 정도이다. 층으로 쓰면 유닛 $j$에 대해 $\Delta_j = g'(in_j) \sum_k w_{j,k} \Delta_k$이고 $\partial L / \partial w_{i,j} = a_i \Delta_j$이다.

::: info 연습 · 손으로 하는 역전파
위의 신경망에서 훈련 예제는 $x = 1$, $y = 2$이고 가중치는 $w_1 = 1$, $b_1 = 1$, $w_2 = 0.5$, $b_2 = 0$이다.

1. 순전파로 $h$, $\hat{y}$, $L$을 구하라.
2. 역전파로 $\partial L / \partial \hat{y}$와 $w_2$, $b_2$, $w_1$, $b_1$에 대한 기울기를 구하라.
3. $\alpha = 0.1$로 경사 하강법을 한 걸음 실행하고 새 손실을 구하라.
4. $w_1 = -1$, $b_1 = 0$에서 시작하면(다른 가중치는 그대로) 어느 가중치가 학습할 수 있는가?
:::

::: details 풀이 및 해설
1. $w_1 x + b_1 = 2$이므로 $h = 2$, $\hat{y} = 1$, $L = 1$.
2. $\partial L / \partial \hat{y} = -2$. $\partial L / \partial b_2 = -2$, $\partial L / \partial w_2 = -2 \times h = -4$. $\partial L / \partial h = -2 \times 0.5 = -1$이고 ReLU의 입력이 양수이므로 그대로 지나가서 $\partial L / \partial b_1 = -1$, $\partial L / \partial w_1 = -1$.
3. $w_1 = 1.1$, $b_1 = 1.1$, $w_2 = 0.9$, $b_2 = 0.2$. 이제 $h = 2.2$, $\hat{y} = 2.18$이고 손실은 0.0324이다.
4. $w_1 x + b_1 = -1$이므로 $h = 0$, $\hat{y} = 0$, $L = 4$, $\partial L / \partial \hat{y} = -4$이다. $\partial L / \partial b_2 = -4$이지만 $\partial L / \partial w_2 = -4 \times h = 0$이고, ReLU가 꺼져 있어 $\partial L / \partial w_1 = \partial L / \partial b_1 = 0$이다. $b_2$만 학습한다. 입력이 음수인 ReLU 유닛은 기울기를 받지 못하며, 모든 훈련 예제에서 그렇다면 그 유닛은 회복하지 못한다("죽은" 유닛).
:::

## 12.6 신경망의 훈련

- 훈련은 역전파로 얻은 기울기를 쓰는 **확률적 경사 하강법**<span class="gloss">stochastic gradient descent</span>이다. 예제의 **미니배치**<span class="gloss">minibatch</span>를 뽑아 평균 기울기를 구하고 한 걸음 옮긴다. 훈련 집합 전체를 한 번 도는 것이 **에폭**<span class="gloss">epoch</span>이다.
- 초기화: 가중치는 작은 무작위 값에서 시작한다. 모두 같은 값에서 시작하면 한 층의 은닉 유닛이 같은 기울기를 받아 영원히 똑같이 남는다.
- 신경망의 손실은 볼록하지 않다. 경사 하강법은 좋은 최솟값을 찾지만 가장 좋은 것이라는 보장은 없다.
- **기울기 소실**<span class="gloss">vanishing gradient</span>: 역전파는 층마다 국소 도함수를 하나씩 곱한다. 시그모이드의 도함수는 최대 0.25이므로 10개 층을 지나면 기울기가 백만 분의 1로 줄 수 있다. ReLU 유닛은 입력이 양수일 때 이 문제가 없다.
- 학습률이 가장 중요한 초매개변수이다. 모멘텀이나 Adam 같은 변형은 걸음을 조절한다.
- PyTorch 같은 소프트웨어가 계산 그래프를 만들고 역전파를 대신 한다(자동 미분).

::: tip 실습 · 처음부터 만드는 역전파
은닉층 하나를 가진 신경망을 XOR에 대해 훈련한다. 은닉 유닛이 하나이면 손실이 1.91 근처에서 멈추고, 셋이면 네 입력을 모두 맞춘다.
:::

<PyRunner>

```python
import random
from math import exp, log
X = [(0, 0), (0, 1), (1, 0), (1, 1)]
Y = [0, 1, 1, 0]                                            # XOR: 유닛 하나로는 계산할 수 없음
g = lambda z: 1 / (1 + exp(-z))
def train(hidden, steps, alpha=0.5, seed=1):
    rnd = random.Random(seed)
    W1 = [[rnd.uniform(-1, 1) for _ in range(3)] for _ in range(hidden)]  # 은닉 유닛: x1의 w, x2의 w, 편향
    W2 = [rnd.uniform(-1, 1) for _ in range(hidden + 1)]                  # 출력 유닛: 은닉 유닛마다 w, 편향
    for step in range(steps + 1):
        G1 = [[0.0] * 3 for _ in range(hidden)]; G2 = [0.0] * (hidden + 1); loss = 0.0; outputs = []
        for (x1, x2), y in zip(X, Y):
            h = [g(w[0] * x1 + w[1] * x2 + w[2]) for w in W1]             # 순전파
            out = g(sum(w * a for w, a in zip(W2, h)) + W2[-1])
            loss -= y * log(out) + (1 - y) * log(1 - out); outputs.append(round(out, 2))
            d_out = out - y                                               # 역전파, 출력에서 시작
            for j in range(hidden):
                d_h = d_out * W2[j] * h[j] * (1 - h[j])                   # 은닉 유닛 j를 지나는 연쇄 법칙
                G1[j][0] += d_h * x1; G1[j][1] += d_h * x2; G1[j][2] += d_h
                G2[j] += d_out * h[j]
            G2[-1] += d_out
        if step in (0, 100, 1000, steps):
            print(f"  step {step:5d}: loss = {loss:.3f}  outputs = {outputs}")
        W1 = [[w - alpha * d for w, d in zip(ws, ds)] for ws, ds in zip(W1, G1)]
        W2 = [w - alpha * d for w, d in zip(W2, G2)]
for hidden in (1, 3):
    print(f"{hidden} hidden unit(s)")
    train(hidden, 3000)
```

</PyRunner>

## 요약

- 모수 모델은 데이터를 정해진 개수의 가중치로 요약하고, 비모수 모델은 데이터와 함께 커진다.
- $k$-최근접 이웃은 가까운 훈련 예제 $k$개의 투표로 예측한다. $k$가 작으면 과적합하고 크면 과소적합한다.
- 서포트 벡터 머신은 마진이 가장 큰 분리자를 찾고, 커널로 곡선 경계를 만든다.
- 배깅과 랜덤 포레스트는 서로 다른 모델을 독립적으로 훈련해 투표하고, 부스팅은 앞 모델의 실수에 집중하는 모델을 차례로 더한다.
- 신경망은 비선형 유닛을 층으로 연결한다. 은닉층은 특징을 학습한다.
- 역전파는 계산 그래프를 뒤로 한 번 지나가면서 모든 가중치의 기울기를 구하고, 신경망은 미니배치에 대한 확률적 경사 하강법으로 훈련한다.
