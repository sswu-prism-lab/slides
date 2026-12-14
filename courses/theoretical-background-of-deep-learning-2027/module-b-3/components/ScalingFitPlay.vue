<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 책 연습 38.1.1의 네 점. 환원 불가 손실을 얼마로 두느냐에 따라 지수와 외삽이 달라진다.
const X = [3, 4, 5, 6], Y = [0.85, 0.52, 0.34, 0.25], Linf = ref(0)
const fit = computed(() => {
  const y = Y.map(v => Math.log10(v - Linf.value)), mx = 4.5, my = y.reduce((a, b) => a + b) / 4
  let sxy = 0, sxx = 0, syy = 0
  for (let i = 0; i < 4; i++) { sxy += (X[i] - mx) * (y[i] - my); sxx += (X[i] - mx) ** 2; syy += (y[i] - my) ** 2 }
  const b = sxy / sxx, a = my - b * mx
  let res = 0; for (let i = 0; i < 4; i++) res += (y[i] - a - b * X[i]) ** 2
  return { a, b, r2: 1 - res / syy }
})
const pred = x => Linf.value + 10 ** (fit.value.a + fit.value.b * x)
const sx = lin(3, 8, 44, 426), sy = lin(-1.4, 0.08, 276, 14)
const ly = v => sy(Math.max(Math.log10(v), -1.4))
const curve = computed(() => { let s = ''; for (let i = 0; i <= 100; i++) { const x = 3 + 5 * i / 100; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + ly(pred(x)).toFixed(1) + ' ' } return s })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path v-if="Linf > 0.04" :d="`M44 ${ly(Linf)} H426`" stroke="#4ba08f" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="`M${sx(6)} 14 V276`" stroke="#9aa0a6" stroke-width="0.8" stroke-dasharray="3 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle v-for="(x, i) in X" :key="i" :cx="sx(x)" :cy="ly(Y[i])" r="4.5" fill="#c2410c" />
      <circle :cx="sx(8)" :cy="ly(pred(8))" r="5" fill="none" stroke="#5c60a8" stroke-width="2" />
      <text v-for="x in [3, 4, 5, 6, 7, 8]" :key="x" class="pg-tick" :x="sx(x)" y="290" text-anchor="middle">10^{{ x }}</text>
      <text v-for="v in [1, 0.3, 0.1, 0.04]" :key="v" class="pg-tick" x="40" :y="ly(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="424" y="268" text-anchor="end">데이터 수 D</text><text class="pg-tick" x="120" y="24">손실 L (로그 눈금)</text>
      <text class="pg-tick" :x="sx(6) + 4" y="24">→ 외삽</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>가정한 환원 불가 손실 L∞</span><b>{{ Linf.toFixed(3) }}</b></label><input type="range" min="0" max="0.24" step="0.005" v-model.number="Linf" /></div>
      <div class="pg-out">
        <div><span>적합한 지수 β</span><b>{{ (-fit.b).toFixed(3) }}</b></div>
        <div><span>R² (로그 공간)</span><b>{{ fit.r2.toFixed(4) }}</b></div>
        <div><span>D = 10⁷의 예측</span><b>{{ pred(7).toFixed(3) }}</b></div>
        <div><span>D = 10⁸의 예측</span><b>{{ pred(8).toFixed(3) }}</b></div>
        <div><span>그중 환원 가능한 부분</span><b>{{ (pred(8) - Linf).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">네 점은 그대로인데 L∞를 0에서 0.24로 옮기면 지수가 세 배 넘게 달라집니다. R²는 어디서나 높아서 어느 값이 맞는지 가려 주지 않습니다. 손실이 바닥 근처까지 내려간 점이 없기 때문입니다.</div>
    </div>
  </div>
</template>
