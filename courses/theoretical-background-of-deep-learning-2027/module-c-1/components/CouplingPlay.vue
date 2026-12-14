<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 2차원 아핀 결합층 y1 = x1, y2 = x2 exp(s(x1)) + t(x1) (책 식 27.4). s(x1) = a tanh(x1), t(x1) = b x1^2.
const a = ref(0.8), b = ref(0.3), px = ref(0.6)
const s = x => a.value * Math.tanh(x), t = x => b.value * x * x
const f = (x1, x2) => [x1, x2 * Math.exp(s(x1)) + t(x1)]
const sx = lin(-2.4, 2.4, 20, 420), sy = lin(-3.4, 3.4, 286, 14)
const P = (x1, x2) => { const q = f(x1, x2); return sx(q[0]).toFixed(1) + ' ' + sy(q[1]).toFixed(1) }
const grid = computed(() => {
  const out = []
  for (let k = -4; k <= 4; k++) { const c = k * 0.5; let u = '', v = ''; for (let i = 0; i <= 40; i++) { const w = -2 + 4 * i / 40; u += (i ? 'L' : 'M') + P(c, w) + ' '; v += (i ? 'L' : 'M') + P(w, c) + ' ' } out.push(u, v) }
  return out
})
const h = 0.25
const sq = computed(() => { const x = px.value, y = 0.5; return `M${P(x, y)} L${P(x + h, y)} L${P(x + h, y + h)} L${P(x, y + h)} Z` })
const area = computed(() => { let A = 0; const n = 200; for (let i = 0; i < n; i++) { const x = px.value + h * (i + 0.5) / n; A += h * Math.exp(s(x)) * h / n } return A })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path v-for="(g, i) in grid" :key="i" :d="g" fill="none" stroke="#5c60a8" stroke-opacity="0.55" stroke-width="1" />
      <path :d="sq" fill="#c2410c" fill-opacity="0.55" stroke="#c2410c" stroke-width="1.2" />
      <text class="pg-tick" x="26" y="24">변환된 격자 (원래는 간격 0.5의 정사각 격자)</text>
      <text class="pg-tick" x="418" y="292" text-anchor="end">y₁ = x₁ (가로 위치는 그대로)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>스케일 s(x₁) = a tanh(x₁)의 a</span><b>{{ a.toFixed(2) }}</b></label><input type="range" min="-1.5" max="1.5" step="0.01" v-model.number="a" /></div>
      <div class="pg-row"><label><span>이동 t(x₁) = b x₁²의 b</span><b>{{ b.toFixed(2) }}</b></label><input type="range" min="-0.6" max="0.6" step="0.01" v-model.number="b" /></div>
      <div class="pg-row"><label><span>작은 정사각형의 위치 x₁</span><b>{{ px.toFixed(2) }}</b></label><input type="range" min="-2" max="1.75" step="0.01" v-model.number="px" /></div>
      <div class="pg-out">
        <div><span>정사각형의 넓이 (변환 전)</span><b>{{ (h * h).toFixed(4) }}</b></div>
        <div><span>변환 후의 넓이</span><b>{{ area.toFixed(4) }}</b></div>
        <div><span>넓이의 비</span><b>{{ (area / (h * h)).toFixed(4) }}</b></div>
        <div><span>exp(s(x₁)), 정사각형 가운데에서</span><b>{{ Math.exp(s(px + h / 2)).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">세로선은 세로선으로 남습니다. 이동 b는 격자를 휘게 하지만 넓이를 바꾸지 않습니다. 넓이의 비는 스케일 항만으로 정해지고, 정사각형이 작을수록 exp(s)와 같아집니다.</div>
    </div>
  </div>
</template>
