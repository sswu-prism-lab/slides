<script setup lang="ts">
// AI융합개론 W4 · Two-armed bandit: a fixed "instinct" strategy vs a learning strategy,
// in an environment that may or may not change.
import { computed, reactive, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const P_GOOD = 0.7
const P_BAD = 0.3
const period = ref(0) // 0: the environment never changes
const eps = ref(0.1)

// probability that arm k (0 = A, 1 = B) pays at time step n
function prob(k: number, n: number): number {
  const swapped = period.value > 0 && Math.floor(n / period.value) % 2 === 1
  const aGood = !swapped
  return (k === 0) === aGood ? P_GOOD : P_BAD
}

// ---------- manual play ----------
const man = reactive({ n: 0, pulls: [0, 0], wins: [0, 0], last: -1, lastR: 0 })
const reveal = ref(false)
function pull(k: number) {
  const r = Math.random() < prob(k, man.n) ? 1 : 0
  man.pulls[k]++
  man.wins[k] += r
  man.last = k
  man.lastR = r
  man.n++
}
function resetManual() {
  man.n = 0
  man.pulls = [0, 0]
  man.wins = [0, 0]
  man.last = -1
  reveal.value = false
}
const rate = (k: number) => (man.pulls[k] ? Math.round((man.wins[k] / man.pulls[k]) * 100) + '%' : '-')
const manTotal = computed(() => man.wins[0] + man.wins[1])

// ---------- strategy comparison ----------
const STEPS = 300
const RUNS = 300
const result = ref<number[] | null>(null)

function simulate() {
  const sum = [0, 0, 0]
  for (let run = 0; run < RUNS; run++) {
    // 0: instinct (always arm A), 1: learner (epsilon-greedy), 2: random
    const q = [0.5, 0.5]
    for (let n = 0; n < STEPS; n++) {
      sum[0] += Math.random() < prob(0, n) ? 1 : 0
      const explore = Math.random() < eps.value
      const k = explore ? (Math.random() < 0.5 ? 0 : 1) : q[0] >= q[1] ? 0 : 1
      const r = Math.random() < prob(k, n) ? 1 : 0
      q[k] += 0.3 * (r - q[k]) // recent results count more, so the estimate can follow a change
      sum[1] += r
      const kr = Math.random() < 0.5 ? 0 : 1
      sum[2] += Math.random() < prob(kr, n) ? 1 : 0
    }
  }
  result.value = sum.map((s) => s / (RUNS * STEPS))
}
const names = computed(() => [
  t('본능: 항상 A', 'Instinct: always A'),
  t('학습: 해 보고 고친다', 'Learning: try and adjust'),
  t('무작위', 'Random'),
])
function changed() {
  result.value = null
  resetManual()
}
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('두 팔 슬롯머신: 본능과 학습', 'Two-armed bandit: instinct vs. learning') }}</div>

    <div class="pg-controls">
      <label>
        {{ t('환경', 'Environment') }}
        <select v-model.number="period" @change="changed">
          <option :value="0">{{ t('변하지 않는다', 'never changes') }}</option>
          <option :value="100">{{ t('100번마다 좋은 팔이 바뀐다', 'the good arm switches every 100 pulls') }}</option>
          <option :value="30">{{ t('30번마다 좋은 팔이 바뀐다', 'the good arm switches every 30 pulls') }}</option>
        </select>
      </label>
    </div>

    <div class="bd-sub">{{ t('① 직접 당겨 보기', '① Pull the arms yourself') }}</div>
    <div class="pg-controls">
      <button class="pg-btn primary" @click="pull(0)">{{ t('팔 A 당기기', 'Pull arm A') }}</button>
      <button class="pg-btn primary" @click="pull(1)">{{ t('팔 B 당기기', 'Pull arm B') }}</button>
      <button class="pg-btn" @click="resetManual">{{ t('처음으로', 'Reset') }}</button>
      <button class="pg-btn" @click="reveal = !reveal">{{ t('당첨 확률 보기', 'Show the odds') }}</button>
    </div>
    <div class="pg-math">
      <div v-if="man.last < 0">{{ t('어느 팔이 더 좋은지 모릅니다. 당겨 보며 알아내세요.', 'You do not know which arm is better. Find out by pulling.') }}</div>
      <div v-else>
        {{ t('방금', 'Last pull') }}: {{ man.last === 0 ? 'A' : 'B' }} →
        <b>{{ man.lastR ? t('당첨 (+1)', 'win (+1)') : t('꽝 (0)', 'nothing (0)') }}</b>
      </div>
      <div>A: {{ man.pulls[0] }}{{ t('번 중', ' pulls,') }} {{ man.wins[0] }}{{ t('번 당첨', ' wins') }} ({{ rate(0) }}) · B: {{ man.pulls[1] }}{{ t('번 중', ' pulls,') }} {{ man.wins[1] }}{{ t('번 당첨', ' wins') }} ({{ rate(1) }})</div>
      <div>{{ t('합계', 'Total') }}: {{ man.n }}{{ t('번 당겨', ' pulls,') }} {{ manTotal }}{{ t('점', ' points') }}</div>
      <div v-if="reveal">{{ t('지금 당첨 확률', 'Odds right now') }}: A {{ Math.round(prob(0, man.n) * 100) }}%, B {{ Math.round(prob(1, man.n) * 100) }}%</div>
    </div>

    <div class="bd-sub">{{ t('② 세 전략 비교하기', '② Compare three strategies') }}</div>
    <div class="pg-controls">
      <label>
        {{ t('탐험 비율', 'exploration rate') }} ε
        <input v-model.number="eps" type="range" min="0" max="1" step="0.05" @input="result = null" />
        <span class="pg-val">{{ eps.toFixed(2) }}</span>
      </label>
      <button class="pg-btn primary" @click="simulate">{{ t('300번씩 당겨 비교', 'Compare over 300 pulls') }}</button>
    </div>
    <table v-if="result" class="bd">
      <tbody>
        <tr v-for="(v, k) in result" :key="k">
          <td>{{ names[k] }}</td>
          <td>
            <div class="bar-wrap"><div class="bar" :class="'b' + k" :style="{ width: v * 100 + '%' }"></div></div>
            <span class="mono">{{ (v * 100).toFixed(1) }}%</span>
          </td>
        </tr>
      </tbody>
    </table>
    <div class="pg-note">
      {{ t('막대는 한 번 당길 때 당첨될 비율의 평균입니다(300번 당기기를 300회 반복). "본능"은 처음에 좋았던 팔 A만 당깁니다. "학습"은 ε의 비율로 아무 팔이나 당겨 보고, 나머지는 지금까지 더 좋았던 팔을 당깁니다.',
           'Bars show the average win rate per pull (300 pulls, repeated 300 times). "Instinct" only pulls arm A, which was the good arm at the start. "Learning" pulls a random arm a fraction ε of the time and otherwise pulls the arm that has done better so far.') }}
    </div>
  </div>
</template>

<style scoped>
.bd-sub { font-weight: 700; font-size: 13px; margin: 12px 0 4px; }
.bd { display: table; width: 100%; border-collapse: collapse; font-size: 13px; margin: 6px 0; }
.bd td { border: none; border-bottom: 1px solid var(--vp-c-divider); padding: 5px 8px; background: transparent; }
.bd tr { background: transparent; border: none; }
.mono { font-family: var(--vp-font-family-mono); font-variant-numeric: tabular-nums; }
.bar-wrap { display: inline-block; width: 180px; max-width: 38vw; height: 12px; background: var(--vp-c-bg); border: 1px solid var(--vp-c-divider); border-radius: 6px; overflow: hidden; vertical-align: middle; margin-right: 8px; }
.bar { height: 100%; }
.bar.b0 { background: var(--pg-pos); }
.bar.b1 { background: var(--pg-accent); }
.bar.b2 { background: var(--vp-c-text-3); }
</style>
