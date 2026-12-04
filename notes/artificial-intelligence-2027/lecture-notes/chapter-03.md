# 3 · 국소 탐색과 게임

> 🌐 [English notes](../lecture-notes-en/chapter-03) · 슬라이드: [W03 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-3/) · [W03 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-3-ko/) · 교재 4.1절, 5.1–5.3절

> 경로가 아니라 최종 상태만 중요한 문제에서는 현재 상태 하나만 들고 이웃으로 옮겨 다니는 국소 탐색을 쓴다. 상대가 있는 게임에서는 상대가 최선을 다한다고 가정한 미니맥스 값을 계산하고, 알파–베타 가지치기로 그 계산량을 줄인다.

## 3.1 국소 탐색

- 2장에서는 해가 초기 상태에서 목표까지의 경로였다. 많은 문제에서는 경로가 아니라 **최종 상태**만 중요하다(퀸 8개 놓기, 시간표 짜기, 회로 배치, 신경망 학습).
- **국소 탐색**<span class="gloss">local search</span>은 현재 상태 하나만 유지하고 이웃 상태로만 이동한다. 메모리를 매우 적게 쓰고, 체계적 탐색으로 다룰 수 없을 만큼 큰 상태 공간에서도 쓸 만한 해를 찾는다. 대신 체계적이지 않아서 해가 있는 영역을 방문하지 못할 수 있다.
- 국소 탐색은 **목적 함수**<span class="gloss">objective function</span>의 값이 가장 좋은 상태를 찾는 **최적화 문제**<span class="gloss">optimization problem</span>도 푼다.

### 상태 공간 지형

각 상태에 목적 함수의 값이라는 높이를 주면 **상태 공간 지형**<span class="gloss">state-space landscape</span>이 된다.

| 용어 | 뜻 |
| --- | --- |
| **전역 최댓값**<span class="gloss">global maximum</span> | 가장 높은 봉우리. 찾으려는 것 |
| **국소 최댓값**<span class="gloss">local maximum</span> | 이웃보다는 높지만 전역 최댓값보다는 낮은 봉우리 |
| **고원**<span class="gloss">plateau</span> | 값이 평평한 영역. 평평한 국소 최댓값일 수도 있고, 아직 나아갈 수 있는 **어깨**<span class="gloss">shoulder</span>일 수도 있다 |
| **능선**<span class="gloss">ridge</span> | 한 번의 이동으로는 서로 이어지지 않는 국소 최댓값들의 열 |

높이가 비용이라면 가장 낮은 골짜기인 전역 최솟값을 찾는다. 부호만 바꾸면 같은 문제이다.

### 8-퀸 문제

서로 공격하지 않도록 퀸 8개를 체스판에 놓는 문제이다. **완전 상태 정식화**<span class="gloss">complete-state formulation</span>를 쓴다.

- 상태: 열마다 퀸이 하나씩 있는 배치. $8^8 \approx 1.7 \times 10^7$개
- 이웃: 퀸 하나를 같은 열의 다른 칸으로 옮긴 상태. $8 \times 7 = 56$개
- 비용 $h$: 서로 공격하는 퀸의 쌍의 수. 해에서는 $h = 0$

상태를 각 열에 있는 퀸의 행 번호(아래에서부터 1)로 적으면, 예를 들어 $(1, 3, 8, 4, 5, 7, 5, 7)$은 $h = 6$이고 가장 좋은 이웃은 $h = 3$이다.

## 3.2 언덕 오르기

**언덕 오르기**<span class="gloss">hill climbing</span>는 값이 가장 큰 이웃으로 이동하기를 반복하고, 더 좋은 이웃이 없으면 멈춘다. 바로 다음 이웃만 보므로 탐욕적 국소 탐색이라고도 한다.

```python
def hill_climbing(problem):
    current = problem.initial
    while True:
        neighbor = max(problem.neighbors(current), key=problem.value)   # 가장 좋은 이웃
        if problem.value(neighbor) <= problem.value(current):
            return current                                               # 더 좋은 이웃이 없음
        current = neighbor
```

8-퀸 문제에서 무작위 상태로부터 시작하면(무작위 시작 1,000회 측정값) 약 14%만 해에 도달하고 나머지는 $h > 0$인 상태에서 갇힌다. 성공할 때는 평균 4단계, 갇힐 때는 평균 3단계가 걸린다. 국소 최댓값, 고원, 능선의 세 상황에서 갇힌다.

::: info 연습 · 손으로 하는 언덕 오르기
4-퀸 문제를 언덕 오르기로 푼다. 상태는 각 열에 있는 퀸의 행 번호를 왼쪽 열부터 적은 것이고, 행은 아래에서부터 1, 2, 3, 4이다. 시작 상태는 $(1, 2, 3, 4)$이다.

1. 시작 상태의 $h$를 구하라.
2. $h$가 가장 작은 이웃으로 이동하기를 반복하라. 동점이면 가장 왼쪽 열의 퀸을, 그 안에서는 가장 낮은 행으로 옮긴다.
3. 알고리즘은 어디서 멈추는가? 그 상태는 해인가?
:::

::: details 풀이 및 해설
1. 네 퀸이 모두 한 대각선 위에 있으므로 여섯 쌍이 모두 서로 공격한다. $h = 6$.
2. 1열의 퀸을 2행으로 옮기면 $(2, 2, 3, 4)$, $h = 4$. 이어서 2열의 퀸을 1행으로 옮기면 $(2, 1, 3, 4)$, $h = 2$.
3. $(2, 1, 3, 4)$의 이웃 12개는 모두 $h \ge 2$이다. 알고리즘은 여기서 멈추고, 이 상태는 해가 아니라 국소 최솟값이다. 해 가운데 하나는 $(2, 4, 1, 3)$이며, 거기에 도달하려면 다른 상태에서 다시 시작하거나 더 나쁘거나 같은 값의 이동을 허용해야 한다.
:::

### 언덕 오르기의 변형

| 변형 | 내용 |
| --- | --- |
| **횡이동**<span class="gloss">sideways move</span> | 값이 같은 이웃으로의 이동을 허용한다. 연속 횟수에 제한을 둔다. 8-퀸에서 제한 100이면 성공률이 약 94%로 올라가고 성공 한 번에 약 20단계가 걸린다 |
| **확률적 언덕 오르기**<span class="gloss">stochastic hill climbing</span> | 오르막 이동 중에서 무작위로 고른다 |
| **첫 선택 언덕 오르기**<span class="gloss">first-choice hill climbing</span> | 현재 상태보다 좋은 이웃이 나올 때까지 이웃을 무작위로 생성한다 |
| **무작위 재시작**<span class="gloss">random restart</span> | 성공하지 못하면 무작위 상태에서 다시 시작한다. 한 번의 성공 확률이 $p$이면 실행 횟수의 기댓값은 $1/p$이다 |

횡이동 없는 8-퀸에서는 $p \approx 0.14$이므로 약 7번 실행하고 합쳐서 대략 23단계가 걸린다.

::: tip 실습 · 8-퀸 문제에서의 언덕 오르기
무작위 상태 200개에서 언덕 오르기를 실행해 성공률과 평균 단계 수를 구합니다. 횡이동을 허용하지 않는 경우와 100번까지 허용하는 경우를 비교합니다. 표본이 200개이므로 성공률은 본문의 값에서 몇 퍼센트포인트 달라질 수 있습니다.
:::

<PyRunner>

```python
import random
def conflicts(s):                       # 서로 공격하는 쌍의 수; s[c] = c열에 있는 퀸의 행
    n = len(s)
    return sum(1 for a in range(n) for b in range(a + 1, n) if s[a] == s[b] or abs(s[a] - s[b]) == b - a)
def best_neighbors(s):
    best, moves = None, []
    for c in range(len(s)):
        for r in range(len(s)):
            if r != s[c]:
                t = s[:c] + [r] + s[c + 1:]; h = conflicts(t)
                if best is None or h < best: best, moves = h, [t]
                elif h == best: moves.append(t)
    return best, moves
def hill_climb(s, rnd, sideways=0):
    steps = 0; budget = sideways
    while True:
        h = conflicts(s)
        if h == 0: return True, steps
        best, moves = best_neighbors(s)
        if best > h or (best == h and budget == 0): return False, steps
        budget = budget - 1 if best == h else sideways
        s = rnd.choice(moves); steps += 1
rnd = random.Random(0); N = 200
for sideways in [0, 100]:
    res = [hill_climb([rnd.randrange(8) for _ in range(8)], rnd, sideways) for _ in range(N)]
    ok = [st for good, st in res if good]
    print(f"sideways moves {sideways:3d}:  solved {len(ok) / N:4.0%},  steps when solved {sum(ok) / len(ok):4.1f}")
```

</PyRunner>

## 3.3 모의 담금질

내리막으로 가지 않는 언덕 오르기는 갇히고, 순수한 무작위 걷기는 갇히지 않지만 너무 느리다. **모의 담금질**<span class="gloss">simulated annealing</span>은 둘을 결합한다. 이름은 금속을 가열한 뒤 천천히 식혀 에너지가 낮은 결정 상태를 얻는 공정에서 왔다.

매 단계에서 무작위 이웃을 하나 고르고 $\Delta E = \text{value(next)} - \text{value(current)}$를 계산한다. $\Delta E > 0$이면 항상 받아들이고, 그렇지 않으면 확률 $e^{\Delta E / T}$로 받아들인다. 그런 다음 **냉각 일정**<span class="gloss">cooling schedule</span>에 따라 **온도** $T$를 낮춘다.

| 온도 $T$ | 10 | 1 | 0.1 |
| --- | --- | --- | --- |
| $\Delta E = -1$을 받아들일 확률 $e^{-1/T}$ | 0.90 | 0.37 | 0.00005 |

### 물리적 해석

이 수락 규칙은 통계물리학의 **메트로폴리스 알고리즘**<span class="gloss">Metropolis algorithm</span>이다. 온도 $T$를 고정하면 탐색은 각 상태 $s$를 **볼츠만 분포**<span class="gloss">Boltzmann distribution</span>로 주어지는 확률로 방문한다.

$$
p(s) \propto e^{E(s)/T}
$$

여기서 $E$는 최대화하려는 값이다(물리학에서는 에너지를 최소화하므로 $e^{-E/k_B T}$). 값이 $\Delta$만큼 차이 나는 두 상태의 확률 비는 $e^{\Delta/T}$이다.

- 높은 $T$: 모든 상태의 확률이 거의 같다. 탐색은 지형 전체를 돌아다니는 무작위 걷기이다.
- 낮은 $T$: 확률이 가장 높은 상태들에 집중된다. 탐색은 언덕 오르기처럼 동작한다.
- $T$를 충분히 천천히 낮추면 탐색은 1에 가까워지는 확률로 전역 최댓값에서 끝난다. 너무 빨리 식히면 국소 최댓값에 얼어붙는다. 물리학의 **급랭**<span class="gloss">quenching</span>에 해당한다.

슬라이드의 playground에서 매 단계 $T$에 곱하는 값을 0.9에서 0.999로 바꾸면, 전역 최댓값에 도달하는 비율이 언덕 오르기와 비슷한 수준(약 35%)에서 약 90%로 올라가는 것을 확인할 수 있다.

## 3.4 개체군 기반 탐색

### 국소 빔 탐색

**국소 빔 탐색**<span class="gloss">local beam search</span>은 $k$개의 상태를 유지한다. 매 단계에서 $k$개 상태의 모든 후속 상태를 생성하고 가장 좋은 $k$개만 남긴다. 무작위 재시작 $k$개를 병렬로 실행하는 것과 달리 상태들이 경쟁하므로 노력이 유망한 영역으로 옮겨 간다. 약점은 다양성의 부족이다. **확률적 빔 탐색**<span class="gloss">stochastic beam search</span>은 값에 비례하는 확률로 후속 상태를 무작위로 고른다.

### 유전 알고리즘

**유전 알고리즘**<span class="gloss">genetic algorithm</span>은 후속 상태를 부모 상태 둘로부터 만드는 확률적 빔 탐색이다.

| 구성 요소 | 내용 |
| --- | --- |
| **개체군**<span class="gloss">population</span> | $k$개의 상태. 각 상태(개체)는 유한한 알파벳 위의 문자열 |
| **적합도 함수**<span class="gloss">fitness function</span> | 더 좋은 상태에 더 높은 값을 준다 |
| **선택**<span class="gloss">selection</span> | 적합도가 높을수록 큰 확률로 부모를 고른다 |
| **교차**<span class="gloss">crossover</span> | 두 부모를 무작위 지점에서 잘라 이어 붙인다 |
| **돌연변이**<span class="gloss">mutation</span> | 자식의 각 위치를 작은 확률로 바꾼다 |

8-퀸에서 개체는 각 열에 있는 퀸의 행 번호를 적은 8자리 문자열이고, 적합도는 서로 공격하지 않는 쌍의 수(해에서는 28)이다. 예를 들어 부모 `16257483`과 `74286135`를 세 번째 자리에서 교차하면 자식 `16286135`가 된다.

- **엘리트주의**<span class="gloss">elitism</span>는 가장 좋은 개체를 그대로 복사하므로 최고 적합도가 감소하지 않는다.
- 교차는 좋은 해가 조합할 수 있는 좋은 블록으로 이루어져 있을 때 유용하다. 문자열의 위치들에 의미 있는 구조가 없으면 돌연변이만 쓰는 것보다 나을 것이 없다.
- 선택이 적합한 개체를 너무 강하게 선호하면 개체군이 너무 일찍 국소 최댓값으로 수렴한다.

::: tip 실습 · 8-퀸을 푸는 유전 알고리즘
개체 100개로 시작해서 선택, 교차, 돌연변이, 엘리트주의를 적용합니다. 최고 적합도가 28이 되면 멈춥니다.
:::

<PyRunner>

```python
import random
rnd = random.Random(1)
def fitness(s):                         # 서로 공격하지 않는 쌍의 수: 28이면 해
    return 28 - sum(1 for a in range(8) for b in range(a + 1, 8) if s[a] == s[b] or abs(s[a] - s[b]) == b - a)
def child(pop, weights, mutation_rate=0.3):
    x, y = rnd.choices(pop, weights=weights, k=2)             # 선택: 적합도가 높은 부모가 더 자주 뽑힘
    c = rnd.randrange(1, 8); s = x[:c] + y[c:]                # 무작위 지점에서 교차
    if rnd.random() < mutation_rate: s[rnd.randrange(8)] = rnd.randrange(8)   # 돌연변이
    return s
pop = [[rnd.randrange(8) for _ in range(8)] for _ in range(100)]
for gen in range(1, 1001):
    fit = [fitness(s) for s in pop]; best = pop[fit.index(max(fit))]
    if gen % 4 == 1 or max(fit) == 28:
        print(f"generation {gen:3d}: best fitness {max(fit)}, average {sum(fit) / len(fit):.1f}")
    if max(fit) == 28: break
    weights = [f ** 3 for f in fit]
    pop = [best] + [child(pop, weights) for _ in range(len(pop) - 1)]        # 가장 좋은 상태 유지 (엘리트주의)
print("solution:", [r + 1 for r in best])
```

</PyRunner>

이 방법들은 모두 **탐험**<span class="gloss">exploration</span>과 **활용**<span class="gloss">exploitation</span> 사이의 절충을 다룬다. 온도, 재시작 횟수, 돌연변이율은 같은 절충을 조절하는 서로 다른 손잡이이다.

## 3.5 게임

**경쟁적 다중 에이전트 환경**에서는 다른 에이전트가 우리에 맞서 계획을 세운다. 이런 환경에서의 탐색을 **적대적 탐색**<span class="gloss">adversarial search</span>이라고 한다. 이 장에서는 두 경기자가 번갈아 두고, 결정론적이며, 완전 정보이고, **제로섬**<span class="gloss">zero-sum</span>인 게임을 다룬다. 두 경기자를 MAX와 MIN이라고 부른다.

| 요소 | 뜻 |
| --- | --- |
| $S_0$ | 초기 상태 |
| $\text{TO-MOVE}(s)$ | 상태 $s$에서 둘 차례인 경기자 |
| $\text{ACTIONS}(s)$ | 상태 $s$에서 둘 수 있는 수 |
| $\text{RESULT}(s, a)$ | 전이 모형 |
| $\text{IS-TERMINAL}(s)$ | 게임이 끝났는지의 판정. 끝난 상태가 **종료 상태**<span class="gloss">terminal state</span> |
| $\text{UTILITY}(s, p)$ | 종료 상태 $s$에서 경기자 $p$가 얻는 수치 |

- 초기 상태, 행동, 전이 모형이 **게임 트리**<span class="gloss">game tree</span>를 정의한다. 한 경기자의 수 하나를 **플라이**<span class="gloss">ply</span>라고 한다.
- 틱택토의 전체 게임 트리는 549,946개의 노드를 가진다. 체스는 분기 계수가 약 35이고 한 판이 약 80수이므로 트리의 노드가 약 $35^{80} \approx 10^{123}$개이다.
- MIN이 두 번에 한 번 수를 고르므로 MAX에게는 행동열이 아니라 **전략**<span class="gloss">strategy</span>이 필요하다.

## 3.6 미니맥스 탐색

상대가 최선을 다한다고 가정한 상태의 값이 **미니맥스 값**<span class="gloss">minimax value</span>이다.

$$
\text{MINIMAX}(s) = \begin{cases} \text{UTILITY}(s, \text{MAX}) & s\text{가 종료 상태} \\ \max_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{MAX의 차례} \\ \min_{a} \text{MINIMAX}(\text{RESULT}(s, a)) & \text{MIN의 차례} \end{cases}
$$

예: 루트가 MAX이고 그 아래 세 MIN 노드의 잎이 각각 (5, 9, 7), (3, 8, 6), (12, 6, 4)인 트리에서 MIN 노드의 값은 5, 3, 4이고 루트의 값은 5이다. MAX의 최선의 수는 첫 번째이다.

```python
def minimax(game, state):
    if game.is_terminal(state):
        return game.utility(state, "MAX"), None
    values = [(minimax(game, game.result(state, a))[0], a) for a in game.actions(state)]
    return max(values) if game.to_move(state) == "MAX" else min(values)   # (값, 수)
```

미니맥스 탐색은 깊이 우선으로 종료 상태까지 내려간다. 유한한 게임 트리에서 완결적이고, 최선을 다하는 상대에 대해 최적이며, 시간은 $O(b^m)$, 공간은 $O(bm)$이다.

## 3.7 알파–베타 가지치기

**알파–베타 가지치기**<span class="gloss">alpha–beta pruning</span>는 미니맥스의 답을 바꾸지 않으면서 트리의 일부를 건너뛴다.

위의 예에서 첫 MIN 노드의 값이 5이므로 루트의 값은 적어도 5이다. 둘째 MIN 노드의 첫 잎이 3이면 이 노드의 값은 많아야 3이고, MAX는 이 노드를 선택하지 않는다. 따라서 남은 두 잎(8, 6)은 볼 필요가 없다. 셋째 MIN 노드의 잎 12와 6은 5보다 크므로 계속 봐야 하고, 마지막 4에서 값이 정해진다. 아홉 개의 잎 중 일곱 개만 보고 같은 답 5를 얻는다.

탐색 경로를 따라 두 값을 전달한다.

- $\alpha$: 지금까지 찾은, MAX가 보장받을 수 있는 가장 좋은(큰) 값
- $\beta$: 지금까지 찾은, MIN이 보장받을 수 있는 가장 좋은(작은) 값

```python
def max_value(game, state, alpha, beta):
    if game.is_terminal(state): return game.utility(state, "MAX")
    v = -infinity
    for a in game.actions(state):
        v = max(v, min_value(game, game.result(state, a), alpha, beta))
        if v >= beta: return v             # 위의 MIN이 게임을 이쪽으로 보내지 않는다
        alpha = max(alpha, v)
    return v
```

`min_value`는 대칭이다. 최솟값을 취하고, $v \le \alpha$이면 일찍 돌아가고, $\beta$를 갱신한다. 어떤 노드에서 $\alpha \ge \beta$가 되면 그 노드의 나머지 자식은 볼 필요가 없다.

### 수의 순서

절약되는 양은 수를 조사하는 순서에 달려 있다.

| 순서 | 조사하는 노드 수 |
| --- | --- |
| 가지치기 없음 (미니맥스) | $O(b^m)$ |
| 무작위 순서 | 대략 $O(b^{3m/4})$ |
| 최선의 순서 (가장 좋은 수를 항상 먼저) | $O(b^{m/2})$ |

최선의 경우 유효 분기 계수가 $\sqrt{b}$가 되어, 같은 시간에 두 배 깊이 탐색할 수 있다. 좋은 순서를 얻으려면 잡는 수를 먼저 시도하고, 다른 곳에서 차단을 일으킨 **킬러 수**<span class="gloss">killer move</span>를 먼저 시도하고, **반복 심화**로 얕은 탐색의 결과를 이용한다. **전치표**<span class="gloss">transposition table</span>는 이미 평가한 국면의 값을 저장한다.

::: info 연습 · 손으로 하는 알파–베타
루트가 MAX, 그 아래가 MIN, 그 아래가 다시 MAX인 이진 게임 트리의 잎이 왼쪽부터 3, 5, 6, 9, 1, 2, 0, 7이다.

1. 모든 내부 노드의 미니맥스 값을 구하라. MAX의 최선의 수는 왼쪽과 오른쪽 중 어느 것인가?
2. 왼쪽에서 오른쪽으로 알파–베타 가지치기를 실행하라. 조사하지 않는 잎은 어느 것인가?
:::

::: details 풀이 및 해설
1. 세 번째 층의 MAX 노드는 왼쪽부터 5, 9, 2, 7이다. MIN 노드는 $\min(5, 9) = 5$와 $\min(2, 7) = 2$이고 루트는 $\max(5, 2) = 5$이다. 최선의 수는 왼쪽이다.
2. 조사하는 잎은 3, 5, 6, 1, 2의 다섯 개이고 9, 0, 7은 조사하지 않는다.
   - 잎 3, 5를 보면 첫 MAX 노드의 값은 5이다. 그 위의 MIN 노드에서 $\beta = 5$가 된다.
   - 다음 MAX 노드에서 잎 6을 보면 값이 6 이상이고 $6 \ge \beta$이다. MIN은 이쪽을 고르지 않으므로 9를 가지치기한다.
   - 루트에서 $\alpha = 5$가 된다. 오른쪽에서 잎 1, 2를 보면 MAX 노드의 값은 2이고 그 위의 MIN 노드의 값은 2 이하이다. $2 \le \alpha$이므로 남은 부분 트리(0, 7) 전체를 가지치기한다.
:::

::: tip 실습 · 틱택토에서의 미니맥스와 알파–베타
빈 판에서 시작해 게임 트리 전체를 탐색하고, 방문한 노드 수를 비교합니다. 두 방법 모두 값 0(무승부)을 돌려줍니다.
:::

<PyRunner>

```python
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
count = 0
def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]: return b[i]
def value(b, player, alpha, beta, prune):   # X의 효용: 승 +1, 무승부 0, 패 -1
    global count; count += 1
    w = winner(b)
    if w: return 1 if w == "X" else -1
    if " " not in b: return 0
    best = -2 if player == "X" else 2
    for i in range(9):
        if b[i] == " ":
            v = value(b[:i] + player + b[i + 1:], "O" if player == "X" else "X", alpha, beta, prune)
            if player == "X": best = max(best, v); alpha = max(alpha, v)
            else: best = min(best, v); beta = min(beta, v)
            if prune and alpha >= beta: break
    return best
for name, prune in [("minimax", False), ("alpha-beta", True)]:
    count = 0; v = value(" " * 9, "X", -2, 2, prune)
    print(f"{name:10s}  value of the empty board {v:2d}   nodes visited {count:7d}")
```

</PyRunner>

## 3.8 불완전한 실시간 결정

알파–베타 가지치기를 써도 체스 프로그램은 종료 상태까지 탐색할 수 없다. 탐색을 일찍 **차단**<span class="gloss">cutoff</span>하고 차단된 상태에 휴리스틱 **평가 함수**<span class="gloss">evaluation function</span>를 적용한다.

$$
\text{EVAL}(s) = w_1 f_1(s) + w_2 f_2(s) + \cdots + w_n f_n(s)
$$

- 좋은 평가 함수는 종료 상태를 실제 효용과 같은 순서로 정렬하고, 빠르게 계산되며, 실제로 이길 가능성과 강한 상관관계를 가진다.
- 체스의 고전적인 **특징**<span class="gloss">feature</span>은 기물의 가치이다: 폰 1, 나이트 3, 비숍 3, 룩 5, 퀸 9. 현대의 프로그램은 평가 함수를 데이터로부터 학습한다.
- 가장 단순한 차단 판정은 고정된 깊이 제한이다. 시간 제한이 있으면 반복 심화를 사용한다.
- **정지 상태 탐색**<span class="gloss">quiescence search</span>: 잡는 수가 남아 있는 불안정한 국면에서는 국면이 안정될 때까지 탐색을 연장한다.
- **수평선 효과**<span class="gloss">horizon effect</span>: 피할 수 없는 손실을 시간을 끄는 수들로 깊이 제한 너머로 밀어내고, 손실을 피했다고 믿는 현상이다.
- 한 수에 약 2억 개의 노드를 보고 $b \approx 35$일 때, 순수한 미니맥스는 약 5플라이, 수 순서가 좋은 알파–베타는 약 10플라이에 도달한다.

## 요약

- 국소 탐색은 현재 상태만 유지하고 이웃으로 이동한다. 언덕 오르기는 국소 최댓값, 고원, 능선에서 멈춘다.
- 모의 담금질은 더 나쁜 이동을 확률 $e^{\Delta E/T}$로 받아들이고 온도를 낮춘다. 천천히 식히면 높은 확률로 전역 최댓값을 찾는다.
- 국소 빔 탐색과 유전 알고리즘은 여러 상태를 유지하며, 유전 알고리즘은 선택, 교차, 돌연변이로 새 상태를 만든다.
- 미니맥스 값은 두 경기자가 모두 최선을 다할 때의 결과이다. 알파–베타 가지치기는 같은 수를 돌려주면서 결과를 바꿀 수 없는 부분 트리를 건너뛴다.
- 실제 프로그램은 탐색을 차단하고 평가 함수를 적용한다.
