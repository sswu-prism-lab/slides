<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 골짜기 L = κ(w1) w2² / 2, κ(w1) = 6 exp(−w1). w2 = 0 인 선 전체가 최솟값이다 (책 34.2.2항).
const eta = ref(0.2), w20 = ref(1.0)
const kap = w => 6 * Math.exp(-w)
const run = e => { let a = 0, b = w20.value; const p = [[a, b]]
  for (let t = 0; t < 4000; t++) { const k = kap(a), na = a + e * 0.5 * k * b * b, nb = b * (1 - e * k); a = na; b = nb
    if (!isFinite(a) || Math.abs(b) > 1e3) return { p, bad: true }
    if (t < 400) p.push([a, b]); if (Math.abs(b) < 1e-7) break }
  return { p, a, bad: false } }
const gd = computed(() => run(eta.value)), flow = computed(() => run(0.002))
const sx = lin(-0.3, 3.4, 40, 430), sy = lin(-1.6, 1.6, 262, 24)
const ws = Array.from({ length: 75 }, (_, i) => -0.3 + i * 0.05)
const level = c => path(ws.map(w => [sx(w), sy(Math.min(1.6, Math.sqrt(2 * c / kap(w))))]))
const levelN = c => path(ws.map(w => [sx(w), sy(-Math.min(1.6, Math.sqrt(2 * c / kap(w))))]))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <g v-for="c in [0.05, 0.3, 1, 2.5]" :key="c"><path :d="level(c)" style="fill: none; stroke: #9aa0a6; stroke-width: 0.9" /><path :d="levelN(c)" style="fill: none; stroke: #9aa0a6; stroke-width: 0.9" /></g>
      <path :d="`M40 ${sy(0)} H430`" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <path :d="path(flow.p.filter((_, i) => i % 4 === 0).map(p => [sx(p[0]), sy(p[1])]))" style="fill: none; stroke: #4ba08f; stroke-width: 2" />
      <path :d="path(gd.p.map(p => [sx(Math.min(3.4, p[0])), sy(Math.max(-1.6, Math.min(1.6, p[1])))]))" style="fill: none; stroke: #c2410c; stroke-width: 1.5" />
      <circle v-if="!gd.bad" :cx="sx(Math.min(3.4, gd.a))" :cy="sy(0)" r="5" style="fill: #c2410c" />
      <circle :cx="sx(flow.a)" :cy="sy(0)" r="4" style="fill: #4ba08f" />
      <text v-for="v in [0, 1, 2, 3]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }} (κ = {{ kap(v).toFixed(2) }})</text>
      <text class="pg-tick" x="46" y="18" style="fill: #c2410c">경사하강</text>
      <text class="pg-tick" x="110" y="18" style="fill: #4ba08f">기울기 흐름 (η → 0)</text>
      <text class="pg-tick" x="250" y="18" style="fill: #5c60a8">최솟값의 선 w₂ = 0, 오른쪽이 평평</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>학습률 η</span><b>{{ eta.toFixed(3) }}</b></label>
        <input type="range" min="0.01" max="0.6" step="0.005" v-model.number="eta" />
      </div>
      <div class="pg-row">
        <label><span>출발점의 높이 w₂</span><b>{{ w20.toFixed(2) }}</b></label>
        <input type="range" min="0.2" max="1.5" step="0.05" v-model.number="w20" />
      </div>
      <div class="pg-out">
        <div><span>도달한 자리 w₁: 경사하강 / 흐름</span><b>{{ gd.bad ? '발산' : gd.a.toFixed(3) }} / {{ flow.a.toFixed(3) }}</b></div>
        <div><span>도달한 곡률 κ: 경사하강 / 흐름</span><b>{{ gd.bad ? '—' : kap(gd.a).toFixed(3) }} / {{ kap(flow.a).toFixed(3) }}</b></div>
        <div><span>출발점의 η κ / 2</span><b>{{ (eta * 6 / 2).toFixed(2) }}</b></div>
        <div><span>도달점의 η κ / 2</span><b>{{ gd.bad ? '—' : (eta * kap(gd.a) / 2).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">손실만으로는 w₁이 정해지지 않습니다. 학습률이 클수록 더 오른쪽, 곡률이 작은 자리에 섭니다. η가 1/3을 넘으면 출발점이 불안정해서 튀어 올랐다가 η κ / 2가 1보다 작아지는 자리까지 밀려납니다. 도달점의 η κ / 2는 1을 넘지 못합니다.</div>
    </div>
  </div>
</template>
