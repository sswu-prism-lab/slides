<script setup>
import { ref, computed, watch } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Simplified map of Korea (the same constraint graph as in Week 4).
const R = [
  { id: 'GG', ko: '경기', x: 150, y: 46 }, { id: 'GW', ko: '강원', x: 300, y: 40 }, { id: 'CB', ko: '충북', x: 226, y: 108 },
  { id: 'CN', ko: '충남', x: 110, y: 132 }, { id: 'GB', ko: '경북', x: 340, y: 138 }, { id: 'JB', ko: '전북', x: 170, y: 196 },
  { id: 'GN', ko: '경남', x: 318, y: 226 }, { id: 'JN', ko: '전남', x: 130, y: 250 }, { id: 'JJ', ko: '제주', x: 384, y: 266 },
]
const V = R.map(r => r.id)
const E = 'GG-GW GG-CB GG-CN GW-CB GW-GB CB-CN CB-GB CB-JB CN-JB GB-JB GB-GN GN-JB GN-JN JB-JN'.split(' ').map(e => e.split('-'))
const NB = {}; V.forEach(v => { NB[v] = [] }); E.forEach(([a, b]) => { NB[a].push(b); NB[b].push(a) })
const pos = {}; R.forEach(r => { pos[r.id] = r })
const COLORS = ['#c2410c', '#4ba08f', '#5c60a8', '#e2b93b']
const k = ref(3), order = ref('north'), inf = ref('none'), step = ref(0)

// Run the whole backtracking search once and record a snapshot after every assignment and every backtrack.
const trace = computed(() => {
  const dom = {}; V.forEach(v => { dom[v] = Array.from({ length: k.value }, (_, i) => i) })
  const asg = {}; const snaps = []; let assigns = 0, backs = 0
  const snap = (kind, cur) => snaps.push({ kind, cur, asg: { ...asg }, dom: Object.fromEntries(V.map(v => [v, [...dom[v]]])), assigns, backs })
  snap('start', null)
  const select = () => {
    const un = V.filter(v => !(v in asg))
    if (order.value === 'north') return un[0]
    if (order.value === 'south') return un[un.length - 1]
    const key = v => [dom[v].length, -NB[v].filter(n => !(n in asg)).length, V.indexOf(v)]
    return un.reduce((a, b) => { const x = key(a), y = key(b); for (let i = 0; i < 3; i++) { if (x[i] !== y[i]) return x[i] < y[i] ? a : b } return a })
  }
  const infer = v => {
    const removed = []
    if (inf.value === 'none') return { removed, ok: true }
    const queue = NB[v].filter(n => !(n in asg)).map(n => [n, v])
    while (queue.length) {
      const [x, y] = queue.shift()
      const gone = dom[x].filter(vx => !dom[y].some(vy => vy !== vx))
      if (gone.length) {
        dom[x] = dom[x].filter(c => !gone.includes(c)); gone.forEach(g => removed.push([x, g]))
        if (!dom[x].length) return { removed, ok: false }
        if (inf.value === 'mac') NB[x].forEach(z => { if (z !== y && !(z in asg)) queue.push([z, x]) })
      }
    }
    return { removed, ok: true }
  }
  const bt = () => {
    if (Object.keys(asg).length === V.length) return true
    const v = select()
    for (const val of [...dom[v]]) {
      if (NB[v].some(n => asg[n] === val)) continue
      assigns++; asg[v] = val; const saved = dom[v]; dom[v] = [val]
      const { removed, ok } = infer(v)
      snap(ok ? 'assign' : 'wipeout', v)
      if (ok && bt()) return true
      removed.forEach(([x, g]) => { dom[x].push(g); dom[x].sort() })
      dom[v] = saved; delete asg[v]
    }
    backs++; snap('back', v)
    return false
  }
  const solved = bt()
  snap(solved ? 'solved' : 'failed', null)
  return { snaps, solved }
})
watch([k, order, inf], () => { step.value = 0 })
const last = computed(() => trace.value.snaps.length - 1)
const cur = computed(() => trace.value.snaps[Math.min(step.value, last.value)])
const status = computed(() => {
  const s = cur.value
  if (s.kind === 'start') return t('ready', '준비')
  if (s.kind === 'solved') return t('solution found', '해를 찾음')
  if (s.kind === 'failed') return t('no solution exists', '해가 없음을 확인')
  const name = t(s.cur, pos[s.cur].ko)
  if (s.kind === 'assign') return t(`assigned ${name}`, `${name}에 값을 배정`)
  if (s.kind === 'wipeout') return t(`${name}: a domain became empty`, `${name}: 빈 정의역 발생`)
  return t(`${name}: no value left, go back`, `${name}: 남은 값 없음, 되돌아감`)
})
const bad = computed(() => ['wipeout', 'back', 'failed'].includes(cur.value.kind))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path v-for="(e, i) in E" :key="'e' + i" :d="`M${pos[e[0]].x} ${pos[e[0]].y} L${pos[e[1]].x} ${pos[e[1]].y}`" style="stroke: #9aa0a6; stroke-width: 1.6; fill: none;" />
      <g v-for="r in R" :key="r.id">
        <circle :cx="r.x" :cy="r.y" r="21" :style="{ fill: r.id in cur.asg ? COLORS[cur.asg[r.id]] : '#f3f4f6', stroke: cur.cur === r.id ? (bad ? '#dc2626' : '#111827') : (cur.dom[r.id].length ? '#6b7280' : '#dc2626'), strokeWidth: cur.cur === r.id || !cur.dom[r.id].length ? 4 : 1.5 }" />
        <text :x="r.x" :y="r.y + 4.5" text-anchor="middle" :style="{ fontSize: '12px', fontWeight: 700, fill: r.id in cur.asg ? '#ffffff' : '#374151' }">{{ t(r.id, r.ko) }}</text>
        <g v-if="!(r.id in cur.asg)" :transform="`translate(${r.x - (cur.dom[r.id].length - 1) * 5.5}, ${r.y + 30})`">
          <circle v-for="(c, i) in cur.dom[r.id]" :key="i" :cx="i * 11" cy="0" r="4.2" :style="{ fill: COLORS[c] }" />
        </g>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: k !== 3 }" @click="k = 3">{{ t('3 colors', '3색') }}</button>
        <button :class="{ ghost: k !== 4 }" @click="k = 4">{{ t('4 colors', '4색') }}</button>
      </div>
      <div class="pg-btns">
        <button :class="{ ghost: order !== 'north' }" class="alt" @click="order = 'north'">{{ t('North first', '북쪽부터') }}</button>
        <button :class="{ ghost: order !== 'south' }" class="alt" @click="order = 'south'">{{ t('South first', '남쪽부터') }}</button>
        <button :class="{ ghost: order !== 'mrv' }" class="alt" @click="order = 'mrv'">{{ t('MRV + degree', 'MRV + 차수') }}</button>
      </div>
      <div class="pg-btns">
        <button :class="{ ghost: inf !== 'none' }" @click="inf = 'none'">{{ t('No inference', '추론 없음') }}</button>
        <button :class="{ ghost: inf !== 'fc' }" @click="inf = 'fc'">{{ t('Forward checking', '전방 점검') }}</button>
        <button :class="{ ghost: inf !== 'mac' }" @click="inf = 'mac'">MAC</button>
      </div>
      <div class="pg-btns">
        <button :disabled="step >= last" @click="step = Math.min(last, step + 1)">{{ t('Step', '한 단계') }}</button>
        <button @click="step = last">{{ t('Run to the end', '끝까지 실행') }}</button>
        <button class="ghost" @click="step = 0">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Step', '단계') }}</span><b>{{ Math.min(step, last) }} / {{ last }}</b></div>
        <div><span>{{ t('Assignments', '배정 횟수') }}</span><b>{{ cur.assigns }}</b></div>
        <div><span>{{ t('Backtracks', '되돌아간 횟수') }}</span><b>{{ cur.backs }}</b></div>
        <div><span>{{ t('Status', '상태') }}</span><b :style="{ color: bad ? '#dc2626' : '#4ba08f' }">{{ status }}</b></div>
      </div>
      <div class="pg-note">{{ t('Backtracking search on the map of Korea. The thick outline marks the variable of the current step, and the small dots are the values left in a domain. With 3 colors there is no solution, so the search must try everything: compare how many assignments each variable order and each kind of inference needs. With 4 colors every setting finds a solution without backtracking.', '한국 지도에서의 백트래킹 탐색입니다. 굵은 테두리는 현재 단계의 변수이고, 작은 점은 정의역에 남은 값입니다. 3색으로는 해가 없어서 탐색이 모든 경우를 확인해야 합니다. 변수 순서와 추론 방법에 따라 배정 횟수가 어떻게 달라지는지 비교해 보세요. 4색이면 어떤 설정에서도 되돌아감 없이 해를 찾습니다.') }}</div>
    </div>
  </div>
</template>
