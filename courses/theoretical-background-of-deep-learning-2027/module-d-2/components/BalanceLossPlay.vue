<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 균형 손실 alpha E sum_e rho_e P_e (책 식 17.2, alpha = 1). 토큰 240개의 로짓은 쏠림 s u + 다양성 a eps 로 만든 장난감이다.
const E = 4, T = 240, U = [1.5, 0.5, -0.5, -1.5], s = ref(0.6), a = ref(1)
const r = rng(11), EPS = Array.from({ length: T }, () => U.map(() => normal(r)))
const st = computed(() => {
  const P = new Array(E).fill(0), rho = new Array(E).fill(0)
  for (const e of EPS) {
    const z = U.map((u, i) => s.value * u + a.value * e[i]), m = Math.max(...z), q = z.map(v => Math.exp(v - m)), S = q.reduce((x, y) => x + y)
    q.forEach((v, i) => { P[i] += v / S / T }); rho[z.indexOf(m)] += 1 / T
  }
  const loss = E * rho.reduce((x, v, i) => x + v * P[i], 0), ent = rho.reduce((x, v) => v > 0 ? x - v * Math.log(v) : x, 0)
  const mean = rho.reduce((x, v, i) => x + v * P[i], 0)
  return { P, rho, loss, ent, dead: rho.filter(v => v < 0.02).length, push: rho.map(v => v - mean) }
})
const bx = lin(0, E, 60, 420), sy = lin(0, 1, 250, 24)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 24 V250 H430" />
      <path :d="`M50 ${sy(0.25)} H430`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <g v-for="i in E" :key="i">
        <rect :x="bx(i - 1) + 12" :y="sy(st.rho[i - 1])" width="30" :height="250 - sy(st.rho[i - 1])" fill="#5c60a8" />
        <rect :x="bx(i - 1) + 46" :y="sy(st.P[i - 1])" width="30" :height="250 - sy(st.P[i - 1])" style="fill: #4ba08f; opacity: 0.75" />
        <text class="pg-tick" :x="bx(i - 1) + 44" y="264" text-anchor="middle">전문가 {{ i }}</text>
        <text class="pg-tick" :x="bx(i - 1) + 44" y="280" text-anchor="middle" :fill="st.push[i - 1] > 0 ? '#c2410c' : '#4ba08f'">{{ st.push[i - 1] > 0 ? '확률을 낮춤' : '확률을 높임' }}</text>
      </g>
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="46" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="34" text-anchor="end" fill="#5c60a8">파랑: 배정 비율 ρ (상위 1)</text>
      <text class="pg-tick" x="426" y="50" text-anchor="end" fill="#4ba08f">초록: 라우팅 확률의 평균 P</text>
      <text class="pg-tick" x="426" :y="sy(0.25) - 4" text-anchor="end">균등 1/4</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>한 전문가로의 쏠림 s</span><b>{{ s.toFixed(2) }}</b></label><input type="range" min="0" max="3" step="0.02" v-model.number="s" /></div>
      <div class="pg-row"><label><span>토큰 사이의 다양성 a</span><b>{{ a.toFixed(2) }}</b></label><input type="range" min="0.2" max="3" step="0.02" v-model.number="a" /></div>
      <div class="pg-out">
        <div><span>균형 손실 E Σ ρ P (최소 1)</span><b>{{ st.loss.toFixed(3) }}</b></div>
        <div><span>배정의 엔트로피 (최대 1.386)</span><b>{{ st.ent.toFixed(3) }}</b></div>
        <div><span>배정이 2% 아래인 전문가</span><b>{{ st.dead }}</b></div>
      </div>
      <div class="pg-note">쏠림을 키우면 배정이 한 전문가에 몰리고 손실이 1에서 멀어집니다. 막대 아래의 글은 명제 17.2.1(ii)의 기울기 방향입니다. 배정을 평균보다 많이 받은 전문가의 확률을 낮춥니다. 배정 ρ는 확률의 평균 P보다 더 쏠립니다. 승자가 다 가져가기 때문입니다.</div>
    </div>
  </div>
</template>
