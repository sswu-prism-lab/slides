<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 상대 대비 (D_max − D_min)/D_min 과 참여 비율 (책 정리 20.3.1, 20.3.5항). 겉보기 차원 d, 내재 차원 k.
const lk = ref(8), seed = ref(1)                       // 내재 차원 k = 2^lk (8 이면 '독립')
const ds = [2, 4, 8, 16, 32, 64, 128, 256]
const k = computed(() => 2 ** lk.value)
function stat(d, kk, r) {
  const n = 120, kq = Math.min(kk, d)
  const P = kq < d ? Array.from({ length: kq }, () => Float64Array.from({ length: d }, () => normal(r) / Math.sqrt(kq))) : null
  const pt = () => { if (!P) return Float64Array.from({ length: d }, () => normal(r)); const z = Array.from({ length: kq }, () => normal(r)); const x = new Float64Array(d); for (let a = 0; a < kq; a++) for (let j = 0; j < d; j++) x[j] += z[a] * P[a][j]; return x }
  const X = Array.from({ length: n }, pt); let c = 0
  for (let q = 0; q < 8; q++) { let mn = 1e9, mx = 0; for (let i = 8; i < n; i++) { let s = 0; for (let j = 0; j < d; j++) s += (X[q][j] - X[i][j]) ** 2; s = Math.sqrt(s); if (s < mn) mn = s; if (s > mx) mx = s } c += (mx - mn) / mn }
  return c / 8
}
const curve = computed(() => { const r = rng(seed.value * 17 + lk.value); return ds.map(d => stat(d, k.value, r)) })
const iid = computed(() => { const r = rng(seed.value * 17 + 999); return ds.map(d => stat(d, 1e9, r)) })
const sx = lin(1, 8, 50, 425), sy = lin(-1, 2.3, 258, 30)
const ln = arr => arr.map((v, i) => (i ? 'L' : 'M') + sx(i + 1) + ' ' + sy(Math.max(-1.1, Math.min(2.4, Math.log10(v)))).toFixed(1)).join(' ')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 30 V258 H425" />
      <text v-for="t in [-1, 0, 1, 2]" :key="t" class="pg-tick" x="46" :y="sy(t) + 4" text-anchor="end">{{ 10 ** t }}</text>
      <path :d="ln(iid)" style="fill: none; stroke: #9aa0a6; stroke-width: 1.8; stroke-dasharray: 5 3" />
      <path :d="ln(curve)" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <circle v-for="(v, i) in curve" :key="i" :cx="sx(i + 1)" :cy="sy(Math.max(-1.1, Math.min(2.4, Math.log10(v))))" r="4" style="fill: #5c60a8" />
      <text v-for="(dd, i) in ds" :key="'t' + dd" class="pg-tick" :x="sx(i + 1)" y="274" text-anchor="middle">{{ dd }}</text>
      <text class="pg-tick" x="238" y="292" text-anchor="middle">겉보기 차원 d</text>
      <text class="pg-tick" x="56" y="22">상대 대비 (가장 먼 점 − 가장 가까운 점) / 가장 가까운 점</text>
      <text class="pg-tick" x="300" y="48" style="fill: #9aa0a6">좌표가 독립 (점선)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>내재 차원 k</span><b>{{ k >= 256 ? '제한 없음 (독립)' : k }}</b></label>
        <input type="range" min="1" max="8" step="1" v-model.number="lk" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="lk = 2">k = 4</button>
        <button class="alt" @click="lk = 8">독립</button>
        <button class="ghost" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>d = 256의 상대 대비</span><b>{{ curve[7].toFixed(2) }}</b></div>
        <div><span>같은 차원의 독립 가우시안</span><b>{{ iid[7].toFixed(2) }}</b></div>
        <div><span>d = 2의 상대 대비</span><b>{{ curve[0].toFixed(1) }}</b></div>
      </div>
      <div class="pg-note">좌표가 독립이면 대비가 d^(−1/2)로 줄어 가장 가까운 점과 가장 먼 점이 구별되지 않습니다. 데이터가 k차원 부분공간에 있으면 겉보기 차원을 아무리 늘려도 d = k의 값에 머뭅니다. 거리 집중을 정하는 것은 겉보기 차원이 아니라 유효 차원입니다. 점 112개, 질의 8개의 평균입니다.</div>
    </div>
  </div>
</template>
