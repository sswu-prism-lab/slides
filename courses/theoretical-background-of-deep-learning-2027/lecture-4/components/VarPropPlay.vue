<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// ReLU 망의 층별 활성 2차 모멘트 (책 식 7.2). Var[w] = s²/n 이면 층당 배율이 s²/2.
const s2 = ref(2), lw = ref(6), seed = ref(1)      // lw = log2 폭
const L = 40
const n = computed(() => 2 ** lw.value)
const sim = computed(() => {
  const r = rng(seed.value * 7919 + lw.value * 31 + Math.round(s2.value * 100)), N = n.value, B = 6, out = []
  let h = Array.from({ length: B }, () => Array.from({ length: N }, () => normal(r)))
  const sc = Math.sqrt(s2.value / N)
  for (let l = 0; l < L; l++) {
    const W = Array.from({ length: N }, () => Float64Array.from({ length: N }, () => normal(r) * sc))
    let acc = 0
    h = h.map(x => { const z = new Array(N); for (let i = 0; i < N; i++) { let s = 0; const w = W[i]; for (let j = 0; j < N; j++) s += w[j] * x[j]; z[i] = s > 0 ? s : 0; acc += z[i] * z[i] } return z })
    out.push(Math.log10(Math.max(acc / (B * N), 1e-300)))
  }
  return out
})
const sx = lin(1, L, 44, 428), sy = lin(-12, 12, 262, 22)
const cl = v => Math.max(-12.6, Math.min(12.6, v))
const dSim = computed(() => sim.value.map((v, i) => (i ? 'L' : 'M') + sx(i + 1).toFixed(1) + ' ' + sy(cl(v)).toFixed(1)).join(' '))
const base = computed(() => s2.value / 2)
const dTh = computed(() => { const b = Math.log10(base.value), o = Math.log10(s2.value / 2); let s = ''; for (let l = 1; l <= L; l++) s += (l > 1 ? 'L' : 'M') + sx(l).toFixed(1) + ' ' + sy(cl(o + (l - 1) * b)).toFixed(1) + ' '; return s })
const measured = computed(() => 10 ** ((sim.value[L - 1] - sim.value[0]) / (L - 1)))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 22 V262 H428" />
      <path :d="`M44 ${sy(0)} H428`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <template v-for="t in [-12, -6, 0, 6, 12]" :key="t"><text class="pg-tick" x="40" :y="sy(t) + 4" text-anchor="end">{{ t === 0 ? '1' : '10^' + t }}</text></template>
      <template v-for="t in [1, 10, 20, 30, 40]" :key="t"><text class="pg-tick" :x="sx(t)" y="276" text-anchor="middle">{{ t }}</text></template>
      <text class="pg-tick" x="236" y="292" text-anchor="middle">층</text>
      <text class="pg-tick" x="50" y="16">활성의 2차 모멘트 E[h²] (로그 눈금)</text>
      <path :d="dTh" style="fill: none; stroke: #9aa0a6; stroke-width: 1.6; stroke-dasharray: 6 3" />
      <path :d="dSim" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>초기화 눈금 s² (Var[w] = s²/n)</span><b>{{ s2.toFixed(2) }}</b></label>
        <input type="range" min="0.8" max="3.2" step="0.05" v-model.number="s2" />
      </div>
      <div class="pg-row">
        <label><span>폭 n</span><b>{{ n }}</b></label>
        <input type="range" min="3" max="7" step="1" v-model.number="lw" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="s2 = 1">Xavier (s² = 1)</button>
        <button class="alt" @click="s2 = 2">He (s² = 2)</button>
        <button class="ghost" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>이론: 층당 배율 s²/2</span><b>{{ base.toFixed(3) }}</b></div>
        <div><span>실측: 층당 배율</span><b>{{ measured.toFixed(3) }}</b></div>
        <div><span>이론: 40층 뒤의 배율</span><b>{{ (base ** 39).toExponential(1) }}</b></div>
      </div>
      <div class="pg-note">보라색이 무작위 ReLU 망 하나의 실측, 회색 점선이 식 (7.2)의 예측입니다. s² = 2에서만 평평합니다. 폭을 줄이고 다시 뽑으면 He 눈금에서도 실측이 이론선에서 벗어납니다. 그 요동이 n^(-1/2) 규모입니다.</div>
    </div>
  </div>
</template>
