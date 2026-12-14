<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 책 표 52.20 (정확도, 다수, 드문, 격차), 표 52.17 (보장), 표 52.18 (LiRA AUC: 원본과 합성만 측정) 의 값을 그대로 옮겼다.
const rows = [
  { name: '원본 학습', acc: 0.8998, maj: 0.9094, rare: 0.8111, gap: 0.0983, guar: '없음', auc: '0.7019' },
  { name: 'DP-SGD (ν = 15)', acc: 0.8774, maj: 0.8881, rare: 0.7782, gap: 0.1099, guar: '(ε, δ)', auc: '이 표에서 재지 않음' },
  { name: '데이터 최소화 (특징 1/2)', acc: 0.8770, maj: 0.9078, rare: 0.5914, gap: 0.3164, guar: '없음', auc: '이 표에서 재지 않음' },
  { name: '합성 데이터', acc: 0.8976, maj: 0.9072, rare: 0.8090, gap: 0.0981, guar: '없음', auc: '0.6108' },
]
const sel = ref(0), byGroup = ref(false)
const r = computed(() => rows[sel.value]), base = rows[0]
const x = v => 150 + 270 * (v - 0.5) / 0.5
const bars = computed(() => byGroup.value
  ? rows.flatMap((q, i) => [{ i, y: 34 + i * 62, v: q.maj, c: '#5c60a8', l: '다수' }, { i, y: 54 + i * 62, v: q.rare, c: '#c2410c', l: '드문' }])
  : rows.map((q, i) => ({ i, y: 44 + i * 62, v: q.acc, c: '#4ba08f', l: '전체' })))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M150 20 V272 H420" />
      <g v-for="(q, i) in rows" :key="q.name" @click="sel = i" style="cursor: pointer">
        <rect x="0" :y="26 + i * 62" width="440" height="54" :style="{ fill: i === sel ? 'rgba(92, 96, 168, 0.1)' : 'transparent' }" />
        <text class="pg-tick" x="144" :y="56 + i * 62" text-anchor="end" :font-weight="i === sel ? 700 : 400">{{ q.name }}</text>
      </g>
      <g v-for="b in bars" :key="b.i + b.l">
        <rect x="150" :y="b.y" :width="x(b.v) - 150" height="16" :style="{ fill: b.c, opacity: b.i === sel ? 0.95 : 0.5 }" />
        <text class="pg-tick" :x="x(b.v) + 4" :y="b.y + 12">{{ b.l }} {{ b.v.toFixed(4) }}</text>
      </g>
      <text v-for="v in [0.5, 0.6, 0.7, 0.8, 0.9]" :key="v" class="pg-tick" :x="x(v)" y="286" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="420" y="298" text-anchor="end">정확도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: byGroup }" @click="byGroup = false">전체 정확도로 보기</button>
        <button :class="{ ghost: !byGroup }" @click="byGroup = true">집단별로 보기</button>
      </div>
      <div class="pg-btns">
        <button v-for="(q, i) in rows" :key="q.name" class="alt" :class="{ ghost: i !== sel }" @click="sel = i">{{ q.name.split(' (')[0] }}</button>
      </div>
      <div class="pg-out">
        <div><span>효용: 정확도 (원본 대비)</span><b>{{ r.acc.toFixed(4) }} ({{ (r.acc - base.acc >= 0 ? '+' : '−') + Math.abs(r.acc - base.acc).toFixed(4) }})</b></div>
        <div><span>공정성: 집단 간 격차</span><b>+{{ r.gap.toFixed(4) }} (원본의 {{ (r.gap / base.gap).toFixed(1) }}배)</b></div>
        <div><span>프라이버시: 정량적 보장</span><b>{{ r.guar }}</b></div>
        <div><span>LiRA AUC (표 52.18)</span><b>{{ r.auc }}</b></div>
      </div>
      <div class="pg-note">전체 정확도로 보면 DP-SGD와 데이터 최소화가 같은 값을 치릅니다. 집단별로 바꾸면 데이터 최소화에서 드문 덩어리만 무너집니다. 정량적 보장이 있는 줄은 하나뿐이고, 세 축을 동시에 이기는 줄은 없습니다. 표 52.18은 표 52.20과 별개의 실행입니다.</div>
    </div>
  </div>
</template>
