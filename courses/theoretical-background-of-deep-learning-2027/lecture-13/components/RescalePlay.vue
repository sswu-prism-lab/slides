<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// f(x) = w2 ReLU(w1 x), 표본 (1, 1), L = (w1 w2 − 1)² / 2. 최솟값은 쌍곡선 w1 w2 = 1 (책 연습 34.4.1).
const la = ref(0), rho = ref(0.15)
const al = computed(() => 2 ** la.value)
const w = computed(() => [al.value, 1 / al.value])
const L = (a, b) => 0.5 * (a * b - 1) ** 2
const sharp = computed(() => { let m = 0, ma = 0; for (let i = 0; i < 720; i++) { const t = i * Math.PI / 360, c = Math.cos(t), s = Math.sin(t)
  m = Math.max(m, L(w.value[0] + rho.value * c, w.value[1] + rho.value * s))
  ma = Math.max(ma, L(w.value[0] * (1 + rho.value * c), w.value[1] * (1 + rho.value * s))) } return { m, ma } })
const lmax = computed(() => w.value[0] ** 2 + w.value[1] ** 2)
const sx = lin(0, 4.4, 40, 300), sy = lin(0, 4.4, 280, 20)
const hyp = c => path(Array.from({ length: 120 }, (_, i) => 0.1 + i * 0.036).filter(a => c / a <= 4.4).map(a => [sx(a), sy(c / a)]))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 20 V280 H300" />
      <path v-for="c in [0.4, 0.7, 1.4, 2]" :key="c" :d="hyp(c)" style="fill: none; stroke: #9aa0a6; stroke-width: 0.9" />
      <path :d="hyp(1)" style="fill: none; stroke: #5c60a8; stroke-width: 2.4" />
      <circle :cx="sx(w[0])" :cy="sy(w[1])" :r="rho * (sx(1) - sx(0))" style="fill: #c2410c; opacity: 0.25" />
      <ellipse :cx="sx(w[0])" :cy="sy(w[1])" :rx="rho * w[0] * (sx(1) - sx(0))" :ry="rho * w[1] * (sx(1) - sx(0))" style="fill: none; stroke: #4ba08f; stroke-width: 1.8" />
      <circle :cx="sx(w[0])" :cy="sy(w[1])" r="4" style="fill: #c2410c" />
      <text v-for="v in [1, 2, 3, 4]" :key="v" class="pg-tick" :x="sx(v)" y="294" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [1, 2, 3, 4]" :key="'y' + v" class="pg-tick" x="36" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="312" y="40" style="fill: #5c60a8">최솟값 w₁w₂ = 1</text>
      <text class="pg-tick" x="312" y="58" style="fill: #c2410c">● 고정 반지름 ρ의 공</text>
      <text class="pg-tick" x="312" y="76" style="fill: #4ba08f">○ 좌표의 크기에 비례한 공</text>
      <text class="pg-tick" x="312" y="94" style="fill: #9aa0a6">회색: 손실의 등고선</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>재스케일 α (w₁ → αw₁, w₂ → w₂/α)</span><b>{{ al.toFixed(2) }}</b></label>
        <input type="range" min="-2" max="2" step="0.02" v-model.number="la" />
      </div>
      <div class="pg-row">
        <label><span>섭동 반지름 ρ</span><b>{{ rho.toFixed(2) }}</b></label>
        <input type="range" min="0.02" max="0.4" step="0.01" v-model.number="rho" />
      </div>
      <div class="pg-out">
        <div><span>파라미터 (w₁, w₂)</span><b>({{ w[0].toFixed(3) }}, {{ w[1].toFixed(3) }})</b></div>
        <div><span>함수 f(x) = w₁w₂ · ReLU(x)의 계수 / 손실</span><b>1.000 / 0</b></div>
        <div><span>λ_max = w₁² + w₂²</span><b>{{ lmax.toFixed(3) }}</b></div>
        <div><span>고정 반지름 ρ-첨예도</span><b>{{ sharp.m.toFixed(5) }}</b></div>
        <div><span>적응 첨예도</span><b>{{ sharp.ma.toFixed(5) }}</b></div>
      </div>
      <div class="pg-note">α를 움직이면 점이 쌍곡선을 따라 미끄러집니다. 함수는 그대로인데 λ_max와 고정 반지름 첨예도는 얼마든지 커집니다. 섭동을 좌표의 크기에 비례시킨 적응 첨예도는 값이 변하지 않습니다. 이 예는 유닛이 하나라 층 단위와 유닛 단위의 구별이 없습니다.</div>
    </div>
  </div>
</template>
