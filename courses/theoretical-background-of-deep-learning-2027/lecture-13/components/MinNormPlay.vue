<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// d = 2, n = 1: A = (1 1), b = 2. 보간 해는 직선 w1 + w2 = 2. 경사하강은 w0 에서 그 직선으로 수직으로 내려선다 (책 정리 34.1.1).
const x0 = ref(-1.2), y0 = ref(1.6), eta = ref(0.3)
const traj = computed(() => { const p = [[x0.value, y0.value]]; let [a, b] = p[0]
  for (let t = 0; t < 60; t++) { const r = a + b - 2; a -= eta.value * r; b -= eta.value * r; p.push([a, b]); if (Math.abs(a) > 50) break } return p })
const pred = computed(() => { const r = (2 - x0.value - y0.value) / 2; return [x0.value + r, y0.value + r] })
const end = computed(() => traj.value[traj.value.length - 1])
const nul = p => (p[0] - p[1]) / Math.SQRT2
const ok = computed(() => eta.value < 1)
const sx = lin(-3, 4, 30, 290), sy = lin(-3, 4, 280, 20)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M${sx(-3)} ${sy(0)} H${sx(4)} M${sx(0)} ${sy(-3)} V${sy(4)}`" style="opacity: 0.5" />
      <path :d="`M${sx(-2)} ${sy(4)} L${sx(4)} ${sy(-2)}`" style="fill: none; stroke: #5c60a8; stroke-width: 2.4" />
      <path :d="`M${sx(-3)} ${sy(3)} L${sx(3)} ${sy(-3)}`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="path(traj.map(p => [sx(Math.max(-3.2, Math.min(4.2, p[0]))), sy(Math.max(-3.2, Math.min(4.2, p[1])))]))" style="fill: none; stroke: #c2410c; stroke-width: 1.6" />
      <circle v-for="(p, i) in traj.slice(0, 14)" :key="i" :cx="sx(Math.max(-3.2, Math.min(4.2, p[0])))" :cy="sy(Math.max(-3.2, Math.min(4.2, p[1])))" r="2.6" style="fill: #c2410c" />
      <circle :cx="sx(x0)" :cy="sy(y0)" r="5" style="fill: #c2410c" />
      <circle :cx="sx(pred[0])" :cy="sy(pred[1])" r="5" style="fill: none; stroke: #4ba08f; stroke-width: 2.4" />
      <circle :cx="sx(1)" :cy="sy(1)" r="4" style="fill: #5c60a8" />
      <text class="pg-tick" :x="sx(1) + 8" :y="sy(1) - 6" style="fill: #5c60a8">최소 노름 해 (1, 1)</text>
      <text class="pg-tick" :x="sx(x0) + 8" :y="sy(y0) - 6" style="fill: #c2410c">w₀</text>
      <text class="pg-tick" x="300" y="40" style="fill: #5c60a8">보간 해 w₁ + w₂ = 2</text>
      <text class="pg-tick" x="300" y="58" style="fill: #9aa0a6">영공간 (점선)</text>
      <text class="pg-tick" x="300" y="76" style="fill: #4ba08f">○ 예측 w₀ + A⁺(b − Aw₀)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>초기점의 첫 좌표</span><b>{{ x0.toFixed(2) }}</b></label>
        <input type="range" min="-2.8" max="3.8" step="0.05" v-model.number="x0" />
      </div>
      <div class="pg-row">
        <label><span>초기점의 둘째 좌표</span><b>{{ y0.toFixed(2) }}</b></label>
        <input type="range" min="-2.8" max="3.8" step="0.05" v-model.number="y0" />
      </div>
      <div class="pg-row">
        <label><span>학습률 η (안정 구간은 1 미만)</span><b>{{ eta.toFixed(2) }}</b></label>
        <input type="range" min="0.02" max="1.1" step="0.01" v-model.number="eta" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="x0 = 0; y0 = 0">원점에서 출발</button></div>
      <div class="pg-out">
        <div><span>도달 해</span><b>{{ ok ? `(${end[0].toFixed(3)}, ${end[1].toFixed(3)})` : '발산' }}</b></div>
        <div><span>예측</span><b>({{ pred[0].toFixed(3) }}, {{ pred[1].toFixed(3) }})</b></div>
        <div><span>영공간 성분: 처음 / 끝</span><b>{{ nul([x0, y0]).toFixed(3) }} / {{ ok ? nul(end).toFixed(3) : '—' }}</b></div>
        <div><span>도달 해의 노름 (최소는 1.414)</span><b>{{ Math.hypot(...pred).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">경사하강은 언제나 직선에 수직인 방향으로만 움직입니다. 영공간 성분은 처음 값 그대로입니다. 학습률을 바꾸면 걸음의 모양이 바뀌고 도달 해는 그대로입니다. 원점에서 출발할 때만 최소 노름 해에 섭니다.</div>
    </div>
  </div>
</template>
