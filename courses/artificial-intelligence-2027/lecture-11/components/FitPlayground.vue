<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Ten training points and ten validation points from a noisy curve.
const XT = [-0.9, -0.7, -0.5, -0.3, -0.1, 0.1, 0.3, 0.5, 0.7, 0.9], YT = [-0.18, -0.75, -1.18, -0.84, -0.73, 0.36, 0.55, 1.5, 0.91, 0.24]
const XV = [-0.75, -0.46, -0.34, 0.24, 0.31, 0.37, 0.54, 0.54, 0.58, 0.73], YV = [-0.93, -0.87, -1.0, 0.62, 0.75, 0.82, 1.17, 1.01, 1.14, 0.95]
const degree = ref(1), lambda = ref(0)
// Least squares with the normal equations (A'A + lambda I) w = A'y, solved by Gaussian elimination.
function fit(d, lam) {
  const m = d + 1; const M = Array.from({ length: m }, () => new Array(m + 1).fill(0))
  XT.forEach((x, j) => { const p = Array.from({ length: m }, (_, k) => Math.pow(x, k)); for (let a = 0; a < m; a++) { for (let b = 0; b < m; b++) M[a][b] += p[a] * p[b]; M[a][m] += p[a] * YT[j] } })
  for (let a = 1; a < m; a++) M[a][a] += lam
  for (let c = 0; c < m; c++) {
    let piv = c; for (let r = c + 1; r < m; r++) if (Math.abs(M[r][c]) > Math.abs(M[piv][c])) piv = r
    const tmp = M[c]; M[c] = M[piv]; M[piv] = tmp
    for (let r = 0; r < m; r++) { if (r === c) continue; const f = M[r][c] / M[c][c]; for (let k = c; k <= m; k++) M[r][k] -= f * M[c][k] }
  }
  return M.map((row, i) => row[m] / row[i])
}
const poly = (w, x) => w.reduce((s, c, k) => s + c * Math.pow(x, k), 0)
const mse = (w, X, Y) => X.reduce((s, x, i) => s + (poly(w, x) - Y[i]) ** 2, 0) / X.length
const w = computed(() => fit(degree.value, lambda.value))
const table = computed(() => Array.from({ length: 9 }, (_, i) => { const ww = fit(i + 1, lambda.value); return { d: i + 1, tr: mse(ww, XT, YT), va: mse(ww, XV, YV) } }))
const bestD = computed(() => table.value.reduce((a, b) => (b.va < a.va ? b : a)).d)
const cur = computed(() => table.value[degree.value - 1])
const X0 = 30, Y0 = 12, W = 390, H = 170
const px = x => X0 + ((x + 1) / 2) * W, py = y => Y0 + (1 - (y + 2) / 4) * H
const curve = computed(() => { let d = ''; for (let i = 0; i <= 200; i++) { const x = -1 + i / 100; const y = Math.max(-2.4, Math.min(2.4, poly(w.value, x))); d += (i ? 'L' : 'M') + px(x).toFixed(1) + ' ' + py(y).toFixed(1) + ' ' } return d })
const BY = 262, BH = 60, vmax = 0.55
const bh = v => Math.min(1, v / vmax) * BH
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <clipPath id="fit-clip"><rect :x="X0" :y="Y0" :width="W" :height="H" /></clipPath>
      <rect :x="X0" :y="Y0" :width="W" :height="H" style="fill: none; stroke: currentColor; stroke-opacity: 0.4;" />
      <path :d="curve" clip-path="url(#fit-clip)" style="stroke: #c2410c; stroke-width: 2; fill: none;" />
      <circle v-for="(x, i) in XT" :key="'t' + i" :cx="px(x)" :cy="py(YT[i])" r="4" style="fill: #5c60a8;" />
      <circle v-for="(x, i) in XV" :key="'v' + i" :cx="px(x)" :cy="py(YV[i])" r="4" style="fill: #ffffff; stroke: #e2913b; stroke-width: 2;" />
      <g v-for="r in table" :key="r.d" :data-deg="r.d" style="cursor: pointer;" @click="degree = r.d">
        <rect :x="X0 + (r.d - 1) * 43 + 6" :y="BY - bh(r.tr)" width="13" :height="bh(r.tr)" style="fill: #5c60a8;" />
        <rect :x="X0 + (r.d - 1) * 43 + 20" :y="BY - bh(r.va)" width="13" :height="bh(r.va)" style="fill: #e2913b;" />
        <rect :x="X0 + (r.d - 1) * 43 + 2" :y="BY - BH - 2" width="36" :height="BH + 18" :style="{ fill: 'transparent', stroke: r.d === degree ? '#c2410c' : 'none', strokeWidth: 2 }" />
        <text :x="X0 + (r.d - 1) * 43 + 20" :y="BY + 13" text-anchor="middle" class="pg-tick">{{ r.d }}</text>
      </g>
      <text :x="X0 + W" :y="BY + 26" text-anchor="end" class="pg-tick">{{ t('degree of the polynomial', '다항식의 차수') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Degree', '차수') }} <b>{{ degree }}</b></label><input v-model.number="degree" type="range" min="1" max="9" step="1" /></div>
      <div class="pg-btns">
        <button v-for="l in [0, 0.001, 0.01, 0.1]" :key="l" :class="{ ghost: lambda !== l }" @click="lambda = l">λ = {{ l }}</button>
      </div>
      <div class="pg-legend"><span><i style="border-color: #5c60a8;"></i>{{ t('training points and error', '훈련 점과 훈련 오차') }}</span><span><i style="border-color: #e2913b;"></i>{{ t('validation points and error', '검증 점과 검증 오차') }}</span></div>
      <div class="pg-out">
        <div><span>{{ t('Training error', '훈련 오차') }}</span><b>{{ cur.tr.toFixed(4) }}</b></div>
        <div><span>{{ t('Validation error', '검증 오차') }}</span><b>{{ cur.va.toFixed(4) }}</b></div>
        <div><span>{{ t('Best degree by validation error', '검증 오차로 고른 차수') }}</span><b>{{ bestD }}</b></div>
        <div><span>{{ t('Regularization λ', '정칙화 λ') }}</span><b>{{ lambda }}</b></div>
      </div>
      <div class="pg-note">{{ t('A polynomial is fitted to the 10 filled training points. The hollow points are validation data that the fit never sees. Raise the degree: the training error (purple bars) only goes down, but the validation error (orange bars) has a minimum. At degree 9 the curve passes through every training point and swings wildly between them. Then add regularization and look at degree 9 again.', '채워진 훈련 점 10개에 다항식을 맞춥니다. 빈 점은 맞추는 과정에서 보지 않는 검증 데이터입니다. 차수를 올려 보세요. 훈련 오차(보라색 막대)는 내려가기만 하지만 검증 오차(주황색 막대)에는 최솟값이 있습니다. 9차에서는 곡선이 모든 훈련 점을 지나면서 그 사이에서 크게 출렁입니다. 그다음 정칙화를 더하고 9차를 다시 보세요.') }}</div>
    </div>
  </div>
</template>
