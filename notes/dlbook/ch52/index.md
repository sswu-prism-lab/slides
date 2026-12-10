---
title: "52장 프라이버시와 기억"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/ch52.pdf')" target="_blank" download="DLBook-ch52.pdf">52장 PDF 내려받기</a>

</div>

# <span class="dl-chnum">52장</span> 프라이버시와 기억 {#top}

<span class="dl-lettrine">앞</span> 장이 “누가 손해를 보는가”를 물었다면 이 장은 “무엇이 새어 나가는가”를 묻는다. 그리고 두 물음이 같은 데이터 위에서 반대 방향으로 당긴다. <strong>공정성을 재려면 보호 속성을 모아야 하고, 프라이버시를 지키려면 드문 것을 지워야 하는데, 드문 것이 곧 소수 집단이다.</strong>

측정의 원칙은 이 부 내내 같다. <strong>참값을 아는 자리에서만 잰다.</strong> 누가 학습 집합에 있었는지 우리가 정하므로 공격의 정답을 알고, 기억시킬 비밀을 우리가 심으므로 추출의 정답도 안다. 그 위에서 “안전해 보인다”와 “안전하다”를 가른다.

이 장이 반복해서 확인하는 형식이 하나 있다. <strong>프라이버시에서는 평균이 거의 아무것도 말해 주지 않는다.</strong> 평균 공격 정확도가 $51\%$ 여도 소수의 표본은 확실히 식별되고, 평균 정확도 손실이 작아도 그 손실이 한 집단에 몰린다.

순서는 이렇다. 무엇이 새는지를 재는 공격을 세우고([52.1절](./52-1.md)), 문장 단위로 뽑아내는 공격을 보고([52.2절](./52-2.md)), 보장의 언어를 정의하고([52.3절](./52-3.md)), 그 보장을 학습에 넣는 값을 치르고([52.4절](./52-4.md)), 마지막으로 세 목표를 한 설계에 올린다([52.5절](./52-5.md)).

<div class="dl-box dl-kaobox">
<div class="dl-box-title">이 장을 관통하는 문장</div>

<strong>프라이버시 위험은 평균이 아니라 꼬리에 있고, 보장은 최악의 경우에 대한 것이며, 그 둘을 바꿔 말하는 순간 논의가 무너진다.</strong>

</div>

## 이 장의 지도 {#s-1}

<div class="dl-table" id="tab-52-0-master">
<div class="dl-table-cap">

<span class="dl-cap-label">표 52.1</span> 공격 둘, 보장 하나, 대가 하나, 설계 하나. 측정값은 본문의 노트북에서 온 것이다.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

절

</th><th style="text-align:left">

무엇을 묻는가

</th><th style="text-align:left">

무엇으로 재는가

</th><th style="text-align:left">

이 장의 실측

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

[52.1절](./52-1.md)

</td><td style="text-align:left">

이 표본이 학습에 쓰였는가

</td><td style="text-align:left">

TPR@low-FPR

</td><td style="text-align:left">

균형 정확도 $0.6450$ 인데 TPR@$0.1\%$ 가 우연의 $12$배

</td></tr>
<tr><td style="text-align:left">

[52.2절](./52-2.md)

</td><td style="text-align:left">

이 문장을 뽑아낼 수 있는가

</td><td style="text-align:left">

노출도

</td><td style="text-align:left">

중복 $16$회에서 순위 $1$위

</td></tr>
<tr><td style="text-align:left">

[52.3절](./52-3.md)

</td><td style="text-align:left">

무엇을 보장하는가

</td><td style="text-align:left">

$(\varepsilon,\delta)$

</td><td style="text-align:left">

$\varepsilon{=}8$ 이면 사후 상한 $0.9997$

</td></tr>
<tr><td style="text-align:left">

[52.4절](./52-4.md)

</td><td style="text-align:left">

보장의 값은 얼마인가

</td><td style="text-align:left">

정확도$\cdot$집단별

</td><td style="text-align:left">

$\nu{=}15$ 에서 드문 덩어리가 $2.2$배 더 다침

</td></tr>
<tr><td style="text-align:left">

[52.5절](./52-5.md)

</td><td style="text-align:left">

무엇을 고를 것인가

</td><td style="text-align:left">

세 축

</td><td style="text-align:left">

데이터 최소화가 격차를 $3.2$배로

</td></tr>
</tbody>
</table>
</div>

<figure class="dl-fig dl-fig-wide" id="fig-52-1-5-fig">
<img src="./img/fig_52_1_5.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">그림 52.1</span> (a) 로그–로그 ROC — 왼쪽 아래가 실제 위험이다. (b) 평균 지표와 낮은 위양성률 지표가 다른 이야기를 한다. (c) 취약한 것은 특이 표본이다. (d) 같은 격차, 다른 취약성.

</figcaption>
</figure>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[52.1 멤버십 추론 공격](./52-1.md)

<ul>
<li>

[52.1.1 공격의 정식화](./52-1.md#subsec-52-1-1)

</li>
<li>

[52.1.2 공격 방법의 계열](./52-1.md#subsec-52-1-2)

</li>
<li>

[52.1.3 평가는 낮은 위양성률에서 해야 한다](./52-1.md#subsec-52-1-3)

</li>
<li>

[52.1.4 균형 정확도가 위험을 과소평가하는 것을 계산](./52-1.md#subsec-52-1-4)

</li>
<li>

[52.1.5 LiRA를 구현해 곡선을 그리기](./52-1.md#subsec-52-1-5)

</li>
<li>

[52.1.6 평균 정확도 51%가 안전을 뜻하지 않는다](./52-1.md#subsec-52-1-6)

</li>
<li>

[52.1.7 과적합과 취약성은 상관되지만 같지 않다](./52-1.md#subsec-52-1-7)

</li>
</ul>
</li>
<li>

[52.2 학습 데이터 추출](./52-2.md)

<ul>
<li>

[52.2.1 추출 공격의 정식화와 노출도](./52-2.md#subsec-52-2-1)

</li>
<li>

[52.2.2 중복도와 모델 크기의 영향](./52-2.md#subsec-52-2-2)

</li>
<li>

[52.2.3 검증 문제 — 확인하려면 학습 데이터가 필요하다](./52-2.md#subsec-52-2-3)

</li>
<li>

[52.2.4 중복 횟수와 기억 확률의 관계를 추정](./52-2.md#subsec-52-2-4)

</li>
<li>

[52.2.5 중복 데이터를 심고 추출 가능성을 측정](./52-2.md#subsec-52-2-5)

</li>
<li>

[52.2.6 중복 제거가 가장 효과적인 완화라는 것](./52-2.md#subsec-52-2-6)

</li>
<li>

[52.2.7 추출 가능성은 하한 측정이라는 것](./52-2.md#subsec-52-2-7)

</li>
</ul>
</li>
<li>

[52.3 차등 프라이버시의 정의와 해석](./52-3.md)

<ul>
<li>

[52.3.1 정의와 인접 데이터셋](./52-3.md#subsec-52-3-1)

</li>
<li>

[52.3.2 조합과 프라이버시 예산의 소진](./52-3.md#subsec-52-3-2)

</li>
<li>

[52.3.3 ε 값의 해석](./52-3.md#subsec-52-3-3)

</li>
<li>

[52.3.4 민감도에서 잡음 크기를 유도](./52-3.md#subsec-52-3-4)

</li>
<li>

[52.3.5 ε와 오차의 교환을 측정](./52-3.md#subsec-52-3-5)

</li>
<li>

[52.3.6 DP는 “누구도 식별할 수 없다”를 뜻하지 않는다](./52-3.md#subsec-52-3-6)

</li>
<li>

[52.3.7 실무의 큰 ε는 이론적 보장이 약하다](./52-3.md#subsec-52-3-7)

</li>
</ul>
</li>
<li>

[52.4 DP-SGD와 그 대가](./52-4.md)

<ul>
<li>

[52.4.1 알고리즘](./52-4.md#subsec-52-4-1)

</li>
<li>

[52.4.2 프라이버시 회계](./52-4.md#subsec-52-4-2)

</li>
<li>

[52.4.3 계산 비용](./52-4.md#subsec-52-4-3)

</li>
<li>

[52.4.4 절단 문턱과 잡음 크기의 관계를 유도](./52-4.md#subsec-52-4-4)

</li>
<li>

[52.4.5 ε를 훑으며 전체와 소수 집단의 저하를 따로 측정](./52-4.md#subsec-52-4-5)

</li>
<li>

[52.4.6 DP-SGD는 롱테일에 특히 가혹하다](./52-4.md#subsec-52-4-6)

</li>
<li>

[52.4.7 하이퍼파라미터를 통제하지 않은 비교는 무의미하다](./52-4.md#subsec-52-4-7)

</li>
</ul>
</li>
<li>

[52.5 프라이버시·효용·공정성의 실제 설계](./52-5.md)

<ul>
<li>

[52.5.1 세 목표의 교환](./52-5.md#subsec-52-5-1)

</li>
<li>

[52.5.2 대안 접근과 각각이 실제로 보장하는 것](./52-5.md#subsec-52-5-2)

</li>
<li>

[52.5.3 합성 데이터의 프라이버시가 자동으로 보장되지 않는다](./52-5.md#subsec-52-5-3)

</li>
<li>

[52.5.4 위협 모델을 명시하고 방어를 고르는 연습](./52-5.md#subsec-52-5-4)

</li>
<li>

[52.5.5 세 지표를 함께 재는 대시보드](./52-5.md#subsec-52-5-5)

</li>
<li>

[52.5.6 “익명화했다”는 주장이 무너지는 자리](./52-5.md#subsec-52-5-6)

</li>
<li>

[52.5.7 8부를 닫는 문장](./52-5.md#subsec-52-5-7)

</li>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[DP-SGD](./52-4.md#idx-10)

</li>
<li>

[LiRA](./52-1.md#idx-3)

</li>
<li>

[고급 조합](./52-3.md#idx-8)

</li>
<li>

[그림자 모델](./52-1.md#idx-2)

</li>
<li>

[노출도](./52-2.md#idx-4)

</li>
<li>

[라플라스 기법](./52-3.md#idx-9)

</li>
<li>

[멤버십 추론](./52-1.md#idx-1)

</li>
<li>

[연합 학습](./52-5.md#idx-13)

</li>
<li>

[인접 데이터셋](./52-3.md#idx-6)

</li>
<li>

[차등 프라이버시](./52-3.md#idx-5)

</li>
<li>

[표본별 기울기 절단](./52-4.md#idx-11)

</li>
<li>

[프라이버시 예산](./52-3.md#idx-7)

</li>
<li>

[프라이버시 회계](./52-4.md#idx-12)

</li>
<li>

[합성 데이터](./52-5.md#idx-14)

</li>
</ul>

</div>
