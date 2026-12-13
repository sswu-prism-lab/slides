---
title: "부록 G 재현성 사례집"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">부록 G</span> 재현성 사례집 {#top}

이 책은 본문에 <em>철회되거나 범위가 좁혀진 설명도 함께 싣는다</em>. 이 부록이 그 기록을 모은 것이다.

여기 모은 열세 건은 전부 같은 모양을 하고 있다. <em>인상적인 결과가 먼저 알려지고, 그 결과를 만든 실제 요인이 뒤늦게 밝혀지며, 그 요인은 대개 원 논문의 서사에 등장하지 않는다.</em> 열세 건 가운데 어느 것도 조작이 아니고, 대부분은 저자의 부주의라고 부르기도 어렵다. 검사해야 할 목록이 그때는 없었을 뿐이다. 그 목록을 만드는 것이 이 부록의 목적이다.

이 부록의 사용법은 둘이다. 첫째, 논문을 읽을 때 [G.2절](./g-2.md)의 여덟 항목을 통과하는지 훑는다. 둘째, 자기 결과를 쓸 때 같은 항목을 자기 원고에 대고 훑는다. 두 번째가 더 어렵고 더 값지다.

<div class="dl-box dl-kaobox">
<div class="dl-box-title">이 부록이 하지 않는 것</div>

<strong>이 부록은 재판이 아니다.</strong> 여기 실린 어느 사례도 저자를 비난하기 위해 실려 있지 않다. 그리고 <em>모든</em> 사례에서 원 연구가 없었다면 후속 검증도 없었다. 이 책이 사례를 싣는 이유는 하나다 — <strong>다음 사례를 만들 사람이 이 책의 독자이기 때문이다.</strong>

</div>

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[G.1 열세 건의 목록](./g-1.md)

<ul>
</ul>
</li>
<li>

[G.2 재현성 체크리스트 여덟 항목](./g-2.md)

<ul>
</ul>
</li>
<li>

[G.3 사례 열세 건의 기록](./g-3.md)

<ul>
<li>

[G.3.1 사례 1 — 배치 정규화의 내부 공변량 변화 설명](./g-3.md#subsec-app-repro-01)

</li>
<li>

[G.3.2 사례 2 — 아키텍처 개선과 학습 레시피 개선의 혼동](./g-3.md#subsec-app-repro-02)

</li>
<li>

[G.3.3 사례 3 — 지식 그래프 벤치마크의 역관계 누출](./g-3.md#subsec-app-repro-03)

</li>
<li>

[G.3.4 사례 4 — 임베딩 유추의 질의어 제외 관행](./g-3.md#subsec-app-repro-04)

</li>
<li>

[G.3.5 사례 5 — 붕괴 방지에서 정규화가 하는 역할](./g-3.md#subsec-app-repro-05)

</li>
<li>

[G.3.6 사례 6 — 메타 학습 이득의 재해석](./g-3.md#subsec-app-repro-06)

</li>
<li>

[G.3.7 사례 7 — 생성적 적대 신경망 방법 간 차이의 대규모 재평가](./g-3.md#subsec-app-repro-07)

</li>
<li>

[G.3.8 사례 8 — 정보 병목의 압축 단계 논쟁](./g-3.md#subsec-app-repro-08)

</li>
<li>

[G.3.9 사례 9 — “척도 없는” 네트워크 주장의 재검증](./g-3.md#subsec-app-repro-09)

</li>
<li>

[G.3.10 사례 10 — 귀속 방법의 위생 검사 탈락](./g-3.md#subsec-app-repro-10)

</li>
<li>

[G.3.11 사례 11 — 적응적 공격에 무너진 방어들](./g-3.md#subsec-app-repro-11)

</li>
<li>

[G.3.12 사례 12 — 도메인 일반화에서 기준선을 못 이긴 방법들](./g-3.md#subsec-app-repro-12)

</li>
<li>

[G.3.13 사례 13 — 복권 가설의 되감기 수정](./g-3.md#subsec-app-repro-13)

</li>
</ul>
</li>
<li>

[G.4 사례와 체크리스트 항목의 대응](./g-4.md)

<ul>
</ul>
</li>
<li>

[G.5 유형별 분포가 말하는 것](./g-5.md)

<ul>
</ul>
</li>
<li>

[G.6 열세 건이 공유하는 구조](./g-6.md)

<ul>
</ul>
</li>
<li>

[G.7 “틀렸다”와 “범위가 좁았다”의 구분](./g-7.md)

<ul>
</ul>
</li>
<li>

[G.8 이 목록은 하한이다](./g-8.md)

<ul>
</ul>
</li>
<li>

[G.9 이 부록을 쓰는 법](./g-9.md)

<ul>
</ul>
</li>
</ul>

</div>
