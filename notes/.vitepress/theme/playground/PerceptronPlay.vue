<script setup lang="ts">
// AI융합개론 W6 · Perceptron learning rule on 2-D points: when wrong, w <- w + eta * (t - y) * x.
import { computed, onBeforeUnmount, ref } from 'vue'
import { num } from './usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

interface Pt { x: number; y: number; c: number }
const SETS: Record<string, Pt[]> = {
  linear: [
    { x: 0.12, y: 0.3, c: 0 }, { x: 0.2, y: 0.62, c: 0 }, { x: 0.3, y: 0.15, c: 0 }, { x: 0.38, y: 0.45, c: 0 },
    { x: 0.1, y: 0.82, c: 0 }, { x: 0.5, y: 0.2, c: 0 }, { x: 0.62, y: 0.78, c: 1 }, { x: 0.7, y: 0.5, c: 1 },
    { x: 0.82, y: 0.3, c: 1 }, { x: 0.9, y: 0.7, c: 1 }, { x: 0.55, y: 0.92, c: 1 }, { x: 0.8, y: 0.9, c: 1 },
  ],
  and: [{ x: 0, y: 0, c: 0 }, { x: 0, y: 1, c: 0 }, { x: 1, y: 0, c: 0 }, { x: 1, y: 1, c: 1 }],
  xor: [{ x: 0, y: 0, c: 0 }, { x: 0, y: 1, c: 1 }, { x: 1, y: 0, c: 1 }, { x: 1, y: 1, c: 0 }],
}
const kind = ref('linear')
const pts = computed(() => SETS[kind.value])
const ETA = 0.2

const w = ref([0, 0])
const b = ref(0)
const idx = ref(0) // next point to look at
const seen = ref(0)
const updates = ref(0)
const msg = ref<{ i: number; y: number; changed: boolean } | null>(null)

const out = (p: Pt) => (w.value[0] * p.x + w.value[1] * p.y + b.value >= 0 ? 1 : 0)
const errors = computed(() => pts.value.filter((p) => out(p) !== p.c).length)

function reset() {
  stop()
  w.value = [0, 0]
  b.value = 0
  idx.value = 0
  seen.value = 0
  updates.value = 0
  msg.value = null
}
function step() {
  const i = idx.value
  const p = pts.value[i]
  const y = out(p)
  const changed = y !== p.c
  if (changed) {
    const e = p.c - y
    w.value = [w.value[0] + ETA * e * p.x, w.value[1] + ETA * e * p.y]
    b.value = b.value + ETA * e
    updates.value++
  }
  msg.value = { i, y, changed }
  idx.value = (i + 1) % pts.value.length
  seen.value++
}
function epoch() {
  for (let k = 0; k < pts.value.length; k++) step()
}
const playing = ref(false)
let timer: ReturnType<typeof setInterval> | null = null
function stop() {
  playing.value = false
  if (timer) clearInterval(timer)
  timer = null
}
function toggle() {
  if (playing.value) return stop()
  playing.value = true
  timer = setInterval(() => {
    step()
    if (errors.value === 0 || seen.value > 400) stop()
  }, 180)
}
onBeforeUnmount(stop)

// ---------- drawing ----------
const S = 240
const PAD = 26
const lo = -0.15
const hi = 1.15
const sx = (v: number) => PAD + ((v - lo) / (hi - lo)) * S
const sy = (v: number) => PAD + S - ((v - lo) / (hi - lo)) * S
const line = computed(() => {
  const [w1, w2] = w.value
  const bb = b.value
  const c: [number, number][] = []
  if (Math.abs(w2) > 1e-9) {
    for (const x of [lo, hi]) {
      const y = -(w1 * x + bb) / w2
      if (y >= lo && y <= hi) c.push([x, y])
    }
  }
  if (Math.abs(w1) > 1e-9) {
    for (const y of [lo, hi]) {
      const x = -(w2 * y + bb) / w1
      if (x > lo && x < hi) c.push([x, y])
    }
  }
  return c.length >= 2 ? c.slice(0, 2) : null
})
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('퍼셉트론: 틀리면 고친다', 'Perceptron: adjust when wrong') }}</div>

    <div class="pg-controls">
      <label>
        {{ t('데이터', 'Data') }}
        <select v-model="kind" @change="reset">
          <option value="linear">{{ t('직선으로 나뉘는 점들', 'points a line can separate') }}</option>
          <option value="and">AND</option>
          <option value="xor">XOR</option>
        </select>
      </label>
      <button class="pg-btn primary" @click="step">{{ t('점 하나 보기', 'Look at one point') }}</button>
      <button class="pg-btn" @click="epoch">{{ t('한 바퀴', 'One pass') }}</button>
      <button class="pg-btn" @click="toggle">{{ playing ? t('멈춤', 'Pause') : t('자동', 'Auto') }}</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
    </div>

    <div class="pg-scroll">
      <svg :viewBox="`0 0 ${S + PAD * 2} ${S + PAD * 2}`" class="pc-svg" role="img"
           :aria-label="t('두 종류의 점과 퍼셉트론이 긋는 경계선', 'Two classes of points and the boundary line drawn by the perceptron')">
        <rect :x="PAD" :y="PAD" :width="S" :height="S" class="box" />
        <text :x="PAD + S / 2" :y="S + PAD * 2 - 6" text-anchor="middle" class="lab">x₁</text>
        <text :x="8" :y="PAD + S / 2" class="lab">x₂</text>
        <line v-if="line" :x1="sx(line[0][0])" :y1="sy(line[0][1])" :x2="sx(line[1][0])" :y2="sy(line[1][1])" class="bound" />
        <g v-for="(p, i) in pts" :key="i">
          <circle :cx="sx(p.x)" :cy="sy(p.y)" r="7" :class="['pt', p.c ? 'c1' : 'c0', { wrong: out(p) !== p.c }]" />
          <circle v-if="msg && msg.i === i" :cx="sx(p.x)" :cy="sy(p.y)" r="12" class="cur" />
        </g>
      </svg>
    </div>

    <div class="pg-math">
      <div>w₁ = {{ num(w[0]) }}, w₂ = {{ num(w[1]) }}, b = {{ num(b) }}</div>
      <div>{{ t('본 점', 'points seen') }}: {{ seen }} · {{ t('고친 횟수', 'updates') }}: {{ updates }} · {{ t('지금 틀리는 점', 'points wrong now') }}: <b>{{ errors }}</b> / {{ pts.length }}</div>
      <div v-if="msg">
        {{ t('방금 본 점', 'Last point') }}: {{ t('정답', 'target') }} {{ pts[msg.i].c }}, {{ t('출력', 'output') }} {{ msg.y }} →
        {{ msg.changed ? t('틀렸으므로 가중치를 고쳤다', 'wrong, so the weights were adjusted') : t('맞았으므로 그대로 둔다', 'correct, so nothing changes') }}
      </div>
    </div>
    <div class="pg-note">
      {{ t('채워진 점은 정답이 1, 빈 점은 정답이 0입니다. 붉은 테두리는 지금 틀리게 분류되는 점입니다. 선은 w₁x₁ + w₂x₂ + b = 0인 경계입니다.',
           'Filled points have target 1; hollow points have target 0. A red outline marks a point that is currently misclassified. The line is the boundary w₁x₁ + w₂x₂ + b = 0.') }}
    </div>
  </div>
</template>

<style scoped>
.pc-svg { width: 100%; max-width: 300px; display: block; margin: 4px auto; }
.box { fill: var(--vp-c-bg); stroke: var(--vp-c-divider); }
.lab { font-size: 11px; fill: var(--vp-c-text-2); font-family: var(--vp-font-family-mono); }
.bound { stroke: var(--pg-accent); stroke-width: 2.5; }
.pt { stroke: var(--vp-c-text-1); stroke-width: 1.5; }
.pt.c1 { fill: var(--vp-c-text-1); }
.pt.c0 { fill: var(--vp-c-bg); }
.pt.wrong { stroke: var(--pg-pos); stroke-width: 3; }
.cur { fill: none; stroke: var(--pg-grad); stroke-width: 2; stroke-dasharray: 3 3; }
</style>
