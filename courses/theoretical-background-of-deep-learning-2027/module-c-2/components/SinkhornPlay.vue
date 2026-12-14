<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 엔트로피 정칙화 최적 수송 (책 식 28.13)을 Sinkhorn 반복으로 푼다. 점과 비용은 책 28.5.4항의 4 x 4 예.
const X = [0, 1, 3, 6], Y = [1, 2, 4, 5], n = 4, le = ref(0)
const eps = computed(() => 10 ** le.value)
const C = X.map(x => Y.map(y => (x - y) ** 2))
const sol = computed(() => {
  const K = C.map(r => r.map(c => Math.exp(-c / eps.value))); let u = new Array(n).fill(1), v = new Array(n).fill(1), it = 0, res = 1
  for (; it < 20000 && res > 1e-9; it++) {
    u = u.map((_, i) => 0.25 / K[i].reduce((s, k, j) => s + k * v[j], 0))
    v = v.map((_, j) => 0.25 / K.reduce((s, r, i) => s + r[j] * u[i], 0))
    res = 0; for (let i = 0; i < n; i++) res += Math.abs(u[i] * K[i].reduce((s, k, j) => s + k * v[j], 0) - 0.25)
  }
  const P = K.map((r, i) => r.map((k, j) => u[i] * k * v[j])); let cost = 0, ent = 0
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { cost += P[i][j] * C[i][j]; if (P[i][j] > 0) ent -= P[i][j] * Math.log(P[i][j]) }
  return { P, cost, it, res, ent }
})
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <g v-for="(r, i) in sol.P" :key="i">
        <g v-for="(p, j) in r" :key="j">
          <rect :x="110 + j * 62" :y="34 + i * 62" width="58" height="58" rx="5" fill="#5c60a8" :fill-opacity="Math.min(1, p / 0.25)" stroke="#9aa0a6" stroke-width="0.6" />
          <text :x="139 + j * 62" :y="68 + i * 62" text-anchor="middle" class="pg-tick" style="font-size: 11px" :fill="p > 0.12 ? '#fff' : 'currentColor'">{{ p.toFixed(3) }}</text>
        </g>
        <text class="pg-tick" x="100" :y="68 + i * 62" text-anchor="end">x = {{ X[i] }}</text>
        <text class="pg-tick" :x="139 + i * 62" y="26" text-anchor="middle">y = {{ Y[i] }}</text>
      </g>
      <text class="pg-tick" x="234" y="296" text-anchor="middle">수송 계획 π (행의 합과 열의 합이 모두 1/4)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>정칙화 세기 ε (로그 눈금)</span><b>{{ eps.toFixed(eps < 1 ? 3 : 2) }}</b></label><input type="range" min="-1" max="1.5" step="0.01" v-model.number="le" /></div>
      <div class="pg-out">
        <div><span>수송 비용 Σ π c</span><b>{{ sol.cost.toFixed(4) }}</b></div>
        <div><span>정확한 최적 비용 (정렬 배정)</span><b>1.0000</b></div>
        <div><span>계획의 엔트로피</span><b>{{ sol.ent.toFixed(3) }}</b></div>
        <div><span>수렴까지의 반복 수</span><b>{{ sol.it }}</b></div>
      </div>
      <div class="pg-note">ε이 크면 계획이 번져 모든 칸에 질량이 퍼지고 비용이 정확한 값보다 큽니다. ε을 줄이면 대각선(정렬 배정)으로 모이고 반복 수가 늘어납니다. 엔트로피의 범위는 log 4 ≈ 1.386(배정)에서 log 16 ≈ 2.773(독립)입니다.</div>
    </div>
  </div>
</template>
