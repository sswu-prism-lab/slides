<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, path } from './pgutil.js'
// TwoNN (책 명제 23.4.1): 최근접 두 이웃의 거리 비 mu = r2 / r1 이 Pr(mu > t) = t^(-d) 를 따른다. 점은 d차원 정육면체의 균등 표본이다.
const dim = ref(4), ln = ref(8), seed = ref(1)
const n = computed(() => Math.round(2 ** ln.value))
const st = computed(() => {
  const r = rng(40 + seed.value), N = n.value, D = dim.value, X = Array.from({ length: N }, () => Array.from({ length: D }, () => r()))
  const lm = []
  for (let i = 0; i < N; i++) {
    let a = Infinity, b = Infinity
    for (let j = 0; j < N; j++) { if (i === j) continue; let s = 0; for (let k = 0; k < D; k++) { const u = X[i][k] - X[j][k]; s += u * u } if (s < a) { b = a; a = s } else if (s < b) b = s }
    lm.push(0.5 * Math.log(b / a))
  }
  lm.sort((p, q) => p - q)
  return { lm, est: N / lm.reduce((p, q) => p + q, 0) }
})
const xmax = computed(() => Math.max(0.3, st.value.lm[Math.floor(0.97 * n.value)])), sx = computed(() => lin(0, xmax.value, 48, 428)), sy = lin(0, 4, 268, 20)
const pts = computed(() => st.value.lm.map((v, i) => [sx.value(Math.min(v, xmax.value)), sy(Math.min(4, -Math.log(1 - (i + 0.5) / n.value)))]))
const ray = s => { const xe = Math.min(xmax.value, 4 / s); return `M${sx.value(0)} ${sy(0)} L${sx.value(xe)} ${sy(s * xe)}` }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <circle v-for="(p, i) in pts" :key="i" :cx="p[0]" :cy="p[1]" r="1.6" fill="#5c60a8" fill-opacity="0.6" />
      <path :d="ray(dim)" stroke="#4ba08f" stroke-width="1.6" stroke-dasharray="5 4" />
      <path :d="ray(st.est)" stroke="#c2410c" stroke-width="1.8" />
      <text class="pg-tick" x="426" y="296" text-anchor="end">log μ = log(r₂ / r₁)</text>
      <text class="pg-tick" x="54" y="30">−log(1 − F(μ))</text>
      <text class="pg-tick" x="426" y="222" text-anchor="end" fill="#4ba08f">점선: 참 차원의 기울기</text>
      <text class="pg-tick" x="426" y="238" text-anchor="end" fill="#c2410c">실선: 추정한 기울기</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>참 차원 d</span><b>{{ dim }}</b></label><input type="range" min="1" max="12" step="1" v-model.number="dim" /></div>
      <div class="pg-row"><label><span>표본 수 n</span><b>{{ n }}</b></label><input type="range" min="6" max="10" step="1" v-model.number="ln" /></div>
      <div class="pg-btns"><button class="alt" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>TwoNN 추정값</span><b>{{ st.est.toFixed(2) }}</b></div>
        <div><span>참값에 대한 비율</span><b>{{ (st.est / dim).toFixed(2) }}</b></div>
        <div><span>거리 비 μ의 중앙값 (이론 2^(1/d))</span><b>{{ Math.exp(st.lm[Math.floor(n / 2)]).toFixed(3) }} ({{ (2 ** (1 / dim)).toFixed(3) }})</b></div>
      </div>
      <div class="pg-note">점들은 d차원 정육면체에서 균등하게 뽑았습니다. 차원이 낮으면 점들이 초록 점선 위에 놓이고 추정이 맞습니다. 차원을 올리면 같은 표본 수로는 추정값이 참값 아래로 내려갑니다. 표본을 늘리면 조금 회복되지만 느립니다. 추정값은 하한으로 읽습니다.</div>
    </div>
  </div>
</template>
