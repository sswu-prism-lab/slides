<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 톱니 함수 T_L = T∘…∘T (책 1.7.4항, 1.8.1항). 깊이 L인 폭 2 ReLU 망이 만드는 선형 조각 수를 센다.
const L = ref(3)
const pieces = computed(() => 2 ** L.value)
const deepUnits = computed(() => 2 * L.value)
const shallowUnits = computed(() => 2 ** L.value - 1)
const sx = lin(0, 1, 34, 430), sy = lin(0, 1, 262, 24)
// T_L 은 k/2^L 에서 0과 1을 번갈아 찍는다.
const d = computed(() => { const n = pieces.value; let s = ''; for (let k = 0; k <= n; k++) s += (k ? 'L' : 'M') + sx(k / n).toFixed(1) + ' ' + sy(k % 2).toFixed(1) + ' '; return s })
const kinks = computed(() => { const n = pieces.value, out = []; for (let k = 1; k < n; k++) out.push([sx(k / n), sy(k % 2)]); return out })
const bar = v => Math.min(100, 100 * Math.log2(v + 1) / 6)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 24 V262 H430" />
      <text class="pg-tick" x="30" y="266" text-anchor="end">0</text>
      <text class="pg-tick" x="30" y="28" text-anchor="end">1</text>
      <text class="pg-tick" x="34" y="278" text-anchor="middle">0</text>
      <text class="pg-tick" x="430" y="278" text-anchor="middle">1</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">x</text>
      <path :d="d" fill="none" stroke="#5c60a8" stroke-width="2" stroke-linejoin="round" />
      <circle v-for="(p, i) in kinks" :key="i" :cx="p[0]" :cy="p[1]" :r="L <= 4 ? 3 : 1.6" fill="#c2410c" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>깊이 L (합성 횟수)</span><b>{{ L }}</b></label>
        <input type="range" min="1" max="6" step="1" v-model.number="L" />
      </div>
      <div class="pg-out">
        <div><span>선형 조각 수 P(T_L)</span><b>{{ pieces }}</b></div>
        <div><span>꺾인 점</span><b>{{ pieces - 1 }}</b></div>
        <div><span>각 조각의 기울기 절댓값</span><b>{{ pieces }}</b></div>
      </div>
      <div class="pg-out">
        <div><span>깊은 망: 폭 2 × 깊이 L</span><b>{{ deepUnits }} 유닛</b></div>
        <div style="display:block"><div :style="{ height: '6px', width: bar(deepUnits) + '%', background: '#4ba08f', borderRadius: '3px' }"></div></div>
        <div><span>얕은 망: 은닉층 하나</span><b>≥ {{ shallowUnits }} 유닛</b></div>
        <div style="display:block"><div :style="{ height: '6px', width: bar(shallowUnits) + '%', background: '#c2410c', borderRadius: '3px' }"></div></div>
      </div>
      <div class="pg-note">깊이를 하나 늘릴 때마다 조각 수는 두 배가 됩니다. 깊은 망의 유닛 수는 L에 선형으로, 얕은 망의 유닛 수는 지수적으로 늘어납니다. 막대는 로그 눈금입니다.</div>
    </div>
  </div>
</template>
