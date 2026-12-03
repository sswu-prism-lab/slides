<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const agent = ref('reflex'), pDirt = ref(0), moveCost = ref(1)
let rand = rng(2027)
const init = () => ({ loc: 'A', dirty: { A: true, B: true }, score: 0, steps: 0, moves: 0, mem: [], last: '–' })
const st = ref(init())
// One time step: the agent chooses an action from its percept [location, dirty?] (and its memory),
// the environment changes, the performance measure is updated, and dirt may come back.
function next(s) {
  const mem = s.mem.includes(s.loc) ? s.mem : [...s.mem, s.loc]
  let a
  if (agent.value === 'random') a = ['Left', 'Right', 'Suck'][Math.floor(rand() * 3)]
  else if (s.dirty[s.loc]) a = 'Suck'
  else if (agent.value === 'model' && mem.length === 2) a = 'NoOp'
  else a = s.loc === 'A' ? 'Right' : 'Left'
  const dirty = { ...s.dirty }
  let loc = s.loc, score = s.score, moves = s.moves
  if (a === 'Suck') dirty[loc] = false
  else if (a !== 'NoOp') { loc = a === 'Left' ? 'A' : 'B'; moves++; score -= moveCost.value }
  score += (dirty.A ? 0 : 1) + (dirty.B ? 0 : 1)
  for (const k of ['A', 'B']) if (rand() < pDirt.value) dirty[k] = true
  return { loc, dirty, score, steps: s.steps + 1, moves, mem, last: a }
}
function step(n) { let s = st.value; for (let i = 0; i < n; i++) s = next(s); st.value = s }
function reset() { rand = rng(2027); st.value = init() }
function pick(a) { agent.value = a; reset() }
const avg = computed(() => (st.value.steps ? st.value.score / st.value.steps : 0))
const X = { A: 40, B: 240 }
const specks = [[38, 44], [70, 96], [112, 40], [128, 118], [52, 132], [96, 70], [24, 88], [140, 76]]
const names = { reflex: ['Simple reflex', '단순 반사'], model: ['Model-based', '모형 기반'], random: ['Random', '무작위'] }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <g v-for="k in ['A', 'B']" :key="k">
        <rect :x="X[k]" y="70" width="160" height="160" rx="8" :style="{ fill: st.dirty[k] ? 'rgba(146,100,60,0.16)' : 'rgba(75,160,143,0.14)', stroke: st.loc === k ? '#5c60a8' : 'rgba(128,128,128,0.6)', strokeWidth: st.loc === k ? 3 : 1.5 }" />
        <text :x="X[k] + 80" y="56" text-anchor="middle" style="font-size: 18px; font-weight: 700; fill: currentColor;">{{ k }}</text>
        <g v-if="st.dirty[k]">
          <circle v-for="(p, i) in specks" :key="i" :cx="X[k] + p[0]" :cy="70 + p[1]" r="4" style="fill: #92643c;" />
        </g>
        <text :x="X[k] + 80" y="252" text-anchor="middle" style="font-size: 12px; fill: currentColor;">{{ st.dirty[k] ? t('Dirty', '더러움') : t('Clean', '깨끗함') }}</text>
      </g>
      <g :transform="`translate(${X[st.loc] + 80}, 150)`">
        <circle r="30" style="fill: #5c60a8;" />
        <circle r="11" style="fill: #ffffff;" />
        <circle cx="0" cy="-20" r="3.5" style="fill: #f2dd86;" />
      </g>
      <text x="220" y="284" text-anchor="middle" style="font-size: 13px; fill: currentColor;">{{ t('Last action', '마지막 행동') }}: {{ st.last }}</text>
      <text x="220" y="26" text-anchor="middle" style="font-size: 12px; fill: currentColor;">{{ t('+1 for each clean square at each time step', '매 시점마다 깨끗한 칸 하나당 +1') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="a in ['reflex', 'model', 'random']" :key="a" :class="{ ghost: agent !== a }" @click="pick(a)">{{ t(names[a][0], names[a][1]) }}</button>
      </div>
      <div class="pg-row">
        <label><span>{{ t('Probability that dirt comes back', '먼지가 다시 생길 확률') }}</span><b>{{ pDirt.toFixed(2) }}</b></label>
        <input type="range" min="0" max="0.2" step="0.01" v-model.number="pDirt" />
      </div>
      <div class="pg-row">
        <label><span>{{ t('Cost of one move', '이동 한 번의 비용') }}</span><b>{{ moveCost }}</b></label>
        <input type="range" min="0" max="2" step="1" v-model.number="moveCost" />
      </div>
      <div class="pg-btns">
        <button @click="step(1)">{{ t('1 step', '1단계') }}</button>
        <button class="alt" @click="step(100)">{{ t('100 steps', '100단계') }}</button>
        <button class="ghost" @click="reset">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Time steps', '시간 단계') }}</span><b>{{ st.steps }}</b></div>
        <div><span>{{ t('Moves', '이동 횟수') }}</span><b>{{ st.moves }}</b></div>
        <div><span>{{ t('Score', '점수') }}</span><b>{{ st.score }}</b></div>
        <div><span>{{ t('Score per step (max 2)', '단계당 점수 (최대 2)') }}</span><b>{{ avg.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">{{ t('The model-based agent remembers which squares it has cleaned and stops when it believes both are clean. Try it with no returning dirt and a move cost of 1, then raise the probability that dirt comes back. Which agent is rational depends on the environment and on the performance measure.', '모형 기반 에이전트는 청소한 칸을 기억하고, 두 칸이 모두 깨끗하다고 믿으면 멈춥니다. 먼지가 다시 생기지 않고 이동 비용이 1인 경우를 먼저 해 보고, 먼지가 다시 생길 확률을 높여 보세요. 어떤 에이전트가 합리적인지는 환경과 성능 척도에 따라 달라집니다.') }}</div>
    </div>
  </div>
</template>
