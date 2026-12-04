<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Complete binary game tree of depth 4: MAX, MIN, MAX, MIN, then 16 terminal values (utilities for MAX).
const D = 4, L = 1 << D
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let v = Math.imul(a ^ (a >>> 15), 1 | a); v = (v + Math.imul(v ^ (v >>> 7), 61 | v)) ^ v; return ((v ^ (v >>> 14)) >>> 0) / 4294967296 } }
let rand = rng(5)
const fresh = () => Array.from({ length: L }, () => Math.floor(rand() * 10))
const leaves = ref([4, 7, 2, 9, 5, 1, 8, 3, 6, 0, 3, 7, 1, 5, 2, 8])
const prune = ref(true)
const isMax = d => d % 2 === 0
// Plain minimax value of the subtree at depth d that covers leaves lo..hi-1.
function mm(a, d, lo, hi) { if (d === D) return a[lo]; const mid = (lo + hi) >> 1, x = mm(a, d + 1, lo, mid), y = mm(a, d + 1, mid, hi); return isMax(d) ? Math.max(x, y) : Math.min(x, y) }
// Reorder the children of every node so that the better (or worse) child for the player to move comes first.
function ordered(a, d, lo, hi, bestFirst) {
  if (d === D) return [a[lo]]
  const mid = (lo + hi) >> 1
  const x = ordered(a, d + 1, lo, mid, bestFirst), y = ordered(a, d + 1, mid, hi, bestFirst)
  const vx = mm(x, d + 1, 0, x.length), vy = mm(y, d + 1, 0, y.length)
  const xBetter = isMax(d) ? vx >= vy : vx <= vy
  return xBetter === bestFirst ? x.concat(y) : y.concat(x)
}
// Alpha-beta search (or plain minimax when pruning is off). Records the value of every visited node.
const result = computed(() => {
  const val = {}, seen = new Array(L).fill(false)
  function ab(d, lo, hi, alpha, beta) {
    const key = d + ':' + lo
    if (d === D) { seen[lo] = true; val[key] = leaves.value[lo]; return leaves.value[lo] }
    const mid = (lo + hi) >> 1
    let v = isMax(d) ? -Infinity : Infinity
    for (const [a, b] of [[lo, mid], [mid, hi]]) {
      const c = ab(d + 1, a, b, alpha, beta)
      if (isMax(d)) { v = Math.max(v, c); alpha = Math.max(alpha, v) } else { v = Math.min(v, c); beta = Math.min(beta, v) }
      if (prune.value && alpha >= beta) break
    }
    val[key] = v
    return v
  }
  const root = ab(0, 0, L, -Infinity, Infinity)
  return { val, seen, root, n: seen.filter(Boolean).length }
})
const bestMove = computed(() => (mm(leaves.value, 1, 0, L / 2) >= mm(leaves.value, 1, L / 2, L) ? t('left', '왼쪽') : t('right', '오른쪽')))
function bump(i) { const a = leaves.value.slice(); a[i] = (a[i] + 1) % 10; leaves.value = a }
function order(bestFirst) { leaves.value = ordered(leaves.value, 0, 0, L, bestFirst) }
const X0 = 46, X1 = 428, YS = [26, 84, 142, 200, 256]
const xOf = (d, lo) => { const w = L >> d; return X0 + ((lo + w / 2) / L) * (X1 - X0) }
const nodes = computed(() => {
  const out = []
  for (let d = 0; d <= D; d++) { const w = L >> d; for (let lo = 0; lo < L; lo += w) out.push({ d, lo, x: xOf(d, lo), y: YS[d], v: result.value.val[d + ':' + lo] }) }
  return out
})
const edges = computed(() => {
  const out = []
  for (let d = 0; d < D; d++) { const w = L >> d; for (let lo = 0; lo < L; lo += w) for (const c of [lo, lo + w / 2]) out.push({ x1: xOf(d, lo), y1: YS[d], x2: xOf(d + 1, c), y2: YS[d + 1], on: result.value.val[(d + 1) + ':' + c] !== undefined }) }
  return out
})
const tri = (n) => (isMax(n.d) ? `M${n.x} ${n.y - 13} L${n.x + 13} ${n.y + 9} L${n.x - 13} ${n.y + 9} Z` : `M${n.x} ${n.y + 13} L${n.x + 13} ${n.y - 9} L${n.x - 13} ${n.y - 9} Z`)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text v-for="d in [0, 1, 2, 3]" :key="'l' + d" x="4" :y="YS[d] + 4" style="font-size: 10px; font-weight: 700;" :style="{ fill: isMax(d) ? '#5c60a8' : '#c2410c' }">{{ isMax(d) ? 'MAX' : 'MIN' }}</text>
      <path v-for="(e, i) in edges" :key="'e' + i" :d="`M${e.x1} ${e.y1} L${e.x2} ${e.y2}`" :style="{ stroke: e.on ? '#6b7280' : '#c9ccd1', strokeWidth: e.on ? 1.4 : 1, strokeDasharray: e.on ? 'none' : '3 3', fill: 'none' }" />
      <g v-for="(n, i) in nodes" :key="'n' + i">
        <template v-if="n.d < D">
          <path :d="tri(n)" :style="{ fill: n.v === undefined ? '#e5e7eb' : isMax(n.d) ? '#5c60a8' : '#c2410c' }" />
          <text :x="n.x" :y="n.y + (isMax(n.d) ? 6 : 2)" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #ffffff;">{{ n.v === undefined ? '' : n.v }}</text>
        </template>
        <template v-else>
          <rect :x="n.x - 10" :y="n.y - 11" width="20" height="22" rx="4" :style="{ fill: result.seen[n.lo] ? '#4ba08f' : '#e5e7eb', cursor: 'pointer' }" @click="bump(n.lo)" />
          <text :x="n.x" :y="n.y + 4.5" text-anchor="middle" :style="{ fontSize: '12px', fontWeight: 700, fill: result.seen[n.lo] ? '#ffffff' : '#9aa0a6', pointerEvents: 'none' }">{{ leaves[n.lo] }}</text>
        </template>
      </g>
      <text x="220" y="290" text-anchor="middle" style="font-size: 10.5px; fill: currentColor; fill-opacity: 0.75;">{{ t('Click a leaf to change its value. Grey parts are never examined.', '잎을 클릭하면 값이 바뀝니다. 회색 부분은 조사하지 않습니다.') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: prune }" @click="prune = false">{{ t('Minimax', '미니맥스') }}</button>
        <button :class="{ ghost: !prune }" @click="prune = true">{{ t('Alpha–beta', '알파–베타') }}</button>
      </div>
      <div class="pg-btns">
        <button class="alt" @click="order(true)">{{ t('Best moves first', '좋은 수 먼저') }}</button>
        <button class="alt" @click="order(false)">{{ t('Worst moves first', '나쁜 수 먼저') }}</button>
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="leaves = fresh()">{{ t('New values', '새 값') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Value of the root', '루트의 값') }}</span><b>{{ result.root }}</b></div>
        <div><span>{{ t('Best move for MAX', 'MAX의 최선의 수') }}</span><b>{{ bestMove }}</b></div>
        <div><span>{{ t('Leaves examined', '조사한 잎의 수') }}</span><b>{{ result.n }} / {{ L }}</b></div>
      </div>
      <div class="pg-note">{{ t('Alpha–beta returns the same root value as minimax but skips the grey subtrees. The saving depends on the order of the moves: with the best moves first only 7 of the 16 leaves are examined, which is the minimum for this tree.', '알파–베타는 미니맥스와 같은 루트 값을 돌려주면서 회색 부분 트리를 건너뜁니다. 절약되는 양은 수의 순서에 달려 있습니다. 좋은 수를 먼저 보면 16개의 잎 중 7개만 조사하며, 이것이 이 트리에서의 최솟값입니다.') }}</div>
    </div>
  </div>
</template>
