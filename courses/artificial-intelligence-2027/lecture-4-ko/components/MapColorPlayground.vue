<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Simplified map of Korea: eight provinces and Jeju. Two regions are connected when they share a border.
const R = [
  { id: 'GG', ko: '경기', x: 150, y: 46 }, { id: 'GW', ko: '강원', x: 300, y: 40 }, { id: 'CB', ko: '충북', x: 226, y: 108 },
  { id: 'CN', ko: '충남', x: 110, y: 132 }, { id: 'GB', ko: '경북', x: 340, y: 138 }, { id: 'JB', ko: '전북', x: 170, y: 196 },
  { id: 'GN', ko: '경남', x: 318, y: 226 }, { id: 'JN', ko: '전남', x: 130, y: 250 }, { id: 'JJ', ko: '제주', x: 384, y: 266 },
]
const E = 'GG-GW GG-CB GG-CN GW-CB GW-GB CB-CN CB-GB CB-JB CN-JB GB-JB GB-GN GN-JB GN-JN JB-JN'.split(' ').map(e => e.split('-'))
const NB = {}; R.forEach(r => { NB[r.id] = [] }); E.forEach(([a, b]) => { NB[a].push(b); NB[b].push(a) })
const pos = {}; R.forEach(r => { pos[r.id] = r })
const COLORS = ['#c2410c', '#4ba08f', '#5c60a8', '#e2b93b']
const k = ref(3), propagate = ref(true)
const blank = () => { const a = {}; R.forEach(r => { a[r.id] = -1 }); return a }
const assign = ref(blank())
function click(id) { const a = { ...assign.value }; a[id] = a[id] + 1 >= k.value ? -1 : a[id] + 1; assign.value = a }
function setK(n) { k.value = n; assign.value = blank() }
// Domains after the assignments, and after AC-3 when propagation is on.
const domains = computed(() => {
  const d = {}
  R.forEach(r => { d[r.id] = assign.value[r.id] >= 0 ? [assign.value[r.id]] : Array.from({ length: k.value }, (_, i) => i) })
  if (!propagate.value) return d
  const queue = []
  R.forEach(r => NB[r.id].forEach(n => queue.push([r.id, n])))
  while (queue.length) {
    const [x, y] = queue.shift()
    const keep = d[x].filter(vx => d[y].some(vy => vy !== vx))
    if (keep.length < d[x].length) { d[x] = keep; if (!keep.length) break; NB[x].forEach(z => { if (z !== y) queue.push([z, x]) }) }
  }
  return d
})
const conflict = e => assign.value[e[0]] >= 0 && assign.value[e[0]] === assign.value[e[1]]
const nAssigned = computed(() => R.filter(r => assign.value[r.id] >= 0).length)
const status = computed(() => {
  if (E.some(conflict)) return t('two neighbors have the same color', '이웃한 두 지역의 색이 같음')
  if (R.some(r => !domains.value[r.id].length)) return t('a domain is empty: no solution from here', '빈 정의역 발생: 여기서는 해가 없음')
  if (nAssigned.value === R.length) return t('solved', '해를 찾음')
  return t('consistent so far', '지금까지 일관됨')
})
const bad = computed(() => E.some(conflict) || R.some(r => !domains.value[r.id].length))
const remaining = computed(() => R.reduce((s, r) => s + (assign.value[r.id] >= 0 ? 0 : domains.value[r.id].length), 0))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path v-for="(e, i) in E" :key="'e' + i" :d="`M${pos[e[0]].x} ${pos[e[0]].y} L${pos[e[1]].x} ${pos[e[1]].y}`" :style="{ stroke: conflict(e) ? '#dc2626' : '#9aa0a6', strokeWidth: conflict(e) ? 3.5 : 1.6, fill: 'none' }" />
      <g v-for="r in R" :key="r.id" style="cursor: pointer;" @click="click(r.id)">
        <circle :cx="r.x" :cy="r.y" r="21" :style="{ fill: assign[r.id] >= 0 ? COLORS[assign[r.id]] : '#f3f4f6', stroke: domains[r.id].length ? '#6b7280' : '#dc2626', strokeWidth: domains[r.id].length ? 1.5 : 4 }" />
        <text :x="r.x" :y="r.y + 4.5" text-anchor="middle" :style="{ fontSize: '12px', fontWeight: 700, fill: assign[r.id] >= 0 ? '#ffffff' : '#374151', pointerEvents: 'none' }">{{ t(r.id, r.ko) }}</text>
        <g v-if="assign[r.id] < 0" :transform="`translate(${r.x - (domains[r.id].length - 1) * 5.5}, ${r.y + 30})`">
          <circle v-for="(c, i) in domains[r.id]" :key="i" :cx="i * 11" cy="0" r="4.2" :style="{ fill: COLORS[c] }" />
        </g>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: k !== 3 }" @click="setK(3)">{{ t('3 colors', '3색') }}</button>
        <button :class="{ ghost: k !== 4 }" @click="setK(4)">{{ t('4 colors', '4색') }}</button>
      </div>
      <div class="pg-btns">
        <button :class="{ ghost: !propagate }" class="alt" @click="propagate = true">{{ t('AC-3 on', 'AC-3 켜기') }}</button>
        <button :class="{ ghost: propagate }" class="alt" @click="propagate = false">{{ t('AC-3 off', 'AC-3 끄기') }}</button>
        <button class="ghost" @click="assign = blank()">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Assigned variables', '값이 배정된 변수') }}</span><b>{{ nAssigned }} / 9</b></div>
        <div><span>{{ t('Values left in the other domains', '나머지 정의역에 남은 값의 수') }}</span><b>{{ remaining }}</b></div>
        <div><span>{{ t('Status', '상태') }}</span><b :style="{ color: bad ? '#dc2626' : '#4ba08f' }">{{ status }}</b></div>
      </div>
      <div class="pg-note">{{ t('Click a region to give it a color (click again for the next color). The small dots are the values left in its domain. With AC-3 on, every assignment is propagated through the constraint graph. Try 3 colors: after CB and GG get different colors, AC-3 already finds an empty domain. With 4 colors a solution exists.', '지역을 클릭하면 색을 배정합니다(다시 클릭하면 다음 색). 작은 점은 그 지역의 정의역에 남은 값입니다. AC-3를 켜면 배정할 때마다 제약 그래프를 따라 전파됩니다. 3색으로 해 보세요. 충북과 경기에 서로 다른 색을 주면 AC-3가 곧바로 빈 정의역을 찾아냅니다. 4색이면 해가 존재합니다.') }}</div>
    </div>
  </div>
</template>
