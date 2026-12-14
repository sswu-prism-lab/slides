<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 선형화 영역의 잔차 동역학 (책 명제 16.2.1): 주파수 k 성분의 잔차는 exp(-t / tau_k), tau_k = tau_1 k^alpha.
// tau_1 = 250걸음은 책 16.2.5항의 실측값을 빌린 것이고, 나머지는 멱법칙으로 만든 장난감이다.
const KS = [1, 2, 3, 4, 8, 24], AMP = [1, 0.8, 0.7, 0.6, 0.5, 0.4]
const alpha = ref(3.1), lt = ref(3.5)
const t = computed(() => 10 ** lt.value), tau = computed(() => KS.map(k => 250 * k ** alpha.value))
const res = computed(() => tau.value.map(v => Math.exp(-t.value / v)))
const sx = lin(0, 1, 40, 430), sy = lin(-2.6, 2.6, 150, 16), xs = Array.from({ length: 481 }, (_, i) => i / 480)
const target = path(xs.map(x => [sx(x), sy(KS.reduce((s, k, j) => s + AMP[j] * Math.sin(2 * Math.PI * k * x), 0))]))
const pred = computed(() => path(xs.map(x => [sx(x), sy(KS.reduce((s, k, j) => s + AMP[j] * (1 - res.value[j]) * Math.sin(2 * Math.PI * k * x), 0))])))
const bx = lin(0, 6, 60, 420), by = lin(0, 1, 276, 186)
const learned = computed(() => KS.filter((_, j) => res.value[j] < 0.1))
const fmt = v => v >= 1e6 ? (v / 1e6).toFixed(1) + '백만' : v >= 1e4 ? (v / 1e4).toFixed(1) + '만' : Math.round(v).toString()
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path :d="target" fill="none" stroke="#9aa0a6" stroke-width="1.2" />
      <path :d="pred" fill="none" stroke="#5c60a8" stroke-width="1.8" />
      <text class="pg-tick" x="426" y="14" text-anchor="end" fill="#9aa0a6">회색: 목표</text>
      <text class="pg-tick" x="350" y="14" text-anchor="end" fill="#5c60a8">파랑: 예측</text>
      <path class="pg-axis" d="M50 186 V276 H430" />
      <g v-for="(k, j) in KS" :key="k">
        <rect :x="bx(j) + 14" :y="by(res[j])" width="32" :height="276 - by(res[j])" :fill="res[j] < 0.1 ? '#4ba08f' : '#c2410c'" fill-opacity="0.85" />
        <text class="pg-tick" :x="bx(j) + 30" y="290" text-anchor="middle">k = {{ k }}</text>
      </g>
      <text class="pg-tick" x="46" :y="by(1) + 3" text-anchor="end">1</text>
      <text class="pg-tick" x="46" :y="by(0) + 3" text-anchor="end">0</text>
      <text class="pg-tick" x="426" y="180" text-anchor="end">주파수별 남은 잔차 (초록: 10% 아래)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>걸음 수 (로그 눈금)</span><b>{{ fmt(t) }}</b></label><input type="range" min="1.5" max="7" step="0.01" v-model.number="lt" /></div>
      <div class="pg-row"><label><span>고윳값의 멱 지수 α</span><b>{{ alpha.toFixed(1) }}</b></label><input type="range" min="1" max="4" step="0.1" v-model.number="alpha" /></div>
      <div class="pg-out">
        <div><span>잔차가 10% 아래인 주파수</span><b>{{ learned.length ? learned.join(', ') : '없음' }}</b></div>
        <div><span>k = 8의 10배 감쇠 걸음 수</span><b>{{ fmt(Math.log(10) * tau[4]) }}</b></div>
        <div><span>k = 24의 10배 감쇠 걸음 수</span><b>{{ fmt(Math.log(10) * tau[5]) }}</b></div>
        <div><span>t_24 / t_1 = 24^α</span><b>{{ fmt(24 ** alpha) }}</b></div>
      </div>
      <div class="pg-note">성분마다 잔차가 exp(−t / τ_k)로 줄고 τ_k = 250 k^α입니다. 걸음 수를 늘리면 낮은 주파수부터 차례로 꺼집니다. 지수를 2에서 3.1로 올리면 높은 주파수에 필요한 예산이 한 자릿수 넘게 늘어납니다.</div>
    </div>
  </div>
</template>
