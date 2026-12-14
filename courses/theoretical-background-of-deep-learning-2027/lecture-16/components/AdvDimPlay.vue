<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// x ~ N(y μ, I_d), μ = (θ/√d) 1. 최적 선형 분류기의 강건 오차 Φ(−(θ − ε√d)) (책 식 (48.3), 48.4.4항).
const ld = ref(2), theta = ref(2), eps = ref(0.1)
const d = computed(() => Math.round(10 ** ld.value))
const erf = x => { const t = 1 / (1 + 0.3275911 * Math.abs(x)), y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y }
const Phi = t => 0.5 * (1 + erf(t / Math.SQRT2))
const rob = (e, dd) => Phi(-(theta.value - e * Math.sqrt(dd)))
const es = Array.from({ length: 101 }, (_, i) => i * 0.005)
const sx = lin(0, 0.5, 44, 430), sy = lin(0, 1, 262, 30)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 30 V262 H430" />
      <path :d="`M44 ${sy(0.5)} H430`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path v-for="dd in [10, 100, 1000, 10000]" :key="dd" :d="path(es.map(e => [sx(e), sy(rob(e, dd))]))" style="fill: none; stroke: #9aa0a6; stroke-width: 1" />
      <path :d="path(es.map(e => [sx(e), sy(rob(e, d))]))" style="fill: none; stroke: #c2410c; stroke-width: 2.4" />
      <path :d="`M${sx(Math.min(0.5, theta / Math.sqrt(d)))} 30 V262`" style="fill: none; stroke: #4ba08f; stroke-width: 1.4; stroke-dasharray: 4 3" />
      <circle :cx="sx(eps)" :cy="sy(rob(eps, d))" r="5" style="fill: #c2410c" />
      <text v-for="v in [0, 0.1, 0.2, 0.3, 0.4, 0.5]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [0, 0.5, 1]" :key="'y' + v" class="pg-tick" x="40" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="237" y="294" text-anchor="middle">섭동 예산 ε (좌표마다의 최대 변화)</text>
      <text class="pg-tick" x="50" y="22" style="fill: #c2410c">강건 오차 (현재 차원)</text>
      <text class="pg-tick" x="190" y="22" style="fill: #9aa0a6">회색: d = 10, 100, 1000, 10000</text>
      <text class="pg-tick" x="360" y="22" style="fill: #4ba08f">ε* = θ/√d</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>차원 d</span><b>{{ d.toLocaleString() }}</b></label>
        <input type="range" min="0.7" max="5.2" step="0.05" v-model.number="ld" />
      </div>
      <div class="pg-row">
        <label><span>여유 θ</span><b>{{ theta.toFixed(1) }}</b></label>
        <input type="range" min="0.5" max="4" step="0.1" v-model.number="theta" />
      </div>
      <div class="pg-row">
        <label><span>예산 ε</span><b>{{ eps.toFixed(3) }}</b></label>
        <input type="range" min="0" max="0.5" step="0.005" v-model.number="eps" />
      </div>
      <div class="pg-out">
        <div><span>표준 오차 Φ(−θ)</span><b>{{ Phi(-theta).toFixed(4) }}</b></div>
        <div><span>강건 오차</span><b>{{ rob(eps, d).toFixed(4) }}</b></div>
        <div><span>오차가 0.5가 되는 예산 ε*</span><b>{{ (theta / Math.sqrt(d)).toFixed(4) }}</b></div>
        <div><span>섭동이 깎는 여유 ε√d</span><b>{{ (eps * Math.sqrt(d)).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">차원을 올려도 표준 오차는 그대로입니다. 문제는 어려워지지 않았습니다. 강건 오차의 곡선만 왼쪽으로 밀립니다. 좌표 하나의 변화는 그대로 ε인데 그것이 d개 쌓여 ε√d만큼 여유를 깎습니다. 최적 분류기에 대한 값이므로 이 모델에서는 더 나은 학습법으로 피할 수 없습니다.</div>
    </div>
  </div>
</template>
