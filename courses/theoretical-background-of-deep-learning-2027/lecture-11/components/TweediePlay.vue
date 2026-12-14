<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// x_t = x₀ + σ ε, 데이터는 가중 w 로 +1, 1−w 로 −1 (책 정리 29.3.1). 사후 평균과 점수.
const sig = ref(0.6), w = ref(0.5), xt = ref(0.5)
const N = (x, m, sd) => Math.exp(-((x - m) ** 2) / (2 * sd * sd)) / (sd * Math.sqrt(2 * Math.PI))
const post = x => { const a = w.value * N(x, 1, sig.value), b = (1 - w.value) * N(x, -1, sig.value); return (a - b) / (a + b) }
const dens = x => w.value * N(x, 1, sig.value) + (1 - w.value) * N(x, -1, sig.value)
const score = x => (post(x) - x) / sig.value ** 2
const xs = Array.from({ length: 241 }, (_, i) => -3 + i * 0.025)
const sx = lin(-3, 3, 34, 430)
const top = computed(() => Math.max(...xs.map(dens)))
const dy = computed(() => lin(0, top.value * 1.1, 130, 22)), py = lin(-3, 3, 282, 160)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 130 H430" />
      <path :d="path(xs.map(x => [sx(x), dy(dens(x))]))" style="fill: none; stroke: #5c60a8; stroke-width: 2" />
      <text class="pg-tick" x="38" y="16">잡음을 더한 밀도 p_t(x_t)</text>
      <path :d="`M${sx(xt)} 22 V282`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="`M${sx(xt)} 118 h${Math.max(-60, Math.min(60, score(xt) * 14))}`" style="fill: none; stroke: #c2410c; stroke-width: 3" />
      <circle :cx="sx(xt)" cy="118" r="4" style="fill: #c2410c" />
      <path class="pg-axis" :d="`M34 ${py(0)} H430`" style="opacity: 0.5" />
      <path :d="`M${sx(-3)} ${py(-3)} L${sx(3)} ${py(3)}`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 3 3" />
      <path :d="path(xs.map(x => [sx(x), py(post(x))]))" style="fill: none; stroke: #4ba08f; stroke-width: 2.2" />
      <circle :cx="sx(xt)" :cy="py(post(xt))" r="4.5" style="fill: #4ba08f" />
      <text class="pg-tick" x="38" y="156" style="fill: #4ba08f">사후 평균 E[x₀ | x_t] (점선: 아무것도 안 고친 x_t)</text>
      <text v-for="v in [-2, -1, 0, 1, 2]" :key="v" class="pg-tick" :x="sx(v)" y="296" text-anchor="middle">{{ v }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>잡음 수준 σ</span><b>{{ sig.toFixed(2) }}</b></label>
        <input type="range" min="0.15" max="2.5" step="0.01" v-model.number="sig" />
      </div>
      <div class="pg-row">
        <label><span>관측 x_t</span><b>{{ xt.toFixed(2) }}</b></label>
        <input type="range" min="-3" max="3" step="0.01" v-model.number="xt" />
      </div>
      <div class="pg-row">
        <label><span>+1 봉우리의 가중</span><b>{{ w.toFixed(2) }}</b></label>
        <input type="range" min="0.05" max="0.95" step="0.01" v-model.number="w" />
      </div>
      <div class="pg-out">
        <div><span>사후 평균 E[x₀ | x_t]</span><b>{{ post(xt).toFixed(3) }}</b></div>
        <div><span>점수 ∇ log p_t(x_t)</span><b>{{ score(xt).toFixed(3) }}</b></div>
        <div><span>x_t + σ² × 점수 (트위디)</span><b>{{ (xt + sig * sig * score(xt)).toFixed(3) }}</b></div>
        <div><span>예측된 잡음 E[ε | x_t] = −σ × 점수</span><b>{{ (-sig * score(xt)).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">첫째 줄과 셋째 줄은 언제나 같습니다. 잡음을 맞히는 것, 깨끗한 값을 맞히는 것, 밀도가 커지는 방향(주황 화살표)을 아는 것이 같은 일입니다. 잡음이 작으면 사후 평균이 가까운 봉우리로 꺾이고, 크면 두 봉우리의 평균으로 뭉개집니다.</div>
    </div>
  </div>
</template>
