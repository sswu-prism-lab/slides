<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin } from './pgutil.js'
// 선형 교사–학생 문제의 온라인 SGD와 축약 방정식 (책 43.6절, 식 (43.15)). 데이터를 되쓰면 축약이 깨진다.
const N = 300, AMAX = 8
const eta = ref(0.5), reuse = ref(false), aP = ref(1.0), seed = ref(1)
const ode = computed(() => { const out = [[0, 0, 0]]; let R = 0, Q = 0; const d = 1 / 200; for (let k = 1; k <= AMAX * 200; k++) { const dR = eta.value * (1 - R), dQ = 2 * eta.value * (R - Q) + eta.value ** 2 * (1 - 2 * R + Q); R += d * dR; Q += d * dQ; if (k % 10 === 0) out.push([k * d, R, Q]) } return out })
const sim = computed(() => {
  const r = rng(seed.value * 7919), ws = new Float64Array(N), w = new Float64Array(N)
  let nn = 0; for (let i = 0; i < N; i++) { ws[i] = normal(r); nn += ws[i] * ws[i] } const sc = Math.sqrt(N / nn); for (let i = 0; i < N; i++) ws[i] *= sc
  const P = Math.max(1, Math.round(aP.value * N)), data = []
  if (reuse.value) for (let p = 0; p < P; p++) { const x = new Float64Array(N); for (let i = 0; i < N; i++) x[i] = normal(r) / Math.sqrt(N); data.push(x) }
  const out = [[0, 0, 0]], x0 = new Float64Array(N)
  for (let t = 1; t <= AMAX * N; t++) {
    let x = x0
    if (reuse.value) x = data[(r() * P) | 0]; else for (let i = 0; i < N; i++) x[i] = normal(r) / Math.sqrt(N)
    let y = 0, f = 0; for (let i = 0; i < N; i++) { y += ws[i] * x[i]; f += w[i] * x[i] }
    const g = eta.value * (y - f); for (let i = 0; i < N; i++) w[i] += g * x[i]
    if (t % (N / 10) === 0) { let R = 0, Q = 0; for (let i = 0; i < N; i++) { R += w[i] * ws[i]; Q += w[i] * w[i] } out.push([t / N, R / N, Q / N]) }
  }
  return out
})
const eg = p => 0.5 * (p[2] - 2 * p[1] + 1)
const sx = lin(0, AMAX, 34, 430), sy = lin(0, 1.1, 276, 10)
const line = (arr, f) => arr.map((p, i) => (i ? 'L' : 'M') + sx(p[0]).toFixed(1) + ' ' + sy(Math.min(1.1, f(p))).toFixed(1)).join(' ')
const last = a => a[a.length - 1]
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 10 V276 H430" />
      <text class="pg-tick" x="430" y="292" text-anchor="end">α = t / N</text>
      <text class="pg-tick" x="30" y="280" text-anchor="end">0</text><text class="pg-tick" x="30" y="38" text-anchor="end">1</text>
      <path :d="`M34 ${sy(1)} H430`" stroke="#9aa0a6" stroke-dasharray="3 4" stroke-width="0.8" />
      <path :d="line(ode, p => p[1])" fill="none" stroke="#5c60a8" stroke-width="1.4" stroke-dasharray="6 4" />
      <path :d="line(ode, p => p[2])" fill="none" stroke="#4ba08f" stroke-width="1.4" stroke-dasharray="6 4" />
      <path :d="line(ode, eg)" fill="none" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="6 4" />
      <path :d="line(sim, p => p[1])" fill="none" stroke="#5c60a8" stroke-width="2" />
      <path :d="line(sim, p => p[2])" fill="none" stroke="#4ba08f" stroke-width="2" />
      <path :d="line(sim, eg)" fill="none" stroke="#c2410c" stroke-width="2" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>걸음 폭 η</span><b>{{ eta.toFixed(2) }}</b></label><input type="range" min="0.1" max="1.9" step="0.05" v-model.number="eta" /></div>
      <div class="pg-btns">
        <button :class="{ ghost: reuse }" @click="reuse = false">걸음마다 새 표본</button>
        <button :class="{ ghost: !reuse }" class="alt" @click="reuse = true">데이터 재사용</button>
        <button class="ghost" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-row" v-if="reuse"><label><span>데이터 수 P / N</span><b>{{ aP.toFixed(2) }}</b></label><input type="range" min="0.25" max="4" step="0.05" v-model.number="aP" /></div>
      <div class="pg-legend"><span><i style="border-color:#5c60a8"></i>R</span><span><i style="border-color:#4ba08f"></i>Q</span><span><i style="border-color:#c2410c"></i>일반화 오차 ε_g</span><span>실선: SGD (N = {{ N }}), 파선: 축약 방정식</span></div>
      <div class="pg-out">
        <div><span>α = 8에서 ε_g (SGD)</span><b>{{ eg(last(sim)).toFixed(4) }}</b></div>
        <div><span>α = 8에서 ε_g (축약 방정식)</span><b>{{ eg(last(ode)).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">새 표본을 쓰면 N차원 궤적이 두 스칼라의 방정식을 따릅니다. 같은 데이터를 되쓰면 갱신에 쓰는 x가 현재 w와 독립이 아니게 되어 궤적이 예측에서 벗어납니다.</div>
    </div>
  </div>
</template>
