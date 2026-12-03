<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, clamp, path, lstsq } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const lnLam = ref(-1), seed = ref(1)
const L = 20, N = 25, P = 24, s = 0.1
const feats = x => [1, ...Array.from({ length: P }, (_, j) => Math.exp(-((x - j / (P - 1)) ** 2) / (2 * s * s)))]
const h = x => Math.sin(2 * Math.PI * x)
const grid = Array.from({ length: 101 }, (_, i) => i / 100), F = grid.map(feats)
const sets = computed(() => { const r = rng(seed.value * 2027); return Array.from({ length: L }, () => Array.from({ length: N }, () => { const x = r(); return [x, h(x) + 0.3 * normal(r)] })) })
const fits = computed(() => sets.value.map(d => { const w = lstsq(d.map(p => feats(p[0])), d.map(p => p[1]), Math.exp(lnLam.value)); return F.map(f => f.reduce((a, v, j) => a + v * w[j], 0)) }))
const avg = computed(() => grid.map((_, i) => fits.value.reduce((a, f) => a + f[i], 0) / L))
const bias2 = computed(() => grid.reduce((a, x, i) => a + (avg.value[i] - h(x)) ** 2, 0) / grid.length)
const variance = computed(() => grid.reduce((a, _, i) => a + fits.value.reduce((b, f) => b + (f[i] - avg.value[i]) ** 2, 0) / L, 0) / grid.length)
const sx = lin(0, 1, 34, 430), sy = lin(-1.7, 1.7, 276, 10)
const line = vals => path(vals.map((v, i) => [sx(grid[i]), sy(clamp(v, -3, 3))]))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="bv-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <text class="pg-tick" x="34" y="290" text-anchor="middle">0</text><text class="pg-tick" x="430" y="290" text-anchor="end">1</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">x</text><text class="pg-tick" x="28" y="147" text-anchor="end">0</text>
      <g clip-path="url(#bv-clip)">
        <path v-for="(f, i) in fits" :key="i" :d="line(f)" fill="none" stroke="#5c60a8" stroke-width="0.9" style="stroke-opacity:0.45" />
        <path :d="line(grid.map(h))" fill="none" stroke="#4ba08f" stroke-width="2.2" />
        <path :d="line(avg)" fill="none" stroke="#c2410c" stroke-width="2.2" />
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Regularization', '정규화') }} ln λ <b>{{ lnLam.toFixed(1) }}</b></label><input type="range" min="-6" max="3" step="0.2" v-model.number="lnLam" /></div>
      <div class="pg-btns"><button @click="seed++">{{ t('New data sets', '새 데이터 집합') }}</button></div>
      <div class="pg-out">
        <div><span>({{ t('bias', '편향') }})²</span><b>{{ bias2.toFixed(4) }}</b></div>
        <div><span>{{ t('variance', '분산') }}</span><b>{{ variance.toFixed(4) }}</b></div>
        <div><span>({{ t('bias', '편향') }})² + {{ t('variance', '분산') }}</span><b>{{ (bias2 + variance).toFixed(4) }}</b></div>
      </div>
      <div class="pg-legend"><span><i style="border-color:#4ba08f"></i>sin(2πx)</span><span><i style="border-color:#c2410c"></i>{{ t('average fit', '평균 적합') }}</span><span><i style="border-color:rgba(92,96,168,0.6)"></i>{{ t('20 individual fits', '개별 적합 20개') }}</span></div>
      <div class="pg-note">{{ t('20 data sets of 25 points, 24 Gaussian basis functions. Small λ: the fits scatter (variance). Large λ: they agree but miss the curve (bias).', '25개 점으로 된 데이터 집합 20개, 가우시안 기저 함수 24개입니다. λ가 작으면 적합들이 흩어지고(분산), 크면 서로 비슷하지만 곡선에서 벗어납니다(편향).') }}</div>
    </div>
  </div>
</template>
