<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 무작위 푸리에 특징의 기대 커널 h(D) = exp(-2 pi^2 sigma^2 D^2) (책 정리 16.3.1)와 두 규모: 격자 간격, 세부의 규모.
const ls = ref(Math.log10(4)), N = ref(96), cells = ref(12)
const sigma = computed(() => 10 ** ls.value), h = D => Math.exp(-2 * Math.PI ** 2 * sigma.value ** 2 * D * D)
const L = computed(() => 1 / (2 * Math.PI * sigma.value)), grid = computed(() => 1 / N.value), detail = computed(() => cells.value / N.value)
const lx = lin(-3, 0, 44, 428), sy = lin(0, 1, 268, 24)
const curve = computed(() => path(Array.from({ length: 241 }, (_, i) => { const e = -3 + 3 * i / 240; return [lx(e), sy(h(10 ** e))] })))
const verdict = computed(() => L.value > detail.value ? '과소: 세부가 뭉개집니다' : L.value < grid.value ? '과대: 관측 사이가 풀립니다' : '적정 창 안입니다')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 24 V268 H428" />
      <rect :x="lx(Math.log10(grid))" y="24" :width="Math.max(0, lx(Math.log10(detail)) - lx(Math.log10(grid)))" height="244" fill="#4ba08f" fill-opacity="0.1" />
      <path :d="`M${lx(Math.log10(grid))} 24 V268`" stroke="#c2410c" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="`M${lx(Math.log10(detail))} 24 V268`" stroke="#4ba08f" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle :cx="lx(Math.max(-3, Math.min(0, Math.log10(L))))" :cy="sy(Math.exp(-0.5))" r="5" fill="#5c60a8" />
      <text v-for="e in [-3, -2, -1, 0]" :key="e" class="pg-tick" :x="lx(e)" y="282" text-anchor="middle">{{ e === 0 ? '1' : '10^' + e }}</text>
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="40" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">좌표 차이 Δ (로그 눈금)</text>
      <text class="pg-tick" :x="lx(Math.log10(grid)) - 4" y="36" text-anchor="end" fill="#c2410c">격자 간격</text>
      <text class="pg-tick" :x="lx(Math.log10(detail)) + 4" y="50" fill="#4ba08f">세부의 규모</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>대역폭 σ (로그 눈금)</span><b>{{ sigma.toFixed(2) }}</b></label><input type="range" min="-0.5" max="2" step="0.01" v-model.number="ls" /></div>
      <div class="pg-row"><label><span>격자의 점 수 N</span><b>{{ N }}</b></label><input type="range" min="16" max="256" step="8" v-model.number="N" /></div>
      <div class="pg-row"><label><span>세부의 규모 (격자 칸)</span><b>{{ cells }}</b></label><input type="range" min="2" max="40" step="1" v-model.number="cells" /></div>
      <div class="pg-out">
        <div><span>상관 길이 1 / (2πσ)</span><b>{{ L.toFixed(4) }} ({{ (L * N).toFixed(1) }}칸)</b></div>
        <div><span>h(격자 간격)</span><b>{{ h(grid).toFixed(3) }}</b></div>
        <div><span>h(세부의 규모)</span><b>{{ h(detail).toFixed(3) }}</b></div>
        <div><span>판정</span><b>{{ verdict }}</b></div>
      </div>
      <div class="pg-note">파란 점이 상관 길이입니다. 이 점이 두 파선 사이(초록 띠)에 있어야 합니다. 띠의 오른쪽으로 나가면 이웃을 넓게 뭉개고, 왼쪽으로 나가면 이웃 관측이 서로를 제약하지 못합니다. 판정은 상관 길이를 두 규모와 비교한 어림입니다.</div>
    </div>
  </div>
</template>
