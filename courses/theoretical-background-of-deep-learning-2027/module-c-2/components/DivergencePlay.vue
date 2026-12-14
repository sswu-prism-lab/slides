<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// p = N(0, sigma^2), q = N(theta, sigma^2): KL = theta^2 / (2 sigma^2), W1 = |theta|, JS는 수치 적분.
// sigma -> 0 이면 책 명제 28.4.1의 값(KL = 무한대, JS = log 2, W1 = |theta|)으로 간다.
const ls = ref(-0.3), th = ref(1)
const sig = computed(() => 10 ** ls.value)
const js = (t, s) => { if (t === 0) return 0; const n = 600, lo = Math.min(0, t) - 7 * s, hi = Math.max(0, t) + 7 * s, h = (hi - lo) / n; let a = 0; for (let i = 0; i <= n; i++) { const x = lo + i * h, p = Math.exp(-x * x / (2 * s * s)), q = Math.exp(-((x - t) ** 2) / (2 * s * s)), m = (p + q) / 2; a += ((p > 0 ? 0.5 * p * Math.log(p / m) : 0) + (q > 0 ? 0.5 * q * Math.log(q / m) : 0)) * (i === 0 || i === n ? 0.5 : 1) } return a * h / (s * Math.sqrt(2 * Math.PI)) }
const sx = lin(0, 3, 44, 426), sy = lin(0, 3, 276, 14)
const cjs = computed(() => { let s = ''; for (let i = 0; i <= 60; i++) { const t = 3 * i / 60; s += (i ? 'L' : 'M') + sx(t).toFixed(1) + ' ' + sy(js(t, sig.value)).toFixed(1) + ' ' } return s })
const ckl = computed(() => { let s = ''; for (let i = 0; i <= 120; i++) { const t = 3 * i / 120, v = t * t / (2 * sig.value ** 2); if (v > 3.2) break; s += (i ? 'L' : 'M') + sx(t).toFixed(1) + ' ' + sy(v).toFixed(1) + ' ' } return s })
const kl = computed(() => th.value ** 2 / (2 * sig.value ** 2))
const djs = computed(() => (js(th.value + 0.01, sig.value) - js(th.value - 0.01, sig.value)) / 0.02)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="`M44 ${sy(Math.LN2)} H426`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(3)} ${sy(3)}`" stroke="#4ba08f" stroke-width="2.2" />
      <path :d="ckl" fill="none" stroke="#9a4f96" stroke-width="2" />
      <path :d="cjs" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <path :d="`M${sx(th)} 14 V276`" stroke="#5c60a8" stroke-width="1" stroke-dasharray="4 3" />
      <text v-for="v in [0, 1, 2, 3]" :key="v" class="pg-tick" :x="sx(v)" y="290" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="424" y="268" text-anchor="end">두 분포의 간격 θ</text>
      <text class="pg-tick" x="424" :y="sy(Math.LN2) - 5" text-anchor="end" fill="#9aa0a6">log 2</text>
      <text class="pg-tick" x="300" y="60" fill="#4ba08f">W₁ = |θ|</text><text class="pg-tick" x="52" y="24" fill="#9a4f96">KL</text><text class="pg-tick" x="300" :y="sy(Math.LN2) + 14" fill="#c2410c">JS</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>두 분포의 폭 σ (로그 눈금)</span><b>{{ sig.toFixed(3) }}</b></label><input type="range" min="-1.5" max="0.3" step="0.01" v-model.number="ls" /></div>
      <div class="pg-row"><label><span>간격 θ</span><b>{{ th.toFixed(2) }}</b></label><input type="range" min="0.05" max="3" step="0.01" v-model.number="th" /></div>
      <div class="pg-out">
        <div><span>KL = θ² / 2σ²</span><b>{{ kl < 1e4 ? kl.toFixed(3) : kl.toExponential(2) }}</b></div>
        <div><span>JS</span><b>{{ js(th, sig).toFixed(4) }}</b></div>
        <div><span>W₁</span><b>{{ th.toFixed(3) }}</b></div>
        <div><span>∂JS/∂θ</span><b>{{ Math.abs(djs) < 1e-4 ? djs.toExponential(1) : djs.toFixed(4) }}</b></div>
        <div><span>∂W₁/∂θ</span><b>1.0000</b></div>
      </div>
      <div class="pg-note">σ를 줄이면 두 분포가 겹치지 않게 됩니다. JS는 log 2에 붙어 평평해지고 그 기울기가 0으로 갑니다. KL은 폭발합니다. W₁의 기울기는 언제나 1입니다.</div>
    </div>
  </div>
</template>
