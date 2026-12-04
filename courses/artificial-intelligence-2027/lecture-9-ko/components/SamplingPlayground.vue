<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const V = ['Flu', 'Allergy', 'Fever', 'Cough', 'Absent']
const PAR = { Flu: [], Allergy: [], Fever: ['Flu'], Cough: ['Flu', 'Allergy'], Absent: ['Fever'] }
const CPT = { Flu: { '': 0.1 }, Allergy: { '': 0.2 }, Fever: { T: 0.8, F: 0.1 }, Cough: { TT: 0.9, TF: 0.65, FT: 0.6, FF: 0.1 }, Absent: { T: 0.7, F: 0.05 } }
const pTrue = (v, s) => CPT[v][PAR[v].map(x => (s[x] ? 'T' : 'F')).join('')]
const EV = { absent: { Absent: true }, both: { Cough: true, Absent: true }, cough: { Cough: true } }
const which = ref('both')
// Exact answer by enumeration, for comparison.
function exact(e) {
  let num = 0, den = 0
  for (let m = 0; m < 32; m++) {
    const w = {}; V.forEach((v, i) => { w[v] = ((m >> i) & 1) === 1 })
    if (!Object.keys(e).every(k => w[k] === e[k])) continue
    let p = 1; V.forEach(v => { const q = pTrue(v, w); p *= w[v] ? q : 1 - q })
    den += p; if (w.Flu) num += p
  }
  return { post: num / den, pe: den }
}
// A small seeded random generator, so that every run of the playground is the same.
function mulberry32(a) { return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296 } }
let rndR = mulberry32(1), rndW = mulberry32(2)
const st = ref({ n: 0, kept: 0, keptFlu: 0, wAll: 0, wFlu: 0, hist: [] })
function reset() { rndR = mulberry32(1); rndW = mulberry32(2); st.value = { n: 0, kept: 0, keptFlu: 0, wAll: 0, wFlu: 0, hist: [] } }
function setEv(k) { which.value = k; reset() }
function run(count) {
  const e = EV[which.value]; const s = { ...st.value, hist: [...st.value.hist] }
  for (let i = 0; i < count; i++) {
    const a = {}; V.forEach(v => { a[v] = rndR() < pTrue(v, a) })
    if (Object.keys(e).every(k => a[k] === e[k])) { s.kept++; if (a.Flu) s.keptFlu++ }
    const b = {}; let w = 1
    V.forEach(v => { if (v in e) { b[v] = e[v]; w *= e[v] ? pTrue(v, b) : 1 - pTrue(v, b) } else b[v] = rndW() < pTrue(v, b) })
    s.wAll += w; if (b.Flu) s.wFlu += w
    s.n++
    if (s.n % 25 === 0) s.hist.push([s.n, s.kept ? s.keptFlu / s.kept : null, s.wAll ? s.wFlu / s.wAll : null])
  }
  st.value = s
}
const ex = computed(() => exact(EV[which.value]))
const rej = computed(() => (st.value.kept ? st.value.keptFlu / st.value.kept : null))
const lw = computed(() => (st.value.wAll ? st.value.wFlu / st.value.wAll : null))
const X0 = 44, Y0 = 20, W = 380, H = 220
const nMax = computed(() => Math.max(500, st.value.n))
const px = n => X0 + (n / nMax.value) * W, py = v => Y0 + (1 - v) * H
const line = k => st.value.hist.filter(h => h[k] !== null).map((h, i) => (i ? 'L' : 'M') + px(h[0]).toFixed(1) + ' ' + py(h[k]).toFixed(1)).join(' ')
const f3 = v => (v === null ? '–' : v.toFixed(3))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 280">
      <path :d="`M${X0} ${Y0} L${X0} ${Y0 + H} L${X0 + W} ${Y0 + H}`" class="pg-axis" />
      <g v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v"><path :d="`M${X0 - 4} ${py(v)} L${X0 + W} ${py(v)}`" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;" /><text :x="X0 - 8" :y="py(v) + 3.5" text-anchor="end" class="pg-tick">{{ v }}</text></g>
      <text :x="X0 + W" :y="Y0 + H + 16" text-anchor="end" class="pg-tick">{{ nMax.toLocaleString('en-US') }} {{ t('samples', '표본') }}</text>
      <text :x="X0" :y="Y0 + H + 16" class="pg-tick">0</text>
      <path :d="`M${X0} ${py(ex.post)} L${X0 + W} ${py(ex.post)}`" style="stroke: #111827; stroke-width: 1.4; stroke-dasharray: 5 4; fill: none;" />
      <path :d="line(1)" style="stroke: #c2410c; stroke-width: 2; fill: none;" />
      <path :d="line(2)" style="stroke: #5c60a8; stroke-width: 2; fill: none;" />
      <text :x="X0 + 6" :y="Y0 + 10" class="pg-tick">P({{ t('flu', '독감') }} | {{ t('evidence', '증거') }})</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: which !== 'cough' }" @click="setEv('cough')">{{ t('Evidence: cough', '증거: 기침') }}</button>
        <button :class="{ ghost: which !== 'absent' }" @click="setEv('absent')">{{ t('Evidence: absent', '증거: 결석') }}</button>
        <button :class="{ ghost: which !== 'both' }" @click="setEv('both')">{{ t('Evidence: cough and absent', '증거: 기침과 결석') }}</button>
      </div>
      <div class="pg-btns">
        <button class="alt" @click="run(100)">{{ t('+100 samples', '표본 +100') }}</button>
        <button class="alt" @click="run(1000)">{{ t('+1000 samples', '표본 +1000') }}</button>
        <button class="ghost" @click="reset()">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-legend"><span><i style="border-color: #c2410c;"></i>{{ t('rejection sampling', '기각 표집') }}</span><span><i style="border-color: #5c60a8;"></i>{{ t('likelihood weighting', '가능도 가중') }}</span><span><i style="border-color: #111827; border-top-style: dashed;"></i>{{ t('exact', '정확한 값') }}</span></div>
      <div class="pg-out">
        <div><span>{{ t('Samples generated', '생성한 표본') }}</span><b>{{ st.n.toLocaleString('en-US') }}</b></div>
        <div><span>{{ t('Kept by rejection sampling', '기각 표집에서 남은 표본') }}</span><b>{{ st.kept.toLocaleString('en-US') }}</b></div>
        <div><span>{{ t('Rejection sampling', '기각 표집') }}</span><b>{{ f3(rej) }}</b></div>
        <div><span>{{ t('Likelihood weighting', '가능도 가중') }}</span><b>{{ f3(lw) }}</b></div>
        <div><span>{{ t('Exact value', '정확한 값') }}</span><b>{{ ex.post.toFixed(3) }}</b></div>
        <div><span>{{ t('P(evidence)', 'P(증거)') }}</span><b>{{ ex.pe.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">{{ t('Both methods estimate P(flu | evidence) from samples of the diagnosis network, and the dashed line is the exact answer. Rejection sampling keeps only the fraction P(evidence) of its samples, so with unlikely evidence its curve starts late and jumps. Compare the three kinds of evidence after 100, 1,000, and 5,000 samples.', '두 방법 모두 진단 네트워크의 표본으로 P(독감 | 증거)를 추정하고, 점선은 정확한 답입니다. 기각 표집은 표본 중 P(증거)의 비율만 남기므로, 증거가 드물면 곡선이 늦게 시작하고 크게 흔들립니다. 세 가지 증거에 대해 표본 100개, 1,000개, 5,000개 이후를 비교해 보세요.') }}</div>
    </div>
  </div>
</template>
