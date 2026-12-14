<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path } from './pgutil.js'
// L = κ w² / 2 (κ = 2.5) 위의 SGD, 표본별 기울기 잡음의 분산 1. 정상 분산의 정확값은 η / (B κ (2 − η κ)), 연속 근사는 T/κ, T = η / (2B).
const le = ref(-1.3), lb = ref(5), seed = ref(1)
const kap = 2.5
const eta = computed(() => 10 ** le.value), B = computed(() => 2 ** lb.value)
const T = computed(() => eta.value / (2 * B.value))
const exact = computed(() => (eta.value * kap < 2 ? eta.value / (B.value * kap * (2 - eta.value * kap)) : Infinity))
const cont = computed(() => T.value / kap)
const sim = computed(() => { const r = rng(seed.value * 6151 + Math.round(le.value * 100) * 13 + lb.value), N = 1500, w = new Float64Array(N)
  const steps = Math.min(1200, Math.max(60, Math.round(12 / (eta.value * kap))))
  for (let t = 0; t < steps; t++) for (let i = 0; i < N; i++) { w[i] -= eta.value * (kap * w[i] + normal(r) / Math.sqrt(B.value)); if (Math.abs(w[i]) > 1e6) w[i] = 1e6 }
  let v = 0; for (const u of w) v += u * u; v /= N
  const sd = Math.sqrt(cont.value), bins = new Array(40).fill(0); for (const u of w) { const b = Math.floor((u / sd + 5) * 4); if (b >= 0 && b < 40) bins[b]++ }
  return { v, bins: bins.map(b => b / N * 4) } })
const sx = lin(-5, 5, 30, 430), sy = lin(0, 0.45, 262, 30)
const xs = Array.from({ length: 101 }, (_, i) => -5 + i * 0.1)
const gauss = computed(() => path(xs.map(x => [sx(x), sy(Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI))])))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M30 262 H430" />
      <rect v-for="(b, i) in sim.bins" :key="i" :x="sx(-5 + i * 0.25) + 0.5" :y="sy(Math.min(0.45, b))" width="9" :height="Math.max(262 - sy(Math.min(0.45, b)), 0)" style="fill: #5c60a8; opacity: 0.8" />
      <path :d="gauss" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <text v-for="v in [-4, -2, 0, 2, 4]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="230" y="294" text-anchor="middle">w / √(T/κ) — 깁스 분포가 예측하는 폭으로 나눈 값</text>
      <text class="pg-tick" x="36" y="22" style="fill: #c2410c">깁스 분포 exp(−L/T)의 예측</text>
      <text class="pg-tick" x="230" y="22" style="fill: #5c60a8">SGD의 정상 분포 (사슬 1500개)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>학습률 η</span><b>{{ eta.toFixed(4) }}</b></label>
        <input type="range" min="-2.5" max="-0.11" step="0.01" v-model.number="le" />
      </div>
      <div class="pg-row">
        <label><span>배치 크기 B</span><b>{{ B }}</b></label>
        <input type="range" min="0" max="10" step="1" v-model.number="lb" />
      </div>
      <div class="pg-btns">
        <button class="alt" @click="if (le + 0.301 <= -0.11 && lb < 10) { le = +(le + 0.301).toFixed(3); lb++ }">둘 다 2배</button>
        <button class="ghost" @click="if (lb > 0) { le = +(le - 0.301).toFixed(3); lb-- }">둘 다 절반</button>
      </div>
      <div class="pg-out">
        <div><span>비 η/B → 온도 T = η/(2B)</span><b>{{ (eta / B).toExponential(2) }} → {{ T.toExponential(2) }}</b></div>
        <div><span>분산: 연속 근사 T/κ</span><b>{{ cont.toExponential(3) }}</b></div>
        <div><span>분산: 이산 갱신의 정확값 / 실측</span><b>{{ exact.toExponential(3) }} / {{ sim.v.toExponential(3) }}</b></div>
        <div><span>η κ / 2</span><b>{{ (eta * kap / 2).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">가로축을 온도가 예측하는 폭으로 나누었으므로, 온도 해석이 맞으면 히스토그램이 주황 곡선에 붙습니다. "둘 다 2배"를 누르면 비가 그대로이고 그림도 그대로입니다. η κ / 2가 1에 다가가면 히스토그램이 퍼집니다. 정확값은 T/κ에 2/(2 − ηκ)를 곱한 것입니다. 이 장난감의 잡음은 등방이라 깨지는 자리가 이산화뿐입니다.</div>
    </div>
  </div>
</template>
