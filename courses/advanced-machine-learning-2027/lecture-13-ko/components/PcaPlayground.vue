<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin, eig2 } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const angle = ref(0), seed = ref(1)
const X = computed(() => { const r = rng(seed.value * 9973), th = 0.2 + 1.2 * r(); const pts = Array.from({ length: 70 }, () => { const a = 1.5 * normal(r), b = 0.45 * normal(r); return [a * Math.cos(th) - b * Math.sin(th), a * Math.sin(th) + b * Math.cos(th)] }); const m = [0, 1].map(j => pts.reduce((s, p) => s + p[j], 0) / pts.length); return pts.map(p => [p[0] - m[0], p[1] - m[1]]) })
const S = computed(() => { const n = X.value.length; let a = 0, b = 0, d = 0; for (const p of X.value) { a += p[0] * p[0]; b += p[0] * p[1]; d += p[1] * p[1] } return [a / n, b / n, d / n] })
const e = computed(() => eig2(...S.value))
const u = computed(() => [Math.cos(angle.value * Math.PI / 180), Math.sin(angle.value * Math.PI / 180)])
const varU = computed(() => { const [a, b, d] = S.value, [c, s] = u.value; return a * c * c + 2 * b * c * s + d * s * s })
const total = computed(() => S.value[0] + S.value[2])
const best = computed(() => ((e.value.angle * 180 / Math.PI) % 180 + 180) % 180)
// equal scale on both axes so that the projections look perpendicular
const sx = lin(-4.5, 4.5, 34, 430), sy = lin(-3.02, 3.02, 276, 10)
const proj = p => { const c = p[0] * u.value[0] + p[1] * u.value[1]; return [c * u.value[0], c * u.value[1]] }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="pca-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <g clip-path="url(#pca-clip)">
        <line :x1="sx(-6 * u[0])" :y1="sy(-6 * u[1])" :x2="sx(6 * u[0])" :y2="sy(6 * u[1])" stroke="#c2410c" stroke-width="2.2" />
        <g v-for="(p, i) in X" :key="i">
          <line :x1="sx(p[0])" :y1="sy(p[1])" :x2="sx(proj(p)[0])" :y2="sy(proj(p)[1])" stroke="#9aa0a6" stroke-width="0.8" />
          <circle :cx="sx(proj(p)[0])" :cy="sy(proj(p)[1])" r="2.2" fill="#c2410c" />
          <circle :cx="sx(p[0])" :cy="sy(p[1])" r="3.2" fill="#5c60a8" />
        </g>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Direction of u₁', 'u₁의 방향') }} <b>{{ angle }}°</b></label><input type="range" min="0" max="180" step="1" v-model.number="angle" /></div>
      <div class="pg-btns">
        <button @click="angle = Math.round(best)">{{ t('Jump to the principal axis', '주축으로 이동') }}</button>
        <button class="ghost" @click="seed++">{{ t('New data', '새 데이터') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Projected variance', '사영된 분산') }} u₁ᵀSu₁</span><b>{{ varU.toFixed(3) }}</b></div>
        <div><span>{{ t('Reconstruction error', '재구성 오차') }} J</span><b>{{ (total - varU).toFixed(3) }}</b></div>
        <div><span>{{ t('Sum (total variance)', '합 (전체 분산)') }}</span><b>{{ total.toFixed(3) }}</b></div>
        <div><span>λ₁, λ₂</span><b>{{ e.l1.toFixed(3) }}, {{ e.l2.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">{{ t('The grey segments are the reconstruction errors. Projected variance plus error is constant, so maximizing one minimizes the other. At the best angle they equal λ₁ and λ₂.', '회색 선분이 재구성 오차입니다. 사영된 분산과 오차의 합은 일정하므로, 한쪽을 최대화하면 다른 쪽이 최소화됩니다. 최적 각도에서 두 값은 λ₁, λ₂와 같아집니다.') }}</div>
    </div>
  </div>
</template>
