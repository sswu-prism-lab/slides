# 14 · 언어, 시각, 그리고 AI 윤리

> 🌐 [English notes](../lecture-notes-en/chapter-14) · 슬라이드: [W14 (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-14/) · [W14 (한국어)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-14-ko/) · 교재 23.1절, 24.1절, 24.4–24.5절, 25.1절, 25.4–25.5절, 27.3절

> 언어 모델은 다음 단어를 예측한다. n-그램 모델은 세어서, 트랜스포머는 주의로 문맥을 읽어서 예측하며, 방대한 글로 사전 훈련한 트랜스포머가 대규모 언어 모델이다. 컴퓨터 비전은 CNN으로 이미지를 분류하고 물체를 검출한다. 이런 시스템이 사람에 대한 결정에 쓰일 때 공정성, 프라이버시, 책임, 안전이 설계의 일부가 된다.

## 14.1 언어 모델과 n-그램

자연어는 중의적이고("I saw the student with the telescope"), 이해하려면 세계에 대한 지식이 필요하다. **언어 모델**<span class="gloss">language model</span>은 단어의 열에 대한 확률 분포이다. 연쇄 법칙에 따라

$$
P(w_1, w_2, \ldots, w_n) = \prod_{i=1}^{n} P(w_i \mid w_1, \ldots, w_{i-1})
$$

이므로 언어 모델은 "지금까지의 단어가 주어졌을 때 다음에 올 단어는 무엇인가"에 계속 답한다. 후보 중에서 고르는 일(음성 인식, 맞춤법 교정, 번역)과 글 생성(다음 단어를 표집해서 붙이기를 반복)에 쓴다.

**$n$-그램 모델**<span class="gloss">$n$-gram model</span>은 마르코프 가정을 한다. 다음 단어는 바로 앞의 $n - 1$개 단어에만 의존한다. **바이그램**<span class="gloss">bigram</span> 모델($n = 2$)의 확률은 **말뭉치**<span class="gloss">corpus</span>에서 세어서 추정한다.

$$
P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i)}{\textit{count}(w_{i-1})}
$$

예제 말뭉치는 다음 다섯 문장이다(&lt;s&gt;는 문장의 시작, &lt;/s&gt;는 끝).

| | 문장 |
| --- | --- |
| 1 | &lt;s&gt; the student reads the book &lt;/s&gt; |
| 2 | &lt;s&gt; the student writes the code &lt;/s&gt; |
| 3 | &lt;s&gt; the teacher reads the paper &lt;/s&gt; |
| 4 | &lt;s&gt; a student reads a paper &lt;/s&gt; |
| 5 | &lt;s&gt; the teacher writes the book &lt;/s&gt; |

"student"는 3번 나오고 그 뒤에 "reads"가 2번 오므로 $P(\text{reads} \mid \text{student}) = 2/3$이다. "the"는 8번 나오고 그 뒤에 "book"이 2번 오므로 $P(\text{book} \mid \text{the}) = 2/8$이다.

### 희소한 데이터와 평활화

$n$이 크면 문맥을 더 많이 보지만 필요한 데이터가 폭발적으로 늘어난다. 어휘가 10만 단어이면 가능한 바이그램은 $10^{10}$개, 트라이그램은 $10^{15}$개이고, 그 대부분은 한 번도 나오지 않는다. 본 적 없는 쌍은 확률이 0이 되어 문장 전체를 불가능하게 만든다. **평활화**<span class="gloss">smoothing</span>는 본 적 없는 사건에 확률을 조금 옮긴다. 1을 더하는 평활화에서는 어휘의 크기가 $V$일 때

$$
P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i) + 1}{\textit{count}(w_{i-1}) + V}
$$

$n$-그램 모델은 멀리 떨어진 단어를 연결하지 못하고, 단어를 서로 무관한 기호로 다룬다.

::: info 연습 · 손으로 만드는 바이그램 모델
위의 말뭉치로 만든 바이그램 모델을 쓴다. 개수: &lt;s&gt; 5, the 8, a 2, student 3, teacher 2, reads 3, writes 2.

1. $P(\text{the} \mid \langle s \rangle)$, $P(\text{teacher} \mid \text{the})$, $P(\text{reads} \mid \text{teacher})$, $P(\text{the} \mid \text{reads})$, $P(\langle /s \rangle \mid \text{book})$을 구하라.
2. 문장 "the teacher reads the book"의 확률을 구하라. 이 문장은 말뭉치에 없다.
3. 문장 "the student reads a book"의 확률은 얼마인가? 왜 그런가?
4. 1을 더하는 평활화로 $P(\text{book} \mid \text{a})$를 구하라. 어휘는 &lt;/s&gt;를 포함해 10개이다.
:::

::: details 풀이 및 해설
1. 차례로 4/5 = 0.8, 2/8 = 0.25, 1/2 = 0.5, 2/3 = 0.667, 2/2 = 1.
2. $P(\text{book} \mid \text{the}) = 2/8$을 더해 곱하면 $0.8 \times 0.25 \times 0.5 \times 0.667 \times 0.25 \times 1 = 0.0167$. 본 적 없는 문장이지만 이웃한 쌍이 모두 나온 적이 있어서 그럴듯한 확률을 얻는다.
3. 0이다. "a book"이라는 쌍이 말뭉치에 없어서 $P(\text{book} \mid \text{a}) = 0/2$이고, 0인 인수 하나가 곱 전체를 0으로 만든다. 문장은 멀쩡한 영어이고, 말뭉치가 너무 작을 뿐이다.
4. $(0 + 1) / (2 + 10) = 0.083$. 평활화를 하면 3번의 문장이 작지만 양수인 확률(0.00004)을 얻는다. 대신 나온 적 있는 쌍의 확률은 내려간다. $P(\text{paper} \mid \text{a})$는 $1/2$에서 $2/12$가 된다.
:::

## 14.2 단어 임베딩

**단어 임베딩**<span class="gloss">word embedding</span>은 단어를 수백 개의 수로 된 벡터로 나타낸다. 비슷한 문맥에서 쓰이는 단어는 비슷한 벡터를 갖는다. 벡터는 거대한 말뭉치에서 이웃 단어로 단어를 예측하도록 신경망을 훈련해서 학습한다(word2vec, 2013). 비슷한 정도는 코사인으로 잰다: $\cos(\mathbf{u}, \mathbf{v}) = \mathbf{u} \cdot \mathbf{v} / (\lVert \mathbf{u} \rVert \lVert \mathbf{v} \rVert)$.

| 단어 | 벡터 (3차원 장난감 예) | coffee와의 코사인 | book과의 코사인 |
| --- | --- | --- | --- |
| coffee | (0.9, 0.1, 0.2) | 1.00 | 0.27 |
| tea | (0.8, 0.2, 0.1) | 0.99 | 0.37 |
| book | (0.1, 0.9, 0.3) | 0.27 | 1.00 |
| paper | (0.2, 0.8, 0.4) | 0.40 | 0.98 |

공간 안의 방향이 의미를 담을 수 있다. 실제 임베딩에서 $\mathbf{v}_{king} - \mathbf{v}_{man} + \mathbf{v}_{woman}$은 $\mathbf{v}_{queen}$ 가까이에 놓인다. 그러나 단어마다 고정된 벡터 하나로는 부족하다. "bank"는 "river bank"와 "bank account"에서 뜻이 다르므로, 벡터가 문맥에 따라 달라져야 한다.

## 14.3 자기 주의와 트랜스포머

**자기 주의**<span class="gloss">self-attention</span>에서는 각 단어가 다른 모든 단어를 보고, 관련 있는 단어에서 자기 벡터를 새로 만든다. 단어마다 학습된 질의 $\mathbf{q}$, 키 $\mathbf{k}$, 값 $\mathbf{v}$가 있고, 단어 $i$가 단어 $j$에 주는 주의 가중치는 점수 $\mathbf{q}_i \cdot \mathbf{k}_j$의 소프트맥스이다.

$$
a_{ij} = \frac{e^{\mathbf{q}_i \cdot \mathbf{k}_j / \sqrt{d}}}{\sum_m e^{\mathbf{q}_i \cdot \mathbf{k}_m / \sqrt{d}}}, \qquad \mathbf{c}_i = \sum_j a_{ij}\, \mathbf{v}_j
$$

예: "The robot dropped the cup because it was slippery."에서 "it"의 점수가 cup 2.0, robot 0.5, dropped 0.0이면 가중치는 0.74, 0.16, 0.10이다. "it"의 새 벡터는 대부분 "cup"의 정보이다.

**트랜스포머**<span class="gloss">transformer</span>(2017)는 (자기 주의, 순방향 신경망) 층을 여러 번 쌓는다.

- 모든 단어가 모든 단어를 직접 보므로 먼 거리가 문제가 되지 않고, 모든 위치를 동시에 계산하므로 GPU에서 빠르게 훈련된다.
- 주의는 순서를 모르므로 입력에 위치 정보를 더한다.
- 입력은 단어가 아니라 **토큰**<span class="gloss">token</span>, 즉 단어나 단어의 조각이다. 출력은 어휘에 대한 소프트맥스로 다음 토큰의 확률을 준다.

## 14.4 대규모 언어 모델

**사전 훈련**<span class="gloss">pretraining</span>은 레이블이 필요 없는 과업, 즉 다음 토큰 예측으로 트랜스포머를 방대한 글에서 훈련한다. 글 자체가 레이블이다(자기 지도 학습). 사전 훈련된 모델은 **전이 학습**<span class="gloss">transfer learning</span>으로 다른 과업에 쓴다.

- **미세 조정**<span class="gloss">fine-tuning</span>: 그 과업의 작은 레이블 데이터로 훈련을 이어 간다.
- **프롬프트**<span class="gloss">prompting</span>: 과업을 말로 설명하고, 필요하면 예를 몇 개 주고, 모델이 글을 이어 쓰게 한다. 가중치는 바뀌지 않는다.

**대규모 언어 모델**<span class="gloss">large language model, LLM</span>은 가중치가 수십억 개 이상인 트랜스포머를 사람이 쓴 글의 큰 부분으로 사전 훈련한 것이다.

| 연도 | 단계 |
| --- | --- |
| 2017 | 트랜스포머 구조, 처음에는 기계 번역용 |
| 2018 | BERT와 GPT: 레이블 없는 글로 사전 훈련한 뒤 미세 조정 |
| 2020 | GPT-3: 예 몇 개를 넣은 프롬프트로 모델 하나가 여러 과업을 수행 |
| 2022 | ChatGPT: 대화하도록 더 훈련한 언어 모델, 누구나 사용 가능 |

대화형 비서도 여전히 다음 토큰 예측기이며 답을 한 토큰씩 쓴다.

### 능력과 한계

- 잘하는 것: 여러 언어의 유창한 글(요약, 번역, 고쳐 쓰기, 설명), 코드 작성과 설명, 주어진 문서에 대한 질문에 답하기, 명시적으로 훈련받은 적 없는 지시 따르기.
- **환각**<span class="gloss">hallucination</span>: 모델은 확인한 것이 아니라 이어질 법한 것을 쓴다. 틀린 사실을 말하고 출처를 지어내면서도 똑같이 자신 있는 말투를 쓴다.
- 검색 도구나 문서를 주지 않으면 지식은 훈련 데이터의 날짜에서 끝난다. 산수와 긴 추론에서 실수할 수 있고, 훈련한 글의 편향을 되풀이한다.
- 잘 쓰는 법: 출력을 초안으로 다루고 사실, 수치, 인용, 코드를 확인한다. 과업, 독자, 문서, 예를 맥락으로 준다. 개인 정보나 기밀 자료를 공개 서비스에 붙여 넣지 않는다. 제출한 것의 책임은 제출한 사람에게 있다.

이 분야는 몇 달 사이에 바뀐다. 모델이 지금 무엇을 할 수 있는지는 지금 확인하는 것이 가장 좋다.

::: tip 실습 · 바이그램 모델과 주의 가중치
바이그램 모델을 만들어 문장의 확률을 구하고 글을 생성한 뒤, 위 예의 주의 가중치를 계산한다. 생성된 문장은 부분적으로는 그럴듯하지만 전체로는 말이 안 되는 경우가 많다.
:::

<PyRunner>

```python
import random
from math import exp
from collections import Counter
corpus = ["the student reads the book", "the student writes the code", "the teacher reads the paper",
          "a student reads a paper", "the teacher writes the book"]
unigrams, bigrams = Counter(), Counter()                    # 1) 바이그램 모델: 이웃한 단어 쌍 세기
for sentence in corpus:
    words = ["<s>"] + sentence.split() + ["</s>"]
    unigrams.update(words[:-1]); bigrams.update(zip(words, words[1:]))
vocabulary = sorted({w for s in corpus for w in s.split()} | {"</s>"})
def prob(a, b, k=0):                                        # P(b | a), k를 더하는 평활화
    return (bigrams[(a, b)] + k) / (unigrams[a] + k * len(vocabulary))
def sentence_prob(sentence, k=0):
    words = ["<s>"] + sentence.split() + ["</s>"]; p = 1.0
    for a, b in zip(words, words[1:]):
        p *= prob(a, b, k)
    return p
for s in ("the teacher reads the book", "the student reads a book"):
    print(f"P({s}) = {sentence_prob(s):.5f}   with add-one smoothing: {sentence_prob(s, 1):.7f}")
rnd = random.Random(3)
for _ in range(4):                                          # 한 단어씩 글 생성
    word, out = "<s>", []
    while len(out) < 12:
        choices = sorted(b for (a, b) in bigrams if a == word)
        word = rnd.choices(choices, weights=[bigrams[(word, b)] for b in choices])[0]
        if word == "</s>": break
        out.append(word)
    print("generated:", " ".join(out), "" if " ".join(out) in corpus else "  (not in the corpus)")
# 2) 다음 문장의 "it"에 대한 자기 주의: the robot dropped the cup because it was slippery
scores = {"robot": 0.5, "dropped": 0.0, "cup": 2.0}         # 각 단어가 "it"의 질의와 얼마나 맞는가
values = {"robot": (1.0, 0.0), "dropped": (0.5, 0.5), "cup": (0.0, 1.0)}
weights = {w: exp(s) / sum(exp(x) for x in scores.values()) for w, s in scores.items()}    # 소프트맥스
new_vector = [sum(weights[w] * values[w][i] for w in scores) for i in (0, 1)]
print("attention weights:", {w: round(a, 3) for w, a in weights.items()}, " new vector:", [round(x, 3) for x in new_vector])
```

</PyRunner>

## 14.5 컴퓨터 비전과 이미지 분류

**컴퓨터 비전**<span class="gloss">computer vision</span>은 이미지에서 세계에 대한 정보를 얻는다. 컴퓨터에게 이미지는 수의 격자이고, 같은 물체가 시점과 거리, 조명, 다른 물체에 의한 가림, 범주 안의 다양성 때문에 전혀 다른 격자로 나타나기 때문에 어렵다.

| 과업 | 출력 |
| --- | --- |
| **분류**<span class="gloss">classification</span> | 이미지 전체에 레이블 하나 |
| **검출**<span class="gloss">detection</span> | 물체마다 상자와 레이블 |
| **분할**<span class="gloss">segmentation</span> | 픽셀마다 레이블 |

2012년 이전에는 사람이 설계한 특징 위에 분류기를 올렸고, 지금은 CNN이 특징을 학습한다. 1,000개 클래스의 훈련 이미지 120만 장으로 된 ImageNet이 발전을 이끌었다. 척도는 상위 5개 오류율, 즉 가장 확률이 높은 다섯 개 안에 정답이 없는 비율이다.

| 연도 | 시스템 | 상위 5개 오류율 |
| --- | --- | --- |
| 2011 | 사람이 설계한 특징 | 약 26% |
| 2012 | AlexNet: GPU로 훈련한 8층 CNN | 15.3% |
| 2015 | ResNet: 건너뛰는 연결을 둔 152층 | 3.6% |
| | 비교: 훈련받은 사람 | 약 5% |

전이 학습 덕분에 적은 데이터로도 쓸 수 있다. 큰 데이터 집합으로 사전 훈련된 신경망의 마지막 층을 바꾸고 새 데이터(수백 장일 수도 있다)로 훈련한다. 점수가 높다고 이해한 것은 아니다. 분류기는 사람이 알아차리지 못하는 변화에 속을 수 있고(적대적 예제), 훈련 데이터와 다른 이미지에서 실패할 수 있다.

## 14.6 물체 검출

물체 검출의 출력은 목록이다. 물체마다 **경계 상자**<span class="gloss">bounding box</span>, 클래스, 신뢰도 점수가 있다. 예측한 상자가 맞는지는 정답 상자와의 겹침인 **IoU**<span class="gloss">intersection over union</span>로 판단한다.

$$
\textit{IoU} = \frac{\text{교집합의 넓이}}{\text{합집합의 넓이}}
$$

정답 상자가 (2, 2, 8, 8)이고 예측이 (4, 4, 10, 10)이면 두 상자 모두 넓이 36, 교집합 16, 합집합 56이므로 IoU는 0.29이다. 보통 0.5 이상이면 맞은 것으로 친다. 검출은 정밀도(보고한 상자 중 맞은 비율)와 재현율(실제 물체 중 찾아낸 비율)로 평가한다.

| | 작동 방식 | 강점 |
| --- | --- | --- |
| 2단계 검출기 | 먼저 물체가 있을 만한 영역을 제안하고, 영역마다 분류하고 상자를 다듬음 | 정확함 |
| 1단계 검출기 | 격자의 칸마다 상자와 클래스를 한 번에 예측 | 영상에 쓸 만큼 빠름 |

검출기는 같은 물체에 겹치는 상자를 여러 개 낸다. **비최대 억제**<span class="gloss">non-maximum suppression</span>는 점수가 가장 높은 상자를 남기고, 그것과의 IoU가 문턱보다 큰 상자를 지우고, 남은 상자로 반복한다.

::: info 연습 · IoU와 비최대 억제
검출기가 한 이미지에서 "컵" 상자 세 개를 냈다. 상자는 (왼쪽, 아래, 오른쪽, 위)로 적는다.

| 검출 | 점수 | 상자 |
| --- | --- | --- |
| D1 | 0.9 | (2, 2, 8, 8) |
| D2 | 0.8 | (3, 3, 9, 9) |
| D3 | 0.7 | (10, 2, 14, 6) |

1. D1과 D2의 IoU를 구하라.
2. D1과 D3의 IoU는 얼마인가?
3. 문턱 0.5로 비최대 억제를 하라. 어느 검출이 남는가?
4. 문턱이 0.6이면 무엇이 달라지는가? 문턱이 너무 높거나 낮으면 어떤 문제가 생기는가?
:::

::: details 풀이 및 해설
1. 두 상자의 넓이는 각각 36이고 교집합은 $5 \times 5 = 25$이다. IoU는 $25 / (36 + 36 - 25) = 25/47 = 0.53$.
2. 두 상자가 겹치지 않으므로 0이다.
3. 점수순으로 D1, D2, D3이다. D1을 남긴다. D2는 D1과의 IoU가 0.53으로 0.5보다 크므로 지운다. D3는 남긴다. 결과는 D1과 D3, 컵 두 개이다.
4. IoU 0.53이 문턱 0.6을 넘지 않으므로 D2가 남아 컵 세 개를 보고한다. 문턱이 너무 높으면 같은 물체의 중복 상자가 살아남고, 너무 낮으면 가까이 놓인 두 물체 중 하나가 지워진다.
:::

## 14.7 AI의 윤리와 안전

### 공정성과 편향

모델은 과거의 데이터에서 배우고, 과거의 데이터에는 과거의 편향이 들어 있다. 데이터에 어떤 집단이 적게 들어 있거나 레이블이 편향된 결정을 기록한 것일 수 있고, 민감한 속성을 빼도 다른 속성(주소, 학교, 이름)이 그것을 드러낸다.

예: 모델이 두 집단의 장학금 지원자 20명씩에게 점수를 주고 문턱 이상이면 선발한다. 집단 A에는 자격 있는 사람이 12명, B에는 8명이 있고, B에서는 자격이 같은 사람도 점수가 더 낮다.

| 문턱 (A, B) | 선발률 | 자격 있는 사람 중 선발 | 선발된 사람 중 자격 있음 |
| --- | --- | --- | --- |
| 60, 60: 모두에게 같은 규칙 | A 65%, B 35% | A 92%, B 63% | A 85%, B 71% |
| 60, 46: 같은 선발률 | A 65%, B 65% | A 92%, B 88% | A 85%, B 54% |
| 60, 48: 기회 균등 | A 65%, B 60% | A 92%, B 88% | A 85%, B 58% |

- 인구 통계적 동등성<span class="gloss">demographic parity</span>: 집단마다 같은 비율이 선발된다.
- 기회 균등<span class="gloss">equal opportunity</span>: 자격 있는 사람이 선발될 가능성이 집단마다 같다.
- 보정<span class="gloss">calibration</span>: 선발된 사람이 자격 있을 가능성이 집단마다 같다.

데이터에서 집단이 서로 다르면 이 정의들은 한꺼번에 성립할 수 없다. 어느 것을 쓸지는 기술적인 질문이 아니며, 사람이 결정하고 근거를 대야 한다.

### 그 밖의 쟁점

| 쟁점 | 우려 | 할 수 있는 일 |
| --- | --- | --- |
| 프라이버시와 감시 | 모델이 개인 정보로 훈련되고, 얼굴 인식이 대규모 감시를 값싸게 만듦 | 덜 수집하기, 익명화, 동의, 법으로 용도 제한 |
| 투명성과 책임 | 깊은 신경망은 이유를 대지 않고, 피해가 났을 때 누구 책임인지 불분명함 | 설명 가능한 모델, 사람의 검토, 감사, 분명한 책임 소재 |
| 오용 | 가짜 이미지·음성·글(딥페이크), 사기, 자율 무기 | 생성된 콘텐츠의 표시, 시스템의 안전장치, 국제 규범 |
| 일자리 | 과업이 자동화되고, 직업이 바뀌고, 이익이 소수에게 갈 수 있음 | 교육과 재훈련, 이익을 나누는 정책 |
| 안전 | 시스템은 우리가 뜻한 목표가 아니라 주어진 목표를 추구함 (13장의 보상) | 신중한 목표 설정, 사람의 감독, 시스템을 끌 수 있는 능력 |

많은 정부가 위험 수준에 따라 AI를 규제한다. 유럽 연합은 2024년에 AI 법을 채택했고, 한국의 인공지능 기본법은 2026년 1월부터 시행되고 있다. 세부 사항은 아직 바뀌고 있다.

::: tip 실습 · 겹치는 상자와 공정한 문턱
IoU와 비최대 억제를 구현하고, 위의 장학금 예에서 문턱에 따른 네 가지 비율을 구한다.
:::

<PyRunner>

```python
# 1) IoU와 비최대 억제. 상자는 (x1, y1, x2, y2).
def area(b):
    return max(0, b[2] - b[0]) * max(0, b[3] - b[1])
def iou(a, b):
    inter = area((max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])))
    return inter / (area(a) + area(b) - inter)
truth, predicted = (2, 2, 8, 8), (4, 4, 10, 10)
print(f"IoU of the predicted box with the true box: {iou(truth, predicted):.3f}")
detections = [(0.9, (2, 2, 8, 8)), (0.8, (3, 3, 9, 9)), (0.7, (10, 2, 14, 6)), (0.6, (11, 3, 15, 7))]
def nms(dets, threshold):
    keep = []
    for score, box in sorted(dets, reverse=True):           # 점수가 가장 높은 검출부터
        if all(iou(box, kept) <= threshold for _, kept in keep):
            keep.append((score, box))
    return keep
for threshold in (0.5, 0.3):
    print(f"NMS with threshold {threshold}: keeps the scores", [s for s, _ in nms(detections, threshold)])
# 2) 문턱의 공정성. 집단마다 (점수, 자격 있는 사람의 수. 그들의 점수가 앞에 옴)
groups = {"A": ([75, 70, 57, 80, 73, 74, 72, 88, 81, 84, 67, 65, 38, 47, 20, 69, 52, 51, 60, 46], 12),
          "B": ([64, 70, 43, 82, 63, 68, 49, 54, 61, 35, 36, 47, 58, 20, 59, 44, 52, 29, 45, 60], 8)}
def rates(group, threshold):
    scores, qualified = group
    tp = sum(s >= threshold for s in scores[:qualified])    # 자격 있고 선발됨
    fp = sum(s >= threshold for s in scores[qualified:])    # 자격 없지만 선발됨
    return f"selected {tp + fp:2d}/20   qualified who are selected {tp:2d}/{qualified:<2d}  " \
           f"unqualified who are selected {fp}/{20 - qualified:<2d}  selected who are qualified {tp:2d}/{tp + fp}"
settings = {"one threshold": (60, 60), "equal selection rate": (60, 46), "equal opportunity": (60, 48)}
for name, thresholds in settings.items():
    print(name)
    for g, t in zip("AB", thresholds):
        print(f"  group {g}, threshold {t}: {rates(groups[g], t)}")
```

</PyRunner>

## 요약

- 언어 모델은 다음 단어를 예측한다. n-그램 모델은 말뭉치에서 세어서 추정하며 평활화가 필요하다.
- 단어 임베딩은 단어를 학습된 벡터로 나타내고, 자기 주의는 모든 토큰이 다른 모든 토큰에서 정보를 모으게 한다.
- 방대한 글로 사전 훈련한 트랜스포머가 대규모 언어 모델이다. 유창하고 쓸모 있지만 자신 있는 목소리로 틀릴 수 있다.
- 컴퓨터 비전은 CNN으로 이미지를 분류하고, 물체 검출은 IoU와 비최대 억제를 쓴다.
- 공정성의 정의들은 서로 충돌하며, 그중에서 고르는 것은 사람의 결정이다. 프라이버시, 책임, 안전은 AI를 만드는 일의 일부이다.
