---
title: "50장 불확실성"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">50장</span> 불확실성 {#top}

<span class="dl-lettrine">앞</span>의 네 장은 모델이 언제 틀리는지를 물었다. 이 장은 다른 것을 묻는다. <em>모델이 자기가 틀릴 것을 아는가.</em>

이 장은 [8부](../index.md#part8)에서 개념이 가장 촘촘한 장이고, 학생들이 가장 자주 막히는 자리이기도 하다. 막히는 지점이 대개 정해져 있어서 미리 적어 둔다. <strong>첫째, 두 종류의 불확실성이 왜 다른지가 정의만 읽어서는 와닿지 않는다.</strong> 둘째, 베이지안 방법들이 서로 어떻게 다른지가 이름만으로는 구별되지 않는다. 셋째, 보정$\cdot$적합성 예측$\cdot$선택적 예측이 <em>서로 다른 것을 잰다</em>는 사실이 흐려지기 쉽다. 넷째, 좋은 확률을 얻는 것과 좋은 결정을 내리는 것이 같은 일이 아니다.

그래서 이 장은 원칙 하나를 끝까지 지킨다. <strong>참값을 아는 자리에서만 잰다.</strong> 잡음 $\sigma(x)$를 우리가 정했으므로 우연적 불확실성의 참값을 알고, RBF 기저 위의 베이즈 선형회귀는 사후분포가 정확한 가우시안이므로 인식적 불확실성도 근사 없이 계산된다. 그 위에서 평균장$\cdot$라플라스$\cdot$앙상블$\cdot$드롭아웃이 각각 무엇을 잃는지를 <em>근사끼리가 아니라 정답과</em> 견준다.

순서는 이렇다. 두 불확실성을 가르고([50.1절](./50-1.md)), 원리적으로 옳은 방법과 그 근사들을 보고([50.2절](./50-2.md), [50.3절](./50-3.md)), 실무에서 가장 강한 방법과 가장 흔한 방법을 검사하고([50.4절](./50-4.md), [50.5절](./50-5.md)), 확률의 눈금을 맞추고([50.6절](./50-6.md)), 분포 가정 없는 보장으로 넘어가고([50.7절](./50-7.md)), 답하지 않을 자유를 다루고([50.8절](./50-8.md)), 마지막으로 이 모든 것을 결정에 연결한다([50.9절](./50-9.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">이 장을 관통하는 문장</div>

<strong>불확실성은 하나의 수가 아니라 서로 다른 질문들에 대한 서로 다른 답이며, 그 답들은 서로를 대신하지 못한다.</strong> 어떤 방법이 좋은지는 <em>무엇에 쓸 것인지</em>를 정한 뒤에만 물을 수 있다.

</div>

## 이 장의 지도 {#s-1}

본문에 들어가기 전에 전체를 한 장에 놓는다. 이 표와 그림으로 돌아오면 각 절이 어디에 놓이는지 잃지 않는다.

<figure class="dl-fig dl-fig-wide" id="fig-50-0-map">
<img src="./img/tikz_ch50_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">그림 50.1</span> 불확실성이라는 한 단어가 가리키는 네 가지 물음과 각각을 다루는 절.

</figcaption>
</figure>

<div class="dl-table" id="tab-50-0-master">
<div class="dl-table-cap">

<span class="dl-cap-label">표 50.1</span> 이 장에서 다루는 방법들. 비용은 표준 학습 $1$회를 기준으로 한 배수이고, 측정값은 본문의 노트북에서 온 것이다.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

방법

</th><th style="text-align:left">

무엇을 근사하는가

</th><th style="text-align:left">

학습 비용

</th><th style="text-align:left">

추론 비용

</th><th style="text-align:left">

잡는 것

</th><th style="text-align:left">

놓치는 것

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

평균장 VI

</td><td style="text-align:left">

사후를 대각 가우시안으로

</td><td style="text-align:left">

$1$–$3\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

좌표별 분산

</td><td style="text-align:left">

상관, 다봉성

</td></tr>
<tr><td style="text-align:left">

라플라스

</td><td style="text-align:left">

최빈값 주변 이차 전개

</td><td style="text-align:left">

$1\times{+}H$

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

곡률

</td><td style="text-align:left">

단일 모드만

</td></tr>
<tr><td style="text-align:left">

SWAG

</td><td style="text-align:left">

SGD 궤적의 1$\cdot$&#8203;2차 통계

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

궤적의 폭

</td><td style="text-align:left">

궤적 밖

</td></tr>
<tr><td style="text-align:left">

딥 앙상블

</td><td style="text-align:left">

여러 모드의 혼합

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

서로 다른 해

</td><td style="text-align:left">

사후의 형태

</td></tr>
<tr><td style="text-align:left">

MC 드롭아웃

</td><td style="text-align:left">

잡음 주입의 분산

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

$M\times$

</td><td style="text-align:left">

거의 없음

</td><td style="text-align:left">

데이터 의존성

</td></tr>
<tr><td style="text-align:left">

온도 스케일링

</td><td style="text-align:left">

— (사후 보정)

</td><td style="text-align:left">

$0$

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

확률의 눈금

</td><td style="text-align:left">

순위, 부분군

</td></tr>
<tr><td style="text-align:left">

적합성 예측

</td><td style="text-align:left">

— (분포 무가정)

</td><td style="text-align:left">

$0$

</td><td style="text-align:left">

$1\times$

</td><td style="text-align:left">

주변부 포괄

</td><td style="text-align:left">

조건부 포괄

</td></tr>
</tbody>
</table>
</div>

<figure class="dl-fig dl-fig-wide" id="fig-50-1-5-fig">
<img src="./img/fig_50_1_5.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">그림 50.2</span> (a) $n=800$의 사후 예측 — 회색 띠가 학습 데이터의 구멍이다. (b) 데이터를 늘리면 인식적 성분만 내려가고 우연적 성분은 그대로다. (c) 로그–로그 기울기가 이론값 $-1$에 가깝다. (d) 분류에서도 같은 모양.

</figcaption>
</figure>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[50.1 인식적 불확실성과 우연적 불확실성](./50-1.md)

<ul>
<li>

[50.1.1 전체 예측 엔트로피의 두 성분 분해](./50-1.md#subsec-50-1-1)

</li>
<li>

[50.1.2 데이터를 늘릴 때 줄어드는 쪽과 줄지 않는 쪽](./50-1.md#subsec-50-1-2)

</li>
<li>

[50.1.3 베이즈 위험이 우연적 불확실성의 하한임을 확인](./50-1.md#subsec-50-1-3)

</li>
<li>

[50.1.4 혼합 가우시안에서 두 성분의 계산](./50-1.md#subsec-50-1-4)

</li>
<li>

[50.1.5 데이터 수를 늘리며 두 성분의 변화를 측정](./50-1.md#subsec-50-1-5)

</li>
<li>

[50.1.6 모델과 표현에 의존하는 구분](./50-1.md#subsec-50-1-6)

</li>
<li>

[50.1.7 특정 정보 이론적 정의에 기반한 하나의 분해](./50-1.md#subsec-50-1-7)

</li>
</ul>
</li>
<li>

[50.2 베이지안 신경망과 변분 근사](./50-2.md)

<ul>
<li>

[50.2.1 정식화와 사후분포의 다루기 어려움](./50-2.md#subsec-50-2-1)

</li>
<li>

[50.2.2 평균장 변분 근사와 파라미터 간 상관의 상실](./50-2.md#subsec-50-2-2)

</li>
<li>

[50.2.3 가중치 공간 사전분포의 함수 공간 해석 문제](./50-2.md#subsec-50-2-3)

</li>
<li>

[50.2.4 1층 망에서 가중치 사전이 유도하는 함수 사전 계산](./50-2.md#subsec-50-2-4)

</li>
<li>

[50.2.5 평균장 근사와 정확한 표본화의 비교](./50-2.md#subsec-50-2-5)

</li>
<li>

[50.2.6 온도를 낮춰야 성능이 좋아진다는 관찰](./50-2.md#subsec-50-2-6)

</li>
<li>

[50.2.7 계산 비용과 이득의 균형](./50-2.md#subsec-50-2-7)

</li>
</ul>
</li>
<li>

[50.3 라플라스 근사와 SWAG](./50-3.md)

<ul>
<li>

[50.3.1 최댓값 주변 이차 전개와 정밀도 행렬로서의 헤시안](./50-3.md#subsec-50-3-1)

</li>
<li>

[50.3.2 헤시안 근사와 사후 예측의 선형화](./50-3.md#subsec-50-3-2)

</li>
<li>

[50.3.3 궤적 통계로 사후를 근사하는 저비용 방법](./50-3.md#subsec-50-3-3)

</li>
<li>

[50.3.4 선형 회귀에서 근사가 정확함을 확인](./50-3.md#subsec-50-3-4)

</li>
<li>

[50.3.5 사후학습으로 적용해 보정 개선을 측정](./50-3.md#subsec-50-3-5)

</li>
<li>

[50.3.6 단일 모드만 잡아 불확실성을 과소 추정하는 문제](./50-3.md#subsec-50-3-6)

</li>
<li>

[50.3.7 같은 헤시안을 세 목적으로 쓰는 자리들](./50-3.md#subsec-50-3-7)

</li>
</ul>
</li>
<li>

[50.4 딥 앙상블이 강한 이유](./50-4.md)

<ul>
<li>

[50.4.1 분산 감소 효과와 그것을 넘어서는 모드 탐색](./50-4.md#subsec-50-4-1)

</li>
<li>

[50.4.2 베이지안 관점으로 읽을 수 있는가에 대한 논쟁](./50-4.md#subsec-50-4-2)

</li>
<li>

[50.4.3 앙상블 크기와 개별 모델 크기의 교환](./50-4.md#subsec-50-4-3)

</li>
<li>

[50.4.4 앙상블 크기에 따른 분산 감소 계산](./50-4.md#subsec-50-4-4)

</li>
<li>

[50.4.5 같은 총 파라미터 예산에서 큰 모델 하나와의 비교](./50-4.md#subsec-50-4-5)

</li>
<li>

[50.4.6 같은 초기화에서 출발할 때 줄어드는 이득](./50-4.md#subsec-50-4-6)

</li>
<li>

[50.4.7 추론 비용과 증류로 회수할 때 잃는 것](./50-4.md#subsec-50-4-7)

</li>
</ul>
</li>
<li>

[50.5 MC 드롭아웃의 실체](./50-5.md)

<ul>
<li>

[50.5.1 사후 폭이 데이터가 아니라 비율로 결정된다는 실증](./50-5.md#subsec-50-5-1)

</li>
<li>

[50.5.2 다른 방법들과 견준 실제 벤치마크에서의 위치](./50-5.md#subsec-50-5-2)

</li>
<li>

[50.5.3 비용과 구현 편의라는 존속 이유](./50-5.md#subsec-50-5-3)

</li>
<li>

[50.5.4 비율과 예측 분산의 관계 계산](./50-5.md#subsec-50-5-4)

</li>
<li>

[50.5.5 데이터를 늘려도 인식적 불확실성이 줄지 않는 것 확인](./50-5.md#subsec-50-5-5)

</li>
<li>

[50.5.6 불확실성 방법을 비교할 때 계산 예산을 맞추기](./50-5.md#subsec-50-5-6)

</li>
<li>

[50.5.7 포워드 패스 횟수에 따른 추정 분산의 병기](./50-5.md#subsec-50-5-7)

</li>
</ul>
</li>
<li>

[50.6 보정과 온도 스케일링](./50-6.md)

<ul>
<li>

[50.6.1 보정의 정의와 ECE의 계산, 그리고 ECE 자체의 문제](./50-6.md#subsec-50-6-1)

</li>
<li>

[50.6.2 온도 스케일링의 유도와 정확도를 바꾸지 않음의 증명](./50-6.md#subsec-50-6-2)

</li>
<li>

[50.6.3 적정 채점 규칙과의 관계 — 보정과 예리함의 분해](./50-6.md#subsec-50-6-3)

</li>
<li>

[50.6.4 구간 수를 바꾸면 값이 달라지는 것을 계산](./50-6.md#subsec-50-6-4)

</li>
<li>

[50.6.5 온도를 적합하고 신뢰도 다이어그램을 그리기](./50-6.md#subsec-50-6-5)

</li>
<li>

[50.6.6 전체가 보정되어도 부분군에서는 아닐 수 있음](./50-6.md#subsec-50-6-6)

</li>
<li>

[50.6.7 분포가 바뀌면 보정이 깨진다는 순환](./50-6.md#subsec-50-6-7)

</li>
</ul>
</li>
<li>

[50.7 적합성 예측](./50-7.md)

<ul>
<li>

[50.7.1 분할 적합성 예측과 주변부 포괄 보장의 증명](./50-7.md#subsec-50-7-1)

</li>
<li>

[50.7.2 부적합 점수의 선택이 집합 크기와 조건부 성질을 정한다](./50-7.md#subsec-50-7-2)

</li>
<li>

[50.7.3 조건부 포괄의 불가능성과 근사적 대안](./50-7.md#subsec-50-7-3)

</li>
<li>

[50.7.4 유한 표본 보장의 정확한 형태를 유도](./50-7.md#subsec-50-7-4)

</li>
<li>

[50.7.5 예측 집합을 만들고 포괄률을 검증](./50-7.md#subsec-50-7-5)

</li>
<li>

[50.7.6 주변부 보장은 개별 예측에 대한 보장이 아니다](./50-7.md#subsec-50-7-6)

</li>
<li>

[50.7.7 교환 가능성이 깨지면 보장이 사라진다](./50-7.md#subsec-50-7-7)

</li>
</ul>
</li>
<li>

[50.8 선택적 예측과 위험–포괄 곡선](./50-8.md)

<ul>
<li>

[50.8.1 거부 옵션이 있는 분류의 정식화와 최적 거부 규칙](./50-8.md#subsec-50-8-1)

</li>
<li>

[50.8.2 위험–포괄 곡선과 AURC, 그리고 그것이 보정과 다른 것을 잰다](./50-8.md#subsec-50-8-2)

</li>
<li>

[50.8.3 학습에 통합하기와 사후 임계값의 비교](./50-8.md#subsec-50-8-3)

</li>
<li>

[50.8.4 두 클래스 문제에서 거부 임계값을 비용 행렬에서 유도](./50-8.md#subsec-50-8-4)

</li>
<li>

[50.8.5 여러 불확실성 지표로 위험–포괄 곡선을 비교](./50-8.md#subsec-50-8-5)

</li>
<li>

[50.8.6 거부율이 높으면 남은 표본의 분포가 바뀐다](./50-8.md#subsec-50-8-6)

</li>
<li>

[50.8.7 누가 거부된 표본을 처리하는가](./50-8.md#subsec-50-8-7)

</li>
</ul>
</li>
<li>

[50.9 불확실성을 의사결정에 연결하기](./50-9.md)

<ul>
<li>

[50.9.1 기대 효용 최대화 틀에서 불확실성의 역할](./50-9.md#subsec-50-9-1)

</li>
<li>

[50.9.2 비용이 비대칭인 결정에서 보정된 확률이 왜 필수인가](./50-9.md#subsec-50-9-2)

</li>
<li>

[50.9.3 능동 학습과 인간 개입, 그리고 순차 결정으로의 연결](./50-9.md#subsec-50-9-3)

</li>
<li>

[50.9.4 비용 행렬이 주어졌을 때 최적 결정 규칙을 유도](./50-9.md#subsec-50-9-4)

</li>
<li>

[50.9.5 보정 전후로 기대 비용이 달라지는 것을 측정](./50-9.md#subsec-50-9-5)

</li>
<li>

[50.9.6 불확실성 추정이 좋아도 의사결정 규칙이 틀리면 소용없다](./50-9.md#subsec-50-9-6)

</li>
<li>

[50.9.7 해석과 강건성과 불확실성을 하나로 묶는 관점](./50-9.md#subsec-50-9-7)

</li>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[MC 드롭아웃](./50-5.md#idx-7)

</li>
<li>

[SWAG](./50-3.md#idx-4)

</li>
<li>

[교환 가능성](./50-7.md#idx-11)

</li>
<li>

[기대 보정 오차](./50-6.md#idx-8)

</li>
<li>

[딥 앙상블](./50-4.md#idx-5)

</li>
<li>

[부적합 점수](./50-7.md#idx-12)

</li>
<li>

[분할 적합성 예측](./50-7.md#idx-10)

</li>
<li>

[선택적 예측기](./50-8.md#idx-13)

</li>
<li>

[오차–다양성 분해](./50-4.md#idx-6)

</li>
<li>

[온도 스케일링](./50-6.md#idx-9)

</li>
<li>

[우연적 불확실성](./50-1.md#idx-1)

</li>
<li>

[위험–포괄 곡선](./50-8.md#idx-15)

</li>
<li>

[인식적 불확실성](./50-1.md#idx-2)

</li>
<li>

[차가운 사후](./50-2.md#idx-3)

</li>
<li>

[차우의 거부 규칙](./50-8.md#idx-14)

</li>
</ul>

</div>
