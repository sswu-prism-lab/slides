<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 분할 적합성 예측 (책 정리 50.7.1). 점수 = |잔차|, 잔차 ~ N(0, s²). 보정 집합을 2000번 다시 뽑아 조건부 포괄률의 분포를 본다.
const ln = ref(1.7), alpha = ref(0.1), sc = ref(1), seed = ref(1)
const n = computed(() => Math.round(10 ** ln.value))
const erf = x => { const t = 1 / (1 + 0.3275911 * Math.abs(x)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y }
const k = computed(() => Math.ceil((n.value + 1) * (1 - alpha.value) - 1e-9))
const sim = computed(() => { const r = rng(seed.value * 7151 + n.value * 3 + Math.round(alpha.value * 1000)), R = 2000, cov = [], bins = new Array(50).fill(0); let w = 0, below = 0
  if (k.value > n.value) return { mean: 1, bins, w: Infinity, below: 0, inf: true }
  for (let t = 0; t < R; t++) { const s = new Float64Array(n.value); for (let i = 0; i < n.value; i++) s[i] = Math.abs(normal(r)); s.sort()
    const q = s[k.value - 1], c = erf(q / Math.SQRT2); cov.push(c); w += 2 * q * sc.value; if (c < 1 - alpha.value) below++
    const b = Math.floor((c - 0.5) * 100); if (b >= 0 && b < 50) bins[b]++ }
  return { mean: cov.reduce((a, b) => a + b, 0) / R, bins: bins.map(b => b / R), w: w / R, below: below / R, inf: false } })
const sx = lin(0.5, 1, 30, 430), top = computed(() => Math.max(...sim.value.bins, 0.05)), sy = computed(() => lin(0, top.value, 262, 30))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M30 262 H430" />
      <rect v-for="(b, i) in sim.bins" :key="i" :x="sx(0.5 + i * 0.01) + 0.5" :y="sy(b)" width="7" :height="Math.max(262 - sy(b), 0)" style="fill: #5c60a8; opacity: 0.8" />
      <path :d="`M${sx(1 - alpha)} 30 V262`" style="fill: none; stroke: #c2410c; stroke-width: 1.6" />
      <path :d="`M${sx(Math.min(1, 1 - alpha + 1 / (n + 1)))} 30 V262`" style="fill: none; stroke: #c2410c; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <path :d="`M${sx(sim.mean)} 30 V262`" style="fill: none; stroke: #4ba08f; stroke-width: 2" />
      <text v-for="v in [0.5, 0.6, 0.7, 0.8, 0.9, 1]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="230" y="294" text-anchor="middle">보정 집합 하나가 주어졌을 때의 포괄률</text>
      <text class="pg-tick" x="34" y="20" style="fill: #c2410c">보장의 두 경계 1 − α, 1 − α + 1/(n+1)</text>
      <text class="pg-tick" x="270" y="20" style="fill: #4ba08f">평균 (주변부 포괄률)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>보정 표본 수 n</span><b>{{ n }}</b></label>
        <input type="range" min="0.5" max="3" step="0.05" v-model.number="ln" />
      </div>
      <div class="pg-row">
        <label><span>허용 오류율 α</span><b>{{ alpha.toFixed(2) }}</b></label>
        <input type="range" min="0.02" max="0.3" step="0.01" v-model.number="alpha" />
      </div>
      <div class="pg-row">
        <label><span>모델의 오차 크기 (잔차의 표준편차)</span><b>{{ sc.toFixed(1) }}</b></label>
        <input type="range" min="0.2" max="5" step="0.1" v-model.number="sc" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>문턱: 몇 번째로 작은 점수인가</span><b>{{ sim.inf ? '표본 부족 (집합이 전체)' : k + ' / ' + n }}</b></div>
        <div><span>주변부 포괄률 (2000회 평균)</span><b>{{ sim.mean.toFixed(4) }}</b></div>
        <div><span>보장의 범위</span><b>{{ (1 - alpha).toFixed(3) }} – {{ Math.min(1, 1 - alpha + 1 / (n + 1)).toFixed(3) }}</b></div>
        <div><span>구간의 평균 폭</span><b>{{ isFinite(sim.w) ? sim.w.toFixed(2) : '∞' }}</b></div>
        <div><span>포괄률이 1 − α에 못 미친 보정 집합의 비율</span><b>{{ sim.below.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">초록 선은 언제나 두 주황 선 사이에 있습니다. 모델의 오차를 키우면 포괄률은 그대로이고 구간의 폭만 넓어집니다. 보장은 보정 집합까지 평균한 값에 대한 것입니다. 보정 집합 하나를 고정하면 포괄률이 1 − α에 못 미칠 수 있고, n이 작을수록 그 흩어짐이 큽니다.</div>
    </div>
  </div>
</template>
