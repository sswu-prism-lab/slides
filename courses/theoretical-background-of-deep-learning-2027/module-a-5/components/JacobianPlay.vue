<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin } from './pgutil.js'
// 무작위 행렬 L개의 곱의 로그 특잇값 (책 44.5절). 반복 QR로 추정한다. 직교 곱은 벌어지지 않고 가우시안 곱은 깊이와 함께 벌어진다.
const N = 24
const L = ref(16), seed = ref(1)
function qr(A) { // 수정 그람–슈미트. A는 열 벡터 배열. Q(열 배열)와 R의 대각을 돌려준다.
  const Q = [], d = []
  for (let j = 0; j < N; j++) { const v = A[j].slice(); for (const q of Q) { let dot = 0; for (let i = 0; i < N; i++) dot += q[i] * v[i]; for (let i = 0; i < N; i++) v[i] -= dot * q[i] } let nn = 0; for (let i = 0; i < N; i++) nn += v[i] * v[i]; nn = Math.sqrt(nn); d.push(nn); Q.push(v.map(x => x / nn)) }
  return { Q, d }
}
const gauss = r => Array.from({ length: N }, () => Array.from({ length: N }, () => normal(r) / Math.sqrt(N)))
const mul = (W, Q) => Q.map(q => { const out = new Array(N).fill(0); for (let c = 0; c < N; c++) { const col = W[c], qc = q[c]; for (let i = 0; i < N; i++) out[i] += col[i] * qc } return out })
function spectrum(kind) {
  const r = rng(seed.value * 15485863 + (kind === 'orth' ? 1 : 2))
  let Q = Array.from({ length: N }, (_, j) => Array.from({ length: N }, (_, i) => (i === j ? 1 : 0)))
  const logs = new Array(N).fill(0)
  for (let l = 0; l < L.value; l++) { let W = gauss(r); if (kind === 'orth') W = qr(W).Q; const f = qr(mul(W, Q)); Q = f.Q; for (let i = 0; i < N; i++) logs[i] += Math.log(f.d[i]) }
  return logs.sort((a, b) => b - a)
}
const sg = computed(() => spectrum('gauss')), so = computed(() => spectrum('orth'))
const sd = a => { const m = a.reduce((x, y) => x + y, 0) / a.length; return Math.sqrt(a.reduce((x, y) => x + (y - m) ** 2, 0) / a.length) }
const ymax = computed(() => Math.max(2, ...sg.value.map(Math.abs)) * 1.05)
const sx = lin(0, N - 1, 44, 426), sy = computed(() => lin(-ymax.value, ymax.value, 268, 14))
const path = a => a.map((v, i) => (i ? 'L' : 'M') + sx(i).toFixed(1) + ' ' + sy.value(v).toFixed(1)).join(' ')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V268" /><path class="pg-axis" :d="`M44 ${sy(0)} H426`" />
      <text class="pg-tick" x="40" :y="sy(0) + 3" text-anchor="end">0</text>
      <text class="pg-tick" x="40" y="22" text-anchor="end">{{ ymax.toFixed(0) }}</text><text class="pg-tick" x="40" y="268" text-anchor="end">−{{ ymax.toFixed(0) }}</text>
      <text class="pg-tick" x="426" y="288" text-anchor="end">특잇값의 순위 (N = {{ N }})</text><text class="pg-tick" x="50" y="12">log s</text>
      <path :d="path(sg)" fill="none" stroke="#c2410c" stroke-width="2" /><circle v-for="(v, i) in sg" :key="'g' + i" :cx="sx(i)" :cy="sy(v)" r="2.4" fill="#c2410c" />
      <path :d="path(so)" fill="none" stroke="#4ba08f" stroke-width="2" /><circle v-for="(v, i) in so" :key="'o' + i" :cx="sx(i)" :cy="sy(v)" r="2.4" fill="#4ba08f" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>곱하는 행렬의 수 L (깊이)</span><b>{{ L }}</b></label><input type="range" min="1" max="64" step="1" v-model.number="L" /></div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-legend"><span><i style="border-color:#c2410c"></i>가우시안 곱</span><span><i style="border-color:#4ba08f"></i>직교 곱</span></div>
      <div class="pg-out">
        <div><span>log s의 표준편차 (가우시안)</span><b>{{ sd(sg).toFixed(3) }}</b></div>
        <div><span>log s의 표준편차 (직교)</span><b>{{ sd(so).toExponential(1) }}</b></div>
        <div><span>log s의 평균 (가우시안)</span><b>{{ (sg.reduce((a, b) => a + b, 0) / N).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">두 경우 모두 평균 제곱 특잇값이 1이 되도록 규격화했습니다. 직교 행렬의 곱은 직교이므로 특잇값이 모두 1입니다. 가우시안 곱은 로그 특잇값이 깊이에 비례해 갈라집니다. 비선형은 넣지 않은 순수한 곱입니다.</div>
    </div>
  </div>
</template>
