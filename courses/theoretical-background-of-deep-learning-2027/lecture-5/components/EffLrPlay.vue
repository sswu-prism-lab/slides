<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 스케일 불변 파라미터의 학습 (책 8.5절). 갱신이 w에 수직이라 노름이 자라고 유효 학습률 η/‖w‖²가 줄어든다.
const eta = ref(0.2), llam = ref(-4), w0 = ref(1), seed = ref(1)   // llam = log10 λ (-4 는 0으로 취급)
const lam = computed(() => (llam.value <= -3.95 ? 0 : 10 ** llam.value))
const T = 400, d = 8
const run = computed(() => {
  const r = rng(seed.value * 104729 + 11); let w = Array.from({ length: d }, () => normal(r)); let nn = Math.hypot(...w); w = w.map(x => x / nn * w0.value)
  const norms = [], effs = [], angs = []
  for (let t = 0; t < T; t++) {
    nn = Math.hypot(...w); const hat = w.map(x => x / nn)
    // 구면 위의 기울기: 목표 방향 e1 으로 당기는 항 + 미니배치 잡음. 접평면으로 사영한 뒤 1/‖w‖ 를 곱한다 (식 8.7).
    let g = hat.map((x, i) => (i === 0 ? -1 : 0) * 0.4 + normal(r) * 0.6); const dot = g.reduce((a, x, i) => a + x * hat[i], 0); g = g.map((x, i) => (x - dot * hat[i]) / nn)
    const w2 = w.map((x, i) => x - eta.value * (g[i] + lam.value * x)); const n2 = Math.hypot(...w2)
    const c = w.reduce((a, x, i) => a + x * w2[i], 0) / (nn * n2); angs.push(Math.acos(Math.max(-1, Math.min(1, c))) * 180 / Math.PI)
    norms.push(nn); effs.push(eta.value / (nn * nn)); w = w2
  }
  return { norms, effs, angs }
})
const sx = lin(0, T, 44, 430)
const ymaxN = computed(() => Math.max(2, ...run.value.norms) * 1.08)
const ny = computed(() => lin(0, ymaxN.value, 140, 22))
const dN = computed(() => run.value.norms.map((v, i) => (i ? 'L' : 'M') + sx(i).toFixed(1) + ' ' + ny.value(v).toFixed(1)).join(' '))
const ey = lin(-3, 1, 272, 178)
const dE = computed(() => run.value.effs.map((v, i) => (i ? 'L' : 'M') + sx(i).toFixed(1) + ' ' + ey(Math.max(-3.1, Math.min(1.1, Math.log10(v)))).toFixed(1)).join(' '))
const avg = a => a.slice(-50).reduce((x, y) => x + y, 0) / 50
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 22 V140 H430" />
      <text class="pg-tick" x="50" y="18">가중치 노름 ‖w‖</text>
      <text class="pg-tick" x="40" y="144" text-anchor="end">0</text>
      <text class="pg-tick" x="40" y="26" text-anchor="end">{{ ymaxN.toFixed(1) }}</text>
      <path :d="dN" style="fill: none; stroke: #5c60a8; stroke-width: 2" />
      <path class="pg-axis" d="M44 178 V272 H430" />
      <text class="pg-tick" x="50" y="174">유효 학습률 η/‖w‖² (로그 눈금)</text>
      <text class="pg-tick" x="40" y="182" text-anchor="end">10</text>
      <text class="pg-tick" x="40" y="276" text-anchor="end">10⁻³</text>
      <path :d="`M44 ${ey(Math.log10(eta))} H430`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="dE" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <text class="pg-tick" x="430" y="288" text-anchor="end">스텝 {{ T }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>학습률 η</span><b>{{ eta.toFixed(2) }}</b></label>
        <input type="range" min="0.02" max="1" step="0.02" v-model.number="eta" />
      </div>
      <div class="pg-row">
        <label><span>가중치 감쇠 λ</span><b>{{ lam === 0 ? '0' : lam.toExponential(1) }}</b></label>
        <input type="range" min="-4" max="-0.5" step="0.1" v-model.number="llam" />
      </div>
      <div class="pg-row">
        <label><span>초기 노름 ‖w₀‖</span><b>{{ w0.toFixed(1) }}</b></label>
        <input type="range" min="0.5" max="4" step="0.1" v-model.number="w0" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="llam = -4">감쇠 없음</button>
        <button class="alt" @click="llam = -2">λ = 0.01</button>
      </div>
      <div class="pg-out">
        <div><span>마지막 50스텝의 ‖w‖</span><b>{{ avg(run.norms).toFixed(2) }}</b></div>
        <div><span>마지막 50스텝의 각도 보폭</span><b>{{ avg(run.angs).toFixed(2) }}°</b></div>
        <div><span>η × λ</span><b>{{ (eta * lam).toExponential(1) }}</b></div>
      </div>
      <div class="pg-note">감쇠가 없으면 노름이 계속 자라고 유효 학습률(주황)이 회색 점선의 η 아래로 내려갑니다. 감쇠를 넣으면 노름이 평형에 머뭅니다. η를 두 배로, λ를 절반으로 바꿔도 마지막 각도 보폭이 거의 같습니다. 8차원 구면 위의 장난감 모형입니다.</div>
    </div>
  </div>
</template>
