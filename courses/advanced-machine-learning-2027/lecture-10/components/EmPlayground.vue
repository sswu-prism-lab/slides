<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, contour } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const seed = ref(1), K = 2
const X = computed(() => { const r = rng(seed.value * 6151); const pts = []; for (let i = 0; i < 70; i++) { const a = normal(r), b = normal(r); pts.push([-1.2 + 0.7 * a, -0.8 + 0.5 * a + 0.5 * b]) } for (let i = 0; i < 70; i++) { const a = normal(r), b = normal(r); pts.push([1.3 + 0.6 * a, 1.0 - 0.3 * a + 0.6 * b]) } return pts })
const init = () => ({ mu: [[-1.5, 1.5], [1.5, -1.5]], S: [[1, 0, 1], [1, 0, 1]], pi: [0.5, 0.5], R: null, steps: 0, next: 'E' })
const st = ref(init())
const dens = (x, mu, S) => { const [a, b, d] = S, det = a * d - b * b, dx = x[0] - mu[0], dy = x[1] - mu[1]; return Math.exp(-0.5 * (d * dx * dx - 2 * b * dx * dy + a * dy * dy) / det) / (2 * Math.PI * Math.sqrt(det)) }
const loglik = computed(() => X.value.reduce((s, x) => s + Math.log(st.value.pi.reduce((a, p, k) => a + p * dens(x, st.value.mu[k], st.value.S[k]), 0)), 0))
function eStep() { const s = st.value; const R = X.value.map(x => { const w = s.pi.map((p, k) => p * dens(x, s.mu[k], s.S[k])), z = w[0] + w[1]; return w.map(v => v / z) }); st.value = { ...s, R, next: 'M', steps: s.steps + 1 } }
function mStep() {
  const s = st.value; if (!s.R) return; const mu = [], S = [], pi = []
  for (let k = 0; k < K; k++) {
    const Nk = s.R.reduce((a, r) => a + r[k], 0), m = [0, 0]
    X.value.forEach((x, n) => { m[0] += s.R[n][k] * x[0]; m[1] += s.R[n][k] * x[1] }); m[0] /= Nk; m[1] /= Nk
    let a = 0, b = 0, d = 0; X.value.forEach((x, n) => { const dx = x[0] - m[0], dy = x[1] - m[1], r = s.R[n][k]; a += r * dx * dx; b += r * dx * dy; d += r * dy * dy })
    mu.push(m); S.push([a / Nk + 1e-6, b / Nk, d / Nk + 1e-6]); pi.push(Nk / X.value.length)
  }
  st.value = { ...s, mu, S, pi, next: 'E', steps: s.steps + 1 }
}
function run() { for (let i = 0; i < 10; i++) { eStep(); mStep() } }
function reset(newData) { if (newData) seed.value++; st.value = init() }
const sx = lin(-3.5, 3.5, 34, 430), sy = lin(-3, 3, 276, 10), col = ['#c2410c', '#5c60a8']
const mix = r => { const c = [[194, 65, 12], [92, 96, 168]]; return 'rgb(' + [0, 1, 2].map(i => Math.round(r[0] * c[0][i] + r[1] * c[1][i])).join(',') + ')' }
const ell = k => contour(st.value.mu[k], st.value.S[k], 1, sx, sy)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="em-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <g clip-path="url(#em-clip)">
        <circle v-for="(x, n) in X" :key="n" :cx="sx(x[0])" :cy="sy(x[1])" r="3.2" :fill="st.R ? mix(st.R[n]) : '#9aa0a6'" />
        <g v-for="k in [0, 1]" :key="'e' + k">
          <path :d="ell(k)" fill="none" :stroke="col[k]" stroke-width="2.2" />
          <path :d="`M${sx(st.mu[k][0]) - 5} ${sy(st.mu[k][1]) - 5} l10 10 m0 -10 l-10 10`" :stroke="col[k]" stroke-width="2.5" />
        </g>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: st.next !== 'E' }" @click="eStep">{{ t('E step', 'E 단계') }}</button>
        <button :class="{ ghost: st.next !== 'M' }" class="alt" @click="mStep">{{ t('M step', 'M 단계') }}</button>
        <button @click="run">{{ t('Run 10 iterations', '10회 반복') }}</button>
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="reset(false)">{{ t('Reset', '초기화') }}</button>
        <button class="ghost" @click="reset(true)">{{ t('New data', '새 데이터') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Steps taken', '진행한 단계') }}</span><b>{{ st.steps }}</b></div>
        <div><span>{{ t('Log likelihood', '로그 가능도') }}</span><b>{{ loglik.toFixed(2) }}</b></div>
        <div><span>π</span><b>{{ st.pi.map(p => p.toFixed(2)).join(', ') }}</b></div>
      </div>
      <div class="pg-note">{{ t('E step: recolour each point by its responsibilities, parameters fixed. M step: move the means and covariances, responsibilities fixed. The log likelihood changes only in the M step and never decreases.', 'E 단계: 매개변수를 고정하고 각 점을 책임값에 따라 다시 색칠합니다. M 단계: 책임값을 고정하고 평균과 공분산을 옮깁니다. 로그 가능도는 M 단계에서만 변하며 감소하지 않습니다.') }}</div>
    </div>
  </div>
</template>
