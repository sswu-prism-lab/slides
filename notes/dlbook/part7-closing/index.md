---
title: "7부 마무리"
pdf: false
---

<script setup>
import { withBase } from 'vitepress'
</script>

<div class="dlbook">

<div class="dl-pagebar">

[딥러닝의 이론적 배경](../index.md) · <a :href="withBase('/dlbook/pdf/DLBook.pdf')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>

</div>

# 7부 마무리 {#top}

[7부](../index.md#part7)는 여섯 장에 걸쳐 하나의 규율을 학습했다. <strong>모든 대응에 등급을 붙이라.</strong> 물리의 언어는 강력하고 아름다워서 유비를 유도로 착각하기 쉽고, 이 부의 존재 이유가 바로 그 착각을 막는 데 있었다.

성적표를 먼저 적는다. <strong>여섯 장에서 <span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span> 등급으로 확립된 대응은 여덟이다.</strong> 각 장의 사전 표에는 <span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span> 줄이 더 많지만, 상태와 파라미터, 결합과 가중치처럼 정의를 옮겨 적은 이름의 대응은 세지 않았다. 한쪽의 정리나 알고리즘이 추가 가정 없이 다른 쪽의 식이 되는 대응만 셌다. 자유 에너지와 음의 로그 증거([40.4.1항](../ch40/40-4.md#subsec-40-4-1)), 깁스–보고류보프와 ELBO([40.3.2항](../ch40/40-3.md#subsec-40-3-2)), 최대엔트로피와 지수족([41.2.1항](../ch41/41-2.md#subsec-41-2-1)), 최대엔트로피와 최대우도의 쌍대성([41.3.1항](../ch41/41-3.md#subsec-41-3-1)), 볼츠만 학습과 EBM 학습([42.3.2항](../ch42/42-3.md#subsec-42-3-2)), 현대 홉필드와 소프트맥스 어텐션([42.6.3항](../ch42/42-6.md#subsec-42-6-3)), 캐비티 방정식과 신념 전파([43.5.2항](../ch43/43-5.md#subsec-43-5-2)), 그리고 초기화 가중치의 스펙트럼과 마르첸코–파스투르 법칙([44.3.1항](../ch44/44-3.md#subsec-44-3-1)). <strong>이 여덟은 수학적으로 같은 것이며 그래서 안전하게 옮겨 쓸 수 있다.</strong>

나머지는 전부 <span style="color:#009E73"><strong>&#91;유도&#93;</strong></span> 이거나 <span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span> 이다. 그리고 이 부가 실제로 한 일은 그 등급을 매긴 것이 아니라 <strong>각 등급이 요구하는 가정을 낱낱이 적고 그 가정이 깨지는 자리를 측정한 것</strong>이다. 평균장은 배위수 극한에서만 정확하고([명제&nbsp;43.1.2](../ch43/43-1.md#prop-43-1-3-limit)), 신호 전파 이론은 초기화 시점에만 성립하며([43.4.6항](../ch43/43-4.md#subsec-43-4-6)), SGD의 정상 분포는 등방 잡음일 때만 깁스가 되고([정리&nbsp;45.2.2](../ch45/45-2.md#thm-45-2-3-stat)), 재규격화군 대응은 첫 조건부터 어긋난다([45.5.6항](../ch45/45-5.md#subsec-45-5-6)).

이 부가 남긴 습관이 하나 더 있다. <strong>재기 쉬운 지표일수록 검증 절차를 함께 세운다.</strong> [알고리즘&nbsp;44.1](../ch44/44-3.md#alg-44-3-2-plfit)에서 시작해 [알고리즘&nbsp;45.1](../ch45/45-4.md#alg-45-4-1-plfit)에서 완성된 멱법칙 검사 절차가 그것이고, 이 절차는 [7부](../index.md#part7) 밖에서도 쓰인다([표 45.4](../ch45/45-4.md#tab-45-4-6-apply)).

이 마무리는 여섯 부분이다. 대응 등급표, 오개념 사전 여섯, 반드시 손으로 해야 할 계산 다섯, 자기 점검 열여섯 문항, 미해결 목록, 그리고 여섯 장의 연결 지도다.

## 대응 등급표 {#s-1}

이 부의 핵심 산출물이다. <strong>독자는 이 표를 가리고 스스로 등급을 매길 수 있어야 한다.</strong> 그것이 이 부의 최종 평가 문항이기도 하다([판정 넷](#p7-judge)).

<div class="dl-table" id="tab-p7-grades">
<div class="dl-table-cap">

<span class="dl-cap-label">표 45.6</span> [7부](../index.md#part7)의 대응 등급표. <strong>셋째 칸이 없으면 이 표는 쓸모가 없다</strong> — 등급은 조건과 함께여야 뜻을 갖는다. 마지막 묶음의 다섯이 이 부가 가장 조심하라고 말한 것들이다.

</div>
<table class="dl-tabular">
<thead>
<tr><th style="text-align:left">

<strong>대응</strong>

</th><th style="text-align:center">

<strong>등급</strong>

</th><th style="text-align:left">

<strong>근거와 조건</strong>

</th></tr>
</thead>
<tbody>
<tr><td colspan="3" style="text-align:left">

<em>수학적으로 같은 것</em>

</td></tr>
<tr><td style="text-align:left">

자유 에너지 $\leftrightarrow$ 음의 로그 증거

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[40.4.1항](../ch40/40-4.md#subsec-40-4-1). 조건 없음

</td></tr>
<tr><td style="text-align:left">

깁스–보고류보프 $\leftrightarrow$ ELBO

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[40.3.2항](../ch40/40-3.md#subsec-40-3-2). 같은 부등식

</td></tr>
<tr><td style="text-align:left">

최대엔트로피 $\leftrightarrow$ 지수족

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[41.2.1항](../ch41/41-2.md#subsec-41-2-1). [1부](../index.md#part1)의 손실 표를 설명

</td></tr>
<tr><td style="text-align:left">

최대엔트로피 $\leftrightarrow$ 최대우도

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[41.3.1항](../ch41/41-3.md#subsec-41-3-1). 볼록 쌍대성

</td></tr>
<tr><td style="text-align:left">

볼츠만 학습 $\leftrightarrow$ EBM 학습

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[42.3.2항](../ch42/42-3.md#subsec-42-3-2). 같은 기울기

</td></tr>
<tr><td style="text-align:left">

캐비티 방정식 $\leftrightarrow$ 신념 전파(합–곱)

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[43.5.2항](../ch43/43-5.md#subsec-43-5-2). 같은 재귀

</td></tr>
<tr><td style="text-align:left">

MP 벌크 $\leftrightarrow$ 초기화 스펙트럼

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[44.3.1항](../ch44/44-3.md#subsec-44-3-1). 성분이 독립일 때

</td></tr>
<tr><td style="text-align:left">

현대 홉필드 $\leftrightarrow$ 어텐션

</td><td style="text-align:center">

<span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span>

</td><td style="text-align:left">

[42.6.3항](../ch42/42-6.md#subsec-42-6-3). $W_Q=W_K=W_V=I$, 단일 머리

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>명시된 가정 아래 유도됨</em>

</td></tr>
<tr><td style="text-align:left">

가드너 용량 $\leftrightarrow$ 저장 한계

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[42.5절](../ch42/42-5.md). 무작위 패턴, 복제법

</td></tr>
<tr><td style="text-align:left">

평균장 신호 전파 $\leftrightarrow$ 깊이 예산

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[43.4절](../ch43/43-4.md). 무한 폭, 초기화 시점

</td></tr>
<tr><td style="text-align:left">

캐비티/AMP $\leftrightarrow$ 희소 복원

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[43.5.3항](../ch43/43-5.md#subsec-43-5-3). i.i.d. 가우시안 행렬

</td></tr>
<tr><td style="text-align:left">

가우스–뉴턴 계수 $\leftrightarrow$ 헤시안 벌크

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[정리&nbsp;44.4.1](../ch44/44-4.md#thm-44-4-1-rank). 상한이 포화

</td></tr>
<tr><td style="text-align:left">

자유 곱 $\leftrightarrow$ 층 쌓기

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[44.5.1항](../ch44/44-5.md#subsec-44-5-1). 층 간 자유 독립

</td></tr>
<tr><td style="text-align:left">

SGD $\leftrightarrow$ 랑주뱅 방정식

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[45.2절](../ch45/45-2.md). 작은 $\eta$, 가우시안 잡음, 걸음 독립

</td></tr>
<tr><td style="text-align:left">

$\eta/B$ $\leftrightarrow$ 정상 분포의 폭

</td><td style="text-align:center">

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span>

</td><td style="text-align:left">

[명제&nbsp;45.3.1](../ch45/45-3.md#prop-45-3-1-temp). 잡음 구조 고정

</td></tr>
<tr><td colspan="3" style="text-align:left">

<em>형식이 닮았으나 검증되지 않음</em>

</td></tr>
<tr><td style="text-align:left">

손실 지형 $\leftrightarrow$ 스핀 유리

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span>

</td><td style="text-align:left">

[42.4.6항](../ch42/42-4.md#subsec-42-4-6). 가정이 실제 망에서 미성립

</td></tr>
<tr><td style="text-align:left">

무거운 꼬리 $\leftrightarrow$ 암묵적 정칙화

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span>

</td><td style="text-align:left">

[44.3.7항](../ch44/44-3.md#subsec-44-3-7). 상관만, 인과 미확립

</td></tr>
<tr><td style="text-align:left">

$\eta/B$ $\leftrightarrow$ 깁스 온도

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span>

</td><td style="text-align:left">

[45.3.6항](../ch45/45-3.md#subsec-45-3-6). 등방 잡음 조건 미성립

</td></tr>
<tr><td style="text-align:left">

층 $\leftrightarrow$ 재규격화군

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span>

</td><td style="text-align:left">

[45.5.7항](../ch45/45-5.md#subsec-45-5-7). (P1)부터 어긋남

</td></tr>
<tr><td style="text-align:left">

창발 $\leftrightarrow$ 상전이

</td><td style="text-align:center">

<span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span>

</td><td style="text-align:left">

[36.5.6항](../ch36/36-5.md#subsec-36-5-6). 열역학 극한 부재

</td></tr>
</tbody>
</table>
</div>

<strong>표를 만들며 배운 것이 하나 있다.</strong> <span style="color:#009E73"><strong>&#91;유도&#93;</strong></span> 와 <span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span> 의 경계가 고정되어 있지 않다는 것이다. “$\eta/B$가 온도다”는 무엇에 대한 진술인가에 따라 <span style="color:#009E73"><strong>&#91;유도&#93;</strong></span> 이기도 하고 <span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span> 이기도 하다([45.3.6항](../ch45/45-3.md#subsec-45-3-6)). <strong>등급은 문장에 붙는 것이지 개념에 붙는 것이 아니다.</strong>

## 오개념 사전 여섯 {#s-2}

<strong class="dl-para">오해 하나: SGD의 정상 분포는 깁스 분포다.</strong>  가장 널리 퍼진 오해이고, 이 부가 계산으로 잘라 낸 것이다. [정리&nbsp;45.2.2](../ch45/45-2.md#thm-45-2-3-stat)이 조건을 준다. 정상 공분산이 $\Sigma=TH^{-1}$이 되려면 리아푸노프 방정식에서 $\frac{\eta}{B}C=2TI$, 즉 <strong>잡음 공분산이 등방</strong>이어야 한다. 그런데 실제 SGD의 잡음은 최솟값 근처에서 피셔 정보에 가까워 헤시안에 비례한다. 실측에서 헤시안 조건수가 $20$일 때 깁스 예측과의 어긋남도 $21.5$배이며 평평한 방향에서 특히 크다<sup class="dl-fnref"><a href="#fn-1" id="fnref-1">&#42;</a></sup>. <strong>맞는 문장은 “$\eta/B$가 정상 분포의 폭을 정한다”까지이고, 그 분포의 <em>형태</em>에 대해서는 아무 말도 하지 않는다.</strong>

<strong class="dl-para">오해 둘: 손실 지형은 스핀 유리다.</strong>  유비가 요구하는 가정 다섯 가운데 실제 망에서 성립하는 것이 거의 없다([42.4.3항](../ch42/42-4.md#subsec-42-4-3)). 그리고 스핀 유리의 일반 그림을 손실 지형에 그대로 옮기면 [4.4.5항](../ch04/4-4.md#subsec-4-4-5)과 정면으로 충돌한다. 한쪽은 “고차원에서 나쁜 국소 극소는 문제가 아니다”라 하고 다른 쪽은 “골짜기가 지수적으로 많고 거기에 갇힌다”고 한다. 대응 논문 자신은 낮은 극소들이 비슷하게 좋다는 쪽, 곧 앞의 결론을 냈다는 점도 함께 적어 둔다. 실측에서 SK 계의 국소 최솟값이 $n=10\to30$에 $3\to56$개로 늘었다<sup class="dl-fnref"><a href="#fn-2" id="fnref-2">†</a></sup>. <strong>화해 시도 셋을 나란히 두었고 미해결로 남겼다.</strong>

<strong class="dl-para">오해 셋: 딥러닝의 “평균장 극한”과 물리의 평균장은 같은 것이다.</strong>  같은 이름의 서로 다른 극한이다. 물리는 <em>배위수</em>를 무한대로 보내고 딥러닝은 <em>폭</em>을 무한대로 보낸다. 게다가 딥러닝 안에서도 “평균장 극한”과 “평균장 매개화”가 다른 규격을 가리킨다([표 43.1](../ch43/43-1.md#tab-43-1-7-two)). 실측에서 두 손잡이의 요동 감소 기울기가 $-0.73$과 $-0.42$로 같은 자릿수인데, <strong>그 유사성이 두 극한을 같다고 말할 근거는 못 된다</strong>. 줄어드는 대상 자체가 다르기 때문이다<sup class="dl-fnref"><a href="#fn-3" id="fnref-3">‡</a></sup>.

<strong class="dl-para">오해 넷: 어텐션은 홉필드 망이다.</strong>  현대 홉필드의 갱신과 소프트맥스 어텐션이 <em>수식으로</em> 같은 것은 사실이고 실측에서 출력 차이가 $5.6\times10^{-16}$이다. 그러나 그 동일성은 $W_Q=W_K=W_V=I$이고 머리가 하나일 때만이다. <strong>사영을 하나만 넣어도 복원률이 $1.000$에서 $0.000$으로 떨어진다</strong>. 반면 사영 없이 머리를 여럿 두면 $1.000$이 유지된다<sup class="dl-fnref"><a href="#fn-4" id="fnref-4">§</a></sup>. 즉 읽기를 깨는 것은 머리 수가 아니라 사영이며, <strong>실제 트랜스포머는 사영을 쓴다.</strong>

<strong class="dl-para">오해 다섯: 로그–로그 직선은 멱법칙의 증거다.</strong>  로그정규의 로그밀도는 $\log x$의 이차식이고 이차항의 계수가 $-1/(2\sigma^2)$다. $\sigma$가 크면 곡률이 작아 넓은 구간에서 직선과 구별되지 않는다([식&nbsp;(45.15)](../ch45/45-4.md#eq-45-4-2-ln)). 실측에서 로그정규 표본이 $\alpha=2.21$이라는 그럴듯한 지수와 KS $0.045$라는 그럴듯한 적합을 준다. <strong>적합의 품질은 그 모델 안에서의 품질일 뿐이며 다른 모델이 더 나은지에 대해 아무 말도 하지 않는다</strong><sup class="dl-fnref"><a href="#fn-5" id="fnref-5">¶</a></sup>.

<strong class="dl-para">오해 여섯: 층은 재규격화군의 조대화 단계다.</strong>  [7부](../index.md#part7)에서 가장 매력적인 유비이고, 이 크기의 실험에서 지지되지 않는다. 검증 가능한 명제로 번역하면 다섯이 나오고([45.5.2항](../ch45/45-5.md#subsec-45-5-2)) <strong>첫 조건부터 어긋난다</strong>. 재규격화군은 정의상 <em>하나의</em> 변환을 되풀이하는 것인데, 학습된 망에서 이웃 층의 커널 코사인 유사도가 평균 $0.024$로 거의 직교한다. 상관 길이의 축소 비도 층마다 다르고($0.29$–$1.51$) 한 층을 반복해도 고정점이 나오지 않는다<sup class="dl-fnref"><a href="#fn-6" id="fnref-6">‖</a></sup>. <strong>그리고 확립된 대응은 전부 “재규격화군을 하도록 설계한 계”였다</strong>([45.5.4항](../ch45/45-5.md#subsec-45-5-4)).

## 이 부의 계산 다섯 {#s-3}

반드시 손으로 끝까지 해 보아야 하는 유도다. 나머지는 건너뛰어도 이 다섯은 아니다.

<strong class="dl-para">하나 — 자유 에너지 = 음의 로그 증거.</strong>  $-\log p(D)=F$를 유도한다([40.4.1항](../ch40/40-4.md#subsec-40-4-1)). <strong>[7부](../index.md#part7)에서 가장 값어치 있는 <span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span> 대응</strong>이며, 베이지안 추론과 통계역학이 표기만 다른 같은 계산이라는 것을 보인다. 이 하나로 [5부](../index.md#part5)의 ELBO와 [7부](../index.md#part7)의 변분 원리가 이어진다.

<strong class="dl-para">둘 — 최대엔트로피 $\to$ 지수족.</strong>  제약 하 엔트로피 최대화에 라그랑주 승수를 넣으면 해가 $p\propto\exp(\sum\lambda_kf_k)$로 나온다([41.2.1항](../ch41/41-2.md#subsec-41-2-1)). <strong>[1부](../index.md#part1)의 손실 함수 표 전체가 이 한 계산에서 설명된다</strong> — 어떤 제약을 걸었느냐가 어떤 손실을 쓰느냐를 정한다.

<strong class="dl-para">셋 — 현대 홉필드 = 소프트맥스 어텐션.</strong>  에너지를 분해하고 오목–볼록 절차를 적용하면 갱신식이 $\Xi^\top\mathrm{softmax}(\beta\Xi x)$가 된다([42.6.3항](../ch42/42-6.md#subsec-42-6-3)). 세 단계이고 각 단계가 짧다. <strong>그리고 그 유도가 요구한 조건이 곧 유비의 경계</strong>라는 것을 마지막 단계에서 봐야 한다.

<strong class="dl-para">넷 — 평균장 $\chi$와 상관 길이.</strong>  $\chi=\sigma_w^2\mathbb{E}[\phi'^2]$와 $\xi=-1/\log\chi$를 유도한다([43.3.1항](../ch43/43-3.md#subsec-43-3-1), [43.3.4항](../ch43/43-3.md#subsec-43-3-4)). <strong>[7.4절](../ch07/7-4.md)과 글자 그대로 같은 계산</strong>이며, 같은 식을 두 번 다른 언어로 만나는 경험이 이 책의 설계다. 그리고 혼돈 상에서 이 공식이 음수를 준다는 것 — 어느 고정점의 이야기인지 확인해야 한다는 것 — 을 함께 배운다.

<strong class="dl-para">다섯 — 1차원 이징의 실제 재규격화군 변환.</strong>  홀수 자리를 합쳐 없애면 $\tanh K'=\tanh^2K$가 나온다([정리&nbsp;45.5.1](../ch45/45-5.md#thm-45-5-5-rg1d)). <strong>유비를 판정하기 위한 기준점</strong>이며, 이 계산을 해 보지 않고는 “층이 조대화 단계인가”를 물을 수 없다. 덤으로 [정리&nbsp;42.1.1](../ch42/42-1.md#thm-42-1-1-1d)을 다시 증명한다 — 유한 온도에 고정점이 없다는 것이 곧 상전이가 없다는 뜻이다.

## 자기 점검 열여섯 문항 {#s-4}

### 유도 여섯 {#s-5}

<ol class="dl-list">
<li>

에너지 기댓값 제약 하 최대엔트로피에서 볼츠만 분포를 유도하라. 승수 $\beta$가 왜 온도의 역수로 해석되는가([40.1.1항](../ch40/40-1.md#subsec-40-1-1))?

</li>
<li>

깁스–보고류보프 부등식을 유도하고, 등호가 성립하는 조건을 밝히라. 그것이 ELBO의 어느 항에 대응하는가([40.3.2항](../ch40/40-3.md#subsec-40-3-2))?

</li>
<li>

최대엔트로피 해가 지수족임을 유도하고, 제약을 하나 늘리면 손실 함수가 어떻게 바뀌는지 예를 들라([41.2.1항](../ch41/41-2.md#subsec-41-2-1)).

</li>
<li>

곱 형태 시행 분포로 자유 에너지를 최소화해 평균장 자기무모순 방정식을 유도하라. <strong>유도의 어느 단계에서 무엇을 버렸는가</strong>([43.1.1항](../ch43/43-1.md#subsec-43-1-1))?

</li>
<li>

교차엔트로피의 가우스–뉴턴 항의 계수가 $\min(P,n(C-1))$ 이하임을 증명하라. 표본 하나가 기여하는 벡터들이 왜 $C-1$차원만 치는가([정리&nbsp;44.4.1](../ch44/44-4.md#thm-44-4-1-rank))?

</li>
<li>

이차 손실에서 SGD의 정상 공분산이 리아푸노프 방정식의 해임을 보이고, 그것이 $TH^{-1}$이 되는 조건을 구하라([정리&nbsp;45.2.2](../ch45/45-2.md#thm-45-2-3-stat)).

</li>
</ol>

### 계산 넷 {#s-6}

<ol class="dl-list">
<li>

1차원 이징의 전달 행렬 고윳값을 구하고, 두 고윳값이 유한 온도에서 만나지 않음을 보이라([정리&nbsp;42.1.1](../ch42/42-1.md#thm-42-1-1-1d)).

</li>
<li>

신호 대 잡음 논증으로 비트 하나의 오류 확률을 계산하고, 오류 확률의 허용치를 바꾸면 용량 추정이 어떻게 움직이는지 보이라. 이 논증만으로는 $0.138N$이 나오지 않는 이유도 적으라([명제&nbsp;42.7.1](../ch42/42-7.md#prop-42-7-1-cap)).

</li>
<li>

$W\in\mathbb{R}^{512\times512}$에 허 초기화를 썼을 때 MP 벌크의 위쪽 끝을 계산하고, 이상치 판정선을 유한 크기 요동까지 고려해 세우라([연습&nbsp;44.3.1](../ch44/44-3.md#exercise-44-3-4)).

</li>
<li>

이중 우물 $U=a(x^2-1)^2$에서 크라머스 탈출 시간을 계산하고, 배치 크기를 두 배로 할 때 그 시간이 몇 배가 되는지 구하라([연습&nbsp;45.3.1](../ch45/45-3.md#exercise-45-3-4)).

</li>
</ol>

### 판정 넷 {#s-7}

<span id="p7-judge"></span>

<ol class="dl-list">
<li>

다음 네 주장에 <span style="color:#0072B2"><strong>&#91;동일&#93;</strong></span> / <span style="color:#009E73"><strong>&#91;유도&#93;</strong></span> / <span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span> 등급을 붙이고 근거를 한 문장씩 쓰라. (가) “어텐션은 홉필드 망이다” (나) “학습률과 배치의 비가 온도다” (다) “층은 조대화 단계다” (라) “변분 추론은 평균장이다”.

</li>
<li>

[표 45.6](#tab-p7-grades)에서 <span style="color:#009E73"><strong>&#91;유도&#93;</strong></span> 로 분류된 항목 하나를 골라, <strong>그 가정이 깨지면 결론이 어떻게 달라지는지</strong>를 구체적으로 쓰라.

</li>
<li>

어떤 논문이 “손실 지형이 스핀 유리와 같다”고 주장한다. <strong>그 주장을 반증하려면 무엇을 측정해야 하는가</strong>를 세 가지 적으라([그림 42.10](../ch42/42-4.md#fig-42-4-3-assume)의 가정 목록을 쓰라).

</li>
<li>

<span style="color:#009E73"><strong>&#91;유도&#93;</strong></span> 와 <span style="color:#D55E00"><strong>&#91;유비&#93;</strong></span> 을 가르는 기준이 “유도가 있는가”인데, 유도가 있어도 가정이 실제로 성립하지 않으면 어느 쪽인가? <strong>$\eta/B$의 온도 대응을 예로 들어 답하라</strong>([45.3.6항](../ch45/45-3.md#subsec-45-3-6)).

</li>
</ol>

### 반증 둘 {#s-8}

<ol class="dl-list">
<li>

로그정규에서 표본을 뽑아 멱법칙을 “발견”하라. [알고리즘&nbsp;45.1](../ch45/45-4.md#alg-45-4-1-plfit)의 1단계만 하면 무엇이 나오고, 2단계와 3단계 가운데 어느 쪽이 이 데이터를 잡아내는가([연습&nbsp;45.4.1](../ch45/45-4.md#exercise-45-4-4))?

</li>
<li>

평균장이 깨지는 설정을 구성하라. 긴즈부르크 판정으로 어느 차원$\cdot$어느 온도에서 깨지는지 예측하고, 그 예측을 확인하려면 <strong>무엇을 규격화해야 하는지</strong>를 밝히라([43.7.2항](../ch43/43-7.md#subsec-43-7-2), [43.7.5항](../ch43/43-7.md#subsec-43-7-5)).

</li>
</ol>

## 미해결 목록 여덟 {#s-9}

<ol class="dl-list">
<li>

<strong>복제법이 왜 옳은 답을 주는가.</strong> 가드너 용량 $\alpha_c=2$는 실측과 정확히 맞지만([42.5.6항](../ch42/42-5.md#subsec-42-5-6)) 그 유도는 $n\to0$이라는 정당화되지 않은 조작을 쓴다. 엄밀화는 일부 모델에서만 되어 있다.

</li>
<li>

<strong>손실 지형 충돌의 화해.</strong> [4.4.5항](../ch04/4-4.md#subsec-4-4-5)과 스핀 유리의 일반 그림([42.4.7항](../ch42/42-4.md#subsec-42-4-7))이 정면으로 부딪친다. “골짜기가 연결되어 있다”가 가장 유력한 화해이며 [40.5.6항](../ch40/40-5.md#subsec-40-5-6)과 이어진다.

</li>
<li>

<strong>딥러닝에 보편성 부류가 존재하는가.</strong> 임계 지수가 미시 세부에 무관해지는 현상이 학습에도 있는지([42.2.6항](../ch42/42-2.md#subsec-42-2-6)). 있다면 무엇이 그 부류를 정하는지.

</li>
<li>

<strong>딥러닝의 긴즈부르크 판정식.</strong> 판정을 세우려면 질서 변수$\cdot$상관 길이$\cdot$감수율이 모두 있어야 하는데 셋째에 해당하는 응답 함수가 무엇인지 분명하지 않다([43.7.2항](../ch43/43-7.md#subsec-43-7-2)).

</li>
<li>

<strong>동역학적 평균장을 실제 아키텍처로 확장할 수 있는가.</strong> 지금 확립된 것은 [표 43.4](../ch43/43-6.md#tab-43-6-8-cond)의 좁은 설정뿐이다.

</li>
<li>

<strong>SGD 잡음의 꼬리가 탈출 동역학에 미치는 영향.</strong> 꼬리가 무거우면 아레니우스 관계가 멱법칙으로 바뀌고([45.3.5항](../ch45/45-3.md#subsec-45-3-5)) 담금질의 근거가 흔들린다. 실제 학습에서 어느 쪽인지가 갈려 있다([45.2.6항](../ch45/45-2.md#subsec-45-2-6)).

</li>
<li>

<strong>재규격화군 대응이 검증 가능한 예측을 낼 수 있는가.</strong> 지금은 은유이며([45.5.7항](../ch45/45-5.md#subsec-45-5-7)), <strong>유비가 없으면 하지 않았을 예측</strong>을 내고 그것이 확인된 사례가 없다.

</li>
<li>

<strong>스펙트럼 지표와 성능의 인과.</strong> 상관은 보고되었으나 개입 실험 자체가 잘 정의되지 않는다([44.3.7항](../ch44/44-3.md#subsec-44-3-7)). [33.8.3항](../ch33/33-8.md#subsec-33-8-3)$\cdot$[34.4절](../ch34/34-4.md)과 같은 구조의 미해결이며 <strong>이 책에서 세 번째다.</strong>

</li>
</ol>

## 7부 연결 지도 {#s-10}

<figure class="dl-fig dl-fig-wide" id="fig-p7-map">
<img src="./img/tikz_part7-closing_01.svg" alt="" loading="lazy">
<figcaption>

<span class="dl-cap-label">그림 45.15</span> 여섯 장의 관계와 부를 관통하는 세 실. 위 네 장이 도구와 언어를 만들고, 아래 두 장이 각각 <em>계산 도구</em>([44장](../ch44/index.md))와 <em>판정</em>([45장](../ch45/index.md))을 맡는다. <strong>화살표는 의존이 아니라 회수 관계다</strong> — [40장](../ch40/index.md)이 미뤄 둔 온도를 [45장](../ch45/index.md)이 갚고, [43장](../ch43/index.md)이 세운 평균장을 [44장](../ch44/index.md)이 스펙트럼의 언어로 다시 쓴다.

</figcaption>
</figure>

마지막으로 이 부가 남기려 한 태도를 한 문장으로 적는다.

<blockquote class="dl-quote">

<strong>좋은 유비는 틀렸을 때에도 좋은 질문을 남긴다. 그러므로 유비를 버릴 필요는 없고, 다만 그것이 유비라는 것을 적어 두면 된다.</strong>

</blockquote>

<div class="dl-footnotes">
<div class="dl-tail-title">각주</div>
<div class="dl-fn" id="fn-1">

<a class="dl-fn-num" href="#fnref-1">&#42;</a> 참고: [45.2.3항](../ch45/45-2.md#subsec-45-2-3), [45.3.2항](../ch45/45-3.md#subsec-45-3-2), [34.8.2항](../ch34/34-8.md#subsec-34-8-2).

</div>
<div class="dl-fn" id="fn-2">

<a class="dl-fn-num" href="#fnref-2">†</a> 참고: [42.4.3항](../ch42/42-4.md#subsec-42-4-3), [42.4.5항](../ch42/42-4.md#subsec-42-4-5), [42.4.7항](../ch42/42-4.md#subsec-42-4-7).

</div>
<div class="dl-fn" id="fn-3">

<a class="dl-fn-num" href="#fnref-3">‡</a> 참고: [43.1.7항](../ch43/43-1.md#subsec-43-1-7), [43.7.7항](../ch43/43-7.md#subsec-43-7-7), [43.7.5항](../ch43/43-7.md#subsec-43-7-5).

</div>
<div class="dl-fn" id="fn-4">

<a class="dl-fn-num" href="#fnref-4">§</a> 참고: [42.6.3항](../ch42/42-6.md#subsec-42-6-3), [42.6.5항](../ch42/42-6.md#subsec-42-6-5), [42.6.6항](../ch42/42-6.md#subsec-42-6-6).

</div>
<div class="dl-fn" id="fn-5">

<a class="dl-fn-num" href="#fnref-5">¶</a> 참고: [45.4.2항](../ch45/45-4.md#subsec-45-4-2), [45.4.5항](../ch45/45-4.md#subsec-45-4-5), [44.3.6항](../ch44/44-3.md#subsec-44-3-6).

</div>
<div class="dl-fn" id="fn-6">

<a class="dl-fn-num" href="#fnref-6">‖</a> 참고: [45.5.3항](../ch45/45-5.md#subsec-45-5-3), [45.5.6항](../ch45/45-5.md#subsec-45-5-6), [45.5.7항](../ch45/45-5.md#subsec-45-5-7).

</div>
</div>

</div>
