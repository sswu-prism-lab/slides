---
title: "딥러닝의 이론적 배경"
pdf: false
---

<div class="dlbook">

# 딥러닝의 이론적 배경

<p class="dl-subtitle">어떻게 만드는가 · 왜 작동하는가 · 믿을 수 있는가</p>

고원준 · 성신여자대학교 AI융합학부

::: warning 시범 공개
이 웹판은 LaTeX 원고에서 자동 변환한 것입니다. 지금은 변환 방식을 검토하기 위해 **18개 장**만 올라와 있습니다. 장·절·식·그림·정리 번호는 PDF 조판본과 같습니다. 다른 장을 가리키는 참조는 그 장이 올라오면 링크로 바뀝니다.
:::

## 목차
- **[들어가며](./preface.md)**

### 1부 · 학습이라는 문제 <span class="dl-vol">1권</span>

- **[1장 · 학습의 정식화와 함수 근사](./ch01/index.md)**
- **[2장 · 손실 함수는 어디서 오는가](./ch02/index.md)**
- **[3장 · 경사 기반 최적화](./ch03/index.md)**
- **[4장 · 최적화의 지형과 진단](./ch04/index.md)**
- **[1부 마무리](./part1-closing/index.md)**

### 2부 · 신호는 어떻게 흐르는가 <span class="dl-vol">1권</span>

- **[5장 · 순전파와 역전파](./ch05/index.md)**
- **[6장 · 활성 함수와 비선형성](./ch06/index.md)**
- **[7장 · 초기화와 신호 전파](./ch07/index.md)**
- **[8장 · 정규화 층](./ch08/index.md)**
- **[9장 · 잔차와 깊이](./ch09/index.md)**
- **[10장 · 정칙화](./ch10/index.md)**
- **[2부 마무리](./part2-closing/index.md)**

### 3부 · 구조가 만드는 귀납 편향 <span class="dl-vol">2권</span>

- **[11장 · 합성곱](./ch11/index.md)**
- **[12장 · 순환과 상태](./ch12/index.md)**
- **[13장 · 어텐션과 트랜스포머](./ch13/index.md)**
- **[14장 · 상태공간 모델](./ch14/index.md)**
- **[15장 · 그래프](./ch15/index.md)**
- **[16장 · 좌표 기반 표현과 스펙트럼 편향](./ch16/index.md)**
- **[17장 · 조건부 계산](./ch17/index.md)**
- **[18장 · 대칭과 등변 신경망](./ch18/index.md)**
- **[3부 마무리](./part3-closing/index.md)**

### 4부 · 표현 <span class="dl-vol">3권</span>

- <span class="dl-todo">19장 · 표현 학습이란 무엇인가</span>
- <span class="dl-todo">20장 · 임베딩과 거리</span>
- <span class="dl-todo">21장 · 자기지도 학습</span>
- <span class="dl-todo">22장 · 멀티모달</span>
- <span class="dl-todo">23장 · 표현의 기하</span>
- <span class="dl-todo">24장 · 전이·연속·메타 학습</span>
- <span class="dl-todo">4부 마무리</span>

### 5부 · 생성 모델 <span class="dl-vol">3권</span>

- <span class="dl-todo">25장 · 생성 모델의 지형도</span>
- <span class="dl-todo">26장 · 잠재변수와 변분 추론</span>
- <span class="dl-todo">27장 · 정규화 흐름</span>
- <span class="dl-todo">28장 · 적대적 학습</span>
- <span class="dl-todo">29장 · 점수 기반 모델과 확산의 원리</span>
- <span class="dl-todo">30장 · 확산 표본화와 조건부 생성</span>
- <span class="dl-todo">31장 · 흐름 정합과 정류 흐름</span>
- <span class="dl-todo">32장 · 자기회귀 생성</span>
- <span class="dl-todo">5부 마무리</span>

### 6부 · 일반화와 학습 동역학 <span class="dl-vol">4권</span>

- <span class="dl-todo">33장 · 고전 이론이 설명하지 못하는 것</span>
- <span class="dl-todo">34장 · 암묵적 정칙화</span>
- <span class="dl-todo">35장 · 게으른 학습과 특징 학습</span>
- <span class="dl-todo">36장 · 학습의 상전이</span>
- <span class="dl-todo">37장 · 정보 관점</span>
- <span class="dl-todo">38장 · 스케일링</span>
- <span class="dl-todo">39장 · 기억과 데이터 기여도</span>
- <span class="dl-todo">6부 마무리</span>

### 7부 · 통계물리의 렌즈 <span class="dl-vol">4권</span>

- <span class="dl-todo">40장 · 앙상블과 자유 에너지</span>
- <span class="dl-todo">41장 · 최대엔트로피</span>
- <span class="dl-todo">42장 · 이징 모델과 스핀 유리</span>
- <span class="dl-todo">43장 · 평균장과 임계성</span>
- <span class="dl-todo">44장 · 무작위 행렬</span>
- <span class="dl-todo">45장 · 확률 과정</span>
- <span class="dl-todo">7부 마무리</span>

### 8부 · 믿을 수 있는가 <span class="dl-vol">5권</span>

- <span class="dl-todo">46장 · 귀속과 설명</span>
- <span class="dl-todo">47장 · 기계적 해석가능성</span>
- <span class="dl-todo">48장 · 적대적 강건성</span>
- <span class="dl-todo">49장 · 분포 변화와 일반화 실패</span>
- <span class="dl-todo">50장 · 불확실성</span>
- <span class="dl-todo">51장 · 공정성과 편향</span>
- <span class="dl-todo">52장 · 프라이버시와 기억</span>
- <span class="dl-todo">8부 마무리</span>

### 9부 · 규모, 시스템, 정렬 <span class="dl-vol">5권</span>

- <span class="dl-todo">53장 · 대규모 학습의 공학</span>
- <span class="dl-todo">54장 · 효율</span>
- <span class="dl-todo">55장 · 적응과 정렬</span>
- <span class="dl-todo">56장 · 평가</span>
- <span class="dl-todo">57장 · 배포·위험·문서화</span>
- <span class="dl-todo">9부 마무리</span>

### 부록


### 부록

- **[부록 A · 선형대수](./apx-a/index.md)**
- **[부록 B · 확률과 정보이론](./apx-b/index.md)**
- **[부록 C · 최적화](./apx-c/index.md)**
- **[부록 D · 미분](./apx-d/index.md)**
- **[부록 E · 확률 부등식](./apx-e/index.md)**
- **[부록 F · 자주 쓰는 폐형식](./apx-f/index.md)**
- **[부록 G · 재현성 사례집](./apx-g/index.md)**
- **[부록 H · 멱법칙 적합·검증 절차](./apx-h/index.md)**
- **[부록 I · 표기 규약](./apx-i/index.md)**

## 실습 노트북

각 장의 실험 코드는 [sswu-prism-lab/TB-of-DL](https://github.com/sswu-prism-lab/TB-of-DL) 저장소에 공개되어 있습니다.

</div>
