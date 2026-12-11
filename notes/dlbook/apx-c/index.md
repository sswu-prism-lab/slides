---
title: "부록 C 최적화"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">부록 C</span> 최적화 {#top}

[3장](../ch03/index.md)과 [4장](../ch04/index.md)이 쓰는 최적화 어휘를 모았다. 마지막 절(라플라스 근사)만 성격이 다른데, 최적화가 찾아 준 최소점 하나를 적분값으로 바꾸는 도구여서 [7부](../index.md#part7)와 [§50.3](../ch50/50-3.md)이 그 자리에서 이 부록을 다시 부른다. 딥러닝의 손실은 볼록이 아니지만, <em>볼록 이론은 여전히 필요하다</em>. 이유는 두 가지다. 첫째, 비볼록 결과의 대부분이 볼록 경우의 증명을 국소화해 얻어진다. 둘째, 보장이 어디서 깨지는지 정확히 알아야 [§3.2.6](../ch03/3-2.md#subsec-3-2-6)의 “이 보장들이 딥러닝을 설명하지 못한다”는 진술을 근거 있게 쓸 수 있다.

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[C.1 볼록성](./c-1.md)

<ul>
</ul>
</li>
<li>

[C.2 라그랑주 쌍대성](./c-2.md)

<ul>
</ul>
</li>
<li>

[C.3 KKT](./c-3.md)

<ul>
</ul>
</li>
<li>

[C.4 수렴률 요약](./c-4.md)

<ul>
</ul>
</li>
<li>

[C.5 근접 연산자와 분리 가능 벌점](./c-5.md)

<ul>
</ul>
</li>
<li>

[C.6 라플라스 근사](./c-6.md)

<ul>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[KKT 조건](./c-3.md#idx-12)

</li>
<li>

[PL 조건](./c-1.md#idx-6)

</li>
<li>

[강볼록](./c-1.md#idx-3)

</li>
<li>

[강쌍대성](./c-2.md#idx-10)

</li>
<li>

[근접 연산자](./c-5.md#idx-15)

</li>
<li>

[라그랑지안](./c-2.md#idx-7)

</li>
<li>

[라플라스 근사](./c-6.md#idx-17)

</li>
<li>

[볼록집합](./c-1.md#idx-1)

</li>
<li>

[볼록함수](./c-1.md#idx-2)

</li>
<li>

[상보 여유](./c-3.md#idx-13)

</li>
<li>

[슬레이터 조건](./c-2.md#idx-11)

</li>
<li>

[쌍대 간극](./c-2.md#idx-9)

</li>
<li>

[쌍대함수](./c-2.md#idx-8)

</li>
<li>

[연성 임계화](./c-5.md#idx-16)

</li>
<li>

[준미분 최적성](./c-5.md#idx-14)

</li>
<li>

[평활](./c-1.md#idx-4)

</li>
<li>

[하강 보조정리](./c-1.md#idx-5)

</li>
</ul>

</div>
