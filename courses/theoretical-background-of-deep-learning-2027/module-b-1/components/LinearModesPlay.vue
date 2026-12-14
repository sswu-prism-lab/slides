<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 두 층 선형망의 모드별 해 (책 식 36.5)와 시작 시각 (식 36.8). 특잇값은 책 36.4.5항의 (3.0, 1.6, 0.9, 0.5, 0.3).
const S = [3.0, 1.6, 0.9, 0.5, 0.3], col = ['#5c60a8', '#4ba08f', '#c2410c', '#b07d00', '#9a4f96']
const e = ref(-4), T = 36
const a2 = computed(() => 10 ** e.value)
const a = (s, t) => { const g = Math.exp(Math.min(2 * s * t, 600)); return s * g / (g - 1 + s / a2.value) }
const loss = t => S.reduce((u, s) => u + (s - a(s, t)) ** 2, 0) / S.reduce((u, s) => u + (s - a2.value) ** 2, 0)
const sx = lin(0, T, 34, 430), sy = lin(0, 1, 276, 14)
const curve = f => { let s = ''; for (let i = 0; i <= 360; i++) { const t = T * i / 360; s += (i ? 'L' : 'M') + sx(t).toFixed(1) + ' ' + sy(f(t)).toFixed(1) + ' ' } return s }
const modes = computed(() => S.map(s => curve(t => a(s, t) / s)))
const tot = computed(() => curve(loss))
const half = computed(() => S.map(s => Math.log(s / a2.value - 1) / (2 * s)))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 14 V276 H430" />
      <path :d="tot" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="6 4" />
      <path v-for="(p, i) in modes" :key="i" :d="p" fill="none" :stroke="col[i]" stroke-width="2.2" />
      <circle v-for="(t, i) in half" :key="'h' + i" :cx="sx(Math.min(t, T))" :cy="sy(0.5)" r="3.5" :fill="col[i]" />
      <text class="pg-tick" x="428" y="292" text-anchor="end">시간 t = 학습률 × 걸음 수</text>
      <text class="pg-tick" x="426" y="236" text-anchor="end">실선: 모드 크기 a_i(t) / s_i</text>
      <text class="pg-tick" x="426" y="252" text-anchor="end" fill="#9aa0a6">점선: 총 손실 (처음 값 대비)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>초기화 크기 log₁₀ a₀²</span><b>{{ e.toFixed(1) }}</b></label><input type="range" min="-8" max="-1" step="0.1" v-model.number="e" /></div>
      <div class="pg-out">
        <div v-for="(s, i) in S" :key="i"><span :style="{ color: col[i] }">s = {{ s.toFixed(1) }} 의 절반 도달 시각</span><b>{{ half[i].toFixed(2) }}</b></div>
        <div><span>첫 모드와 마지막 모드의 간격</span><b>{{ (half[4] - half[0]).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">초기화를 작게 하면 모든 모드가 늦어지고 간격이 벌어집니다. 총 손실은 가장 큰 모드가 올라올 때 대부분 내려가고, 작은 모드의 계단은 점선에서 거의 보이지 않습니다.</div>
    </div>
  </div>
</template>
