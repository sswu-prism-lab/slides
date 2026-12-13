---
title: "부록 A 선형대수"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">부록 A</span> 선형대수 {#top}

이 부록은 본문이 전제하는 선형대수를 한자리에 모은 것이다. 증명은 본문이 실제로 기대는 결과에만 붙였고, 표준 교재에서 쉽게 찾을 수 있는 것은 진술만 두고 <strong>&#91;문헌 이관&#93;</strong>으로 표시했다. 대부분의 절 끝에 둔 <em>어디서 쓰이는가</em>는 그 결과가 본문의 어느 자리를 떠받치는지 밝힌 것이다.

<div class="dl-table" id="tab-A-1">
<div class="dl-table-cap">

<span class="dl-cap-label">표 A.1</span> 이 부록을 전제하는 본문의 자리

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>부록 항목</strong>

</th><th style="text-align:left">

<strong>이것을 전제하는 곳</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

A.1 벡터공간, 부분공간, 계수

</td><td style="text-align:left">

[2.4.2항](../ch02/2-4.md#subsec-2-4-2)(소프트맥스 야코비안의 계수) $\cdot$ [5.3절](../ch05/5-3.md)

</td></tr>
<tr><td style="text-align:left">

A.2 고윳값 분해

</td><td style="text-align:left">

[3.2절](../ch03/3-2.md)(수렴률) $\cdot$ [4장](../ch04/index.md)(최적화 지형) $\cdot$ [7.5절](../ch07/7-5.md) $\cdot$ [15.5절](../ch15/15-5.md)

</td></tr>
<tr><td style="text-align:left">

A.3 특잇값 분해

</td><td style="text-align:left">

[4부](../index.md#part4)(표현) $\cdot$ [44.3절](../ch44/44-3.md)(가중치 스펙트럼) $\cdot$ [54장](../ch54/index.md)(저계수 적응)

</td></tr>
<tr><td style="text-align:left">

A.4 노름

</td><td style="text-align:left">

[10장](../ch10/index.md)(정칙화) $\cdot$ [12.3절](../ch12/12-3.md)(소실과 폭발) $\cdot$ [48장](../ch48/index.md)

</td></tr>
<tr><td style="text-align:left">

A.5 조건수

</td><td style="text-align:left">

[3.2.2항](../ch03/3-2.md#subsec-3-2-2) $\cdot$ [3.3.1항](../ch03/3-3.md#subsec-3-3-1) $\cdot$ [8장](../ch08/index.md)(정규화 층의 동기)

</td></tr>
<tr><td style="text-align:left">

A.6 자주 쓰는 행렬 항등식

</td><td style="text-align:left">

[부록 B.4](../apx-b/b-4.md)(가우시안 조건부) $\cdot$ [4.1절](../ch04/4-1.md)(자연 기울기)

</td></tr>
<tr><td style="text-align:left">

A.7 사영, 최소제곱, 능형 회귀

</td><td style="text-align:left">

[2.11절](../ch02/2-11.md)(MAP와 능형 회귀) $\cdot$ [34장](../ch34/index.md)(암묵적 정칙화)

</td></tr>
</tbody>
</table>
</div>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[A.1 벡터공간, 부분공간, 계수](./a-1.md)

<ul>
</ul>
</li>
<li>

[A.2 고윳값 분해](./a-2.md)

<ul>
</ul>
</li>
<li>

[A.3 특잇값 분해](./a-3.md)

<ul>
</ul>
</li>
<li>

[A.4 노름](./a-4.md)

<ul>
</ul>
</li>
<li>

[A.5 조건수](./a-5.md)

<ul>
</ul>
</li>
<li>

[A.6 자주 쓰는 행렬 항등식](./a-6.md)

<ul>
</ul>
</li>
<li>

[A.7 사영, 최소제곱, 능형 회귀](./a-7.md)

<ul>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[거듭제곱 반복](./a-2.md#idx-14)

</li>
<li>

[겔판트 공식](./a-4.md#idx-28)

</li>
<li>

[계수](./a-1.md#idx-4)

</li>
<li>

[계수–퇴화차수 정리](./a-1.md#idx-5)

</li>
<li>

[고유벡터](./a-2.md#idx-7)

</li>
<li>

[고윳값](./a-2.md#idx-6)

</li>
<li>

[노름](./a-4.md#idx-20)

</li>
<li>

[레일리 몫](./a-2.md#idx-12)

</li>
<li>

[셔먼–모리슨 공식](./a-6.md#idx-31)

</li>
<li>

[슈어 보수](./a-6.md#idx-32)

</li>
<li>

[스펙트럼](./a-2.md#idx-8)

</li>
<li>

[스펙트럼 노름](./a-4.md#idx-21)

</li>
<li>

[스펙트럼 반경](./a-4.md#idx-27)

</li>
<li>

[스펙트럼 정리](./a-2.md#idx-9)

</li>
<li>

[쌍대 노름](./a-4.md#idx-24)

</li>
<li>

[양반정치](./a-2.md#idx-11)

</li>
<li>

[양정치](./a-2.md#idx-10)

</li>
<li>

[에카르트–영–머스키 정리](./a-3.md#idx-18)

</li>
<li>

[열공간](./a-1.md#idx-1)

</li>
<li>

[영공간](./a-1.md#idx-2)

</li>
<li>

[우드버리 항등식](./a-6.md#idx-30)

</li>
<li>

[유사역행렬](./a-3.md#idx-19)

</li>
<li>

[조건수](./a-5.md#idx-29)

</li>
<li>

[코시–슈바르츠 부등식](./a-4.md#idx-26)

</li>
<li>

[쿠랑–피셔 정리](./a-2.md#idx-13)

</li>
<li>

[크로네커 곱](./a-6.md#idx-33)

</li>
<li>

[특잇값](./a-3.md#idx-17)

</li>
<li>

[특잇값 분해](./a-3.md#idx-16)

</li>
<li>

[페론–프로베니우스 정리](./a-2.md#idx-15)

</li>
<li>

[프로베니우스 노름](./a-4.md#idx-22)

</li>
<li>

[핵노름](./a-4.md#idx-23)

</li>
<li>

[행공간](./a-1.md#idx-3)

</li>
<li>

[횔더 부등식](./a-4.md#idx-25)

</li>
</ul>

</div>
