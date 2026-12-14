<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 추측 디코딩의 라운드당 기대 토큰 수 (책 식 32.9)와 토큰당 비용. 대상 모델 호출 한 번의 비용이 1, 초안 한 번이 c.
const a = ref(0.8), k = ref(4), c = ref(0.05)
const E = (kk, aa) => aa >= 0.9999 ? kk + 1 : (1 - aa ** (kk + 1)) / (1 - aa)
const cost = kk => (kk * c.value + 1) / E(kk, a.value)
const best = computed(() => { let b = 1, v = Infinity; for (let kk = 1; kk <= 16; kk++) { const u = cost(kk); if (u < v) { v = u; b = kk } } return [b, v] })
const sx = lin(0, 16, 44, 426), top = computed(() => Math.min(17, 1 / (1 - Math.min(a.value, 0.94)) * 1.1)), sy = computed(() => lin(0, top.value, 276, 14))
const curve = computed(() => { let s = ''; for (let kk = 0; kk <= 16; kk++) s += (kk ? 'L' : 'M') + sx(kk).toFixed(1) + ' ' + sy.value(E(kk, a.value)).toFixed(1) + ' '; return s })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path v-if="a < 0.94" :d="`M44 ${sy(1 / (1 - a))} H426`" stroke="#4ba08f" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle v-for="kk in 16" :key="kk" :cx="sx(kk)" :cy="sy(E(kk, a))" r="2.6" fill="#5c60a8" />
      <circle :cx="sx(k)" :cy="sy(E(k, a))" r="6" fill="#c2410c" />
      <text v-for="v in [0, 4, 8, 12, 16]" :key="v" class="pg-tick" :x="sx(v)" y="290" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="424" y="268" text-anchor="end">초안이 한 번에 제안하는 토큰 수 k</text>
      <text class="pg-tick" x="52" y="24">라운드당 기대 토큰 수</text>
      <text v-if="a < 0.94" class="pg-tick" x="424" :y="sy(1 / (1 - a)) - 5" text-anchor="end" fill="#4ba08f">상한 1 / (1 − a)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>수용 확률 a</span><b>{{ a.toFixed(2) }}</b></label><input type="range" min="0.1" max="0.99" step="0.01" v-model.number="a" /></div>
      <div class="pg-row"><label><span>제안 토큰 수 k</span><b>{{ k }}</b></label><input type="range" min="1" max="16" step="1" v-model.number="k" /></div>
      <div class="pg-row"><label><span>초안 한 번의 비용 c (대상 = 1)</span><b>{{ c.toFixed(2) }}</b></label><input type="range" min="0" max="0.5" step="0.01" v-model.number="c" /></div>
      <div class="pg-out">
        <div><span>라운드당 기대 토큰 수</span><b>{{ E(k, a).toFixed(3) }}</b></div>
        <div><span>대상 모델 호출 기준의 가속</span><b>{{ E(k, a).toFixed(2) }}배</b></div>
        <div><span>토큰당 비용 (k c + 1) / E</span><b>{{ cost(k).toFixed(3) }}</b></div>
        <div><span>토큰당 비용이 최소인 k</span><b>{{ best[0] }} ({{ best[1].toFixed(3) }})</b></div>
      </div>
      <div class="pg-note">보통 디코딩의 토큰당 비용은 1입니다. 수용률이 낮으면 k를 키워도 상한에 금방 붙고, 초안의 비용만 늘어납니다. 이 계산의 비용은 호출 횟수 기준입니다. 총 연산량으로 재면 책의 실습처럼 이득이 사라질 수 있습니다.</div>
    </div>
  </div>
</template>
