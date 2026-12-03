<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, lstsq } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const dist = ref(0), seed = ref(1)
const base = computed(() => { const r = rng(seed.value * 4409); const pts = []; for (let i = 0; i < 30; i++) pts.push([-1 + 0.7 * normal(r), 1 + 0.7 * normal(r), 0]); for (let i = 0; i < 30; i++) pts.push([1 + 0.7 * normal(r), -1 + 0.7 * normal(r), 1]); const out = Array.from({ length: 8 }, () => [0.4 * normal(r), 0.4 * normal(r)]); return { pts, out } })
// extra class-1 points pushed far away on the correct side of the boundary
const pts = computed(() => base.value.pts.concat(dist.value > 0 ? base.value.out.map(o => [1 + dist.value * 0.75 + o[0], -1 - dist.value * 0.75 + o[1], 1]) : []))
const ls = computed(() => lstsq(pts.value.map(p => [1, p[0], p[1]]), pts.value.map(p => (p[2] ? 1 : -1))))
const lr = computed(() => { let w = [0, 0, 0]; for (let it = 0; it < 60; it++) { const g = [0, 0, 0]; for (const p of pts.value) { const x = [1, p[0], p[1]], y = 1 / (1 + Math.exp(-(w[0] + w[1] * p[0] + w[2] * p[1]))); for (let j = 0; j < 3; j++) g[j] += (y - p[2]) * x[j] } w = w.map((v, j) => v - 0.5 * (g[j] / pts.value.length + 1e-3 * v)) } return w })
const sx = lin(-4, 8, 34, 430), sy = lin(-8, 4, 276, 10)
// boundary w0 + w1 x + w2 y = 0 drawn across the plot
const seg = w => { const f = x => -(w[0] + w[1] * x) / w[2]; return { x1: sx(-4), y1: sy(f(-4)), x2: sx(8), y2: sy(f(8)) } }
const errs = w => pts.value.filter(p => (w[0] + w[1] * p[0] + w[2] * p[1] > 0) !== (p[2] === 1)).length
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="ol-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <g clip-path="url(#ol-clip)">
        <circle v-for="(p, i) in pts" :key="i" :cx="sx(p[0])" :cy="sy(p[1])" r="3.6" :fill="p[2] ? 'none' : '#5c60a8'" :stroke="p[2] ? '#4ba08f' : '#5c60a8'" stroke-width="1.8" />
        <line v-bind="seg(ls)" stroke="#c2410c" stroke-width="2.2" />
        <line v-bind="seg(lr)" stroke="#111" stroke-width="2.2" stroke-dasharray="6 4" class="ol-lr" />
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Distance of the extra points', '추가 점들의 거리') }} <b>{{ dist.toFixed(1) }}</b></label><input type="range" min="0" max="8" step="0.2" v-model.number="dist" /></div>
      <div class="pg-btns"><button @click="seed++">{{ t('New data', '새 데이터') }}</button></div>
      <div class="pg-out">
        <div><span>{{ t('Misclassified, least squares', '오분류, 최소제곱') }}</span><b>{{ errs(ls) }} / {{ pts.length }}</b></div>
        <div><span>{{ t('Misclassified, logistic regression', '오분류, 로지스틱 회귀') }}</span><b>{{ errs(lr) }} / {{ pts.length }}</b></div>
      </div>
      <div class="pg-legend"><span><i style="border-color:#c2410c"></i>{{ t('least squares', '최소제곱') }}</span><span><i style="border-color:currentColor; border-top-style:dashed"></i>{{ t('logistic regression', '로지스틱 회귀') }}</span></div>
      <div class="pg-note">{{ t('The extra points are on the correct side, far from the boundary. Least squares penalizes them for being "too correct" and tilts; logistic regression barely moves.', '추가 점들은 경계에서 멀리, 올바른 쪽에 있습니다. 최소제곱은 "너무 맞는" 점에도 벌점을 주어 경계가 기울지만, 로지스틱 회귀는 거의 움직이지 않습니다.') }}</div>
    </div>
  </div>
</template>

<style scoped>
.ol-lr { stroke: currentColor; }
</style>
