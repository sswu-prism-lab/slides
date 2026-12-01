<script setup lang="ts">
// Forward pass of a tiny 2-3-2 multilayer perceptron, one stage at a time.
import { computed, reactive, ref } from 'vue'
import { usePlayer, fmt, num, par } from '../playground/usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const x = reactive([1.0, 0.5])
const act = ref<'relu' | 'sigmoid' | 'tanh' | 'identity'>('relu')
const net = reactive({
  W1: [[0.8, -0.5], [-0.6, 0.9], [0.3, 0.7]],
  b1: [0.1, -0.2, 0.0],
  W2: [[1.0, -0.8, 0.5], [-0.7, 0.6, 0.9]],
  b2: [0.1, -0.1],
})

const sigmoid = (v: number) => 1 / (1 + Math.exp(-v))
const actFn = (v: number) =>
  act.value === 'relu' ? Math.max(0, v)
  : act.value === 'sigmoid' ? sigmoid(v)
  : act.value === 'tanh' ? Math.tanh(v)
  : v
const actName = computed(() => ({ relu: 'ReLU', sigmoid: 'σ', tanh: 'tanh', identity: 'id' }[act.value]))

const z1 = computed(() => net.W1.map((r, j) => r[0] * x[0] + r[1] * x[1] + net.b1[j]))
const a1 = computed(() => z1.value.map(actFn))
const z2 = computed(() => net.W2.map((r, k) => r.reduce((s, w, j) => s + w * a1.value[j], 0) + net.b2[k]))
const a2 = computed(() => z2.value.map(sigmoid))

const { step, playing, next, prev, reset, toggle } = usePlayer(() => 4, 1300)

function randomize() {
  const r = () => Math.round((Math.random() * 2 - 1) * 10) / 10
  net.W1 = net.W1.map((row) => row.map(r))
  net.b1 = net.b1.map(r)
  net.W2 = net.W2.map((row) => row.map(r))
  net.b2 = net.b2.map(r)
}

// ---- drawing ----
const LX = [70, 290, 510]
const Y0 = [95, 185]
const Y1 = [50, 140, 230]
const Y2 = [95, 185]
const edgeColor = (w: number) => (w >= 0 ? 'var(--pg-pos)' : 'var(--pg-neg)')
const edgeWidth = (w: number) => 1 + 2.4 * Math.min(1, Math.abs(w))

const hiddenText = (j: number) =>
  step.value < 1 ? '' : step.value === 1 ? fmt(z1.value[j], 2) : fmt(a1.value[j], 2)
const outText = (k: number) =>
  step.value < 3 ? '' : step.value === 3 ? fmt(z2.value[k], 2) : fmt(a2.value[k], 2)

const stageLabel = computed(() => [
  t('입력 벡터 a₀ = x 가 들어온다.', 'The input vector a₀ = x enters the network.'),
  t('가중합: z₁ = W₁ a₀ + b₁  (3×2 행렬 × 2×1 벡터 → 3×1)', 'Weighted sum: z₁ = W₁ a₀ + b₁  (3×2 matrix × 2×1 vector → 3×1)'),
  t(`활성화: a₁ = ${actName.value}(z₁)  (성분별로 적용)`, `Activation: a₁ = ${actName.value}(z₁)  (applied element-wise)`),
  t('가중합: z₂ = W₂ a₁ + b₂  (2×3 행렬 × 3×1 벡터 → 2×1)', 'Weighted sum: z₂ = W₂ a₁ + b₂  (2×3 matrix × 3×1 vector → 2×1)'),
  t('출력: a₂ = σ(z₂)  (시그모이드로 0~1 사이 값)', 'Output: a₂ = σ(z₂)  (sigmoid squashes into 0–1)'),
][step.value])

const mathLines = computed(() => {
  const s = step.value
  if (s === 0) return [`a₀ = [${num(x[0])}, ${num(x[1])}]ᵀ`]
  if (s === 1)
    return net.W1.map(
      (r, j) => `z₁[${j}] = ${par(r[0])}·${par(x[0])} + ${par(r[1])}·${par(x[1])} + ${par(net.b1[j])} = ${fmt(z1.value[j])}`,
    )
  if (s === 2) return z1.value.map((z, j) => `a₁[${j}] = ${actName.value}(${fmt(z)}) = ${fmt(a1.value[j])}`)
  if (s === 3)
    return net.W2.map(
      (r, k) =>
        `z₂[${k}] = ` + r.map((w, j) => `${par(w)}·${par(a1.value[j])}`).join(' + ') + ` + ${par(net.b2[k])} = ${fmt(z2.value[k])}`,
    )
  return z2.value.map((z, k) => `a₂[${k}] = σ(${fmt(z)}) = ${fmt(a2.value[k])}`)
})
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('다층 퍼셉트론의 순전파 (2 → 3 → 2)', 'Forward pass of an MLP (2 → 3 → 2)') }}</div>

    <div class="pg-controls">
      <label>x₀ <input v-model.number="x[0]" type="range" min="-2" max="2" step="0.1" /><span class="pg-val">{{ fmt(x[0], 1) }}</span></label>
      <label>x₁ <input v-model.number="x[1]" type="range" min="-2" max="2" step="0.1" /><span class="pg-val">{{ fmt(x[1], 1) }}</span></label>
      <label>{{ t('은닉층 활성화', 'Hidden activation') }}
        <select v-model="act">
          <option value="relu">ReLU</option>
          <option value="sigmoid">sigmoid</option>
          <option value="tanh">tanh</option>
          <option value="identity">{{ t('없음(항등)', 'none (identity)') }}</option>
        </select>
      </label>
    </div>
    <div class="pg-controls">
      <button class="pg-btn" :disabled="step === 0" @click="prev">◀</button>
      <button class="pg-btn primary" @click="toggle">{{ playing ? '❚❚' : '▶ ' + t('재생', 'Play') }}</button>
      <button class="pg-btn" :disabled="step === 4" @click="next">▶</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
      <button class="pg-btn" @click="randomize">{{ t('가중치 무작위', 'Randomize weights') }}</button>
      <span class="pg-note">{{ t('단계', 'Stage') }} {{ step }} / 4</span>
    </div>

    <div class="pg-scroll">
      <svg viewBox="0 0 580 280" width="580">
        <!-- layer 1 edges -->
        <template v-for="(row, j) in net.W1" :key="'e1' + j">
          <line
            v-for="(w, i) in row" :key="i"
            :x1="LX[0] + 24" :y1="Y0[i]" :x2="LX[1] - 24" :y2="Y1[j]"
            :class="{ flow: step === 1 }"
            :style="{ stroke: edgeColor(w), strokeWidth: edgeWidth(w), opacity: step === 1 ? 1 : 0.35 }"
          />
        </template>
        <!-- layer 2 edges -->
        <template v-for="(row, k) in net.W2" :key="'e2' + k">
          <line
            v-for="(w, j) in row" :key="j"
            :x1="LX[1] + 24" :y1="Y1[j]" :x2="LX[2] - 24" :y2="Y2[k]"
            :class="{ flow: step === 3 }"
            :style="{ stroke: edgeColor(w), strokeWidth: edgeWidth(w), opacity: step === 3 ? 1 : 0.35 }"
          />
        </template>

        <!-- input nodes -->
        <g v-for="(y, i) in Y0" :key="'n0' + i">
          <circle :cx="LX[0]" :cy="y" r="24" class="node" :class="{ on: step === 0 }" />
          <text :x="LX[0]" :y="y + 4" text-anchor="middle" style="font-size: 12px">{{ fmt(x[i], 2) }}</text>
          <text :x="LX[0] - 34" :y="y + 4" text-anchor="end" style="font-size: 11px">x{{ i }}</text>
        </g>
        <!-- hidden nodes -->
        <g v-for="(y, j) in Y1" :key="'n1' + j">
          <circle :cx="LX[1]" :cy="y" r="24" class="node" :class="{ on: step === 1 || step === 2, done: step > 2 }" />
          <text :x="LX[1]" :y="y + 4" text-anchor="middle" style="font-size: 12px">{{ hiddenText(j) }}</text>
          <text v-if="step >= 1" :x="LX[1]" :y="y - 29" text-anchor="middle" style="font-size: 10px">{{ step === 1 ? 'z₁' : 'a₁' }}[{{ j }}]</text>
        </g>
        <!-- output nodes -->
        <g v-for="(y, k) in Y2" :key="'n2' + k">
          <circle :cx="LX[2]" :cy="y" r="24" class="node" :class="{ on: step >= 3 }" />
          <text :x="LX[2]" :y="y + 4" text-anchor="middle" style="font-size: 12px">{{ outText(k) }}</text>
          <text v-if="step >= 3" :x="LX[2]" :y="y - 29" text-anchor="middle" style="font-size: 10px">{{ step === 3 ? 'z₂' : 'a₂' }}[{{ k }}]</text>
        </g>

        <text :x="LX[0]" y="272" text-anchor="middle" style="font-size: 11px">{{ t('입력층', 'input') }}</text>
        <text :x="LX[1]" y="272" text-anchor="middle" style="font-size: 11px">{{ t('은닉층', 'hidden') }}</text>
        <text :x="LX[2]" y="272" text-anchor="middle" style="font-size: 11px">{{ t('출력층', 'output') }}</text>
        <text :x="(LX[0] + LX[1]) / 2" y="14" text-anchor="middle" style="font-size: 11px">W₁ (3×2), b₁</text>
        <text :x="(LX[1] + LX[2]) / 2" y="14" text-anchor="middle" style="font-size: 11px">W₂ (2×3), b₂</text>
      </svg>
    </div>

    <div class="pg-note"><b>{{ stageLabel }}</b></div>
    <div class="pg-math"><div v-for="(l, i) in mathLines" :key="i">{{ l }}</div></div>
    <div class="pg-note">
      {{ t('선 색: 붉은색 = 양의 가중치, 푸른색 = 음의 가중치. 선 굵기 = 가중치의 크기.',
           'Edge colour: red = positive weight, blue = negative weight. Thickness = magnitude.') }}
    </div>
  </div>
</template>

<style scoped>
.node {
  fill: var(--vp-c-bg);
  stroke: var(--vp-c-text-3);
  stroke-width: 1.5;
  transition: stroke 0.2s, fill 0.2s;
}
.node.on {
  stroke: var(--pg-accent);
  stroke-width: 3;
  fill: color-mix(in srgb, var(--pg-accent) 18%, var(--vp-c-bg));
}
.node.done {
  stroke: var(--vp-c-brand-1);
}
line.flow {
  stroke-dasharray: 7 5;
  animation: pg-flow 0.6s linear infinite;
}
@keyframes pg-flow {
  to {
    stroke-dashoffset: -12;
  }
}
</style>
