<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path, lstsq, cholesky, solveL, solveLT } from './pgutil.js'
// 무작위 ReLU 특징 회귀 (책 33.4절). n = 30 을 고정하고 특징 수 P 를 훑는다. 최소 노름 해와 능형 해의 시험 위험.
const n = 30, d0 = 6, PMAX = 120, NT = 100, REPS = 12
const Ps = [3, 6, 9, 12, 15, 18, 21, 24, 26, 28, 29, 30, 31, 32, 34, 36, 40, 45, 52, 60, 75, 90, 120]
const sig = ref(0.5), llam = ref(-1), ridge = ref(false), pi = ref(11), seed = ref(1)
const base = computed(() => {
  const r = rng(seed.value * 7919 + 3)
  const W = Array.from({ length: PMAX }, () => Array.from({ length: d0 }, () => normal(r) / Math.sqrt(d0)))
  let beta = Array.from({ length: d0 }, () => normal(r)); const bn = Math.hypot(...beta); beta = beta.map(v => v / bn * 2)
  const feat = x => W.map(w => Math.max(0, w.reduce((s, wj, j) => s + wj * x[j], 0)))
  const mk = m => { const X = Array.from({ length: m }, () => Array.from({ length: d0 }, () => normal(r))); return { Z: X.map(feat), f: X.map(x => x.reduce((s, v, j) => s + v * beta[j], 0)), e: X.map(() => normal(r)) } }
  return { te: mk(NT), tr: Array.from({ length: REPS }, () => mk(n)) }
})
function fit(Z, y, P, lam) {                       // P < n 은 원 문제의 QR, P >= n 은 쌍대의 촐레스키
  if (P < n) return lstsq(Z.map(z => z.slice(0, P)), y, lam)
  const K = Z.map(zi => Z.map(zj => { let s = 0; for (let k = 0; k < P; k++) s += zi[k] * zj[k]; return s }))
  let tr = 0; for (let i = 0; i < n; i++) tr += K[i][i]
  for (let i = 0; i < n; i++) K[i][i] += Math.max(lam, 1e-11 * tr / n)
  const L = cholesky(K), a = solveLT(L, solveL(L, y)), b = new Array(P).fill(0)
  for (let i = 0; i < n; i++) for (let k = 0; k < P; k++) b[k] += Z[i][k] * a[i]
  return b
}
const curve = lam => Ps.map(P => { const v = []
  for (const t of base.value.tr) { const b = fit(t.Z, t.f.map((f, i) => f + sig.value * t.e[i]), P, lam); let s = 0
    for (let i = 0; i < NT; i++) { let p = 0; for (let k = 0; k < P; k++) p += base.value.te.Z[i][k] * b[k]; s += (p - base.value.te.f[i]) ** 2 } v.push(s / NT) }
  v.sort((a, b) => a - b); return (v[5] + v[6]) / 2 })       // 반복 12회의 중앙값 (참 함수에 대한 초과 위험)
const r0 = computed(() => curve(0)), r1 = computed(() => curve(10 ** llam.value))
const amp = computed(() => Ps.map(P => { const v = []          // 잡음 증폭 sum 1/s_j^2 = tr((Z Z^T)^-1) 또는 tr((Z^T Z)^-1)
  for (const t of base.value.tr) { const m = Math.min(n, P), G = []
    for (let i = 0; i < m; i++) { G.push(new Array(m)); for (let j = 0; j < m; j++) { let s = 0
      if (P >= n) for (let k = 0; k < P; k++) s += t.Z[i][k] * t.Z[j][k]; else for (let k = 0; k < n; k++) s += t.Z[k][i] * t.Z[k][j]
      G[i][j] = s } }
    const L = cholesky(G); let tr = 0
    for (let c = 0; c < m; c++) { const e = new Array(m).fill(0); e[c] = 1; const x = solveL(L, e); for (const u of x) tr += u * u } v.push(tr) }
  v.sort((a, b) => a - b); return (v[5] + v[6]) / 2 }))
const sx = P => lin(Math.log10(0.1), Math.log10(4), 44, 430)(Math.log10(P / n))
const sy = v => lin(-2, 2.5, 262, 24)(Math.max(-2, Math.min(2.5, Math.log10(v))))
const ay = v => lin(-2, 5, 262, 24)(Math.max(-2, Math.min(5, Math.log10(v))))
const P = computed(() => Ps[pi.value])
const fmt = v => (v >= 100 ? v.toFixed(0) : v >= 1 ? v.toFixed(2) : v.toFixed(3))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 24 V262 H430" />
      <path :d="`M${sx(n)} 24 V262`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="path(Ps.map((p, i) => [sx(p), ay(amp[i])]))" style="fill: none; stroke: #9aa0a6; stroke-width: 1.4; stroke-dasharray: 2 3" />
      <path :d="path(Ps.map((p, i) => [sx(p), sy(r0[i])]))" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <path v-if="ridge" :d="path(Ps.map((p, i) => [sx(p), sy(r1[i])]))" style="fill: none; stroke: #4ba08f; stroke-width: 2.2" />
      <circle :cx="sx(P)" :cy="sy(r0[pi])" r="4.5" style="fill: #c2410c" />
      <circle v-if="ridge" :cx="sx(P)" :cy="sy(r1[pi])" r="4.5" style="fill: #4ba08f" />
      <text v-for="g in [0.1, 0.25, 0.5, 1, 2, 4]" :key="g" class="pg-tick" :x="sx(g * n)" y="278" text-anchor="middle">{{ g }}</text>
      <text v-for="e in [-2, -1, 0, 1, 2]" :key="e" class="pg-tick" x="40" :y="sy(10 ** e) + 3" text-anchor="end">{{ 10 ** e }}</text>
      <text class="pg-tick" x="237" y="294" text-anchor="middle">특징 수 / 표본 수 (P/n, n = 30)</text>
      <text class="pg-tick" x="50" y="20" style="fill: #c2410c">최소 노름 해의 초과 위험</text>
      <text v-if="ridge" class="pg-tick" x="190" y="20" style="fill: #4ba08f">능형</text>
      <text class="pg-tick" x="250" y="20" style="fill: #9aa0a6">잡음 증폭 Σ 1/s² (점선, 다른 눈금)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>살펴볼 특징 수 P</span><b>{{ P }} (P/n = {{ (P / n).toFixed(2) }})</b></label>
        <input type="range" min="0" :max="Ps.length - 1" step="1" v-model.number="pi" />
      </div>
      <div class="pg-row">
        <label><span>레이블 잡음 σ</span><b>{{ sig.toFixed(2) }}</b></label>
        <input type="range" min="0" max="1.5" step="0.05" v-model.number="sig" />
      </div>
      <div class="pg-row">
        <label><span>능형 계수 λ</span><b>{{ ridge ? (10 ** llam).toExponential(1) : '끔' }}</b></label>
        <input type="range" min="-3" max="1.5" step="0.1" v-model.number="llam" :disabled="!ridge" />
      </div>
      <div class="pg-btns">
        <button :class="ridge ? 'alt' : 'ghost'" @click="ridge = !ridge">능형 {{ ridge ? '켜짐' : '꺼짐' }}</button>
        <button class="ghost" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>초과 위험: 최소 노름</span><b>{{ fmt(r0[pi]) }}</b></div>
        <div><span>초과 위험: 능형</span><b>{{ ridge ? fmt(r1[pi]) : '—' }}</b></div>
        <div><span>잡음 증폭 Σ 1/s²</span><b>{{ fmt(amp[pi]) }}</b></div>
        <div><span>봉우리 / P = 4n에서의 위험</span><b>{{ fmt(Math.max(...r0)) }} / {{ fmt(r0[Ps.length - 1]) }}</b></div>
      </div>
      <div class="pg-note">봉우리는 P = n에 서고, 회색 점선(특잇값의 역제곱 합)이 같은 자리에서 솟습니다. 잡음을 0으로 내리면 봉우리가 낮아집니다. 능형을 켜면 봉우리가 사라집니다. 무작위 ReLU 특징, 반복 12회의 중앙값입니다.</div>
    </div>
  </div>
</template>
