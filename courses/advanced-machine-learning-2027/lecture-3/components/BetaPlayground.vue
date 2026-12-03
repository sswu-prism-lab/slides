<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path, lgamma } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const a0 = ref(2), b0 = ref(2), m = ref(0), l = ref(0)
const pdf = (a, b) => mu => Math.exp((a - 1) * Math.log(mu) + (b - 1) * Math.log(1 - mu) + lgamma(a + b) - lgamma(a) - lgamma(b))
const grid = Array.from({ length: 199 }, (_, i) => (i + 1) / 200)
const prior = computed(() => grid.map(pdf(a0.value, b0.value)))
const post = computed(() => grid.map(pdf(a0.value + m.value, b0.value + l.value)))
const ymax = computed(() => Math.max(3, ...post.value, ...prior.value) * 1.05)
const sx = lin(0, 1, 34, 430)
const line = vals => { const sy = lin(0, ymax.value, 276, 10); return path(vals.map((v, i) => [sx(grid[i]), sy(v)])) }
const mean = computed(() => (a0.value + m.value) / (a0.value + b0.value + m.value + l.value))
const mle = computed(() => (m.value + l.value ? (m.value / (m.value + l.value)).toFixed(3) : '–'))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 10 V276 H430" />
      <text class="pg-tick" x="34" y="290" text-anchor="middle">0</text><text class="pg-tick" x="430" y="290" text-anchor="end">1</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">μ</text>
      <path :d="line(prior)" fill="none" stroke="#4ba08f" stroke-width="2" stroke-dasharray="5 4" />
      <path :d="line(post)" fill="none" stroke="#c2410c" stroke-width="2.4" />
      <line :x1="sx(mean)" :x2="sx(mean)" y1="10" y2="276" stroke="#5c60a8" stroke-width="1" stroke-dasharray="2 3" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Prior', '사전 분포') }} a <b>{{ a0 }}</b></label><input type="range" min="0.5" max="10" step="0.5" v-model.number="a0" /></div>
      <div class="pg-row"><label>{{ t('Prior', '사전 분포') }} b <b>{{ b0 }}</b></label><input type="range" min="0.5" max="10" step="0.5" v-model.number="b0" /></div>
      <div class="pg-btns">
        <button @click="m++">{{ t('Observe x = 1', 'x = 1 관측') }}</button>
        <button class="alt" @click="l++">{{ t('Observe x = 0', 'x = 0 관측') }}</button>
        <button class="ghost" @click="m = 0; l = 0">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Observations', '관측') }} (m, l)</span><b>({{ m }}, {{ l }})</b></div>
        <div><span>{{ t('Posterior', '사후 분포') }}</span><b>Beta({{ a0 + m }}, {{ b0 + l }})</b></div>
        <div><span>{{ t('Posterior mean', '사후 평균') }}</span><b>{{ mean.toFixed(3) }}</b></div>
        <div><span>μ<sub>ML</sub> = m / (m + l)</span><b>{{ mle }}</b></div>
      </div>
      <div class="pg-legend"><span><i style="border-color:#4ba08f"></i>{{ t('prior', '사전 분포') }}</span><span><i style="border-color:#c2410c"></i>{{ t('posterior', '사후 분포') }}</span></div>
      <div class="pg-note">{{ t('Each observation adds one to a or b. With few data the prior matters; with many the posterior sharpens around the ML value.', '관측 하나마다 a 또는 b가 1씩 늘어납니다. 데이터가 적으면 사전 분포의 영향이 크고, 많아지면 사후 분포가 ML 값 주변으로 뾰족해집니다.') }}</div>
    </div>
  </div>
</template>
