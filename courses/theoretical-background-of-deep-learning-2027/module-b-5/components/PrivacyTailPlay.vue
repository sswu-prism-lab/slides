<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 차등 프라이버시가 주는 기억 점수의 상한 (책 식 39.33)과 꼬리 오차의 하한 (식 39.34). 꼬리의 설정은 책 연습 39.5.1.
const p = 0.3, M = 2000, delta = 1e-5
const le = ref(-1), K = ref(2), ln = ref(Math.log10(1500))
const eps = computed(() => 10 ** le.value), n = computed(() => Math.round(10 ** ln.value))
const lam = computed(() => n.value * p / M), tau = computed(() => p * lam.value * Math.exp(-lam.value))
const mu = e => Math.exp(e) - 1 + delta
const bound = e => (1 - 1 / K.value - Math.min(mu(e), 1 - 1 / K.value)) * tau.value
const sx = lin(-2, 1, 44, 426), top = computed(() => p / Math.E * 1.05), sy = computed(() => lin(0, top.value, 276, 14))
const curve = computed(() => { let s = ''; for (let i = 0; i <= 200; i++) { const x = -2 + 3 * i / 200; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy.value(bound(10 ** x)).toFixed(1) + ' ' } return s })
const zero = computed(() => Math.log(2 - 1 / K.value - delta))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="`M44 ${sy((1 - 1 / K) * tau)} H426`" stroke="#9aa0a6" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="`M${sx(Math.log10(zero))} 264 V276`" stroke="#4ba08f" stroke-width="2.5" />
      <circle :cx="sx(le)" :cy="sy(bound(eps))" r="5.5" fill="#c2410c" />
      <text v-for="k in [-2, -1, 0, 1]" :key="k" class="pg-tick" :x="sx(k)" y="290" text-anchor="middle">{{ 10 ** k }}</text>
      <text class="pg-tick" x="424" y="254" text-anchor="end">프라이버시 예산 ε (로그 눈금)</text>
      <text class="pg-tick" x="424" y="30" text-anchor="end">세로축: 꼬리 오차의 하한</text>
      <text class="pg-tick" x="424" :y="sy((1 - 1 / K) * tau) - 5" text-anchor="end" fill="#9aa0a6">암기를 전혀 못 할 때 (1 − 1/K) τ</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>프라이버시 예산 ε</span><b>{{ eps.toFixed(eps < 1 ? 3 : 2) }}</b></label><input type="range" min="-2" max="1" step="0.01" v-model.number="le" /></div>
      <div class="pg-row"><label><span>레이블의 수 K</span><b>{{ K }}</b></label><input type="range" min="2" max="20" step="1" v-model.number="K" /></div>
      <div class="pg-row"><label><span>학습 표본 수 n (p = 0.3, M = 2000)</span><b>{{ n }}</b></label><input type="range" min="2" max="5" step="0.01" v-model.number="ln" /></div>
      <div class="pg-out">
        <div><span>기억 점수의 상한 e^ε − 1 + δ</span><b>{{ mu(eps) < 100 ? mu(eps).toFixed(4) : mu(eps).toFixed(0) }}</b></div>
        <div><span>λ, τ</span><b>{{ lam.toFixed(3) }}, {{ tau.toFixed(4) }}</b></div>
        <div><span>꼬리 오차의 하한</span><b>{{ bound(eps).toFixed(4) }}</b></div>
        <div><span>하한이 0이 되는 ε</span><b>{{ zero.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">ε이 초록 눈금을 넘으면 이 하한은 0입니다. 비용이 없다는 뜻이 아니라 보장이 기억을 제약하지 않는다는 뜻입니다. n을 움직이면 τ가 λ = 1에서 가장 커지고 하한도 그때 가장 큽니다.</div>
    </div>
  </div>
</template>
