<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// eps-DP 아래 공격자의 사후확률 구간 (책 52.3.3항): 사전 승산 o 이면 사후 승산은 [o e^-eps, o e^eps].
const eps = ref(1), prior = ref(0.5)
const post = (p, e) => { const o = p / (1 - p) * Math.exp(e); return o / (1 + o) }
const sx = lin(0, 10, 48, 428), sy = lin(0, 1, 268, 20)
const cur = sgn => path(Array.from({ length: 101 }, (_, i) => { const e = 10 * i / 100; return [sx(e), sy(post(prior.value, sgn * e))] }))
const band = computed(() => cur(1) + ' ' + cur(-1).replace('M', 'L').split(' L').reverse().join(' L').replace(/^L?/, 'L') + ' Z')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <path :d="cur(1)" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <path :d="cur(-1)" fill="none" stroke="#4ba08f" stroke-width="2.2" />
      <path :d="`M48 ${sy(prior)} H428`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="`M${sx(eps)} ${sy(post(prior, eps))} V${sy(post(prior, -eps))}`" stroke="#5c60a8" stroke-width="5" stroke-opacity="0.6" />
      <circle :cx="sx(eps)" :cy="sy(post(prior, eps))" r="5" fill="#c2410c" />
      <circle :cx="sx(eps)" :cy="sy(post(prior, -eps))" r="5" fill="#4ba08f" />
      <text v-for="v in [0, 2, 4, 6, 8, 10]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="44" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">ε</text>
      <text class="pg-tick" x="54" y="14">공격자의 사후확률</text>
      <text class="pg-tick" x="426" :y="sy(prior) - 5" text-anchor="end">사전확률</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>프라이버시 예산 ε</span><b>{{ eps.toFixed(1) }}</b></label><input type="range" min="0" max="10" step="0.1" v-model.number="eps" /></div>
      <div class="pg-row"><label><span>공격자의 사전확률</span><b>{{ prior.toFixed(2) }}</b></label><input type="range" min="0.01" max="0.99" step="0.01" v-model.number="prior" /></div>
      <div class="pg-out">
        <div><span>사후확률의 상한</span><b>{{ post(prior, eps).toFixed(4) }}</b></div>
        <div><span>사후확률의 하한</span><b>{{ post(prior, -eps).toFixed(4) }}</b></div>
        <div><span>승산이 움직이는 배율 e^ε</span><b>{{ Math.exp(eps).toFixed(1) }}</b></div>
      </div>
      <div class="pg-note">세로 막대가 출력을 본 공격자의 믿음이 놓일 수 있는 구간입니다. ε = 0.1이면 사전확률에서 거의 움직이지 못합니다. ε = 1이면 0.5에서 0.73까지, ε = 8이면 0.9997까지입니다. 실무의 큰 ε는 이 정의가 주는 보장으로는 약합니다. 상한은 최악의 공격자에 대한 것입니다.</div>
    </div>
  </div>
</template>
