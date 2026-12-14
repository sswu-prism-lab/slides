<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 발생 확률 lambda 인 실패를 M 번의 시도에서 한 번도 못 볼 확률 (1 - lambda)^M (책 57.1.5항, 표 57.5).
const ll = ref(-3), lM = ref(3), lV = ref(5)
const lam = computed(() => 10 ** ll.value), M = computed(() => Math.round(10 ** lM.value)), V = computed(() => 10 ** lV.value)
const miss = (l, m) => (1 - l) ** m
const need = computed(() => Math.ceil(Math.log(0.05) / Math.log(1 - lam.value)))
const sx = lin(1, 5, 52, 428), sy = lin(0, 1, 268, 20)
const cur = computed(() => path(Array.from({ length: 121 }, (_, k) => { const e = 1 + 4 * k / 120; return [sx(e), sy(miss(lam.value, 10 ** e))] })))
const fmt = v => v >= 1e4 ? (v / 1e4).toFixed(v >= 1e5 ? 0 : 1) + '만' : v >= 10 ? Math.round(v).toLocaleString() : v.toFixed(1)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="`M52 ${sy(0.05)} H428`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="cur" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <circle :cx="sx(lM)" :cy="sy(miss(lam, M))" r="6" style="fill: #c2410c" />
      <text v-for="e in [1, 2, 3, 4, 5]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" x="48" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">레드팀 시도 수 M (로그 눈금)</text>
      <text class="pg-tick" x="58" y="14">한 번도 못 볼 확률 (1 − λ)^M</text>
      <text class="pg-tick" x="426" :y="sy(0.05) - 5" text-anchor="end">0.05</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>실패의 발생률 λ (로그 눈금)</span><b>{{ lam.toExponential(1) }}</b></label><input type="range" min="-5" max="-1" step="0.02" v-model.number="ll" /></div>
      <div class="pg-row"><label><span>레드팀 시도 수 M (로그 눈금)</span><b>{{ M.toLocaleString() }}</b></label><input type="range" min="1" max="5" step="0.02" v-model.number="lM" /></div>
      <div class="pg-row"><label><span>배포 뒤 하루 요청 수 (로그 눈금)</span><b>{{ fmt(V) }}</b></label><input type="range" min="2" max="7" step="0.05" v-model.number="lV" /></div>
      <div class="pg-out">
        <div><span>한 번도 못 볼 확률</span><b>{{ miss(lam, M).toFixed(3) }}</b></div>
        <div><span>95% 확신으로 보려면 필요한 시도</span><b>{{ need.toLocaleString() }}</b></div>
        <div><span>배포하면 하루에 일어나는 횟수</span><b>{{ fmt(lam * V) }}건</b></div>
        <div><span>이 시도 수가 배제하는 발생률 (95%)</span><b>{{ (1 - Math.exp(Math.log(0.05) / M)).toExponential(1) }} 이상</b></div>
      </div>
      <div class="pg-note">처음 값은 표 57.5의 마지막 줄입니다. 천 번에 한 번 나오는 실패는 1000회 시도에서도 37% 확률로 안 나옵니다. 하루 십만 건이면 그 실패는 하루 백 건입니다. "M회에서 못 찾았다"가 말해 주는 것은 마지막 칸의 발생률 이상은 없을 것이라는 데까지이고, 그것도 시도를 뽑은 분포 안에서입니다.</div>
    </div>
  </div>
</template>
