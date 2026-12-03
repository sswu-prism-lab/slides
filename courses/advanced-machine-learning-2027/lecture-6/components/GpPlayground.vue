<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, clamp, path, cholesky, solveL, solveLT } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const scale = ref(0.15), noise = ref(0.1), seed = ref(1), pts = ref([])
const G = 81, grid = Array.from({ length: G }, (_, i) => i / (G - 1))
const k = (a, b) => Math.exp(-((a - b) ** 2) / (2 * scale.value ** 2))
const zs = computed(() => { const r = rng(seed.value * 31337); return Array.from({ length: 4 }, () => grid.map(() => normal(r))) })
// posterior mean and covariance on the grid given the clicked points
const post = computed(() => {
  const X = pts.value.map(p => p[0]), y = pts.value.map(p => p[1]), n = X.length
  let mean = grid.map(() => 0), cov = grid.map(a => grid.map(b => k(a, b)))
  if (n) {
    const L = cholesky(X.map((a, i) => X.map((b, j) => k(a, b) + (i === j ? noise.value ** 2 : 0))))
    const alpha = solveLT(L, solveL(L, y))
    const V = grid.map(g => solveL(L, X.map(x => k(x, g))))
    mean = grid.map(g => X.reduce((s, x, i) => s + k(x, g) * alpha[i], 0))
    cov = cov.map((row, i) => row.map((c, j) => c - V[i].reduce((s, v, q) => s + v * V[j][q], 0)))
  }
  const Lc = cholesky(cov.map((row, i) => row.map((c, j) => c + (i === j ? 1e-6 : 0))))
  const sd = cov.map((row, i) => Math.sqrt(Math.max(row[i], 0)))
  const samples = zs.value.map(z => Lc.map((row, i) => mean[i] + row.reduce((s, v, j) => s + v * z[j], 0)))
  return { mean, sd, samples }
})
const sx = lin(0, 1, 34, 430), sy = lin(-3, 3, 276, 10)
const line = vals => path(vals.map((v, i) => [sx(grid[i]), sy(clamp(v, -4, 4))]))
const band = computed(() => { const p = post.value; const up = p.mean.map((m, i) => [sx(grid[i]), sy(clamp(m + 2 * p.sd[i], -4, 4))]); const lo = p.mean.map((m, i) => [sx(grid[i]), sy(clamp(m - 2 * p.sd[i], -4, 4))]).reverse(); return path(up.concat(lo)) + ' Z' })
function add(e) { const r = e.currentTarget.getBoundingClientRect(); const px = (e.clientX - r.left) / r.width * 440, py = (e.clientY - r.top) / r.height * 300; if (px < 34 || px > 430 || py < 10 || py > 276 || pts.value.length >= 12) return; pts.value = [...pts.value, [(px - 34) / 396, 3 - (py - 10) / 266 * 6]] }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300" @click="add" style="cursor: crosshair">
      <defs><clipPath id="gp-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <text class="pg-tick" x="34" y="290" text-anchor="middle">0</text><text class="pg-tick" x="430" y="290" text-anchor="end">1</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">x</text><text class="pg-tick" x="28" y="147" text-anchor="end">0</text>
      <g clip-path="url(#gp-clip)">
        <path :d="band" fill="#5c60a8" style="fill-opacity:0.16" stroke="none" />
        <path v-for="(s, i) in post.samples" :key="i" :d="line(s)" fill="none" stroke="#4ba08f" stroke-width="1.2" style="stroke-opacity:0.8" />
        <path :d="line(post.mean)" fill="none" stroke="#c2410c" stroke-width="2.2" />
        <circle v-for="(p, i) in pts" :key="'p' + i" :cx="sx(p[0])" :cy="sy(p[1])" r="4.5" fill="#fff" stroke="#5c60a8" stroke-width="2" />
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Length scale', '길이 척도') }} <b>{{ scale.toFixed(2) }}</b></label><input type="range" min="0.03" max="0.6" step="0.01" v-model.number="scale" /></div>
      <div class="pg-row"><label>{{ t('Noise std', '잡음 표준편차') }} <b>{{ noise.toFixed(2) }}</b></label><input type="range" min="0.01" max="0.8" step="0.01" v-model.number="noise" /></div>
      <div class="pg-btns">
        <button @click="seed++">{{ t('New samples', '새 표본') }}</button>
        <button class="ghost" @click="pts = []">{{ t('Clear points', '점 지우기') }}</button>
      </div>
      <div class="pg-out"><div><span>{{ t('Data points', '데이터 점') }}</span><b>{{ pts.length }}</b></div></div>
      <div class="pg-legend"><span><i style="border-color:#c2410c"></i>{{ t('mean', '평균') }}</span><span><i style="border-color:#4ba08f"></i>{{ t('samples', '표본 함수') }}</span><span><i style="border-color:rgba(92,96,168,0.4)"></i>±2σ</span></div>
      <div class="pg-note">{{ t('Click on the plot to add data. With no data you see the prior; each point pinches the band near it and leaves it wide elsewhere.', '그래프를 클릭해 데이터를 추가하세요. 데이터가 없으면 사전 분포가 보이고, 점을 찍을 때마다 그 근처의 띠가 좁아지며 다른 곳은 넓게 남습니다.') }}</div>
    </div>
  </div>
</template>
