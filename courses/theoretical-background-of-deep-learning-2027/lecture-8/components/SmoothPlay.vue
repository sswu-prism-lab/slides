<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// GCN 의 반복 평균 H ← Â H 가 노드 값을 뭉개는 속도 (책 정리 15.4.1). Â = D̃^{-1/2}(A+I)D̃^{-1/2}.
const kind = ref('path'), L = ref(4), lazy = ref(false)
const n = 12
const adj = computed(() => { const A = Array.from({ length: n }, () => new Array(n).fill(0)); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { if (i === j) continue; if (kind.value === 'complete') A[i][j] = 1; else if (Math.abs(i - j) === 1) A[i][j] = 1; else if (kind.value === 'ring' && Math.abs(i - j) === n - 1) A[i][j] = 1; else if (kind.value === 'bell' && false) A[i][j] = 0 } return A })
const hat = computed(() => { const A = adj.value.map((r, i) => r.map((v, j) => v + (i === j ? 1 : 0))); const dg = A.map(r => r.reduce((a, b) => a + b, 0)); return A.map((r, i) => r.map((v, j) => v / Math.sqrt(dg[i] * dg[j]))) })
const deg = computed(() => adj.value.map(r => 1 + r.reduce((a, b) => a + b, 0)))
const h0 = Array.from({ length: n }, (_, i) => (i < n / 2 ? 1 : -1) * (0.6 + 0.4 * Math.cos(i * 1.7)))
const step = h => { const g = hat.value.map(r => r.reduce((a, v, j) => a + v * h[j], 0)); return lazy.value ? g.map((v, i) => 0.5 * (v + h[i])) : g }
const traj = computed(() => { let h = h0.slice(); const out = [h]; for (let l = 0; l < 40; l++) { h = step(h); out.push(h) } return out })
// 차수의 제곱근 방향을 빼고 남는 성분의 크기 = 노드 사이의 차이
const spread = h => { const u = deg.value.map(Math.sqrt), nu = Math.hypot(...u), c = h.reduce((a, v, i) => a + v * u[i] / nu, 0); return Math.hypot(...h.map((v, i) => v - c * u[i] / nu)) }
const sp = computed(() => traj.value.map(spread))
const rate = computed(() => sp.value[30] > 1e-13 ? sp.value[30] / sp.value[29] : 0)
const cur = computed(() => traj.value[L.value])
const bx = lin(0, n - 1, 40, 410), by = lin(-1.1, 1.1, 150, 20)
const lx = lin(0, 40, 44, 428), ly = lin(-12, 1, 282, 186)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path :d="`M30 ${by(0)} H424`" style="fill: none; stroke: #9aa0a6; stroke-width: 1" />
      <g v-for="(v, i) in cur" :key="i">
        <path :d="`M${bx(i)} ${by(0)} V${by(v)}`" style="fill: none; stroke: #5c60a8; stroke-width: 3" />
        <circle :cx="bx(i)" :cy="by(v)" r="5" :style="{ fill: i < n / 2 ? '#c2410c' : '#4ba08f' }" />
      </g>
      <text class="pg-tick" x="34" y="16">{{ L }}층 뒤의 노드 값 (노드 12개, 처음에는 왼쪽 절반 +, 오른쪽 절반 −)</text>
      <path class="pg-axis" d="M44 186 V282 H428" />
      <text class="pg-tick" x="50" y="182">노드 사이의 차이 (로그 눈금)</text>
      <path :d="sp.map((v, l) => (l ? 'L' : 'M') + lx(l).toFixed(1) + ' ' + ly(Math.max(-12.3, Math.log10(Math.max(v, 1e-13)))).toFixed(1)).join(' ')" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <path :d="`M${lx(L)} 186 V282`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <text class="pg-tick" x="40" y="190" text-anchor="end">10</text>
      <text class="pg-tick" x="40" y="286" text-anchor="end">10⁻¹²</text>
      <text class="pg-tick" x="428" y="296" text-anchor="end">층 40</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="kind === 'path' ? 'alt' : 'ghost'" @click="kind = 'path'">경로</button>
        <button :class="kind === 'ring' ? 'alt' : 'ghost'" @click="kind = 'ring'">고리</button>
        <button :class="kind === 'complete' ? 'alt' : 'ghost'" @click="kind = 'complete'">완전 그래프</button>
      </div>
      <div class="pg-row">
        <label><span>층 수 L</span><b>{{ L }}</b></label>
        <input type="range" min="0" max="40" step="1" v-model.number="L" />
      </div>
      <div class="pg-btns">
        <button :class="lazy ? 'alt' : 'ghost'" @click="lazy = !lazy">잔차 ½(H + ÂH) {{ lazy ? '켜짐' : '꺼짐' }}</button>
      </div>
      <div class="pg-out">
        <div><span>층당 감쇠율 (실측, λ̄에 해당)</span><b>{{ rate.toFixed(3) }}</b></div>
        <div><span>{{ L }}층 뒤 노드 사이의 차이</span><b>{{ sp[L].toExponential(1) }}</b></div>
        <div><span>차이가 1/100이 되는 층 수</span><b>{{ rate > 0 && rate < 1 ? Math.ceil(Math.log(100) / -Math.log(rate)) : 1 }}</b></div>
      </div>
      <div class="pg-note">완전 그래프는 한 층에 뭉개지고, 성긴 경로는 수십 층을 버팁니다. 붕괴의 속도는 깊이가 아니라 그래프의 스펙트럼 간극이 정합니다. 잔차를 켜면 감쇠율이 1에 가까워져 붕괴가 늦어집니다. 가중치와 비선형이 없는 뼈대만 그린 것입니다.</div>
    </div>
  </div>
</template>
