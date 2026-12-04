# 13 · 심층 학습의 실제와 강화학습

> 🌐 [English notes](../lecture-notes-en/chapter-13) · 슬라이드: [W13 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-13/) · [W13 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-13-ko/) · 교재 21.3절, 21.5–21.6절, 22.1–22.3절

> 합성곱 신경망과 순환 신경망은 데이터의 구조(이미지의 위치, 순차 데이터의 시간)에 대한 지식을 가중치 공유로 구조에 넣는다. 강화학습에서는 에이전트가 모형을 모르는 채로 보상에서 배우며, 시간차 학습과 Q-learning이 걸음마다 추정값을 고쳐 나간다.

## 13.1 합성곱 신경망

완전 연결 신경망은 이미지에서 두 가지 면에서 통하지 않는다. 가중치가 너무 많고(1,000 × 1,000 컬러 이미지의 입력 300만 개를 유닛 1,000개에 연결하면 가중치 30억 개), 가까운 픽셀이 서로 관련되며 물체가 어디에 있든 같은 물체라는 구조를 쓰지 못한다.

**합성곱 신경망**<span class="gloss">convolutional neural network, CNN</span>은 이 두 사실을 구조에 넣는다.

- 국소 연결: 유닛은 앞 층의 작은 창만 본다.
- 가중치 공유: 한 층의 모든 유닛이 위치만 다르고 같은 가중치를 쓴다. 이 작은 가중치 묶음이 **커널**<span class="gloss">kernel</span>이다.

**합성곱**<span class="gloss">convolution</span>은 커널을 입력 위로 미끄러뜨리며 위치마다 가중 합을 적는다. 커널 $(-1, 0, 1)$을 쓴 1차원 예에서 출력은 입력이 올라가는 곳에서 크고 내려가는 곳에서 음수이다. 이 커널은 경계를 찾는다. 커널의 가중치는 사람이 정하지 않고 역전파로 학습된다.

| 입력 | 1 | 1 | 2 | 5 | 6 | 6 | 2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 출력 | | 1 | 4 | 4 | 1 | −4 | |

이미지에서는 커널이 두 방향으로 미끄러지는 작은 정사각형이고, 결과가 **특징 맵**<span class="gloss">feature map</span>이다. 입력의 폭이 $n$, 커널의 폭이 $k$, **보폭**<span class="gloss">stride</span>이 $s$, **패딩**<span class="gloss">padding</span>이 $p$이면

$$
\text{출력의 폭} = \frac{n - k + 2p}{s} + 1
$$

층 하나에 커널이 여러 개 있고 커널마다 특징 맵(채널) 하나가 나온다. 가중치의 수는 이미지의 크기와 무관하게 $k \cdot k \cdot c_{in} \cdot c_{out} + c_{out}$개이다. 흑백 이미지에 3 × 3 커널 8개는 80개이고, 28 × 28 이미지를 유닛 100개에 완전 연결하면 78,500개이다.

### 풀링과 구조

**풀링**<span class="gloss">pooling</span>은 특징 맵을 줄인다. 최대 풀링은 2 × 2 블록마다 가장 큰 값만 남겨서 폭과 높이를 절반으로 만들고, 특징이 한 픽셀 옮겨 가도 출력이 거의 같게 한다.

전형적인 CNN은 (합성곱 + ReLU, 풀링)을 여러 번 쌓고 끝에 완전 연결 층과 소프트맥스를 둔다. 28 × 28 손글씨 숫자의 예:

| 층 | 이미지 | 합성곱 + ReLU | 풀링 | 합성곱 + ReLU | 풀링 | 완전 연결 |
| --- | --- | --- | --- | --- | --- | --- |
| 크기 | 28 × 28 × 1 | 26 × 26 × 8 | 13 × 13 × 8 | 11 × 11 × 16 | 5 × 5 × 16 | 400 → 10 |

층이 깊어질수록 유닛 하나가 보는 원래 이미지의 영역(**수용 영역**<span class="gloss">receptive field</span>)이 넓어진다. 앞쪽 층은 경계와 질감을, 가운데 층은 모서리와 무늬를, 뒤쪽 층은 물체의 부분과 전체를 나타낸다. 이 특징의 계층은 데이터에서 학습된다. 아주 깊은 신경망은 층을 건너뛰는 연결을 둔 잔차 신경망으로 훈련한다.

::: info 연습 · 손으로 하는 합성곱
5 × 5 이미지와 2 × 2 커널이 있다. 보폭은 1이고 패딩은 없다.

$$
\text{이미지} = \begin{pmatrix} 0 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 & 1 \\ 0 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 1 & 1 \end{pmatrix}, \qquad \text{커널} = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix}
$$

1. 특징 맵의 크기를 구하라.
2. 특징 맵을 계산하라.
3. ReLU를 적용한 뒤 2 × 2 최대 풀링(보폭 2)을 하라.
4. 이 합성곱 층의 가중치는 편향을 포함해 몇 개인가? 입력 25개를 출력 16개에 완전 연결하는 층은 몇 개인가?
5. 이 커널은 이미지의 무엇에 반응하는가?
:::

::: details 풀이 및 해설
1. $(5 - 2 + 0) / 1 + 1 = 4$이므로 4 × 4이다.
2. 특징 맵은 아래 왼쪽과 같다. 예를 들어 맨 윗줄 셋째 칸은 $-0 + 1 - 0 + 1 = 2$이다.
3. 음수가 없으므로 ReLU는 아무것도 바꾸지 않는다. 풀링 결과는 아래 오른쪽과 같다.

$$
\begin{pmatrix} 0 & 0 & 2 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & 1 & 0 & 0 \\ 2 & 0 & 0 & 0 \end{pmatrix} \qquad \begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix}
$$

4. 합성곱 층은 가중치 4개와 편향 1개로 5개, 완전 연결 층은 $25 \times 16 + 16 = 416$개이다.
5. 왼쪽이 어둡고 오른쪽이 밝은 곳, 즉 세로 방향의 경계에 반응한다. 0이 아닌 값은 밝은 영역이 시작되는 대각선을 따라 놓이고, 밝기가 일정한 곳에서는 −1과 1이 상쇄되어 0이다.
:::

## 13.2 깊은 신경망의 일반화

깊은 신경망은 가중치가 수백만 개여서 레이블이 무작위인 훈련 집합까지도 완벽하게 맞출 수 있다. 중요한 것은 검증 손실이다. 다음 기법을 함께 쓴다.

| 기법 | 하는 일 | 도움이 되는 이유 |
| --- | --- | --- |
| **가중치 감쇠**<span class="gloss">weight decay</span> | 손실에 $\lambda \sum_i w_i^2$을 더함 | 가중치를 작게 유지 (11장의 정칙화) |
| **드롭아웃**<span class="gloss">dropout</span> | 훈련 걸음마다 무작위로 일부 유닛을 끔 | 유닛이 특정한 다른 유닛에 기댈 수 없음. 솎아 낸 신경망 여럿의 앙상블처럼 작용 |
| **조기 종료**<span class="gloss">early stopping</span> | 검증 손실이 오르기 시작하면 훈련을 멈춤 | 훈련 걸음 수가 초매개변수가 됨 |
| **데이터 증강**<span class="gloss">data augmentation</span> | 옮기고, 뒤집고, 자르고, 색을 바꾼 사본을 더함 | 데이터가 늘고, 무엇이 중요하지 않은지를 배움 |

데이터에 맞는 구조(이미지에는 합성곱, 순차 데이터에는 순환이나 주의)를 고르는 것도 일반화를 돕는다. 가장 좋은 처방은 더 많은 데이터이고, 데이터가 적으면 큰 데이터로 훈련된 신경망에서 시작해 맞춰 쓴다(전이 학습, 14장). 시험할 때는 드롭아웃을 끈다.

## 13.3 순환 신경망

문장이나 음성 같은 순차 데이터는 길이가 제각각이고 순서가 중요하다. **순환 신경망**<span class="gloss">recurrent neural network, RNN</span>은 입력을 하나씩 읽으면서, 지금까지 읽은 것의 요약인 **은닉 상태**<span class="gloss">hidden state</span> $\mathbf{z}_t$를 갱신한다.

$$
\mathbf{z}_t = g(\mathbf{W}_{z} \mathbf{z}_{t-1} + \mathbf{W}_{x} \mathbf{x}_t), \qquad \hat{\mathbf{y}}_t = g_y(\mathbf{W}_{y} \mathbf{z}_t)
$$

- 모든 시점이 같은 가중치를 쓴다. 합성곱이 위치에 대해 가중치를 공유하듯 RNN은 시간에 대해 공유한다.
- 시간에 따라 펼치면 층마다 가중치가 같은 깊은 순방향 신경망이 되고, 이 그래프에서 역전파를 한다(시간에 따른 역전파).

기울기는 모든 시점을 거슬러 가야 하고 시점마다 거의 같은 인수 $w$가 곱해진다.

| 시점마다의 인수 $w$ | 0.5 | 1.0 | 1.5 |
| --- | --- | --- | --- |
| 20시점 뒤 $w^{20}$ | 0.00000095 | 1 | 3,325 |
| 일어나는 일 | 기울기 소실: 과거를 잊음 | 안정 | 기울기 폭주: 훈련이 무너짐 |

**장단기 기억**<span class="gloss">long short-term memory, LSTM</span>은 시점에서 시점으로 거의 그대로 복사되는 기억 셀과, 학습되는 게이트 세 개를 더한다. 망각 게이트는 셀에서 무엇을 지울지, 입력 게이트는 무엇을 쓸지, 출력 게이트는 신경망의 나머지에 무엇을 보여 줄지 정한다. LSTM은 2017년 무렵까지 언어와 음성의 표준이었지만, 순서대로 한 시점씩 읽어야 해서 느리고 아주 먼 연결은 어렵다. 14장의 주의 기제가 이 문제를 푼다.

::: tip 실습 · 합성곱, 풀링, 순환 유닛
8 × 8 이미지에 세로 경계 커널과 가로 경계 커널을 적용하고, 가중치의 수를 비교하고, 단순한 순환 유닛 $z_t = w z_{t-1} + x_t$가 과거의 입력을 얼마나 기억하는지 본다.
:::

<PyRunner>

```python
image = [[0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0]]
kernels = {"vertical edge": [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]],
           "horizontal edge": [[-1, -1, -1], [0, 0, 0], [1, 1, 1]]}
def convolve(img, k):                                       # 커널을 이미지 위로 미끄러뜨림
    n, m = len(img) - len(k) + 1, len(img[0]) - len(k[0]) + 1
    window = lambda r, c: sum(k[i][j] * img[r + i][c + j] for i in range(len(k)) for j in range(len(k[0])))
    return [[window(r, c) for c in range(m)] for r in range(n)]
relu = lambda fmap: [[max(0, v) for v in row] for row in fmap]
def max_pool(fmap):                                         # 2 x 2 블록마다 가장 큰 값
    return [[max(fmap[r][c], fmap[r][c + 1], fmap[r + 1][c], fmap[r + 1][c + 1])
             for c in range(0, len(fmap[0]) - 1, 2)] for r in range(0, len(fmap) - 1, 2)]
for name, k in kernels.items():
    fmap = relu(convolve(image, k))
    print(f"{name}: feature map after ReLU")
    for row in fmap:
        print("   ", " ".join(f"{v:2d}" for v in row))
    print("    after 2 x 2 max pooling:", max_pool(fmap))
# 가중치는 몇 개? 28 x 28 이미지와 은닉 유닛 100개, 또는 3 x 3 커널 8개
print("fully connected layer:", 28 * 28 * 100 + 100, "weights")
print("convolutional layer:  ", 3 * 3 * 8 + 8, "weights")
# 순환 유닛 z_t = w * z_(t-1) + x_t는 과거의 입력을 기억함
for w in (0.5, 1.0, 1.5):
    z, trace = 0.0, []
    for x in [1, 0, 0, 0, 0, 0]:
        z = w * z + x; trace.append(round(z, 3))
    print(f"w = {w}: states {trace}   gradient through 20 steps = w^20 = {w ** 20:.3g}")
```

</PyRunner>

## 13.4 보상으로부터의 학습

10장에서는 전이 모형 $P(s' \mid s, a)$와 보상 함수를 알고 MDP를 풀었다. **강화학습**<span class="gloss">reinforcement learning</span>에서는 에이전트가 둘 다 모르고, 행동한 뒤 다음 상태와 보상을 관찰할 뿐이다. 올바른 행동을 알려 주는 사람이 없고, 보상은 늦게 올 수 있다. 에이전트는 **에피소드**<span class="gloss">episode</span>(출발에서 종료까지의 시도)를 반복하며 배운다.

- **모형 기반**<span class="gloss">model-based</span>: 경험에서 전이 모형과 보상을 추정하고 그 모형으로 계획한다.
- **모형 없는**<span class="gloss">model-free</span>: 모형을 건너뛰고 효용이나 행동의 가치를 직접 학습한다.

## 13.5 수동적 강화학습

수동적 강화학습에서는 정책 $\pi$가 정해져 있고 에이전트는 각 상태의 효용 $U^\pi(s)$를 학습한다. 예로 복도 A → B → C를 쓴다. 목표에 닿으면 보상 +10, 그 밖의 걸음은 0이고 $\gamma = 0.9$이다. 참값은 $U(C) = 10$, $U(B) = 9$, $U(A) = 8.1$이다.

**직접 효용 추정**<span class="gloss">direct utility estimation</span>은 에피소드가 끝난 뒤, 방문한 상태마다 그 상태에서 끝까지 실제로 얻은 수익을 기록하고 여러 에피소드에 대해 평균한다. 에피소드가 끝날 때까지 배우지 못하고, 상태의 효용이 벨만 방정식으로 서로 묶여 있다는 사실을 쓰지 않는다.

**시간차 학습**<span class="gloss">temporal-difference learning, TD</span>은 걸음 $s \to s'$ 하나마다 갱신한다.

$$
U(s) \leftarrow U(s) + \alpha \big( r + \gamma\, U(s') - U(s) \big)
$$

괄호 안이 TD 오차이다. 한 걸음 경험한 뒤의 추정 $r + \gamma U(s')$에서 지금의 추정을 뺀 것이며, 모형이 필요 없다. $\alpha = 0.5$이고 모든 추정이 0에서 시작할 때 복도의 결과는 다음과 같다.

| | $U(A)$ | $U(B)$ | $U(C)$ |
| --- | --- | --- | --- |
| 에피소드 1 뒤 | 0 | 0 | 5 |
| 에피소드 2 뒤 | 0 | 2.25 | 7.5 |
| 에피소드 3 뒤 | 1.01 | 4.5 | 8.75 |
| 참값 | 8.1 | 9 | 10 |

추정이 다른 추정 위에 쌓이고(부트스트래핑), 보상에 대한 지식은 에피소드마다 한 상태씩 뒤로 옮겨 간다.

## 13.6 능동적 강화학습과 Q-learning

능동적 에이전트는 행동도 스스로 고른다. $U$에서 행동을 고르려면 모형이 필요하므로 행동의 가치를 학습한다. $Q(s, a)$는 $s$에서 $a$를 하고 그 뒤로 최적으로 행동할 때의 기대 수익이며, $U(s) = \max_a Q(s, a)$이고 가장 좋은 행동은 $\arg\max_a Q(s, a)$이다.

**Q-learning**은 관찰한 걸음 $(s, a, r, s')$마다 다음과 같이 갱신한다.

$$
Q(s, a) \leftarrow Q(s, a) + \alpha \big( r + \gamma \max_{a'} Q(s', a') - Q(s, a) \big)
$$

- 모형이 필요 없다. 모든 상태–행동 쌍을 충분히 방문하고 $\alpha$를 적절히 줄이면 최적의 $Q$로 수렴한다.
- **탐험**<span class="gloss">exploration</span>과 활용의 절충: 탐욕적 에이전트는 실제로 가장 좋은 행동을 영영 해 보지 못할 수 있고, 탐험만 하는 에이전트는 배운 것을 쓰지 못한다. **$\varepsilon$-탐욕**<span class="gloss">$\varepsilon$-greedy</span> 정책은 확률 $\varepsilon$으로 무작위 행동을, 그 밖에는 탐욕적 행동을 한다.
- Q-learning은 탐험하는 정책을 따르면서 탐욕적 정책에 대해 학습한다. 변형인 SARSA는 max 대신 실제로 다음에 한 행동을 쓴다.

::: info 연습 · 손으로 하는 Q-learning
칸 세 개짜리 복도 S1, S2, S3이 있다. S1에서 왼쪽으로 가면 구덩이(보상 −1, 종료), S3에서 오른쪽으로 가면 목표(보상 +1, 종료)이다. 다른 걸음의 보상은 0이고 이동은 결정적이다. 모든 $Q$ 값은 0에서 시작하고 $\alpha = 0.5$, $\gamma = 0.9$이다. 에이전트가 다음 여섯 걸음을 차례로 경험했다.

| 걸음 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 경험 | S2, 오른쪽, 0, S3 | S3, 오른쪽, +1, 종료 | S2, 오른쪽, 0, S3 | S3, 오른쪽, +1, 종료 | S2, 왼쪽, 0, S1 | S1, 왼쪽, −1, 종료 |

1. 걸음마다 Q-learning 갱신을 적용하라.
2. 여섯 걸음 뒤 각 칸의 탐욕적 행동은 무엇인가?
3. 걸음 1에서는 아무것도 바뀌지 않았는데 걸음 3에서는 바뀌었다. 왜 그런가?
:::

::: details 풀이 및 해설
1. 차례로 Q(S2, 오른쪽) = 0, Q(S3, 오른쪽) = 0.5, Q(S2, 오른쪽) = $0.5 \times 0.9 \times 0.5 = 0.225$, Q(S3, 오른쪽) = $0.5 + 0.5\,(1 - 0.5) = 0.75$, Q(S2, 왼쪽) = 0, Q(S1, 왼쪽) = −0.5.
2. S3: 오른쪽 (0.75 대 0). S2: 오른쪽 (0.225 대 0). S1: 오른쪽 (0 대 −0.5).
3. 걸음 1에서는 아직 보상을 본 적이 없어 뒤로 전할 것이 없었다. 걸음 3에서는 Q(S3, 오른쪽)이 이미 0.5였다. 방문할 때마다 정보가 한 걸음 뒤로 전해진다.
:::

### 표를 넘어서

$Q$ 값의 표는 상태가 적을 때만 통한다. 백개먼의 상태는 약 $10^{20}$개, 바둑은 약 $10^{170}$개이다. **함수 근사**<span class="gloss">function approximation</span>는 $Q(s, a)$를 신경망처럼 가중치를 가진 함수로 나타내고 TD 오차에 대한 경사 하강법으로 학습한다. 깊은 신경망을 쓰면 심층 강화학습이다.

| 시스템 | 연도 | 학습한 것 |
| --- | --- | --- |
| TD-Gammon | 1992 | 자기 자신과의 대국에서 TD 학습으로 최고 수준 인간 선수에 맞먹는 백개먼 |
| DQN | 2015 | Q-learning과 CNN으로 화면의 픽셀에서 수십 가지 아타리 비디오 게임 |
| AlphaGo, AlphaZero | 2016–2017 | 깊은 신경망, 자기 대국, 몬테카를로 트리 탐색을 결합해 바둑, 체스, 쇼기 |

강화학습은 시도가 아주 많이 필요하고, 보상이 우리가 정말 원하는 것을 말해야 한다. 에이전트는 주어진 보상을 최대화할 뿐 그 뒤의 의도를 최대화하지 않는다.

::: tip 실습 · 격자에서의 Q-learning
10장의 4 × 3 격자에서 Q-learning을 실행한다. 5,000 에피소드 뒤의 탐욕적 정책은 가치 반복의 최적 정책과 같고, 값은 가치 반복의 효용에 가깝지만 잡음이 있다.
:::

<PyRunner>

```python
import random
W, H, WALL, TERMINAL = 4, 3, {(3, 2)}, {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
start_states = [s for s in states if s not in TERMINAL]
def go(s, direction):
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def step(s, a, rnd):                                        # 환경: 에이전트는 안을 들여다볼 수 없음
    u = rnd.random()
    return -0.04, go(s, a if u < 0.8 else SIDES[a][0] if u < 0.9 else SIDES[a][1])
def q_learning(episodes, alpha=0.1, epsilon=0.1, gamma=0.9, seed=1):
    rnd = random.Random(seed)
    Q = {(s, a): 0.0 for s in start_states for a in MOVE}
    for _ in range(episodes):
        s = rnd.choice(start_states)
        while s not in TERMINAL:                            # 엡실론-탐욕: 가끔 무작위 행동
            a = rnd.choice(list(MOVE)) if rnd.random() < epsilon else max(MOVE, key=lambda a: Q[(s, a)])
            r, s2 = step(s, a, rnd)
            future = TERMINAL[s2] if s2 in TERMINAL else max(Q[(s2, b)] for b in MOVE)
            Q[(s, a)] += alpha * (r + gamma * future - Q[(s, a)])              # Q-learning 갱신
            s = s2
    return Q
def cell(Q, s):
    if s not in start_states:
        return f"   {TERMINAL[s]:+.0f}       " if s in TERMINAL else "   wall     "
    best = max(MOVE, key=lambda a: Q[(s, a)])
    return f"{Q[(s, best)]:6.3f} {best:5s}"
def show(Q):
    for y in (3, 2, 1):
        print("   " + " | ".join(cell(Q, (x, y)) for x in range(1, W + 1)))
for episodes in (10, 100, 5000):
    print(f"after {episodes} episodes"); show(q_learning(episodes))
```

</PyRunner>

## 요약

- 합성곱 신경망은 국소 연결과 가중치 공유를 쓴다. 합성곱 층의 가중치 수는 이미지의 크기와 무관하다.
- 깊은 신경망의 일반화에는 가중치 감쇠, 드롭아웃, 조기 종료, 데이터 증강, 그리고 더 많은 데이터가 도움이 된다.
- 순환 신경망은 은닉 상태를 유지하며 시간에 대해 가중치를 공유한다. 긴 순차 데이터에서는 기울기가 사라지거나 폭주하고, LSTM이 이를 줄인다.
- 강화학습에서 에이전트는 모형을 모르는 채로 보상에서 배운다.
- 시간차 학습은 상태의 추정값을 보상에 다음 상태의 추정값을 더한 쪽으로 옮긴다. Q-learning은 같은 방식으로 행동의 가치를 학습한다.
- 에이전트는 탐험과 활용의 균형을 잡아야 하고, 큰 문제에서는 표를 신경망 같은 함수로 바꾼다.
