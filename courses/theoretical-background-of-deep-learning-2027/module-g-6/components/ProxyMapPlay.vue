<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 책 9부 마무리의 대리 지표 지도 열여섯 줄을 그대로 옮겼다 (원하는 것, 대리 지표, 잰 격차, 근거). 선택지는 표의 '원하는 것' 열에서 뽑는다.
const rows = [
  ['53–54장', '실행 시간', 'FLOPs', '희소도 90%에서 이상 10배 대 실측 1.84배 (달성률 18%)', '54.3.5항'],
  ['53–54장', '능력', '퍼플렉시티', '3비트에서 퍼플렉시티 +11%인데 답 정확도 1.000 → 0.883', '54.1.6항'],
  ['53–54장', '교사의 지식', '증류 이득', '이득의 37%가 레이블 평활만으로 재현됨 (설정마다 다름)', '54.4.6항'],
  ['53–54장', '재현', '시드 고정', '순서와 초기화를 고정해도 축약 순서만으로 파라미터가 갈림', '53.8.6항'],
  ['55장', '참 보상', '학습된 보상 모델', '대리 0.193 → 1.610 오르는 동안 참 보상은 정점 +0.359를 지나 +0.240', '55.8.5항'],
  ['55장', '참 보상', '사람 주석', '주석 잡음 T = 8에서 최종 참 보상 +0.033 (T = 0.2이면 +0.693)', '55.3.5항'],
  ['55장', '능력', '선호 정확도', '선호 정확도가 5걸음에 1.0000인데 160걸음에 능력 0.2467', '55.11.5항'],
  ['55장', '정렬', 'KL 제약', '예산을 늘리면 정점을 지나 굿하트가 나타남. 제약은 위치를 모른다', '55.6.6항'],
  ['56장', '깨끗한 평가', 'n-그램 중복 탐지', '변형 강도 0.8에서 탐지율 0.000인데 성능 이득의 절반이 남음', '56.1.5항'],
  ['56장', '실력', '리더보드 순위', '전부 같은 실력인 방법 100개에서 1위가 참값보다 +0.0254', '56.5.6항'],
  ['56장', '능력', '표준 형식 정확도', '형식 하나로 잰 값 0.607, 여섯을 시도하면 0.917', '56.3.5항'],
  ['56장', '능력', '정답률 평균', '죽은 문항 100개를 섞으면 순위상관 0.959 → 0.851', '56.6.6항'],
  ['56장', '사람의 선호', '심판 모델 승률', '통제 전 0.808, 셋을 다 걸면 0.392, 참값 0.268', '56.4.5항'],
  ['57장', '안전', '레드팀 미발견', 'λ = 0.001인 실패는 M = 1000에서도 37% 확률로 안 나옴', '57.1.5항'],
  ['57장', '성능', '평균 신뢰도', '되먹임 열 회차에 신뢰도 0.759 → 0.913, 정확도는 0.773 → 0.758', '57.3.3항'],
  ['57장', '성능', '입력 분포 거리', '개념 변화에서 신호가 불변, 정확도는 −0.119', '57.3.5항'],
]
const wants = [...new Set(rows.map(r => r[1]))]
const idx = ref(0), guess = ref(null), score = ref({ ok: 0, n: 0 })
const it = computed(() => rows[idx.value])
const opts = computed(() => { const others = wants.filter(w => w !== it.value[1]); const k = idx.value; const pick = [others[(k * 3) % others.length], others[(k * 3 + 4) % others.length]]; const o = [it.value[1], ...pick]; const s = k % 3; return [o[s], o[(s + 1) % 3], o[(s + 2) % 3]] })
const go = dd => { idx.value = (idx.value + dd + rows.length) % rows.length; guess.value = null }
const pick = w => { if (guess.value) return; guess.value = w; score.value = { ok: score.value.ok + (w === it.value[1] ? 1 : 0), n: score.value.n + 1 } }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <rect x="10" y="14" width="420" height="78" rx="8" style="fill: rgba(92, 96, 168, 0.08); stroke: rgba(92, 96, 168, 0.4)" />
      <text class="pg-tick" x="24" y="36">대리 지표 ({{ it[0] }}, {{ idx + 1 }} / {{ rows.length }})</text>
      <text x="24" y="68" style="font-size: 18px; font-weight: 700; fill: currentColor">{{ it[2] }}</text>
      <text class="pg-tick" x="24" y="116">이것은 무엇의 대리입니까?</text>
      <g v-for="(o, i) in opts" :key="o + i" @click="pick(o)" style="cursor: pointer">
        <rect :x="10 + i * 143" y="126" width="134" height="40" rx="8" :style="{ fill: guess ? (o === it[1] ? '#4ba08f' : '#9aa0a6') : '#5c60a8', fillOpacity: guess ? (o === it[1] ? 0.9 : 0.15) : 0.2, stroke: guess === o ? '#c2410c' : '#5c60a8', strokeWidth: guess === o ? 3 : 1 }" />
        <text :x="77 + i * 143" y="151" text-anchor="middle" :style="{ fontSize: '13px', fontWeight: 700, fill: guess && o === it[1] ? '#fff' : 'currentColor' }">{{ o }}</text>
      </g>
      <g v-if="guess">
        <rect x="10" y="184" width="420" height="102" rx="8" style="fill: rgba(75, 160, 143, 0.08); stroke: rgba(75, 160, 143, 0.5)" />
        <text class="pg-tick" x="24" y="206" :style="{ fill: guess === it[1] ? '#4ba08f' : '#c2410c', fontWeight: 700 }">{{ guess === it[1] ? '맞습니다.' : '책의 지도에서는 "' + it[1] + '"입니다.' }}</text>
        <text class="pg-tick" x="24" y="228">책이 잰 격차 ({{ it[4] }}):</text>
        <foreignObject x="24" y="234" width="396" height="48"><div style="font-size: 12.5px; line-height: 1.35; font-weight: 600">{{ it[3] }}</div></foreignObject>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button class="ghost" @click="go(-1)">이전 지표</button>
        <button @click="go(1)">다음 지표</button>
      </div>
      <div class="pg-out">
        <div><span>맞힌 수</span><b>{{ score.ok }} / {{ score.n }}</b></div>
      </div>
      <div class="pg-note">9부 마무리의 대리 지표 지도 열여섯 줄입니다. 같은 지표가 읽는 사람에 따라 다른 것의 대리로 쓰이기도 하므로, 답이 하나로 정해지지 않는 줄도 있습니다. 중요한 것은 격차의 크기를 수로 적는 것입니다. 새 지표를 만나면 같은 질문을 하고, 격차를 잴 방법을 대리와 다른 경로로 찾습니다.</div>
    </div>
  </div>
</template>
