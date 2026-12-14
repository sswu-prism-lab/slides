<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 책 8부 마무리의 보고 규약표에서 모듈 F가 다룬 장(47, 49, 51, 52)의 줄만 옮겼다. 본문의 보고 문장은 강의용으로 지어낸 예다.
const items = [
  { ch: '47장', claim: '이 방향이 특징을 담는다', report: '탐침 정확도가 0.97입니다.', need: '무작위 방향 대조군의 개입 효과', tag: '대조군', ref: '47.3.6항' },
  { ch: '47장', claim: '이 회로가 Y를 계산한다', report: '어텐션 무늬가 가설과 일치합니다.', need: '개입 실험, 반증 가능한 예측, 절제 세기 훑기', tag: '개입', ref: '47.6.1항' },
  { ch: '49장', claim: '분포 변화에 강건하다', report: '새 병원 데이터에서 정확도가 유지되었습니다.', need: '어느 유형인지(공변량, 레이블, 개념)와 그 근거', tag: '명세', ref: '49.1.7항' },
  { ch: '49장', claim: '중요도 가중으로 보정했다', report: '가중 뒤의 추정값이 목표 분포의 값과 가깝습니다.', need: 'ESS, 최대 가중치, 절단 문턱, 지지집합 겹침', tag: '명세', ref: '49.2.7항' },
  { ch: '49장', claim: '도메인 일반화를 개선했다', report: '제안 방법이 ERM보다 2%p 높습니다.', need: '모델 선택 규약과 같은 규약의 ERM 기준선', tag: '대조군', ref: '49.5.6항' },
  { ch: '51장', claim: '이 모델은 공정하다', report: '두 집단의 선택률이 같습니다.', need: '어느 계열인지, 나머지 두 계열의 값, 그 계열을 고른 근거', tag: '명세', ref: '51.1.5항' },
  { ch: '51장', claim: '보호 속성을 쓰지 않았다', report: '입력에서 성별 열을 지웠습니다.', need: '특징만으로 보호 속성을 맞히는 정확도', tag: '대조군', ref: '51.4.5항' },
  { ch: '51장', claim: '최악 집단을 개선했다', report: '최악 집단 정확도가 6%p 올랐습니다.', need: '집단 정의와 근거, 평가 분포, 평균 성능의 손실', tag: '명세', ref: '51.5.7항' },
  { ch: '52장', claim: '프라이버시가 보호된다', report: '멤버십 추론 정확도가 51%입니다.', need: '위협 모델과 그 아래의 정량적 값, 낮은 위양성률의 TPR', tag: '명세', ref: '52.1.3항' },
  { ch: '52장', claim: '기억되지 않았다', report: '상위 10개 후보에 비밀이 없었습니다.', need: '노출도와 후보 공간의 크기 (추출 성공 여부가 아니라)', tag: '명세', ref: '52.2.7항' },
  { ch: '52장', claim: 'DP를 적용했다', report: 'ε = 8로 학습했습니다.', need: '(ν, c, B, T, q), 회계 방법, 집단별 성능', tag: '명세', ref: '52.4.7항' },
  { ch: '52장', claim: '합성 데이터라 안전하다', report: '원본은 외부로 나가지 않습니다.', need: '원본 표본에 대한 공격 결과', tag: '대조군', ref: '52.5.3항' },
]
const tags = { '대조군': ['#0072B2', '무작위 기준선이나 자명한 기준선과 대조하지 않으면 성립하지 않습니다.'], '명세': ['#B07D00', '선택을 밝히지 않으면 재현되지 않습니다.'], '개입': ['#D55E00', '관찰만으로는 지지되지 않습니다.'] }
const idx = ref(8), guess = ref(null)
const it = computed(() => items[idx.value])
const go = d => { idx.value = (idx.value + d + items.length) % items.length; guess.value = null }
const score = ref({ ok: 0, n: 0 })
const pick = t => { if (guess.value) return; guess.value = t; score.value = { ok: score.value.ok + (t === it.value.tag ? 1 : 0), n: score.value.n + 1 } }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <rect x="10" y="14" width="420" height="92" rx="8" style="fill: rgba(92, 96, 168, 0.08); stroke: rgba(92, 96, 168, 0.4)" />
      <text class="pg-tick" x="24" y="36">주장 ({{ it.ch }}, {{ idx + 1 }} / {{ items.length }})</text>
      <text x="24" y="62" style="font-size: 15px; font-weight: 700; fill: currentColor">"{{ it.claim }}"</text>
      <text class="pg-tick" x="24" y="90">보고: {{ it.report }}</text>
      <g v-for="(t, i) in ['대조군', '명세', '개입']" :key="t" @click="pick(t)" style="cursor: pointer">
        <rect :x="10 + i * 143" y="124" width="134" height="44" rx="8" :style="{ fill: tags[t][0], fillOpacity: guess ? (t === it.tag ? 0.9 : 0.12) : 0.25, stroke: tags[t][0], strokeWidth: guess === t ? 3 : 1 }" />
        <text :x="77 + i * 143" y="151" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: guess && t === it.tag ? '#fff' : 'currentColor' }">[{{ t }}]</text>
      </g>
      <g v-if="guess">
        <rect x="10" y="186" width="420" height="100" rx="8" :style="{ fill: tags[it.tag][0], fillOpacity: 0.08, stroke: tags[it.tag][0], strokeOpacity: 0.5 }" />
        <text class="pg-tick" x="24" y="208" :style="{ fill: guess === it.tag ? '#4ba08f' : '#c2410c', fontWeight: 700 }">{{ guess === it.tag ? '맞습니다.' : '책의 표지는 [' + it.tag + ']입니다.' }}</text>
        <text class="pg-tick" x="24" y="232">함께 와야 하는 것 ({{ it.ref }}):</text>
        <foreignObject x="24" y="238" width="396" height="44"><div style="font-size: 12.5px; line-height: 1.35; font-weight: 600">{{ it.need }}</div></foreignObject>
      </g>
      <text v-else class="pg-tick" x="220" y="240" text-anchor="middle">이 보고에 빠진 것은 어느 종류입니까? 표지를 눌러 보세요.</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button class="ghost" @click="go(-1)">이전 주장</button>
        <button @click="go(1)">다음 주장</button>
      </div>
      <div class="pg-out">
        <div><span>맞힌 수</span><b>{{ score.ok }} / {{ score.n }}</b></div>
        <div v-if="guess"><span>[{{ it.tag }}]</span><b style="font-weight: 500">{{ tags[it.tag][1] }}</b></div>
      </div>
      <div class="pg-note">모듈 F가 다룬 네 장의 열두 줄입니다. 주장과 표지, 함께 와야 하는 정보는 8부 마무리의 보고 규약표 그대로이고, "보고" 문장은 강의용으로 지어낸 예입니다. 열두 줄 가운데 [명세]가 일곱입니다. 가장 흔한 실패는 밝히지 않은 선택입니다.</div>
    </div>
  </div>
</template>
