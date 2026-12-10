<script setup lang="ts">
// AI융합개론 W6 · Memorizing vs generalizing: fit polynomials of increasing degree to a few noisy points.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const truth = (x: number) => 0.5 + 0.32 * Math.sin(2 * Math.PI * x)
// fixed points (true curve + fixed noise) so that every visitor sees the same picture
const train: [number, number][] = [
  [0.04, 0.63], [0.16, 0.71], [0.29, 0.86], [0.41, 0.6], [0.55, 0.47], [0.68, 0.14], [0.8, 0.27], [0.95, 0.35],
]
const test: [number, number][] = [
  [0.1, 0.72], [0.22, 0.76], [0.35, 0.69], [0.48, 0.58], [0.61, 0.24], [0.74, 0.22], [0.87, 0.21], [0.99, 0.52],
]
const degree = ref(1)
const showTest = ref(false)

const u = (x: number) => 2 * x - 1 // rescale to [-1, 1] for a better-conditioned fit
function fit(d: number): number[] {
  const n = d + 1
  const A = Array.from({ length: n }, () => new Array(n + 1).fill(0))
  for (const [x, y] of train) {
    const p = Array.from({ length: n }, (_, k) => Math.pow(u(x), k))
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n; j++) A[i][j] += p[i] * p[j]
      A[i][n] += p[i] * y
    }
  }
  for (let c = 0; c < n; c++) {
    let piv = c
    for (let r = c + 1; r < n; r++) if (Math.abs(A[r][c]) > Math.abs(A[piv][c])) piv = r
    ;[A[c], A[piv]] = [A[piv], A[c]]
    for (let r = 0; r < n; r++) {
      if (r === c) continue
      const f = A[r][c] / A[c][c]
      for (let k = c; k <= n; k++) A[r][k] -= f * A[c][k]
    }
  }
  return A.map((row, i) => row[n] / row[i])
}
const coef = computed(() => fit(degree.value))
const f = (x: number) => coef.value.reduce((s, c, k) => s + c * Math.pow(u(x), k), 0)
const mse = (pts: [number, number][]) => pts.reduce((s, [x, y]) => s + (f(x) - y) ** 2, 0) / pts.length
const errTrain = computed(() => mse(train))
const errTest = computed(() => mse(test))

const W = 440
const H = 240
const P = 22
const sx = (x: number) => P + x * (W - 2 * P)
const sy = (y: number) => H - P - Math.max(-0.3, Math.min(1.3, y)) * (H - 2 * P) * 0.72 - (H - 2 * P) * 0.14
const curve = (g: (x: number) => number) =>
  Array.from({ length: 121 }, (_, i) => i / 120)
    .map((x, i) => `${i ? 'L' : 'M'}${sx(x).toFixed(1)},${sy(g(x)).toFixed(1)}`)
    .join(' ')
const bar = (v: number) => Math.min(100, (v / 0.03) * 100)
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('외우기와 일반화', 'Memorizing and generalizing') }}</div>

    <div class="pg-controls">
      <label>
        {{ t('모델의 복잡도 (곡선의 차수)', 'model complexity (degree of the curve)') }}
        <input v-model.number="degree" type="range" min="1" max="7" step="1" />
        <span class="pg-val">{{ degree }}</span>
      </label>
      <button class="pg-btn" :class="{ primary: showTest }" @click="showTest = !showTest">
        {{ showTest ? t('시험 데이터 숨기기', 'Hide test data') : t('시험 데이터 보기', 'Show test data') }}
      </button>
    </div>

    <div class="pg-scroll">
      <svg :viewBox="`0 0 ${W} ${H}`" class="of-svg" role="img"
           :aria-label="t('훈련 데이터 점들과 그 점들에 맞춘 곡선', 'Training points and the curve fitted to them')">
        <rect :x="P" :y="P / 2" :width="W - 2 * P" :height="H - P" class="box" />
        <path :d="curve(truth)" class="truth" />
        <path :d="curve(f)" class="model" />
        <circle v-for="(p, i) in train" :key="'a' + i" :cx="sx(p[0])" :cy="sy(p[1])" r="5" class="tr" />
        <template v-if="showTest">
          <rect v-for="(p, i) in test" :key="'b' + i" :x="sx(p[0]) - 4.5" :y="sy(p[1]) - 4.5" width="9" height="9" class="te" />
        </template>
      </svg>
    </div>

    <table class="of">
      <tbody>
        <tr>
          <td>● {{ t('훈련 데이터의 오차', 'error on training data') }}</td>
          <td><div class="bar-wrap"><div class="bar a" :style="{ width: bar(errTrain) + '%' }"></div></div><span class="mono">{{ errTrain.toFixed(4) }}</span></td>
        </tr>
        <tr>
          <td>■ {{ t('시험 데이터의 오차', 'error on test data') }}</td>
          <td>
            <template v-if="showTest"><div class="bar-wrap"><div class="bar b" :style="{ width: bar(errTest) + '%' }"></div></div><span class="mono">{{ errTest.toFixed(4) }}</span></template>
            <span v-else class="mono">{{ t('(숨김)', '(hidden)') }}</span>
          </td>
        </tr>
      </tbody>
    </table>
    <div class="pg-note">
      {{ t('점선은 데이터를 만들어 낸 진짜 규칙, 실선은 모델이 훈련 데이터(●)만 보고 배운 곡선입니다. 시험 데이터(■)는 학습에 쓰지 않은 새 점입니다.',
           'The dashed line is the true rule that produced the data; the solid line is what the model learned from the training data (●) alone. The test data (■) are new points not used for learning.') }}
    </div>
  </div>
</template>

<style scoped>
.of-svg { width: 100%; max-width: 440px; min-width: 300px; display: block; margin: 4px auto; }
.box { fill: var(--vp-c-bg); stroke: var(--vp-c-divider); }
.truth { fill: none; stroke: var(--vp-c-text-3); stroke-width: 1.5; stroke-dasharray: 5 4; }
.model { fill: none; stroke: var(--pg-accent); stroke-width: 2.5; }
.tr { fill: var(--vp-c-text-1); }
.te { fill: var(--pg-pos); }
.of { display: table; width: 100%; border-collapse: collapse; font-size: 13px; margin: 6px 0; }
.of td { border: none; border-bottom: 1px solid var(--vp-c-divider); padding: 5px 8px; background: transparent; }
.of tr { background: transparent; border: none; }
.mono { font-family: var(--vp-font-family-mono); font-variant-numeric: tabular-nums; }
.bar-wrap { display: inline-block; width: 160px; max-width: 36vw; height: 12px; background: var(--vp-c-bg); border: 1px solid var(--vp-c-divider); border-radius: 6px; overflow: hidden; vertical-align: middle; margin-right: 8px; }
.bar { height: 100%; }
.bar.a { background: var(--vp-c-text-1); }
.bar.b { background: var(--pg-pos); }
</style>
