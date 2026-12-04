# 5 · CSP 탐색과 명제 논리

> 🌐 [English notes](../lecture-notes-en/chapter-05) · 슬라이드: [W05 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-5/) · [W05 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-5-ko/) · 교재 6.3절, 7.1–7.4절

> 제약 전파만으로 풀리지 않는 CSP는 값을 하나씩 정해 보는 백트래킹 탐색으로 풀고, 변수와 값의 순서, 그리고 탐색 중의 추론이 그 속도를 결정한다. 지식 기반 에이전트는 세계에 대한 문장을 지식 베이스에 모으고, 거기서 논리적으로 따라 나오는 것을 추론해서 행동한다.

## 5.1 백트래킹 탐색

제약 전파(AC-3)만으로는 정의역에 값이 여러 개 남는 경우가 많다. 그러면 값을 하나 고르고 어떻게 되는지 보는 탐색이 필요하다.

CSP를 2장의 탐색 문제로 보면 상태는 부분 배정, 행동은 값이 없는 변수 하나에 제약을 위반하지 않는 값을 주는 것, 목표 검사는 배정이 완전한지이다. 변수가 $n$개이고 값이 $d$개일 때 이대로 탐색하면 잎이 $n! \cdot d^n$개인 트리가 된다. 완전한 배정은 $d^n$개뿐이다.

- CSP는 **교환 법칙**<span class="gloss">commutativity</span>을 만족한다. 배정의 순서는 결과를 바꾸지 않으므로, 트리의 각 노드에서 변수 하나만 고려하면 된다. 그러면 잎은 많아야 $d^n$개이다.
- 4색 한국 지도에서는 $9! \cdot 4^9 \approx 9.5 \times 10^{10}$개의 잎이 $4^9 = 262{,}144$개로 줄어든다.

**백트래킹 탐색**<span class="gloss">backtracking search</span>은 한 번에 변수 하나에 값을 주고, 어떤 변수에 가능한 값이 남지 않으면 되돌아가는 깊이 우선 탐색이다.

```python
def backtrack(csp, assignment):
    if len(assignment) == len(csp.variables):
        return assignment                                    # 완전하고 일관된 배정: 해
    var = select_unassigned_variable(csp, assignment)        # 다음에 어느 변수를?
    for value in order_domain_values(csp, var, assignment):  # 어느 값을 먼저?
        if consistent(csp, var, value, assignment):
            assignment[var] = value
            inferences = inference(csp, var, assignment)     # 이 배정에서 무엇이 따라 나오는가?
            if inferences is not FAILURE:
                result = backtrack(csp, assignment)
                if result is not FAILURE: return result
            undo(inferences); del assignment[var]            # 이 값은 실패: 다음 값을 시도
    return FAILURE                                           # 맞는 값이 없음: 호출한 곳으로 돌아감
```

세 함수 `select_unassigned_variable`, `order_domain_values`, `inference`가 속도를 결정하며, 어느 것도 특정 문제에 대한 지식을 필요로 하지 않는다. 배정 하나만 유지하므로 메모리는 변수 개수에 선형이다.

### 예제: 4-퀸

변수 $Q_1, \ldots, Q_4$($i$열에 있는 퀸의 행)를 순서대로, 값을 1, 2, 3, 4 순서로 시도하고 추론은 하지 않는다.

| 단계 | 배정 | 결과 |
| --- | --- | --- |
| 1 | $Q_1 = 1$, $Q_2 = 3$ | $Q_3$에 가능한 행이 없음. $Q_2 = 4$로 되돌아감 |
| 2 | $Q_1 = 1$, $Q_2 = 4$, $Q_3 = 2$ | $Q_4$에 가능한 행이 없음. $Q_3$, $Q_2$에 남은 값이 없어 $Q_1$까지 되돌아감 |
| 3 | $Q_1 = 2$, $Q_2 = 4$, $Q_3 = 1$, $Q_4 = 3$ | 해 |

배정 8번, 되돌아감 4번으로 끝난다. 완전한 배정 256개를 모두 검사하는 것보다 훨씬 적은데, 부분 배정이 제약을 위반하는 순간 그 아래의 모든 확장을 버리기 때문이다.

## 5.2 순서 휴리스틱

### 변수의 순서

- **최소 잔여 값**<span class="gloss">minimum-remaining-values, MRV</span>: 가능한 값이 가장 적게 남은 변수를 고른다. "먼저 실패하기"<span class="gloss">fail-first</span> 휴리스틱이라고도 한다. 값이 남지 않은 변수는 현재 배정이 막다른 길임을 곧바로 보여 주고, 실패는 트리의 루트 가까이에서 찾는 편이 낫다.
- **차수 휴리스틱**<span class="gloss">degree heuristic</span>: 값이 없는 다른 변수와의 제약에 가장 많이 관여하는 변수를 고른다. 모든 정의역의 크기가 같은 첫 변수를 고를 때처럼 MRV가 동점일 때 쓴다. 한국 지도에서 충북과 전북은 이웃이 5개씩이고, 전남은 2개, 제주는 없다.

### 값의 순서

- **최소 제약 값**<span class="gloss">least-constraining value, LCV</span>: 값이 없는 이웃 변수의 선택지를 가장 적게 없애는 값을 먼저 시도한다.
- 예(4색): 충북 = 빨강, 전북 = 초록이 배정된 상태에서 강원(초록, 파랑, 노랑)의 값을 고른다. 값이 없는 이웃은 경기(초록, 파랑, 노랑)와 경북(파랑, 노랑)이다. 강원 = 초록이면 두 이웃에 값이 4개 남고, 파랑이나 노랑이면 3개 남는다. LCV는 초록을 먼저 시도한다.
- 모든 변수에는 언젠가 값을 주어야 하므로 실패할 변수는 일찍 실패하는 것이 좋고(변수는 먼저 실패하기), 변수마다 값은 하나만 있으면 되므로 해로 이어질 가능성이 가장 큰 값을 찾는다(값은 먼저 성공하기). 모든 해를 구하거나 해가 없는 경우에는 값의 순서가 차이를 만들지 않는다.

::: info 연습 · 손으로 하는 순서 휴리스틱
한국 지도를 4색(빨강, 초록, 파랑, 노랑)으로 칠한다. 배정할 때마다 이웃의 정의역에서 그 색을 지운다. 변수는 MRV로 고르고, 동점이면 차수 휴리스틱으로 고른다.

1. 첫 변수로 충북을 골라 빨강을 주었다. 차수 휴리스틱에서 충북과 동점인 변수는 무엇인가?
2. 이제 값이 없는 변수 각각에 남은 값은 몇 개인가? 다음 변수는 무엇인가?
3. 그 변수에 초록을 주었다. 그다음 변수는 무엇인가?
:::

::: details 풀이 및 해설
1. 전북. 충북과 전북은 이웃이 5개씩으로 가장 많다.
2. 충북의 이웃 다섯(경기, 강원, 충남, 경북, 전북)에는 값이 3개, 경남·전남·제주에는 4개 남았다. MRV로는 다섯 변수가 동점이다. 값이 없는 이웃의 수는 경기 2, 강원 2, 충남 2, 경북 3, 전북 4이므로 다음 변수는 전북이다.
3. 전북 = 초록 이후 충남과 경북에 값이 2개(파랑, 노랑), 경기·강원·경남·전남에 3개 남는다. 충남은 값이 없는 이웃이 1개(경기), 경북은 2개(강원, 경남)이므로 다음 변수는 경북이다. 탐색은 그래프에서 제약이 가장 심한 부분을 먼저 지나간다.
:::

## 5.3 추론과 결합한 탐색

### 전방 점검

**전방 점검**<span class="gloss">forward checking</span>은 $X$에 값을 준 뒤, 값이 없는 $X$의 이웃 각각의 정의역에서 그 배정과 모순되는 값을 지운다. 정의역이 비면 곧바로 되돌아간다.

예: 3색 한국 지도(해가 없음)에서 충북을 둘러싼 다섯 지역의 정의역.

| 배정 이후 | 경기 | 강원 | 충남 | 경북 | 전북 |
| --- | --- | --- | --- | --- | --- |
| 충북 = R | G B | G B | G B | G B | G B |
| 경기 = G | G | B | B | G B | G B |
| 강원 = B | G | B | B | G | G B |
| 충남 = B | G | B | B | G | G |
| 경북 = G | G | B | B | G | 비어 있음 |

- 전방 점검은 MRV에 필요한 정보를 준다. 경기 = G 이후 강원과 충남에는 값이 하나만 남으므로 이 둘이 다음 변수가 된다.
- 막다른 길은 배정을 다섯 번 한 뒤에야 발견된다. 값을 준 변수로 들어오는 아크만 보기 때문이다.

### 아크 일관성 유지

**아크 일관성 유지**<span class="gloss">maintaining arc consistency, MAC</span>는 $X$에 값을 준 뒤, 값이 없는 $X$의 이웃 $Y$에 대한 아크 $(Y, X)$에서 시작해 AC-3를 실행한다. 값이 지워질 때마다 계속 전파한다.

같은 예에서 충북 = R, 경기 = G 이후 강원과 충남이 B로 줄어든다. 강원 = B가 경북에서 B를 지우고 충남 = B가 전북에서 B를 지워 둘 다 G만 남는데, 경북과 전북은 이웃이므로 전북의 정의역이 빈다. MAC는 배정 다섯 번이 아니라 두 번 만에 막다른 길을 찾는다.

3색으로는 부족함을 증명하는 데 필요한 배정 횟수(슬라이드의 playground로 측정):

| 변수 순서 | 추론 없음 | 전방 점검 | MAC |
| --- | --- | --- | --- |
| 고정, 북쪽부터 | 27 | 27 | 9 |
| 고정, 남쪽부터 | 138 | 138 | 30 |
| MRV + 차수 | 51 | 27 | 9 |

변수 순서와 추론이 모두 중요하다. 추론이 강할수록 노드 하나에 드는 시간은 늘고 방문하는 노드는 줄어든다.

::: tip 실습 · n-퀸을 푸는 백트래킹
$n$-퀸 문제를 세 가지 방법으로 풀고 배정 횟수를 비교합니다. 고정된 순서의 백트래킹, 전방 점검을 더한 것, MRV와 전방 점검을 함께 쓴 것입니다. $n$이 커질수록 MRV와 전방 점검의 조합이 압도적으로 적은 배정으로 해를 찾습니다.
:::

<PyRunner>

```python
# CSP로 본 n-퀸: c열의 변수는 그 열에 있는 퀸의 행이다.
def solve(n, mrv=False, fc=False):
    domains = {c: list(range(n)) for c in range(n)}
    assignment, count = {}, [0]
    ok = lambda c1, r1, c2, r2: r1 != r2 and abs(r1 - r2) != abs(c1 - c2)
    def backtrack():
        if len(assignment) == n:
            return True
        free = [c for c in range(n) if c not in assignment]
        var = min(free, key=lambda c: len(domains[c])) if mrv else free[0]     # MRV 또는 고정된 순서
        for row in domains[var]:
            if not all(ok(var, row, c, r) for c, r in assignment.items()):
                continue
            assignment[var] = row; count[0] += 1
            saved = {c: domains[c] for c in free}
            if fc:                                                             # 전방 점검
                for c in free:
                    if c != var:
                        domains[c] = [r for r in domains[c] if ok(var, row, c, r)]
            if all(domains[c] for c in free) and backtrack():
                return True
            domains.update(saved); del assignment[var]                         # 되돌리고 다음 행을 시도
        return False
    backtrack()
    return count[0], [assignment[c] + 1 for c in range(n)]
print(" n   plain backtracking   forward checking   MRV + forward checking")
for n in (8, 12, 16):
    a, b, c = solve(n)[0], solve(n, fc=True)[0], solve(n, mrv=True, fc=True)[0]
    print(f"{n:2d} {a:20,d} {b:18,d} {c:24,d}   assignments")
print("solution for n = 8:", solve(8, mrv=True, fc=True)[1])
```

</PyRunner>

## 5.4 국소 탐색과 문제의 구조

- 3장의 **국소 탐색**도 CSP에 쓸 수 있다. 제약 몇 개를 위반하는 완전한 배정에서 시작해 고쳐 나간다. **최소 충돌**<span class="gloss">min-conflicts</span> 휴리스틱은 충돌에 관여한 변수 하나를 골라 위반하는 제약이 가장 적은 값을 준다. 퀸이 백만 개인 $n$-퀸 문제도 초기 배정 뒤에 평균 50단계 정도에 풀지만, 해가 없다는 것은 증명하지 못한다.
- 제약 그래프의 구조가 문제를 쉽게 만들 수 있다.
  - 독립적인 부분 문제는 따로 푼다(한국 지도의 제주).
  - **트리 구조**의 CSP(순환이 없는 제약 그래프)는 되돌아감 없이 $O(nd^2)$ 시간에 풀린다.
  - 거의 트리인 그래프는 변수 몇 개에 값을 주어 나머지를 트리로 만든다. 한국 지도에서 충북과 전북에 값을 주면 나머지는 충남 – 경기 – 강원 – 경북 – 경남 – 전남의 사슬이 된다.
- 일반적인 CSP는 NP-완전이므로 모든 문제에서 빠른 알고리즘은 없다. 순서 휴리스틱, 추론, 구조가 실제 문제를 풀 수 있게 만든다.

## 5.5 지식 기반 에이전트와 웜퍼스 세계

2~4장의 탐색 에이전트는 전이 모형이 알려 주는 것만 안다. "저 칸에는 구덩이가 있을 수밖에 없다"와 같은 결론은 내리지 못한다.

- **지식 기반 에이전트**<span class="gloss">knowledge-based agent</span>는 **지식 베이스**<span class="gloss">knowledge base, KB</span>를 가진다. 지식 표현 언어로 적은 **문장**<span class="gloss">sentence</span>의 집합이며, 각 문장은 세계에 대한 어떤 주장이다.
- **TELL**은 지식 베이스에 새 문장을 추가하고, **ASK**는 지식 베이스에서 무엇이 따라 나오는지 질의한다. 질의에 답하려면 기존 문장에서 새 문장을 이끌어 내는 **추론**<span class="gloss">inference</span>이 필요하다.
- 에이전트는 매 시점에 지각한 것을 TELL하고, 어떤 행동을 할지 ASK하고, 그 행동을 했다고 TELL한다.
- 이것이 **선언적**<span class="gloss">declarative</span> 접근이다. 모든 상황에 대한 행동을 프로그래밍하는 대신 에이전트가 알아야 할 것을 알려 준다.

### 웜퍼스 세계

**웜퍼스 세계**<span class="gloss">wumpus world</span>는 4 × 4 동굴이다. 에이전트는 (1,1)에서 시작한다. 칸 $(x, y)$의 $x$는 열, $y$는 행이다. 동굴에는 괴물 웜퍼스 한 마리, 구덩이 여러 개, 금 하나가 있고, 웜퍼스나 구덩이가 있는 칸에 들어가면 죽는다. 에이전트는 자기가 있는 칸에서만 지각한다.

| 지각 | 의미 |
| --- | --- |
| **미풍**<span class="gloss">breeze</span> | 상하좌우로 이웃한 칸에 구덩이가 있음 |
| **악취**<span class="gloss">stench</span> | 이웃한 칸에 웜퍼스가 있음 |
| **반짝임**<span class="gloss">glitter</span> | 이 칸에 금이 있음 |

강의에서 쓰는 동굴(에이전트는 이 지도를 모른다):

| $y$ | $x = 1$ | $x = 2$ | $x = 3$ | $x = 4$ |
| --- | --- | --- | --- | --- |
| 4 | 미풍 | | 미풍 | |
| 3 | 구덩이 | 금, 미풍 | 구덩이 | 미풍 |
| 2 | 미풍 | | 미풍, 악취 | 구덩이 |
| 1 | 에이전트 | 악취 | 웜퍼스 | 미풍, 악취 |

### 웜퍼스 세계에서의 추론

- (1,1): 미풍도 악취도 없다. 따라서 (1,2)와 (2,1)은 안전하다.
- (1,2): 미풍. (1,3)이나 (2,2)에 구덩이가 있고, 어느 쪽인지는 아직 모른다.
- (2,1): 악취가 있고 미풍은 없다.
  - 미풍이 없으므로 (2,2)와 (3,1)에는 구덩이가 없다. 따라서 구덩이는 (1,3)에 있다.
  - 악취가 있으므로 웜퍼스는 (2,2)나 (3,1)에 있다. (1,2)에서는 악취가 없었으므로 (2,2)는 아니다. 웜퍼스는 (3,1)에 있다.
  - 따라서 (2,2)는 안전하다.

결론 하나하나가 서로 다른 시점에 서로 다른 칸에서 얻은 지각을 결합한 것이다. 지각과 규칙이 옳다면 결론도 반드시 옳다. 슬라이드의 playground에서 이 추론을 직접 따라가 볼 수 있다.

## 5.6 논리: 함축과 추론

논리는 문장을 위한 형식 언어이며 두 부분으로 이루어진다.

- **구문**<span class="gloss">syntax</span>은 어떤 문자열이 올바른 문장인지를 정한다. 산술에서 "$x + y = 4$"는 문장이고 "$x4y+ =$"는 문장이 아니다.
- **의미론**<span class="gloss">semantics</span>은 가능한 세계 각각에서 각 문장의 참 거짓을 정의한다. "$x + y = 4$"는 $x = 1$, $y = 3$인 세계에서 참이다.
- **모델**<span class="gloss">model</span>은 가능한 세계를 수학적으로 추상화한 것이다. 문장 $\alpha$가 모델 $m$에서 참이면 $m$이 $\alpha$를 **만족한다**고 하고, $M(\alpha)$는 $\alpha$의 모든 모델의 집합이다.

### 함축

$\alpha$가 참인 모든 모델에서 $\beta$도 참이면 $\alpha$가 $\beta$를 **함축**<span class="gloss">entailment</span>한다고 하고 $\alpha \models \beta$로 적는다.

$$
\alpha \models \beta \iff M(\alpha) \subseteq M(\beta)
$$

예: 에이전트가 (1,1)에서 아무것도 느끼지 못했고 (1,2)에서 미풍을 느꼈다. 칸 (2,1), (2,2), (1,3)에 구덩이가 있는지에 따라 모델은 $2^3 = 8$개이고, KB(규칙과 지각)는 그중 3개에서 참이다.

| (2,1)에 구덩이 | (2,2)에 구덩이 | (1,3)에 구덩이 | KB |
| --- | --- | --- | --- |
| 없음 | 없음 | 있음 | 참 |
| 없음 | 있음 | 없음 | 참 |
| 없음 | 있음 | 있음 | 참 |
| 그 밖의 다섯 모델 | | | 거짓 |

- $\alpha_1$ = "(2,1)에 구덩이가 없다"는 KB가 참인 모든 모델에서 참이다. $\text{KB} \models \alpha_1$.
- $\alpha_2$ = "(2,2)에 구덩이가 없다"는 KB가 참인 모델 중 두 개에서 거짓이다. $\text{KB} \not\models \alpha_2$. 에이전트는 (2,2)가 안전하다고도, 위험하다고도 결론 내릴 수 없다.

### 추론

함축은 지식 베이스에서 무엇이 따라 나오는지를 말하고, 추론은 그것을 찾아내는 절차이다. 추론 알고리즘 $i$가 KB에서 $\alpha$를 이끌어 내면 $\text{KB} \vdash_i \alpha$로 적는다.

- **모델 점검**<span class="gloss">model checking</span>: 모든 모델을 열거하고, KB가 참인 모든 모델에서 $\alpha$가 참인지 확인한다.
- **건전성**<span class="gloss">soundness</span>: 함축되는 문장만 이끌어 낸다.
- **완결성**<span class="gloss">completeness</span>: 함축되는 문장은 모두 이끌어 낼 수 있다.
- 모델의 수가 유한하면 모델 점검은 건전하고 완결적이다.
- KB가 실제 세계에서 참이라면, 건전한 절차로 이끌어 낸 문장도 모두 실제 세계에서 참이다.

::: info 연습 · 손으로 하는 함축
에이전트가 위의 동굴에서 (1,1), (1,2), (2,1)을 방문했다. 웜퍼스만 생각한다. 웜퍼스는 정확히 한 마리이고 방문한 칸에는 없으며, 어떤 칸에 악취가 있는 것은 이웃한 칸에 웜퍼스가 있는 것과 같다. 지각은 (1,1)에 악취 없음, (1,2)에 악취 없음, (2,1)에 악취 있음이다. 모델은 웜퍼스의 위치이고, 방문하지 않은 칸이 13개이므로 모델은 13개이다.

1. 지식 베이스는 어느 모델에서 참인가?
2. KB는 "웜퍼스가 (3,1)에 있다"를 함축하는가?
3. 에이전트가 (1,2)를 방문하지 않았다면 KB는 어느 모델에서 참인가? "웜퍼스가 (3,1)에 있다"를 함축하는가? "웜퍼스가 (2,2) 또는 (3,1)에 있다"는 함축하는가?
:::

::: details 풀이 및 해설
1. (2,1)의 악취는 웜퍼스가 (2,2)나 (3,1)에 있다는 뜻이다. (1,2)에 악취가 없으므로 (1,3)에도 (2,2)에도 없다. KB는 웜퍼스가 (3,1)에 있는 모델 하나에서만 참이다.
2. 함축한다. 이 문장은 KB의 모든 모델에서 참이다.
3. KB는 모델 두 개에서 참이다(웜퍼스가 (2,2) 또는 (3,1)). "웜퍼스가 (3,1)에 있다"는 그중 하나에서 거짓이므로 함축되지 않는다. "웜퍼스가 (2,2) 또는 (3,1)에 있다"는 둘 다에서 참이므로 함축된다. 함축되지 않는다는 것은 거짓이라는 뜻이 아니다. 지식이 늘면 모델이 줄고, 모델이 줄면 함축되는 문장이 늘어난다.
:::

## 5.7 명제 논리

### 구문

**명제 논리**<span class="gloss">propositional logic</span>의 **원자 문장**<span class="gloss">atomic sentence</span>은 명제 기호이며, 각 기호는 참 또는 거짓인 진술 하나를 나타낸다. 예를 들어 $P_{1,3}$은 "(1,3)에 구덩이가 있다", $B_{1,2}$는 "(1,2)에 미풍이 있다"이다. 복합 문장은 다섯 가지 연결사로 만든다.

| 연결사 | 이름 | 예 | 읽는 법 |
| --- | --- | --- | --- |
| $\neg$ | **부정**<span class="gloss">negation</span> | $\neg P_{1,1}$ | $P_{1,1}$이 아니다 |
| $\land$ | **논리곱**<span class="gloss">conjunction</span> | $B_{1,2} \land \neg B_{1,1}$ | 그리고 |
| $\lor$ | **논리합**<span class="gloss">disjunction</span> | $P_{2,2} \lor P_{1,3}$ | 또는 (하나 또는 둘 다) |
| $\Rightarrow$ | **함의**<span class="gloss">implication</span> | $P_{1,3} \Rightarrow B_{1,2}$ | ...이면 ...이다 |
| $\Leftrightarrow$ | **쌍조건**<span class="gloss">biconditional</span> | $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ | ...일 때 그리고 그때에만 |

우선순위는 높은 것부터 $\neg$, $\land$, $\lor$, $\Rightarrow$, $\Leftrightarrow$이다. **리터럴**<span class="gloss">literal</span>은 원자 문장 또는 그 부정이다.

### 의미론

모델은 모든 명제 기호에 참 또는 거짓을 정해 준다. 기호가 $n$개이면 모델은 $2^n$개이다. 복합 문장의 참 거짓은 연결사의 **진리표**<span class="gloss">truth table</span>에서 나온다.

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \Rightarrow Q$ | $P \Leftrightarrow Q$ |
| --- | --- | --- | --- | --- | --- | --- |
| F | F | T | F | F | T | T |
| F | T | T | F | T | T | F |
| T | F | F | F | T | F | F |
| T | T | F | T | T | T | T |

- $P \Rightarrow Q$는 $P$가 참이고 $Q$가 거짓일 때만 거짓이다. $P$와 $Q$ 사이에 인과 관계가 있을 필요는 없으며, 진리표는 $\neg P \lor Q$와 같다.
- 미풍 규칙은 쌍조건이어야 한다. $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$은 미풍이 구덩이가 있을 때 그리고 그때에만 생긴다는 뜻이다. 함의 $P_{1,2} \Rightarrow B_{1,1}$만으로는 구덩이 없이 미풍이 있는 것이 허용된다.

### 간단한 지식 베이스

에이전트가 (1,1)과 (1,2)를 방문한 뒤의 구덩이에 대한 지식이다.

| 문장 | 내용 |
| --- | --- |
| $R_1$: $\neg P_{1,1}$ | 시작 칸에는 구덩이가 없다 |
| $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$ | (1,1)의 미풍 규칙 |
| $R_3$: $B_{1,2} \Leftrightarrow (P_{1,1} \lor P_{2,2} \lor P_{1,3})$ | (1,2)의 미풍 규칙 |
| $R_4$: $\neg B_{1,1}$ | 지각: (1,1)에 미풍 없음 |
| $R_5$: $B_{1,2}$ | 지각: (1,2)에 미풍 있음 |

지식 베이스는 논리곱 $R_1 \land R_2 \land R_3 \land R_4 \land R_5$이다. 명제 논리에서는 미풍 규칙이 칸마다 하나씩 필요하다. "모든 칸에 대해"를 한 번에 말할 수 없다는 이 한계가 다음 주의 1차 논리로 이어진다.

### 열거에 의한 추론

기호가 7개이므로 모델은 $2^7 = 128$개이다. 각 모델에서 $R_1, \ldots, R_5$를 평가하면 KB는 3개의 모델에서만 참이다.

- 세 모델 모두에서 $P_{2,1}$과 $P_{1,2}$는 거짓이다: $\text{KB} \models \neg P_{2,1}$, $\text{KB} \models \neg P_{1,2}$.
- $P_{2,2}$는 그중 둘에서 참이고 하나에서 거짓이다. $P_{2,2}$도 $\neg P_{2,2}$도 함축되지 않지만 $\text{KB} \models P_{2,2} \lor P_{1,3}$이다.
- 이 알고리즘은 건전하고 완결적이지만 시간이 $O(2^n)$이다.

::: info 연습 · 진리표
명제 기호 세 개가 있다. $R$("지난밤에 비가 왔다"), $S$("스프링클러가 켜져 있었다"), $W$("잔디가 젖어 있다"). 두 규칙 $R \Rightarrow W$와 $S \Rightarrow W$를 안다.

1. 8개의 모델 중 두 규칙이 모두 참인 모델은 몇 개인가?
2. 지식 베이스에 $W$를 추가한다. KB는 $R$을 함축하는가?
3. KB가 두 규칙과 $\neg W$라면 $\neg R$을 함축하는가?
4. 2번과 3번의 차이를 한 문장으로 설명하라.
:::

::: details 풀이 및 해설
1. 5개. $W$가 참인 모델 넷과, $R$, $S$, $W$가 모두 거짓인 모델 하나이다.
2. 함축하지 않는다. $W$가 참인 KB의 모델은 4개이고 그중 2개에서 $R$이 거짓이다. 스프링클러 때문일 수도 있다.
3. 함축한다. $W$가 거짓인 KB의 모델은 $R$, $S$, $W$가 모두 거짓인 것 하나뿐이고 거기서 $\neg R$은 참이다.
4. 함의 $R \Rightarrow W$는 $R$에서 $W$로, 그리고 $\neg W$에서 $\neg R$로만 결론을 허용한다. $W$에서 $R$로 가는 잘못된 추론을 후건 긍정의 오류라고 한다. 원인을 추측하는 일은 논리적 함축이 아니며 7장과 9장의 확률적 추론에서 다룬다.
:::

::: tip 실습 · 파이썬으로 만든 진리표 함축
위의 지식 베이스를 파이썬 함수의 목록으로 적고, 128개의 모델을 열거해서 함축을 판정합니다. 마지막에는 TELL로 문장 하나를 추가했을 때 함축되는 문장이 늘어나는 것을 확인합니다.
:::

<PyRunner>

```python
from itertools import product
symbols = ["B11", "B12", "P11", "P12", "P21", "P22", "P13"]
KB = [                                                        # 문장 하나는 모델의 함수 하나
    lambda m: not m["P11"],                                   # R1
    lambda m: m["B11"] == (m["P12"] or m["P21"]),             # R2: B11 <=> (P12 or P21)
    lambda m: m["B12"] == (m["P11"] or m["P22"] or m["P13"]), # R3
    lambda m: not m["B11"],                                   # R4: (1,1)에서의 지각
    lambda m: m["B12"],                                       # R5: (1,2)에서의 지각
]
def models():
    for values in product([False, True], repeat=len(symbols)):
        yield dict(zip(symbols, values))
def tt_entails(kb, alpha):                                    # KB의 모든 모델에서 alpha가 참인가?
    return all(alpha(m) for m in models() if all(rule(m) for rule in kb))
kb_models = [m for m in models() if all(rule(m) for rule in KB)]
print(len(list(models())), "models,", len(kb_models), "of them satisfy the KB")
for m in kb_models:
    print("  pits in:", [s for s in symbols if s[0] == "P" and m[s]])
queries = {"not P21": lambda m: not m["P21"], "not P12": lambda m: not m["P12"], "P22": lambda m: m["P22"],
           "not P22": lambda m: not m["P22"], "P22 or P13": lambda m: m["P22"] or m["P13"]}
for name, alpha in queries.items():
    print(f"KB entails {name:10s}:", tt_entails(KB, alpha))
KB.append(lambda m: not m["P22"])                             # TELL: (2,2)에 구덩이가 없음을 알게 됨
print("after TELL(not P22), KB entails P13:", tt_entails(KB, lambda m: m["P13"]))
```

</PyRunner>

## 요약

- 백트래킹 탐색은 깊이 우선으로 한 번에 변수 하나에 값을 주고, 가능한 값이 없으면 되돌아간다. 교환 법칙 덕분에 트리의 잎이 $n! \cdot d^n$개에서 $d^n$개로 줄어든다.
- MRV는 남은 값이 가장 적은 변수를 고르고 차수 휴리스틱이 동점을 깬다. LCV는 이웃에게 가장 많은 선택지를 남기는 값을 먼저 시도한다.
- 전방 점검은 값을 준 변수의 이웃에서 모순되는 값을 지우고, MAC는 그것을 AC-3로 전파해서 막다른 길을 더 일찍 찾는다.
- 지식 기반 에이전트는 문장으로 이루어진 지식 베이스를 가지고, TELL로 문장을 추가하고 ASK로 질의한다.
- $\alpha$의 모든 모델에서 $\beta$가 참이면 $\alpha \models \beta$이다. 추론 알고리즘은 건전하고 완결적이어야 한다.
- 명제 논리는 명제 기호와 다섯 가지 연결사로 문장을 만들며, 진리표 열거는 $O(2^n)$ 시간에 함축을 판정한다.
