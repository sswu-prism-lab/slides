---
title: "51장 공정성과 편향"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">51장</span> 공정성과 편향 {#top}

<span class="dl-lettrine">이</span> 장은 이 책에서 유일하게 <strong>기술이 답할 수 없는 물음</strong>을 정면으로 다룬다. 앞의 다섯 장은 “무엇이 참인가”를 물었다. 여기서는 “무엇이 옳은가”가 섞여 들어오고, 그 둘을 뒤섞는 순간 논의가 무너진다.

그래서 이 장은 규율 하나를 끝까지 지킨다. <strong>기술적 사실과 규범적 판단을 문단 단위로 분리한다.</strong> 어떤 지표가 무엇을 뜻하는지, 어떤 지표들이 동시에 성립할 수 없는지, 어떤 개입이 무엇을 바꾸는지는 계산으로 답한다. <em>어느 지표를 골라야 하는가</em>는 계산으로 답하지 않는다. 그리고 이 장은 그 물음에 답하지 않는다.

측정의 원칙은 [50장](../ch50/index.md)과 같다. <strong>참값을 아는 자리에서만 잰다.</strong> 데이터를 우리가 만들므로 참 자격 $U$를 알고, 관측 레이블 $Y$가 $U$에서 어떻게 어긋났는지 알고, 참 사후확률 $P(Y=1\mid x,a)$를 해석적으로 안다. 그 위에서 “지표가 갈리는 것”이 모델의 결함인지 문제 설정의 성질인지 가른다.

순서는 이렇다. 지표를 정의하고([51.1절](./51-1.md)), 그것들이 동시에 성립할 수 없음을 증명하고([51.2절](./51-2.md)), 편향이 어디서 들어오는지 추적하고([51.3절](./51-3.md)), 완화 기법을 세 단계로 나누고([51.4절](./51-4.md)), 최악 집단을 다루고([51.5절](./51-5.md)), 마지막으로 공정성이 다른 목표와 부딪히는 자리를 본다([51.6절](./51-6.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">이 장을 관통하는 문장</div>

<strong>공정성은 하나의 성질이 아니라 서로 배타적인 여러 요구이며, 어느 것을 고를지는 기술이 아니라 정책이 정한다.</strong> 이 장이 제공하는 것은 그 선택의 <em>대가를 정확히 재는 도구</em>이지 선택 자체가 아니다.

</div>

## 이 장의 지도 {#s-1}

<figure class="dl-fig dl-fig-wide" id="fig-51-0-map">
<img src="./img/tikz_ch51_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">그림 51.1</span> 공정성이라는 한 단어가 가리키는 네 가지 물음과 각각을 다루는 절.

</figcaption>
</figure>

<div class="dl-table" id="tab-51-0-master">
<div class="dl-table-cap">

<span class="dl-cap-label">표 51.1</span> 이 장에서 다루는 세 계열. 측정값은 본문의 노트북에서 온 것이다.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

계열

</th><th style="text-align:left">

조건

</th><th style="text-align:left">

다른 이름

</th><th style="text-align:left">

이 장의 실측

</th><th style="text-align:left">

무엇을 전제하나

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

독립

</td><td style="text-align:left">

$\hat Y\perp A$

</td><td style="text-align:left">

인구통계학적 동등

</td><td style="text-align:left">

$0.2772$

</td><td style="text-align:left">

기저율 차이는 부당하다

</td></tr>
<tr><td style="text-align:left">

분리

</td><td style="text-align:left">

$\hat Y\perp A\mid Y$

</td><td style="text-align:left">

승산 균등$\cdot$기회 균등

</td><td style="text-align:left">

$0.0089$

</td><td style="text-align:left">

레이블 $Y$는 정당하다

</td></tr>
<tr><td style="text-align:left">

충분

</td><td style="text-align:left">

$Y\perp A\mid\hat Y$

</td><td style="text-align:left">

예측값 동등$\cdot$보정

</td><td style="text-align:left">

$0.0584$

</td><td style="text-align:left">

점수의 뜻이 집단 무관해야

</td></tr>
<tr><td style="text-align:left">

개인

</td><td style="text-align:left">

$|f(x)-f(x')|\leq L\,d(x,x')$

</td><td style="text-align:left">

립시츠 공정성

</td><td style="text-align:left">

척도에 딸림

</td><td style="text-align:left">

유사성 척도가 주어진다

</td></tr>
</tbody>
</table>
</div>

<figure class="dl-fig dl-fig-wide" id="fig-51-1-5-fig">
<img src="./img/fig_51_1_5.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">그림 51.2</span> (a) 같은 모델의 네 통계량이 집단마다 다르다. (b) 어떤 공통 문턱에서도 세 위반량이 함께 $0$이 되지 않는다. (c) 충분성은 평균으로는 거의 성립한다(구간별로는 최대 $0.2102$까지 벌어진다). (d) 무엇을 $0$으로 만들 것인가 — 그 선택이 나머지를 정한다.

</figcaption>
</figure>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[51.1 무엇을 공정이라 부를 것인가](./51-1.md)

<ul>
<li>

[51.1.1 세 계열의 정확한 정의](./51-1.md#subsec-51-1-1)

</li>
<li>

[51.1.2 각 지표가 전제하는 규범적 입장](./51-1.md#subsec-51-1-2)

</li>
<li>

[51.1.3 개인 공정성과 그것이 요구하는 유사성 척도](./51-1.md#subsec-51-1-3)

</li>
<li>

[51.1.4 혼동 행렬에서 각 지표를 계산](./51-1.md#subsec-51-1-4)

</li>
<li>

[51.1.5 같은 모델을 세 지표로 평가하면 판정이 갈린다](./51-1.md#subsec-51-1-5)

</li>
<li>

[51.1.6 보호 속성의 정의 자체가 사회적 구성물이라는 점](./51-1.md#subsec-51-1-6)

</li>
<li>

[51.1.7 이 장이 제공하는 것과 제공하지 않는 것](./51-1.md#subsec-51-1-7)

</li>
</ul>
</li>
<li>

[51.2 상충 불가능성 정리](./51-2.md)

<ul>
<li>

[51.2.1 정리의 진술과 증명](./51-2.md#subsec-51-2-1)

</li>
<li>

[51.2.2 예외 조건](./51-2.md#subsec-51-2-2)

</li>
<li>

[51.2.3 선택이 불가피하다는 실무적 함의](./51-2.md#subsec-51-2-3)

</li>
<li>

[51.2.4 기저율이 다를 때 정리를 직접 확인](./51-2.md#subsec-51-2-4)

</li>
<li>

[51.2.5 기저율 차이를 훑으며 수치로 확인](./51-2.md#subsec-51-2-5)

</li>
<li>

[51.2.6 정리는 완화 기법의 실패가 아니다](./51-2.md#subsec-51-2-6)

</li>
<li>

[51.2.7 재범 예측 논쟁의 구조](./51-2.md#subsec-51-2-7)

</li>
</ul>
</li>
<li>

[51.3 편향의 원천 추적](./51-3.md)

<ul>
<li>

[51.3.1 원천의 분류](./51-3.md#subsec-51-3-1)

</li>
<li>

[51.3.2 어느 단계에서 개입 가능한가](./51-3.md#subsec-51-3-2)

</li>
<li>

[51.3.3 레이블 자체가 편향된 경우](./51-3.md#subsec-51-3-3)

</li>
<li>

[51.3.4 지표의 움직임에서 원천을 특정하는 순서](./51-3.md#subsec-51-3-4)

</li>
<li>

[51.3.5 각 원천을 주입해 하류 지표를 분리 측정](./51-3.md#subsec-51-3-5)

</li>
<li>

[51.3.6 모델을 고쳐 데이터의 편향을 고칠 수 없다는 것](./51-3.md#subsec-51-3-6)

</li>
<li>

[51.3.7 편향 측정이 보호 속성 수집을 요구한다는 긴장](./51-3.md#subsec-51-3-7)

</li>
</ul>
</li>
<li>

[51.4 완화 기법의 세 단계](./51-4.md)

<ul>
<li>

[51.4.1 세 단계의 정의와 요구되는 접근 권한](./51-4.md#subsec-51-4-1)

</li>
<li>

[51.4.2 후처리의 최적성](./51-4.md#subsec-51-4-2)

</li>
<li>

[51.4.3 각 단계의 실무적 제약](./51-4.md#subsec-51-4-3)

</li>
<li>

[51.4.4 집단별 문턱으로 기회 균등을 달성하는 방법](./51-4.md#subsec-51-4-4)

</li>
<li>

[51.4.5 세 단계를 적용해 공정성–정확도 곡선을 그리기](./51-4.md#subsec-51-4-5)

</li>
<li>

[51.4.6 집단별 문턱이 금지된 관할이 있다는 것](./51-4.md#subsec-51-4-6)

</li>
<li>

[51.4.7 한 지표를 완화하면 다른 지표가 나빠진다](./51-4.md#subsec-51-4-7)

</li>
</ul>
</li>
<li>

[51.5 부분군 성능과 최악 집단 최적화](./51-5.md)

<ul>
<li>

[51.5.1 그룹 DRO의 정식화](./51-5.md#subsec-51-5-1)

</li>
<li>

[51.5.2 집단이 주어지지 않을 때](./51-5.md#subsec-51-5-2)

</li>
<li>

[51.5.3 지름길 학습과 같은 문제라는 것](./51-5.md#subsec-51-5-3)

</li>
<li>

[51.5.4 목적함수가 최소최대 문제임을 확인](./51-5.md#subsec-51-5-4)

</li>
<li>

[51.5.5 ERM과 그룹 DRO의 최악 집단 성능 비교](./51-5.md#subsec-51-5-5)

</li>
<li>

[51.5.6 최악 집단 최적화는 평균을 희생한다](./51-5.md#subsec-51-5-6)

</li>
<li>

[51.5.7 집단을 어떻게 쪼개느냐가 결론을 정한다](./51-5.md#subsec-51-5-7)

</li>
</ul>
</li>
<li>

[51.6 공정성과 다른 목표의 충돌](./51-6.md)

<ul>
<li>

[51.6.1 세 축의 교환](./51-6.md#subsec-51-6-1)

</li>
<li>

[51.6.2 DP가 소수 집단 성능을 불균등하게 떨어뜨린다](./51-6.md#subsec-51-6-2)

</li>
<li>

[51.6.3 인과적 공정성 — 어느 경로가 차별인가](./51-6.md#subsec-51-6-3)

</li>
<li>

[51.6.4 세 목표의 교환을 정량화하는 실험 설계](./51-6.md#subsec-51-6-4)

</li>
<li>

[51.6.5 세 지표를 함께 재는 대시보드](./51-6.md#subsec-51-6-5)

</li>
<li>

[51.6.6 기술적 교환을 정리한다고 규범적 선택이 결정되지 않는다](./51-6.md#subsec-51-6-6)

</li>
<li>

[51.6.7 문서화가 최소 요건이라는 것](./51-6.md#subsec-51-6-7)

</li>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[개인 공정성](./51-1.md#idx-3)

</li>
<li>

[그룹 DRO](./51-5.md#idx-12)

</li>
<li>

[기저율](./51-1.md#idx-4)

</li>
<li>

[기회 균등](./51-3.md#idx-9)

</li>
<li>

[립시츠 공정성](./51-1.md#idx-2)

</li>
<li>

[보호 속성](./51-1.md#idx-1)

</li>
<li>

[상충 불가능성](./51-2.md#idx-8)

</li>
<li>

[숄데초바 항등식](./51-2.md#idx-5)

</li>
<li>

[승산 균등](./51-2.md#idx-7)

</li>
<li>

[예측값 동등](./51-2.md#idx-6)

</li>
<li>

[인과적 공정성](./51-6.md#idx-14)

</li>
<li>

[적대적 제거](./51-4.md#idx-10)

</li>
<li>

[집단별 문턱](./51-4.md#idx-11)

</li>
<li>

[최악 집단 성능](./51-5.md#idx-13)

</li>
</ul>

</div>
