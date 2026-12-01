<script setup lang="ts">
// A K×K window slides over a 2-D input: convolution (mode="conv") or pooling (mode="pool").
import { computed, ref, watch } from 'vue'
import { usePlayer, num, par } from '../playground/usePlayer'

const props = defineProps<{ lang?: string; mode?: 'conv' | 'pool' }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)
const isConv = computed(() => props.mode !== 'pool')

// ---------- input image ----------
const N = ref(isConv.value ? 6 : 4)
const preset = ref(isConv.value ? 'vedge' : 'lecture')
const LECTURE = [[1, 3, 2, 4], [5, 6, 1, 2], [7, 8, 3, 0], [1, 2, 4, 9]]
// deterministic pseudo-random so that server render and first client render agree
let seed = 7
const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648)

function makeImage(kind: string, n: number): number[][] {
  const g = (f: (i: number, j: number) => number) =>
    Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => f(i, j)))
  const h = Math.floor(n / 2)
  switch (kind) {
    case 'lecture': return n === 4 ? LECTURE.map((r) => [...r]) : g(() => Math.floor(rnd() * 10))
    case 'vedge': return g((_, j) => (j < h ? 1 : 0))
    case 'hedge': return g((i) => (i < h ? 1 : 0))
    case 'diag': return g((i, j) => (i === j ? 1 : 0))
    case 'cross': return g((i, j) => (i === h || j === h ? 1 : 0))
    case 'zeros': return g(() => 0)
    default: return g(() => Math.floor(rnd() * 10))
  }
}
const img = ref<number[][]>(makeImage(preset.value, N.value))
function applyPreset() {
  img.value = makeImage(preset.value, N.value)
}
watch([N, preset], applyPreset)
function bump(i: number, j: number) {
  img.value[i][j] = (img.value[i][j] + 1) % 10
}

// ---------- kernel / window ----------
const K = ref(isConv.value ? 3 : 2)
const P = ref(0)
const S = ref(isConv.value ? 1 : 2)
const op = ref<'max' | 'avg'>('max')
const kPreset = ref('vedge')
const KERNELS: Record<string, number[][]> = {
  vedge: [[1, 0, -1], [1, 0, -1], [1, 0, -1]],
  hedge: [[1, 1, 1], [0, 0, 0], [-1, -1, -1]],
  box: [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
  sharpen: [[0, -1, 0], [-1, 5, -1], [0, -1, 0]],
  identity: [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
}
const kernel = ref<number[][]>(KERNELS.vedge.map((r) => [...r]))
function applyKernel() {
  if (K.value === 3) kernel.value = (KERNELS[kPreset.value] ?? KERNELS.vedge).map((r) => [...r])
  else kernel.value = [[1, -1], [1, -1]]
}
watch([K, kPreset], () => isConv.value && applyKernel())

const kv = (a: number, b: number) => Number(kernel.value[a]?.[b]) || 0

// ---------- computation ----------
const pad = computed(() => (isConv.value ? P.value : 0))
const NP = computed(() => N.value + 2 * pad.value)
const padded = computed(() =>
  Array.from({ length: NP.value }, (_, i) =>
    Array.from({ length: NP.value }, (_, j) => {
      const r = i - pad.value, c = j - pad.value
      return r >= 0 && r < N.value && c >= 0 && c < N.value ? img.value[r][c] : 0
    }),
  ),
)
const isPadCell = (i: number, j: number) =>
  i < pad.value || j < pad.value || i >= pad.value + N.value || j >= pad.value + N.value
const M = computed(() => Math.max(0, Math.floor((NP.value - K.value) / S.value) + 1))

function windowVals(r: number, c: number) {
  const out: number[][] = []
  for (let a = 0; a < K.value; a++) {
    out.push([])
    for (let b = 0; b < K.value; b++) out[a].push(padded.value[r * S.value + a][c * S.value + b])
  }
  return out
}
function compute(r: number, c: number) {
  const w = windowVals(r, c)
  if (isConv.value) return w.reduce((s, row, a) => s + row.reduce((q, v, b) => q + v * kv(a, b), 0), 0)
  const flat = w.flat()
  return op.value === 'max' ? Math.max(...flat) : flat.reduce((s, v) => s + v, 0) / flat.length
}
const out = computed(() =>
  Array.from({ length: M.value }, (_, r) => Array.from({ length: M.value }, (_, c) => compute(r, c))),
)
const outMax = computed(() => Math.max(1e-9, ...out.value.flat().map(Math.abs)))

const { step, playing, next, prev, reset, toggle } = usePlayer(() => M.value * M.value, 550)
watch([img, kernel, K, P, S, op, N], reset, { deep: true })

const cur = computed(() => step.value - 1)
const cr = computed(() => (cur.value < 0 ? -1 : Math.floor(cur.value / M.value)))
const cc = computed(() => (cur.value < 0 ? -1 : cur.value % M.value))
const inWin = (i: number, j: number) =>
  cur.value >= 0 &&
  i >= cr.value * S.value && i < cr.value * S.value + K.value &&
  j >= cc.value * S.value && j < cc.value * S.value + K.value
const isArgmax = (i: number, j: number) =>
  !isConv.value && op.value === 'max' && inWin(i, j) && padded.value[i][j] === out.value[cr.value][cc.value]

const outStyle = (v: number, r: number, c: number) => {
  const shown = r * M.value + c <= cur.value
  if (!shown) return {}
  const a = Math.round((Math.abs(v) / outMax.value) * 55)
  const col = v >= 0 ? 'var(--pg-pos)' : 'var(--pg-neg)'
  return { background: `color-mix(in srgb, ${col} ${a}%, var(--vp-c-bg))` }
}

const mathLines = computed(() => {
  if (cur.value < 0)
    return [t('▶ 를 눌러 창(window)을 한 칸씩 움직여 보세요.', 'Press ▶ to move the window one step at a time.')]
  const w = windowVals(cr.value, cc.value)
  const v = out.value[cr.value][cc.value]
  const head = `y[${cr.value}, ${cc.value}]`
  if (isConv.value) {
    const rows = w.map((row, a) => row.map((x, b) => `${par(x)}·${par(kv(a, b))}`).join(' + '))
    return [`${head} =`, ...rows.map((r, i) => `   ${i ? '+ ' : '  '}${r}`), `   = ${num(v)}`]
  }
  const flat = w.flat().map((x) => num(x)).join(', ')
  return op.value === 'max'
    ? [`${head} = max{ ${flat} } = ${num(v)}`]
    : [`${head} = (${w.flat().map((x) => num(x)).join(' + ')}) / ${K.value * K.value} = ${num(v)}`]
})
</script>

<template>
  <div class="pg">
    <div class="pg-title">
      {{ isConv ? t('2차원 합성곱', '2-D convolution') : t('풀링', 'Pooling') }}
    </div>

    <div class="pg-controls">
      <label>{{ t('입력 크기', 'Input size') }}
        <select v-model.number="N"><option v-for="n in [4, 5, 6, 7, 8]" :key="n" :value="n">{{ n }}×{{ n }}</option></select>
      </label>
      <label>{{ t('입력 패턴', 'Input pattern') }}
        <select v-model="preset">
          <option v-if="!isConv" value="lecture">{{ t('강의 예제 (4×4)', 'Lecture example (4×4)') }}</option>
          <option value="vedge">{{ t('세로 경계', 'Vertical edge') }}</option>
          <option value="hedge">{{ t('가로 경계', 'Horizontal edge') }}</option>
          <option value="diag">{{ t('대각선', 'Diagonal') }}</option>
          <option value="cross">{{ t('십자', 'Cross') }}</option>
          <option value="random">{{ t('무작위 (0–9)', 'Random (0–9)') }}</option>
          <option value="zeros">{{ t('모두 0 (직접 그리기)', 'All zeros (draw your own)') }}</option>
        </select>
      </label>
      <button v-if="preset === 'random'" class="pg-btn" @click="applyPreset">{{ t('다시 뽑기', 'Re-roll') }}</button>
    </div>

    <div class="pg-controls">
      <template v-if="isConv">
        <label>{{ t('커널 크기 K', 'Kernel size K') }}
          <select v-model.number="K"><option :value="2">2</option><option :value="3">3</option></select>
        </label>
        <label v-if="K === 3">{{ t('커널', 'Kernel') }}
          <select v-model="kPreset">
            <option value="vedge">{{ t('세로 경계 검출', 'Vertical-edge detector') }}</option>
            <option value="hedge">{{ t('가로 경계 검출', 'Horizontal-edge detector') }}</option>
            <option value="box">{{ t('합(박스)', 'Box sum') }}</option>
            <option value="sharpen">{{ t('선명화', 'Sharpen') }}</option>
            <option value="identity">{{ t('항등', 'Identity') }}</option>
          </select>
        </label>
        <label>{{ t('패딩 P', 'Padding P') }}
          <select v-model.number="P"><option v-for="p in [0, 1, 2]" :key="p" :value="p">{{ p }}</option></select>
        </label>
      </template>
      <template v-else>
        <label>{{ t('연산', 'Operation') }}
          <select v-model="op">
            <option value="max">{{ t('최대 풀링', 'Max pooling') }}</option>
            <option value="avg">{{ t('평균 풀링', 'Average pooling') }}</option>
          </select>
        </label>
        <label>{{ t('창 크기 K', 'Window size K') }}
          <select v-model.number="K"><option :value="2">2</option><option :value="3">3</option></select>
        </label>
      </template>
      <label>{{ t('보폭 S', 'Stride S') }}
        <select v-model.number="S"><option v-for="s in [1, 2, 3]" :key="s" :value="s">{{ s }}</option></select>
      </label>
    </div>

    <div class="pg-controls">
      <button class="pg-btn" :disabled="step === 0" @click="prev">◀</button>
      <button class="pg-btn primary" :disabled="M === 0" @click="toggle">{{ playing ? '❚❚' : '▶ ' + t('재생', 'Play') }}</button>
      <button class="pg-btn" :disabled="step >= M * M" @click="next">▶</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
      <button class="pg-btn" :disabled="M === 0" @click="step = M * M">{{ t('끝까지', 'Finish') }}</button>
      <span class="pg-note">
        {{ t('출력 크기', 'Output size') }} = ⌊({{ N }} + 2·{{ pad }} − {{ K }}) / {{ S }}⌋ + 1 = <b>{{ M }}</b>
        &nbsp;→ <b>{{ M }}×{{ M }}</b>
      </span>
    </div>

    <div class="pg-scroll">
      <div class="board">
        <div>
          <div class="pg-caption">{{ t('입력', 'Input') }} {{ NP }}×{{ NP }}{{ pad ? t(' (패딩 포함)', ' (with padding)') : '' }}</div>
          <div class="pg-grid" :style="{ gridTemplateColumns: `repeat(${NP}, 38px)` }">
            <template v-for="(row, i) in padded" :key="i">
              <div
                v-for="(v, j) in row" :key="j" class="pg-cell"
                :class="{ pad: isPadCell(i, j), win: inWin(i, j), cur: isArgmax(i, j), editable: !isPadCell(i, j) }"
                @click="!isPadCell(i, j) && bump(i - pad, j - pad)"
              >{{ num(v) }}</div>
            </template>
          </div>
        </div>

        <div v-if="isConv">
          <div class="pg-caption">{{ t('커널', 'Kernel') }} {{ K }}×{{ K }}</div>
          <div class="pg-grid" :style="{ gridTemplateColumns: `repeat(${K}, 44px)` }">
            <template v-for="(row, a) in kernel" :key="a">
              <input v-for="(_, b) in row" :key="b" v-model.number="kernel[a][b]" class="kcell" type="number" step="1" />
            </template>
          </div>
        </div>

        <div>
          <div class="pg-caption">{{ t('출력', 'Output') }} {{ M }}×{{ M }}</div>
          <div class="pg-grid" :style="{ gridTemplateColumns: `repeat(${Math.max(1, M)}, 38px)` }">
            <template v-for="(row, r) in out" :key="r">
              <div
                v-for="(v, c) in row" :key="c" class="pg-cell"
                :class="{ cur: r === cr && c === cc, empty: r * M + c > cur }"
                :style="outStyle(v, r, c)"
              >{{ num(v, 2) }}</div>
            </template>
          </div>
        </div>
      </div>
    </div>

    <div class="pg-math"><div v-for="(l, i) in mathLines" :key="i">{{ l }}</div></div>
    <div class="pg-note">
      {{ t('입력 칸을 누르면 값이 1씩 커집니다 (9 다음은 0).', 'Click an input cell to add 1 (wraps from 9 to 0).') }}
      <template v-if="isConv">{{ t(' 커널 값은 직접 고쳐 쓸 수 있습니다.', ' Kernel entries can be typed in directly.') }}</template>
    </div>
  </div>
</template>

<style scoped>
.board {
  display: flex;
  flex-wrap: wrap;
  gap: 14px 22px;
  align-items: flex-start;
}
.kcell {
  width: 44px;
  height: 38px;
  text-align: center;
  border: 1px solid var(--pg-accent);
  border-radius: 5px;
  background: color-mix(in srgb, var(--pg-accent) 12%, var(--vp-c-bg));
  color: var(--vp-c-text-1);
  font-family: var(--vp-font-family-mono);
  font-size: 13px;
  box-sizing: border-box;
  padding: 0;
}
</style>
