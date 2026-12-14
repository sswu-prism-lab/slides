<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// k 번 조합한 프라이버시 예산 (책 52.3.2항). 기본: k eps0. 고급: sqrt(2 k ln(1/delta)) eps0 + k eps0 (e^eps0 - 1).
const e0 = ref(0.1), lk = ref(2), ld = ref(-5)
const k = computed(() => Math.round(10 ** lk.value)), delta = computed(() => 10 ** ld.value)
const basic = kk => kk * e0.value, adv = kk => Math.sqrt(2 * kk * Math.log(1 / delta.value)) * e0.value + kk * e0.value * (Math.exp(e0.value) - 1)
const sx = lin(0, 4, 48, 428), sy = lin(-2, 3, 268, 20), cl = v => Math.max(-2, Math.min(3, Math.log10(v)))
const cur = f => path(Array.from({ length: 81 }, (_, i) => { const e = 4 * i / 80; return [sx(e), sy(cl(f(10 ** e)))] }))
const cross = computed(() => { for (let e = 0; e <= 4; e += 0.01) if (adv(10 ** e) < basic(10 ** e)) return Math.round(10 ** e); return null })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <path :d="cur(basic)" fill="none" stroke="#c2410c" stroke-width="2" />
      <path :d="cur(adv)" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle :cx="sx(lk)" :cy="sy(cl(Math.min(basic(k), adv(k))))" r="6" fill="#4ba08f" />
      <text v-for="e in [0, 1, 2, 3, 4]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="e in [-2, -1, 0, 1, 2, 3]" :key="e" class="pg-tick" x="44" :y="sy(e) + 3" text-anchor="end">{{ 10 ** e }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">질의 수 k (로그 눈금)</text>
      <text class="pg-tick" x="54" y="14">전체 ε (로그 눈금)</text>
      <text class="pg-tick" x="426" y="250" text-anchor="end" fill="#c2410c">주황: 기본 조합</text>
      <text class="pg-tick" x="426" y="264" text-anchor="end" fill="#5c60a8">파랑: 고급 조합</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>질의당 ε₀</span><b>{{ e0.toFixed(2) }}</b></label><input type="range" min="0.01" max="1" step="0.01" v-model.number="e0" /></div>
      <div class="pg-row"><label><span>질의 수 k (로그 눈금)</span><b>{{ k }}</b></label><input type="range" min="0" max="4" step="0.02" v-model.number="lk" /></div>
      <div class="pg-row"><label><span>δ (로그 눈금)</span><b>10^{{ ld }}</b></label><input type="range" min="-9" max="-3" step="1" v-model.number="ld" /></div>
      <div class="pg-out">
        <div><span>기본 조합</span><b>{{ basic(k).toFixed(3) }}</b></div>
        <div><span>고급 조합</span><b>{{ adv(k).toFixed(3) }}</b></div>
        <div><span>고급 조합이 유리해지는 k</span><b>{{ cross ?? '10000 초과' }}</b></div>
      </div>
      <div class="pg-note">처음 값은 표 52.9의 한 줄입니다(ε₀ = 0.1, k = 100: 10.000 대 5.850). 기본 조합은 k에 비례하고 고급 조합은 √k 규모로 자랍니다. 수천 걸음을 밟는 학습에서는 고급 조합으로도 예산이 수십이 됩니다. 그래서 더 정교한 회계가 필요합니다. 초록 점이 둘 가운데 작은 쪽입니다.</div>
    </div>
  </div>
</template>
