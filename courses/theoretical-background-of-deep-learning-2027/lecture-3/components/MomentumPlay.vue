<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 이차 함수 f = (θ1² + κ θ2²)/2 위의 무거운 공 방법 (책 3.2.4항, 3.3.1항). μ = 1, L = κ.
const kappa = ref(20), eta = ref(0.05), beta = ref(0)
const T = 120
const run = computed(() => {
  const lam = [1, kappa.value]; let th = [-9, 1.6], prev = [-9, 1.6]; const pts = [th.slice()], fs = []
  const f = t => 0.5 * (lam[0] * t[0] ** 2 + lam[1] * t[1] ** 2)
  fs.push(f(th)); let div = false
  for (let t = 0; t < T; t++) {
    const nx = [0, 1].map(i => (1 + beta.value - eta.value * lam[i]) * th[i] - beta.value * prev[i])
    prev = th; th = nx
    if (!isFinite(th[0]) || Math.abs(th[1]) > 1e6 || Math.abs(th[0]) > 1e6) { div = true; break }
    pts.push(th.slice()); fs.push(f(th))
  }
  return { pts, fs, div }
})
const sx = lin(-10, 10, 20, 430), sy = lin(-2.6, 2.6, 160, 10)
const traj = computed(() => run.value.pts.filter(p => Math.abs(p[0]) <= 10.5 && Math.abs(p[1]) <= 2.8).map((p, i) => (i ? 'L' : 'M') + sx(p[0]).toFixed(1) + ' ' + sy(p[1]).toFixed(1)).join(' '))
const levels = [0.5, 2, 6, 14, 30]
const ell = computed(() => levels.map(c => ({ rx: Math.abs(sx(Math.sqrt(2 * c)) - sx(0)), ry: Math.abs(sy(Math.sqrt(2 * c / kappa.value)) - sy(0)) })))
const lx = lin(0, T, 40, 430), ly = lin(-8, 2, 285, 185)
const loss = computed(() => run.value.fs.map((v, i) => (i ? 'L' : 'M') + lx(i).toFixed(1) + ' ' + ly(Math.max(-8, Math.min(2.4, Math.log10(Math.max(v, 1e-12))))).toFixed(1)).join(' '))
const limit = computed(() => 2 * (1 + beta.value) / kappa.value)
const fin = computed(() => run.value.fs[run.value.fs.length - 1])
function gdOpt() { beta.value = 0; eta.value = +(2 / (1 + kappa.value)).toFixed(3) }
function hbOpt() { const r = Math.sqrt(kappa.value); beta.value = +(((r - 1) / (r + 1)) ** 2).toFixed(2); eta.value = +((2 / (r + 1)) ** 2).toFixed(3) }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <ellipse v-for="(e, i) in ell" :key="i" :cx="sx(0)" :cy="sy(0)" :rx="e.rx" :ry="e.ry" style="fill: none; stroke: #9aa0a6; stroke-width: 0.8; opacity: 0.6" />
      <path :d="traj" style="fill: none; stroke: #5c60a8; stroke-width: 1.5; stroke-linejoin: round" />
      <circle :cx="sx(-9)" :cy="sy(1.6)" r="3.5" style="fill: #c2410c" />
      <circle :cx="sx(0)" :cy="sy(0)" r="3" style="fill: #4ba08f" />
      <path class="pg-axis" d="M40 185 V285 H430" />
      <text class="pg-tick" x="36" y="189" text-anchor="end">10²</text>
      <text class="pg-tick" x="36" y="289" text-anchor="end">10⁻⁸</text>
      <text class="pg-tick" x="430" y="297" text-anchor="end">스텝 {{ T }}</text>
      <text class="pg-tick" x="46" y="181">손실 (로그 눈금)</text>
      <path :d="loss" style="fill: none; stroke: #c2410c; stroke-width: 1.8" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>조건수 κ = L/μ</span><b>{{ kappa }}</b></label>
        <input type="range" min="2" max="100" step="1" v-model.number="kappa" />
      </div>
      <div class="pg-row">
        <label><span>학습률 η</span><b>{{ eta.toFixed(3) }}</b></label>
        <input type="range" min="0.002" max="0.6" step="0.001" v-model.number="eta" />
      </div>
      <div class="pg-row">
        <label><span>모멘텀 β</span><b>{{ beta.toFixed(2) }}</b></label>
        <input type="range" min="0" max="0.95" step="0.01" v-model.number="beta" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="gdOpt">경사하강 최적 η*</button>
        <button class="alt" @click="hbOpt">무거운 공 최적 (η*, β*)</button>
      </div>
      <div class="pg-out">
        <div><span>안정 한계 2(1+β)/L</span><b>{{ limit.toFixed(3) }}</b></div>
        <div><span>유효 학습률 η/(1−β)</span><b>{{ (eta / (1 - beta)).toFixed(3) }}</b></div>
        <div><span>{{ T }}스텝 뒤 손실</span><b>{{ run.div ? '발산' : fin.toExponential(1) }}</b></div>
      </div>
      <div class="pg-note">β = 0에서 η를 2/L 가까이 올리면 가파른 방향으로 지그재그하고, 넘기면 발산합니다. κ를 키우면 경사하강은 완만한 방향에서 느려지고, 무거운 공의 최적 설정은 그 차이를 √κ 규모로 줄입니다.</div>
    </div>
  </div>
</template>
