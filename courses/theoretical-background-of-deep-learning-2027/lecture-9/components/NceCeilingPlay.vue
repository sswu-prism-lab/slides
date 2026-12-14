<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 상관 ρ 인 두 가우시안에서 최적 임계 함수로 계산한 InfoNCE 와 천장 log N (책 21.1.2항).
const rho = ref(0.99), seed = ref(1)
const mi = computed(() => -0.5 * Math.log(1 - rho.value ** 2))
const Ns = [2, 4, 8, 16, 32, 64, 128, 256]
const curve = computed(() => {
  const r = rng(seed.value * 101 + Math.round(rho.value * 1000)), rr = rho.value, s2 = 1 - rr * rr
  return Ns.map(N => { let tot = 0; const T = 400
    for (let t = 0; t < T; t++) { const x = normal(r); let f0 = 0, m = -1e300; const fs = []
      for (let j = 0; j < N; j++) { const y = j === 0 ? rr * x + Math.sqrt(s2) * normal(r) : normal(r); const f = -0.5 * Math.log(s2) - (y - rr * x) ** 2 / (2 * s2) + y * y / 2; fs.push(f); if (j === 0) f0 = f; if (f > m) m = f }
      let se = 0; for (const f of fs) se += Math.exp(f - m); tot += f0 - (m + Math.log(se / N)) }
    return tot / T })
})
const sx = lin(1, 8, 50, 425), ymax = computed(() => Math.max(6, mi.value * 1.15))
const sy = computed(() => lin(0, ymax.value, 258, 30))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 30 V258 H425" />
      <text class="pg-tick" x="46" y="262" text-anchor="end">0</text>
      <text class="pg-tick" x="46" y="34" text-anchor="end">{{ ymax.toFixed(1) }}</text>
      <path :d="`M50 ${sy(Math.min(mi, ymax))} H425`" style="fill: none; stroke: #4ba08f; stroke-width: 1.8; stroke-dasharray: 6 3" />
      <text class="pg-tick" x="420" :y="sy(Math.min(mi, ymax)) - 5" text-anchor="end" style="fill: #4ba08f">참 상호정보 I(X;Y)</text>
      <path :d="Ns.map((N, i) => (i ? 'L' : 'M') + sx(i + 1) + ' ' + sy(Math.min(Math.log(N), ymax)).toFixed(1)).join(' ')" style="fill: none; stroke: #9aa0a6; stroke-width: 1.6; stroke-dasharray: 4 3" />
      <text class="pg-tick" x="60" y="232" style="fill: #9aa0a6">천장 log N</text>
      <path :d="curve.map((v, i) => (i ? 'L' : 'M') + sx(i + 1) + ' ' + sy(Math.max(0, v)).toFixed(1)).join(' ')" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <circle v-for="(v, i) in curve" :key="i" :cx="sx(i + 1)" :cy="sy(Math.max(0, v))" r="4" style="fill: #c2410c" />
      <text v-for="(N, i) in Ns" :key="'t' + N" class="pg-tick" :x="sx(i + 1)" y="274" text-anchor="middle">{{ N }}</text>
      <text class="pg-tick" x="238" y="292" text-anchor="middle">후보 수 N</text>
      <text class="pg-tick" x="56" y="22" style="fill: #c2410c">InfoNCE (nat, 최적 임계 함수)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>두 뷰의 상관 ρ</span><b>{{ rho.toFixed(3) }}</b></label>
        <input type="range" min="0.3" max="0.999" step="0.001" v-model.number="rho" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="rho = 0.99">책의 예 (ρ = 0.99)</button>
        <button class="alt" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>참 상호정보</span><b>{{ mi.toFixed(3) }} nat</b></div>
        <div><span>N = 4: InfoNCE / 천장</span><b>{{ curve[1].toFixed(2) }} / {{ Math.log(4).toFixed(2) }}</b></div>
        <div><span>N = 256: InfoNCE / 천장</span><b>{{ curve[7].toFixed(2) }} / {{ Math.log(256).toFixed(2) }}</b></div>
        <div><span>참값을 담는 데 필요한 N ≈ e^I</span><b>{{ Math.ceil(Math.exp(mi)) }}</b></div>
      </div>
      <div class="pg-note">임계 함수가 완벽해도 InfoNCE는 log N과 참 상호정보 가운데 작은 쪽을 넘지 못합니다. 상관이 클수록 상호정보가 커서 후보가 더 많이 필요합니다. 목적값이 낮은 이유가 표현이 아니라 후보 수일 수 있습니다. 시행 400회의 몬테카를로 추정입니다.</div>
    </div>
  </div>
</template>
