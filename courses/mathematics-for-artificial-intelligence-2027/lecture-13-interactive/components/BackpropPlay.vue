<script setup lang="ts">
// Forward pass, backpropagation and one gradient-descent update on the
// 2-2-1 network used in the lecture (sigmoid hidden units, linear output,
// squared-error loss  L = (y - a2)^2 / 2).
import { computed, reactive, ref } from 'vue'
import { usePlayer, fmt, num, par } from '../playground/usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const W0 = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6]
const B0 = [0.1, -0.2, 0.05]
const w = reactive([...W0])
const b = reactive([...B0])
const inp = reactive({ x0: 1.0, x1: 2.0, y: 1.0 })
const eta = ref(0.5)
const iter = ref(0)
const history = ref<number[]>([])

const sig = (v: number) => 1 / (1 + Math.exp(-v))
const F = computed(() => {
  const z0 = w[0] * inp.x0 + w[2] * inp.x1 + b[0]
  const a0 = sig(z0)
  const z1 = w[1] * inp.x0 + w[3] * inp.x1 + b[1]
  const a1 = sig(z1)
  const a2 = w[4] * a0 + w[5] * a1 + b[2]
  const L = 0.5 * (inp.y - a2) ** 2
  return { z0, a0, z1, a1, a2, L }
})
const G = computed(() => {
  const { a0, a1, a2 } = F.value
  const d2 = a2 - inp.y
  const da0 = d2 * w[4], dz0 = da0 * a0 * (1 - a0)
  const da1 = d2 * w[5], dz1 = da1 * a1 * (1 - a1)
  return {
    d2, da0, dz0, da1, dz1,
    gw: [dz0 * inp.x0, dz1 * inp.x0, dz0 * inp.x1, dz1 * inp.x1, d2 * a0, d2 * a1],
    gb: [dz0, dz1, d2],
  }
})

const LAST = 10
const { step, playing, next, prev, reset, toggle } = usePlayer(() => LAST, 1600)

function update() {
  if (!history.value.length) history.value.push(F.value.L)
  const g = G.value
  for (let i = 0; i < 6; i++) w[i] -= eta.value * g.gw[i]
  for (let j = 0; j < 3; j++) b[j] -= eta.value * g.gb[j]
  iter.value++
  history.value.push(F.value.L)
  if (history.value.length > 60) history.value.shift()
}
function applyUpdate() {
  update()
  reset()
}
function train10() {
  for (let k = 0; k < 10; k++) update()
  reset()
}
function restore() {
  W0.forEach((v, i) => (w[i] = v))
  B0.forEach((v, j) => (b[j] = v))
  iter.value = 0
  history.value = []
  reset()
}

// which gradient labels are already known at the current step
const wKnown = (i: number) => step.value >= ({ 4: 6, 5: 6, 0: 8, 2: 8, 1: 10, 3: 10 } as Record<number, number>)[i]
const bKnown = (j: number) => step.value >= [8, 10, 6][j]
// edge highlight: 'f' forward, 'b' backward, '' none
const edgeState = (i: number) => {
  const s = step.value
  if ((s === 1 && (i === 0 || i === 2)) || (s === 2 && (i === 1 || i === 3)) || (s === 3 && i >= 4)) return 'f'
  if ((s === 6 && i >= 4) || (s === 8 && (i === 0 || i === 2)) || (s === 10 && (i === 1 || i === 3))) return 'b'
  if ((s === 7 && i === 4) || (s === 9 && i === 5)) return 'b'
  return ''
}
const nodeOn = (n: string) => {
  const s = step.value
  return (
    (n === 'a0' && (s === 1 || s === 7 || s === 8)) ||
    (n === 'a1' && (s === 2 || s === 9 || s === 10)) ||
    (n === 'a2' && (s === 3 || s === 4 || s === 5 || s === 6))
  )
}

const P = { x0: [70, 80], x1: [70, 210], a0: [285, 80], a1: [285, 210], a2: [490, 145] }
const EDGES = [
  { i: 0, from: 'x0', to: 'a0', lx: 178, ly: 76 },
  { i: 1, from: 'x0', to: 'a1', lx: 145, ly: 117 },
  { i: 2, from: 'x1', to: 'a0', lx: 145, ly: 169 },
  { i: 3, from: 'x1', to: 'a1', lx: 178, ly: 206 },
  { i: 4, from: 'a0', to: 'a2', lx: 387, ly: 109 },
  { i: 5, from: 'a1', to: 'a2', lx: 387, ly: 175 },
] as const

const title = computed(() => [
  t('준비: ▶ 를 눌러 순전파부터 한 단계씩 따라가 보세요.', 'Ready: press ▶ and follow the forward pass step by step.'),
  t('순전파 ①  은닉 노드 0', 'Forward ①  hidden node 0'),
  t('순전파 ②  은닉 노드 1', 'Forward ②  hidden node 1'),
  t('순전파 ③  출력 노드 (활성화 함수 없음)', 'Forward ③  output node (no activation)'),
  t('순전파 ④  손실 계산', 'Forward ④  the loss'),
  t('역전파 ①  손실을 출력으로 미분', 'Backward ①  differentiate the loss w.r.t. the output'),
  t('역전파 ②  출력층 매개변수의 기울기', 'Backward ②  gradients of the output-layer parameters'),
  t('역전파 ③  은닉 노드 0 으로 기울기 전달 (σ′ = a(1−a))', 'Backward ③  pass the gradient to hidden node 0 (σ′ = a(1−a))'),
  t('역전파 ④  w₀, w₂, b₀ 의 기울기', 'Backward ④  gradients of w₀, w₂, b₀'),
  t('역전파 ⑤  은닉 노드 1 로 기울기 전달', 'Backward ⑤  pass the gradient to hidden node 1'),
  t('역전파 ⑥  w₁, w₃, b₁ 의 기울기 — 이제 9개 기울기를 모두 구했다.', 'Backward ⑥  gradients of w₁, w₃, b₁ — all nine gradients are now known.'),
][step.value])

const lines = computed(() => {
  const f = F.value, g = G.value, s = step.value
  const x0 = inp.x0, x1 = inp.x1
  const p = (v: number) => par(parseFloat(v.toFixed(4)), 4)
  const r = (v: number) => fmt(v, 4)
  switch (s) {
    case 0: return [`x₀ = ${num(x0)},  x₁ = ${num(x1)},  y = ${num(inp.y)}`]
    case 1: return [
      `z₀ = w₀x₀ + w₂x₁ + b₀ = ${p(w[0])}·${p(x0)} + ${p(w[2])}·${p(x1)} + ${p(b[0])} = ${r(f.z0)}`,
      `a₀ = σ(z₀) = ${r(f.a0)}`]
    case 2: return [
      `z₁ = w₁x₀ + w₃x₁ + b₁ = ${p(w[1])}·${p(x0)} + ${p(w[3])}·${p(x1)} + ${p(b[1])} = ${r(f.z1)}`,
      `a₁ = σ(z₁) = ${r(f.a1)}`]
    case 3: return [`a₂ = w₄a₀ + w₅a₁ + b₂ = ${p(w[4])}·${p(f.a0)} + ${p(w[5])}·${p(f.a1)} + ${p(b[2])} = ${r(f.a2)}`]
    case 4: return [`L = ½(y − a₂)² = ½(${num(inp.y)} − ${r(f.a2)})² = ${fmt(f.L, 6)}`]
    case 5: return [`∂L/∂a₂ = −(y − a₂) = a₂ − y = ${r(f.a2)} − ${num(inp.y)} = ${r(g.d2)}`]
    case 6: return [
      `∂L/∂w₄ = (∂L/∂a₂)·a₀ = ${p(g.d2)}·${p(f.a0)} = ${r(g.gw[4])}`,
      `∂L/∂w₅ = (∂L/∂a₂)·a₁ = ${p(g.d2)}·${p(f.a1)} = ${r(g.gw[5])}`,
      `∂L/∂b₂ = (∂L/∂a₂)·1  = ${r(g.gb[2])}`]
    case 7: return [
      `∂L/∂a₀ = (∂L/∂a₂)·w₄ = ${p(g.d2)}·${p(w[4])} = ${r(g.da0)}`,
      `∂L/∂z₀ = (∂L/∂a₀)·a₀(1−a₀) = ${p(g.da0)}·${p(f.a0)}·${p(1 - f.a0)} = ${r(g.dz0)}`]
    case 8: return [
      `∂L/∂w₀ = (∂L/∂z₀)·x₀ = ${p(g.dz0)}·${p(x0)} = ${r(g.gw[0])}`,
      `∂L/∂w₂ = (∂L/∂z₀)·x₁ = ${p(g.dz0)}·${p(x1)} = ${r(g.gw[2])}`,
      `∂L/∂b₀ = (∂L/∂z₀)·1  = ${r(g.gb[0])}`]
    case 9: return [
      `∂L/∂a₁ = (∂L/∂a₂)·w₅ = ${p(g.d2)}·${p(w[5])} = ${r(g.da1)}`,
      `∂L/∂z₁ = (∂L/∂a₁)·a₁(1−a₁) = ${p(g.da1)}·${p(f.a1)}·${p(1 - f.a1)} = ${r(g.dz1)}`]
    default: return [
      `∂L/∂w₁ = (∂L/∂z₁)·x₀ = ${p(g.dz1)}·${p(x0)} = ${r(g.gw[1])}`,
      `∂L/∂w₃ = (∂L/∂z₁)·x₁ = ${p(g.dz1)}·${p(x1)} = ${r(g.gw[3])}`,
      `∂L/∂b₁ = (∂L/∂z₁)·1  = ${r(g.gb[1])}`]
  }
})

const spark = computed(() => {
  const h = history.value
  if (h.length < 2) return ''
  const mx = Math.max(...h, 1e-12)
  return h.map((v, i) => `${(i / (h.length - 1)) * 196 + 2},${46 - (v / mx) * 42}`).join(' ')
})
</script>

<template>
  <div class="pg pg-bp">
    <div class="pg-title">{{ t('2-2-1 신경망의 순전파 · 역전파 · 갱신', 'Forward, backward and update on the 2-2-1 network') }}</div>

    <div class="pg-controls">
      <label>x₀ <input v-model.number="inp.x0" type="range" min="-2" max="2" step="0.1" /><span class="pg-val">{{ fmt(inp.x0, 1) }}</span></label>
      <label>x₁ <input v-model.number="inp.x1" type="range" min="-2" max="2" step="0.1" /><span class="pg-val">{{ fmt(inp.x1, 1) }}</span></label>
      <label>{{ t('정답 y', 'target y') }} <input v-model.number="inp.y" type="range" min="-2" max="2" step="0.1" /><span class="pg-val">{{ fmt(inp.y, 1) }}</span></label>
    </div>
    <div class="pg-controls">
      <button class="pg-btn" :disabled="step === 0" @click="prev">◀</button>
      <button class="pg-btn primary" @click="toggle">{{ playing ? '❚❚' : '▶ ' + t('재생', 'Play') }}</button>
      <button class="pg-btn" :disabled="step === LAST" @click="next">▶</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
      <span class="pg-note">{{ t('단계', 'Stage') }} {{ step }} / {{ LAST }}</span>
    </div>

    <div class="pg-scroll">
      <svg viewBox="0 0 600 290" width="600">
        <g v-for="e in EDGES" :key="e.i">
          <line
            :x1="P[e.from][0] + 26" :y1="P[e.from][1]" :x2="P[e.to][0] - 26" :y2="P[e.to][1]"
            class="edge" :class="edgeState(e.i)"
          />
          <text :x="e.lx" :y="e.ly" text-anchor="middle" style="font-size: 11px" class="halo">w{{ e.i }}={{ fmt(w[e.i], 3) }}</text>
          <text v-if="wKnown(e.i)" :x="e.lx" :y="e.ly + 13" text-anchor="middle" style="font-size: 11px" class="grad halo">∂={{ fmt(G.gw[e.i], 4) }}</text>
        </g>

        <g v-for="n in (['x0', 'x1'] as const)" :key="n">
          <circle :cx="P[n][0]" :cy="P[n][1]" r="26" class="node" :class="{ on: step === 0 }" />
          <text :x="P[n][0]" :y="P[n][1] + 4" text-anchor="middle" style="font-size: 12px">{{ fmt(inp[n], 2) }}</text>
          <text :x="P[n][0]" :y="P[n][1] - 32" text-anchor="middle" style="font-size: 11px">{{ n === 'x0' ? 'x₀' : 'x₁' }}</text>
        </g>
        <g v-for="(n, j) in (['a0', 'a1'] as const)" :key="n">
          <circle :cx="P[n][0]" :cy="P[n][1]" r="26" class="node" :class="{ on: nodeOn(n) }" />
          <text v-if="step >= j + 1" :x="P[n][0]" :y="P[n][1] + 4" text-anchor="middle" style="font-size: 12px">{{ fmt(F[n], 3) }}</text>
          <text :x="P[n][0]" :y="P[n][1] - 32" text-anchor="middle" style="font-size: 11px">{{ j ? 'a₁ = σ(z₁)' : 'a₀ = σ(z₀)' }}</text>
          <text :x="P[n][0]" :y="P[n][1] + 42" text-anchor="middle" style="font-size: 11px">b{{ j }}={{ fmt(b[j], 3) }}</text>
          <text v-if="bKnown(j)" :x="P[n][0]" :y="P[n][1] + 55" text-anchor="middle" style="font-size: 11px" class="grad">∂={{ fmt(G.gb[j], 4) }}</text>
        </g>
        <g>
          <circle :cx="P.a2[0]" :cy="P.a2[1]" r="26" class="node" :class="{ on: nodeOn('a2') }" />
          <text v-if="step >= 3" :x="P.a2[0]" :y="P.a2[1] + 4" text-anchor="middle" style="font-size: 12px">{{ fmt(F.a2, 3) }}</text>
          <text :x="P.a2[0]" :y="P.a2[1] - 32" text-anchor="middle" style="font-size: 11px">a₂</text>
          <text :x="P.a2[0]" :y="P.a2[1] + 42" text-anchor="middle" style="font-size: 11px">b2={{ fmt(b[2], 3) }}</text>
          <text v-if="bKnown(2)" :x="P.a2[0]" :y="P.a2[1] + 55" text-anchor="middle" style="font-size: 11px" class="grad">∂={{ fmt(G.gb[2], 4) }}</text>
          <text v-if="step >= 4" :x="P.a2[0] + 36" :y="P.a2[1] - 4" style="font-size: 12px" font-weight="700">L =</text>
          <text v-if="step >= 4" :x="P.a2[0] + 36" :y="P.a2[1] + 12" style="font-size: 12px" font-weight="700">{{ fmt(F.L, 5) }}</text>
        </g>
      </svg>
    </div>

    <div class="pg-note"><b>{{ title }}</b></div>
    <div class="pg-math"><div v-for="(l, i) in lines" :key="i">{{ l }}</div></div>

    <div class="pg-controls" style="margin-top: 10px">
      <label>{{ t('학습률 η', 'Learning rate η') }}
        <input v-model.number="eta" type="range" min="0.05" max="2" step="0.05" /><span class="pg-val">{{ fmt(eta, 2) }}</span>
      </label>
      <button class="pg-btn primary" :disabled="step !== LAST" @click="applyUpdate">θ ← θ − η∇L</button>
      <button class="pg-btn" @click="train10">{{ t('갱신 ×10', 'Update ×10') }}</button>
      <button class="pg-btn" @click="restore">{{ t('초기 매개변수로', 'Restore initial parameters') }}</button>
    </div>
    <div class="pg-controls">
      <span>{{ t('갱신 횟수', 'Updates') }}: <b>{{ iter }}</b></span>
      <span>{{ t('현재 손실', 'Current loss') }} L = <b>{{ fmt(F.L, 6) }}</b></span>
      <svg v-if="history.length > 1" viewBox="0 0 200 50" width="200" class="spark">
        <polyline :points="spark" />
      </svg>
    </div>
    <div class="pg-note">
      {{ t('역전파를 끝까지(10단계) 진행하면 갱신 버튼이 켜집니다. 갈색 숫자 ∂ 는 해당 매개변수에 대한 손실의 기울기입니다.',
           'The update button unlocks after the last backward step (stage 10). The brown ∂ numbers are the loss gradients for each parameter.') }}
    </div>
  </div>
</template>

<style scoped>
.node {
  fill: var(--vp-c-bg);
  stroke: var(--vp-c-text-3);
  stroke-width: 1.5;
}
.node.on {
  stroke: var(--pg-accent);
  stroke-width: 3;
  fill: color-mix(in srgb, var(--pg-accent) 18%, var(--vp-c-bg));
}
.edge {
  stroke: var(--vp-c-text-3);
  stroke-width: 1.5;
  opacity: 0.6;
}
.edge.f {
  stroke: var(--pg-pos);
  stroke-width: 3;
  opacity: 1;
  stroke-dasharray: 7 5;
  animation: bp-f 0.6s linear infinite;
}
.edge.b {
  stroke: var(--pg-grad);
  stroke-width: 3;
  opacity: 1;
  stroke-dasharray: 7 5;
  animation: bp-b 0.6s linear infinite;
}
@keyframes bp-f {
  to { stroke-dashoffset: -12; }
}
@keyframes bp-b {
  to { stroke-dashoffset: 12; }
}
.pg svg text.halo {
  paint-order: stroke;
  stroke: var(--vp-c-bg-soft);
  stroke-width: 5px;
  stroke-linejoin: round;
}
.pg svg text.grad {
  fill: var(--pg-grad);
  font-weight: 700;
}
.spark {
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
}
.spark polyline {
  fill: none;
  stroke: var(--pg-accent);
  stroke-width: 2;
}
</style>
