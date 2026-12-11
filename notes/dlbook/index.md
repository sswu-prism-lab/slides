---
title: "딥러닝의 이론적 배경"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

# 딥러닝의 이론적 배경

<p class="dl-subtitle">어떻게 만드는가 · 왜 작동하는가 · 믿을 수 있는가</p>

> 제작: 성신여자대학교 AI융합학과 고원준 (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

<p class="dl-bookpdf"><a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a> <span class="dl-bookpdf-note">(2,178쪽, 약 47 MB, 현재 PDF 버전 조정 중)</span></p>

## 목차
- **[들어가며](./preface.md)**

### 1부 · 학습이라는 문제 <span class="dl-vol">1권</span> {#part1}

- **[1장 · 학습의 정식화와 함수 근사](./ch01/index.md)**
- **[2장 · 손실 함수는 어디서 오는가](./ch02/index.md)**
- **[3장 · 경사 기반 최적화](./ch03/index.md)**
- **[4장 · 최적화의 지형과 진단](./ch04/index.md)**
- **[1부 마무리](./part1-closing/index.md)**

### 2부 · 신호는 어떻게 흐르는가 <span class="dl-vol">1권</span> {#part2}

- **[5장 · 순전파와 역전파](./ch05/index.md)**
- **[6장 · 활성 함수와 비선형성](./ch06/index.md)**
- **[7장 · 초기화와 신호 전파](./ch07/index.md)**
- **[8장 · 정규화 층](./ch08/index.md)**
- **[9장 · 잔차와 깊이](./ch09/index.md)**
- **[10장 · 정칙화](./ch10/index.md)**
- **[2부 마무리](./part2-closing/index.md)**

### 3부 · 구조가 만드는 귀납 편향 <span class="dl-vol">2권</span> {#part3}

- **[11장 · 합성곱](./ch11/index.md)**
- **[12장 · 순환과 상태](./ch12/index.md)**
- **[13장 · 어텐션과 트랜스포머](./ch13/index.md)**
- **[14장 · 상태공간 모델](./ch14/index.md)**
- **[15장 · 그래프](./ch15/index.md)**
- **[16장 · 좌표 기반 표현과 스펙트럼 편향](./ch16/index.md)**
- **[17장 · 조건부 계산](./ch17/index.md)**
- **[18장 · 대칭과 등변 신경망](./ch18/index.md)**
- **[3부 마무리](./part3-closing/index.md)**

### 4부 · 표현 <span class="dl-vol">3권</span> {#part4}

- **[19장 · 표현 학습이란 무엇인가](./ch19/index.md)**
- **[20장 · 임베딩과 거리](./ch20/index.md)**
- **[21장 · 자기지도 학습](./ch21/index.md)**
- **[22장 · 멀티모달](./ch22/index.md)**
- **[23장 · 표현의 기하](./ch23/index.md)**
- **[24장 · 전이·연속·메타 학습](./ch24/index.md)**
- **[4부 마무리](./part4-closing/index.md)**

### 5부 · 생성 모델 <span class="dl-vol">3권</span> {#part5}

- **[25장 · 생성 모델의 지형도](./ch25/index.md)**
- **[26장 · 잠재변수와 변분 추론](./ch26/index.md)**
- **[27장 · 정규화 흐름](./ch27/index.md)**
- **[28장 · 적대적 학습](./ch28/index.md)**
- **[29장 · 점수 기반 모델과 확산의 원리](./ch29/index.md)**
- **[30장 · 확산 표본화와 조건부 생성](./ch30/index.md)**
- **[31장 · 흐름 정합과 정류 흐름](./ch31/index.md)**
- **[32장 · 자기회귀 생성](./ch32/index.md)**
- **[5부 마무리](./part5-closing/index.md)**

### 6부 · 일반화와 학습 동역학 <span class="dl-vol">4권</span> {#part6}

- **[33장 · 고전 이론이 설명하지 못하는 것](./ch33/index.md)**
- **[34장 · 암묵적 정칙화](./ch34/index.md)**
- **[35장 · 게으른 학습과 특징 학습](./ch35/index.md)**
- **[36장 · 학습의 상전이](./ch36/index.md)**
- **[37장 · 정보 관점](./ch37/index.md)**
- **[38장 · 스케일링](./ch38/index.md)**
- **[39장 · 기억과 데이터 기여도](./ch39/index.md)**
- **[6부 마무리](./part6-closing/index.md)**

### 7부 · 통계물리의 렌즈 <span class="dl-vol">4권</span> {#part7}

- **[40장 · 앙상블과 자유 에너지](./ch40/index.md)**
- **[41장 · 최대엔트로피](./ch41/index.md)**
- **[42장 · 이징 모델과 스핀 유리](./ch42/index.md)**
- **[43장 · 평균장과 임계성](./ch43/index.md)**
- **[44장 · 무작위 행렬](./ch44/index.md)**
- **[45장 · 확률 과정](./ch45/index.md)**
- **[7부 마무리](./part7-closing/index.md)**

### 8부 · 믿을 수 있는가 <span class="dl-vol">5권</span> {#part8}

- **[46장 · 귀속과 설명](./ch46/index.md)**
- **[47장 · 기계적 해석가능성](./ch47/index.md)**
- **[48장 · 적대적 강건성](./ch48/index.md)**
- **[49장 · 분포 변화와 일반화 실패](./ch49/index.md)**
- **[50장 · 불확실성](./ch50/index.md)**
- **[51장 · 공정성과 편향](./ch51/index.md)**
- **[52장 · 프라이버시와 기억](./ch52/index.md)**
- **[8부 마무리](./part8-closing/index.md)**

### 9부 · 규모, 시스템, 정렬 <span class="dl-vol">5권</span> {#part9}

- **[53장 · 대규모 학습의 공학](./ch53/index.md)**
- **[54장 · 효율](./ch54/index.md)**
- **[55장 · 적응과 정렬](./ch55/index.md)**
- **[56장 · 평가](./ch56/index.md)**
- **[57장 · 배포·위험·문서화](./ch57/index.md)**
- **[9부 마무리](./part9-closing/index.md)**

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

<!-- 앞 목록과 떼어 놓는다: 빈 줄만 두면 한 목록으로 이어져 부록 항목의 줄 간격이 넓어진다 -->

- **[맺으며](./afterword.md)**

## 실습 노트북

각 장의 실험 코드는 [sswu-prism-lab/TB-of-DL](https://github.com/sswu-prism-lab/TB-of-DL) 저장소에 공개되어 있습니다.

## 일러두기

이 책은 성신여자대학교에서 딥러닝 수업을 위한 목적으로 제작되었습니다. 엄밀한 수학적 이론을 토대로 딥러닝을 공부하고자 하는 학생 및 연구자들이 수리적인 관점에서 딥러닝의 이론적 배경을 이해할 수 있도록 설계되었습니다.

오탈자 및 오류에 대한 제보, 그 밖의 문의는 <a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>로 보내주시면 됩니다.

## 저작권

<a class="dl-cc-badge" href="https://creativecommons.org/licenses/by-nc-nd/2.0/kr/" target="_blank" rel="license noopener"><img src="https://licensebuttons.net/l/by-nc-nd/2.0/kr/88x31.png" alt="CC BY-NC-ND 2.0 KR" width="88" height="31"></a>

**CC BY-NC-ND** 이용자는 원저작자를 표시하며, 비영리 목적으로, 이 저작물을 변형하지 않은 상태로 복제, 배포, 전송, 전시, 공연 및 방송할 수 있습니다. 이용자가 이 저작물을 재이용하거나 배포하는 경우, 이러한 이용허락조건을 명확히 나타내어야 합니다. 다만, 저작권자로부터 별도의 허락을 얻은 경우에는 이러한 조건들이 적용되지 않습니다.

저작권법에 따른 이용자의 권리는 위의 내용에 의하여 영향을 받지 않습니다.

상세한 CC BY-NC-ND 2.0 내용은 <https://creativecommons.org/licenses/by-nc-nd/2.0/kr/>에서 확인할 수 있습니다.

## 제작 방식

이 책의 원고는 [KOMA-Script](https://sourceforge.net/projects/koma-script/)와 [kaobook](https://github.com/fmarotta/kaobook/) 클래스를 사용하여 [LaTeX](https://www.latex-project.org/)으로 작성되었습니다.

웹판은 그 원고를 전용 변환기로 옮겨 [VitePress](https://vitepress.dev/)로 제작되었습니다. 수식은 [MathJax](https://www.mathjax.org/)로 조판하고, 그림은 원고의 그림과 TikZ 도식을 SVG로 변환해 실었습니다. 장·절·식·그림·정리의 번호는 PDF 조판본과 같으며, 각 장의 조판본은 쪽 머리의 링크에서 PDF로 내려받을 수 있습니다.

## 버전

- 2025년 3월 28일에 `TBofDLBook-Allen`이 제작되었습니다.
- 2025년 5월 16일에 `TBofDLBook-Babbage`가 제작되었습니다.
- 2025년 7월 6일에 `TBofDLBook-Church`가 제작되었습니다.
- 2025년 8월 11일에 `TBofDLBook-Dijkstra`가 제작되었습니다.
- 2025년 10월 30일에 `TBofDLBook-Eckert`가 제작되었습니다.
- 2025년 12월 4일에 `TBofDLBook-Floyd`가 제작되었습니다.
- 2026년 2월 19일에 `TBofDLBook-Goodfellow`가 제작되었습니다.
- 2026년 4월 29일에 `TBofDLBook-Hinton`이 제작되었습니다.
- 2026년 5월 25일에 `TBofDLBook-Irwin`이 제작되었습니다.
- 2026년 7월 16일에 `TBofDLBook-Jordan`이 제작되었습니다.
- 2026년 8월 2일에 `TBofDLBook-Knuth`가 제작되었습니다.
- 2026년 10월 19일에 `TBofDLBook-Lovelace`가 제작되었습니다.
- 2026년 12월 5일에 `TBofDLBook-McCarthy`가 제작되었습니다.
- 2027년 1월 16일에 `TBofDLBook-Neumann`이 제작되었습니다.

</div>
