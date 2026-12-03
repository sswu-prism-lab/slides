<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, path, contour } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const rho = 0.95, det = 1 - rho * rho
const E = z => 0.5 * (z[0] * z[0] - 2 * rho * z[0] * z[1] + z[1] * z[1]) / det          // E(z) = -ln p~(z)
const grad = z => [(z[0] - rho * z[1]) / det, (z[1] - rho * z[0]) / det]
const logStep = ref(-0.7), mode = ref('rw')
const step = computed(() => Math.pow(10, logStep.value))
let r = rng(12345)
const fresh = () => ({ z: [-2.2, -2.2], trace: [[-2.2, -2.2]], n: 0, acc: 0, s1: 0, s2: 0 })
const st = ref(fresh())
function one(s) {
  let zs, logA
  if (mode.value === 'rw') { zs = [s.z[0] + step.value * normal(r), s.z[1] + step.value * normal(r)]; logA = E(s.z) - E(zs) }
  else {                                                                                  // HMC: 15 leapfrog steps of size `step`
    let p = [normal(r), normal(r)]; const H0 = E(s.z) + 0.5 * (p[0] * p[0] + p[1] * p[1]); zs = s.z.slice()
    let g = grad(zs); p = [p[0] - 0.5 * step.value * g[0], p[1] - 0.5 * step.value * g[1]]
    for (let i = 0; i < 15; i++) { zs = [zs[0] + step.value * p[0], zs[1] + step.value * p[1]]; g = grad(zs); const e = i < 14 ? step.value : 0.5 * step.value; p = [p[0] - e * g[0], p[1] - e * g[1]] }
    logA = H0 - (E(zs) + 0.5 * (p[0] * p[0] + p[1] * p[1]))
  }
  if (Number.isFinite(logA) && Math.log(1 - r()) < logA) { s.z = zs; s.acc++ }
  s.n++; s.s1 += s.z[0]; s.s2 += s.z[0] * s.z[0]; s.trace.push(s.z.slice())
}
function run(k) { const s = { ...st.value, trace: st.value.trace.slice() }; for (let i = 0; i < k; i++) one(s); if (s.trace.length > 600) s.trace = s.trace.slice(-600); st.value = s }
function reset() { r = rng(12345); st.value = fresh() }
const sx = lin(-3.2, 3.2, 34, 430), sy = lin(-3.2, 3.2, 276, 10)
const ell = k => contour([0, 0], [1, rho, 1], k, sx, sy)
const variance = computed(() => (st.value.n ? st.value.s2 / st.value.n - (st.value.s1 / st.value.n) ** 2 : 0))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="mh-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <g clip-path="url(#mh-clip)">
        <path v-for="k in [1, 2]" :key="k" :d="ell(k)" fill="none" stroke="#4ba08f" stroke-width="1.8" />
        <path :d="path(st.trace.map(z => [sx(z[0]), sy(z[1])]))" fill="none" stroke="#5c60a8" stroke-width="1" style="stroke-opacity:0.7" />
        <circle :cx="sx(st.z[0])" :cy="sy(st.z[1])" r="4.5" fill="#c2410c" />
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="{ ghost: mode !== 'rw' }" @click="mode = 'rw'; reset()">{{ t('Random walk', '무작위 걸음') }}</button>
        <button :class="{ ghost: mode !== 'hmc' }" @click="mode = 'hmc'; reset()">HMC</button>
      </div>
      <div class="pg-row"><label>{{ mode === 'rw' ? t('Proposal step size', '제안 단계 크기') : t('Leapfrog step size ε', '립프로그 단계 크기 ε') }} <b>{{ step.toFixed(2) }}</b></label><input type="range" min="-1.6" max="0.6" step="0.05" v-model.number="logStep" /></div>
      <div class="pg-btns">
        <button class="alt" @click="run(1)">+1</button><button class="alt" @click="run(20)">+20</button><button class="alt" @click="run(500)">+500</button>
        <button class="ghost" @click="reset">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Iterations', '반복 횟수') }}</span><b>{{ st.n }}</b></div>
        <div><span>{{ t('Acceptance rate', '승인율') }}</span><b>{{ st.n ? (st.acc / st.n).toFixed(2) : '–' }}</b></div>
        <div><span>var(z₁) ({{ t('true value 1', '참값 1') }})</span><b>{{ st.n ? variance.toFixed(2) : '–' }}</b></div>
      </div>
      <div class="pg-note">{{ t('Target: a Gaussian with correlation 0.95 (1σ and 2σ contours). The chain starts in a corner. Compare how many iterations each method needs to cover the long axis, and what a very small or very large step does.', '목표 분포는 상관계수 0.95인 가우시안입니다(1σ, 2σ 등고선). 사슬은 구석에서 출발합니다. 긴 축을 다 덮는 데 각 방법이 몇 번의 반복을 쓰는지, 단계가 아주 작거나 클 때 어떻게 되는지 비교해 보세요.') }}</div>
    </div>
  </div>
</template>
