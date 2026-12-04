<script setup>
import { ref, computed, onUnmounted } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' }, mode: { type: String, default: 'uninformed' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Grid world: '#' wall, '~' mud (entering costs 5), '.' free (entering costs 1). Moves: up, right, down, left.
const MAP = [
  '..............~~~.....',
  '..............~~~.....',
  '.......####...~~~.....',
  '..........#...~~~.....',
  '..........#...~~~.....',
  '..........#...~~~..G..',
  '..S.......#...~~~.....',
  '..........#...~~~.....',
  '..........#...~~~.....',
  '.......####...~~~.....',
  '..............~~~.....',
  '......................',
]
const R = MAP.length, C = MAP[0].length, SZ = 20
const cells0 = () => MAP.map(r => r.split('').map(ch => (ch === '#' ? 1 : ch === '~' ? 2 : 0)))
let start = 0, goal = 0
MAP.forEach((r, i) => r.split('').forEach((ch, j) => { if (ch === 'S') start = i * C + j; if (ch === 'G') goal = i * C + j }))
const grid = ref(cells0())
const algos = props.mode === 'informed' ? ['ucs', 'greedy', 'astar'] : ['bfs', 'dfs', 'ucs']
const names = { bfs: ['Breadth-first', '너비 우선'], dfs: ['Depth-first', '깊이 우선'], ucs: ['Uniform-cost', '균일 비용'], greedy: ['Greedy', '탐욕적'], astar: ['A*', 'A*'] }
const algo = ref(props.mode === 'informed' ? 'astar' : 'bfs'), W = ref(1)
const hman = id => Math.abs(Math.floor(id / C) - Math.floor(goal / C)) + Math.abs((id % C) - (goal % C))
const cost = id => (grid.value[Math.floor(id / C)][id % C] === 2 ? 5 : 1)
// Priority of a node: the frontier always pops the smallest value (ties: oldest first).
function prio(id, g, depth, order) {
  if (algo.value === 'bfs') return depth
  if (algo.value === 'dfs') return -order
  if (algo.value === 'ucs') return g
  if (algo.value === 'greedy') return hman(id)
  return g + W.value * hman(id)
}
const init = () => ({ frontier: [{ id: start, g: 0, d: 0, p: 0, order: 0, parent: -1 }], best: { [start]: 0 }, parent: {}, gOf: { [start]: 0 }, expanded: {}, n: 0, order: 0, done: false, path: [], cost: 0 })
const st = ref(init())
function next(s) {
  if (s.done || !s.frontier.length) return { ...s, done: true }
  let k = 0
  for (let i = 1; i < s.frontier.length; i++) { const a = s.frontier[i], b = s.frontier[k]; if (a.p < b.p || (a.p === b.p && a.order < b.order)) k = i }
  const node = s.frontier[k], frontier = s.frontier.filter((_, i) => i !== k)
  if (s.expanded[node.id] && algo.value !== 'ucs' && algo.value !== 'astar') return { ...s, frontier }
  if (node.p > s.best[node.id]) return { ...s, frontier }
  const expanded = { ...s.expanded, [node.id]: true }, parent = { ...s.parent, [node.id]: node.parent }, gOf = { ...s.gOf, [node.id]: node.g }
  if (node.id === goal) {
    const path = []; let c = goal
    while (c !== -1) { path.push(c); c = parent[c] }
    return { ...s, frontier, expanded, parent, gOf, n: s.n + 1, done: true, path, cost: node.g }
  }
  const best = { ...s.best }; let order = s.order
  const r = Math.floor(node.id / C), c = node.id % C
  for (const [dr, dc] of [[-1, 0], [0, 1], [1, 0], [0, -1]]) {
    const r2 = r + dr, c2 = c + dc
    if (r2 < 0 || r2 >= R || c2 < 0 || c2 >= C || grid.value[r2][c2] === 1) continue
    const id = r2 * C + c2, g = node.g + cost(id)
    if (algo.value === 'dfs' ? expanded[id] : (best[id] !== undefined && (algo.value === 'bfs' || algo.value === 'greedy'))) continue
    order++
    const p = prio(id, g, node.d + 1, order)
    if (algo.value !== 'dfs' && best[id] !== undefined && p >= best[id]) continue
    best[id] = p
    frontier.push({ id, g, d: node.d + 1, p, order, parent: node.id })
  }
  return { ...s, frontier, best, expanded, parent, gOf, n: s.n + 1, order }
}
let timer = null
function stop() { if (timer) { clearInterval(timer); timer = null } running.value = false }
const running = ref(false)
function step(n) { let s = st.value; for (let i = 0; i < n && !s.done; i++) s = next(s); st.value = s; if (s.done) stop() }
function run() { if (timer) return stop(); running.value = true; timer = setInterval(() => step(3), 30) }
function finish() { stop(); step(100000) }
function reset() { stop(); st.value = init() }
function pick(a) { algo.value = a; reset() }
function toggle(i, j) { const id = i * C + j; if (id === start || id === goal) return; const g = grid.value.map(r => r.slice()); g[i][j] = g[i][j] === 1 ? 0 : 1; grid.value = g; reset() }
function clearWalls() { grid.value = cells0(); reset() }
onUnmounted(stop)
const inFrontier = computed(() => { const m = {}; st.value.frontier.forEach(n => { m[n.id] = true }); return m })
const onPath = computed(() => { const m = {}; st.value.path.forEach(id => { m[id] = true }); return m })
function fill(i, j) {
  const id = i * C + j, v = grid.value[i][j]
  if (v === 1) return '#4b5563'
  if (onPath.value[id]) return '#f2c94c'
  if (st.value.expanded[id]) return v === 2 ? '#8f8fc4' : '#b9bbe3'
  if (inFrontier.value[id]) return '#4ba08f'
  return v === 2 ? '#c9a27e' : 'rgba(128,128,128,0.08)'
}
const pathD = computed(() => st.value.path.map((id, k) => (k ? 'L' : 'M') + ((id % C) * SZ + SZ / 2) + ' ' + (Math.floor(id / C) * SZ + SZ / 2)).join(' '))
</script>

<template>
  <div class="pg">
    <svg :viewBox="`0 0 ${C * SZ} ${R * SZ + 24}`">
      <g v-for="(row, i) in grid" :key="i">
        <rect v-for="(v, j) in row" :key="j" :x="j * SZ + 0.5" :y="i * SZ + 0.5" :width="SZ - 1" :height="SZ - 1" rx="2" :style="{ fill: fill(i, j), cursor: 'pointer' }" @click="toggle(i, j)" />
      </g>
      <path v-if="st.path.length" :d="pathD" style="fill: none; stroke: #c2410c; stroke-width: 2.5; stroke-linejoin: round;" />
      <g :transform="`translate(${(start % C) * SZ + SZ / 2}, ${Math.floor(start / C) * SZ + SZ / 2})`"><circle r="7" style="fill: #5c60a8;" /><text y="3.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">S</text></g>
      <g :transform="`translate(${(goal % C) * SZ + SZ / 2}, ${Math.floor(goal / C) * SZ + SZ / 2})`"><circle r="7" style="fill: #c2410c;" /><text y="3.5" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #ffffff;">G</text></g>
      <g :transform="`translate(4, ${R * SZ + 8})`" style="font-size: 9.5px; fill: currentColor;">
        <rect x="0" y="0" width="10" height="10" rx="2" style="fill: #b9bbe3;" /><text x="14" y="9">{{ t('expanded', '확장됨') }}</text>
        <rect x="78" y="0" width="10" height="10" rx="2" style="fill: #4ba08f;" /><text x="92" y="9">{{ t('frontier', '프런티어') }}</text>
        <rect x="150" y="0" width="10" height="10" rx="2" style="fill: #f2c94c;" /><text x="164" y="9">{{ t('solution', '해') }}</text>
        <rect x="218" y="0" width="10" height="10" rx="2" style="fill: #4b5563;" /><text x="232" y="9">{{ t('wall', '벽') }}</text>
        <rect x="272" y="0" width="10" height="10" rx="2" style="fill: #c9a27e;" /><text x="286" y="9">{{ t('mud (cost 5)', '진흙 (비용 5)') }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="a in algos" :key="a" :class="{ ghost: algo !== a }" @click="pick(a)">{{ t(names[a][0], names[a][1]) }}</button>
      </div>
      <div v-if="mode === 'informed'" class="pg-row">
        <label><span>{{ t('Weight W in f = g + W·h (A* only)', 'f = g + W·h의 가중치 W (A*만 해당)') }}</span><b>{{ W.toFixed(1) }}</b></label>
        <input type="range" min="0" max="3" step="0.5" v-model.number="W" @input="reset" />
      </div>
      <div class="pg-btns">
        <button @click="step(1)">{{ t('1 step', '1단계') }}</button>
        <button class="alt" @click="run">{{ running ? t('Pause', '일시정지') : t('▶ Run', '▶ 실행') }}</button>
        <button @click="finish">{{ t('To the end', '끝까지') }}</button>
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="reset">{{ t('Reset search', '탐색 초기화') }}</button>
        <button class="ghost" @click="clearWalls">{{ t('Reset map', '지도 초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Nodes expanded', '확장한 노드 수') }}</span><b>{{ st.n }}</b></div>
        <div><span>{{ t('Frontier size', '프런티어 크기') }}</span><b>{{ st.frontier.length }}</b></div>
        <div><span>{{ t('Path cost', '경로 비용') }}</span><b>{{ st.path.length ? st.cost : '–' }}</b></div>
        <div><span>{{ t('Path length (moves)', '경로 길이 (이동 수)') }}</span><b>{{ st.path.length ? st.path.length - 1 : '–' }}</b></div>
      </div>
      <div class="pg-note">{{ mode === 'informed'
        ? t('h is the Manhattan distance to G. A* (W = 1) finds the cheapest path (cost 28) with fewer expansions than uniform-cost search. Greedy search and A* with W = 2 expand far fewer nodes but go through the mud (cost 38). W = 0 is uniform-cost search. Click a cell to add or remove a wall.', 'h는 G까지의 맨해튼 거리입니다. A*(W = 1)는 균일 비용 탐색보다 적은 확장으로 가장 싼 경로(비용 28)를 찾습니다. 탐욕적 탐색과 W = 2인 A*는 훨씬 적게 확장하지만 진흙을 통과합니다(비용 38). W = 0은 균일 비용 탐색입니다. 칸을 클릭하면 벽을 추가하거나 제거합니다.')
        : t('Breadth-first search finds a path with the fewest moves (26, through the mud, cost 38). Uniform-cost search finds the cheapest path (cost 28, around the mud). Depth-first search returns the first path it finds. Click a cell to add or remove a wall.', '너비 우선 탐색은 이동 수가 가장 적은 경로를 찾습니다(26번, 진흙을 통과, 비용 38). 균일 비용 탐색은 비용이 가장 낮은 경로를 찾습니다(비용 28, 진흙을 돌아감). 깊이 우선 탐색은 처음 찾은 경로를 돌려줍니다. 칸을 클릭하면 벽을 추가하거나 제거합니다.') }}</div>
    </div>
  </div>
</template>
