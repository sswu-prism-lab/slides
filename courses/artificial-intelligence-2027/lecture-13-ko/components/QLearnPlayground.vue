<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// The 4 x 3 grid of Week 10. The agent does not know the transition model: it only observes what happens.
const W = 4, H = 3, REWARD = -0.04, GAMMA = 0.9, SLIP = 0.1
const isWall = (x, y) => x === 3 && y === 2
const TERM = { '4,3': 1, '2,3': -1 }
const S = []; for (let x = 1; x <= W; x++) for (let y = 1; y <= H; y++) if (!isWall(x, y)) S.push([x, y])
const key = s => s[0] + ',' + s[1]
const ACTS = ['U', 'D', 'L', 'R']
const MOVE = { U: [0, 1], D: [0, -1], L: [-1, 0], R: [1, 0] }, SIDE = { U: 'LR', D: 'LR', L: 'UD', R: 'UD' }, ARROW = { U: '↑', D: '↓', L: '←', R: '→' }
const go = (s, d) => { const n = [s[0] + MOVE[d][0], s[1] + MOVE[d][1]]; return n[0] < 1 || n[0] > W || n[1] < 1 || n[1] > H || isWall(n[0], n[1]) ? s : n }
function mulberry32(a) { return () => { a = (a + 0x6D2B79F5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296 } }
// The optimal policy from value iteration, only used to grade what the agent has learned.
const OPT = (() => {
  let U = {}; S.forEach(s => { U[key(s)] = 0 })
  const q = (s, a) => [[a, 1 - 2 * SLIP], [SIDE[a][0], SLIP], [SIDE[a][1], SLIP]].reduce((sum, [d, p]) => sum + p * (REWARD + GAMMA * U[key(go(s, d))]), 0)
  for (let i = 0; i < 200; i++) { const n = {}; S.forEach(s => { const k = key(s); n[k] = k in TERM ? TERM[k] : Math.max(...ACTS.map(a => q(s, a))) }); U = n }
  const p = {}; S.forEach(s => { const k = key(s); if (!(k in TERM)) p[k] = ACTS.reduce((b, a) => (q(s, a) > q(s, b) + 1e-12 ? a : b), 'U') })
  return p
})()
const epsilon = ref(0.1), alpha = ref(0.1), episodes = ref(0), tick = ref(0)
let Q = {}, rnd = mulberry32(1), returns = []
function reset() { Q = {}; S.forEach(s => { if (!(key(s) in TERM)) ACTS.forEach(a => { Q[key(s) + a] = 0 }) }); rnd = mulberry32(1); returns = []; episodes.value = 0; tick.value++ }
const best = k => ACTS.reduce((b, a) => (Q[k + a] > Q[k + b] ? a : b), 'U')
function run(n) {
  for (let e = 0; e < n; e++) {
    let s = [1, 1], ret = 0, disc = 1
    for (let step = 0; step < 200 && !(key(s) in TERM); step++) {
      const k = key(s)
      const a = rnd() < epsilon.value ? ACTS[Math.floor(rnd() * 4)] : best(k)
      const u = rnd(); const d = u < 1 - 2 * SLIP ? a : u < 1 - SLIP ? SIDE[a][0] : SIDE[a][1]
      const s2 = go(s, d), k2 = key(s2)
      const future = k2 in TERM ? TERM[k2] : Math.max(...ACTS.map(b => Q[k2 + b]))
      Q[k + a] += alpha.value * (REWARD + GAMMA * future - Q[k + a])
      ret += disc * REWARD; disc *= GAMMA; if (k2 in TERM) ret += disc * TERM[k2]
      s = s2
    }
    returns.push(ret); episodes.value++
  }
  tick.value++
}
reset()
const cells = computed(() => { tick.value; return S.map(s => { const k = key(s); if (k in TERM) return { s, k, term: TERM[k] }; const b = best(k); return { s, k, v: Q[k + b], a: b, ok: b === OPT[k], seen: ACTS.some(a => Q[k + a] !== 0) } }) })
const agree = computed(() => cells.value.filter(c => !('term' in c) && c.seen && c.ok).length)
const avg = computed(() => { tick.value; const r = returns.slice(-100); return r.length ? r.reduce((a, b) => a + b, 0) / r.length : 0 })
const C = 88, X0 = 44, Y0 = 6
const px = x => X0 + (x - 1) * C, py = y => Y0 + (H - y) * C
const shade = v => (v >= 0 ? `rgba(75,160,143,${Math.min(0.6, v * 0.6)})` : `rgba(220,38,38,${Math.min(0.6, -v * 0.3)})`)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <rect :x="px(3)" :y="py(2)" :width="C" :height="C" style="fill: #6b7280; fill-opacity: 0.55; stroke: currentColor; stroke-opacity: 0.4;" />
      <g v-for="c in cells" :key="c.k">
        <rect :x="px(c.s[0])" :y="py(c.s[1])" :width="C" :height="C" :style="{ fill: shade('term' in c ? c.term : c.v), stroke: 'currentColor', strokeOpacity: 0.4 }" />
        <text :x="px(c.s[0]) + C / 2" :y="py(c.s[1]) + C / 2 - 4" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: currentColor;">{{ 'term' in c ? (c.term > 0 ? '+1' : '−1') : c.v.toFixed(3) }}</text>
        <text v-if="!('term' in c) && c.seen" :x="px(c.s[0]) + C / 2" :y="py(c.s[1]) + C / 2 + 24" text-anchor="middle" :style="{ fontSize: '22px', fontWeight: 700, fill: c.ok ? '#5c60a8' : '#c2410c' }">{{ ARROW[c.a] }}</text>
      </g>
      <text :x="px(1) + 6" :y="py(1) + C - 6" class="pg-tick">{{ t('start', '출발') }}</text>
      <text v-for="x in 4" :key="'x' + x" :x="px(x) + C / 2" :y="Y0 + H * C + 14" text-anchor="middle" class="pg-tick">{{ x }}</text>
      <text v-for="y in 3" :key="'y' + y" :x="X0 - 10" :y="py(y) + C / 2 + 4" text-anchor="middle" class="pg-tick">{{ y }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="e in [0, 0.1, 0.5]" :key="e" :class="{ ghost: epsilon !== e }" @click="epsilon = e">ε = {{ e }}</button>
      </div>
      <div class="pg-btns">
        <button v-for="a in [0.1, 0.5]" :key="a" :class="{ ghost: alpha !== a }" @click="alpha = a">α = {{ a }}</button>
      </div>
      <div class="pg-btns">
        <button @click="run(1)">+1</button><button @click="run(100)">+100</button><button @click="run(1000)">+1000</button>
        <button class="alt" @click="reset">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Episodes', '에피소드') }}</span><b>{{ episodes }}</b></div>
        <div><span>{{ t('Average return, last 100', '최근 100회 평균 수익') }}</span><b>{{ avg.toFixed(3) }}</b></div>
        <div><span>{{ t('Squares with the optimal action', '최적 행동과 같은 칸') }}</span><b>{{ agree }} / 9</b></div>
      </div>
      <div class="pg-note">{{ t('Q-learning on the grid of Week 10. The agent starts in (1,1) and knows nothing about the grid. Each square shows its largest Q-value and the greedy action: purple if it is the optimal action from value iteration, orange if not. Run single episodes first and watch the values spread back from +1. Then compare ε = 0, 0.1, and 0.5 after 1,000 episodes. A large ε keeps choosing random actions, so the average return stays low even when the learned policy is good. Here ε = 0 also works fairly well: until the goal is found, the tried actions have negative values and the untried ones (0) look better, and slipping carries the agent to new squares. In general, an agent that never explores can stay with the first path that it finds.', '10주차의 격자에서의 Q-learning입니다. 에이전트는 (1,1)에서 출발하고 격자에 대해 아무것도 모릅니다. 각 칸에는 가장 큰 Q 값과 탐욕적 행동이 표시됩니다. 가치 반복의 최적 행동과 같으면 보라색, 다르면 주황색입니다. 먼저 에피소드를 하나씩 실행하면서 값이 +1에서 거꾸로 퍼지는 것을 보세요. 그다음 1,000 에피소드 뒤에 ε = 0, 0.1, 0.5를 비교하세요. ε가 크면 무작위 행동을 계속 고르므로, 학습된 정책이 좋아도 평균 수익은 낮게 남습니다. 여기서는 ε = 0도 꽤 잘 됩니다. 목표를 찾기 전에는 해 본 행동의 값이 음수여서 해 보지 않은 행동(0)이 더 좋아 보이고, 미끄러짐이 에이전트를 새 칸으로 데려가기 때문입니다. 일반적으로는 탐험하지 않는 에이전트는 처음 찾은 길에 머물 수 있습니다.') }}</div>
    </div>
  </div>
</template>
