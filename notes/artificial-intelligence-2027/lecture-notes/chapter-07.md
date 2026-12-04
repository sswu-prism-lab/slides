# 7 · 지식 표현, 계획, 불확실성

> 🌐 [English notes](../lecture-notes-en/chapter-07) · 슬라이드: [W07 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-7/) · [W07 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-7-ko/) · 교재 10.1–10.2절, 11.1–11.2절, 12.1–12.6절

> 지식 베이스의 내용은 범주와 그 관계로 조직하고, 행동은 전제 조건과 효과로 기술하면 계획기 하나가 어떤 문제든 풀 수 있다. 세계를 확실히 알 수 없을 때는 믿음의 정도를 확률로 나타내고, 베이즈 규칙으로 증거에서 원인을 추론한다.

## 7.1 지식 표현

5~6장에서 언어와 추론 방법을 배웠다. 남은 질문은 지식 베이스에 어떤 내용을 넣을 것인가이다.

- **온톨로지 공학**<span class="gloss">ontological engineering</span>은 객체의 범주, 물질과 측정값, 사건과 시간, 다른 에이전트의 믿음처럼 어디에나 나오는 일반적인 개념을 어떻게 표현할지 정하는 일이다.
- **온톨로지**<span class="gloss">ontology</span>는 한 영역의 어휘, 즉 범주와 관계, 그리고 그것들을 잇는 규칙을 정한다. **상위 온톨로지**<span class="gloss">upper ontology</span>는 가장 일반적인 개념의 틀이다.
- 서로 다른 사람이 만든 지식 베이스는 온톨로지를 공유해야 합칠 수 있다. 검색 엔진의 지식 그래프, 의학 용어 체계, 상품 분류 체계는 모두 큰 온톨로지이다.

### 범주와 객체

많은 추론은 **범주**<span class="gloss">category</span> 수준에서 일어난다. 객체 하나를 보고, 그 범주를 알아보고, 그 범주에 대해 아는 것을 쓴다.

| 내용 | 1차 논리 문장 |
| --- | --- |
| 원소 | $\textit{Mina} \in \textit{Students}$ |
| 하위 범주 | $\textit{Students} \subset \textit{Persons}$ |
| 모든 원소의 속성 | $\forall x\; x \in \textit{Students} \Rightarrow \textit{HasStudentID}(x)$ |

- **상속**<span class="gloss">inheritance</span>: 하위 범주의 원소는 그 범주의 원소이므로 범주의 속성을 가진다.
- 하위 범주 관계는 범주들을 **분류 체계**<span class="gloss">taxonomy</span>로 조직한다.
- 범주 사이의 관계: **서로소**<span class="gloss">disjoint</span>(공통 원소가 없음), **전체 분해**<span class="gloss">exhaustive decomposition</span>(합치면 범주 전체를 덮음), **분할**<span class="gloss">partition</span>(둘 다).

### 의미망과 기본값

**의미망**<span class="gloss">semantic network</span>은 범주와 객체를 노드로, 관계를 링크로 그린다. 상속은 링크를 따라 올라가는 것이다. 예: 동물 ⊃ 새 ⊃ 앵무새, 펭귄. 새에는 "날 수 있음: 예", 펭귄에는 "날 수 있음: 아니오"가 붙어 있고, Polly는 앵무새, Pip은 펭귄이다.

- "Polly는 날 수 있는가?" Polly → 앵무새 → 새로 올라가 "예"를 찾는다.
- "Pip은 날 수 있는가?" 펭귄에서 먼저 "아니오"를 찾는다. 더 구체적인 범주의 값이 일반적인 범주의 **기본값**<span class="gloss">default</span>을 덮어쓴다.
- 1차 논리로는 이것이 어렵다. $\forall x\; x \in \textit{Birds} \Rightarrow \textit{CanFly}(x)$와 "펭귄은 날지 못한다"는 모순이다. 논리는 **단조적**<span class="gloss">monotonic</span>이어서 문장을 추가해도 이미 함축된 것은 사라지지 않는다.
- 예외가 있는 기본값에는 **비단조 추론**<span class="gloss">nonmonotonic reasoning</span>이 필요하다. 또 다른 길은 "대부분의 새는 난다"를 확률로 말하는 것이다.

## 7.2 고전적 계획

**계획**<span class="gloss">planning</span>은 초기 상태에서 목표에 이르는 행동의 순서를 찾는 일이다. 2장의 탐색 에이전트는 상태가 블랙박스여서 문제마다 후속 상태 함수와 휴리스틱을 사람이 따로 작성해야 했다.

**고전적 계획**<span class="gloss">classical planning</span>은 분해된 표현을 쓴다. 상태는 사실들로, 행동은 무엇을 요구하고 무엇을 바꾸는지로 기술한다. 그러면 계획기 하나가 이 언어(PDDL)로 적은 모든 문제를 푼다. 환경은 완전 관측 가능하고, 결정적이고, 정적이며, 에이전트는 하나라고 가정한다.

- **상태**는 기초 원자 **플루언트**<span class="gloss">fluent</span>(시간에 따라 바뀔 수 있는 사실)의 논리곱이다. **닫힌 세계 가정**<span class="gloss">closed-world assumption</span>에 따라 언급되지 않은 플루언트는 모두 거짓이다.
- **목표**는 성립해야 하는 리터럴의 논리곱이다.

### 행동 스키마

**행동 스키마**<span class="gloss">action schema</span>는 변수를 써서 행동의 한 부류 전체를 기술한다. **전제 조건**<span class="gloss">precondition</span>과 **효과**<span class="gloss">effect</span>로 이루어진다.

| 행동 | 전제 조건 | 효과 |
| --- | --- | --- |
| $\textit{Move}(a, b)$ | $\textit{At}(\textit{Robot}, a) \land \textit{Adjacent}(a, b)$ | $\neg \textit{At}(\textit{Robot}, a) \land \textit{At}(\textit{Robot}, b)$ |
| $\textit{Pick}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{In}(p, r) \land \textit{HandEmpty}$ | $\neg \textit{In}(p, r) \land \neg \textit{HandEmpty} \land \textit{Holding}(p)$ |
| $\textit{Drop}(p, r)$ | $\textit{At}(\textit{Robot}, r) \land \textit{Holding}(p)$ | $\textit{In}(p, r) \land \textit{HandEmpty} \land \neg \textit{Holding}(p)$ |

기초 행동은 상태 $s$가 전제 조건의 양의 리터럴을 모두 포함하면 $s$에서 **적용 가능**하다. 효과의 양의 리터럴이 **추가 목록**<span class="gloss">add list</span>, 부정된 리터럴이 **삭제 목록**<span class="gloss">delete list</span>이다.

$$
\text{RESULT}(s, a) = (s - \text{DEL}(a)) \cup \text{ADD}(a)
$$

효과에 언급되지 않은 것은 모두 그대로 남는다. 바뀌지 않는 것을 나열할 필요가 없다.

### 예제: 배달 로봇

방 세 개가 한 줄로 이어져 있다(Lab – Hall – Office). 로봇은 물건을 한 번에 하나만 든다.

- 초기 상태: $\textit{At}(\textit{Robot}, \textit{Hall}) \land \textit{HandEmpty} \land \textit{In}(P_1, \textit{Office}) \land \textit{In}(P_2, \textit{Lab})$
- 목표: $\textit{In}(P_1, \textit{Lab}) \land \textit{In}(P_2, \textit{Office})$

**계획**<span class="gloss">plan</span>은 초기 상태에서 차례로 적용할 수 있고 목표를 만족하는 상태로 끝나는 행동의 순서이다. 가장 짧은 계획은 행동 9개이다: $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Pick}(P_2, \textit{Lab})$, $\textit{Move}(\textit{Lab}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Office})$, $\textit{Drop}(P_2, \textit{Office})$, $\textit{Pick}(P_1, \textit{Office})$, $\textit{Move}(\textit{Office}, \textit{Hall})$, $\textit{Move}(\textit{Hall}, \textit{Lab})$, $\textit{Drop}(P_1, \textit{Lab})$.

::: info 연습 · 행동 적용하기
배달 영역의 초기 상태 $s_0$를 사용한다.

1. $s_0$에서 적용 가능한 기초 행동은 무엇인가?
2. $\textit{Move}(\textit{Hall}, \textit{Lab})$를 적용하고 이어서 $\textit{Pick}(P_2, \textit{Lab})$를 적용하라. 각 행동의 추가 목록과 삭제 목록, 결과 상태 $s_2$를 적어라.
3. $s_2$에서 $\textit{Pick}(P_1, \textit{Office})$는 적용 가능한가?
4. 로봇이 두 물건을 한꺼번에 들 수 있다면 스키마를 어떻게 바꾸는가? 가장 짧은 계획이 더 짧아지는가?
:::

::: details 풀이 및 해설
1. $\textit{Move}(\textit{Hall}, \textit{Lab})$와 $\textit{Move}(\textit{Hall}, \textit{Office})$뿐이다.
2. Move: 삭제 $\textit{At}(\textit{Robot}, \textit{Hall})$, 추가 $\textit{At}(\textit{Robot}, \textit{Lab})$. Pick: 삭제 $\textit{In}(P_2, \textit{Lab})$와 $\textit{HandEmpty}$, 추가 $\textit{Holding}(P_2)$. 결과는 $s_2 = \textit{At}(\textit{Robot}, \textit{Lab}) \land \textit{Holding}(P_2) \land \textit{In}(P_1, \textit{Office})$.
3. 적용할 수 없다. $\textit{At}(\textit{Robot}, \textit{Office})$와 $\textit{HandEmpty}$가 성립하지 않는다.
4. $\textit{Pick}$의 전제 조건, 그리고 $\textit{Pick}$과 $\textit{Drop}$의 효과에서 $\textit{HandEmpty}$를 없앤다. 가장 짧은 계획은 여전히 9개이다. 물건마다 집기와 놓기가 한 번씩(행동 4개) 필요하고, 로봇은 한쪽 끝으로 갔다가 반대쪽 끝으로 가고 다시 돌아와야 한다(이동 $1 + 2 + 2 = 5$번). 두 물건이 서로 반대 방향으로 가므로 한꺼번에 들어도 줄어드는 것이 없다.
:::

## 7.3 탐색으로서의 계획

계획 문제는 탐색 문제를 정의한다. 행동은 그 상태에서 전제 조건이 성립하는 기초 행동이고, 결과는 삭제 목록을 지우고 추가 목록을 더한 상태이며, 목표 검사는 상태가 목표의 모든 리터럴을 포함하는지이다.

- **전방 탐색**<span class="gloss">forward search, progression</span>은 초기 상태에서 출발해 목표 상태가 나올 때까지 행동을 적용한다. 적용 가능한 행동 중 다수가 목표와 관련이 없고, 플루언트가 $n$개이면 상태가 $2^n$개까지 있을 수 있다는 것이 어려움이다.
- **후방 탐색**<span class="gloss">backward search, regression</span>은 목표에서 출발해 어떤 행동이 마지막 단계였을지를 묻는다. 목표의 리터럴을 추가하고 아무것도 삭제하지 않는 **관련 있는** 행동만 고려한다. 목표 $g$를 행동 $a$에 대해 회귀시키면 $g' = (g - \text{ADD}(a)) \cup \text{PRECOND}(a)$가 된다.
- 상태와 행동의 구조가 알려져 있으므로 문제 기술에서 휴리스틱을 자동으로 만들 수 있다. 2장에서처럼 **완화된 문제**를 푼다.
  - **전제 조건 무시**: 모든 행동이 언제나 적용 가능하다. 추정값은 대략 만족되지 않은 목표의 수이다.
  - **삭제 목록 무시**: 어떤 것도 거짓이 되지 않으므로 진전이 취소되지 않는다.

배달 문제에서 확장한 상태의 수(슬라이드의 playground로 측정). 셋 모두 9단계 계획을 찾고, 도달 가능한 상태는 45개이다.

| 탐색 | 너비 우선 | A\* (만족되지 않은 목표의 수) | A\* (집기, 운반, 놓기 비용) |
| --- | --- | --- | --- |
| 확장한 상태의 수 | 37 | 34 | 18 |

::: tip 실습 · 파이썬으로 만든 계획기
배달 영역의 행동을 추가 목록과 삭제 목록으로 적고, 전방 너비 우선 탐색으로 계획을 찾습니다. 목표만 바꾸면 같은 계획기가 다른 문제를 풉니다.
:::

<PyRunner>

```python
from collections import deque
rooms, packages = ["Lab", "Hall", "Office"], ["P1", "P2"]
adjacent = {("Lab", "Hall"), ("Hall", "Lab"), ("Hall", "Office"), ("Office", "Hall")}
def actions(state):                                     # 적용 가능한 행동의 (이름, 삭제 목록, 추가 목록)
    here = next(f[1] for f in state if f[0] == "At")
    for r in rooms:
        if (here, r) in adjacent:
            yield f"Move({here}, {r})", {("At", here)}, {("At", r)}
    for p in packages:
        if ("In", p, here) in state and ("HandEmpty",) in state:
            yield f"Pick({p}, {here})", {("In", p, here), ("HandEmpty",)}, {("Holding", p)}
        if ("Holding", p) in state:
            yield f"Drop({p}, {here})", {("Holding", p)}, {("In", p, here), ("HandEmpty",)}
def plan(initial, goal):                                # 전방 너비 우선 탐색
    frontier, reached, expanded = deque([(initial, [])]), {initial}, 0
    while frontier:
        state, steps = frontier.popleft(); expanded += 1
        if goal <= state:                               # 상태가 목표의 모든 리터럴을 포함
            return steps, expanded
        for name, delete, add in actions(state):
            result = frozenset((state - delete) | add)  # RESULT(s, a) = (s - DEL(a)) + ADD(a)
            if result not in reached:
                reached.add(result); frontier.append((result, steps + [name]))
    return None, expanded
initial = frozenset({("At", "Hall"), ("HandEmpty",), ("In", "P1", "Office"), ("In", "P2", "Lab")})
steps, expanded = plan(initial, {("In", "P1", "Lab"), ("In", "P2", "Office")})
print(f"plan with {len(steps)} actions, {expanded} states expanded")
for i, name in enumerate(steps, 1):
    print(f"  {i}. {name}")
steps, expanded = plan(initial, {("In", "P1", "Hall"), ("In", "P2", "Hall")})
print("another goal, both packages in the hall:", len(steps), "actions,", expanded, "states expanded")
```

</PyRunner>

## 7.4 불확실성 아래에서의 행동

실제 에이전트가 진실 전체를 아는 경우는 드물다. 환경은 부분적으로만 관측되고, 감지기에는 잡음이 있고, 행동의 결과도 확실하지 않다. 의학 진단 규칙을 논리로 적어 보면 $\textit{Fever} \Rightarrow \textit{Flu}$는 틀렸고(열의 원인은 많다), $\textit{Flu} \Rightarrow \textit{Fever}$도 틀렸다(독감 환자가 모두 열이 나지는 않는다).

논리가 실패하는 이유는 세 가지이다.

- **게으름**: 모든 조건과 예외를 나열하기에는 일이 너무 많다.
- **이론적 무지**: 영역에 대한 완전한 이론이 없다.
- **실용적 무지**: 규칙을 다 알더라도 이 환자에게 모든 검사를 할 수는 없다.

에이전트는 **믿음의 정도**<span class="gloss">degree of belief</span>만 가질 수 있고, 그 도구가 확률론이다.

### 확률과 효용

믿음만으로는 무엇을 할지 정해지지 않는다. 예: 중간고사를 보러 집에서 얼마나 일찍 나설까? 제시간에 도착하면 **효용**<span class="gloss">utility</span> 100, 시험을 놓치면 −500, 일찍 나선 1분마다 −0.2라고 하자.

| 계획 | 제시간에 도착할 확률 | 기대 효용 |
| --- | --- | --- |
| 30분 전에 출발 | 0.70 | $0.70 \times 100 + 0.30 \times (-500) - 6 = -86$ |
| 60분 전에 출발 | 0.95 | $0.95 \times 100 + 0.05 \times (-500) - 12 = 58$ |
| 120분 전에 출발 | 0.999 | $0.999 \times 100 + 0.001 \times (-500) - 24 = 75.4$ |
| 240분 전에 출발 | 0.9999 | $0.9999 \times 100 + 0.0001 \times (-500) - 48 = 51.9$ |

성공 확률이 가장 높은 계획이 가장 좋은 계획은 아니다. **결정 이론 = 확률론 + 효용 이론**이며, 합리적인 에이전트는 **기대 효용이 최대**<span class="gloss">maximum expected utility, MEU</span>인 행동을 고른다.

## 7.5 확률

- **가능한 세계**<span class="gloss">possible world</span> $\omega$는 상황에 대한 완전한 기술 하나이다. 세계마다 0과 1 사이의 확률이 있고 그 합은 1이다.
- **사건**<span class="gloss">event</span>은 명제로 기술되는 세계의 집합이고, 그 확률은 세계들의 확률의 합이다. 따라서 $P(\neg a) = 1 - P(a)$, $P(a \lor b) = P(a) + P(b) - P(a \land b)$이다.
- **확률 변수**<span class="gloss">random variable</span>에는 값의 정의역이 있다. $\textit{Flu} = \textit{true}$를 $\textit{flu}$로, $\textit{Flu} = \textit{false}$를 $\neg \textit{flu}$로 적는다.
- **사전 확률**<span class="gloss">prior probability</span>은 다른 정보가 없을 때의 믿음이고, **조건부 확률**<span class="gloss">conditional probability</span>은 증거가 주어졌을 때의 믿음이다.

$$
P(a \mid b) = \frac{P(a \land b)}{P(b)}, \qquad P(a \land b) = P(a \mid b)\, P(b) \quad \text{(곱 규칙)}
$$

- 굵은 글씨의 $\mathbf{P}(X)$는 **분포** 전체, 즉 $X$의 모든 값의 확률이다.

### 완전 결합 분포를 이용한 추론

**완전 결합 분포**<span class="gloss">full joint distribution</span>는 모든 변수의 값의 모든 조합에 확률을 준다.

| | $\textit{fever}$, $\textit{cough}$ | $\textit{fever}$, $\neg \textit{cough}$ | $\neg \textit{fever}$, $\textit{cough}$ | $\neg \textit{fever}$, $\neg \textit{cough}$ |
| --- | --- | --- | --- | --- |
| $\textit{flu}$ | 0.056 | 0.024 | 0.014 | 0.006 |
| $\neg \textit{flu}$ | 0.018 | 0.072 | 0.162 | 0.648 |

- **주변화**<span class="gloss">marginalization</span>: 다른 변수를 모두 더해서 없앤다. $P(\textit{fever}) = 0.056 + 0.024 + 0.018 + 0.072 = 0.17$.
- 조건부 확률: 증거와 맞는 칸들만 남기고 그 안에서의 비율을 구한다.

$$
P(\textit{flu} \mid \textit{fever}) = \frac{P(\textit{flu} \land \textit{fever})}{P(\textit{fever})} = \frac{0.056 + 0.024}{0.17} = 0.47
$$

- **정규화**<span class="gloss">normalization</span>: 분모는 $\textit{Flu}$의 두 값에 대해 같으므로, 분자만 계산한 뒤 합이 1이 되도록 나눈다. $\mathbf{P}(\textit{Flu} \mid \textit{fever}) = \alpha \langle 0.08, 0.09 \rangle = \langle 0.47, 0.53 \rangle$.
- 부울 변수가 $n$개이면 표에는 $2^n$개의 칸이 필요하다.

::: info 연습 · 결합 분포표로 하는 추론
위의 완전 결합 분포를 사용한다.

1. $P(\textit{flu})$와 $P(\textit{cough})$를 구하라.
2. $P(\textit{flu} \lor \textit{fever})$를 구하라.
3. $P(\textit{flu} \mid \textit{fever} \land \textit{cough})$를 구하라.
4. $P(\textit{flu} \mid \textit{fever} \land \neg \textit{cough})$를 구하라. 기침이 없다는 것도 증거인가?
:::

::: details 풀이 및 해설
1. $P(\textit{flu}) = 0.056 + 0.024 + 0.014 + 0.006 = 0.10$, $P(\textit{cough}) = 0.056 + 0.014 + 0.018 + 0.162 = 0.25$.
2. $P(\textit{flu}) + P(\textit{fever}) - P(\textit{flu} \land \textit{fever}) = 0.10 + 0.17 - 0.08 = 0.19$.
3. $0.056 / (0.056 + 0.018) = 0.76$. 두 번째 증상이 믿음을 0.47에서 0.76으로 올린다.
4. $0.024 / (0.024 + 0.072) = 0.25$. 증상이 없다는 것은 독감에 반하는 증거이다. 믿음이 0.47에서 0.25로 내려간다. 확률적 추론은 논리와 달리 비단조적이어서 새 증거가 믿음을 낮출 수 있다.
:::

### 독립

한 변수를 아는 것이 다른 변수에 대해 아무것도 알려 주지 않으면 두 변수는 **독립**<span class="gloss">independent</span>이다.

$$
P(a \mid b) = P(a) \qquad\text{또는}\qquad P(a \land b) = P(a)\, P(b)
$$

- 표에 값이 4개인 $\textit{Weather}$를 추가하면 32칸이 되지만, 날씨는 환자의 독감과 상관이 없으므로 8칸과 4칸의 표 두 개면 된다. 독립인 동전 던지기 $n$번이면 $2^n$개 대신 $n$개의 수면 된다.
- 독립은 영역에 대한 지식이다.
- $\textit{Fever}$와 $\textit{Cough}$는 독립이 아니다. $P(\textit{fever} \land \textit{cough}) = 0.074$인데 $P(\textit{fever})\, P(\textit{cough}) = 0.17 \times 0.25 = 0.0425$이다. 둘 다 독감이 원인이므로 하나를 보면 다른 하나의 가능성이 커진다.

## 7.6 베이즈 규칙

곱 규칙을 두 가지로 적고 $P(a)$로 나누면 **베이즈 규칙**<span class="gloss">Bayes' rule</span>이 된다.

$$
P(b \mid a) = \frac{P(a \mid b)\, P(b)}{P(a)} \qquad\qquad P(\textit{cause} \mid \textit{effect}) = \frac{P(\textit{effect} \mid \textit{cause})\, P(\textit{cause})}{P(\textit{effect})}
$$

우리는 대개 **인과** 방향인 $P(\textit{effect} \mid \textit{cause})$를 알고, 필요한 것은 **진단** 방향인 $P(\textit{cause} \mid \textit{effect})$이다.

예: 어떤 질병이 인구의 1%에게 있다. 검사는 환자의 90%에서 질병을 찾아내고(민감도), 건강한 사람의 5%에게 잘못된 양성을 낸다. 양성 판정을 받은 사람이 실제로 질병이 있을 확률은

$$
P(d \mid +) = \frac{0.90 \times 0.01}{0.90 \times 0.01 + 0.05 \times 0.99} = \frac{0.009}{0.0585} = 0.154
$$

10,000명 중 환자 100명 가운데 90명이 양성이지만, 건강한 9,900명 가운데 495명도 양성이다. 사전 확률을 무시하는 흔한 실수를 기저율 무시라고 한다. 슬라이드의 playground에서 세 수치를 바꿔 가며 확인할 수 있다.

::: info 연습 · 손으로 하는 베이즈 규칙
1. 스팸 필터가 스팸 메일의 95%와 정상 메일의 2%에 표시를 한다. 들어오는 메일의 20%가 스팸이다. 표시가 붙은 메일이 스팸일 확률은?
2. 위의 검사(민감도 90%, 잘못된 양성 5%)를 인구의 0.1%에게만 있는 질병에 쓰면 $P(d \mid +)$는 얼마인가?
3. 사전 확률 1%인 질병에서 검사를 한 번 더 받았고 다시 양성이 나왔다. 실제 상태가 주어지면 두 결과는 독립이라고 가정한다. 질병이 있을 확률은?
4. 1번과 2번의 답이 크게 다른 이유는 무엇인가?
:::

::: details 풀이 및 해설
1. $\dfrac{0.95 \times 0.2}{0.95 \times 0.2 + 0.02 \times 0.8} = \dfrac{0.19}{0.206} = 0.92$
2. $\dfrac{0.90 \times 0.001}{0.90 \times 0.001 + 0.05 \times 0.999} = \dfrac{0.0009}{0.05085} = 0.018$
3. 첫 검사 뒤의 사후 확률 0.154가 두 번째 검사의 사전 확률이 된다. $\dfrac{0.90 \times 0.154}{0.90 \times 0.154 + 0.05 \times 0.846} = 0.77$. 증거가 들어올 때마다 믿음을 한 단계씩 갱신한다.
4. 사전 확률이 다르다. 메일의 20%가 스팸이지만 질병은 0.1%의 사람에게만 있다. 원인이 드물면 양성 결과의 대부분은 원인이 없는 많은 경우에서 나온다.
:::

### 조건부 독립과 나이브 베이즈

$\textit{Fever}$와 $\textit{Cough}$는 독립이 아니지만, 환자가 독감인지를 알고 나면 기침은 열에 대해 더 알려 주는 것이 없다. 둘은 $\textit{Flu}$가 주어졌을 때 **조건부 독립**<span class="gloss">conditionally independent</span>이다.

$$
P(\textit{fever} \land \textit{cough} \mid \textit{flu}) = P(\textit{fever} \mid \textit{flu})\, P(\textit{cough} \mid \textit{flu}) \qquad (0.56 = 0.8 \times 0.7)
$$

8칸짜리 결합 분포표 전체가 수 5개에서 나온다: $P(\textit{flu}) = 0.1$, $P(\textit{fever} \mid \textit{flu}) = 0.8$, $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$, $P(\textit{cough} \mid \textit{flu}) = 0.7$, $P(\textit{cough} \mid \neg \textit{flu}) = 0.2$.

**나이브 베이즈 모델**<span class="gloss">naive Bayes model</span>은 원인 하나와, 원인이 주어지면 서로 조건부 독립인 여러 결과로 이루어진다.

$$
\mathbf{P}(\textit{Cause} \mid e_1, \ldots, e_n) = \alpha\, \mathbf{P}(\textit{Cause}) \prod_{i} \mathbf{P}(e_i \mid \textit{Cause})
$$

- 부울 결과가 $n$개이면 $2^{n+1}$개 대신 $2n + 1$개의 수가 필요하다.
- 표로 확인: $\mathbf{P}(\textit{Flu} \mid \textit{fever}, \textit{cough}) = \alpha \langle 0.1 \times 0.8 \times 0.7,\; 0.9 \times 0.1 \times 0.2 \rangle = \langle 0.76, 0.24 \rangle$.
- "나이브"라고 부르는 이유는 원인이 주어져도 결과들이 실제로는 독립이 아닌 경우가 많기 때문이다. 그래도 텍스트 분류 등에서 잘 동작한다.

::: tip 실습 · 나이브 베이즈 스팸 필터
메시지 10개로 단어의 조건부 확률을 추정하고(1을 더하는 평활화 사용), 새 메시지가 스팸일 확률을 계산합니다. 클래스의 사전 확률에 단어마다의 가능도를 곱한 뒤 정규화합니다.
:::

<PyRunner>

```python
from collections import Counter
spam = ["win free prize now", "free money now", "claim your free prize", "win money"]
ham = ["meeting at noon", "project meeting tomorrow", "lunch at noon", "free for lunch tomorrow",
       "see you at the meeting", "project report"]
train = [("spam", text) for text in spam] + [("ham", text) for text in ham]
classes = ["spam", "ham"]
prior = {c: sum(label == c for label, _ in train) / len(train) for c in classes}
counts = {c: Counter(w for label, text in train if label == c for w in text.split()) for c in classes}
vocabulary = {w for _, text in train for w in text.split()}
def likelihood(word, c):                                   # 1을 더하는 평활화를 쓴 P(단어 | 클래스)
    return (counts[c][word] + 1) / (sum(counts[c].values()) + len(vocabulary))
def classify(text):
    score = dict(prior)                                    # P(클래스) × P(단어 | 클래스)의 곱
    for word in text.split():
        if word in vocabulary:
            for c in classes:
                score[c] *= likelihood(word, c)
    total = sum(score.values())                            # 정규화
    return {c: round(score[c] / total, 3) for c in classes}
print("priors:", prior, " vocabulary size:", len(vocabulary))
for word in ["free", "prize", "meeting"]:
    print(f"P({word} | spam) = {likelihood(word, 'spam'):.3f}   P({word} | ham) = {likelihood(word, 'ham'):.3f}")
for text in ["free prize tomorrow", "meeting about the project", "free lunch at the meeting"]:
    print(f"{text!r:30s} ->", classify(text))
```

</PyRunner>

## 요약

- 온톨로지 공학은 지식 베이스의 내용을 범주와 그 관계로 조직한다. 원소는 범주의 속성을 상속하고, 예외가 있는 기본값은 단조적인 논리와 맞지 않는다.
- 고전적 계획은 상태를 플루언트의 논리곱으로, 행동을 전제 조건과 효과(추가 목록과 삭제 목록)를 가진 스키마로 기술한다.
- 계획 문제는 탐색 문제이고, 분해된 표현 덕분에 완화된 문제에서 영역에 독립적인 휴리스틱을 얻는다.
- 불확실성 아래에서 에이전트는 믿음의 정도를 가지며, 합리적인 에이전트는 기대 효용을 최대화한다.
- 완전 결합 분포는 주변화와 정규화로 모든 질의에 답하지만 크기가 지수적이다.
- 베이즈 규칙은 인과적 지식을 진단적 믿음으로 바꾼다. 조건부 독립을 쓰는 나이브 베이즈 모델에는 선형 개수의 매개변수면 된다.
