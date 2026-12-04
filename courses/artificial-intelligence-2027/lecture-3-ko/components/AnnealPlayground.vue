<script setup>
import { ref, computed, onUnmounted } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Objective function on the states 0..N. Neighbors of a state are the states within REACH of it.
const N = 80, REACH = 5
const F = Array.from({ length: N + 1 }, (_, i) => {
  const x = i / 10, g = (a, m, s) => a * Math.exp(-(((x - m) / s) ** 2))
  return 0.4 + g(1.2, 1.5, 1.0) + g(1.8, 4.0, 0.9) + g(2.6, 6.4, 0.9) + 0.1 * Math.sin(2.6 * x)
})
const G = Math.max(...F), GI = F.indexOf(G)
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let v = Math.imul(a ^ (a >>> 15), 1 | a); v = (v + Math.imul(v ^ (v >>> 7), 61 | v)) ^ v; return ((v ^ (v >>> 14)) >>> 0) / 4294967296 } }
let rand = rng(11)
const COOL = [0.9, 0.97, 0.99, 0.995, 0.998, 0.999]
const algo = ref('hc'), T0 = ref(1), ci = ref(2)
const cool = computed(() => COOL[ci.value])
const init = i => ({ i, T: T0.value, steps: 0, done: false, trail: [i] })
const st = ref(init(30))
const batch = ref(null)
// One step of hill climbing: move to the better of the two adjacent states, or stop at a local maximum.
function climb(i) { let b = i; for (const j of [i - 1, i + 1]) if (j >= 0 && j <= N && F[j] > F[b]) b = j; return b }
function next(s, r) {
  if (s.done) return s
  if (algo.value === 'hc' || s.T <= 0.01) {
    const b = climb(s.i)
    return b === s.i ? { ...s, done: true } : { ...s, i: b, steps: s.steps + 1 }
  }
  // Simulated annealing: propose a random neighbor, always accept uphill, accept downhill with probability exp(dE / T).
  let d = 1 + Math.floor(r() * REACH); if (r() < 0.5) d = -d
  const j = s.i + d
  let i = s.i
  if (j >= 0 && j <= N) { const dE = F[j] - F[i]; if (dE > 0 || r() < Math.exp(dE / s.T)) i = j }
  return { ...s, i, T: s.T * cool.value, steps: s.steps + 1 }
}
let timer = null
const running = ref(false)
function stop() { if (timer) { clearInterval(timer); timer = null } running.value = false }
function step(n) {
  let s = st.value; const trail = s.trail.slice()
  for (let k = 0; k < n && !s.done; k++) { s = next(s, rand); if (trail[trail.length - 1] !== s.i) trail.push(s.i) }
  st.value = { ...s, trail: trail.slice(-60) }
  if (s.done) stop()
}
function run() { if (timer) return stop(); if (st.value.done) restart(st.value.trail[0]); running.value = true; timer = setInterval(() => step(algo.value === 'sa' ? Math.max(1, Math.ceil(Math.log(0.01 / T0.value) / Math.log(cool.value) / 150)) : 1), 40) }
function restart(i) { stop(); st.value = init(i) }
function newStart() { batch.value = null; restart(Math.floor(rand() * (N + 1))) }
function pick(a) { algo.value = a; batch.value = null; restart(st.value.trail[0]) }
function changed() { batch.value = null; restart(st.value.trail[0]) }
function runBatch() {
  stop(); const r = rng(2027); let ok = 0
  for (let k = 0; k < 200; k++) { let s = init(Math.floor(r() * (N + 1))); while (!s.done) s = next(s, r); if (Math.abs(s.i - GI) <= 1) ok++ }
  batch.value = Math.round(ok / 2)
}
onUnmounted(stop)
const X0 = 30, X1 = 428, Y0 = 250, Y1 = 22
const sx = i => X0 + (i / N) * (X1 - X0), sy = v => Y0 - (v / 3.2) * (Y0 - Y1)
const curve = F.map((v, i) => (i ? 'L' : 'M') + sx(i).toFixed(1) + ' ' + sy(v).toFixed(1)).join(' ')
const area = curve + ` L${X1} ${Y0} L${X0} ${Y0} Z`
function clickAt(e) { const box = e.currentTarget.getBoundingClientRect(); const x = (e.clientX - box.left) / box.width * 440; const i = Math.round((x - X0) / (X1 - X0) * N); if (i >= 0 && i <= N) { batch.value = null; restart(i) } }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300" style="cursor: crosshair;" @click="clickAt">
      <path :d="area" style="fill: rgba(92,96,168,0.12); stroke: none;" />
      <path :d="curve" style="fill: none; stroke: #5c60a8; stroke-width: 2.2;" />
      <path :d="`M${X0} ${Y0} H${X1}`" class="pg-axis" />
      <path :d="`M${sx(GI)} ${sy(G) - 26} v14`" style="stroke: #4ba08f; stroke-width: 2; fill: none;" />
      <text :x="sx(GI)" :y="sy(G) - 30" text-anchor="middle" style="font-size: 11px; fill: #4ba08f; font-weight: 700;">{{ t('global maximum', '전역 최댓값') }}</text>
      <circle v-for="(i, k) in st.trail" :key="k" :cx="sx(i)" :cy="sy(F[i])" r="2.2" style="fill: #c2410c; fill-opacity: 0.35;" />
      <circle :cx="sx(st.trail[0])" :cy="sy(F[st.trail[0]])" r="4.5" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5;" />
      <circle :cx="sx(st.i)" :cy="sy(F[st.i])" r="6.5" style="fill: #c2410c; stroke: #ffffff; stroke-width: 1.5;" />
      <text x="220" y="272" text-anchor="middle" style="font-size: 11px; fill: currentColor;">{{ t('state', '상태') }}</text>
      <text x="220" y="292" text-anchor="middle" style="font-size: 10.5px; fill: currentColor; fill-opacity: 0.75;">{{ t('Click on the curve to choose the start state.', '곡선을 클릭하면 시작 상태를 정할 수 있습니다.') }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: algo !== 'hc' }" @click="pick('hc')">{{ t('Hill climbing', '언덕 오르기') }}</button>
        <button :class="{ ghost: algo !== 'sa' }" @click="pick('sa')">{{ t('Simulated annealing', '모의 담금질') }}</button>
      </div>
      <div class="pg-row">
        <label><span>{{ t('Initial temperature T', '초기 온도 T') }}</span><b>{{ T0.toFixed(1) }}</b></label>
        <input type="range" min="0.2" max="3" step="0.1" v-model.number="T0" :disabled="algo !== 'sa'" @input="changed" />
      </div>
      <div class="pg-row">
        <label><span>{{ t('Cooling: T is multiplied by', '냉각: 매 단계 T에 곱하는 값') }}</span><b>{{ cool }}</b></label>
        <input type="range" min="0" max="5" step="1" v-model.number="ci" :disabled="algo !== 'sa'" @input="changed" />
      </div>
      <div class="pg-btns">
        <button @click="step(1)">{{ t('1 step', '1단계') }}</button>
        <button class="alt" @click="run">{{ running ? t('Pause', '일시정지') : t('▶ Run', '▶ 실행') }}</button>
        <button class="ghost" @click="newStart">{{ t('Random start', '무작위 시작') }}</button>
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="runBatch">{{ t('200 runs from random starts', '무작위 시작 200회 실행') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Steps', '단계 수') }}</span><b>{{ st.steps }}</b></div>
        <div><span>{{ t('Temperature T', '온도 T') }}</span><b>{{ algo === 'sa' ? st.T.toFixed(3) : '–' }}</b></div>
        <div><span>{{ t('Current value', '현재 값') }}</span><b>{{ F[st.i].toFixed(2) }} / {{ G.toFixed(2) }}</b></div>
        <div><span>{{ t('Runs that reached the global maximum', '전역 최댓값에 도달한 비율') }}</span><b>{{ batch === null ? '–' : batch + '%' }}</b></div>
      </div>
      <div class="pg-note">{{ t('Hill climbing stops at the nearest peak. Simulated annealing sometimes accepts a downhill move, with probability exp(ΔE / T). Cool quickly (0.9) and it freezes in a local maximum like hill climbing. Cool slowly (0.999) and most runs reach the global maximum.', '언덕 오르기는 가장 가까운 봉우리에서 멈춥니다. 모의 담금질은 exp(ΔE / T)의 확률로 내리막 이동도 받아들입니다. 빠르게 식히면(0.9) 언덕 오르기처럼 국소 최댓값에 갇히고, 천천히 식히면(0.999) 대부분의 실행이 전역 최댓값에 도달합니다.') }}</div>
    </div>
  </div>
</template>
