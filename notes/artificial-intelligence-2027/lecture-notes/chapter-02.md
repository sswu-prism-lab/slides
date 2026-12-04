# 2 · 탐색에 의한 문제 해결

> 올바른 행동이 분명하지 않을 때 에이전트는 목표에 이르는 행동열을 미리 찾아야 한다. 탐색 알고리즘은 프런티어의 어느 노드를 다음에 확장하는가에서만 서로 다르다.

🌐 [English notes](../lecture-notes-en/chapter-02) · 슬라이드: [W02 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-2/) · [W02 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-2-ko/) · 교재 3장 (3.1–3.6)

## 2.1 문제 해결 에이전트

- **문제 해결 에이전트**<span class="gloss">problem-solving agent</span>는 목표 상태에 도달하는 행동열을 찾는다. 이 계산 과정이 **탐색**<span class="gloss">search</span>이다.
- 네 단계로 동작한다: **목표 정식화**(어떤 상태가 성공인가), **문제 정식화**(어떤 상태와 행동을 고려할 것인가), **탐색**(모형 안에서 행동열을 시뮬레이션), **실행**.
- 이 장에서는 가장 단순한 과업 환경을 가정한다: 완전 관측 가능, 결정론적, 알려짐, 이산. 이 경우 해는 고정된 행동열이다.

### 탐색 문제의 정의

**탐색 문제**<span class="gloss">search problem</span>는 여섯 부분으로 정의된다.

| 구성 요소 | 설명 |
| --- | --- |
| **상태 공간**<span class="gloss">state space</span> | 가능한 상태의 집합 |
| **초기 상태**<span class="gloss">initial state</span> | $s_0$ |
| **목표 상태**<span class="gloss">goal states</span> | 판정 함수 $\text{IS-GOAL}(s)$로 주어짐 |
| **행동**<span class="gloss">actions</span> | 상태 $s$에서 가능한 행동의 집합 $\text{ACTIONS}(s)$ |
| **전이 모형**<span class="gloss">transition model</span> | $\text{RESULT}(s, a)$: 상태 $s$에서 $a$를 수행한 결과 상태 |
| **행동 비용 함수**<span class="gloss">action cost function</span> | $c(s, a, s')$ |

- 행동의 열은 **경로**<span class="gloss">path</span>를 이루고, **해**<span class="gloss">solution</span>는 초기 상태에서 목표 상태에 이르는 경로이다. 경로 비용이 가장 낮은 해가 **최적해**<span class="gloss">optimal solution</span>이다.
- 상태 공간은 정점이 상태이고 간선이 행동인 그래프로 그릴 수 있다.
- 좋은 정식화는 해에 영향을 주지 않는 세부 사항을 제거한다. 이것이 **추상화**<span class="gloss">abstraction</span>이다.

### 이 장의 예제 그래프

일곱 도시 S, A, B, C, D, E, G가 도로로 연결되어 있다. 초기 상태는 S, 목표 상태는 G이다. 뒤에서 쓸 휴리스틱 값 $h$도 함께 적는다.

| 도로 | S–A | S–B | S–E | A–B | A–C | B–D | C–D | C–G | D–G |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 비용 | 2 | 5 | 3 | 2 | 4 | 4 | 1 | 6 | 3 |

| 도시 | S | A | B | C | D | E | G |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $h$ | 8 | 6 | 4 | 3 | 2 | 11 | 0 |

S에서 G로 가는 경로에는 S–A–C–G (비용 12), S–B–D–G (비용 12), S–A–C–D–G (비용 10) 등이 있다. 최적 비용은 10이다.

### 그 밖의 예제 문제

- **8-퍼즐**: 상태는 타일 여덟 개와 빈칸의 배치, 행동은 빈칸의 이동, 비용은 이동 한 번에 1. 도달 가능한 상태는 $9!/2 = 181{,}440$개이다.
- **진공청소기 세계**: 상태는 에이전트의 위치와 각 칸의 먼지 여부로 $2 \times 2^2 = 8$개이다.
- 실세계 문제: 경로 찾기, 순회 문제(외판원 문제), VLSI 배치, 로봇 내비게이션, 조립 순서 결정.

::: info 연습 · 문제 정식화
4리터 물통과 3리터 물통, 수도꼭지가 있다. 물통에는 눈금이 없다. 물통을 가득 채우거나, 비우거나, 한 물통의 물을 다른 물통에 부을 수 있다(첫 물통이 비거나 둘째 물통이 가득 찰 때까지). 목표는 4리터 물통에 정확히 2리터를 담는 것이다.

1. 탐색 문제로 정식화하라.
2. 상태 공간에는 몇 개의 상태가 있는가?
3. 해를 하나 찾아라.
:::

::: details 풀이 및 해설
1. 상태는 쌍 $(x, y)$로, $x \in \{0,\ldots,4\}$는 4리터 물통의 물, $y \in \{0,\ldots,3\}$은 3리터 물통의 물이다. 초기 상태는 $(0,0)$, 행동은 채우기 2가지·비우기 2가지·붓기 2가지, 목표 판정은 $x = 2$, 비용은 행동 한 번에 1이다.
2. $5 \times 4 = 20$개. 그중 일부는 $(0,0)$에서 도달할 수 없다.
3. 행동 여섯 번의 가장 짧은 해: $(0,0) \rightarrow (4,0) \rightarrow (1,3) \rightarrow (1,0) \rightarrow (0,1) \rightarrow (4,1) \rightarrow (2,3)$
:::

## 2.2 탐색 알고리즘

- 탐색 알고리즘은 상태 공간 그래프 위에 **탐색 트리**<span class="gloss">search tree</span>를 만든다. 상태 공간은 세계를 기술하고, 탐색 트리는 알고리즘이 시도한 경로들을 기술한다.
- **노드**<span class="gloss">node</span>는 상태, 부모 노드, 그 노드를 만든 행동, 루트로부터의 경로 비용 $g(n)$을 저장한다.
- 노드를 **확장**<span class="gloss">expand</span>한다는 것은 가능한 모든 행동을 적용해 자식 노드를 생성하는 것이다.
- **프런티어**<span class="gloss">frontier</span>는 생성되었지만 아직 확장되지 않은 노드의 집합이고, **도달 집합**<span class="gloss">reached</span>은 노드가 생성된 적이 있는 상태의 집합이다.

### 최선 우선 탐색

**최선 우선 탐색**<span class="gloss">best-first search</span>은 평가 함수 $f(n)$의 값이 가장 작은 프런티어 노드를 확장한다.

```python
def best_first_search(problem, f):
    node = Node(problem.initial)
    frontier = PriorityQueue(order_by=f)      # f가 가장 작은 노드가 먼저 나온다
    frontier.add(node)
    reached = {problem.initial: node}
    while frontier:
        node = frontier.pop()
        if problem.is_goal(node.state):
            return node                        # 부모를 따라가면 해를 얻는다
        for child in expand(problem, node):
            s = child.state
            if s not in reached or child.path_cost < reached[s].path_cost:
                reached[s] = child
                frontier.add(child)
    return None                                # 해 없음
```

`reached` 표 덕분에 같은 상태를 다시 탐색하지 않는다. $f$를 바꾸면 다른 알고리즘이 되며, 이 장의 알고리즘은 거의 모두 이 프로그램의 특수한 경우이다.

### 성능의 기준

| 기준 | 질문 |
| --- | --- |
| **완결성**<span class="gloss">completeness</span> | 해가 있으면 항상 찾고, 없으면 실패를 보고하는가? |
| **비용 최적성**<span class="gloss">cost optimality</span> | 경로 비용이 가장 낮은 해를 찾는가? |
| **시간 복잡도** | 생성한 노드 수 |
| **공간 복잡도** | 저장한 노드 수 |

복잡도는 **분기 계수**<span class="gloss">branching factor</span> $b$, 가장 얕은 목표 노드의 깊이 $d$, 경로의 최대 길이 $m$으로 측정한다. 분기 계수가 $b$인 트리는 깊이 $k$에 $b^k$개의 노드를 가지므로 노드 수는 깊이에 대해 지수적으로 늘어난다. 이 지수적 증가가 탐색의 핵심적인 어려움이다.

## 2.3 비정보 탐색

**비정보 탐색**<span class="gloss">uninformed search</span>은 어떤 상태가 목표에 얼마나 가까운지에 대해 아무것도 모른다.

### 너비 우선 탐색

- **너비 우선 탐색**<span class="gloss">breadth-first search, BFS</span>은 가장 얕은 노드를 먼저 확장한다: $f(n) = \text{depth}(n)$. 프런티어는 선입선출 큐이다.
- $b$가 유한하면 완결적이다. 모든 행동의 비용이 같을 때만 비용 최적이다.
- 시간과 공간은 $1 + b + b^2 + \cdots + b^d = O(b^d)$이다. 더 큰 문제는 메모리이다. $b = 10$, 초당 백만 노드, 노드당 1 KB이면 깊이 8에서 2분과 110 GB, 깊이 12에서 13일과 1,100 TB가 필요하다.

### 균일 비용 탐색

- **균일 비용 탐색**<span class="gloss">uniform-cost search, UCS</span>은 경로 비용이 가장 낮은 노드를 확장한다: $f(n) = g(n)$. 다익스트라 알고리즘과 같다.
- 탐색은 초기 상태에서 파동처럼 퍼져 나간다. 비용이 $g$보다 작은 상태를 모두 확장한 뒤에 비용이 $g$인 상태를 확장한다.
- 목표 판정은 노드를 생성할 때가 아니라 확장할 때 해야 한다. 예제에서 G는 처음에 C를 거쳐 비용 12로 생성되지만, D를 거치는 비용 10의 경로가 나중에 발견된다.
- 모든 행동 비용이 어떤 $\epsilon > 0$ 이상이면 완결적이고 비용 최적이다. 복잡도는 $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$이다.

::: info 연습 · 손으로 하는 BFS와 UCS
예제 그래프에서 S에서 G로 가는 경로를 찾는다. 동점이면 알파벳 순서가 빠른 노드를 먼저 확장하고, 목표 판정은 노드를 확장할 때 한다.

1. 너비 우선 탐색의 확장 순서, 찾은 경로와 그 비용을 구하라.
2. 균일 비용 탐색의 확장 순서를 각 노드의 $g$ 값과 함께 구하고, 찾은 경로와 비용을 구하라.
:::

::: details 풀이 및 해설
1. BFS는 깊이 순서로 S, A, B, E, C, D, G를 확장한다. G는 C를 거쳐 처음 도달하므로 경로는 S–A–C–G이고 비용은 12이다. 간선 수는 가장 적지만 가장 싼 경로는 아니다.
2. UCS는 $g$의 순서로 확장한다.

| 단계 | 확장 | 단계 후의 프런티어 (괄호 안은 $g$) |
| --- | --- | --- |
| 1 | S (0) | A (2), E (3), B (5) |
| 2 | A (2) | E (3), B (4), C (6) |
| 3 | E (3) | B (4), C (6) |
| 4 | B (4) | C (6), D (8) |
| 5 | C (6) | D (7), G (12) |
| 6 | D (7) | G (10) |
| 7 | G (10) | 목표 도달 |

경로는 S–A–C–D–G이고 비용은 10으로 최적이다.
:::

### 깊이 우선 탐색과 반복 심화

- **깊이 우선 탐색**<span class="gloss">depth-first search, DFS</span>은 가장 깊은 노드를 먼저 확장한다. 프런티어는 후입선출 스택이다.
- 비용 최적이 아니고, 무한한 상태 공간에서는 완결적이지도 않다. 시간은 $O(b^m)$이다.
- 장점은 메모리이다. 트리형 DFS는 현재 경로와 그 위의 형제 노드만 저장하므로 $O(bm)$이다. $b = 10$, 깊이 12이면 $10^{12}$개가 아니라 약 120개이다.
- **깊이 제한 탐색**<span class="gloss">depth-limited search</span>은 깊이 $\ell$의 노드를 후속 노드가 없는 것처럼 취급한다.
- **반복 심화 탐색**<span class="gloss">iterative deepening search, IDS</span>은 $\ell = 0, 1, 2, \ldots$로 깊이 제한 탐색을 반복한다. BFS처럼 완결적이고(비용이 같으면 최적) DFS처럼 $O(bd)$의 메모리만 쓴다.

위쪽 층을 반복하는 비용은 크지 않다.

$$
N_{\text{IDS}} = d\,b + (d-1)\,b^2 + \cdots + 1 \cdot b^d, \qquad N_{\text{BFS}} = b + b^2 + \cdots + b^d
$$

$b = 10$, $d = 5$일 때 $N_{\text{IDS}} = 123{,}450$, $N_{\text{BFS}} = 111{,}110$으로 11%만 더 많다. 트리의 노드 대부분은 맨 아래 층에 있고 그 층은 한 번만 생성되기 때문이다.

### 비교

| 기준 | 너비 우선 | 균일 비용 | 깊이 우선 | 깊이 제한 | 반복 심화 |
| --- | --- | --- | --- | --- | --- |
| 완결적인가? | 예 | 예 | 아니오 | 아니오 | 예 |
| 비용 최적인가? | 비용이 같을 때만 | 예 | 아니오 | 아니오 | 비용이 같을 때만 |
| 시간 | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(b^m)$ | $O(b^\ell)$ | $O(b^d)$ |
| 공간 | $O(b^d)$ | $O(b^{1+\lfloor C^*/\epsilon \rfloor})$ | $O(bm)$ | $O(b\ell)$ | $O(bd)$ |

::: tip 실습 · 최선 우선 탐색으로 만든 네 가지 알고리즘
우선순위 함수 `f`만 바꾸어 BFS, UCS, 탐욕적 탐색, A\*를 예제 그래프에서 실행합니다. 탐욕적 탐색과 A\*는 2.4절에서 설명합니다.
:::

<PyRunner>

```python
import heapq
graph = {"S": {"A": 2, "B": 5, "E": 3}, "A": {"S": 2, "B": 2, "C": 4}, "B": {"S": 5, "A": 2, "D": 4},
         "C": {"A": 4, "D": 1, "G": 6}, "D": {"B": 4, "C": 1, "G": 3}, "E": {"S": 3}, "G": {"C": 6, "D": 3}}
h = {"S": 8, "A": 6, "B": 4, "C": 3, "D": 2, "E": 11, "G": 0}

def best_first(f, start="S", goal="G"):
    frontier = [(f(start, 0, 0), 0, start, 0, 0, [start])]    # (우선순위, 순번, 상태, g, 깊이, 경로)
    reached = {start: frontier[0][0]}; expanded = []; tie = 0
    while frontier:
        p, _, s, g, d, path = heapq.heappop(frontier)
        if p > reached[s]: continue                           # 더 좋은 항목이 이미 확장됨
        expanded.append(s)
        if s == goal: return path, g, expanded
        for s2, c in graph[s].items():
            p2 = f(s2, g + c, d + 1)
            if s2 not in reached or p2 < reached[s2]:
                reached[s2] = p2; tie += 1
                heapq.heappush(frontier, (p2, tie, s2, g + c, d + 1, path + [s2]))

for name, f in [("BFS", lambda s, g, d: d), ("UCS", lambda s, g, d: g),
                ("Greedy", lambda s, g, d: h[s]), ("A*", lambda s, g, d: g + h[s])]:
    path, cost, expanded = best_first(f)
    print(f"{name:7s} path {'-'.join(path):10s} cost {cost:2d}   expanded {' '.join(expanded)}")
```

</PyRunner>

## 2.4 정보 탐색

**정보 탐색**<span class="gloss">informed search</span>은 목표가 어디에 있는지에 대한 지식을 **휴리스틱 함수**<span class="gloss">heuristic function</span>의 형태로 사용한다. $h(n)$은 노드 $n$의 상태에서 목표 상태까지 가는 가장 싼 경로의 비용에 대한 추정값이며, 목표 상태에서는 $h = 0$이다. 경로 찾기에서는 직선 거리가 자연스러운 휴리스틱이다.

### 탐욕적 최선 우선 탐색

- **탐욕적 최선 우선 탐색**<span class="gloss">greedy best-first search</span>은 목표에 가장 가까워 보이는 노드를 확장한다: $f(n) = h(n)$.
- 예제에서는 S, B, D, G의 네 노드만 확장하고 경로 S–B–D–G (비용 12)를 찾는다. 빠르지만 최적이 아니다. 이미 지불한 비용을 무시하기 때문이다.

### A* 탐색

**A\* 탐색**<span class="gloss">A\* search</span>은 지금까지 지불한 비용과 앞으로 들 것으로 추정되는 비용을 결합한다.

$$
f(n) = g(n) + h(n)
$$

$f(n)$은 $n$을 지나는 가장 좋은 해의 추정 비용이다. $h = 0$이면 균일 비용 탐색이 되고, $g$를 무시하면 탐욕적 탐색이 된다.

| 단계 | 확장 ($g$, $f$) | 단계 후의 프런티어 ($f = g + h$) |
| --- | --- | --- |
| 1 | S (0, 8) | A (8), B (9), E (14) |
| 2 | A (2, 8) | B (8), C (9), E (14) |
| 3 | B (4, 8) | C (9), D (10), E (14) |
| 4 | C (6, 9) | D (9), G (12), E (14) |
| 5 | D (7, 9) | G (10), E (14) |
| 6 | G (10, 10) | 목표 도달 |

경로는 S–A–C–D–G이고 비용은 10으로 최적이다. 균일 비용 탐색은 E도 확장했지만(일곱 노드), A\*는 $f(\text{E}) = 14$가 해의 비용 10보다 크므로 E를 확장하지 않는다(여섯 노드).

## 2.5 A*의 성질

$h^*(n)$을 $n$에서 목표까지 가는 가장 싼 경로의 실제 비용이라고 하자.

- 휴리스틱이 절대 과대평가하지 않으면 **허용적**<span class="gloss">admissible</span>이라고 한다: 모든 $n$에 대해 $h(n) \le h^*(n)$.
- 모든 노드 $n$과 행동 $a$로 생성된 후속 노드 $n'$에 대해 다음이 성립하면 **일관적**<span class="gloss">consistent</span>이라고 한다.

$$
h(n) \le c(n, a, n') + h(n')
$$

이것은 삼각 부등식이다. 일관적인 휴리스틱은 모두 허용적이며, 이때 경로를 따라 $f$가 감소하지 않는다.

::: info 정리 · A\*의 비용 최적성
$h$가 허용적이면 A\*는 경로 비용이 가장 낮은 해를 돌려준다.
:::

귀류법으로 보인다. $C^*$를 최적해의 비용이라 하고 A\*가 비용 $C > C^*$인 경로를 돌려주었다고 가정한다. 그러면 최적 경로 위의 어떤 노드 $n$은 확장되지 않았다. 시작에서 $n$까지의 최적 경로 비용을 $g^*(n)$이라 하면

$$
f(n) = g^*(n) + h(n) \le g^*(n) + h^*(n) = C^* < C
$$

이다. 그런데 A\*는 $f$의 순서로 노드를 확장하고 $f = C$인 목표 노드를 돌려주었으므로, 그 전에 $n$을 확장했어야 한다. 모순이다.

### 탐색 등고선

- $f$를 상태 공간 위의 높이라고 생각하면, A\*는 지형에 물이 차오르듯이 $f$가 커지는 순서로 상태를 확장한다.
- 휴리스틱이 일관적이면 A\*는 $f(n) < C^*$인 노드를 모두 확장하고 $f(n) > C^*$인 노드는 하나도 확장하지 않는다.
- 균일 비용 탐색($h = 0$)의 등고선은 시작점을 중심으로 한 원 모양이다. 좋은 휴리스틱은 등고선을 목표 쪽으로 늘여서 등고선 $f = C^*$ 안의 상태 수를 줄인다.
- **가중 A\***<span class="gloss">weighted A\*</span>: $f(n) = g(n) + W \cdot h(n)$, $W > 1$. 덜 탐색하지만 해의 비용이 $W \cdot C^*$까지 커질 수 있다. $W = 0$은 균일 비용 탐색, $W = 1$은 A\*이다.

::: info 연습 · 허용적이지 않은 휴리스틱
예제 그래프에서 $h(\text{C}) = 7$로 바꾼다. 다른 값은 그대로이다.

1. 새 휴리스틱은 허용적인가?
2. 새 휴리스틱으로 A\*를 실행해 확장 순서, 찾은 경로, 그 비용을 구하라.
3. 결과가 최적인가? 최적성 증명의 어느 단계가 깨졌는가?
:::

::: details 풀이 및 해설
1. $h^*(\text{C}) = \min(6,\ 1 + 3) = 4$이다. $h(\text{C}) = 7 > 4$이므로 허용적이지 않다.
2. 확장 순서는 S (0, 8), A (2, 8), B (4, 8), D (8, 10), G (11, 11)이다. C는 $f = 6 + 7 = 13$으로 프런티어에 남는다. 경로는 S–A–B–D–G이고 비용은 11이다.
3. 최적이 아니다(최적 비용은 10). C는 최적 경로 위에 있지만 $f(\text{C}) = 13 > C^* = 10$이다. 증명의 $f(n) \le C^*$ 단계에는 $h(n) \le h^*(n)$이 필요한데 C에서 이것이 깨진다.
:::

## 2.6 휴리스틱 함수

8-퍼즐의 두 가지 허용적 휴리스틱:

- $h_1$ = 제자리에 있지 않은 타일의 수
- $h_2$ = 각 타일에서 목표 위치까지의 **맨해튼 거리**<span class="gloss">Manhattan distance</span>의 합

시작 상태 `8 1 3 / 4 _ 2 / 7 6 5`와 목표 상태 `1 2 3 / 4 5 6 / 7 8 _`에 대해 $h_1 = 5$, $h_2 = 3 + 1 + 2 + 2 + 2 = 10$이고 실제 최적해의 길이는 14이다. 모든 상태에서 $h_2 \ge h_1$이므로 $h_2$가 $h_1$을 **지배**<span class="gloss">dominate</span>한다. 지배하는 휴리스틱을 쓰면 A\*가 확장하는 노드가 더 많아지지 않는다.

### 완화된 문제

- 행동에 대한 제한을 줄인 문제를 **완화된 문제**<span class="gloss">relaxed problem</span>라고 한다.
- 8-퍼즐의 규칙은 "X가 Y와 인접하고 동시에 Y가 빈칸이면 타일을 X에서 Y로 옮길 수 있다"이다. "Y가 빈칸"을 제거하면 최적 비용이 $h_2$가 되고, 두 조건을 모두 제거하면 $h_1$이 된다.
- 문제를 완화하면 상태 공간 그래프에 간선이 추가되므로 최적 비용은 더 낮아질 수만 있다. 따라서 **완화된 문제의 최적 비용은 허용적 휴리스틱**이며 일관적이기도 하다.
- 허용적 휴리스틱이 여러 개이면 $h(n) = \max\{h_1(n), \ldots, h_k(n)\}$을 쓴다.
- 그 밖에 부분 문제의 정확한 해 비용을 저장하는 **패턴 데이터베이스**<span class="gloss">pattern database</span>가 있고, 풀이된 예제로부터 휴리스틱을 학습할 수도 있다.

::: tip 실습 · 8-퍼즐에서의 A\*
같은 시작 상태를 $h = 0$, $h_1$, $h_2$로 풀고 확장한 노드 수를 비교합니다. 해의 길이는 모두 14로 같고, 휴리스틱이 좋을수록 확장하는 노드가 줄어듭니다.
:::

<PyRunner>

```python
import heapq
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
def h1(s): return sum(1 for i, t in enumerate(s) if t and t != GOAL[i])          # 제자리에 없는 타일
def h2(s): return sum(abs(i // 3 - (t - 1) // 3) + abs(i % 3 - (t - 1) % 3)      # 맨해튼 거리
                      for i, t in enumerate(s) if t)
def neighbors(s):
    i = s.index(0); r, c = divmod(i, 3)
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if 0 <= r + dr < 3 and 0 <= c + dc < 3:
            j = (r + dr) * 3 + c + dc; t = list(s); t[i], t[j] = t[j], t[i]; yield tuple(t)
def astar(start, h):
    frontier = [(h(start), 0, start)]; g = {start: 0}; expanded = 0
    while frontier:
        f, cost, s = heapq.heappop(frontier)
        if cost > g[s]: continue
        if s == GOAL: return cost, expanded
        expanded += 1
        for s2 in neighbors(s):
            if s2 not in g or cost + 1 < g[s2]:
                g[s2] = cost + 1; heapq.heappush(frontier, (cost + 1 + h(s2), cost + 1, s2))
start = (8, 1, 3, 4, 0, 2, 7, 6, 5)
print("h1 =", h1(start), " h2 =", h2(start))
for name, h in [("h = 0 (uniform-cost)", lambda s: 0), ("h1 (misplaced tiles)", h1), ("h2 (Manhattan)", h2)]:
    cost, expanded = astar(start, h)
    print(f"{name:22s} solution length {cost:2d}   nodes expanded {expanded:6d}")
```

</PyRunner>

## 요약

- 탐색 문제는 상태, 초기 상태, 목표 상태, 행동, 전이 모형, 행동 비용으로 이루어진다.
- 최선 우선 탐색은 $f(n)$이 가장 작은 노드를 확장하며, $f$의 선택이 알고리즘을 정의한다: 깊이(BFS), $g$(UCS), $h$(탐욕적), $g + h$(A\*).
- 비정보 탐색은 모두 최악의 경우 지수 시간이 걸린다. 반복 심화는 BFS의 완결성과 DFS의 메모리를 함께 가진다.
- A\*는 $h$가 허용적이면 비용 최적이다. 휴리스틱이 좋을수록 확장하는 노드가 줄어든다.
- 허용적 휴리스틱은 완화된 문제에서 유도할 수 있다.
