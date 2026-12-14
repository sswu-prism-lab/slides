<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 책 39.1.4항의 최소 사례: R_no = p/2, R_mem = (p/2) exp(-lambda), tau_n = p lambda exp(-lambda), lambda = n p / M.
const p = ref(0.3), M = ref(2000), ln = ref(Math.log10(1500))
const n = computed(() => Math.round(10 ** ln.value))
const lam = k => k * p.value / M.value
const rmem = k => 0.5 * p.value * Math.exp(-lam(k)), tau = k => p.value * lam(k) * Math.exp(-lam(k))
const sx = lin(2, 5, 44, 426), top = computed(() => Math.max(0.5 * p.value, p.value / Math.E) * 1.12), sy = computed(() => lin(0, top.value, 276, 14))
const curve = g => { let s = ''; for (let i = 0; i <= 180; i++) { const x = 2 + 3 * i / 180; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy.value(g(10 ** x)).toFixed(1) + ' ' } return s }
const cm = computed(() => curve(rmem)), ct = computed(() => curve(tau))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="`M44 ${sy(0.5 * p)} H426`" stroke="#9aa0a6" stroke-width="1.6" stroke-dasharray="6 4" />
      <path :d="cm" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="ct" fill="none" stroke="#d55e00" stroke-width="2.2" />
      <path :d="`M${sx(ln)} 14 V276`" stroke="#c2410c" stroke-width="1" stroke-dasharray="4 3" />
      <circle :cx="sx(ln)" :cy="sy(rmem(n))" r="5" fill="#5c60a8" /><circle :cx="sx(ln)" :cy="sy(tau(n))" r="5" fill="#d55e00" />
      <text v-for="k in [2, 3, 4, 5]" :key="k" class="pg-tick" :x="sx(k)" y="290" text-anchor="middle">10^{{ k }}</text>
      <text class="pg-tick" x="52" y="254">가로축: 학습 표본 수 n (로그 눈금)</text>
      <text class="pg-tick" x="424" :y="sy(0.5 * p) - 5" text-anchor="end" fill="#9aa0a6">암기하지 않는 학습기의 위험 p / 2</text>
      <text class="pg-tick" x="424" y="60" text-anchor="end" fill="#5c60a8">완전히 암기하는 학습기의 위험</text>
      <text class="pg-tick" x="424" y="76" text-anchor="end" fill="#d55e00">한 번만 나타난 부분모집단의 질량 τ</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>꼬리의 총 질량 p</span><b>{{ p.toFixed(2) }}</b></label><input type="range" min="0.05" max="0.6" step="0.01" v-model.number="p" /></div>
      <div class="pg-row"><label><span>꼬리 부분모집단의 수 M</span><b>{{ M }}</b></label><input type="range" min="200" max="20000" step="100" v-model.number="M" /></div>
      <div class="pg-row"><label><span>학습 표본 수 n</span><b>{{ n }}</b></label><input type="range" min="2" max="5" step="0.01" v-model.number="ln" /></div>
      <div class="pg-out">
        <div><span>λ = n p / M</span><b>{{ lam(n).toFixed(3) }}</b></div>
        <div><span>R (암기 없음)</span><b>{{ (0.5 * p).toFixed(4) }}</b></div>
        <div><span>R (완전 암기)</span><b>{{ rmem(n).toFixed(4) }}</b></div>
        <div><span>암기의 이득</span><b>{{ (0.5 * p - rmem(n)).toFixed(4) }}</b></div>
        <div><span>τ, 하한 τ / 2</span><b>{{ tau(n).toFixed(4) }}, {{ (tau(n) / 2).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">τ는 λ = 1에서 가장 큽니다. 다른 표본이 대신 알려 줄 수 없는 몫이 가장 두꺼운 자리입니다. n이 커지면 τ가 0으로 가고 암기로만 메울 수 있는 몫이 사라집니다.</div>
    </div>
  </div>
</template>
