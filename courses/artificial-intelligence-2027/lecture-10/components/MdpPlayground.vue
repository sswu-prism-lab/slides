<script setup>
import { ref, computed, watch } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const W = 4, H = 3
const isWall = (x, y) => x === 3 && y === 2
const TERM = { '4,3': 1, '2,3': -1 }
const S = []; for (let x = 1; x <= W; x++) for (let y = 1; y <= H; y++) if (!isWall(x, y)) S.push([x, y])
const key = s => s[0] + ',' + s[1]
const MOVE = { U: [0, 1], D: [0, -1], L: [-1, 0], R: [1, 0] }, SIDE = { U: 'LR', D: 'LR', L: 'UD', R: 'UD' }, ARROW = { U: '↑', D: '↓', L: '←', R: '→' }
const go = (s, d) => { const n = [s[0] + MOVE[d][0], s[1] + MOVE[d][1]]; return n[0] < 1 || n[0] > W || n[1] < 1 || n[1] > H || isWall(n[0], n[1]) ? s : n }
const reward = ref(-0.04), gamma = ref(0.9), slip = ref(0.1)
const zero = () => { const u = {}; S.forEach(s => { u[key(s)] = 0 }); return u }
const U = ref(zero()), iters = ref(0), delta = ref(0)
const q = (s, a, u) => [[a, 1 - 2 * slip.value], [SIDE[a][0], slip.value], [SIDE[a][1], slip.value]].reduce((sum, [d, p]) => sum + p * (reward.value + gamma.value * u[key(go(s, d))]), 0)
function sweep() {
  const n = {}; let d = 0
  S.forEach(s => { const k = key(s); n[k] = k in TERM ? TERM[k] : Math.max(...Object.keys(MOVE).map(a => q(s, a, U.value))); d = Math.max(d, Math.abs(n[k] - U.value[k])) })
  U.value = n; iters.value++; delta.value = d
  return d
}
function run(count) { for (let i = 0; i < count; i++) sweep() }
function converge() { for (let i = 0; i < 2000; i++) if (sweep() < 1e-6) break }
function reset() { U.value = zero(); iters.value = 0; delta.value = 0 }
watch([reward, gamma, slip], reset)
const policy = computed(() => { const p = {}; S.forEach(s => { const k = key(s); if (!(k in TERM)) p[k] = Object.keys(MOVE).reduce((b, a) => (q(s, a, U.value) > q(s, b, U.value) + 1e-12 ? a : b), 'U') }); return p })
const C = 88, X0 = 44, Y0 = 6
const px = x => X0 + (x - 1) * C, py = y => Y0 + (H - y) * C
const shade = v => (v >= 0 ? `rgba(75,160,143,${Math.min(0.6, v * 0.6)})` : `rgba(220,38,38,${Math.min(0.6, -v * 0.3)})`)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 292">
      <rect :x="px(3)" :y="py(2)" :width="C" :height="C" style="fill: #6b7280;" />
      <g v-for="s in S" :key="key(s)" :data-cell="key(s)">
        <rect :x="px(s[0])" :y="py(s[1])" :width="C" :height="C" :style="{ fill: shade(U[key(s)]), stroke: '#6b7280', strokeWidth: 1 }" />
        <text :x="px(s[0]) + C / 2" :y="py(s[1]) + C / 2 - 4" text-anchor="middle" style="font-size: 14px; font-weight: 700; fill: #374151;">{{ key(s) in TERM ? (TERM[key(s)] > 0 ? '+1' : '−1') : U[key(s)].toFixed(3) }}</text>
        <text v-if="!(key(s) in TERM) && iters > 0" :x="px(s[0]) + C / 2" :y="py(s[1]) + C / 2 + 24" text-anchor="middle" style="font-size: 22px; font-weight: 700; fill: #5c60a8;">{{ ARROW[policy[key(s)]] }}</text>
      </g>
      <text v-for="i in W" :key="'x' + i" :x="px(i) + C / 2" :y="Y0 + H * C + 16" text-anchor="middle" class="pg-tick">{{ i }}</text>
      <text v-for="i in H" :key="'y' + i" :x="X0 - 12" :y="py(i) + C / 2 + 4" text-anchor="middle" class="pg-tick">{{ i }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Reward per step', '걸음마다의 보상') }} <b>{{ reward.toFixed(2) }}</b></label><input v-model.number="reward" type="range" min="-1" max="0" step="0.01" /></div>
      <div class="pg-row"><label>{{ t('Discount factor γ', '할인 인자 γ') }} <b>{{ gamma.toFixed(2) }}</b></label><input v-model.number="gamma" type="range" min="0.5" max="0.99" step="0.01" /></div>
      <div class="pg-row"><label>{{ t('Slip probability to each side', '양옆으로 미끄러질 확률') }} <b>{{ slip.toFixed(2) }}</b></label><input v-model.number="slip" type="range" min="0" max="0.3" step="0.05" /></div>
      <div class="pg-btns">
        <button @click="run(1)">{{ t('1 iteration', '반복 1번') }}</button>
        <button @click="run(5)">{{ t('5 iterations', '반복 5번') }}</button>
        <button class="alt" @click="converge()">{{ t('Run to convergence', '수렴할 때까지') }}</button>
        <button class="ghost" @click="reset()">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Iterations', '반복 횟수') }}</span><b>{{ iters }}</b></div>
        <div><span>{{ t('Largest change in the last iteration', '마지막 반복의 최대 변화') }}</span><b>{{ delta.toFixed(4) }}</b></div>
        <div><span>{{ t('Utility of the start (1,1)', '출발 칸 (1,1)의 효용') }}</span><b>{{ U['1,1'].toFixed(3) }}</b></div>
        <div><span>{{ t('Policy in (1,3)', '(1,3)에서의 정책') }}</span><b>{{ iters ? ARROW[policy['1,3']] : '–' }}</b></div>
      </div>
      <div class="pg-note">{{ t('Value iteration on the grid of the lecture. Step through the first iterations and watch the values spread from +1 and −1. Then change the reward per step: at about −0.5 the robot in (1,3) walks into −1 on purpose. With no slipping, which squares change their action? What happens to the utilities when γ approaches 1?', '강의의 격자에서의 가치 반복입니다. 처음 몇 번의 반복을 한 단계씩 실행하면서 값이 +1과 −1에서 퍼져 나가는 것을 보세요. 그다음 걸음마다의 보상을 바꿔 보세요. −0.5쯤에서는 (1,3)의 로봇이 일부러 −1로 걸어 들어갑니다. 미끄러짐이 없으면 어느 칸의 행동이 바뀔까요? γ가 1에 가까워지면 효용은 어떻게 될까요?') }}</div>
    </div>
  </div>
</template>
