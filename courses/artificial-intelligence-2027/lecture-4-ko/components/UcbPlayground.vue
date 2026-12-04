<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Four moves at the root. Each playout through move i is a win with the hidden probability P[i].
const P = [0.35, 0.5, 0.6, 0.7], K = P.length, BEST = 3
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let v = Math.imul(a ^ (a >>> 15), 1 | a); v = (v + Math.imul(v ^ (v >>> 7), 61 | v)) ^ v; return ((v ^ (v >>> 14)) >>> 0) / 4294967296 } }
let rand = rng(4)
const C = ref(1.4), reveal = ref(false), batch = ref(null)
const init = () => ({ w: new Array(K).fill(0), n: new Array(K).fill(0), total: 0, last: -1 })
const st = ref(init())
// UCB1 value of move i: average win rate plus an exploration bonus that shrinks as the move is tried more often.
const bonus = (s, i) => (s.n[i] ? C.value * Math.sqrt(Math.log(Math.max(s.total, 1)) / s.n[i]) : Infinity)
const mean = (s, i) => (s.n[i] ? s.w[i] / s.n[i] : 0)
function choose(s) { let b = 0, bv = -Infinity; for (let i = 0; i < K; i++) { const v = s.n[i] ? mean(s, i) + bonus(s, i) : Infinity; if (v > bv) { bv = v; b = i } } return b }
function next(s, r) { const i = choose(s), w = s.w.slice(), n = s.n.slice(); n[i]++; if (r() < P[i]) w[i]++; return { w, n, total: s.total + 1, last: i } }
function step(k) { let s = st.value; for (let i = 0; i < k; i++) s = next(s, rand); st.value = s }
function reset() { batch.value = null; st.value = init() }
function runBatch() {
  const r = rng(99); let ok = 0
  for (let e = 0; e < 200; e++) { let s = init(); for (let i = 0; i < 300; i++) s = next(s, r); if (s.n.indexOf(Math.max(...s.n)) === BEST) ok++ }
  batch.value = Math.round(ok / 2)
}
const nextMove = computed(() => choose(st.value))
const chosen = computed(() => (st.value.total ? st.value.n.indexOf(Math.max(...st.value.n)) : -1))
const X = i => 70 + i * 92, Y0 = 232, H = 180
const y = v => Y0 - Math.min(v, 1.6) / 1.6 * H
const names = ['A', 'B', 'C', 'D']
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path :d="`M40 ${Y0} H420`" class="pg-axis" />
      <path :d="`M40 ${y(1)} H420`" style="stroke: currentColor; stroke-opacity: 0.25; stroke-dasharray: 3 3; fill: none;" />
      <text x="36" :y="y(1) + 4" text-anchor="end" class="pg-tick">1.0</text>
      <text x="36" :y="Y0 + 4" text-anchor="end" class="pg-tick">0</text>
      <g v-for="i in [0, 1, 2, 3]" :key="i">
        <rect :x="X(i) - 24" :y="y(mean(st, i))" width="48" :height="Y0 - y(mean(st, i))" rx="3" style="fill: #5c60a8;" />
        <rect v-if="st.n[i]" :x="X(i) - 24" :y="y(mean(st, i) + bonus(st, i))" width="48" :height="y(mean(st, i)) - y(mean(st, i) + bonus(st, i))" rx="3" style="fill: #4ba08f; fill-opacity: 0.45;" />
        <path v-if="reveal" :d="`M${X(i) - 30} ${y(P[i])} h60`" style="stroke: #c2410c; stroke-width: 2.5; fill: none;" />
        <text :x="X(i)" :y="Y0 + 18" text-anchor="middle" :style="{ fontSize: '14px', fontWeight: 700, fill: nextMove === i ? '#c2410c' : 'currentColor' }">{{ names[i] }}</text>
        <text :x="X(i)" :y="Y0 + 34" text-anchor="middle" style="font-size: 11px; fill: currentColor;">{{ st.w[i] }} / {{ st.n[i] }}</text>
        <text v-if="nextMove === i" :x="X(i)" :y="Y0 + 49" text-anchor="middle" style="font-size: 10px; fill: #c2410c;">{{ t('next', '다음') }}</text>
      </g>
      <g transform="translate(46, 12)" style="font-size: 10px; fill: currentColor;">
        <rect x="0" y="0" width="10" height="10" rx="2" style="fill: #5c60a8;" /><text x="14" y="9">{{ t('win rate (wins / playouts)', '승률 (승 / 플레이아웃)') }}</text>
        <rect x="170" y="0" width="10" height="10" rx="2" style="fill: #4ba08f; fill-opacity: 0.45;" /><text x="184" y="9">{{ t('exploration bonus', '탐험 보너스') }}</text>
        <path v-if="reveal" d="M290 5 h14" style="stroke: #c2410c; stroke-width: 2.5;" /><text v-if="reveal" x="308" y="9">{{ t('true win rate', '실제 승률') }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>{{ t('Exploration constant C', '탐험 상수 C') }}</span><b>{{ C.toFixed(1) }}</b></label>
        <input type="range" min="0" max="3" step="0.1" v-model.number="C" @input="batch = null" />
      </div>
      <div class="pg-btns">
        <button @click="step(1)">{{ t('1 playout', '플레이아웃 1회') }}</button>
        <button class="alt" @click="step(50)">{{ t('50 playouts', '50회') }}</button>
        <button class="ghost" @click="reset">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="reveal = !reveal">{{ reveal ? t('Hide true win rates', '실제 승률 숨기기') : t('Show true win rates', '실제 승률 보기') }}</button>
        <button class="ghost" @click="runBatch">{{ t('200 experiments', '실험 200회') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Playouts', '플레이아웃 수') }}</span><b>{{ st.total }}</b></div>
        <div><span>{{ t('Move with the most playouts', '플레이아웃이 가장 많은 수') }}</span><b>{{ chosen < 0 ? '–' : names[chosen] }}</b></div>
        <div><span>{{ t('Experiments that chose the best move', '최선의 수를 고른 실험의 비율') }}</span><b>{{ batch === null ? '–' : batch + '%' }}</b></div>
      </div>
      <div class="pg-note">{{ t('Each playout goes to the move with the highest UCB1 value: win rate plus bonus. With C = 0 the search is greedy and often stays with a move that was lucky at the start. With a large C the playouts are spread almost evenly. "200 experiments" runs 300 playouts each and counts how often the most played move is the truly best one (D).', '각 플레이아웃은 UCB1 값(승률 + 보너스)이 가장 큰 수로 갑니다. C = 0이면 탐욕적이어서 처음에 운이 좋았던 수에 머무르는 경우가 많습니다. C가 크면 플레이아웃이 거의 고르게 나뉩니다. "실험 200회"는 300회씩 플레이아웃을 실행하고, 가장 많이 시도한 수가 실제로 가장 좋은 수(D)인 경우를 셉니다.') }}</div>
    </div>
  </div>
</template>
