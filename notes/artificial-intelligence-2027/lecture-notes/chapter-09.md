# 9 · 베이즈 네트워크

> 🌐 [English notes](../lecture-notes-en/chapter-09) · 슬라이드: [W09 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-9/) · [W09 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-9-ko/) · 교재 13.1–13.4절

> 베이즈 네트워크는 변수 사이의 직접적인 의존 관계를 그래프로 나타내고, 노드마다 작은 확률표를 붙여 결합 분포 전체를 간결하게 정의한다. 질의에 대한 답은 숨은 변수에 대해 더해서 정확히 구하거나, 네트워크에서 표본을 만들어 근사적으로 구한다.

## 9.1 베이즈 네트워크

완전 결합 분포는 모든 질의에 답하지만 부울 변수가 $n$개이면 $2^n - 1$개의 수가 필요하다. 7장의 나이브 베이즈 모델은 원인 하나와 조건부 독립인 결과들이라는 정해진 패턴 하나만 썼다. 실제 영역에서는 증상 하나에 원인이 여럿일 수 있고, 결과가 또 다른 결과를 낳는다.

**베이즈 네트워크**<span class="gloss">Bayesian network</span>는 확률이 붙은 방향 그래프이다.

- **노드** 하나가 확률 변수 하나이다.
- $X$에서 $Y$로 가는 방향 간선은 $X$가 $Y$의 **부모**<span class="gloss">parent</span>, 즉 $X$가 $Y$에 직접 영향을 준다는 뜻이다.
- 그래프에 방향 순환이 없다(방향성 비순환 그래프, DAG).
- 각 노드에는 조건부 분포 $\mathbf{P}(X_i \mid \textit{Parents}(X_i))$가 있다. 이산 변수에서는 **조건부 확률표**<span class="gloss">conditional probability table, CPT</span>이며, 부모 값의 조합마다 행이 하나씩 있다.

구조(노드와 간선)는 어느 변수가 어느 변수에 직접 의존하는지를, 매개변수(CPT의 수)는 얼마나 강하게 의존하는지를 말한다.

### 예제: 진단 네트워크

학생에 대한 다섯 부울 변수 $\textit{Flu}$(독감), $\textit{Allergy}$(알레르기), $\textit{Fever}$(열), $\textit{Cough}$(기침), $\textit{Absent}$(결석)를 쓴다. 간선은 $\textit{Flu} \to \textit{Fever}$, $\textit{Flu} \to \textit{Cough}$, $\textit{Allergy} \to \textit{Cough}$, $\textit{Fever} \to \textit{Absent}$이다.

| 노드 | 부모 | 참일 확률 |
| --- | --- | --- |
| $\textit{Flu}$ | 없음 | 0.1 |
| $\textit{Allergy}$ | 없음 | 0.2 |
| $\textit{Fever}$ | $\textit{Flu}$ | $\textit{Flu}$가 참이면 0.8, 거짓이면 0.1 |
| $\textit{Cough}$ | $\textit{Flu}$, $\textit{Allergy}$ | (T, T) 0.9, (T, F) 0.65, (F, T) 0.6, (F, F) 0.1 |
| $\textit{Absent}$ | $\textit{Fever}$ | $\textit{Fever}$가 참이면 0.7, 거짓이면 0.05 |

수 10개가 31칸짜리 결합 분포표 전체를 정한다. 7장의 수치와도 맞는다: $P(\textit{cough} \mid \textit{flu}) = 0.2 \times 0.9 + 0.8 \times 0.65 = 0.7$.

## 9.2 의미

베이즈 네트워크의 의미는 완전 결합 분포의 모든 칸이 각 CPT에서 수 하나씩을 가져와 곱한 것이라는 점이다.

$$
P(x_1, \ldots, x_n) = \prod_{i=1}^{n} P(x_i \mid \textit{parents}(X_i))
$$

예: $P(\textit{flu}, \neg \textit{allergy}, \textit{fever}, \textit{cough}, \textit{absent}) = 0.1 \times 0.8 \times 0.8 \times 0.65 \times 0.7 = 0.029$.

곱 규칙으로는 언제나 **연쇄 법칙**<span class="gloss">chain rule</span> $P(x_1, \ldots, x_n) = P(x_1)\, P(x_2 \mid x_1) \cdots P(x_n \mid x_1, \ldots, x_{n-1})$을 쓸 수 있다. 네트워크는 각 인수에서 부모만 중요하다고 주장한다. 없는 간선 하나하나가 조건부 독립에 대한 주장이다.

### 간결성

| | 완전 결합 분포 | 베이즈 네트워크 |
| --- | --- | --- |
| 부울 변수 $n$개, 부모 많아야 $k$개 | $2^n - 1$ | 많아야 $n \cdot 2^k$ |
| 진단 네트워크 ($n = 5$) | 31 | $1 + 1 + 2 + 4 + 2 = 10$ |
| $n = 30$, $k = 5$ | 약 $10^9$ | 많아야 960 |

부모의 수가 적게 유지되는 한 크기는 변수 개수에 선형으로 늘어난다. 간결성은 없는 간선에서 나온다. 수가 적으면 데이터나 전문가에게서 그 수를 얻는 것도 가능해진다.

::: info 연습 · 네트워크 읽기
진단 네트워크를 사용한다.

1. 다섯 변수가 모두 거짓일 확률을 구하라.
2. $P(\neg \textit{flu}, \textit{allergy}, \neg \textit{fever}, \textit{cough}, \neg \textit{absent})$를 구하라.
3. 부모가 $\textit{Fever}$와 $\textit{Cough}$인 새 노드 $\textit{Tired}$를 추가하면 네트워크에 수가 몇 개 더 필요한가? 완전 결합 분포표는 몇 칸이 되는가?
4. 이 네트워크에 따르면 알레르기는 열에 직접 영향을 주는가?
:::

::: details 풀이 및 해설
1. $0.9 \times 0.8 \times 0.9 \times 0.9 \times 0.95 = 0.554$
2. $0.9 \times 0.2 \times 0.9 \times 0.6 \times 0.95 = 0.092$
3. 부울 부모가 2개이므로 4개가 더 필요하다(모두 14개). 완전 결합 분포표는 31칸에서 $2^6 - 1 = 63$칸이 된다.
4. 주지 않는다. $\textit{Allergy}$에서 $\textit{Fever}$로 가는 간선이 없고 $\textit{Fever}$의 부모는 $\textit{Flu}$뿐이다. 공통 원인도 없으므로 둘은 완전히 독립이기도 하다.
:::

## 9.3 구조

### 네트워크 구성하기

1. 변수의 순서 $X_1, \ldots, X_n$을 정한다.
2. $X_i$마다 앞선 변수 중 최소한의 집합을 부모로 고른다. 그 부모가 주어지면 나머지 앞선 변수는 상관이 없어야 한다.
3. $X_i$의 CPT를 적는다.

어떤 순서로 해도 같은 결합 분포를 나타내는 네트워크가 나오지만, 얼마나 간결한지는 순서가 결정한다. **원인을 결과보다 먼저** 놓으면 간선 4개, 수 10개인 네트워크가 나온다. 결과를 먼저 놓으면($\textit{Absent}$, $\textit{Cough}$, $\textit{Fever}$, $\textit{Allergy}$, $\textit{Flu}$) 간선이 더 필요하고, $P(\textit{cough} \mid \textit{absent})$처럼 주기 부자연스러운 수치가 필요해진다.

### 조건부 독립

노드는 부모가 주어지면 자손이 아닌 모든 노드와 조건부 독립이다. 세 가지 기본 패턴이 있다.

| 패턴 | 예 | 성질 |
| --- | --- | --- |
| 사슬 | 독감 → 열 → 결석 | 열을 알고 나면 독감은 결석에 대해 더 알려 주는 것이 없다 |
| 공통 원인 | 열 ← 독감 → 기침 | 열과 기침은 종속이지만 독감이 주어지면 독립이다 |
| 공통 결과 | 독감 → 기침 ← 알레르기 | 독감과 알레르기는 독립이지만 기침이 관측되면 종속이 된다 |

마지막 패턴이 **설명 소거**<span class="gloss">explaining away</span>이다. 기침하는 학생이 독감임을 알면 기침이 이미 설명되므로 알레르기일 가능성은 줄어든다: $P(\textit{allergy}) = 0.20$, $P(\textit{allergy} \mid \textit{cough}) = 0.50$, $P(\textit{allergy} \mid \textit{cough}, \textit{flu}) = 0.26$.

노드의 **마르코프 담요**<span class="gloss">Markov blanket</span>는 부모, 자식, 자식의 다른 부모이다. 이것이 주어지면 노드는 네트워크의 나머지 전부와 독립이다. 슬라이드의 playground에서 노드에 증거를 주면서 이 성질들을 확인할 수 있다.

::: tip 실습 · 파이썬으로 만든 베이즈 네트워크
진단 네트워크를 딕셔너리로 적고, 결합 확률을 노드마다 인수 하나씩의 곱으로 계산합니다. 32개의 세계를 모두 더해 질의에 답하면서 설명 소거와 사슬의 조건부 독립을 확인합니다.
:::

<PyRunner>

```python
from itertools import product
parents = {"Flu": [], "Allergy": [], "Fever": ["Flu"], "Cough": ["Flu", "Allergy"], "Absent": ["Fever"]}
cpt = {"Flu": {(): 0.1}, "Allergy": {(): 0.2}, "Fever": {(True,): 0.8, (False,): 0.1},   # P(X = 참 | 부모)
       "Cough": {(True, True): 0.9, (True, False): 0.65, (False, True): 0.6, (False, False): 0.1},
       "Absent": {(True,): 0.7, (False,): 0.05}}
variables = list(parents)
def prob(var, value, world):                               # P(var = value | world에서 부모가 가진 값)
    p = cpt[var][tuple(world[x] for x in parents[var])]
    return p if value else 1 - p
def joint(world):                                          # 노드마다 인수 하나씩의 곱
    result = 1.0
    for var in variables:
        result *= prob(var, world[var], world)
    return result
worlds = [dict(zip(variables, values)) for values in product([True, False], repeat=len(variables))]
print("worlds:", len(worlds), "  sum of all joint probabilities:", round(sum(joint(w) for w in worlds), 6))
print("numbers in the network:", sum(len(t) for t in cpt.values()), "  full joint table:", len(worlds) - 1)
example = dict(Flu=True, Allergy=False, Fever=True, Cough=True, Absent=True)
print("P(flu, no allergy, fever, cough, absent) =", round(joint(example), 5))
def query(var, evidence):                                  # 결합 확률을 더해서 구한 P(var = 참 | 증거)
    match = [w for w in worlds if all(w[k] == v for k, v in evidence.items())]
    return sum(joint(w) for w in match if w[var]) / sum(joint(w) for w in match)
print("P(allergy)              =", round(query("Allergy", {}), 3))
print("P(allergy | cough)      =", round(query("Allergy", {"Cough": True}), 3))
print("P(allergy | cough, flu) =", round(query("Allergy", {"Cough": True, "Flu": True}), 3), "  <- explaining away")
print("P(flu | absent)         =", round(query("Flu", {"Absent": True}), 3))
print("P(flu | absent, fever)  =", round(query("Flu", {"Absent": True, "Fever": True}), 3),
      "  P(flu | fever) =", round(query("Flu", {"Fever": True}), 3))
```

</PyRunner>

## 9.4 정확한 추론

기본 과제는 **증거 변수**의 관측값 $\mathbf{e}$가 주어졌을 때 **질의 변수** $X$의 사후 분포를 계산하는 것이다. 나머지 변수는 **숨은 변수**<span class="gloss">hidden variable</span> $\mathbf{Y}$이며 그 모든 값에 대해 더해야 한다.

$$
\mathbf{P}(X \mid \mathbf{e}) = \alpha\, \mathbf{P}(X, \mathbf{e}) = \alpha \sum_{\mathbf{y}} \mathbf{P}(X, \mathbf{e}, \mathbf{y})
$$

합의 각 항은 완전 결합 분포의 칸 하나이고 네트워크가 그것을 곱으로 준다. 같은 네트워크로 진단 방향($\mathbf{P}(\textit{Flu} \mid \textit{absent})$), 인과 방향($\mathbf{P}(\textit{Absent} \mid \textit{flu})$), 원인들 사이($\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$)의 질의에 모두 답할 수 있다.

### 열거에 의한 추론

질의 $\mathbf{P}(\textit{Flu} \mid \textit{cough})$에서 숨은 변수는 $a$(알레르기), $v$(열), $s$(결석)이다. 각 인수를 관계없는 합 밖으로 꺼내면

$$
P(\textit{flu} \mid \textit{cough}) = \alpha\, P(\textit{flu}) \sum_{a} P(a)\, P(\textit{cough} \mid \textit{flu}, a) \sum_{v} P(v \mid \textit{flu}) \sum_{s} P(s \mid v)
$$

$s$와 $v$에 대한 합은 분포 전체의 합이므로 1이다. $\textit{Fever}$와 $\textit{Absent}$는 질의의 조상도 증거의 조상도 아니므로 이 질의와 무관하다.

| $\textit{Flu}$ | 사전 확률 | $\textit{Allergy}$에 대한 합 | 곱 |
| --- | --- | --- | --- |
| 참 | 0.1 | $0.2 \times 0.9 + 0.8 \times 0.65 = 0.70$ | 0.07 |
| 거짓 | 0.9 | $0.2 \times 0.6 + 0.8 \times 0.1 = 0.20$ | 0.18 |

정규화하면 $\mathbf{P}(\textit{Flu} \mid \textit{cough}) = \alpha \langle 0.07, 0.18 \rangle = \langle 0.28, 0.72 \rangle$이다.

### 정확한 추론의 비용

- 열거의 메모리는 선형이지만 시간은 최악의 경우 $O(2^n)$이다.
- **변수 소거**<span class="gloss">variable elimination</span>는 안쪽 합을 한 번만 계산해 표로 저장하고 다시 써서 반복을 없앤다.
- **폴리트리**<span class="gloss">polytree</span>(어느 두 노드 사이에도 방향을 무시한 경로가 많아야 하나인 네트워크)에서는 정확한 추론이 네트워크 크기에 선형인 시간에 끝난다. 진단 네트워크는 폴리트리이다.
- 일반적으로 베이즈 네트워크의 정확한 추론은 NP-난해이다.

::: info 연습 · 손으로 하는 열거
1. 열거로 $\mathbf{P}(\textit{Allergy} \mid \textit{cough})$를 구하라. 어느 숨은 변수에 대해 더해야 하는가?
2. $\mathbf{P}(\textit{Allergy} \mid \textit{cough}, \textit{flu})$를 구하라.
3. $P(\textit{allergy})$, $P(\textit{allergy} \mid \textit{cough})$, $P(\textit{allergy} \mid \textit{cough}, \textit{flu})$를 비교하고, 셋째 값이 둘째 값보다 작은 이유를 설명하라.
:::

::: details 풀이 및 해설
1. $\textit{Flu}$에 대해 더한다. 참: $0.2 \times (0.1 \times 0.9 + 0.9 \times 0.6) = 0.2 \times 0.63 = 0.126$. 거짓: $0.8 \times (0.1 \times 0.65 + 0.9 \times 0.1) = 0.8 \times 0.155 = 0.124$. $\mathbf{P}(\textit{Allergy} \mid \textit{cough}) = \alpha \langle 0.126, 0.124 \rangle = \langle 0.504, 0.496 \rangle$.
2. $\textit{Flu}$가 증거이므로 합이 필요 없다. $\alpha \langle 0.2 \times 0.9,\; 0.8 \times 0.65 \rangle = \alpha \langle 0.18, 0.52 \rangle = \langle 0.257, 0.743 \rangle$.
3. $0.20 \to 0.50 \to 0.26$. 기침은 알레르기의 증거이지만, 독감이 이미 기침을 설명하므로 기침이 더 이상 알레르기를 그만큼 강하게 뒷받침하지 않는다.
:::

## 9.5 표집에 의한 근사 추론

크고 조밀하게 연결된 네트워크에서는 정확한 답을 포기하고, 네트워크에서 무작위 세계를 많이 생성해서 센다.

### 직접 표집

**직접 표집**<span class="gloss">direct sampling</span>은 부모가 자식보다 먼저 오는 순서로 노드를 지나가며, 각 변수를 부모가 이미 가진 값에 해당하는 CPT 행에서 표집한다. 각 세계는 정확히 그 결합 확률로 나온다. 어떤 사건이 일어난 표본의 비율이 그 확률의 추정값이며, 표본의 수 $N$이 커지면 참값으로 수렴한다(오차는 $1 / \sqrt{N}$처럼 줄어든다).

### 기각 표집

**기각 표집**<span class="gloss">rejection sampling</span>은 직접 표집으로 표본을 생성하고, 증거와 맞지 않는 표본을 모두 버린 뒤, 남은 표본 중 $X$가 참인 비율로 $P(X \mid \mathbf{e})$를 추정한다.

- 예: 표본 1,000개로 $P(\textit{flu} \mid \textit{absent})$를 추정하면, $P(\textit{absent}) = 0.16$이므로 약 160개가 남고 그중 약 57개에 독감이 있다. 추정값은 약 0.36, 참값은 0.355이다.
- 남는 표본의 비율은 $P(\mathbf{e})$이다. 증거가 $\textit{absent} \land \textit{cough}$이면 6%만 남는다. 증거 변수가 많을수록 대개 지수적으로 작아진다.

### 가능도 가중

**가능도 가중**<span class="gloss">likelihood weighting</span>은 증거 변수를 관측값으로 고정하고 나머지 변수만 표집한다. 표본마다 **가중치**를 주는데, 그 표본에서 부모가 주어졌을 때 증거 값들의 확률을 곱한 것이다.

예: 증거 $\textit{cough}$와 $\textit{absent}$.

| 변수 | 하는 일 | 결과 |
| --- | --- | --- |
| $\textit{Flu}$ | $P(\textit{flu}) = 0.1$에서 표집 | 거짓 |
| $\textit{Allergy}$ | $P(\textit{allergy}) = 0.2$에서 표집 | 참 |
| $\textit{Fever}$ | $P(\textit{fever} \mid \neg \textit{flu}) = 0.1$에서 표집 | 거짓 |
| $\textit{Cough}$ | 증거: $w \leftarrow w \times P(\textit{cough} \mid \neg \textit{flu}, \textit{allergy})$ | $w = 0.6$ |
| $\textit{Absent}$ | 증거: $w \leftarrow w \times P(\textit{absent} \mid \neg \textit{fever})$ | $w = 0.6 \times 0.05 = 0.03$ |

추정에는 개수 대신 가중치를 쓴다: $P(X \mid \mathbf{e}) \approx$ ($X$가 참인 표본의 가중치 합) / (모든 표본의 가중치 합). 표본을 버리지 않으므로 기각 표집보다 효율적이지만, 증거가 네트워크의 아래쪽에 있으면 많은 표본이 아주 작은 가중치를 받는다.

::: tip 실습 · 파이썬으로 하는 표집
직접 표집, 기각 표집, 가능도 가중을 만들고 $P(\textit{flu} \mid \textit{cough}, \textit{absent})$를 추정합니다. 표본 수를 늘려 가며 정확한 값 0.658과 비교하고, 기각 표집에서 몇 개의 표본이 남는지 봅니다.
:::

<PyRunner>

```python
import random
parents = {"Flu": [], "Allergy": [], "Fever": ["Flu"], "Cough": ["Flu", "Allergy"], "Absent": ["Fever"]}
cpt = {"Flu": {(): 0.1}, "Allergy": {(): 0.2}, "Fever": {(True,): 0.8, (False,): 0.1},
       "Cough": {(True, True): 0.9, (True, False): 0.65, (False, True): 0.6, (False, False): 0.1},
       "Absent": {(True,): 0.7, (False,): 0.05}}
order = list(parents)                                       # 부모가 자식보다 먼저
p_true = lambda var, sample: cpt[var][tuple(sample[x] for x in parents[var])]
def prior_sample(rnd):
    sample = {}
    for var in order:
        sample[var] = rnd.random() < p_true(var, sample)
    return sample
def rejection(query, evidence, n, rnd):
    kept = [s for s in (prior_sample(rnd) for _ in range(n)) if all(s[k] == v for k, v in evidence.items())]
    return sum(s[query] for s in kept) / len(kept), len(kept)
def likelihood_weighting(query, evidence, n, rnd):
    total = hit = 0.0
    for _ in range(n):
        sample, weight = {}, 1.0
        for var in order:
            if var in evidence:                             # 값을 고정하고 가중치에 곱함
                sample[var] = evidence[var]
                weight *= p_true(var, sample) if evidence[var] else 1 - p_true(var, sample)
            else:
                sample[var] = rnd.random() < p_true(var, sample)
        total += weight; hit += weight * sample[query]
    return hit / total
evidence = {"Cough": True, "Absent": True}
print("query P(flu | cough, absent), exact value 0.658")
for n in (100, 1000, 10000, 30000):
    r, kept = rejection("Flu", evidence, n, random.Random(1))
    lw = likelihood_weighting("Flu", evidence, n, random.Random(1))
    print(f"N = {n:6d}   rejection {r:.3f} (kept {kept:5d})   likelihood weighting {lw:.3f}")
```

</PyRunner>

## 요약

- 베이즈 네트워크는 확률 변수들의 방향성 비순환 그래프이고, 각 노드에는 부모가 주어졌을 때의 조건부 확률표가 있다.
- 네트워크는 완전 결합 분포를 $P(x_1, \ldots, x_n) = \prod_i P(x_i \mid \textit{parents}(X_i))$로 정의하며, 부모가 적으면 수의 개수가 변수 개수에 선형이다.
- 원인을 결과보다 먼저 놓는 순서로 구성하면 간결한 네트워크가 된다. 공통 결과를 관측하면 그 원인들이 종속이 된다(설명 소거).
- 추론은 결합 분포를 숨은 변수에 대해 더해서 $\mathbf{P}(X \mid \mathbf{e})$를 계산한다. 열거는 최악의 경우 지수 시간이 걸리고, 폴리트리에서는 선형 시간 추론이 가능하다.
- 직접 표집은 네트워크에서 세계를 생성하고, 기각 표집은 증거와 맞는 표본만 남기며, 가능도 가중은 증거를 고정하고 표본에 가중치를 준다.
