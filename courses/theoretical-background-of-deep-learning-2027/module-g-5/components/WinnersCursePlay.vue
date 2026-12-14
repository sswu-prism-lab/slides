<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 참 정확도가 모두 p 인 후보 m 개 가운데 최선을 보고할 때의 낙관 편향 (책 식 56.1, 56.2, 56.8).
const lm = ref(2), ln = ref(3), p = ref(0.65), delta = 0.05
const m = computed(() => Math.round(10 ** lm.value)), n = computed(() => Math.round(10 ** ln.value))
const sigma = computed(() => Math.sqrt(p.value * (1 - p.value) / n.value))
const ext = mm => mm > 1 ? sigma.value * Math.sqrt(2 * Math.log(mm)) : 0
const hoef = mm => Math.sqrt(Math.log(2 * mm / delta) / (2 * n.value))
const sx = lin(0, 4, 52, 428), sy = lin(0, 0.12, 268, 20)
const cur = f => path(Array.from({ length: 81 }, (_, k) => { const e = 4 * k / 80; return [sx(e), sy(Math.min(0.12, f(10 ** e)))] }))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="cur(hoef)" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="5 4" />
      <path :d="cur(ext)" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <circle :cx="sx(lm)" :cy="sy(Math.min(0.12, ext(m)))" r="6" style="fill: #c2410c" />
      <text v-for="e in [0, 1, 2, 3, 4]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="v in [0, 0.03, 0.06, 0.09, 0.12]" :key="v" class="pg-tick" x="48" :y="sy(v) + 3" text-anchor="end">{{ v.toFixed(2) }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">후보 수 m (로그 눈금)</text>
      <text class="pg-tick" x="58" y="14">최선의 보고값 − 참 정확도</text>
      <text class="pg-tick" x="426" y="250" text-anchor="end" style="fill: #5c60a8">실선: 극단값 근사 (식 56.2)</text>
      <text class="pg-tick" x="426" y="264" text-anchor="end">점선: 호에프딩 상한 (식 56.1, δ = 0.05)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>후보 수 m (로그 눈금)</span><b>{{ m }}</b></label><input type="range" min="0" max="4" step="0.02" v-model.number="lm" /></div>
      <div class="pg-row"><label><span>시험 문항 수 n (로그 눈금)</span><b>{{ n }}</b></label><input type="range" min="2" max="5" step="0.02" v-model.number="ln" /></div>
      <div class="pg-row"><label><span>참 정확도 p</span><b>{{ p.toFixed(2) }}</b></label><input type="range" min="0.5" max="0.95" step="0.01" v-model.number="p" /></div>
      <div class="pg-out">
        <div><span>문항 표집의 표준편차 σ</span><b>{{ sigma.toFixed(4) }}</b></div>
        <div><span>극단값 근사 σ√(2 ln m)</span><b>+{{ ext(m).toFixed(4) }}</b></div>
        <div><span>호에프딩 상한</span><b>{{ hoef(m).toFixed(4) }}</b></div>
        <div><span>보고되는 값 (근사)</span><b>{{ (p + ext(m)).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">처음 값은 표 56.2의 한 줄입니다(m = 100: 근사 0.0458, 상한 0.0644, 실측 +0.0259). 근사는 실측보다 크고 후보가 많을수록 가까워집니다. 문항을 네 배로 늘려야 편향이 절반이 됩니다. 후보 수는 논문 한 편의 탐색이 아니라 그 벤치마크를 쓴 모든 시도의 수입니다.</div>
    </div>
  </div>
</template>
