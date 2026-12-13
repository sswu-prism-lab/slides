<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 여섯 면 주사위에서 평균 눈을 제약으로 건 최대엔트로피 분포 (책 41.1.5항). p_k ∝ exp(λk), λ는 이분법으로 구한다.
const b = ref(4.5)
const xs = [1, 2, 3, 4, 5, 6]
const dist = lam => { const w = xs.map(x => Math.exp(lam * x)), z = w.reduce((a, v) => a + v, 0); return w.map(v => v / z) }
const mean = p => p.reduce((a, v, i) => a + v * xs[i], 0)
const lam = computed(() => { let lo = -12, hi = 12; for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (mean(dist(m)) < b.value) lo = m; else hi = m } return (lo + hi) / 2 })
const p = computed(() => dist(lam.value))
const H = computed(() => -p.value.reduce((a, v) => a + (v > 0 ? v * Math.log(v) : 0), 0))
const vr = computed(() => p.value.reduce((a, v, i) => a + v * (xs[i] - b.value) ** 2, 0))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 20 V262 H430" />
      <g v-for="(v, i) in p" :key="i">
        <rect :x="56 + i * 62" :y="262 - v * 242" width="40" :height="v * 242" fill="#5c60a8" fill-opacity="0.85" />
        <text class="pg-tick" :x="76 + i * 62" y="278" text-anchor="middle">{{ xs[i] }}</text>
        <text class="pg-tick" :x="76 + i * 62" :y="256 - v * 242" text-anchor="middle">{{ v.toFixed(3) }}</text>
      </g>
      <path d="M34 221.7 H430" stroke="#c2410c" stroke-dasharray="4 4" stroke-width="1" />
      <text class="pg-tick" x="428" y="217" text-anchor="end">균등 1/6</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>목표 평균 b = E[x]</span><b>{{ b.toFixed(2) }}</b></label>
        <input type="range" min="1.1" max="5.9" step="0.05" v-model.number="b" />
      </div>
      <div class="pg-out">
        <div><span>승수 λ</span><b>{{ lam.toFixed(3) }}</b></div>
        <div><span>엔트로피 H(p)</span><b>{{ H.toFixed(3) }}</b></div>
        <div><span>최대 엔트로피 log 6</span><b>{{ Math.log(6).toFixed(3) }}</b></div>
        <div><span>분산 = ∂²A/∂λ²</span><b>{{ vr.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">b = 3.5이면 제약이 이미 만족되어 λ = 0이고 분포가 균등합니다. 목표를 1이나 6 쪽으로 밀면 |λ|가 커지고 분산이 0으로 줄어듭니다. 볼록 껍질 [1, 6]의 경계에서 λ가 발산합니다.</div>
    </div>
  </div>
</template>
