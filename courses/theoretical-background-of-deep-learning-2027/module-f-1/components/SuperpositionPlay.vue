<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 평면(m = 2)에 노름이 같은 특징 n개를 고르게 놓는다. 특징당 차원 D = 1 / sum_j cos^2 (책 식 47.2)와 희소도에 따른 간섭.
const n = ref(3), s = ref(0.9)
const ang = computed(() => Array.from({ length: n.value }, (_, i) => Math.PI * i / n.value * (n.value === 2 ? 1 : 2)))
const D = computed(() => 1 / ang.value.reduce((a, t) => a + Math.cos(t - ang.value[0]) ** 2, 0))
const inter = computed(() => (1 - s.value) * (1 / D.value - 1))
const sx = lin(-1.3, 1.3, 80, 360), sy = lin(-1.3, 1.3, 290, 10)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <circle :cx="sx(0)" :cy="sy(0)" :r="sx(1) - sx(0)" fill="none" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="3 4" />
      <g v-for="(t, i) in ang" :key="i">
        <line :x1="sx(0)" :y1="sy(0)" :x2="sx(Math.cos(t))" :y2="sy(Math.sin(t))" :stroke="i === 0 ? '#c2410c' : '#5c60a8'" stroke-width="2.2" />
        <circle :cx="sx(Math.cos(t))" :cy="sy(Math.sin(t))" r="5" :fill="i === 0 ? '#c2410c' : '#5c60a8'" />
      </g>
      <text class="pg-tick" x="432" y="20" text-anchor="end">은닉 차원 m = 2</text>
      <text class="pg-tick" x="432" y="36" text-anchor="end" fill="#c2410c">주황: 살펴보는 특징</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>특징의 수 n</span><b>{{ n }}</b></label><input type="range" min="2" max="8" step="1" v-model.number="n" /></div>
      <div class="pg-row"><label><span>희소도 s (꺼져 있을 확률)</span><b>{{ s.toFixed(2) }}</b></label><input type="range" min="0" max="0.99" step="0.01" v-model.number="s" /></div>
      <div class="pg-out">
        <div><span>특징당 차원 D</span><b>{{ D.toFixed(3) }}</b></div>
        <div><span>모든 특징의 D의 합</span><b>{{ (n * D).toFixed(2) }}</b></div>
        <div><span>다른 특징이 함께 켜질 확률</span><b>{{ (1 - s ** (n - 1)).toFixed(3) }}</b></div>
        <div><span>기대 간섭 (1 − s) Σ cos²</span><b>{{ inter.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">n = 2이면 직교라 D = 1입니다. n이 3 이상이면 D = 2 / n이고 합은 언제나 은닉 차원 2입니다. 차원을 나눠 쓰는 것입니다. 희소도를 올리면 같은 배치에서 간섭이 실제로 일어나는 빈도가 줄어듭니다. 희소성이 용량을 삽니다. 고른 배치는 이 그림의 가정입니다.</div>
    </div>
  </div>
</template>
