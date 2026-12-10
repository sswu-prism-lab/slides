<script setup lang="ts">
// AI융합개론 W3 · McCulloch–Pitts style threshold neuron with two binary inputs.
// Output is 1 when w1*x1 + w2*x2 >= theta, otherwise 0.
import { computed, reactive, ref } from 'vue'
import { num, par } from './usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const x = reactive([1, 0])
const w = reactive([1, 1])
const theta = ref(2)

const fire = (a: number, b: number) => (w[0] * a + w[1] * b >= theta.value ? 1 : 0)
const sum = computed(() => w[0] * x[0] + w[1] * x[1])
const y = computed(() => fire(x[0], x[1]))

const rows = [
  [0, 0],
  [0, 1],
  [1, 0],
  [1, 1],
]
const table = computed(() => rows.map(([a, b]) => fire(a, b)))

// Outputs for inputs (0,0), (0,1), (1,0), (1,1).
const names: Record<string, [string, string]> = {
  '0000': ['항상 0 (절대 발화하지 않음)', 'always 0 (never fires)'],
  '0001': ['AND', 'AND'],
  '0010': ['x₁ AND (NOT x₂)', 'x₁ AND (NOT x₂)'],
  '0011': ['x₁ 그대로', 'copy of x₁'],
  '0100': ['(NOT x₁) AND x₂', '(NOT x₁) AND x₂'],
  '0101': ['x₂ 그대로', 'copy of x₂'],
  '0111': ['OR', 'OR'],
  '1000': ['NOR', 'NOR'],
  '1010': ['NOT x₂', 'NOT x₂'],
  '1011': ['x₁ OR (NOT x₂)', 'x₁ OR (NOT x₂)'],
  '1100': ['NOT x₁', 'NOT x₁'],
  '1101': ['(NOT x₁) OR x₂', '(NOT x₁) OR x₂'],
  '1110': ['NAND', 'NAND'],
  '1111': ['항상 1 (항상 발화)', 'always 1 (always fires)'],
}
const gate = computed(() => {
  const n = names[table.value.join('')]
  return n ? t(n[0], n[1]) : '?'
})

function preset(w1: number, w2: number, th: number) {
  w[0] = w1
  w[1] = w2
  theta.value = th
}
const lineW = (v: number) => 1.5 + Math.abs(v) * 1.5
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('문턱값 뉴런으로 논리 게이트 만들기', 'Building logic gates with a threshold neuron') }}</div>

    <div class="pg-controls">
      <label>
        x₁
        <button class="pg-btn" :class="{ primary: x[0] === 1 }" @click="x[0] = 1 - x[0]">{{ x[0] }}</button>
      </label>
      <label>
        x₂
        <button class="pg-btn" :class="{ primary: x[1] === 1 }" @click="x[1] = 1 - x[1]">{{ x[1] }}</button>
      </label>
      <label>
        w₁
        <input v-model.number="w[0]" type="range" min="-2" max="2" step="0.5" />
        <span class="pg-val">{{ num(w[0]) }}</span>
      </label>
      <label>
        w₂
        <input v-model.number="w[1]" type="range" min="-2" max="2" step="0.5" />
        <span class="pg-val">{{ num(w[1]) }}</span>
      </label>
      <label>
        {{ t('문턱값', 'threshold') }} θ
        <input v-model.number="theta" type="range" min="-2" max="3" step="0.5" />
        <span class="pg-val">{{ num(theta) }}</span>
      </label>
    </div>

    <div class="pg-controls">
      <span>{{ t('미리 맞춘 값', 'Presets') }}:</span>
      <button class="pg-btn" @click="preset(1, 1, 2)">AND</button>
      <button class="pg-btn" @click="preset(1, 1, 1)">OR</button>
      <button class="pg-btn" @click="preset(-1, 0, 0)">NOT x₁</button>
      <button class="pg-btn" @click="preset(-1, -1, -1)">NAND</button>
    </div>

    <div class="pg-scroll">
      <svg viewBox="0 0 460 170" class="mcp-svg" role="img"
           :aria-label="t('입력 두 개가 가중치를 거쳐 뉴런으로 들어가고 출력이 나오는 그림', 'Two inputs pass through weights into a neuron that produces an output')">
        <line x1="70" y1="45" x2="215" y2="85" :stroke-width="lineW(w[0])" :class="['edge', w[0] < 0 ? 'neg' : 'pos', { off: x[0] === 0 || w[0] === 0 }]" />
        <line x1="70" y1="125" x2="215" y2="85" :stroke-width="lineW(w[1])" :class="['edge', w[1] < 0 ? 'neg' : 'pos', { off: x[1] === 0 || w[1] === 0 }]" />
        <line x1="255" y1="85" x2="380" y2="85" stroke-width="3" :class="['edge', 'out', { off: y === 0 }]" />

        <circle cx="50" cy="45" r="20" :class="['node', { on: x[0] === 1 }]" />
        <text x="50" y="50" text-anchor="middle" class="val">{{ x[0] }}</text>
        <text x="50" y="16" text-anchor="middle" class="lab">x₁</text>

        <circle cx="50" cy="125" r="20" :class="['node', { on: x[1] === 1 }]" />
        <text x="50" y="130" text-anchor="middle" class="val">{{ x[1] }}</text>
        <text x="50" y="162" text-anchor="middle" class="lab">x₂</text>

        <text x="135" y="52" text-anchor="middle" class="lab">w₁ = {{ num(w[0]) }}</text>
        <text x="135" y="130" text-anchor="middle" class="lab">w₂ = {{ num(w[1]) }}</text>

        <circle cx="235" cy="85" r="30" :class="['node', 'soma', { on: y === 1 }]" />
        <text x="235" y="82" text-anchor="middle" class="lab">Σ = {{ num(sum) }}</text>
        <text x="235" y="98" text-anchor="middle" class="lab">θ = {{ num(theta) }}</text>

        <circle cx="405" cy="85" r="22" :class="['node', { on: y === 1 }]" />
        <text x="405" y="91" text-anchor="middle" class="val">{{ y }}</text>
        <text x="405" y="50" text-anchor="middle" class="lab">y</text>
      </svg>
    </div>

    <div class="pg-math">
      <div>Σ = w₁·x₁ + w₂·x₂ = {{ par(w[0]) }}·{{ x[0] }} + {{ par(w[1]) }}·{{ x[1] }} = {{ num(sum) }}</div>
      <div>
        {{ num(sum) }} {{ y === 1 ? '≥' : '<' }} θ = {{ num(theta) }} → y = {{ y }}
        ({{ y === 1 ? t('발화', 'fires') : t('침묵', 'silent') }})
      </div>
    </div>

    <table class="tt">
      <thead>
        <tr>
          <th>x₁</th>
          <th>x₂</th>
          <th>Σ</th>
          <th>y</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(r, k) in rows" :key="k" :class="{ cur: r[0] === x[0] && r[1] === x[1] }">
          <td>{{ r[0] }}</td>
          <td>{{ r[1] }}</td>
          <td>{{ num(w[0] * r[0] + w[1] * r[1]) }}</td>
          <td class="yy" :class="{ on: table[k] === 1 }">{{ table[k] }}</td>
        </tr>
      </tbody>
    </table>

    <div class="pg-note">
      {{ t('지금 이 뉴런이 계산하는 것', 'This neuron currently computes') }}: <b>{{ gate }}</b>
    </div>
    <div class="pg-note">
      {{ t('어떤 값을 골라도 XOR(입력이 서로 다를 때만 1)은 나오지 않습니다. 이유는 예제 3-3에서 확인합니다.',
           'No setting produces XOR (1 only when the inputs differ). Exercise 3-3 shows why.') }}
    </div>
  </div>
</template>

<style scoped>
.mcp-svg {
  width: 100%;
  max-width: 460px;
  min-width: 300px;
  display: block;
  margin: 4px auto;
}
.edge { stroke: var(--vp-c-text-3); }
.edge.pos { stroke: var(--pg-pos); }
.edge.neg { stroke: var(--pg-neg); }
.edge.out { stroke: var(--pg-accent); }
.edge.off { stroke: var(--vp-c-divider); }
.node {
  fill: var(--vp-c-bg);
  stroke: var(--vp-c-text-3);
  stroke-width: 2;
}
.node.on {
  fill: var(--pg-accent);
  stroke: var(--pg-accent);
}
.node.soma { stroke-width: 3; }
.val {
  font-size: 16px;
  font-weight: 700;
  fill: var(--vp-c-text-1);
  font-family: var(--vp-font-family-mono);
}
.lab {
  font-size: 12px;
  fill: var(--vp-c-text-1);
  font-family: var(--vp-font-family-mono);
}
.tt {
  display: table;
  margin: 8px 0;
  border-collapse: collapse;
  font-size: 13px;
  font-family: var(--vp-font-family-mono);
}
.tt th,
.tt td {
  border: none;
  border-bottom: 1px solid var(--vp-c-divider);
  padding: 3px 16px;
  text-align: center;
  background: transparent;
}
.tt tr {
  background: transparent;
  border: none;
}
.tt tr.cur td { font-weight: 700; background: var(--vp-c-bg); }
.yy.on { color: var(--pg-accent); font-weight: 700; }
</style>
