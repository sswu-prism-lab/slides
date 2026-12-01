<script setup lang="ts">
// Computation graph of f = (x + y) · z : forward values, then backward gradients.
import { computed, reactive } from 'vue'
import { usePlayer, num, par } from '../playground/usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const v = reactive({ x: 2, y: 3, z: -4 })
const q = computed(() => v.x + v.y)
const f = computed(() => q.value * v.z)

const { step, playing, next, prev, reset, toggle } = usePlayer(() => 5, 1500)

const label = computed(() => [
  t('입력 x, y, z 가 주어진다.', 'The inputs x, y, z are given.'),
  t('순전파 ①  덧셈 노드: q = x + y', 'Forward ①  add node: q = x + y'),
  t('순전파 ②  곱셈 노드: f = q · z', 'Forward ②  multiply node: f = q · z'),
  t('역전파 ⓪  출발점: ∂f/∂f = 1', 'Backward ⓪  start: ∂f/∂f = 1'),
  t('역전파 ①  곱셈 노드는 상대편 입력값을 곱해 돌려준다.', 'Backward ①  a multiply node passes back the *other* input.'),
  t('역전파 ②  덧셈 노드는 받은 기울기를 그대로 나눠 준다 (국소 미분 = 1).', 'Backward ②  an add node copies the gradient to both inputs (local derivative = 1).'),
][step.value])

const mathLines = computed(() => {
  const s = step.value
  if (s === 0) return [`x = ${num(v.x)},  y = ${num(v.y)},  z = ${num(v.z)}`]
  if (s === 1) return [`q = x + y = ${par(v.x)} + ${par(v.y)} = ${num(q.value)}`]
  if (s === 2) return [`f = q · z = ${par(q.value)} · ${par(v.z)} = ${num(f.value)}`]
  if (s === 3) return ['∂f/∂f = 1']
  if (s === 4)
    return [
      `∂f/∂q = (∂f/∂f) · z = 1 · ${par(v.z)} = ${num(v.z)}`,
      `∂f/∂z = (∂f/∂f) · q = 1 · ${par(q.value)} = ${num(q.value)}`,
    ]
  return [
    `∂f/∂x = (∂f/∂q) · (∂q/∂x) = ${par(v.z)} · 1 = ${num(v.z)}`,
    `∂f/∂y = (∂f/∂q) · (∂q/∂y) = ${par(v.z)} · 1 = ${num(v.z)}`,
  ]
})
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('계산 그래프: f = (x + y) · z', 'Computation graph: f = (x + y) · z') }}</div>

    <div class="pg-controls">
      <label v-for="k in (['x', 'y', 'z'] as const)" :key="k">{{ k }}
        <input v-model.number="v[k]" type="range" min="-5" max="5" step="1" /><span class="pg-val">{{ num(v[k]) }}</span>
      </label>
    </div>
    <div class="pg-controls">
      <button class="pg-btn" :disabled="step === 0" @click="prev">◀</button>
      <button class="pg-btn primary" @click="toggle">{{ playing ? '❚❚' : '▶ ' + t('재생', 'Play') }}</button>
      <button class="pg-btn" :disabled="step === 5" @click="next">▶</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
      <span class="pg-note">{{ t('단계', 'Stage') }} {{ step }} / 5</span>
    </div>

    <div class="pg-scroll">
      <svg viewBox="0 0 600 290" width="600">
        <defs>
          <marker id="cg-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M0,0 L10,5 L0,10 z" class="cg-head" />
          </marker>
        </defs>
        <!-- edges -->
        <g class="edge" :class="{ fwd: step === 1, bwd: step === 5 }">
          <line x1="78" y1="58" x2="212" y2="98" marker-end="url(#cg-arrow)" />
          <line x1="78" y1="152" x2="212" y2="122" marker-end="url(#cg-arrow)" />
        </g>
        <g class="edge" :class="{ fwd: step === 2, bwd: step === 4 }">
          <line x1="268" y1="118" x2="392" y2="168" marker-end="url(#cg-arrow)" />
          <line x1="78" y1="240" x2="392" y2="192" marker-end="url(#cg-arrow)" />
        </g>
        <g class="edge" :class="{ fwd: step === 2, bwd: step === 3 }">
          <line x1="448" y1="180" x2="522" y2="180" marker-end="url(#cg-arrow)" />
        </g>

        <!-- operator nodes -->
        <circle cx="240" cy="110" r="26" class="opnode" :class="{ on: step === 1 || step === 5 }" />
        <text x="240" y="117" text-anchor="middle" style="font-size: 20px">+</text>
        <circle cx="420" cy="180" r="26" class="opnode" :class="{ on: step === 2 || step === 4 }" />
        <text x="420" y="187" text-anchor="middle" style="font-size: 20px">×</text>

        <!-- variable names -->
        <text x="54" y="58" text-anchor="end" style="font-size: 15px" font-weight="700">x</text>
        <text x="54" y="157" text-anchor="end" style="font-size: 15px" font-weight="700">y</text>
        <text x="54" y="245" text-anchor="end" style="font-size: 15px" font-weight="700">z</text>
        <text x="548" y="185" style="font-size: 15px" font-weight="700">f</text>
        <text x="322" y="126" style="font-size: 13px" font-weight="700">q</text>

        <!-- forward values (above the edges) -->
        <g class="fval" style="font-size: 13px">
          <text x="130" y="62">{{ num(v.x) }}</text>
          <text x="130" y="128">{{ num(v.y) }}</text>
          <text x="200" y="213">{{ num(v.z) }}</text>
          <text v-if="step >= 1" x="330" y="108">{{ num(q) }}</text>
          <text v-if="step >= 2" x="470" y="170">{{ num(f) }}</text>
        </g>
        <!-- gradients (below the edges) -->
        <g class="gval" style="font-size: 13px">
          <text v-if="step >= 3" x="470" y="202">1</text>
          <text v-if="step >= 4" x="300" y="158">{{ num(v.z) }}</text>
          <text v-if="step >= 4" x="230" y="238">{{ num(q) }}</text>
          <text v-if="step >= 5" x="150" y="94">{{ num(v.z) }}</text>
          <text v-if="step >= 5" x="150" y="156">{{ num(v.z) }}</text>
        </g>

        <g style="font-size: 11px">
          <rect x="430" y="18" width="12" height="12" class="lg-f" /><text x="448" y="28">{{ t('순전파 값', 'forward value') }}</text>
          <rect x="430" y="38" width="12" height="12" class="lg-g" /><text x="448" y="48">{{ t('역전파 기울기 ∂f/∂(·)', 'backward gradient ∂f/∂(·)') }}</text>
        </g>
      </svg>
    </div>

    <div class="pg-note"><b>{{ label }}</b></div>
    <div class="pg-math"><div v-for="(l, i) in mathLines" :key="i">{{ l }}</div></div>
  </div>
</template>

<style scoped>
.edge line {
  stroke: var(--vp-c-text-3);
  stroke-width: 1.6;
}
.edge.fwd line {
  stroke: var(--pg-pos);
  stroke-width: 3;
  stroke-dasharray: 7 5;
  animation: cg-f 0.6s linear infinite;
}
.edge.bwd line {
  stroke: var(--pg-grad);
  stroke-width: 3;
  stroke-dasharray: 7 5;
  animation: cg-b 0.6s linear infinite;
}
@keyframes cg-f {
  to { stroke-dashoffset: -12; }
}
@keyframes cg-b {
  to { stroke-dashoffset: 12; }
}
.cg-head {
  fill: var(--vp-c-text-2);
}
.opnode {
  fill: var(--vp-c-bg);
  stroke: var(--vp-c-text-3);
  stroke-width: 1.5;
}
.opnode.on {
  stroke: var(--pg-accent);
  stroke-width: 3;
  fill: color-mix(in srgb, var(--pg-accent) 18%, var(--vp-c-bg));
}
.pg svg .fval text { fill: var(--pg-pos); font-weight: 700; }
.pg svg .gval text { fill: var(--pg-grad); font-weight: 700; }
.lg-f { fill: var(--pg-pos); }
.lg-g { fill: var(--pg-grad); }
</style>
