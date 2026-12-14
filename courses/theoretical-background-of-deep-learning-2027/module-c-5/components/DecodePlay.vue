<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 다음 토큰 분포를 온도, top-k, top-p로 다시 빚는다 (책 32.3.2항). 원래 분포는 고정된 10개 토큰.
const P0 = [0.34, 0.22, 0.14, 0.09, 0.07, 0.05, 0.04, 0.025, 0.015, 0.01], n = P0.length
const T = ref(1), k = ref(10), tp = ref(1)
const out = computed(() => {
  let p = P0.map(v => v ** (1 / T.value)); let z = p.reduce((a, b) => a + b); p = p.map(v => v / z)
  const keep = p.map((_, i) => i < k.value); let c = 0
  if (tp.value < 1) for (let i = 0; i < n; i++) { if (c >= tp.value - 1e-12) keep[i] = false; c += p[i] }
  keep[0] = true
  p = p.map((v, i) => keep[i] ? v : 0); z = p.reduce((a, b) => a + b); return p.map(v => v / z)
})
const ent = p => p.reduce((s, v) => v > 0 ? s - v * Math.log(v) : s, 0)
const sx = lin(0, n, 40, 430), sy = lin(0, 1, 276, 20)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 20 V276 H430" />
      <g v-for="(v, i) in P0" :key="i">
        <rect :x="sx(i) + 4" :y="sy(v)" :width="14" :height="276 - sy(v)" fill="#9aa0a6" fill-opacity="0.7" />
        <rect :x="sx(i) + 20" :y="sy(out[i])" :width="14" :height="276 - sy(out[i])" fill="#5c60a8" />
        <text class="pg-tick" :x="sx(i) + 19" y="290" text-anchor="middle">{{ i + 1 }}</text>
      </g>
      <text v-for="v in [0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" x="36" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="34" text-anchor="end" fill="#9aa0a6">회색: 모델이 준 분포</text>
      <text class="pg-tick" x="426" y="50" text-anchor="end" fill="#5c60a8">파랑: 다시 빚은 분포</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>온도 T</span><b>{{ T.toFixed(2) }}</b></label><input type="range" min="0.1" max="3" step="0.01" v-model.number="T" /></div>
      <div class="pg-row"><label><span>top-k</span><b>{{ k }}</b></label><input type="range" min="1" max="10" step="1" v-model.number="k" /></div>
      <div class="pg-row"><label><span>top-p</span><b>{{ tp.toFixed(2) }}</b></label><input type="range" min="0.05" max="1" step="0.01" v-model.number="tp" /></div>
      <div class="pg-out">
        <div><span>남은 토큰의 수</span><b>{{ out.filter(v => v > 0).length }}</b></div>
        <div><span>엔트로피 (원래 {{ ent(P0).toFixed(3) }})</span><b>{{ ent(out).toFixed(3) }}</b></div>
        <div><span>유효 토큰 수 exp(엔트로피)</span><b>{{ Math.exp(ent(out)).toFixed(2) }}</b></div>
        <div><span>가장 흔한 토큰의 확률</span><b>{{ out[0].toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">온도를 먼저 적용하고 top-k, top-p 순으로 자른 뒤 재정규화합니다. 온도를 0에 가깝게 하면 탐욕 디코딩입니다. top-k는 개수를 고정하고, top-p는 분포가 뾰족할수록 적게 남깁니다. 세 손잡이가 같은 엔트로피를 다른 모양으로 만들 수 있습니다.</div>
    </div>
  </div>
</template>
