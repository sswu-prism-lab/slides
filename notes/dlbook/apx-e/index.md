---
title: "부록 E 확률 부등식"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">부록 E</span> 확률 부등식 {#top}

이 부록은 하나의 질문에 답한다. <strong>표본 평균이 참 평균에서 얼마나 벗어날 수 있는가?</strong> [6부](../index.md#part6)의 일반화 이론 전체가 이 질문의 변주이고, [§1.1.3](../ch01/1-1.md#subsec-CH01-SEC1-SUBSEC3-finite-hypothesis-set)에서 학생이 처음 마주치는 계산도 이것이다.

부등식들은 요구하는 가정이 점점 강해지고 그 대가로 경계가 점점 좋아진다는 하나의 사슬을 이룬다. 마르코프(비음수만)에서 체비셰프(분산), 체르노프(적률생성함수), 호에프딩(유계), 베른슈타인(유계 + 분산)으로 갈수록 꼬리 확률의 감쇠가 다항에서 지수로 바뀐다. <strong>이 사슬을 먼저 보고 개별 부등식을 읽을 것.</strong>

<div class="dl-table" id="tab-E-1">
<div class="dl-table-cap">

<span class="dl-cap-label">표 E.1</span> 이 부록의 지도

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>부등식</strong>

</th><th style="text-align:left">

<strong>요구하는 것</strong>

</th><th style="text-align:left">

<strong>꼬리 감쇠</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

마르코프

</td><td style="text-align:left">

$Z\geq0$

</td><td style="text-align:left">

$1/t$

</td></tr>
<tr><td style="text-align:left">

체비셰프

</td><td style="text-align:left">

$\operatorname{Var}[Z]<\infty$

</td><td style="text-align:left">

$1/t^{2}$

</td></tr>
<tr><td style="text-align:left">

체르노프

</td><td style="text-align:left">

MGF 존재

</td><td style="text-align:left">

지수

</td></tr>
<tr><td style="text-align:left">

호에프딩

</td><td style="text-align:left">

독립 $\cdot$ 유계

</td><td style="text-align:left">

$e^{-2nt^{2}/B^{2}}$

</td></tr>
<tr><td style="text-align:left">

베른슈타인

</td><td style="text-align:left">

독립 $\cdot$ 유계 $\cdot$ 작은 분산

</td><td style="text-align:left">

$e^{-nt^{2}/(2\sigma^{2}+2bt/3)}$

</td></tr>
<tr><td style="text-align:left">

맥디어미드

</td><td style="text-align:left">

독립 $\cdot$ 유계 차분 ($g$가 합이 아니어도 됨)

</td><td style="text-align:left">

$e^{-2t^{2}/\sum c_{i}^{2}}$

</td></tr>
<tr><td style="text-align:left">

아주마–호에프딩

</td><td style="text-align:left">

마팅게일 $\cdot$ 유계 증분 (독립 불필요)

</td><td style="text-align:left">

$e^{-t^{2}/2\sum c_{k}^{2}}$

</td></tr>
<tr><td style="text-align:left">

서브가우시안

</td><td style="text-align:left">

꼬리가 가우시안 이하

</td><td style="text-align:left">

$e^{-t^{2}/2\sigma^{2}}$

</td></tr>
<tr><td style="text-align:left">

행렬 베른슈타인

</td><td style="text-align:left">

독립 $\cdot$ 유계 $\cdot$ 행렬 값

</td><td style="text-align:left">

$(d_{1}+d_{2})e^{-t^{2}/(2\bar\nu+2bt/3)}$

</td></tr>
</tbody>
</table>
</div>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[E.1 옌센 부등식](./e-1.md)

<ul>
</ul>
</li>
<li>

[E.2 마르코프 부등식](./e-2.md)

<ul>
</ul>
</li>
<li>

[E.3 체비셰프 부등식](./e-3.md)

<ul>
</ul>
</li>
<li>

[E.4 체르노프 방법](./e-4.md)

<ul>
</ul>
</li>
<li>

[E.5 호에프딩 부등식](./e-5.md)

<ul>
</ul>
</li>
<li>

[E.6 베른슈타인 부등식](./e-6.md)

<ul>
</ul>
</li>
<li>

[E.7 맥디어미드 부등식](./e-7.md)

<ul>
</ul>
</li>
<li>

[E.8 서브가우시안과 서브지수](./e-8.md)

<ul>
</ul>
</li>
<li>

[E.9 행렬 집중](./e-9.md)

<ul>
</ul>
</li>
<li>

[E.10 요약과 사용 지침](./e-10.md)

<ul>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[대칭화](./e-7.md#idx-10)

</li>
<li>

[마르코프 부등식](./e-2.md#idx-2)

</li>
<li>

[맥디어미드 부등식](./e-7.md#idx-9)

</li>
<li>

[베른슈타인 부등식](./e-6.md#idx-7)

</li>
<li>

[서브가우시안](./e-8.md#idx-11)

</li>
<li>

[서브지수](./e-8.md#idx-12)

</li>
<li>

[아주마–호에프딩 부등식](./e-7.md#idx-8)

</li>
<li>

[옌센 부등식](./e-1.md#idx-1)

</li>
<li>

[체르노프 경계](./e-4.md#idx-4)

</li>
<li>

[체비셰프 부등식](./e-3.md#idx-3)

</li>
<li>

[합집합 경계](./e-5.md#idx-6)

</li>
<li>

[행렬 베른슈타인 부등식](./e-9.md#idx-13)

</li>
<li>

[호에프딩 부등식](./e-5.md#idx-5)

</li>
</ul>

</div>
