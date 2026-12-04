<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Delivery domain: three rooms in a row, two packages, a robot that carries one package at a time.
const ROOMS = ['Lab', 'Hall', 'Office'], PK = ['P1', 'P2'], GOAL = { P1: 'Lab', P2: 'Office' }
const adjacent = (a, b) => Math.abs(ROOMS.indexOf(a) - ROOMS.indexOf(b)) === 1
const INIT = { at: 'Hall', P1: 'Office', P2: 'Lab', hold: '' }
const keyOf = s => [s.at, s.P1, s.P2, s.hold].join('|')
function actions(s) {
  const out = []
  ROOMS.forEach(r => { if (adjacent(s.at, r)) out.push({ name: `Move(${s.at}, ${r})`, next: { ...s, at: r } }) })
  PK.forEach(p => {
    if (s[p] === s.at && !s.hold) out.push({ name: `Pick(${p}, ${s.at})`, next: { ...s, [p]: '', hold: p } })
    if (s.hold === p) out.push({ name: `Drop(${p}, ${s.at})`, next: { ...s, [p]: s.at, hold: '' } })
  })
  return out
}
const done = s => PK.every(p => s[p] === GOAL[p])
const dist = (a, b) => Math.abs(ROOMS.indexOf(a) - ROOMS.indexOf(b))
const h0 = () => 0
const h1 = s => PK.filter(p => s[p] !== GOAL[p]).length
const h2 = s => PK.reduce((sum, p) => sum + (s[p] === GOAL[p] ? 0 : (s.hold === p ? 1 + dist(s.at, GOAL[p]) : 2 + dist(s[p], GOAL[p]))), 0)
// A* with a first-in-first-out tie break; with h = 0 it is breadth-first search.
function search(h) {
  let counter = 0, expanded = 0
  const open = [{ f: h(INIT), c: counter++, g: 0, s: INIT }]; const best = { [keyOf(INIT)]: 0 }
  while (open.length) {
    let i = 0; open.forEach((n, j) => { if (n.f < open[i].f || (n.f === open[i].f && n.c < open[i].c)) i = j })
    const n = open.splice(i, 1)[0]
    if (n.g > best[keyOf(n.s)]) continue
    expanded++
    if (done(n.s)) return { length: n.g, expanded }
    actions(n.s).forEach(a => { const k = keyOf(a.next); if (best[k] === undefined || n.g + 1 < best[k]) { best[k] = n.g + 1; open.push({ f: n.g + 1 + h(a.next), c: counter++, g: n.g + 1, s: a.next }) } })
  }
  return { length: -1, expanded }
}
function bfs() {
  const queue = [{ s: INIT, g: 0 }]; const seen = { [keyOf(INIT)]: true }; let expanded = 0
  while (queue.length) {
    const n = queue.shift(); expanded++
    if (done(n.s)) return { length: n.g, expanded }
    actions(n.s).forEach(a => { const k = keyOf(a.next); if (!seen[k]) { seen[k] = true; queue.push({ s: a.next, g: n.g + 1 }) } })
  }
}
const stats = { bfs: bfs(), a1: search(h1), a2: search(h2) }
const history = ref([INIT]), plan = ref([])
const cur = computed(() => history.value[history.value.length - 1])
function apply(a) { history.value = [...history.value, a.next]; plan.value = [...plan.value, a.name] }
function undo() { if (plan.value.length) { history.value = history.value.slice(0, -1); plan.value = plan.value.slice(0, -1) } }
function reset() { history.value = [INIT]; plan.value = [] }
const nGoals = computed(() => PK.filter(p => cur.value[p] === GOAL[p]).length)
const X = r => 12 + ROOMS.indexOf(r) * 142
const pkPos = p => (cur.value.hold === p ? { x: X(cur.value.at) + 62, y: 88 } : { x: X(cur.value[p]) + (p === 'P1' ? 14 : 68), y: 150 })
const COL = { P1: '#5c60a8', P2: '#4ba08f' }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 230">
      <g v-for="r in ROOMS" :key="r">
        <rect :x="X(r)" y="14" width="130" height="176" rx="8" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.3;" />
        <text :x="X(r) + 65" y="212" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: currentColor;">{{ r }}</text>
        <text :x="X(r) + 65" y="32" text-anchor="middle" class="pg-tick">{{ PK.filter(p => GOAL[p] === r).map(p => t('goal: ' + p, '목표: ' + p)).join('') }}</text>
      </g>
      <path d="M142 100 L154 100 M284 100 L296 100" style="stroke: #6b7280; stroke-width: 6; fill: none;" />
      <circle :cx="X(cur.at) + 36" :cy="100" r="20" style="fill: #c2410c;" />
      <text :x="X(cur.at) + 36" y="104" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #ffffff;">{{ t('Robot', '로봇') }}</text>
      <g v-for="p in PK" :key="p">
        <rect :x="pkPos(p).x" :y="pkPos(p).y" width="48" height="24" rx="5" :style="{ fill: COL[p], stroke: cur[p] === GOAL[p] ? '#111827' : 'none', strokeWidth: 3 }" />
        <text :x="pkPos(p).x + 24" :y="pkPos(p).y + 16.5" text-anchor="middle" style="font-size: 11.5px; font-weight: 700; fill: #ffffff;">{{ p }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="a in actions(cur)" :key="a.name" :disabled="done(cur)" @click="apply(a)">{{ a.name }}</button>
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="undo()">{{ t('Undo', '되돌리기') }}</button>
        <button class="ghost" @click="reset()">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Actions so far', '지금까지의 행동 수') }}</span><b>{{ plan.length }}</b></div>
        <div><span>{{ t('Goals satisfied', '만족된 목표') }}</span><b :style="{ color: done(cur) ? '#4ba08f' : 'inherit' }">{{ nGoals }} / 2{{ done(cur) ? t(' — goal reached', ' — 목표 달성') : '' }}</b></div>
        <div><span>{{ t('Last action', '마지막 행동') }}</span><b>{{ plan.length ? plan[plan.length - 1] : '–' }}</b></div>
        <div><span>{{ t('Shortest plan', '가장 짧은 계획') }}</span><b>{{ stats.bfs.length }}</b></div>
        <div><span>{{ t('States expanded: breadth-first', '확장한 상태: 너비 우선') }}</span><b>{{ stats.bfs.expanded }}</b></div>
        <div><span>{{ t('A* with unsatisfied goals', 'A* (만족되지 않은 목표의 수)') }}</span><b>{{ stats.a1.expanded }}</b></div>
        <div><span>{{ t('A* with pick, carry, drop costs', 'A* (집기, 운반, 놓기 비용)') }}</span><b>{{ stats.a2.expanded }}</b></div>
      </div>
      <div class="pg-note">{{ t('You are the planner. The buttons are the ground actions whose preconditions hold in the current state. Apply them until P1 is in the lab and P2 is in the office, and try to match the shortest plan. The last three rows show how many states each search algorithm expands for the same problem.', '여러분이 계획기입니다. 버튼은 현재 상태에서 전제 조건이 성립하는 기초 행동들입니다. P1이 실험실(Lab)에, P2가 사무실(Office)에 놓일 때까지 행동을 적용하고, 가장 짧은 계획과 같은 길이로 끝내 보세요. 아래의 세 줄은 같은 문제에서 각 탐색 알고리즘이 확장하는 상태의 수입니다.') }}</div>
    </div>
  </div>
</template>
