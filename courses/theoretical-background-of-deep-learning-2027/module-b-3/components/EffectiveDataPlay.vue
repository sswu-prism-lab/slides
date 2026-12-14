<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 반복 학습의 유효 데이터 수 (책 식 38.8): D_eff / U = 1 + R*(1 - exp(-(R-1)/R*)).
const rs = ref(20), lr = ref(3)
const R = computed(() => 2 ** lr.value)
const f = r => 1 + rs.value * (1 - Math.exp(-(r - 1) / rs.value))
const sx = lin(0, 8, 44, 426), sy = lin(0, 8, 276, 14)
const lg = v => Math.log2(v)
const curve = computed(() => { let s = ''; for (let i = 0; i <= 160; i++) { const x = 8 * i / 160; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy(lg(f(2 ** x))).toFixed(1) + ' ' } return s })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(8)} ${sy(8)}`" stroke="#9aa0a6" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="`M44 ${sy(lg(1 + rs))} H426`" stroke="#4ba08f" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle :cx="sx(lr)" :cy="sy(lg(f(R)))" r="5.5" fill="#c2410c" />
      <text v-for="k in [0, 2, 4, 6, 8]" :key="k" class="pg-tick" :x="sx(k)" y="290" text-anchor="middle">{{ 2 ** k }}</text>
      <text v-for="k in [0, 2, 4, 6, 8]" :key="'y' + k" class="pg-tick" x="40" :y="sy(k) + 3" text-anchor="end">{{ 2 ** k }}</text>
      <text class="pg-tick" x="424" y="268" text-anchor="end">반복 횟수 R (로그 눈금)</text><text class="pg-tick" x="50" y="24">D_eff / U</text>
      <text class="pg-tick" x="300" y="60" fill="#9aa0a6">점선: 신선한 데이터</text>
      <text class="pg-tick" x="424" :y="sy(lg(1 + rs)) - 5" text-anchor="end" fill="#4ba08f">상한 1 + R*</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>계의 성질 R*</span><b>{{ rs.toFixed(1) }}</b></label><input type="range" min="2" max="60" step="0.5" v-model.number="rs" /></div>
      <div class="pg-row"><label><span>반복 횟수 R</span><b>{{ R.toFixed(R < 10 ? 1 : 0) }}</b></label><input type="range" min="0" max="8" step="0.05" v-model.number="lr" /></div>
      <div class="pg-out">
        <div><span>D_eff / U</span><b>{{ f(R).toFixed(2) }}</b></div>
        <div><span>D_eff / D (본 표본 대비)</span><b>{{ (f(R) / R).toFixed(3) }}</b></div>
        <div><span>상한 1 + R*</span><b>{{ (1 + rs).toFixed(1) }}</b></div>
        <div><span>상한의 몇 퍼센트</span><b>{{ (100 * f(R) / (1 + rs)).toFixed(1) }}%</b></div>
      </div>
      <div class="pg-note">R이 작을 때는 반복이 신선한 데이터와 거의 같습니다. R이 R*를 넘으면 곡선이 상한에 붙고, 그 뒤의 계산은 데이터를 늘리지 못합니다. 책의 실습에서 맞춘 값이 R* = 20.3입니다.</div>
    </div>
  </div>
</template>
