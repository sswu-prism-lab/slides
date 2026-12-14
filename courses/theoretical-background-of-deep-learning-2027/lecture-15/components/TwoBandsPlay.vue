<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path, cholesky, solveL, solveLT } from './pgutil.js'
// 베이즈 선형 회귀(3차 다항 특징, 사전 N(0, I)). 예측 분산 = φᵀSφ (인식적) + σ² (우연적) (책 식 (50.2)). 데이터는 가운데에 구멍이 있다.
const ln = ref(1.3), sig = ref(0.25), seed = ref(1)
const n = computed(() => Math.round(10 ** ln.value))
const phi = x => [1, x, x * x, x * x * x], ftrue = x => 0.6 * x - 0.8 * x * x * x + 0.3
const fit = computed(() => { const r = rng(seed.value * 4409 + 1), X = [], Y = []
  for (let i = 0; i < n.value; i++) { const u = r(), x = u < 0.5 ? -1 + 0.8 * (u / 0.5) : 0.4 + 0.6 * ((u - 0.5) / 0.5); X.push(x); Y.push(ftrue(x) + sig.value * normal(r)) }
  const b = 1 / (sig.value * sig.value), A = [0, 1, 2, 3].map(i => [0, 1, 2, 3].map(j => (i === j ? 1 : 0))), v = [0, 0, 0, 0]
  for (let k = 0; k < X.length; k++) { const p = phi(X[k]); for (let i = 0; i < 4; i++) { v[i] += b * p[i] * Y[k]; for (let j = 0; j < 4; j++) A[i][j] += b * p[i] * p[j] } }
  const L = cholesky(A), mean = solveLT(L, solveL(L, v))
  const ev = x => { const p = phi(x), y = solveL(L, p); return { m: p.reduce((s, q, i) => s + q * mean[i], 0), e: y.reduce((s, q) => s + q * q, 0) } }
  return { X, Y, ev } })
const grid = Array.from({ length: 101 }, (_, i) => -1.2 + i * 0.024)
const curve = computed(() => grid.map(x => fit.value.ev(x)))
const sx = lin(-1.2, 1.2, 30, 430), sy = v => lin(-1.6, 1.8, 270, 24)(Math.max(-1.6, Math.min(1.8, v)))
const band = k => path(grid.map((x, i) => [sx(x), sy(curve.value[i].m + 2 * Math.sqrt(k(curve.value[i].e)))])) + ' ' + path(grid.map((x, i) => [sx(x), sy(curve.value[i].m - 2 * Math.sqrt(k(curve.value[i].e)))]).reverse()).replace('M', 'L') + ' Z'
const at = x => fit.value.ev(x).e
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <rect :x="sx(-0.2)" y="24" :width="sx(0.4) - sx(-0.2)" height="246" style="fill: #9aa0a6; opacity: 0.12" />
      <path :d="band(e => e + sig * sig)" style="fill: #4ba08f; opacity: 0.22; stroke: none" />
      <path :d="band(e => e)" style="fill: #c2410c; opacity: 0.3; stroke: none" />
      <path :d="path(grid.map((x, i) => [sx(x), sy(curve[i].m)]))" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <path :d="path(grid.map(x => [sx(x), sy(ftrue(x))]))" style="fill: none; stroke: #5c60a8; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <circle v-for="(x, i) in fit.X.slice(0, 300)" :key="i" :cx="sx(x)" :cy="sy(fit.Y[i])" r="1.8" style="fill: #5c60a8; opacity: 0.6" />
      <text class="pg-tick" x="34" y="18" style="fill: #c2410c">인식적 띠 (±2)</text>
      <text class="pg-tick" x="130" y="18" style="fill: #4ba08f">전체 띠 = 인식적 + 우연적</text>
      <text class="pg-tick" :x="sx(0.1)" y="290" text-anchor="middle" style="fill: #9aa0a6">데이터가 없는 구간</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>표본 수 n</span><b>{{ n }}</b></label>
        <input type="range" min="0.6" max="3.3" step="0.05" v-model.number="ln" />
      </div>
      <div class="pg-row">
        <label><span>관측 잡음 σ</span><b>{{ sig.toFixed(2) }}</b></label>
        <input type="range" min="0.05" max="0.6" step="0.01" v-model.number="sig" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>우연적 분산 σ²</span><b>{{ (sig * sig).toFixed(4) }}</b></div>
        <div><span>인식적 분산: 데이터 안 (x = 0.7)</span><b>{{ at(0.7).toFixed(5) }}</b></div>
        <div><span>인식적 분산: 구멍 (x = 0.1)</span><b>{{ at(0.1).toFixed(5) }}</b></div>
        <div><span>인식적 분산: 바깥 (x = 1.15)</span><b>{{ at(1.15).toFixed(5) }}</b></div>
      </div>
      <div class="pg-note">표본을 늘리면 주황 띠만 줄어듭니다. 초록 띠의 바깥쪽 폭은 σ가 정하고 표본 수와 무관합니다. 주황 띠는 데이터가 없는 구간과 바깥에서 넓습니다. 모델이 옳다는 가정 아래의 값입니다. 3차 다항식이 참 함수를 담고 있어서 띠가 정직합니다.</div>
    </div>
  </div>
</template>
