<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// The diagnosis network of the lecture. Every posterior is computed exactly by enumerating the 32 worlds.
const V = ['Flu', 'Allergy', 'Fever', 'Cough', 'Absent']
const KO = { Flu: '독감', Allergy: '알레르기', Fever: '열', Cough: '기침', Absent: '결석' }
const POS = { Flu: [150, 44], Allergy: [330, 44], Fever: [80, 150], Cough: [250, 150], Absent: [80, 256] }
const PAR = { Flu: [], Allergy: [], Fever: ['Flu'], Cough: ['Flu', 'Allergy'], Absent: ['Fever'] }
const CPT = { Flu: { '': 0.1 }, Allergy: { '': 0.2 }, Fever: { T: 0.8, F: 0.1 }, Cough: { TT: 0.9, TF: 0.65, FT: 0.6, FF: 0.1 }, Absent: { T: 0.7, F: 0.05 } }
const EDGES = [['Flu', 'Fever'], ['Flu', 'Cough'], ['Allergy', 'Cough'], ['Fever', 'Absent']]
const WORLDS = []
for (let m = 0; m < 32; m++) {
  const w = {}; V.forEach((v, i) => { w[v] = ((m >> i) & 1) === 1 })
  let p = 1
  V.forEach(v => { const q = CPT[v][PAR[v].map(x => (w[x] ? 'T' : 'F')).join('')]; p *= w[v] ? q : 1 - q })
  WORLDS.push({ w, p })
}
const ev = ref({})   // variable -> true / false
function cycle(v) { const e = { ...ev.value }; if (!(v in e)) e[v] = true; else if (e[v]) e[v] = false; else delete e[v]; ev.value = e }
const fits = computed(() => WORLDS.filter(x => Object.keys(ev.value).every(k => x.w[k] === ev.value[k])))
const pe = computed(() => fits.value.reduce((s, x) => s + x.p, 0))
const post = computed(() => { const r = {}; V.forEach(v => { r[v] = pe.value > 0 ? fits.value.filter(x => x.w[v]).reduce((s, x) => s + x.p, 0) / pe.value : 0 }); return r })
const prior = {}; V.forEach(v => { prior[v] = WORLDS.filter(x => x.w[v]).reduce((s, x) => s + x.p, 0) })
const evText = computed(() => Object.keys(ev.value).map(k => (ev.value[k] ? '' : '¬') + t(k, KO[k])).join(', ') || t('none', '없음'))
const edge = ([a, b]) => { const [x1, y1] = POS[a], [x2, y2] = POS[b]; const dx = x2 - x1, dy = y2 - y1, d = Math.hypot(dx, dy); return `M${x1 + dx / d * 30} ${y1 + dy / d * 26} L${x2 - dx / d * 36} ${y2 - dy / d * 32}` }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><marker id="bnp-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #6b7280;" /></marker></defs>
      <path v-for="(e, i) in EDGES" :key="i" :d="edge(e)" marker-end="url(#bnp-arr)" style="stroke: #6b7280; stroke-width: 1.6; fill: none;" />
      <g v-for="v in V" :key="v" :data-node="v" style="cursor: pointer;" @click="cycle(v)">
        <rect :x="POS[v][0] - 56" :y="POS[v][1] - 24" width="112" height="48" rx="10" :style="{ fill: v in ev ? (ev[v] ? '#ecfdf5' : '#fef2f2') : '#eef2ff', stroke: v in ev ? (ev[v] ? '#4ba08f' : '#dc2626') : '#5c60a8', strokeWidth: v in ev ? 3 : 1.4 }" />
        <text :x="POS[v][0]" :y="POS[v][1] - 6" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151; pointer-events: none;">{{ t(v, KO[v]) }}{{ v in ev ? (ev[v] ? ' = T' : ' = F') : '' }}</text>
        <rect :x="POS[v][0] - 46" :y="POS[v][1] + 4" width="92" height="9" rx="3" style="fill: #ffffff; stroke: #9aa0a6; stroke-width: 0.8;" />
        <rect :x="POS[v][0] - 46" :y="POS[v][1] + 4" :width="92 * post[v]" height="9" rx="3" style="fill: #5c60a8;" />
        <text :x="POS[v][0] + 62" :y="POS[v][1] + 12" style="font-size: 11px; font-weight: 700; fill: #c2410c; pointer-events: none;">{{ post[v].toFixed(3) }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button class="ghost" @click="ev = {}">{{ t('No evidence', '증거 없음') }}</button>
        <button class="ghost" @click="ev = { Cough: true }">{{ t('Cough', '기침') }}</button>
        <button class="ghost" @click="ev = { Cough: true, Flu: true }">{{ t('Cough and flu', '기침과 독감') }}</button>
        <button class="ghost" @click="ev = { Absent: true }">{{ t('Absent', '결석') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Evidence', '증거') }}</span><b>{{ evText }}</b></div>
        <div><span>{{ t('P(evidence)', 'P(증거)') }}</span><b>{{ pe.toFixed(4) }}</b></div>
        <div v-for="v in V" :key="v"><span>P({{ t(v, KO[v]) }}){{ t(': prior → posterior', ': 사전 → 사후') }}</span><b>{{ prior[v].toFixed(3) }} → {{ post[v].toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">{{ t('Click a node to observe it: true, then false, then unobserved again. The bar and the number in each node are its probability of being true given all the evidence. Observe a cough and watch both causes rise. Then set Flu to true and watch Allergy fall again: the flu explains the cough away. Does observing Absent change Allergy?', '노드를 클릭하면 관측값을 줍니다. 참, 거짓, 다시 관측 안 함의 순서입니다. 각 노드의 막대와 수는 모든 증거가 주어졌을 때 그 변수가 참일 확률입니다. 기침을 관측하고 두 원인이 모두 올라가는 것을 보세요. 그다음 독감을 참으로 놓으면 알레르기가 다시 내려갑니다. 독감이 기침을 설명해 버리기 때문입니다. 결석을 관측하면 알레르기가 바뀔까요?') }}</div>
    </div>
  </div>
</template>
