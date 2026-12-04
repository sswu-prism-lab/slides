<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const N = 8
const PATTERNS = {
  bar: (r, c) => (c === 3 || c === 4 ? 1 : 0),
  square: (r, c) => (r >= 2 && r <= 5 && c >= 2 && c <= 5 ? 1 : 0),
  diagonal: (r, c) => (Math.abs(r - c) <= 1 ? 1 : 0),
  half: (r, c) => (r >= 4 ? 1 : 0),
}
const KERNELS = {
  vertical: [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]],
  horizontal: [[-1, -1, -1], [0, 0, 0], [1, 1, 1]],
  blur: [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
  sharpen: [[0, -1, 0], [-1, 5, -1], [0, -1, 0]],
}
const PNAME = { bar: ['bar', '세로 막대'], square: ['square', '정사각형'], diagonal: ['diagonal', '대각선'], half: ['lower half', '아래 절반'] }
const KNAME = { vertical: ['vertical edge', '세로 경계'], horizontal: ['horizontal edge', '가로 경계'], blur: ['sum (blur)', '합 (흐리기)'], sharpen: ['sharpen', '선명하게'] }
const pattern = ref('square'), kernel = ref('vertical'), relu = ref(true)
const make = p => Array.from({ length: N }, (_, r) => Array.from({ length: N }, (_, c) => PATTERNS[p](r, c)))
const img = ref(make('square'))
function setPattern(p) { pattern.value = p; img.value = make(p) }
function toggle(r, c) { img.value[r][c] = 1 - img.value[r][c]; pattern.value = '' }
const K = computed(() => KERNELS[kernel.value])
const fmap = computed(() => Array.from({ length: N - 2 }, (_, r) => Array.from({ length: N - 2 }, (_, c) => {
  let s = 0; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) s += K.value[i][j] * img.value[r + i][c + j]
  return relu.value ? Math.max(0, s) : s
})))
const pooled = computed(() => Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => Math.max(fmap.value[2 * r][2 * c], fmap.value[2 * r][2 * c + 1], fmap.value[2 * r + 1][2 * c], fmap.value[2 * r + 1][2 * c + 1]))))
const flat = computed(() => fmap.value.flat())
const vmax = computed(() => Math.max(1, ...flat.value.map(Math.abs)))
const largest = computed(() => Math.max(...flat.value))
const active = computed(() => flat.value.filter(v => v > 0).length)
const total = computed(() => flat.value.reduce((a, b) => a + b, 0))
const color = v => (v >= 0 ? `rgba(75,160,143,${(0.08 + 0.85 * v / vmax.value).toFixed(3)})` : `rgba(226,145,59,${(0.08 + 0.85 * -v / vmax.value).toFixed(3)})`)
const A = 19, AX = 8, AY = 30, B = 21, BX = 188, BY = 30, P = 30, PX = 336, PY = 48
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <text :x="AX" :y="18" class="pg-tick">{{ t('input 8 × 8 (click a pixel)', '입력 8 × 8 (픽셀을 누르세요)') }}</text>
      <g v-for="(row, r) in img" :key="'i' + r">
        <rect v-for="(v, c) in row" :key="c" :data-px="r + '-' + c" :x="AX + c * A" :y="AY + r * A" :width="A" :height="A" :style="{ fill: v ? '#5c60a8' : 'transparent', stroke: 'currentColor', strokeOpacity: 0.35, cursor: 'pointer' }" @click="toggle(r, c)" />
      </g>
      <text :x="BX" :y="18" class="pg-tick">{{ t('feature map 6 × 6', '특징 맵 6 × 6') }}</text>
      <g v-for="(row, r) in fmap" :key="'f' + r">
        <g v-for="(v, c) in row" :key="c">
          <rect :x="BX + c * B" :y="BY + r * B" :width="B" :height="B" :style="{ fill: color(v), stroke: 'currentColor', strokeOpacity: 0.35 }" />
          <text :x="BX + c * B + B / 2" :y="BY + r * B + B / 2 + 3.5" text-anchor="middle" style="font-size: 9.5px; fill: currentColor;">{{ v }}</text>
        </g>
      </g>
      <text :x="PX" :y="36" class="pg-tick">{{ t('max pooling 3 × 3', '최대 풀링 3 × 3') }}</text>
      <g v-for="(row, r) in pooled" :key="'p' + r">
        <g v-for="(v, c) in row" :key="c">
          <rect :x="PX + c * P" :y="PY + r * P" :width="P" :height="P" :style="{ fill: color(v), stroke: 'currentColor', strokeOpacity: 0.35 }" />
          <text :x="PX + c * P + P / 2" :y="PY + r * P + P / 2 + 4" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">{{ v }}</text>
        </g>
      </g>
      <text :x="AX" :y="212" class="pg-tick">{{ t('kernel 3 × 3', '커널 3 × 3') }}</text>
      <g v-for="(row, r) in K" :key="'k' + r">
        <g v-for="(v, c) in row" :key="c">
          <rect :x="AX + c * 22" :y="220 + r * 22" width="22" height="22" :style="{ fill: color(v * vmax / 5), stroke: '#c2410c', strokeWidth: 1.2 }" />
          <text :x="AX + c * 22 + 11" :y="220 + r * 22 + 15" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: currentColor;">{{ v }}</text>
        </g>
      </g>
      <text x="88" y="250" class="pg-tick">{{ t('The same 9 weights are used at all 36 positions.', '같은 가중치 9개를 36개 위치 모두에 씁니다.') }}</text>
      <text x="88" y="266" class="pg-tick">{{ t('green: positive response, orange: negative', '초록: 양의 반응, 주황: 음의 반응') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="p in Object.keys(PATTERNS)" :key="p" :class="{ ghost: pattern !== p }" @click="setPattern(p)">{{ t(PNAME[p][0], PNAME[p][1]) }}</button>
      </div>
      <div class="pg-btns">
        <button v-for="k in Object.keys(KERNELS)" :key="k" :class="{ ghost: kernel !== k }" @click="kernel = k">{{ t(KNAME[k][0], KNAME[k][1]) }}</button>
      </div>
      <div class="pg-btns">
        <button :class="{ ghost: !relu }" @click="relu = !relu">ReLU</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Largest response', '가장 큰 반응') }}</span><b>{{ largest }}</b></div>
        <div><span>{{ t('Positions with a positive response', '반응이 양수인 위치') }}</span><b>{{ active }} / 36</b></div>
        <div><span>{{ t('Sum of the feature map', '특징 맵의 합') }}</span><b>{{ total }}</b></div>
        <div><span>{{ t('Weights in this layer', '이 층의 가중치') }}</span><b>9</b></div>
      </div>
      <div class="pg-note">{{ t('The kernel slides over the image, and each number of the feature map is the weighted sum of one 3 × 3 window. The vertical-edge kernel answers where the image gets brighter from left to right. Without ReLU it answers with a negative number where the image gets darker. Try the horizontal-edge kernel on the same image, and move a pattern by clicking pixels: the response moves with it. Max pooling keeps the largest value of each 2 × 2 block.', '커널이 이미지 위를 미끄러지고, 특징 맵의 각 수는 3 × 3 창 하나의 가중 합입니다. 세로 경계 커널은 이미지가 왼쪽에서 오른쪽으로 밝아지는 곳에서 반응합니다. ReLU를 끄면 어두워지는 곳에서는 음수로 반응합니다. 같은 이미지에 가로 경계 커널을 써 보고, 픽셀을 눌러 무늬를 옮겨 보세요. 반응도 함께 옮겨 갑니다. 최대 풀링은 2 × 2 블록마다 가장 큰 값을 남깁니다.') }}</div>
    </div>
  </div>
</template>
