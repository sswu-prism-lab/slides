<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 유효 표본 크기의 붕괴 (책 식 49.2): p = N(0, I_d), q = N(delta 1, I_d) 이면 ESS / n -> exp(-delta^2 d).
const delta = ref(0.2), ld = ref(Math.log10(10)), N = 20000
const dim = computed(() => Math.round(10 ** ld.value)), ratio = (dl, dd) => Math.exp(-dl * dl * dd)
const sx = lin(0, 3, 48, 428), sy = lin(0, 1, 268, 20)
const cur = dl => path(Array.from({ length: 121 }, (_, i) => { const e = 3 * i / 120; return [sx(e), sy(ratio(dl, 10 ** e))] }))
const half = computed(() => Math.log(2) / delta.value ** 2)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <path :d="`M48 ${sy(0.5)} H428`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path v-for="dl in [0.05, 0.1, 0.3, 0.5]" :key="dl" :d="cur(dl)" fill="none" stroke="#9aa0a6" stroke-width="1.1" />
      <path :d="cur(delta)" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <circle :cx="sx(ld)" :cy="sy(ratio(delta, dim))" r="6" fill="#c2410c" />
      <text v-for="e in [0, 1, 2, 3]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="44" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">차원 d (로그 눈금)</text>
      <text class="pg-tick" x="426" y="32" text-anchor="end">ESS / n</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" fill="#9aa0a6">회색: δ = 0.05, 0.1, 0.3, 0.5</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>좌표당 이동 δ</span><b>{{ delta.toFixed(2) }}</b></label><input type="range" min="0.02" max="1" step="0.01" v-model.number="delta" /></div>
      <div class="pg-row"><label><span>차원 d (로그 눈금)</span><b>{{ dim }}</b></label><input type="range" min="0" max="3" step="0.02" v-model.number="ld" /></div>
      <div class="pg-out">
        <div><span>ESS / n = exp(−δ² d)</span><b>{{ ratio(delta, dim).toFixed(4) }}</b></div>
        <div><span>표본 20,000개의 실질 개수</span><b>{{ Math.round(N * ratio(delta, dim)).toLocaleString() }}</b></div>
        <div><span>절반으로 주는 차원 ln 2 / δ²</span><b>{{ half.toFixed(1) }}</b></div>
        <div><span>두 평균 사이의 거리 δ√d</span><b>{{ (delta * Math.sqrt(dim)).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">좌표당 이동이 작아도 차원이 크면 무너집니다. δ = 0.2, d = 10이면 20,000개가 13,400개쯤이고, δ = 0.5이면 1,600개쯤입니다(책의 실측은 13,398과 1,875). 붕괴를 정하는 것은 두 평균 사이의 거리 δ√d 하나입니다. 이 거리가 1을 넘으면 표본의 3분의 2가 사라집니다.</div>
    </div>
  </div>
</template>
