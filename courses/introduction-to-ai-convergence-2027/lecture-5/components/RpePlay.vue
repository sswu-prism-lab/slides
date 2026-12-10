<script setup lang="ts">
// AI융합개론 W5 · Learning from reward prediction error: V <- V + alpha * (R - V).
import { computed, ref } from 'vue'
import { num } from './usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const alpha = ref(0.3)
interface Trial { r: number; v0: number; d: number; v1: number }
const trials = ref<Trial[]>([])
const V = computed(() => (trials.value.length ? trials.value[trials.value.length - 1].v1 : 0))
const last = computed(() => (trials.value.length ? trials.value[trials.value.length - 1] : null))

function run(r: number, n = 1) {
  const out = trials.value.slice()
  let v = V.value
  for (let i = 0; i < n; i++) {
    const d = r - v
    const v1 = v + alpha.value * d
    out.push({ r, v0: v, d, v1 })
    v = v1
  }
  trials.value = out.slice(-40)
}
function reset() {
  trials.value = []
}

// plot geometry
const W = 460
const H = 190
const L = 34
const R = 10
const TOP = 12
const MID = 100 // y of V = 0 / bottom of the expectation panel
const BASE = 150 // y of error = 0
const xs = (i: number) => L + ((W - L - R) * (i + 0.5)) / 40
const yv = (v: number) => MID - v * (MID - TOP)
const yd = (d: number) => BASE - d * 34
const path = computed(() => trials.value.map((p, i) => `${i ? 'L' : 'M'}${xs(i).toFixed(1)},${yv(p.v1).toFixed(1)}`).join(' '))
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('기대와 놀람: 보상 예측 오차', 'Expectation and surprise: reward prediction error') }}</div>

    <div class="pg-controls">
      <label>
        {{ t('학습률', 'learning rate') }} α
        <input v-model.number="alpha" type="range" min="0.05" max="1" step="0.05" />
        <span class="pg-val">{{ alpha.toFixed(2) }}</span>
      </label>
    </div>
    <div class="pg-controls">
      <button class="pg-btn primary" @click="run(1)">{{ t('종소리 → 먹이 줌', 'Bell → food') }}</button>
      <button class="pg-btn" @click="run(0)">{{ t('종소리 → 먹이 없음', 'Bell → no food') }}</button>
      <button class="pg-btn" @click="run(1, 10)">{{ t('먹이 줌 ×10', 'Food ×10') }}</button>
      <button class="pg-btn" @click="run(0, 10)">{{ t('먹이 없음 ×10', 'No food ×10') }}</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
    </div>

    <div class="pg-scroll">
      <svg :viewBox="`0 0 ${W} ${H}`" class="rp-svg" role="img"
           :aria-label="t('시행에 따른 기대값과 예측 오차 그래프', 'Expectation and prediction error over trials')">
        <line :x1="L" :y1="TOP" :x2="L" :y2="MID" class="ax" />
        <line :x1="L" :y1="MID" :x2="W - R" :y2="MID" class="ax" />
        <line :x1="L" :y1="TOP" :x2="W - R" :y2="TOP" class="grid" />
        <text :x="L - 5" :y="TOP + 4" text-anchor="end" class="lab">1</text>
        <text :x="L - 5" :y="MID + 4" text-anchor="end" class="lab">0</text>
        <text :x="W - R" :y="MID - 6" text-anchor="end" class="lab">{{ t('기대 V', 'expectation V') }}</text>
        <path :d="path" class="vline" />
        <circle v-for="(p, i) in trials" :key="'c' + i" :cx="xs(i)" :cy="yv(p.v1)" r="2.5" class="vdot" />

        <line :x1="L" :y1="BASE" :x2="W - R" :y2="BASE" class="ax" />
        <text :x="L - 5" :y="BASE + 4" text-anchor="end" class="lab">0</text>
        <text :x="W - R" :y="BASE - 26" text-anchor="end" class="lab">{{ t('예측 오차 δ', 'prediction error δ') }}</text>
        <rect v-for="(p, i) in trials" :key="'d' + i" :x="xs(i) - 3.5" width="7"
              :y="Math.min(BASE, yd(p.d))" :height="Math.abs(yd(p.d) - BASE)" :class="p.d >= 0 ? 'dpos' : 'dneg'" />
        <text :x="W - R" :y="H - 2" text-anchor="end" class="lab">{{ t('시행 →', 'trial →') }}</text>
      </svg>
    </div>

    <div class="pg-math">
      <div v-if="!last">{{ t('처음에는 종소리를 들어도 아무것도 기대하지 않습니다 (V = 0).', 'At first the bell predicts nothing (V = 0).') }}</div>
      <template v-else>
        <div>δ = R − V = {{ last.r }} − {{ num(last.v0) }} = {{ num(last.d) }}</div>
        <div>V ← V + α·δ = {{ num(last.v0) }} + {{ alpha.toFixed(2) }}·({{ num(last.d) }}) = {{ num(last.v1) }}</div>
      </template>
    </div>
    <div class="pg-note">
      {{ t('R은 실제로 받은 보상(먹이 1, 없음 0), V는 종소리를 들었을 때의 기대입니다. 예측 오차 δ가 양수이면 "기대보다 좋았다", 음수이면 "기대보다 나빴다"는 뜻입니다.',
           'R is the reward actually received (food 1, none 0); V is the expectation on hearing the bell. A positive error δ means "better than expected"; a negative one means "worse than expected".') }}
    </div>
  </div>
</template>

<style scoped>
.rp-svg { width: 100%; max-width: 460px; min-width: 300px; display: block; margin: 4px auto; }
.ax { stroke: var(--vp-c-text-3); stroke-width: 1; }
.grid { stroke: var(--vp-c-divider); stroke-width: 1; stroke-dasharray: 3 3; }
.lab { font-size: 10px; fill: var(--vp-c-text-2); font-family: var(--vp-font-family-mono); }
.vline { fill: none; stroke: var(--pg-accent); stroke-width: 2; }
.vdot { fill: var(--pg-accent); }
.dpos { fill: var(--pg-pos); }
.dneg { fill: var(--pg-neg); }
</style>
