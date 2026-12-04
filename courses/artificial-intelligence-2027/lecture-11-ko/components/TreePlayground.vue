<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const ATTR = [['Hours', '공부 시간'], ['Attended', '출석'], ['Slept', '숙면'], ['Coffee', '커피']]
const VAL = { high: '많음', med: '보통', low: '적음', yes: '예', no: '아니오' }
const BASE = [['high', 'yes', 'yes', 'no', 1], ['high', 'no', 'yes', 'yes', 1], ['high', 'yes', 'no', 'yes', 1], ['high', 'no', 'no', 'no', 1], ['med', 'yes', 'yes', 'yes', 1], ['med', 'yes', 'no', 'no', 1],
  ['med', 'no', 'yes', 'no', 0], ['med', 'no', 'no', 'yes', 0], ['low', 'yes', 'yes', 'no', 0], ['low', 'no', 'yes', 'yes', 0], ['low', 'yes', 'no', 'yes', 0], ['low', 'no', 'no', 'no', 0]]
const noise = ref(false)
const DATA = computed(() => BASE.map((r, i) => (noise.value && i === 8 ? [...r.slice(0, 4), 1] : r)))
const ORDER = { 0: ['low', 'med', 'high'], 1: ['no', 'yes'], 2: ['no', 'yes'], 3: ['no', 'yes'] }
const B = q => (q <= 0 || q >= 1 ? 0 : -(q * Math.log2(q) + (1 - q) * Math.log2(1 - q)))
const pos = idx => idx.filter(i => DATA.value[i][4] === 1).length
const ent = idx => (idx.length ? B(pos(idx) / idx.length) : 0)
const gain = (idx, a) => ent(idx) - ORDER[a].reduce((s, v) => { const sub = idx.filter(i => DATA.value[i][a] === v); return s + (sub.length / idx.length) * ent(sub) }, 0)
// The tree is stored as a list of splits: a path (string) -> the attribute tested there.
const splits = ref({})
function build(idx, path, used, parentMajority) {
  const p = pos(idx), n = idx.length - p
  const majority = idx.length ? (p >= n ? 1 : 0) : parentMajority
  const node = { path, idx, p, n, majority, used, attr: null, children: [] }
  if (path in splits.value && idx.length) {
    node.attr = splits.value[path]
    node.children = ORDER[node.attr].map(v => ({ value: v, node: build(idx.filter(i => DATA.value[i][node.attr] === v), path + '/' + node.attr + '=' + v, [...used, node.attr], majority) }))
  }
  return node
}
const root = computed(() => build(DATA.value.map((_, i) => i), 'root', [], 1))
const flat = computed(() => { const out = []; const walk = (n, d) => { out.push({ n, d }); n.children.forEach(c => walk(c.node, d + 1)) }; walk(root.value, 0); return out })
const open = computed(() => { const f = flat.value.find(x => x.n.attr === null && x.n.p > 0 && x.n.n > 0 && x.n.used.length < 4); return f ? f.n : null })
const choices = computed(() => (open.value ? [0, 1, 2, 3].filter(a => !open.value.used.includes(a)).map(a => ({ a, g: gain(open.value.idx, a) })) : []))
function split(a) { if (open.value) splits.value = { ...splits.value, [open.value.path]: a } }
function best() { if (choices.value.length) split(choices.value.reduce((x, y) => (y.g > x.g + 1e-12 ? y : x)).a) }
function all() { for (let i = 0; i < 20 && open.value; i++) best() }
function reset() { splits.value = {} }
function toggleNoise() { noise.value = !noise.value; splits.value = {} }
const stats = computed(() => {
  const leaves = flat.value.filter(x => x.n.attr === null)
  const correct = leaves.reduce((s, x) => s + (x.n.majority === 1 ? x.n.p : x.n.n), 0)
  return { tests: flat.value.length - leaves.length, leaves: leaves.length, depth: Math.max(...flat.value.map(x => x.d)), acc: correct / 12 }
})
// Layout: leaves are spread evenly, and parents are centered above their children.
const layout = computed(() => {
  let k = 0; const nodes = [], edges = []
  const leaves = flat.value.filter(x => x.n.attr === null).length
  const stepX = 420 / Math.max(leaves, 1), stepY = Math.min(70, 230 / Math.max(stats.value.depth, 1))
  const place = (n, d) => {
    let x
    if (n.attr === null) { x = 10 + stepX * (k + 0.5); k++ } else { const xs = n.children.map(c => place(c.node, d + 1)); x = (xs[0] + xs[xs.length - 1]) / 2; n.children.forEach((c, i) => edges.push({ x1: x, y1: 30 + d * stepY, x2: xs[i], y2: 30 + (d + 1) * stepY, label: t(c.value, VAL[c.value]) })) }
    nodes.push({ n, x, y: 30 + d * stepY }); return x
  }
  place(root.value, 0); return { nodes, edges }
})
const label = n => (n.attr !== null ? t(ATTR[n.attr][0], ATTR[n.attr][1]) + '?' : `${n.p} : ${n.n}`)
const fill = n => (n.attr !== null ? '#eef2ff' : n.idx.length === 0 ? '#f3f4f6' : n.n === 0 ? '#ecfdf5' : n.p === 0 ? '#fef2f2' : '#fde68a')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <g v-for="(e, i) in layout.edges" :key="'e' + i">
        <path :d="`M${e.x1} ${e.y1 + 12} L${e.x2} ${e.y2 - 12}`" style="stroke: #6b7280; stroke-width: 1.3; fill: none;" />
        <text :x="(e.x1 + e.x2) / 2 + 3" :y="(e.y1 + e.y2) / 2 + 3" style="font-size: 9.5px; fill: #6b7280;">{{ e.label }}</text>
      </g>
      <g v-for="(d, i) in layout.nodes" :key="'n' + i">
        <rect :x="d.x - 30" :y="d.y - 12" width="60" height="24" :rx="d.n.attr !== null ? 5 : 12" :style="{ fill: fill(d.n), stroke: open && d.n.path === open.path ? '#c2410c' : '#6b7280', strokeWidth: open && d.n.path === open.path ? 3 : 1.2 }" />
        <text :x="d.x" :y="d.y + 4" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #374151;">{{ label(d.n) }}</text>
      </g>
      <text x="10" y="284" class="pg-tick">{{ t('leaf label: pass : fail', '잎의 표시: 통과 : 실패') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="c in choices" :key="c.a" @click="split(c.a)">{{ t(ATTR[c.a][0], ATTR[c.a][1]) }} {{ c.g.toFixed(3) }}</button>
        <span v-if="!open" style="opacity: 0.7;">{{ t('no impure leaf left', '섞인 잎이 남지 않음') }}</span>
      </div>
      <div class="pg-btns">
        <button class="alt" @click="best()">{{ t('Best split', '가장 좋은 분할') }}</button>
        <button class="alt" @click="all()">{{ t('Grow the whole tree', '트리 끝까지 키우기') }}</button>
        <button class="ghost" @click="reset()">{{ t('Reset', '초기화') }}</button>
        <button :class="{ ghost: !noise }" @click="toggleNoise()">{{ t('Wrong label for student 9', '9번 학생의 레이블 오류') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Examples at the marked leaf (pass : fail)', '표시된 잎의 예제 (통과 : 실패)') }}</span><b>{{ open ? open.p + ' : ' + open.n : '–' }}</b></div>
        <div><span>{{ t('Tests in the tree', '트리의 검사 수') }}</span><b>{{ stats.tests }}</b></div>
        <div><span>{{ t('Leaves', '잎의 수') }}</span><b>{{ stats.leaves }}</b></div>
        <div><span>{{ t('Depth', '깊이') }}</span><b>{{ stats.depth }}</b></div>
        <div><span>{{ t('Training accuracy', '훈련 정확도') }}</span><b>{{ (stats.acc * 100).toFixed(0) }}%</b></div>
      </div>
      <div class="pg-note">{{ t('Build the tree yourself. The leaf with the thick outline is still mixed, and each button splits it by one attribute: the number is the information gain for the examples at that leaf. Try the best split at every step, then reset and start with Coffee instead: how much larger does the tree become? Finally switch on the wrong label for student 9 and grow the whole tree again.', '트리를 직접 만들어 보세요. 테두리가 굵은 잎은 아직 섞여 있고, 버튼마다 속성 하나로 그 잎을 나눕니다. 버튼의 수는 그 잎의 예제에 대한 정보 이득입니다. 매 단계에서 가장 좋은 분할을 골라 보고, 초기화한 뒤 커피로 시작해 보세요. 트리가 얼마나 커지나요? 마지막으로 9번 학생의 레이블 오류를 켜고 트리를 다시 끝까지 키워 보세요.') }}</div>
    </div>
  </div>
</template>
