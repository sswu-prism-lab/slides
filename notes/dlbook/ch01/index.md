---
title: "1장 학습의 정식화와 함수 근사"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# <span class="dl-chnum">1장</span> 학습의 정식화와 함수 근사 {#top}

<span class="dl-lettrine">딥</span>러닝 방법론을 설계한다는 것은 크게 두 부분으로 나뉜다. 첫 번째는 ‘학습<span class="gloss">learning</span>’으로, 간단히 말하자면 주어진 문제를 풀기 위해 모델을 맞추는<span class="gloss">fitting</span> 과정을 의미한다. 두 번째는 ‘추론<span class="gloss">inference</span>’으로, 역시 간단히 말하자면 본격적으로 학습된 모델을 사용하여 새로운 문제를 푸는 과정을 의미한다. 본 장에서는 학습을 수리적 엄밀함을 곁들여 정식화<span class="gloss">formalization</span>하고, 모델을 하나의 함수<span class="gloss">function</span>로 보아 근사<span class="gloss">approximation</span>하는 과정을 살펴보고자 한다.

## 이 장의 구성 {#contents}

<ul class="dl-chtoc">
<li>

[1.1 데이터 생성 분포와 위험](./1-1.md)

<ul>
<li>

[1.1.1 정의](./1-1.md#subsec-1-1-1)

</li>
<li>

[1.1.2 경험적 위험 최소화](./1-1.md#subsec-CH01-SEC1-SUBSEC2-erm)

</li>
<li>

[1.1.3 유한 가설 집합](./1-1.md#subsec-CH01-SEC1-SUBSEC3-finite-hypothesis-set)

</li>
<li>

[1.1.4 경험적 위험의 수렴 실측](./1-1.md#subsec-1-1-4)

</li>
<li>

[1.1.5 독립항등분포 가정](./1-1.md#subsec-CH01-SEC1-SUBSEC3-assumption-of-iid)

</li>
<li>

[1.1.6 학습$\cdot$검증$\cdot$시험 데이터셋의 역할 구분](./1-1.md#subsec-1-1-6)

</li>
</ul>
</li>
<li>

[1.2 베이즈 최적 예측기와 도달 불가능한 하한](./1-2.md)

<ul>
<li>

[1.2.1 정의](./1-2.md#subsec-1-2-1)

</li>
<li>

[1.2.2 손실별 폐형식의 유도](./1-2.md#subsec-CH01-SEC2-SUBSEC2-closed-form-of-losses)

</li>
<li>

[1.2.3 등분산 가우시안의 베이즈 오류율](./1-2.md#subsec-1-2-3)

</li>
<li>

[1.2.4 손실이 정하는 최적해의 실측](./1-2.md#subsec-1-2-4)

</li>
<li>

[1.2.5 위험의 최소는 왜 $0$이 아닌가](./1-2.md#subsec-1-2-5)

</li>
<li>

[1.2.6 베이즈 위험의 표현 의존성](./1-2.md#subsec-CH01-SEC2-SUBSEC5-feature-dependency)

</li>
</ul>
</li>
<li>

[1.3 지도$\cdot$비지도$\cdot$자기지도의 경계가 흐려지는 시점](./1-3.md)

<ul>
<li>

[1.3.1 각 학습의 조건과 예측](./1-3.md#subsec-1-3-1)

</li>
<li>

[1.3.2 자기지도 학습 다시보기](./1-3.md#subsec-1-3-2)

</li>
<li>

[1.3.3 준지도$\cdot$약지도$\cdot$다중 인스턴스 학습](./1-3.md#subsec-1-3-3)

</li>
<li>

[1.3.4 비지도 학습의 설계 선택](./1-3.md#subsec-1-3-4)

</li>
</ul>
</li>
<li>

[1.4 가설 공간과 귀납 편향](./1-4.md)

<ul>
<li>

[1.4.1 가설 공간 $\mathcal{H}$의 정의](./1-4.md#subsec-1-4-1)

</li>
<li>

[1.4.2 귀납 편향의 세 출처](./1-4.md#subsec-1-4-2)

</li>
<li>

[1.4.3 편향이 결정하는 결과](./1-4.md#subsec-1-4-3)

</li>
<li>

[1.4.4 구조가 지배하는 표본 효율의 실측](./1-4.md#subsec-1-4-4)

</li>
<li>

[1.4.5 편향의 세 가지 다른 의미](./1-4.md#subsec-1-4-5)

</li>
</ul>
</li>
<li>

[1.5 ‘공짜 점심은 없다’ 정리](./1-5.md)

<ul>
<li>

[1.5.1 정리의 정확한 진술과 가정](./1-5.md#subsec-1-5-1)

</li>
<li>

[1.5.2 정리의 증명](./1-5.md#subsec-1-5-2)

</li>
<li>

[1.5.3 $|\mathcal{X}|=3$일 때의 정리](./1-5.md#subsec-1-5-3)

</li>
<li>

[1.5.4 실세계에서의 적용](./1-5.md#subsec-1-5-4)

</li>
<li>

[1.5.5 정리의 오용](./1-5.md#subsec-1-5-5)

</li>
</ul>
</li>
<li>

[1.6 근사 오차$\cdot$추정 오차$\cdot$최적화 오차의 삼분할](./1-6.md)

<ul>
<li>

[1.6.1 세 항의 수치적 분리](./1-6.md#subsec-1-6-1)

</li>
<li>

[1.6.2 세 오차 항의 크기 분리](./1-6.md#subsec-1-6-2)

</li>
</ul>
</li>
<li>

[1.7 보편 근사 정리](./1-7.md)

<ul>
<li>

[1.7.1 정리의 정확한 진술](./1-7.md#subsec-1-7-1)

</li>
<li>

[1.7.2 정리의 증명](./1-7.md#subsec-1-7-2)

</li>
<li>

[1.7.3 폭이 유계이고 깊이가 무한한 경우](./1-7.md#subsec-1-7-3)

</li>
<li>

[1.7.4 1차원 톱니 함수의 예제](./1-7.md#subsec-1-7-4)

</li>
<li>

[1.7.5 정리로 알 수 없는 것](./1-7.md#subsec-1-7-5)

</li>
<li>

[1.7.6 표현 가능과 계산 가능의 간극](./1-7.md#subsec-1-7-6)

</li>
</ul>
</li>
<li>

[1.8 깊이가 주는 표현 효율](./1-8.md)

<ul>
<li>

[1.8.1 톱니 구성](./1-8.md#subsec-1-8-1)

</li>
<li>

[1.8.2 하한 정리의 진술](./1-8.md#subsec-1-8-2)

</li>
<li>

[1.8.3 선형 조각 수의 실측과 학습 실패의 재현](./1-8.md#subsec-1-8-3)

</li>
<li>

[1.8.4 선형 영역 개수의 효과](./1-8.md#subsec-1-8-4)

</li>
<li>

[1.8.5 분리 정리 다시보기](./1-8.md#subsec-1-8-5)

</li>
</ul>
</li>
<li>

[1.9 딥러닝이 자주 실패하는 문제들](./1-9.md)

<ul>
<li>

[1.9.1 표 형식 데이터에서의 기울기 부스팅](./1-9.md#subsec-1-9-1)

</li>
<li>

[1.9.2 외삽 실패의 기하](./1-9.md#subsec-1-9-2)

</li>
<li>

[1.9.3 학습 구간 밖에서의 예측과 불확실성](./1-9.md#subsec-1-9-3)

</li>
<li>

[1.9.4 실패의 원인과 모델의 영향](./1-9.md#subsec-1-9-4)

</li>
<li>

[1.9.5 판단 체크리스트 작성](./1-9.md#subsec-1-9-5)

</li>
</ul>
</li>
</ul>

## 이 장의 색인어 {#index-terms}

<ul class="dl-index-list">
<li>

[NFL 정리](./1-5.md#idx-23)

</li>
<li>

[i.i.d.](./1-1.md#idx-8)

</li>
<li>

[가설 공간](./1-4.md#idx-20)

</li>
<li>

[경험적 위험](./1-1.md#idx-5)

</li>
<li>

[경험적 위험 최소화](./1-1.md#idx-9)

</li>
<li>

[곱측도](./1-1.md#idx-6)

</li>
<li>

[공짜 점심은 없다](./1-5.md#idx-24)

</li>
<li>

[귀납 편향](./1-4.md#idx-22)

</li>
<li>

[기대 손실](./1-1.md#idx-4)

</li>
<li>

[낙관 편향](./1-1.md#idx-11)

</li>
<li>

[데이터 생성 분포](./1-1.md#idx-1)

</li>
<li>

[도달 가능 집합](./1-4.md#idx-21)

</li>
<li>

[독립항등분포 가정](./1-1.md#idx-7)

</li>
<li>

[베이즈 위험](./1-2.md#idx-17)

</li>
<li>

[베이즈 최적 예측기](./1-2.md#idx-16)

</li>
<li>

[보편 근사 정리](./1-7.md#idx-25)

</li>
<li>

[볼록 껍질](./1-9.md#idx-27)

</li>
<li>

[불편 추정량](./1-1.md#idx-10)

</li>
<li>

[사후 기대 손실](./1-2.md#idx-15)

</li>
<li>

[선형 조각 수](./1-8.md#idx-26)

</li>
<li>

[손실 함수](./1-1.md#idx-2)

</li>
<li>

[위험](./1-1.md#idx-3)

</li>
<li>

[유효 표본 크기](./1-1.md#idx-13)

</li>
<li>

[조건부 위험](./1-2.md#idx-14)

</li>
<li>

[조건부 중앙값](./1-2.md#idx-19)

</li>
<li>

[초과 위험](./1-2.md#idx-18)

</li>
<li>

[합집합 경계](./1-1.md#idx-12)

</li>
</ul>

</div>
