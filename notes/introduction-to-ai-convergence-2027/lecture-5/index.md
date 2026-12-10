# W5 · 뇌의 학습

> 🌐 [English version](../lecture-5-en/) · 슬라이드: [W5 (English)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-5/) · [W5 (한국어)](https://sswu-prism-lab.github.io/slides/introduction-to-ai-convergence-2027/lecture-5-ko/)

4주차에 "왜 배우는가"를 다뤘다면, 이번 주는 "**어떻게** 배우는가"입니다. 심리학자들이 동물의 행동에서 찾아낸 학습의 법칙, 신경과학자들이 시냅스에서 찾아낸 학습의 흔적, 그리고 뇌 속의 도파민이 AI의 학습 알고리즘과 똑같은 계산을 하고 있다는 놀라운 발견까지 따라갑니다.

> 제작: 성신여자대학교 AI융합학과 고원준 (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

## 오늘의 질문

- 동물은 무엇과 무엇을 **연결**하면서 배우는가?
- 배웠다는 것은 뇌 속에서 **무엇이 달라졌다**는 뜻인가?
- 뇌는 언제 배우는가? 보상을 받을 때인가, **놀랄 때**인가?

## 진행 순서

### A회차 (화, 75분): 강의

| 순서 | 주제 | 핵심 내용 | 시간 |
| :---: | --- | --- | :---: |
| 0 | 도입 | 4주차 복습, 오늘의 질문 | 5분 |
| 1 | [조건화: 연결을 배우다](./conditioning) | 고전적 조건화, 조작적 조건화 | 20분 |
| 2 | [시냅스가 변한다](./synapse) | Hebb 규칙, 시냅스 가소성, 기억 | 20분 |
| 3 | [보상과 예측 오차](./reward) | 예측 오차, 도파민, 강화학습, 학습의 세 갈래 | 25분 |
| - | 정리 | 목요일 실습 예고 | 5분 |

### B회차 (목, 75분): 실습

| 순서 | 주제 | 시간 |
| :---: | --- | :---: |
| 1 | [실습: AI로 영어 글쓰기](./lab) | 75분 |

::: tip 사용법
- **Playground**: 버튼과 슬라이더로 직접 실험해 보세요.
- **✏️ 생각해 보기**: 먼저 스스로 답을 적어 본 뒤 "풀이"를 펼쳐 확인하세요.
:::

## 이번 주 용어

| 한국어 | English | 뜻 |
| --- | --- | --- |
| 고전적 조건화 | classical conditioning | 두 자극이 함께 나타나는 것을 배워, 한 자극으로 다른 자극을 예측하게 되는 학습 |
| 조작적 조건화 | operant conditioning | 행동의 결과에 따라 그 행동을 더 하거나 덜 하게 되는 학습 |
| 강화 | reinforcement | 행동의 빈도를 높이는 결과 |
| 소거 | extinction | 예측하던 결과가 더는 오지 않아 학습된 반응이 사라지는 것 |
| Hebb 규칙 | Hebb's rule | 함께 발화하는 뉴런 사이의 연결이 강해진다는 규칙 |
| 시냅스 가소성 | synaptic plasticity | 경험에 따라 시냅스의 세기가 변하는 성질 |
| 해마 | hippocampus | 새 기억을 만드는 데 핵심적인 뇌 부위 |
| 예측 오차 | prediction error | 실제로 받은 것과 기대한 것의 차이 |
| 학습률 | learning rate | 오차를 한 번에 얼마나 반영할지를 정하는 수 |
| 도파민 | dopamine | 보상 예측 오차를 알리는 데 쓰이는 신경전달물질 |
| 강화학습 | reinforcement learning | 보상을 받으며 시행착오로 배우는 학습 방식 |
| 지도학습 | supervised learning | 정답이 붙은 예시로 배우는 학습 방식 |
| 비지도학습 | unsupervised learning | 정답 없이 데이터의 구조를 찾는 학습 방식 |
