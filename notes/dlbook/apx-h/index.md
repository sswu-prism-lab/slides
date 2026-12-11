---
title: "부록 H 멱법칙 적합·검증 절차"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">부록 H</span> 멱법칙 적합$\cdot$검증 절차 {#top}

[§45.4.6](../ch45/45-4.md#subsec-45-4-6)이 이 부록을 요청했다. 이 교재가 멱법칙을 주장하는 모든 자리, 즉 스케일링 법칙의 지수([§38.1](../ch38/38-1.md)), 가중치 스펙트럼의 무거운 꼬리([§44.3](../ch44/44-3.md)), 학습 상전이의 임계 지수([§36.5](../ch36/36-5.md)), 척도 없는 망 주장([§45.4.8](../ch45/45-4.md#subsec-45-4-8)), SGD 잡음의 꼬리 지수([§45.2](../ch45/45-2.md))에 대한 공통 검증 도구이다.

<div class="dl-thm dl-remark" id="remark-H-0-1-index">

<span class="dl-thm-head">비고 H.0.1</span> <span class="dl-thm-title">(<strong>먼저 구분할 것 — 두 개의 다른 문제</strong>)</span> “멱법칙”이라는 한 단어가 통계적으로 전혀 다른 두 문제를 가리킨다. 이 부록은 둘을 H.2–H.4와 H.5로 나눠 다루며, <strong>절차를 섞어 쓰면 안 된다.</strong>

<ul class="dl-list">
<li>

<strong>문제 1 (분포 적합)</strong>: 관측된 <em>표본</em>이 $p(x)\propto x^{-\alpha}$인 분포에서 왔는가? 정도 분포, 특잇값 분포, 눈사태 크기가 여기 속한다. 표본이 데이터이고 밀도를 추정한다.

</li>
<li>

<strong>문제 2 (관계 적합)</strong>: 두 <em>양</em> 사이에 $L\approx AN^{-\alpha}$인 관계가 있는가? 스케일링 법칙이 여기 속한다. 관측이 $(N_{i},L_{i})$ 쌍이고 회귀를 한다.

</li>
</ul>

문제 1에 회귀를 쓰면 안 되고, 문제 2에 클라우셋 절차(H.3)를 쓸 수 없다. [§38](../ch38/index.md)과 [§45.4](../ch45/45-4.md)가 같은 단어를 쓰지만 다른 절차를 요구한다는 점을 본문에서 명시할 것.

</div>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[H.1 로그–로그 직선이 증거가 아닌 이유](./h-1.md)

<ul>
</ul>
</li>
<li>

[H.2 정의와 기본 성질](./h-2.md)

<ul>
</ul>
</li>
<li>

[H.3 절차 (문제 1: 분포 적합)](./h-3.md)

<ul>
</ul>
</li>
<li>

[H.4 보고 규약](./h-4.md)

<ul>
</ul>
</li>
<li>

[H.5 문제 2: 스케일링 법칙의 회귀 적합](./h-5.md)

<ul>
</ul>
</li>
<li>

[H.6 적용 대상 점검표](./h-6.md)

<ul>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[멱법칙](./h-2.md#idx-1)

</li>
</ul>

</div>
