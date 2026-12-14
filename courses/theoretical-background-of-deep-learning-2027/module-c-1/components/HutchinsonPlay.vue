<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin } from './pgutil.js'
// 하친슨 추정량 tr(A) = E[v^T A v] (책 식 27.10)과 그 분산 (식 27.12). d = 16의 고정된 비대칭 행렬.
const d = 16, r0 = rng(3)
const A = Array.from({ length: d }, (_, i) => Array.from({ length: d }, (_, j) => normal(r0) / Math.sqrt(d) + (i === j ? normal(r0) : 0)))
let tr = 0, vr = 0, fro = 0, tr2 = 0
for (let i = 0; i < d; i++) { tr += A[i][i]; for (let j = 0; j < d; j++) { fro += A[i][j] ** 2; tr2 += A[i][j] * A[j][i]; if (i < j) vr += (A[i][j] + A[j][i]) ** 2 } }
const vg = fro + tr2
const lk = ref(0), kind = ref('rad'), seed = ref(1)
const k = computed(() => 2 ** lk.value)
const est = computed(() => {
  const r = rng(seed.value * 7919 + lk.value * 31 + (kind.value === 'rad' ? 0 : 5)), out = []
  for (let n = 0; n < 600; n++) { let m = 0; for (let c = 0; c < k.value; c++) { const v = Array.from({ length: d }, () => kind.value === 'rad' ? (r() < 0.5 ? -1 : 1) : normal(r)); let q = 0; for (let i = 0; i < d; i++) { let w = 0; for (let j = 0; j < d; j++) w += A[i][j] * v[j]; q += v[i] * w } m += q } out.push(m / k.value) }
  return out
})
const mean = computed(() => est.value.reduce((x, y) => x + y) / est.value.length)
const vari = computed(() => est.value.reduce((x, y) => x + (y - mean.value) ** 2, 0) / est.value.length)
const W = 3.2 * Math.sqrt(vg), sx = lin(tr - W, tr + W, 34, 430), nb = 41
const bins = computed(() => { const c = new Array(nb).fill(0); for (const e of est.value) { const i = Math.floor((e - tr + W) / (2 * W) * nb); if (i >= 0 && i < nb) c[i]++ } return c })
const sy = computed(() => lin(0, Math.max(...bins.value), 276, 34))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 276 H430" />
      <rect v-for="(c, i) in bins" :key="i" :x="34 + i * 396 / nb + 0.5" :y="sy(c)" :width="396 / nb - 1" :height="276 - sy(c)" fill="#5c60a8" fill-opacity="0.75" />
      <path :d="`M${sx(tr)} 20 V276`" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="5 3" />
      <text class="pg-tick" :x="sx(tr) + 5" y="28" fill="#c2410c">참값 tr(A) = {{ tr.toFixed(3) }}</text>
      <text class="pg-tick" x="428" y="292" text-anchor="end">추정값 600개의 분포</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>한 추정에 쓰는 벡터의 수 k</span><b>{{ k }}</b></label><input type="range" min="0" max="6" step="1" v-model.number="lk" /></div>
      <div class="pg-btns"><button :class="{ ghost: kind !== 'rad' }" @click="kind = 'rad'">라데마허</button><button :class="{ ghost: kind !== 'gau' }" @click="kind = 'gau'">표준정규</button><button class="alt" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>추정값의 평균</span><b>{{ mean.toFixed(3) }}</b></div>
        <div><span>추정값의 분산</span><b>{{ vari.toFixed(3) }}</b></div>
        <div><span>이론 분산 (이 종류, k)</span><b>{{ ((kind === 'rad' ? vr : vg) / k).toFixed(3) }}</b></div>
        <div><span>k = 1의 이론 분산: 라데마허, 정규</span><b>{{ vr.toFixed(2) }}, {{ vg.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">평균은 k와 무관하게 참값 근처입니다. 분산은 1/k로 줄어듭니다. 이 행렬은 대각 성분이 커서 표준정규 쪽 분산이 더 큽니다. 라데마허에서는 대각 성분이 분산에 들어가지 않습니다.</div>
    </div>
  </div>
</template>
