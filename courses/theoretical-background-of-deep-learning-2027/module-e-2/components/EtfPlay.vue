<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng } from './pgutil.js'
// 평면(d = 2)에 놓은 K개의 클래스 평균. 전역 평균을 빼고 정규화한 뒤 쌍 코사인의 평균, 산포, 최댓값을 잰다 (책 23.2절).
const K = ref(5), jit = ref(0)
const r0 = rng(3), OFF = Array.from({ length: 10 }, () => 1.4 * (r0() - 0.5))
const st = computed(() => {
  const pts = Array.from({ length: K.value }, (_, i) => { const t = 2 * Math.PI * i / K.value + jit.value * OFF[i]; return [Math.cos(t), Math.sin(t)] })
  const m = [0, 1].map(a => pts.reduce((s, p) => s + p[a], 0) / K.value)
  const u = pts.map(p => { const v = [p[0] - m[0], p[1] - m[1]], nn = Math.hypot(v[0], v[1]) || 1; return [v[0] / nn, v[1] / nn] })
  const cs = []; for (let i = 0; i < K.value; i++) for (let j = i + 1; j < K.value; j++) cs.push(u[i][0] * u[j][0] + u[i][1] * u[j][1])
  const mean = cs.reduce((a, b) => a + b, 0) / cs.length, sd = Math.sqrt(cs.reduce((a, b) => a + (b - mean) ** 2, 0) / cs.length)
  return { pts, m, mean, sd, max: Math.max(...cs) }
})
const sx = lin(-1.3, 1.3, 80, 360), sy = lin(-1.3, 1.3, 290, 10)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <circle :cx="sx(0)" :cy="sy(0)" :r="sx(1) - sx(0)" fill="none" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="3 4" />
      <g v-for="(p, i) in st.pts" :key="i">
        <line :x1="sx(st.m[0])" :y1="sy(st.m[1])" :x2="sx(p[0])" :y2="sy(p[1])" stroke="#5c60a8" stroke-width="1.6" />
        <circle :cx="sx(p[0])" :cy="sy(p[1])" r="6" fill="#5c60a8" />
      </g>
      <circle :cx="sx(st.m[0])" :cy="sy(st.m[1])" r="5" fill="#c2410c" />
      <text class="pg-tick" x="432" y="20" text-anchor="end" fill="#5c60a8">파랑: 클래스 평균</text>
      <text class="pg-tick" x="432" y="36" text-anchor="end" fill="#c2410c">주황: 전역 평균</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>클래스 수 K</span><b>{{ K }}</b></label><input type="range" min="2" max="10" step="1" v-model.number="K" /></div>
      <div class="pg-row"><label><span>배치를 흩뜨리기</span><b>{{ jit.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="jit" /></div>
      <div class="pg-out">
        <div><span>단체 ETF의 값 −1 / (K − 1)</span><b>{{ (-1 / (K - 1)).toFixed(3) }}</b></div>
        <div><span>평균 쌍 코사인</span><b>{{ st.mean.toFixed(3) }}</b></div>
        <div><span>쌍 코사인의 표준편차</span><b>{{ st.sd.toFixed(3) }}</b></div>
        <div><span>최대 쌍 코사인</span><b>{{ st.max.toFixed(3) }}</b></div>
        <div><span>ETF에 필요한 최소 차원</span><b>{{ K - 1 }}</b></div>
      </div>
      <div class="pg-note">K가 3을 넘으면 평면에는 ETF가 없습니다. 그런데도 평균 쌍 코사인은 ETF의 값과 같거나 가깝습니다. 전역 평균을 뺐기 때문입니다. 차이는 표준편차와 최댓값에 나타납니다. ETF라면 표준편차가 0이고 최댓값이 평균과 같습니다. K = 10이면 최댓값이 0.809입니다.</div>
    </div>
  </div>
</template>
