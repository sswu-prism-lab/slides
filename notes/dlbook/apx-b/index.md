---
title: "부록 B 확률과 정보이론"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/apx-b.pdf')" target="_blank" download="DLBook-apx-b.pdf">부록 B PDF 내려받기</a>

</div>

# <span class="dl-chnum">부록 B</span> 확률과 정보이론 {#top}

이 부록은 두 가지를 한다. 앞의 두 절은 본문이 암묵적으로 쓰는 측도론적 어휘를 최소한으로 정리하고, 뒤의 여섯 절은 딥러닝에서 실제로 계산에 등장하는 분포와 발산을 모은다. <strong>측도론을 모르고도 본문을 읽을 수 있게</strong> 쓰는 것이 목표이므로, B.1은 “왜 이런 어휘가 필요한가”를 먼저 말하고 정의를 뒤에 둔다.

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[B.1 측도](./b-1.md)

<ul>
</ul>
</li>
<li>

[B.2 기댓값](./b-2.md)

<ul>
</ul>
</li>
<li>

[B.3 자주 쓰는 분포와 지수족](./b-3.md)

<ul>
</ul>
</li>
<li>

[B.4 다변량 가우시안](./b-4.md)

<ul>
</ul>
</li>
<li>

[B.5 엔트로피와 상호정보](./b-5.md)

<ul>
</ul>
</li>
<li>

[B.6 발산](./b-6.md)

<ul>
</ul>
</li>
<li>

[B.7 수렴 개념과 극한 정리](./b-7.md)

<ul>
</ul>
</li>
<li>

[B.8 몬테카를로 추정](./b-8.md)

<ul>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[f-발산](./b-6.md#idx-28)

</li>
<li>

[깁스 부등식](./b-6.md#idx-27)

</li>
<li>

[다변량 가우시안](./b-4.md#idx-19)

</li>
<li>

[대수의 법칙](./b-7.md#idx-35)

</li>
<li>

[데이터 처리 부등식](./b-5.md#idx-25)

</li>
<li>

[데이터 처리 부등식](./b-6.md#idx-29)

</li>
<li>

[델타 방법](./b-7.md#idx-37)

</li>
<li>

[독립](./b-1.md#idx-7)

</li>
<li>

[라돈–니코딤 도함수](./b-1.md#idx-6)

</li>
<li>

[로그 분배함수](./b-3.md#idx-17)

</li>
<li>

[미분 엔트로피](./b-5.md#idx-23)

</li>
<li>

[밀도](./b-1.md#idx-5)

</li>
<li>

[바서슈타인 거리](./b-6.md#idx-34)

</li>
<li>

[분포](./b-1.md#idx-4)

</li>
<li>

[브레그만 발산](./b-6.md#idx-33)

</li>
<li>

[상호정보](./b-5.md#idx-24)

</li>
<li>

[시그마 대수](./b-1.md#idx-2)

</li>
<li>

[엔트로피](./b-5.md#idx-21)

</li>
<li>

[유효 표본 크기](./b-8.md#idx-39)

</li>
<li>

[자연 파라미터](./b-3.md#idx-15)

</li>
<li>

[전체 분산 법칙](./b-2.md#idx-13)

</li>
<li>

[점수 함수](./b-6.md#idx-31)

</li>
<li>

[정밀도 행렬](./b-4.md#idx-20)

</li>
<li>

[정준 연결 함수](./b-3.md#idx-18)

</li>
<li>

[조건부 기댓값](./b-2.md#idx-10)

</li>
<li>

[조건부 독립](./b-1.md#idx-8)

</li>
<li>

[조건부 엔트로피](./b-5.md#idx-22)

</li>
<li>

[중심극한정리](./b-7.md#idx-36)

</li>
<li>

[중요도 표본화](./b-8.md#idx-38)

</li>
<li>

[지배수렴 정리](./b-2.md#idx-9)

</li>
<li>

[지수족](./b-3.md#idx-14)

</li>
<li>

[충분통계량](./b-3.md#idx-16)

</li>
<li>

[쿨백–라이블러 발산](./b-6.md#idx-26)

</li>
<li>

[탑 규칙](./b-2.md#idx-12)

</li>
<li>

[피셔 정보](./b-6.md#idx-32)

</li>
<li>

[핀스커 부등식](./b-6.md#idx-30)

</li>
<li>

[확률공간](./b-1.md#idx-1)

</li>
<li>

[확률변수](./b-1.md#idx-3)

</li>
<li>

[힐베르트 사영 정리](./b-2.md#idx-11)

</li>
</ul>

</div>
