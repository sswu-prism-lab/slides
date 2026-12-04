# 4 · 게임 탐색과 제약 충족

> 🌐 [English notes](../lecture-notes-en/chapter-04) · 슬라이드: [W04 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-4/) · [W04 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-4-ko/) · 교재 5.4–5.5절, 6.1–6.2절

> 평가 함수를 만들기 어려운 게임에서는 끝까지 두어 본 결과의 평균으로 국면의 가치를 추정한다. 상태를 변수와 제약으로 기술하면, 탐색하기 전에 추론만으로 불가능한 값을 제거할 수 있다.

## 4.1 몬테카를로 트리 탐색

- 알파–베타 탐색에 차단과 평가 함수를 결합하는 방법은 바둑에서 통하지 않는다. **분기 계수**가 361에서 시작해서 4~5플라이가 한계이고, 좋은 평가 함수를 만들기 어렵기 때문이다.
- **몬테카를로 트리 탐색**<span class="gloss">Monte Carlo tree search, MCTS</span>은 국면을 특징으로 평가하지 않고, 그 국면에서 끝까지 여러 판을 두어 본 결과를 평균한다.
- **플레이아웃**<span class="gloss">playout</span>은 주어진 국면에서 종료 상태까지 게임을 두는 것이다. 수는 빠른 **플레이아웃 정책**<span class="gloss">playout policy</span>으로 고르며, 가장 단순하게는 무작위로 고른다. 승을 1, 패를 0으로 두면 국면의 가치는 승률(승 / 플레이아웃 수)이다.
- 둘 수 있는 수마다 같은 횟수의 플레이아웃을 실행하는 **순수 몬테카를로 탐색**<span class="gloss">pure Monte Carlo search</span>은 분명히 나쁜 수에도 플레이아웃을 낭비한다. 유망한 수에 더 많은 플레이아웃을 쓰는 **선택 정책**<span class="gloss">selection policy</span>과, 그 수들을 따라 깊어지는 탐색 트리가 필요하다.

### 네 단계

MCTS는 시간이 허락하는 동안 다음 네 단계를 반복한다. 트리의 각 노드는 그 노드를 지난 플레이아웃의 수와 그중 이긴 횟수를 저장한다.

| 단계 | 내용 |
| --- | --- |
| **선택**<span class="gloss">selection</span> | 루트에서 시작해 선택 정책에 따라 자식을 골라 트리의 잎까지 내려간다 |
| **확장**<span class="gloss">expansion</span> | 그 잎에 새 자식 노드 하나를 추가한다 |
| **시뮬레이션**<span class="gloss">simulation</span> | 새 노드에서 게임 끝까지 플레이아웃을 실행한다 |
| **결과 역전파**<span class="gloss">back-propagation</span> | 플레이아웃의 결과로 루트까지의 경로에 있는 모든 노드의 통계를 갱신한다 |

반복이 끝나면 루트에서 플레이아웃 수가 가장 많은 수를 둔다. 승률이 가장 높은 수보다 통계적으로 더 믿을 수 있다.

## 4.2 선택 정책: UCB1

선택 단계에서는 두 목표가 충돌한다. **활용**<span class="gloss">exploitation</span>은 지금까지 승률이 가장 좋은 자식을 따라가는 것이고, **탐험**<span class="gloss">exploration</span>은 플레이아웃이 적어서 승률을 아직 믿을 수 없는 자식을 시도하는 것이다. **UCB1** 공식이 둘을 결합한다.

$$
\text{UCB1}(n) = \frac{U(n)}{N(n)} + C \sqrt{\frac{\ln N(\text{Parent}(n))}{N(n)}}
$$

- $U(n)$은 $n$을 지난 플레이아웃 중 이긴 횟수, $N(n)$은 플레이아웃의 수이다.
- 첫 항은 승률(활용)이고, 둘째 항은 $n$의 플레이아웃이 부모에 비해 적을 때 커지는 탐험 항이다.
- $C$는 둘 사이의 균형을 정한다. 이론적으로는 $C = \sqrt{2}$이고 실제로는 게임마다 조정한다.
- UCB1을 선택 정책으로 쓰는 MCTS를 **UCT**라고 한다. 플레이아웃이 충분하면 미니맥스의 결정으로 수렴한다.

::: info 연습 · 손으로 하는 UCB1
루트에서 플레이아웃을 20번 했고, 세 자식의 통계(승 / 플레이아웃 수)는 A가 9 / 12, B가 3 / 5, C가 1 / 3이다. $C = \sqrt{2} \approx 1.414$, $\ln 20 \approx 3.0$을 사용한다.

1. 각 자식의 UCB1 값을 계산하라. 다음 플레이아웃에서 어느 자식이 선택되는가?
2. 그 플레이아웃이 패배였다면($\ln 21 \approx 3.04$), 그다음에는 어느 자식이 선택되는가?
3. 지금 탐색을 멈춘다면 어느 수를 두는가?
:::

::: details 풀이 및 해설
1. A: $0.75 + 1.414\sqrt{3.0/12} = 0.75 + 0.71 = 1.46$. B: $0.60 + 1.414\sqrt{3.0/5} = 0.60 + 1.09 = 1.69$. C: $0.33 + 1.414\sqrt{3.0/3} = 0.33 + 1.41 = 1.75$. C가 선택된다. 승률은 가장 나쁘지만 플레이아웃이 3번뿐이어서 그 추정값을 믿을 수 없기 때문이다.
2. C는 1 / 4가 되어 UCB1이 $0.25 + 1.414\sqrt{3.04/4} = 1.48$이 된다. A와 B는 1.46과 1.70으로 거의 변하지 않으므로 B가 선택된다.
3. 플레이아웃이 가장 많은 A를 둔다. 탐험은 다음에 어디를 볼지를 정할 뿐, 어느 수를 둘지를 정하지 않는다.
:::

### MCTS의 장단점

- 평가 함수가 필요 없고, 트리가 유망한 수를 따라서만 자라므로 큰 분기 계수에 대처한다. 언제든 멈출 수 있는 **애니타임**<span class="gloss">anytime</span> 알고리즘이며, 플레이아웃 한 번의 시간은 게임 길이에 비례한다.
- 탐색이 무작위여서 결정적인 한 수를 놓칠 수 있고, 분명히 이긴 국면에서도 많은 플레이아웃이 필요하다.
- AlphaGo와 AlphaZero는 신경망이 선택 단계에서 수를 제안하고 국면의 가치를 추정하도록 해서 MCTS와 결합했다.

슬라이드의 playground에서 탐험 상수 $C$를 바꾸며 실험하면, $C = 0$(탐욕적)일 때는 가장 좋은 수를 고르는 비율이 약 50%에 그치고 $C$가 0.7에서 1.4 사이일 때 90%를 넘는 것을 볼 수 있다.

::: tip 실습 · 님 게임을 푸는 MCTS
돌 더미에서 번갈아 1~3개를 가져가고 마지막 돌을 가져가는 쪽이 이기는 님 게임입니다. 상대에게 4의 배수를 남기는 것이 최선이므로, 돌이 10개이면 2개를 가져가야 합니다. MCTS는 게임의 규칙과 무작위 플레이아웃만으로 이 수를 찾습니다.
:::

<PyRunner>

```python
import math, random
rnd = random.Random(0)
# 님: 돌 더미에서 한 번에 1, 2, 3개를 가져가고, 마지막 돌을 가져가는 쪽이 이긴다.
class Node:
    def __init__(self, pile, parent=None, move=None):
        self.pile, self.parent, self.move = pile, parent, move
        self.children, self.wins, self.visits = [], 0, 0
        self.untried = [m for m in (1, 2, 3) if m <= pile]
def ucb1(n, C=1.4):
    return n.wins / n.visits + C * math.sqrt(math.log(n.parent.visits) / n.visits)
def mcts(pile, playouts):
    root = Node(pile)
    for _ in range(playouts):
        node = root
        while not node.untried and node.children:             # 1. 선택
            node = max(node.children, key=ucb1)
        if node.untried:                                      # 2. 확장
            m = node.untried.pop(); child = Node(node.pile - m, node, m)
            node.children.append(child); node = child
        p, turn = node.pile, 0                                # 3. 무작위 수로 시뮬레이션
        while p > 0:
            p -= rnd.randint(1, min(3, p)); turn += 1
        win = turn % 2 == 0                                   # `node`로 들어오는 수를 둔 쪽이 이겼는가?
        while node:                                           # 4. 결과 역전파
            node.visits += 1; node.wins += win
            win = not win; node = node.parent
    return root
root = mcts(10, 3000)
for c in sorted(root.children, key=lambda c: c.move):
    print(f"take {c.move}: playouts {c.visits:5d}   win rate {c.wins / c.visits:.2f}")
print("chosen move: take", max(root.children, key=lambda c: c.visits).move)
```

</PyRunner>

## 4.3 확률 게임

백개먼처럼 주사위를 쓰는 **확률 게임**<span class="gloss">stochastic game</span>에서는 게임 트리에 **우연 노드**<span class="gloss">chance node</span>를 넣는다. 우연 노드의 값은 자식 값의 기댓값이다. MAX, MIN, 우연 노드의 값을 이렇게 계산하는 것이 **기대 미니맥스**<span class="gloss">expectiminimax</span>이다.

$$
\text{EXPECTIMINIMAX}(s) = \begin{cases} \text{UTILITY}(s, \text{MAX}) & s\text{가 종료 상태} \\ \max_a \text{EXPECTIMINIMAX}(\text{RESULT}(s, a)) & \text{MAX의 차례} \\ \min_a \text{EXPECTIMINIMAX}(\text{RESULT}(s, a)) & \text{MIN의 차례} \\ \sum_r P(r)\, \text{EXPECTIMINIMAX}(\text{RESULT}(s, r)) & \text{우연 노드} \end{cases}
$$

예: MAX가 수 $a_1$과 $a_2$ 중에서 고르고, 각 수 뒤에 확률 0.5씩의 두 결과가 있으며, 그 아래 MIN 노드의 잎이 왼쪽부터 (4, 8), (6, 2), (10, 1), (7, 9)이다. MIN 노드의 값은 4, 2, 1, 7이고, $a_1$의 기댓값은 $0.5 \times 4 + 0.5 \times 2 = 3$, $a_2$의 기댓값은 $0.5 \times 1 + 0.5 \times 7 = 4$이다. MAX는 $a_2$를 고른다.

- 주사위의 서로 다른 결과가 $n$가지이면 시간은 $O(b^m n^m)$이다. 백개먼은 $n = 21$, $b \approx 20$이어서 3플라이만 해도 약 $7 \times 10^7$개의 노드이다.
- 미니맥스에서는 잎 값의 순서만 중요하지만, 우연 노드가 있으면 값을 평균하므로 크기가 중요하다. 수 $a_1$이 확률 0.9와 0.1로 값 2와 3에, 수 $a_2$가 값 1과 4에 이른다고 하자.

| 잎의 값 | $a_1$의 기댓값 | $a_2$의 기댓값 | 최선의 수 |
| --- | --- | --- | --- |
| 1, 2, 3, 4 | 2.1 | 1.3 | $a_1$ |
| 1, 10, 20, 300 (순서는 같음) | 11 | 30.9 | $a_2$ |

따라서 평가 함수는 이길 확률(또는 기대 효용)의 양의 선형 변환이어야 한다.

::: info 연습 · 손으로 하는 기대 미니맥스
위의 예에서 각 우연 노드의 왼쪽 결과의 확률이 0.8, 오른쪽 결과의 확률이 0.2로 바뀐다.

1. 두 우연 노드의 기댓값을 구하라. MAX는 어느 수를 고르는가?
2. 확률이 0.5였을 때와 답이 달라졌는가? 왜 그런가?
:::

::: details 풀이 및 해설
1. $a_1$: $0.8 \times 4 + 0.2 \times 2 = 3.6$, $a_2$: $0.8 \times 1 + 0.2 \times 7 = 2.2$. MAX는 $a_1$을 고른다.
2. 달라졌다. $a_2$는 오른쪽 결과가 나와야 좋은 수인데 그 확률이 0.5에서 0.2로 줄었다. 확률 게임에서 최선의 수는 효용뿐 아니라 확률에도 달려 있다.
:::

## 4.4 제약 충족 문제

2장과 3장에서 상태는 블랙박스였다. 이제 상태를 값을 가지는 변수들의 집합으로 기술한다. 이것이 **분해된 표현**<span class="gloss">factored representation</span>이다.

**제약 충족 문제**<span class="gloss">constraint satisfaction problem, CSP</span>에는 세 구성 요소가 있다.

| 구성 요소 | 내용 |
| --- | --- |
| $\mathcal{X}$ | **변수**<span class="gloss">variable</span>의 집합 $\{X_1, \ldots, X_n\}$ |
| $\mathcal{D}$ | **정의역**<span class="gloss">domain</span>의 집합. $D_i$는 $X_i$가 가질 수 있는 값의 집합 |
| $\mathcal{C}$ | 어떤 값의 조합이 허용되는지를 말하는 **제약**<span class="gloss">constraint</span>의 집합 |

- **배정**<span class="gloss">assignment</span>은 변수의 일부 또는 전부에 값을 주는 것이다. 어떤 제약도 위반하지 않으면 **일관된**<span class="gloss">consistent</span> 배정이고, 모든 변수에 값이 있으면 **완전한**<span class="gloss">complete</span> 배정이다.
- CSP의 **해**는 일관되고 완전한 배정이다.

### 예제: 지도 색칠

단순화한 한국 지도(도 여덟 개와 제주, 광역시는 둘러싼 도에 합침)를 이웃한 지역이 서로 다른 색이 되도록 칠한다.

- 변수: 경기, 강원, 충북, 충남, 경북, 전북, 경남, 전남, 제주
- 정의역: 각 변수에 빨강, 초록, 파랑, 노랑
- 제약: 경계를 맞댄 두 지역은 색이 달라야 한다. 모두 14개이다.

| 지역 | 이웃 |
| --- | --- |
| 경기 | 강원, 충북, 충남 |
| 강원 | 경기, 충북, 경북 |
| 충북 | 경기, 강원, 충남, 경북, 전북 |
| 충남 | 경기, 충북, 전북 |
| 경북 | 강원, 충북, 전북, 경남 |
| 전북 | 충북, 충남, 경북, 경남, 전남 |
| 경남 | 경북, 전북, 전남 |
| 전남 | 경남, 전북 |
| 제주 | 없음 |

네 가지 색으로는 해가 1,920개 있고(완전한 배정은 $4^9 = 262{,}144$개), 세 가지 색으로는 해가 없다.

### CSP로 정식화하는 이유

- 많은 실제 문제가 변수와 제약으로 자연스럽게 주어진다(시간표, 좌석 배정, 스도쿠).
- CSP 해결기는 제약의 구조를 이용하므로, 문제마다 휴리스틱을 새로 만들 필요가 없다.
- 부분 배정이 왜 실패하는지 알 수 있어서 그 배정의 모든 확장을 한꺼번에 버린다. 예를 들어 충북 = 빨강을 고르면 이웃한 다섯 지역에 남는 조합이 $4^5 = 1024$개에서 $3^5 = 243$개로 줄어든다.

### 제약 그래프

**제약 그래프**<span class="gloss">constraint graph</span>에서 노드는 변수이고, 간선은 같은 제약에 함께 나오는 두 변수를 잇는다. 그래프의 구조가 문제의 난이도를 말해 준다.

- 제주는 다른 노드와 이어져 있지 않으므로 독립적인 부분 문제이다.
- 충북을 둘러싼 다섯 지역(경기, 강원, 경북, 전북, 충남)은 길이 5의 순환을 이룬다. 홀수 순환을 칠하려면 세 가지 색이 필요하고 충북은 그 셋과 모두 달라야 하므로, 이 지도에는 네 가지 색이 필요하다.

### 변수와 제약의 종류

| 구분 | 종류 |
| --- | --- |
| 변수 | 이산적이고 유한한 정의역(지도 색칠, 8-퀸, 스도쿠), 이산적이고 무한한 정의역(정수로 나타낸 작업 시작 시각), 연속 정의역 |
| 제약 | **단항**<span class="gloss">unary</span>(변수 하나), **이항**<span class="gloss">binary</span>(변수 둘), **전역**<span class="gloss">global</span>(임의 개수. 예: 모든 값이 달라야 한다는 Alldiff), **선호**<span class="gloss">preference</span>(연성 제약) |

스도쿠는 정의역이 $\{1, \ldots, 9\}$인 변수 81개와 Alldiff 제약 27개로 이루어진다.

::: info 연습 · CSP 정식화
3장의 4-퀸 문제를 CSP로 정식화한다.

1. 변수와 정의역을 정하라.
2. 두 변수 $Q_i$와 $Q_j$ 사이의 제약을 수식으로 적어라.
3. 완전한 배정은 모두 몇 개인가? 제약 그래프에는 간선이 몇 개 있는가?
4. $(Q_1, Q_2, Q_3, Q_4) = (2, 4, 1, 3)$은 해인가?
:::

::: details 풀이 및 해설
1. 변수 $Q_1, \ldots, Q_4$. $Q_i$는 $i$열에 있는 퀸의 행이고 정의역은 모두 $\{1, 2, 3, 4\}$이다. "열마다 퀸이 하나"는 표현에 이미 들어 있다.
2. 모든 쌍 $i < j$에 대해 $Q_i \neq Q_j$(같은 행이 아님)와 $|Q_i - Q_j| \neq j - i$(같은 대각선이 아님).
3. 완전한 배정은 $4^4 = 256$개이다. 모든 변수 쌍에 제약이 있으므로 제약 그래프는 완전 그래프이고 간선은 6개이다.
4. 해이다. 값이 모두 다르고, 쌍 (1,2), (1,3), (1,4), (2,3), (2,4), (3,4)에서 $|Q_i - Q_j|$는 2, 1, 1, 3, 1, 2로 $j - i$인 1, 2, 3, 1, 2, 1과 모두 다르다. 다른 해는 $(3, 1, 4, 2)$ 하나뿐이다.
:::

## 4.5 제약 전파

**제약 전파**<span class="gloss">constraint propagation</span>는 제약을 이용해 한 변수의 가능한 값을 줄이고, 그것이 다시 다른 변수의 가능한 값을 줄이는 식으로 계속되는 추론이다. 핵심 아이디어는 **국소 일관성**<span class="gloss">local consistency</span>이다.

- **노드 일관성**<span class="gloss">node consistency</span>: 변수의 정의역에 있는 모든 값이 그 변수의 단항 제약을 만족한다.
- **아크 일관성**<span class="gloss">arc consistency</span>: $D_i$의 모든 값에 대해 둘 사이의 이항 제약을 만족하는 $D_j$의 값이 있으면 $X_i$는 $X_j$에 대해 아크 일관적이다. 그런 짝, 즉 **지지**<span class="gloss">support</span>가 없는 값은 해의 일부가 될 수 없으므로 제거한다.

예: $X$와 $Y$가 한 자리 숫자이고 제약이 $Y = 2X$이면, 아크 일관성을 적용한 뒤 $D_X = \{0, 1, 2, 3, 4\}$, $D_Y = \{0, 2, 4, 6, 8\}$이 된다.

### AC-3 알고리즘

```python
def ac3(csp):
    queue = deque(csp.arcs)                         # 모든 아크 (Xi, Xj)를 양방향으로
    while queue:
        Xi, Xj = queue.popleft()
        if revise(csp, Xi, Xj):                     # Xj에 지지가 없는 Xi의 값을 제거
            if not csp.domain[Xi]:
                return False                        # 빈 정의역: 이 CSP에는 해가 없다
            queue.extend((Xk, Xi) for Xk in csp.neighbors[Xi] if Xk != Xj)
    return True
```

$D_i$에서 값이 제거되면 $X_i$를 지지로 삼던 이웃의 값이 지지를 잃었을 수 있으므로 아크 $(X_k, X_i)$를 큐에 다시 넣는다. 제약이 $c$개이고 정의역 크기가 $d$이면 최악의 경우 시간은 $O(cd^3)$이다.

### 예제

변수 $X$, $Y$, $Z$의 정의역이 $\{1, 2, 3\}$이고 제약이 $X < Y$, $Y < Z$이다.

| 아크 | 제거되는 값 | 단계 후의 정의역 |
| --- | --- | --- |
| $(X, Y)$ | $X$에서 3 | $X\{1,2\}$, $Y\{1,2,3\}$, $Z\{1,2,3\}$ |
| $(Y, X)$ | $Y$에서 1 | $X\{1,2\}$, $Y\{2,3\}$, $Z\{1,2,3\}$ |
| $(Y, Z)$ | $Y$에서 3 | $X\{1,2\}$, $Y\{2\}$, $Z\{1,2,3\}$ |
| $(Z, Y)$ | $Z$에서 1, 2 | $X\{1,2\}$, $Y\{2\}$, $Z\{3\}$ |
| $(X, Y)$ | $X$에서 2 | $X\{1\}$, $Y\{2\}$, $Z\{3\}$ |

제약 전파만으로 문제가 풀렸다. 아크 $(X, Y)$는 그 사이에 $D_Y$가 바뀌었기 때문에 두 번 처리되었다.

::: info 연습 · 손으로 하는 AC-3
같은 문제에서 정의역을 $\{1, 2, 3, 4\}$로 키운다.

1. AC-3를 실행하면 각 정의역에 어떤 값이 남는가?
2. 남은 값의 조합은 모두 해인가?
3. 해는 몇 개인가?
4. 아크 일관성만으로 CSP를 풀 수 있는가?
:::

::: details 풀이 및 해설
1. $D_X = \{1, 2\}$, $D_Y = \{2, 3\}$, $D_Z = \{3, 4\}$.
2. 아니다. 예를 들어 $X = 2$, $Y = 2$는 $X < Y$를 위반한다. 아크 일관성은 각 값이 이웃마다 어떤 짝을 가진다는 것만 보장한다.
3. 네 개: $(1, 2, 3)$, $(1, 2, 4)$, $(1, 3, 4)$, $(2, 3, 4)$. 남은 정의역으로 만들 수 있는 조합은 8개이다.
4. 일반적으로는 아니다. 전파 후에는 정의역 하나가 비거나(해 없음), 모든 정의역에 값이 하나씩 남거나(그것이 해), 값이 여러 개 남는다(탐색 필요). 그래도 탐색 공간은 64개 대신 8개의 조합이다.
:::

::: tip 실습 · 파이썬으로 만든 AC-3
위의 연습 문제를 AC-3로 풀고, 세 가지 색으로 한국 지도를 칠하는 문제에서 충북과 경기에 색을 배정한 뒤 AC-3를 실행합니다. 배정 두 번만으로 AC-3가 빈 정의역을 찾아 세 가지 색으로는 안 된다는 것을 보입니다.
:::

<PyRunner>

```python
from collections import deque
def ac3(domains, neighbors, ok, trace=False):
    queue = deque((x, y) for x in domains for y in neighbors[x])
    while queue:
        x, y = queue.popleft()
        removed = [vx for vx in domains[x] if not any(ok(x, vx, y, vy) for vy in domains[y])]
        if removed:
            domains[x] = [v for v in domains[x] if v not in removed]
            if trace: print(f"  arc ({x}, {y}): remove {removed} from {x} -> {domains[x]}")
            if not domains[x]: return False
            queue.extend((z, x) for z in neighbors[x] if z != y)
    return True

less = {("X", "Y"), ("Y", "Z")}                               # 1) X < Y < Z
ok = lambda x, vx, y, vy: vx < vy if (x, y) in less else vx > vy
d = {v: [1, 2, 3, 4] for v in "XYZ"}
print("X < Y < Z:", ac3(d, {"X": ["Y"], "Y": ["X", "Z"], "Z": ["Y"]}, ok), d)

edges = "GG-GW GG-CB GG-CN GW-CB GW-GB CB-CN CB-GB CB-JB CN-JB GB-JB GB-GN GN-JB GN-JN JB-JN".split()
nb = {n: [] for n in "GG GW CB CN GB JB GN JN JJ".split()}    # 2) 3색 한국 지도
for e in edges:
    a, b = e.split("-"); nb[a].append(b); nb[b].append(a)
d = {n: ["R", "G", "B"] for n in nb}; d["CB"] = ["R"]; d["GG"] = ["G"]
print("Korea, 3 colors, after CB = R and GG = G:")
print("  consistent:", ac3(d, nb, lambda x, vx, y, vy: vx != vy, trace=True))
```

</PyRunner>

### 아크 일관성을 넘어서

- 모든 값에 지지가 있으면 아크 일관성은 아무것도 하지 못한다. 정의역이 모두 가득 찬 지도 색칠에서 AC-3는 아무것도 제거하지 않는다.
- **경로 일관성**<span class="gloss">path consistency</span>과 **$k$-일관성**<span class="gloss">k-consistency</span>은 더 많은 변수를 한꺼번에 보아 더 많은 값을 제거하지만 비용이 더 든다.
- 전역 제약에는 전용의 전파 알고리즘이 있다. Alldiff에서 $m$개의 변수에 남은 서로 다른 값이 $n < m$개뿐이면 제약을 만족할 수 없다.
- 쉬운 스도쿠 퍼즐은 AC-3만으로 모든 칸이 채워진다.

## 요약

- 몬테카를로 트리 탐색은 플레이아웃 결과의 평균으로 국면의 가치를 추정하며, 선택·확장·시뮬레이션·결과 역전파를 반복한다.
- UCB1은 승률에 탐험 항을 더해 탐험과 활용의 균형을 잡는다.
- 확률 게임에서는 우연 노드에서 기댓값을 취하는 기대 미니맥스를 쓰고, 평가 함수는 기대 효용에 비례해야 한다.
- CSP는 변수, 정의역, 제약으로 이루어지고, 해는 일관되고 완전한 배정이다.
- 제약 전파는 해의 일부가 될 수 없는 값을 제거한다. AC-3는 해가 없음을 증명하거나, 문제를 바로 풀거나, 탐색할 더 작은 문제를 남긴다.
