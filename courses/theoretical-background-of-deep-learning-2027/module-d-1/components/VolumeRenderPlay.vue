<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 광선 하나의 이산 부피 렌더링 (책 식 16.4). 세 구간의 색은 책 예제 16.5.1의 (0.2, 0.9, 0.4), 배경은 검정이다.
const C = [0.2, 0.9, 0.4], t1 = ref(0.5), t2 = ref(2), t3 = ref(1), delta = ref(1)
const tau = computed(() => [t1.value, t2.value, t3.value])
const alpha = computed(() => tau.value.map(v => 1 - Math.exp(-v * delta.value)))
const T = computed(() => { const o = [1]; for (let i = 0; i < 3; i++) o.push(o[i] * (1 - alpha.value[i])); return o })
const w = computed(() => alpha.value.map((a, i) => T.value[i] * a))
const pix = computed(() => w.value.reduce((s, v, i) => s + v * C[i], 0))
const sx = lin(0, 3, 44, 380), sy = lin(0, 1, 150, 22), by = lin(0, 1, 272, 186)
const tr = computed(() => path(Array.from({ length: 181 }, (_, j) => { const u = 3 * j / 180, i = Math.min(2, Math.floor(u)); return [sx(u), sy(T.value[i] * Math.exp(-tau.value[i] * delta.value * (u - i)))] })))
const gray = v => { const g = Math.round(255 * Math.min(1, Math.max(0, v))); return `rgb(${g},${g},${g})` }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 22 V150 H380" />
      <g v-for="i in 3" :key="i">
        <rect :x="sx(i - 1)" y="22" :width="sx(1) - sx(0)" height="128" fill="#5c60a8" :fill-opacity="Math.min(0.35, 0.09 * tau[i - 1])" />
        <rect :x="sx(i - 1) + 30" :y="by(w[i - 1])" width="52" :height="272 - by(w[i - 1])" :fill="gray(C[i - 1])" stroke="#5c60a8" stroke-width="1" />
        <text class="pg-tick" :x="sx(i - 1) + 56" y="288" text-anchor="middle">구간 {{ i }} (색 {{ C[i - 1] }})</text>
        <text class="pg-tick" :x="sx(i - 1) + 56" :y="by(w[i - 1]) - 4" text-anchor="middle">w = {{ w[i - 1].toFixed(3) }}</text>
      </g>
      <path :d="tr" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <path class="pg-axis" d="M44 186 V272 H380" />
      <text class="pg-tick" x="50" y="16">투과율 T(t)  (바탕의 진하기: 밀도)</text>
      <text class="pg-tick" x="40" y="26" text-anchor="end">1</text>
      <text class="pg-tick" x="40" y="153" text-anchor="end">0</text>
      <rect x="392" y="60" width="40" height="40" :fill="gray(pix)" stroke="#5c60a8" stroke-width="1.5" />
      <text class="pg-tick" x="412" y="52" text-anchor="middle">픽셀</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>구간 1의 밀도 τ₁</span><b>{{ t1.toFixed(2) }}</b></label><input type="range" min="0" max="5" step="0.05" v-model.number="t1" /></div>
      <div class="pg-row"><label><span>구간 2의 밀도 τ₂</span><b>{{ t2.toFixed(2) }}</b></label><input type="range" min="0" max="5" step="0.05" v-model.number="t2" /></div>
      <div class="pg-row"><label><span>구간 3의 밀도 τ₃</span><b>{{ t3.toFixed(2) }}</b></label><input type="range" min="0" max="5" step="0.05" v-model.number="t3" /></div>
      <div class="pg-row"><label><span>구간 길이 δ</span><b>{{ delta.toFixed(2) }}</b></label><input type="range" min="0.1" max="2" step="0.05" v-model.number="delta" /></div>
      <div class="pg-out">
        <div><span>픽셀색 Σ w c</span><b>{{ pix.toFixed(3) }}</b></div>
        <div><span>통과 확률 1 − Σ w</span><b>{{ T[3].toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 16.5.1입니다. 구간 1의 밀도를 올리면 뒤 구간의 가중치가 깎입니다. 한 구간의 밀도를 크게 하면 가중치가 그 구간에 몰려 불투명한 표면이 됩니다.</div>
    </div>
  </div>
</template>
