<script setup lang="ts">
// Gradient descent on a one-variable function: w <- w - eta * f'(w).
import { computed, ref, watch } from 'vue'
import { usePlayer, fmt } from '../playground/usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const FUNCS = {
  quad: { f: (w: number) => w * w, d: (w: number) => 2 * w, ymax: 26, label: 'f(w) = w²' },
  bumpy: {
    f: (w: number) => 0.05 * w ** 4 - 0.6 * w * w + 0.3 * w + 2,
    d: (w: number) => 0.2 * w ** 3 - 1.2 * w + 0.3,
    ymax: 20,
    label: 'f(w) = 0.05w⁴ − 0.6w² + 0.3w + 2',
  },
}
const kind = ref<'quad' | 'bumpy'>('quad')
const fn = computed(() => FUNCS[kind.value])
const w0 = ref(4)
const eta = ref(0.1)
const MAXSTEP = 40

const { step, playing, next, prev, reset, toggle } = usePlayer(() => MAXSTEP, 450)
watch([kind, w0, eta], reset)

const traj = computed(() => {
  const ws = [w0.value]
  for (let i = 0; i < step.value; i++) {
    const w = ws[ws.length - 1]
    const nw = w - eta.value * fn.value.d(w)
    ws.push(Math.abs(nw) > 1e6 ? Math.sign(nw) * 1e6 : nw)
  }
  return ws
})
const wNow = computed(() => traj.value[traj.value.length - 1])
const diverged = computed(() => Math.abs(wNow.value) > 5)

// ---- plot geometry ----
const W = 560, H = 260, ML = 36, MB = 24, MT = 8, MR = 8
const sx = (w: number) => ML + ((w + 5) / 10) * (W - ML - MR)
const sy = (y: number) => H - MB - (y / fn.value.ymax) * (H - MB - MT)
const curve = computed(() => {
  const pts: string[] = []
  for (let i = 0; i <= 200; i++) {
    const w = -5 + (10 * i) / 200
    pts.push(`${sx(w).toFixed(1)},${sy(fn.value.f(w)).toFixed(1)}`)
  }
  return pts.join(' ')
})
const path = computed(() => traj.value.map((w) => `${sx(w).toFixed(1)},${sy(fn.value.f(w)).toFixed(1)}`).join(' '))
const tangent = computed(() => {
  const w = wNow.value, s = fn.value.d(w), y = fn.value.f(w), dw = 0.9
  return { x1: sx(w - dw), y1: sy(y - s * dw), x2: sx(w + dw), y2: sy(y + s * dw) }
})
const xticks = [-4, -2, 0, 2, 4]

const rows = computed(() => {
  const n = traj.value.length
  const from = Math.max(0, n - 5)
  return traj.value.slice(from).map((w, i) => {
    const k = from + i
    const g = fn.value.d(w)
    return `t=${String(k).padStart(2)}  w=${fmt(w, 4).padStart(9)}  f(w)=${fmt(fn.value.f(w), 4).padStart(9)}  f'(w)=${fmt(g, 4).padStart(9)}  →  w − η·f'(w) = ${fmt(w - eta.value * g, 4)}`
  })
})
</script>

<template>
  <div class="pg pg-gd">
    <div class="pg-title">{{ t('경사하강법과 학습률', 'Gradient descent and the learning rate') }}</div>

    <div class="pg-controls">
      <label>{{ t('함수', 'Function') }}
        <select v-model="kind">
          <option value="quad">{{ FUNCS.quad.label }}</option>
          <option value="bumpy">{{ FUNCS.bumpy.label }}</option>
        </select>
      </label>
      <label>{{ t('시작점 w₀', 'Start w₀') }}
        <input v-model.number="w0" type="range" min="-4.5" max="4.5" step="0.1" /><span class="pg-val">{{ fmt(w0, 1) }}</span>
      </label>
      <label>{{ t('학습률 η', 'Learning rate η') }}
        <input v-model.number="eta" type="range" min="0.01" max="1.2" step="0.01" /><span class="pg-val">{{ fmt(eta, 2) }}</span>
      </label>
    </div>
    <div class="pg-controls">
      <button class="pg-btn" :disabled="step === 0" @click="prev">◀</button>
      <button class="pg-btn primary" @click="toggle">{{ playing ? '❚❚' : '▶ ' + t('재생', 'Play') }}</button>
      <button class="pg-btn" :disabled="step >= MAXSTEP" @click="next">▶ {{ t('한 걸음', 'One step') }}</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
      <span class="pg-note">{{ t('걸음 수', 'Steps') }}: {{ step }}</span>
      <span v-if="diverged" class="warn">{{ t('⚠ 그래프 범위를 벗어났습니다 (발산).', '⚠ Left the plotted range (diverging).') }}</span>
    </div>

    <div class="pg-scroll">
      <svg :viewBox="`0 0 ${W} ${H}`" :width="W">
        <defs><clipPath id="gd-clip"><rect :x="ML" :y="MT" :width="W - ML - MR" :height="H - MB - MT" /></clipPath></defs>
        <line :x1="ML" :y1="H - MB" :x2="W - MR" :y2="H - MB" class="axis" />
        <line :x1="ML" :y1="MT" :x2="ML" :y2="H - MB" class="axis" />
        <g v-for="x in xticks" :key="x">
          <line :x1="sx(x)" :y1="H - MB" :x2="sx(x)" :y2="H - MB + 4" class="axis" />
          <text :x="sx(x)" :y="H - 6" text-anchor="middle" style="font-size: 11px">{{ x }}</text>
        </g>
        <text :x="W - MR" :y="H - MB - 6" text-anchor="end" style="font-size: 11px">w</text>
        <text :x="ML + 6" :y="MT + 12" style="font-size: 11px">f(w)</text>
        <g clip-path="url(#gd-clip)">
          <polyline :points="curve" class="curve" />
          <polyline :points="path" class="path" />
          <circle v-for="(w, i) in traj" :key="i" :cx="sx(w)" :cy="sy(fn.f(w))" r="3" class="dot" />
          <line v-bind="tangent" class="tan" />
          <circle :cx="sx(wNow)" :cy="sy(fn.f(wNow))" r="6" class="now" />
        </g>
      </svg>
    </div>

    <div class="pg-math"><div v-for="(l, i) in rows" :key="i">{{ l }}</div></div>
    <div class="pg-note">
      {{ t('주황 선분은 현재 위치의 접선입니다. 기울기가 양수면 왼쪽으로, 음수면 오른쪽으로 이동합니다.',
           'The orange segment is the tangent at the current point. A positive slope moves w left; a negative slope moves it right.') }}
    </div>
  </div>
</template>

<style scoped>
.axis { stroke: var(--vp-c-text-3); stroke-width: 1; }
.curve { fill: none; stroke: var(--vp-c-brand-1); stroke-width: 2; }
.path { fill: none; stroke: var(--pg-pos); stroke-width: 1; stroke-dasharray: 3 3; }
.dot { fill: var(--pg-pos); opacity: 0.6; }
.now { fill: var(--pg-pos); stroke: var(--vp-c-bg); stroke-width: 2; transition: cx 0.3s, cy 0.3s; }
.tan { stroke: var(--pg-grad); stroke-width: 2; }
.warn { color: var(--pg-pos); font-weight: 700; font-size: 13px; }
.pg-math { white-space: pre; }
</style>
