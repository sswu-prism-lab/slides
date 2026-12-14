<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 체크포인트 주기와 낭비 (책 식 53.12, 53.13): W(T) = C / T + T / (2 MTBF), T* = sqrt(2 C MTBF). lambda T << 1 일 때의 근사.
const lC = ref(Math.log10(30)), lM = ref(Math.log10(3600)), lT = ref(Math.log10(465))
const C = computed(() => 10 ** lC.value), M = computed(() => 10 ** lM.value), T = computed(() => 10 ** lT.value)
const W = t => C.value / t + t / (2 * M.value)
const Ts = computed(() => Math.sqrt(2 * C.value * M.value))
const sx = lin(1, 5, 52, 428), sy = lin(0, 1, 268, 20), cl = v => Math.min(1.05, v)
const cur = computed(() => path(Array.from({ length: 161 }, (_, k) => { const e = 1 + 4 * k / 160; return [sx(e), sy(cl(W(10 ** e)))] })))
const dur = s => s >= 3600 ? (s / 3600).toFixed(1) + '시간' : s >= 60 ? (s / 60).toFixed(1) + '분' : s.toFixed(0) + '초'
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="cur" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <path :d="`M${sx(Math.log10(Ts))} 268 V${sy(cl(W(Ts)))}`" stroke="#4ba08f" stroke-width="1.5" stroke-dasharray="4 4" />
      <circle :cx="sx(Math.log10(Ts))" :cy="sy(cl(W(Ts)))" r="5" style="fill: #4ba08f" />
      <circle :cx="sx(lT)" :cy="sy(cl(W(T)))" r="6" style="fill: #c2410c" />
      <text v-for="e in [1, 2, 3, 4, 5]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" x="48" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">주기 T (초, 로그 눈금)</text>
      <text class="pg-tick" x="58" y="14">낭비되는 시간의 비율 W(T)</text>
      <text class="pg-tick" x="426" y="34" text-anchor="end" style="fill: #4ba08f">초록: 최적 주기</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" style="fill: #c2410c">주황: 고른 주기</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>체크포인트 비용 C</span><b>{{ dur(C) }}</b></label><input type="range" min="0.5" max="3.3" step="0.01" v-model.number="lC" /></div>
      <div class="pg-row"><label><span>평균 장애 간격 1/λ</span><b>{{ dur(M) }}</b></label><input type="range" min="2.3" max="5.5" step="0.01" v-model.number="lM" /></div>
      <div class="pg-row"><label><span>고른 주기 T</span><b>{{ dur(T) }}</b></label><input type="range" min="1" max="5" step="0.01" v-model.number="lT" /></div>
      <div class="pg-out">
        <div><span>최적 주기 √(2C/λ)</span><b>{{ dur(Ts) }}</b></div>
        <div><span>최소 낭비 √(2Cλ)</span><b>{{ (100 * W(Ts)).toFixed(1) }}%</b></div>
        <div><span>고른 주기의 낭비</span><b>{{ (100 * W(T)).toFixed(1) }}%</b></div>
        <div><span>근사의 조건 λT</span><b>{{ (T / M).toFixed(2) }}{{ T / M > 0.3 ? ' (근사가 깨집니다)' : '' }}</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 53.9.1입니다(465초, 12.9%). 곡선이 최소점 근처에서 평평해서 주기를 두 배로 틀려도 낭비는 조금만 늡니다. 비용을 600초로 올리면 최소 낭비가 57.7%가 됩니다. 이때 처방은 주기가 아니라 체크포인트 비용을 줄이는 것입니다. 낭비가 큰 영역에서는 식 (53.12)의 근사 자체가 맞지 않습니다.</div>
    </div>
  </div>
</template>
