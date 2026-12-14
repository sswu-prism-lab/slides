<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin } from './pgutil.js'
// 잡음 z와 데이터 y를 독립으로 짝지을 때와 배치 안에서 최적 배정(1차원에서는 정렬)으로 짝지을 때 (책 식 31.22).
const B = ref(12), seed = ref(1), mode = ref('ind')
const pts = computed(() => { const r = rng(seed.value * 104729 + B.value); const z = [], y = []; for (let i = 0; i < B.value; i++) { z.push(normal(r)); y.push((r() < 0.5 ? -2 : 2) + 0.3 * normal(r)) } return { z, y } })
const pair = m => { const { z, y } = pts.value; if (m === 'ind') return z.map((v, i) => [v, y[i]]); const zs = [...z].sort((p, q) => p - q), ys = [...y].sort((p, q) => p - q); return zs.map((v, i) => [v, ys[i]]) }
const cost = m => pair(m).reduce((s, p) => s + (p[0] - p[1]) ** 2, 0) / B.value
const cross = m => { const P = pair(m); let c = 0; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) if ((P[i][0] - P[j][0]) * (P[i][1] - P[j][1]) < 0) c++; return c }
const sx = lin(0, 1, 34, 420), sy = lin(-3.4, 3.4, 286, 14)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 14 V286 M420 14 V286" />
      <path v-for="(p, i) in pair(mode)" :key="i" :d="`M${sx(0)} ${sy(p[0])} L${sx(1)} ${sy(p[1])}`" stroke="#5c60a8" stroke-width="1.5" stroke-opacity="0.85" />
      <circle v-for="(p, i) in pair(mode)" :key="'z' + i" :cx="sx(0)" :cy="sy(p[0])" r="3.5" fill="#9aa0a6" />
      <circle v-for="(p, i) in pair(mode)" :key="'y' + i" :cx="sx(1)" :cy="sy(p[1])" r="3.5" fill="#4ba08f" />
      <text class="pg-tick" x="38" y="296">t = 0 (잡음 z)</text><text class="pg-tick" x="416" y="296" text-anchor="end">t = 1 (데이터 y)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>배치 크기 B</span><b>{{ B }}</b></label><input type="range" min="2" max="32" step="1" v-model.number="B" /></div>
      <div class="pg-btns"><button :class="{ ghost: mode !== 'ind' }" @click="mode = 'ind'">독립 결합</button><button :class="{ ghost: mode !== 'ot' }" @click="mode = 'ot'">최적 배정</button><button class="alt" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>독립 결합의 평균 제곱 비용</span><b>{{ cost('ind').toFixed(3) }}</b></div>
        <div><span>최적 배정의 평균 제곱 비용</span><b>{{ cost('ot').toFixed(3) }}</b></div>
        <div><span>교차하는 짝의 수: 독립, 최적</span><b>{{ cross('ind') }}, {{ cross('ot') }}</b></div>
      </div>
      <div class="pg-note">같은 점들을 다르게 이었습니다. 독립 결합에서는 직선들이 교차하고, 교차점에서 회귀 목표가 갈립니다. 1차원의 최적 배정은 정렬이라 교차가 없습니다. 배치를 다시 뽑으면 최적 배정의 비용이 흔들립니다. 배치가 작을수록 전역 최적 수송보다 큽니다.</div>
    </div>
  </div>
</template>
