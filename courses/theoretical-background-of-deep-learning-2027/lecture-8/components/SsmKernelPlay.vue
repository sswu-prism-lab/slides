<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 스칼라 SSM x' = a x + u 의 이산화 (책 정리 14.1.2, 예제 14.1.1). 커널 K_j = b̄ ā^j.
const tau = ref(2), dt = ref(0.5), method = ref('zoh')
const a = computed(() => -1 / tau.value)
const ab = computed(() => method.value === 'zoh' ? Math.exp(a.value * dt.value) : 1 + a.value * dt.value)
const bb = computed(() => method.value === 'zoh' ? (Math.exp(a.value * dt.value) - 1) / a.value : dt.value)
const J = 40
const K = computed(() => Array.from({ length: J }, (_, j) => bb.value * ab.value ** j))
const exact = computed(() => Array.from({ length: J }, (_, j) => (Math.exp(a.value * dt.value) - 1) / a.value * Math.exp(a.value * dt.value * j)))
const ymax = computed(() => Math.max(0.2, ...exact.value.map(Math.abs)) * 1.6)
const sx = lin(0, J, 44, 428), sy = computed(() => lin(-ymax.value, ymax.value, 262, 24))
const cl = v => Math.max(-ymax.value * 1.04, Math.min(ymax.value * 1.04, v))
const stable = computed(() => Math.abs(ab.value) < 1)
const half = computed(() => (ab.value > 0 && ab.value < 1 ? Math.log(0.5) / Math.log(ab.value) : NaN))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 24 V262" />
      <path :d="`M44 ${sy(0)} H428`" style="fill: none; stroke: #9aa0a6; stroke-width: 1" />
      <path :d="exact.map((v, j) => (j ? 'L' : 'M') + (sx(j) + 4) + ' ' + sy(v).toFixed(1)).join(' ')" style="fill: none; stroke: #4ba08f; stroke-width: 1.6; stroke-dasharray: 5 3" />
      <rect v-for="(v, j) in K" :key="j" :x="sx(j)" :y="Math.min(sy(cl(v)), sy(0))" width="7" :height="Math.max(Math.abs(sy(cl(v)) - sy(0)), 0.8)" :style="{ fill: stable ? '#5c60a8' : '#c2410c' }" />
      <text class="pg-tick" x="50" y="20">커널 K_j (j 스텝 전의 입력에 주는 가중치)</text>
      <text class="pg-tick" x="44" y="278" text-anchor="middle">0</text>
      <text class="pg-tick" x="428" y="278" text-anchor="middle">{{ J }}</text>
      <text class="pg-tick" x="236" y="292" text-anchor="middle">j (스텝)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>시간 상수 τ = −1/a</span><b>{{ tau.toFixed(1) }}</b></label>
        <input type="range" min="0.2" max="10" step="0.1" v-model.number="tau" />
      </div>
      <div class="pg-row">
        <label><span>이산화 스텝 Δ</span><b>{{ dt.toFixed(2) }}</b></label>
        <input type="range" min="0.05" max="5" step="0.05" v-model.number="dt" />
      </div>
      <div class="pg-btns">
        <button :class="method === 'zoh' ? 'alt' : 'ghost'" @click="method = 'zoh'">영차 유지</button>
        <button :class="method === 'euler' ? 'alt' : 'ghost'" @click="method = 'euler'">오일러</button>
      </div>
      <div class="pg-out">
        <div><span>ā</span><b>{{ ab.toFixed(3) }}</b></div>
        <div><span>b̄</span><b>{{ bb.toFixed(3) }}</b></div>
        <div><span>가중치가 절반이 되는 스텝</span><b>{{ isNaN(half) ? '—' : half.toFixed(1) }}</b></div>
        <div><span>안정성 |ā| &lt; 1</span><b>{{ stable ? '안정' : '불안정' }}</b></div>
      </div>
      <div class="pg-note">초록 점선이 연속 시스템의 정확한 커널(지수 감쇠)이고 막대가 고른 이산화의 커널입니다. 영차 유지는 언제나 겹칩니다. 오일러는 Δ가 τ에 가까워지면 어긋나고, Δ &gt; 2τ에서 부호가 번갈아 바뀌며 발산합니다. 커널의 모양은 Δ/τ 하나로 정해집니다.</div>
    </div>
  </div>
</template>
