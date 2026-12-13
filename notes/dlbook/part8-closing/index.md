---
title: "8부 마무리"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# 8부 마무리 {#top}

[8부](../index.md#part8)는 일곱 장에 걸쳐 하나의 규율을 세웠다. <strong>모든 신뢰성 주장에 함께 와야 할 정보를 붙이라.</strong> 이 부의 주제들은 하나같이 “좋다”고 말하기 쉽고 검증하기 어려워서, 규율이 없으면 논의가 형용사의 교환으로 끝난다.

실패의 목록을 먼저 적는다. <strong>일곱 장에서 같은 형식의 실패를 일곱 번 만났다.</strong> 하나의 수로 요약하는 순간 서로 다른 실패가 같은 값으로 접혔다. 귀속의 질량과 적중이 순위를 뒤집었고([46.1.6항](../ch46/46-1.md#subsec-46-1-6)), 완전 절제가 두 층을 같아 보이게 만들었으며([47.4.7항](../ch47/47-4.md#subsec-47-4-7)), 약한 공격이 방어를 강해 보이게 했고([48.3.5항](../ch48/48-3.md#subsec-48-3-5)), 입력 분포 거리가 개념 변화에 반응하지 않았으며([49.1.5항](../ch49/49-1.md#subsec-49-1-5)), ECE 하나가 상수 예측기와 좋은 모델을 가르지 못했고([50.6.1항](../ch50/50-6.md#subsec-50-6-1)), 주변부 공정성 지표가 부분군의 격차를 감췄으며([51.5.5항](../ch51/51-5.md#subsec-51-5-5)), 평균 공격 정확도가 집중된 프라이버시 위험을 감췄다([52.1.3항](../ch52/52-1.md#subsec-52-1-3)).

그래서 이 부가 남기는 것은 방법의 목록이 아니라 <strong>보고의 형식</strong>이다. 아래 표가 그것이고, 논문 한 편을 읽을 때마다 꺼내 쓰도록 만든 것이다.

이 마무리는 여섯 부분이다. 보고 규약표, 오해 여덟, 반드시 손으로 해야 할 계산 다섯, 자기 점검 스물두 문항, 미해결 목록, 그리고 일곱 장의 연결 지도다.

## 보고 규약표 {#s-1}

이 부의 핵심 산출물이다. 왼쪽 열의 주장을 읽거나 쓸 때 오른쪽 열이 함께 있는지 확인한다. 세 표지는 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span> 무작위$\cdot$자명 기준선과 대조하지 않으면 성립하지 않는 주장, <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span> 선택을 밝히지 않으면 재현되지 않는 주장, <span style="color:#D55E00"><strong>&#91;개입&#93;</strong></span> 관찰만으로는 지지되지 않는 주장을 뜻한다.

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>주장 유형</strong>

</th><th style="text-align:left">

<strong>필수 동반 정보</strong>

</th><th style="text-align:center">

<strong>근거</strong>

</th></tr>
</thead>
<tbody>
<tr><td colspan="3" style="text-align:left">

<em>해석 — [46](../ch46/index.md)$\cdot$[47장](../ch47/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“이 귀속 방법이 낫다”

</td><td style="text-align:left">

무작위 기준선, 위생 검사 통과 여부, 두 채점 기준(질량$\cdot$적중)을 나누어 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[46.7.6항](../ch46/46-7.md#subsec-46-7-6)

</td></tr>
<tr><td style="text-align:left">

“이 귀속이 X를 설명한다”

</td><td style="text-align:left">

기준점과 그것을 고른 근거 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[46.3.6항](../ch46/46-3.md#subsec-46-3-6)

</td></tr>
<tr><td style="text-align:left">

“이 회로가 Y를 계산한다”

</td><td style="text-align:left">

개입 실험, 반증 가능한 예측, 절제 세기 훑기 <span style="color:#D55E00"><strong>&#91;개입&#93;</strong></span>

</td><td style="text-align:center">

[47.6.1항](../ch47/47-6.md#subsec-47-6-1)

</td></tr>
<tr><td style="text-align:left">

“이 방향이 특징을 담는다”

</td><td style="text-align:left">

무작위 방향 대조군의 개입 효과 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[47.3.6항](../ch47/47-3.md#subsec-47-3-6)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>강건성 — [48](../ch48/index.md)$\cdot$[49장](../ch49/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“이 방어가 강건하다”

</td><td style="text-align:left">

위협 모델, 공격 세기(걸음$\cdot$재시작), 적응적 공격 결과 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[48.6.7항](../ch48/48-6.md#subsec-48-6-7)

</td></tr>
<tr><td style="text-align:left">

“인증 반경이 R이다”

</td><td style="text-align:left">

$\sigma$, 표본 수 $n$, 반경 상한, 무엇을 공격했는지 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[48.5.7항](../ch48/48-5.md#subsec-48-5-7)

</td></tr>
<tr><td style="text-align:left">

“분포 변화에 강건하다”

</td><td style="text-align:left">

어느 유형인지(공변량$\cdot$레이블$\cdot$개념)와 그 근거 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[49.1.7항](../ch49/49-1.md#subsec-49-1-7)

</td></tr>
<tr><td style="text-align:left">

“중요도 가중으로 보정했다”

</td><td style="text-align:left">

ESS, 최대 가중치, 절단 문턱, 지지집합 겹침 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[49.2.7항](../ch49/49-2.md#subsec-49-2-7)

</td></tr>
<tr><td style="text-align:left">

“도메인 일반화를 개선했다”

</td><td style="text-align:left">

모델 선택 규약과 같은 규약의 ERM 기준선 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[49.5.6항](../ch49/49-5.md#subsec-49-5-6)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>불확실성 — [50장](../ch50/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“불확실성 추정이 좋다”

</td><td style="text-align:left">

동일 계산 예산($M$), 두 기준(데이터가 늘면 주는가 / 데이터 밖에서 커지는가) <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[50.5.6항](../ch50/50-5.md#subsec-50-5-6)

</td></tr>
<tr><td style="text-align:left">

“잘 보정되었다”

</td><td style="text-align:left">

ECE의 구간 수와 방식, 적정 채점 규칙, 부분군별 ECE <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[50.6.4항](../ch50/50-6.md#subsec-50-6-4)

</td></tr>
<tr><td style="text-align:left">

“$90\%$를 보장한다”

</td><td style="text-align:left">

$\alpha$, 부적합 점수, $n_\mathrm{cal}$, 집합 크기, 빈 집합 비율, 그룹별 포괄 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[50.7.4항](../ch50/50-7.md#subsec-50-7-4)

</td></tr>
<tr><td style="text-align:left">

“거부로 정확도를 올렸다”

</td><td style="text-align:left">

포괄률, 남은 분포의 변화, 거부 표본의 처리 경로 <span style="color:#D55E00"><strong>&#91;개입&#93;</strong></span>

</td><td style="text-align:center">

[50.8.6항](../ch50/50-8.md#subsec-50-8-6)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>공정성 — [51장](../ch51/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“이 모델은 공정하다”

</td><td style="text-align:left">

어느 계열인지, 나머지 두 계열의 값, 그 계열을 고른 근거 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[51.1.5항](../ch51/51-1.md#subsec-51-1-5)

</td></tr>
<tr><td style="text-align:left">

“보호 속성을 쓰지 않았다”

</td><td style="text-align:left">

특징만으로 $A$를 맞히는 정확도 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[51.4.5항](../ch51/51-4.md#subsec-51-4-5)

</td></tr>
<tr><td style="text-align:left">

“최악 집단을 개선했다”

</td><td style="text-align:left">

집단 정의와 근거, 평가 분포, 평균 성능의 손실 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[51.5.7항](../ch51/51-5.md#subsec-51-5-7)

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>프라이버시 — [52장](../ch52/index.md)</em>

</td></tr>
<tr><td style="text-align:left">

“프라이버시가 보호된다”

</td><td style="text-align:left">

위협 모델과 그 아래의 정량적 값, TPR@low-FPR <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[52.1.3항](../ch52/52-1.md#subsec-52-1-3)

</td></tr>
<tr><td style="text-align:left">

“기억되지 않았다”

</td><td style="text-align:left">

노출도와 후보 공간의 크기(추출 성공 여부가 아니라) <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[52.2.7항](../ch52/52-2.md#subsec-52-2-7)

</td></tr>
<tr><td style="text-align:left">

“DP를 적용했다”

</td><td style="text-align:left">

$(\nu,c,B,T,q)$, 회계 방법, 집단별 성능 <span style="color:#009E73"><strong>&#91;명세&#93;</strong></span>

</td><td style="text-align:center">

[52.4.7항](../ch52/52-4.md#subsec-52-4-7)

</td></tr>
<tr><td style="text-align:left">

“합성 데이터라 안전하다”

</td><td style="text-align:left">

원본 표본에 대한 공격 결과 <span style="color:#0072B2"><strong>&#91;대조군&#93;</strong></span>

</td><td style="text-align:center">

[52.5.3항](../ch52/52-5.md#subsec-52-5-3)

</td></tr>
</tbody>
</table>
</div>

표를 세로로 훑으면 규칙이 하나 보인다. <strong><span style="color:#009E73"><strong>&#91;명세&#93;</strong></span> 이 열한 번으로 가장 많다.</strong> 이 부의 주제들에서 가장 흔한 실패는 틀린 계산이 아니라 <em>밝히지 않은 선택</em>이고, 그래서 재현이 되지 않는다.

## 오개념 사전 8선 {#s-2}

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:center">

<strong>&#35;</strong>

</th><th style="text-align:left">

<strong>오해</strong>

</th><th style="text-align:left">

<strong>어디를 보라</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:center">

1

</td><td style="text-align:left">

귀속 지도가 예쁘면 설명이 정확한 것이다

</td><td style="text-align:left">

[46.5.7항](../ch46/46-5.md#subsec-46-5-7), [46.8절](../ch46/46-8.md)

</td></tr>
<tr><td style="text-align:center">

2

</td><td style="text-align:left">

통합 기울기는 기준점과 무관한 객관적 귀속을 준다

</td><td style="text-align:left">

[46.3.7항](../ch46/46-3.md#subsec-46-3-7)

</td></tr>
<tr><td style="text-align:center">

3

</td><td style="text-align:left">

섀플리 값은 인과적 기여를 알려 준다

</td><td style="text-align:left">

[46.4.6항](../ch46/46-4.md#subsec-46-4-6)

</td></tr>
<tr><td style="text-align:center">

4

</td><td style="text-align:left">

적대적 강건성을 높이면 자연 강건성도 좋아진다

</td><td style="text-align:left">

[48.8.6항](../ch48/48-8.md#subsec-48-8-6)

</td></tr>
<tr><td style="text-align:center">

5

</td><td style="text-align:left">

적합성 예측은 개별 예측에 대한 보장을 준다

</td><td style="text-align:left">

[50.7.6항](../ch50/50-7.md#subsec-50-7-6)

</td></tr>
<tr><td style="text-align:center">

6

</td><td style="text-align:left">

세 공정성 지표를 모두 만족시키는 알고리즘을 만들면 된다

</td><td style="text-align:left">

[51.2.6항](../ch51/51-2.md#subsec-51-2-6)

</td></tr>
<tr><td style="text-align:center">

7

</td><td style="text-align:left">

멤버십 추론 정확도 $51\%$면 안전하다

</td><td style="text-align:left">

[52.1.6항](../ch52/52-1.md#subsec-52-1-6)

</td></tr>
<tr><td style="text-align:center">

8

</td><td style="text-align:left">

합성 데이터를 쓰면 프라이버시가 보장된다

</td><td style="text-align:left">

[52.5.3항](../ch52/52-5.md#subsec-52-5-3)

</td></tr>
</tbody>
</table>
</div>

여덟 오해가 두 무리로 갈린다. 1–3은 <strong>설명이 무엇을 뜻하는지</strong>에 대한 오해이고, 4–8은 <strong>보장이 무엇을 뜻하는지</strong>에 대한 오해다. 뒤의 다섯 가운데 5와 7은 같은 구조다. <em>평균에 대한 진술을 개별에 대한 진술로 읽는 것</em>이 그것이다.

## 이 부의 계산 다섯 개 {#s-3}

<strong>손으로 해 보지 않으면 이 부를 읽은 것이 아니다.</strong> 다섯 계산은 서로 독립이며, 각각 한 장의 중심에 있다.

<ol class="dl-list">
<li>

<strong>통합 기울기의 완전성 공리</strong>([46.2.1항](../ch46/46-2.md#subsec-46-2-1)). 경로 적분이 왜 정확히 $f(x)-f(x')$로 합해지는지. 그리고 이산화가 그 등식을 얼마나 깨는지($O(1/m)$, 이론 예측 $O(1/m^2)$ 아님).

</li>
<li>

<strong>무작위 평활의 인증 반경</strong>([48.5.2항](../ch48/48-5.md#subsec-48-5-2)). 네이만–피어슨에서 $R=\tfrac{\sigma}{2}(\Phi^{-1}(\underline{p_A})-\Phi^{-1}(\overline{p_B}))$가 나오는 과정, 그리고 표본 수가 만드는 상한 $R_{\max}\approx\sigma\sqrt{2\ln n}$.

</li>
<li>

<strong>불확실성 분해</strong>([50.1.1항](../ch50/50-1.md#subsec-50-1-1)). 예측 엔트로피 $=$ 우연적 $+$ 인식적. 상호정보의 정의에서 두 줄이면 나오지만, <em>읽는 법</em>이 어려운 식이다.

</li>
<li>

<strong>적합성 예측의 유한표본 포괄 보장</strong>([50.7.1항](../ch50/50-7.md#subsec-50-7-1)). 교환 가능성만 쓰는 증명. $n+1$ 개 순위가 균등하다는 것에서 $k/(n{+}1)$이라는 산수가 나온다.

</li>
<li>

<strong>공정성 상충 불가능성</strong>([51.2.1항](../ch51/51-2.md#subsec-51-2-1)). 숄데초바 항등식 $\mathrm{FPR}=\tfrac{p}{1-p}\cdot\tfrac{1-\mathrm{PPV}}{\mathrm{PPV}}(1-\mathrm{FNR})$에서 두 줄. 그리고 독립$\wedge$분리의 별도 증명에서는 <strong>두 정리의 탈출구가 다르다</strong>는 것까지가 이 계산의 요점이다.

</li>
</ol>

다섯에 더해 둘을 덧붙여 둔다. <strong>온도 스케일링이 정확도를 바꾸지 않음</strong>([50.6.2항](../ch50/50-6.md#subsec-50-6-2))과 <strong>DP 잡음의 민감도 유도</strong>([52.3.4항](../ch52/52-3.md#subsec-52-3-4))는 각각 세 줄이지만, 이 부에서 가장 자주 쓰이는 세 줄이다.

## 자기 점검 22문항 {#s-4}

### 유도 7 {#s-5}

<ol class="dl-list">
<li>

위의 다섯 계산.

</li>
<li>

&#91;6.&#93; 온도 스케일링이 $\arg\max$를 보존함을 보이고, 이진에서 순위까지 보존됨을, 그리고 $K>2$에서는 순위 보존이 <em>보장되지 않음</em>을 반례로 보여라([50.6.2항](../ch50/50-6.md#subsec-50-6-2)).

</li>
<li>

&#91;7.&#93; 표본별 기울기를 $c$로 절단하면 $\ell_2$ 민감도가 $c$ 임을 보이고, 배치 평균에 실리는 잡음이 $\nu c/B$ 임을 유도하라. 그리고 $c$가 $\varepsilon$에 들어가지 않는 이유를 설명하라([52.4.4항](../ch52/52-4.md#subsec-52-4-4)).

</li>
</ol>

### 계산 5 {#s-6}

<ol class="dl-list">
<li>

ECE의 구간 의존성. 같은 예측의 ECE가 구간 수에 따라 얼마나 달라지는지, 그리고 그 편향이 $O(\sqrt{B/n})$인 이유([50.6.4항](../ch50/50-6.md#subsec-50-6-4)).

</li>
<li>

유효 표본 크기. $\mathrm{ESS}/n\approx e^{-\delta^2 d}$를 유도하고 $d=10,\delta=0.5$에서 계산하라([49.2.2항](../ch49/49-2.md#subsec-49-2-2)).

</li>
<li>

인증 반경. $\sigma$와 $n$을 주고 $R_{\max}$를 계산하라([48.5.7항](../ch48/48-5.md#subsec-48-5-7)).

</li>
<li>

거부 임곗값. 비용 행렬 $(C_\mathrm{FP},C_\mathrm{FN},C_\mathrm{rej})$에서 거부 구간을 유도하라([50.8.4항](../ch50/50-8.md#subsec-50-8-4)).

</li>
<li>

기저율 차이와 지표 충돌. $p_0=0.3$, $p_1=0.7$, 승산 균등에서 PPV 격차를 계산하라([51.2.4항](../ch51/51-2.md#subsec-51-2-4)).

</li>
</ol>

### 진단 5 {#s-7}

<ol class="dl-list">
<li>

기울기 가림 판별. 세 신호를 적고, BPDA로 확인하는 절차를 쓰라([48.6.2항](../ch48/48-6.md#subsec-48-6-2)).

</li>
<li>

분포 변화 유형 판별. 세 유형 가운데 <em>확인 불가능한</em> 것이 무엇이고 왜인지([49.1.3항](../ch49/49-1.md#subsec-49-1-3)).

</li>
<li>

지름길 탐지. 최악 집단 성능이 무너졌을 때 지름길이 원인임을 확인할 대조군을 설계하라([51.5.5항](../ch51/51-5.md#subsec-51-5-5)).

</li>
<li>

부분군 보정 실패. 전체 ECE가 작은데 부분군에서 큰 경우를 구성하고, 그것이 온도 스케일링으로 고쳐지지 않는 이유를 쓰라([50.6.6항](../ch50/50-6.md#subsec-50-6-6)).

</li>
<li>

특징 분할. SAE 사전을 키웠을 때 새 원소가 기존 원소의 분할인지 새 특징인지 가르는 검사를 설계하라([47.3.5항](../ch47/47-3.md#subsec-47-3-5)).

</li>
</ol>

### 설계 5 {#s-8}

<ol class="dl-list">
<li>

위생 검사 프로토콜. 귀속 방법에 걸 무작위화 검사 두 가지와 통과 기준([46.8절](../ch46/46-8.md)).

</li>
<li>

적응적 공격. 주어진 방어에 대해 무엇을 바꿔 다시 공격할지([48.6.3항](../ch48/48-6.md#subsec-48-6-3)).

</li>
<li>

반증 가능한 해석 주장. 회로 가설에서 예측을 뽑아 실패할 수 있게 만드는 절차([47.6.1항](../ch47/47-6.md#subsec-47-6-1)).

</li>
<li>

공정성 지표 선택 근거. 응용 하나를 고르고, 세 계열 가운데 무엇을 포기할지와 그 근거를 한 쪽에 적어라([51.2.3항](../ch51/51-2.md#subsec-51-2-3)).

</li>
<li>

위협 모델 명세. 프라이버시 방어를 고르기 전에 적어야 할 네 항목([52.5.4항](../ch52/52-5.md#subsec-52-5-4)).

</li>
</ol>

## 미해결 목록 {#s-9}

<ul class="dl-list">
<li>

귀속 방법을 평가할 참 기준을 어떻게 정의할 것인가. 이 부는 <em>정답을 아는 장난감 과제</em>로 우회했고, 그 우회가 실제 데이터로 옮겨지지 않는다.

</li>
<li>

기계적 해석을 대규모 모델로 확장할 수 있는가. [47장](../ch47/index.md)의 세 장난감 계에서 성립한 절차가 규모에서도 성립한다는 근거가 아직 없다.

</li>
<li>

강건성–정확도 교환이 근본적인가 데이터 부족의 문제인가. [48.4.5항](../ch48/48-4.md#subsec-48-4-5)에서 교환이 <em>나타나지 않았고</em>, [48.7.5항](../ch48/48-7.md#subsec-48-7-5)에서 표본 복잡도 격차는 실재했다. 두 관찰을 잇는 이론이 없다.

</li>
<li>

분포 변화 하에서 보정을 유지할 수 있는가. [50.6.7항](../ch50/50-6.md#subsec-50-6-7)의 순환(보정 확인에는 레이블이 필요하고, 레이블이 없어서 보정을 가정했다)을 기술로 닫는 방법이 알려져 있지 않다.

</li>
<li>

세 공정성 지표 중 어느 것을 언제 써야 하는가. <strong>기술이 답할 수 없는 질문이다.</strong> 이 부가 답하지 않기로 한 유일한 항목이며, 그 사실 자체가 결론이다.

</li>
<li>

프라이버시$\cdot$공정성$\cdot$효용을 동시에 개선할 수 있는가. [52.5.5항](../ch52/52-5.md#subsec-52-5-5)에서 네 설정 가운데 어느 것도 세 축을 동시에 이기지 못했고, 조합의 결과를 각각에서 예측할 수도 없었다.

</li>
</ul>

## 일곱 장의 연결 지도 {#s-10}

<div class="dl-table">
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>여기서 심은 것</strong>

</th><th style="text-align:left">

<strong>저기서 갚는 곳</strong>

</th><th style="text-align:left">

<strong>무엇이 드러나는가</strong>

</th></tr>
</thead>
<tbody>
<tr><td style="text-align:left">

[46.8절](../ch46/46-8.md) 위생 검사

</td><td style="text-align:left">

[48.6.7항](../ch48/48-6.md#subsec-48-6-7) 적응적 공격

</td><td style="text-align:left">

둘 다 <em>대조군 없는 주장</em>을 막는 장치

</td></tr>
<tr><td style="text-align:left">

[48.8.2항](../ch48/48-8.md#subsec-48-8-2) 질감–형태 단서

</td><td style="text-align:left">

[49.3.1항](../ch49/49-3.md#subsec-49-3-1) 지름길

</td><td style="text-align:left">

같은 현상의 두 이름

</td></tr>
<tr><td style="text-align:left">

[49.3.5항](../ch49/49-3.md#subsec-49-3-5) 인위적 지름길

</td><td style="text-align:left">

[51.5.1항](../ch51/51-5.md#subsec-51-5-1) 그룹 DRO

</td><td style="text-align:left">

강건성 문제가 공정성 문제로

</td></tr>
<tr><td style="text-align:left">

[49.6.6항](../ch49/49-6.md#subsec-49-6-6) 보정의 순환

</td><td style="text-align:left">

[50.6.7항](../ch50/50-6.md#subsec-50-6-7) 분포 변화와 보정

</td><td style="text-align:left">

감시와 불확실성이 서로를 가정

</td></tr>
<tr><td style="text-align:left">

[50.6.6항](../ch50/50-6.md#subsec-50-6-6) 부분군 보정

</td><td style="text-align:left">

[51.1.5항](../ch51/51-1.md#subsec-51-1-5) 세 계열

</td><td style="text-align:left">

주변부 지표의 한계가 공정성에서 반복

</td></tr>
<tr><td style="text-align:left">

[50.8.7항](../ch50/50-8.md#subsec-50-8-7) 거부된 표본

</td><td style="text-align:left">

[51.5.7항](../ch51/51-5.md#subsec-51-5-7) 집단 정의

</td><td style="text-align:left">

거부가 특정 집단에 몰릴 수 있다

</td></tr>
<tr><td style="text-align:left">

[51.3.7항](../ch51/51-3.md#subsec-51-3-7) 보호 속성 수집

</td><td style="text-align:left">

[52.5.6항](../ch52/52-5.md#subsec-52-5-6) 익명화

</td><td style="text-align:left">

공정성과 프라이버시의 직접 충돌

</td></tr>
<tr><td style="text-align:left">

[51.6.2항](../ch51/51-6.md#subsec-51-6-2) DP와 소수 집단

</td><td style="text-align:left">

[52.4.6항](../ch52/52-4.md#subsec-52-4-6) 롱테일

</td><td style="text-align:left">

[39.1.2항](../ch39/39-1.md#subsec-39-1-2)과 정면으로 부딪히는 자리

</td></tr>
</tbody>
</table>
</div>

마지막 두 줄이 이 부에서 가장 단단한 매듭이다. <strong>공정성을 재려면 보호 속성을 모아야 하고, 프라이버시를 지키려면 드문 것을 지워야 하는데, 드문 것이 곧 소수 집단이다.</strong> 세 요구가 같은 데이터 위에서 서로를 방해하고, 어느 것도 다른 것의 언어로 번역되지 않는다.

<div class="dl-box dl-kaobox">
<div class="dl-box-title">8부를 닫는 문장</div>

<strong>신뢰성은 단일 지표가 아니라 목표들의 집합이며, 그 사이의 교환을 명시하는 것이 최소 요건이다.</strong><br>  [46장](../ch46/index.md) 첫머리에서 이 문장을 걸었고 [52.5.7항](../ch52/52-5.md#subsec-52-5-7)에서 회수했다. 일곱 장이 각각의 언어로 같은 것을 확인했으므로, 이 부를 한 문장으로 압축하면 그것이 남는다. 그리고 이 문장이 <em>최소</em> 요건이라는 점을 기억해야 한다. 교환을 명시하는 것은 시작이지 끝이 아니다.

</div>

다음 부는 규모로 간다. 여기서 다룬 모든 것이 <em>작은 모델에서 정확히 잴 수 있는 자리</em>를 골라 확인한 것이었고, [9부](../index.md#part9)는 그 확인들이 규모에서 어떻게 되는지, 그리고 규모 자체가 만드는 새 문제들이 무엇인지를 다룬다.

</div>
