---
title: "44장 무작위 행렬"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">44장</span> 무작위 행렬 {#top}

<span class="dl-lettrine">딥</span>러닝은 큰 행렬을 다루는 일이다. 가중치가 행렬이고, 데이터의 공분산이 행렬이고, 손실의 곡률이 행렬이다. 그리고 이 행렬들은 거의 언제나 <strong>무작위로 시작한다.</strong> 그러므로 물어야 할 질문이 하나 생긴다. <em>아무것도 배우지 않은 행렬의 스펙트럼은 어떻게 생겼는가?</em>

이 장의 답은 놀랍도록 구체적이다. <strong>성분의 분포를 몰라도 스펙트럼의 모양을 정확히 안다.</strong> 평균이 0 이면 분산과 종횡비만으로 곡선이 하나로 정해지고, 성분이 가우시안이든 $\pm1$이든 희소하든 같은 곡선이 나온다. 그것이 무작위 행렬 이론의 보편성이며, 이 장이 다루는 것이다.

이 사실이 실용적인 이유는 하나다. <strong>정확한 귀무 모델이 생긴다.</strong> 학습된 가중치의 스펙트럼에서 이 곡선을 빼면 남는 것이 신호다. 헤시안의 스펙트럼에서 이 곡선을 빼면 남는 것이 구조다. [7부](../index.md#part7)의 다른 장들이 유비의 등급을 다투는 동안, 이 장은 <strong>계산이 곧바로 도구가 되는 자리</strong>를 다룬다.

동시에 이 장은 [7부](../index.md#part7)에서 가장 조심해야 할 자리이기도 하다. 스펙트럼 지표는 재기 쉽고 그럴듯하게 보인다. 그래서 <em>검증하지 않은 지표</em>가 문헌에 쌓여 있다. 이 장은 지표를 소개하는 데서 멈추지 않고 <strong>그 지표를 어떻게 반증할 것인가</strong>를 함께 세운다. [44.3.6항](./44-3.md#subsec-44-3-6)이 그 절차의 첫 적용 자리이고 [45.4절](../ch45/45-4.md)이 그것을 일반 도구로 만든다.

순서는 이렇다. 두 개의 기본 법칙인 직사각 행렬의 마르첸코–파스투르([44.1절](./44-1.md))와 대칭 행렬의 반원([44.2절](./44-2.md))을 세우고, 뒤의 절에서 그것을 세 곳에 쓴다. 가중치 행렬([44.3절](./44-3.md)), 헤시안([44.4절](./44-4.md)), 그리고 층을 지나는 야코비안([44.5절](./44-5.md))이다.

<div class="dl-table" id="tab-44-1-3-dict">
<div class="dl-table-cap">

<span class="dl-cap-label">표 44.1</span> 이 장의 대응표. 무작위 행렬 이론이 딥러닝의 어느 대상에 어떤 등급으로 적용되는가.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>무작위 행렬 쪽</strong>

</th><th style="text-align:left">

<strong>딥러닝 쪽</strong>

</th><th style="text-align:left">

<strong>등급</strong>

</th><th style="text-align:left">

<strong>이 책의 자리</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

MP 벌크

</td><td style="text-align:left">

초기화 가중치의 스펙트럼

</td><td style="text-align:left">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[44.3.1항](./44-3.md#subsec-44-3-1)

</td></tr>
<tr><td style="text-align:left">

스파이크 모델

</td><td style="text-align:left">

학습이 만든 이상치

</td><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[44.3.1항](./44-3.md#subsec-44-3-1)

</td></tr>
<tr><td style="text-align:left">

반원 법칙

</td><td style="text-align:left">

대칭 무작위 행렬

</td><td style="text-align:left">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[44.2.1항](./44-2.md#subsec-44-2-1)

</td></tr>
<tr><td style="text-align:left">

자유 곱

</td><td style="text-align:left">

층을 쌓는 것

</td><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[44.5.1항](./44-5.md#subsec-44-5-1)

</td></tr>
<tr><td style="text-align:left">

무거운 꼬리

</td><td style="text-align:left">

암묵적 정칙화

</td><td style="text-align:left">

<span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span>

</td><td style="text-align:left">

[44.3.7항](./44-3.md#subsec-44-3-7)

</td></tr>
<tr><td style="text-align:left">

가우스–뉴턴 계수

</td><td style="text-align:left">

헤시안의 0 벌크

</td><td style="text-align:left">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[44.4.1항](./44-4.md#subsec-44-4-1)

</td></tr>
</tbody>
</table>
</div>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[44.1 마르첸코–파스투르 법칙](./44-1.md)

<ul>
<li>

[44.1.1 정의와 진술, 그리고 종횡비의 역할](./44-1.md#subsec-44-1-1)

</li>
<li>

[44.1.2 스틸체스 변환과 자기무모순 방정식에 의한 유도 개요](./44-1.md#subsec-44-1-2)

</li>
<li>

[44.1.3 신호가 없을 때의 기준선이라는 용도](./44-1.md#subsec-44-1-3)

</li>
<li>

[44.1.4 특정 종횡비에서 분포가 발산하는 것의 확인](./44-1.md#subsec-44-1-4)

</li>
<li>

[44.1.5 무작위 행렬 스펙트럼과 이론 곡선의 중첩](./44-1.md#subsec-44-1-5)

</li>
<li>

[44.1.6 귀무 모델로 쓰는 법](./44-1.md#subsec-44-1-6)

</li>
<li>

[44.1.7 독립 동일 분포 가정이 깨질 때의 일반화 형태](./44-1.md#subsec-44-1-7)

</li>
</ul>
</li>
<li>

[44.2 반원 법칙과 스펙트럼 밀도](./44-2.md)

<ul>
<li>

[44.2.1 반원 법칙의 진술과 성립 조건](./44-2.md#subsec-44-2-1)

</li>
<li>

[44.2.2 자유 독립과 자유 합성곱의 최소 개념](./44-2.md#subsec-44-2-2)

</li>
<li>

[44.2.3 대칭 행렬과 직사각 행렬에 대응하는 두 법칙의 관계](./44-2.md#subsec-44-2-3)

</li>
<li>

[44.2.4 작은 무작위 대칭 행렬의 고윳값 분포 직접 계산](./44-2.md#subsec-44-2-4)

</li>
<li>

[44.2.5 크기를 키우며 수렴하는 것과 그 속도의 관찰](./44-2.md#subsec-44-2-5)

</li>
<li>

[44.2.6 실무 행렬 크기에서 큰 유한 크기 보정](./44-2.md#subsec-44-2-6)

</li>
<li>

[44.2.7 벌크와 다른 이론이 필요한 극단 고윳값](./44-2.md#subsec-44-2-7)

</li>
</ul>
</li>
<li>

[44.3 가중치 행렬 스펙트럼으로 학습 상태 진단하기](./44-3.md)

<ul>
<li>

[44.3.1 학습된 스펙트럼이 이론 곡선에서 벗어나는 양상](./44-3.md#subsec-44-3-1)

</li>
<li>

[44.3.2 멱법칙 지수를 진단 지표로 쓰는 방법과 그 검증 절차](./44-3.md#subsec-44-3-2)

</li>
<li>

[44.3.3 층별 스펙트럼 비교로 과소$\cdot$과대 학습된 층 찾기](./44-3.md#subsec-44-3-3)

</li>
<li>

[44.3.4 벌크의 예상 폭으로 이상치 판정 기준 세우기](./44-3.md#subsec-44-3-4)

</li>
<li>

[44.3.5 학습 진행에 따른 층별 스펙트럼의 추적](./44-3.md#subsec-44-3-5)

</li>
<li>

[44.3.6 멱법칙 적합의 신뢰성 검증을 반드시 거치기](./44-3.md#subsec-44-3-6)

</li>
<li>

[44.3.7 상관은 보고되었으나 인과는 미확립이라는 점](./44-3.md#subsec-44-3-7)

</li>
</ul>
</li>
<li>

[44.4 헤시안 스펙트럼](./44-4.md)

<ul>
<li>

[44.4.1 벌크와 이상치의 구조, 그리고 그 기원](./44-4.md#subsec-44-4-1)

</li>
<li>

[44.4.2 이상치가 클래스 구조를 반영한다는 연결](./44-4.md#subsec-44-4-2)

</li>
<li>

[44.4.3 음의 고윳값 비율의 학습 단계별 변화](./44-4.md#subsec-44-4-3)

</li>
<li>

[44.4.4 이상치 개수의 상한을 클래스 수와 표본 수로 계산](./44-4.md#subsec-44-4-4)

</li>
<li>

[44.4.5 스펙트럼 양 끝의 추정과 벌크 폭 측정](./44-4.md#subsec-44-4-5)

</li>
<li>

[44.4.6 전체 헤시안이 계산 불가능하다는 데서 오는 추정 편향](./44-4.md#subsec-44-4-6)

</li>
<li>

[44.4.7 파라미터화에 의존하는 스펙트럼과 직접 비교의 금지](./44-4.md#subsec-44-4-7)

</li>
</ul>
</li>
<li>

[44.5 무작위 행렬로 본 초기화와 등거리성](./44-5.md)

<ul>
<li>

[44.5.1 곱 행렬의 스펙트럼이 층을 지나며 넓어지는 것](./44-5.md#subsec-44-5-1)

</li>
<li>

[44.5.2 직교 초기화의 등거리성을 스펙트럼 언어로 재확인](./44-5.md#subsec-44-5-2)

</li>
<li>

[44.5.3 특정 조합에서 등거리성이 불가능한 것의 스펙트럼적 근거](./44-5.md#subsec-44-5-3)

</li>
<li>

[44.5.4 두 무작위 행렬 곱의 특잇값 분포 소규모 계산](./44-5.md#subsec-44-5-4)

</li>
<li>

[44.5.5 층수별 야코비안 스펙트럼을 초기화별로 비교](./44-5.md#subsec-44-5-5)

</li>
<li>

[44.5.6 무한 폭$\cdot$독립 가정과 유한 폭 보정의 크기](./44-5.md#subsec-44-5-6)

</li>
<li>

[44.5.7 학습 중 층 간 독립성이 깨지면 적용되지 않는다는 점](./44-5.md#subsec-44-5-7)

</li>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[가우스–뉴턴 행렬](./44-4.md#idx-5)

</li>
<li>

[마르첸코–파스투르 법칙](./44-1.md#idx-2)

</li>
<li>

[마르첸코–파스투르 분포](./44-1.md#idx-1)

</li>
<li>

[위그너 반원 법칙](./44-2.md#idx-3)

</li>
<li>

[자유 독립](./44-2.md#idx-4)

</li>
</ul>

</div>
