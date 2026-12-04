# 10 · 시간적 추론과 의사결정

> 🌐 [English notes](../lecture-notes-en/chapter-10) · 슬라이드: [W10 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-10/) · [W10 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-10-ko/) · 교재 14.1–14.3절, 16.1–16.2절, 17.1–17.2절

> 시간에 따라 변하는 숨겨진 상태는 은닉 마르코프 모형으로 나타내고, 예측과 갱신을 반복해서 현재에 대한 믿음을 유지한다. 행동의 결과가 확률적이고 보상이 나중에 오는 문제는 마르코프 결정 과정으로 나타내며, 벨만 방정식을 가치 반복으로 풀어 모든 상태에서의 최적 행동을 구한다.

## 10.1 시간과 불확실성

9장의 네트워크는 정적인 세계를 기술했다. 많은 문제는 동적이다. 상태가 시간에 따라 바뀌고 증거가 한 단계씩 들어온다. 시간을 이산적인 단계 $t = 0, 1, 2, \ldots$로 나누고, 시점마다 **상태 변수** $\mathbf{X}_t$(숨겨짐)와 **증거 변수** $\mathbf{E}_t$(관측됨)를 둔다.

예: 같은 반 친구가 오늘 피곤한가? 상태 $\textit{Tired}_t$는 직접 볼 수 없고, 증거 $\textit{Yawn}_t$(수업 시간에 하품을 하는가)만 본다.

### 마르코프 연쇄

- **마르코프 가정**<span class="gloss">Markov assumption</span>: 현재 상태는 바로 이전 상태에만 의존한다. $\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{0:t-1}) = \mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$.
- $\mathbf{P}(\mathbf{X}_t \mid \mathbf{X}_{t-1})$이 **전이 모형**<span class="gloss">transition model</span>이다. 과정이 **정상적**<span class="gloss">stationary</span>이라고 가정하면 모든 $t$에서 같은 전이 모형이 성립한다.
- 이런 상태의 순서가 **마르코프 연쇄**<span class="gloss">Markov chain</span>이다.

| $\textit{Tired}_{t-1}$ | $P(\textit{tired}_t \mid \textit{Tired}_{t-1})$ |
| --- | --- |
| 참 | 0.7 |
| 거짓 | 0.2 |

증거가 없으면 예측만 할 수 있다. $P(\textit{tired}_0) = 0.3$에서 시작하면 $P(\textit{tired}_1) = 0.7 \times 0.3 + 0.2 \times 0.7 = 0.35$, 이어서 0.375, 0.3875로 가며 **정상 분포**<span class="gloss">stationary distribution</span> $P(\textit{tired}) = 0.4$로 수렴한다($p = 0.7p + 0.2(1 - p)$의 해).

### 은닉 마르코프 모형

**은닉 마르코프 모형**<span class="gloss">hidden Markov model, HMM</span>에서는 상태가 숨겨져 있고 상태에 의존하는 증거만 본다. **센서 마르코프 가정**에 따라 증거는 현재 상태에만 의존하며, $\mathbf{P}(\mathbf{E}_t \mid \mathbf{X}_t)$가 **센서 모형**<span class="gloss">sensor model</span>이다. 예제에서는 $P(\textit{yawn} \mid \textit{tired}) = 0.8$, $P(\textit{yawn} \mid \neg \textit{tired}) = 0.1$이다.

HMM은 사전 분포, 전이 모형, 센서 모형으로 정해지는 베이즈 네트워크이며 결합 분포는 곱이다.

$$
\mathbf{P}(\mathbf{X}_{0:t}, \mathbf{E}_{1:t}) = \mathbf{P}(\mathbf{X}_0) \prod_{i=1}^{t} \mathbf{P}(\mathbf{X}_i \mid \mathbf{X}_{i-1})\, \mathbf{P}(\mathbf{E}_i \mid \mathbf{X}_i)
$$

## 10.2 필터링

| 과제 | 계산하는 것 | 예제에서의 질문 |
| --- | --- | --- |
| **필터링**<span class="gloss">filtering</span> | $\mathbf{P}(\mathbf{X}_t \mid \mathbf{e}_{1:t})$ | 지금까지의 하품을 보면 오늘 피곤한가? |
| **예측**<span class="gloss">prediction</span> | $\mathbf{P}(\mathbf{X}_{t+k} \mid \mathbf{e}_{1:t})$, $k > 0$ | 사흘 뒤에 피곤할까? |
| **평활화**<span class="gloss">smoothing</span> | $\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t})$, $k < t$ | 그 뒤에 본 것까지 고려하면 지난 월요일에 피곤했던 것일까? |
| **가장 그럴듯한 설명**<span class="gloss">most likely explanation</span> | $\arg\max_{\mathbf{x}_{1:t}} P(\mathbf{x}_{1:t} \mid \mathbf{e}_{1:t})$ | 어떤 순서가 하품을 가장 잘 설명하는가? |

필터링은 현재에 대한 **믿음 상태**<span class="gloss">belief state</span>를 주며, 재귀적으로 계산할 수 있다(**전방 알고리즘**).

$$
\mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{e}_{1:t+1}) = \alpha\, \mathbf{P}(\mathbf{e}_{t+1} \mid \mathbf{X}_{t+1}) \sum_{\mathbf{x}_t} \mathbf{P}(\mathbf{X}_{t+1} \mid \mathbf{x}_t)\, P(\mathbf{x}_t \mid \mathbf{e}_{1:t})
$$

- **예측**: 현재의 믿음을 전이 모형에 통과시킨다.
- **갱신**: 들어온 증거에 대한 센서 모형을 곱하고 정규화한다.

1일에 하품을 보면: 예측 $P(\textit{tired}_1) = 0.35$, 갱신 $\alpha \langle 0.8 \times 0.35,\; 0.1 \times 0.65 \rangle = \alpha \langle 0.28, 0.065 \rangle = \langle 0.812, 0.188 \rangle$. 순서가 아무리 길어도 단계마다의 비용은 일정하다.

::: info 연습 · 손으로 하는 필터링
1일(하품) 이후의 믿음은 $P(\textit{tired}_1 \mid \textit{yawn}_1) = 0.812$이다.

1. 2일에 또 하품을 한다. $P(\textit{tired}_2 \mid \textit{yawn}_1, \textit{yawn}_2)$를 구하라.
2. 대신 2일에 하품이 없었다면 $P(\textit{tired}_2 \mid \textit{yawn}_1, \neg \textit{yawn}_2)$는 얼마인가?
3. 하품을 두 번 본 뒤 3일에는 아무것도 관측하지 못했다. $P(\textit{tired}_3 \mid \textit{yawn}_1, \textit{yawn}_2)$는 얼마인가?
4. 더 강한 증거는 하품인가, 하품이 없는 것인가?
:::

::: details 풀이 및 해설
먼저 예측한다: $0.7 \times 0.812 + 0.2 \times 0.188 = 0.606$.

1. $\alpha \langle 0.8 \times 0.606,\; 0.1 \times 0.394 \rangle = \alpha \langle 0.485, 0.039 \rangle = \langle 0.925, 0.075 \rangle$
2. $\alpha \langle 0.2 \times 0.606,\; 0.9 \times 0.394 \rangle = \alpha \langle 0.121, 0.355 \rangle = \langle 0.255, 0.745 \rangle$
3. 증거가 없으면 예측만 한다: $0.7 \times 0.925 + 0.2 \times 0.075 = 0.662$. 믿음은 정상 분포의 값 0.4 쪽으로 되돌아간다.
4. 하품은 피곤 쪽으로 오즈를 $0.8 / 0.1 = 8$배로, 하품이 없으면 쉰 쪽으로 $0.9 / 0.2 = 4.5$배로 만든다. 하품이 더 강한 증거이다.
:::

## 10.3 예측, 평활화, 가장 그럴듯한 순서

- **예측**은 갱신 단계가 없는 필터링이다. 하품 두 번 이후 0.925, 0.662, 0.531, 0.466으로 가며 0.4에 수렴한다.
- **평활화**는 양쪽의 증거로 과거의 상태를 추정한다. 전방 메시지(필터링된 믿음)와, $t$에서 $k$로 거슬러 가는 재귀로 계산하는 후방 메시지를 곱한다(**전방–후방 알고리즘**).

$$
\mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:t}) = \alpha\, \mathbf{P}(\mathbf{X}_k \mid \mathbf{e}_{1:k})\, \mathbf{P}(\mathbf{e}_{k+1:t} \mid \mathbf{X}_k)
$$

- **비터비 알고리즘**<span class="gloss">Viterbi algorithm</span>은 가장 그럴듯한 상태의 순서를 찾는다. 합 대신 최댓값을 쓰는 전방 알고리즘이다. 상태마다 그 상태에서 끝나는 가장 좋은 경로의 확률과 그 경로가 온 이전 상태를 기억하고, 마지막에 포인터를 거꾸로 따라간다.

$$
m_{t+1}(\mathbf{x}_{t+1}) = P(\mathbf{e}_{t+1} \mid \mathbf{x}_{t+1}) \max_{\mathbf{x}_t} P(\mathbf{x}_{t+1} \mid \mathbf{x}_t)\, m_t(\mathbf{x}_t)
$$

예: 닷새 동안 하품, 하품, 하품 없음, 하품, 하품.

| 날 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 필터링 $P(\textit{tired})$ | 0.812 | 0.925 | 0.304 | 0.813 | 0.925 |
| 평활화 $P(\textit{tired})$ | 0.909 | 0.910 | 0.564 | 0.914 | 0.925 |
| 가장 그럴듯한 순서 | 피곤 | 피곤 | 피곤 | 피곤 | 피곤 |

3일 당일에는 필터가 "아마 쉬었을 것"이라고 했지만, 앞뒤 날까지 보면 하품이 없던 하루가 낀 피곤한 한 주가 가장 좋은 설명이다. 슬라이드의 playground에서 증거를 바꿔 가며 세 결과를 비교할 수 있다.

::: tip 실습 · 필터링, 평활화, 비터비
하품 모델에서 전방 알고리즘, 전방–후방 알고리즘, 비터비 알고리즘을 만들고 닷새의 증거에 적용합니다.
:::

<PyRunner>

```python
prior = 0.3                                    # P(0일에 피곤)
trans = {True: 0.7, False: 0.2}                # P(오늘 피곤 | 어제 피곤했는가)
sensor = {True: 0.8, False: 0.1}               # P(하품 | 피곤한가)
def likelihood(yawn, tired):
    return sensor[tired] if yawn else 1 - sensor[tired]
def forward(belief, yawn):                     # 필터링 한 단계: 예측, 갱신, 정규화
    predicted = trans[True] * belief + trans[False] * (1 - belief)
    a, b = likelihood(yawn, True) * predicted, likelihood(yawn, False) * (1 - predicted)
    return a / (a + b)
def smooth(evidence):                          # 전방–후방 알고리즘
    f, filtered = prior, []
    for yawn in evidence: f = forward(f, yawn); filtered.append(f)
    b, smoothed = (1.0, 1.0), [0.0] * len(evidence)          # (피곤, 쉼)에 대한 후방 메시지
    for k in range(len(evidence) - 1, -1, -1):
        a, c = filtered[k] * b[0], (1 - filtered[k]) * b[1]
        smoothed[k] = a / (a + c)
        lt, lr = likelihood(evidence[k], True) * b[0], likelihood(evidence[k], False) * b[1]
        b = (lt * trans[True] + lr * (1 - trans[True]), lt * trans[False] + lr * (1 - trans[False]))
    return filtered, smoothed
def viterbi(evidence):
    m, pointers = {True: prior, False: 1 - prior}, []
    step = lambda prev, cur: trans[prev] if cur else 1 - trans[prev]
    for yawn in evidence:
        best = {x: max((True, False), key=lambda p: m[p] * step(p, x)) for x in (True, False)}
        m = {x: likelihood(yawn, x) * m[best[x]] * step(best[x], x) for x in (True, False)}
        pointers.append(best)
    x = max(m, key=m.get); path = [x]
    for best in reversed(pointers[1:]): x = best[x]; path.append(x)
    return path[::-1]
evidence = [True, True, False, True, True]     # 하품, 하품, 하품 없음, 하품, 하품
filtered, smoothed = smooth(evidence)
print("filtered:", [round(p, 3) for p in filtered])
print("smoothed:", [round(p, 3) for p in smoothed])
print("most likely sequence:", ["tired" if x else "rested" for x in viterbi(evidence)])
```

</PyRunner>

## 10.4 효용과 순차적 결정

불확실한 결과 앞에서 에이전트는 **기대 효용이 최대**인 행동을 고른다: $EU(a) = \sum_{s'} P(\text{RESULT}(a) = s')\, U(s')$.

- 효용 함수는 에이전트의 **선호**<span class="gloss">preference</span>에서 온다. **복권**<span class="gloss">lottery</span>(확률이 붙은 결과들) 사이의 선호가 이행성과 같은 일관성 규칙을 따르면, 에이전트가 기대 효용을 최대화하는 것처럼 행동하게 되는 함수 $U$가 존재한다.
- 효용은 돈이 아니다. 대부분의 사람은 동전을 던져 100만 원을 받는 것보다 확실한 50만 원을 선호한다(**위험 회피**<span class="gloss">risk aversion</span>).
- 효용은 양의 선형 변환까지만 정해진다.

### 마르코프 결정 과정

예: 4 × 3 격자의 로봇. (4,3)에 도착하면 +1, (2,3)에 들어가면 −1을 받고 끝난다. (3,2)는 벽이다. 의도한 방향으로 갈 확률이 0.8이고 양옆으로 미끄러질 확률이 각각 0.1이다. 벽에 부딪히면 제자리에 있다.

**마르코프 결정 과정**<span class="gloss">Markov decision process, MDP</span>은 상태의 집합 $S$, 각 상태의 행동, 전이 모형 $P(s' \mid s, a)$, 보상 함수 $R(s, a, s')$로 이루어진다. 예제에서는 종료 상태가 아닌 곳에서의 모든 전이에 보상 −0.04가 있다.

- MDP의 해는 **정책**<span class="gloss">policy</span> $\pi$이다. 모든 상태에 대해 행동 $\pi(s)$를 준다. 미끄러지면 다른 곳에 가 있으므로 고정된 행동 순서로는 풀 수 없다.
- 순서의 효용은 **할인**<span class="gloss">discounting</span>된 보상의 합이다. 할인 인자는 $0 \le \gamma \le 1$이다.

$$
U(s_0, a_0, s_1, \ldots) = R(s_0, a_0, s_1) + \gamma R(s_1, a_1, s_2) + \gamma^2 R(s_2, a_2, s_3) + \cdots
$$

- $\gamma < 1$이고 보상이 유계이면 무한한 순서에서도 합이 유한하다.
- **상태의 효용** $U(s)$는 $s$에서 출발해 최적으로 행동할 때 받는 할인된 보상 합의 기댓값이다.

## 10.5 벨만 방정식과 가치 반복

상태의 효용은 이웃 상태의 효용과 연결된다. 이것이 **벨만 방정식**<span class="gloss">Bellman equation</span>이다.

$$
U(s) = \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U(s') \big]
$$

효용을 알면 최적 정책은 한 단계만 내다보면 된다: $\pi^*(s) = \arg\max_{a} \sum_{s'} P(s' \mid s, a)\, [R(s, a, s') + \gamma\, U(s')]$.

$\gamma = 0.9$, 보상 −0.04일 때 격자의 효용과 최적 정책:

| $y$ | $x = 1$ | $x = 2$ | $x = 3$ | $x = 4$ |
| --- | --- | --- | --- | --- |
| 3 | 0.035 ↓ | −1 | 0.829 → | +1 |
| 2 | 0.225 ↓ | 0.302 ↓ | 벽 | 0.829 ↑ |
| 1 | 0.302 → | 0.409 → | 0.535 → | 0.665 ↑ |

**가치 반복**<span class="gloss">value iteration</span>은 모든 상태에서 $U_0(s) = 0$으로 시작해 **벨만 갱신**을 모든 상태에 한꺼번에 적용하는 일을 반복한다.

$$
U_{i+1}(s) \leftarrow \max_{a} \sum_{s'} P(s' \mid s, a)\, \big[ R(s, a, s') + \gamma\, U_i(s') \big]
$$

| 반복 | (3,3) | (4,2) | (3,1) | (1,1) |
| --- | --- | --- | --- | --- |
| 1 | −0.040 | −0.040 | −0.040 | −0.040 |
| 2 | 0.673 | 0.673 | −0.076 | −0.076 |
| 5 | 0.828 | 0.828 | 0.412 | −0.164 |
| 26 (수렴) | 0.829 | 0.829 | 0.535 | 0.302 |

정보는 보상에서 바깥쪽으로 반복마다 한 걸음씩 퍼진다. $\gamma < 1$이면 갱신은 **축약**이어서 가치 반복은 언제나 벨만 방정식의 유일한 해로 수렴한다.

::: info 연습 · 손으로 하는 벨만 갱신
위 표의 효용을 쓴다. 상태 (1,3)의 오른쪽 이웃은 −1 상태이고, 위와 왼쪽은 벽이다.

1. 행동 "아래"의 값 $\sum_{s'} P(s' \mid s, a)\, [R + \gamma U(s')]$를 구하라.
2. 행동 "위"의 값을 구하라.
3. "왼쪽"의 값은 0.009, "오른쪽"의 값은 −0.737이다. 최적 행동과 $U(1,3)$은 무엇인가?
4. 벽 쪽으로 가는 "왼쪽"이 "위"보다 나은 이유는 무엇인가?
:::

::: details 풀이 및 해설
결과마다의 $R + \gamma U(s')$: (1,2)로 이동하면 $-0.04 + 0.9 \times 0.225 = 0.1625$, (1,3)에 머물면 $-0.04 + 0.9 \times 0.035 = -0.0085$, (2,3)에 들어가면 $-0.04 + 0.9 \times (-1) = -0.94$.

1. $0.8 \times 0.1625 + 0.1 \times (-0.0085) + 0.1 \times (-0.94) = 0.035$
2. $0.9 \times (-0.0085) + 0.1 \times (-0.94) = -0.102$
3. 최적 행동은 아래이고 $U(1,3) = 0.035$이다.
4. 둘 다 대부분 벽에 부딪힌다. 그러나 "위"에서 미끄러지면 −1로 들어갈 수 있고, "왼쪽"에서 미끄러지면 위(벽)나 아래(좋은 칸)로 간다. "왼쪽"에는 −1에 들어갈 위험이 없다.
:::

### 효용에서 정책으로

최적 정책은 위험과 보상 사이의 균형에 달려 있다.

| 걸음마다의 보상 | (1,3)에서의 정책 | 행동 |
| --- | --- | --- |
| 0 | 아래, $U = 0.254$ | 서두를 이유가 없어 멀지만 안전한 길로 돌아간다 |
| −0.04 | 아래, $U = 0.035$ | 같은 경로, 효용만 낮아진다 |
| −0.5 | 오른쪽(−1로 들어감), $U = -1.53$ | 사는 비용이 너무 커서 당장 끝내는 편이 낫다 |

- **정책 반복**<span class="gloss">policy iteration</span>은 정책 평가(현재 정책의 효용 계산, 선형 방정식)와 정책 개선(그 효용으로 가장 좋은 행동 선택)을 번갈아 한다.
- 두 알고리즘 모두 전이 확률과 보상이라는 모델이 필요하다. 모델을 모르면 경험에서 배워야 하며, 그것이 13장의 강화학습이다.

::: tip 실습 · 파이썬으로 만든 가치 반복
격자 MDP에서 가치 반복을 실행하고 효용과 정책을 출력합니다. 걸음마다의 보상을 −0.04에서 −0.5로 바꾸면 정책이 어떻게 달라지는지 봅니다.
:::

<PyRunner>

```python
W, H, WALL = 4, 3, {(3, 2)}
TERMINAL = {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
def go(s, direction):                                     # 결정적 이동; 벽에 부딪히면 제자리
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def q_value(s, a, U, reward, gamma, slip=0.1):            # s'에 대한 합: P(s' | s, a) [R + gamma U(s')]
    outcomes = [(a, 1 - 2 * slip), (SIDES[a][0], slip), (SIDES[a][1], slip)]
    return sum(p * (reward + gamma * U[go(s, d)]) for d, p in outcomes)
def value_iteration(reward=-0.04, gamma=0.9, eps=1e-6):
    U, iterations = {s: 0.0 for s in states}, 0
    while True:
        best = lambda s: max(q_value(s, a, U, reward, gamma) for a in MOVE)       # 벨만 갱신
        new = {s: TERMINAL[s] if s in TERMINAL else best(s) for s in states}
        iterations += 1
        if max(abs(new[s] - U[s]) for s in states) < eps:
            return new, iterations
        U = new
def show(reward):
    U, n = value_iteration(reward)
    policy = {s: max(MOVE, key=lambda a: q_value(s, a, U, reward, 0.9)) for s in states if s not in TERMINAL}
    print(f"reward per step {reward}: converged after {n} iterations")
    for y in (3, 2, 1):
        cell = lambda x: f"{U[(x, y)]:6.3f} {policy.get((x, y), ''):5s}" if (x, y) in states else "   wall     "
        print("   " + " | ".join(cell(x) for x in range(1, W + 1)))
show(-0.04)
show(-0.5)
```

</PyRunner>

## 요약

- 시간 모형은 시점마다 상태 변수와 증거 변수를 두고, 마르코프 가정과 정상적인 전이 모형으로 유한하게 유지한다.
- 필터링은 예측과 갱신을 반복해서 현재에 대한 믿음을 유지한다. 평활화는 나중의 증거로 과거의 추정을 개선하고, 비터비 알고리즘은 가장 그럴듯한 상태의 순서를 찾는다.
- 합리적인 에이전트는 기대 효용을 최대화한다. 마르코프 결정 과정의 해는 모든 상태에 대한 행동인 정책이다.
- 벨만 방정식은 상태의 효용을 후속 상태의 효용과 연결하고, 가치 반복은 갱신을 반복해서 그것을 푼다.
- 최적 정책은 효용에서 한 단계 내다보기로 나오며, 위험과 보상의 균형을 잡는다.
