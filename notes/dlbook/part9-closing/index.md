---
title: "9부 마무리"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# 9부 마무리 {#top}

[9부](../index.md#part9)는 다섯 장에 걸쳐 하나의 규율을 세웠다. <strong>내가 최적화하고 있는 것과 내가 원하는 것이 다르다는 사실을 잊지 말라.</strong> 이 부의 주제들은 앞의 여덟 부와 다른 자리에 서 있다. 여기서는 목표를 손실 함수로 적을 수 없거나([55장](../ch55/index.md)), 적을 수 있어도 잴 수 없거나([56장](../ch56/index.md)), 잴 수 있어도 배포 뒤에는 못 보는([57장](../ch57/index.md)) 상황을 다뤘다. [53장](../ch53/index.md)과 [54장](../ch54/index.md)은 그 앞에 있다. 목표는 분명한데 <em>자원이 목표를 다시 쓴다.</em>

실패의 목록을 먼저 적는다. <strong>다섯 장에서 같은 형식의 실패를 다섯 번 만났다.</strong> 최적화하기 쉬운 양이 최적화하고 싶은 양을 대신하는 순간, 둘 사이가 벌어지는데 벌어짐이 보이지 않았다. FLOPs가 시간을 대신했고([53.3.6항](../ch53/53-3.md#subsec-53-3-6)), 퍼플렉시티가 능력을 대신했으며([54.1.7항](../ch54/54-1.md#subsec-54-1-7)), 대리 보상이 참 보상을 대신했고([55.8.5항](../ch55/55-8.md#subsec-55-8-5)), 벤치마크 점수가 능력을 대신했으며([56.3.3항](../ch56/56-3.md#subsec-56-3-3)), 신뢰도가 정확도를 대신했다([57.3.3항](../ch57/57-3.md#subsec-57-3-3)). 다섯 자리 모두에서 대리 지표가 참값을 대신했고, 그 가운데 셋(퍼플렉시티, 대리 보상, 신뢰도)에서는 <em>대리 지표가 좋아 보이는 동안 참값이 나빠졌다</em>. 나머지 둘은 줄여도 빨라지지 않은 경우(FLOPs)와 하한일 뿐인 경우(벤치마크 점수)다.

그래서 이 부가 남기는 것은 방법의 목록이 아니라 <strong>대리 지표의 지도</strong>다. 아래 표가 그것이고, 새 지표를 볼 때마다 “이것은 무엇의 대리인가”를 묻는 습관을 만들기 위해 만든 것이다.

이 마무리는 여섯 부분이다. 대리 지표 지도, 오해 일곱, 반드시 손으로 해야 할 계산 다섯, 자기 점검 스무 문항, 미해결 목록, 그리고 다섯 장의 연결 지도다.

## 대리 지표 지도 {#s-1}

이 부의 핵심 산출물이다. 왼쪽에 우리가 원하는 것, 가운데에 실제로 최적화하거나 측정하는 것, 오른쪽에 이 책이 잰 격차를 적었다. <strong>셋째 열의 수가 이 표의 전부다</strong>. 격차가 있다는 말은 누구나 하고, 격차의 크기를 적는 것이 이 부가 한 일이다.

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>원하는 것</strong>

</th><th style="text-align:left">

<strong>대리 지표</strong>

</th><th style="text-align:left">

<strong>잰 격차</strong>

</th><th style="text-align:center">

<strong>근거</strong>

</th></tr>
</thead>
<tbody>
<tr><td colspan="4" style="text-align:left">

<em>자원 — [53](../ch53/index.md)$\cdot$[54장](../ch54/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

실행 시간

</td><td style="text-align:left">

FLOPs

</td><td style="text-align:left">

희소도 90%에서 이상 $10$배 대 실측 $2.33$배 (달성률 23%)

</td><td style="text-align:center">

[54.3.5항](../ch54/54-3.md#subsec-54-3-5)

</td></tr>
<tr><td style="text-align:left">

능력

</td><td style="text-align:left">

퍼플렉시티

</td><td style="text-align:left">

3비트에서 퍼플렉시티 $+11\%$인데 답 정확도 $1.000\to0.883$; 답 위치 퍼플렉시티는 $47$배

</td><td style="text-align:center">

[54.1.6항](../ch54/54-1.md#subsec-54-1-6)

</td></tr>
<tr><td style="text-align:left">

교사의 지식

</td><td style="text-align:left">

증류 이득

</td><td style="text-align:left">

이득의 $37\%$가 레이블 평활만으로 재현됨 (설정마다 다름)

</td><td style="text-align:center">

[54.4.6항](../ch54/54-4.md#subsec-54-4-6)

</td></tr>
<tr><td style="text-align:left">

재현

</td><td style="text-align:left">

시드 고정

</td><td style="text-align:left">

데이터 순서$\cdot$초기화를 완전히 고정해도 축약 순서만으로 파라미터가 갈림

</td><td style="text-align:center">

[53.8.6항](../ch53/53-8.md#subsec-53-8-6)

</td></tr>
<tr><td colspan="4" style="text-align:left">

<em>정렬 — [55장](../ch55/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

참 보상

</td><td style="text-align:left">

학습된 보상 모델

</td><td style="text-align:left">

대리 $0.193\to1.610$ 오르는 동안 참 보상 정점 $+0.359$ 지나 $+0.240$로 하락

</td><td style="text-align:center">

[55.8.5항](../ch55/55-8.md#subsec-55-8-5)

</td></tr>
<tr><td style="text-align:left">

참 보상

</td><td style="text-align:left">

사람 주석

</td><td style="text-align:left">

주석 잡음 $T=8$에서 최종 참 보상 $+0.033$ (잡음 $T=0.2$ 면 $+0.693$)

</td><td style="text-align:center">

[55.3.5항](../ch55/55-3.md#subsec-55-3-5)

</td></tr>
<tr><td style="text-align:left">

능력

</td><td style="text-align:left">

선호 정확도

</td><td style="text-align:left">

선호 정확도가 $5$걸음에 이미 $1.0000$ 인데 $160$걸음에 능력 $0.1967$

</td><td style="text-align:center">

[55.11.5항](../ch55/55-11.md#subsec-55-11-5)

</td></tr>
<tr><td style="text-align:left">

정렬

</td><td style="text-align:left">

KL 제약

</td><td style="text-align:left">

예산을 늘리면 학습$\cdot$추론 모두 정점을 지나 굿하트가 나타남; 제약은 위치를 모른다

</td><td style="text-align:center">

[55.6.6항](../ch55/55-6.md#subsec-55-6-6)

</td></tr>
<tr><td colspan="4" style="text-align:left">

<em>평가 — [56장](../ch56/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

깨끗한 평가

</td><td style="text-align:left">

$n$-그램 중복 탐지

</td><td style="text-align:left">

변형 강도 $0.8$에서 탐지율 $0.000$ 인데 성능 이득의 절반이 남음

</td><td style="text-align:center">

[56.1.5항](../ch56/56-1.md#subsec-56-1-5)

</td></tr>
<tr><td style="text-align:left">

실력

</td><td style="text-align:left">

리더보드 순위

</td><td style="text-align:left">

전부 같은 실력인 방법 $100$개에서 1위가 참값보다 $+0.0254$

</td><td style="text-align:center">

[56.5.6항](../ch56/56-5.md#subsec-56-5-6)

</td></tr>
<tr><td style="text-align:left">

능력

</td><td style="text-align:left">

표준 형식 정확도

</td><td style="text-align:left">

형식 하나로 잰 값 $0.607$, 여섯을 시도하면 $0.917$

</td><td style="text-align:center">

[56.3.5항](../ch56/56-3.md#subsec-56-3-5)

</td></tr>
<tr><td style="text-align:left">

능력

</td><td style="text-align:left">

정답률 평균

</td><td style="text-align:left">

죽은 문항 $100$개를 섞으면 순위상관 $0.959\to0.851$ (IRT는 $0.948$ 유지)

</td><td style="text-align:center">

[56.6.6항](../ch56/56-6.md#subsec-56-6-6)

</td></tr>
<tr><td style="text-align:left">

사람의 선호

</td><td style="text-align:left">

심판 모델 승률

</td><td style="text-align:left">

통제 전 $0.808$, 셋을 다 걸면 $0.392$, 참값 $0.268$

</td><td style="text-align:center">

[56.4.5항](../ch56/56-4.md#subsec-56-4-5)

</td></tr>
<tr><td colspan="4" style="text-align:left">

<em>배포 — [57장](../ch57/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

안전

</td><td style="text-align:left">

레드팀 미발견

</td><td style="text-align:left">

$\lambda=0.001$인 실패는 $M=1000$ 에서도 $37\%$ 확률로 안 나옴

</td><td style="text-align:center">

[57.1.5항](../ch57/57-1.md#subsec-57-1-5)

</td></tr>
<tr><td style="text-align:left">

성능

</td><td style="text-align:left">

평균 신뢰도

</td><td style="text-align:left">

되먹임 열 회차에 신뢰도 $0.759\to0.913$, 정확도는 $0.773\to0.758$

</td><td style="text-align:center">

[57.3.3항](../ch57/57-3.md#subsec-57-3-3)

</td></tr>
<tr><td style="text-align:left">

성능

</td><td style="text-align:left">

입력 분포 거리

</td><td style="text-align:left">

개념 변화에서 AUC$\cdot$MMD가 소수점 넷째 자리까지 불변, 정확도는 $-0.119$

</td><td style="text-align:center">

[57.3.5항](../ch57/57-3.md#subsec-57-3-5)

</td></tr>
<tr><td style="text-align:left">

사고 탐지

</td><td style="text-align:left">

경보 민감도

</td><td style="text-align:left">

가장 민감한 문턱의 놓칠 확률 $0.923$, 중간 문턱은 $0.766$

</td><td style="text-align:center">

[57.3.6항](../ch57/57-3.md#subsec-57-3-6)

</td></tr>
</tbody>
</table>
</div>

표를 세로로 훑으면 두 가지가 보인다.

<strong>첫째, 대리 지표는 대개 값이 싸다.</strong> FLOPs는 종이에서 세고, 퍼플렉시티는 레이블이 필요 없고, 신뢰도는 공짜다. 참값을 재려면 벽시계를 측정하고, 능력 과제를 만들고, 레이블을 사야 한다. <em>대리 지표가 널리 쓰이는 이유는 그것이 좋아서가 아니라 싸기 때문이며</em>, 이 사실을 적어 두면 새 지표를 만났을 때 무엇을 의심할지가 정해진다.

<strong>둘째, 격차는 세게 최적화할 때만 벌어진다.</strong> [55.4.5항](../ch55/55-4.md#subsec-55-4-5)에서 보상 모델의 품질 차이가 $\beta$가 작을 때만 드러났고, [55.8.5항](../ch55/55-8.md#subsec-55-8-5)에서 굿하트 곡선의 하락이 KL 예산을 키울 때 나타났으며, [56.1.5항](../ch56/56-1.md#subsec-56-1-5)에서 낙관 편향이 후보 수와 함께 자랐다. 약하게 최적화하면 대리 지표가 잘 듣는다. <strong>그래서 대리 지표의 실패는 언제나 늦게, 그리고 가장 좋은 성적을 낸 자리에서 나타난다.</strong>

## 오개념 사전 7선 {#s-2}

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:center">

<strong>&#35;</strong>

</th><th style="text-align:left">

<strong>오해</strong>

</th><th style="text-align:left">

<strong>어디를 보라</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:center">

1

</td><td style="text-align:left">

FLOPs를 줄이면 빨라진다

</td><td style="text-align:left">

[53.3.6항](../ch53/53-3.md#subsec-53-3-6), [54.3.5항](../ch54/54-3.md#subsec-54-3-5)

</td></tr>
<tr><td style="text-align:center">

2

</td><td style="text-align:left">

시드를 고정하면 재현된다

</td><td style="text-align:left">

[53.8.6항](../ch53/53-8.md#subsec-53-8-6)

</td></tr>
<tr><td style="text-align:center">

3

</td><td style="text-align:left">

퍼플렉시티가 유지되면 양자화 손상이 없다

</td><td style="text-align:left">

[54.1.7항](../ch54/54-1.md#subsec-54-1-7)

</td></tr>
<tr><td style="text-align:center">

4

</td><td style="text-align:left">

증류는 교사의 “지식”을 전달한다

</td><td style="text-align:left">

[54.4.6항](../ch54/54-4.md#subsec-54-4-6)

</td></tr>
<tr><td style="text-align:center">

5

</td><td style="text-align:left">

KL 제약이 보상 해킹을 막는다

</td><td style="text-align:left">

[55.6.6항](../ch55/55-6.md#subsec-55-6-6)

</td></tr>
<tr><td style="text-align:center">

6

</td><td style="text-align:left">

벤치마크 점수가 높으면 능력이 높다

</td><td style="text-align:left">

[56.3.3항](../ch56/56-3.md#subsec-56-3-3), [56.6.2항](../ch56/56-6.md#subsec-56-6-2)

</td></tr>
<tr><td style="text-align:center">

7

</td><td style="text-align:left">

레드팀에서 못 찾았으면 안전하다

</td><td style="text-align:left">

[57.1.5항](../ch57/57-1.md#subsec-57-1-5)

</td></tr>
</tbody>
</table>
</div>

일곱 오해가 두 무리로 갈린다. 1–4는 <strong>자원과 성능을 잇는 고리</strong>에 대한 오해이고, 5–7은 <strong>보장이 무엇을 뜻하는지</strong>에 대한 오해다. 뒤의 셋은 전부 같은 논리적 형태를 공유한다. <em>전칭 명제를 유한한 관찰로 확정했다고 믿는 것</em>이 그것이다. 5번은 “모든 최적화 경로에서 막는다”, 6번은 “모든 이끌어내기에서 능력이 그만큼이다”, 7번은 “모든 공격에서 안전하다”이며, 셋 다 증명되지 않는 쪽이다.

## 이 부의 계산 다섯 개 {#s-3}

<strong>손으로 해 보지 않으면 이 부를 읽은 것이 아니다.</strong> 다섯 계산 가운데 넷째는 두 장에 걸쳐 있고, 이 부에서 가장 우아한 연결이다.

<ol class="dl-list">
<li>

<strong>연산 강도와 루프라인 판정</strong>([53.3.4항](../ch53/53-3.md#subsec-53-3-4)). $T=\max(\mathrm{FLOPs}/\pi,\ \mathrm{bytes}/\beta)$에서 임계 강도 $I^{*}=\pi/\beta$가 나오고, 커널 하나의 강도를 계산해 계산 한계인지 대역폭 한계인지 판정한다. <em>[3부](../index.md#part3)에서 네 번 미룬 빚을 갚는 계산이다.</em>

</li>
<li>

<strong>최적 체크포인트 주기</strong>([53.9.4항](../ch53/53-9.md#subsec-53-9-4)). 저장 비용과 재계산 비용의 합을 최소화하는 주기. 영의 근사가 $\sqrt{2C/\lambda}$($C$는 저장 비용, $\lambda$는 실패율) 형태로 나오는 자리이며, 규모가 커질수록 실패가 잦아진다는 사실이 식에 들어오는 방식을 보여 준다.

</li>
<li>

<strong>PPO 클리핑 목적함수</strong>([55.5.2항](../ch55/55-5.md#subsec-55-5-2)). $\min(wA,\ \mathrm{clip}(w,1-\epsilon,1+\epsilon)A)$가 왜 그 모양인지($w$는 중요도 비). 그리고 <em>에폭이 1이면 $w\equiv1$이므로 클리핑이 발동할 수 없다</em>는 것까지 확인해야 이 식을 이해한 것이다.

</li>
<li>

<strong>KL 제약 하 최적 정책에서 DPO 손실로</strong>([55.6.1항](../ch55/55-6.md#subsec-55-6-1) $\to$ [55.9.1항](../ch55/55-9.md#subsec-55-9-1)). 앞은 $\mathcal F(\pi)=\operatorname{KL}(\pi\|\pi^{\star})-\log Z_\beta$ 한 줄이 증명의 전부이고, 뒤는 $\log Z_\beta(x)$가 쌍의 차이에서 소거되는 것에서 손실이 나온다. <strong>[9부](../index.md#part9)에서 가장 우아한 연결이다.</strong>

</li>
<li>

<strong>best-of-$n$의 KL</strong>([55.10.2항](../ch55/55-10.md#subsec-55-10-2)). $\operatorname{KL}=\log n-(n-1)/n$. 확률적분변환과 부분적분 두 줄이며, 이 식이 학습과 추론 시간 정렬을 <em>같은 축 위에서</em> 견줄 수 있게 만든다.

</li>
</ol>

다섯에 더해 하나를 덧붙여 둔다. <strong>문항 정보 함수</strong> $I(\theta)=a^2P(1-P)$([56.6.2항](../ch56/56-6.md#subsec-56-6-2))는 세 줄이지만, 이 부에서 “지표가 무엇을 재는가”를 가장 정확하게 말해 주는 세 줄이다. 변별도가 큰 문항도 능력 분포에서 멀면 정보를 주지 않는다는 사실이 이 식 하나에 들어 있다.

## 자기 점검 20문항 {#s-4}

### 유도 6 {#s-5}

<ol class="dl-list">
<li>

위의 다섯 계산.

</li>
<li>

&#91;6.&#93; 브래들리–테리 모델의 최대우도가 볼록임을 보이고, 해가 상수 이동에 대해 불변임을 보여라. 그리고 그 불변성이 왜 <em>정책에 영향을 주지 않는지</em>를 [55.6.1항](../ch55/55-6.md#subsec-55-6-1)과 이어 설명하라([55.4.1항](../ch55/55-4.md#subsec-55-4-1)).

</li>
</ol>

### 계산 6 {#s-6}

<ol class="dl-list">
<li>

메모리 예산. 파라미터 수, 최적화기 상태, 활성, 기울기를 각각 세어 주어진 GPU 수에 맞는 배치 크기를 구하라([53.7.4항](../ch53/53-7.md#subsec-53-7-4)).

</li>
<li>

통신량. 데이터$\cdot$텐서$\cdot$파이프라인 병렬 각각의 단계당 전송 바이트를 세고, 어느 축을 늘릴 때 통신이 먼저 막히는지 판정하라([53.4.2항](../ch53/53-4.md#subsec-53-4-2), [53.4.5항](../ch53/53-4.md#subsec-53-4-5)).

</li>
<li>

KV 캐시 서빙 한계. 문맥 길이와 동시 요청 수에서 캐시 메모리를 계산하고, 주어진 메모리에서 가능한 동시 요청 수를 구하라([54.6.5항](../ch54/54-6.md#subsec-54-6-5)).

</li>
<li>

양자화 오차. 균일 양자화의 최대 오차가 $\Delta/2$ 임을 쓰고, 채널별과 텐서별에서 $\Delta$가 어떻게 달라지는지 이상치가 있는 경우로 계산하라([54.1.5항](../ch54/54-1.md#subsec-54-1-5)).

</li>
<li>

리틀의 법칙. $L=\lambda W$로 처리량$\cdot$지연$\cdot$동시성 셋 중 둘에서 나머지를 구하고, 배치 크기를 키울 때 지연이 어떻게 움직이는지 적어라([54.8.4항](../ch54/54-8.md#subsec-54-8-4)).

</li>
<li>

문항 정보 함수. 주어진 $(a,b)$에서 $I(\theta)$를 계산하고, 최댓값의 위치와 크기를 구하라. 그리고 능력 분포가 $b$에서 멀 때 정보가 얼마나 남는지 계산하라([56.6.5항](../ch56/56-6.md#subsec-56-6-5)).

</li>
</ol>

### 진단 4 {#s-7}

<ol class="dl-list">
<li>

손실 급등. 급등이 데이터 때문인지 수치 때문인지 최적화 때문인지 가르는 절차를 쓰라. 각 가설이 예측하는 서로 다른 관찰을 함께 적어야 한다([53.9.2항](../ch53/53-9.md#subsec-53-9-2)).

</li>
<li>

병목 판정. 주어진 커널이 계산 한계인지 대역폭 한계인지 판정하고, 각 경우에 무엇을 바꿔야 빨라지는지 적어라([53.3.4항](../ch53/53-3.md#subsec-53-3-4)).

</li>
<li>

보상 해킹. 참 보상이 보이지 않는 상태에서 해킹이 일어나고 있음을 의심할 신호 셋을 적고, 각각이 언제 실패하는지 쓰라([55.8.6항](../ch55/55-8.md#subsec-55-8-6)).

</li>
<li>

심판 편향. 심판 모델의 승률에서 위치$\cdot$길이$\cdot$자기 계열 편향의 크기를 각각 분리해 추정하는 실험을 설계하라([56.4.5항](../ch56/56-4.md#subsec-56-4-5)).

</li>
</ol>

### 설계 4 {#s-8}

<ol class="dl-list">
<li>

위협 모델. 응용 하나를 골라 자산$\cdot$상대$\cdot$접근$\cdot$판정 기준의 넷을 채우고, 각 줄에서 평가 항목을 도출하라. <em>제외하기로 한 것</em>도 함께 적어야 한다([57.1.4항](../ch57/57-1.md#subsec-57-1-4)).

</li>
<li>

모델 카드. 자기 프로젝트의 모델 카드를 채우고, 마지막에 “미기재”가 몇 칸인지 세어 첫머리에 적어라([57.2.4항](../ch57/57-2.md#subsec-57-2-4)).

</li>
<li>

감시 대시보드. 여섯 칸 이하로 설계하고 각 칸이 어느 고장을 잡는지, 임곗값을 무엇으로 정했는지를 함께 적어라. 레이블을 쓰는 지표가 하나도 없으면 다시 설계하라([57.3.4항](../ch57/57-3.md#subsec-57-3-4)).

</li>
<li>

공정한 모델 비교 프로토콜. 두 모델을 견주는 절차를 쓰되 이끌어내기 집합$\cdot$탐색 예산$\cdot$시드 수$\cdot$보고할 구간을 모두 정하라([56.3.6항](../ch56/56-3.md#subsec-56-3-6), [56.5.5항](../ch56/56-5.md#subsec-56-5-5)).

</li>
</ol>

## 미해결 목록 {#s-9}

<ul class="dl-list">
<li>

손실 급등의 원인을 사전에 예측할 수 있는가. [53.9절](../ch53/53-9.md)은 사후 진단과 복구만 다뤘다. 어떤 데이터$\cdot$구조$\cdot$학습률 조합이 급등을 낳는지에 대한 예측 이론이 없다.

</li>
<li>

정렬세를 없애면서 정렬할 수 있는가. [55.11.5항](../ch55/55-11.md#subsec-55-11-5)에서 원인이 선호의 <em>내용</em>이 아니라 <em>손실의 형태</em>, 곧 모델이 쓰고 있던 수열의 우도를 끌어내리는 항으로 좁혀졌다(선호를 뒤집어 쓰지 않던 수열을 끌어내리게 하면 능력이 거의 떨어지지 않았다). 그 형태를 바꾸면서 정렬이 되는지는 열려 있다.

</li>
<li>

참 목표를 측정할 수 없을 때 보상 해킹을 탐지하는 방법. [55.8.6항](../ch55/55-8.md#subsec-55-8-6)이 이 질문을 정확히 세웠고 답하지 못했다. 앙상블 분산이 실제 오차와 갖는 상관이 $-0.03$으로 없는 것이나 같았다.

</li>
<li>

오염되지 않은 평가를 지속 가능하게 유지하는 방법. [56.1.7항](../ch56/56-1.md#subsec-56-1-7)의 네 방식 가운데 어느 것도 오염 저항과 재현 가능성을 동시에 주지 못한다. 이것이 교환인지 아직 발견되지 않은 설계가 있는지 알 수 없다.

</li>
<li>

능력의 <em>상한</em>을 측정하는 방법. [정리&nbsp;56.3.1](../ch56/56-3.md#thm-56-3-3-mono)의 비대칭을 해소하는 문제다. <strong>이 부에서 가장 무거운 미해결 항목이며</strong>, [57.1.3항](../ch57/57-1.md#subsec-57-1-3)에서 보았듯 안전 주장 전체가 여기에 걸려 있다.

</li>
</ul>

다섯 항목이 한 방향을 가리킨다. <strong>전부 “없다”를 보이는 문제다.</strong> 급등이 없을 조건, 정렬세가 없는 절차, 해킹이 없다는 확인, 오염이 없다는 보증, 그 이상의 능력이 없다는 증명이 그것이다. [8부](../index.md#part8)의 미해결 목록이 <em>교환의 문제</em>였다면 [9부](../index.md#part9)의 것은 <em>부재의 문제</em>다.

## 다섯 장의 연결 지도 {#s-10}

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>여기서 심은 것</strong>

</th><th style="text-align:left">

<strong>저기서 갚는 곳</strong>

</th><th style="text-align:left">

<strong>무엇이 드러나는가</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

[53.3.6항](../ch53/53-3.md#subsec-53-3-6) FLOPs와 시간

</td><td style="text-align:left">

[54.3.5항](../ch54/54-3.md#subsec-54-3-5) 희소성의 달성률

</td><td style="text-align:left">

[3부](../index.md#part3)에서 네 번 미룬 빚이 여기서 수로 닫힌다

</td></tr>
<tr><td style="text-align:left">

[53.8.5항](../ch53/53-8.md#subsec-53-8-5) 축약 순서

</td><td style="text-align:left">

[56.7.2항](../ch56/56-7.md#subsec-56-7-2) 정상 범위

</td><td style="text-align:left">

비결정성이 재현성 보고의 첫 줄이 된다

</td></tr>
<tr><td style="text-align:left">

[54.1.7항](../ch54/54-1.md#subsec-54-1-7) 퍼플렉시티의 희석

</td><td style="text-align:left">

[56.3.7항](../ch56/56-3.md#subsec-56-3-7) 집계가 감추는 것

</td><td style="text-align:left">

같은 병이 압축과 평가에서 두 번

</td></tr>
<tr><td style="text-align:left">

[55.7.6항](../ch55/55-7.md#subsec-55-7-6) AI 판정자

</td><td style="text-align:left">

[56.4.7항](../ch56/56-4.md#subsec-56-4-7) 심판의 자기 계열

</td><td style="text-align:left">

정렬의 도구가 평가의 도구로, 편향도 함께

</td></tr>
<tr><td style="text-align:left">

[55.8.5항](../ch55/55-8.md#subsec-55-8-5) 굿하트

</td><td style="text-align:left">

[56.1.3항](../ch56/56-1.md#subsec-56-1-3) 커뮤니티 과적합

</td><td style="text-align:left">

개인의 최적화가 분야의 최적화로 규모만 바뀐다

</td></tr>
<tr><td style="text-align:left">

[55.11.6항](../ch55/55-11.md#subsec-55-11-6) 정렬세의 평가

</td><td style="text-align:left">

[56.3.5항](../ch56/56-3.md#subsec-56-3-5) 이끌어내기 격차

</td><td style="text-align:left">

“형식을 바꿔 재라”가 두 장에서 같은 결론

</td></tr>
<tr><td style="text-align:left">

[56.3.3항](../ch56/56-3.md#subsec-56-3-3) 능력의 하한

</td><td style="text-align:left">

[57.1.3항](../ch57/57-1.md#subsec-57-1-3) 안전 주장

</td><td style="text-align:left">

같은 정리가 방향만 뒤집혀 결정적이 된다

</td></tr>
<tr><td style="text-align:left">

[56.7.1항](../ch56/56-7.md#subsec-56-7-1) 여덟 열쇠

</td><td style="text-align:left">

[57.2.2항](../ch57/57-2.md#subsec-57-2-2) 문서의 칸

</td><td style="text-align:left">

체크리스트가 문서 형식으로 번역된다

</td></tr>
<tr><td style="text-align:left">

[49.6절](../ch49/49-6.md) 레이블 없는 추정

</td><td style="text-align:left">

[57.3.1항](../ch57/57-3.md#subsec-57-3-1) 감시 지표

</td><td style="text-align:left">

[8부](../index.md#part8)의 도구가 운영 절차로 조립된다

</td></tr>
<tr><td style="text-align:left">

[55.2.7항](../ch55/55-2.md#subsec-55-2-7) 합성 데이터 회차

</td><td style="text-align:left">

[57.3.3항](../ch57/57-3.md#subsec-57-3-3) 되먹임 루프

</td><td style="text-align:left">

같은 구조가 학습과 배포에서 두 번

</td></tr>
</tbody>
</table>
</div>

일곱째 줄이 이 부에서 가장 단단한 매듭이다. [정리&nbsp;56.3.1](../ch56/56-3.md#thm-56-3-3-mono)는 성능 비교에서 보면 <em>겸손을 요구하는</em> 정리다. 내 모델이 못한다고 결론짓지 말라. 그런데 같은 정리를 안전 평가에서 보면 <em>경보</em>가 된다. 위험한 능력이 없다고 결론지을 수 없다. <strong>같은 수학이 한쪽에서는 과소평가 주의이고 다른 쪽에서는 안전 여유의 근거다.</strong> 이 부의 다섯 장 가운데 두 장이 그 한 문장 위에 서 있다.

마지막 줄도 짚어 둘 만하다. [55.2.7항](../ch55/55-2.md#subsec-55-2-7)에서 모델이 만든 데이터로 다시 학습하면 덮는 조합이 $100$개에서 $43$개로 줄었다. [57.3.3항](../ch57/57-3.md#subsec-57-3-3)에서 배포된 모델이 자기 출력을 먹으면 신뢰도가 $0.759$에서 $0.913$으로 부풀었다. 규모도 상황도 다르지만 구조가 같다. <strong>안에서 보는 지표는 좋아 보인다.</strong>

<div class="dl-box dl-kaobox">
<div class="dl-box-title">9부를 닫는 문장</div>

<strong>모든 지표는 무언가의 대리이며, 대리라는 사실을 적어 두는 것이 그 지표를 쓸 자격이다.</strong><br>  [53장](../ch53/index.md)의 FLOPs에서 [57장](../ch57/index.md)의 신뢰도까지 다섯 장이 각각의 언어로 같은 것을 확인했다. 그리고 이 문장이 지표를 <em>버리라</em>는 말이 아니라는 점이 중요하다. 대리 없이는 아무것도 최적화할 수 없다. 요구되는 것은 대리를 쓰지 않는 것이 아니라, <em>무엇의 대리인지</em>와 <em>어디까지 대리인지</em>를 함께 적는 것이다.

</div>

이것으로 아홉 부가 끝난다. [1부](../index.md#part1)에서 학습을 하나의 문제로 세웠고, [2부](../index.md#part2)에서 신호가 어떻게 흐르는지를 보았으며, [3부](../index.md#part3)에서 구조가 만드는 편향을, [4부](../index.md#part4)에서 표현을, [5부](../index.md#part5)에서 생성을, [6부](../index.md#part6)에서 일반화를, [7부](../index.md#part7)에서 통계물리의 렌즈를, [8부](../index.md#part8)에서 신뢰성을, 그리고 [9부](../index.md#part9)에서 규모와 정렬을 다뤘다.

</div>
