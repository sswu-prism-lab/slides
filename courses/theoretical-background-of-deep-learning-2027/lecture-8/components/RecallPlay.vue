<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 선형 연상 기억 S = Σ k vᵀ 의 회상 (책 식 14.8, 14.7.5항). 무작위 키, 값은 V 개 가운데 하나.
const ldk = ref(5), gamma = ref(1), seed = ref(1)      // d_k = 2^ldk
const dk = computed(() => 2 ** ldk.value)
const V = 32, ms = [2, 4, 8, 16, 32, 64, 128, 256]
function acc(m, d, g, r) {
  let ok = 0; const T = 3
  for (let tr = 0; tr < T; tr++) {
    const keys = Array.from({ length: m }, () => Float64Array.from({ length: d }, () => normal(r) / Math.sqrt(d)))
    const vals = Array.from({ length: m }, () => Math.floor(r() * V))
    const S = Array.from({ length: V }, () => new Float64Array(d))        // S[값][키 좌표]
    for (let i = 0; i < m; i++) { const w = g ** (m - 1 - i), row = S[vals[i]], k = keys[i]; for (let c = 0; c < d; c++) row[c] += w * k[c] }
    for (let i = 0; i < m; i++) { let best = -1e9, arg = -1; const k = keys[i]; for (let v = 0; v < V; v++) { let s = 0; const row = S[v]; for (let c = 0; c < d; c++) s += row[c] * k[c]; if (s > best) { best = s; arg = v } } if (arg === vals[i]) ok++ }
  }
  return ok / (m * T)
}
const curve = computed(() => { const r = rng(seed.value * 7 + ldk.value * 131 + Math.round(gamma.value * 1000)); return ms.map(m => acc(m, dk.value, gamma.value, r)) })
const sx = lin(1, 8, 50, 425), sy = lin(0, 1, 258, 30)
const half = computed(() => { const i = curve.value.findIndex(v => v < 0.5); return i < 0 ? '> 256' : String(ms[i]) })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 30 V258 H425" />
      <text class="pg-tick" x="46" y="34" text-anchor="end">1</text>
      <text class="pg-tick" x="46" y="262" text-anchor="end">0</text>
      <path :d="`M50 ${sy(1 / V)} H425`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="`M${sx(Math.log2(dk))} 30 V258`" style="fill: none; stroke: #4ba08f; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <text class="pg-tick" :x="sx(Math.log2(dk)) + 4" y="42" style="fill: #4ba08f">m = d_k</text>
      <path :d="curve.map((v, i) => (i ? 'L' : 'M') + sx(i + 1) + ' ' + sy(v).toFixed(1)).join(' ')" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <circle v-for="(v, i) in curve" :key="i" :cx="sx(i + 1)" :cy="sy(v)" r="4" style="fill: #5c60a8" />
      <text v-for="(m, i) in ms" :key="'t' + m" class="pg-tick" :x="sx(i + 1)" y="274" text-anchor="middle">{{ m }}</text>
      <text class="pg-tick" x="238" y="292" text-anchor="middle">저장한 쌍의 수 m</text>
      <text class="pg-tick" x="56" y="22">회상 정확도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>상태 차원 d_k</span><b>{{ dk }}</b></label>
        <input type="range" min="3" max="8" step="1" v-model.number="ldk" />
      </div>
      <div class="pg-row">
        <label><span>감쇠 γ</span><b>{{ gamma.toFixed(2) }}</b></label>
        <input type="range" min="0.8" max="1" step="0.01" v-model.number="gamma" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="seed++">다시 뽑기</button>
        <button class="alt" @click="gamma = 1">감쇠 없음</button>
      </div>
      <div class="pg-out">
        <div><span>정확도가 절반 아래로 내려가는 m</span><b>{{ half }}</b></div>
        <div><span>m = 16 / m = 256의 정확도</span><b>{{ curve[3].toFixed(2) }} / {{ curve[7].toFixed(2) }}</b></div>
        <div><span>우연 수준 (값 32개)</span><b>{{ (1 / V).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">상태를 두 배로 키우면 곡선이 오른쪽으로 한 칸 옮겨 갑니다. 용량이 상태 크기에 비례합니다. 감쇠를 넣으면 오래된 쌍이 지워져 쌍이 적어도 정확도가 내려갑니다. 소프트맥스 어텐션은 캐시가 자라므로 이 곡선이 없습니다. 무작위 키, 시행 3회의 평균입니다.</div>
    </div>
  </div>
</template>
