<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, clamp, path, lstsq } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const M = ref(3), lnLam = ref(-41), seed = ref(1)
const N = 10
const data = computed(() => { const r = rng(seed.value * 7919); return Array.from({ length: N }, (_, n) => { const x = n / (N - 1); return [x, Math.sin(2 * Math.PI * x) + 0.3 * normal(r)] }) })
const test = computed(() => { const r = rng(seed.value * 104729 + 1); return Array.from({ length: 100 }, () => { const x = r(); return [x, Math.sin(2 * Math.PI * x) + 0.3 * normal(r)] }) })
const lam = computed(() => (lnLam.value <= -41 ? 0 : Math.exp(lnLam.value)))
const feats = x => Array.from({ length: M.value + 1 }, (_, j) => x ** j)
const w = computed(() => lstsq(data.value.map(d => feats(d[0])), data.value.map(d => d[1]), lam.value))
const y = x => feats(x).reduce((s, f, j) => s + f * w.value[j], 0)
const rms = pts => Math.sqrt(pts.reduce((s, d) => s + (y(d[0]) - d[1]) ** 2, 0) / pts.length)
const sx = lin(0, 1, 34, 430), sy = lin(-1.7, 1.7, 276, 10)
const curve = f => path(Array.from({ length: 201 }, (_, i) => [sx(i / 200), sy(clamp(f(i / 200), -5, 5))]))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="pf-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <text class="pg-tick" x="34" y="290" text-anchor="middle">0</text><text class="pg-tick" x="430" y="290" text-anchor="end">1</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">x</text><text class="pg-tick" x="28" y="147" text-anchor="end">0</text>
      <g clip-path="url(#pf-clip)">
        <path :d="curve(x => Math.sin(2 * Math.PI * x))" fill="none" stroke="#4ba08f" stroke-width="2" />
        <path :d="curve(y)" fill="none" stroke="#c2410c" stroke-width="2.2" />
        <circle v-for="(d, i) in data" :key="i" :cx="sx(d[0])" :cy="sy(d[1])" r="4.5" fill="none" stroke="#5c60a8" stroke-width="2" />
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Polynomial order', '다항식 차수') }} M <b>{{ M }}</b></label><input type="range" min="0" max="9" step="1" v-model.number="M" /></div>
      <div class="pg-row"><label>{{ t('Regularization', '정규화') }} ln λ <b>{{ lnLam <= -41 ? t('off', '없음') : lnLam }}</b></label><input type="range" min="-41" max="0" step="1" v-model.number="lnLam" /></div>
      <div class="pg-btns"><button @click="seed++">{{ t('New data', '새 데이터') }}</button></div>
      <div class="pg-out">
        <div><span>E<sub>RMS</sub> ({{ t('training', '훈련') }}, N = {{ N }})</span><b>{{ rms(data).toFixed(3) }}</b></div>
        <div><span>E<sub>RMS</sub> ({{ t('test', '시험') }})</span><b>{{ rms(test).toFixed(3) }}</b></div>
      </div>
      <div class="pg-legend"><span><i style="border-color:#4ba08f"></i>sin(2πx)</span><span><i style="border-color:#c2410c"></i>{{ t('fitted polynomial', '적합된 다항식') }}</span></div>
      <div class="pg-note">{{ t('Raise M to 9 with regularization off: the training error goes to zero while the test error explodes. Then increase ln λ.', '정규화 없이 M을 9까지 올리면 훈련 오차는 0이 되고 시험 오차는 급증합니다. 그다음 ln λ를 키워 보세요.') }}</div>
    </div>
  </div>
</template>
