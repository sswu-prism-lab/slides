# 6 · 논리 추론과 1차 논리

> 🌐 [English notes](../lecture-notes-en/chapter-06) · 슬라이드: [W06 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-6/) · [W06 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-6-ko/) · 교재 7.5절, 8.1–8.3절, 9.1–9.2절

> 모델을 열거하지 않고 문장에 추론 규칙을 적용해서 결론을 증명할 수 있다. 분해는 그것만으로 완결적인 규칙이고, 한정 절에서는 전방 연쇄와 후방 연쇄가 선형 시간에 동작한다. 1차 논리는 객체와 관계, 한정사를 도입해서 명제 논리로는 칸마다 적어야 했던 규칙을 한 문장으로 말한다.

## 6.1 정리 증명

$2^n$개의 모델을 모두 열거하는 모델 점검은 기호가 많으면 너무 느리다. **정리 증명**<span class="gloss">theorem proving</span>은 모델을 보지 않고 지식 베이스의 문장에 추론 규칙을 직접 적용해서 $\alpha$의 **증명**을 만든다.

두 문장이 같은 모델에서 참이면 **논리적 동치**<span class="gloss">logical equivalence</span>라고 하고 $\alpha \equiv \beta$로 적는다.

| 동치 | 이름 |
| --- | --- |
| $\neg(\neg \alpha) \equiv \alpha$ | 이중 부정 제거 |
| $\alpha \Rightarrow \beta \equiv \neg \alpha \lor \beta$ | 함의 제거 |
| $\alpha \Rightarrow \beta \equiv \neg \beta \Rightarrow \neg \alpha$ | 대우 |
| $\alpha \Leftrightarrow \beta \equiv (\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)$ | 쌍조건 제거 |
| $\neg(\alpha \land \beta) \equiv \neg \alpha \lor \neg \beta$, $\neg(\alpha \lor \beta) \equiv \neg \alpha \land \neg \beta$ | 드모르간 |
| $\alpha \lor (\beta \land \gamma) \equiv (\alpha \lor \beta) \land (\alpha \lor \gamma)$ | 분배 |

- 문장이 모든 모델에서 참이면 **타당하다**<span class="gloss">valid</span>. 예: $P \lor \neg P$.
- 문장이 어떤 모델에서 참이면 **충족 가능하다**<span class="gloss">satisfiable</span>. 명제 논리 문장의 충족 가능성을 판정하는 SAT 문제는 NP-완전임이 처음으로 증명된 문제이다.
- **연역 정리**: $\alpha \models \beta$인 것은 $\alpha \Rightarrow \beta$가 타당한 것과 같다.
- **귀류법**<span class="gloss">proof by contradiction</span>: $\alpha \models \beta$인 것은 $\alpha \land \neg \beta$가 충족 불가능한 것과 같다. 분해가 이 형태를 쓴다.

### 추론 규칙과 증명

**추론 규칙**은 정해진 형태의 문장에서 새 문장을 이끌어 낸다. 동치도 모두 양방향의 추론 규칙이다.

$$
\textbf{전건 긍정: } \frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta} \qquad\qquad \textbf{논리곱 제거: } \frac{\alpha \land \beta}{\alpha}
$$

예: $R_2$: $B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})$와 $R_4$: $\neg B_{1,1}$에서 $\neg P_{2,1}$을 증명한다.

| 단계 | 문장 | 규칙 |
| --- | --- | --- |
| 1 | $(P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1}$ | $R_2$에 쌍조건 제거와 논리곱 제거 |
| 2 | $\neg B_{1,1} \Rightarrow \neg(P_{1,2} \lor P_{2,1})$ | 1의 대우 |
| 3 | $\neg(P_{1,2} \lor P_{2,1})$ | 2와 $R_4$에 전건 긍정 |
| 4 | $\neg P_{1,2} \land \neg P_{2,1}$ | 3에 드모르간 |
| 5 | $\neg P_{2,1}$ | 4에 논리곱 제거 |

증명을 찾는 일은 탐색 문제이다. 상태는 문장의 집합, 행동은 규칙의 적용, 목표는 $\alpha$를 포함하는 상태이다. 이 증명은 KB의 문장 중 2개만 썼다. 모델 점검이라면 관련 없는 기호까지 모두 열거한다.

## 6.2 분해

전건 긍정과 논리곱 제거만으로는 증명할 수 없는 함축이 있다. **분해**<span class="gloss">resolution</span> 규칙 하나면 완결적인 절차를 만들 수 있다.

- **절**<span class="gloss">clause</span>은 리터럴의 논리합이다.
- **상보 리터럴**<span class="gloss">complementary literals</span>(한쪽에 $\ell$, 다른 쪽에 $\neg \ell$)을 가진 두 절에서, 나머지 리터럴을 모두 모은 **분해식**<span class="gloss">resolvent</span>을 얻는다.

$$
\frac{\ell \lor \alpha, \quad \neg \ell \lor \beta}{\alpha \lor \beta} \qquad\qquad \text{예: } \frac{P_{2,2} \lor P_{1,3}, \quad \neg P_{2,2}}{P_{1,3}}
$$

$\ell$은 참이거나 거짓이다. 참이면 $\beta$가, 거짓이면 $\alpha$가 성립해야 하므로 규칙은 건전하다.

### 논리곱 표준형

분해는 절에만 적용된다. 명제 논리의 모든 문장은 절들의 논리곱인 **논리곱 표준형**<span class="gloss">conjunctive normal form, CNF</span>과 동치이다. $R_2$를 변환하면 다음과 같다.

| 단계 | 결과 |
| --- | --- |
| 1. $\Leftrightarrow$ 제거 | $(B_{1,1} \Rightarrow (P_{1,2} \lor P_{2,1})) \land ((P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1})$ |
| 2. $\Rightarrow$ 제거 | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg(P_{1,2} \lor P_{2,1}) \lor B_{1,1})$ |
| 3. $\neg$을 안쪽으로 | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land ((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1})$ |
| 4. $\lor$을 $\land$에 분배 | $(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1})$ |

### 분해 알고리즘

$\text{KB} \models \alpha$를 보이려면 $\text{KB} \land \neg \alpha$가 충족 불가능함을 보인다. $\text{KB} \land \neg \alpha$를 CNF로 바꾸고, 상보 리터럴을 가진 절의 쌍을 분해해서 새 분해식을 집합에 추가한다. **빈 절**이 나오면 $\text{KB} \models \alpha$이고, 더 추가할 절이 없으면 $\text{KB} \not\models \alpha$이다.

예: $\text{KB} = R_2 \land R_4$, $\alpha = \neg P_{2,1}$. 절은 $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$, $\neg P_{1,2} \lor B_{1,1}$, $\neg P_{2,1} \lor B_{1,1}$, $\neg B_{1,1}$, 그리고 $\neg \alpha$에서 온 $P_{2,1}$이다. $\neg P_{2,1} \lor B_{1,1}$과 $P_{2,1}$에서 $B_{1,1}$을 얻고, $B_{1,1}$과 $\neg B_{1,1}$에서 빈 절을 얻는다.

분해는 명제 논리에서 건전하고 완결적이다. 절의 집합이 충족 불가능하면 반드시 빈 절을 이끌어 낸다.

::: info 연습 · 손으로 하는 분해
기호는 $R$("비가 왔다"), $S$("스프링클러가 켜져 있었다"), $W$("잔디가 젖어 있다")이다. 지식 베이스는 $R \Rightarrow W$, $S \Rightarrow W$, $R \lor S$이다.

1. 지식 베이스를 CNF로 바꿔라.
2. $W$를 증명하려면 귀류법을 위해 어떤 절을 추가해야 하는가?
3. 분해로 빈 절을 이끌어 내라.
4. 전건 긍정만으로 $W$를 증명할 수 있는가?
:::

::: details 풀이 및 해설
1. 절 세 개: $\neg R \lor W$, $\neg S \lor W$, $R \lor S$.
2. 목표의 부정 $\neg W$.
3. $\neg R \lor W$와 $\neg W$에서 $\neg R$. $\neg S \lor W$와 $\neg W$에서 $\neg S$. $R \lor S$와 $\neg R$에서 $S$. $S$와 $\neg S$에서 빈 절. 따라서 $\text{KB} \models W$.
4. 증명할 수 없다. 전건 긍정에는 $R$이나 $S$가 알려진 사실로 필요한데 KB에는 논리합 $R \lor S$만 있다. 경우를 나누어 추론하는 것이 분해가 더해 주는 능력이다.
:::

## 6.3 혼 절과 연쇄

분해는 완결적이지만 최악의 경우 지수 시간이 걸린다. 제한된 형태의 지식 베이스에서는 선형 시간 추론이 가능하다.

- **한정 절**<span class="gloss">definite clause</span>은 양의 리터럴이 정확히 하나인 절이다. $\neg \textit{Battery} \lor \neg \textit{Key} \lor \textit{Power}$는 함의 $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$로 적을 수 있다.
- **사실**<span class="gloss">fact</span>은 전제가 없는 한정 절이고, **혼 절**<span class="gloss">Horn clause</span>은 양의 리터럴이 많아야 하나인 절이다.

자동차에 대한 지식 베이스:

| 규칙 | 사실 |
| --- | --- |
| 1. $\textit{Battery} \land \textit{Key} \Rightarrow \textit{Power}$ | $\textit{Battery}$ |
| 2. $\textit{Power} \land \textit{Fuel} \Rightarrow \textit{EngineRuns}$ | $\textit{Key}$ |
| 3. $\textit{EngineRuns} \land \textit{GearDrive} \Rightarrow \textit{Moves}$ | $\textit{Fuel}$ |
| 4. $\textit{Power} \Rightarrow \textit{Lights}$ | $\textit{GearDrive}$ |
| 5. $\textit{Lights} \land \textit{Night} \Rightarrow \textit{Visible}$ | |

### 전방 연쇄

**전방 연쇄**<span class="gloss">forward chaining</span>는 알려진 사실에서 출발해, 전제가 모두 알려진 규칙의 결론을 추가하는 일을 반복한다. 규칙마다 아직 알려지지 않은 전제의 **개수**를 유지하고, 알려졌지만 아직 처리하지 않은 기호를 **의제**<span class="gloss">agenda</span>에 담아 두면 선형 시간에 동작한다.

| 의제에서 꺼낸 기호 | 효과 | 이후의 의제 |
| --- | --- | --- |
| $\textit{Battery}$ | 규칙 1의 개수: 2 → 1 | $\textit{Key}$, $\textit{Fuel}$, $\textit{GearDrive}$ |
| $\textit{Key}$ | 규칙 1의 개수: 1 → 0, $\textit{Power}$ 추가 | $\textit{Fuel}$, $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{Fuel}$ | 규칙 2의 개수: 2 → 1 | $\textit{GearDrive}$, $\textit{Power}$ |
| $\textit{GearDrive}$ | 규칙 3의 개수: 2 → 1 | $\textit{Power}$ |
| $\textit{Power}$ | 규칙 2와 4가 0이 됨, $\textit{EngineRuns}$와 $\textit{Lights}$ 추가 | $\textit{EngineRuns}$, $\textit{Lights}$ |
| $\textit{EngineRuns}$ | 규칙 3의 개수: 1 → 0, $\textit{Moves}$ 추가 | $\textit{Lights}$, $\textit{Moves}$ |

$\textit{Moves}$는 함축된다. $\textit{Night}$가 알려지지 않았으므로 $\textit{Visible}$은 추가되지 않는다. 전방 연쇄는 한정 절에서 건전하고 완결적이며, **자료 주도**<span class="gloss">data-driven</span> 방식이어서 질의와 관련이 없는 결론도 이끌어 낸다.

### 후방 연쇄

**후방 연쇄**<span class="gloss">backward chaining</span>는 질의에서 출발한다. 어떤 기호를 증명하려면 그것을 결론으로 가진 규칙을 찾아 그 전제를 모두 재귀적으로 증명한다. $\textit{Moves}$에는 $\textit{EngineRuns}$와 $\textit{GearDrive}$가, $\textit{EngineRuns}$에는 $\textit{Power}$와 $\textit{Fuel}$이, $\textit{Power}$에는 사실인 $\textit{Battery}$와 $\textit{Key}$가 필요하다. $\textit{Lights}$와 $\textit{Visible}$에 대한 규칙은 건드리지 않는다. **목표 지향**적이다.

| | 전방 연쇄 | 후방 연쇄 |
| --- | --- | --- |
| 방향 | 사실에서 결론으로 | 질의에서 사실로 |
| 이끄는 것 | 자료: 새 사실이 규칙을 발동 | 목표: 질문이 하위 목표를 만듦 |
| 주된 용도 | 감시, 규칙 엔진 | 질문에 답하기, 진단, Prolog |
| 약점 | 관련 없는 결론도 이끌어 냄 | 주의하지 않으면 하위 목표를 반복하거나 순환함 |

::: tip 실습 · 전방 연쇄와 후방 연쇄
자동차 지식 베이스에서 전방 연쇄로 $\textit{Moves}$와 $\textit{Visible}$을 질의하고, 후방 연쇄로 $\textit{Moves}$를 증명하면서 하위 목표가 만들어지는 순서를 출력합니다.
:::

<PyRunner>

```python
from collections import deque
rules = [(["Battery", "Key"], "Power"), (["Power", "Fuel"], "EngineRuns"), (["EngineRuns", "GearDrive"], "Moves"),
         (["Power"], "Lights"), (["Lights", "Night"], "Visible")]
facts = ["Battery", "Key", "Fuel", "GearDrive"]
def forward_chaining(rules, facts, query):
    count = [len(premises) for premises, _ in rules]          # 규칙마다 아직 알려지지 않은 전제의 수
    inferred, agenda = set(), deque(facts)
    while agenda:
        p = agenda.popleft()
        if p == query:
            return True
        if p in inferred:
            continue
        inferred.add(p)
        for i, (premises, conclusion) in enumerate(rules):
            if p in premises:
                count[i] -= 1
                if count[i] == 0:                             # 전제가 모두 알려짐: 전건 긍정
                    print(f"  {' and '.join(premises)} => {conclusion}")
                    agenda.append(conclusion)
    return False
def backward_chaining(rules, facts, goal, depth=0, stack=()):
    print("  " * (depth + 1) + "prove", goal, "(fact)" if goal in facts else "")
    if goal in facts:
        return True
    if goal in stack:                                         # 순환 방지
        return False
    return any(all(backward_chaining(rules, facts, p, depth + 1, stack + (goal,)) for p in premises)
               for premises, conclusion in rules if conclusion == goal)
print("forward chaining, query Moves:");   print("  entailed:", forward_chaining(rules, facts, "Moves"))
print("forward chaining, query Visible:"); print("  entailed:", forward_chaining(rules, facts, "Visible"))
print("backward chaining, query Moves:");  print("  entailed:", backward_chaining(rules, facts, "Moves"))
```

</PyRunner>

## 6.4 왜 1차 논리인가

명제 논리에서 "어떤 칸에 미풍이 있는 것은 이웃한 칸에 구덩이가 있는 것과 같다"는 규칙에는 칸마다 문장이 하나씩 필요하다. 4 × 4 동굴에는 16개, 100 × 100 동굴에는 10,000개이다. 명제 논리는 세계가 참 또는 거짓인 사실로 이루어져 있다고 가정하고, 기호 $P_{1,2}$에는 내부 구조가 없다.

**1차 논리**<span class="gloss">first-order logic, FOL</span>는 세계가 객체와 그들 사이의 관계로 이루어져 있다고 가정한다.

| 언어 | 세계에 존재하는 것 | 사실에 대해 에이전트가 믿는 것 |
| --- | --- | --- |
| 명제 논리 | 사실 | 참 / 거짓 / 모름 |
| 1차 논리 | 사실, 객체, 관계 | 참 / 거짓 / 모름 |
| 확률론 (7장) | 사실 | 0과 1 사이의 믿음의 정도 |

- **객체**<span class="gloss">object</span>: 학생, 과목, 칸, 수, 웜퍼스.
- **관계**<span class="gloss">relation</span>: 객체들 사이에 성립하는 것. 단항 관계는 **속성**이다(Student, Hard). 인자가 더 많은 관계도 있다(Takes(학생, 과목)).
- **함수**<span class="gloss">function</span>: 입력마다 값이 정확히 하나인 관계(AdvisorOf(학생)).

1차 논리의 **모델**은 객체의 집합인 **정의역**<span class="gloss">domain</span>과, 각 상수·관계·함수 기호가 무엇을 가리키는지 정하는 **해석**<span class="gloss">interpretation</span>으로 이루어진다. 가능한 모델의 수는 엄청나게 많거나 무한하므로 진리표는 쓸 수 없다.

## 6.5 1차 논리의 구문과 의미론

| 기호 | 나타내는 것 | 예 |
| --- | --- | --- |
| 상수 기호 | 객체 | $\textit{Mina}$, $\textit{AI}$, $\textit{Kim}$ |
| 술어 기호 | 관계 | $\textit{Student}$, $\textit{Takes}$, $\textit{Hard}$ |
| 함수 기호 | 함수 | $\textit{AdvisorOf}$ |

- **항**<span class="gloss">term</span>은 객체를 가리키는 표현이다: 상수, 변수, 또는 항에 적용한 함수. 예: $\textit{AdvisorOf}(\textit{Mina})$.
- **원자 문장**은 항에 적용한 술어이다: $\textit{Takes}(\textit{Mina}, \textit{AI})$.
- 복합 문장은 명제 논리와 같은 다섯 연결사를 쓴다.

### 한정사

- **전칭 한정사**<span class="gloss">universal quantifier</span> $\forall$: $\forall x\; P$는 정의역의 모든 객체 $x$에 대해 $P$가 참이면 참이다. "모든 학생은 AI를 수강한다"는 $\forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$이다.
- **존재 한정사**<span class="gloss">existential quantifier</span> $\exists$: $\exists x\; P$는 적어도 하나의 객체 $x$에 대해 $P$가 참이면 참이다. "어떤 학생은 AI를 수강한다"는 $\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$이다.

$\forall$에는 $\Rightarrow$가, $\exists$에는 $\land$가 자연스러운 연결사이다.

| 잘못된 문장 | 실제로 말하는 것 |
| --- | --- |
| $\forall x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$ | 정의역의 모든 것이 학생이고 AI를 수강한다 |
| $\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$ | 학생이 아닌 객체가 하나만 있어도 참이 된다 |

두 한정사는 부정으로 연결된다.

$$
\neg \forall x\; P \;\equiv\; \exists x\; \neg P \qquad\qquad \neg \exists x\; P \;\equiv\; \forall x\; \neg P
$$

서로 다른 한정사는 순서에 따라 뜻이 달라진다. $\forall x\; \exists y\; \textit{Likes}(x, y)$는 "누구나 누군가를 좋아한다"이고, $\exists y\; \forall x\; \textit{Likes}(x, y)$는 "모두가 좋아하는 한 사람이 있다"이다. 둘째가 첫째를 함축하지만 그 반대는 아니다. 슬라이드의 playground에서 세 사람의 모델을 바꿔 가며 확인할 수 있다.

미풍 규칙은 한 문장이 된다.

$$
\forall s\; \textit{Breezy}(s) \Leftrightarrow \exists r\; \textit{Adjacent}(r, s) \land \textit{Pit}(r)
$$

**등호** $t_1 = t_2$는 두 항이 같은 객체를 가리키면 참이다. "미나는 적어도 두 과목을 수강한다"는 $\exists c\; \exists d\; \textit{Takes}(\textit{Mina}, c) \land \textit{Takes}(\textit{Mina}, d) \land \neg(c = d)$이다.

::: info 연습 · 자연어에서 1차 논리로
술어 $\textit{Student}(x)$, $\textit{Course}(c)$, $\textit{Takes}(x, c)$, $\textit{Hard}(c)$와 상수 $\textit{AI}$를 사용한다.

1. "모든 학생은 어떤 과목을 수강한다"를 옮겨라.
2. "모든 학생이 수강하는 과목이 있다"를 옮겨라.
3. "어려운 과목을 모두 수강하는 학생은 없다"를 옮겨라.
4. $\exists x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, \textit{AI})$는 "어떤 학생은 AI를 수강한다"의 잘못된 번역이다. AI를 수강하는 학생이 없는데도 이 문장이 참인 세계를 설명하라.
5. 1번과 2번 문장 중 어느 것이 다른 것을 함축하는가?
:::

::: details 풀이 및 해설
1. $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Takes}(x, c)$
2. $\exists c\; \textit{Course}(c) \land \forall x\; \textit{Student}(x) \Rightarrow \textit{Takes}(x, c)$
3. $\neg \exists x\; \textit{Student}(x) \land \forall c\; (\textit{Course}(c) \land \textit{Hard}(c)) \Rightarrow \textit{Takes}(x, c)$. 동치인 형태는 $\forall x\; \textit{Student}(x) \Rightarrow \exists c\; \textit{Course}(c) \land \textit{Hard}(c) \land \neg \textit{Takes}(x, c)$이다.
4. 학생이 아닌 객체가 있는 세계면 된다. 예를 들어 과목 AI 자체가 그렇다. $x = \textit{AI}$일 때 전제가 거짓이므로 함의는 참이고, $\exists$에는 그런 $x$ 하나면 충분하다. 올바른 번역은 $\exists x\; \textit{Student}(x) \land \textit{Takes}(x, \textit{AI})$이다.
5. 2번이 1번을 함축한다. 학생마다 다른 과목을 수강하는 세계에서는 1번이 참이고 2번이 거짓이다. 두 문장은 한정사의 순서만 다르다.
:::

## 6.6 1차 논리의 추론

1차 논리의 지식 베이스도 TELL과 ASK로 쓴다. 변수가 있는 질의의 답은 **치환**<span class="gloss">substitution</span>, 즉 변수에 대한 결속의 목록이다. $x$를 $\textit{Mina}$에 결속하는 치환을 $x / \textit{Mina}$로 적는다.

예로 쓸 지식 베이스:

| | 문장 |
| --- | --- |
| 규칙 | $\forall x\; \forall c\; \textit{Student}(x) \land \textit{Takes}(x, c) \land \textit{Hard}(c) \Rightarrow \textit{Busy}(x)$ |
| 사실 | $\textit{Student}(\textit{Mina})$, $\textit{Student}(\textit{Jisu})$, $\textit{Takes}(\textit{Mina}, \textit{AI})$, $\textit{Takes}(\textit{Jisu}, \textit{Art})$, $\textit{Hard}(\textit{AI})$ |

### 예시화

- **전칭 예시화**<span class="gloss">universal instantiation</span>: $\forall x\; \alpha$에서, $x$를 임의의 기초항(변수가 없는 항)으로 바꾼 $\alpha$를 추론할 수 있다.
- **존재 예시화**<span class="gloss">existential instantiation</span>: $\exists x\; \alpha$에서, $x$를 다른 어디에도 나오지 않는 새 상수(스콜렘 상수)로 바꾼 $\alpha$를 추론할 수 있다.
- **명제화**<span class="gloss">propositionalization</span>: 모든 규칙을 가능한 모든 방법으로 예시화하면 명제 논리의 방법을 쓸 수 있다. 그러나 대부분의 예시가 쓸모없다. 상수 4개만으로도 위 규칙의 예시는 16개이고 그중 하나만 발동한다. 함수 기호가 있으면 기초항이 무한히 많다.

### 단일화와 일반화된 전건 긍정

**단일화**<span class="gloss">unification</span> $\text{UNIFY}(p, q)$는 두 문장을 똑같게 만드는 치환을 돌려주고, 그런 치환이 없으면 실패한다.

| $p$ | $q$ | $\text{UNIFY}(p, q)$ |
| --- | --- | --- |
| $\textit{Takes}(\textit{Mina}, c)$ | $\textit{Takes}(\textit{Mina}, \textit{AI})$ | $c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Mina}, c)$ | $x / \textit{Mina}$, $c / \textit{AI}$ |
| $\textit{Takes}(x, \textit{AI})$ | $\textit{Takes}(\textit{Jisu}, \textit{Art})$ | 실패 |

**일반화된 전건 긍정**<span class="gloss">generalized Modus Ponens</span>: 어떤 치환 $\theta$가 규칙의 모든 전제 $p_i$를 알려진 사실 $p_i'$와 똑같게 만들면, $\theta$를 적용한 결론을 추론한다.

$$
\frac{p_1', \; p_2', \; \ldots, \; p_n', \quad (p_1 \land p_2 \land \cdots \land p_n \Rightarrow q)}{\text{SUBST}(\theta, q)}
$$

위 규칙의 전제는 $\theta$ = $x / \textit{Mina}$, $c / \textit{AI}$로 사실과 일치하므로 $\textit{Busy}(\textit{Mina})$를 추론한다. $x / \textit{Jisu}$로는 $\textit{Hard}(\textit{Art})$와 일치하는 사실이 없다. 전방 연쇄, 후방 연쇄, 분해는 정확한 일치 대신 단일화를 써서 모두 1차 논리로 확장된다.

::: info 연습 · 손으로 하는 단일화
변수는 소문자, 상수는 대문자로 시작한다. 각 쌍의 단일화 치환을 구하거나 실패하는 이유를 설명하라.

1. $\textit{Likes}(\textit{Mina}, x)$와 $\textit{Likes}(\textit{Mina}, \textit{Jisu})$
2. $\textit{Likes}(\textit{Mina}, x)$와 $\textit{Likes}(y, \textit{Hana})$
3. $\textit{Likes}(\textit{Mina}, x)$와 $\textit{Likes}(y, \textit{MotherOf}(y))$
4. $\textit{Likes}(\textit{Mina}, x)$와 $\textit{Likes}(x, \textit{Hana})$
5. $\textit{Likes}(x, \textit{MotherOf}(x))$와 $\textit{Likes}(\textit{MotherOf}(z), z)$
:::

::: details 풀이 및 해설
1. $x / \textit{Jisu}$
2. $y / \textit{Mina}$, $x / \textit{Hana}$
3. $y / \textit{Mina}$, $x / \textit{MotherOf}(\textit{Mina})$
4. 실패. $x$가 $\textit{Mina}$이면서 $\textit{Hana}$일 수는 없다. 두 문장이 서로 다른 규칙에서 왔다면 **변수 이름 분리**<span class="gloss">standardizing apart</span>로 한쪽의 변수 이름을 바꾸면 된다. $\textit{Likes}(x_2, \textit{Hana})$는 $x_2 / \textit{Mina}$, $x / \textit{Hana}$로 단일화된다.
5. 실패. 첫째 인자에서 $x / \textit{MotherOf}(z)$를 얻으면 둘째 인자는 $\textit{MotherOf}(\textit{MotherOf}(z)) = z$를 요구한다. 변수가 자기 자신을 포함해야 하므로 **출현 검사**<span class="gloss">occur check</span>가 거부한다.

꼭 필요한 것만 결속한 치환이 **가장 일반적인 단일화 치환**<span class="gloss">most general unifier</span>이다.
:::

::: tip 실습 · 파이썬으로 만든 단일화
항을 문자열과 튜플로 나타내고 단일화 알고리즘을 만듭니다. 위의 연습 문제 다섯 쌍을 풀고, 일반화된 전건 긍정으로 규칙의 전제와 일치하는 모든 치환을 찾아 결론을 이끌어 냅니다.
:::

<PyRunner>

```python
# 항은 문자열 또는 튜플 (함수 기호, 인자1, ...)이다. 변수는 소문자로 시작한다.
def is_var(t): return isinstance(t, str) and t[0].islower()
def subst(t, s):                                              # 항 t에 치환 s를 적용
    if is_var(t): return subst(s[t], s) if t in s else t
    return tuple(subst(a, s) for a in t) if isinstance(t, tuple) else t
def occurs(v, t): return v == t or (isinstance(t, tuple) and any(occurs(v, a) for a in t))
def unify(x, y, s):
    if s is None: return None
    x, y = subst(x, s), subst(y, s)
    if x == y: return s
    if is_var(x): return None if occurs(x, y) else {**s, x: y}        # 출현 검사
    if is_var(y): return unify(y, x, s)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y): s = unify(a, b, s)
        return s
    return None
def show(t): return t if isinstance(t, str) else f"{t[0]}({', '.join(show(a) for a in t[1:])})"
pairs = [(("Likes", "Mina", "x"), ("Likes", "Mina", "Jisu")), (("Likes", "Mina", "x"), ("Likes", "y", "Hana")),
         (("Likes", "Mina", "x"), ("Likes", "y", ("MotherOf", "y"))),
         (("Likes", "Mina", "x"), ("Likes", "x", "Hana")),
         (("Likes", "x", ("MotherOf", "x")), ("Likes", ("MotherOf", "z"), "z"))]
for p, q in pairs:
    s = unify(p, q, {})
    print(f"{show(p):22s} {show(q):24s}", "fail" if s is None else {v: show(subst(v, s)) for v in s})
def match(premises, facts, s):                                # 모든 전제를 만족하는 치환 전부
    if not premises: yield s; return
    for f in facts:
        s2 = unify(premises[0], f, s)
        if s2 is not None: yield from match(premises[1:], facts, s2)
F = [("Student", "Mina"), ("Student", "Jisu"), ("Takes", "Mina", "AI"), ("Takes", "Jisu", "Art"), ("Hard", "AI")]
rule = ([("Student", "x"), ("Takes", "x", "c"), ("Hard", "c")], ("Busy", "x"))
print("generalized Modus Ponens:", [show(subst(rule[1], s)) for s in match(rule[0], F, {})])
```

</PyRunner>

## 요약

- 정리 증명은 모델을 열거하는 대신 문장에 추론 규칙을 적용한다. $\alpha \models \beta$인 것은 $\alpha \land \neg \beta$가 충족 불가능한 것과 같다.
- CNF의 절에 대한 분해는 건전하고 완결적이다. KB에 $\neg \alpha$를 추가하고 빈 절을 이끌어 낸다.
- 한정 절의 지식 베이스에서는 전방 연쇄(자료 주도)와 후방 연쇄(목표 지향)로 선형 시간에 추론한다.
- 1차 논리는 객체, 관계, 함수로 이루어진 세계를 기술하고, 한정사 $\forall$와 $\exists$로 객체 전부 또는 일부에 대한 사실을 말한다.
- 예시화는 변수를 기초항으로 바꾸고, 단일화는 두 문장을 똑같게 만드는 치환을 찾는다. 일반화된 전건 긍정으로 연쇄와 분해가 1차 논리로 확장된다.
