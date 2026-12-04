<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Scores of 20 applicants in each group and whether they are really qualified (1) or not (0).
const GROUPS = {
  A: [[75, 1], [70, 1], [57, 1], [80, 1], [73, 1], [74, 1], [72, 1], [88, 1], [81, 1], [84, 1], [67, 1], [65, 1], [38, 0], [47, 0], [20, 0], [69, 0], [52, 0], [51, 0], [60, 0], [46, 0]],
  B: [[64, 1], [70, 1], [43, 1], [82, 1], [63, 1], [68, 1], [49, 1], [54, 1], [61, 0], [35, 0], [36, 0], [47, 0], [58, 0], [20, 0], [59, 0], [44, 0], [52, 0], [29, 0], [45, 0], [60, 0]],
}
const tA = ref(60), tB = ref(60)
function stats(g, th) {
  const sel = g.filter(p => p[0] >= th), pos = g.filter(p => p[1]).length, neg = g.length - pos
  const tp = sel.filter(p => p[1]).length, fp = sel.length - tp
  return { sel: sel.length / g.length, tpr: tp / pos, fpr: fp / neg, prec: sel.length ? tp / sel.length : NaN, correct: tp + neg - fp }
}
const sA = computed(() => stats(GROUPS.A, tA.value)), sB = computed(() => stats(GROUPS.B, tB.value))
const acc = computed(() => (sA.value.correct + sB.value.correct) / 40)
const pct = v => (isNaN(v) ? '–' : Math.round(v * 100) + '%')
const X0 = 30, W = 390
const px = s => X0 + ((s - 15) / 85) * W
const rows = { A: 62, B: 172 }
const dots = computed(() => {
  const out = []
  for (const k of ['A', 'B']) {
    const used = {}
    GROUPS[k].slice().sort((a, b) => a[0] - b[0]).forEach(p => { const b = Math.round(p[0] / 3); used[b] = (used[b] || 0) + 1; out.push({ k, x: px(p[0]), y: rows[k] + 26 - (used[b] - 1) * 13, q: p[1] }) })
  }
  return out
})
const PRESETS = [['one threshold', '문턱 하나', 60, 60], ['equal selection rate', '같은 선발률', 60, 46], ['equal opportunity', '기회 균등', 60, 48]]
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <g v-for="k in ['A', 'B']" :key="k">
        <text :x="X0" :y="rows[k] - 34" style="font-size: 12px; font-weight: 700; fill: currentColor;">{{ t('Group', '집단') }} {{ k }}</text>
        <rect :x="px(k === 'A' ? tA : tB)" :y="rows[k] - 26" :width="X0 + W - px(k === 'A' ? tA : tB)" height="66" style="fill: #5c60a8; fill-opacity: 0.12;" />
        <path :d="`M${X0} ${rows[k] + 40} H${X0 + W}`" class="pg-axis" />
        <path :d="`M${px(k === 'A' ? tA : tB)} ${rows[k] - 30} V${rows[k] + 44}`" style="stroke: #c2410c; stroke-width: 2;" />
        <text :x="px(k === 'A' ? tA : tB) + 4" :y="rows[k] - 20" style="font-size: 10.5px; font-weight: 700; fill: #c2410c;">{{ t('selected', '선발') }} →</text>
        <text v-for="s in [20, 40, 60, 80, 100]" :key="s" :x="px(s)" :y="rows[k] + 54" text-anchor="middle" class="pg-tick">{{ s }}</text>
      </g>
      <g v-for="(d, i) in dots" :key="i">
        <circle v-if="d.q" :cx="d.x" :cy="d.y" r="5" style="fill: #4ba08f; stroke: #ffffff; stroke-width: 1;" />
        <rect v-else :x="d.x - 4.5" :y="d.y - 4.5" width="9" height="9" style="fill: #e2913b; stroke: #ffffff; stroke-width: 1;" />
      </g>
      <text :x="X0 + W" y="282" text-anchor="end" class="pg-tick">{{ t('score given by the model', '모델이 준 점수') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Threshold for group A', '집단 A의 문턱') }} <b>{{ tA }}</b></label><input v-model.number="tA" type="range" min="30" max="90" step="2" /></div>
      <div class="pg-row"><label>{{ t('Threshold for group B', '집단 B의 문턱') }} <b>{{ tB }}</b></label><input v-model.number="tB" type="range" min="30" max="90" step="2" /></div>
      <div class="pg-btns">
        <button v-for="p in PRESETS" :key="p[0]" :class="{ ghost: tA !== p[2] || tB !== p[3] }" @click="tA = p[2]; tB = p[3]">{{ t(p[0], p[1]) }}</button>
      </div>
      <div class="pg-legend"><span><i style="border-color: #4ba08f;"></i>{{ t('qualified (circle)', '자격 있음 (원)') }}</span><span><i style="border-color: #e2913b;"></i>{{ t('not qualified (square)', '자격 없음 (네모)') }}</span></div>
      <div class="pg-out">
        <div><span>{{ t('Selected (A, B)', '선발률 (A, B)') }}</span><b>{{ pct(sA.sel) }}, {{ pct(sB.sel) }}</b></div>
        <div><span>{{ t('Qualified who are selected', '자격 있는 사람 중 선발') }}</span><b>{{ pct(sA.tpr) }}, {{ pct(sB.tpr) }}</b></div>
        <div><span>{{ t('Unqualified who are selected', '자격 없는 사람 중 선발') }}</span><b>{{ pct(sA.fpr) }}, {{ pct(sB.fpr) }}</b></div>
        <div><span>{{ t('Selected who are qualified', '선발된 사람 중 자격 있음') }}</span><b>{{ pct(sA.prec) }}, {{ pct(sB.prec) }}</b></div>
        <div><span>{{ t('Correct decisions overall', '전체 중 올바른 결정') }}</span><b>{{ pct(acc) }}</b></div>
      </div>
      <div class="pg-note">{{ t('Everyone at or above the threshold is selected. In group B, equally qualified people get lower scores. Lower the threshold for B: the gap for the qualified closes, but more unqualified applicants of B are selected. Try to make all four lines equal for both groups.', '문턱 이상인 사람을 모두 선발합니다. 집단 B에서는 자격이 같은 사람도 점수가 더 낮습니다. B의 문턱을 내려 보세요. 자격 있는 사람의 차이는 줄지만 B에서 자격 없는 지원자가 더 많이 선발됩니다. 네 줄을 두 집단에서 모두 같게 만들어 보세요.') }}</div>
    </div>
  </div>
</template>
