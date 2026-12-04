<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// 18 students: hours of study per week, hours of sleep per night, 1 = passed.
const DATA = [[8.2, 8.3, 1], [9.2, 5.7, 1], [7.0, 7.6, 1], [6.3, 8.5, 1], [8.0, 5.0, 1], [9.1, 7.6, 1], [4.9, 7.1, 1], [2.8, 5.4, 1], [6.3, 6.8, 1],
  [0.7, 5.1, 0], [2.0, 7.1, 0], [2.8, 7.9, 0], [0.7, 8.2, 0], [3.7, 5.3, 0], [2.1, 4.5, 0], [5.4, 4.2, 0], [7.1, 6.0, 0], [4.1, 6.6, 0]]
const PRESETS = [[7.5, 6.0], [3.0, 6.0], [5.0, 6.0]]
const k = ref(1), query = ref(PRESETS[0]), regions = ref(true)
const d2 = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
function nearest(train, q, kk) { return train.map((p, i) => ({ p, i, d: d2(p, q) })).sort((a, b) => a.d - b.d || a.i - b.i).slice(0, kk) }
function classify(train, q, kk) { const s = nearest(train, q, kk).reduce((a, n) => a + n.p[2], 0); return 2 * s > kk ? 1 : 0 }
const near = computed(() => nearest(DATA, query.value, k.value))
const votes = computed(() => near.value.reduce((a, n) => a + n.p[2], 0))
const pred = computed(() => (2 * votes.value > k.value ? 1 : 0))
const loo = kk => DATA.reduce((e, p, i) => e + (classify(DATA.filter((_, j) => j !== i), p, kk) !== p[2] ? 1 : 0), 0)
const KS = [1, 3, 5, 7, 9, 11, 13, 15, 17]
const looAll = KS.map(kk => ({ k: kk, e: loo(kk) }))
const bestK = looAll.reduce((a, b) => (b.e < a.e ? b : a)).k
const X0 = 34, Y0 = 10, W = 390, H = 240
const px = x => X0 + (x / 10) * W, py = y => Y0 + (1 - (y - 4) / 5) * H
const NX = 40, NY = 24
const cells = computed(() => {
  const out = []
  for (let a = 0; a < NX; a++) for (let b = 0; b < NY; b++) {
    const x = ((a + 0.5) / NX) * 10, y = 4 + ((b + 0.5) / NY) * 5
    out.push({ x: px((a / NX) * 10), y: py(4 + ((b + 1) / NY) * 5), c: classify(DATA, [x, y], k.value) })
  }
  return out
})
const cw = W / NX, ch = H / NY
function pick(ev) {
  const r = ev.currentTarget.getBoundingClientRect()
  const sx = ((ev.clientX - r.left) / r.width) * 440, sy = ((ev.clientY - r.top) / r.height) * 290
  const x = Math.min(10, Math.max(0, ((sx - X0) / W) * 10)), y = Math.min(9, Math.max(4, 4 + (1 - (sy - Y0) / H) * 5))
  query.value = [Math.round(x * 10) / 10, Math.round(y * 10) / 10]
}
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290" style="cursor: crosshair;" @click="pick">
      <g v-if="regions">
        <rect v-for="(c, i) in cells" :key="i" :x="c.x" :y="c.y" :width="cw + 0.3" :height="ch + 0.3" :style="{ fill: c.c ? '#4ba08f' : '#e2913b', fillOpacity: 0.22 }" />
      </g>
      <rect :x="X0" :y="Y0" :width="W" :height="H" style="fill: none; stroke: currentColor; stroke-opacity: 0.4;" />
      <text v-for="x in [0, 2, 4, 6, 8, 10]" :key="'x' + x" :x="px(x)" :y="Y0 + H + 13" text-anchor="middle" class="pg-tick">{{ x }}</text>
      <text v-for="y in [4, 5, 6, 7, 8, 9]" :key="'y' + y" :x="X0 - 6" :y="py(y) + 3.5" text-anchor="end" class="pg-tick">{{ y }}</text>
      <text :x="X0 + W" :y="Y0 + H + 27" text-anchor="end" class="pg-tick">{{ t('hours of study per week', '주당 공부 시간') }}</text>
      <text :x="X0 + 6" :y="Y0 + 13" class="pg-tick">{{ t('hours of sleep', '수면 시간') }}</text>
      <line v-for="n in near" :key="'l' + n.i" :x1="px(query[0])" :y1="py(query[1])" :x2="px(n.p[0])" :y2="py(n.p[1])" style="stroke: #5c60a8; stroke-width: 1.4;" />
      <g v-for="(p, i) in DATA" :key="'p' + i">
        <circle v-if="p[2]" :cx="px(p[0])" :cy="py(p[1])" r="5" style="fill: #4ba08f; stroke: #ffffff; stroke-width: 1;" />
        <rect v-else :x="px(p[0]) - 4.5" :y="py(p[1]) - 4.5" width="9" height="9" style="fill: #e2913b; stroke: #ffffff; stroke-width: 1;" />
      </g>
      <path :d="`M${px(query[0]) - 6} ${py(query[1])} h12 M${px(query[0])} ${py(query[1]) - 6} v12`" style="stroke: #c2410c; stroke-width: 2.6;" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>k <b>{{ k }}</b></label><input v-model.number="k" type="range" min="1" max="17" step="2" /></div>
      <div class="pg-btns">
        <button v-for="(q, i) in PRESETS" :key="i" :class="{ ghost: query[0] !== q[0] || query[1] !== q[1] }" @click="query = q">({{ q[0].toFixed(1) }}, {{ q[1].toFixed(1) }})</button>
      </div>
      <div class="pg-btns">
        <button :class="{ ghost: !regions }" @click="regions = !regions">{{ t('Decision regions', '결정 영역') }}</button>
      </div>
      <div class="pg-legend"><span><i style="border-color: #4ba08f;"></i>{{ t('passed (circle)', '통과 (원)') }}</span><span><i style="border-color: #e2913b;"></i>{{ t('failed (square)', '실패 (네모)') }}</span><span><i style="border-color: #c2410c;"></i>{{ t('new student', '새 학생') }}</span></div>
      <div class="pg-out">
        <div><span>{{ t('New student', '새 학생') }}</span><b>({{ query[0].toFixed(1) }}, {{ query[1].toFixed(1) }})</b></div>
        <div><span>{{ t('Votes (pass : fail)', '투표 (통과 : 실패)') }}</span><b>{{ votes }} : {{ k - votes }}</b></div>
        <div><span>{{ t('Prediction', '예측') }}</span><b>{{ pred ? t('pass', '통과') : t('fail', '실패') }}</b></div>
        <div><span>{{ t('Leave-one-out errors', '하나 빼기 교차 검증 오류') }}</span><b>{{ looAll[(k - 1) / 2].e }} / 18</b></div>
        <div><span>{{ t('Best k', '가장 좋은 k') }}</span><b>{{ bestK }}</b></div>
      </div>
      <div class="pg-note">{{ t('Click anywhere in the plot to place a new student. The lines go to the k nearest neighbors, and they vote. With k = 1 every training point, even an unusual one, owns a region around itself. Raise k: the regions become smoother and the details disappear. With k = 17 the map is cut in two halves that have little to do with the nearby points.', '그림의 아무 곳이나 눌러 새 학생을 놓으세요. 선은 가장 가까운 k명의 이웃으로 이어지고, 이웃들이 투표합니다. k = 1이면 모든 훈련 점이, 특이한 점까지도, 자기 주변의 영역을 차지합니다. k를 올리면 영역이 매끄러워지고 세부가 사라집니다. k = 17이면 지도가 가까운 점들과는 거의 무관한 두 부분으로 나뉩니다.') }}</div>
    </div>
  </div>
</template>
