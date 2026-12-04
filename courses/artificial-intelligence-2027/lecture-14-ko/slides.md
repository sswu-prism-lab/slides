---
theme: seriph
themeConfig:
  primary: '#5c60a8'
background: '#ffffff' # Sets a custom hex background color
title: AI - Lecture 14 (KO)
download: true
info: |
  ## Artificial Intelligence Lecture Slides
  Pattern Recognition and Intelligent System Modeling Lab, Sungshin Women's University
class: text-center
transition: slide-left
mdc: true
otherLangUrl: /slides/artificial-intelligence-2027/lecture-14/
---

<style>
.dark .slidev-page,
.dark .slidev-layout,
.dark .slide-container,
.dark #slide-content,
.dark .slidev-nav-go-container {
  background: #000000 !important;
}
</style>

<div class="absolute top-0 left-0 right-0 border-t border-gray-300"></div>

<div class="absolute top-4 left-6 flex items-center gap-3">
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo.png" class="dark:hidden" style="height: 4rem;" />
  <img src="https://raw.githubusercontent.com/sswu-prism-lab/slides/main/images/general/sswu_logo_dark.png" class="hidden dark:block" style="height: 4rem;" />
</div>

<div class="h-full flex flex-col items-center justify-center text-center px-10" style="padding-top: 4rem;">
  <h1 style="color:#5c60a8; font-size: 3.5rem; font-weight: bold; margin: 0rem;">인공지능</h1>
  <p style="color:#9aa0a6; font-size: 1.5rem; margin-top: 0.25rem;">14주차: 언어, 시각, 그리고 AI 윤리</p>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.5rem; margin-top: 5rem;">고원준 (Wonjun Ko), Ph.D.</p>

  <div class="text-gray-800 dark:text-gray-100" style="margin-top: 1.5rem; line-height: 1.3;">
    <p style="margin: 0;">조교수</p>
    <p style="margin: 0;">인공지능융합학부</p>
    <p style="margin: 0;">성신여자대학교</p>
  </div>

  <p class="text-gray-800 dark:text-gray-100" style="font-size: 1.25rem; margin-top: 2.5rem;">2027년 봄학기</p>
</div>

---
layout: prism
heading: 과목 커리큘럼
---

<div class="absolute left-10 right-10" style="top: 1rem; bottom: 5rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 5rem; align-items: center;">
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W01</span> <span style="color:#9aa0a6;">서론과 지능형 에이전트</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W02</span> <span style="color:#9aa0a6;">탐색에 의한 문제 해결</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W03</span> <span style="color:#9aa0a6;">국소 탐색과 게임</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W04</span> <span style="color:#9aa0a6;">게임 탐색과 제약 충족</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W05</span> <span style="color:#9aa0a6;">CSP 탐색과 명제 논리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W06</span> <span style="color:#9aa0a6;">논리 추론과 1차 논리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W07</span> <span style="color:#9aa0a6;">지식 표현, 계획, 불확실성</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W08</span> <span style="color:#9aa0a6;">중간고사</span></p>
  </div>
  <div>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W09</span> <span style="color:#9aa0a6;">베이즈 네트워크</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W10</span> <span style="color:#9aa0a6;">시간적 추론과 의사결정</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W11</span> <span style="color:#9aa0a6;">예제로부터의 학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W12</span> <span style="color:#9aa0a6;">비모수 모델과 신경망</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W13</span> <span style="color:#9aa0a6;">딥러닝과 강화학습</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W14</span> <span class="text-gray-900 dark:text-gray-100">언어, 비전, AI 윤리</span></p>
    <p style="margin: 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">W15</span> <span style="color:#9aa0a6;">기말고사</span></p>
  </div>
</div>

---
layout: prism
heading: "이번 주 구성: 2회차"
---

<div style="margin-top: 1.5rem; margin-left: 3rem; display: grid; grid-template-columns: 1fr 1fr; column-gap: 4rem;">
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">A회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">언어 모델</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">임베딩과 주의</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">대규모 언어 모델</p>
  </div>
  <div>
    <p style="margin: 0 0 1rem 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">B회차</span> <span style="color:#9aa0a6;">(90분)</span></p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">컴퓨터 비전</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">물체 검출</p>
    <p class="text-gray-900 dark:text-gray-100" style="margin: 0.6rem 0 0.6rem 1.5rem; font-size: 1.1rem;">AI의 윤리와 안전</p>
  </div>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">언어 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">다음 단어 예측</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">n-그램 모델</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임베딩과 주의</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대규모 언어 모델</span></p>
  </div>

</div>

---
layout: prism
heading: 언어 모델
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.906em;">

- 언어는 사람이 지식을 저장하고 전하는 방식입니다. 읽고 쓸 수 있는 에이전트는 그 지식을 모두 쓸 수 있습니다.

- 자연어는 기계에게 어렵습니다.
  - <span class="hl">중의적</span>입니다. "I saw the student with the telescope." 망원경은 누가 가지고 있나요?
  - 이해하려면 세계에 대한 지식이 필요합니다. "컵이 탁자에서 떨어졌다. 그것은 깨졌다."

- <span class="hl">언어 모델</span>(language model)은 단어의 열에 대한 확률 분포입니다. 연쇄 법칙(7주차)에 따라:

$$P(w_1, w_2, \ldots, w_n) = \prod_{i=1}^{n} P(w_i \mid w_1, \ldots, w_{i-1})$$

- 그러므로 언어 모델은 한 가지 질문에 계속 답합니다. 지금까지의 단어가 주어졌을 때 <span class="hl">다음에 올 단어는 무엇인가</span>?

- 어디에 쓰나요?
  - 후보 중에서 고르기: 음성 인식, 맞춤법 교정, 기계 번역.
  - 글 <span class="hl">생성</span>: 다음 단어를 표집해서 붙이고, 반복합니다.

- 다음 단어를 잘 예측하려면 모델이 문법, 의미, 세계에 대한 사실을 담아야 합니다.

</div>

---
layout: prism
heading: n-그램 모델
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.914em;">

<div style="display: grid; grid-template-columns: 1.9fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 앞의 모든 단어에 조건을 거는 것은 불가능합니다. <span class="hl">$n$-그램 모델</span>은 마르코프 가정을 합니다. 다음 단어는 바로 앞의 $n - 1$개 단어에만 의존합니다.

- <span class="hl">바이그램</span>(bigram) 모델($n = 2$)은 바로 앞 단어 하나만 봅니다. 확률은 <span class="hl">말뭉치</span>(corpus)에서 세어서 추정합니다.

$$P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i)}{\textit{count}(w_{i-1})}$$

- 오른쪽 말뭉치에서 (&lt;s&gt;는 문장의 시작, &lt;/s&gt;는 끝)
  - "student"는 3번 나오고 그 뒤에 "reads"가 2번 옵니다: $P(\text{reads} \mid \text{student}) = 2/3$.
  - "the"는 8번 나오고 그 뒤에 "book"이 2번 옵니다: $P(\text{book} \mid \text{the}) = 2/8$.

- 글을 생성하려면 &lt;s&gt;에서 시작해 &lt;/s&gt;가 나올 때까지 다음 단어를 표집합니다.

</div>
<div>

<div style="border: 1px solid rgba(128,128,128,0.5); border-radius: 8px; padding: 0.4rem 0.7rem; font-size: 0.78em; line-height: 1.5;"><b>말뭉치 (문장 5개)</b><br/><span style="font-family: monospace;">&lt;s&gt; the student reads the book &lt;/s&gt;<br/>&lt;s&gt; the student writes the code &lt;/s&gt;<br/>&lt;s&gt; the teacher reads the paper &lt;/s&gt;<br/>&lt;s&gt; a student reads a paper &lt;/s&gt;<br/>&lt;s&gt; the teacher writes the book &lt;/s&gt;</span></div>

</div>
</div>

</div>

---
layout: prism
heading: 희소한 데이터와 평활화
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- $n$이 크면 문맥을 더 많이 보지만 필요한 데이터가 폭발적으로 늘어납니다. 어휘가 10만 단어일 때:

<div style="margin: 0.3rem auto 0 auto; width: 70%; font-size: 0.88em;">

| 모델 | 문맥 | 가능한 $n$-그램 |
|---|---|---|
| 유니그램 | 없음 | $10^{5}$ |
| 바이그램 | 1단어 | $10^{10}$ |
| 트라이그램 | 2단어 | $10^{15}$ |

</div>

- 그 대부분은 수십억 단어의 말뭉치에서도 한 번도 나오지 않습니다. 본 적 없는 쌍은 확률이 0이 되고, 0인 인수 하나가 문장 전체를 불가능하게 만듭니다.

- <span class="hl">평활화</span>(smoothing)는 본 적 없는 사건에 확률을 조금 옮깁니다. 1을 더하는 평활화는 모든 쌍을 한 번씩 더 본 것처럼 다룹니다. 어휘의 크기가 $V$일 때:

$$P(w_i \mid w_{i-1}) = \frac{\textit{count}(w_{i-1}, w_i) + 1}{\textit{count}(w_{i-1}) + V}$$

- 더 근본적인 약점은 남습니다. $n$-그램 모델은 멀리 떨어진 단어를 연결하지 못하고, "book"과 "paper"를 무관한 기호로 다룹니다. 이번 회차의 뒷부분이 두 한계를 없앱니다.

</div>

---
layout: prism
heading: "연습: 손으로 만드는 바이그램 모델"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="display: grid; grid-template-columns: 1.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 오른쪽 말뭉치로 만든 바이그램 모델을 씁니다. 개수: &lt;s&gt; 5, the 8, a 2, student 3, teacher 2, reads 3, writes 2.

- (a) 다음 확률을 구하세요: $P(\text{the} \mid \langle s \rangle)$, $P(\text{teacher} \mid \text{the})$, $P(\text{reads} \mid \text{teacher})$, $P(\text{the} \mid \text{reads})$, $P(\langle /s \rangle \mid \text{book})$.

- (b) 문장 "the teacher reads the book"의 확률을 구하세요. 이 문장은 말뭉치에 없습니다.

- &#40;c&#41; 문장 "the student reads a book"의 확률은 얼마인가요? 왜 그런가요?

- (d) 1을 더하는 평활화로 $P(\text{book} \mid \text{a})$를 구하세요. 어휘는 &lt;/s&gt;를 포함해 10개입니다.

</div>
<div>

<div style="border: 1px solid rgba(128,128,128,0.5); border-radius: 8px; padding: 0.4rem 0.7rem; font-size: 0.78em; line-height: 1.5;"><b>말뭉치 (문장 5개)</b><br/><span style="font-family: monospace;">&lt;s&gt; the student reads the book &lt;/s&gt;<br/>&lt;s&gt; the student writes the code &lt;/s&gt;<br/>&lt;s&gt; the teacher reads the paper &lt;/s&gt;<br/>&lt;s&gt; a student reads a paper &lt;/s&gt;<br/>&lt;s&gt; the teacher writes the book &lt;/s&gt;</span></div>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

---
layout: prism
heading: "풀이: 손으로 만드는 바이그램 모델"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 쌍이 나온 횟수를 세어 첫 단어의 횟수로 나눕니다.

<div style="margin: 0.3rem auto 0 auto; width: 90%; font-size: 0.88em;">

| $P(\text{the} \mid \langle s \rangle)$ | $P(\text{teacher} \mid \text{the})$ | $P(\text{reads} \mid \text{teacher})$ | $P(\text{the} \mid \text{reads})$ | $P(\langle /s \rangle \mid \text{book})$ |
|---|---|---|---|---|
| 4/5 = 0.8 | 2/8 = 0.25 | 1/2 = 0.5 | 2/3 = 0.667 | 2/2 = 1 |

</div>

- (b) $P(\text{book} \mid \text{the}) = 2/8$을 더해 문장을 따라 곱합니다.

$$0.8 \times 0.25 \times 0.5 \times 0.667 \times 0.25 \times 1 = 0.0167$$

- 모델은 <span class="hl">본 적 없는</span> 문장에 그럴듯한 확률을 줍니다. 이웃한 쌍이 모두 나온 적이 있기 때문입니다.

- &#40;c&#41; <span class="hl">0</span>입니다. "a book"이라는 쌍이 말뭉치에 없어서 $P(\text{book} \mid \text{a}) = 0/2$이고, 0인 인수 하나가 곱 전체를 0으로 만듭니다. 그런데 이 문장은 멀쩡한 영어입니다. 말뭉치가 너무 작을 뿐입니다.

- (d) $P(\text{book} \mid \text{a}) = (0 + 1) / (2 + 10) = 0.083$. 평활화를 하면 &#40;c&#41;의 문장이 작지만 양수인 확률(0.00004)을 얻습니다.

---
layout: prism
heading: "Playground: n-그램 모델로 글쓰기"
---

<NgramPlayground lang="ko" />

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">언어 모델</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">임베딩과 주의</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">단어 임베딩</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">자기 주의와 트랜스포머</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">대규모 언어 모델</span></p>
  </div>

</div>

---
layout: prism
heading: 단어 임베딩
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.895em;">

- $n$-그램 모델에게 "coffee"와 "tea"는 무관한 기호입니다. 한 단어에 대해 배운 것이 다른 단어에 도움이 되지 않습니다.

- <span class="hl">단어 임베딩</span>(word embedding)은 단어를 수백 개의 수로 된 벡터로 나타냅니다. 비슷한 문맥에서 쓰이는 단어는 비슷한 벡터를 갖습니다.
  - 벡터는 거대한 말뭉치에서 이웃 단어로 단어를 예측하도록 신경망을 훈련해서 <span class="hl">학습</span>합니다 (word2vec, 2013).

- 비슷한 정도는 두 벡터 사이 각의 코사인으로 잽니다: $\cos(\mathbf{u}, \mathbf{v}) = \mathbf{u} \cdot \mathbf{v} \,/\, (\lVert \mathbf{u} \rVert \lVert \mathbf{v} \rVert)$. 3차원 장난감 예:

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| 단어 | 벡터 | coffee와의 코사인 | book과의 코사인 |
|---|---|---|---|
| coffee | (0.9, 0.1, 0.2) | 1.00 | 0.27 |
| tea | (0.8, 0.2, 0.1) | <span class="hl">0.99</span> | 0.37 |
| book | (0.1, 0.9, 0.3) | 0.27 | 1.00 |
| paper | (0.2, 0.8, 0.4) | 0.40 | <span class="hl">0.98</span> |

</div>

- 그러나 단어마다 고정된 벡터 하나로는 부족합니다. "bank"는 "river bank"와 "bank account"에서 뜻이 다릅니다. 벡터가 <span class="hl">문맥</span>에 따라 달라져야 합니다.

</div>

---
layout: prism
heading: 자기 주의와 트랜스포머
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.874em;">

<div style="display: grid; grid-template-columns: 2.7fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">자기 주의</span>(self-attention): 각 단어가 다른 모든 단어를 보고, 관련 있는 단어에서 자기 벡터를 새로 만듭니다.

- 단어마다 학습된 질의 $\mathbf{q}$, 키 $\mathbf{k}$, 값 $\mathbf{v}$가 있습니다. 단어 $i$가 단어 $j$에 주는 <span class="hl">주의 가중치</span>는 점수 $\mathbf{q}_i \cdot \mathbf{k}_j$의 소프트맥스입니다.

$$a_{ij} = \frac{e^{\mathbf{q}_i \cdot \mathbf{k}_j / \sqrt{d}}}{\sum_m e^{\mathbf{q}_i \cdot \mathbf{k}_m / \sqrt{d}}}, \qquad \mathbf{c}_i = \sum_j a_{ij}\, \mathbf{v}_j$$

- "The robot dropped the cup because <span class="hl">it</span> was slippery." "it"의 점수가 cup 2.0, robot 0.5, dropped 0.0이면 가중치는 <span class="hl">0.74</span>, 0.16, 0.10입니다. "it"은 대부분 "cup"이 됩니다.

- <span class="hl">트랜스포머</span>(transformer, 2017)는 (자기 주의, 순방향 신경망) 층을 여러 번 쌓습니다 (오른쪽). 입력은 위치 정보를 더한 <span class="hl">토큰</span>(단어나 단어의 조각)입니다.
  - 모든 단어가 모든 단어를 <span class="hl">직접</span> 보므로 먼 거리가 문제가 되지 않고, 모든 위치를 GPU에서 동시에 계산합니다.

</div>
<div>

<svg viewBox="0 0 250 262" style="width: 100%; display: block; margin: 0 auto;">
<defs><marker id="ar14" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 z" style="fill: #6b7280;"/></marker></defs>
  <text x="125" y="256" text-anchor="middle" style="font-size: 11px; fill: currentColor;">the robot dropped the …</text>
  <path d="M125 244 L125 232" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="28" y="206" width="194" height="24" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="125.0" y="222.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">토큰 임베딩 + 위치</text>
  <path d="M125 206 L125 190" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="18" y="92" width="214" height="96" rx="10" style="fill: none; stroke: currentColor; stroke-opacity: 0.5; stroke-dasharray: 5 3;"/>
  <text x="236" y="86" text-anchor="end" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">× N</text>
  <rect x="28" y="152" width="194" height="26" rx="7" style="fill: #fff7ed; stroke: #c2410c; stroke-width: 1.5;"/><text x="125.0" y="169.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">자기 주의</text>
  <path d="M125 152 L125 132" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="28" y="104" width="194" height="26" rx="7" style="fill: #ecfdf5; stroke: #4ba08f; stroke-width: 1.5;"/><text x="125.0" y="121.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">순방향 신경망</text>
  <path d="M125 104 L125 76" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <rect x="28" y="50" width="194" height="24" rx="7" style="fill: #eef2ff; stroke: #5c60a8; stroke-width: 1.5;"/><text x="125.0" y="66.0" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #374151;">어휘에 대한 소프트맥스</text>
  <path d="M125 50 L125 32" marker-end="url(#ar14)" style="stroke: #6b7280; stroke-width: 1.4; fill: none;"/>
  <text x="125" y="24" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #c2410c;">다음 토큰: cup</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">언어 모델</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">임베딩과 주의</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">대규모 언어 모델</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">사전 훈련과 전이</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">능력과 한계</span></p>
  </div>

</div>

---
layout: prism
heading: 사전 훈련과 대규모 언어 모델
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.843em;">

- 레이블이 붙은 데이터는 드물지만 글은 어디에나 있습니다. <span class="hl">사전 훈련</span>(pretraining)은 레이블이 필요 없는 과업, 즉 다음 토큰 예측으로 트랜스포머를 방대한 글에서 훈련합니다. 글 자체가 레이블입니다(자기 지도 학습).

- <span class="hl">전이 학습</span>(transfer learning): 사전 훈련된 모델을 다른 과업에 씁니다.
  - <span class="hl">미세 조정</span>(fine-tuning): 그 과업의 작은 레이블 데이터로 훈련을 이어 갑니다.
  - <span class="hl">프롬프트</span>(prompting): 과업을 말로 설명하고, 필요하면 예를 몇 개 주고, 모델이 글을 이어 쓰게 합니다. 가중치는 바뀌지 않습니다.

- <span class="hl">대규모 언어 모델</span>(large language model, LLM)은 가중치가 수십억 개 이상인 트랜스포머를 사람이 쓴 글의 큰 부분으로 사전 훈련한 것입니다.

<div style="margin: 0.3rem auto 0 auto; width: 92%; font-size: 0.88em;">

| 연도 | 단계 |
|---|---|
| 2017 | 트랜스포머 구조, 처음에는 기계 번역용 |
| 2018 | BERT와 GPT: 레이블 없는 글로 사전 훈련한 뒤 미세 조정 |
| 2020 | GPT-3: 예 몇 개를 넣은 프롬프트로 모델 하나가 여러 과업을 수행 |
| 2022 | ChatGPT: 대화하도록 더 훈련한 언어 모델, 누구나 사용 가능 |

</div>

- 대화형 비서도 여전히 다음 토큰 예측기입니다. playground처럼 답을 한 토큰씩 씁니다.

</div>

---
layout: prism
heading: 언어 모델이 할 수 있는 것과 없는 것
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.853em;">

- 잘하는 것
  - 여러 언어의 유창한 글: 요약, 번역, 고쳐 쓰기, 설명.
  - 코드 작성과 설명. 주어진 문서에 대한 질문에 답하기.
  - 명시적으로 훈련받은 적 없는 지시 따르기.

- 실패하는 곳
  - <span class="hl">환각</span>(hallucination): 모델은 확인한 것이 아니라 이어질 법한 것을 씁니다. 틀린 사실을 말하고 출처를 지어내면서도 똑같이 자신 있는 말투를 씁니다.
  - 검색 도구나 문서를 주지 않으면 지식은 훈련 데이터의 날짜에서 끝납니다.
  - 산수와 긴 추론에서 실수할 수 있고, 같은 질문에 다른 답을 할 수 있습니다.
  - 훈련한 글의 <span class="hl">편향</span>을 되풀이합니다.

- 잘 쓰는 법
  - 출력은 책을 많이 읽었지만 가끔 지어내는 조수의 초안으로 다룹니다. 사실, 수치, 인용, 코드를 <span class="hl">확인</span>합니다.
  - 맥락을 줍니다. 과업, 독자, 문서, 원하는 결과의 예.
  - 개인 정보나 기밀 자료를 공개 서비스에 붙여 넣지 않습니다.
  - 제출한 것의 책임은 여러분에게 있습니다. AI 도구 사용에 대한 각 과목의 규칙을 따릅니다.

- 이 분야는 몇 달 사이에 바뀝니다. 모델이 지금 무엇을 할 수 있는지는 교과서가 아니라 지금 확인하는 것이 가장 좋습니다.

</div>

---
layout: prism
heading: "실습: 바이그램 모델과 주의 가중치"
---

<div style="font-size: 0.839em;">

<PyRunner>

```python
import random
from math import exp
from collections import Counter
corpus = ["the student reads the book", "the student writes the code", "the teacher reads the paper",
          "a student reads a paper", "the teacher writes the book"]
unigrams, bigrams = Counter(), Counter()                    # 1) a bigram model: count pairs of neighboring words
for sentence in corpus:
    words = ["<s>"] + sentence.split() + ["</s>"]
    unigrams.update(words[:-1]); bigrams.update(zip(words, words[1:]))
vocabulary = sorted({w for s in corpus for w in s.split()} | {"</s>"})
def prob(a, b, k=0):                                        # P(b | a), with add-k smoothing
    return (bigrams[(a, b)] + k) / (unigrams[a] + k * len(vocabulary))
def sentence_prob(sentence, k=0):
    words = ["<s>"] + sentence.split() + ["</s>"]; p = 1.0
    for a, b in zip(words, words[1:]):
        p *= prob(a, b, k)
    return p
for s in ("the teacher reads the book", "the student reads a book"):
    print(f"P({s}) = {sentence_prob(s):.5f}   with add-one smoothing: {sentence_prob(s, 1):.7f}")
rnd = random.Random(3)
for _ in range(4):                                          # generate text one word at a time
    word, out = "<s>", []
    while len(out) < 12:
        choices = sorted(b for (a, b) in bigrams if a == word)
        word = rnd.choices(choices, weights=[bigrams[(word, b)] for b in choices])[0]
        if word == "</s>": break
        out.append(word)
    print("generated:", " ".join(out), "" if " ".join(out) in corpus else "  (not in the corpus)")
# 2) self-attention for the word "it" in: the robot dropped the cup because it was slippery
scores = {"robot": 0.5, "dropped": 0.0, "cup": 2.0}         # how well each word matches the query of "it"
values = {"robot": (1.0, 0.0), "dropped": (0.5, 0.5), "cup": (0.0, 1.0)}
weights = {w: exp(s) / sum(exp(x) for x in scores.values()) for w, s in scores.items()}    # softmax
new_vector = [sum(weights[w] * values[w][i] for w in scores) for i in (0, 1)]
print("attention weights:", {w: round(a, 3) for w, a in weights.items()}, " new vector:", [round(x, 3) for x in new_vector])
```

</PyRunner>

</div>

---
layout: prism
heading: A회차 요약
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">언어 모델</span>은 단어의 열에 확률을 줍니다. 다음 단어를 예측하는 방식으로 작동합니다.

- <span class="hl">$n$-그램 모델</span>은 이 확률을 말뭉치에서 세어서 추정합니다. 평활화가 필요하고, 몇 단어 너머는 보지 못합니다.

- <span class="hl">단어 임베딩</span>은 단어를 학습된 벡터로 나타냅니다. 쓰임이 비슷한 단어는 벡터도 비슷합니다.

- <span class="hl">자기 주의</span>는 모든 토큰이 다른 모든 토큰에서 정보를 모으게 합니다. <span class="hl">트랜스포머</span>는 주의 층과 순방향 층을 쌓고 병렬로 훈련됩니다.

- 레이블 없는 글로 <span class="hl">사전 훈련</span>한 뒤 미세 조정하거나 프롬프트를 주는 방법이 대규모 언어 모델을 낳았습니다. 유창하고 쓸모 있지만, 자신 있는 목소리로 틀릴 수 있습니다.

- 두 번째 회차: 컴퓨터 비전, 그리고 AI의 윤리와 안전.

---
layout: prism
heading: B회차
---

<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
  <p style="color:#9aa0a6; font-size: 1.3rem; margin: 0;">14주차 · 두 번째 회차 (90분)</p>
  <p style="color:#4a6fa5; font-size: 2rem; font-weight: bold; margin: 1rem 0 0 0;">컴퓨터 비전 · 물체 검출 · AI의 윤리와 안전</p>
</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">컴퓨터 비전</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">시각이 어려운 이유</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">이미지 분류</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">물체 검출</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI의 윤리와 안전</span></p>
  </div>

</div>

---
layout: prism
heading: 컴퓨터 비전
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.972em;">

- <span class="hl">컴퓨터 비전</span>(computer vision)은 이미지에서 세계에 대한 정보를 얻습니다. 무엇이 있는지, 어디에 있는지, 무슨 일이 일어나는지.

- 컴퓨터에게 이미지는 수의 격자입니다. 같은 물체가 전혀 다른 수의 격자로 나타나기 때문에 어렵습니다.
  - <span class="hl">시점</span>과 거리, <span class="hl">조명</span>, 다른 물체에 의한 <span class="hl">가림</span>
  - <span class="hl">범주 안의 다양성</span>: 의자는 수천 가지 모양이고, 고양이는 서 있기도 웅크리기도 합니다.

- 주요 과업 세 가지

<svg viewBox="0 0 400 120" style="width: 56%; display: block; margin: 0 auto;">
  <rect x="8" y="8" width="120.0" height="84.0" style="fill: rgba(128,128,128,0.08); stroke: currentColor; stroke-opacity: 0.4;"/>
  <rect x="17.6" y="68.0" width="100.8" height="6.0" style="fill: #9ca3af;"/>
  <rect x="29.599999999999998" y="44.0" width="19.2" height="24.0" rx="2.4" style="fill: #5c60a8;"/>
  <rect x="70.4" y="56.0" width="40.8" height="12.0" style="fill: #e2913b;"/>
  <text x="68" y="112" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">분류</text>
  <text x="68" y="26" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: #c2410c;">"책상"</text>
  <rect x="140" y="8" width="120.0" height="84.0" style="fill: rgba(128,128,128,0.08); stroke: currentColor; stroke-opacity: 0.4;"/>
  <rect x="149.6" y="68.0" width="100.8" height="6.0" style="fill: #9ca3af;"/>
  <rect x="161.6" y="44.0" width="19.2" height="24.0" rx="2.4" style="fill: #5c60a8;"/>
  <rect x="202.4" y="56.0" width="40.8" height="12.0" style="fill: #e2913b;"/>
  <text x="200" y="112" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">검출</text>
  <rect x="158" y="40" width="26" height="31" style="fill: none; stroke: #c2410c; stroke-width: 1.8;"/><text x="158" y="36" style="font-size: 9.5px; font-weight: 700; fill: #c2410c;">컵</text>
  <rect x="199" y="52" width="48" height="19" style="fill: none; stroke: #c2410c; stroke-width: 1.8;"/><text x="199" y="48" style="font-size: 9.5px; font-weight: 700; fill: #c2410c;">책</text>
  <rect x="272" y="8" width="120.0" height="84.0" style="fill: rgba(128,128,128,0.08); stroke: currentColor; stroke-opacity: 0.4;"/>
  <rect x="281.6" y="68.0" width="100.8" height="6.0" style="fill: #9ca3af;"/>
  <rect x="293.6" y="44.0" width="19.2" height="24.0" rx="2.4" style="fill: #5c60a8;"/>
  <rect x="334.4" y="56.0" width="40.8" height="12.0" style="fill: #e2913b;"/>
  <text x="332" y="112" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: currentColor;">분할</text>
  <rect x="293.6" y="44" width="19.2" height="24" rx="2.4" style="fill: #c2410c; fill-opacity: 0.75;"/><rect x="334.4" y="56" width="40.8" height="12" style="fill: #4ba08f; fill-opacity: 0.9;"/>
</svg>

  - <span class="hl">분류</span>: 이미지 전체에 레이블 하나. <span class="hl">검출</span>: 물체마다 상자와 레이블. <span class="hl">분할</span>: 픽셀마다 레이블.

</div>

---
layout: prism
heading: 이미지 분류
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.91em;">

- 표준 방법: CNN이 이미지를 학습된 특징의 벡터로 바꾸고, 소프트맥스 층이 클래스마다 확률을 줍니다.

- 1,000개 클래스의 훈련 이미지 120만 장으로 된 <span class="hl">ImageNet</span>이 발전을 이끌었습니다. 척도는 상위 5개 오류율, 즉 가장 확률이 높은 다섯 개 안에 정답이 없는 비율입니다.

<div style="margin: 0.3rem auto 0 auto; width: 84%; font-size: 0.88em;">

| 연도 | 시스템 | 상위 5개 오류율 |
|---|---|---|
| 2011 | 사람이 설계한 특징 | 약 26% |
| 2012 | AlexNet: GPU로 훈련한 8층 CNN | <span class="hl">15.3%</span> |
| 2015 | ResNet: 건너뛰는 연결을 둔 152층 | 3.6% |
| | 비교: 훈련받은 사람 | 약 5% |

</div>

- <span class="hl">전이 학습</span> 덕분에 적은 데이터로도 쓸 수 있습니다.
  - 큰 데이터 집합으로 사전 훈련된 신경망을 가져옵니다. 앞쪽 층은 어떤 이미지에나 쓸모 있는 경계와 질감을 찾습니다.
  - 마지막 층을 바꾸고 새 데이터로 훈련합니다. 수백 장이면 될 때도 있습니다. 의료 영상이 이렇게 합니다.

- 점수가 높다고 이해한 것은 아닙니다. 분류기는 사람이 알아차리지 못하는 변화에 속을 수 있습니다(적대적 예제).

</div>

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">컴퓨터 비전</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">물체 검출</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">상자와 겹침</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">검출기</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">AI의 윤리와 안전</span></p>
  </div>

</div>

---
layout: prism
heading: 물체 검출
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.975em;">

<div style="display: grid; grid-template-columns: 1.8fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- <span class="hl">물체 검출</span>(object detection)의 출력은 목록입니다. 물체마다 <span class="hl">경계 상자</span>(bounding box), 클래스, 신뢰도 점수.

- 예측한 상자가 맞는지는 정답 상자와의 겹침으로 판단합니다. <span class="hl">IoU</span>(intersection over union)는 교집합의 넓이를 합집합의 넓이로 나눈 것입니다.

$$\textit{IoU} = \frac{\text{교집합의 넓이}}{\text{합집합의 넓이}}$$

- 오른쪽: 두 상자 모두 넓이 36, 교집합 16, 합집합 $36 + 36 - 16 = 56$. $\textit{IoU} = 16/56 = 0.29$. 보통 0.5 이상이면 맞은 것으로 칩니다.

- 검출은 서로 당기는 두 수로 평가합니다.
  - <span class="hl">정밀도</span>(precision): 보고한 상자 중 맞은 비율
  - <span class="hl">재현율</span>(recall): 실제 물체 중 찾아낸 비율

</div>
<div>

<svg viewBox="0 0 280 276" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M26 252 L26 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="26" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <path d="M48 252 L48 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M70 252 L70 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="70" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M92 252 L92 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M114 252 L114 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="114" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M136 252 L136 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M158 252 L158 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="158" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M180 252 L180 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M202 252 L202 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="202" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M224 252 L224 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M246 252 L246 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="246" y="266" text-anchor="middle" style="font-size: 10px; fill: currentColor;">10</text>
  <path d="M268 252 L268 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 252 L268 252" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 230 L268 230" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 208 L268 208" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="211.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M26 186 L268 186" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 164 L268 164" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="167.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M26 142 L268 142" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 120 L268 120" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="123.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M26 98 L268 98" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 76 L268 76" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="79.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M26 54 L268 54" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 32 L268 32" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="35.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">10</text>
  <path d="M26 10 L268 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <rect x="70" y="76" width="132" height="132" style="fill: #4ba08f; fill-opacity: 0.18; stroke: #4ba08f; stroke-width: 2;"/>
  <text x="74" y="89" style="font-size: 11px; font-weight: 700; fill: #4ba08f;">정답</text>
  <rect x="114" y="32" width="132" height="132" style="fill: #c2410c; fill-opacity: 0.18; stroke: #c2410c; stroke-width: 2;"/>
  <text x="118" y="45" style="font-size: 11px; font-weight: 700; fill: #c2410c;">예측</text>
</svg>

</div>
</div>

</div>

---
layout: prism
heading: 검출기의 작동 방식
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.936em;">

- CNN이 먼저 이미지 전체의 특징 맵을 계산합니다. 두 계열의 검출기가 그것을 다르게 씁니다.

<div style="margin: 0.3rem auto 0 auto; width: 94%; font-size: 0.88em;">

| | 작동 방식 | 강점 |
|---|---|---|
| <span class="hl">2단계</span> 검출기 | 먼저 물체가 있을 만한 영역 수백 개를 제안하고, 영역마다 분류하고 상자를 다듬음 | 정확함, 작은 물체도 |
| <span class="hl">1단계</span> 검출기 | 격자의 칸마다 상자와 클래스를 한 번에 예측 | 영상에 쓸 만큼 빠름 |

</div>

- 신경망은 상자가 표시된 이미지로 훈련합니다. 손실은 두 부분입니다. 클래스에 대한 분류 손실과 상자의 수 네 개에 대한 회귀 손실.

- 검출기는 같은 물체에 겹치는 상자를 여러 개 냅니다. <span class="hl">비최대 억제</span>(non-maximum suppression, NMS)가 정리합니다.
  - 상자를 점수순으로 늘어놓고, 점수가 가장 높은 상자를 남깁니다.
  - 남긴 상자와의 IoU가 문턱보다 큰 상자를 모두 지웁니다.
  - 남은 상자로 반복합니다.

- 쓰이는 곳: 운전자 보조, 의료 영상, 공장의 품질 검사, 수 세기와 추적. 어디서나 놓친 물체와 잘못된 경보의 비용은 크게 다릅니다.

</div>

---
layout: prism
heading: "연습: IoU와 비최대 억제"
---

<style>
.slidev-layout ul > li { margin-top: 0.9em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.869em;">

<div style="display: grid; grid-template-columns: 1.2fr 1fr; column-gap: 1.5rem; align-items: start;">
<div>

- 검출기가 한 이미지에서 "컵" 상자 세 개를 냈습니다. 상자는 (왼쪽, 아래, 오른쪽, 위)로 적습니다.

<div style="margin: 0.2rem 0; font-size: 0.86em;">

| 검출 | 점수 | 상자 |
|---|---|---|
| D1 | 0.9 | (2, 2, 8, 8) |
| D2 | 0.8 | (3, 3, 9, 9) |
| D3 | 0.7 | (10, 2, 14, 6) |

</div>

- (a) D1과 D2의 IoU를 구하세요.

- (b) D1과 D3의 IoU는 얼마인가요?

- &#40;c&#41; 문턱 0.5로 비최대 억제를 하세요. 어느 검출이 남나요?

- (d) 문턱이 0.6이면 무엇이 달라지나요? 문턱이 너무 높거나 낮으면 어떤 문제가 생기나요?

</div>
<div>

<svg viewBox="0 0 368 254" style="width: 100%; display: block; margin: 0 auto;">
  <path d="M26 230 L26 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="26" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">0</text>
  <path d="M48 230 L48 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M70 230 L70 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="70" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M92 230 L92 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M114 230 L114 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="114" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M136 230 L136 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M158 230 L158 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="158" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M180 230 L180 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M202 230 L202 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="202" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M224 230 L224 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M246 230 L246 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="246" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">10</text>
  <path d="M268 230 L268 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M290 230 L290 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="290" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">12</text>
  <path d="M312 230 L312 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M334 230 L334 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="334" y="244" text-anchor="middle" style="font-size: 10px; fill: currentColor;">14</text>
  <path d="M356 230 L356 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 230 L356 230" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 208 L356 208" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 186 L356 186" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="189.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">2</text>
  <path d="M26 164 L356 164" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 142 L356 142" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="145.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">4</text>
  <path d="M26 120 L356 120" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 98 L356 98" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="101.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">6</text>
  <path d="M26 76 L356 76" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 54 L356 54" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="57.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">8</text>
  <path d="M26 32 L356 32" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <path d="M26 10 L356 10" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;"/>
  <text x="20" y="13.5" text-anchor="end" style="font-size: 10px; fill: currentColor;">10</text>
  <rect x="70" y="54" width="132" height="132" style="fill: #5c60a8; fill-opacity: 0.12; stroke: #5c60a8; stroke-width: 2;"/>
  <text x="74" y="67" style="font-size: 11px; font-weight: 700; fill: #5c60a8;">D1</text>
  <rect x="92" y="32" width="132" height="132" style="fill: #e2913b; fill-opacity: 0.12; stroke: #e2913b; stroke-width: 2;"/>
  <text x="96" y="45" style="font-size: 11px; font-weight: 700; fill: #e2913b;">D2</text>
  <rect x="246" y="98" width="88" height="88" style="fill: #4ba08f; fill-opacity: 0.12; stroke: #4ba08f; stroke-width: 2;"/>
  <text x="250" y="111" style="font-size: 11px; font-weight: 700; fill: #4ba08f;">D3</text>
</svg>

</div>
</div>

<div class="sub-item">

3–5분 동안 풀어 보세요. 풀이는 다음 슬라이드에 있습니다.

</div>

</div>

---
layout: prism
heading: "풀이: IoU와 비최대 억제"
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- (a) 두 상자 모두 6 × 6이므로 넓이는 각각 36입니다. 교집합은 두 방향 모두 3에서 8까지입니다: $5 \times 5 = 25$.

$$\textit{IoU}(D1, D2) = \frac{25}{36 + 36 - 25} = \frac{25}{47} = 0.53$$

- (b) D3는 $x = 10$에서 시작하고 D1은 $x = 8$에서 끝납니다. 두 상자가 겹치지 않으므로 IoU는 <span class="hl">0</span>입니다.

- &#40;c&#41; 점수순으로 늘어놓습니다: D1 (0.9), D2 (0.8), D3 (0.7).
  - D1을 남깁니다. D2는 D1과의 IoU가 0.53으로 0.5보다 큽니다: <span class="hl">D2를 지웁니다</span>.
  - D3는 D1과의 IoU가 0입니다: 남깁니다.
  - 결과는 D1과 D3, 컵 두 개입니다.

- (d) 문턱이 0.6이면 IoU 0.53이 문턱을 넘지 않으므로 D2가 남습니다. 검출기는 이제 <span class="hl">컵 세 개</span>를 보고하고, 그중 둘은 같은 자리에 있습니다.
  - 문턱이 너무 높으면: 같은 물체의 중복 상자가 살아남습니다.
  - 문턱이 너무 낮으면: 다른 물체와 겹친다는 이유로 올바른 상자가 지워집니다. 가까이 놓인 컵 두 개가 하나가 됩니다.
  - 문턱은 초매개변수입니다. 언제나처럼 검증 이미지로 고릅니다.

---
layout: prism
heading: 목차
---

<div style="margin-top: 1.5rem; margin-left: 3rem">

<div>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">컴퓨터 비전</span></p>
    <p style="margin: 2rem 0; font-size: 1.3rem;"><span style="color:#DBE3EA; font-weight:bold;">물체 검출</span></p>
    <p style="margin: 2rem 0 0 0; font-size: 1.3rem;"><span style="color:#4a6fa5; font-weight:bold;">AI의 윤리와 안전</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 0 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">공정성과 편향</span></p>
      <p class="text-gray-900 dark:text-gray-100" style="margin: 0 0 1rem 1.5rem; font-size: 1.1rem;"><span style="font-size:0.75em;">프라이버시, 일자리, 안전</span></p>
  </div>

</div>

---
layout: prism
heading: 공정성과 편향
---

<style>
.slidev-layout ul > li { margin-top: 0.8em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.82em;">

- AI 시스템은 누가 대출, 면접, 장학금을 받을지 정하는 데 쓰입니다. 모델은 과거의 데이터에서 배우고, 과거의 데이터에는 과거의 <span class="hl">편향</span>이 들어 있습니다.

- 예: 모델이 두 집단의 장학금 지원자 20명씩에게 점수를 줍니다. 60점 이상이면 선발합니다. 집단 B에서는 자격이 같은 사람도 점수가 더 낮습니다.

<div style="margin: 0.3rem auto 0 auto; width: 96%; font-size: 0.88em;">

| 문턱 (A, B) | 선발률 | 자격 있는 사람 중 선발 | 선발된 사람 중 자격 있음 |
|---|---|---|---|
| 60, 60: 모두에게 같은 규칙 | A 65%, B 35% | A 92%, B <span class="hl">63%</span> | A 85%, B 71% |
| 60, 46: 같은 선발률 | A 65%, B 65% | A 92%, B 88% | A 85%, B <span class="hl">54%</span> |
| 60, 48: 기회 균등 | A 65%, B 60% | A 92%, B 88% | A 85%, B 58% |

</div>

- "공정"에는 그럴듯한 정의가 여럿 있습니다. <span class="hl">인구 통계적 동등성</span>(demographic parity): 집단마다 같은 비율이 선발됩니다. <span class="hl">기회 균등</span>(equal opportunity): 자격 있는 사람이 선발될 가능성이 집단마다 같습니다. <span class="hl">보정</span>(calibration): 선발된 사람이 자격 있을 가능성이 집단마다 같습니다.

- 데이터에서 집단이 서로 다르면 이 정의들은 <span class="hl">한꺼번에 성립할 수 없습니다</span>. 어느 것을 쓸지는 기술적인 질문이 아닙니다. 사람이 결정하고 근거를 대야 합니다.

</div>

---
layout: prism
heading: "Playground: 문턱과 공정성"
---

<FairPlayground lang="ko" />

---
layout: prism
heading: 프라이버시, 일자리, 안전
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

<div style="font-size: 0.914em;">

<div style="margin: 0 auto; width: 98%; font-size: 0.88em;">

| 쟁점 | 우려 | 할 수 있는 일 |
|---|---|---|
| <span class="hl">프라이버시</span>와 감시 | 모델이 개인 정보로 훈련되고, 얼굴 인식이 대규모 감시를 값싸게 만듦 | 덜 수집하기, 익명화, 동의, 법으로 용도 제한 |
| <span class="hl">투명성</span>과 책임 | 깊은 신경망은 이유를 대지 않고, 피해가 났을 때 누구 책임인지 불분명함 | 설명 가능한 모델, 사람의 검토, 감사, 분명한 책임 소재 |
| <span class="hl">오용</span> | 가짜 이미지·음성·글(딥페이크), 사기, 자율 무기 | 생성된 콘텐츠의 표시, 시스템의 안전장치, 국제 규범 |
| <span class="hl">일자리</span> | 과업이 자동화되고, 직업이 바뀌고, 이익이 소수에게 갈 수 있음 | 교육과 재훈련, 이익을 나누는 정책 |
| <span class="hl">안전</span> | 시스템은 우리가 뜻한 목표가 아니라 주어진 목표를 추구함 (13주차의 보상) | 신중한 목표 설정, 사람의 감독, 시스템을 끌 수 있는 능력 |

</div>

- 많은 정부가 이제 위험 수준에 따라 AI를 규제합니다. 유럽 연합은 2024년에 AI 법을 채택했고, 한국의 인공지능 기본법은 2026년 1월부터 시행되고 있습니다. 세부 사항은 아직 바뀌고 있습니다.

- AI 시스템을 만드는 사람은 어떤 데이터를 쓰고, 무엇을 최적화하고, 무엇을 시험하는지를 통해 이 선택을 실제로 합니다. 곧 여러분이 그 사람입니다.

</div>

---
layout: prism
heading: "실습: 겹치는 상자와 공정한 문턱"
---

<div style="font-size: 0.905em;">

<PyRunner>

```python
# 1) intersection over union and non-maximum suppression. A box is (x1, y1, x2, y2).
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
    for score, box in sorted(dets, reverse=True):           # from the most confident detection down
        if all(iou(box, kept) <= threshold for _, kept in keep):
            keep.append((score, box))
    return keep
for threshold in (0.5, 0.3):
    print(f"NMS with threshold {threshold}: keeps the scores", [s for s, _ in nms(detections, threshold)])
# 2) fairness of a threshold. Each group: (scores, number of qualified people; their scores come first)
groups = {"A": ([75, 70, 57, 80, 73, 74, 72, 88, 81, 84, 67, 65, 38, 47, 20, 69, 52, 51, 60, 46], 12),
          "B": ([64, 70, 43, 82, 63, 68, 49, 54, 61, 35, 36, 47, 58, 20, 59, 44, 52, 29, 45, 60], 8)}
def rates(group, threshold):
    scores, qualified = group
    tp = sum(s >= threshold for s in scores[:qualified])    # qualified and selected
    fp = sum(s >= threshold for s in scores[qualified:])    # not qualified, but selected
    return f"selected {tp + fp:2d}/20   qualified who are selected {tp:2d}/{qualified:<2d}  " \
           f"unqualified who are selected {fp}/{20 - qualified:<2d}  selected who are qualified {tp:2d}/{tp + fp}"
settings = {"one threshold": (60, 60), "equal selection rate": (60, 46), "equal opportunity": (60, 48)}
for name, thresholds in settings.items():
    print(name)
    for g, t in zip("AB", thresholds):
        print(f"  group {g}, threshold {t}: {rates(groups[g], t)}")
```

</PyRunner>

</div>

---
layout: prism
heading: 요약과 기말고사
---

<style>
.slidev-layout ul > li { margin-top: 1.0em; }
.slidev-layout ul ul > li { margin-top: 0; }
.slidev-layout table th, .slidev-layout table td { padding: 0.28em 0.7em; }
.slidev-layout table th { font-weight: 700; }
</style>

- <span class="hl">컴퓨터 비전</span>은 시점, 조명, 가림, 다양성을 견뎌야 합니다. CNN이 특징을 학습하고, 사전 훈련된 신경망은 적은 데이터로 새 과업에 전이됩니다.

- <span class="hl">물체 검출</span>은 클래스와 점수가 붙은 상자를 돌려줍니다. 상자는 IoU로 비교하고, 중복은 비최대 억제로 없앱니다.

- 편향된 데이터로 훈련한 모델은 편향된 결정을 합니다. <span class="hl">공정성</span>의 정의들은 서로 충돌하며, 그중에서 고르는 것은 사람의 결정입니다. 프라이버시, 책임, 안전은 AI를 만드는 일의 일부입니다.

- <span class="hl">한 줄로 본 이 과목</span>: 에이전트는 지각하고, 결정하고, 행동합니다. 우리는 에이전트가 탐색하고(2–4주차), 제약을 충족하고(4–5주차), 논리로 추론하고(5–7주차), 불확실성 아래에서 추론하고(7–10주차), 데이터에서 학습하고(11–13주차), 언어와 시각을 쓰게(14주차) 했습니다.

- <span class="hl">다음 주 (W15)</span>
  - A회차: 기말고사, 9주차부터 14주차까지
  - B회차: 해설과 피드백
  - 한 학기 동안 수고 많았습니다.

---
layout: center
class: text-center
---

# ***감사합니다!***
<br></br>

_연락처:_ [wjko@sungshin.ac.kr](mailto:wjko@sungshin.ac.kr){style="color:#c2410c; font-family: 'JetBrains Mono', Consolas, monospace;"}

_웹사이트:_ [https://sswu-prism-lab.github.io/](https://sswu-prism-lab.github.io/){style="background: linear-gradient(90deg, rgb(188,90,93), rgb(242,221,134), rgb(111,142,114), rgb(75,85,210), rgb(119,94,145)); -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-decoration: underline; font-family: 'JetBrains Mono', Consolas, monospace;"}
