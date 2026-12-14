<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path, cholesky, solveL, solveLT } from './pgutil.js'
// 최소 노름 보간자의 위험 = 편향 + 분산 (책 명제 33.5.2). 스펙트럼 λ_j = j^-α, n = 30, d = 300, 신호는 앞의 세 방향.
const n = 30, d = 300, REPS = 8
const alphas = Array.from({ length: 13 }, (_, i) => i * 0.25)
const ai = ref(4), sig = ref(0.5), seed = ref(1)
const grid = computed(() => alphas.map((al, gi) => {            // 잡음 표준편차 1 에서의 분산을 구해 두고 σ² 를 곱한다
  const r = rng(seed.value * 104729 + gi * 31), lam = Array.from({ length: d }, (_, j) => (j + 1) ** -al); let bias = 0, v1 = 0
  for (let rep = 0; rep < REPS; rep++) {
    const Z = Array.from({ length: n }, () => lam.map(l => Math.sqrt(l) * normal(r)))
    const K = Z.map(zi => Z.map(zj => { let s = 0; for (let k = 0; k < d; k++) s += zi[k] * zj[k]; return s }))
    for (let i = 0; i < n; i++) K[i][i] *= 1 + 1e-10
    const L = cholesky(K), sol = y => { const a = solveLT(L, solveL(L, y)), b = new Array(d).fill(0); for (let i = 0; i < n; i++) for (let k = 0; k < d; k++) b[k] += Z[i][k] * a[i]; return b }
    const bs = sol(Z.map(z => z[0] + z[1] + z[2])), bn = sol(Z.map(() => normal(r)))
    for (let k = 0; k < d; k++) { bias += lam[k] * (bs[k] - (k < 3 ? 1 : 0)) ** 2; v1 += lam[k] * bn[k] ** 2 }
  }
  const tr = lam.reduce((a, b) => a + b, 0)
  return { bias: bias / REPS, v1: v1 / REPS, r0: tr / lam[0], lam }
}))
const cur = computed(() => grid.value[ai.value])
const risk = g => g.bias + sig.value ** 2 * g.v1
const best = computed(() => { let b = 0; grid.value.forEach((g, i) => { if (risk(g) < risk(grid.value[b])) b = i }); return b })
const sx = lin(0, 3, 44, 430), sy = v => lin(-3, 1, 262, 150)(Math.max(-3, Math.min(1, Math.log10(v))))
const bx = lin(0, Math.log10(d), 44, 430), by = v => lin(-6, 0, 118, 30)(Math.max(-6, Math.log10(v)))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text class="pg-tick" x="48" y="20">스펙트럼 λ_j = j^(−α) (로그–로그)</text>
      <path class="pg-axis" d="M44 30 V118 H430" />
      <path :d="path(cur.lam.map((l, j) => [bx(Math.log10(j + 1)), by(l)]))" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <path :d="`M${bx(Math.log10(n))} 30 V118`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <text class="pg-tick" :x="bx(Math.log10(n)) + 4" y="42" style="fill: #9aa0a6">j = n</text>
      <path class="pg-axis" d="M44 150 V262 H430" />
      <path :d="path(grid.map((g, i) => [sx(alphas[i]), sy(g.bias)]))" style="fill: none; stroke: #5c60a8; stroke-width: 1.6" />
      <path :d="path(grid.map((g, i) => [sx(alphas[i]), sy(sig * sig * g.v1)]))" style="fill: none; stroke: #4ba08f; stroke-width: 1.6" />
      <path :d="path(grid.map((g, i) => [sx(alphas[i]), sy(risk(g))]))" style="fill: none; stroke: #c2410c; stroke-width: 2.4" />
      <circle :cx="sx(alphas[ai])" :cy="sy(risk(cur))" r="4.5" style="fill: #c2410c" />
      <text v-for="a in [0, 1, 2, 3]" :key="a" class="pg-tick" :x="sx(a)" y="278" text-anchor="middle">{{ a }}</text>
      <text v-for="e in [-3, -2, -1, 0, 1]" :key="e" class="pg-tick" x="40" :y="sy(10 ** e) + 3" text-anchor="end">{{ 10 ** e }}</text>
      <text class="pg-tick" x="237" y="294" text-anchor="middle">감쇠율 α</text>
      <text class="pg-tick" x="50" y="144"><tspan style="fill: #c2410c">초과 위험</tspan> = <tspan style="fill: #5c60a8">편향</tspan> + <tspan style="fill: #4ba08f">분산</tspan></text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>감쇠율 α</span><b>{{ alphas[ai].toFixed(2) }}</b></label>
        <input type="range" min="0" :max="alphas.length - 1" step="1" v-model.number="ai" />
      </div>
      <div class="pg-row">
        <label><span>레이블 잡음 σ</span><b>{{ sig.toFixed(2) }}</b></label>
        <input type="range" min="0" max="1.5" step="0.05" v-model.number="sig" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>학습 잔차</span><b>0 (모든 α에서 보간)</b></div>
        <div><span>편향 (잘려 나간 신호)</span><b>{{ cur.bias.toFixed(4) }}</b></div>
        <div><span>분산 (흡수된 잡음)</span><b>{{ (sig * sig * cur.v1).toFixed(4) }}</b></div>
        <div><span>초과 위험 / r₀ = tr Σ / λ₁</span><b>{{ risk(cur).toFixed(4) }} / {{ cur.r0.toFixed(1) }}</b></div>
        <div><span>위험이 가장 낮은 α</span><b>{{ alphas[best].toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">모든 점이 학습 데이터를 정확히 맞힙니다. 평평한 스펙트럼(α = 0)에서는 r₀가 n보다 커서 신호를 못 배우고(편향), 가파른 스펙트럼에서는 잡음을 흘려보낼 꼬리가 없습니다(분산). 잡음을 키우면 최적의 α가 왼쪽으로 옵니다. n = 30, d = 300, 반복 8회입니다.</div>
    </div>
  </div>
</template>
