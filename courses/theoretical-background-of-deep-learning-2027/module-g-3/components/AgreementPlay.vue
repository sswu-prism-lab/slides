<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 주석자 일치도와 정확도의 상한 (책 식 55.3): p 가 모든 쌍에서 같을 때 A = p^2 + (1 - p)^2, Acc* = max(p, 1 - p) = 1/2 + sqrt(2A - 1) / 2.
const p = ref(0.64), acc = ref(0.62)
const A = computed(() => p.value ** 2 + (1 - p.value) ** 2), ceil = computed(() => Math.max(p.value, 1 - p.value))
const sx = lin(0.5, 1, 52, 428), sy = lin(0.5, 1, 268, 20)
const cur = path(Array.from({ length: 101 }, (_, k) => { const a = 0.5 + 0.5 * k / 100; return [sx(a), sy(0.5 + Math.sqrt(2 * a - 1) / 2)] }))
const share = computed(() => (acc.value - 0.5) / (ceil.value - 0.5))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="`M${sx(0.5)} ${sy(0.5)} L${sx(1)} ${sy(1)}`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="cur" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <path :d="`M${sx(A)} 268 V${sy(ceil)} H52`" stroke="#c2410c" stroke-width="1" stroke-dasharray="3 3" fill="none" />
      <circle :cx="sx(A)" :cy="sy(ceil)" r="6" style="fill: #c2410c" />
      <circle :cx="sx(A)" :cy="sy(Math.min(acc, 1))" r="5" style="fill: #4ba08f" />
      <text v-for="v in [0.5, 0.6, 0.7, 0.8, 0.9, 1]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [0.5, 0.6, 0.7, 0.8, 0.9, 1]" :key="'y' + v" class="pg-tick" x="48" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">두 주석자의 일치도 A</text>
      <text class="pg-tick" x="58" y="14">정확도</text>
      <text class="pg-tick" x="426" y="248" text-anchor="end" style="fill: #c2410c">주황: 어떤 예측기도 넘지 못하는 상한</text>
      <text class="pg-tick" x="426" y="262" text-anchor="end" style="fill: #4ba08f">초록: 보상 모델의 정확도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>주석자가 더 나은 쪽을 고를 확률 p</span><b>{{ p.toFixed(2) }}</b></label><input type="range" min="0.5" max="1" step="0.01" v-model.number="p" /></div>
      <div class="pg-row"><label><span>보상 모델의 홀드아웃 정확도</span><b>{{ acc.toFixed(2) }}</b></label><input type="range" min="0.5" max="1" step="0.01" v-model.number="acc" /></div>
      <div class="pg-out">
        <div><span>일치도 A = p² + (1 − p)²</span><b>{{ A.toFixed(4) }}</b></div>
        <div><span>정확도의 상한</span><b>{{ ceil.toFixed(4) }}</b></div>
        <div><span>우연 수준을 넘는 몫 가운데</span><b>{{ acc > ceil + 1e-9 ? '상한을 넘음: 과적합이나 누출을 의심' : (100 * share).toFixed(0) + '%' }}</b></div>
      </div>
      <div class="pg-note">일치도가 0.54이면 상한이 0.64입니다. 이때 정확도 0.62는 낮은 값이 아니라 상한에 거의 닿은 값입니다. 책의 실습(T = 1.0)에서 상한 0.6429, 보상 모델 0.6220이었습니다. 곡선은 p가 모든 쌍에서 같다는 가정의 관계식입니다. 쌍마다 p가 다르면 두 기댓값을 따로 계산해야 합니다.</div>
    </div>
  </div>
</template>
