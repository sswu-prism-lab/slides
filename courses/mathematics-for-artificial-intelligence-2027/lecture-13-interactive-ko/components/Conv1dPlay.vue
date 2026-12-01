<script setup lang="ts">
// 1-D convolution: a kernel slides over an input sequence.
import { computed, ref, watch } from 'vue'
import { usePlayer, num, par } from '../playground/usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const inputText = ref('2, 6, 15, 31, 56, 27, 15, 0, -11')
const kernelText = ref('-1, 0, 1')
const pad = ref(0)
const stride = ref(1)
const flip = ref(false)

function parse(s: string, maxLen: number, fallback: number[]) {
  const parts = s.split(/[\s,]+/).filter(Boolean).map(Number)
  if (!parts.length || parts.some((v) => !Number.isFinite(v))) return fallback
  return parts.slice(0, maxLen)
}
let lastX = [2, 6, 15, 31, 56, 27, 15, 0, -11]
let lastK = [-1, 0, 1]
const xs = computed(() => (lastX = parse(inputText.value, 14, lastX)))
const ks = computed(() => (lastK = parse(kernelText.value, 5, lastK)))
const kEff = computed(() => (flip.value ? [...ks.value].reverse() : ks.value))
const padded = computed(() => [...Array(pad.value).fill(0), ...xs.value, ...Array(pad.value).fill(0)])
const nOut = computed(() => {
  const n = Math.floor((xs.value.length + 2 * pad.value - ks.value.length) / stride.value) + 1
  return Math.max(0, n)
})
const out = computed(() =>
  Array.from({ length: nOut.value }, (_, i) =>
    kEff.value.reduce((s, k, j) => s + k * padded.value[i * stride.value + j], 0),
  ),
)

const { step, playing, next, prev, reset, toggle } = usePlayer(() => nOut.value, 800)
watch([xs, ks, pad, stride, flip], reset)

const cur = computed(() => step.value - 1) // index of the output being computed
const start = computed(() => cur.value * stride.value)
const inWin = (i: number) => cur.value >= 0 && i >= start.value && i < start.value + ks.value.length
const isPad = (i: number) => i < pad.value || i >= pad.value + xs.value.length

const mathLine = computed(() => {
  if (cur.value < 0)
    return t('▶ 를 눌러 커널을 한 칸씩 밀어 보세요.', 'Press ▶ to slide the kernel one step at a time.')
  const terms = kEff.value.map((k, j) => `${par(padded.value[start.value + j])}·${par(k)}`)
  return `y[${cur.value}] = ${terms.join(' + ')} = ${num(out.value[cur.value])}`
})
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('1차원 합성곱', '1-D convolution') }}</div>

    <div class="pg-controls">
      <label>{{ t('입력 x', 'Input x') }} <input v-model="inputText" type="text" style="width: 17em" /></label>
      <label>{{ t('커널 k', 'Kernel k') }} <input v-model="kernelText" type="text" style="width: 6em" /></label>
    </div>
    <div class="pg-controls">
      <label>{{ t('패딩 P', 'Padding P') }}
        <select v-model.number="pad"><option v-for="p in [0, 1, 2]" :key="p" :value="p">{{ p }}</option></select>
      </label>
      <label>{{ t('보폭 S', 'Stride S') }}
        <select v-model.number="stride"><option v-for="s in [1, 2, 3]" :key="s" :value="s">{{ s }}</option></select>
      </label>
      <label><input v-model="flip" type="checkbox" /> {{ t('커널 뒤집기 (수학적 합성곱)', 'Flip kernel (true convolution)') }}</label>
    </div>
    <div class="pg-controls">
      <button class="pg-btn" :disabled="step === 0" @click="prev">◀</button>
      <button class="pg-btn primary" :disabled="nOut === 0" @click="toggle">{{ playing ? '❚❚' : '▶ ' + t('재생', 'Play') }}</button>
      <button class="pg-btn" :disabled="step >= nOut" @click="next">▶</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
      <span class="pg-note">
        {{ t('출력 길이', 'Output length') }} = ⌊({{ xs.length }} + 2·{{ pad }} − {{ ks.length }}) / {{ stride }}⌋ + 1 = <b>{{ nOut }}</b>
      </span>
    </div>

    <div class="pg-scroll">
      <div class="pg-caption">{{ t('입력 (점선 = 영 패딩)', 'Input (dashed = zero padding)') }}</div>
      <div class="pg-grid" :style="{ gridTemplateColumns: `repeat(${padded.length}, 38px)` }">
        <div v-for="(v, i) in padded" :key="i" class="pg-cell" :class="{ pad: isPad(i), win: inWin(i) }">{{ num(v) }}</div>
      </div>
      <div class="pg-caption" style="margin-top: 8px">{{ t('커널', 'Kernel') }}{{ flip ? t(' (뒤집힘)', ' (flipped)') : '' }}</div>
      <div class="pg-grid" :style="{ gridTemplateColumns: `repeat(${padded.length}, 38px)`, minHeight: '38px' }">
        <div
          v-for="(k, j) in kEff" :key="j" class="pg-cell kern"
          :style="{ gridColumnStart: Math.max(0, start) + j + 1, gridRowStart: 1 }"
        >{{ num(k) }}</div>
      </div>
      <div class="pg-caption" style="margin-top: 8px">{{ t('출력 y', 'Output y') }}</div>
      <div class="pg-grid" :style="{ gridTemplateColumns: `repeat(${Math.max(1, nOut)}, 38px)`, minHeight: '38px' }">
        <div v-for="(v, i) in out" :key="i" class="pg-cell" :class="{ cur: i === cur, empty: i > cur }">{{ num(v) }}</div>
      </div>
    </div>

    <div class="pg-math">{{ mathLine }}</div>
    <div v-if="nOut === 0" class="pg-note">{{ t('커널이 입력보다 깁니다. 패딩을 늘리거나 커널을 줄여 보세요.', 'The kernel is longer than the input. Increase the padding or shorten the kernel.') }}</div>
  </div>
</template>

<style scoped>
.kern {
  border-color: var(--pg-accent);
  background: color-mix(in srgb, var(--pg-accent) 12%, var(--vp-c-bg));
  transition: none;
}
</style>
