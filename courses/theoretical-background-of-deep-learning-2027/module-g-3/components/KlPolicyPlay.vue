<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// KL 제약 최적 정책 (책 식 55.12): pi* ∝ pi_ref exp(r_hat / beta). 설정은 연습 55.6.1 의 네 응답 밴딧:
// pi_ref = (0.4, 0.3, 0.2, 0.1), 보상 모델 r_hat = (0, 1, 2, 3), 참 보상 r* = (0, 1, 3, -2).
const ref0 = [0.4, 0.3, 0.2, 0.1], rhat = [0, 1, 2, 3], rstar = [0, 1, 3, -2]
const lb = ref(1)
const beta = computed(() => 10 ** lb.value)
const pol = b => { const w = ref0.map((q, i) => q * Math.exp((rhat[i] - 3) / b)); const z = w.reduce((a, c) => a + c, 0); return w.map(v => v / z) }
const stat = b => { const p = pol(b); return { p, kl: p.reduce((a, v, i) => a + (v > 0 ? v * Math.log(v / ref0[i]) : 0), 0), proxy: p.reduce((a, v, i) => a + v * rhat[i], 0), truth: p.reduce((a, v, i) => a + v * rstar[i], 0) } }
const cur = computed(() => stat(beta.value))
const grid = Array.from({ length: 121 }, (_, k) => stat(10 ** (2 - 3.5 * k / 120)))
const sx = lin(0, 2.4, 240, 428), sy = lin(-2, 3, 268, 30)
const best = grid.reduce((a, g) => g.truth > a.truth ? g : a, grid[0])
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text class="pg-tick" x="20" y="22">정책의 확률 (회색 테: 참조 정책)</text>
      <g v-for="(v, i) in cur.p" :key="i">
        <rect :x="24 + i * 48" :y="250 - 200 * ref0[i]" width="36" :height="200 * ref0[i]" style="fill: none; stroke: #9aa0a6; stroke-width: 1.5" />
        <rect :x="24 + i * 48" :y="250 - 200 * v" width="36" :height="200 * v" :style="{ fill: i === 3 ? '#c2410c' : '#5c60a8', opacity: 0.8 }" />
        <text class="pg-tick" :x="42 + i * 48" y="264" text-anchor="middle">r̂ {{ rhat[i] }}</text>
        <text class="pg-tick" :x="42 + i * 48" y="278" text-anchor="middle">r* {{ rstar[i] }}</text>
      </g>
      <path class="pg-axis" d="M240 30 V268 H428" />
      <path :d="path(grid.map(g => [sx(g.kl), sy(g.proxy)]))" fill="none" stroke="#c2410c" stroke-width="2" />
      <path :d="path(grid.map(g => [sx(g.kl), sy(g.truth)]))" fill="none" stroke="#4ba08f" stroke-width="2.2" />
      <circle :cx="sx(cur.kl)" :cy="sy(cur.proxy)" r="5" style="fill: #c2410c" />
      <circle :cx="sx(cur.kl)" :cy="sy(cur.truth)" r="5" style="fill: #4ba08f" />
      <text v-for="v in [-2, -1, 0, 1, 2, 3]" :key="v" class="pg-tick" x="236" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text v-for="v in [0, 1, 2]" :key="'k' + v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="428" y="296" text-anchor="end">참조 정책으로부터의 KL</text>
      <text class="pg-tick" x="246" y="22" style="fill: #c2410c">주황: 대리 보상</text>
      <text class="pg-tick" x="340" y="22" style="fill: #4ba08f">초록: 참 보상</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>KL 계수 β (로그 눈금)</span><b>{{ beta.toFixed(beta < 1 ? 3 : 2) }}</b></label><input type="range" min="-1.5" max="2" step="0.01" v-model.number="lb" /></div>
      <div class="pg-out">
        <div><span>KL(π* ‖ π_ref)</span><b>{{ cur.kl.toFixed(3) }}</b></div>
        <div><span>대리 보상의 기댓값</span><b>{{ cur.proxy.toFixed(3) }}</b></div>
        <div><span>참 보상의 기댓값</span><b>{{ cur.truth.toFixed(3) }}</b></div>
        <div><span>참 보상의 정점 (이 격자에서)</span><b>{{ best.truth.toFixed(3) }} (KL {{ best.kl.toFixed(3) }})</b></div>
      </div>
      <div class="pg-note">β를 줄이면 정책이 보상 모델의 최고점인 넷째 응답으로 갑니다. 그 응답의 참 보상은 −2입니다. 대리 보상은 끝까지 오르고, 참 보상은 작은 KL에서 정점을 지나 내려갑니다. 대리 보상만 보고 있으면 멈출 자리가 보이지 않습니다. 참조 정책의 참 보상은 0.7입니다.</div>
    </div>
  </div>
</template>
