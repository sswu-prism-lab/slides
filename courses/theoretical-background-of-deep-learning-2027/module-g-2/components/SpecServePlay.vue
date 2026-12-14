<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 추측 디코딩의 속도 향상 (책 식 54.6, 54.7). rho = T_tgt(gamma + 1) / T_tgt(1): 대역폭 병목이면 1, 계산 병목이면 gamma + 1.
// 가로축의 '병목의 정도' u 는 rho = 1 + u gamma 로 둔 보간이며 책의 식이 아니다.
const alpha = ref(0.8), gamma = ref(4), cost = ref(0.2), u = ref(0)
const En = (a, g) => (1 - a ** (g + 1)) / (1 - a)
const S = (a, g, c, uu) => En(a, g) / (g * c + 1 + uu * g)
const sx = lin(0, 1, 52, 428), sy = lin(0, 5, 268, 20)
const cur = computed(() => path(Array.from({ length: 81 }, (_, k) => [sx(k / 80), sy(Math.min(5, S(alpha.value, gamma.value, cost.value, k / 80)))])))
const best = computed(() => { let b = 1, s = 0; for (let g = 1; g <= 16; g++) { const v = S(alpha.value, g, cost.value, u.value); if (v > s) { s = v; b = g } } return [b, s] })
const cross = computed(() => { const v = (En(alpha.value, gamma.value) - gamma.value * cost.value - 1) / gamma.value; return v })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="`M52 ${sy(1)} H428`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="cur" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <circle :cx="sx(u)" :cy="sy(Math.min(5, S(alpha, gamma, cost, u)))" r="6" style="fill: #c2410c" />
      <text v-for="v in [0, 1, 2, 3, 4, 5]" :key="v" class="pg-tick" x="48" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="52" y="282">대역폭 병목 (작은 배치)</text>
      <text class="pg-tick" x="428" y="282" text-anchor="end">계산 병목 (큰 배치)</text>
      <text class="pg-tick" x="58" y="14">속도 향상 S</text>
      <text class="pg-tick" x="426" :y="sy(1) - 5" text-anchor="end">S = 1 (이득 없음)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>채택률 α</span><b>{{ alpha.toFixed(2) }}</b></label><input type="range" min="0.3" max="0.98" step="0.01" v-model.number="alpha" /></div>
      <div class="pg-row"><label><span>초안 길이 γ</span><b>{{ gamma }}</b></label><input type="range" min="1" max="16" step="1" v-model.number="gamma" /></div>
      <div class="pg-row"><label><span>초안 한 걸음의 비용 (대상 대비)</span><b>{{ cost.toFixed(2) }}</b></label><input type="range" min="0" max="0.6" step="0.01" v-model.number="cost" /></div>
      <div class="pg-row"><label><span>하드웨어 상태 (0: 대역폭, 1: 계산)</span><b>{{ u.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="u" /></div>
      <div class="pg-out">
        <div><span>주기당 확정 토큰 E[n]</span><b>{{ En(alpha, gamma).toFixed(2) }}</b></div>
        <div><span>검증 비용 T(γ+1) / T(1)</span><b>{{ (1 + u * gamma).toFixed(2) }}</b></div>
        <div><span>속도 향상 S</span><b>{{ S(alpha, gamma, cost, u).toFixed(2) }}배</b></div>
        <div><span>이 상태에서 가장 좋은 γ</span><b>{{ best[0] }} ({{ best[1].toFixed(2) }}배)</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 54.7.1의 대역폭 병목입니다(1.87배). 하드웨어 상태를 오른쪽 끝으로 옮기면 0.58배가 됩니다. 알고리즘과 채택률은 그대로입니다. 그래서 추측 디코딩은 켜고 끄는 스위치가 아니라 부하에 따라 γ를 조절하는 손잡이입니다. 두 끝 사이의 직선 보간은 이 그림에서 정한 것입니다.</div>
    </div>
  </div>
</template>
